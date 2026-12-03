# C3 ADR-20 R9 checker verification — 3 December 2026

## Source and scope

Repository: [gorazana/core](https://github.com/gorazana/core). Concern: [PR #55](https://github.com/gorazana/core/pull/55), implementing the owner's C3 task 1 and [ADR-20 R9](https://github.com/gorazana/core/blob/6b4ad3bece28e33fd450d421e1f89931ee112b30/docs/architecture/adr/20-step5-and-ports-rulings.md#r9--h-5-secret-shaped-fields-and-the-other-open-checker-items).

- Tested source commit: [`b4e0f9184d61c16f4230e10aceffd40baeadd4eb`](https://github.com/gorazana/core/commit/b4e0f9184d61c16f4230e10aceffd40baeadd4eb).
- Merged into `main`: [`f16207350342420eb46e08629abc1b6acb7f0af7`](https://github.com/gorazana/core/commit/f16207350342420eb46e08629abc1b6acb7f0af7), 3 December 2026 at 08:24:15 UTC.
- Tested and merged tree: `e0fe03e5dceb1a21faeb1c97f4c9bf9abeb2d168`; the two commit trees are identical. [PR metadata and identity proof](core-pr.json).
- Accepted base: `6b4ad3bece28e33fd450d421e1f89931ee112b30` (ADR-20 prerequisite #53).
- Tools: Go **1.26.11**, Node **22.23.5**, Staticcheck **v0.8.2**.

H-5 now tests credential names/suffixes and resolved Go value types together. Identifier keys and boolean flags pass; the six required credential negative controls fail. The proof also covers named strings, aliases, grouped/embedded fields, and the exported production L1 boundary. B-3 accepts the reserved units owner. F-1 allows core.go/doc.go and F-5 keeps the root documentation requirement. D-9 retains the package-function caller scope with explicit method controls.

The old root embed.go was split into core.go/doc.go with unchanged public declarations and assets. No baseline, allow-list, policy, API/protocol snapshot, dependency or workflow changed. No tag or release was created.

## Local results

| Check | Result |
| --- | --- |
| Previous checker against new regressions | Expected RED for missing suffix/type behavior, units prefix and doc.go allowance |
| Normal architecture suite | PASS: 535 tests/subtests, zero failures or skips |
| Normal Core architecture audit | 2,830 findings, 3,124 unchanged baseline records, zero new findings; F-1 and G-1 through G-5 zero |
| Full race suite | PASS: 3,865 tests/subtests, zero failures, eight existing prerequisite skips; 71 tested packages |
| Full go vet | PASS, exit 0 |
| Full Staticcheck v0.8.2 | PASS, exit 0 |
| Independent source review and focused tests | PASS, no actionable findings |
| Root embedded files and API comparison | Exact equality |

[verification.json](verification.json) records the commands, counts, skipped test names and raw log hashes. [Normal result events](checker-all.results.jsonl) and [race result events](checker-race.results.jsonl) retain every pass/fail/skip event; verbose successful test output is omitted. The eight skips cover optional Native execution, generated two-tenant integration, PostgreSQL and wizard prerequisites. These local results do not claim those integrations ran.

## Root move proof

The actual embed.FS values were enumerated before and after the move. [root-embed-before.json](root-embed-before.json) and [root-embed-after.json](root-embed-after.json) are byte-identical: **87 Stubs files / 578,394 bytes**, **445 Resources files / 2,014,523 bytes**. Paths, modes, lengths and content SHA-256 values are retained. Their common file hash is `3d0b6161ff750c6044f3143675d8dc0db4135fbc96be4488b13975ec69af3bd9`.

The go/types API outputs, [before](root-api-before.json) and [after](root-api-after.json), are also byte-identical: ModulePath's exact untyped string value, Resources embed.FS and Stubs embed.FS. The [embed proof](root-embed-manifest.go) and [API proof](root-api-proof.go) programs are preserved beside the results. Run each standalone from a Core checkout on the appropriate source revision; the API program accepts the root Go filenames after `--`.

An ephemeral test loaded the actual new root files into the existing checker and found no B-1, F-1 or F-5 finding. It was kept outside Core source; its result is in [root-move-checker-proof.log](root-move-checker-proof.log).

## Hosted verification

The exact source's completed runs were independently read on 3 December 2026 at 08:27:06 UTC:

| Run | Event | Successful jobs | Conditional job skips | Result |
| --- | --- | --- | --- | --- |
| [Core 47064439900](https://github.com/gorazana/core/actions/runs/47064439900) | `pull_request` | 10 | 3 | Completed / success |
| [CLI 47064357380](https://github.com/gorazana/core/actions/runs/47064357380) | `push` | 3 | 1 | Completed / success |

**All 13 applicable jobs passed, with zero failed or unfinished jobs.** Core's successes are `go`, `architecture`, `staticcheck`, `govulncheck`, `ui_contract`, and the five Linux package jobs (`defender-signin`, `fakeauth-tenancy`, `generated`, `profiles`, `lifecycle`). CLI's successes are the Ubuntu `npm` and `pnpm` jobs and `native`.

Core skipped `cli_acceptance`, `windows`, and `tag_minor_release`; CLI skipped `Windows Native task cancellation`. The [Core job snapshot](hosted-core-jobs.json) and [CLI job snapshot](hosted-cli-jobs.json) preserve the observed job IDs, names, conclusions and all returned step summaries, including skipped steps inside successful jobs.

These results establish the listed PR/push checks for the tested source. They provide no Windows, strict manual acceptance or release proof. The event conditions in the exact source's [Core workflow](https://github.com/gorazana/core/blob/b4e0f9184d61c16f4230e10aceffd40baeadd4eb/.github/workflows/ci.yml) and [CLI workflow](https://github.com/gorazana/core/blob/b4e0f9184d61c16f4230e10aceffd40baeadd4eb/.github/workflows/cli.yml) explain the four conditional job skips. No tag or release is claimed by this record.

## Archive integrity

[manifest.json](manifest.json) lists the evidence files, sizes and SHA-256 values. [checksums.sha256](checksums.sha256) covers those files and the manifest itself. The original full local log hashes remain recorded in `verification.json`; the full logs are not part of this compact archive. From this directory, run `sha256sum -c checksums.sha256` to verify the archived bytes.
