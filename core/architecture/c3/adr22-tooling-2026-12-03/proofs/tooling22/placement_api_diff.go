package main

import (
 "fmt"
 "go/ast"
 "go/parser"
 "go/token"
 "go/types"
 "golang.org/x/exp/apidiff"
)
func check(src string) *types.Package {
 fset:=token.NewFileSet()
 f,err:=parser.ParseFile(fset,"api.go",src,0);if err!=nil {panic(err)}
 pkg,err:=(&types.Config{}).Check("github.com/gorazana/core/console/moduletools/scaffold",fset,[]*ast.File{f},nil);if err!=nil {panic(err)}
 return pkg
}
func main(){
 old:=check(`package scaffold
type Data struct {Name, Title, ModulePath, CorePath, Group, Package, DefaultGroup string; Plain bool}
func RenderPackage(string,string,string)(map[string][]byte,error){return nil,nil}
func RenderPackageStorage(string,string,string,string)(map[string][]byte,error){return nil,nil}
`)
 next:=check(`package scaffold
type Data struct {Name, Title, ModulePath, CorePath, Group, Package string; Plain bool}
func RenderPackage(string,string)(map[string][]byte,error){return nil,nil}
func RenderPackageStorage(string,string,string)(map[string][]byte,error){return nil,nil}
`)
 for _,c:=range apidiff.ModuleChanges(&apidiff.Module{Path:"github.com/gorazana/core",Packages:[]*types.Package{old}},&apidiff.Module{Path:"github.com/gorazana/core",Packages:[]*types.Package{next}}).Changes {if !c.Compatible {fmt.Println(c.Message)}}
}
