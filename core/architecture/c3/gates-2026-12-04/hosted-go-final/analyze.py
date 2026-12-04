"""Verify completed hosted Go evidence and source archives without executing Go."""

import collections
import hashlib
import json
import pathlib
import re
import subprocess
import tarfile


HERE = pathlib.Path(__file__).resolve().parent
WORK = HERE.parent.parent
SOURCE = WORK / "core"
LOCAL = "241c1f34df324048ec7111342c13d91d1532831d"
HEAD = "354fd52fb0009d61713da25ec8634e0fa54afbb6"
TREE = "8232099a25b91ea3c01095d78acfceb3dc77d272"
ITEMS = [(47331086748,145034582163,"8248a78a8f6ad542230de75fa3a1d9a3c98d3ec7"),
         (47331076153,145034546457,"39a4b88011a809b7a73e7a3ee876e86d694c4ec3")]


def sha256(raw):
    return hashlib.sha256(raw).hexdigest()


def read_json(path):
    return json.loads(path.read_text())


def git(*args):
    return subprocess.check_output(["git","-C",str(SOURCE),*args])


assert git("rev-parse",LOCAL+"^{tree}").decode().strip() == TREE
tree_files = {}
for entry in git("ls-tree","-r","-z",LOCAL).split(b"\0"):
    if not entry:
        continue
    metadata,path = entry.split(b"\t",1)
    mode,kind,oid = metadata.decode().split()
    assert kind == "blob", (path,kind)
    tree_files[path.decode()] = {"mode":mode,"blob":oid}
reference = WORK / "verification/remaining-core-gates-241c1f3/architecture.findings.txt"
reference_bytes = reference.read_bytes()
reference_lines = reference_bytes.decode().splitlines()
assert len(reference_lines) == 53
(HERE / "reference-architecture.findings.txt").write_bytes(reference_bytes)
artifacts = {x["run_id"]:x for x in read_json(HERE / "artifact-downloads.json")}
results,terminal_sets,all_findings = [],[],[]

for run_id,job_id,checkout in ITEMS:
    meta = read_json(HERE/f"run-{run_id}-completed.json")
    jobs = read_json(HERE/f"jobs-{run_id}-completed.json")["jobs"]
    job = next(x for x in jobs if x["id"] == job_id)
    commit = read_json(HERE/f"commit-{checkout[:7]}.json")
    assert meta["head_sha"] == HEAD and meta["head_commit"]["tree_id"] == TREE
    assert meta["status"] == "completed" and meta["conclusion"] == "failure"
    assert job["status"] == "completed" and job["conclusion"] == "failure"
    assert commit["sha"] == checkout and commit["tree"]["sha"] == TREE
    log_path = HERE/f"job-{job_id}.log"
    log = log_path.read_text()
    log_lines = [re.sub(r"^\S+Z ","",line) for line in log.splitlines()]
    checkout_lines = [log_lines[n+1].strip() for n,line in enumerate(log_lines)
                      if "git log -1 --format=%H" in line]
    assert checkout_lines == [checkout]
    assert "python3 .github/scripts/verify-go.py --race" in log
    assert "go version go1.26.11 linux/amd64" in log
    summary = json.loads(re.search(r"GO_TEST_SUMMARY=(\{[^\n]+\})",log)[1])
    assert summary == {"pass":7304,"fail":1,"skip":9}
    archived = artifacts[run_id]
    artifact = next(x for x in read_json(HERE/f"artifacts-{run_id}.json")["artifacts"]
                    if x["id"] == archived["artifact_id"])
    assert artifact["workflow_run"]["head_sha"] == HEAD
    assert artifact["workflow_run"]["id"] == run_id
    assert artifact["digest"] == "sha256:"+sha256((HERE/archived["zip_file"]).read_bytes())
    for item in archived["extracted"]:
        assert sha256((HERE/item["file"]).read_bytes()) == item["sha256"]

    # Inspect the source tar without extracting or executing any member.
    archive_files = {}
    with tarfile.open(HERE/f"{run_id}-candidate-source.tar.gz","r:gz") as archive:
        assert archive.pax_headers["comment"] == checkout
        for member in archive.getmembers():
            if member.isdir():
                continue
            assert member.name not in archive_files
            if member.issym():
                raw = member.linkname.encode()
                mode = "120000"
            else:
                assert member.isfile(),member.name
                raw = archive.extractfile(member).read()
                mode = "100755" if member.mode & 0o111 else "100644"
            blob = hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
            archive_files[member.name] = {"mode":mode,"blob":blob}
    assert archive_files == tree_files, "Archived source differs from final Git tree"

    raw_path = HERE/f"{run_id}-go-tests.jsonl"
    events = [json.loads(line) for line in raw_path.read_text().splitlines()]
    counts,terminals = collections.Counter(),collections.Counter()
    failures,skips,core_output,package_output = [],[],[],collections.defaultdict(list)
    for event in events:
        action,test,pkg = event["Action"],event.get("Test"),event.get("Package")
        level = "package" if not test else ("subtest" if "/" in test else "top_level")
        if action in ("pass","fail","skip"):
            counts[level,action] += 1
            terminals[pkg,test,action] += 1
        if action == "fail":
            failures.append({"level":level,"package":pkg,"test":test})
        if action == "skip" and test:
            skips.append({"package":pkg,"test":test})
        if action == "output":
            package_output[pkg].append(event["Output"])
            if pkg == "github.com/gorazana/core/testing/archtest" and test == "TestCore":
                core_output.append(event["Output"])
        if action in ("build-fail","build-output"):
            counts["build",action] += 1
    assert all(value == 1 for value in terminals.values())
    assert [x["test"] for x in failures] == ["TestCore",None]
    assert all(x["package"] == "github.com/gorazana/core/testing/archtest" for x in failures)
    totals = {level:{action:counts[level,action] for action in ("pass","fail","skip")}
              for level in ("top_level","subtest","package")}
    assert totals == {"top_level":{"pass":2125,"fail":1,"skip":9},
                      "subtest":{"pass":5179,"fail":0,"skip":0},
                      "package":{"pass":81,"fail":1,"skip":20}}
    output = "".join(event.get("Output","") for event in events)
    assert not re.search(r"WARNING: DATA RACE|signal: killed|panic: test timed out",output)
    assert counts["build","build-fail"] == counts["build","build-output"] == 0
    skipped_packages = [pkg for pkg,test,action in terminals if not test and action == "skip"]
    assert all("[no test files]" in "".join(package_output[pkg]) for pkg in skipped_packages)
    for entry in skips:
        entry["output"] = [event["Output"] for event in events if event.get("Package") == entry["package"]
                           and event.get("Test") == entry["test"] and event["Action"] == "output"]
    core = "".join(core_output)
    findings = re.findall(r"core_test\.go:\d+: ([A-Z]-\d+ .+)",core)
    assert collections.Counter(findings) == collections.Counter(reference_lines)
    rule_counts = dict(sorted(collections.Counter(line.split()[0] for line in findings).items()))
    assert rule_counts == {"A-1":21,"A-3":2,"A-5":26,"A-6":4}
    assert "architecture: 1858 findings, 3087 baseline records, 53 new records (including advisory)" in core
    assert "--- FAIL: TestCore" in core
    (HERE/f"{run_id}-architecture.findings.txt").write_text("\n".join(findings)+"\n")
    (HERE/f"{run_id}-TestCore.output.txt").write_text(core)
    terminal_sets.append(terminals)
    all_findings.append(findings)
    results.append({
        "run_id":run_id,"job_id":job_id,"url":f"https://github.com/gorazana/core/actions/runs/{run_id}/job/{job_id}",
        "checkout":checkout,"tree":TREE,"status":"FAIL","overall_run_conclusion":meta["conclusion"],
        "log_file":log_path.name,"log_sha256":sha256(log_path.read_bytes()),
        "jsonl_file":raw_path.name,"jsonl_sha256":sha256(raw_path.read_bytes()),
        "event_count":len(events),"counts":totals,"ci_summary":summary,
        "failures":failures,"skipped_tests":skips,"no_test_packages":skipped_packages,
        "no_duplicate_terminal_events":True,"build_fail_events":0,"build_output_events":0,
        "race_warnings":0,"killed_or_test_timeout_output":False,
        "architecture":{"new_records":53,"counts":rule_counts,"total_findings":1858,
                        "baseline_records":3087,"exact_local_final_record_multiset_match":True,
                        "records":findings,"f2_records":0},
        "source_archive":{"file":f"{run_id}-candidate-source.tar.gz","pax_commit":checkout,
                          "tracked_files":len(tree_files),"all_blob_content_and_executable_symlink_modes_match_final_git_tree":True},
        "artifact":archived,"vet_step":next(s for s in job["steps"] if s["name"] == "Vet the complete Go suite"),
    })

temp_name_pattern = r"/tmp/(TestHashFilesRefusesMissingAndNonregularSources|TestReadInventoryOnlyReturnsErrorsForUnusableRoots|TestLinkedLockKeepsCheckoutPathWithoutCopyProvenance)[0-9]+/"
def normalize_terminals(items):
    normalized = collections.Counter()
    for (pkg,test,action),count in items.items():
        name = None if test is None else re.sub(temp_name_pattern,r"/tmp/\1<TEMPDIR>/",test)
        normalized[pkg,name,action] += count
    return normalized
assert normalize_terminals(terminal_sets[0]) == normalize_terminals(terminal_sets[1])
terminal_differences = []
for index,(run_id,_,_) in enumerate(ITEMS):
    difference = terminal_sets[index]-terminal_sets[1-index]
    assert sum(difference.values()) == 7
    assert all(action == "pass" for _,_,action in difference)
    terminal_differences.append({"run_id":run_id,"only_in_this_run":[
        {"package":pkg,"test":test,"action":action,"count":count}
        for (pkg,test,action),count in difference.items()
    ]})
assert all_findings[0] == all_findings[1]
source_inputs = []
for path in [".github/workflows/ci.yml",".github/scripts/verify-go.py"]:
    raw = git("show",f"{LOCAL}:{path}")
    target = HERE/"source"/path
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_bytes(raw)
    source_inputs.append({"path":path,"file":str(target.relative_to(HERE)),"sha256":sha256(raw)})
diagnosis = {
    "observed_completed_at_utc":"2026-12-04 12:21:51 UTC",
    "source":{"published_head":HEAD,"local_equivalent":LOCAL,"tree":TREE},
    "jobs":results,
    "terminal_identity_comparison":{
        "raw_terminal_identical":terminal_sets[0] == terminal_sets[1],
        "differences":terminal_differences,
        "equal_after_only_known_tempdir_suffix_normalization":True,
        "normalization_pattern":temp_name_pattern,
        "scope":"Seven passing catalogue subtest names in each run embed generated T.TempDir paths. Exact raw names are retained; only these three explicit test prefixes receive temporary numeric-suffix normalization for this comparison. Counts and outcomes are never normalized."
    },
    "same_exact_architecture_records_between_runs":True,
    "reference_findings":{"file":"reference-architecture.findings.txt","sha256":sha256(reference_bytes),
                          "origin":str(reference)},
    "source_inputs":source_inputs,"go_or_tests_executed_by_diagnosis":False,
    "scope":"Two distinct complete hosted race-suite executions. Each fails solely on the exact prior 53 enforced TestCore A findings. Counts are per run and must not be summed as one suite or counted as new local runs. Skipped tests and downstream vet remain unaccepted.",
}
(HERE/"diagnosis.json").write_text(json.dumps(diagnosis,indent=2)+"\n")
print(json.dumps({"source":diagnosis["source"],"runs":[{
    "run":x["run_id"],"counts":x["counts"],"source_files_verified":x["source_archive"]["tracked_files"],
    "residuals":x["architecture"]["counts"],"unrelated_failures":0
} for x in results]},indent=2))
