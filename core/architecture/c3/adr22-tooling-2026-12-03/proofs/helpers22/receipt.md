# ADR-22 tooling helper receipt

HEAD `cd1d9c243b83559507ba1381cc50c5deebf7ed0a`  
Tree `de361c2b89537ba0389a0732405175770928d9ae`  
Parent `5697a7456fb1a4329652de682562d12acb7bb713`

The worktree is clean. All commits are normal local commits; nothing was published.

## Implemented

Actual B4 range, naming, identity and static-manifest APIs now serve the helper callers. The private range evaluator, local/lock version guesses and duplicate module naming implementation are deleted. Only the unrelated published-build identity helper remains in internal/corecompat. The Node names export now comes from manifest.NameRules with separate key/group patterns. Scaffolding receives an explicit publication inventory; its L4 production imports no internal naming/discovery/range helpers. AddComposition has no static dependency list. App upgrades read the selected Core source descriptor and validate the strict installed manifest graph through module.CheckManifests.

The shared internal/goenv.LookupModule performs a bounded read-only Go metadata lookup, preserves logical and effective replacement identity, rejects redirected flags, avoids parent-application lookup, and never derives compatibility from tags or lock publication fields. Output is capped at 16 KiB for GOFLAGS and 1 MiB for module JSON. Its real local-replacement regression proves that the application files remain unchanged.

## Verification

| Scope | Result |
|---|---|
| Six standalone helper packages, race | 124 top-level tests / 744 including subtests; no failures or skips |
| Same packages, vet and Staticcheck | PASS |
| Pure scaffold render/composition/placement | 17 top-level / 46 including subtests; PASS |
| Pure new-package manifest producer | 6 top-level / 30 including subtests; PASS |
| Shared B4 range regressions | 6 top-level / 168 including subtests; PASS |
| Node naming/publication paths | 122 PASS / 1 Windows-only skip / 0 FAIL |
| Authored diff whitespace | PASS |
| Full appupgrade/scaffold/CLI/installer suites | BLOCKED at catalogue/purge compilation; exact output in composition-blockers.log |
| Shipped profile pin gate | Pre-existing FAIL: education still pins Core v0.7.0; keep cohort pin update with release acceptance |

Exact toolchain: Go 1.26.11, Goravel v1.18.0, Node 22.23.5, Staticcheck 2026.2.2 (0.8.2).

## Behavior changes and limits

The changed expectations, all authored files and commit/tree/parent receipts, prerequisite merge hashes, regression logs and published signature changes are enumerated in verification.json. Full affected-package execution is not claimed. The three generated runtime scaffold tests were not part of the pure named-file run. New appupgrade source-authority tests are committed but await the catalogue/purge composition before they can execute.

The remaining internal target-destination check protects historical ownership records without manufacturing a manifest. Its deletion is narrowly held for D2 per root instruction. No baseline, allow-list, snapshot, policy, upgrade-rule JSON or changelog was edited by this helper task.
