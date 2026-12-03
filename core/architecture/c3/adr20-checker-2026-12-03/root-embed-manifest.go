package main

import (
    "crypto/sha256"
    "encoding/hex"
    "encoding/json"
    "fmt"
    "io/fs"
    "os"
    "reflect"

    core "github.com/gorazana/core"
)

type entry struct {
    Path string `json:"path"`
    Mode string `json:"mode"`
    Bytes int `json:"bytes,omitempty"`
    SHA256 string `json:"sha256,omitempty"`
}
type tree struct {
    Type string `json:"type"`
    Files int `json:"files"`
    Bytes int `json:"bytes"`
    Entries []entry `json:"entries"`
}
func inspect(value fs.FS) tree {
    out := tree{Type: reflect.TypeOf(value).String()}
    err := fs.WalkDir(value, ".", func(path string, d fs.DirEntry, err error) error {
        if err != nil { return err }
        info, err := d.Info()
        if err != nil { return err }
        item := entry{Path:path, Mode:info.Mode().String()}
        if !d.IsDir() {
            data, err := fs.ReadFile(value, path)
            if err != nil { return err }
            digest := sha256.Sum256(data)
            item.Bytes = len(data)
            item.SHA256 = hex.EncodeToString(digest[:])
            out.Files++
            out.Bytes += len(data)
        }
        out.Entries = append(out.Entries, item)
        return nil
    })
    if err != nil { panic(err) }
    return out
}
func main() {
    result := struct {
        ModulePath string `json:"module_path"`
        Stubs tree `json:"stubs"`
        Resources tree `json:"resources"`
    }{core.ModulePath, inspect(core.Stubs), inspect(core.Resources)}
    data, err := json.MarshalIndent(result, "", "  ")
    if err != nil { panic(err) }
    if _, err = fmt.Fprintln(os.Stdout, string(data)); err != nil { panic(err) }
}
