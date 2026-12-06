#!/usr/bin/env python3
"""Run the real owner helper against a closed, stateful fake gh on hosted CI.

The helper is copied unchanged. No testing switch is added to production code.
The fake executable never invokes gh, Git, HTTP or a network library. Unknown
commands fail closed. All simulated repository changes live in temporary JSON.
"""

import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest


JOBS = {
    "core": [
        "go", "architecture",
        *[f"Resolve Step-5 Go cohort ({repo})" for repo in ("defender", "tenancy", "native", "ui-react")],
        "Real PostgreSQL and shared-lock race", "staticcheck", "govulncheck",
        *[f"Linux packages ({name})" for name in ("generated", "defender-signin", "fakeauth-tenancy", "lifecycle", "profiles")],
        "windows", "ui_contract",
        *[f"cli_acceptance / cli ({runner}, {manager})" for runner in ("ubuntu-24.04", "windows-latest") for manager in ("npm", "pnpm")],
        "cli_acceptance / native", "cli_acceptance / Windows Native task cancellation",
    ],
    "defender": ["testbench (landlord)", "testbench (tenancy)", "windows"],
    "tenancy": ["testbench (defender)", "testbench (fakeauth)", "windows"],
    "native": [
        "verify", "windows", "package_linux / linux / amd64 / npm",
        "package_windows / windows / amd64 / npm", "package_darwin / darwin / arm64 / pnpm",
        "package_android / android / arm64 / npm", "package_ios / ios / arm64 / pnpm",
    ],
    "ui-react": ["kit", "renderers", "installation"],
}
TAGS = {"core": "v0.8.1", "defender": "v0.5.0", "tenancy": "v0.5.0", "native": "v0.4.0", "ui-react": "v0.2.0"}
DRIFT = "f" * 40


def digest(value):
    return hashlib.sha1(value.encode()).hexdigest()


def job_rows(repo, tag_result):
    rows = []
    for name in JOBS[repo] + ([] if repo == "ui-react" else ["tag_minor_release"]):
        skipped = name == "tag_minor_release" and tag_result == "skipped"
        runner = "windows-latest" if "windows" in name.lower() else "macos-15" if "darwin" in name or "ios" in name else "ubuntu-24.04"
        rows.append({
            "name": name, "status": "completed", "conclusion": "skipped" if skipped else "success",
            "runner_name": None if skipped else "GitHub Actions 123456",
            "runner_group_name": None if skipped else "GitHub Actions", "labels": [runner],
            "steps": ([{"name": "Verify linked publication provenance on Windows", "status": "completed", "conclusion": "success"}]
                      if repo == "core" and name == "windows" else []),
        })
    return rows


def run_value(repo, sha, branch, source=True, release=False):
    return {
        "repository": {"full_name": "gorazana/" + repo}, "head_sha": sha,
        "head_branch": branch, "workflow_id": 10, "path": ".github/workflows/ci.yml",
        "event": "push" if repo == "ui-react" else "workflow_dispatch",
        "status": "completed" if source else "in_progress", "conclusion": "success" if source else None,
        "repo": repo, "release": release, "source": source,
    }


def initial_state(config, scenario):
    main = {repo: config[repo.upper() + "_OLD"] for repo in ("core", "defender", "tenancy", "native")}
    main["ui-react"] = config["UI_HEAD"]
    state = {"config": config, "scenario": scenario, "main": main, "prs": {}, "commits": {},
             "runs": {}, "tags": {"core/v0.8.0": config["CORE_OLD"]}, "next_run": 900000}
    for label, repo in (("CORE_FIX", "core"), ("CORE_META", "core"), ("DEFENDER", "defender"), ("TENANCY", "tenancy"), ("NATIVE", "native")):
        head, number, branch = config[label + "_HEAD"], config[label + "_PR"], "reviewed/" + label.lower()
        state["prs"][repo + "#" + number] = {"head": head, "branch": branch, "draft": True, "merged": False}
        tree = config["CORE_META_TREE"] if label == "CORE_META" else digest("tree:" + head)
        state["commits"][head] = {"sha": head, "tree": {"sha": tree}, "parents": []}
        state["runs"][config[label + "_RUN"]] = run_value(repo, head, branch)
    state["runs"][config["UI_RUN"]] = run_value("ui-react", config["UI_HEAD"], "main")
    if scenario == "existing_tag":
        state["tags"]["core/v0.8.1"] = config["CORE_OLD"]
    elif scenario == "main_drift":
        state["main"]["defender"] = DRIFT
    elif scenario == "head_drift":
        state["prs"]["tenancy#" + config["TENANCY_PR"]]["head"] = DRIFT
    elif scenario == "source_failure":
        state["runs"][config["TENANCY_RUN"]]["conclusion"] = "failure"
    return state


def fake_gh():
    state_path = Path(os.environ["MOCK_STATE_FILE"])
    state = json.loads(state_path.read_text())
    config, scenario = state["config"], state["scenario"]
    args = sys.argv[1:]

    def event(kind, **fields):
        with open(os.environ["MOCK_EVENTS_FILE"], "a", encoding="utf-8") as stream:
            stream.write(json.dumps({"kind": kind, **fields}) + "\n")

    def save():
        state_path.write_text(json.dumps(state))

    def option(flag):
        return args[args.index(flag) + 1]

    def fail(message):
        raise AssertionError("fake gh: " + message)

    if args[:2] == ["pr", "ready"]:
        repo, number = option("--repo").removeprefix("gorazana/"), args[2]
        state["prs"][repo + "#" + number]["draft"] = False
        event("ready", repo=repo, number=number)
        save()
        return 0
    if args[:2] == ["pr", "merge"]:
        repo, number = option("--repo").removeprefix("gorazana/"), args[2]
        pr = state["prs"][repo + "#" + number]
        assert "--merge" in args and "--admin" not in args and "--auto" not in args
        assert option("--match-head-commit") == pr["head"] and not pr["draft"]
        if repo != "core":
            assert "[release:next-minor]" in option("--subject")
        before, head = state["main"][repo], pr["head"]
        sha = digest("merge:" + repo + ":" + before + ":" + head)
        tree = state["commits"][head]["tree"]["sha"]
        if scenario == "merge_tree_drift" and repo == "core":
            tree = DRIFT
        state["commits"][sha] = {"sha": sha, "tree": {"sha": tree}, "parents": [{"sha": before}, {"sha": head}]}
        state["main"][repo] = sha
        pr.update(merged=True, merge_commit_sha=sha)
        event("merge", repo=repo, number=number, sha=sha)
        save()
        return 0
    if args[:2] == ["run", "watch"]:
        run = state["runs"][args[2]]
        repo = run["repo"]
        assert option("--repo") == "gorazana/" + repo and "--exit-status" in args
        failed = scenario == "core_ci_failure" and repo == "core" or scenario == "release_failure" and repo == "defender"
        run.update(status="completed", conclusion="failure" if failed else "success")
        event("watch", repo=repo, run=args[2], conclusion=run["conclusion"])
        if run["release"] and not failed:
            state["tags"][repo + "/" + TAGS[repo]] = run["head_sha"]
            event("automatic_tag", repo=repo, tag=TAGS[repo], sha=run["head_sha"])
        save()
        return int(failed)
    if not args or args[0] != "api":
        fail("unknown command " + repr(args))

    method, include, query, path, fields = "GET", False, None, None, {}
    i = 1
    while i < len(args):
        arg = args[i]
        if arg in ("--hostname", "-H", "--method", "-X", "--jq", "-f", "-F"):
            value = args[i + 1]
            if arg in ("--method", "-X"):
                method = value
            elif arg == "--jq":
                query = value
            elif arg in ("-f", "-F"):
                key, val = value.split("=", 1)
                fields[key] = json.loads(val) if arg == "-F" and val in ("true", "false") else val
            elif arg == "--hostname":
                assert value == "github.com"
            i += 2
        elif arg == "--include":
            include = True
            i += 1
        elif not arg.startswith("-") and path is None:
            path = arg
            i += 1
        else:
            fail("unknown API option " + repr(arg))
    assert "X-GitHub-Api-Version: 2026-03-10" in args

    def error(status):
        if include:
            ending = "\r\n" if scenario == "success_crlf" else "\n"
            print(f"HTTP/2.0 {status} simulated{ending}{ending}", end="")
        print(json.dumps({"message": "simulated API error"}))
        print(f"gh: simulated API error (HTTP {status})", file=sys.stderr)
        return 1

    value = None
    if path == "user" and method == "GET":
        value = {"login": "elcomware"}
    else:
        match = re.fullmatch(r"repos/gorazana/([^/]+)/(.*)", path or "")
        if not match:
            fail("unknown API path " + repr(path))
        repo, endpoint = match.groups()
        if endpoint == "git/ref/heads/main" and method == "GET":
            value = {"object": {"type": "commit", "sha": state["main"][repo]}}
        elif endpoint.startswith("git/ref/tags/") and method == "GET":
            tag = endpoint.removeprefix("git/ref/tags/")
            if scenario == "tag_api_error" and repo == "core" and tag == "v0.8.1":
                return error(403)
            sha = state["tags"].get(repo + "/" + tag)
            if sha is None:
                return error(404)
            value = {"ref": "refs/tags/" + tag, "object": {"type": "commit", "sha": sha}}
        elif endpoint.startswith("git/commits/") and method == "GET":
            value = state["commits"][endpoint.removeprefix("git/commits/")]
        elif endpoint.startswith("pulls/") and method == "GET":
            pr = state["prs"][repo + "#" + endpoint.removeprefix("pulls/")]
            value = {"state": "closed" if pr["merged"] else "open", "merged": pr["merged"], "draft": pr["draft"],
                     "base": {"repo": {"full_name": "gorazana/" + repo}, "ref": "main", "sha": state["main"][repo]},
                     "head": {"repo": {"full_name": "gorazana/" + repo}, "ref": pr["branch"], "sha": pr["head"]},
                     "mergeable": True, "merge_commit_sha": pr.get("merge_commit_sha")}
        elif endpoint == "actions/workflows/ci.yml" and method == "GET":
            value = {"id": 10}
        elif endpoint.startswith("actions/runs/") and method == "GET":
            run_id = endpoint.split("/")[2]
            value = state["runs"][run_id]
            assert value["repo"] == repo
            if "/jobs?" in endpoint:
                rows = job_rows(repo, "success" if value["release"] else "skipped")
                if value["source"] and scenario == "self_hosted" and repo == "core":
                    rows[0]["labels"] = ["self-hosted", "ubuntu-24.04"]
                if value["source"] and scenario == "missing_job" and repo == "native":
                    rows = [row for row in rows if row["name"] != "windows"]
                value = {"total_count": len(rows), "jobs": rows}
        elif endpoint == "actions/workflows/ci.yml/dispatches" and method == "POST":
            assert fields["ref"] == "main" and isinstance(fields["inputs[release_minor]"], bool)
            state["next_run"] += 1
            run_id = str(state["next_run"])
            sha = DRIFT if scenario == "dispatch_race" and repo == "core" else state["main"][repo]
            state["runs"][run_id] = run_value(repo, sha, "main", source=False, release=fields["inputs[release_minor]"])
            event("dispatch", repo=repo, run=run_id, release=fields["inputs[release_minor]"])
            value = {"workflow_run_id": int(run_id)}
        elif re.fullmatch(r"actions/runs/[0-9]+/cancel", endpoint) and method == "POST":
            run_id = endpoint.split("/")[2]
            assert state["runs"][run_id]["repo"] == repo and not state["runs"][run_id]["source"]
            event("cancel", repo=repo, run=run_id)
            value = {}
        elif endpoint == "git/refs" and method == "POST":
            tag, sha = fields["ref"].removeprefix("refs/tags/"), fields["sha"]
            if repo + "/" + tag in state["tags"]:
                return error(422)
            assert sha == state["main"][repo]
            state["tags"][repo + "/" + tag] = sha
            event("tag", repo=repo, tag=tag, sha=sha)
            value = {"ref": "refs/tags/" + tag, "object": {"type": "commit", "sha": sha}}
        elif endpoint == f"compare/{config['CORE_FIX_HEAD']}...{config['CORE_META_HEAD']}" and repo == "core" and method == "GET":
            value = {"status": "ahead", "merge_base_commit": {"sha": config["CORE_FIX_HEAD"]}}
        elif endpoint == f"compare/{config['CORE_CLI_HEAD']}...{config['CORE_META_HEAD']}" and repo == "core" and method == "GET":
            files = [{"filename": "testing/archtest/history.go", "status": "modified"},
                     {"filename": "testing/archtest/surface_patch_version.go", "status": "removed"}]
            if scenario == "cli_product_drift":
                files.append({"filename": "stubs/scripts/package-paths.mjs", "status": "modified"})
            value = {"status": "ahead", "merge_base_commit": {"sha": config["CORE_CLI_HEAD"]}, "files": files}
        elif endpoint.startswith("contents/") and method == "GET":
            filename, ref = endpoint.removeprefix("contents/").split("?ref=", 1)
            if repo == "records":
                assert ref == config["CLEANUP_COMMIT"] and filename.startswith(config["CLEANUP_PATH"] + "/")
                name = filename.rsplit("/", 1)[1]
                assert name in ("cleanup-core.sh", "merged-branches.tsv", "superseded-open-prs.tsv")
                event("cleanup_download", file=name, ref=ref)
                value = "# simulated inventory\n"
                if name == "cleanup-core.sh":
                    value = "#!/usr/bin/env bash\nset -eu\ntest \"$*\" = '--apply --include-release'\nprintf '%s\\n' '{\"kind\":\"cleanup\"}' >> \"$MOCK_EVENTS_FILE\"\n"
            else:
                assert ref == config[repo.upper() + "_HEAD"]
                if filename == "module.json":
                    value = json.dumps({"package": "github.com/gorazana/" + repo, "version": TAGS[repo][1:]})
                elif filename == ".github/workflows/ci.yml":
                    value = "env:\n  CORE_CANDIDATE: " + config["CORE_CLI_HEAD"] + "\n"
                elif filename == ".github/workflows/package-proof.yml" and repo == "native":
                    pin = DRIFT if scenario == "native_pin_drift" else config["CORE_CLI_HEAD"]
                    value = "with:\n  repository: gorazana/core\n  ref: " + pin + "\n"
                else:
                    fail("unknown file " + filename)
        else:
            fail("unknown API route " + method + " " + path)
    save()
    if include:
        print("HTTP/2.0 200 OK\n")
    if query:
        result = subprocess.run(["jq", "-r", "-c", query], input=json.dumps(value), text=True, capture_output=True, check=True)
        sys.stdout.write(result.stdout)
    elif isinstance(value, str):
        sys.stdout.write(value)
    else:
        print(json.dumps(value))
    return 0


class OwnerReleaseTests(unittest.TestCase):
    def simulate(self, scenario):
        source = Path(__file__).with_name("owner-release-v081.sh").read_text()
        config = dict(re.findall(r"^readonly ([A-Z_]+)=([^\n]+)$", source, re.MULTILINE))
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            bindir = root / "bin"
            bindir.mkdir()
            mock = bindir / "gh"
            shutil.copyfile(__file__, mock)
            mock.chmod(0o755)
            helper = root / "owner-release-v081.sh"
            helper.write_text(source)
            state_file, event_file = root / "state.json", root / "events.jsonl"
            state_file.write_text(json.dumps(initial_state(config, scenario)))
            event_file.write_text("")
            env = {"PATH": str(bindir) + os.pathsep + os.defpath, "LANG": "C.UTF-8",
                   "MOCK_STATE_FILE": str(state_file), "MOCK_EVENTS_FILE": str(event_file)}
            result = subprocess.run(["bash", str(helper)], cwd=root, env=env, capture_output=True, text=True, timeout=120)
            events = [json.loads(line) for line in event_file.read_text().splitlines()]
            state = json.loads(state_file.read_text())
        if "fake gh:" in result.stderr or "Traceback" in result.stderr:
            self.fail("The closed simulator rejected an unexpected helper command:\n" + result.stderr)
        return result, events, state

    def test_success_order_and_exact_tag_targets(self):
        result, events, state = self.simulate("success")
        self.assertEqual(result.returncode, 0, result.stderr)
        actions = [(item["kind"], item.get("repo")) for item in events if item["kind"] not in ("ready", "cleanup_download")]
        self.assertEqual(actions, [
            ("merge", "core"), ("merge", "core"), ("dispatch", "core"), ("watch", "core"), ("tag", "core"),
            ("merge", "defender"), ("merge", "tenancy"), ("merge", "native"),
            ("dispatch", "defender"), ("dispatch", "tenancy"), ("dispatch", "native"),
            ("watch", "defender"), ("automatic_tag", "defender"), ("watch", "tenancy"), ("automatic_tag", "tenancy"),
            ("watch", "native"), ("automatic_tag", "native"), ("tag", "ui-react"), ("cleanup", None),
        ])
        self.assertEqual([item["release"] for item in events if item["kind"] == "dispatch"], [False, True, True, True])
        self.assertEqual(len([item for item in events if item["kind"] == "ready"]), 5)
        for repo, tag in TAGS.items():
            self.assertEqual(state["tags"][repo + "/" + tag], state["main"][repo])
        self.assertEqual(state["tags"]["core/v0.8.0"], state["config"]["CORE_OLD"])
        downloads = [item["file"] for item in events if item["kind"] == "cleanup_download"]
        self.assertEqual(downloads, ["cleanup-core.sh", "merged-branches.tsv", "superseded-open-prs.tsv"])

    def test_preflight_failures_make_no_mutations(self):
        expected_failures = {
            "existing_tag": "core v0.8.1 already exists",
            "tag_api_error": "core v0.8.1 is absent (HTTP/2.0 403 simulated)",
            "main_drift": "defender main moved",
            "head_drift": "PR gorazana/tenancy#",
            "source_failure": "is not the required successful exact-head CI",
            "self_hosted": "has missing, changed, failed, skipped, or non-hosted required jobs",
            "missing_job": "has missing, changed, failed, skipped, or non-hosted required jobs",
            "native_pin_drift": "Native package-proof.yml does not pin the reviewed Core CLI candidate",
            "cli_product_drift": "Core metadata candidate changes files outside the reviewed architecture-only relocation",
        }
        for scenario, expected in expected_failures.items():
            with self.subTest(scenario=scenario):
                result, events, _ = self.simulate(scenario)
                self.assertNotEqual(result.returncode, 0, result.stderr)
                self.assertEqual(events, [], result.stderr)
                self.assertIn(expected, result.stderr)

    def test_crlf_absent_tag_status_is_accepted(self):
        result, events, state = self.simulate("success_crlf")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(events[-1]["kind"], "cleanup")
        for repo, tag in TAGS.items():
            self.assertEqual(state["tags"][repo + "/" + tag], state["main"][repo])

    def test_merge_tree_drift_stops_before_dispatch_or_tag(self):
        result, events, _ = self.simulate("merge_tree_drift")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("merge ancestry/tree differs", result.stderr)
        self.assertEqual([item["kind"] for item in events], ["ready", "merge"])

    def test_core_ci_failure_prevents_tags_and_companion_merges(self):
        result, events, state = self.simulate("core_ci_failure")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual([item["repo"] for item in events if item["kind"] == "merge"], ["core", "core"])
        self.assertEqual(list(state["tags"]), ["core/v0.8.0"])
        self.assertNotIn("cleanup", [item["kind"] for item in events])

    def test_dispatch_race_cancels_only_the_created_run(self):
        result, events, _ = self.simulate("dispatch_race")
        self.assertNotEqual(result.returncode, 0)
        dispatch = next(item for item in events if item["kind"] == "dispatch")
        cancel = next(item for item in events if item["kind"] == "cancel")
        self.assertEqual((dispatch["repo"], dispatch["run"]), (cancel["repo"], cancel["run"]))
        self.assertFalse(any(item["kind"] in ("tag", "watch", "cleanup") for item in events))

    def test_companion_failure_waits_for_all_and_prevents_ui_and_cleanup(self):
        result, events, state = self.simulate("release_failure")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("A companion release failed", result.stderr)
        self.assertEqual([item["repo"] for item in events if item["kind"] == "watch"], ["core", "defender", "tenancy", "native"])
        self.assertNotIn("ui-react/v0.2.0", state["tags"])
        self.assertFalse(any(item["kind"] in ("cleanup", "cleanup_download") for item in events))


if __name__ == "__main__":
    if Path(sys.argv[0]).name == "gh":
        sys.exit(fake_gh())
    unittest.main()
