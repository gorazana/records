import collections
import datetime
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

proof = Path(__file__).resolve().parent
workspace = proof.parent.parent
old = workspace / "rollback-preservation-red-work"
new = workspace / "rollback-preservation-work"
baseline = "c32a199076d20c10d64617504495abfcc9711a3b"
expected = {
    str(old): ("98a49dae27c4f3438be4730b465ce6674762acf1", "7832b04587ee20434abc3c57319988e714861115"),
    str(new): ("85ac3855e6a37edebce3ff7a4bc24b9ed14aa8d1", "b295fcbe536cc56076f6b51c6ee560650107e54e"),
}
test_file = "console/moduletools/moduleops/session_recovery_test.go"
source_file = "console/moduletools/moduleops/session.go"
temp = Path("/tmp/gorazana-c3-rollback-preservation-20261204")
temp.mkdir(parents=True, exist_ok=True)
env = os.environ.copy()
env.update({
    "PATH": "/workspace/scratch/e24dd2817ba7/tools/go1.26.11/go/bin:/tmp/gorazana-native-b4-20261204/node-v22.23.5-linux-x64/bin:" + env["PATH"],
    "GOCACHE": str(workspace / "go-cache"), "GOMAXPROCS": "2", "GOFLAGS": "-p=1", "GOWORK": "off", "GOTOOLCHAIN": "local", "TMPDIR": str(temp), "GOTMPDIR": str(temp),
})

def stamp():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()

def state(root):
    return {"head": git(root, "rev-parse", "HEAD"), "tree": git(root, "rev-parse", "HEAD^{tree}"), "status": git(root, "status", "--porcelain=v1", "--untracked-files=all")}

before = {str(root): state(root) for root in [old, new]}
for path, (head, tree) in expected.items():
    assert before[path] == {"head": head, "tree": tree, "status": ""}, before[path]
assert (old / test_file).read_bytes() == (new / test_file).read_bytes()
baseline_source = subprocess.check_output(["git", "show", f"{baseline}:{source_file}"], cwd=old)
assert baseline_source == (old / source_file).read_bytes()
assert git(new, "diff", "--name-only", expected[str(old)][0], expected[str(new)][0]) == source_file
receipt = {
    "status": "RUNNING", "started": stamp(), "baseline": baseline,
    "source_before": before,
    "identical_regression_file": test_file,
    "test_sha256": hashlib.sha256((new / test_file).read_bytes()).hexdigest(),
    "original_session_sha256": hashlib.sha256(baseline_source).hexdigest(),
    "fixed_session_sha256": hashlib.sha256((new / source_file).read_bytes()).hexdigest(),
    "control_comparison": "The regression test is byte-identical in both clean commits; their only difference is session.go. The red session.go is byte-identical to the D4 parent c32a199.",
    "environment": {key: env[key] for key in ["PATH", "GOCACHE", "GOMAXPROCS", "GOFLAGS", "GOWORK", "GOTOOLCHAIN", "TMPDIR", "GOTMPDIR"]},
    "go_version": subprocess.check_output(["go", "version"], cwd=new, env=env, text=True).strip(),
    "node_version": subprocess.check_output(["node", "--version"], cwd=new, env=env, text=True).strip(),
    "commands": [],
    "limits": "Focused moduleops race controls only. No generated applications, actual TestCore or full suite. No overlay, wrapper or buildvcs change. One Go build slot.",
}

def save():
    (proof / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")

def run(label, root, pattern):
    command = ["go", "test", "-race", "-count=1", "-json", "-run", pattern, "./console/moduletools/moduleops"]
    output, errors = proof / f"{label}.jsonl", proof / f"{label}.stderr"
    record = {"label": label, "cwd": str(root), "argv": command, "started": stamp(), "stdout": str(output), "stderr": str(errors)}
    receipt["commands"].append(record)
    save()
    print(f"Starting {label}: {' '.join(command)}", flush=True)
    with output.open("wb") as out, errors.open("wb") as err:
        result = subprocess.run(command, cwd=root, env=env, stdout=out, stderr=err)
    counts, failed = collections.Counter(), []
    for line in output.read_text().splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        action, name = event.get("Action"), event.get("Test", "")
        if action not in {"pass", "fail", "skip"}:
            continue
        kind = "package" if not name else "subtest" if "/" in name else "top_test"
        counts[f"{kind}_{action}"] += 1
        if action == "fail":
            failed.append(name or event.get("Package"))
    record.update({"finished": stamp(), "exit_code": result.returncode, "counts": dict(counts), "failed": failed,
                   "stdout_sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
                   "stderr_sha256": hashlib.sha256(errors.read_bytes()).hexdigest(), "stderr_bytes": errors.stat().st_size})
    save()
    print(f"{label}: exit={result.returncode}, counts={dict(counts)}, failed={failed}", flush=True)
    return record, output.read_text()

save()
red, red_text = run("old-source-red", old, "^TestModuleRollbackKeepsConflictingSourceRecoverable$")
expected_failures = {"TestModuleRollbackKeepsConflictingSourceRecoverable/prune", "TestModuleRollbackKeepsConflictingSourceRecoverable/remove"}
red_valid = red["exit_code"] != 0 and expected_failures.issubset(set(red["failed"])) and "incomplete rollback discarded the recovery journal" in red_text
receipt["old_source_failure_reproduced"] = red_valid
if red_valid:
    pattern = "^(TestModuleRollbackKeepsConflictingSourceRecoverable|TestPruneRemovesCodeOnlyAndMovesInOneSession|TestPruneRollsBackWhenVerificationFails|TestPruneReportsIncompleteRollbackWithoutExposingCause|TestPruneRollsBackWhenInterrupted|TestPruneRecoversAnInterruptedCommandFirst|TestRemoveKeepsDataAndRecordsEveryName|TestRemoveRollsBackWhenVerificationFails|TestRemoveInterruptedDuringVerifyRollsBack|TestInterruptedRemovalIsRecoveredFromItsJournal|TestRecoverRestoresTheTreeExactly|TestRecoverRefusesAnotherHostAndLaterEdits|TestUpdateRollbackKeepsEditsMadeDuringVerification)$"
    green, _ = run("fixed-source-green", new, pattern)
    passed = green["exit_code"] == 0 and not green["failed"]
else:
    passed = False
receipt["source_after"] = {str(root): state(root) for root in [old, new]}
receipt["finished"] = stamp()
receipt["status"] = "PASS" if red_valid and passed and receipt["source_after"] == before else "FAIL"
save()
print(f"Final preservation status: {receipt['status']}; receipt={proof / 'receipt.json'}", flush=True)
sys.exit(0 if receipt["status"] == "PASS" else 1)
