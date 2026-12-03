# A4 Phase 4 — Core v0.7.1 application acceptance

**Corrected rerun: PASS for npm and pnpm, 3 December 2026.** Both managers
complete the committed application lifecycle against released Core v0.7.1 and
its actual selected kit `721d35bad219275f3689dadbcb191befec805d87`. The original
phone-locator failure remains **FAIL** in its own record. This result does not
establish acceptance of the newer `b216d7202cede706406aff8d38e17519a9f546e6`
kit or complete UI v0.1.0 release.

The [original failure evidence](first-run.json) and
[corrected rerun evidence](rerun.json) preserve each run's exact identities,
artifact references, coverage and byte hashes separately. All four original
ZIPs and all **269 members** were verified against the extracted evidence,
without executing archive contents. The
[earlier v0.7.0 failure](../core-v0.7.0-2026-12-03/README.md) also remains a
separate historical result.

## Exact source and scope

| Run | Acceptance source | Result |
| --- | --- | --- |
| [Original 47072725656](https://github.com/gorazana/ui-react/actions/runs/47072725656) | [`9bdd2fa78a635f294636cd1be70d895de8e2b707`](https://github.com/gorazana/ui-react/commit/9bdd2fa78a635f294636cd1be70d895de8e2b707), tree `303e069de0a8bd9e28c875eae201a552264d1520` | Both managers FAIL at phone-light Page 2. |
| [Corrected 47074632183](https://github.com/gorazana/ui-react/actions/runs/47074632183) | [`37a5d5e342052a3ed4c362a85b0df598bb270528`](https://github.com/gorazana/ui-react/commit/37a5d5e342052a3ed4c362a85b0df598bb270528), tree `e5b80682e6a91227b87bae87b1bffe4cbe94eb9f` | Both managers PASS the complete lifecycle. |

| Component | Actual identity in both lanes |
| --- | --- |
| Core | [v0.7.1](https://github.com/gorazana/core/tree/v0.7.1), `09d9f1d0ae306d198fc4bc6da537304e6d071a8d` |
| React kit and described fixture | `721d35bad219275f3689dadbcb191befec805d87`, build 0.2.0 |
| Defender | v0.4.0, `ee7fd4801c8220f0bc3a3950e38c9cf1e29f0e8b` |
| Go / Goravel | go1.26.11 / v1.18.0 |
| Node / React / Inertia | v22.23.5 / 19.3.1 / 3.11.0 |
| Package managers | npm 10.9.9 and pnpm 10.11.0 |

The installed npm/Go/fixture revisions match the public origins. Both apps
have zero module replacements. The acceptance source is distinct from the
older kit that this released CLI actually selects.

## Original run: preserved failure boundary

In the original run, each manager completes desktop light and desktop dark: initial, page 2,
search, and empty captures; four real data queries per desktop scenario;
and the explicit authorized API request returning 200. Phone light passes
its initial capture, then fails the Page 2 interaction.

Across **nine captured states and nine full axe scans per manager**, the
browser has exactly one title, `Described fixture records · Starter`, matching
the server title. All captured axe violation lists are empty. Browser, console,
HTTP and CSP problem arrays are empty. Normal login returns 303 to `/dashboard`;
anonymous page, data and schema requests each return 403. The three unchanged
UI-selection snapshots cover **548 / 548 / 882 files**.

The screenshots show a usable Next control and unchanged Flora/Idris first-page
rows at the failure. The acceptance script always selects the numbered
`Page 2` button, but the kit's responsive CSS intentionally hides numbered
pager buttons below 44rem. This is a harness action defect. The source evidence
is [the exact browser action](https://github.com/gorazana/ui-react/blob/9bdd2fa78a635f294636cd1be70d895de8e2b707/scripts/phase4/browser.mjs),
[the installed pagination component](https://github.com/gorazana/ui-react/blob/721d35bad219275f3689dadbcb191befec805d87/src/components/Pagination/Pagination.tsx),
and [the installed responsive CSS](https://github.com/gorazana/ui-react/blob/721d35bad219275f3689dadbcb191befec805d87/src/styles/data.css).

Remaining phone-light states, phone dark, normal removal, the fourth idempotency
check, post-removal build, and fresh-server page/data/schema 404 checks are
**NOT REACHED** in this run.

## Original failure artifacts

| Manager | Job | Artifact | ZIP bytes | ZIP SHA-256 |
| --- | --- | --- | ---: | --- |
| npm | [144135992427](https://github.com/gorazana/ui-react/actions/runs/47072725656/job/144135992427) | [15702682015](https://github.com/gorazana/ui-react/actions/runs/47072725656/artifacts/15702682015) | 597,024 | `a18d696eac534ae3f45ccd7a85c785e9fa87bf688f6e67f271b605b6389f4715` |
| pnpm | [144135992818](https://github.com/gorazana/ui-react/actions/runs/47072725656/job/144135992818) | [15703226112](https://github.com/gorazana/ui-react/actions/runs/47072725656/artifacts/15703226112) | 597,974 | `9fe9cfae729f2bd2a4e39b6391238cc2ed289c08701be4d57646ffffa436c3cb` |

Artifact names are `phase4-application-npm` and `phase4-application-pnpm`.
The original compact record retains every member hash, including summaries,
screenshots and axe findings, plus artifact expiry dates. The npm archive has
51 members and pnpm has 53.

## Corrected rerun: complete observed coverage

The [correction commit](https://github.com/gorazana/ui-react/commit/37a5d5e342052a3ed4c362a85b0df598bb270528)
selects the visible Next button inside the Record pagination landmark. The
exact Page 2 URL, status, schema, query, pagination and Sasha-row checks remain.
No runtime change, forced click, skipped assertion or timeout increase is used.
The successful hosted rerun supports the harness diagnosis while preserving the
original failed result.

All **38 npm commands** and **41 pnpm commands** exit zero. Normal CLI creation,
UI selection, Defender and fixture installation, fixture removal, and production
build after removal complete. Repeated UI selection preserves snapshots of
**548 / 548 / 882 / 872 files** for the existing app, new app, installed fixture,
and removed fixture, respectively. No force flag or module replacement is used.

| Check | Corrected result per manager |
| --- | --- |
| Installed browser matrix | Desktop light, desktop dark, phone light and phone dark all PASS. Each has initial, page-2, search and empty captures: **16 captured states**. |
| Live data queries | Four per scenario, all 200: Page 2 returns Sasha; Operations returns Flora/Sasha; unmatched search returns no rows; reset returns Flora/Idris. **16 interactive queries**, with matching schema references and expected query/pagination data. |
| Explicit authorized API | **Four 200 checks**, one per scenario, in addition to interactive queries. |
| Schema | All four initial schema responses return 200 with the expected page and reference. |
| Titles | All **16 live document titles** match the server title `Described fixture records · Starter`, with exactly one title element in every capture. |
| Layout and browser problems | No horizontal overflow in any captured state. Page, console, HTTP and CSP problem arrays are empty, including both login passes. |
| Authentication | Ordinary login returns 303 to `/dashboard`; anonymous page, data and schema requests each return 403. |
| Removal and restart | After normal fixture removal and build, a fresh server passes all four viewport/theme scenarios. Each returns **page 404 / data 404 / schema 404**: **12 expected 404 checks**. Defender remains installed; the fixture is absent from resolved modules. |
| Screenshots | **20**: 16 installed states and four removed-page captures. |

The embedded and installed manifest hashes agree throughout both lanes:
`ae155f5df68f4fe175c6a4e3fbcc68c83c25e31f77fa0a9d6e029ddd6a47d95f`.
The JSON records retain the enforced CSP and exact public dependency origins.

## Corrected rerun artifacts

| Manager | Job | Artifact | ZIP bytes | ZIP SHA-256 |
| --- | --- | --- | ---: | --- |
| npm | [144142546105](https://github.com/gorazana/ui-react/actions/runs/47074632183/job/144142546105) | [15704044235](https://github.com/gorazana/ui-react/actions/runs/47074632183/artifacts/15704044235) | 1,137,541 | `95924863175beb8a3b2ff8eed44b012cc364cd2cf1ef91d60d945daf1622e102` |
| pnpm | [144142545568](https://github.com/gorazana/ui-react/actions/runs/47074632183/job/144142545568) | [15703699600](https://github.com/gorazana/ui-react/actions/runs/47074632183/artifacts/15703699600) | 1,135,346 | `44584666792b11596f8a9477ac84f8457ecf7805f72fde0152e10083386d02c0` |

Artifact names remain `phase4-application-npm` and `phase4-application-pnpm`.
All **81 npm members** and **84 pnpm members** match the extracted bytes. Their
individual SHA-256 values are retained in [rerun.json](rerun.json), including
all axe and screenshot evidence. The summary hashes are:

| Summary | npm SHA-256 | pnpm SHA-256 |
| --- | --- | --- |
| Lifecycle | `87bbb9ae792f3f1da26b755df163a3dbfb54904399cac5a5ebb3a24e179554ab` | `4b0430272d3e8cad305af0d96f718901e790fc76793a88f1c1a996ce98e8259f` |
| Installed browser | `599f3a55540118e19802a95bca96d99df65f41f8c304582b0ed5d14d6a773f0a` | `ef201cc9f12b6e4cb08268950cad6c1300b2189f7008c0bf9090fa17886172bd` |
| Removed browser | `364dab021278b6541cab82290ce1dfc97fdd74006d04a9feea688701207d4fe6` | `93d301f9e63ef81caa7131c290757436f1b56eb07c42188b954df94af6d28be8` |

The repository records contain facts and hashes, with no archive payloads,
session state, credentials, form HTML or server-fixture contents.

## Accessibility coverage and limits

The original run has **nine axe scans, zero violations, nine color-contrast
incomplete rule records and eleven node occurrences per manager**. The corrected
rerun has **16 scans, zero violations, 16 incomplete records and 18 node
occurrences per manager**. The rerun's incomplete findings comprise the gradient
heading in all 16 scans plus two single-digit page-control findings in desktop
dark initial and page-2 states.

These automated contrast checks remain unresolved; neither run establishes a
completed manual contrast review. The four removed-page captures add no axe
scans. The title observations cover the committed described-fixture states;
extra navigation, denied/unknown-schema titles, drawers and i18n are outside
this run's evidence.

## Separate standard verification

The [original standard run 47072725851](https://github.com/gorazana/ui-react/actions/runs/47072725851)
passes all three jobs, separately from its failed application run. The corrected
[standard run 47074632209](https://github.com/gorazana/ui-react/actions/runs/47074632209)
also passes all three jobs at source `37a5d5e342052a3ed4c362a85b0df598bb270528`:

| Corrected standard job | Observed result |
| --- | --- |
| [Kit 144142545879](https://github.com/gorazana/ui-react/actions/runs/47074632209/job/144142545879) | 869 unit tests in 109 files; 360 gallery browser tests; real 355-file packed consumer with strict ES2020 and SSR checks. |
| [Renderers 144142546237](https://github.com/gorazana/ui-react/actions/runs/47074632209/job/144142546237) | 72 browser tests and budgets; initial-list distribution closure 172,355 gzip bytes against 180,000, with `networkVerified: false`. |
| [Installation 144142545418](https://github.com/gorazana/ui-react/actions/runs/47074632209/job/144142545418) | Typed Go catalogue/contract drift, published fixture and public Git composition; 13 pages and 40 renderer types. |

The distribution budget is a separate measurement; it does not establish the
installed application's network byte total.

## Remaining release dependency

This accepted pair is **Core v0.7.1 / kit721**. Candidate kit
[`b216d7202cede706406aff8d38e17519a9f546e6`](https://github.com/gorazana/ui-react/commit/b216d7202cede706406aff8d38e17519a9f546e6)
still requires the full Core gate, the intended exact pin in planned Core
v0.7.2, and fresh complete npm/pnpm application acceptance against that released
pair before UI v0.1.0. The exact Go/Goravel and Node/React/Inertia requirements
continue to apply. No force operation or v1 release is established by this
record.
