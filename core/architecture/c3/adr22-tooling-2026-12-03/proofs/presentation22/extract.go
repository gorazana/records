package main

import (
 "bytes"
 "crypto/sha256"
 "encoding/json"
 "fmt"
 "go/ast"
 "go/format"
 "go/parser"
 "go/token"
 "os"
 "path"
 "path/filepath"
 "strconv"
)

type selection map[string][]string
func main() {
 if len(os.Args)!=4 { panic("usage: extract sourceRoot outputRoot selectionJSON") }
 root,out,spec:=os.Args[1],os.Args[2],os.Args[3]
 raw,err:=os.ReadFile(spec); must(err)
 var selections selection; must(json.Unmarshal(raw,&selections))
 receipts:=map[string]any{}
 for file,names:=range selections {
  content,err:=os.ReadFile(filepath.Join(root,file));must(err)
  fset:=token.NewFileSet(); parsed,err:=parser.ParseFile(fset,file,content,parser.ParseComments);must(err)
  wanted:=map[string]bool{};for _,name:=range names {wanted[name]=true}
  decls:=[]ast.Decl{}; found:=map[string]bool{}; chosen:=[]string{}
  for _,decl:=range parsed.Decls {
   declNames:=[]string{}
   switch d:=decl.(type) {
   case *ast.FuncDecl:
    name:=d.Name.Name
    if d.Recv!=nil { var receiver bytes.Buffer;must(format.Node(&receiver,fset,d.Recv.List[0].Type));name="("+receiver.String()+")."+name }
    declNames=append(declNames,name)
   case *ast.GenDecl:
    if d.Tok==token.IMPORT {continue}
    for _,spec:=range d.Specs {switch s:=spec.(type) {case *ast.TypeSpec:declNames=append(declNames,s.Name.Name);case *ast.ValueSpec:for _,name:=range s.Names {declNames=append(declNames,name.Name)}}}
   }
   take:=wanted["*"]
   for _,name:=range declNames {if wanted[name] {take=true;found[name]=true}}
   if take {decls=append(decls,decl);chosen=append(chosen,declNames...)}
  }
  for name:=range wanted {if name!="*"&&!found[name] {panic(file+": missing declaration "+name)}}
  identifiers:=map[string]bool{}
  for _,decl:=range decls {ast.Inspect(decl,func(n ast.Node)bool {if sel,ok:=n.(*ast.SelectorExpr);ok {if ident,ok:=sel.X.(*ast.Ident);ok {identifiers[ident.Name]=true}};return true})}
  specs:=[]ast.Spec{}
  for _,imp:=range parsed.Imports {pkg,err:=strconv.Unquote(imp.Path.Value);must(err);name:=path.Base(pkg);if imp.Name!=nil {name=imp.Name.Name};if identifiers[name]||name=="_"||name=="." {specs=append(specs,imp)}}
  if len(specs)>0 {decls=append([]ast.Decl{&ast.GenDecl{Tok:token.IMPORT,Specs:specs}},decls...)}
  result:=&ast.File{Name:parsed.Name,Decls:decls}
  var output bytes.Buffer;must(format.Node(&output,fset,result))
  destination:=filepath.Join(out,file);must(os.MkdirAll(filepath.Dir(destination),0755));must(os.WriteFile(destination,output.Bytes(),0644))
  receipts[file]=map[string]any{"source_sha256":fmt.Sprintf("%x",sha256.Sum256(content)),"selected_sha256":fmt.Sprintf("%x",sha256.Sum256(output.Bytes())),"declarations":chosen}
 }
 encoded,err:=json.MarshalIndent(receipts,"","  ");must(err);fmt.Println(string(encoded))
}
func must(err error){if err!=nil {panic(err)}}
