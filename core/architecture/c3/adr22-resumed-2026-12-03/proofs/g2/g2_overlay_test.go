package archtest

import (
	"encoding/json"
	"fmt"
 "go/types"
 "strings"
	"os"
	"path/filepath"
	"slices"
	"testing"

	"golang.org/x/tools/go/packages"
)

func TestC3LocalBoundedG2(t *testing.T) {
	root,err:=filepath.Abs("../..");if err!=nil{t.Fatal(err)}
	base,err:=baseReference(root);if err!=nil{t.Fatal(err)}
	tag,err:=latestReleaseTag(root,base);if err!=nil{t.Fatal(err)}
	before,basePath,err:=loadHistorical(root,base);if err!=nil{t.Fatal(err)}
	published,publishedPath,err:=loadHistorical(root,tag);if err!=nil{t.Fatal(err)}
	current,err:=packages.Load(&packages.Config{Mode:packages.LoadTypes|packages.NeedModule,Dir:root},"./...");if err!=nil{t.Fatal(err)}
	modulePath:="github.com/gorazana/core"
	blocked:=map[string][]string{}
	for _,p:=range current{
		if p.Types==nil||p.IllTyped||len(p.Errors)!=0{
			blocked[p.PkgPath]=[]string{}
			for _,e:=range p.Errors {blocked[p.PkgPath]=append(blocked[p.PkgPath],e.Error())}
		}
	}
	clean:=func(ps []*packages.Package)[]*packages.Package{
		return slices.DeleteFunc(slices.Clone(ps),func(p *packages.Package)bool{_,bad:=blocked[p.PkgPath];return bad})
	}
	historical,live:=clean(before),clean(current)
	changes:=incompatibleAPI(historical,live,basePath,modulePath)
	required:=releasedAPIChanges(changes,historical,published,basePath,publishedPath)
	var policy surfacePolicy
	b,err:=os.ReadFile(filepath.Join(root,"testing/archtest/api/policy.json"));if err!=nil{t.Fatal(err)}
	if err=json.Unmarshal(b,&policy);err!=nil{t.Fatal(err)}
	if err:=validateMigrationRelease(root,base,policy);err!=nil{t.Fatal(err)}
	a:=&audit{root:root}
	if err:=a.preservePublishedUpgradeTables(base);err!=nil||len(a.findings)!=0{t.Fatalf("published history: %v %v",err,a.findings)}
	b,err=os.ReadFile(filepath.Join(root,policy.UpgradeRules));if err!=nil{t.Fatal(err)}
	rules,err:=readUpgradeRuleSet(b,policy.Release);if err!=nil{t.Fatal(err)}
	_,oldRules,err:=publishedUpgradeHistory(root,base);if err!=nil{t.Fatal(err)}
	oldIDs,oldMeanings:=map[string]bool{},map[string]bool{}
	for _,r:=range oldRules{oldIDs[r.ID]=true;oldMeanings[r.meaning()]=true}
	newRules:=map[string]bool{}
	for _,r:=range rules{if !oldIDs[r.ID]&&!oldMeanings[r.meaning()]{newRules[r.Change]=true}}
	changelog,err:=os.ReadFile(filepath.Join(root,"CHANGELOG.md"));if err!=nil{t.Fatal(err)}
	oldLog,_,err:=historicalFile(root,tag,"CHANGELOG.md");if err!=nil{t.Fatal(err)}
	type gap struct{Change string; Rule, Breaking bool}
	var gaps []gap
	for _,c:=range required{
		rule:=newRules[c];line:=newBreakingLine(string(oldLog),string(changelog),c)
		if !rule||!line {gaps=append(gaps,gap{c,rule,line})}
	}
	if len(gaps)>0&&a.hasUpgradeRecord(policy,gaps[0].Change){t.Fatal("indexed evidence differs from actual G-2 helper")}
	for _,c:=range required{if newRules[c]&&newBreakingLine(string(oldLog),string(changelog),c){if !a.hasUpgradeRecord(policy,c){t.Fatalf("index differs on covered: %s",c)};break}}
	type stale struct{ID,Change string}
	var cohortOnly []stale
	publicDecls:=map[string]*types.Package{}
 for _,p:=range publicPackages(published){publicDecls[strings.TrimPrefix(p.PkgPath,publishedPath)]=p.Types}
 for _,r:=range rules {
		if !releasedAPIDeclaration(r.Change,append(slices.Clone(current),before...),publicDecls,modulePath){cohortOnly=append(cohortOnly,stale{r.ID,r.Change})}
	}
	out,err:=json.MarshalIndent(struct{Base,Tag string; CurrentPackages,CurrentPublic,BasePublic,Changes,PublishedChanges int; Excluded map[string][]string; Gaps []gap; CohortOnly []stale}{base,tag,len(current),len(publicPackages(live)),len(publicPackages(historical)),len(changes),len(required),blocked,gaps,cohortOnly},"","  ")
	if err!=nil{t.Fatal(err)}
	if err:=os.WriteFile(os.Getenv("C3_GO_API_REPORT"),out,0600);err!=nil{t.Fatal(err)}
	fmt.Printf("published tag %s, PR base %s; %d/%d current packages typed; %d release changes, %d findings, %d identifiable cohort-only rules\n",tag,base,len(live),len(current),len(required),len(gaps),len(cohortOnly))
}
