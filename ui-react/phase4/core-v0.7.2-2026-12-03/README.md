# A4 Phase 4 — Core v0.7.2 and UI v0.1.0 release evidence

**Candidate and resulting main: PASS. UI v0.1.0 Git tag: PUBLISHED.**
All five automatic post-tag jobs are now **PASS**; their separate evidence is retained in [tag-verification.json](tag-verification.json).
This record separates the exact candidate, its resulting main commit, and the
UI tag handoff. It preserves the earlier
[Core v0.7.0 title failure](../core-v0.7.0-2026-12-03/README.md) and
[Core v0.7.1 original failure and corrected old-kit pass](../core-v0.7.1-2026-12-03/README.md).
Those historical results retain their original scope.

The permanent
[Core v0.7.2 release gate](https://github.com/gorazana/records/blob/aa5292be90aeed189e3923b986267a4cccb02624/core/releases/v0.7.2-2026-12-03/README.md)
establishes its exact-main 17-job gate and immutable public release origin.
The [Core tag follow-up](../../../core/releases/v0.7.2-2026-12-03/README.md#post-tag-verification)
records all 18 later verification and anonymous actual-tag installation proofs.

## Evidence stages

| Stage | Exact source | Evidence and result |
| --- | --- | --- |
| Candidate | [`3b2822e2716807c0d27da1b8d8dee7fccc7ab9e1`](https://github.com/gorazana/ui-react/commit/3b2822e2716807c0d27da1b8d8dee7fccc7ab9e1) | [candidate.json](candidate.json): standard push, standard PR and both application managers PASS. |
| Resulting main | [`5db838be3d68dee3cf6bb63d7ed4d39785677100`](https://github.com/gorazana/ui-react/commit/5db838be3d68dee3cf6bb63d7ed4d39785677100) | [main.json](main.json): all three standard jobs and both application managers PASS. |
| Initial UI release | [v0.1.0](https://github.com/gorazana/ui-react/tree/v0.1.0), exact resulting main | [release.json](release.json): immutable tag and public Go origin verified; all five post-tag jobs PASS. |

Candidate and resulting main share tree
`ad729064e795faa3b1a200c60b3112d3edc583ea`. Tree equality is not substituted
for the separately required main runs. The tag target equals that verified
main commit. Its automatic workflow results are recorded separately below.

## Released application identities

| Component | Actual installed identity |
| --- | --- |
| Core | [v0.7.2](https://github.com/gorazana/core/tree/v0.7.2), `c3fd50a3f501c1532a0b109e79135748fc35e06b` |
| React kit and described fixture | `b216d7202cede706406aff8d38e17519a9f546e6`, kit build 0.2.0 |
| Defender | v0.4.0, `ee7fd4801c8220f0bc3a3950e38c9cf1e29f0e8b` |
| Go / Goravel | go1.26.11 / v1.18.0 |
| Node / React / Inertia | v22.23.5 / 19.3.1 / 3.11.0 |
| Package managers | npm 10.9.9 and pnpm 10.11.0 |

The application runs exercise the released Core's selected kit and fixture.
The standard jobs verify their own source checkout and public Git installation.
The evidence records both identities explicitly. All resolved application
modules use their public origins, with zero module replacements. Embedded and
installed manifests match SHA-256
`ae155f5df68f4fe175c6a4e3fbcc68c83c25e31f77fa0a9d6e029ddd6a47d95f`.

## Candidate and resulting-main gates

| Workflow | Run | Actual result |
| --- | --- | --- |
| Standard push | [47082424885](https://github.com/gorazana/ui-react/actions/runs/47082424885) | Kit, renderers and installation PASS at exact candidate. |
| Standard PR | [47082438283](https://github.com/gorazana/ui-react/actions/runs/47082438283) | All three PASS. Kit/renderers use synthetic merge `568200676288fe864afbffbec42b21f436551cec`, whose tree equals the candidate; installation uses the published candidate head. |
| Application push | [47082424867](https://github.com/gorazana/ui-react/actions/runs/47082424867) | npm and pnpm complete the released-pair lifecycle. |
| Main standard push | [47085892378](https://github.com/gorazana/ui-react/actions/runs/47085892378) | Kit, renderers and installation PASS at exact resulting main. |
| Main application push | [47085892424](https://github.com/gorazana/ui-react/actions/runs/47085892424) | npm and pnpm independently repeat the complete released-pair lifecycle at exact resulting main. |

Each standard run passes **869 unit tests in 109 files**, **360 gallery browser
tests**, and **72 renderer browser tests**. The real packed consumer has
**355 files / 681,718 bytes** and passes strict ES2020 and SSR checks. The
renderer initial-list distribution closure is **172,355 gzip bytes** against
**180,000**, with `networkVerified: false`; this is not an installed-application
network-byte measurement.

Installation passes root Go tests, vet, generated contract drift, the published
Go fixture, and public Git composition from a fresh npm cache. It verifies
13 pages, 40 renderer types, seven lazy workspace chunks, and exact Go 1.26.11.
Each small installation ZIP and all four members were rehashed. Kit and
renderer archive digests are retained from GitHub metadata and are marked as
not independently rehashed.

## Observed application coverage

For each manager in both candidate and main, all **38 npm commands** or **41 pnpm commands**
exit zero. The normal lifecycle covers existing-app selection, new UI app,
Defender and fixture addition, fixture removal, production build, and a fresh
server after removal. Repeated UI selection preserves **548 / 548 / 882 / 872
files** across the four stages.

| Check | Result per manager |
| --- | --- |
| Viewport and theme matrix | Desktop light/dark and phone light/dark PASS. |
| Installed captures | Initial, page 2, search and empty states in each scenario: 16 captures. |
| Interactive data | 16 responses return 200 with stable schema references and the expected rows, query and pagination. Page 2 returns Sasha; Operations returns Flora/Sasha; unmatched search returns no rows; reset returns Flora/Idris. |
| Schema and explicit API | Four initial schema responses and four additional authorized API responses return 200. |
| Titles | All 16 live titles equal `Described fixture records · Starter`, match the server title and have exactly one title element. |
| Authentication | Normal login returns 303 to `/dashboard`; anonymous page, data and schema each return 403. |
| Layout and browser problems | No horizontal overflow; page, console, HTTP and CSP problem arrays are empty, with the strict CSP retained. |
| Removal and restart | All four fresh-server scenarios return page/data/schema 404: 12 expected 404 checks. Defender remains installed and the removed fixture is absent. |
| Screenshots and axe | 20 screenshots: 16 installed and four removed. The 16 installed axe scans report zero violations. |

The JSON retains every application archive member's byte length and SHA-256,
including lifecycle/browser summaries, screenshots and axe evidence. The
candidate and main each have 81 npm members and 84 pnpm members; all **330
members across four application ZIPs** were independently verified from the
original archive bytes. Archive payloads, credentials,
session state and server fixtures are not copied into this repository.

## Application archive identities

The artifact names are `phase4-application-npm` and `phase4-application-pnpm`.
All four ZIP digests below match independently downloaded bytes. The JSON
records retain job links, summary hashes, every member hash and expiry dates.

| Stage / manager | Artifact | ZIP bytes | ZIP SHA-256 |
| --- | --- | ---: | --- |
| Candidate npm | [15708730419](https://github.com/gorazana/ui-react/actions/runs/47082424867/artifacts/15708730419) | 1,144,933 | `21ee8794d201cfb3369065d4ecdefb9fcde1c1b83a0f1c1d5dc9b58a66e643a4` |
| Candidate pnpm | [15707858700](https://github.com/gorazana/ui-react/actions/runs/47082424867/artifacts/15707858700) | 1,135,838 | `e77947345ff6c970ef520b866a83b50fecb2340f23f4b958e35bb01b0fcfffca` |
| Main npm | [15709821909](https://github.com/gorazana/ui-react/actions/runs/47085892424/artifacts/15709821909) | 1,135,522 | `49ff2742b66a0fef30587b5c55500ff92cdc11f036a6ebb96bc05a9d8e22b85b` |
| Main pnpm | [15710026127](https://github.com/gorazana/ui-react/actions/runs/47085892424/artifacts/15710026127) | 1,135,119 | `9cef10f6d68237ea32bf377d03c850b971cfa262a83490b8cd89fc8a2540af53` |

## Accessibility limits

Each manager records **16 color-contrast incomplete rule records / 18 node
occurrences** alongside zero axe violations: the gradient heading appears in
all 16 scans, and two single-digit page controls appear in the desktop-dark
initial and page-2 scans. These automated checks remain unresolved and do not
establish full manual contrast certification. Removed-page captures add no axe
scans. Title observations cover the committed described-fixture states only.

## Initial UI publication and post-tag follow-up

The exact candidate and resulting main completed all five required jobs each,
and the additional PR standard run is also green. The release owner's guarded
creation checked both main runs and all five successful jobs, confirmed main
still equalled `5db838be3d68dee3cf6bb63d7ed4d39785677100`, and confirmed the tag
was absent immediately before creation. The command completed successfully;
an independent GitHub ref read confirms `refs/tags/v0.1.0` directly targets
that commit. No existing tag was moved.

Exact Go 1.26.11 successfully downloads the public
`github.com/gorazana/ui-react@v0.1.0` module. Its origin records the same Git
hash and `refs/tags/v0.1.0`, with checksum
`h1:n9Yo3kigmHTLWXyKass8HgwNUqKSc0CKnB9eG7t6yrY=` and go.mod checksum
`h1:7IdQrR3WRDAHwlEcX94VaYDJpv56K3I/oJeKbU4XUY0=`. The safe origin fields
are retained in [release.json](release.json). The repository release tag is
v0.1.0; the accepted embedded kit build remains 0.2.0.

The [initial publication snapshot](https://github.com/gorazana/records/blob/1bf8be5310d9fcfe929c002add18f389ed85dba0/ui-react/phase4/core-v0.7.2-2026-12-03/release.json)
recorded both automatic tag workflows as **PENDING** on 3 December 2026 at
10:46:59 UTC. Their completed results are recorded below as a later follow-up.
The earlier candidate/main gates and historical application results retain
their original scope.

## Completed UI v0.1.0 tag verification

**PASS: all five actual tag-push jobs, with zero failed or skipped jobs.**
Both runs use push/v0.1.0, attempt 1, exact commit
`5db838be3d68dee3cf6bb63d7ed4d39785677100` and tree
`ad729064e795faa3b1a200c60b3112d3edc583ea`. Their results are freshly observed;
the earlier main passes are not substituted for them.

| Tag workflow | Run | Result | Completed UTC |
| --- | --- | --- | --- |
| Standard | [47089181078](https://github.com/gorazana/ui-react/actions/runs/47089181078) | 3 of 3 PASS | 2026-12-03T10:55:41Z |
| Application | [47089181231](https://github.com/gorazana/ui-react/actions/runs/47089181231) | 2 of 2 PASS | 2026-12-03T10:58:12Z |

The standard run passes 869 unit tests in 109 files, 360 gallery browser cases,
72 renderer browser cases, and the real 355-file / 681,718-byte packed consumer
with strict ES2020 and SSR. The measured distribution budget remains 172,355
gzip bytes against 180,000, with `networkVerified: false`.

The installation job passes root Go tests, vet, contract drift, the published
fixture, and anonymous public Git installation with a fresh npm cache, Vite
and Go compilation, and seven lazy workspace chunks. All three checkout logs
identify the exact tagged source.

### Actual fixture version and explicit public tag origin

The tag-run fixture is fetched by exact commit SHA and reports
`v0.0.0-20261203102521-5db838be3d68`, with checksum
`h1:jOofbitF2ngSF0PLrwHWBQZjA6dpjKAMkqYbS4m4mmI=`. That observed
pseudo-version is preserved. It is not described as an installation selecting
the semantic tag.

The separate exact-Go 1.26.11 public download explicitly resolves **Version
v0.1.0**, **Origin.Ref refs/tags/v0.1.0**, and **Origin.Hash
5db838be3d68dee3cf6bb63d7ed4d39785677100**, with the public tag checksum recorded
in the publication section. The JSON retains both forms of evidence and their
different module checksums.

### Fresh tag application proof

The tag application source uses released Core v0.7.2 and its selected b216
kit/fixture, build 0.2.0. npm's 38 commands and pnpm's 41 commands all exit zero.
For each manager, all four viewport/theme scenarios pass, with 16 captures,
16 interactive query responses returning 200, four schema responses returning
200, and four additional authorized API responses returning 200. All 16 titles
match the server title with exactly one title element. Page, console, HTTP and
CSP problem arrays are empty.

The four unchanged UI selections cover 548 / 548 / 882 / 872 files per manager.
Normal removal and rebuild followed by a fresh server produce all 12 expected
page/data/schema 404 results; Defender remains installed. Each lane includes
20 screenshots and 16 installed axe scans. Axe records zero violations and
16 incomplete color-contrast records / 18 node occurrences per manager. The
manual contrast qualification above continues to apply.

| Manager | Job | Artifact | ZIP bytes | Independently verified ZIP SHA-256 |
| --- | --- | --- | ---: | --- |
| npm | [144193254200](https://github.com/gorazana/ui-react/actions/runs/47089181231/job/144193254200) | [15710069365](https://github.com/gorazana/ui-react/actions/runs/47089181231/artifacts/15710069365) | 1,134,321 | `c4bf6068192bc315ac9b45ac63ab217ad8ccd812e14268ad6b2f9930f6cdeb4b` |
| pnpm | [144193254680](https://github.com/gorazana/ui-react/actions/runs/47089181231/job/144193254680) | [15711725052](https://github.com/gorazana/ui-react/actions/runs/47089181231/artifacts/15711725052) | 1,140,602 | `46c2587896ef173d81221cbefa4d3df3f1c68a37d0ab58bb8f63c27b534811cc` |

All 81 npm and 84 pnpm application members were independently checked against
the original ZIP bytes. The small installation ZIP and its four members were
also rehashed. Kit and renderer ZIP digests are GitHub metadata only, clearly
marked as such. [tag-verification.json](tag-verification.json) retains every
application member hash, lifecycle/browser summary hash, idempotency snapshot,
title/query/removal counts, exact identities, job links and artifact expiry.
