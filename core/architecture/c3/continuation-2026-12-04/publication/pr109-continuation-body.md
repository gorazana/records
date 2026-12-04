## Purpose and current status

Complete C3's CLI, bootstrap, acquisition, upgrade, architecture-checker and release-verification consumers of the ADR-22 step-5 cutover.

**Draft; complete step-5 and v0.8.0 acceptance are still pending.** Current C3 head is `b68fc21aa0bc5706ac7540b3c0660c42162d6e4c`, tree `fb539154edf8440affca7214fceddb833c7583f1`, matching local composition `13b28a5b61a332652736faaf63c460015fff2f03`. Normal ancestry preserves the recovered C3/B4 work and includes approved D2 rulings #131, #132 and #148. No force push, release dispatch or tag was created.

Evidence is being appended to [records PR #24](https://github.com/gorazana/records/pull/24). The [earlier immutable recovery record](https://github.com/gorazana/records/blob/654b2fbe3a71ca553fb6108faee78ad9c4c3313a/core/architecture/c3/adr22-resumed-2026-12-03/README.md) remains historical evidence; later continuation receipts retain exact source, commands, hashes, failed controls and scope limits.

## Completed C3 changes

- Preserve the recovered operator-named acquisition, isolated live registration capture, surgical composition edits, retained v0.7.2 recognition, application-bound bootstrap, Help client and native tool consumers.
- Implement R29 explicit passive stand-in configuration: literal capabilities/package/tenant-package lists, registry-owned grants and RouteOwner-based tenant scope. Delete constructor I/O and the sidecar JSON.
- Preserve existing physical table names, enforce shared duplicate-table ownership, and implement historical P-3 records with strict stale/duplicate checks and transactional schema-1 conversion. Package authors explicitly supply their historical baselines.
- Implement R13's single exported destination validator and R26's exact candidate-tag rule. R30 now orders only required capabilities, preserving optional version checks, Integration gating and P-4.
- Publish the release-source verifier correction, schema-2 real/independent-package gates, removed Windows-flag correction and offline synthetic-source fixture.
- Complete the published API migration evidence: **511 Core incompatibilities have 511 exact Core records**, plus four separately verified Defender records, for **515 total**. Three storage-field renames preserve lock JSON keys, schema, order, physical names and historical source bytes.
- Correct the bare application UI hook before kit installation; keep described-page refusal when no kit is configured.
- Correct exact test-context classification, three framework application reads, permitted provider Boot panic reachability, neutral fixture paths/diagnostics and file size. No peer or cycle baseline was widened.
- Classify tool-boundary errors while preserving complete private causes, structured metadata, cancellation and genuine nil success. Generate the actual error inventory: 24 production codes added and two fixture-only codes removed.

Concern PRs #126–147 and #149–160 carry the implementation and independent-review details.

## Current verification

The exact stack remains Go 1.26.11, Goravel 1.18.0, Wails 3.0.0 and Node 22.23.5. Counts below are source-specific and must not be summed as a unique full-suite total.

| Verification | Actual result |
| --- | --- |
| R30 full module race suite | 88 top-level tests +449 subtests PASS; zero failures/skips |
| R30 focused actual-provider CLI checks | 2 top-level +5 subtests PASS; zero failures/skips |
| Bare bootstrap and kit ownership controls | 6 top-level +8 subtests PASS; real child apps build and boot; no-kit described pages fail closed |
| Neutral storage fields / boot semantics selection | 45 top-level +186 subtests PASS across five packages; zero failures/skips |
| Complete purge package | 25 top-level +13 subtests race PASS; zero failures/skips |
| Typed tool boundaries | 99 top-level +185 subtests race PASS across six packages; zero failures/skips |
| Composed A/F controls | 36 top-level +66 subtests race PASS across four packages; zero failures/skips |
| Staged-source preservation | Original-source red reproduced; fixed 13 top-level +8 subtests race PASS; zero failures/skips |
| Actual composed API/protocol generation and `audit.checkSurface` | PASS, zero findings; all 274 package variants, 86 public packages and 1,069 files loaded; **zero exclusions/type errors**; only the expected error inventory changed |

The earlier bounded G2 result that excluded testbench/CLI is superseded by the complete typed surface results above.

The last **complete architecture run** at local `a853142` failed TestCore with **139 new enforced findings**, while its other 189 top-level tests and 738 subtests passed. Focused corrections are complete; the complete architecture rerun is pending. No whole-Core race pass is claimed: prior full runs are preserved as failed, interrupted, or automatically terminated receipts.

The original generated scenario was rerun at exact local `13b28a5`. It passed the old missing-`configureUI` failure: key generation, migrations, npm install, type generation and glyph generation completed. `npm run build` then failed with 33 TypeScript diagnostics because the copied Help clients still use removed checklist/guide/progress contracts and `HelpSearchResult.summary`, plus a Status key type. Actual helper/HTTP/paired stages did not run. [The exact A4/B5 handoff](https://github.com/gorazana/core/pull/54#issuecomment-7410224590) records the source defects; no scenario was skipped or replaced.

## Open architectural question for D2

Per the binding implementation-prompts common preamble, only ambiguous architectural choices are held. [Core #54 comment 7409487820](https://github.com/gorazana/core/pull/54#issuecomment-7409487820) contains the complete source-ledger question for **53 enforced A-rule findings**:

1. The final module API's exact dependency on its L2 manifest.
2. Retained L1 consumers of the final security permission port.
3. Fourteen exact same-layer import occurrences needing approved boundaries.
4. Four tooling imports of the runtime catalogue needing the ruled shared boundary.
5. Twenty-six new directed cycle pairs under the required test-inclusive graph.

No broader test exclusion, peer allowance, layer reassignment or baseline growth has been applied. The former R29 authority/table-name questions and the R30 optional-edge question are **resolved and implemented**, not remaining design blockers.

## Remaining acceptance and coordination

- #160 fixes the separate session-cleanup defect: original-source controls fail for both prune/remove, and the fixed source passes 13 top-level +8 subtests while preserving both source versions and the journal through refused recovery and eventual exact restoration.
- The complete immutable Core race suite is running on `13b28a5` without exclusions. Complete architecture, vet/build, pinned staticcheck/govulncheck and UI-contract gates remain required, followed by the blocked generated/package/application scenarios.
- B5 owns remaining companion R28 behavior and per-package P-3 baselines; A4 owns current UI/application acceptance. Exact current-source deficiencies and hosted receipts are being rechecked independently.
- Coordinated final pins and full [Defender #2](https://github.com/gorazana/defender/pull/2), [Tenancy #2](https://github.com/gorazana/tenancy/pull/2), [Native #2](https://github.com/gorazana/native/pull/2), [UI-react #3](https://github.com/gorazana/ui-react/pull/3), profile, PostgreSQL, npm/pnpm, Windows and native acceptance remain required.

Release remains the already-authorized `ci.yml` workflow dispatch **on main** with `release_minor=true`, an actual `[release:next-minor]` marker and every required job passing, followed by fresh anonymous install/add-Defender/sign-in verification. Steps 9/11 remain ordered after step 5 and the required ports releases.

