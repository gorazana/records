# P-A continuation evidence — 2 December 2026

**Latest append:** [C-3 acceptance and final local proof](#c-3-acceptance-and-final-local-proof--104119-utc)
closes the former D1 question and records the later local zero-new architecture
result. Step 4 and coordinated release acceptance remain separate.

**Previous append:** [engine merge and final cutover proof status](#engine-merge-and-cutover-foundation--100002-utc)
records the accepted main and the new candidate/release-evidence identities.

**Later result:** [the appended current outcome](#current-outcome--append-collected-through-095340-utc)
records final manual acceptance. The original 09:34:49–09:36:00 snapshot below
and its JSON remain unchanged.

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

## Current outcome — append collected through 09:53:40 UTC

The [final-result snapshot](acceptance-2026-12-02T095340Z.json) records independent
GitHub run/job queries and the identified fixture-test output. The initial
[observations.json](observations.json) is preserved byte for byte. Its public
[records PR #3 head `1d47ade52d613399be99353b1de09d7d84676d33`](https://github.com/gorazana/records/commit/1d47ade52d613399be99353b1de09d7d84676d33)
has tree `62cd7ab7350e16fc0d6fdff628b4944de1db0172`, identical to the original
local record.

### Exact-main manual acceptance: PASS

[Manual run 46851218380](https://github.com/gorazana/core/actions/runs/46851218380)
is **completed / success** on exact Core main
`e4ee89e0bd1cb6607fbdc38901b03bbcecda367a` (tree
`f5d9d6d22c7978f10834983c37aba9795814ae1d`). All **17 verification jobs passed**,
including full Windows Go/app/standalone verification, Windows and Linux npm/pnpm
CLI acceptance, Native installation/packaging and Windows task cancellation.
GitHub reports the run's final update at **09:46:18 UTC**. The final snapshot
retains all 18 job IDs and results: the eighteenth, `tag_minor_release`, was
intentionally **skipped** because **`release_minor=false`**.

The [A3 handoff](https://github.com/gorazana/core/pull/31#issuecomment-7341543421)
records this acceptance and leaves the v0.6.3 correction/tag decision and
ui-react acceptance with A3. No tag was created by this run. The earlier
`ae21b435` run remains historical **FAIL**. PR #38's engine is absent from this
manual source, so this result does not establish its Windows acceptance.

### Candidate fixture correction: RED → GREEN, cutover still blocked

[PR #36's ordinary follow-up
`38b14bd1ed3ee1a833ddfd1557297a07a2160c11`](https://github.com/gorazana/core/commit/38b14bd1ed3ee1a833ddfd1557297a07a2160c11)
has tree `f5241d95578d630032db35b6b7f03b10422a1d77`. It changes **six literal
expectations in two existing test files**. The generator test now expects the
intended v0.7.0 identity; the profile test expects that identity and the exact
public Defender/Tenancy candidates. Runtime code and historical/pseudo-version
cases are unchanged.

The two affected tests, `TestNewPackageRunsOnCoreTestbench` and
`TestEducationProfilePins`, passed with Go 1.26.11 and the race detector:
**2 PASS, zero failures/skips, 1.077 seconds**. The final snapshot identifies
the equivalent local commit and the original log's SHA-256. On old head
`16685425fedd30f9de86afc573131bee645e36d6`, the four npm/pnpm job failures in
[PR run 46851597817](https://github.com/gorazana/core/actions/runs/46851597817)
and [push run 46851583219](https://github.com/gorazana/core/actions/runs/46851583219)
remain historical failures. The old push run ended cancelled after its two
npm/pnpm failures; its Native job was cancelled.

| Follow-up run at exact `38b14bd1ed3ee1a833ddfd1557297a07a2160c11` | Observed outcome |
| --- | --- |
| [Core PR verification 46853705667](https://github.com/gorazana/core/actions/runs/46853705667) | **FAIL** — `go` and `architecture` jobs failed; eight other jobs passed, three conditional jobs skipped |
| [CLI PR verification 46853705608](https://github.com/gorazana/core/actions/runs/46853705608) | **PASS** — npm, pnpm and Native; Windows cancellation conditional job skipped |
| [Duplicate push CLI verification 46853698404](https://github.com/gorazana/core/actions/runs/46853698404) | **PENDING** — pnpm passed; npm and Native still running at observation |

The coordinator inspected [architecture job
143364678265](https://github.com/gorazana/core/actions/runs/46853705667/job/143364678265):
**2,879 findings / 3,124 baseline records / exactly one new C-3 finding** for
`Descriptor.SameDefinition`, with **G-2 zero**. The independent metadata query
confirms that job's failure. This hosted PR compares against B3
`impl/b-kernel` at `7790467cb44926cfe2c4c1862f012981ba2b6515`, whose source
already includes the removals. **Its G-2 zero does not establish whole-cutover
upgrade coverage.** That coverage evidence remains the separate explicit-main-base
local release proof at `557650f63f97a1d3c2b9455d0dcbb40c000dd7fc`, described
above: G-1–G-5 zero, overall **FAIL / BLOCKED** on held C-3.

### Upgrade engine: hosted PR checks PASS, merge pending

At [PR #38 head `6580dd37b30691813750ac047be2ebafb6d570f1`](https://github.com/gorazana/core/pull/38)
(tree `c63c832a768fc0bfb6e5b819acef96eef19d7752`), all **13 applicable PR
checks passed** across [Core 46851928285](https://github.com/gorazana/core/actions/runs/46851928285)
and [CLI 46851928268](https://github.com/gorazana/core/actions/runs/46851928268).
The [duplicate branch CLI run 46851920172](https://github.com/gorazana/core/actions/runs/46851920172)
also completed successfully, updated at **09:51:38 UTC**. Conditional skipped
jobs are retained in the snapshot. Final merge/integration remains **PENDING**
in this append; no merge or release is inferred from passing checks.

### Remaining boundaries

The manual acceptance item from the initial outstanding list is now closed
for exact `e4ee89e0`. P-A as a whole, the held D1 `SameDefinition` decision,
cutover/coordinated-companion acceptance and releases, the actual expanded step
5 on main, and the intervening release prerequisites remain incomplete.
**P-C2 has not started.** A3 owns the release-tag decision. The four vulnerability
advisories remain under the same six exact exception scopes expiring
**15 December 2026 at 00:00 UTC**; passing enforcement is not vulnerability-clean
status. This append makes no v0.7.0 release claim and adds no baseline waiver.

## Engine merge and cutover foundation — 10:00:02 UTC

[The merge snapshot](merge-2026-12-02T100002Z.json) appends independent GitHub
PR, commit/tree, changed-file and workflow metadata observed at 09:58:47 UTC,
plus the completed local proof read at 10:00:02 UTC. Both previous JSON
snapshots and their dated outcomes remain unchanged.

**Engine merged:** [PR #38](https://github.com/gorazana/core/pull/38) merged
normally at [`7d7dfc473e2ffe9d9752d4dc0c517cfa645487b1`](https://github.com/gorazana/core/commit/7d7dfc473e2ffe9d9752d4dc0c517cfa645487b1),
at 09:54:04 UTC. Merge tree `c63c832a768fc0bfb6e5b819acef96eef19d7752`
exactly matches the tested source. All **13 applicable PR checks and three
duplicate branch CLI checks passed: 16 successes and five conditional skips**.
This closes the previous append's engine merge item. The successful manual
run remains tied to earlier `e4ee89e0`; it is not engine Windows proof.

| Published concern | Exact source | Status at this append |
| --- | --- | --- |
| [Candidate PR #36](https://github.com/gorazana/core/pull/36) | Head `6f8f254c99c57133ede1feee252c751da474f19c`; tree `3d408a14bec27f8f2d40f37cb6137e634e713bd2` | Open draft; [Core 46855990227](https://github.com/gorazana/core/actions/runs/46855990227) and [CLI 46855990088](https://github.com/gorazana/core/actions/runs/46855990088) running |
| [Release-evidence PR #39](https://github.com/gorazana/core/pull/39) | Head `b88db0b83c662890591fbf3a91101248642b4be2`; tree `0f22c0b746b4b37b3acee31295f8d7c8c0fa4f06` | Open draft, stacked on exact candidate `6f8f254c`; [Core 46856159123](https://github.com/gorazana/core/actions/runs/46856159123) queued |

Candidate `6f8f254c` is an ordinary merge with parents corrected fixture head
`38b14bd1ed3ee1a833ddfd1557297a07a2160c11` and accepted main
`7d7dfc473e2ffe9d9752d4dc0c517cfa645487b1`. Earlier candidate passes and failures
remain attached to their original heads; they are not assigned to this new
source.

PR #39 has **five files only, +394/−1**: the 13-record v0.7.0 catalog, migration
guide, behavior test, policy declaration and fresh Breaking entries. Its tree
matches local integration `d4d0d8c80f7990ef2f8cddc47de893ccaabfa64a`, independently
checked from Git. The concrete release evidence must ship with the removals;
the published draft does not create a release or authorize an early table merge.

**Final explicit accepted-main proof: FAIL / BLOCKED only on held C-3.**
The coordinator completed `TestCore` with exact Go 1.26.11 and the race detector
on local `d4d0d8c80f7990ef2f8cddc47de893ccaabfa64a`, equivalent to PR #39's
public tree, against accepted main `7d7dfc473e2ffe9d9752d4dc0c517cfa645487b1`.
The completed log reports **2,879 findings / 3,124 baseline records / one new
record**, in **41.16 seconds**. **G-1 through G-5 each report zero.** The sole
new finding is C-3 at `kernel/extension/extension.go:49`,
`Descriptor.SameDefinition`: exported signature exposes an untyped payload.

The append independently read and hashed the complete
`v070-release-testcore-d4d0d8c-main7d7dfc4.log`: **3,909 bytes**, SHA-256
`d682201aac018b576008c9f7d5b7fff931f80c47e657f1e6e6327b104e6f4444`.
This supplies fresh whole-cutover G-2 evidence against the newly accepted main;
it does not turn the failed overall architecture result into cohort acceptance.
The older proof against `e4ee89e0` remains separately identifiable.

The [exact D1/owner question](https://github.com/gorazana/core/pull/12#issuecomment-7341744073)
for `Descriptor.SameDefinition(other Descriptor) bool` and the narrow C-3
boundary has been asked asynchronously under the common preamble; the answer
remains pending. No C-3 exception has been applied. A3 retains the release-tag
decision; C2 has created no tag. P-A, the cutover/coordinated companion gates,
the actual expanded step 5 and intervening prerequisites remain incomplete.
**P-C2 has not started; no v0.7.0 release is claimed.** The same four advisories
and six exact vulnerability exceptions remain in force through their existing
15 December expiry.

## C-3 acceptance and final local proof — 10:41:19 UTC

[The C-3 acceptance snapshot](c3-2026-12-02T104119Z.json) records fresh GitHub
PR, check and workflow metadata, exact Git identities, and hashes of existing
local logs. The three earlier JSON snapshots remain byte-for-byte unchanged.
Their failed results remain historical failures on their identified sources.

### D1 decision and checker: accepted on main

The [D1 ruling](https://github.com/gorazana/core/pull/12#issuecomment-7341950888)
approves only `(Descriptor).SameDefinition(Descriptor) bool` as the fifth C-3
extension boundary. [Docs PR #40](https://github.com/gorazana/core/pull/40)
merged at
[`dc5e525274178b283057e1d5e83860e971db6408`](https://github.com/gorazana/core/commit/dc5e525274178b283057e1d5e83860e971db6408)
on 2 December at 10:19:18 UTC. Its accepted
[ADR-19 shape](https://github.com/gorazana/core/blob/dc5e525274178b283057e1d5e83860e971db6408/docs/architecture/adr/19-phase-b-shapes.md)
and [C-3 rule](https://github.com/gorazana/core/blob/dc5e525274178b283057e1d5e83860e971db6408/docs/architecture/architecture-tests.md)
resolve the earlier held question without allowing other Descriptor-bearing APIs.

[Checker PR #41](https://github.com/gorazana/core/pull/41) merged normally at
[`da6045650e4551b3907c312e51d89a3c52a593bd`](https://github.com/gorazana/core/commit/da6045650e4551b3907c312e51d89a3c52a593bd)
at 10:35:35 UTC. Main tree `f1d977727a560b10e5fdbf6467d2323602d8f931` exactly
matches verified source
[`e174d25d6de49be1205dbe097fdf060e6969ecc0`](https://github.com/gorazana/core/commit/e174d25d6de49be1205dbe097fdf060e6969ecc0).
The [owner decisions at this main](https://github.com/gorazana/core/blob/da6045650e4551b3907c312e51d89a3c52a593bd/docs/architecture/owner-decisions.md)
were read before preparing this append.

All **13 applicable Core/CLI checks passed** on that exact checker source.
[Core run 46861121424](https://github.com/gorazana/core/actions/runs/46861121424)
was a `pull_request` event;
[CLI run 46861110786](https://github.com/gorazana/core/actions/runs/46861110786)
was a `push` event. Four jobs were conditionally **skipped**: `windows`,
`cli_acceptance`, `tag_minor_release`, and Windows Native task cancellation.
The snapshot retains each job ID, outcome and URL. Those skips do not establish
Windows, manual-release or tag acceptance. Passing govulncheck enforcement
retains the existing exact vulnerability exceptions and their expiry.

The C2 producer at local `c168944a976d41d86165589ccf9b72ab96fba8c4`, tree
`5cbe5a74519732ddac5113504252466031b6eb06`, passed **444 architecture race tests,
zero failures and zero skips** with Go 1.26.11. Its `TestCore` result was
2,899 findings / 3,124 baseline records / zero new records against accepted
main `7d7dfc473e2ffe9d9752d4dc0c517cfa645487b1`. The focused RED had one expected
failure for the approved method; GREEN had 65 passes. Independent source review
was **PASS**, with no actionable finding. The published checker has identical
Go changes; its later integration adds only the three approved D1 documents.

### Bounded final integration: local PASS, cohort acceptance pending

The ordinary merges listed in the snapshot preserve exact public PR #36
`6f8f254c99c57133ede1feee252c751da474f19c`, approved B3 source
`b33a4c9d98de7ef6da6009038d0a03797d5780eb`, checker source
`e174d25d6de49be1205dbe097fdf060e6969ecc0`, and PR #39
`b88db0b83c662890591fbf3a91101248642b4be2`.

| Local stage | Commit | Tree |
| --- | --- | --- |
| Candidate, approved identity and checker foundation | `ff7a82417fcd63facda346341bae62b5d309222e` | `797c470044ca212ce541f7762ce5aa44ffbaa03b` |
| Final integration, adding the five release files | `0fec440e77c79565b0145f16a5e614c80e56e5a5` | `3855303769918b0bb3973bf6bf9d2b60a278407c` |

On that final tree, the two focused definition-identity and nil/invalid-boundary
tests passed with the race detector. `TestCore` also passed with Go 1.26.11,
`-race -count=1`, and explicit accepted main
`dc5e525274178b283057e1d5e83860e971db6408`: **2,878 findings / 3,124 unchanged
baseline records / zero new records**, including advisories. **G-1 through G-5
each report zero.** The snapshot includes both commands and original log hashes.
These are local provenance commits; the exact public sources and merge order
allow reconstruction of the final tree.

Independent integration review was **PASS**: exactly seven foundation files
and the five reviewed release files, with no merge-resolution additions.
Pins, CLI fixtures, baselines and snapshots remain unchanged apart from the
approved release policy declaration. No full CLI suite was repeated for this
integration, and preparing this records append ran no Go verification.

This closes the former C-3 question and records the later bounded local result.
It does **not** establish B3's full/cohort hosted and manual acceptance or the
coordinated releases. PR #36 and PR #39 remain stable during that work. P-A,
Step 4 and any release are not declared complete here; expanded step 5 and the
intervening prerequisites remain required. **P-C2 has not started.** No tag or
baseline waiver is created by this append.
