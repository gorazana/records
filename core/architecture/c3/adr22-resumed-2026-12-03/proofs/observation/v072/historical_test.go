package appupgrade

import (
	"os"
	"path/filepath"
	"strings"
	"testing"

	"github.com/gorazana/core/console/moduletools/catalogue"
)

func TestReleasedV072RetainedSourceConflicts(t *testing.T) {
	for _, variant := range []string{"catalogue", "package", "package-with-edit"} {
		t.Run(variant, func(t *testing.T) {
			f := setup(t)
			f.previous.version, f.target.version = "v0.7.2", "v0.8.0"
			putCoreManifest(t, f.previous)
			putCoreManifest(t, f.target)
			put(t, f.root, "go.mod", goMod(f.previous.version))
			name := catalogue.RetiredSourcePath
			stub := "stubs/" + name + ".stub"
			dir := os.Getenv("C3_RETAINED_PROBE")
			old := get(t, dir, "old.stub")
			target := get(t, "../..", stub)
			put(t, f.previous.dir, stub, old)
			put(t, f.target.dir, stub, target)
			local := get(t, dir, strings.TrimSuffix(variant, "-with-edit")+".go")
			if strings.HasSuffix(variant, "-with-edit") {
				local += "\n// local change retained under generated header\n"
			}
			put(t, f.root, name, local)
			before := get(t, dir, "lock.json")
			put(t, f.root, "modules.lock.json", before)
			lock, err := catalogue.DecodeLock(strings.NewReader(before))
			if err != nil {
				t.Fatal(err)
			}
			want, err := catalogue.RenderRetired(lock)
			if err != nil {
				t.Fatal(err)
			}
			err = f.invoke(t, f.target.version, false)
			if err == nil || !strings.Contains(err.Error(), "resolve 1 conflicts") || len(f.commands) != 0 ||
				get(t, f.root, name) != local || get(t, f.root, name+".orig") != local ||
				get(t, f.root, name+".rej") != string(want) || get(t, f.root, "modules.lock.json") != before {
				t.Fatalf("real historical source conflict mismatch: %v; %q; %q", err, f.commands, f.out.String())
			}
			put(t, f.root, name, string(want))
			if err := os.Remove(filepath.Join(f.root, name+".rej")); err != nil {
				t.Fatal(err)
			}
			if err := f.invoke(t, f.target.version, false); err != nil {
				t.Fatal(err)
			}
			upgraded, err := catalogue.DecodeLock(strings.NewReader(get(t, f.root, "modules.lock.json")))
			if err != nil {
				t.Fatal(err)
			}
			if err := catalogue.CheckRetiredSource(f.root, upgraded); err != nil {
				t.Fatal(err)
			}
		})
	}
}
