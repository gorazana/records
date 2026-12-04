# C3 continuation — 4 December 2026

**The complete architecture gate failed on `a853142` with 139 findings.
Subsequent focused corrections and their exact proofs are preserved below;
complete composed verification, companion acceptance, Windows acceptance and
release are still pending. No interrupted run is a passing receipt.** This continues the
[3 December recovery record](../adr22-resumed-2026-12-03/README.md); it does not
replace or relabel that record's failures.

The recovered C3 source was `7f4657b2502af2738e9d89d6eb8cc1d97db68c37` in
[Core #109](https://github.com/gorazana/core/pull/109). The latest published
composition currently recorded here is
`e510e0d7538d426b631c569490ce3f28c93c0ce6`, tree
`8ea34f081dd56658eb31ec3dadd9b69cfd91faae`, identical to local source
`3662d70aa228a3dc4133f27775d562ffae4d4626`. The preceding complete full race
run on `13b28a5b61a332652736faaf63c460015fff2f03` finished
with exit one: a Prune planning-message assertion failed and the architecture
process was killed while `TestCore` was running. The current complete
architecture result remains pending. The remaining 53 A-rule findings have a precise
owner question; they have not been waived. Earlier full runs remain incomplete,
including one stopped by automatic approval review and one with generated-app
environment failures and an obsolete storage assertion. The affected application
controls now pass unchanged, and the R29 test correction passes its focused
proof. [Pending work and run state](pending.json)

All named Go evidence uses **Go 1.26.11**. Goravel remains exactly **v1.18.0**.
Node-dependent work uses **Node 22.23.5** where recorded. No source or assertion
was weakened to turn a failed run into acceptance. Publication concerned the C3
integration branch: a concern PR absorbed there is not a merge of the whole
step-5 cohort into main or a release.

## Source and publication ledger

[source-map.json](source-map.json) preserves full authored, composed and
published identities, with [local object/patch provenance](source/local-objects.json).
Publication commits can have different parents from the independently tested
concern commits. Whole-tree equivalence is asserted only for the specific
composition pairs recorded in the map. The individual PR snapshots in
`publication/` retain their actual base branches and observed state.

| Core PR | Concern | Authored source | Published head |
| --- | --- | --- | --- |
| [126](https://github.com/gorazana/core/pull/126) | R28 authentication entry ownership | `a3034c8` | `b98c539` |
| [127](https://github.com/gorazana/core/pull/127) | Release tagger reads final Core version | `0d77011` | `c6aec34` |
| [128](https://github.com/gorazana/core/pull/128) | Simulated-major fixture follows final declarations | `16d179f` | `60c4b75` |
| [129](https://github.com/gorazana/core/pull/129) | Correct obsolete upgrade guidance | `3cb4bda` | `93475c8` |
| [130](https://github.com/gorazana/core/pull/130) | Generated browser consumers and lifecycle controls | `c6e60b7` | `c7cfa81` |
| [131](https://github.com/gorazana/core/pull/131) | D2 R29 stand-in/table-name rulings | `7ee1635` | merged main `1a6c338` |
| [132](https://github.com/gorazana/core/pull/132) | D2 R13/R26 amendments | `adf20ae` | merged main `916e35f` |
| [133](https://github.com/gorazana/core/pull/133) | Shared physical-table ownership | `04d53a5` | `3dbcd56` |
| [134](https://github.com/gorazana/core/pull/134) | One target-destination path check | `acd53d7` | `d84fd03` |
| [135](https://github.com/gorazana/core/pull/135) | Verify a release on its own candidate tag | `a31be75` | `ca15800` |
| [136](https://github.com/gorazana/core/pull/136) | Explicit stand-in inputs and registry ownership | `3ebbe6e` | `5c0987e` |
| [137](https://github.com/gorazana/core/pull/137) | Published migration evidence and API/protocol snapshots | `100eaa8`, `829eb3a` | `ba71abe` |
| [138](https://github.com/gorazana/core/pull/138) | Historical P-3 baselines and schema-1 upgrade | `53403cc`, `dcb9f73`; composed `d0843f0` | `b60d391` |
| [139](https://github.com/gorazana/core/pull/139) | CLI help and provider-neutral fixture controls | `f5af94c` | `6cac896` |
| [140](https://github.com/gorazana/core/pull/140) | Historical baseline directory guidance | `d8d4c00` | `01479c7` |
| [141](https://github.com/gorazana/core/pull/141) | Four published Defender caller migrations | `d4ec75a` | `d6400a3` |
| [142](https://github.com/gorazana/core/pull/142) | Ruled job-handler/runner migration guidance | `40308c1` | `d52bd35` |
| [143](https://github.com/gorazana/core/pull/143) | Hermetic managed-source inventory fixtures | `cffc5a9` | `4e29068` |
| [144](https://github.com/gorazana/core/pull/144) | Schema-2 real-package lifecycle gate | `f64da615` | `197e042` |
| [145](https://github.com/gorazana/core/pull/145) | Final Windows scaffold option | `189f5b06` | `96e07f0` |
| [146](https://github.com/gorazana/core/pull/146) | Explicit independent-package inputs and generated application probe | `fc3f7ad` | `7e9d5d0` |
| [147](https://github.com/gorazana/core/pull/147) | Source-selection test follows R29 storage ownership | `6ba76fa` | `a12d601` |
| [148](https://github.com/gorazana/core/pull/148) | D2 R30 required-only capability ordering | `b129199` | merged main `993580e` |
| [149](https://github.com/gorazana/core/pull/149) | Neutral fixture paths with identical bytes | `f9cdc83` | `e1ce82e` |
| [150](https://github.com/gorazana/core/pull/150) | Move unchanged baseline helper below file limit | `a7aa66b` | `1238fbc` |
| [151](https://github.com/gorazana/core/pull/151) | R30 ordering and exact cycle membership | `3e1be77` | `9b3bc8b` |
| [152](https://github.com/gorazana/core/pull/152) | No-kit UI bootstrap hook | `1fe2a9b` | `9db236a` |
| [153](https://github.com/gorazana/core/pull/153) | Receiver-aware boot/runtime reachability | `1d94d60` | `b069ff3` |
| [154](https://github.com/gorazana/core/pull/154) | Three installation fields and exact migration evidence | `f9a0457` | `6041174` |
| [155](https://github.com/gorazana/core/pull/155) | Neutral purge wording and proven literal relocation | `c3a750f` | `e4a02da` |
| [156](https://github.com/gorazana/core/pull/156) | Exact port-testing contexts and package documentation | `a3e1b9e` | `5a17b30` |
| [157](https://github.com/gorazana/core/pull/157) | Direct foundation application reads | `c8e8b4c` | `0255f7f` |
| [158](https://github.com/gorazana/core/pull/158) | Typed errors at tooling boundaries | `c32a199` | `fb16792` |
| [159](https://github.com/gorazana/core/pull/159) | Exact generated boundary-error inventory | `31bda13` | `202aee9` |
| [160](https://github.com/gorazana/core/pull/160) | Preserve original source after incomplete rollback | `85ac385` | `b68fc21` |
| [161](https://github.com/gorazana/core/pull/161) | Preserve exact Prune planning-conflict diagnostic | `3662d70` | `e510e0d` |

The earlier authentication authority is merged
[D2 #125](https://github.com/gorazana/core/pull/125), main `cf5d257`. The former
R13 ownership-reader and R26 tag-run questions are answered by #132; they are
not remaining design holds. Its captured checks total **13 success and four
conditional skips**, including the expected non-manual Windows/release skips.
That documents the ruling's merge gate, not C3 cohort or Windows acceptance.

## What the continuation changes

R28.4 gives named `auth.providers.<name>` and `auth.defaults.<name>` entries the
existing first-writer ownership rule. Whole-map writes remain refused. The
release tagger now reads `module.CoreVersion` and verifies its schema-2 Core
manifest identity/version before any publication operation. The manual/main,
commit-marker and immutable-tag guards remain intact.

R29.2 separates physical ownership from a package's naming convention.
`module.CheckManifests` and runtime planning report a table declared by distinct
owners as `core.storage.duplicate_table`, with deterministic `table` and
`modules` fields. Host prefix rejection is removed. The existing same-owner
installation/scoped collision check and environment/npm collision controls
remain. The unchanged real Defender manifest is retained as the host acceptance
fixture.

P-3 remains in each package's own architecture check. Historical schema-1 table
names produce canonical `module.json` storage records in the selected
`P-3.json`; stale, repeated and conflicting records fail. New unprefixed tables
still fail, and schema-2 input does not create historical exceptions. The
planner preserves unrelated baseline debt. Its follow-up limits table-record
classification to a `module.json` basename plus the storage symbol, preserving
a Go receiver named `storage`. The CLI stages manifest/source/baseline edits
together and retains refusal and rollback controls for changed files,
symlinks, hardlinks and unexpected new-file collisions.

R29.1 makes `standins.Module(Config)` passive. Generated compositions contain
sorted capability/package/tenant-package literals. Configuration validates the
inputs and bench/environment guards; finalized registry declarations supply
the grant snapshot once. Tenant scope comes from the matched route's owning
package. The JSON sidecar and constructor file/environment reads are removed.

R13 exposes the single `manifest.CheckTargetDestination` rule and makes both
manifest validation and persisted ownership readers call it. R26 accepts the
declared release tag only on the candidate commit, while keeping previous
published-history, matching-event and fresh migration-evidence checks.

The CLI follow-up at `f5af94c` changes a stale doctor help expectation and tests
provider neutrality with the real validated tenant stand-ins. At that checkpoint
it preserves the original Defender/Fakeauth declarations, the Fakeauth-plus-full-
Tenancy success case, and the original Defender-plus-Tenancy graph as a cycle
rejection. [Review scope](attestations/reviews.json)

The later merged R30 ruling changes the ordering rule: only required capability
edges determine order. Optional providers still undergo version checks,
integration and P-4 checks. Core remains first and otherwise equal candidates
retain input order. The implementation tests the six ruled cases and exact
cycle membership, including captured real companion manifests. Those focused
planner/lifecycle fixtures do not certify the full paired application feature
gate. [R30 source and proof](r30/receipt.json)

## Verification ledger and limits

Counts below are named test/subtest result events, not unique tests summed
across historical runs. Raw streams and their hashes are indexed in
[log-index.json](log-index.json).

| Scope and source | Proven result | Evidence and limit |
| --- | --- | --- |
| R28 module claims, `a3034c8` | **82 top + 435 sub PASS**, race | [Complete module stream](logs/module-r28-race.jsonl.gz); [red controls](logs/config-r28-red.jsonl.gz) |
| Release source reader, `0d77011` | **44 Python tests PASS**; old source fails the new regression | [Green](logs/release-source-green.log.gz), [reproduced red](logs/release-source-red.log.gz). Release guards are exercised without releasing. |
| Initial composition `e74bb925` | **78 Python tests PASS** | [Four script suites](logs/composed-python.log.gz); not later composed-source acceptance. |
| Simulated-major fixture, `16d179f` | Nine nested packages compile/vet; unchanged migration test passes in bounded harness | [Source/commands/harness](simulated-major/README.md). Whole CLI loading was not claimed at that checkpoint. |
| Shared storage ownership, `04d53a5` | Focused module/catalogue/apppackages checks reported PASS after red | [Tool-output-only attestation](attestations/storage-r29.json). Original red/green file logs were not saved and were not reconstructed. |
| R13 destination rule, `acd53d7` | **44 top + 277 sub PASS**, race, four packages | [Stream](logs/r13-target-race.jsonl.gz) |
| R26 candidate tag, `a31be75` | **17 top + 47 sub PASS**, race | [Green](logs/r26-tag-race.jsonl.gz), [red controls](logs/r26-tag-red.jsonl.gz) |
| Standins/testbench/apppackages, immutable `3ebbe6e` | **183 top + 308 sub PASS**, race; vet PASS; zero failures/skips | [Exact receipt](standins/receipt.json), [race](standins/r29-standins-3ebbe6e-race.jsonl.gz), [vet stderr](standins/r29-standins-3ebbe6e-vet.stderr.gz) |
| API surface, immutable `829eb3a` | 274 package variants, 86 public packages, zero load exclusions/type errors; actual `checkSurface` zero findings | [Receipt](api/receipt.json), [actual check](api/check-surface-final.log.gz). This is not the complete architecture suite. |
| P3/checker/planner/scaffold, `53403cc` | **82 top + 315 sub PASS**; selected CLI source set **11 + 10 PASS** | [Focused](p3/r29-p3-final-focused-tests.log.gz), [CLI source set](p3/r29-p3-cli-final-tests.log.gz), [scope attestation](attestations/p3.json). Exact older regex/file-list/race flags were not retained. |
| P3 source-receiver follow-up, `dcb9f73` | **4 top + 33 sub PASS** after genuine red control | [Red](p3/r29-p3-source-method-red.log.gz), [green](p3/r29-p3-source-method-green.log.gz) |
| CLI fixture/help changes subsequently committed as `f5af94c` | **3 top + 10 sub PASS**, race | [Log](cli/cli-final-fixture-tests.log), [exact command/working-tree attestation](attestations/cli-fixtures.json). Test ran before the unchanged patch was committed. |
| Published Defender migration records, immutable `40308c1` | **5 top + 26 sub PASS**; zero failures/skips | [Receipt](defender-migrations/receipt.json), [planner stream](defender-migrations/planner.jsonl.gz). No whole-companion type or runtime gate claimed. |
| Browser diagnosis, immutable `d0843f0` | **2 top + 7 sub PASS**, race outer harness, unchanged generated-child commands | [Diagnostic receipt](browser/browser-diagnostics-d0843f0-receipt.json); detailed environment comparison below. |
| Offline inventory fixture, `cffc5a9` | **1 top + 6 sub PASS**, race | [Focused stream](logs/inventory-offline-race.jsonl.gz). All six original assertions/source snapshots remain; the later full run was interrupted for separate failures. |
| Generated host/startup and development process controls, immutable `cffc5a9` | **4 top + 2 sub PASS**, race, zero failures/skips | [Uninstrumented final rerun](vcs/vcs-unversioned-controls-cffc5a9.receipt.json); exact Go temporary-directory diagnosis below. |
| R29 source-selection correction, immutable `6ba76fa` | **5 top + 5 sub PASS**, race, zero failures/skips | [Receipt](source-selection/receipt.json), [stream](source-selection/tests.jsonl.gz). Test-only change; no checker or production change. |
| Formatting, `cffc5a9` | **175 selected files PASS** | [Receipt](format/core-format-cffc5a9.json). Exact CI Go-job selection at that source; later composition is a separate checkpoint. |
| Complete architecture, immutable `a853142` | **FAIL: 139 findings**; 189 top + 738 sub pass; `TestCore` fails; zero skips | [Receipt](architecture-failure/receipt.json), [findings](architecture-failure/findings.txt). This completed failure is not an interrupted run or a passing focused gate. |
| R30 ordering, immutable `3e1be77` | **88 top + 449 sub module PASS** and **2 top + 5 sub CLI PASS**, race; zero failures/skips | [Receipt](r30/receipt.json). Earlier diagnostic and intermediate runs remain separately archived. |
| Unchanged live generated scenario, `f19d852` | **FAIL** at first generated bench: undefined `configureUI` | [Receipt](independent-generated-failure/receipt.json). Remaining helper/feature/pair stages were not reached. |
| No-kit bootstrap correction, immutable `1fe2a9b` | **6 top + 8 sub PASS**, two packages, outer race | [Receipt](bare-ui/receipt.json). Child builds are ordinary builds; full scenario and remote-kit acceptance remain pending. |
| D-5/B-1/B-7, immutable `c3a750f` | **45 top + 186 sub focused PASS**, five packages; **25 top + 13 sub full purge PASS**, race | [Receipt](semantics/receipt.json). Exact source stays clean; genuine D-5 old-checker red is retained. |
| Actual surface and selected architecture rules, immutable `c3a750f` | **2 audit tests PASS**: actual `checkSurface` and B-1/B-7/D-5 each have zero findings | [Receipt](semantics/immutable-surface-check.receipt.json). All 274 package variants loaded; this is not complete `TestCore`. |
| Typed boundary errors, immutable `c32a199` | **99 top + 185 sub PASS**, race, six packages; zero failures/skips | [Receipt](d4/receipt.json). Final composed D-4/G-4 acceptance is separate. |
| Port-context and application-read controls, composed `1f97672` | **36 top + 66 sub PASS**, four packages; zero failures/skips | [Receipt](architecture-focused/receipt.json). All 53 unresolved A-rule findings remain enforced. |
| Actual composed surface generation, `1f97672` → generated inventory `31bda13` | **1 audit test PASS**, zero `checkSurface` findings; 274 package variants, 86 public packages, 1,069 files | [Receipt](composed-surface/receipt.json). Expected generation changed only the exact error inventory; this is not full `TestCore`. |
| Rollback source preservation, immutable `85ac385` | **13 top + 8 sub PASS**, race; old source fails both new public-operation regressions | [Receipt](rollback-preservation/receipt.json). Published concern; full composed acceptance is pending. |
| Second unchanged generated scenario, immutable `13b28a5` | **FAIL**: first bench frontend build reports 33 TypeScript diagnostics | [Receipt](independent-generated-second-failure/receipt.json). Bare initialization now advances through key/migrations/npm/type/glyph generation; helper, feature and pair gates were not reached. |
| Six Python policy/helper suites, immutable `13b28a5` | **90 tests PASS**, exit zero; clean unchanged source | [Receipt](python-policy/receipt.json), [complete output](python-policy/stderr.log.gz). No Go build or network dependency resolution; no complete Core/application acceptance claim. |
| Full Core race, immutable `13b28a5` | **FAIL**, exit one: 1,935 top + 4,416 sub pass; one top + one sub fail; two package failures; nine top-level skips and 20 no-test packages | [Completed receipt](full-race-13b28a5/receipt.json), [raw stream](full-race-13b28a5/race.jsonl.gz). The architecture process was killed; no current finding count is inferred. |
| Exact CI formatting scope, immutable `13b28a5` | **175 files PASS**, exit zero; clean unchanged source | [Receipt and exact selection](format-current/receipt.json). Formatting does not establish complete Core acceptance. |
| Prune planning message, immutable `3662d70` | **1 top + 3 sub PASS**, race; zero failures/skips; clean unchanged source | [Receipt](prune-message/race.receipt.json). The existing assertion and session are unchanged; this is not a full-suite rerun. |

The earlier P3 source-set attempt that failed to compile because the selected
files omitted `executableName` is retained as
[a failed harness attempt](p3/r29-p3-cli-regressions.log.gz). Silent vet output is
retained alongside the owning agent's reported exit/scope; it is not an invented
command transcript. No older P3 log is promoted to a full CLI or race gate.

## API evidence: 511 Core changes plus four companion records

The [Core surface receipt](api/receipt.json) verifies **508 incompatible Core
declaration changes**, with exactly one migration record per required change,
against both the PR comparison base and the last published v0.7.2 surface.
There are **86 API snapshots and seven protocol snapshots**. Five published
stand-in removals/signature changes receive explicit records. Five snapshots
of removed, staging-only contract packages are removed; the policy, allowlist
and baseline budgets are unchanged. The receipt distinguishes the actual
`audit.checkSurface` execution from the full architecture gate. Its secondary
stand-in-rule overlay was prepared but not executed at that checkpoint.

The subsequent [Defender receipt](defender-migrations/receipt.json) adds **four
companion migration records**, yielding **512 total rule records** while
preserving all **508 Core rule objects and their order**. These four are not
four additional Core API changes:

| Published Defender API | Caller migration |
| --- | --- |
| `AccountPersonalData()` | Supply the owning application: `AccountPersonalData(app)`. |
| `MemberPermissions.Registered` | Construct the application-bound `MemberPermissions{App: app}` reader and use the ruled reader behavior. |
| `InstallRegisteredPermissions(ctx, definitions, grantOwner)` | Keep context first and pass the owning application as the next argument. |
| `UsersSearchKind` | For a provider lookup, use `UsersSearchName`. For a subject identity, select `TenantAccountKind` or `InstallationAccountKind` from the actual account realm and ID space. Review each use manually; no stored identifiers are mechanically rewritten. |

The source declarations were inspected at Defender v0.4.0
`ee7fd4801c8220f0bc3a3950e38c9cf1e29f0e8b` and candidate
`5dec932780757b9b69afd22cd7c174d7c42bfc00`, with individual blob IDs and hashes.
The actual complete v0.8 planner table was tested. This evidence does not claim
that Core's G2 run type-loaded Defender or certified the whole companion API.
The separate jobs-guide follow-up explains the ruled handler permission
recheck, runner consumption of registered points and execution evidence; it
does not change the job engine or claim a new runner execution proof.

The installation-field correction adds exactly **three further Core records**.
The current verified total on immutable `c3a750f` is therefore **511 incompatible
Core declarations, 511 exact Core records and four unchanged companion records:
515 records altogether**. All previous 512 rule objects remain unchanged.

| Published Core field | Current Go field | Persisted contract |
| --- | --- | --- |
| `catalogue.ScopedNames.Landlord` | `Installation` | The JSON tag remains `landlord`; field order, schema and validation paths remain unchanged. |
| `purge.Target.LandlordTables` | `InstallationTables` | Physical table names and source ownership remain unchanged. |
| `purge.Target.LandlordMigrations` | `InstallationMigrations` | Migration names and historical encodings remain unchanged. |

The typed edit bound 130 identifiers across 35 Go files to the exact three
fields. Two API snapshots were regenerated from the complete source load; the
Breaking entries, guide and three exact migration controls accompany the change.
The immutable actual `checkSurface` run reports zero findings, with 274 package
variants, 86 public packages, 1,054 source files and no load exclusions/errors.
[Source and migration proof](semantics/receipt.json)

The reused supplemental Core-only report emits two external companion flags.
The [reconciliation](semantics/b1-api-reconciliation.json) preserves them and
checks all four companion records separately; those flags are not missing Core
evidence. The later [composed surface generation](composed-surface/receipt.json)
loads 274 package variants, 86 public packages and 1,069 files from clean
`1f97672`, rewrites the 86 API and seven protocol snapshots, and executes the
actual `checkSurface` with zero findings. The only changed file is the expected
error inventory: exactly 24 new boundary codes and two removed fixture-only
codes. That generated file is committed as `31bda13` and published in PR159.
The expected snapshot mutation is recorded explicitly; this is not a claim
that the generation step left the working tree unchanged or passed full
`TestCore`.

## Architecture findings and the scope of the corrections

The [complete failed gate](architecture-failure/receipt.json) ran against
`a853142`, using main `916e35f` as its comparison base. The raw 139 findings are
retained. The later corrections address specific already-ruled requirements;
none adds a blanket baseline or removes a source package from the audit.

D-5 now uses one typed receiver identity for declarations, calls and panic
reachability. A genuine provider's `Boot(foundation.Application)` with matching
`Register(foundation.Application)`, and the exact bootstrap `Boot`, can call
boot-only helpers. Runtime `Handle`/`Run` paths through those same methods,
indirect chains and unrelated `Boot` roots still report. Thirteen new cases and
the actual pre-Finalize Core provider call establish the boundary.
[Boot source proof](semantics/d5-boot-source-proof.json)

B-1 changes the three Go fields above while retaining historical wire bytes and
the v0.7.2 schema/version/digest guards. Its baseline falls from 815 to 779:
35 obsolete identifier entries are removed, one repeated historical literal is
consolidated, and seven existing literal identities are moved to their actual
source locations. B-7 changes the new overflow diagnostic to `tenant` and moves
one pre-existing product-setting literal identity; its 210-entry budget and the
stored value remain unchanged. D-5 has no baseline change.
[Exact replay and preservation proof](semantics/b1-source-replay-proof.json)

The two fixture path renames preserve their bytes. The file-limit correction
moves the identical baseline-helper body. The A/F corrections use the exact
ruled port-testing package contexts and direct reads from the same foundation
application; runtime misuse and inclusive cycle controls remain. D-4 returns
typed public errors while retaining underlying causes, refusal boundaries and
transaction outcomes. [Independent review scopes](attestations/semantic-reviews.json)

The remaining owner question lists **53 A-rule findings**: 21 A-1, two A-3,
26 A-5 and four A-6. It includes the exact L2 manifest peer edges, retained
security consumers, other peer imports, tooling/runtime catalogue boundaries
and directed cycles. The question is published at
[Core #54 comment 7409487820](https://github.com/gorazana/core/pull/54#issuecomment-7409487820)
and [archived verbatim](architecture-failure/d2-question.md). These findings
remain enforced. Focused success does not establish a new complete finding
count or resolve the pending owner decisions.

## Rollback preserves recoverable original source

The separate reviewed local concern `85ac385` fixes an incomplete rollback
deleting the stage that still contains the original module and its journal.
The session now retains the stage when restoration itself fails, while releasing
the generator lock. An ordinary operation error followed by successful rollback
still cleans up. The journal format, API and recovery collision checks do not
change.

The same Prune/Remove regression bytes fail on old source `98a49da` because the
journal disappears. On fixed source they prove both original and independently
created obstructing source survive, further begin/recovery attempts refuse
without changing files, and ordinary recovery restores the exact original tree
after the obstruction is moved aside. Forced recovery does not overwrite the
obstruction. [Red/green receipt](rollback-preservation/receipt.json),
[independent source review](attestations/rollback-review.json). The concern is
published in PR160. Complete composed acceptance remains pending.

## Browser timeout diagnosis and unchanged controls

Source remained clean at `d0843f0d7957f6bbcbbb909a222fcb53090c6500`, tree
`c1fbf1ad064cf53237f6934a5d177a29c63f2ad5`, throughout the isolated experiments.

| Observation | Compile check | Result |
| --- | ---: | --- |
| Original isolated environment | 120.11 s | Existing child deadline killed Go; no compiler diagnostic. |
| Disk-backed `TMPDIR` and `GOTMPDIR`, old tmpfs build residue retained | 115.57 s | PASS, only 4.43 s deadline margin. |
| Same disk-backed environment after disposing of confirmed inactive build output | **6.26 s** | PASS; all seven lifecycle controls also PASS in 3.22–5.86 s each. |

The slow linker's sampled counters reached **180,146 major faults** and
**218,210,635,776 read bytes**, with about 274 MB resident and repeated
`folio_wait_bit_common` waits. After resource relief, an active linker sample
had **one major fault**, **zero backing-store read bytes**, and about 1.1 GB
resident. This identifies repeated input-page eviction under memory pressure.
The final package completed in **38.533 s**, two top-level and seven subtests,
zero failures/skips. The 120 s child deadline and 180 s diagnostic outer
deadline were unchanged. No source overlay or assertion change was needed.

The [cleanup inventory](browser/browser-temp-cleanup-d0843f0.json) identifies
exactly four disposed directories, totaling **1,138,557,191 bytes**, from closed
C3/standins runs. Available memory rose from 2,064,440 kB to 3,174,292 kB.
Both Go caches, an unproven 392 MB directory, all source, logs and B5 tools were
left intact. Global process-reference scanning was unavailable across execution
PID namespaces; the inventory records explicit owner confirmations, closed
sessions, timestamps/source provenance, and the precise cleanup authorization.

Raw results, samples and the exact harness are linked by the
[diagnostic receipt](browser/browser-diagnostics-d0843f0-receipt.json) and
[artifact index](log-index.json). The archived
[harness](browser/browser_isolation_probe.py) retains the original absolute
workspace/tool paths and source guard. The initial browser experiment used
disk-backed temporary files. The later complete run exposed a separate Git
discovery constraint with that location. The final environment below keeps the
shared cache on disk, uses an unversioned temporary directory and serializes
package builds after the confirmed inactive residue was removed. The evidence
does not support a general prohibition on tmpfs or an increased test deadline.

## Generated-application VCS failure: exact Go temporary-directory behavior

The [diagnostic receipt](vcs/vcs-diagnosis-cffc5a9.receipt.json) identifies why
moving only `TMPDIR` did not repair Git status 128. In the actual **Go 1.26.11**
toolchain, `testing.T.TempDir()` creates directories beneath **`GOTMPDIR`** when
it is set. Both the original run and the attempted `/tmp` comparison kept
`GOTMPDIR` beneath `/workspace`. The generated fixture therefore never moved.
The [exact toolchain excerpt and source hash](vcs/vcs-go1.26.11-tempdir-source.txt)
record the documentation and implementation.

Git tracing showed `git status --porcelain` running in `/workspace`, whose
repository marker was an empty directory. Git correctly rejected it. A
logging-only test overlay confirmed the generated application's actual path
beneath the disk `GOTMPDIR`; it changed no assertion. The earlier interpretation
that the `/tmp` comparison disproved the workspace-marker explanation was
premature: the comparison changed the wrong variable for `t.TempDir()`.

The final rerun uses the following environment:

| Setting | Value |
| --- | --- |
| `TMPDIR` and `GOTMPDIR` | `/tmp/gorazana-c3-go-final-20261204`, with no parent Git repository |
| `GOCACHE` | `/workspace/scratch/1df10443455f/go-cache` |
| `GOFLAGS` / `GOMAXPROCS` | `-p=1` / `2` |
| Module resolution | `GOPROXY=off`, `GOSUMDB=off`, no private direct fallback |
| Toolchain | Go 1.26.11, Node 22.23.5, `GOTOOLCHAIN=local`, `GOWORK=off` |

All **four affected top-level tests and both startup subtests pass with race
detection**, zero failures/skips, on unchanged `cffc5a9`, tree `992e334`.
The CLI package completed in 2.065 s and appui in 37.587 s. The final rerun
contains no overlay or Go/Git wrapper. Version stamping, source assertions and
timeouts remain unchanged. It covers the real development process fixture,
failure reporting during cancellation, generated-host bootstrap/build, and
both normal/broken application startup controls.

A separate experiment with a valid parent temporary repository also passed
startup, corroborating the VCS cause. It is retained as **diagnostic evidence
only**: an inherited repository can affect tests of missing repositories and
parent discovery, so it is not the complete-suite environment. No global Git
configuration or outer workspace marker was changed. The earlier failed
traces, logging overlay, successful normal rerun and this discarded environment
experiment are all preserved; none substitutes for a full composed result.

## Interrupted full runs — never PASS

[interrupted/summary.json](interrupted/summary.json) records the full raw-event
counts, failure/skip identities, source and interruption authority.

| Source | Terminal state | Observed events before interruption |
| --- | --- | --- |
| Local `88830f5` / published `e74bb925`, tree `0419830` | Session 48427 interrupted, exit 130 | 1,411 top + 3,220 sub PASS events; one top + two sub FAIL events; CLI package build failure; five named skips. Not a complete run. |
| Local `d0843f0` / published `b60d391`, tree `c1fbf1a` | Session 52082 interrupted, exit 130 | 1,162 top + 1,717 sub PASS events; three top + five sub FAIL events; nine named skips. CLI stale expectations/cycle and browser deadlines remained. Not a complete run. |
| Local `b16b402` / published `d52bd35`, tree `f97cf61` | Automatic approval review stopped the synthetic `example.test` lookup; final exit unknown | 297 top + 512 sub PASS events and one named skip observed. No final Go process status. Not a complete run. |
| Local `cffc5a9` / published `4e29068`, tree `992e334` | Session 53738 interrupted, exit 130 | 1,672 top + 3,877 sub PASS events; four top + two sub FAIL events; nine named skips. Generated application VCS stamping failed under the workspace temporary directory, and one testbench assertion still expected the superseded host table-prefix rule. Not a complete run. |

Package-level skip events, including packages without test files, are reported
separately in the raw summary. Passing counts above neither sum to a combined
acceptance result nor erase the failed or unexecuted portions.

The inventory follow-up uses the existing isolated/offline resolution helper
because every candidate in that test is a local fixture. It preserves the
missing-replacement rejection and all source snapshots while preventing the
synthetic hostname lookup. This changes test environment isolation, not runtime
resolution semantics or a network permission rule.

The `cffc5a9` VCS failures prevented executable generation, after which a
process-reporting test waited for an executable that did not exist. The
four-test comparison that changed `TMPDIR` only was also interrupted (session
61508, exit 130). Its original reason is retained as an interim interpretation,
with the exact `GOTMPDIR` correction above. The separate storage-ownership test
now follows R29's cross-owner table collision rule in `6ba76fa`. It proves a
single owner can retain historical `users`, rejects two owners in the same or
different scopes, rejects a Core/package collision, and proves capability
ambiguity advice cannot hide the ownership error. Its obsolete prefix
expectation was a real test correction, not an environment failure.

## Pending completion and release boundary

The current work state is explicit in [pending.json](pending.json). The complete
replacement Go/architecture gates, complete generated scenarios and owner
decisions remain pending. New results are added only with their exact source and
final outcome. Tool installation or a successful package load does not establish
application or release acceptance.

The full `go test -race ./...` run on `13b28a5` completed at 11:42:30 UTC with
exit one and clean unchanged source. Its `moduleops` package failed at
`TestRemoveAndMoveRefuseALockChangedWhilePlanning/prune`, an assertion about the
authored planning-conflict message. The architecture package also failed:
`TestCore` started, then emitted `signal: killed`; the package elapsed time was
17.55 seconds. It emitted no rule findings or named `TestCore` failure event.
The previously recorded 53 A-rule findings are not a result of this run. The
completed raw logs are now archived as a failed full run. Six architecture tests
and two subtests passed before `TestCore`; the stream has no build-failure event.
The [exact diagnosis](full-race-13b28a5/archtest-diagnosis.json) confirms the kill
but does not establish an out-of-memory cause. A separate one-literal
correction at `3662d70` has independent source review, with the existing test
and session unchanged. Its exact existing regression now passes under race
detection: one top-level test and three subtests, zero failures/skips, clean
source. It is published in PR161. The earlier
[source-only receipt](prune-message/source-receipt.json) and subsequent
[runtime receipt](prune-message/race.receipt.json) remain distinct; no complete
latest-source acceptance is inferred from this focused result.

The pinned UI verification dependencies installed successfully with Node
22.23.5 and `npm ci --ignore-scripts`: 53 packages in seven seconds
([installation log](ui/ui-npm-ci.log)). The UI contract test itself is still
pending. The real-provider and Windows script corrections (`f64da615`,
`189f5b06`) have independent source review and five Python tests with 15 mutation
subcases ([receipt](external/gate-scripts/receipt.json)). Shell syntax and the
embedded Python blocks were checked; actual PowerShell/Windows and Go/npm
execution were not performed at that checkpoint.

The independent-package script (`fc3f7ad`) has independent source review and
seven passing Python helper tests, rerun by its reviewer
([immutable receipt](external/independent/independent-gate-python-final.receipt.json)).
At that initial checkpoint its Go probe was parsed/formatted only. The later
unchanged live run on `f19d852` failed while building its first generated bench:
the published bootstrap called an absent `configureUI`. Later helper, feature
and pair stages were not executed. The no-kit hook correction has its own
six-test focused proof, including actual ordinary child builds. The second
unchanged scenario on `13b28a5` passed that earlier failure point and completed
key/migration/npm/type/glyph initialization. Its first bench then failed
`npm run build` with **33 TypeScript diagnostics** from stale Help consumers
against regenerated HTTP types. The new Go helper, standalone/mixed feature
tests and actual provider-pair stages were not reached. That receipt establishes
an application-consumer gap; it does not establish a later network, pin or
provider failure. [Second full-scenario failure](independent-generated-second-failure/receipt.json)

Companion behavior/baselines remain B5-owned; content-only UI and its complete
application lifecycle remain A4-owned. C3 owns the coherent published candidate
inputs and generated/external tooling. The merged R30 ruling resolves the
capability-ordering policy and its focused implementation passes. Complete real
Defender/Tenancy paired feature acceptance and coordinated source pins remain
separate gates. Historical pins and failed companion hosted runs are not
evidence for the new composition.

The [exact-head companion readiness audit](companions/readiness.md), with
[structured source/run evidence](companions/readiness.json), records the current
lane work without changing companion source or running additional builds:

| Lane | Exact audited head | Remaining evidence or source work |
| --- | --- | --- |
| Defender B5 | `5dec932780757b9b69afd22cd7c174d7c42bfc00` | R28.4 named auth entries/default preservation; 20 exact historical P-3 table records; coordinated dependency/application gates. |
| Tenancy B5 | `f426c4020b4da6018c652bb83f07005a773cf187` | R28.1 owner-based adoption replay, R28.2 restored-job permission checker, R28.3 passive diagnostics, remaining application-bound registry readers, nine P-3 records and required SQLite/PostgreSQL/feature gates. |
| Native B5 | `5277c34dc14454d932bd14ea229ec07d829bf0f3` | Current dependency/target/login/Windows/packaging acceptance; no additional source defect identified by the bounded audit. |
| UI-react A4 | `15a08f8cbd4a24dce795f45ae18b31e5da51ca85` | Content-only Help clients, refreshed generated types, retained rendering/link/cancellation/visibility controls and complete npm/pnpm application acceptance. |

The audit preserves nine exact-head hosted results. Failed independent/package
or installation gates and conditional skips are not successful cohort/platform
acceptance. It also identifies eight groups of dependency/workflow/profile/
application pins to coordinate after B5/A4 source completion. The R21 hook is
already present; Help article renderer/locale authority is resolved, and Core's
article route key is already correct. Those points are not pending design
questions. The completion DTOs/routes still consumed by Core's copied resources
and the kit remain the A4 source gap.

Before release, retain the complete Core/companion/application/PostgreSQL and
platform checks, exact staticcheck/vulnerability policy, required Windows jobs,
lockstep merges, and manual main-branch release guards. No tag was created by
this continuation. A later released anonymous-consumer proof must remain
separate from prerelease local replacement/source checks.

## Integrity and reproduction

[checksums.sha256](checksums.sha256) covers every archived file except itself.
[log-index.json](log-index.json) maps copied inputs to artifact paths and records
both original and stored SHA-256 values. Gzip output uses compression level 9,
timestamp zero and an empty filename field. Raw source/log bytes are preserved;
compression does not change the recorded result or scope.

[Packaging integrity](integrity.json) and the
[independent metadata review](attestations/records-review-through-pr160.json)
state their precise scopes. The review's one stale rerun phrase is corrected;
the later Python, completed full-race and formatting proofs retain separate provenance.

From this directory:

```sh
sha256sum --check checksums.sha256
gzip -dc logs/module-r28-race.jsonl.gz
gzip -dc logs/final-go-race.jsonl.gz
```

The source patch ledger, generated proof overlays, simulated-major harness and
browser harness are preserved as reproduction inputs. Their own receipts state
which inputs were executed, which were prepared only, and any original absolute
paths. Do not run cleanup from an archived receipt: its authorization applied
only to the four specifically identified completed sessions.
