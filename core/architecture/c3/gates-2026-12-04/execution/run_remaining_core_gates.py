#!/usr/bin/env python3
"""Run the remaining complete Core gates sequentially at a required immutable source."""
import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time

WORKSPACE = Path("/workspace/scratch/1df10443455f")
ROOT = WORKSPACE / "core"
VERIFICATION = WORKSPACE / "verification"
GO_BIN = Path("/workspace/scratch/e24dd2817ba7/tools/go1.26.11/go/bin")
NODE_BIN = Path("/tmp/gorazana-native-b4-20261204/node-v22.23.5-linux-x64/bin")
POLICY_PROOF = VERIFICATION / "python-policy-13b28a5"
ARCH_BASE = "993580e5a6d1f264e13caa1074fc8cb59b40e5bc"
PRUNE_ARGS = ["go", "test", "-race", "-count=1", "-json",
              "./console/moduletools/moduleops", "-run",
              "^TestRemoveAndMoveRefuseALockChangedWhilePlanning$"]
ALLOWED_UNTRACKED = ("govulncheck.json",)
SAFE_ENV = ("PATH", "GOTOOLCHAIN", "GOWORK", "GOCACHE", "GOMAXPROCS", "GOFLAGS",
            "GOPROXY", "GOSUMDB", "GOPRIVATE", "GONOPROXY", "GONOSUMDB",
            "GOVCS", "GOVULNDB", "GOGC", "GOMEMLIMIT", "TMPDIR", "GOTMPDIR",
            "GOBIN", "GIT_TERMINAL_PROMPT", "GORAZANA_ARCHTEST_BASE",
            "npm_config_offline", "npm_config_audit", "npm_config_fund")


def stamp():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def digest(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return {"path": str(path), "bytes": Path(path).stat().st_size, "sha256": h.hexdigest()}


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True, timeout=30,
                                   env={**os.environ, "GIT_OPTIONAL_LOCKS": "0"}).strip()


def source_state():
    return {"head": git("rev-parse", "HEAD"), "tree": git("rev-parse", "HEAD^{tree}"),
            "status": git("status", "--porcelain=v1", "--untracked-files=all")}


def save_json(path, value):
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2) + "\n")
    temporary.replace(path)


def group_exists(pgid):
    try:
        os.killpg(pgid, 0)
        return True
    except ProcessLookupError:
        return False


def stop_group(process):
    """Bound cleanup to this newly created process group, including descendants."""
    actions = []
    for sig, seconds in [(signal.SIGTERM, 10), (signal.SIGKILL, 5)]:
        if not group_exists(process.pid):
            break
        try:
            os.killpg(process.pid, sig)
            actions.append(signal.Signals(sig).name)
        except ProcessLookupError:
            break
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            process.poll()  # Reap the direct child when possible.
            if not group_exists(process.pid):
                break
            time.sleep(0.1)
    process.poll()
    return {"signals": actions, "group_still_exists": group_exists(process.pid)}


class Runner:
    def __init__(self, args):
        self.args = args
        self.output = VERIFICATION / ("remaining-core-gates-" + args.expected_sha[:7])
        self.output.mkdir()  # Never overwrite a previous run.
        self.temp = Path(tempfile.mkdtemp(prefix="gorazana-c3-gates-" +
                                        args.expected_sha[:7] + "-", dir="/tmp"))
        self.tools = self.output / "tools" / "bin"
        self.tools.mkdir(parents=True)
        self.env = os.environ.copy()
        for key in ("GOGC", "GOMEMLIMIT", "GOVULNDB"):
            self.env.pop(key, None)
        self.env.update({
            "PATH": f"{GO_BIN}:{NODE_BIN}:{self.tools}:" + self.env.get("PATH", ""),
            "GOTOOLCHAIN": "local", "GOWORK": "off",
            "GOCACHE": str(WORKSPACE / "go-cache"), "GOMAXPROCS": "2",
            "GOFLAGS": "-p=1", "GOPROXY": "off", "GOSUMDB": "off",
            "GOPRIVATE": "", "GONOPROXY": "", "GONOSUMDB": "*", "GOVCS": "*:off",
            "GIT_TERMINAL_PROMPT": "0", "TMPDIR": str(self.temp), "GOTMPDIR": str(self.temp),
            "GORAZANA_ARCHTEST_BASE": ARCH_BASE, "PYTHONDONTWRITEBYTECODE": "1",
            "npm_config_offline": "true", "npm_config_audit": "false", "npm_config_fund": "false",
        })
        self.receipt = {
            "status": "RUNNING", "started_utc": stamp(), "cwd": str(ROOT),
            "expected_head": args.expected_sha, "expected_tree": args.expected_tree,
            "harness": digest(__file__), "temporary_directory": str(self.temp),
            "environment": {k: self.env[k] for k in SAFE_ENV if k in self.env},
            "source_before": source_state(), "commands": [],
            "generated_outputs_allowed": ["govulncheck.json", "ui/verification/build/**",
                                          "ui/verification/.vite/**"],
            "limits": "Sequential exact-source Core gates. No overlay, check exclusion, "
                      "policy change, companion edit, full frontend or platform acceptance.",
        }
        self.check_source()
        # A fresh /tmp directory must not inherit any repository's VCS context.
        check = subprocess.run(["git", "-C", str(self.temp), "rev-parse", "--is-inside-work-tree"],
                               capture_output=True, text=True, timeout=30)
        if check.returncode == 0:
            raise RuntimeError("Temporary directory is inside a Git worktree")
        self.receipt["source_inputs"] = {
            p: digest(ROOT / p) for p in [
                "go.mod", "go.sum", ".github/scripts/verify-ui-contract.sh",
                ".github/scripts/verify-vulnerabilities.py", "docs/security/vuln-exceptions.md",
                "ui/verification/package.json", "ui/verification/package-lock.json"]}
        self.save()

    def save(self):
        save_json(self.output / "receipt.json", self.receipt)

    def check_source(self):
        state = source_state()
        if (state["head"], state["tree"]) != (self.args.expected_sha, self.args.expected_tree):
            raise RuntimeError("Source SHA/tree changed: " + json.dumps(state))
        unexpected = [line for line in state["status"].splitlines()
                      if line not in ["?? " + path for path in ALLOWED_UNTRACKED]]
        if unexpected:
            raise RuntimeError("Unexpected source changes: " + repr(unexpected))
        return state

    def run(self, label, argv, *, kind="gate", timeout=1800, extra=None):
        before = self.check_source()
        env = {**self.env, **(extra or {})}
        stdout, stderr = self.output / (label + ".stdout.log"), self.output / (label + ".stderr.log")
        record = {"label": label, "kind": kind, "status": "RUNNING", "argv": argv,
                  "cwd": str(ROOT), "source_before": before, "started_utc": stamp(),
                  "timeout_seconds": timeout,
                  "environment": {k: env[k] for k in SAFE_ENV if k in env}}
        self.receipt["commands"].append(record)
        self.save()
        print(f"START {label}: {' '.join(argv)}", flush=True)
        started = time.monotonic()
        interrupted = False
        process = None
        timed_out = False
        cleanup = {"signals": [], "group_still_exists": False}
        with stdout.open("wb") as out, stderr.open("wb") as err:
            try:
                process = subprocess.Popen(argv, cwd=ROOT, env=env, stdout=out, stderr=err,
                                           start_new_session=True)
                record["pid"] = process.pid
                self.save()
                next_heartbeat = started + 30
                while process.poll() is None:
                    remaining = timeout - (time.monotonic() - started)
                    if remaining <= 0:
                        timed_out = True
                        break
                    try:
                        process.wait(timeout=min(5, remaining))
                    except subprocess.TimeoutExpired:
                        pass
                    if time.monotonic() >= next_heartbeat:
                        print(f"RUNNING {label}: {int(time.monotonic()-started)}s", flush=True)
                        next_heartbeat += 30
            except KeyboardInterrupt:
                interrupted = True
            except OSError as error:
                record["launch_error"] = str(error)
            finally:
                if process is not None and group_exists(process.pid):
                    cleanup = stop_group(process)
        code = None if process is None else process.returncode
        after = source_state()
        record.update({"finished_utc": stamp(), "duration_seconds": time.monotonic()-started,
                       "exit_code": code, "timed_out": timed_out, "interrupted": interrupted,
                       "cleanup": cleanup, "source_after": after,
                       "stdout": digest(stdout), "stderr": digest(stderr)})
        unchanged = (after["head"], after["tree"]) == (self.args.expected_sha, self.args.expected_tree)
        record["status"] = ("PASS" if code == 0 and not timed_out and not interrupted
                            and not cleanup["signals"] and unchanged else "FAIL")
        save_json(self.output / (label + ".receipt.json"), record)
        self.save()
        print("FINISHED " + label + ": " + json.dumps({
            "status": record["status"], "exit_code": code, "timed_out": timed_out,
            "receipt": str(self.output / (label + ".receipt.json"))}), flush=True)
        if interrupted:
            raise KeyboardInterrupt
        if cleanup["group_still_exists"]:
            raise RuntimeError("Process group did not fully terminate; no subsequent gate may start")
        self.check_source()
        return record

    def reused_python_proof(self):
        old = json.loads((POLICY_PROOF / "receipt.json").read_text())
        if not (old["exit_code"] == 0 and old["test_count"] == 90 and old["all_tests_ok"]
                and old["source_before"] == old["source_after"]
                and old["source_before"]["status"] == ""):
            raise RuntimeError("The required prior 90-test Python receipt is not a complete pass")
        if git("diff", "--name-only", old["source_before"]["head"], self.args.expected_sha,
               "--", ".github/scripts"):
            raise RuntimeError("CI scripts changed since the 90-test receipt; cannot silently reuse it")
        for name, item in old["artifacts"].items():
            if digest(POLICY_PROOF / name)["sha256"] != item["sha256"]:
                raise RuntimeError("Prior Python evidence hash mismatch: " + name)
        self.receipt["reused_python_policy_evidence"] = {
            "receipt": digest(POLICY_PROOF / "receipt.json"),
            "source": old["source_before"], "test_count": 90,
            "all_github_scripts_unchanged": True,
            "note": "Existing complete Python evidence reused, not rerun or counted as a new execution."}
        self.save()

    def prune(self):
        previous = VERIFICATION / ("prune-planning-message-" + self.args.expected_sha[:7])
        path = previous / "race.receipt.json"
        if path.exists():
            old = json.loads(path.read_text())
            expected = {"head": self.args.expected_sha, "tree": self.args.expected_tree, "status": ""}
            if not (old["status"] == "PASS" and old["exit_code"] == 0 and not old["timed_out"]
                    and old["argv"] == PRUNE_ARGS
                    and old["source_before"] == old["source_after"] == expected
                    and old["counts"] == {"subtest_pass": 3, "top_pass": 1, "package_pass": 1}):
                raise RuntimeError("Existing Prune receipt cannot be reused")
            for name, item in old["artifacts"].items():
                if digest(previous / name)["sha256"] != item["sha256"]:
                    raise RuntimeError("Prune evidence hash mismatch")
            self.receipt["reused_prune_regression"] = {
                "receipt": digest(path), "status": "PASS", "counts": old["counts"],
                "note": "Executed first in this granted slot at the identical source; not rerun."}
            self.save()
            print("REUSED prune_regression: PASS 1 top + 3 subtests at exact source", flush=True)
        else:
            self.run("prune_regression", PRUNE_ARGS, timeout=600)

    def install_analyzer(self, name, module, version):
        install = self.run("install_" + name, ["go", "install", module + "@" + version],
                           kind="setup", extra={"GOBIN": str(self.tools),
                           "GOPROXY": "https://proxy.golang.org,direct", "GOSUMDB": "sum.golang.org",
                           "GONOSUMDB": "", "GOVCS": ""})
        if install["status"] != "PASS":
            self.receipt["commands"].append({"label": name, "kind": "gate", "status": "NOT_RUN",
                "reason": "Exact pinned analyzer installation failed; preserve setup failure."})
            self.save()
            return False
        binary = self.tools / name
        version_record = self.run(name + "_version", [str(binary), "-version"],
                                  kind="metadata", timeout=60)
        info = self.run(name + "_buildinfo", ["go", "version", "-m", str(binary)],
                        kind="metadata", timeout=60)
        metadata = Path(info["stdout"]["path"]).read_text()
        module_path = module.rsplit("/cmd/", 1)[0]
        exact = any(line.split()[:3] == ["mod", module_path, version]
                    for line in metadata.splitlines())
        if version_record["status"] != "PASS" or info["status"] != "PASS" or not exact:
            raise RuntimeError("Analyzer build provenance differs from exact pinned module")
        self.receipt.setdefault("analyzers", {})[name] = {
            **digest(binary), "module": module_path, "version": version,
            "version_report": version_record["stdout"], "build_information": info["stdout"]}
        self.save()
        return True

    def execute(self):
        self.reused_python_proof()
        for name, path in [("go", GO_BIN / "go"), ("gofmt", GO_BIN / "gofmt"),
                           ("node", NODE_BIN / "node"), ("npm", NODE_BIN / "npm")]:
            self.receipt.setdefault("tools", {})[name] = digest(path.resolve())
        self.save()
        go = self.run("go_version", ["go", "version"], kind="metadata", timeout=60)
        node = self.run("node_version", ["node", "--version"], kind="metadata", timeout=60)
        npm = self.run("npm_version", ["npm", "--version"], kind="metadata", timeout=60)
        if not (go["status"] == node["status"] == npm["status"] == "PASS"
                and Path(go["stdout"]["path"]).read_text().strip() == "go version go1.26.11 linux/amd64"
                and Path(node["stdout"]["path"]).read_text().strip() == "v22.23.5"):
            raise RuntimeError("Unexpected tool versions")
        self.run("go_environment", ["go", "env", "-json", "GOPATH", "GOMODCACHE",
                 "GOROOT", "GOOS", "GOARCH", "CGO_ENABLED"], kind="metadata", timeout=60)
        self.prune()
        self.run("architecture", ["go", "test", "-count=1", "-v", "./testing/archtest/..."],
                 extra={"GOGC": "10", "GOMEMLIMIT": "900MiB"})
        self.run("vet", ["go", "vet", "./..."])
        self.run("build", ["go", "build", "./..."])
        if self.install_analyzer("staticcheck", "honnef.co/go/tools/cmd/staticcheck", "v0.8.2"):
            self.run("staticcheck", ["staticcheck", "./..."],
                     extra={"GOGC": "10", "GOMEMLIMIT": "900MiB"})
        if self.install_analyzer("govulncheck", "golang.org/x/vuln/cmd/govulncheck", "v1.10.0"):
            raw = ROOT / "govulncheck.json"
            previous = raw.stat().st_mtime_ns if raw.exists() else None
            self.run("govulncheck", ["python3", ".github/scripts/verify-vulnerabilities.py"],
                     extra={"GOMAXPROCS": "1", "GOGC": "10", "GOMEMLIMIT": "900MiB",
                            "GOVULNDB": "https://vuln.go.dev"})
            if raw.exists() and raw.stat().st_mtime_ns != previous:
                shutil.copyfile(raw, self.output / "govulncheck.json")
                self.receipt["raw_vulnerability_report"] = digest(self.output / "govulncheck.json")
                try:
                    config, _ = json.JSONDecoder().raw_decode(raw.read_text())
                    self.receipt["vulnerability_scanner_configuration"] = config
                except (ValueError, UnicodeError) as error:
                    self.receipt["vulnerability_report_parse_error"] = str(error)
                self.save()
        versions = {}
        for package, expected in [("typescript", "5.9.3"), ("vitest", "3.2.7")]:
            path = ROOT / "ui/verification/node_modules" / package / "package.json"
            if not path.exists() or json.loads(path.read_text()).get("version") != expected:
                raise RuntimeError("Pinned UI dependency unavailable; no implicit npm install")
            versions[package] = {**digest(path), "version": expected}
        self.receipt["ui_verification_dependencies"] = versions
        self.save()
        self.run("ui_contract", ["bash", ".github/scripts/verify-ui-contract.sh"], timeout=1200)
        roundtrip = ROOT / "ui/verification/build/roundtrip.json"
        if roundtrip.exists():
            shutil.copyfile(roundtrip, self.output / "ui-roundtrip.json")
            self.receipt["ui_roundtrip"] = digest(self.output / "ui-roundtrip.json")
        self.save()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--expected-sha", required=True)
    parser.add_argument("--expected-tree", required=True)
    parser.add_argument("--execute", action="store_true",
                        help="Use only after explicit exclusive Go-slot grant.")
    args = parser.parse_args()
    if not args.execute:
        parser.error("Execution requires --execute after an explicit Go-slot grant")
    if not all(re.fullmatch("[0-9a-f]{40}", value)
               for value in [args.expected_sha, args.expected_tree]):
        parser.error("Expected full immutable SHA and tree IDs")
    def interrupt(signum, frame):
        raise KeyboardInterrupt
    signal.signal(signal.SIGTERM, interrupt)
    runner = None
    fatal = None
    try:
        runner = Runner(args)
        runner.execute()
    except (Exception, KeyboardInterrupt) as error:
        fatal = type(error).__name__ + ": " + str(error)
        print("HARNESS STOPPED: " + fatal, file=sys.stderr, flush=True)
    finally:
        if runner is not None:
            runner.receipt["source_after"] = source_state()
            runner.receipt["finished_utc"] = stamp()
            if fatal:
                runner.receipt["fatal_error"] = fatal
            failed = any(item["status"] != "PASS" for item in runner.receipt["commands"])
            runner.receipt["status"] = "FAIL" if fatal or failed else "PASS"
            runner.save()
            print("FINAL: " + runner.receipt["status"] + " " +
                  str(runner.output / "receipt.json"), flush=True)
    return 1 if fatal or runner is None or runner.receipt["status"] != "PASS" else 0


if __name__ == "__main__":
    sys.exit(main())
