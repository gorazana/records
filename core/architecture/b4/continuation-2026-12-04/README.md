# B4 continuation — 4 December 2026

## Outcome

Recovered B4's final settings-declaration checkpoint, verified it against C3's latest composed Core, and published three narrowly scoped corrections on the existing companion branches. **Step 5 / Core v0.8.0 remains unreleased and its full acceptance gate remains blocked.**

All Go verification used Go **1.26.11**, Goravel **v1.18.0**, `GOTOOLCHAIN=local`, `GOMAXPROCS=2`, and `-p=2`. Commands that require Node used **22.23.5**. Native's Wails provenance remains **v3.0.0**. The official Go archive SHA-256 was verified before extraction.

## Exact sources

| Repository | Published commit | Tested tree | Pull request |
| --- | --- | --- | --- |
| Core | `3524162e6c6adf5ef3a30018fdee8643481cfe3b` | `2ca04be16cd0c45297e8c51b572563eebef107d0` | [#124](https://github.com/gorazana/core/pull/124) |
| Defender, avatar correction | `7b89c3bda4073c9342d0c43be1813b286f359e1b` | `0e32b9cb626a20d64dffbe192c8d5675f362b867` | [#2](https://github.com/gorazana/defender/pull/2) |
| Defender, completed fixture corrections | `5dec932780757b9b69afd22cd7c174d7c42bfc00` | `601e3c0ca15a9b94514908235a98f1fff47ea7c1` | [#2](https://github.com/gorazana/defender/pull/2) |
| Tenancy | `f426c4020b4da6018c652bb83f07005a773cf187` | `5851302fe00a790b6fcdf21bd8d70678dd68a25f` | [#2](https://github.com/gorazana/tenancy/pull/2) |
| Native, unchanged | `5277c34dc14454d932bd14ea229ec07d829bf0f3` | `0b1a77f8080048bd96fac02b7abc2d4e7b57308d` | [#2](https://github.com/gorazana/native/pull/2) |

Core #124 already contains C3 #109 at `7f4657b2502af2738e9d89d6eb8cc1d97db68c37`. Core source was not modified during these checks. All companions used that same Core source through external temporary modfiles. Their published `go.mod` and `go.sum` were not changed; C3 still owns coordinated candidate pins.

The connector published source-equivalent commits because the local Git CLI had no write authentication. Each server tree was checked against the tested local tree before a normal, `force=false` ref update with an expected-parent check. Local authored commits `892105ed054ec03685650c39d1374bf1bdce040f`, `99ccce0d9d9c3669d91c22a025961b4f1a93ebea`, and `ec4a26ebdfe323c3259dd30f16370dd01d1808a3` correspond to the two Defender rows and the Tenancy row respectively. No source delta followed testing or independent source review.

## Corrections

### Tenancy: keep a failed opened store incomplete

`Purges.otherStores` previously discarded an error from the initial table read of a configured store that had opened successfully. A later read could succeed, erase the failure, permit cleanup, and report `Complete: true`.

The new regression first failed in all four combinations of inspection/applying purge and ordinary/classified error: **one top-level test and four subtests failed**. The fix retains the discovery failure in the report, excludes that store from destructive cleanup for the attempt, preserves the error cause, permits other stores to continue, and permits a later successful retry. `AcceptUninspected` cannot acknowledge away this failure. This implements the already-approved ADR-22 R27.3; no new purge or adoption policy was introduced.

Changed only `usecases/purge.go` and the new `usecases/purge_discovery_test.go`. No public API or upgrade rule changed.

### Defender: application-bound avatar fixture

The strict application mock failed on the new translation reader's `Make("core.modules")` call. Its replacement is `fakes.App(t)`, with a real container and bound/finalized registry. The test identity is explicitly installed in that application. Existing authorization, ownership, response, image-validation and removal assertions remain unchanged.

### Defender: real session-pruning migration fixture

The success fixture panicked in GORM `AutoMigrate`, which the pinned Goravel SQLite dialector does not support. It now creates the real `CreateAccountSessions` migration through Goravel's schema facility, initializes the pinned SQLite provider and JSON service, and supplies the table's required seed columns. The fixture's ORM transaction runs the real query transaction. Both application globals are restored on cleanup. Existing row outcomes, two successful handler runs, and tenant-enumeration assertions remain unchanged.

## Executed verification

Counts distinguish top-level tests and subtests. A Go package with no test files is not a skipped test. [test-results.json](test-results.json) records each run, package totals, failures, skipped tests and hashes of the original logs. [terminal-events.jsonl.gz](terminal-events.jsonl.gz) preserves every terminal test/package event. [failing-controls.jsonl](failing-controls.jsonl) preserves the reproduced failures.

| Scope | Result |
| --- | --- |
| Defender complete ordinary suite | **247 top-level + 294 subtests = 541 PASS**, 19 packages pass, zero failed/skipped tests; full vet PASS |
| Defender complete controller package | **8 top-level + 14 subtests PASS**; vet PASS |
| Defender focused pruning group | **6 top-level + 10 subtests PASS**; provider vet PASS |
| Tenancy complete usecases, ordinary and race | **69 top-level + 78 subtests = 147 PASS** in each run, zero failures/skips |
| Tenancy complete storage package, race | **109 top-level + 29 subtests = 138 PASS**, 15 PostgreSQL-only tests skipped |
| Tenancy combined usecases/storage race | **285 PASS, 0 FAIL, 15 SKIP**; both packages' vet PASS |
| Native complete ordinary suite | **68 top-level + 55 subtests = 123 PASS**, zero failed/skipped tests; full vet PASS |
| Native runtime provenance | Wails runtime and MIT license hashes PASS using Node 22.23.5; ordinary descriptor has no Wails dependency |
| Changed source | Exact Go formatting and whitespace checks PASS; independent source review PASS |

### Core: visible failure, corrected environment receipts

The initial complete `go test -json -p=2 -count=1 ./...` exited 1. Its PATH accidentally omitted Node, causing three top-level tests plus two subtests in two tooling packages to fail and several UI checks to skip. After adding exact Node 22.23.5, the **complete** `internal/apppackages`, `internal/corepublication`, and `internal/appui` packages passed: **435 passing test/subtest events, no failures or skips**. Core source was unchanged.

Taking the latest complete result for each package across those runs gives **1,877 top-level + 4,467 subtest passes (6,344)**, one failing `TestCore`, six remaining conditional skips, 79 passing packages, three failed packages and 20 packages without tests. This is a composition of package receipts, **not a claim that a single full release run passed**.

The unresolved failure is the existing schema-1 stand-in reader in `testbench/fixtures.go`: removed `Provides.Bindings`, `Permissions`, `RuntimeRequires`, `Routes`, `LegacyNames`, `module.ValidateOwnedRoutePath`, and `catalogue.Provides` prevent testbench and the CLI from compiling and prevent the architecture package from loading the whole repository. This remains C3's recorded design boundary. No checker, assertion, baseline or allow-list was weakened.

### Tenancy: visible whole-repository compiler boundary

The untouched original Tenancy source produced **502 passing events, 15 PostgreSQL skips, and no executed test failure**, but exited 1 because its provider still calls the removed `module.Current` five times. Root, facades, providers and routes therefore fail compilation. The held manager/adoption conversion, passive diagnostic configuration and trusted-job identity were not changed to manufacture a successful whole-repository result.

### Actual PostgreSQL attempt

An official Debian PostgreSQL **17.12** runtime was downloaded, its package SHA-256 values verified, and a new disposable cluster initialized without changing system packages. Startup, configured with no TCP listener and a private Unix socket, failed with **`Operation not permitted`** while creating the socket. No engine tests ran. The server log confirmed shutdown, there was no PID file, and the newly created data/socket directories were removed. No external or user database was used.

The exact attempt and cleanup are in [postgres-summary.json](postgres-summary.json). The 15 PostgreSQL acceptance checks remain pending; the pinned-grammar and ordinary storage tests are not a substitute for them.

## Remaining owner decisions and integration

B4's common preamble explicitly forbids inventing security or data semantics. The four existing questions remain open:

1. [Adoption migration replay](https://github.com/gorazana/core/pull/54#issuecomment-7388010476): identify the recorded migration(s) to replay after the final scoped migration shape removes per-table membership.
2. [Trusted restored-job identity](https://github.com/gorazana/core/pull/54#issuecomment-7390939424): reauthorize the restored operator through the real application Gate without treating arbitrary actor scope as authentication.
3. [Passive Tenancy diagnostic configuration](https://github.com/gorazana/core/pull/54#issuecomment-7392109815): supply placement configuration before module boot without the removed configuration facade or an unauthorized initialization path.
4. [Defender authentication defaults/providers](https://github.com/gorazana/core/pull/54#issuecomment-7392109815): supply application-owned auth configuration while retaining R19's ownership guard.

C3 also retains the [automatic stand-in authority](https://github.com/gorazana/core/pull/85#issuecomment-7387901696) and [historical physical-table names](https://github.com/gorazana/core/pull/54#issuecomment-7388359090) questions. A4 owns the remaining copied Help consumers and UI integration.

After those rulings: complete the held conversions, delete the remaining replaced declarations, coordinate candidate pins, run the complete Core/companion/application/architecture gates, then C3's strict manual release including Windows. Package-level passes here do not prove guarded Defender boot, generated application sign-in, native platform packaging, hosted CI or release acceptance. No merge to main, tag, or release was performed.
