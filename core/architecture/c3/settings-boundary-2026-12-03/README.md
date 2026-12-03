# C3 settings payload boundary verification — 3 December 2026

**Outcome:** Core PR #59 merged after all 13 applicable hosted jobs passed. Four conditional job skips remain explicitly recorded; this record provides no Windows, strict manual acceptance, or release proof.

## Source and decision

[Core PR #59](https://github.com/gorazana/core/pull/59) resolves the checker rejection reported in [B4's step-5 receipt](https://github.com/gorazana/core/pull/54#issuecomment-7372087654).

- Published source: [`87321ca28ed75fcad29c750638998b6230afe975`](https://github.com/gorazana/core/commit/87321ca28ed75fcad29c750638998b6230afe975).
- Tested local producer: `d1c01119e23e0affccc7b1473ca78a0f3b0599df`.
- Merged into `main`: [`95cfdb0b75dc573767cb1bf526f7802a18cc4cb4`](https://github.com/gorazana/core/commit/95cfdb0b75dc573767cb1bf526f7802a18cc4cb4), 3 December 2026 at 08:59:19 UTC.
- Producer, published source and merged main all have tree `aefd23fe10c2dd9885331ab7cef3ed698dd0411a`. [PR metadata and tree identity proof](core-pr.json).
- Accepted parent: `f16207350342420eb46e08629abc1b6acb7f0af7` (merged ADR-20 R9 checker).
- Tool environment: Go **1.26.11**, Staticcheck **v0.8.2**, `GOTOOLCHAIN=local`, `GOWORK=off`, `GOMAXPROCS=2`, `GOFLAGS=-p=2`.

The checker permits the exact `contracts/settings.Definition.Validate func(any) error` field required by [target section 4.3](https://github.com/gorazana/core/blob/87321ca28ed75fcad29c750638998b6230afe975/docs/architecture/target-architecture.md#43-small-cross-cutting-ports) and the nongeneric value-receiver `(settings.Value).Decode(any) error` method required by [ADR-20 R8](https://github.com/gorazana/core/blob/87321ca28ed75fcad29c750638998b6230afe975/docs/architecture/adr/20-step5-and-ports-rulings.md#r8--settings-types-helpers-and-value).

The exemptions require the canonical package, local type, member and resolved signature. Named callback types, wrong payload/results, pointer or generic receivers, grouped fields and lookalike packages retain C-3 findings. Recursive payload detection, port-interface checks, and the existing `Definition.Default` exception remain unchanged. No baseline, allow-list, policy, API/protocol snapshot or public API changed.

## Local verification

| Check | Observed result |
| --- | --- |
| New regressions against the previous checker | Expected RED, exit 1; approved settings members still received C-3 findings |
| Focused settings, port and extension boundary tests | PASS: 120 test/subtest events, zero failures or skips |
| Complete architecture checker suite | PASS: 575 test/subtest events, zero failures or skips |
| Core architecture audit | 2,830 findings / 3,124 unchanged baseline records / zero new records, including advisory |
| Focused race suite | PASS, exit 0, for settings, port and extension boundary tests |
| Checker package vet and Staticcheck | Both PASS, exit 0, scoped to `./testing/archtest/...` |
| Independent source review and boundary tests | PASS, no actionable findings |

The change contributes **40 new test/subtest events**. [verification.json](verification.json) retains the exact producer commands, exit codes, environment and source identities. The [expected RED log](checker-settings-red.log), [focused result events](checker-settings-green.results.jsonl), [full checker result events](checker-settings-all.results.jsonl), [focused race log](checker-settings-race.log), and [architecture audit](architecture-audit.txt) preserve their observed results.

This follow-up did not rerun the whole repository's race, vet or Staticcheck suites locally. Those broader local results belong to the earlier ADR-20 R9 source; they are not attributed to this follow-up. Full local JSONL hashes are retained, while this compact record includes pass/fail/skip result events and the architecture output.

## Hosted verification

The exact source's completed runs were independently read on 3 December 2026 at 09:03:39 UTC:

| Run | Event | Successful jobs | Conditional job skips | Result |
| --- | --- | --- | --- | --- |
| [Core 47067222559](https://github.com/gorazana/core/actions/runs/47067222559) | `pull_request` | 10 | 3 | Completed / success |
| [CLI 47067175789](https://github.com/gorazana/core/actions/runs/47067175789) | `push` | 3 | 1 | Completed / success |

**All 13 applicable jobs passed, with zero failed or unfinished jobs.** Core's successful jobs are `go`, `architecture`, `staticcheck`, `govulncheck`, `ui_contract`, and five Linux package jobs (`defender-signin`, `fakeauth-tenancy`, `generated`, `profiles`, `lifecycle`). CLI's successful jobs are the Ubuntu `npm` and `pnpm` jobs and `native`.

Core skipped `cli_acceptance`, `windows`, and `tag_minor_release`; CLI skipped `Windows Native task cancellation`. The [Core job snapshot](hosted-core-jobs.json) and [CLI job snapshot](hosted-cli-jobs.json) retain exact job IDs, conclusions, and all returned step summaries, including skipped steps inside successful jobs.

These are the tested source's completed PR/push checks. The conditional skips establish no Windows, strict manual acceptance or release proof, and this record makes no release claim. See the exact source's [Core workflow](https://github.com/gorazana/core/blob/87321ca28ed75fcad29c750638998b6230afe975/.github/workflows/ci.yml) and [CLI workflow](https://github.com/gorazana/core/blob/87321ca28ed75fcad29c750638998b6230afe975/.github/workflows/cli.yml) for their event conditions.

## Archive integrity

[manifest.json](manifest.json) inventories the archived evidence files. [checksums.sha256](checksums.sha256) covers those files and the manifest. From this directory, `sha256sum -c checksums.sha256` verifies the recorded bytes.
