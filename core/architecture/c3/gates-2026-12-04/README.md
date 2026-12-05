# C3 gate follow-up — 4 December 2026

**Complete acceptance remains blocked.** The immutable Core gate sequence on
`3662d70` completed: architecture and staticcheck returned concrete findings;
vet, build and the full UI-contract script passed. On the later corrected
`241c1f3` composition, complete staticcheck passes and the F-2 finding is gone;
the complete architecture gate still fails on the exact 53 A-rule records.
The final tree also has two independently verified, complete hosted
vulnerability-policy PASS results. Both killed local scanner executions retain
their failed outcomes. Two complete hosted race suites on the final tree fail
only `TestCore` on those same 53 A-rule findings. Earlier hosted CLI and Core
package jobs reproduce the known Help frontend failure.

This is a separate follow-up to the
[fixed continuation checkpoint](../continuation-2026-12-04/README.md).
That checkpoint was published normally to Records PR24 as
`d0ef273e1b2d15e0576123641b0c154ae2143ce5`, with exactly the tree of local
`c247e9490bb591473bc80d75e4c6ae9894b44891`:
`44c15fbf0b3833fef9b2684e14945f09dd14e38b`. Its evidence directory is unchanged.
[Publication metadata](publication/records-checkpoint.json)

## Immutable Core gate results

The source is local `3662d70aa228a3dc4133f27775d562ffae4d4626`, published in
Core PR161 as `e510e0d7538d426b631c569490ce3f28c93c0ce6`; both have tree
`8ea34f081dd56658eb31ec3dadd9b69cfd91faae`.
The [complete receipt](gates-3662d70/receipt.json) records every command,
tool identity, environment, exit status, artifact hash and source check.
[Result summary](gates-3662d70/summary.json)

| Gate | Result | Scope and evidence |
| --- | --- | --- |
| Complete non-race architecture | **FAIL**, exit 1 | **54 new enforced findings**: 21 A-1, two A-3, 26 A-5, four A-6 and one F-2. 195 top-level tests and 764 subtests passed; `TestCore` failed; no skips, kill or timeout. [Summary](gates-3662d70/architecture.summary.json), [findings](gates-3662d70/architecture.findings.txt). |
| `go vet ./...` | **PASS**, exit 0 | All root-module packages; no narrowed selection. [Receipt](gates-3662d70/vet.receipt.json). |
| `go build ./...` | **PASS**, exit 0 | All root-module production packages. [Receipt](gates-3662d70/build.receipt.json). |
| Staticcheck v0.8.2, `./...` | **FAIL**, exit 1 | Three ST1005 error-capitalization findings; complete analyzer execution. [Summary](gates-3662d70/staticcheck.summary.json), [output](gates-3662d70/staticcheck.stdout.log.gz). |
| Unchanged vulnerability policy gate | **FAIL**, scanner incomplete | Wrapper exit 1 because govulncheck v1.10.0 returned `-9`/SIGKILL. No harness timeout. The partial report is not a successful scan or a vulnerability-policy verdict. [Receipt](gates-3662d70/govulncheck.receipt.json), [error](gates-3662d70/govulncheck.stderr.log.gz). |
| Full unchanged UI-contract script | **PASS**, exit 0 | All Go, dependency-boundary, generated-drift, TypeScript and roundtrip steps completed, with 103 Vitest tests across three files and five concrete roundtrip fixtures. [Receipt](gates-3662d70/ui_contract.receipt.json), [roundtrip artifact](gates-3662d70/ui-roundtrip.json). |

Go is exactly 1.26.11 and Node exactly 22.23.5. The analyzers were installed at
their pinned versions, with executable hashes, version output and build
information retained. Tool installation is recorded separately from execution.
The [executed harness](execution/run_remaining_core_gates.py),
[independent harness review](execution/harness-review.json) and
[execution plan](execution/plan.json) preserve the reproduction inputs.
Tool binaries are identified by hashes and reproducible pins; they are not
copied into this archive.

The earlier 90-test Python proof and the one-top/three-sub Prune race proof are
reused by exact receipt and source identities. They were not rerun or counted
as new executions. The tracked source remained unchanged throughout this gate
sequence. Its original receipt truthfully records the generated untracked
`govulncheck.json`; the file was copied, hash-matched and removed afterward,
restoring a clean source tree. The
[cleanup receipt](gates-3662d70/generated-output-cleanup.json) preserves that
sequence without rewriting the original source-after observation.

## Findings, scanner limits and reviewed corrections

The 54-finding result is an actual completed architecture verdict on this source.
It includes the 53 A-rule records in the existing
[owner question](https://github.com/gorazana/core/pull/54#issuecomment-7409487820),
plus `testing/archtest` exceeding the limit of 15 non-test Go files. It must not
be conflated with the earlier `13b28a5` full-race process kill, which emitted no
`TestCore` verdict.

The exact F-2 correction `59164d` moves two unchanged private helper bodies into
existing files. Independent source review verified both original destination
prefixes and the complete moved bodies, unchanged imports, exactly 15 non-test
files, and a maximum of 590 lines. The ST1005 correction `7909e2f` adds `the `
to exactly three existing `Go ...` message prefixes. Its conditions, arguments,
returns and tests are unchanged. Neither correction changes a baseline, rule,
policy, API or test assertion. Their source-only receipts are
[F-2](corrections/f2-source-receipt.json) and
[ST1005](corrections/staticcheck-source-receipt.json), with
[independent review scopes](reviews.json).

The composed correction source is `241c1f34df324048ec7111342c13d91d1532831d`,
tree `8232099a25b91ea3c01095d78acfceb3dc77d272`, clean before and after both
subsequent gates. It is published in
[Core PR163](https://github.com/gorazana/core/pull/163) as
`354fd52fb0009d61713da25ec8634e0fa54afbb6`. The preceding file consolidation is
[Core PR162](https://github.com/gorazana/core/pull/162), published
`4ade594caf497e192ac365b883415db3f97f1c70` from local `59164d3`.
[Exact authored/composed/publication mappings](publication/gate-corrections.json)
The [correction summary](gates-241c1f3/summary.json) records:

| Subsequent gate | Actual result |
| --- | --- |
| Complete non-race architecture | **FAIL only on the 53 prior enforced A records**. Their full path/line/message multiset is identical; no A record is added or removed, there are no new advisories, and F-2 is gone. 195 top-level tests and 764 subtests pass; `TestCore` fails; no skip, kill or timeout. |
| Complete staticcheck v0.8.2, `./...` | **PASS**, exit zero, empty stdout and stderr. The pinned executable hash is verified. |

The [exact finding comparison](gates-241c1f3/architecture.comparison.json),
[complete receipt](gates-241c1f3/receipt.json),
[correction driver](execution/run_core_correction_gates.py) and
[independent driver review](execution/correction-driver-review.json) preserve
the verification boundaries. Only those two gates ran in the correction driver.
The earlier vet, build and UI-contract results retain their original
`3662d70` identity, and neither checker run replaces the failed full-race attempt.

The failed vulnerability execution produced a
[partial raw scanner stream](gates-3662d70/govulncheck.json.gz).
Its configuration identifies the official `https://vuln.go.dev` database,
reported last-modified time `2026-11-24T15:56:00Z`, Go 1.26.11, scanner v1.10.0,
symbol-level source scanning, and the exact command. SIGKILL is observed;
its resource cause is not established. The partial stream does not prove
complete coverage, accepted exceptions, absence of vulnerabilities, or a new
policy rejection. Separate complete hosted proof for this earlier tree and for
the final `241c1f3` source is recorded below.

The UI-contract PASS certifies the contract transport and examples exercised by
that script. It does not certify the full frontend build, Help client migration,
generated applications, browser/login behavior, npm/pnpm application release
checks or platform packaging.

## Hosted CLI failure: same source content and same Help diagnostics

The [hosted diagnosis](hosted-cli/README.md) covers three completed CLI workflow
runs and nine failed jobs. All nine have exactly the same 33 TypeScript
diagnostics as the local generated-application failure, including file,
line, column, code and message. [Machine-readable comparison](hosted-cli/diagnosis.json)

| Run | Trigger and actual checkout | Failed jobs |
| --- | --- | --- |
| [47325714849](https://github.com/gorazana/core/actions/runs/47325714849) | PR109 merge checkout `4d07807c2bb286d7944317867354bc2d46befb9b` | npm, pnpm, Native |
| [47325707781](https://github.com/gorazana/core/actions/runs/47325707781) | Push head `b68fc21aa0bc5706ac7540b3c0660c42162d6e4c` | npm, pnpm, Native |
| [47325698682](https://github.com/gorazana/core/actions/runs/47325698682) | Push head `b68fc21aa0bc5706ac7540b3c0660c42162d6e4c` | npm, pnpm, Native |

Fetched merge metadata proves that the PR checkout, pushed head and local
`13b28a5b61a332652736faaf63c460015fff2f03` all have tree
`fb539154edf8440affca7214fceddb833c7583f1`. PR merge evidence and exact-head push
evidence remain separately identified. All runs are attempt one. Each also
skips Windows Native cancellation, which supplies no Windows acceptance.

The npm/pnpm CLI unit and execution step passes, then the generated application
fails during the TypeScript frontend build after actual type generation.
In Native jobs, real package-manager routing and task-cancellation controls
pass; initial application creation then fails at the same frontend build.
Later kit/server/help-transcript or installed-Native stages do not run.
These logs do not establish a provider, pin, environment or Prune regression at
the failing step. The separate Core verification workflows have their own
diagnosis below.

The current Go Help contract implements the ruled items/articles model, while
remaining checked-in/generated TypeScript and React consumers retain retired
checklist, guide, progress or summary shapes. Actual generation exposes the
mismatch. A4 owns that client migration and its retained rendering, route
authority and request-lifecycle controls. C3 retains the actual generation and
build gates. This evidence does not authorize bypassing those gates.

## Hosted Core verification: completed findings on the earlier tree

The [separate Core diagnosis](hosted-core/README.md) preserves all 16 failing-job
logs from runs
[47325714854](https://github.com/gorazana/core/actions/runs/47325714854) and
[47325706128](https://github.com/gorazana/core/actions/runs/47325706128).
They checked out PR merge commits `4d07807` and `f4af797`, respectively, both
with the same `fb539154` tree as `b68fc21` and local `13b28a5`. Companion
checkouts are identified separately and use the workflow's published pins.

The two standalone architecture jobs and two full-Go jobs all finish `TestCore`
and emit the same **54 new enforced records**, including identical line
numbers. The 53 A-rule identities also match the earlier owner-question ledger
when line numbers are excluded. Their completed verdicts do not alter the
fact that the local race attempt on the same tree was killed before a verdict.
Both staticcheck jobs report only the same three ST1005 findings. Both full-Go
jobs also fail the known Prune assertion; they predate its correction.
[Exact comparisons and source provenance](hosted-core/diagnosis.json)

All ten Linux package jobs stop at the same 33 Help diagnostics while creating
their first application or bench. Substantive later profile, SQL, lifecycle,
sign-in and paired-provider acceptance is not established. Windows, CLI
acceptance and release-tag jobs are skipped. The old runs' vulnerability and
UI-contract jobs report success in the job API, but their successful logs were
not fetched in this bundle; that evidence level is preserved explicitly.

## Complete hosted vulnerability proof for the earlier exact tree

The [newer hosted proof](hosted-vulnerability/README.md) retrieves two actual
successful vulnerability-job logs and their complete uploaded reports:

| Run / successful job | Actual checkout | Verified source tree |
| --- | --- | --- |
| [47328232560 / 145024851694](https://github.com/gorazana/core/actions/runs/47328232560/job/145024851694) | PR109 merge `5b31553a1ffbf4496038aae0e6270c033726c8ee` | `8ea34f081dd56658eb31ec3dadd9b69cfd91faae` |
| [47328224846 / 145024825360](https://github.com/gorazana/core/actions/runs/47328224846/job/145024825360) | Head `e510e0d7538d426b631c569490ce3f28c93c0ce6` | `8ea34f081dd56658eb31ec3dadd9b69cfd91faae` |

That tree exactly matches local `3662d70`. The unchanged wrapper's observed
PASS establishes complete scanner success and policy validation. The original
artifact ZIPs match GitHub's reported SHA-256 digests; their complete JSON
reports and exact policy source are preserved. Both reports identify scanner
v1.10.0, Go 1.26.11, full source/symbol mode, the official database, 102 SBOM
roots and 133 modules. Exact policy re-evaluation matches **six existing scopes
expiring 17 December 2026**, with no unlisted findings. This is an accepted
exception-policy result, not a finding-free scan.
[Verified artifacts, configuration and policy scopes](hosted-vulnerability/diagnosis.json)

The same runs' complete Go logs now show `TestCore` as the only named failure,
with `moduleops` passing. They still emit the earlier 54 architecture records
and predate the two later tooling corrections. Both overall workflow runs
remain failed. These earlier hosted successes do not rewrite the local scanner
kill or certify the final `241c1f3` tree. The final-source executions below have
their own provenance.

## Final source: failed local retry and complete hosted policy PASS

The bounded local retry on `241c1f3` also ended with scanner SIGKILL, wrapper
exit 1, after 143.064 seconds, with no harness timeout. Its process group closed
and the source returned clean. All 143 resource samples observed only the
Python wrapper; the reported 10.8 MiB peak is **not scanner memory** and does
not establish an out-of-memory cause. The partial stream does not establish
completed analysis, even though its observed scopes are policy-listed. No
further local retry ran.
[Exact local summary](vulnerability-final-local/summary.json),
[receipt](vulnerability-final-local/receipt.json),
[driver](execution/run_vulnerability_retry.py)

Separate final-source hosted jobs completed successfully:

| Run / completed vulnerability job | Actual checkout | Verified final tree |
| --- | --- | --- |
| [47331086748 / 145034582063](https://github.com/gorazana/core/actions/runs/47331086748/job/145034582063) | `8248a78a8f6ad542230de75fa3a1d9a3c98d3ec7` | `8232099a25b91ea3c01095d78acfceb3dc77d272` |
| [47331076153 / 145034546582](https://github.com/gorazana/core/actions/runs/47331076153/job/145034546582) | `39a4b88011a809b7a73e7a3ee876e86d694c4ec3` | `8232099a25b91ea3c01095d78acfceb3dc77d272` |

Both trees exactly match published `354fd52` and local `241c1f3`. Actual wrapper
PASS logs, complete reports, GitHub artifact digests and exact final-source
policy replay establish **complete policy acceptance with the six unchanged
exception scopes**, valid until 00:00 UTC on 17 December 2026. Each report has
the pinned Go/scanner configuration, source/symbol mode, official database,
102 SBOM roots and 133 modules. The original ZIPs, their complete reports and
the final policy/source copies are preserved.
[Full final-source evidence](hosted-vulnerability-final/README.md),
[verified provenance and scope records](hosted-vulnerability-final/diagnosis.json)

This is direct final-tree evidence, separate from both earlier hosted scans
and both local kills. It establishes the vulnerability-policy gate for the
final tree, not a finding-free scan or overall CI, application or release
acceptance. The bundle's initial overall/full-Go metadata snapshot was still
in progress; the later completed Go evidence is recorded separately below.

## Final source: complete hosted race suites

One bounded status observation at 12:21:51 UTC found both final-source Go jobs
and both Core workflows completed with failure. The earlier 12:17 pending
snapshot remains preserved separately; it is not rewritten as a completed
result. The [completed diagnosis](hosted-go-final/README.md) binds each job's
actual checkout to the final `8232099` tree:

| Run / completed Go job | Actual checkout |
| --- | --- |
| [47331086748 / 145034582163](https://github.com/gorazana/core/actions/runs/47331086748/job/145034582163) | `8248a78a8f6ad542230de75fa3a1d9a3c98d3ec7` |
| [47331076153 / 145034546457](https://github.com/gorazana/core/actions/runs/47331076153/job/145034546457) | `39a4b88011a809b7a73e7a3ee876e86d694c4ec3` |

Both original source-and-results ZIPs match GitHub's artifact digests. All
2,110 tracked blobs and file modes in each source archive match the final local
Git tree. The actual Go 1.26.11 wrapper runs the complete race suite; the raw
JSONL and complete logs are retained. The two executions are separate evidence,
with the following counts **in each run**:

| Result category | Per-run count |
| --- | ---: |
| Top-level tests passed | 2,125 |
| Subtests passed | 5,179 |
| Top-level tests failed | 1: `TestCore` |
| Subtests failed | 0 |
| Top-level tests skipped | 9 |
| Packages passed | 81 |
| Packages failed | 1: `testing/archtest` |
| Packages skipped because they contain no tests | 20 |

The only enforced residuals are the same 53 A records: 21 A-1, two A-3,
26 A-5 and four A-6. F-2 is gone. Neither execution emits a build-fail or
build-output event or a data-race warning. The two sets of counts are not added
together as unique coverage, and they do not replace the distinct local,
non-race, interrupted or earlier-source receipts.
[Exact counts, residuals and provenance](hosted-go-final/diagnosis.json),
[independent recount and source review](hosted-go-final/review.json)

The nine skipped tests retain their emitted reasons: four opt-in Native
controls, three PostgreSQL controls, generated-module two-tenant feature
acceptance, and wizard end-to-end acceptance. The downstream vet step is
skipped after the suite failure. Neither the skipped controls nor that vet
step is counted as accepted. Seven passing catalogue subtest names differ
between runs only through embedded temporary-directory IDs; original names
and the narrowly bounded comparison remain preserved. The archive does not
claim that every raw test name is byte-identical.

## Exact candidate for coordination

A completed read-only module query resolves published `354fd52` to
`github.com/gorazana/core@v0.7.3-0.20261204120541-354fd52fb000`, with the exact
published SHA in `Origin.Hash` and GoVersion `1.26.11`. This gives A4/B5 an
unambiguous prerelease candidate reference. It is distinct from the source's
declared `CoreVersion` of `0.8.0` and a future release tag. The query changed no
companion source or pin and supplies no additional build or release acceptance.
[Query receipt](candidate-module/receipt.json),
[original module metadata](candidate-module/module.json)

## Remaining boundary and integrity

[pending.json](pending.json) separates concrete findings, incomplete execution
and unrun acceptance. The 53 A-rule owner decisions, B5/A4 work, coordinated pins and
full application/platform/cohort/release checks remain outstanding.

The current communications are captured separately from execution evidence:
[UI-react #3 handoff](https://github.com/gorazana/ui-react/pull/3#issuecomment-7411073214)
([saved text](publication/ui-react-candidate-handoff.md)),
[Core #54 gate handoff](https://github.com/gorazana/core/pull/54#issuecomment-7411073692)
([saved text](publication/core-current-gate-handoff.md)), and the
[earlier PR109 description](publication/pr109-after-pr163.md).
Their publication identifiers are retained in
[communication metadata](publication/current-handoff-publication.json).
Saved communications retain their original snapshot timing; earlier pending
wording is not used as a current gate result. The parent's later update to the
same comments is retained as a [separate final capture](publication/final-status-publication.json),
alongside the [final PR109 description](publication/pr109-final-status.md).
Those final captures include the completed hosted Go results and the resolved
candidate pin. The earlier PR109 bytes remain unchanged even though the
parent refreshed their mutable source path; the artifact index records both
snapshots explicitly.

[artifact-index.json](artifact-index.json) records original and stored bytes and
SHA-256 hashes. Logs use deterministic gzip with timestamp zero and no filename
field; raw bytes are preserved. Only completed receipts and logs are copied.
Partial local scanner streams retain their explicit incomplete-analysis scope.
[integrity.json](integrity.json) records the byte comparisons, source identities,
scanner ZIP/report matches, architecture recounts and current narrative-link
checks. [checksums.sha256](checksums.sha256) covers every file in this packet
except itself. The [verification script](execution/verify_records_gates_followup.py)
performs these checks without running any product code or Go tool.
The earlier fixed checkpoint directory is unchanged.
