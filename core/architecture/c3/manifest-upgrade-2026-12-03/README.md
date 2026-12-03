# C3 historical manifest upgrader acceptance — 3 December 2026

**Outcome:** [Core PR #69](https://github.com/gorazana/core/pull/69) merged normally into `release/v0.8`. Its exact published source has **13 successful hosted jobs, four conditional skips, and no failed or unfinished jobs**. This receipt covers the accepted historical upgrade concern, with no release or tag claim.

## Source, local producer and merge

| Identity | Commit | Tree |
| --- | --- | --- |
| Published source | [`4c6a1943c5f7e40bd6eedf67560926b75d8a2f6f`](https://github.com/gorazana/core/commit/4c6a1943c5f7e40bd6eedf67560926b75d8a2f6f) | `082101e5f8b7851765d51c47505279cc0ddc18dd` |
| Final local producer | `138743e37d4a4fafaf96a2d4e8031e8a7eaefd9d` | `082101e5f8b7851765d51c47505279cc0ddc18dd` |
| Normal merge | [`674d852bd5ca023bb3821f0b5c7f954ac5a970c5`](https://github.com/gorazana/core/commit/674d852bd5ca023bb3821f0b5c7f954ac5a970c5) | `ce5e419667653b074b1b213eea5dcd927cac41e4` |

The source and local producer have **identical trees**, with different commit IDs and parents. The final local normal run therefore checks the published source's content. The merge completed at **10:37:08 UTC**; its parents are `44f4ac5f990d25cb2e7e3caffea99545c0b6d23b` and the published source. The first parent includes the UI refresh, so the combined merge tree differs from the checked source. Source checks are not presented as a rerun on that combined tree.

GitHub's PR metadata names comparison base `a8d2c95af8b54c4a21b18d0ab3affe6dbedbd411`; the actual merge's first parent is recorded separately above. [receipt.json](receipt.json) preserves all parents, the merge-only changed paths, and independently verified SHA-256 hashes and Git blob identities for **all 24 changed source files**. Each of those 24 files retains identical bytes in the normal merge.

## What the accepted concern establishes

The pure [historical planner](https://github.com/gorazana/core/tree/4c6a1943c5f7e40bd6eedf67560926b75d8a2f6f/internal/upgradepkg) owns schema-1 parsing and conversion. Before v0.8 it retains valid schema 1 and changes only the Core range. At v0.8 it produces a fully validated schema-2 manifest before the stage writes files or advances its pin. An already-converted manifest receives a range-only edit that preserves its interface versions and other bytes.

Interface versions follow ADR-20 R6:

| Input contract | Authority and result |
| --- | --- |
| Contract provided under the package's own key | Declared first-schema-2 policy supplies `1.0` |
| Existing reserved-owner contract | The exact target release's Core table supplies its current name and interface major |
| Removed reserved-owner contract | The table supplies a located manual diagnostic and guide |
| Contract supplied by another package | Its independently identified, installed schema-2 manifest supplies the interface major |
| Unresolved contract | Located manual diagnostic, no edits and no completed-stage receipt |

The published [capability table](https://github.com/gorazana/core/blob/4c6a1943c5f7e40bd6eedf67560926b75d8a2f6f/module/manifest/capabilities.json) contains **30 live contracts and 18 historical removals**, with no later-step renames. An installed provider can resolve a historical nonreserved removal; reserved owners retain Core-table precedence. Package release versions never substitute for interface versions.

Unknown schemas and unresolved capabilities stop the stage before writes. Conflicts and owner-controlled target/sync metadata receive manual instructions. Canonical current/previous names and repeated cross-list bindings collapse only after authoritative resolution; conflicting ranges remain blocking. Authority lookup failures retain the located instruction and their original cause.

The CLI uses private alternate `go.mod`/`go.sum` copies for Go metadata resolution. Identity checks, duplicate and escaped duplicate JSON keys, case, unknown fields, trailing data, symlink/nonregular-file rejection, exact scalar defaults, stage rollback and completed-stage pin retention remain covered. `SetCoreRange` moved into upgrade tooling with its byte-preservation regression and fixed historical fixture; no runtime forwarding function was added.

## Local verification and source boundaries

The runs used **Go 1.26.11**. Selected non-secret execution controls and reproduction commands are in [local-verification.json](local-verification.json); no environment dump or credentials are archived.

| Evidence | Source association | Observed result |
| --- | --- | --- |
| Final combined normal run | Local producer `138743…`, tree-identical to published `4c6a194…` | **939 passing test/subtest events, zero failures, four existing Native prerequisite skips** |
| Earlier focused race run | `8f2f8fa046f01564569a9f80c765d3e36460bd38`, tree `f68603bd1846de239268e62b8fbcfbff0e362923` | **895 passing events, zero failures, the same four prerequisite skips** |
| Earlier normal architecture suite | The same earlier `8f2f8fa…` source | **543 passing events; 2,371 findings / 3,124 unchanged baseline records / zero new** |

The final normal run covers `internal/upgradepkg` (**368** passing events), `internal/apppackages` (**174**), and `cmd/gorazana` (**397** plus four skips). It is a three-package integration run, not a whole-repository test claim. The earlier race run is **not a final-source race rerun**, despite its original filename containing `final`. Its 895 passing package/test identities are a subset of the final normal run's 939 identities; these counts must not be added together.

The four local skips are `TestNativeManagerRealBuild`, `TestNativeManagerRealBuildFailureCleansAdapter`, `TestNativeManagerRealDevCleansAdapterOnCancel`, and `TestNativePackagingRealTaskCancellation`. Their [recorded prerequisite messages](native-prerequisite-skips.txt) require the unavailable pinned Wails v3.0.0 CLI.

[Final normal results](local-cohort-normal.results.jsonl) and [earlier race results](earlier-race.results.jsonl) retain every pass/fail/skip result event, including separate package results. The [earlier architecture audit](earlier-architecture-audit.txt) retains the relevant audit output. Machine metadata records original log hashes, extraction rules and source associations. The original JSON logs do not themselves embed the shell command or Git commit; their lane attribution and independently checked tree identities are explicit in the machine record.

The real-Go authority loader test passed for both a cached provider and a relative replacement in the final normal run. It executes actual `go mod download -json -modfile=…` and `go list -m -json -mod=mod -modfile=… all` commands against temporary file-only proxy modules and isolated caches. It checks exact target-source authority, interface/package-version separation, unchanged source `go.mod`/`go.sum`, private metadata writes and cleanup. These are controlled local modules, not an external module-service acceptance test.

[CLI RED excerpts](cli-red.txt) preserve conversion and unresolved-stage failures before integration. [Review RED](review-red.txt) preserves unnecessary lookup for an owner-only conversion and loss of located diagnostics when lookup fails; [review GREEN](review-green.txt) records the corrected run. Those review controls deliberately remove the Go command to exercise failure handling. The PR also reports independent planner/CLI/security review, canonical-duplicate corrections, and earlier-source vet/Staticcheck success. Those statements remain attributed local reports, without inventing formal GitHub approvals, additional logs, or a final-source local rerun.

## Exact-source hosted verification

PR, run, job and commit metadata were independently fetched from GitHub after completion. The PR description still contains earlier-source verification and a pending-CI sentence; the completed records below establish the final source's hosted result.

| Run | Head | Event | Successful jobs | Conditional skips |
| --- | --- | --- | ---: | ---: |
| [Core 47084547934](https://github.com/gorazana/core/actions/runs/47084547934) | `4c6a194…` | `pull_request` | 10 | 3 |
| [CLI 47084547154](https://github.com/gorazana/core/actions/runs/47084547154) | `4c6a194…` | `pull_request` | 3 | 1 |

Both runs are completed with conclusion `success`. [hosted.json](hosted.json) indexes every job ID, conclusion, URL and exact head. [Raw Core jobs](hosted-core-jobs.json) and [raw CLI jobs](hosted-cli-jobs.json) preserve complete returned job metadata, including step-level skips within successful jobs. No workflow logs or environment dumps are included.

Successful jobs are `go`, `architecture`, `staticcheck`, `govulncheck`, `ui_contract`, five Linux package jobs, `native`, and the Ubuntu `npm` and `pnpm` CLI jobs. Core skipped `windows`, `cli_acceptance`, and `tag_minor_release`; CLI skipped `Windows Native task cancellation`. These four conditional skips provide **no Windows, release-only acceptance, tag or release proof**.

## Preserved bytes and remaining boundaries

The published v0.7 rule bytes remain unchanged:

```text
93360f208e5c6a20ba2f15183bdf0686e9ba1054a8a20095342b3c1ed1fa9b80
```

The source changes no architecture guard, baseline, allow-list, API policy, dependency pin or workflow. Its capability-table hash and changed-file hashes are recorded in `receipt.json`.

The typed `APIVersion` continuation with [#63](https://github.com/gorazana/core/pull/63), strict runtime consumers, new-package/bootstrap, diagnostics, target runtime and companion conversions are separate concerns. This receipt makes no complete step-5 claim and no claim that the old runtime manifest reader has already been removed.

This records change adds only this dated directory and one root index link. Existing evidence remains unchanged. Verify archive integrity from this directory with:

```sh
sha256sum -c checksums.sha256
```

Any later rerun is new evidence and must not replace these recorded observations.
