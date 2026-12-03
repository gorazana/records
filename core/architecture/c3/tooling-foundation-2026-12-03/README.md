# C3 tooling foundation verification — 3 December 2026

**Outcome:** [Core PR #76](https://github.com/gorazana/core/pull/76) merged normally into `release/v0.8`. Its exact source has **13 successful hosted jobs, four conditional skips, and no failed or unfinished jobs**. This receipt covers tooling layout and package provenance; it makes no release or tag claim.

## Source and ancestry

| Identity | Value |
| --- | --- |
| Published source | [`2708b14ba555f6189824d0aca3b98f1c19bb74d3`](https://github.com/gorazana/core/commit/2708b14ba555f6189824d0aca3b98f1c19bb74d3) |
| Source tree | `39baecc06b49e0c43dc52b404b45746dc96ec4ca` |
| Original parent | `7774026798562ac020ecbbd69929feced01dd441` |
| Normal merge | [`a8d2c95af8b54c4a21b18d0ab3affe6dbedbd411`](https://github.com/gorazana/core/commit/a8d2c95af8b54c4a21b18d0ab3affe6dbedbd411), 3 December 2026 at 10:09:34 UTC |
| Merge tree | `b9a2ee238940d2613af4d21ba95a1f56a4f90d95` |

The merge's first parent is `a6db537135bade8058d9b357693b60d45e4f5c65`; its second parent is the published source. These are different source and combined merge trees. Hosted source checks are not presented as a rerun on the combined merge. [receipt.json](receipt.json) preserves the ancestry, hashes for all 27 changed source files, scope, and limitations.

## What this concern establishes

[internal/modulelayout](https://github.com/gorazana/core/tree/2708b14ba555f6189824d0aca3b98f1c19bb74d3/internal/modulelayout) owns tooling naming, grouped/flat discovery, duplicate rejection, linked package-leaf handling, and target destination/overlap validation. It preserves the existing role-specific reserved-name behavior and supplies no deprecated `ReservedNames` export.

[internal/packageownership](https://github.com/gorazana/core/tree/2708b14ba555f6189824d0aca3b98f1c19bb74d3/internal/packageownership) owns installer `State` and `Record`. All seven record fields remain: `modulePath`, `version`, `name`, `group`, `files`, `sourceFiles`, and optional `targetFiles`. Source and published SHA-256 baselines, module identity, `group != key`, target ownership, and optional target-file representations remain checked. The reader rejects duplicate and escaped duplicate keys, wrong-case or unknown fields, trailing JSON/data, linked root/metadata paths, and nonregular metadata. Reads are anchored through `os.Root` and opened identities are verified.

Installer and testbench callers use these internal packages directly. The private generator lives under [cmd/internal/exportmodulenames](https://github.com/gorazana/core/tree/2708b14ba555f6189824d0aca3b98f1c19bb74d3/cmd/internal/exportmodulenames). The public `module` helper deletion belongs to B4's coordinated registry cut; this change supplies tooling consumers without a public forwarding API. Runtime catalogue routing, full schema-2 consumer conversion, and the held D2 questions remain separate concerns.

## Local verification and phase distinction

Tools were **Go 1.26.11**, **Node 22.23.5**, and **Staticcheck 2026.2.2 (0.8.2)**, with `GOTOOLCHAIN=local`, `GOWORK=off`, `GOMAXPROCS=2`, and `GOFLAGS=-p=2`.

| Check | Observed result and scope |
| --- | --- |
| Strict-reader regression tests before implementation | Expected RED: 29 failing test/subtest events and 73 passing controls |
| Broad installer/testbench/CLI/new-package integration run | **845 passing events, zero failures, four existing Native prerequisite skips**; before final generator relocation |
| Later final-package rerun | **219 passing events, zero failures/skips** for the new packages; the final generator command builds and has no test files |
| Focused race | PASS for `internal/modulelayout`, `internal/packageownership`, and the final private generator; no broad integration race claim |
| Focused vet and Staticcheck | PASS, freshly rechecked on the unchanged published source |
| Node discovery | **74/74 PASS**, zero failures or skips |
| Normal architecture suite | **583 passing events**; **2,370 findings / 3,124 unchanged baseline records / zero new records**, including advisory |

**The 845-pass log is not an exact final-tree local rerun.** It still names `internal/modulelayout/internal/exportnames`; the subsequent 219-pass log names final `cmd/internal/exportmodulenames`. All 219 package/test identities are also present in the 845 total, so these counts must not be added together. No later broad local run on the final source was available. Exact-source hosted runs provide the final-tree hosted evidence.

The four local test skips are `TestNativeManagerRealBuild`, `TestNativeManagerRealBuildFailureCleansAdapter`, `TestNativeManagerRealDevCleansAdapterOnCancel`, and `TestNativePackagingRealTaskCancellation`. Each requires the unavailable pinned Wails v3.0.0 CLI. Separate package-level “no test files” events are retained without counting them as skipped tests or passes.

[local-verification.json](local-verification.json) records these phases, tool versions, commands or capture limitations, raw-log hashes, and reproduction commands. The [integration results](local-integration.results.jsonl) and [final-package results](local-final-packages.results.jsonl) retain every pass/fail/skip result event. [RED excerpts](ownership-reader-red.txt), [focused race output](focused-race.log), [Node TAP outcomes](node-discovery.tap), and the [architecture audit](architecture-audit.txt) omit unrelated progress and warnings while preserving the relevant observations. Full source-log hashes and the extraction rules remain in the machine record.

The PR reports an independent root review of ownership readers, extraction, and caller changes. This is recorded as local review, without inventing a formal GitHub approval or a separate review log.

## Naming-byte preservation

The final private generator was independently rerun to a scratch output, leaving the Core worktree unchanged. Its bytes match `stubs/scripts/module-names.json` at the original parent, published source, and eventual merge:

```text
ce280217f7405c649434c82b5eebbb74b24b4bab3f653d7bdc676eefb922a7ec
```

The source's `go:generate` directive points to that same private command. This additional verification ran the generator with a scratch destination; it is not reported as a new `go generate` execution inside the source tree.

## Hosted verification

The completed PR, run, and job metadata were independently fetched from GitHub. The source PR description still says hosted checks were pending; the later retrieved run records establish their completed status.

| Run | Event | Successful jobs | Conditional skips | Result |
| --- | --- | ---: | ---: | --- |
| [Core 47080901102](https://github.com/gorazana/core/actions/runs/47080901102) | `pull_request` | 10 | 3 | Completed / success |
| [CLI 47080901129](https://github.com/gorazana/core/actions/runs/47080901129) | `pull_request` | 3 | 1 | Completed / success |

[hosted.json](hosted.json) indexes all job IDs, conclusions, and URLs. [Raw Core jobs](hosted-core-jobs.json) and [raw CLI jobs](hosted-cli-jobs.json) preserve the complete returned JSON, including step-level skips within successful jobs; they contain no workflow log or environment dump.

Successful jobs are `go`, `architecture`, `staticcheck`, `govulncheck`, `ui_contract`, five Linux package jobs, `native`, and the Ubuntu `npm` and `pnpm` CLI jobs. Core skipped `windows`, `cli_acceptance`, and `tag_minor_release`; CLI skipped `Windows Native task cancellation`. The exact source's [Core workflow](https://github.com/gorazana/core/blob/2708b14ba555f6189824d0aca3b98f1c19bb74d3/.github/workflows/ci.yml) and [CLI workflow](https://github.com/gorazana/core/blob/2708b14ba555f6189824d0aca3b98f1c19bb74d3/.github/workflows/cli.yml) define those conditions. These skips establish no Windows, strict manual release acceptance, or release proof.

## Archive integrity

The source does not change architecture baseline/allow/layer/API files, public `module`, runtime `console`/`http`, dependency pins, or workflows. This records change adds this dated directory and one index link; previous evidence remains unchanged.

From this directory, verify every archived file with:

```sh
sha256sum -c checksums.sha256
```

Reproduce commands from `local-verification.json` in a separate checkout of the immutable source. Any rerun is new evidence and must not replace these archived observations.
