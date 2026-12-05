import collections
import datetime
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

proof = Path(__file__).resolve().parent
plan_path = proof.parent / "architecture-policy-focused.plan.json"
plan = json.loads(plan_path.read_text())
root = Path("/workspace/scratch/1df10443455f/core")
expected_head = "1f9767257fea717c04e5568160be56ade446af1c"
expected_tree = "52e01d071ab5bcf85c7ef8af40ff4158e2379d15"
temp = Path("/tmp/gorazana-c3-architecture-focused-20261204")
temp.mkdir(parents=True, exist_ok=True)
env = os.environ.copy()
for key, value in plan["environment"].items():
    if key == "PATH_prefix":
        env["PATH"] = value + ":" + env["PATH"]
    else:
        env[key] = value

def stamp():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def git(*args):
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()

def state():
    return {"head": git("rev-parse", "HEAD"), "tree": git("rev-parse", "HEAD^{tree}"), "status": git("status", "--porcelain=v1", "--untracked-files=all")}

before = state()
assert before == {"head": expected_head, "tree": expected_tree, "status": ""}, before
receipt = {
    "status": "RUNNING", "started": stamp(), "cwd": str(root),
    "source_before": before, "plan": str(plan_path),
    "plan_sha256": hashlib.sha256(plan_path.read_bytes()).hexdigest(),
    "plan_variation": "Only cwd/source association substituted to the parent-frozen composed Core; both Go command arrays are unchanged.",
    "environment": {key: env[key] for key in ["PATH", "GOCACHE", "GOMAXPROCS", "GOFLAGS", "GOWORK", "GOTOOLCHAIN", "TMPDIR", "GOTMPDIR"]},
    "go_version": subprocess.check_output(["go", "version"], cwd=root, env=env, text=True).strip(),
    "node_version": subprocess.check_output(["node", "--version"], cwd=root, env=env, text=True).strip(),
    "limits": "Two focused outer-race commands only; no actual TestCore, full suite or generated scenario. GOMAXPROCS=2 and GOFLAGS=-p=1. No overlay, wrapper or buildvcs change.",
    "commands": [],
}

def save():
    (proof / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")

save()
exit_code = 0
for index, command in enumerate(plan["commands"], 1):
    output = proof / f"command-{index}.jsonl"
    errors = proof / f"command-{index}.stderr"
    record = {"argv": command, "started": stamp(), "stdout": str(output), "stderr": str(errors)}
    receipt["commands"].append(record)
    save()
    print(f"Starting focused command {index}: {' '.join(command)}", flush=True)
    with output.open("wb") as out, errors.open("wb") as err:
        result = subprocess.run(command, cwd=root, env=env, stdout=out, stderr=err)
    counts = collections.Counter()
    failures = []
    for line in output.read_text().splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        action = event.get("Action")
        if action not in {"pass", "fail", "skip"}:
            continue
        name = event.get("Test", "")
        kind = "package" if not name else "subtest" if "/" in name else "top_test"
        counts[f"{kind}_{action}"] += 1
        if action == "fail":
            failures.append({"package": event.get("Package"), "test": name})
    record.update({"finished": stamp(), "exit_code": result.returncode, "counts": dict(counts), "failures": failures,
                   "stdout_sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
                   "stderr_sha256": hashlib.sha256(errors.read_bytes()).hexdigest(),
                   "stderr_bytes": errors.stat().st_size})
    save()
    print(f"Focused command {index}: exit={result.returncode}, counts={dict(counts)}", flush=True)
    if result.returncode:
        exit_code = result.returncode
        break

receipt["source_after"] = state()
receipt["finished"] = stamp()
receipt["status"] = "PASS" if exit_code == 0 and receipt["source_after"] == before else "FAIL"
save()
print(f"Final focused status: {receipt['status']}; receipt={proof / 'receipt.json'}", flush=True)
sys.exit(exit_code or (0 if receipt["status"] == "PASS" else 1))
