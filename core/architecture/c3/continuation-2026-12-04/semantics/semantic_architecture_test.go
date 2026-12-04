package archtest

import (
	"encoding/json"
	"fmt"
	"os"
	"path/filepath"
	"testing"
)

func TestC3SemanticArchitecture(t *testing.T) {
	root, err := filepath.Abs("../..")
	if err != nil {
		t.Fatal(err)
	}
	a, err := loadAudit(Options{Dir: root, Key: "core"}, true)
	if err != nil {
		t.Fatal(err)
	}
	for _, p := range a.packages {
		if p.Types == nil || p.IllTyped || len(p.Errors) != 0 {
			t.Fatalf("source package is not completely typed: %s %v", p.PkgPath, p.Errors)
		}
	}
	a.checkNames()
	a.checkMechanisms()
	selectRules := func(all []finding) []finding {
		var selected []finding
		for _, item := range all {
			if item.Rule == "B-1" || item.Rule == "B-7" || item.Rule == "D-5" {
				selected = append(selected, item)
			}
		}
		return selected
	}
	baseline, err := readBaselines(filepath.Join(root, "testing/archtest/baseline"))
	if err != nil {
		t.Fatal(err)
	}
	active := selectRules(a.activeFindings())
	selectedBaseline := selectRules(baseline)
	newFindings := unbaselined(active, selectedBaseline)
	report := struct {
		PackageVariants, SourceFiles int
		Active, Baseline, Unbaselined []finding
	}{len(a.packages), len(a.files), active, selectedBaseline, newFindings}
	raw, err := json.MarshalIndent(report, "", "  ")
	if err != nil {
		t.Fatal(err)
	}
	if err := os.WriteFile(os.Getenv("C3_ARCH_REPORT"), append(raw, '\n'), 0600); err != nil {
		t.Fatal(err)
	}
	counts := map[string]int{}
	for _, item := range newFindings {
		counts[item.Rule]++
		t.Error(fmt.Sprintf("%s %s:%d [%s] %s", item.Rule, item.Path, item.Line, item.Symbol, item.Detail))
	}
	t.Logf("Complete source load: %d variants, %d files, no exclusions. B-1/B-7/D-5: %d active, %d baseline, %d unbaselined (%v). Other architecture rules were not run.", len(a.packages), len(a.files), len(active), len(selectedBaseline), len(newFindings), counts)
}
