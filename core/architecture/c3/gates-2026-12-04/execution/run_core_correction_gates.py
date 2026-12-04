#!/usr/bin/env python3
"""Verify only the composed F-2 and ST1005 corrections at a required immutable Core."""
import argparse
from collections import Counter
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import signal
import sys

HERE = Path(__file__).resolve().parent
SHARED = HERE / "run_remaining_core_gates.py"
SHARED_SHA256 = "85f59ad0a81a26ff782598879e396b056cf380d098d54f28d02669b06bea3b95"
PRIOR = HERE / "remaining-core-gates-3662d70"


def load_shared():
    if hashlib.sha256(SHARED.read_bytes()).hexdigest() != SHARED_SHA256:
        raise RuntimeError("Reviewed shared harness changed")
    spec = importlib.util.spec_from_file_location("core_gate_harness", SHARED)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def record_parts(line):
    match = re.fullmatch(r"([A-H]-\d+) (.+):(\d+) \[([^]]+)\] (.+)", line)
    if match is None:
        raise RuntimeError("Unrecognized architecture record: " + line)
    rule, path, number, key, message = match.groups()
    return {"rule": rule, "path": path, "line": int(number), "key": key, "message": message,
            "record": line,
            "without_line": f"{rule} {path} [{key}] {message}"}


def compare_architecture(runner, gate):
    text = Path(gate["stdout"]["path"]).read_text()
    begin = re.search(r"^=== RUN   TestCore$", text, re.MULTILINE)
    end = re.search(r"^--- (PASS|FAIL): TestCore \(", text, re.MULTILINE)
    if begin is None or end is None or end.start() <= begin.end():
        raise RuntimeError("TestCore did not emit a complete result; cannot compare residual findings")
    block = text[begin.end():end.start()]
    lines = []
    for line in block.splitlines():
        match = re.match(r"\s+core_test\.go:\d+: ([A-H]-\d+ .+)", line)
        if match:
            lines.append(match.group(1))
    current = [record_parts(line) for line in lines]
    previous = [record_parts(line) for line in
                (PRIOR / "architecture.findings.txt").read_text().splitlines()
                if line.startswith("A-")]
    old_raw, new_raw = Counter(x["record"] for x in previous), Counter(x["record"] for x in current)
    old_identity = Counter(x["without_line"] for x in previous)
    new_identity = Counter(x["without_line"] for x in current)
    comparison = {
        "source": runner.args.expected_sha, "tree": runner.args.expected_tree,
        "previous_source": "3662d70aa228a3dc4133f27775d562ffae4d4626",
        "previous_findings_file": runner_module.digest(PRIOR / "architecture.findings.txt"),
        "previous_a_record_count": len(previous), "actual_record_count": len(current),
        "actual_by_rule": dict(Counter(x["rule"] for x in current)),
        "exact_raw_record_multiset_equal": old_raw == new_raw,
        "record_identity_excluding_line_equal": old_identity == new_identity,
        "raw_added": list((new_raw-old_raw).elements()),
        "raw_removed": list((old_raw-new_raw).elements()),
        "identity_added": list((new_identity-old_identity).elements()),
        "identity_removed": list((old_identity-new_identity).elements()),
        "current_records": current,
        "scope": "Comparison of actual complete TestCore output against the previous A-rule set; "
                 "line-only changes are disclosed, not silently treated as exact raw equality."
    }
    (runner.output / "architecture.findings.txt").write_text("\n".join(lines) + "\n")
    runner_module.save_json(runner.output / "architecture.comparison.json", comparison)
    runner.receipt["architecture_record_comparison"] = comparison
    runner.save()
    return comparison


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--expected-sha", required=True)
    parser.add_argument("--expected-tree", required=True)
    parser.add_argument("--execute", action="store_true")
    args = parser.parse_args()
    if not args.execute or not all(re.fullmatch("[0-9a-f]{40}", value)
                                   for value in [args.expected_sha, args.expected_tree]):
        parser.error("Require --execute after a Go-slot grant and full expected SHA/tree IDs")
    def interrupt(signum, frame):
        raise KeyboardInterrupt
    signal.signal(signal.SIGTERM, interrupt)
    global runner_module
    runner_module = load_shared()
    runner = None
    fatal = None
    try:
        previous = json.loads((PRIOR / "receipt.json").read_text())
        analyzer = previous["analyzers"]["staticcheck"]
        if analyzer["version"] != "v0.8.2" or analyzer["module"] != "honnef.co/go/tools":
            raise RuntimeError("Incorrect prior analyzer provenance")
        for artifact in [analyzer, analyzer["version_report"], analyzer["build_information"],
                         previous["tools"]["go"], previous["tools"]["gofmt"]]:
            if runner_module.digest(artifact["path"])["sha256"] != artifact["sha256"]:
                raise RuntimeError("Verified tool/provenance artifact changed: " + artifact["path"])
        runner = runner_module.Runner(args)
        runner.receipt.update({
            "driver": runner_module.digest(__file__),
            "scope": "Complete non-race architecture and exact staticcheck only, after F-2 and "
                     "ST1005 corrections. No unrelated passed gate or vulnerability retry.",
            "reused_tool_provenance": {"staticcheck": analyzer,
                "go": previous["tools"]["go"], "gofmt": previous["tools"]["gofmt"],
                "receipt": runner_module.digest(PRIOR / "receipt.json")},
        })
        runner.save()
        architecture = runner.run("architecture", ["go", "test", "-count=1", "-v",
            "./testing/archtest/..."], extra={"GOGC": "10", "GOMEMLIMIT": "900MiB"})
        try:
            comparison = compare_architecture(runner, architecture)
            print("ARCHITECTURE RESIDUAL: " + json.dumps({
                "count": comparison["actual_record_count"],
                "rules": comparison["actual_by_rule"],
                "same_identity_except_line": comparison["record_identity_excluding_line_equal"]
            }), flush=True)
        except Exception as error:
            runner.receipt["architecture_comparison_error"] = str(error)
            runner.save()
        runner.run("staticcheck", [analyzer["path"], "./..."],
                   extra={"GOGC": "10", "GOMEMLIMIT": "900MiB"})
    except (Exception, KeyboardInterrupt) as error:
        fatal = type(error).__name__ + ": " + str(error)
        print("CORRECTION DRIVER STOPPED: " + fatal, file=sys.stderr, flush=True)
    finally:
        if runner is not None:
            runner.receipt["source_after"] = runner_module.source_state()
            runner.receipt["finished_utc"] = runner_module.stamp()
            if fatal:
                runner.receipt["fatal_error"] = fatal
            failed = any(item["status"] != "PASS" for item in runner.receipt["commands"])
            runner.receipt["status"] = "FAIL" if fatal or failed else "PASS"
            runner.save()
            print("FINAL " + runner.receipt["status"] + ": " +
                  str(runner.output / "receipt.json"), flush=True)
    return 1 if fatal or runner is None or runner.receipt["status"] != "PASS" else 0


if __name__ == "__main__":
    sys.exit(main())
