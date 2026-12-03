# C3 schema-2 architecture checker — 3 December 2026

**PASS — [Core PR #90](https://github.com/gorazana/core/pull/90)** merged normally into `release/v0.8`. This acceptance covers strict schema-2 declarations, final contribution points, scoped migrations and ADR-21 provider inventories. Step-5 application and release acceptance remain separate.

## Exact source

| Identity | Commit | Tree |
| --- | --- | --- |
| Published source | `a2802c844eb3af080a46518abc841b55f63dcf10` | `53d07bd9d9e7b56b45787c21610669674301c167` |
| Reviewed local producer | `1394e7b08eff83c4a9f721e38d5ddaa479860615` | `53d07bd9d9e7b56b45787c21610669674301c167` |
| Normal merge | `1c284f8424f8649b450792e5cbd65537a9ea511d` | `53d07bd9d9e7b56b45787c21610669674301c167` |

The merge parents are cohort `b874fffe1afa7587a26b7fe11b0857971200724b` and the published source. [receipt.json](receipt.json) records all 15 changed paths and their byte identities. All final trees match. No baseline, allow-list, layer policy, API/protocol snapshot, runtime API, dependency, workflow or historical upgrade rule changed.

## Accepted behavior

The checker uses the actual strict `manifest.Decode` for schema-2 package declarations and reads the final typed point items. Migration evidence comes from actual `database.ScopedMigration.Up` table creation, including named callbacks outside migration folders. Reassignment, escaping values and changed finite-loop names cannot leave stale accepted evidence.

ADR-21 checks inspect actual provider inventories from `Module.Providers()` and direct `module.New` arguments. They count instances, retain duplicates and exclude unused receiver declarations. Computed, mutated or escaped inventories receive located observed-contract diagnostics. Exactly one provider instance must own each provided capability; cross-provider own-use needs a requirement; every integration dependency must be optional. Two-way parity remains enforced for mandatory and optional requirements and their observed calls or integration gates.

The unchanged folder/layer checks were consolidated into the existing rules file to preserve the production file budget. The README open-items list was updated. Real-loader tests use actual manifest and pinned Goravel types. Direct constructor syntax fixtures are not presented as an application bootstrap or complete runtime selection test.

## Verification

| Check | Observed result |
| --- | --- |
| Final complete architecture suite, explicit cohort base `b874fffe…` | 751 passing named test/subtest events, zero failures/skips |
| Final audit | 2,369 findings; 3,124 unchanged baseline records; zero new, including advisory |
| Focused normal and actual race checks before the mechanical cohort merge | The same 216 passing named events in each run, zero failures/skips |
| Final vet and pinned Staticcheck | Exit 0 |
| Independent source review | PASS; earlier concrete migration/provider evidence defects were corrected |
| Exact-source [Core workflow 47099983634](https://github.com/gorazana/core/actions/runs/47099983634) | 10 successful jobs, three conditional skips |

[local-verification.json](local-verification.json) records phase-specific source attribution, counts, original log hashes, matching identity-set hashes and reproduction selections. The 216-event runs are not claimed as post-merge reruns or added to the 751-event total. [architecture-audit.txt](architecture-audit.txt) retains the exact audit output. [review-history.json](review-history.json) and the two original review logs preserve earlier failures and their correction without upgrading those earlier phases to final acceptance.

The hosted [architecture job](https://github.com/gorazana/core/actions/runs/47099983634/job/144230890657), [Go/vet job](https://github.com/gorazana/core/actions/runs/47099983634/job/144230891322), Staticcheck, vulnerability enforcement, UI contract and five Linux package jobs succeeded. Complete returned job and step metadata is in [hosted-verification.json](hosted-verification.json). Windows, `cli_acceptance` and `tag_minor_release` were conditional skips. The exact-source query returned no separate CLI workflow; no CLI, Windows or release pass is inferred from this source.

## Remaining classification question

The PR records D2's still-open authority question for static capability classification: runtime selection knows the installed application universe, while a single-package audit does not. This change retains existing strict P-4 parity and does not silently exempt unknown framework/private bindings or introduce another provider-selection engine. That separate classification question does not negate the concrete approved checks above.

No release was dispatched, no tag was created and no branch was force-pushed for this acceptance. Verify retained files with `sha256sum -c SHA256SUMS` from this directory.
