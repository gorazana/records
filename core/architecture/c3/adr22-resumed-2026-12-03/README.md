# C3 resumed ADR-22 integration — 3 December 2026

## Status and recovered checkpoint

**Focused integration passes; full step-5 and v0.8.0 acceptance remain pending.**

C3 resumed from Core PR [109](https://github.com/gorazana/core/pull/109), published
commit `bc0b95e13f8b1ecf3bc1401ec5faeb05cc467da2`, and its preserved local worktree.
The preceding [ADR-22 tooling record](../adr22-tooling-2026-12-03/README.md) describes
that checkpoint. It still had unfinished explicit acquisition, observation and
retirement consumers, generated-bootstrap verification, and published-API
migration records. Uncommitted scaffold composition work was recovered and
finished with behavioral refusal and round-trip controls.

The first resumed publication is `ad383c45a6e0f960c70a6c16be0d61cdc505f980`, tree
`92658c3c0a865684ce097fffae80adb9336437ee`. Local authored composition
`f25b5ae5d65f62eba53ed615e19ac588c5c2766a`, local verification commit
`7bb78cb9b35fb876f7ecc0fea2c7312624ddd7fc`, and hosted PR merge
`30adb41ecf80a846e0863b126c3e3c4bdc621fb3` have that exact tree. Publication used a
normal reference update with the expected prior SHA. PR109 remains a draft.

This record supplements the preceding chronology. No earlier failure or bounded
source closure has been upgraded to a complete package, cohort, or release pass.

## Latest published checkpoint

The latest composed checkpoint is **`7f4657b2502af2738e9d89d6eb8cc1d97db68c37`**,
tree **`32c738e09a889947b914ee7bb13eae79428cf053`**. It integrates the newly
published B4 follow-ups through PR123 and repairs the Help article client against
the actual generated route and four-field response. The complete hosted Go run on
this exact published tree and the complete local composition each record
**6,342 passing test/subtest events**, five environment-gated skips and
the same held testbench/CLI/architecture failures. The final formatting-only delta
has its own complete controller race proof; the Help suite passes 100 tests.

The [B4 follow-up record](followup-b4/README.md) contains exact source identities,
full logs, failing client controls, bounded G2 comparisons for 100 of 102 packages,
eight additional verified source-reconstruction patches, and the two newer R19
configuration holds. Its results supersede no earlier source-specific receipt.
PR109 remains a draft; full cohort, Windows and release acceptance remain pending.

## Previous retained-source checkpoint

The resumed follow-up is **`9fcff66b8132f3c38b571607d58063010ff16e46`**, tree
**`af0a5fd790460717680970b2a968a5dd67716c54`**, on the same draft PR109. It exactly
matches authored composition `64a1716a4044baaf2dd1928763c36c690c6ad32f`; the fetched
local integration is `11bf266c83c538bcea7ddd3fdd84aebf32e43365`. Its parent is the
first resumed publication, with a normal expected-SHA update and no force push.

This follow-up completes the published-API migration records, verifies linked
packages against Go's actual selected module and local replacement, and pins live
observation to the owning module/local toolchain with read-only build flags.
It recognizes only the exact full bytes of the two released v0.7.2 generated
retirement formats, with release/template/baseline checks; customized or
unverified files retain their conflict sidecars. Capture failure restores the
original files and lock before migrations.

The education profile now stages the already-authorized Core v0.8.0 target.
Defender and Tenancy remain at their existing v0.4.0 pins pending a tested cohort.
The verifier uses each installed owner's captured runtime migration signatures,
rejects unknown/malformed capture, and preserves immutable published-pin checks.
Its eight regression tests pass; complete companion composition remains pending.

## Resumed implementation

The composition integrates the published B4 concerns from Core PRs 110–116 and
118, and the main-branch amendments from PR117 (the exact store-purge port) and
PR119 (the exact settings Length exception). It preserves their ordinary ancestry.

| Area | Result in the resumed composition |
| --- | --- |
| Explicit acquisition and setup | Only operator-named packages are acquired. Strict descriptors, source identity, group/key collisions and final selected capabilities are checked before publication; refusals preserve files and locks. Catalogue advice remains separate from automatic dependency selection. |
| Live observations and lifecycle | Isolated application observation captures registered names and installation/scoped migration signatures. Managed and module-operations add, upgrade, removal and retirement use those facts with rollback controls. Removed code uses retained lock evidence. |
| Purging | Implements the approved `contracts/tenancy.StorePurges` shape and discovers `module.Purger` on installed module values. Current live ownership and removed/leftover ownership remain distinct; partial reports retain classified errors. |
| Bootstrap and composition | Surgical `ModuleKeys` edits preserve explicit order and unrelated source. Current seeders, commands and installation migrations reach the native application builder. Safe diagnostic provider selection aggregates errors before any Register call. |
| Redaction and settings | Real Goravel logging receives the required exclusion representation before first contextual logging. The settings checker recognizes only the approved exact Length signature, with negative controls for neighboring signatures. |
| Source and linked packages | Canonical Core descriptors and verified package sources are used for static inspection. Lock-authorized linked source inspection grants no write authority; publication-path guards remain in force. |
| Doctor | Nonproduction diagnosis compares captured and live names and ordered migration signatures. Missing capture, unavailable observation and drift are reported without mutating the operational database or product lock. Complete CLI acceptance remains blocked by testbench compilation. |
| Unheld testbench consumers | Strict schema-2 fixtures, explicit Core, flat new installation, existing recorded groups, command order, and rollback assertions replace obsolete carriers. The unused private composition editor was deleted in favor of the shared editor. Automatic fixture projection remains held. |

## Verification of the first two resumed checkpoints

All commands use Go **1.26.11**, Goravel **1.18.0**, Wails **3.0.0**, Node
**22.23.5**, and Staticcheck **2026.2.2 (0.8.2)** where applicable. Commands, source
identities, event counts, output hashes and bounded-scope labels are in
[receipt.json](receipt.json).

### First published source: 16 actual packages

The full package commands at the first published tree exited zero: **2,410
passing test/subtest events, four skips, and 16 passing packages**.

| Package | Passing events | Package | Passing events |
| --- | ---: | --- | ---: |
| console | 143 | testbench/standins | 18 |
| contracts/settings | 37 | module | 500 |
| uihttp | 76 | internal/appui | 147 |
| console/moduletools/catalogue | 802 | console/moduletools/moduleops | 79 |
| internal/apppackages | 286 | internal/appupgrade | 41 |
| providers | 24 | database | 87 |
| console/moduletools/purge | 38 | http/featuretest | 15 |
| console/moduletools/setup | 96 | installer | 21 |

Three skips require real PostgreSQL environment inputs: catalogue's single-store
acceptance, database's schema-isolated foreign-key migration, and setup's
privilege/SSL-mode inspection. The fourth is the setup wizard's external end-to-end
application fixture. None is counted as a real-engine or end-to-end pass.

The preceding complete-repository diagnostic is also preserved. At its earlier
source it failed; later focused fixes supersede several of its failures. Its
results do not describe the final composed source.

### Complete composition and final retained-source delta

At `b4c73d6f33730d1d7140a38be08e6b437324779b`, the uncached complete
`go test -count=1 -json ./...` run used the explicit PR comparison base and
finished **exit 1**. It recorded **6,231 passing test/subtest events, five
external-environment skips, and one failing test (`TestCore`)**. Package outcomes
were 78 passes, 19 packages without tests, and three failures: `testbench`, its
CLI consumer, and the architecture package. All failures arise from the held
automatic projection and its fixture; no unrelated failure appeared.
The full command, source, output and failure details are in
[proofs/complete-composition](proofs/complete-composition).

The only subsequent source concern was the historical retained-source conversion.
The complete `internal/appupgrade` package at the retained-source checkpoint's authored source
`64a1716a4044baaf2dd1928763c36c690c6ad32f` passed all **58 test/subtest events**.
The concern also passed race, vet, Staticcheck, and an independent reproduction
using the actual released generators. Before that final concern, the four-package
race run passed catalogue 809, appupgrade 47, apppackages 286 and appui 147 events,
with the catalogue's real-PostgreSQL opt-in skip. See the
[observation and historical-upgrade receipt](proofs/observation/verification.md).
Those observation JSONL receipts are compact terminal-event extracts; their
counts and exact commands are labeled separately from the complete package logs
retained elsewhere in this record.

### Upgrader and published API comparison

The complete `internal/upgradepkg` suite passed independently and again after
composition: **92 top-level tests plus 436 subtests, 528 events, no skips**.

The bounded API diagnostic invokes the repository checker's own incompatibility,
published-tag filtering and migration-record checks. It typed 98 of 100
packages; `testbench` and its dependent `cmd/gorazana` were excluded, with matching
historical records removed from each comparison. The source and overlay are
preserved under [proofs/g2](proofs/g2).

| Comparison base | Latest published tag | Published changes checked | Missing migration records |
| --- | --- | ---: | ---: |
| main `1ea0e811ee096c77a08da8f50e36b662b67f20e3` | v0.7.2 `c3fd50a3f501c1532a0b109e79135748fc35e06b` | 489 | 0 |
| PR base `b24b3f6f9df331b8498e3ad0586c41f45a4f3e0f` | the same published tag | 394 | 0 |

The migration adds 352 missing exact published-change rules and matching Breaking
entries: 292 removals and 60 signature/interface/comparability advisories. Each
rule gives an owner/API migration or a concrete manual action. Review corrected
purge ownership sources and reader replacements, target path inputs, native-owned
sync entity metadata, and typed contribution migration. The cohort-only
`manifest.Capability.Version` rule and Breaking claim were removed; its guide
example is explicitly for early schema-2 adopters. Published v0.7 rule bytes,
architecture baselines, budgets and allowlists were not expanded or rewritten.

This is **bounded G-2 evidence**. It does not replace a successful complete
architecture run or final API/surface snapshot review after every package loads.

### Testbench scope

The actual testbench package still fails compilation in the held automatic
projection implementation and its related fixtures. Zero testbench tests ran in
that failing package command. The separate stand-ins package passes. The retained
source/command-gate closure passed 74 test events under race and vet, and the
shared composition controls were independently reviewed. Those file closures do
not establish a full testbench or linked-publication transaction pass.

## Hosted checkpoint: FAIL; Windows not run

The first resumed source has completed hosted results on the exact matching PR
merge tree:

- [Core verification 47200606615](https://github.com/gorazana/core/actions/runs/47200606615): FAIL. The Go, architecture, Staticcheck and vulnerability checks encounter the testbench compilation boundary; the profile check also finds its stale Core pin. The UI contract job passes. The gated Windows and CLI-acceptance jobs are skipped.
- [CLI verification 47200606429](https://github.com/gorazana/core/actions/runs/47200606429): FAIL. npm/pnpm CLI and real-Wails Native cannot compile through the same testbench dependency. Windows Native cancellation is skipped.

[hosted/checkpoint-1](hosted/checkpoint-1) preserves complete job metadata and the
captured complete Go, architecture, Staticcheck, vulnerability, profile, npm CLI
and Native failure logs. The vulnerability job's compile failure is not a clean
vulnerability result. The profile failure is not a claim about unpublished
companion readiness. No tag or release was created.

### Retained-source checkpoint hosted checks

Source `9fcff66b8132f3c38b571607d58063010ff16e46` has [Core run 47206180697](https://github.com/gorazana/core/actions/runs/47206180697)
and [CLI run 47206180743](https://github.com/gorazana/core/actions/runs/47206180743).
Both workflows are now complete and failed. The exact published source's hosted
Go job records **6,242 passing test/subtest events, five skips and one failing
test (`TestCore`)**. The failed packages are testbench, its CLI consumer and the
architecture package; all failures remain at the held projection boundary.
The hosted merge is `7f9131feabf3de1d6ac7241fef80980a0a074611`, whose tree was
verified identical to the published source. Windows and the release job are
skipped; the UI contract job passes. The profile job passes the eight verifier
regressions and corrected Core pin test before stopping on the CLI dependency.
The complete Go, architecture, profile, npm CLI and Native logs and final
status metadata are retained under [hosted/checkpoint-2](hosted/checkpoint-2).
Earlier in-progress snapshots are preserved as chronology. These failed checks
do not establish release acceptance.

## Outstanding owner decisions and integration cases

The implementation preamble requires an ambiguous design case to be held and
recorded while other work continues. Two previously recorded D2 questions still
have no recovered ruling:

1. [Core #85, comment 7387901696](https://github.com/gorazana/core/pull/85#issuecomment-7387901696): the authority for automatic testbench stand-ins' permissions and tenant routes after schema 2 removes `Permissions`, `Routes` and `RuntimeRequires`. This blocks testbench, its CLI dependency and complete architecture loading. No replacement metadata field or stub was invented.
2. [Core #54, comment 7388359090](https://github.com/gorazana/core/pull/54#issuecomment-7388359090): whether already-published physical table names, including Defender's historical names, are preserved or migrated to the strict owner prefix. This blocks the relevant companion/cohort storage acceptance.

The separate [mixed starter:init add/prune reproduction](proofs/mixed-setup-pending/mixed-setup-pending.md)
preserves another unresolved integration case: a final selected set can satisfy
capabilities while its intermediate prune-first dry-run rejects it. R17's
operator-named `gorazana add` behavior is verified separately; this checkpoint
does not introduce a new atomic wizard transaction or claim that mixed case passes.

Companion builds, exact tested profile pins, full architecture/API/surface gates,
npm/pnpm acceptance and hosted Windows remain required. Release authorization is
still the existing `workflow_dispatch` on main with `release_minor=true`, only
after every required job passes. Fresh anonymous public install, add-Defender
and sign-in evidence must follow a successful immutable v0.8.0 release.
Steps 9/11 remain ordered after step 5 and the required port releases.

## Reproduction and integrity

Use the exact source tree named for a receipt and the pinned tools. Published
checkpoints are reachable in Core. For the earlier local verification commits,
[source/trees.json](source/trees.json) provides a complete binary-capable patch
against published `ad383c45a6e0f960c70a6c16be0d61cdc505f980` and its expected tree.
Each patch was applied to a separate Git index and checked with `git write-tree`
to reproduce that exact tree. The [new B4 follow-up patches](followup-b4/source/trees.json)
use published `9fcff66b8132f3c38b571607d58063010ff16e46` as their base instead.
Apply a decompressed patch with `git apply --index`
in a clean checkout of the named base before running its command.
Ordinary package receipts run the complete named packages. The temporary G-2
overlay is a diagnostic only; adapt its absolute source/report paths to the
checkout and preserve both excluded packages when reproducing its bounded result.
The testbench source closure is retained in `proofs/closure-source.tar.gz` and
must remain labeled as a closure.

Full logs are gzip-compressed without nondeterministic timestamps. Raw log hashes
and counts appear in [receipt.json](receipt.json). [checksums.sha256](checksums.sha256)
covers the retained artifacts. Git-backed source remains in Core; this repository
contains evidence and restart context.
