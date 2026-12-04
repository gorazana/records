#!/usr/bin/env python3
"""Verify the C3 gate follow-up without executing any product code or Go tool."""
from __future__ import annotations

import argparse
from collections import Counter
import gzip
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote
import zipfile


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git(directory: Path, *arguments: str) -> str:
    return subprocess.check_output(
        ["git", "-C", str(directory), *arguments], text=True
    ).strip()


def json_stream(data: bytes) -> list[dict]:
    text = data.decode()
    decoder = json.JSONDecoder()
    values = []
    position = 0
    while position < len(text):
        while position < len(text) and text[position].isspace():
            position += 1
        if position == len(text):
            break
        value, position = decoder.raw_decode(text, position)
        values.append(value)
    return values


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workspace", type=Path, required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    workspace = args.workspace.resolve()
    repository = workspace / "records"
    packet = repository / "core/architecture/c3/gates-2026-12-04"
    index = json.loads((packet / "artifact-index.json").read_text())
    by_artifact = {entry["artifact"]: entry for entry in index}
    assert len(by_artifact) == len(index), "Duplicate artifact identity"

    raw_by_artifact = {}
    gzip_count = 0
    original_count = 0
    historical_snapshots = []
    for entry in index:
        name = entry["artifact"]
        data = (packet / name).read_bytes()
        assert len(data) == entry["stored_bytes"], name
        assert digest(data) == entry["stored_sha256"], name
        if entry["compression"] == "gzip-level9-mtime0-no-filename":
            assert data[:4] == b"\x1f\x8b\x08\x00", name
            assert data[4:8] == b"\x00\x00\x00\x00", name
            raw = gzip.decompress(data)
            stream = io.BytesIO()
            with gzip.GzipFile(
                filename="", fileobj=stream, mode="wb", compresslevel=9, mtime=0
            ) as compressed:
                compressed.write(raw)
            assert stream.getvalue() == data, name
            gzip_count += 1
        else:
            assert entry["compression"] == "none", name
            raw = data
        assert len(raw) == entry["raw_bytes"], name
        assert digest(raw) == entry["raw_sha256"], name
        original = workspace / entry["source"]
        current_original = original.read_bytes()
        if current_original == raw:
            original_count += 1
        else:
            snapshot = entry["historical_snapshot"]
            later = by_artifact[snapshot["later_artifact"]]
            assert later["source"] == entry["source"]
            assert digest(current_original) == later["raw_sha256"]
            assert snapshot["captured_sha256"] == digest(raw)
            historical_snapshots.append({
                "artifact": name, "captured_sha256": digest(raw),
                "later_artifact": snapshot["later_artifact"],
                "scope": snapshot["scope"],
            })
        raw_by_artifact[name] = raw

    def raw_named(name: str) -> bytes:
        return raw_by_artifact[name if name in raw_by_artifact else name + ".gz"]

    manifest_results = []
    for path in sorted(packet.rglob("files.sha256.json")):
        manifest = json.loads(path.read_text())
        if isinstance(manifest, list):
            manifest = {entry["file"]: entry for entry in manifest}
        prefix = path.parent.relative_to(packet).as_posix()
        for name, expected in manifest.items():
            raw = raw_named(prefix + "/" + name)
            assert len(raw) == expected["bytes"], (prefix, name)
            assert digest(raw) == expected["sha256"], (prefix, name)
        manifest_results.append({"path": str(path.relative_to(packet)), "files": len(manifest)})

    json_files = 0
    stream_results = []
    for path in sorted(packet.rglob("*.json")):
        if path.name == "integrity.json":
            continue
        json.loads(path.read_text())
        json_files += 1
    for name, raw in sorted(raw_by_artifact.items()):
        if "/govulncheck" in name and name.endswith(".json.gz"):
            values = json_stream(raw)
            counts = Counter(key for value in values for key in value)
            stream_results.append({"artifact": name, "messages": dict(counts), "bytes": len(raw)})

    zipped_reports = []
    for prefix in ("hosted-vulnerability", "hosted-vulnerability-final"):
        reports = {
            digest(raw): name
            for name, raw in raw_by_artifact.items()
            if name.startswith(prefix + "/govulncheck-") and name.endswith(".json.gz")
        }
        for path in sorted((packet / prefix).glob("artifact-*.zip")):
            with zipfile.ZipFile(path) as archive:
                names = archive.namelist()
                assert len(names) == 1, names
                report = archive.read(names[0])
                assert digest(report) in reports, str(path)
                zipped_reports.append({
                    "zip": str(path.relative_to(packet)),
                    "report": reports[digest(report)],
                    "report_bytes": len(report),
                    "report_sha256": digest(report),
                })

    hosted_go_counts = []
    hosted_go_zip_members = []
    hosted_go = packet / "hosted-go-final"
    if hosted_go.exists():
        hosted_raw_hashes = {
            digest(raw): name for name, raw in raw_by_artifact.items()
            if name.startswith("hosted-go-final/")
        }
        for path in sorted(hosted_go.glob("artifact-*.zip")):
            with zipfile.ZipFile(path) as archive:
                assert sorted(archive.namelist()) == ["candidate-source.tar.gz", "go-tests.jsonl"]
                for name in archive.namelist():
                    data = archive.read(name)
                    assert digest(data) in hosted_raw_hashes, (path, name)
                    hosted_go_zip_members.append({
                        "zip": str(path.relative_to(packet)),
                        "member": name,
                        "archived_file": hosted_raw_hashes[digest(data)],
                        "sha256": digest(data),
                    })
        for path in sorted(hosted_go.glob("*-go-tests.jsonl.gz")):
            raw = gzip.decompress(path.read_bytes())
            counts = Counter()
            terminal_keys = set()
            failed_tests = []
            failed_packages = []
            for line in raw.splitlines():
                event = json.loads(line)
                action = event["Action"]
                assert action not in ("build-fail", "build-output"), str(path)
                if action not in ("pass", "fail", "skip"):
                    continue
                package, test = event.get("Package", ""), event.get("Test", "")
                key = (package, test)
                assert key not in terminal_keys, (path, key)
                terminal_keys.add(key)
                prefix = "package_" if not test else "sub_" if "/" in test else "top_"
                counts[prefix + action] += 1
                if action == "fail":
                    (failed_tests if test else failed_packages).append(test or package)
            assert counts == {
                "top_pass": 2125, "sub_pass": 5179, "top_fail": 1,
                "top_skip": 9, "package_pass": 81, "package_fail": 1,
                "package_skip": 20,
            }, counts
            assert failed_tests == ["TestCore"], failed_tests
            assert failed_packages == ["github.com/gorazana/core/testing/archtest"], failed_packages
            assert b"WARNING: DATA RACE" not in raw and b"signal: killed" not in raw
            hosted_go_counts.append({
                "artifact": str(path.relative_to(packet)), "counts": dict(counts),
                "only_failed_test": "TestCore", "duplicate_terminal_keys": 0,
            })
        assert len(hosted_go_counts) == 2

    source_map = json.loads((packet / "source-map.json").read_text())
    mappings = []
    for entry in (
        source_map["completed_local_gates"],
        source_map["completed_correction_gates"],
        *source_map["reviewed_corrections"],
    ):
        commit = entry.get("local", entry.get("authored"))
        actual_tree = git(workspace / "core", "rev-parse", commit + "^{tree}")
        assert actual_tree == entry["tree"], commit
        mappings.append({"commit": commit, "tree": actual_tree})
    previous = source_map["previous_records_checkpoint"]
    assert git(repository, "rev-parse", previous["local"] + "^{tree}") == previous["tree"]
    assert git(repository, "diff", previous["local"], "--", "core/architecture/c3/continuation-2026-12-04") == ""

    final_source_files = 0
    final_source_root = packet / "hosted-vulnerability-final/source"
    for path in sorted(final_source_root.rglob("*")):
        if path.is_file():
            source_path = path.relative_to(final_source_root).as_posix()
            expected = subprocess.check_output([
                "git", "-C", str(workspace / "core"), "show",
                source_map["completed_correction_gates"]["local"] + ":" + source_path,
            ])
            assert path.read_bytes() == expected, source_path
            final_source_files += 1

    architecture_counts = []
    for source in ("3662d70", "241c1f3"):
        log = raw_named(f"gates-{source}/architecture.stdout.log").decode()
        counts = Counter()
        for action, name in re.findall(r"^\s*--- (PASS|FAIL|SKIP): (\S+)", log, re.M):
            counts[("sub_" if "/" in name else "top_") + action.lower()] += 1
        assert counts == {"top_pass": 195, "sub_pass": 764, "top_fail": 1}, counts
        assert "signal: killed" not in log and "panic: test timed out" not in log
        architecture_counts.append({"source": source, "counts": dict(counts)})
    comparison = json.loads((packet / "gates-241c1f3/architecture.comparison.json").read_text())
    assert comparison["previous_a_record_count"] == comparison["actual_record_count"] == 53
    assert comparison["exact_raw_record_multiset_equal"] is True
    assert comparison["raw_added"] == comparison["raw_removed"] == []

    links = []
    for path in (packet / "README.md", repository / "README.md", repository / "core/README.md"):
        for target in re.findall(r"\[[^\]]*\]\(([^)\s]+)\)", path.read_text()):
            if target.startswith(("https:", "http:", "mailto:", "#")):
                continue
            target = unquote(target.split("#", 1)[0])
            assert (path.parent / target).exists(), (str(path), target)
            links.append({"document": str(path.relative_to(repository)), "target": target})

    result = {
        "status": "PASS",
        "scope": "Artifact and metadata integrity only; no Go, build, scanner, product tests or remote writes were executed by this verification.",
        "artifact_index_entries": len(index),
        "original_files_byte_matched": original_count,
        "historical_snapshots_retained_after_source_path_update": historical_snapshots,
        "raw_input_bytes": sum(entry["raw_bytes"] for entry in index),
        "stored_input_bytes": sum(entry["stored_bytes"] for entry in index),
        "deterministic_gzip_files": gzip_count,
        "input_manifest_verifications": manifest_results,
        "parsed_single_json_files": json_files,
        "parsed_scanner_streams": stream_results,
        "scanner_scope_limit": "Parsing a partial stream does not establish completed analysis. Only separately verified successful hosted executions establish policy acceptance.",
        "zip_report_byte_matches": zipped_reports,
        "final_hosted_go_zip_members_byte_matched": hosted_go_zip_members,
        "final_hosted_go_per_run_recounts": hosted_go_counts,
        "local_source_tree_checks": mappings,
        "final_hosted_source_files_match_local_commit": final_source_files,
        "architecture_verbose_recounts": architecture_counts,
        "correction_exact_53_record_comparison": "PASS",
        "current_narrative_local_links": len(links),
        "prior_checkpoint_directory_unchanged_from": previous["local"],
        "checksum_scope": "checksums.sha256 covers every packet file except itself; raw copied inputs remain byte-preserved.",
    }
    if args.write:
        (packet / "integrity.json").write_text(json.dumps(result, indent=2) + "\n")
        entries = [
            digest(path.read_bytes()) + "  " + path.relative_to(packet).as_posix()
            for path in sorted(packet.rglob("*"))
            if path.is_file() and path.name != "checksums.sha256"
        ]
        (packet / "checksums.sha256").write_text("\n".join(entries) + "\n")
        result["checksum_entries"] = len(entries)
        result["checksums_sha256"] = digest((packet / "checksums.sha256").read_bytes())
    else:
        for line in (packet / "checksums.sha256").read_text().splitlines():
            expected, name = line.split("  ", 1)
            assert digest((packet / name).read_bytes()) == expected, name
        result["checksum_verification"] = "PASS"
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
