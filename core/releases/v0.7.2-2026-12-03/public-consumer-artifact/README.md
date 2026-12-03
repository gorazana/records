# Core v0.7.2 anonymous consumer artifact

**PASS — the retained artifact proves anonymous installation, `gorazana add defender`, browser sign-in and authenticated `/api/me` for released Core v0.7.2.** This follow-up independently downloaded and hashed the existing hosted artifact, checked its concrete command and browser results, and preserves selected outputs before the artifact expires.

The existing [A4 release receipt](../README.md) and [tag-verification record](../tag-verification.json) retain the complete manual gate, final Core/CLI/Public runs, Windows results, test counts and conditional skips. Those files are unchanged. Their immutable source for this review is records commit [`754094759a7516cc8ac6282d1bcd7a5e322cb34e`](https://github.com/gorazana/records/tree/754094759a7516cc8ac6282d1bcd7a5e322cb34e/core/releases/v0.7.2-2026-12-03).

## Exact artifact and source

| Identity | Observed value |
| --- | --- |
| Core tag and source | `refs/tags/v0.7.2` → `c3fd50a3f501c1532a0b109e79135748fc35e06b` |
| Core tree | `67d81789f64d15022575303efa68941849fc029d`, recorded in the existing release receipt |
| Public installation run | [47081219621](https://github.com/gorazana/core/actions/runs/47081219621), attempt 1, `push` of `v0.7.2`, completed successfully |
| Inspected job | [public_install / 144165368787](https://github.com/gorazana/core/actions/runs/47081219621/job/144165368787) |
| Artifact | [anonymous-public-install / 15707086609](https://github.com/gorazana/core/actions/runs/47081219621/artifacts/15707086609) |
| Downloaded ZIP | 156,078 bytes; SHA-256 `270ddaf752730c70e4cffecc69e32aed0d3b38574db74603599ce20784bfce78` |
| Digest verification | Independently computed from the downloaded ZIP; exact match with GitHub metadata |
| Artifact expiry reported by GitHub | 17 December 2026, 10:02:08 UTC |
| Hosted proof interval | 3 December 2026, 09:59:24–10:02:07 UTC |
| Executed tools | Go 1.26.11 on Linux amd64; Node 22.23.5 |

Fresh read-only retrieval also confirms the source and final outcomes of [Core run 47081219566](https://github.com/gorazana/core/actions/runs/47081219566) and [CLI run 47081219569](https://github.com/gorazana/core/actions/runs/47081219569). They agree with the existing receipt: 11 Core successes, two conditional Core skips, six CLI successes, and one public-install success. The skipped `cli_acceptance` and `tag_minor_release` jobs are excluded from the 18 verification/proof passes. No release, tag or workflow dispatch was performed during this review.

## Reached checks

The original artifact records **23 subprocesses, all with exit code 0**, followed by `status: passed`. These are command outcomes, not an inferred unit-test count. [proof.json](proof.json) preserves the original command arguments, times and exit codes with temporary path prefixes normalized.

| Check | Concrete evidence |
| --- | --- |
| Anonymous public access | The pinned runner checks that token/private-module overrides are absent, Git credential helpers are empty, and consumer Go caches start empty. The artifact records each isolation assertion as satisfied. Transport configuration is preserved by the runner. |
| Create a released application | `go run github.com/gorazana/core/cmd/gorazana@latest new myapp` completed. The selected module and public origin are Core **v0.7.2**, commit `c3fd50a3f501c1532a0b109e79135748fc35e06b`. The initial command requested `@latest`; its observed resolution is retained explicitly. |
| Install the matching CLI | `go install github.com/gorazana/core/cmd/gorazana@v0.7.2` completed. [cli-provenance.txt](logs/cli-provenance.txt) retains the binary's Go version, command path, exact module version and checksum. |
| Add Defender | `gorazana add defender` completed. [add-defender.log](logs/add-defender.log) retains its package installation, application verification and migration output. The selected public release is Defender **v0.4.0**, commit `ee7fd4801c8220f0bc3a3950e38c9cf1e29f0e8b`. |
| Preserve the intended dependency graph | Before and after add, module-list and go.mod JSON show no replacements and Core v0.7.2. The final lock contains only `access`; Tenancy is neither selected nor imported, and the application imports no testbench stand-ins. Goravel resolves to v1.18.0. |
| Verify downloaded modules | `go mod verify` completed with [all modules verified](logs/module-verification.log). |
| Exercise a real served application | Database seeding, Chromium installation and the application server build completed before the browser command. |
| Browser sign-in and authenticated identity | [browser-signin.log](logs/browser-signin.log) records GET `/login` 200, submitted credentials, destination `/dashboard`, authenticated GET `/api/me` 200, and zero browser page/console errors. The pinned assertion fixture checks the returned account against the submitted synthetic identity before emitting this output. |

The [workflow](https://github.com/gorazana/core/blob/c3fd50a3f501c1532a0b109e79135748fc35e06b/.github/workflows/public-install.yml), [proof runner](https://github.com/gorazana/core/blob/c3fd50a3f501c1532a0b109e79135748fc35e06b/.github/scripts/verify-public-install.py), and [browser assertions](https://github.com/gorazana/core/blob/c3fd50a3f501c1532a0b109e79135748fc35e06b/testbench/login-smoke.mjs) are linked at the exact Core source. The checkout supplies the runner and browser assertions; the CLI and application dependencies resolve through public releases.

All planned positive stages reached completion in this artifact. The initializer failure handler and readiness/sign-in timeout paths were not exercised. This is a Linux Defender-only consumer proof; Windows verification remains in A4's separate job evidence, and this artifact does not exercise a Tenancy-enabled application. The review did not rerun the proof or the complete Go, architecture, CLI or Native suites.

## Retention and verification

[artifact.json](artifact.json) records the downloaded ZIP digest, all 28 original member sizes and SHA-256 hashes, the exact retained-member mapping, fresh tag/run identities, and the derivation of the two normalized files. Three small output logs are retained byte for byte. `cli-provenance.txt` contains the first three binary-provenance lines with only the temporary root prefix normalized. `proof.json` contains selected outcome fields and command records independently checked against the module, import, lock and browser outputs.

The original ZIP, environment/credential dumps, complete dependency lists, generated application files, server output, runtime credentials, synthetic account address and signed download locator are omitted. Their non-retained artifact members remain identifiable by hash. No individual test count is inferred from a successful job name or command.

[SHA256SUMS](SHA256SUMS) covers every retained file in this supplement except itself. From this directory, verify with `sha256sum -c SHA256SUMS`.
