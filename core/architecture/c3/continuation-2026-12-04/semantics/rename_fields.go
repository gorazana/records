package main

import (
	"crypto/sha256"
	"encoding/json"
	"flag"
	"fmt"
	"go/ast"
	"go/token"
	"go/types"
	"os"
	"path/filepath"
	"sort"
	"strings"

	"golang.org/x/tools/go/packages"
)

type target struct {
	Package, Struct, Before, After string
}

type edit struct {
	Offset, End, Line, Column int
	Before, After             string
}

type fileRecord struct {
	Path, BeforeSHA256, AfterSHA256 string
	Edits                           []edit
}

func main() {
	dir := flag.String("dir", "", "Core checkout")
	report := flag.String("report", "", "JSON report")
	write := flag.Bool("write", false, "apply object-bound edits")
	flag.Parse()
	if *dir == "" || *report == "" {
		panic("dir and report are required")
	}
	root, err := filepath.Abs(*dir)
	check(err)
	fset := token.NewFileSet()
	pkgs, err := packages.Load(&packages.Config{
		Dir: root, Fset: fset, Tests: true,
		Mode: packages.LoadSyntax | packages.NeedModule | packages.NeedForTest,
	}, "./...")
	check(err)
	if packages.PrintErrors(pkgs) != 0 {
		panic("source must load without errors before renaming")
	}
	targets := []target{
		{"github.com/gorazana/core/console/moduletools/catalogue", "ScopedNames", "Landlord", "Installation"},
		{"github.com/gorazana/core/console/moduletools/purge", "Target", "LandlordTables", "InstallationTables"},
		{"github.com/gorazana/core/console/moduletools/purge", "Target", "LandlordMigrations", "InstallationMigrations"},
	}
	identity := func(obj types.Object) string {
		pos := fset.Position(obj.Pos())
		return fmt.Sprintf("%s:%d", pos.Filename, pos.Offset)
	}
	objects := map[string]target{}
	for _, want := range targets {
		found := false
		for _, p := range pkgs {
			if p.PkgPath != want.Package || p.Types == nil {
				continue
			}
			obj := p.Types.Scope().Lookup(want.Struct)
			if obj == nil {
				panic("missing type " + want.Struct)
			}
			structure, ok := obj.Type().Underlying().(*types.Struct)
			if !ok {
				panic("target is not a struct")
			}
			for i := 0; i < structure.NumFields(); i++ {
				field := structure.Field(i)
				if field.Name() == want.Before {
					objects[identity(field)] = want
					found = true
				}
			}
		}
		if !found {
			panic("missing field " + want.Struct + "." + want.Before)
		}
	}
	byFile := map[string]map[int]edit{}
	for _, p := range pkgs {
		if p.Types == nil || p.IllTyped || p.TypesInfo == nil {
			panic("not completely typed: " + p.PkgPath)
		}
		for _, bindings := range []map[*ast.Ident]types.Object{p.TypesInfo.Defs, p.TypesInfo.Uses} {
			for id, obj := range bindings {
				field, ok := obj.(*types.Var)
				if !ok || !field.IsField() {
					continue
				}
				want, ok := objects[identity(field)]
				if !ok {
					continue
				}
				pos, end := fset.Position(id.Pos()), fset.Position(id.End())
				if id.Name != want.Before || !strings.HasPrefix(pos.Filename, root+string(os.PathSeparator)) || end.Filename != pos.Filename {
					panic("unexpected bound identifier location")
				}
				if byFile[pos.Filename] == nil {
					byFile[pos.Filename] = map[int]edit{}
				}
				byFile[pos.Filename][pos.Offset] = edit{pos.Offset, end.Offset, pos.Line, pos.Column, want.Before, want.After}
			}
		}
	}
	var records []fileRecord
	for filename, positions := range byFile {
		var edits []edit
		for _, e := range positions {
			edits = append(edits, e)
		}
		sort.Slice(edits, func(i, j int) bool { return edits[i].Offset > edits[j].Offset })
		raw, err := os.ReadFile(filename)
		check(err)
		before := fmt.Sprintf("%x", sha256.Sum256(raw))
		for _, e := range edits {
			if string(raw[e.Offset:e.End]) != e.Before {
				panic("source changed while preparing rename")
			}
			raw = append(append(append([]byte{}, raw[:e.Offset]...), e.After...), raw[e.End:]...)
		}
		if *write {
			check(os.WriteFile(filename, raw, 0644))
		}
		rel, err := filepath.Rel(root, filename)
		check(err)
		records = append(records, fileRecord{filepath.ToSlash(rel), before, fmt.Sprintf("%x", sha256.Sum256(raw)), edits})
	}
	sort.Slice(records, func(i, j int) bool { return records[i].Path < records[j].Path })
	data, err := json.MarshalIndent(struct {
		Root            string
		Applied         bool
		PackageVariants int
		Targets         []target
		Files           []fileRecord
	}{root, *write, len(pkgs), targets, records}, "", "  ")
	check(err)
	check(os.WriteFile(*report, append(data, '\n'), 0600))
	fmt.Printf("Loaded %d package variants without exclusions; %d exact field declarations in %d files; applied=%v\n", len(pkgs), len(targets), len(records), *write)
}

func check(err error) {
	if err != nil {
		panic(err)
	}
}
