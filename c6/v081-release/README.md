# Core v0.8.1 Windows publication fix and companion release

This is the B5/C6 handoff for the owner. The release helper is reviewable source;
it has not been executed against GitHub. No merges, release tags or cleanup have
been performed by this continuation.

## Incident and controlled reproduction

Defender release run [47654093381](https://github.com/gorazana/defender/actions/runs/47654093381)
failed on Windows while generating routes after adding linked Tenancy and Defender.
The earlier passing [47645320740](https://github.com/gorazana/defender/actions/runs/47645320740)
used the identical Defender tree, Core `1732258b21761fb34f91f35c1bc6329e2555caa2`,
Tenancy `e1f986ddfab5a41a977ef2160c902ad8e258a42d`, checkout paths, Go 1.26.11,
Node 22.23.5 and Windows runner image. The merge changed no source files.

Core's native Windows link-type inspection had a three-second PowerShell deadline.
Any inspection failure returned read-only, silently omitting the publication map
entry before routes:generate reported `core.routes.publication_invalid`.
The old failed run retained neither the inspection exception nor the generated
inventory. Its timing fits a timeout, but that historical cause is inferred.

A controlled hosted regression at `fa01b5bd351b38eb0b18bb525c0bffa428c03251`
retained the real symbolic link, lock and native PowerShell inspection and delayed
inspection by 3.5 seconds without changing the production deadline.
[Windows job 146119793394](https://github.com/gorazana/core/actions/runs/47661487699/job/146119793394)
reported **62 passed, 1 failed**, with `ETIMEDOUT` and the valid publication omitted.
The remaining jobs of that superseded red run were cancelled after this receipt.

The fix allows 30 seconds for inspection. Missing/mismatched/malformed lock records,
junctions, unexpected link types, descendant links and actual inspection failures
retain their existing denial behavior. No path-case normalization was added.

## Prepared changes and hosted receipts

The owner helper independently requires successful exact-head hosted receipts and
all reviewed job names; pending/failed/skipped required jobs stop it before writes.
All five prepared PRs have terminal green full hosted verification at the exact
heads below. Release-tag jobs were intentionally skipped in these non-release runs.

| Concern | PR | Exact head | Full hosted run | Result |
|---|---|---|---|---|
| Windows inspection and historical migration proof | [Core #172](https://github.com/gorazana/core/pull/172) | `d38d833fbcbab2d13463df00a391b394f9f93129` | [47661911245](https://github.com/gorazana/core/actions/runs/47661911245) | 22/22 PASS; tag skipped |
| Combined Core v0.8.1 release metadata | [Core #173](https://github.com/gorazana/core/pull/173) | `46bfc0ead70ac54b6728f0eca9e10c8da34305a9` | [47664920067](https://github.com/gorazana/core/actions/runs/47664920067) | 22/22 PASS; tag skipped |
| Defender CLI pin | [Defender #3](https://github.com/gorazana/defender/pull/3) | `f365461f00c610fca97fa778b683ee6379758ca5` | [47663531236](https://github.com/gorazana/defender/actions/runs/47663531236) | 3/3 PASS; tag skipped |
| Tenancy CLI pin | [Tenancy #3](https://github.com/gorazana/tenancy/pull/3) | `5c9f8455935ac28c24301d8d29b037043f46c6a4` | [47663536678](https://github.com/gorazana/tenancy/actions/runs/47663536678) | 3/3 PASS; tag skipped |
| Native CI and packaging CLI pins | [Native #3](https://github.com/gorazana/native/pull/3) | `1e84a94585a18ed5a5f4a325c9e93d824a770696` | [47663442184](https://github.com/gorazana/native/actions/runs/47663442184) | 7/7 PASS; tag skipped |

The final Core Windows job
[146130590338](https://github.com/gorazana/core/actions/runs/47664920067/job/146130590338)
is **PASS**: 63/63 linked-publication tests, 7,350 Go test/subtest passes with
11 skips and no failures, plus vet and generated-app/standalone-package proof.
The final Linux Go artifact
[15994179166](https://github.com/gorazana/core/actions/runs/47664920067/artifacts/15994179166)
records **7,390 PASS, 0 FAIL, 9 SKIP**; all 14 semantic metadata controls and four
real-Git branch/tag controls pass individually. The unchanged minor tagger's
Python guard suite is **45/45 PASS**.

Defender's final Windows log confirms both access and Tenancy route files were
generated, combined add/test/reset passed, and the separate real browser sign-in
returned login 200, authenticated 200, destination /dashboard and zero browser
errors. Tenancy and Native also completed their Windows add/test/reset checks.
Native's five configured platform packaging jobs all passed with retained artifacts.

Core #173 includes #172. Its tree is `10b3d33c440c0542ce9dc31d85a10f22b995ad26`.
Companion Go requirements remain `github.com/gorazana/core v0.8.0`; these PRs select
the patched Core CLI/source for generated applications, and retain ordinary tests
against the published Go API minimum. Native's independent packaging workflow pin
is updated as well. No runtime API migration is required for this script fix.

The companions' actual CLI source is immutable Core
`5a81469f6c5df92ae80b14c9a0dd50acb247d554`. The final Core candidate is its direct
child. Their complete difference moves one byte-identical private architecture
checker helper into the existing `testing/archtest/history.go` and deletes
`testing/archtest/surface_patch_version.go`, satisfying both the 600-line and
15-file limits. CLI, runtime, publication and version files are unchanged. The
owner helper verifies this ancestry and exact modified/deleted path pair before
accepting the companion pins. The moved function/comment SHA-256 is
`fd6bc5a9c871a95e6ea0b046a91f52f1d9e5c19eea21cf0a17dfe42177853374`.

The earlier 5a81469 complete Core run failed that one architecture file-count
check; it is not labeled green. Its Windows publication regression passed 63/63.
The final Core gate and the companions' actual CLI-source gates supply separate,
explicit acceptance receipts. No companion head or run is relabeled.

## Patch-release semantics

CoreVersion, the provider descriptor, API snapshot, generated package expectations
and education's Core pin identify 0.8.1. The API comparator accepts only a canonical,
forward patch-value change within the same minor of the exact untyped string
constant `github.com/gorazana/core/module.CoreVersion`. Other constants, types,
removal, downgrades, other module/package identities and simultaneous real API
breaks retain the existing compatibility checks. Fourteen semantic controls and
four branch/tag history cases cover that boundary. Published upgrade tables and
architecture policy/baselines are unchanged.

`release_minor=true` remains minor-only. Its production tagger is unchanged and a
patch-source regression proves it rejects before constructing an API client or
creating any tag. The owner helper therefore runs full Core CI with
`release_minor=false`, then POSTs a **new** `refs/tags/v0.8.1` at that exact green
merged main commit. It never updates an existing ref. Core v0.8.0 is checked again.

## Owner sequence

The prepared source receipts above are green. When the owner runs it, the helper:

1. Checks account, source/main/PR identities, tree/ancestry, hosted job inventories
   and absence of every intended tag.
2. Marks the reviewed drafts ready, merges Core #172 then #173 with exact-head
   matching, checks the merge trees, and waits for full hosted main verification.
3. Creates the new Core v0.8.1 tag, then merges the three companion pin PRs with
   the required `[release:next-minor]` merge subjects.
4. Dispatches all three companion releases with `release_minor=true`, captures
   the returned run IDs, waits for every outcome, and requires successful tag jobs.
5. Checks ui-react's gate and tags v0.2.0 on exact
   `387161ca6267d1759d67487db1d89c58106ece22`.
6. Verifies Defender v0.5.0, Tenancy v0.5.0, Native v0.4.0, UI v0.2.0, Core v0.8.1
   and unchanged Core v0.8.0 before any cleanup.
7. Fetches `cleanup-core.sh` and both adjacent TSV inventories from immutable
   records `d3ecea78e3b8ef3655f18cc09d1eb2460ceda0f9`, then runs
   `cleanup-core.sh --apply --include-release`.

The script records mutations and dispatch IDs in an owner-side TSV receipt. It
stops on errors and does not automatically retry or resume a partial release.
The pinned cleanup rechecks branch/PR heads, ancestry, protection and dependencies,
backs up deleted branch tips, and does not alter tags.

## UI gate boundary

At the requested exact UI commit, standard ci.yml
[47654088233](https://github.com/gorazana/ui-react/actions/runs/47654088233) is **3/3 PASS**.
The separate historical-pin Phase4 run
[47654088174](https://github.com/gorazana/ui-react/actions/runs/47654088174) failed.
It selected Core v0.7.2 and older UI/Defender revisions. The proposed owner command
uses standard main ci.yml as its UI tag gate. The historical Phase4 failure remains
explicitly disclosed; this handoff does not establish a new-cohort Phase4 pass.
Current Core UI selection is unchanged.

All product verification executes on GitHub-hosted runners. Native's configured
platform package proofs do not claim interactive WebView or physical mobile-device
runtime verification.

## Owner helper verification

The immutable executable helper is published at records commit
`93124380e48bad42df0a804f3d024cd7d1eeb55a`, path
`c6/v081-release/owner-release-v081.sh`, SHA-256
`b172d16b447fc48d475b53501ac03f2ef863f7a37ac4c61f654b5d2837f60d37`.
Its hosted [push run 47665142074](https://github.com/gorazana/records/actions/runs/47665142074)
and [PR run 47665147067](https://github.com/gorazana/records/actions/runs/47665147067)
each passed all seven test methods covering 15 scenarios on ubuntu-24.04.

The closed fake GitHub CLI verifies successful ordering with LF and CRLF HTTP
headers, nine distinct preflight refusals with zero mutations, merge-tree drift,
Core CI failure, a dispatch race, and a companion failure that still waits for all
three results and prevents UI tagging and cleanup. No real release sequence was
executed by these tests. A separate read-only review confirmed the final helper
and pinned cleanup sequence.

## Owner command

Run from Bash with `gh`, `git` and `jq` available and GitHub authenticated as
`elcomware`. The immutable executable below is the exact helper tested in the two
hosted runs above. It creates a persistent TSV receipt in the owner's current
directory. Existing tags, moved heads, failed CI or unexpected job inventories
stop execution; a partial release requires inspection rather than an automatic rerun.

```bash
set -euo pipefail
release_plan_dir=$(mktemp -d)
trap 'rm -rf -- "$release_plan_dir"' EXIT
gh api --hostname github.com -H 'Accept: application/vnd.github.raw+json' \
  'repos/gorazana/records/contents/c6/v081-release/owner-release-v081.sh?ref=93124380e48bad42df0a804f3d024cd7d1eeb55a' \
  > "$release_plan_dir/release.sh"
bash "$release_plan_dir/release.sh"
```
