# Companion release readiness — 2026-12-04

## Result and scope

**The exact companion cohort is not release-ready.** Four already-ruled B5 behavior changes remain in source, Defender and Tenancy lack their package-owned historical-table baselines, A4's Help completion clients still need conversion, and coordinated dependency/application/platform acceptance remains pending.

This was a read-only audit of exact companion revisions, local source, current GitHub PR metadata/comments, and exact-head Actions results. No Go commands, builds, type loads, tests, source/repository mutations, external comments, dependency updates, or release actions were performed. The three local companion checkouts were clean before and after inspection. UI-react was read through GitHub at its immutable head. This report records observations; it grants no merge or release approval.

Core source observations were rechecked at 31bda133c146c6e93d875ff5987d106e1e128bb2. That observation does not assert that Core's ongoing integration work has stopped.

## Exact companion heads

| Companion | Exact head | Tree | PR |
|---|---|---|---|
| Defender | 5dec932780757b9b69afd22cd7c174d7c42bfc00 | 601e3c0ca15a9b94514908235a98f1fff47ea7c1 | [#2](https://github.com/gorazana/defender/pull/2), open draft |
| Tenancy | f426c4020b4da6018c652bb83f07005a773cf187 | 5851302fe00a790b6fcdf21bd8d70678dd68a25f | [#2](https://github.com/gorazana/tenancy/pull/2), open draft |
| Native | 5277c34dc14454d932bd14ea229ec07d829bf0f3 | 0b1a77f8080048bd96fac02b7abc2d4e7b57308d | [#2](https://github.com/gorazana/native/pull/2), open draft |
| UI-react | 15a08f8cbd4a24dce795f45ae18b31e5da51ca85 | c13e32d04141835ab6dae0cac03fba67c09f301c | [#3](https://github.com/gorazana/ui-react/pull/3), open draft |

Local read-only checkouts: /workspace/scratch/e24dd2817ba7/defender, /workspace/scratch/e24dd2817ba7/tenancy, and /workspace/scratch/e24dd2817ba7/native.

## B5: source changes still required

The [R28 rulings](https://github.com/gorazana/core/pull/54#issuecomment-7406152325) and [explicit B5 ownership handoff](https://github.com/gorazana/core/pull/54#issuecomment-7407255263) settle these choices. These are implementation gaps, not unanswered design questions.

### R28.1 — Tenancy adoption replay

[database/storage/manager.go](https://github.com/gorazana/tenancy/blob/f426c4020b4da6018c652bb83f07005a773cf187/database/storage/manager.go) still accepts []corecontracts.TenantMigration, copies migration.Tables in NewManager (lines 115–161), and at line 542 skips recorded migrations unless adopts(migration, adopting). [database/storage/adopt.go](https://github.com/gorazana/tenancy/blob/f426c4020b4da6018c652bb83f07005a773cf187/database/storage/adopt.go) lines 119–125 still associates adoption with migration.Tables.

Completion requires the ruled owner-based replay from selected manifest storage.scoped and database.ScopedMigrations.ByOwner, in owner registration order. Preserve existing transaction, copy, failure and retry guarantees. Required added proof: replay both recorded migrations of an adopting owner without changing the sibling table's schema/rows; do not replay another owner's recorded migrations; do not duplicate signatures; skip recorded migrations when no adoption occurs. Existing SQLite/PostgreSQL adoption controls remain required.

### R28.2 — Tenancy restored-job authorization

[providers/transfer_job.go](https://github.com/gorazana/tenancy/blob/f426c4020b4da6018c652bb83f07005a773cf187/providers/transfer_job.go) line 41 rejects every actor with ID zero; lines 60–68 resolve the request Gate and call Gate.WithContext(...).Allows. System ID-zero execution therefore has no bypass, and the worker still uses request-Gate authorization.

Completion requires the direct security.permission_checker, the ruled actor/System treatment, permanent Forbidden versus retryable checker-error behavior, and the dispatch/restored-actor/revocation/zero-ID/System/error-retry controls. Bare restored context must remain denied by the request Gate. The typed payload handler and retained six-hour timeout, three attempts, one-minute backoff and uniqueness schedule are already present; do not describe those as missing.

### R28.3 — Tenancy passive diagnostics

[diagnostics.go](https://github.com/gorazana/tenancy/blob/f426c4020b4da6018c652bb83f07005a773cf187/diagnostics.go) lines 47–48 still call removed facades.ConfigFor("tenancy") followed by tenancyconfig.Register. [config/config.go](https://github.com/gorazana/tenancy/blob/f426c4020b4da6018c652bb83f07005a773cf187/config/config.go) writes tenancy at line 42 and database.connections.* at line 140. The retained diagnostic test at diagnostics_test.go:205 still expects tsrv_extra to appear in application configuration after inspection.

Completion requires pure Resolve and separate Apply, with only Configure applying. InspectTables must build its options in memory from initialized app configuration and the resolver. Preserve extra-server/no-driver/no-files assertions and prove that inspection does not write either configuration tree.

### R28.4 — Defender named auth claims

[config/config.go:7](https://github.com/gorazana/defender/blob/5dec932780757b9b69afd22cd7c174d7c42bfc00/config/config.go#L7) still adds the entire auth map. AccessProvider.Configure calls this function, which also supplies the user default unconditionally.

Completion requires the four named guard/provider entries and auth.defaults.guard only when unset, with complete-tree equality and preset-default preservation controls. Core's named-claim implementation is already complete.

### Remaining removed-registry consumers

Tenancy [providers/tenancy_provider.go:76–108](https://github.com/gorazana/tenancy/blob/f426c4020b4da6018c652bb83f07005a773cf187/providers/tenancy_provider.go#L76) retains five production module.Current() reads: migrations, current installation tables, retired scoped tables, purged scoped tables and retired installation tables. The calendar-series transfer fixture retains another old migration-list call. These still need application-bound readers. This is a source observation, not a newly executed compile result.

## B5: package-owned P-3 historical baselines

Neither Defender nor Tenancy tracks a baseline or architecture-test configuration for these historical tables. Their schema-2 storage lists were compared directly with the manifests at their published v0.4.0 commits:

| Package | Historical authority | Exact result | Historical names lacking owner prefix |
|---|---|---|---:|
| Defender, owner access | [ee7fd4801c8220f0bc3a3950e38c9cf1e29f0e8b](https://github.com/gorazana/defender/blob/ee7fd4801c8220f0bc3a3950e38c9cf1e29f0e8b/module.json) | Current installation/scoped lists equal published landlord/tenant lists | 20 |
| Tenancy, owner tenancy | [80d81317f5c257f2a6ebcd0ffc72369efeb0ed32](https://github.com/gorazana/tenancy/blob/80d81317f5c257f2a6ebcd0ffc72369efeb0ed32/module.json) | Current installation list equals published landlord list; scoped list remains empty | 9 |
| Native | Current manifest has no storage declaration | No historical-table exemption identified | 0 |

B5 must provide and validate the 29 exact records through each package's archtest.Options.BaselineDir, preserving physical names. No host prefix rule or broad exemption should be restored. Core's checker, stale-record rejection and upgrader support are already published in the [C3 handoff](https://github.com/gorazana/core/pull/54#issuecomment-7408623920). No package architecture gate was run in this audit.

## A4: existing R21 source and outstanding Help client work

UI-react's exact [install/templates/ui.go.tmpl](https://github.com/gorazana/ui-react/blob/15a08f8cbd4a24dce795f45ae18b31e5da51ca85/install/templates/ui.go.tmpl) defines configureUI(app foundation.Application) error and calls uihttp.Configure(app,...). Core's stubs/bootstrap/app.go.stub calls it immediately after module.Bind, before provider selection and finalization; the bare no-kit hook also exists. R21 is not a missing-source defect here. Complete current-kit application acceptance remains separate.

The [published Help article handoff](https://github.com/gorazana/core/pull/54#issuecomment-7392469971) establishes GET /api/help/articles/{key}, semantic key core.help.article, actual route core.workspace.help.article, the key/title/html/toc DTO, no-store, request-time authorization and recovered renderer/locale authority. The [subsequent verification receipt](https://github.com/gorazana/core/pull/54#issuecomment-7393150530) records focused article, reader and route passes. Renderer/locale authority is no longer an open design hold.

The actual client gap remains at UI-react's exact [HelpProvider.tsx](https://github.com/gorazana/ui-react/blob/15a08f8cbd4a24dce795f45ae18b31e5da51ca85/src/components/Help/HelpProvider.tsx):

- Line 6 imports removed checklist, guide and progress DTOs.
- Lines 174, 207 and 262 request help.checklist, help.progress and help.guide.
- Line 332 still uses the old help.article key.

Core's copied resources/js/components/Help/HelpProvider.tsx and resources/js/types/generated.ts still retain the completion types/routes. **Core's article key alone is already corrected to core.help.article.** Do not report that key as a remaining Core defect.

A4 owns the content-only UI conversion, generated DTO refresh, retained safe-rendering/link/cancellation/visibility controls and complete npm/pnpm application acceptance. Current source does not justify replacing that work with the earlier component-only passes.

## Exact-head hosted results

Fresh GitHub queries returned the following completed results:

| Repository | Run | Result |
|---|---|---|
| Defender | [47295200726](https://github.com/gorazana/defender/actions/runs/47295200726), pull_request | Both independent-package jobs fail; generated installation/features/login gates skipped; Windows skipped |
| Tenancy | [47294906696](https://github.com/gorazana/tenancy/actions/runs/47294906696), pull_request | Both independent-package jobs fail; generated Defender/Fakeauth gates skipped; Windows skipped |
| Native | [47189764794](https://github.com/gorazana/native/actions/runs/47189764794), pull_request | Headless verification fails before generated target and real-login proof; Windows and platform packaging skipped |
| UI-react | [47163197431](https://github.com/gorazana/ui-react/actions/runs/47163197431), pull_request | Kit and renderers pass; installation fails before published described-module/composition checks |
| UI-react | [47163174075](https://github.com/gorazana/ui-react/actions/runs/47163174075), push | Both npm and pnpm application jobs fail |

Exact-head push runs also fail: Defender [47295194475](https://github.com/gorazana/defender/actions/runs/47295194475), Tenancy [47294900623](https://github.com/gorazana/tenancy/actions/runs/47294900623), Native [47189750954](https://github.com/gorazana/native/actions/runs/47189750954), and UI standard [47163173990](https://github.com/gorazana/ui-react/actions/runs/47163173990).

PRs record useful local focused passes against earlier Core candidates, including full ordinary Defender and Native suites. Those remain scoped receipts and do not establish final dependencies, generated providers, Windows, Native packaging or current UI application acceptance. No additional Native source defect was identified in this bounded audit.

## Coordinated pins and release prerequisites

Concrete stale pin observations:

- Defender, Tenancy and Native go.mod all require Core v0.6.3-0.20261202081911-c8146c6dbc63.
- Their workflows select Core 8c610a1288d5522272a0c72e206573a5f4b46ed8. Defender selects Tenancy 7e1c8e7d4be5714f2c74bec014ce4b8a15eeb79a; Tenancy and Native select Defender 0a95fb09ae96a57f81c9ff9bb4815b91c695e7d4.
- UI-react's root and described-fixture modules require Core v0.7.0. Its [application revision file](https://github.com/gorazana/ui-react/blob/15a08f8cbd4a24dce795f45ae18b31e5da51ca85/scripts/phase4/revisions.json) selects Core v0.7.2 at c3fd50a3f501c1532a0b109e79135748fc35e06b, Defender v0.4.0 commit ee7fd4801c8220f0bc3a3950e38c9cf1e29f0e8b, and kit b216d7202cede706406aff8d38e17519a9f546e6.
- Core profiles/education.json says Core v0.8.0 but still selects Defender and Tenancy v0.4.0.
- Core .github/workflows/cli.yml retains b216d7202cede706406aff8d38e17519a9f546e6 for the Windows fixture and npm/Go identity equality check.

Final C3 pin composition follows completed B5/A4 source and exact immutable candidate selection, then complete required gates. Update dependency/workflow/profile/generated-composition references together while retaining npm/Go identity checks. Migration-plan's lockstep companion/full-cohort/platform requirements remain binding.

Already completed C3 work must not be re-listed as outstanding: R30 required-only module ordering, Core R28.4 claims, the four Defender caller migration handoffs, stand-in cutover, historical P-3 checker/upgrader support and the R21 bare-bootstrap hook. The remaining companion and A4 work stays in its assigned lanes.

No merge approval, release acceptance, tag or release authorization is inferred from draft PR mergeability, source review or focused receipts.
