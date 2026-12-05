import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path('/workspace/scratch/1df10443455f/core')
OUT = Path('/workspace/scratch/1df10443455f/verification')
EXPECTED = 'd0843f0d7957f6bbcbbb909a222fcb53090c6500'
LABEL = sys.argv[1] if len(sys.argv) > 1 else 'browser-isolation-d0843f0'
PATTERN = sys.argv[2] if len(sys.argv) > 2 else '^TestGeneratedBrowserTestsCompile$'
GO_BIN = '/workspace/scratch/e24dd2817ba7/tools/go1.26.11/go/bin'
NODE_BIN = '/tmp/gorazana-native-b4-20261204/node-v22.23.5-linux-x64/bin'
env = os.environ.copy()
env.update(PATH=GO_BIN + ':' + NODE_BIN + ':' + env['PATH'],
           GOTOOLCHAIN='local', GOWORK='off', GOMAXPROCS='2',
           GOFLAGS='-p=2', GOCACHE='/workspace/scratch/1df10443455f/go-cache')

def read_command(args):
    return subprocess.check_output(args, cwd=ROOT, env=env, text=True).strip()

sha = read_command(['git', 'rev-parse', 'HEAD'])
if sha != EXPECTED:
    raise SystemExit(f'Refusing different source: {sha}')
subprocess.run(['git', 'diff', '--quiet'], cwd=ROOT, check=True)
subprocess.run(['git', 'diff', '--cached', '--quiet'], cwd=ROOT, check=True)
command = ['go', 'test', '-race', '-json', '-count=1', '-timeout=180s', '-run', PATTERN, './internal/appui']
metadata = {'head': sha, 'tree': read_command(['git', 'rev-parse', 'HEAD^{tree}']),
            'command': command, 'cwd': str(ROOT),
            'go': read_command(['go', 'version']), 'node': read_command(['node', '--version']),
            'environment': {key: env.get(key, '') for key in ('PATH', 'GOTOOLCHAIN', 'GOWORK', 'GOMAXPROCS', 'GOFLAGS', 'GOCACHE', 'GOTMPDIR', 'TMPDIR')},
            'start_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}
log_path = OUT / (LABEL + '.jsonl')
resource_path = OUT / (LABEL + '.resources.jsonl')
metadata_path = OUT / (LABEL + '.metadata.json')
metadata_path.write_text(json.dumps(metadata, indent=2) + '\n')
print(json.dumps({'starting': metadata, 'log': str(log_path), 'resources': str(resource_path)}), flush=True)
started = time.monotonic()
next_sample = 0.0
next_progress = 20.0
with log_path.open('w') as log, resource_path.open('w') as resources:
    process = subprocess.Popen(command, cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT)
    while process.poll() is None:
        elapsed = time.monotonic() - started
        if elapsed >= next_sample:
            raw_processes = subprocess.check_output(['ps', '-eo', 'pid,ppid,stat,etimes,time,%cpu,rss,args'], text=True)
            processes = [line for line in raw_processes.splitlines() if '/go' in line or 'appui.test' in line or 'compile' in line or 'link ' in line]
            memory = {line.split(':', 1)[0]: line.split(':', 1)[1].strip() for line in Path('/proc/meminfo').read_text().splitlines() if line.startswith(('MemAvailable:', 'MemFree:', 'Shmem:', 'Cached:'))}
            disk = {}
            for path in ('/tmp', '/home/agent', '/workspace/scratch/1df10443455f'):
                stat = os.statvfs(path)
                disk[path] = {'available_bytes': stat.f_bavail * stat.f_frsize, 'free_inodes': stat.f_favail}
            process_details = {}
            for line in processes:
                fields = line.split()
                if not fields or not fields[0].isdigit():
                    continue
                pid = fields[0]
                details = {}
                for name in ('io', 'wchan', 'stat'):
                    try:
                        details[name] = Path('/proc', pid, name).read_text().strip()
                    except OSError:
                        pass
                process_details[pid] = details
            resources.write(json.dumps({'elapsed_seconds': elapsed, 'processes': processes, 'process_details': process_details, 'memory': memory, 'disk': disk}) + '\n')
            resources.flush()
            next_sample = elapsed + 5
        if elapsed >= next_progress:
            print(json.dumps({'elapsed_seconds': round(elapsed, 1), 'test_log_bytes': log_path.stat().st_size, 'memory': memory}), flush=True)
            next_progress = elapsed + 20
        time.sleep(1)
    result = process.wait()
metadata.update(exit_code=result, elapsed_seconds=time.monotonic() - started,
                end_utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
                final_head=read_command(['git', 'rev-parse', 'HEAD']),
                final_status=read_command(['git', 'status', '--short']),
                log_sha256=hashlib.sha256(log_path.read_bytes()).hexdigest(),
                resources_sha256=hashlib.sha256(resource_path.read_bytes()).hexdigest())
metadata_path.write_text(json.dumps(metadata, indent=2) + '\n')
print(json.dumps({'completed': metadata}), flush=True)
print(log_path.read_text()[-12000:], flush=True)
raise SystemExit(result)
