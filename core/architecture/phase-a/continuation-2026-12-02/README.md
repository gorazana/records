# P-A continuation evidence — 2 December 2026

**Provisional snapshot. P-A is not declared complete, no v0.7.0 release is
claimed, and P-C2 has not started.** Hosted observations below were collected
between **09:34:49 and 09:36:00 UTC**. Pending jobs require a later result;
neither a queued run nor a completed subset is an overall PASS.

Authority: the [owner decisions at current Core main
`e4ee89e0bd1cb6607fbdc38901b03bbcecda367a`](https://github.com/gorazana/core/blob/e4ee89e0bd1cb6607fbdc38901b03bbcecda367a/docs/architecture/owner-decisions.md)
and the [implementation prompts at that same
commit](https://github.com/gorazana/core/blob/e4ee89e0bd1cb6607fbdc38901b03bbcecda367a/docs/architecture/implementation-prompts.md)
govern this record. Breaking steps use the next full `v0.MINOR.0` with upgrade
evidence and coordinated companions. The old additive/deprecation-until-F
model is superseded.

[observations.json](observations.json) preserves full commit/tree identities,
job IDs and URLs, queried repository state, and local result/log hashes. This
update uses the working continuation ledger only through its 08:55 entry;
later statuses come from the linked PRs, GitHub metadata and identified local
results. Preparing this record did not run Go commands or copy source trees or
full test logs. Earlier records retain their original outcomes.

## Merged guardrails and verification fixes

| Delivered concern | Core PR | Exact merge commit |
| --- | --- | --- |
| A-5 cycle findings keyed by directed top-level package pair | [#30](https://github.com/gorazana/core/pull/30) | [`a572151f85f74e08e07383465c8831fedc54509f`](https://github.com/gorazana/core/commit/a572151f85f74e08e07383465c8831fedc54509f) |
| Drain Git archive output to unblock Windows verification | [#31](https://github.com/gorazana/core/pull/31) | [`20a3851397d4cdec4ee36e319571e85c82eac700`](https://github.com/gorazana/core/commit/20a3851397d4cdec4ee36e319571e85c82eac700) |
| G-2 policy for breaking 0.x releases and retained upgrade history | [#32](https://github.com/gorazana/core/pull/32) | [`532ef437067112e8a353ec88c8f29fa4284ffcfd`](https://github.com/gorazana/core/commit/532ef437067112e8a353ec88c8f29fa4284ffcfd) |
| D-9 clear legacy cases and revised P-7 testing boundary | [#34](https://github.com/gorazana/core/pull/34) | [`a15073d1c4ad82d40711ff17cd35b8ddecc35cfc`](https://github.com/gorazana/core/commit/a15073d1c4ad82d40711ff17cd35b8ddecc35cfc) |
| Exact ADR-19 C-3 extension boundary | [#33](https://github.com/gorazana/core/pull/33) | [`5d0f48b9831bd81012eeb502198dcafccebbbf31`](https://github.com/gorazana/core/commit/5d0f48b9831bd81012eeb502198dcafccebbbf31) |
| Separate Node validator protocol stdout from diagnostics | [#35](https://github.com/gorazana/core/pull/35) | [`97e0289b3b97ea5a774058d491546dda9b87d87b`](https://github.com/gorazana/core/commit/97e0289b3b97ea5a774058d491546dda9b87d87b) |
| Recognize canonical typed extension definitions | [#37](https://github.com/gorazana/core/pull/37) | [`e4ee89e0bd1cb6607fbdc38901b03bbcecda367a`](https://github.com/gorazana/core/commit/e4ee89e0bd1cb6607fbdc38901b03bbcecda367a) |

These are merge records. Cross-platform acceptance is tracked separately below.
The A-5 accepted baseline remains 269 occurrences / 44 directed pairs; a new
cycle-closing pair is not accepted by moving or repeating an old import.

## Manual verification: historical FAIL, fresh run PENDING

The earlier [manual run 46833122256](https://github.com/gorazana/core/actions/runs/46833122256)
on `ae21b43535e8bfc5e6d5cad1de8b128bd02ec949` remains **FAIL**: the coordinator's
ledger records 16/17 passing verification jobs and a Windows Core timeout while
waiting for Git archive padding. PR #31 supplies the correction. It does not
change the earlier run's result.

After the authenticated execution connection was restored, the coordinator
dispatched [manual run 46851218380](https://github.com/gorazana/core/actions/runs/46851218380)
at exact main `e4ee89e0bd1cb6607fbdc38901b03bbcecda367a`, with
**`release_minor=false`**. The independent job query observed:

| Observed group | Result at snapshot |
| --- | --- |
| Full Go test/vet and result archive; architecture; staticcheck; UI contract | PASS — four completed jobs |
| govulncheck with exact expiring exceptions | PASS under exceptions; known vulnerabilities remain |
| Linux generated, Defender sign-in, fakeauth/Tenancy, profiles and lifecycle | PASS — all five package jobs |
| Windows Native task cancellation | PASS |
| Windows full Go/app/standalone acceptance | PENDING |
| CLI Ubuntu/npm, Ubuntu/pnpm, Windows/npm, Windows/pnpm and Native acceptance | PENDING — five jobs |

This is **11 completed-success jobs out of 17 observed jobs**, with six still
running. The exact per-job links are in [observations.json](observations.json).
No aggregate success or minor-release approval is recorded.

## Actual testbench archival

**PASS:** [gorazana/testbench](https://github.com/gorazana/testbench) now reports
`archived=true`. The coordinator confirmed the repository setting through
authenticated `gh`; this snapshot independently checked the
[repository metadata](https://api.github.com/repos/gorazana/testbench).

The earlier [notice commit
`973d69866910ecc252f7bdf0bfcede4a6047cab4`](https://github.com/gorazana/testbench/commit/973d69866910ecc252f7bdf0bfcede4a6047cab4)
added documentation and did not itself establish archive status. Maintained
testbench source is in [Core](https://github.com/gorazana/core/tree/e4ee89e0bd1cb6607fbdc38901b03bbcecda367a/testbench).

## Public drafts and local cutover evidence

| Concern | Exact published head / tree | Hosted status at snapshot |
| --- | --- | --- |
| [Candidate pins #36](https://github.com/gorazana/core/pull/36), stacked on B3 | Head `16685425fedd30f9de86afc573131bee645e36d6`; tree `75eb8cf9bec86bbabfe534e1c4b1aa21648baaf6` | [Core 46851598127](https://github.com/gorazana/core/actions/runs/46851598127) queued; [CLI 46851597817](https://github.com/gorazana/core/actions/runs/46851597817) running |
| [Ordered upgrade engine #38](https://github.com/gorazana/core/pull/38), based on main | Head `6580dd37b30691813750ac047be2ebafb6d570f1`; tree `c63c832a768fc0bfb6e5b819acef96eef19d7752` | [Core 46851928285](https://github.com/gorazana/core/actions/runs/46851928285) and [CLI 46851928268](https://github.com/gorazana/core/actions/runs/46851928268) queued |

Both PRs were open drafts. Their linked descriptions identify the exact tested
sources, candidate versions, independent reviews and acceptance limits.

**Local engine integration PASS:** final `TestCore` race at
`2f8da6a2ca51047b3c9a70b2fa362dc2ac1aa12d` has the same tree as public #38:
**2,899 findings / 3,124 baseline records / zero new records**. The earlier
missing tooling-layer documentation was supplied before this final run. No
baseline was changed to obtain this result.

**Local release evidence FAIL / BLOCKED:** at unpublished
`557650f63f97a1d3c2b9455d0dcbb40c000dd7fc` (tree
`b3080ed8e41bdf6527aa66f1d4d370a71b2ea788`), G-1 through G-5 each report zero
findings, but `TestCore` still fails with **one new C-3 finding** for
`Descriptor.SameDefinition`. That boundary remains held for D1. The full counts
are 2,879 findings / 3,124 baseline records / one new record. Both local results
use explicit main `e4ee89e0bd1cb6607fbdc38901b03bbcecda367a` as their comparison
base; their original log sizes and SHA-256 hashes are preserved in the snapshot.

The concrete v0.7.0 rule table, guide, release declaration and fresh Breaking
entries belong with the actual B3 removals. They must not be published early
with the engine and then reused as supposedly fresh G-2 evidence. The local
G-1–G-5 result does not release the cohort or resolve C-3.

## Vulnerabilities remain under six exact exceptions

The [current exception policy](https://github.com/gorazana/core/blob/e4ee89e0bd1cb6607fbdc38901b03bbcecda367a/docs/security/vuln-exceptions.md)
retains Go 1.26.11 and Goravel v1.18.0. **Four advisories / six exact scopes
remain**, all expiring **2026-12-15 00:00 UTC**:

| Advisory | Module | Version |
| --- | --- | --- |
| GO-2026-6508 | `go.opentelemetry.io/otel/exporters/otlp/otlplog/otlploggrpc` | v0.20.0 |
| GO-2026-6615 | `go.opentelemetry.io/otel/sdk/log` | v0.20.0 |
| GO-2026-6974 | `go.opentelemetry.io/otel/sdk` | v1.46.0 |
| GO-2026-6974 | `go.opentelemetry.io/otel/sdk/log` | v0.20.0 |
| GO-2026-6974 | `go.opentelemetry.io/otel/trace` | v1.46.0 |
| GO-2026-6975 | `go.opentelemetry.io/otel` | v1.46.0 |

The [1 December security record](../security-2026-12-01/README.md) preserves
the scan and exact-pin incompatibility evidence. A passing exception-enforcement
job is not a vulnerability-clean result. This record extends neither the scope
nor the expiry of any exception.

## Outstanding acceptance

- Record the final fresh manual result and the exact-head hosted outcomes for
  #36 and #38 before changing their pending status.
- Resolve the held `SameDefinition` boundary through D1, then complete the
  cutover's Core/companion gates and coordinated release evidence.
- Complete P-A and the **actual expanded step 5** on main. Its module kernel,
  manifest schema, points/readers, tooling, deletion and companion obligations
  are not satisfied by a test-only prerequisite fix.
- Complete the intervening release prerequisites, including ports steps
  14/15/17, before P-C2 jobs/observability work. **P-C2 remains not started.**

Append later results with their exact source identities. Do not turn this
timestamped partial record into a blanket completion or release claim.
