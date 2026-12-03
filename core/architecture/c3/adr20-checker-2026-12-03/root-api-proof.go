package main

import (
    "encoding/json"
    "fmt"
    "go/ast"
    "go/importer"
    "go/parser"
    "go/token"
    "go/types"
    "os"
)

type symbol struct {
    Name string `json:"name"`
    Declaration string `json:"declaration"`
    Value string `json:"value,omitempty"`
}
func main() {
    set := token.NewFileSet()
    var files []*ast.File
    for _, filename := range os.Args[1:] {
        if filename == "--" { continue }
        tree, err := parser.ParseFile(set, filename, nil, 0)
        if err != nil { panic(err) }
        files = append(files, tree)
    }
    cfg := types.Config{Importer: importer.Default()}
    pkg, err := cfg.Check("github.com/gorazana/core", set, files, nil)
    if err != nil { panic(err) }
    var api []symbol
    for _, name := range pkg.Scope().Names() {
        obj := pkg.Scope().Lookup(name)
        if !obj.Exported() { continue }
        item := symbol{Name:name,Declaration:types.ObjectString(obj,func(p *types.Package) string { return p.Path() })}
        if c, ok := obj.(*types.Const); ok { item.Value = c.Val().ExactString() }
        api = append(api,item)
    }
    data, err := json.MarshalIndent(api, "", "  ")
    if err != nil { panic(err) }
    fmt.Println(string(data))
}
