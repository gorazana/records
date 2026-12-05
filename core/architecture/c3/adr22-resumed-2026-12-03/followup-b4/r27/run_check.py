import datetime
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time

name, *argv = sys.argv[1:]
directory = Path(__file__).parent
cwd = Path.cwd()

def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()

receipt = {
    "name": name,
    "argv": argv,
    "cwd": str(cwd),
    "commit": git("rev-parse", "HEAD"),
    "tree": git("rev-parse", "HEAD^{tree}"),
    "status_before": git("status", "--porcelain=v1"),
    "go_version": subprocess.check_output(["go", "version"], text=True).strip(),
    "environment": {key: os.environ.get(key) for key in ["GOROOT", "GOTOOLCHAIN", "GOWORK", "GOFLAGS", "GOMAXPROCS", "GORAZANA_ARCHTEST_BASE"]},
    "started_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
}
start = time.monotonic()
stdout = directory / (name + ".stdout.log")
stderr = directory / (name + ".stderr.log")
with stdout.open("wb") as out, stderr.open("wb") as err:
    process = subprocess.run(argv, stdout=out, stderr=err)
receipt.update({
    "exit_code": process.returncode,
    "elapsed_seconds": time.monotonic() - start,
    "finished_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "commit_after": git("rev-parse", "HEAD"),
    "status_after": git("status", "--porcelain=v1"),
    "logs": {path.name: {"path": str(path), "bytes": path.stat().st_size, "sha256": hashlib.sha256(path.read_bytes()).hexdigest()} for path in (stdout, stderr)},
})
(directory / (name + ".receipt.json")).write_text(json.dumps(receipt, indent=2) + "\n")
print(json.dumps(receipt, indent=2))
sys.exit(process.returncode)
