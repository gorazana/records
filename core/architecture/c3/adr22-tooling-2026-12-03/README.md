# C3 ADR-22 tooling — 3 December 2026

## Status

**Focused concerns PASS as qualified below; complete step-5 integration and v0.8.0 release PENDING.** Core PR [109](https://github.com/gorazana/core/pull/109) publishes source **bc0b95e13f8b1ecf3bc1401ec5faeb05cc467da2**, tree **05f8c5d3af998446fee25ced4a7e689124a50719**. It is byte-for-byte equivalent to local composition **69486fa5f949bb758d188900a3950444ce529aeb**. All published prerequisites have ordinary ancestry; no force push or tag.

This checkpoint follows the binding ADR-22 on main and the Core identity amendment in PR100. It supplements the earlier [step-5 tooling record](../step5-tooling-2026-12-03/README.md); it does not replace that earlier chronology or mislabel partial gates as full acceptance.

## Concern evidence

| Concern | Exact source | Result and limits |
|---|---|---|
| R22/R26 and R19/R27 checker | [64615e49c7c0b5d3c23a651491ed14a1686e596f](https://github.com/gorazana/core/pull/105) | Full checker885 events normal and race PASS; vet/Staticcheck0; explicit-base TestCore2366 existing findings/3124 unchanged baseline records/0 new. No baseline or allow-list growth. |
| R23 no-boot diagnostics | [e4b1f11961eb2f010d67ecfc610d80c367725f10](https://github.com/gorazana/core/pull/82) | Focused187PASS/1 real-PostgreSQL skip; catalogue race698PASS/1skip; generated child51PASS. Full Core at that isolated source4640PASS/1 architectureFAIL/9skip. pgx wire controls are not a real PostgreSQL engine claim. |
| R15 flat placement | local authored be8aec7, included in PR109 | Ownership103 and scaffold28 focused events PASS; upgrader package PASS. Full package integration pending. |
| R16 presentation | local a81b1df9f1126967210967283a037557549eb2eb, included in PR109 | Focused normal/race21PASS. Full package gate not run; extracted Staticcheck unused declarations are documented, not suppressed. |
| R12/R13/R14 helpers | local cd1d9c243b83559507ba1381cc50c5deebf7ed0a, included in PR109 | Six helper packages744 race events PASS; vet/Staticcheck0. Pure scaffold46, new-package30, ranges168PASS. Appupgrade integration tests and pinned profiles remain pending full composition. |
| R21 bootstrap and constant keys | local3929f38 and13f3ce9, included in PR109 | Kit-host38PASS; composition49PASS after17 failing behavioral controls; vet/Staticcheck0; independent source review. Actual whole generated-app boot/redaction remains pending runtime consumers and target ordering fix. |
| R24 direct stand-in reader | local4c6d82e, included in PR109 | Seven focused real-registry tests PASS, vet/Staticcheck0. Tests preserve explicit grants and pruning and check application isolation/availability. Automatic synthetic fixture generation is held by a recorded design question. |
| R25 linked outputs | localc1a2ff15b90f304c8efe3fdc412b580a48845005, included in PR109 | Node122PASS/1 Windows-only skip; Go directory74, route34, schema-path12 leaf tests PASS; vet/Staticcheck0. Full transaction/Windows acceptance pending. |
| Initial R18 lock/render | local23fe5fb8b77567b5fe800f15f45e7bcbe1ea4d75, included in PR109 | Pure lock/render25 events with race/vet/Staticcheck PASS. Complete capture/retirement/purge active. The additional observed-link Node receipt is retained but its later source is not yet part of PR109's initial head. |

Exact tools: Go1.26.11, Goravel1.18.0, Wails3.0.0, Node22.23.5 and Staticcheck2026.2.2 (0.8.2). The Linux source closures above are explicitly limited; they do not establish hosted Windows or a full application build.

## Hosted checkpoint — FAIL, Windows not run

The initial PR109 source has actual hosted results:

- [Core verification47176130980](https://github.com/gorazana/core/actions/runs/47176130980): architecture, Staticcheck and govulncheck stop on unresolved catalogue/purge/workspace package loading. The architecture failure is explicitly never baselined. Windows and reusable CLI acceptance are skipped behind failed prerequisites; neither is a PASS.
- [CLI verification47176130949](https://github.com/gorazana/core/actions/runs/47176130949): npm/pnpm CLI and real-Wails Native jobs fail at the same old catalogue/purge compile boundary. This is not a Wails version or vulnerability finding.
- [Branch CLI47176120432](https://github.com/gorazana/core/actions/runs/47176120432) is the duplicate push-triggered check; it is not release evidence.

The full fetched architecture, Staticcheck, govulncheck, npm CLI and Native logs and job metadata are retained in hosted/. These failures match the already-reported partial composition; the pending R17/R18 migrations are not counted as landed in this source.

## Integration state and questions

The composed source still has old acquisition/retirement/purge/workspace consumers; the initial compile log is retained. R17 and remaining R18 tooling are active. Full generated bootstrap, actual first-context-log redaction, companion builds, all G-2 published-to-final mappings, snapshots, and hosted release gates remain pending. Latest published tag remains v0.7.2.

Only these portions await design answers:

- [Post-tag G-2 semantics](https://github.com/gorazana/core/pull/98#issuecomment-7386632038).
- [Ownership-only destination validation](https://github.com/gorazana/core/pull/98#issuecomment-7387408455).
- [Automatic stand-in declaration and permission/route inputs](https://github.com/gorazana/core/pull/85#issuecomment-7387901696).
- [Already-published physical table names under P-3](https://github.com/gorazana/core/pull/54#issuecomment-7388359090).
- B4's [purge acknowledgement/error representation](https://github.com/gorazana/core/pull/54#issuecomment-7387826861) and [adoption replay](https://github.com/gorazana/core/pull/54#issuecomment-7388010476).

The [target ApplyConfiguration-before-Bind regression](https://github.com/gorazana/core/pull/65#issuecomment-7387407849) is an implementation dependency. No order change or exception was invented.

Release authorization remains workflow_dispatch on main with release_minor=true **after every required job including Windows passes**. The commit marker and immutable-tag guards remain. A successful v0.8.0 release must be followed by fresh anonymous public install/add-defender/sign-in proofs. None is claimed here.

## Reproduction and integrity

[receipt.json](receipt.json) names every retained file and its SHA256. Source patches preserve authored local concerns; PR109's exact tree is the published integration source. The concern receipts under proofs/ retain exact commands, source selections, failing controls and limits. The diagnostic full-Core output is represented by its hash/counts and its complete sole failing architecture excerpt; no failure is discarded from the reported result.

The publication tree was checked before a commit/ref was written. The first tree differed because rename-aware export omitted two deletion entries; export was corrected to --no-renames, and only the exact matching tree was published. No branch was force updated.
