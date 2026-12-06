import assert from 'node:assert/strict'
import { copyFileSync, mkdirSync, mkdtempSync, readFileSync, realpathSync, symlinkSync, writeFileSync } from 'node:fs'
import { join, resolve } from 'node:path'
import { tmpdir } from 'node:os'
import { pathToFileURL } from 'node:url'
import { createHash } from 'node:crypto'

assert.equal(process.platform,'win32','This diagnostic must execute on a hosted Windows runner')
const core = resolve(process.argv[2]), checkout = realpathSync(resolve(process.argv[3]))
const evidence = resolve(process.argv[4])
mkdirSync(evidence,{recursive:true})
process.env.GORAZANA_PUBLICATION_EVIDENCE = evidence
const parent = mkdtempSync(join(tmpdir(),'gorazana-native-probe-control-'))
const root = join(parent,'app'), scripts = join(parent,'scripts')
for (const directory of [join(root,'core'),join(root,'modules'),join(root,'bootstrap'),scripts]) mkdirSync(directory,{recursive:true})
for (const name of ['package-paths.mjs','module-names.json','publication-link-type.ps1']) {
 copyFileSync(join(core,'stubs','scripts',name),join(scripts,name))
}
const leaf = join(root,'modules','access')
symlinkSync(checkout,leaf,'dir')
const lock = {schema:1,source:{
 url:'https://github.com/gorazana/core.git',ref:'v0.8.0',commit:'1732258b21761fb34f91f35c1bc6329e2555caa2'
},modulePath:'example.test/publicationprobe',modules:{access:{origin:'linked',from:checkout}},retired:{}}
writeFileSync(join(root,'modules.lock.json'),JSON.stringify(lock,null,2)+'\n')
const actualTarget = realpathSync(leaf), recordedTarget = realpathSync(resolve(root,lock.modules.access.from))
assert.equal(actualTarget,recordedTarget)
const {packagePathsOutput} = await import(pathToFileURL(join(scripts,'package-paths.mjs')).href)
const parseInventory = output => JSON.parse(output.split('\n').find(line=>line.startsWith('// Path inventory: ')).slice('// Path inventory: '.length))
const baselineText = packagePathsOutput(root,{access:'modules/access'})
const baseline = parseInventory(baselineText)
writeFileSync(join(evidence,'controlled-baseline.go'),baselineText)
assert.equal(baseline.publications.access,'modules/access','A normal real symbolic link with matching lock must be writable')
const helperPath = join(scripts,'publication-link-type.ps1')
const originalHelper = readFileSync(helperPath,'utf8')
const anchor = "$ErrorActionPreference = 'Stop'"
assert.equal(originalHelper.split(anchor).length,2)
const delayedHelper = originalHelper.replace(anchor,anchor+'\nStart-Sleep -Seconds 4')
writeFileSync(helperPath,delayedHelper)
writeFileSync(join(evidence,'controlled-delayed-publication-link-type.ps1'),delayedHelper)
const before = readFileSync(join(evidence,'publication.jsonl'),'utf8').trim().split('\n').length
const started = Date.now()
const delayedText = packagePathsOutput(root,{access:'modules/access'})
const delayed = parseInventory(delayedText)
const durationMs = Date.now()-started
writeFileSync(join(evidence,'controlled-delayed.go'),delayedText)
const events = readFileSync(join(evidence,'publication.jsonl'),'utf8').trim().split('\n').slice(before).map(JSON.parse)
const timeout = events.find(event=>event.kind==='native-link-probe' && event.directory===leaf && event.outcome==='error' && event.code==='ETIMEDOUT')
assert.ok(timeout,'The actual native helper must throw ETIMEDOUT under its unchanged 3000 ms budget')
assert.equal(delayed.sources.access,'modules/access')
assert.equal(Object.hasOwn(delayed.publications,'access'),false,'Existing fail-closed probe omits this valid publication after timeout')
assert.equal(realpathSync(leaf),realpathSync(checkout),'Controlled helper delay must not alter the linked path')
const receipt = {
 status:'PASS',meaning:'Controlled reproduction of existing timeout refusal; this is not proof that the historical release job timed out.',
 root,leaf,checkout,actualTarget,recordedTarget,equalRealpaths:actualTarget===recordedTarget,
 baseline,delayed,durationMs,nativeTimeout:timeout,
 unchangedBudgetMs:3000,controlledDelaySeconds:4,
 originalHelperSha256:createHash('sha256').update(originalHelper).digest('hex'),
 delayedHelperSha256:createHash('sha256').update(delayedHelper).digest('hex'),
 productHelperUnchanged:readFileSync(join(core,'stubs','scripts','publication-link-type.ps1'),'utf8')===originalHelper
}
assert.equal(receipt.productHelperUnchanged,true)
writeFileSync(join(evidence,'controlled-probe-receipt.json'),JSON.stringify(receipt,null,2)+'\n')
writeFileSync(join(evidence,'controlled-lock.json'),JSON.stringify(lock,null,2)+'\n')
console.log('CONTROLLED_ETIMEDOUT_PASS '+JSON.stringify(receipt))
