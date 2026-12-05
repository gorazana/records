## Purpose and status

Complete C3's CLI, bootstrap, acquisition, upgrade and verification consumers of the ADR-22 step-5 module cutover.

**Draft; full step-5 and v0.8.0 acceptance remain held.** Current source is `7f4657b2502af2738e9d89d6eb8cc1d97db68c37`, tree `32c738e09a889947b914ee7bb13eae79428cf053`, exactly matching authored source `cc03d47bc671dd80a8cc7a4b99c49e6634c40e58`. This continues the recovered `bc0b95e` checkpoint through `ad383c45` and `9fcff66b` with normal reference updates and preserved published B4 ancestry.

Evidence and restart context: [records PR24](https://github.com/gorazana/records/pull/24). [Immutable full record](https://github.com/gorazana/records/blob/654b2fbe3a71ca553fb6108faee78ad9c4c3313a/core/architecture/c3/adr22-resumed-2026-12-03/README.md), [latest B4/Help verification and holds](https://github.com/gorazana/records/blob/654b2fbe3a71ca553fb6108faee78ad9c4c3313a/core/architecture/c3/adr22-resumed-2026-12-03/followup-b4/README.md).

## Changes

- Integrate published B4 PRs 110–116, 118, 120–123 and main's approved PR117 purge/PR119 settings-Length rulings. Preserve application-bound demo execution, exact purge ownership and current API snapshots.
- Finish operator-named acquisition with source identity, canonical Core, capability, group/key and publication-path preflight. Refusals preserve application files and locks; catalogue advice does not automatically acquire dependencies.
- Capture actual isolated application registrations for managed/module-operations add, upgrade, removal and retirement. Retain observed names/migration signatures for removed owners and preserve partial StorePurges reports.
- Finish surgical ModuleKeys edits and native commands/migrations/seeders wiring. Generated application tests establish first-context-log redaction and collected boot diagnostics before Register.
- Verify linked upgrades against lock-authorized checkouts and Go's effective selected module/replacement. Keep live observation scoped to the owning application and local toolchain with read-only build flags.
- Recognize only complete released v0.7.2 generated retained-source forms, guarded by release/template/baseline identity. Customized source remains a conflict; capture failure restores original source and locks before migrations.
- Finish unheld schema-2 testbench consumers and remove its duplicate composition editor. Stage the authorized Core v0.8.0 education pin and verify captured runtime migration signatures; companion pins await a complete tested cohort.
- Complete 352 missing exact published-change migration rules with matching Breaking entries and concrete guidance. The latest bounded checks account for 489 published changes against main and 394 against the PR base with zero missing records.
- Generate the actual `core.help.article` route and migrate its client to `{key,title,html,toc}`. Reproduce and fix the obsolete route lookup and missing-guides crash; preserve the safe content renderer. The endpoint rechecks Gate/Before and current registry errors before reading content, selects the current locale, and returns `Cache-Control: no-store`.

## Verification and limits

Exact stack: Go 1.26.11, Goravel 1.18.0, Wails 3.0.0, Node 22.23.5.

| Check | Observed result |
| --- | --- |
| Complete uncached Go suite at composed source `34e3f40` | **Exit 1:** 6,342 passing test/subtest events, five environment-gated skips and one failing TestCore. 79 packages pass, 20 have no tests, and three fail through held testbench compilation. |
| Final four-file gofmt-only delta at cc03d47 | Complete controller package with race: **82 passes**, no failures/skips. Every changed Go file is formatted. |
| Settings/purge consumers | **732 race pass events**, eight passing packages, two helper packages without tests and one real-PostgreSQL skip; vet/staticcheck pass. The formatted fake repeats 14 race events. |
| Late registry and Help backend | **957 race pass events** across six packages, zero failures/skips. Original vet/staticcheck sequence exits zero. Actual generated Core and React route proofs retained. |
| Help client | **100 tests across seven files pass**, with two original failing controls and actual tygo output retained. Tested client/configuration/lock bytes match the composed tree. |
| Bounded G2 | 100/102 current packages typed, 489/394 published changes, zero missing records. Held testbench and dependent CLI are excluded on both comparison sides; full G2 is not established. |
| Earlier complete package controls | Upgrade rules 528, retained-source 58 and profile verifier 8 passing events; exact source-specific receipts and independent historical v0.7.2 reproduction remain preserved. |

Full local logs, source identities, source reconstruction patches, checksums, failing controls and scope limitations are in records. The complete local run precedes only the named formatting delta. Complete architecture/API/surface gates still require every package to load. No failure was baselined away, and no allowance or budget was expanded.

Current hosted runs [Core 47211722568](https://github.com/gorazana/core/actions/runs/47211722568) and [CLI 47211722308](https://github.com/gorazana/core/actions/runs/47211722308) both completed with failure. The complete hosted Go suite with race confirms **6,342 passing test/subtest events, five skips and one failing TestCore**. Its only failing packages are testbench, CLI and architecture. Hosted merge `e52c5cc058a3ce8ea1aa1f634bd6d3d3d47a3289` has the exact published tree. Full logs for all twelve failed jobs show the held testbench compiler boundary; the UI contract job passes and Windows is skipped. Complete release acceptance remains pending.

## Remaining design and acceptance gates

- **Automatic stand-in authority:** [Core85 comment7387901696](https://github.com/gorazana/core/pull/85#issuecomment-7387901696). Permission/tenant-route authority after removal of schema-1 carriers remains unrulled; testbench and transitive CLI compilation remain visibly blocked.
- **Historical physical table names:** [Core54 comment7388359090](https://github.com/gorazana/core/pull/54#issuecomment-7388359090). Preserve versus migrate historical names to strict owner prefixes remains a companion/cohort dependency.
- **R19 configuration supply paths:** [Core54 comment7392109815](https://github.com/gorazana/core/pull/54#issuecomment-7392109815). Read-only inspection confirms no existing producer for passive Tenancy placement configuration, and no current application-owned selected-Defender provisioning path for auth defaults/providers. Existing ownership/no-boot boundaries remain enforced; no new hook, fallback or special case was invented.
- B4's trusted-job identity and data-only adoption replay questions, A4's remaining Help guide/progress/feedback consumers, and the separately reproduced mixed starter:init add/prune limitation remain held with their owners.
- Coordinated current-source companion pins and complete [Defender2](https://github.com/gorazana/defender/pull/2), [Tenancy2](https://github.com/gorazana/tenancy/pull/2), [Native2](https://github.com/gorazana/native/pull/2), [UI-react3](https://github.com/gorazana/ui-react/pull/3), profile, npm/pnpm and Windows acceptance remain required.

Release remains the already-authorized workflow_dispatch on main with release_minor=true after every required job passes, followed by fresh anonymous install/add-Defender/sign-in proof. No tag or release has been created. Steps 9/11 remain ordered after step 5 and the required ports releases.

