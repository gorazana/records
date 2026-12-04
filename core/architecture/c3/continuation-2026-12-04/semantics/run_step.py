#!/usr/bin/env python3
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import time

parser = argparse.ArgumentParser()
parser.add_argument("name")
parser.add_argument("--cwd", default="/workspace/scratch/1df10443455f/semantic-guards-work")
parser.add_argument("--env", action="append", default=[])
parser.add_argument("command", nargs=argparse.REMAINDER)
args = parser.parse_args()
command = args.command
if command and command[0] == "--":
    command = command[1:]
if not command:
    parser.error("command is required")
proof = Path(__file__).parent
temp = Path("/tmp/gorazana-c3-semantic-guards-20261204")
temp.mkdir(exist_ok=True)
env = dict(os.environ)
env.update({
    "PATH": "/workspace/scratch/e24dd2817ba7/tools/go1.26.11/go/bin:/tmp/gorazana-native-b4-20261204/node-v22.23.5-linux-x64/bin:" + env["PATH"],
    "GOTOOLCHAIN": "local", "GOWORK": "off",
    "GOCACHE": "/workspace/scratch/1df10443455f/go-cache",
    "GOMAXPROCS": "2", "GOFLAGS": "-p=1",
    "GOPROXY": "off", "GOSUMDB": "off", "GOPRIVATE": "", "GONOPROXY": "", "GONOSUMDB": "*",
    "GOTMPDIR": str(temp), "TMPDIR": str(temp),
})
for item in args.env:
    key, value = item.split("=", 1)
    env[key] = value

def git(*parts):
    return subprocess.check_output(["git", *parts], cwd=args.cwd).decode().strip()

def source():
    result = {"head": git("rev-parse", "HEAD"), "tree": git("rev-parse", "HEAD^{tree}"), "status": git("status", "--porcelain=v1")}
    diff = subprocess.check_output(["git", "diff", "--binary", "HEAD"], cwd=args.cwd)
    result["diff_sha256"] = hashlib.sha256(diff).hexdigest()
    result["untracked_files"] = {}
    for filename in git("ls-files", "--others", "--exclude-standard").splitlines():
        p = Path(args.cwd) / filename
        if p.is_file():
            result["untracked_files"][filename] = hashlib.sha256(p.read_bytes()).hexdigest()
    return result

before = source()
started = time.time()
stdout, stderr = proof / (args.name + ".jsonl"), proof / (args.name + ".stderr")
with stdout.open("wb") as out, stderr.open("wb") as err:
    proc = subprocess.run(command, cwd=args.cwd, env=env, stdout=out, stderr=err)
elapsed = time.time() - started
after = source()
counts = {kind: {"top": 0, "sub": 0, "package": 0} for kind in ("pass", "fail", "skip")}
for line in stdout.read_text(errors="replace").splitlines():
    try:
        event = json.loads(line)
    except ValueError:
        continue
    if isinstance(event, dict) and event.get("Action") in counts:
        name = event.get("Test", "")
        level = "package" if not name else "sub" if "/" in name else "top"
        counts[event["Action"]][level] += 1
receipt = {
    "command": command, "cwd": args.cwd,
    "environment": {key: env[key] for key in ("PATH", "GOTOOLCHAIN", "GOWORK", "GOCACHE", "GOMAXPROCS", "GOFLAGS", "GOPROXY", "GOSUMDB", "GOPRIVATE", "GONOPROXY", "GONOSUMDB", "GOTMPDIR", "TMPDIR")},
    "extra_environment": args.env, "started_unix": started, "elapsed_seconds": elapsed,
    "exit_code": proc.returncode, "counts": counts, "before": before, "after": after,
    "source_unchanged": before == after,
    "logs": [{"path": str(p), "bytes": p.stat().st_size, "sha256": hashlib.sha256(p.read_bytes()).hexdigest()} for p in (stdout, stderr)],
}
(proof / (args.name + ".receipt.json")).write_text(json.dumps(receipt, indent=2) + "\n")
print(json.dumps({"name": args.name, "exit_code": proc.returncode, "elapsed_seconds": elapsed, "counts": counts, "source_unchanged": before == after}))
raise SystemExit(proc.returncode)
