# Security renewal acceptance — 3 December 2026

**PASS: Core PR #61 merged after all 13 applicable hosted jobs passed.**
This receipt closes acceptance of the six exact vulnerability-exception renewals
through **17 December 2026, 00:00 UTC**. It preserves the final policy and hosted
check identities; the vulnerabilities remain accepted under their recorded
compile-conflict evidence.

## Accepted source and policy

- [Core PR #61](https://github.com/gorazana/core/pull/61), merged 2026-12-03T08:59:24Z.
- Source: [aaac9d9696992d0da4fea98ec732247b2bdd17d9](https://github.com/gorazana/core/commit/aaac9d9696992d0da4fea98ec732247b2bdd17d9).
- Source tree: `8ed84509dc9c849989ef0f8521380f8104e39013`.
- Merge: [c55c8e72ba6a454674d0e0098d97c75706544ff5](https://github.com/gorazana/core/commit/c55c8e72ba6a454674d0e0098d97c75706544ff5).
- [Accepted exception document](https://github.com/gorazana/core/blob/aaac9d9696992d0da4fea98ec732247b2bdd17d9/docs/security/vuln-exceptions.md), SHA-256:
  `46eed5f59906b0f41f408de79c66c96c1e28d10410a664ad90780687d5615c70`.
- The source changes only `docs/security/vuln-exceptions.md`. Comparison with its
  base confirms the same six exact advisory/module/version scopes. Goravel remains
  exactly v1.18.0; no dependency or replacement change is part of this renewal.

C3 task 2 explicitly authorized renewal with fresh evidence and a new expiry.
The six scopes and their common expiry are recorded in [hosted-acceptance.json](hosted-acceptance.json).

## Hosted acceptance

| Workflow | Event | Successful jobs | Conditional skips |
| --- | --- | ---: | ---: |
| [Core 47068275620](https://github.com/gorazana/core/actions/runs/47068275620) | Pull request | 10 | 3 |
| [CLI 47068218094](https://github.com/gorazana/core/actions/runs/47068218094) | Push | 3 | 1 |
| **Total** | | **13** | **4** |

The Core `govulncheck` job independently passed its exception-enforcement tests
and vulnerability-policy evaluation. The skipped jobs were Core `windows`,
`cli_acceptance`, `tag_minor_release`, and CLI `Windows Native task cancellation`.
**This is PR integration acceptance, not Windows or release acceptance.**

The JSON receipt retains selected fresh PR metadata, exact-source workflow queries,
job conclusions, the vulnerability verification steps, and six artifact inventory entries with their IDs,
digests, expiry dates and source-head metadata. Both inventories identify source
`aaac9d9696992d0da4fea98ec732247b2bdd17d9`. These are metadata snapshots;
artifact archive contents are not copied or claimed inspected by this receipt.

## Accepted local evidence and policy boundaries

[Records PR #6](https://github.com/gorazana/records/pull/6) already preserves the
[immutable 3 December evidence bundle](https://github.com/gorazana/records/blob/0406308f4b6878ffa2ee01b3a3f42233cb3580f9/core/architecture/phase-a/security-2026-12-03/README.md).
That bundle remains unchanged. Its scanner and compatibility probes identify
Core source `b4e0f9184d61c16f4230e10aceffd40baeadd4eb`; the hosted renewal checks
above belong to the later policy source `aaac9d9696992d0da4fea98ec732247b2bdd17d9`.

The [accepted renewal validation](https://github.com/gorazana/core/pull/61) records
**15 existing gate unit tests passing**. Evaluating the same complete captured
scanner stream and actual scanner exit 0 against the renewed policy passed on
3 and 16 December; evaluation at **17 December, 00:00 UTC** correctly rejected the
expired exceptions. These checks and the scan were not rerun to create this
receipt. The 1 December endpoint probes and telemetry tests remain historical.

[SHA256SUMS](SHA256SUMS) covers this README and the JSON metadata receipt.
