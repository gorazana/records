"""Add observation only to a disposable exact Core checkout; leave decisions unchanged."""
import hashlib
import json
from pathlib import Path
import sys

core = Path(sys.argv[1]).resolve()
evidence = Path(sys.argv[2]).resolve()
evidence.mkdir(parents=True, exist_ok=True)
path = core / "stubs/scripts/package-paths.mjs"
original = path.read_text(encoding="utf-8")

def replace_once(text, old, new):
    if text.count(old) != 1:
        raise SystemExit("Expected exactly one immutable instrumentation anchor: " + old[:90])
    return text.replace(old, new, 1)

text = replace_once(original, "import { lstatSync,", "import { appendFileSync, lstatSync,")
helper = r"""
// Records-only observation in this disposable runner checkout. Errors in evidence
// writing must not change publication selection or the existing failure mode.
function publicationRead(action) {
 try { return {ok:true,value:action()} }
 catch (error) { return {ok:false,code:error.code ?? null,message:String(error.message)} }
}
function publicationEvidence(kind, details) {
 try {
  const directory = process.env.GORAZANA_PUBLICATION_EVIDENCE
  if (!directory) return
  mkdirSync(directory,{recursive:true})
  const sequence = Date.now()+'-'+process.pid+'-'+randomUUID()
  appendFileSync(join(directory,'publication.jsonl'),JSON.stringify({
   at:new Date().toISOString(),pid:process.pid,kind,...details
  })+'\n')
  if (kind === 'inventory') {
   writeFileSync(join(directory,'inventory-'+sequence+'.go'),details.generated)
   writeFileSync(join(directory,'lock-'+sequence+'.json'),readFileSync(join(details.root,'modules.lock.json')))
  }
 } catch {}
}
"""
text = replace_once(text, "function readWindowsLinkType(directory) {", helper + "\nfunction readWindowsLinkType(directory) {")
old = r""" return execFileSync(executable,['-NoLogo','-NoProfile','-NonInteractive','-File',
  fileURLToPath(new URL('./publication-link-type.ps1',import.meta.url)),'-LiteralPath',directory],
  {encoding:'utf8',timeout:3000,maxBuffer:1024,windowsHide:true}).trim()"""
new = r""" const started = Date.now()
 try {
  const stdout = execFileSync(executable,['-NoLogo','-NoProfile','-NonInteractive','-File',
   fileURLToPath(new URL('./publication-link-type.ps1',import.meta.url)),'-LiteralPath',directory],
   {encoding:'utf8',timeout:3000,maxBuffer:1024,windowsHide:true})
  publicationEvidence('native-link-probe',{directory,durationMs:Date.now()-started,outcome:'success',stdout})
  return stdout.trim()
 } catch (error) {
  publicationEvidence('native-link-probe',{directory,durationMs:Date.now()-started,outcome:'error',
   code:error.code ?? null,status:error.status ?? null,signal:error.signal ?? null,
   stdout:String(error.stdout ?? ''),stderr:String(error.stderr ?? ''),message:String(error.message)})
  throw error
 }"""
text = replace_once(text, old, new)
text = replace_once(text, "function recordedPublication(root, directory, entry) {",
                    "function recordedPublicationOriginal(root, directory, entry) {")
wrapper = r"""
function recordedPublication(root, directory, entry) {
 const accepted = recordedPublicationOriginal(root,directory,entry)
 const leaf = join(root,directory)
 publicationEvidence('admission',{root,directory,entry:entry ?? null,leaf,accepted,
  leafType:publicationRead(()=>{const info=lstatSync(leaf);return {symbolic:info.isSymbolicLink(),directory:info.isDirectory()}}),
  target:publicationRead(()=>realpathSync(leaf)),
  recorded:publicationRead(()=>realpathSync(resolve(root,entry.from))),
  lock:publicationRead(()=>readFileSync(join(root,'modules.lock.json'),'utf8'))})
 return accepted
}

"""
text = replace_once(text, "function validateInventory(inventory) {",
                    wrapper + "function validateInventory(inventory) {")
text = replace_once(text, " return render({sources,publications})",
                    " const generated = render({sources,publications})\n publicationEvidence('inventory',{root,sources,publications,generated})\n return generated")
if text.count("timeout:3000") != 1 or "catch { return false }" not in text:
    raise SystemExit("Original budget and fail-closed decision must remain")
path.write_text(text, encoding="utf-8", newline="\n")
(evidence / "package-paths.original.mjs").write_text(original, encoding="utf-8", newline="\n")
(evidence / "instrumentation.json").write_text(json.dumps({
    "core": str(core), "instrumented": str(path),
    "originalSha256": hashlib.sha256(original.encode()).hexdigest(),
    "instrumentedSha256": hashlib.sha256(text.encode()).hexdigest(),
    "timeoutMs": 3000, "decisionChanges": False,
}, indent=2) + "\n", encoding="utf-8")
print("Observation-only instrumentation applied; 3000 ms native probe and all guards retained.")
