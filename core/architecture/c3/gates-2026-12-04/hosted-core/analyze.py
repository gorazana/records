"""Normalize the preserved, completed hosted Core failures without running Go."""

import collections
import hashlib
import json
import pathlib
import re
import subprocess


HERE = pathlib.Path(__file__).resolve().parent
WORK = HERE.parent.parent
SOURCE = WORK / "core"
LOCAL_HEAD = "13b28a5b61a332652736faaf63c460015fff2f03"
HOSTED_HEAD = "b68fc21aa0bc5706ac7540b3c0660c42162d6e4c"
TREE = "fb539154edf8440affca7214fceddb833c7583f1"
RUN_MERGES = {
    47325714854: "4d07807c2bb286d7944317867354bc2d46befb9b",
    47325706128: "f4af7973d0257a0b64a354f9f6172e4108fde0a5",
}


def read_json(path):
    return json.loads(path.read_text())


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def git(*args):
    return subprocess.check_output(["git", "-C", str(SOURCE), *args])


def plain_lines(raw):
    return [
        re.sub(r"^\d{4}-\d\d-\d\dT\S+Z ", "", line)
        for line in raw.splitlines()
    ]


def ts_diagnostics(raw):
    pattern = r"((?:core/)?resources/js/[^\s(]+)\((\d+),(\d+)\): error (TS\d+): (.*)"
    return sorted(
        {
            (path.removeprefix("core/"), int(line), int(column), code, message)
            for path, line, column, code, message in re.findall(pattern, raw)
        }
    )


def architecture_findings(raw):
    pattern = r"core_test\.go:15: ([A-Z]-\d+) ([^:\s]+):(\d+) \[([^]]+)\] (.*)"
    return [
        {
            "rule": rule,
            "path": path,
            "line": int(line),
            "symbol": symbol,
            "detail": detail,
        }
        for rule, path, line, symbol, detail in re.findall(pattern, raw)
    ]


def finding_key(finding):
    return tuple(finding[key] for key in ("rule", "path", "symbol", "detail"))


assert git("rev-parse", LOCAL_HEAD + "^{tree}").decode().strip() == TREE
local_log = WORK / "verification/independent-generated-13b28a5/generated.log"
local_ts = ts_diagnostics(local_log.read_text())
assert len(local_ts) == 33
old_ledger = read_json(WORK / "verification/architecture-a853142-a-f-audit.json")
retained = [
    item
    for item in old_ledger["findings"]
    if item["disposition"] == "retained_pending_owner_design_or_ruling"
]
retained_keys = {finding_key(item) for item in retained}
assert len(retained_keys) == 53

results = []
all_arch = []
package_count = 0
for run, merge_sha in RUN_MERGES.items():
    meta = read_json(HERE / f"run-{run}.json")
    jobs = read_json(HERE / f"jobs-{run}.json")["jobs"]
    merge = read_json(HERE / f"merge-{merge_sha[:7]}.json")
    assert meta["status"] == "completed" and meta["conclusion"] == "failure"
    assert meta["head_sha"] == HOSTED_HEAD
    assert merge["sha"] == merge_sha and merge["tree"]["sha"] == TREE
    assert HOSTED_HEAD in [parent["sha"] for parent in merge["parents"]]
    job_results = []
    for job in jobs:
        entry = {
            "id": job["id"],
            "name": job["name"],
            "status": job["status"],
            "conclusion": job["conclusion"],
            "url": f"https://github.com/gorazana/core/actions/runs/{run}/job/{job['id']}",
            "steps": job["steps"],
        }
        assert job["status"] == "completed"
        if job["conclusion"] != "failure":
            entry["evidence_scope"] = "GitHub job API only; successful/skipped log not fetched"
            job_results.append(entry)
            continue
        path = HERE / f"job-{job['id']}.log"
        raw_bytes = path.read_bytes()
        raw = raw_bytes.decode()
        lines = plain_lines(raw)
        checkout_values = []
        checkout_repository = None
        for index, line in enumerate(lines):
            repository = re.search(r"Syncing repository: (\S+)", line)
            if repository:
                checkout_repository = repository.group(1)
            if "git log -1 --format=%H" in line:
                checkout_values.append({"repository":checkout_repository,"commit":lines[index + 1].strip()})
        core_checkouts = [item["commit"] for item in checkout_values if item["repository"] == "gorazana/core"]
        assert core_checkouts == [merge_sha], (job["id"], checkout_values)
        entry.update(
            log_file=path.name,
            log_sha256=digest(raw_bytes),
            log_bytes=len(raw_bytes),
            checkout_commit=merge_sha,
            checkout_tree=TREE,
            checkout_tree_source=f"merge-{merge_sha[:7]}.json",
            action_checkouts=checkout_values,
            failed_steps=[step for step in job["steps"] if step["conclusion"] == "failure"],
        )
        if job["name"] in ("architecture", "go"):
            findings = architecture_findings(raw)
            counts = dict(sorted(collections.Counter(item["rule"] for item in findings).items()))
            assert counts == {"A-1": 21, "A-3": 2, "A-5": 26, "A-6": 4, "F-2": 1}, counts
            a_keys = {finding_key(item) for item in findings if item["rule"].startswith("A-")}
            assert a_keys == retained_keys
            summary = re.findall(r"core_test\.go:15: architecture: (\d+) findings, (\d+) baseline records, (\d+) new records \(including advisory\)", raw)
            assert summary == [("1859", "3087", "54")]
            entry.update(architecture_findings=findings, new_records_by_rule=counts,
                         architecture_summary={"findings":1859,"baseline_records":3087,"new_records":54},
                         a_findings_equal_prior_53_ledger_ignoring_line_numbers=True)
            all_arch.append(findings)
            entry["named_test_failures"] = re.findall(r"--- FAIL: (\S+) \(", raw)
            if job["name"] == "go":
                assert entry["named_test_failures"] == [
                    "TestRemoveAndMoveRefuseALockChangedWhilePlanning/prune",
                    "TestRemoveAndMoveRefuseALockChangedWhilePlanning",
                    "TestCore",
                ]
                entry["prune_assertion"] = [line for line in lines if "move_add_test.go:285:" in line]
                assert len(entry["prune_assertion"]) == 1
                entry["failed_packages"] = re.findall(r"^FAIL\s+(github\.com/gorazana/core/\S+)\s", "\n".join(lines), re.M)
                assert entry["failed_packages"] == ["github.com/gorazana/core/console/moduletools/moduleops", "github.com/gorazana/core/testing/archtest"]
                entry["data_race_warning_count"] = raw.count("WARNING: DATA RACE")
                entry["killed_or_test_timeout"] = bool(re.search(r"signal: killed|panic: test timed out", raw))
        elif job["name"] == "staticcheck":
            diagnostics = re.findall(r"(testbench/[^:\s]+\.go):(\d+):(\d+): (.+ \(ST1005\))", raw)
            assert [(p,int(l),int(c)) for p,l,c,_ in diagnostics] == [
                ("testbench/selected_checkout.go",60,14),
                ("testbench/source_selection.go",38,21),
                ("testbench/source_selection.go",53,21),
            ]
            entry["diagnostics"] = diagnostics
            entry["source_correction"] = "7909e2f5370c4e848eb35191198f610ba94265b4 (separate later local concern; not tested by this run)"
        elif job["name"].startswith("Linux packages ("):
            diagnostics = ts_diagnostics(raw)
            assert diagnostics == local_ts, job["id"]
            package_count += 1
            entry.update(typescript_diagnostics=diagnostics,
                         typescript_count=len(diagnostics),
                         typescript_codes=dict(sorted(collections.Counter(item[3] for item in diagnostics).items())),
                         equals_local_generated_33=True,
                         classification="A4 Help client/Go DTO migration mismatch, before substantive companion acceptance",
                         observed_failure_lines=[line for line in lines if "gorazana: npm run build" in line or "subprocess.CalledProcessError:" in line])
        else:
            raise AssertionError((job["id"], job["name"]))
        job_results.append(entry)
    results.append({
        "id":run,"url":meta["html_url"],"status":meta["status"],"conclusion":meta["conclusion"],
        "head":HOSTED_HEAD,"head_tree":TREE,"event":meta["event"],"run_attempt":meta["run_attempt"],
        "checkout_commit":merge_sha,"checkout_tree":TREE,"parents":[item["sha"] for item in merge["parents"]],
        "jobs":job_results,
    })

assert len(all_arch) == 4 and all(items == all_arch[0] for items in all_arch)
assert package_count == 10
source_paths = [
    ".github/workflows/ci.yml", ".github/scripts/verify-go.py",
    ".github/scripts/verify-independent-packages.py", ".github/scripts/verify-profiles.sh",
    ".github/scripts/verify-real-packages.sh", ".github/scripts/verify-ui-contract.sh",
    "testbench/selected_checkout.go", "testbench/source_selection.go",
    "console/moduletools/moduleops/prune.go", "console/moduletools/moduleops/move_add_test.go",
    "testing/archtest/core_test.go", "testing/archtest/doc.go", "testing/archtest/rules_layers.go",
]
source_references = []
for path in source_paths:
    data = git("show", f"{LOCAL_HEAD}:{path}")
    source_references.append({"path":path,"local_equivalent_commit":LOCAL_HEAD,
                              "git_blob":git("rev-parse", f"{LOCAL_HEAD}:{path}").decode().strip(),
                              "sha256":digest(data)})
diagnosis = {
    "repository":"gorazana/core","head":HOSTED_HEAD,"tree":TREE,
    "local_source_equivalent":LOCAL_HEAD,"runs":results,
    "read_only_remote":True,"go_or_type_loads_performed":False,
    "successful_or_skipped_logs_fetched":False,"failed_logs_preserved":16,
    "local_typescript_reference":{"path":str(local_log),"sha256":digest(local_log.read_bytes()),"diagnostics":local_ts},
    "architecture":{"all_four_reports_identical":True,"new_records":54,"a_ledger_match":53,
                    "new_record_counts":{"A-1":21,"A-3":2,"A-5":26,"A-6":4,"F-2":1},
                    "prior_ledger":str(WORK / "verification/architecture-a853142-a-f-audit.json")},
    "all_ten_package_jobs_match_local_33":True,
    "source_references":source_references,
    "scope":"These historical jobs do not test subsequent Prune, capitalization or file-consolidation fixes. Successful job conclusions are API evidence, not independently downloaded log evidence.",
}
(HERE / "diagnosis.json").write_text(json.dumps(diagnosis,indent=2)+"\n")
(HERE / "architecture-findings.txt").write_text("\n".join(
    f"{item['rule']} {item['path']}:{item['line']} [{item['symbol']}] {item['detail']}"
    for item in all_arch[0]
)+"\n")
print(json.dumps({"failed_job_logs":16,"matching_architecture_reports":4,"new_architecture_records":54,
                  "prior_A_ledger_match":53,"matching_package_jobs":10,"typescript_diagnostics_each":33,
                  "source_tree":TREE,"go_invoked":False},indent=2))
