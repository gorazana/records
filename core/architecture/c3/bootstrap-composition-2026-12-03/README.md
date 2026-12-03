# C3 Core composition acceptance — 3 December 2026

**PASS — [Core PR #89](https://github.com/gorazana/core/pull/89)** merged normally into `release/v0.8`. This receipt covers the parser that preserves Core's distinct source and publication inputs during package add/remove. Generated source/publication maps and the complete bootstrap remain separate step-5 work.

## Exact source and merge

| Identity | SHA | Tree |
| --- | --- | --- |
| Published source | `cc919fe846a4f218dd8f2498795328851d1f50b3` | `ed97301080532ddaf564eaaa51bbebdec8442a56` |
| Local producer | `3e8582b86fa0b003a8ec76a4490dd4abefb46c25` | `ed97301080532ddaf564eaaa51bbebdec8442a56` |
| Normal merge | `b874fffe1afa7587a26b7fe11b0857971200724b` | `ed97301080532ddaf564eaaa51bbebdec8442a56` |

All three trees are identical. The merge's parents are cohort `734efc0ad702ec888ada9b145aad24c3017b4205` and the published source. [receipt.json](receipt.json) records full parent identities and independently calculated Git blob and SHA-256 identities for both changed files. No merge-only source difference is attributed to these checks.

## Accepted behavior

The installer recognizes exactly `github.com/gorazana/core/providers.Module(PackageSources(), PublicationDirectories())`, with the two ordered, unqualified, zero-argument accessors. Core is validated and retained but excluded from the installable-package activation list. Ordinary packages keep their direct, zero-argument constructor requirement. Alias/shadowing, duplicate Core, missing/reversed/reused/computed/qualified/ellipsis inputs and unrelated package constructors are rejected.

Package removal uses the actual descriptor AST node rather than an index into the filtered activations. The regression starts with Core between two packages, removes surrounding packages while preserving both inputs, and refuses to synthesize or remove Core itself. Existing package order and input bytes remain unchanged when no edit is needed. This directly supports #75's approved two-map boundary and does not derive writable publication destinations from cached module source locations.

## Local verification

All runs used Go **1.26.11** with the execution controls recorded in [local-verification.json](local-verification.json).

| Check | Result |
| --- | --- |
| Before the correction | Actual RED: valid two-input Core was rejected; Core missing its inputs was accepted |
| Complete `internal/apppackages`, normal | 186 passing named test/subtest events; zero failures/skips |
| Complete `internal/apppackages`, race | The same 186 passing named events; zero failures/skips |
| Complete architecture suite against explicit cohort `734efc0…` | 583 passing named events; 2,369 findings / unchanged 3,124 baseline records / zero new, including advisory |
| Vet, pinned Staticcheck and diff check | Exit 0 |
| Independent read-only source review | PASS |

[package-results.json](package-results.json) retains the matching normal/race identities, without adding their counts together. [architecture-audit.txt](architecture-audit.txt) retains the exact audit summary. [red.txt](red.txt) preserves the earlier failures. Original log hashes, extraction method and lane source attribution are explicit. The logs do not themselves embed a Git SHA or shell command, and this receipt does not invent formal GitHub review approvals.

## Hosted source checks

The workflow-run query used the exact published source SHA and `pull_request` event. [hosted.json](hosted.json) preserves the returned run metadata and every job/step conclusion.

| Run | Successful jobs | Conditional skips |
| --- | ---: | ---: |
| [Core 47096007896](https://github.com/gorazana/core/actions/runs/47096007896) | 10 | 3 |
| [CLI 47096008082](https://github.com/gorazana/core/actions/runs/47096008082) | 3 | 1 |

Both runs completed successfully. Core's skipped jobs are `windows`, `cli_acceptance` and `tag_minor_release`; CLI skipped `Windows Native task cancellation`. These skips provide **no Windows, cohort-release or tag proof**. Step-level conditional skips within successful jobs remain visible in the metadata.

The change is limited to `internal/apppackages/composition.go` and its test. No runtime API, baseline, allow-list, policy, snapshot, dependency pin, workflow, generated bootstrap or historical upgrade rule changed. The published v0.7 rules retain SHA-256 `93360f208e5c6a20ba2f15183bdf0686e9ba1054a8a20095342b3c1ed1fa9b80`.

Verify this archive from its directory with `sha256sum -c checksums.sha256`. Later evidence belongs in a new receipt; these observations remain unchanged.
