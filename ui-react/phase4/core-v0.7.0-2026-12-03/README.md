# A4 Phase 4 — Core v0.7.0 application acceptance

**Result: FAIL for both npm and pnpm, 3 December 2026.** Both real application
runs stopped at the first full axe scan of the authenticated described page:
`document-title`, impact `serious`, target `html`. The document lacked a non-empty
title. UI v0.1.0 remains gated on complete application acceptance.

This is the historical baseline for the actual released Core v0.7.0. The
[compact evidence record](evidence.json) retains observed results, exact
identities, run and artifact references, and SHA-256 hashes of the original ZIP
members. The archives were inspected as data; recording them did not rerun the
application or upgrade its acceptance status. Later runs belong in separate
records.

## Source and installed identities

The [application run 47064090715](https://github.com/gorazana/ui-react/actions/runs/47064090715)
used acceptance source
[`14602a5ed914636adf3b4a5e2e417ec3b3b01834`](https://github.com/gorazana/ui-react/commit/14602a5ed914636adf3b4a5e2e417ec3b3b01834).
Its exact [lifecycle script](https://github.com/gorazana/ui-react/blob/14602a5ed914636adf3b4a5e2e417ec3b3b01834/scripts/phase4/lifecycle.mjs)
and [browser script](https://github.com/gorazana/ui-react/blob/14602a5ed914636adf3b4a5e2e417ec3b3b01834/scripts/phase4/browser.mjs)
define the assertions and their order.

| Component | Actual installed identity in both lanes |
| --- | --- |
| Core CLI and module | [`v0.7.0`](https://github.com/gorazana/core/tree/v0.7.0), commit `38a77dca6dfa9843ae9e47d1c7288969cfe7caf8` |
| Defender | `v0.4.0`, commit `ee7fd4801c8220f0bc3a3950e38c9cf1e29f0e8b` |
| React kit and described fixture | Public commit `721d35bad219275f3689dadbcb191befec805d87`; Go version `v0.0.0-20261201090806-721d35bad219` |
| Kit build identity | `0.2.0`, as selected by Core v0.7.0 |
| Go / Goravel | Exact `go1.26.11` / `v1.18.0` |
| Node / React / Inertia | `v22.23.5` / `19.3.1` / `3.11.0` |
| Package managers | npm `10.9.9`; pnpm `10.11.0` |

The acceptance source and the installed kit are distinct identities. The
installed kit's npm and Go commits agreed with the recorded public origin. No
Go module replacements were present. npm resolved the exact public Git commit;
pnpm resolved the public codeload archive for that same commit. This records
Core v0.7.0's actual selection and makes no claim that UI v0.1.0 was released.

## What both runs observed

| Check | Observed result and limit |
| --- | --- |
| Normal CLI lifecycle through installation | PASS: create an existing app, select React, create a new React app, add Defender, and add the described fixture. No force flag was used. |
| Repeated UI selection | PASS: unchanged snapshots for 548 existing-app files, 548 new-app files, and 882 installed-fixture files. |
| Release, origin and manifest identity | PASS: exact Core and Goravel identities, public kit/Defender/fixture origins, no replacements, and equal embedded/installed manifest hashes. |
| Ordinary login | PASS: `POST /login` returned 303 and reached `/dashboard`. |
| Anonymous reads | PASS: page, `?format=data`, and schema requests each returned 403. |
| First authenticated page | PASS before the axe failure: document 200, visible “Described fixture records” heading, `kit/DescribedPage`, valid embedded initial rows `flora` and `idris`, and page 1 / limit 2 / total 3. |
| Schema | PASS: schema response 200 with the expected page identity and matching version-2 reference. |
| Initial desktop light state | Observed theme `system`, color scheme `light`, viewport/document width 1366 and body width 1350; no horizontal overflow. Page, console, HTTP and CSP problem arrays were empty through the stop point. |
| First full axe scan | FAIL: one `document-title` violation, impact `serious`, target `html`. |
| Automated contrast coverage | INCOMPLETE for `#ui-page-_r_1_`: axe could not determine the background color because of a gradient. No complete contrast acceptance is claimed. |

The authenticated document's initial data was embedded in the page. The later
explicit authorized `?format=data` request was **not reached**. The first schema
200 and initial embedded data do not establish the later interactive data path.

## Coverage that was not reached

The failing first capture aborted the installed browser command. Both lifecycle
summaries ended at `browser-installed` with exit status 1, and both browser
summaries contain only the failing `desktop-light` scenario, its `initial` state,
and an empty interactive-request list. Consequently, these gates remain
**NOT REACHED** in this baseline:

- Page 2, search, empty results, reset, and the explicit authorized data API check.
- Desktop dark, phone light, phone dark, and the remaining axe/theme/CSP matrix.
- Fixture removal, removed-fixture idempotency, and checks for stale active references.
- Build after removal, application restart, and removed page/data/schema 404 checks.
- Complete installed and removed application lifecycle acceptance.

## Run and artifact provenance

| Lane | Job | Original artifact |
| --- | --- | --- |
| npm | [144106518287 — failure](https://github.com/gorazana/ui-react/actions/runs/47064090715/job/144106518287) | [15697973365 — phase4-application-npm](https://github.com/gorazana/ui-react/actions/runs/47064090715/artifacts/15697973365), 248,376 bytes |
| pnpm | [144106518497 — failure](https://github.com/gorazana/ui-react/actions/runs/47064090715/job/144106518497) | [15698347976 — phase4-application-pnpm](https://github.com/gorazana/ui-react/actions/runs/47064090715/artifacts/15698347976), 249,378 bytes |

Hashes below are SHA-256 of the original downloaded ZIP bytes or unmodified ZIP
member bytes. `summary.json` is the lifecycle summary;
`installed/summary.json` is the browser summary. Both original summaries also
matched the separately extracted inspection copies byte for byte.

| Evidence | npm SHA-256 | pnpm SHA-256 |
| --- | --- | --- |
| ZIP | `23169db2648166a909e5d8210b2aeff281f237ad15725f2ca2f5c5112ae7fc7f` | `ff695c2c577f18662fa6ab5cfdd411f509ca16e58e5196a318be0aa8f8d9fe4b` |
| `summary.json` | `1b0fdce4cdbcd7595ee4c328ef3ae6adc45aba23fc1f3d0ae2a8a6f5890b35e6` | `b027d55de2b1856dcbc9037153f7428e3797551ff38d8695aea6edf4b59bfdb6` |
| `installed/summary.json` | `e343d23aadef9ac062d93157d0fe5482589aa660ba5cb3e867a15cd4ec9d8444` | `8fa0e195dfbd9e23a575800a40656c8634afbfcb1312951648beeceb19c022da` |
| `installed/desktop-light-initial-axe.json` | `79bdc90a4070bd0dc467c6c3e67984a405d5040811d16e2a4d4a5e785456eb70` | `79bdc90a4070bd0dc467c6c3e67984a405d5040811d16e2a4d4a5e785456eb70` |

The compact JSON also records screenshot hashes and the artifact service's
creation/expiry metadata. Large archives, repeated historical files, session
state, credentials and form HTML are excluded from this record.

## Related verification has a separate scope

In the [standard verification run 47064090764](https://github.com/gorazana/ui-react/actions/runs/47064090764),
[installation passed](https://github.com/gorazana/ui-react/actions/runs/47064090764/job/144106518482)
and [renderers passed 72 tests](https://github.com/gorazana/ui-react/actions/runs/47064090764/job/144106518872).
The renderer distribution's initial-list closure measured 172,355 gzip bytes
against a limit of 180,000. That budget record has `networkVerified: false` and
does not establish a measurement for the installed application in this baseline.

The [kit job failed](https://github.com/gorazana/ui-react/actions/runs/47064090764/job/144106518904)
when npm 10 lifecycle output contaminated the `npm pack` JSON parsed by the
package verifier. Its later gallery CSP/axe steps were skipped.
The verification-only correction
[`4924197defe3b3a11e6e986883567cbc233d5eb5`](https://github.com/gorazana/ui-react/commit/4924197defe3b3a11e6e986883567cbc233d5eb5)
changes only `scripts/verify-package.mjs`. The subsequent
[standard run 47064967719](https://github.com/gorazana/ui-react/actions/runs/47064967719)
completed with all three jobs passing:

| Follow-up job | Observed result |
| --- | --- |
| [Kit 144109504074](https://github.com/gorazana/ui-react/actions/runs/47064967719/job/144109504074) | 869 unit tests in 109 files; 360 browser tests; real 355-file packed consumer with strict ES2020 and SSR checks. |
| [Renderers 144109503662](https://github.com/gorazana/ui-react/actions/runs/47064967719/job/144109503662) | 72 browser tests; initial-list distribution closure 172,355 gzip bytes against 180,000, with `networkVerified: false`. |
| [Installation 144109504129](https://github.com/gorazana/ui-react/actions/runs/47064967719/job/144109504129) | Typed Go catalogue/contract drift, published fixture, and public Git package composition checks. |

This follow-up establishes standard verification at the correction commit. It
does not replace either failed Core v0.7.0 application run or establish new
application acceptance.

## Release dependency

The Core title correction in [PR #47](https://github.com/gorazana/core/pull/47),
commit [`d9fe9c16c63d8e631ef162d18c5f299498b943e8`](https://github.com/gorazana/core/commit/d9fe9c16c63d8e631ef162d18c5f299498b943e8),
was merged as
[`09d9f1d0ae306d198fc4bc6da537304e6d071a8d`](https://github.com/gorazana/core/commit/09d9f1d0ae306d198fc4bc6da537304e6d071a8d).
It is not part of the tested Core v0.7.0 commit.

A stable Core 0.x publication must contain the title correction and the intended
exact UI kit pin. Fresh npm and pnpm runs must then complete the normal public
CLI lifecycle and all application gates against that release before UI v0.1.0
can proceed. The exact Go/Goravel and Node/React/Inertia requirements continue to
apply. No force operation or v1 release is part of this lane. A later correction,
local proof or successful run must not overwrite this Core v0.7.0 failure.
