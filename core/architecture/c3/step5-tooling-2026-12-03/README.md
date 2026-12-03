# C3 step-5 tooling checkpoint — 3 December 2026

**Partial implementation checkpoint. Complete step-5 integration remains FAIL/PENDING.**
The reviewed source slices, their passing bounded checks, the failing complete
gates, withdrawn proposals and outstanding owner questions are retained here.
This record does not accept a new release, complete generated application,
Windows run or companion-package cohort.

The working stack is Go **1.26.11**, Goravel **v1.18.0**, Wails **v3.0.0** and
Node **22.23.5**. The checkpoint was assembled from existing evidence without
rerunning source tests. Production source and current owner decisions remain
in Core. [The status ledger](status-ledger.json) gives exact source/tree
identities, qualifications and outstanding questions; [captured PR metadata
and verbatim bodies](current-prs.json) preserve the public statements at capture.
An older body or phase receipt can still say “pending” after a later receipt
resolved that particular item. The source-qualified updates below govern this
checkpoint, without changing the historical receipt bytes.

## Published source inventory

Every source link is immutable. The ledger records full commit and tree hashes.
Open PRs are proposals; their synthetic merge previews are not completed merges.

| Core PR | Bounded concern | Published source | State at checkpoint |
| --- | --- | --- | --- |
| [#80](https://github.com/gorazana/core/pull/80) | Schema-2 scaffold, typed extension points and development fallback | [10e1ff84](https://github.com/gorazana/core/commit/10e1ff849bfafc3a34d4a9bc13310c174aa0a93f) | Draft; complete generation held |
| [#82](https://github.com/gorazana/core/pull/82) | R2 diagnostics and actual default-store configuration authority | [de5dad22](https://github.com/gorazana/core/commit/de5dad22f15905dd003d58ce008b57f5176d8778) | Draft; C-6/store-mapping questions remain |
| [#84](https://github.com/gorazana/core/pull/84) | Typed capability version in historical upgrader | [6d1bdde8](https://github.com/gorazana/core/commit/6d1bdde8fd5f2c2473c4dba0c791267f43de271c) | Draft; explicit release-base G-2 failure retained |
| [#85](https://github.com/gorazana/core/pull/85) | Stand-in descriptors, points and direct installation ports | [3241ea72](https://github.com/gorazana/core/commit/3241ea72b4f0b24df37b40757d54cd2186e990cb) | Draft; permission reader held |
| [#86](https://github.com/gorazana/core/pull/86) | Browser fixtures use their owning application | [b4ee7621](https://github.com/gorazana/core/commit/b4ee7621da8c61e3febed1ccf9b698adfd04d536) | Draft; no browser execution claim |
| [#87](https://github.com/gorazana/core/pull/87) | Strict apppackages reader and manifest-driven target copying | [7922861c](https://github.com/gorazana/core/commit/7922861cffc022d8518366f9271ab31044ebb11f) | Draft; observed facts and acquisition held |
| [#91](https://github.com/gorazana/core/pull/91) | ADR-21 integration upgrade plans and real-Go completion | [ba07823b](https://github.com/gorazana/core/commit/ba07823b3a3663f7bebabc10a721603fb5b7ba47) | Draft; complete cohort acceptance pending |
| [#92](https://github.com/gorazana/core/pull/92) | UI compiler consumer and fixture adaptation | [7479e846](https://github.com/gorazana/core/commit/7479e84654f75afa13cefc7b3974fefa026e4c2c) | Draft; full appui fixture failures retained |
| [#93](https://github.com/gorazana/core/pull/93) | Runtime source/publication maps, with ancestor-path correction | [57f7e441](https://github.com/gorazana/core/commit/57f7e441fa8e2f69daa0eb223f73d5a1c337ec78) | Draft; linked publication and full bootstrap held |
| [#94](https://github.com/gorazana/core/pull/94) | Safe route-output replacement | [6dc0b787](https://github.com/gorazana/core/commit/6dc0b787d2dae212de6c531bc526e59b5ad93d1c) | Open; bounded review/tests pass |
| [#95](https://github.com/gorazana/core/pull/95) | Tracked-file formatting gate | [cc9c51eb](https://github.com/gorazana/core/commit/cc9c51ebfa652dfa28dbfa3a0e5676673a2df281) | Merged into main at `a538887185960488eb9cd91a319ed74fa617f709` |
| [#96](https://github.com/gorazana/core/pull/96) | Ordinary integration of the same CI fix | [378bf706](https://github.com/gorazana/core/commit/378bf7066b3a01cf6743600428dbc2247510069a) | Merged into release/v0.8 at `7e24e48729375c979d4932ec865d3bbbdeee57f5` |
| [#97](https://github.com/gorazana/core/pull/97) | Strict catalogue declarations, selected-Core resolver and executable member removals | [c1537ff3](https://github.com/gorazana/core/commit/c1537ff3d28ea05acf650b49c927746c676a122a) | Draft; focused PASS, complete compile/load/hosted FAIL |

## Final catalogue: exact tree and actual acceptance boundary

The [publication linkage and source hashes](catalogue-publication.json) were
verified directly from Git objects. These three sources have the same tree,
**`0fcc9766631e328d3e8ddb23516fbdb31ad07038`**:

| Role | Commit |
| --- | --- |
| Published #97 source | `c1537ff3d28ea05acf650b49c927746c676a122a` |
| Tested integration | `52c89c003cb4e89fccde439f914e6d243cb2f861` |
| Publication producer | `754fbe9922af6d76bb17c7ce484a776276e98b9c` |

The public prerequisite `835cdaa5bf07a7e83e331c236b4e009b4297341c` and local
producer prerequisite `b74396817034ec26268ede16bdef1f1f91254ee6` likewise share
tree `51b3cf939e09e1f811ac298e75ac98defe62b06a`. The final authored commit changes
**37 paths**. The larger stacked PR diff also contains separately identified
prerequisites. Its **28** new catalogue rules comprise **22 removal** and
**6 manual** records. All **96** prior v0.8 records remain unchanged. The v0.7
rules remain byte-identical, SHA-256
`93360f208e5c6a20ba2f15183bdf0686e9ba1054a8a20095342b3c1ed1fa9b80`.

| Final-tree command scope | Normal | Outer race | Other checks / limit |
| --- | ---: | ---: | --- |
| Actual catalogue declaration/hash/source/target/description/resolver file closure | 167 passing test/subtest events | 167 passing events | Vet and Staticcheck pass; no failed/skipped tests |
| Complete `internal/upgradepkg/...` | 430 passing events | 430 passing events | Vet and Staticcheck pass; no failed/skipped tests |
| Complete catalogue, apppackages and CLI compilation | FAIL | Not claimed | Retained retirement, vocabulary, grammar, grouping, acquisition and stand-in consumers prevent compilation |
| `TestCore` against accepted cohort `1c284f8424f8649b450792e5cbd65537a9ea511d` | FAIL at package loading | Not claimed | No architecture finding count, G-2 success or zero-new-finding claim |

The exact commands, exit statuses and stdout/stderr hashes are in the
[catalogue closure](phases/catalogue-final/pure-results.json),
[whole-upgrader](phases/catalogue-final/upgrade-results.json) and
[integration](phases/catalogue-final/integration-results.json) receipts, with
their original logs alongside them. The root harness initially lacked
Staticcheck on PATH. Completed test/vet results were retained without rerunning;
the existing **2026.2.2** task binary then passed both requested scopes.
Outer race instruments the tested Go closure; it does not instrument nested Go
metadata commands or normal fresh-description child applications.

The resolver uses the parsed target application's selected Go dependency, not
the copied `core/resources` tree. Fixed `go env GOFLAGS` and read-only `go list`
commands validate persisted/process flags, effective local/versioned
replacements, independent source `go.mod` identity and strict descriptor bytes.
Cancellation is preserved and one 30-second deadline bounds both commands.
Broken or init-panicking application fixtures are not executed. Ordinary Go
metadata network/cache activity remains possible; this is not an offline
guarantee. See the original [45-event resolver receipt](phases/catalogue-resolver/results.json)
and [independent review](phases/catalogue-resolver/independent-review.md).

The member matcher correction is included through
`417e26fb1b2b5e4dff6d8bfc0344446f95ef3470`. The independent final review retained
**10 passing original-probe events** and **4 passing control events**, including
the original field-removal cases and unresolved embedded-interface selection.
Earlier RED output remains in [member-review evidence](phases/member-review/README.md).
These are additional source-qualified review invocations, not events to add to
the 430-event suite as distinct coverage.

## Other bounded proofs and full-gate limits

Counts below are test/subtest events from the stated phase. Overlapping scopes,
normal/race invocations and repeated independent probes are not additive.

| Concern | Retained bounded proof | Qualification |
| --- | --- | --- |
| #80 scaffold | Final render 28 normal/outer-race; standalone writer 31 normal/race; corecompat 4; vet pass | Generated inner Go commands ran normally. Full generator/CLI could not compile through old catalogue consumers; prepared end-to-end rollback/child assertions remain unexecuted. [Phase receipts](phases/scaffold-results.json) |
| #82 diagnostics | At `b446d353`, catalogue 671 normal/race with one live-PG skip; final `ce14ba83` framework-facade follow-up: unchanged SingleStore 90, one PG skip, vet pass | The 671-event suite was not rerun for the final one-line import change. Generated-child results are normal inner-Go executions. Final architecture found exactly three new C-6 engine-catalog reads, not a full pass. [Captured #82 body](current-prs.json) |
| #84 typed versions | Earlier consumer `9165c01c`: upgrader 377, manifest 412 and selected CLI 58, each normal/outer-race; vet/Staticcheck pass. Final guidance `48498c8f`: upgrader 377 normal and selected CLI guidance 5 normal | The earlier counts are not final-guidance-tree race verification. No final guidance race rerun is recorded. Final main comparison passed, but explicit accepted release base `674d852b` retained one G-2 failure. [Earlier consumer](phases/typed-capability-consumer-prior.json), [final guidance](phases/typed-capability-upgrader.json) |
| #85 stand-ins | Prerequisite packages: 141 top-level plus 488 subtests | Dependency validation only. Original `InstallRegistered` reader and grant assertions remain; provisional exclusion semantics/tests were withdrawn. Prepared final provider/migration tests are not execution proof. |
| #86 browser fixtures | Formatting, parsing, source-byte and assertion preservation checks | Only 12 owning-app arguments in three existing stubs changed. No browser or full-application pass is claimed. |
| #87 package reader/targets | Actual selected closure: 113 normal/race, vet pass; actual Native fixture preserved 20 files, four modes and five binary/non-template copies | Native probe preceded mechanical helper consolidation; the final selected suite was rerun. Full package compilation remains held. Identity, exact bytes/hashes, rollback and path controls remain required. |
| #91 integration upgrader | Implementation: 823 normal/race, four existing Native prerequisite skips; controlled Go build/vet/test stages | Later mechanical cohort refresh had 583 architecture events and zero new findings against `b874fffe`; normal/race was not repeated for that refresh. [Phase receipt](phases/integration-upgrader.json) |
| #92 UI | Final focused checks 32; actual compiler contract proof five tests | Full appui retained 105 passes/20 failures for missing `configureFor`. Four generated wire packages compiled with no test files; they are not four passing tests. No Setup/full boot, Vite/browser or Windows proof. [Compiler receipt](phases/ui-real-compiler.json) |
| #93 maps | Corrected writer: 90 Node tests, independently repeated at the exact corrected archive | Initial 89-test phase was qualified by an ancestor-symlink defect. Earlier two real accessor normal/race and 15 copy-transaction normal/race checks belong to `be9ade33`, before the two-file correction. [Correction](phases/bootstrap-map-ancestor-correction.json), [final review](phases/bootstrap-maps-review/README.md) |
| #94 route publication | 30 normal/outer-race events; vet pass; independent 30-event normal review | Symlink and hardlink sentinels, observed modes and failure cleanup verified on Linux. Per-file replacement is not an all-output transaction or Windows rename proof. [Results](phases/routes-results.json) |

For #84, earlier producer `9165c01c73da043bcd7bc31b8978a907e93d5bb3`
has tree `23f6fd53e7c378afb1200677011393fcd02b1670`. Its direct guidance
follow-up `48498c8f3ec6c3e2a2da3792a67db3c979a0461f` has the final published
#84 tree `13337e008d592b24f089cd13c26cd6d603c5c0e0`. The earlier 412-event
manifest suite, 58-event CLI suite, race and static-check results remain
attributed to the earlier producer. The final guidance receipt records the
377-event normal upgrader, five normal CLI guidance events and its two
architecture comparisons. Both receipts are preserved verbatim; these phases
are not combined into a claim that every earlier check ran on the final tree.

### Withdrawn and superseded proposals

The initial catalogue map-reader proposal is **WITHDRAWN**, not pending work.
Review established that, after the private resolver correction, catalogue map
values were discarded and the new map argument only added irrelevant
validation. Final #97 restores the original `Run` and `ModuleCatalogueCommands`
signatures, removes the unshipped reader, its five dedicated tests and one new
map-cloning adapter test, and removes only its two now-unnecessary API-change
rules/Breaking entries. Original adapter assertions and inventory, identity,
path, hash and lock checks remain. The actual combined retained closure passed
167 normal/outer-race events with vet/Staticcheck; [preservation proof and review](phases/catalogue-simplification/independent-review.md)
record the exact follow-up `d4db44dc`. The [initial proposal receipt](phases/catalogue-map-reader-withdrawn.json)
is retained unchanged as history. Runtime #93 maps and provider resource
authority remain in place.

The three files under [review-only-bootstrap](review-only-bootstrap/status.json)
are **review-only proposals**, not installed or committed runtime stubs and not
claimed runnable. Their historical “API unpublished” observation belongs to
that exact phase; it does not establish the current availability of an API.
Current Configurer/log/observed-lifecycle holds are listed below.

## Hosted results: exact source and event matter

The original [hosted index](hosted-jobs.json) retains 16 complete run/job/step
objects from exact-head PR queries. Source-qualified failures are preserved.
The exact-current #82 query returned no workflow runs; absence is not success.
The [selected hosted log lines](hosted-excerpts.json) identify observed causes
without claiming that every failed job had the same cause.

| Source | Run(s) | Result and meaning |
| --- | --- | --- |
| #84 `6d1bdde8` | Core 47090351005; CLI 47090350828 | 13 success / 4 conditional skips; does not replace the separately failing explicit release-base G-2 check |
| #91 `ba07823b` | Core 47105824318; CLI 47105824414 | 13 success / 4 conditional skips at this source |
| #95 `cc9c51eb` | Core 47118260460 | 10 success / 3 conditional skips; Go 3,909 pass / 8 skip / 0 fail |
| #96 `378bf706` | Core 47120747272 | 10 success / 3 conditional skips; Go 5,067 pass / 8 skip / 0 fail; no separate CLI workflow returned |
| Merged main `a5388871` | Core 47120289645; CLI 47120289670 | 13 success / 4 conditional skips on push; separate from the #95 PR-source receipt |
| #97 `c1537ff3` | Core 47123868886; CLI 47123868891 | 1 success / 12 failure / 4 conditional skips; formatter passed, complete Go and CLI gates failed |

The initial #80, #85, #86, #87, #92, #93 and #94 failures remain in the retained
index. In particular, old `module/catalogue*.go` formatter failures are not
retroactively changed by #95/#96. #92's hosted Go excerpt records 4,887 passes,
20 failures and eight skips; those are distinct from its local 105/20 scope.
The [#96 receipt](hosted/ci-format-cohort-hosted.json) preserves exact source,
merge and job/step data. The [later hosted snapshot](hosted-final.json) records
the final #97 and merged-main runs. Conditional skips are not successful
Windows or release gates; no release was dispatched by this checkpoint.

## Questions and integration work still open

These holds apply to the stated portions. They do not invalidate the bounded
source work or authorize guessed replacement behavior.

| Boundary | What remains unresolved / required |
| --- | --- |
| Shared range authority | Approve one callable implementation for capability and package/Core ranges. Private runtime predicates and `internal/corecompat` differ in caret/prerelease semantics. Catalogue emits located `manifest.range_unchecked`; no guessed version, second engine or unchecked-compatible result. [#97](https://github.com/gorazana/core/pull/97) |
| Shared grammar/helper home | Resolve the L4/A-6 ownership question for key/group/range helpers. Scaffold `render.go` currently imports `internal/corecompat` and `internal/modulelayout`; scoped Go passes are not architecture acceptance. Removing the unused catalogue-reader edge settles only that new edge. [Question](https://github.com/gorazana/core/pull/54#issuecomment-7373753051) |
| First install and declared vocabulary | Set the replacement for DefaultGroup and removed Area/Icons presentation fields, and the approved static-acquisition/selection behavior. No empty grouping, guessed provider or copied selection engine. [Grouping](https://github.com/gorazana/core/pull/54#issuecomment-7372121817), [selection](https://github.com/gorazana/core/pull/54#issuecomment-7373408083), [vocabulary](https://github.com/gorazana/core/pull/54#issuecomment-7373594898) |
| Observed lifecycle | Specify actual fact shape/capture phase for registration, retirement, locks, purge and TenantModulePurges consumers. Declarations and storage tables are not observed permissions/migration IDs. Retire/Reactivate consumers remain explicit. [Question](https://github.com/gorazana/core/pull/54#issuecomment-7373408083) |
| Permission reader semantics | Resolve whether `Permission.Installation` means installation-only or additional installation availability before changing `InstallRegistered`/related readers. Existing grant assertions are preserved; auth/tenant/permission renames scheduled for steps 14/15 were not performed prematurely. [#81](https://github.com/gorazana/core/pull/81), [#85](https://github.com/gorazana/core/pull/85) |
| Bootstrap Configurer/log timing | Preserve write attribution and settle sensitive-key finalization against Goravel first-log `sync.Once`. Review-only `configureFor` proposals are not a completed bootstrap. [Question](https://github.com/gorazana/core/pull/54#issuecomment-7375776032) |
| R2 metadata reads and scoped store mapping | Decide C-6 treatment for the three actual SQLite/Postgres engine-catalog reads and the no-owner scoped physical-store/history mapping. Missing/uninspectable stores remain typed unavailable, not fabricated empty evidence. [C-6](https://github.com/gorazana/core/pull/54#issuecomment-7374477815), [mapping](https://github.com/gorazana/core/pull/54#issuecomment-7373753051) |
| Live PostgreSQL acceptance | Supply the established disposable opt-in endpoint to execute the retained real-PG test. The recorded skip is not live PostgreSQL acceptance. [#82](https://github.com/gorazana/core/pull/82) |
| Linked publication ownership | Establish an explicit application-owned writable destination/record for linked package outputs. A source link, Go replacement, cache location or filesystem permission alone is not publication authority. [#93](https://github.com/gorazana/core/pull/93) |
| Same-cohort G-2 preparation | Resolve the already-prepared rule/actual deletion sequencing within the same unreleased cohort; do not change the comparison base or duplicate a rule to manufacture a pass. [Question](https://github.com/gorazana/core/pull/63#issuecomment-7375828620), [#84](https://github.com/gorazana/core/pull/84), [#91](https://github.com/gorazana/core/pull/91) |
| Complete application/cohort | Assemble actual bootstrap/provider APIs and the B4 Defender/Tenancy/Native plus A4 UI changes, then execute full generation, CLI, browser and companion acceptance. Keep the older UI compiled-target leg explicit until it uses a coherent actual Core/UI pair. [#97](https://github.com/gorazana/core/pull/97), [#92](https://github.com/gorazana/core/pull/92) |

The concrete route-output defect and member-diagnostic defects are implemented
fixes with retained proof; they are not new owner-policy questions. Their
integration into the real application still follows the normal cohort gates.

## Earlier accepted records remain separate

- [Records #20](https://github.com/gorazana/records/pull/20) retains the
  [v0.7.2 anonymous public consumer artifact](../../../releases/v0.7.2-2026-12-03/public-consumer-artifact/README.md):
  released Core `c3fd50a3`, Linux add-Defender/browser proof. It is not a new
  step-5 release or a Tenancy consumer claim.
- [Records #21](https://github.com/gorazana/records/pull/21) retains the
  [accepted schema-2 checker](../schema2-checker-2026-12-03/README.md), Core #90
  source `a2802c84`, merged cohort `1c284f84`. Its architecture and hosted pass
  do not accept the later unresolved application consumers.
- The [accepted Core composition receipt](../bootstrap-composition-2026-12-03/README.md)
  separately records Core #89 source `cc919fe8`, merge `b874fffe`, 186
  normal/race events, 583 architecture events and 13 successful applicable
  hosted jobs with four conditional skips.

## Retention and verification

[Original phase provenance](phase-provenance.json) and
[supplemental provenance](supplemental-provenance.json) record the copied
bytes and SHA-256 values. The supplemental catalogue directory includes final
stdout/stderr and command/result receipts; resolver/simplification records
retain metadata and reviews, not copied production files. The source hashes
link back to immutable Git objects. Historical scratch paths inside receipts
identify the original capture and are not promised live download locations.

[SHA256SUMS](SHA256SUMS) covers the checkpoint files. The hosted partition
preserves each run object and can reconstruct the original structured snapshot;
the original raw-serialization hash remains identified in the index. Record
preparation validates hashes, links, source/tree identity and existing result
counts. It does not rerun source tests, change policy/baselines/allow lists,
approve a held design choice or publish a release.
