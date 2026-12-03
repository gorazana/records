# A4 Step-5 initial integration diagnostics — 3 December 2026

**FAIL for the recorded integration runs.** The UI kit and renderer jobs pass at
both observed heads. UI Go installation and both application lanes fail before
server readiness. The Core copied-fixture concern has passing checks alongside
generated-host failures and explicit skips. This snapshot does not establish
Step-5 completion or authorize a release.

The three audits are independent final observations, captured between 11:25 and
11:37 UTC. Results from the initial UI head are not reused for its follow-up.
The earlier [Core v0.7.2 / UI v0.1.0 acceptance record](../../../ui-react/phase4/core-v0.7.2-2026-12-03/README.md)
remains a separate, completed release proof.

## Exact source and checkout scope

| Snapshot | Published source | Source tree | Audit |
| --- | --- | --- | --- |
| UI initial, PR [#3](https://github.com/gorazana/ui-react/pull/3) | [19ebe1e602eae7bd7668a6541a9989454bdd5bd0](https://github.com/gorazana/ui-react/tree/19ebe1e602eae7bd7668a6541a9989454bdd5bd0) | `f3d7b44c832f4dbd2faa24fabc7fa9949c0d2398` | [ui-initial.json](ui-initial.json) |
| UI follow-up, PR #3 | [e2122ccec4b2510a9660dc8097f05ba18ce1b2d3](https://github.com/gorazana/ui-react/tree/e2122ccec4b2510a9660dc8097f05ba18ce1b2d3) | `9ccc2ebe49fb5349ddbc47768b6922f7afd76049` | [ui-followup.json](ui-followup.json) |
| Core fixture, PR [#88](https://github.com/gorazana/core/pull/88) | [09a875d45593da6a8ce924ee69656057e11574ce](https://github.com/gorazana/core/tree/09a875d45593da6a8ce924ee69656057e11574ce) | `7e37dd9a0ae02a402ba419eb6d5820e5f039c026` | [core-fixture.json](core-fixture.json) |

All UI push jobs and each PR installation job check out their exact source.
The initial PR kit/renderer jobs use synthetic merge
`7f00ec0bed03dda8c6abc63bdfdafdfb411aa014`; the follow-up uses
`6856433b9a0d7517afb243a63c838a8137419ba9`. Each synthetic merge has exactly the
corresponding source tree. The follow-up source has the initial source as parent.

Core PR checks use synthetic merge `6c56e22072c75e6ef71136df6172ba799f84e5d2`,
whose parents are target base `734efc0ad702ec888ada9b145aad24c3017b4205` and the
fixture source. Its tree equals the source tree. The verified source tar archive
contains 1,892 files and 335 directory entries and reconstructs that Git tree.
Core CLI push checks use the exact source. These identities describe tested
checkouts; they do not claim that either concern was merged into its target.

## Final workflow outcomes

Every listed run is attempt 1 and completed with conclusion **failure**. Counts
refer to workflow jobs, including conditional skips, rather than test cases.

| Snapshot | Workflow / event | Run | PASS | FAIL | SKIP |
| --- | --- | --- | ---: | ---: | ---: |
| UI initial | Standard / push | [47094206258](https://github.com/gorazana/ui-react/actions/runs/47094206258) | 2 | 1 | 0 |
| UI initial | Standard / PR | [47094394033](https://github.com/gorazana/ui-react/actions/runs/47094394033) | 2 | 1 | 0 |
| UI initial | Application / push | [47094206465](https://github.com/gorazana/ui-react/actions/runs/47094206465) | 0 | 2 | 0 |
| UI follow-up | Standard / push | [47096401168](https://github.com/gorazana/ui-react/actions/runs/47096401168) | 2 | 1 | 0 |
| UI follow-up | Standard / PR | [47096410696](https://github.com/gorazana/ui-react/actions/runs/47096410696) | 2 | 1 | 0 |
| UI follow-up | Application / push | [47096401205](https://github.com/gorazana/ui-react/actions/runs/47096401205) | 0 | 2 | 0 |
| Core fixture | Core / PR | [47095683275](https://github.com/gorazana/core/actions/runs/47095683275) | 9 | 1 | 3 |
| Core fixture | CLI / PR | [47095683261](https://github.com/gorazana/core/actions/runs/47095683261) | 1 | 2 | 1 |
| Core fixture | CLI / push | [47095456808](https://github.com/gorazana/core/actions/runs/47095456808) | 1 | 2 | 1 |

The JSONs preserve individual job IDs, public links, checkout identities where
observed, and verification step conclusions. Each UI snapshot has **4 passing
and 4 failing jobs**. The Core snapshot has **11 passing, 5 failing and 5 skipped
jobs** across its three runs.

## UI: passing checks and the installation boundary

Each of the four kit jobs independently reports **883 unit tests in 109 files**,
**360 component browser cases**, and a passing isolated packed-package ES2020
consumer/SSR check. Each of the four renderer jobs independently reports **72
browser cases** and a successful initial-list JavaScript closure step. No earlier
numeric budget measurement is substituted for these runs.

All four standard installation jobs retain Core **v0.7.0**. They encounter missing
Goravel module sums and a missing
`github.com/gorazana/core/contracts/security` import at
`internal/rendererfixture/module.go:7`. The generator and renderer fixture packages
fail setup: **zero tests execute**, while three other packages report no test
files. Vet, generator drift checking, nested-fixture verification and public
Git/prepared-package installation are not reached. The latter two workflow steps
are explicitly skipped.

The application jobs use the changed harness with retained released dependencies:
Core/CLI **v0.7.2**, commit `c3fd50a3f501c1532a0b109e79135748fc35e06b`;
kit and installed fixture **b216d7202cede706406aff8d38e17519a9f546e6**, Go version
`v0.0.0-20261203085247-b216d7202ced`, build `0.2.0`; and Defender **v0.4.0**,
commit `ee7fd4801c8220f0bc3a3950e38c9cf1e29f0e8b`. They do not install a composed
Core v0.8 target or the new fixture source. The recorded toolchains are Go
**1.26.11**, Goravel **1.18.0**, Node **22.23.5**, npm **10.9.9**, pnpm **10.11.0**,
React **19.3.1** and Inertia **3.11.0**. All four lanes record zero module
replacements and equal embedded/installed client-manifest hashes.

| Per application lane, independently at each UI head | npm | pnpm |
| --- | ---: | ---: |
| Commands attempted / exit zero | 28 / 27 | 30 / 29 |
| Idempotency comparisons | 3 | 3 |
| Files compared, in order | 548 / 548 / 882 | 548 / 548 / 882 |
| Browser states / data queries / authorized API checks | 0 / 0 / 0 | 0 / 0 / 0 |

CLI installation, existing-app UI selection, new React-app creation, Defender and
fixture installation, identity checks and three idempotency comparisons complete.
pnpm also completes two resolution checks. Each `browser-installed` command exits
1 because `server_test.go:10` cannot resolve `core/contracts/security`, before HTTP
readiness. Sign-in, title/axe/CSP states, data/schema requests, authorized API
checks, removal, rebuild/restart and expected 404 assertions are **not reached**.
The follow-up's three `ModuleInstalled(app, ...)` calls are present in captured
server source, but compilation stops before they execute.

## Core fixture: full-suite failure and distinct skips

The Core Go job runs `go test -json -count=1 -race ./...` under **Go 1.26.11**.
Its 20,643 JSON events yield the following terminal counts, with no duplicate
terminal identities and an exact match to the workflow summary:

| Count scope | PASS | FAIL | SKIP |
| --- | ---: | ---: | ---: |
| Named tests and subtests | 4,883 | 4 | 8 |
| Top-level named tests | 1,659 | 2 | 8 |
| Named subtests | 3,224 | 2 | 0 |
| Packages | 74 | 1 | 30 |
| Named events within `internal/appui` | 101 | 4 | 0 |

The failed package is `internal/appui`. Three leaf paths fail:
`TestGeneratedHostRunsRealBootstrapWithoutStorage`,
`TestGeneratedHostContractsCompileAndDecodeRealApplication/current` and
`TestGeneratedHostContractsCompileAndDecodeRealApplication/v0.7.0`. The fourth
failure event is the parent of the two compile/decode subtests, not a fourth
independent leaf failure.

Bootstrap and current-host compilation encounter the pre-cohort base's old
`module.New` and `authz.RegisterPermissions` signatures plus missing `module.For`
and `uihttp.Of`. The hosted **v0.7.0 leg does run**, but fails package resolution:
Core `@latest` is found at v0.7.2 without `contracts/security`. It never reaches the
exact selected-release identity assertion. Complete-suite vet is skipped after
the test failure.

All four npm/pnpm CLI jobs expose seven passing packages, one failing package
(`internal/appui`), one package without tests, and the same four named failure
events. Their non-verbose logs do not expose named pass/skip totals, so none are
inferred. Generated-app build, React installation, dependency reuse and help
transcript steps are skipped after that failure.

The eight named Go skips comprise four tests requiring pinned Wails v3.0.0 and
four tests requiring the scaffold app, PostgreSQL admin, end-to-end root or
PostgreSQL DSN environment prerequisites. Their exact test names and reasons are
preserved in the audit. The **30 package skips mean no test files**. The **five
workflow job skips** instead reflect manual/tag eligibility and the opt-in release
helper. The two passing native jobs do not change the separate Go suite's named
prerequisite skips.

## Artifact integrity and publication limits

The following downloaded ZIP byte lengths and SHA-256 values match API metadata.
Every application ZIP member passed CRC verification. The Core ZIP's two members
were independently hashed; their hashes and source-tree reconstruction are in
the Core audit. UI JSONs also retain hashes of the lifecycle summary, browser
summary and server log without publishing those raw files.

| Snapshot / artifact | Artifact ID | ZIP bytes | ZIP SHA-256 |
| --- | ---: | ---: | --- |
| Initial UI / npm | 15711374974 | 109,895 | `1077eef93e91f70ea453c10a0ccd14b33320cdd20342fa62ee15f815fa68ca93` |
| Initial UI / pnpm | 15712458246 | 110,870 | `569ac0473d35ee550f1927da726b4a5bf451530417117f1c39cef409e2b52465` |
| Follow-up UI / npm | 15713478368 | 109,900 | `a6ffa69aca98b636bc88738402069b0e81751f9399fc7e568df8274e9b8a3b81` |
| Follow-up UI / pnpm | 15714032072 | 110,866 | `7e53986ca15ac67debbb7fcef11bbaa1bed80b1c52d6007a7e47e7828fa86681` |
| Core / source and Go results | 15714030892 | 3,431,322 | `e88de0576f20123e7b491ef57b85234da41a9c1d7f62df6fe75e9581bb8896e0` |

Other UI standard artifacts and the Core native artifacts retain **API-reported
metadata only**; their ZIP bytes were not independently checked. Input-audit and
job-log hashes identify original bytes, while the published JSONs are compact
extractions. No binary archives, complete logs, signed download URLs or transient
runtime locators are included.

The [Core cohort tracking PR](https://github.com/gorazana/core/pull/54)
remains the coordination point for a coherent published target. Dependency
composition, module sums, generated-host/bootstrap integration and coordinated
acceptance pins must be verified on their own final source. These diagnostic
failures and partial passes cannot supply that later evidence.
