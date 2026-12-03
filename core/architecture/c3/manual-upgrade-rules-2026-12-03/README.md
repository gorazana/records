# C3 manual upgrade rules verification — 3 December 2026

**Outcome:** [Core PR #71](https://github.com/gorazana/core/pull/71) merged normally into `release/v0.8` after all **13 applicable hosted jobs passed**. Four conditional hosted jobs skipped. This receipt records one completed tooling concern; it makes no release, tag, Windows, or strict manual release-acceptance claim.

## Source and scope

| Identity | Value |
| --- | --- |
| Tested source | [`892939bbd3649be6aeb1dfc85642bd553a94a293`](https://github.com/gorazana/core/commit/892939bbd3649be6aeb1dfc85642bd553a94a293) |
| Source tree | `56f7efc2a221a68817af9a1f558d57435e4b1955` |
| Original parent | `e96d9f00884d497404d49c128d42599d728b76bd` |
| Normal merge | [`a6db537135bade8058d9b357693b60d45e4f5c65`](https://github.com/gorazana/core/commit/a6db537135bade8058d9b357693b60d45e4f5c65), 3 December 2026 at 09:50:30 UTC |
| Merge tree | `712d6f71ba70d207dc50accdb2cbf1bfebf79cd9` |

The merge's first parent is `5ef504807fa94ab1b4c4bd72d88ea5fdffe0d34a`; its second parent is the tested source. The release branch had advanced with other accepted work, so its merge tree differs from this source tree. The results below belong to the source; they are not presented as a rerun on the combined merge tree. [receipt.json](receipt.json) retains the identities, eight changed-file hashes, protected-path check, and historical rule hashes.

This concern implements executable nonremoval `manual` rules and the exact v0.8 change:

```text
./module/manifest.Capability.Version: changed from string to APIVersion
```

The [release rule](https://github.com/gorazana/core/blob/892939bbd3649be6aeb1dfc85642bd553a94a293/internal/upgradepkg/rules/v0.8.0.json), [Breaking entry](https://github.com/gorazana/core/blob/892939bbd3649be6aeb1dfc85642bd553a94a293/CHANGELOG.md), and [migration guide](https://github.com/gorazana/core/blob/892939bbd3649be6aeb1dfc85642bd553a94a293/docs/guide/upgrade-v0.8.0.md#capability-api-version) identify the field and supported replacement. Go callers preserve their existing major and minor values in `manifest.APIVersion`; JSON retains its `major.minor` string representation. The guide uses JSON decoding for input and does not invent a public parsing helper.

## Advisory and blocking behavior

An exact AST import of the named package produces located advisory guidance, including renamed, blank, dot, unused, raw-string, and escaped imports. Lookalike paths, comments, and string contents do not match. `Diagnostic.Advisory` carries the distinction structurally. The rule leaves caller source unchanged, preserves every record for a shared symbol, sorts diagnostics deterministically, and reports locations after any automatic rewrite. Equivalent automatic call edits are not duplicated.

The CLI prints the advisory and runs the actual build, vet, and test gates. All must pass before completion is reported. A corrected caller can finish while retaining its import. Removed-symbol diagnostics still block completion; an advisory `manual` rule cannot describe a removal or use a wildcard, invalid import, or invalid symbol. Unknown rule kinds remain rejected. Historical manifest conversion is recorded separately and is not claimed by this receipt.

## Local verification

The producer used **Go 1.26.11** and **Staticcheck 2026.2.2 (0.8.2)** with `GOTOOLCHAIN=local`, `GOWORK=off`, `GOMAXPROCS=2`, and `GOFLAGS=-p=2`.

| Check | Observed result |
| --- | --- |
| New tests against the pre-implementation behavior | Expected RED: unsupported `manual` rules, absent located guidance, lost same-symbol records, and absent exact release evidence |
| Normal tests, `./internal/upgradepkg ./cmd/gorazana` | PASS: **608 passing test/subtest events, zero failures, four existing Native prerequisite skips** |
| Race tests, the same two packages | PASS: **608 passing test/subtest events, zero failures, the same four skips** |
| Focused vet and Staticcheck | PASS; both freshly rechecked against the unchanged committed source |
| Normal architecture suite | PASS: **2,371 findings / 3,124 unchanged baseline records / zero new records**, including advisory |
| Independent source review and focused tests | PASS; no actionable finding across the eight-file diff |

The four local skips are `TestNativeManagerRealBuild`, `TestNativeManagerRealBuildFailureCleansAdapter`, `TestNativeManagerRealDevCleansAdapterOnCancel`, and `TestNativePackagingRealTaskCancellation`. Their observed prerequisite was the unavailable pinned Wails v3.0.0 CLI. They are not counted as local passes.

[local-verification.json](local-verification.json) records commands, environment, exact skip messages, real-Go case assertions, and the independent review's scope. [Normal result events](local-normal.results.jsonl) and [race result events](local-race.results.jsonl) retain every original pass/fail/skip event, including package results. Full producer JSONL hashes remain recorded; repetitive run/output events are omitted. The [RED output](manual-rule-red.log) is copied byte for byte. The [architecture audit](architecture-audit.txt) preserves the exact Core audit and final suite result.

The independent reviewer separately ran the manual-rule regression selectors and the real-Go CLI test, reviewed the diff, and checked that architecture files and the published v0.7 table were untouched. Those results came from the reviewer's tool transcript, not a formal GitHub approval. No independent full-race or architecture rerun is attributed to that review.

### Real-Go completion controls

[TestUpgradePackageAdvisoryRunsRealVerification](https://github.com/gorazana/core/blob/892939bbd3649be6aeb1dfc85642bd553a94a293/cmd/gorazana/upgradepackage_manual_test.go) uses the actual Go 1.26.11 executable, an isolated module cache, and a temporary file-based `GOPROXY`. Its minimal target API module is a synthetic fixture, not a published Core v0.8.0 artifact. No network is needed for these cases.

| Case | Verified behavior |
| --- | --- |
| Adapted caller | Located guidance prints; real build, vet, and tests pass; a test-created marker proves execution; completion prints |
| Old string field | Real build fails; later verification and completion stop; replacing the string with a typed version allows the same attempted target pin to complete on retry |
| Invalid format argument | Real vet fails; tests do not run and completion does not print |
| Failing application invariant | The real test executes and fails; completion does not print |

All four cases pass in both archived normal and race runs. They also assert that advisory processing preserves caller source bytes and includes the exact field change, replacement, rule ID, source location, and guide.

## Hosted verification

The PR and completed run/job metadata were independently retrieved from GitHub. [hosted.json](hosted.json) retains the source SHA, run events, job IDs and URLs, all job conclusions, and step summaries including skipped steps inside successful jobs.

| Run | Event | Successful jobs | Conditional job skips | Result |
| --- | --- | ---: | ---: | --- |
| [Core 47076978984](https://github.com/gorazana/core/actions/runs/47076978984) | `pull_request` | 10 | 3 | Completed / success |
| [CLI 47076978739](https://github.com/gorazana/core/actions/runs/47076978739) | `pull_request` | 3 | 1 | Completed / success |

The successful jobs are `go`, `architecture`, `staticcheck`, `govulncheck`, `ui_contract`, five Linux package jobs (`lifecycle`, `generated`, `defender-signin`, `profiles`, `fakeauth-tenancy`), `native`, and the Ubuntu `npm` and `pnpm` CLI jobs. There are no failed or unfinished jobs.

Core skipped `windows`, `cli_acceptance`, and `tag_minor_release`; CLI skipped `Windows Native task cancellation`. The exact source's [Core workflow](https://github.com/gorazana/core/blob/892939bbd3649be6aeb1dfc85642bd553a94a293/.github/workflows/ci.yml) and [CLI workflow](https://github.com/gorazana/core/blob/892939bbd3649be6aeb1dfc85642bd553a94a293/.github/workflows/cli.yml) limit those jobs to manual, tag, or release conditions. Their skipped state establishes no acceptance for those paths.

## Published history and archive integrity

The published `internal/upgradepkg/rules/v0.7.0.json` has the same SHA-256 at tag `v0.7.0`, the original parent, the tested source, and the eventual merge:

```text
93360f208e5c6a20ba2f15183bdf0686e9ba1054a8a20095342b3c1ed1fa9b80
```

The source changes no architecture baseline, allow-list, policy, API snapshot, dependency pin, or workflow. This records PR adds only this dated evidence directory and its index link; previous evidence directories remain untouched.

From this directory, verify the archived files with:

```sh
sha256sum -c checksums.sha256
```

To reproduce the local checks, use the immutable source in a separate checkout and the pinned tools, then run the commands in `local-verification.json`. Reproduction produces new evidence; it does not replace the archived observations.
