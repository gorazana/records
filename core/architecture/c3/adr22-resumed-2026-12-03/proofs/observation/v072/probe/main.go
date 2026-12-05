package main
import (
 "os"
 "github.com/gorazana/core/console/moduletools/catalogue"
 "github.com/gorazana/core/internal/apppackages"
)
func main(){
 f,err:=os.Open("../lock.json");if err!=nil {panic(err)}
 lock,err:=catalogue.DecodeLock(f);if err!=nil{panic(err)}
 for name, render:=range map[string]func(catalogue.Lock)([]byte,error){"catalogue":catalogue.RenderRetired,"package":apppackages.RenderRetired} {
  data,err:=render(lock);if err!=nil{panic(err)}
  if err:=os.WriteFile("../"+name+".go",data,0600);err!=nil{panic(err)}
 }
}
