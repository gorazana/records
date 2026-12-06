# A5 exact-cohort acceptance — 6 December 2026

## Current result

**The three requested fresh hosted executions PASS. The complete npm and pnpm application lifecycles FAIL at Core catalogue preflight during the build after fixture removal. Final acceptance remains HOLD.** Product source and dependency pins are unchanged. No merge, tag or release action occurred.

| Repository | Immutable requested commit |
| --- | --- |
| core | `d6ee0dcf8c8594d9c1012c50382411f3f2965efd` |
| kit | `aa7bc52f5d3d0de323050cd37b2fba4c0257da8c` |
| defender | `4f0530a0459f38876a5f23a9d51b6930ab82112f` |
| tenancy | `223fde0a03202a5fa52ed46edf603182a67e0007` |
| native | `5277c34dc14454d932bd14ea229ec07d829bf0f3` |

## Fresh hosted execution

| Gate | Result | Job | Attempt |
| --- | --- | --- | --- |
| npm | PASS | [145880976808](https://github.com/gorazana/core/actions/runs/47584197930/job/145880976808) | 2 |
| pnpm | PASS | [145883294591](https://github.com/gorazana/core/actions/runs/47584197930/job/145883294591) | 3 |
| installation | PASS | [145881014184](https://github.com/gorazana/ui-react/actions/runs/47583542017/job/145881014184) | 2 |

These are three actual fresh executions: two Core CLI matrix jobs and one UI installation job. Native, Windows, UI kit and renderer statuses displayed in the rerun workflows were inherited and are not counted as fresh jobs. See [the structured receipt](hosted/summary.json) and each adjacent job metadata/log file for start/end timestamps.

Both generated applications pass the actual mandatory TypeScript gate: **the former 33 Help diagnostics are zero**. Exact Core [package scripts](https://github.com/gorazana/core/blob/d6ee0dcf8c8594d9c1012c50382411f3f2965efd/stubs/package.json) require `tsc --noEmit`, and [tsconfig](https://github.com/gorazana/core/blob/d6ee0dcf8c8594d9c1012c50382411f3f2965efd/stubs/tsconfig.json) includes Core and active module frontend sources. Successful UI installer/build commands enforce this check; absence of error text alone is not the oracle.

Both package-manager jobs pass application creation, frontend/server builds, existing/new React installation, unchanged UI locks, actual Go/npm UI identities, and described fixture add/remove. pnpm additionally passes frozen offline reuse of the verified dependency tree. The standalone UI install job passes root Go tests/vet/contract drift, current-kit standalone fixture resolution, committed-fixture generated-host boot/Gate/page/route checks, and published Git installation.

## Source identity and scope

The Core jobs checked out synthetic PR merge `00cce2a650d102d7cdd66daa8086940d545955ee`. Its tree and requested Core `d6ee0dc` tree are exactly `ca5682b840b35a92c627cd97072362bd0bed4ca2`. Both API tree records are retained under `hosted/`.

The UI installation job directly checks out `aa7bc52`. Its committed standalone Core requirement remains `d14942028ec79ddb2e8ff5aecf3f7bd5b1605e4d`; final Core `d6ee0dc` integration is proven separately by the fresh Core CLI jobs and the direct-public-CLI browser lifecycle below. No opportunistic repin is used.

[C6's original cohort resolution run](https://github.com/gorazana/core/actions/runs/47584198013) already verifies all four companion public module `Origin.Hash` values. Its unchanged resolution receipts are preserved under [hosted/cohort-resolution](hosted/cohort-resolution); they are accurately labelled earlier C6 evidence, not A5 reruns.

## Full application lifecycle — FAIL

The hosted [full lifecycle run 47589321153](https://github.com/gorazana/records/actions/runs/47589321153) is terminal FAILURE for both package managers. See the [structured terminal receipt](browser/summary.json).

| Manager | Full lifecycle | Installed browser | Commands passed | Post-removal browser |
| --- | --- | --- | --- | --- |
| [npm job 145891710208](https://github.com/gorazana/records/actions/runs/47589321153/job/145891710208) | FAIL | PASS | 30 / 31 | NOT REACHED |
| [pnpm job 145891710008](https://github.com/gorazana/records/actions/runs/47589321153/job/145891710008) | FAIL | PASS | 32 / 33 | NOT REACHED |

Each manager passes four viewport/theme scenarios with four states each: 16 installed browser states, 16 query responses 200, four authenticated API responses 200, three anonymous responses 403, and ordinary POST /login returning 303 to /dashboard. Page, console, unexpected HTTP and CSP problems are zero. All 16 axe scans report zero violations; color-contrast incomplete findings remain in all 16 scans and are retained. This is not a claim of complete manual accessibility certification.

Four bytewise UI idempotency stages pass per manager: existing application 542 files, new application 542, installed fixture 906, removed fixture 894. Fixture removal succeeds. The subsequent build fails before a fresh removed-state server starts; page/data/schema 404 acceptance has not executed. The two managers repeat the same scenario set.

Actual tools: Go 1.26.11, Node 22.23.5, npm 10.9.9, pnpm 10.11.0, tygo 0.2.21, Goravel 1.18.0, React 19.3.1 and Inertia 3.11.0. The installed browser reports no replaced modules. Both UI npm/Go commits equal the immutable UI lock. Embedded and installed frontend manifest hashes agree.

| Published module | Actual selected version |
| --- | --- |
| Core | v0.7.3-0.20261205234615-d6ee0dcf8c85 |
| UI React | v0.1.1-0.20261205233850-aa7bc52f5d3d |
| Defender | v0.4.1-0.20261205213328-4f0530a0459f |
| Described fixture | v0.0.0-20261205233850-aa7bc52f5d3d |

The public Core resolver proves full Origin.Hash d6ee0dcf8c8594d9c1012c50382411f3f2965efd. Installed UI and fixture origins prove aa7bc52; Defender origin proves 4f0530a. This browser fixture installs Core/UI/Defender/described module. Tenancy and Native remain wider frozen cohort context covered by C6's separate evidence; they are not installed in this browser application.

## Blocker: Core catalogue preflight

Both failed commands report:

    inventory.activation bootstrap/modules.go: descriptor 2: import "github.com/gorazana/defender" has no selected local replacement
    gorazana: core.module.check_failed

The failing command is build-after-removal. [npm command log](browser/npm/phase4/npm/31-build-after-removal.log) and [pnpm command log](browser/pnpm/phase4/pnpm/33-build-after-removal.log) preserve the exact diagnostics. No local replacement workaround, assertion change, or product repin was introduced.

At the frozen Core commit, [inventory_activation.go](https://github.com/gorazana/core/blob/d6ee0dcf8c8594d9c1012c50382411f3f2965efd/console/moduletools/catalogue/inventory_activation.go) routes external descriptor imports through inventoryPackagePath, which requires a selected local replacement. The [normal package manager](https://github.com/gorazana/core/blob/d6ee0dcf8c8594d9c1012c50382411f3f2965efd/internal/apppackages/manager.go) activates the published module import without introducing a local replacement. [Build preflight](https://github.com/gorazana/core/blob/d6ee0dcf8c8594d9c1012c50382411f3f2965efd/cmd/gorazana/build.go) invokes the catalogue doctor. This is a Core/C6 tooling mismatch for review under the existing ownership rules. The observation does not establish that removal changed Defender's selection.

C6 separately reports a [Windows HOLD](https://github.com/gorazana/core/pull/54#issuecomment-7448466395) on this exact cohort: Windows Core/npm/pnpm fail in run 47585755348; Windows generated-app acceptance is not reached. A5 does not declare cohort readiness or release authorization.

## Exact-source execution and retained evidence

The records-only [runner commit 0cc407c](https://github.com/gorazana/records/commit/0cc407c611ab8d4011b1157ad431cc441e376233) checks out exact UI aa7bc52 on separate hosted npm/pnpm runners. Its source guards prove the original lifecycle/browser/server/resolution scripts and package files are unchanged. Only disposable revisions.json selects the frozen prerelease Core/UI/Defender commits; the actual public prerelease CLI is installed, with no fake release or source replacement.

Each extracted artifact includes the original terminal summaries, command logs, browser screenshots and axe details, plus the execution manifest, five-head cohort metadata, one-file diff and six source hashes. [npm evidence](browser/npm) and [pnpm evidence](browser/pnpm) retain these files. Exact original ZIP archives are also retained in [browser/raw](browser/raw); their SHA256 values match GitHub artifact metadata and ZIP CRC checks pass. Artifact IDs are 15961829387 and 15962202581.

The earlier partial laptop run was deliberately [superseded](manual-superseded/README.md) by these hosted runners. Its SIGTERM and zero remaining owned descendants are recorded. It is neither a completed PASS nor a product FAIL and is not counted as an executed full lifecycle.

## Archived log formatting

Hosted log copies remove ANSI control sequences and strip trailing line whitespace. Commands, timestamps and outputs are retained. See [normalization hashes](hosted/log-normalization.json); the linked hosted job logs remain the original source. Browser job log normalization hashes are adjacent to their logs; the original browser artifact ZIPs are retained unchanged. No extracted artifact log required normalization in this run.
