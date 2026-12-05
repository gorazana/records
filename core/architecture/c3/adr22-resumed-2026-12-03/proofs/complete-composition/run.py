import datetime as dt
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

worktree=Path("/workspace/scratch/f71682a25aad/core-resumed-verify2")
receipt=Path(__file__).resolve().parent
expected="b4c73d6f33730d1d7140a38be08e6b437324779b"
base="b24b3f6f9df331b8498e3ad0586c41f45a4f3e0f"
def git(*args):
 return subprocess.check_output(["git",*args],cwd=worktree,text=True).strip()
def stamp():
 return dt.datetime.now(dt.timezone.utc).isoformat()
def save(name,value):
 receipt.joinpath(name).write_text(json.dumps(value,indent=2)+"\n",encoding="utf-8")
head=git("rev-parse","HEAD")
status=git("status","--porcelain=v1","--untracked-files=all")
assert head==expected,(head,expected)
assert not status,status
assert os.environ.get("GORAZANA_ARCHTEST_BASE")==base
source={"commit":head,"tree":git("rev-parse","HEAD^{tree}"),"parents":git("show","-s","--format=%P","HEAD").split(),"worktree":str(worktree),"detached":subprocess.run(["git","symbolic-ref","-q","HEAD"],cwd=worktree,stdout=subprocess.DEVNULL).returncode!=0,"status_before":status}
save("source.json",source)
command=["go","test","-count=1","-json","./..."]
started=stamp()
meta={"command":command,"cwd":str(worktree),"started_utc":started,"go":shutil.which("go"),"go_version":subprocess.check_output(["go","version"],text=True).strip(),"environment":{key:os.environ.get(key) for key in ["GORAZANA_ARCHTEST_BASE","GOROOT","GOPATH","GOMODCACHE","GOCACHE","GOTOOLCHAIN","GOWORK","GOFLAGS","GOMAXPROCS"]},"stdout":str(receipt/"stdout.jsonl"),"stderr":str(receipt/"stderr.log")}
save("command.json",meta)
print("Running exact uncached suite; receipt="+str(receipt),flush=True)
began=time.monotonic()
with receipt.joinpath("stdout.jsonl").open("wb") as stdout, receipt.joinpath("stderr.log").open("wb") as stderr:
 completed=subprocess.run(command,cwd=worktree,stdout=stdout,stderr=stderr)
result={"exit_code":completed.returncode,"started_utc":started,"finished_utc":stamp(),"elapsed_seconds":time.monotonic()-began,"commit_after":git("rev-parse","HEAD"),"status_after":git("status","--porcelain=v1","--untracked-files=all")}
save("result.json",result)
print(json.dumps(result),flush=True)
sys.exit(completed.returncode)
