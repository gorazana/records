# A5 exact-cohort acceptance — 6 December 2026

## Current result

**The three requested fresh hosted executions PASS. Full separate Phase4 browser lifecycle is RUNNING; no complete browser result is claimed at this checkpoint.** No production source, dependency pin, merge, tag or release action changed.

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

The UI installation job directly checks out `aa7bc52`. Its committed standalone Core requirement remains `d14942028ec79ddb2e8ff5aecf3f7bd5b1605e4d`; final Core `d6ee0dc` integration is proven separately by the fresh Core CLI jobs and the pending direct-public-CLI browser lifecycle. No opportunistic repin is used.

[C6's original cohort resolution run](https://github.com/gorazana/core/actions/runs/47584198013) already verifies all four companion public module `Origin.Hash` values. Its unchanged resolution receipts are preserved under [hosted/cohort-resolution](hosted/cohort-resolution); they are accurately labelled earlier C6 evidence, not A5 reruns.

## Full application lifecycle — running

A fresh isolated checkout on the connected Linux device runs the unchanged `aa7bc52` lifecycle/browser/server scripts, npm then pnpm. Only the disposable execution manifest changes to [these exact prerelease revisions](execution-revisions.json); [the one-file diff](execution-only.diff) and [unchanged source checksums](acceptance-source-sha256.json) are retained. The published prerelease Core CLI is installed from its actual public module version; no fake release or product-module replacement is introduced.

Tools: Go 1.26.11, Node 22.22.2, pnpm 10.11.0, tygo 0.2.21, Goravel 1.18.0, pinned Playwright Chromium. The scenario installs Core/UI/Defender and the described fixture. Tenancy and Native belong to the requested cohort but are covered by C6's separate exact-pin/profile/native evidence; they are not falsely described as members of this web browser fixture.

Pending terminal checks include ordinary authentication, anonymous denial, installed page/data/schema behavior, viewport/theme states, axe/CSP diagnostics, four idempotency stages, module removal/rebuild, and fresh-server 404 behavior. Raw terminal browser summaries and actual counts will be added after completion. This checkpoint does not claim Windows acceptance or authorize release.

## Archived log formatting

Hosted log copies remove ANSI control sequences and strip trailing line whitespace. Commands, timestamps and outputs are retained. See [normalization hashes](hosted/log-normalization.json); the linked hosted job logs remain the original source.
