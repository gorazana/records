package archtest

import (
	"encoding/json"
	"fmt"
	"go/types"
	"os"
	"path/filepath"
	"sort"
	"strings"
	"testing"

	"golang.org/x/tools/go/packages"
)

func TestC3FinalSurface(t *testing.T) {
	root, err := filepath.Abs("../..")
	if err != nil {
		t.Fatal(err)
	}
	a, err := loadAudit(Options{Dir: root, Key: "core"}, true)
	if err != nil {
		t.Fatal(err)
	}
	assertTyped := func(label string, pkgs []*packages.Package) {
		t.Helper()
		if len(pkgs) == 0 {
			t.Fatalf("%s: no packages", label)
		}
		for _, p := range pkgs {
			if p.Types == nil || p.IllTyped || len(p.Errors) != 0 {
				t.Fatalf("%s: package %s is not completely typed: %v", label, p.PkgPath, p.Errors)
			}
		}
	}
	assertTyped("current source including tests", a.packages)
	fmt.Printf("Current source completely loaded: %d package variants, %d public packages, %d files; zero exclusions\n", len(a.packages), len(publicPackages(a.packages)), len(a.files))
	api, surfaces := snapshotTypes(a), surfaceInventory(a)
	if os.Getenv("C3_SURFACE_WRITE") == "1" {
		if err := writeSnapshots(root, "testing/archtest/api", api); err != nil {
			t.Fatal(err)
		}
		if err := writeSnapshots(root, "testing/archtest/surfaces", surfaces); err != nil {
			t.Fatal(err)
		}
		fmt.Printf("Wrote %d API snapshots and %d protocol snapshots; baseline, policy and budget files untouched\n", len(api), len(surfaces))
	}
	if os.Getenv("C3_SURFACE_VERIFY") == "1" {
		if err := a.checkSurface(); err != nil {
			t.Fatal(err)
		}
		if len(a.findings) != 0 {
			for _, item := range a.findings {
				t.Errorf("%s %s %s: %s", item.Rule, item.Path, item.Symbol, item.Detail)
			}
		}
		fmt.Printf("Actual checkSurface completed: %d findings\n", len(a.findings))
		return
	}
	base, err := baseReference(root)
	if err != nil {
		t.Fatal(err)
	}
	tag, err := latestReleaseTag(root, base)
	if err != nil {
		t.Fatal(err)
	}
	before, beforePath, err := loadHistorical(root, base)
	if err != nil {
		t.Fatal(err)
	}
	assertTyped("PR base", before)
	fmt.Printf("PR base completely loaded: %s (%d packages)\n", base, len(before))
	published, publishedPath, err := loadHistorical(root, tag)
	if err != nil {
		t.Fatal(err)
	}
	assertTyped("last published release", published)
	fmt.Printf("Published source completely loaded: %s (%d packages)\n", tag, len(published))
	changes := incompatibleAPI(before, a.packages, beforePath, a.modulePath)
	required := releasedAPIChanges(changes, before, published, beforePath, publishedPath)
	fromPublished := incompatibleAPI(published, a.packages, publishedPath, a.modulePath)
	var policy surfacePolicy
	raw, err := os.ReadFile(filepath.Join(root, "testing/archtest/api/policy.json"))
	if err != nil {
		t.Fatal(err)
	}
	if err := json.Unmarshal(raw, &policy); err != nil {
		t.Fatal(err)
	}
	if err := validateMigrationRelease(root, base, policy); err != nil {
		t.Fatal(err)
	}
	if err := a.preservePublishedUpgradeTables(base); err != nil || len(a.findings) != 0 {
		t.Fatalf("published rule history: %v; %v", err, a.findings)
	}
	raw, err = os.ReadFile(filepath.Join(root, policy.UpgradeRules))
	if err != nil {
		t.Fatal(err)
	}
	rules, err := readUpgradeRuleSet(raw, policy.Release)
	if err != nil {
		t.Fatal(err)
	}
	_, oldRules, err := publishedUpgradeHistory(root, base)
	if err != nil {
		t.Fatal(err)
	}
	oldIDs, oldMeanings := map[string]bool{}, map[string]bool{}
	for _, r := range oldRules {
		oldIDs[r.ID] = true
		oldMeanings[r.meaning()] = true
	}
	newRules := map[string]bool{}
	for _, r := range rules {
		if !oldIDs[r.ID] && !oldMeanings[r.meaning()] {
			newRules[r.Change] = true
		}
	}
	changelog, err := os.ReadFile(filepath.Join(root, "CHANGELOG.md"))
	if err != nil {
		t.Fatal(err)
	}
	oldLog, _, err := historicalFile(root, tag, "CHANGELOG.md")
	if err != nil {
		t.Fatal(err)
	}
	type gap struct {
		Change         string
		Rule, Breaking bool
	}
	var gaps []gap
	for _, change := range required {
		rule, breaking := newRules[change], newBreakingLine(string(oldLog), string(changelog), change)
		if !rule || !breaking {
			gaps = append(gaps, gap{change, rule, breaking})
		}
	}
	type stale struct{ ID, Change string }
	var cohortOnly []stale
	publicDecls := map[string]*types.Package{}
	for _, p := range publicPackages(published) {
		publicDecls[strings.TrimPrefix(p.PkgPath, publishedPath)] = p.Types
	}
	declarations := publicPackages(append(append([]*packages.Package{}, a.packages...), before...))
	sort.Slice(declarations, func(i, j int) bool { return len(declarations[i].PkgPath) > len(declarations[j].PkgPath) })
	for _, r := range rules {
		if !releasedAPIDeclaration(r.Change, declarations, publicDecls, a.modulePath) {
			cohortOnly = append(cohortOnly, stale{r.ID, r.Change})
		}
	}
	data, err := json.MarshalIndent(struct {
		Base, PublishedTag                                                                                                                                                        string
		CurrentPackageVariants, CurrentPublicPackages, BasePackages, BasePublicPackages, PublishedPackages, PublishedPublicPackages, SourceFiles, APISnapshots, ProtocolSnapshots int
		Changes, RequiredPublishedChanges, ChangesFromPublished                                                                                                                   []string
		ExcludedPackages                                                                                                                                                          []string
		Gaps                                                                                                                                                                      []gap
		CohortOnly                                                                                                                                                                []stale
	}{base, tag, len(a.packages), len(publicPackages(a.packages)), len(before), len(publicPackages(before)), len(published), len(publicPackages(published)), len(a.files), len(api), len(surfaces), changes, required, fromPublished, []string{}, gaps, cohortOnly}, "", "  ")
	if err != nil {
		t.Fatal(err)
	}
	if err := os.WriteFile(os.Getenv("C3_GO_API_REPORT"), append(data, '\n'), 0600); err != nil {
		t.Fatal(err)
	}
	fmt.Printf("Compared complete source: %d PR-base changes, %d published declarations requiring evidence, %d evidence gaps, %d proven cohort-only records\n", len(changes), len(required), len(gaps), len(cohortOnly))
}
