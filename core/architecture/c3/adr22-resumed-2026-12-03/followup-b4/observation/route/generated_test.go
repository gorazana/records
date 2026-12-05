package appui

import (
	"bytes"
	"os"
	"os/exec"
	"path/filepath"
	"testing"
)

func TestGeneratedPublishedHelpRoute(t *testing.T) {
	root, goTool := generatedApplicationForBootstrap(t)
	// The generic bootstrap harness adds an inspection-only module without
	// a publication directory. Use the real default Core-only composition.
	modules := filepath.Join(root, "bootstrap/modules.go")
	sourceModules, err := os.ReadFile(modules)
	if err != nil {
		t.Fatal(err)
	}
	sourceModules = bytes.Replace(sourceModules, []byte("\nfixture \"github.com/gorazana/ui-react/fixtures/described-module\""), nil, 1)
	sourceModules = bytes.Replace(sourceModules, []byte("\nfixture.Module(),"), nil, 1)
	if err := os.WriteFile(modules, sourceModules, 0644); err != nil {
		t.Fatal(err)
	}
	raw, err := os.ReadFile("../../stubs/bootstrap/app.go.stub")
	if err != nil {
		t.Fatal(err)
	}
	raw = bytes.ReplaceAll(raw, []byte(`"starter/`), []byte(`"example.test/uiapp/`))
	if err := os.WriteFile(filepath.Join(root, "bootstrap/app.go"), raw, 0644); err != nil {
		t.Fatal(err)
	}
	if err := os.WriteFile(filepath.Join(root, "bootstrap/ui.go"), []byte("package bootstrap\nimport \"github.com/goravel/framework/contracts/foundation\"\nfunc configureUI(foundation.Application) error { return nil }\n"), 0644); err != nil {
		t.Fatal(err)
	}
	for _, check := range []bool{true, false, true} {
		args := []string{"run", "-mod=mod", ".", "artisan", "routes:generate"}
		if check {
			args = append(args, "--check")
		}
		cmd := exec.CommandContext(t.Context(), goTool, args...)
		cmd.Dir = root
		cmd.Env = append(os.Environ(), "GOWORK=off", "GOTOOLCHAIN=local", "GOPROXY=off", "GOSUMDB=off", "CACHE_STORE=memory", "APP_ENV=local", "APP_KEY=0123456789abcdef0123456789abcdef")
		if out, err := cmd.CombinedOutput(); err != nil {
			t.Fatalf("actual artisan routes:generate: %v\n%s", err, out)
		} else {
			t.Log(string(out))
		}
	}
	source, err := os.ReadFile(filepath.Join(root, "core/resources/js/routes.generated.ts"))
	if err != nil {
		t.Fatal(err)
	}
	if !bytes.Contains(source, []byte("route<'key', 'get'>('core.workspace.help.article', 'get', '/api/help/articles/{key}')")) {
		t.Fatalf("article route absent: %s", source)
	}
	if err := os.WriteFile(filepath.Join(os.Getenv("C3_B4_ROUTES"), "routes.generated.ts"), source, 0600); err != nil {
		t.Fatal(err)
	}
}
