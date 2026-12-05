## Purpose and current status

Complete C3's CLI, bootstrap, acquisition, upgrade, architecture-checker and release-verification consumers of the ADR-22 step-5 cutover.

**Draft; complete step-5 and v0.8.0 acceptance remain pending.** Current published head is `354fd52fb0009d61713da25ec8634e0fa54afbb6`, tree `8232099a25b91ea3c01095d78acfceb3dc77d272`, matching local `241c1f34df324048ec7111342c13d91d1532831d`. Normal ancestry preserves the recovered C3/B4 work and approved D2 rulings #131, #132 and #148. No release dispatch or tag has been created.

**Resolved public Go candidate pin:** `github.com/gorazana/core@v0.7.3-0.20261204120541-354fd52fb000`. The public proxy metadata resolves this pin to exact commit `354fd52fb0009d61713da25ec8634e0fa54afbb6` and Go 1.26.11. This is the unreleased integration candidate; the planned release tag remains v0.8.0.

The [published continuation checkpoint](https://github.com/gorazana/records/blob/d0ef273e1b2d15e0576123641b0c154ae2143ce5/core/architecture/c3/continuation-2026-12-04/README.md) in [Records #24](https://github.com/gorazana/records/pull/24) preserves source mappings, raw logs, failed controls and reviews through #161. A separate follow-up preserves the completed later gates, hosted evidence and #162–163 corrections.

## Completed C3 changes

- Implement R29's literal passive stand-in configuration, registry-owned declaration grants and RouteOwner-based tenant scope; delete constructor I/O and the sidecar JSON.
- Preserve existing physical table names, enforce shared duplicate-table ownership, and implement strict historical P-3 records and schema-1 conversion.
- Implement R13's single exported destination validator and R26's exact candidate-tag rule.
- Implement R30 required-only ordering and cycle checks, preserving optional version validation, Integration gating and P-4. The actual Defender/Tenancy declarations order correctly in either input order.
- Preserve the recovered explicit acquisition, isolated live capture, surgical composition, retained v0.7.2 recognition, application-bound bootstrap, Help article client and native consumers. Publish the release-source verifier and schema-2 real/independent-package gate corrections.
- Complete migration evidence for **511 Core incompatibilities with 511 exact Core records**, plus four distinct Defender records. Three neutral Go storage fields retain their existing lock JSON keys and physical names.
- Repair the bare UI bootstrap hook, permitted provider Boot reachability, exact test contexts, framework application reads, fixture paths, typed tool errors and generated error inventory.
- Preserve staged original source and the recovery journal after incomplete rollback (#160), restore the safe Prune planning-conflict diagnostic (#161), consolidate unchanged checker helpers within F-2 budgets (#162), and fix the three testbench error-message capitalization findings (#163).

Concern PRs #126–147 and #149–163 carry implementation and review details. No architecture peer/cycle baseline was widened.

## Verification

Exact stack: Go 1.26.11, Goravel 1.18.0, Wails 3.0.0 and Node 22.23.5. Results below are source-specific and must not be summed as a unique full-suite total.

| Verification | Actual result and source |
| --- | --- |
| R30 complete module race suite | 88 top-level +449 subtests PASS; focused actual-provider CLI checks 2 top-level +5 subtests PASS |
| Actual API/protocol surface | Zero findings; all 274 package variants, 86 public packages and 1,069 files loaded, zero exclusions/type errors; only expected error inventory changed |
| Bare bootstrap / kit ownership | 6 top-level +8 subtests PASS; actual child applications build and boot |
| Staged-source preservation | Original-source failures retained; corrected 13 top-level +8 subtests race PASS |
| Prune conflict regression | Unchanged 1 top-level +3 subtests race PASS on local `3662d70` |
| Complete final-source architecture | On `241c1f3`: 195 top-level +764 subtests PASS, no skips; TestCore FAIL solely on the same 53 A-rule records, exactly identical including paths/lines/messages; F-2 is gone |
| Complete final-source Staticcheck v0.8.2 | PASS on `241c1f3`, exit 0, empty stdout/stderr |
| Complete vet and production build | Both PASS on `3662d70` |
| Complete unchanged UI-contract gate | PASS on `3662d70`: Go tests, generated drift check, both TS configurations, 103 frontend tests and five round-trip fixtures |
| Python policy/script suites | All 90 tests PASS on `13b28a5`; unchanged scripts are verified when this evidence is reused |
| Exact CI formatting selection | All 175 selected files PASS on `13b28a5`; subsequent source corrections also pass their formatting checks |

The earlier bounded G2 result is superseded by the complete typed surface proof. **Both final-source hosted complete Go-race runs finish with TestCore as the only named failure**: each has 2,125 top-level +5,179 subtest passes (7,304 per run), nine top-level skips, 81 passing packages, one failing architecture package and 20 no-test packages. Their TestCore outputs contain exactly the same 53 A-rule records; no F-2, build failure or data race remains. The earlier Prune assertion and local killed TestCore are preserved as historical failed executions.

**Final-source vulnerability policy gate PASS:** two complete hosted scans have checkout trees exactly equal to `8232099a25b91ea3c01095d78acfceb3dc77d272` (published `354fd52`, local `241c1f3`). Both execute govulncheck v1.10.0 / Go 1.26.11 in source/symbol mode against the official database, with 102 roots and 133 modules, and pass the unchanged six exact exception scopes expiring 2026-12-17 with no unlisted findings. Original artifact digests, full reports and exact policy re-evaluation are verified. The two local scanner SIGKILL executions remain separately recorded as incomplete; the hosted results supply the actual final-source verdict.

## Generated application and paired acceptance

The unchanged original generated scenario on local `13b28a5` passes bootstrap, key generation, migrations, npm installation, type generation and glyph generation. The frontend build then fails with **33 TypeScript diagnostics** from remaining checklist/guide/progress Help consumers, removed search summaries and a Status key type. Helper, HTTP and paired-provider stages do not run.

All nine inspected hosted CLI failures and ten hosted Linux-package failures reproduce the same 33 diagnostics. The [A4/B5 implementation handoff](https://github.com/gorazana/core/pull/54#issuecomment-7410224590) identifies the remaining changes. The Go content-only Help contract and current generator remain authoritative.

## Remaining decisions and release gates

Per the binding implementation-prompts common preamble, ambiguous architectural choices remain with D2. [Core #54 comment 7409487820](https://github.com/gorazana/core/pull/54#issuecomment-7409487820) records the complete **53-finding A-rule question**: manifest layering, retained security-port consumers, exact peer imports, the shared tooling/runtime catalogue boundary and test-inclusive directed cycles. The former R29 and R30 questions are resolved and implemented.

B5 owns remaining already-ruled R28 behavior and 29 historical P-3 package records. A4 owns the content-only Help client conversion and full application acceptance. Coordinated final pins and complete [Defender #2](https://github.com/gorazana/defender/pull/2), [Tenancy #2](https://github.com/gorazana/tenancy/pull/2), [Native #2](https://github.com/gorazana/native/pull/2) and [UI-react #3](https://github.com/gorazana/ui-react/pull/3), profile/PostgreSQL/npm/pnpm/Windows/Native acceptance remain required.

Release remains the already-authorized `ci.yml` workflow dispatch **on main** with `release_minor=true`, an actual `[release:next-minor]` marker and every required job passing, followed by fresh anonymous install/add-Defender/sign-in verification. Steps 9/11 remain ordered after step 5 and the required ports releases.
