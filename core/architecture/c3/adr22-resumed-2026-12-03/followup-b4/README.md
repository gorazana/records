# Published B4 follow-up — 3 December 2026

## Published source and outcome

Core [PR109](https://github.com/gorazana/core/pull/109) now publishes **`7f4657b2502af2738e9d89d6eb8cc1d97db68c37`**, tree **`32c738e09a889947b914ee7bb13eae79428cf053`**. It exactly matches authored final source `cc03d47bc671dd80a8cc7a4b99c49e6634c40e58` and fetched local integration `c8c87a6330fc278c1a2fdd66bd31fd71aad870c4`. The expected prior published head was `9fcff66b8132f3c38b571607d58063010ff16e46`. Publication was a normal reference update. Six newly added B4 heads are direct merge parents, as listed in checkpoint.json; PR118 head `27746849ee7cda01c44425fbad6880f66e27a43c` is retained through PR123 ancestry.

**Focused checks pass; complete step-5 and v0.8.0 acceptance remain held.** The full local composition run finished with 6,342 passing test/subtest events and the same three held package failures. This source has not been tagged or released. The preceding checkpoints and their results remain preserved in the parent record.

## Newly integrated published work

The last C3 freshness check found these published B4 changes after the preceding resumed checkpoint. The composition was refreshed to include them before this handoff.

| PR | Published head integrated | Result |
| --- | --- | --- |
| [113](https://github.com/gorazana/core/pull/113) | `1badc08a5930c8e8062b924f263ec31d692d6ba7` | Stronger demo/seed execution fixtures; preserve C3's application injection. |
| [116](https://github.com/gorazana/core/pull/116) | `f1f4148eb12f50e753489b64451bef59307f1e52` | Current target configuration test formatting. |
| [118](https://github.com/gorazana/core/pull/118) | `27746849ee7cda01c44425fbad6880f66e27a43c` | Current application-bound Help actor fixture. |
| [120](https://github.com/gorazana/core/pull/120) | `9d7bc47695c236c97adfe53c973c8f3ebd1c67ce` | Approved trimmed Unicode Length contract and boundary/privacy tests; preserve stored values and trimmed label reads. |
| [121](https://github.com/gorazana/core/pull/121) | `6781c7401785d7da6e0c3c25b03e9e8629e10c93` | Approved StorePurges contract, programmable fake/shared suite and empty-owner SQL guards; preserve C3's exact-name and namespace tests. |
| [122](https://github.com/gorazana/core/pull/122) | `2ea471791b01b4ec4430e8be59da59064558136c` | Runtime readers fail closed after rejected late registry contributions, without crossing application boundaries. |
| [123](https://github.com/gorazana/core/pull/123) | `5e793807ad0a3ccc7f9cab20e95347fc2c8e307b` | Authorized Help article endpoint and Markdown response with request-time Gate/Before checks, locale selection and `Cache-Control: no-store`. |

C3 then generated the actual Core route helper and corrected the existing Help client to consume the endpoint. The semantic key is `core.help.article`; the URL is `GET /api/help/articles/{key}`. The response contains exactly `key`, `title`, `html` and `toc`. The former route lookup prevented the request, and the old panel threw when a valid response omitted `guides`. Both failures were reproduced before the correction. The panel now retains its existing safe HTML/TOC renderer while consuming the four-field contract. The article type was checked against real tygo output. Release guidance, Breaking entries and migration records describe the current contract.

The broader checklist, guide, progress, feedback, optional HTML article page and authorized-only Help link workflows remain A4 integration work. This checkpoint establishes the article request/response consumer, not complete frontend cutover.

## Verification and source limits

All Go commands use Go **1.26.11**, Goravel **1.18.0**, Wails **3.0.0** and the existing constrained build settings. The client run uses Node **22.23.5** and the real locked dependencies. Staticcheck is **2026.2.2 (0.8.2)** where invoked.

| Check | Exact source | Observed result and evidence |
| --- | --- | --- |
| Hosted complete Go suite with race | Published `7f4657b`, exact matching PR merge `e52c5cc` | **Exit 1:** 6,342 pass events, five skips and one failing `TestCore`; failed packages are testbench, CLI and architecture. [Hosted Go job log](hosted/144630586385.log.gz), [summary](hosted/summary.json). |
| Complete uncached Go repository run | `34e3f40f42803adec7f1439c3990be974dd7d408` | **Exit 1:** 6,342 pass events (1,878 top-level plus 4,464 subtests), five environment-gated skips and one failing `TestCore`. 79 packages pass, 20 have no tests, and three fail. [Complete logs and summary](complete-composition/summary.json). |
| Final formatting delta | `cc03d47bc671dd80a8cc7a4b99c49e6634c40e58` | Four controller files changed only by gofmt; every changed Go file is formatted. Complete controller package rerun with race: **82 passes, zero failures/skips**. [Receipt](formatted-help/receipt.json). |
| Settings, purge and preserved C3 consumers | `67a3c96f9a18f7675d6a99580a1480371716b6e5` | **732 race pass events**, eight passing packages, two helper packages without tests and one existing real-PostgreSQL skip; vet and staticcheck pass. Formatting-only fake child `31493c6` repeats its 14 events under race. [Provenance](r27/provenance.json), [counts](r27/race.summary.json). |
| Late registry and Help backend | `8b8fccc56a9ad93fb0ff8a50d3ce96cd63934bc8` | **957 race pass events** across six packages, zero failures/skips; original vet/staticcheck sequence exits zero. Complete raw race log and separately labeled terminal receipts are in [observation evidence](observation/README.md). |
| Generated route | `3c058b7b8c9457b80534581c1f9ad7f50f6c549d` | Real generated Core-only host runs the route generator and check; committed helper matches. The configured React host also publishes its conditional UI schema route, which is not added to the canonical Core-only map. [Route proof](observation/README.md#generated-route-proof). |
| Help component suite | `9d54f4af1d5d087021761c91be6f4b4b4939357f` | **100 tests in seven files pass**, including safe rendering and scoped heading links. Exact tested client/configuration/lock bytes match the composed tree. Both failing controls and tygo evidence are retained in [Help receipt](help-and-g2/README.md). |
| Bounded G2 comparison | Clean `34e3f40` | **489 published changes against main; 394 against the PR base; zero missing migration records**, with 100 of 102 current packages typed. The held testbench and dependent CLI are excluded on both comparison sides. [Commands, counts and exclusions](help-and-g2/README.md#bounded-g2). |

The full run precedes only the explicitly named formatting delta. It has complete stdout/stderr, start/end times, command/environment metadata and clean before/after source status. Its three failures are `github.com/gorazana/core/testbench`, its dependent `cmd/gorazana`, and `testing/archtest`. `TestCore` refuses package loading because the held automatic fixture projection still references removed schema-1 carriers. No unrelated test failure appeared, and no loader failure was baselined away.

The five test skips are three opt-in PostgreSQL gates, the scaffold's external two-tenant application fixture, and the setup wizard's external application fixture. None counts as a real-engine or end-to-end pass. Package-level `skip` events for 20 packages mean there are no test files, and are distinct from these five skipped tests.

The bounded G2 result does not establish complete G1/G2/G4, API or surface acceptance. The rules, budgets and failure gates have not been relaxed to obtain these results.

### Hosted current-source checks

Hosted merge `e52c5cc058a3ce8ea1aa1f634bd6d3d3d47a3289` has the exact published tree `32c738e09a889947b914ee7bb13eae79428cf053`; [the source comparison is retained](hosted/hosted-source.json).

The current runs are [Core47211722568](https://github.com/gorazana/core/actions/runs/47211722568) and [CLI47211722308](https://github.com/gorazana/core/actions/runs/47211722308). **Both workflows completed with failure.** The complete hosted Go job confirms `GO_TEST_SUMMARY={"fail":1,"pass":6342,"skip":5}` on the exact published tree; its only failing packages are testbench, CLI and architecture. Core's separate architecture, staticcheck, vulnerability-loader and Linux acceptance jobs, plus the npm/pnpm and native CLI jobs, fail on the same held testbench compiler errors. Full logs for all twelve completed failing jobs are retained under `hosted/`. No additional error was found in their error annotations. The UI contract job passes; Windows and CLI acceptance jobs are skipped. This is not a hosted complete-suite or release pass.

## Remaining decisions and acceptance gates

The binding implementation preamble requires unresolved design cases to be recorded and held while other work continues. The original questions remain:

1. **Automatic stand-in authority:** [Core85 comment7387901696](https://github.com/gorazana/core/pull/85#issuecomment-7387901696) asks where automatic permission and tenant-route stand-ins obtain authority after the removed manifest fields. This still blocks testbench, CLI compilation and complete architecture loading.
2. **Historical physical table names:** [Core54 comment7388359090](https://github.com/gorazana/core/pull/54#issuecomment-7388359090) asks whether existing published names are retained or migrated to strict owner prefixes. The companion storage acceptance remains held.

The two newer **R19 configuration boundary questions** in [B4's handoff](https://github.com/gorazana/core/pull/54#issuecomment-7392109815) were checked against current C3 implementation. Neither has an existing production path that closes it:

- Passive Tenancy inspection has no approved producer/caller that prepares `tenancy.shared_connection`, `tenancy.servers` and `database.connections.tsrv_<key>` before the no-boot inspection path.
- Defender may contribute its permitted named guards, but no current application-owned installation path supplies the required `auth.defaults`/`auth.providers` values when it is selected. The installer replaces the whole config directory, so an inherited Goravel auth file does not supply them.

The [read-only R19 note](r19-config-boundaries.md) identifies the exact source paths, authority and missing production behavior. It adds no hook, fallback, special case or wider configuration claim.

B4's trusted job identity and data-only adoption replay questions also remain owner-held, as do A4's remaining Help consumers. The [mixed starter:init add/prune reproduction](../proofs/mixed-setup-pending/mixed-setup-pending.md) remains unresolved; no new atomic wizard transaction is claimed.

Current companion heads recorded in the [retained handoff](latest-b4-handoff.json) are Defender2 `37d04a38ad5cde0c917466edbf3987d87c4ac4da`, Tenancy2 `c7ea114832b363299bcadb4338df5c16b1540cc4`, and Native2 `5277c34dc14454d932bd14ea229ec07d829bf0f3`. Their old Core pseudo-pins still block the current step-5 builds. UI-react3 had not advanced after the article handoff. Coordinated candidate pins, full companion/profile acceptance, npm/pnpm and hosted Windows are required before release.

Release remains the already-authorized `workflow_dispatch` on main with `release_minor=true` only after all required jobs pass. Fresh anonymous install/add-Defender/sign-in proof must follow the immutable release. Steps9/11 remain ordered after step5 and the required ports releases.

## Reproduction and integrity

[checkpoint.json](checkpoint.json) ties the authored, published, local integration and verification trees together. [source/trees.json](source/trees.json) gives eight binary-capable patches from published `9fcff66b8132f3c38b571607d58063010ff16e46` to every local source used by these receipts. Each was applied to an isolated Git index and its `git write-tree` result matched the recorded tree. Apply a decompressed patch to a clean checkout of its named base before repeating the corresponding command.

The nested receipts retain their original absolute staging paths for provenance. Map these paths to the reproduced checkout where instructed. Large raw logs use deterministic gzip; the parent [artifact inventory](../artifacts.json) records both stored and decompressed hashes, and [checksums.sha256](../checksums.sha256) covers the retained files. Earlier checkpoint evidence remains unchanged.
