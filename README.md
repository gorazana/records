# Gorazana records

Historical process records, verification evidence, phase proofs and lead notices
for Gorazana. Production source and current architecture decisions remain in
[gorazana/core](https://github.com/gorazana/core).

## Release verification

| Record | Entry point |
| --- | --- |
| Core v0.7.2, 3 December 2026 — PASS | [Exact-main 17-job gate, 18 tag proofs, immutable origin and test counts](core/releases/v0.7.2-2026-12-03/README.md) |
| Core v0.7.2 public consumer artifact, 3 December 2026 — PASS | [Verified artifact digest, add-Defender output and browser sign-in proof](core/releases/v0.7.2-2026-12-03/public-consumer-artifact/README.md) |

## Architecture verification

| Record | Entry point |
| --- | --- |
| C3 schema-2 architecture checker, 3 December 2026 — PASS | [Strict declarations, provider inventories and exact-source hosted checks](core/architecture/c3/schema2-checker-2026-12-03/README.md) |
| C3 Core composition, 3 December 2026 | [Preserved Core inputs, add/remove regressions and exact-source hosted checks](core/architecture/c3/bootstrap-composition-2026-12-03/README.md) |
| C3 historical manifest upgrader, 3 December 2026 | [Accepted conversion, source-equivalent local proof and exact-source hosted checks](core/architecture/c3/manifest-upgrade-2026-12-03/README.md) |
| C3 tooling foundation, 3 December 2026 | [Strict provenance, local verification phases and exact-source hosted checks](core/architecture/c3/tooling-foundation-2026-12-03/README.md) |
| C3 manual upgrade rules, 3 December 2026 | [Merged advisory rules, real-Go completion controls and hosted acceptance](core/architecture/c3/manual-upgrade-rules-2026-12-03/README.md) |
| C3 security renewal acceptance, 3 December 2026 | [Merged policy, exact-source hosted jobs and expiry checks](core/architecture/c3/security-renewal-2026-12-03/README.md) |
| C3 settings payload boundary, 3 December 2026 | [Exact settings signatures and checker regression proof](core/architecture/c3/settings-boundary-2026-12-03/README.md) |
| C3 ADR-20 R9 checker, 3 December 2026 | [Checker regressions, architecture/race gates and root asset proof](core/architecture/c3/adr20-checker-2026-12-03/README.md) |
| Core P-A security prerequisites, 1 December 2026 | [Compatibility, vulnerability and endpoint evidence](core/architecture/phase-a/security-2026-12-01/README.md) |
| Core P-A continuation, 2 December 2026 — provisional | [Accepted C-3 boundary and local cutover proof; release acceptance pending](core/architecture/phase-a/continuation-2026-12-02/README.md) |
| Core C3 security review, 3 December 2026 | [Fresh exact-pin compatibility and vulnerability evidence](core/architecture/phase-a/security-2026-12-03/README.md) |

## UI verification

| Record | Entry point |
| --- | --- |
| A4 Phase 4, Core v0.7.2, 3 December 2026 — candidate/main/tag PASS; UI v0.1.0 published | [Exact candidate/main gates, immutable UI tag and completed five-job tag verification](ui-react/phase4/core-v0.7.2-2026-12-03/README.md) |
| A4 Phase 4, Core v0.7.1, 3 December 2026 — PASS for released kit721 | [Complete corrected rerun; original phone harness FAIL preserved](ui-react/phase4/core-v0.7.1-2026-12-03/README.md) |
| A4 Phase 4, Core v0.7.0, 3 December 2026 — FAIL | [npm and pnpm application acceptance, artifact hashes and release dependency](ui-react/phase4/core-v0.7.0-2026-12-03/README.md) |

## Step-5 integration diagnostics

| Record | Entry point |
| --- | --- |
| C3 tooling checkpoint, 3 December 2026 — partial passes; full integration FAIL/PENDING | [Published sources, scoped proofs, exact hosted failures, withdrawn proposals and remaining owner questions](core/architecture/c3/step5-tooling-2026-12-03/README.md) |
| C3 ADR-22 tooling, 3 December 2026 — focused PASS; cohort PENDING | [Exact composed source, checker/diagnostics/helper proofs and bounded unresolved questions](core/architecture/c3/adr22-tooling-2026-12-03/README.md) |
| C3 resumed ADR-22 integration, 3 December 2026 — focused PASS; full integration FAIL/PENDING | [Recovered checkpoint, resumed source, generated-app and migration proofs, hosted failures and remaining owner decisions](core/architecture/c3/adr22-resumed-2026-12-03/README.md) |
| C3 continuation, 4 December 2026 — complete architecture FAIL; scoped corrections PASS; composed/cohort acceptance PENDING | [Source mappings through PR161, R30 ordering, 511 Core plus four companion migration records, exact architecture findings and corrections, browser/VCS diagnosis, and preserved interrupted runs](core/architecture/c3/continuation-2026-12-04/README.md) |
| C3 gate follow-up, 4 December 2026 — 53 architecture owner findings remain | [PR162–163 corrections, exact full checker results, vet/build/UI-contract evidence, hosted CLI/Core diagnoses and source-specific vulnerability results](core/architecture/c3/gates-2026-12-04/README.md) |
| A4 initial UI/Core integration, 3 December 2026 — FAIL with partial passes | [Separate UI initial/follow-up and Core fixture snapshots, exact job scopes and verified artifact hashes](a4/step5/integration-diagnostics-2026-12-03/README.md) |

## Core record index

The initial collection preserves **113 files / 1,685,601 bytes** from Core commit
[`a8f0dbfb2058114e74062fc8b6d88e7da58f7cca`](https://github.com/gorazana/core/tree/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca).
The owner authorized this move under D-12 and P-A step 3.

| Collection | Files | Entry point |
| --- | ---: | --- |
| Lead notice | 1 | [Lead notice](core/docs/LEAD-NOTICE.md) |
| Core v0.6 release evidence | 1 | [Release evidence](core/docs/release-v0.6-evidence.md) |
| CLI evidence and screenshots | 3 | [CLI captures](core/docs/evidence/cli/README.md) |
| Development verification reports | 3 | [Authentication contracts](core/docs/development/auth-contracts-verification.md), [Native headless](core/docs/development/native-headless-verification.md), [single-tool verification](core/docs/development/single-tool-verification.md) |
| UI phase 0 | 100 | [Review and proofs](core/docs/ui/phase0/README.md) |
| UI phase 1 | 4 | [Implementation record](core/docs/ui/phase1/README.md) |
| UI phase 2 | 1 | [Owner authorization](core/docs/ui/phase2/AUTHORIZATION.md) |

See the [complete Core index and reproduction notes](core/README.md),
[byte-level provenance manifest](core/manifest.json),
[SHA-256 checksums](core/checksums.sha256), and
[historical source-link index](core/REFERENCE-LINKS.md).

Imported files are retained byte for byte. Historical failures and limitations
remain recorded as originally reported; copying them does not rerun or upgrade
their acceptance status.
