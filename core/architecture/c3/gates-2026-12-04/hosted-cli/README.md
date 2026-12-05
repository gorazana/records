# Hosted CLI failure diagnosis for b68fc21

All nine failed jobs in the three inspected CLI verification runs stop at the known A4 Help frontend migration gap. Their 33 TypeScript diagnostics match the local generated-application failure exactly by file, line, column, error code and message. The logs show no additional C3 failure or environment failure at the failing step.

| Run | Trigger | Actual checkout | Failed jobs |
| --- | --- | --- | --- |
| [47325714849](https://github.com/gorazana/core/actions/runs/47325714849) | pull request #109 | GitHub merge `4d07807c2bb286d7944317867354bc2d46befb9b` | [npm](https://github.com/gorazana/core/actions/runs/47325714849/job/145016255414), [pnpm](https://github.com/gorazana/core/actions/runs/47325714849/job/145016256011), [Native](https://github.com/gorazana/core/actions/runs/47325714849/job/145016255904) |
| [47325707781](https://github.com/gorazana/core/actions/runs/47325707781) | push | `b68fc21aa0bc5706ac7540b3c0660c42162d6e4c` | [npm](https://github.com/gorazana/core/actions/runs/47325707781/job/145016352962), [pnpm](https://github.com/gorazana/core/actions/runs/47325707781/job/145016352544), [Native](https://github.com/gorazana/core/actions/runs/47325707781/job/145016353127) |
| [47325698682](https://github.com/gorazana/core/actions/runs/47325698682) | push | `b68fc21aa0bc5706ac7540b3c0660c42162d6e4c` | [npm](https://github.com/gorazana/core/actions/runs/47325698682/job/145016193522), [pnpm](https://github.com/gorazana/core/actions/runs/47325698682/job/145016193574), [Native](https://github.com/gorazana/core/actions/runs/47325698682/job/145016193121) |

All runs are attempt 1 and completed with failure. Each also has a skipped Windows Native cancellation job, which supplies no Windows acceptance result.

## Source provenance

The pull-request run is associated with head `b68fc21`, but its checkout logs identify merge commit `4d07807`. The fetched Git commit metadata confirms that merge has parents `b24b3f6f9df331b8498e3ad0586c41f45a4f3e0f` and `b68fc21aa0bc5706ac7540b3c0660c42162d6e4c` and tree `fb539154edf8440affca7214fceddb833c7583f1`.

That is exactly the same tree as the pushed head and the frozen local source `13b28a5b61a332652736faaf63c460015fff2f03`. Thus the pull-request jobs are merge-checkout evidence with identical source content; the two push runs independently execute the exact head.

## Observed job boundaries

In all npm and pnpm jobs, the CLI unit/execution step passes. The generated-application step then creates an application, installs dependencies, regenerates frontend types and glyphs, and fails at the TypeScript part of the frontend build. The later server build, pinned React-kit application gate and help-transcript stages do not run.

In all Native jobs, the real Wails package-manager routing and Native packaging/task-cancellation steps pass. The installed-target step fails while creating its application: its initial `gorazana new` reaches `npm run build`, which returns exit status 2 for the same Help diagnostics. The later `native@v0.3.0` add, installed Native build and checksum checks do not run. This is not installed-Native acceptance or a Native-provider failure.

The local Prune planning-message regression is separate. These CLI unit commands do not select the moduleops package containing that test, and none of these nine jobs fails on its assertion.

## Actionable source diagnosis

`stubs/scripts/module-discovery.mjs` generates the Core TypeScript declarations from the current `github.com/gorazana/core/http` package. Its `http/help.go` exports HelpItemView and WorkspaceHelpProps and removes the retired checklist, guide and progress transport shapes; HelpSearchResult no longer has `summary`.

The checked-in `resources/js/types/generated.ts` and remaining React HelpProvider, checklist/guide/progress components and pages still expose or consume those retired shapes. Actual generation removes the stale declarations and makes the consumer mismatch visible. ADR-22 R27.4 requires Core Help to contain items/articles only, with route-based authority. The remaining client migration belongs to A4; the Go/content migration was B4. C3 must retain the actual generation/build gate and current types.

The A4 handoff is to migrate the remaining client to the content-only contract, remove the ruled retired behavior and its tests, retain content/route-authority and request-lifecycle controls, regenerate TypeScript, and rerun these unchanged gates and the original generated-package scenario.

## Evidence and scope

`retrieval.json` and the three run/job JSON pairs preserve the retrieved run and step metadata. The nine `job-*.log` files preserve complete decoded job logs. `merge-4d07807.json` preserves the merge-commit/tree metadata. `diagnosis.json` records SHA-256 hashes, actual checkout commits, all stage conclusions, native test-pass lines and exact equivalence to the 33 local TypeScript diagnostics. It also binds the relevant local source files by Git blob and SHA-256.

Retrieval used the authorized `elcomware` GitHub connection for read-only calls. No workflow was rerun and no repository source or pin changed. No Go build or type load ran during this diagnosis. Core verification runs `47325714854` and `47325706128` were not assessed here and receive no conclusion from this report.
