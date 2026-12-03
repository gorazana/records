from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path

root=Path(__file__).resolve().parent
assert root.joinpath("result.json").exists(), "suite has not finished"
rows=[]
non_json=[]
for n,line in enumerate(root.joinpath("stdout.jsonl").read_text().splitlines(),1):
 try:
  rows.append(json.loads(line))
 except ValueError:
  non_json.append({"line":n,"text":line})
packages={}
tests={}
output=defaultdict(list)
build=defaultdict(list)
for event in rows:
 action=event.get("Action")
 package=event.get("Package")
 test=event.get("Test")
 if action=="build-output": build[event.get("ImportPath","")].append(event.get("Output",""))
 if action=="output": output[(package,test)].append(event.get("Output",""))
 if package and action in ["pass","fail","skip"]:
  if test: tests[(package,test)]={"status":action,"elapsed":event.get("Elapsed")}
  else: packages[package]={"status":action,"elapsed":event.get("Elapsed"),"failed_build":event.get("FailedBuild")}
package_counts=dict(Counter(v["status"] for v in packages.values()))
test_counts={scope:dict(Counter(v["status"] for (_,name),v in tests.items() if ("/" in name)==(scope=="subtests"))) for scope in ["top_level","subtests"]}
failed_tests=[{"package":p,"test":name,**outcome,"output":"".join(output[(p,name)])} for (p,name),outcome in tests.items() if outcome["status"]=="fail"]
skipped_tests=[{"package":p,"test":name,**outcome,"output":"".join(output[(p,name)])} for (p,name),outcome in tests.items() if outcome["status"]=="skip"]
per_package={}
for p,outcome in sorted(packages.items()):
 counts={scope:dict(Counter(v["status"] for (name,test),v in tests.items() if name==p and ("/" in test)==(scope=="subtests"))) for scope in ["top_level","subtests"]}
 per_package[p]={**outcome,**counts}
summary={"source":json.loads(root.joinpath("source.json").read_text()),"command":json.loads(root.joinpath("command.json").read_text()),"result":json.loads(root.joinpath("result.json").read_text()),"packages_total":len(packages),"package_outcomes":package_counts,"test_outcomes":test_counts,"failed_packages":{p:v for p,v in per_package.items() if v["status"]=="fail"},"failed_tests":failed_tests,"skipped_tests":skipped_tests,"packages":per_package,"non_json_stdout":non_json,"build_diagnostics":{p:"".join(lines) for p,lines in build.items()},"logs":{name:{"bytes":root.joinpath(name).stat().st_size,"sha256":hashlib.sha256(root.joinpath(name).read_bytes()).hexdigest()} for name in ["stdout.jsonl","stderr.log"]}}
root.joinpath("summary.json").write_text(json.dumps(summary,indent=2)+"\n")
sections=[]
for p,lines in build.items(): sections.extend(["BUILD "+p,"".join(lines)])
for failure in failed_tests: sections.extend(["TEST "+failure["package"]+" :: "+failure["test"],failure["output"]])
for p,v in packages.items():
 if v["status"]=="fail": sections.extend(["PACKAGE "+p,"".join(output[(p,None)])])
root.joinpath("failure-details.txt").write_text("\n".join(sections))
print(json.dumps({key:summary[key] for key in ["packages_total","package_outcomes","test_outcomes","failed_packages","logs"]},indent=2))
print("failed tests",[(r["package"],r["test"]) for r in failed_tests])
print("skipped tests",[(r["package"],r["test"]) for r in skipped_tests])
