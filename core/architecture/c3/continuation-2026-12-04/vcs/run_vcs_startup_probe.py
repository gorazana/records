"""Run the unchanged startup test with optional Git-only diagnostics."""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import subprocess
import sys

base = Path('/workspace/scratch/1df10443455f')
proof = base / 'verification'
core = base / 'core'
label = sys.argv[1]
wrapper = '--git-wrapper' in sys.argv
overlay = '--overlay' in sys.argv
valid_temp_repo = '--valid-temp-repo' in sys.argv
fixture = Path('/tmp/gorazana-c3-vcs-fixtures-20261204')
fixture.mkdir(exist_ok=True)
compiler = proof / 'compiler-tmp'
if valid_temp_repo:
    compiler = proof / 'go-test-temporary-repository'
compiler.mkdir(exist_ok=True)
env = os.environ.copy()
go = '/workspace/scratch/e24dd2817ba7/tools/go1.26.11/go/bin'
node = '/tmp/gorazana-native-b4-20261204/node-v22.23.5-linux-x64/bin'
env.update(PATH=go+':'+node+':'+env['PATH'], GOTOOLCHAIN='local', GOWORK='off',
           GOCACHE=str(base/'go-cache'), GOFLAGS='-p=2', GOMAXPROCS='2',
           GOPROXY='off', GOSUMDB='off', GOPRIVATE='', GONOPROXY='', GONOSUMDB='*',
           TMPDIR=str(fixture), GOTMPDIR=str(compiler),
           GIT_TRACE2_EVENT=str(proof/(label+'.git-trace.jsonl')))
if wrapper:
    executable = proof/'vcs-git-probe-bin/git'
    executable.chmod(0o755)
    env['PATH'] = str(executable.parent)+':'+env['PATH']
    env['GORAZANA_VCS_DIAGNOSTIC_LOG'] = str(proof/(label+'.git-cwd.jsonl'))
sha = subprocess.check_output(['git','rev-parse','HEAD'],cwd=core,text=True).strip()
tree = subprocess.check_output(['git','rev-parse','HEAD^{tree}'],cwd=core,text=True).strip()
assert sha == 'cffc5a9e02d451e648849278c9d714f18aef41b3', sha
assert not subprocess.check_output(['git','status','--porcelain'],cwd=core,text=True).strip()
cmd = ['go','test','-json','-race','-count=1','-timeout=180s',
       '-run','^TestGeneratedApplicationStartup$','./internal/appui']
if overlay:
    cmd.insert(2, '-overlay='+str(proof/'vcs-overlay/overlay.json'))
receipt = {
    'source':sha, 'tree':tree, 'command':cmd,
    'instrumentation':'GIT_TRACE2_EVENT'+('; Git cwd logging wrapper execs the real Git unchanged' if wrapper else '')+('; test-only overlay adds fixture/Go path logs, no assertion change' if overlay else ''),
    'environment_comparison':'GOTMPDIR points to a dedicated valid empty local Git repository' if valid_temp_repo else 'GOTMPDIR under empty outer workspace marker',
    'environment':{key:env.get(key) for key in [
        'PATH','GOTOOLCHAIN','GOWORK','GOCACHE','GOFLAGS','GOMAXPROCS','GOPROXY',
        'GOSUMDB','GOPRIVATE','GONOPROXY','GONOSUMDB','TMPDIR','GOTMPDIR',
        'GIT_TRACE2_EVENT','GORAZANA_VCS_DIAGNOSTIC_LOG']},
    'go':subprocess.check_output(['go','version'],env=env,text=True).strip(),
    'node':subprocess.check_output(['node','--version'],env=env,text=True).strip(),
    'start_utc':datetime.now(timezone.utc).isoformat(),
}
with (proof/(label+'.jsonl')).open('wb') as out, (proof/(label+'.stderr')).open('wb') as err:
    result = subprocess.run(cmd,cwd=core,env=env,stdout=out,stderr=err)
receipt.update(exit_code=result.returncode,end_utc=datetime.now(timezone.utc).isoformat(),
               source_after=subprocess.check_output(['git','rev-parse','HEAD'],cwd=core,text=True).strip(),
               clean_after=not subprocess.check_output(['git','status','--porcelain'],cwd=core,text=True).strip())
(proof/(label+'.receipt.json')).write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
