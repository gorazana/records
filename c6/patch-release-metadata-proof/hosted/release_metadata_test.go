package archtest

import (
	"fmt"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// These cases exercise real historical Go types and matching source descriptors.
// The snapshot is refreshed, so it cannot be the reason an API change is accepted.
func TestR14PatchReleaseMetadata(t *testing.T) {
	for _, tc := range []struct{ name, before, after, tag string }{
		{"first patch", "0.8.0", "0.8.1", ""},
		{"later patch", "0.8.9", "0.8.10", ""},
		{"published patch", "0.8.0", "0.8.1", "refs/tags/v0.8.1"},
	} {
		t.Run(tc.name, func(t *testing.T) {
			a := r14PatchFixture(t, r14PatchCase{before: tc.before, after: tc.after})
			t.Setenv("GITHUB_REF", tc.tag)
			assertNoSurfaceFindings(t, a)
		})
	}
}

func TestR14PatchReleaseMetadataPreservesG2(t *testing.T) {
	for _, tc := range []r14PatchCase{
		{name: "ordinary constant also changes", afterExtra: "const Ordinary = 2\n"},
		{name: "constant removed", afterDeclaration: "// CoreVersion removed\n"},
		{name: "constant becomes typed", afterDeclaration: "const CoreVersion string = \"0.8.1\"\n"},
		{name: "constant becomes variable", afterDeclaration: "var CoreVersion = \"0.8.1\"\n"},
		{name: "other package CoreVersion", otherPackage: true},
		{name: "other module CoreVersion", otherModule: true},
		{name: "reverse patch", before: "0.8.2", after: "0.8.1"},
		{name: "next minor", after: "0.9.0"},
		{name: "next major", after: "1.0.0"},
		{name: "malformed source version", after: "0.08.1"},
		{name: "prerelease source version", after: "0.8.1-rc.1"},
		{name: "build metadata source version", after: "0.8.1+local"},
		{name: "malformed previous version", before: "v0.8.0"},
		{name: "previous descriptor mismatch", beforeManifest: r14Descriptor("0.7.0")},
		{name: "current descriptor mismatch", afterManifest: r14Descriptor("0.8.0")},
		{name: "missing previous descriptor", missingBeforeManifest: true},
		{name: "missing current descriptor", missingAfterManifest: true},
		{name: "malformed descriptor", afterManifest: "{not JSON"},
		{name: "wrong schema", afterManifest: strings.Replace(r14Descriptor("0.8.1"), "\"schema\":2", "\"schema\":1", 1)},
		{name: "wrong key", afterManifest: strings.Replace(r14Descriptor("0.8.1"), "\"key\":\"core\"", "\"key\":\"other\"", 1)},
		{name: "wrong package", afterManifest: strings.Replace(r14Descriptor("0.8.1"), "github.com/gorazana/core", "example.test/core", 1)},
	} {
		t.Run(tc.name, func(t *testing.T) {
			a := r14PatchFixture(t, tc)
			if err := a.checkSurface(); err != nil {
				t.Fatal(err)
			}
			assertSurfaceFinding(t, a, "G-2")
		})
	}
}

type r14PatchCase struct {
	name, before, after, beforeManifest, afterManifest string
	afterDeclaration, afterExtra                       string
	otherPackage, otherModule                          bool
	missingBeforeManifest, missingAfterManifest        bool
}

func r14Descriptor(version string) string {
	return fmt.Sprintf(`{"schema":2,"key":"core","package":"github.com/gorazana/core","version":%q}`, version)
}

func r14PatchFixture(t *testing.T, tc r14PatchCase) *audit {
	t.Helper()
	t.Setenv("GITHUB_REF", "")
	if tc.before == "" {
		tc.before = "0.8.0"
	}
	if tc.after == "" {
		tc.after = "0.8.1"
	}
	modulePath, sourcePath, packageName := "github.com/gorazana/core", "module/core_version.go", "module"
	if tc.otherModule {
		modulePath = "example.test/sample"
	}
	if tc.otherPackage {
		sourcePath, packageName = "other/core_version.go", "other"
	}
	declaration := func(version string) string { return fmt.Sprintf("const CoreVersion = %q\n", version) }
	files := map[string]string{
		"go.mod":   "module " + modulePath + "\n\ngo 1.26.11\n",
		sourcePath: "package " + packageName + "\n" + declaration(tc.before) + "const Ordinary = 1\n",
	}
	if !tc.missingBeforeManifest {
		descriptor := tc.beforeManifest
		if descriptor == "" {
			descriptor = r14Descriptor(tc.before)
		}
		files["providers/module.json"] = descriptor
	}
	before := parseFixture(t, files, !tc.otherModule)
	write := func(a *audit) {
		t.Helper()
		if err := writeSnapshots(a.root, "testing/archtest/api", snapshotTypes(a)); err != nil {
			t.Fatal(err)
		}
		if err := writeSnapshots(a.root, "testing/archtest/surfaces", surfaceInventory(a)); err != nil {
			t.Fatal(err)
		}
	}
	write(before)
	policyReviewWrite(t, before.root, "testing/archtest/api/policy.json", surfacePolicy{
		Phase: "migration", Release: "v0.8.0", UpgradeRules: "internal/upgradepkg/rules/v0.8.0.json",
	})
	gitFixture(t, before.root, "init", "-q")
	base := policyReviewCommit(t, before.root, "published Core source version")
	tag := "v" + tc.before
	if !fullCoreReleaseTag.MatchString(tag) {
		tag = "v0.8.0"
	}
	gitFixture(t, before.root, "tag", tag)
	t.Setenv("GORAZANA_ARCHTEST_BASE", base)
	afterDeclaration, extra := tc.afterDeclaration, tc.afterExtra
	if afterDeclaration == "" {
		afterDeclaration = declaration(tc.after)
	}
	if extra == "" {
		extra = "const Ordinary = 1\n"
	}
	files = map[string]string{
		"go.mod":   "module " + modulePath + "\n\ngo 1.26.11\n",
		sourcePath: "package " + packageName + "\n" + afterDeclaration + extra,
	}
	if !tc.missingAfterManifest {
		descriptor := tc.afterManifest
		if descriptor == "" {
			descriptor = r14Descriptor(tc.after)
		}
		files["providers/module.json"] = descriptor
	}
	a := parseFixture(t, files, !tc.otherModule)
	// Historical types come from before.root; candidate types are freshly parsed.
	a.root = before.root
	for name, content := range files {
		policyReviewWrite(t, a.root, name, content)
	}
	if tc.missingAfterManifest && !tc.missingBeforeManifest {
		// Keep the candidate filesystem consistent with the parsed file set.
		if err := os.Remove(filepath.Join(a.root, "providers/module.json")); err != nil {
			t.Fatal(err)
		}
	}
	write(a)
	return a
}
