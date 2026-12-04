# Unchanged generated-package scenario at 13b28a5

The complete original `generated` scenario was invoked without skips or modes at frozen Core commit `13b28a5b61a332652736faaf63c460015fff2f03`, tree `fb539154edf8440affca7214fceddb833c7583f1`. Defender stayed at `5dec932780757b9b69afd22cd7c174d7c42bfc00` and Tenancy at `f426c4020b4da6018c652bb83f07005a773cf187`; all three sources were clean and unchanged before and after execution. The script, Go helper template and Python regression suite hashes match the original f19d852 attempt exactly.

**Overall result: FAIL**, exit 1, at the first bare bench's frontend build. The scenario ran for about 50 seconds. Its `npm run build` child exited 2 when `tsc --noEmit` rejected the Help consumers. The log contains 33 TypeScript diagnostics: 21 TS7006, four TS2305, three TS2724, two TS2339 and three TS18046. `receipt.json` records every diagnostic and the exact stage status.

Completed stages: seven Python regression tests; exact Go 1.26.11/Node 22 and companion identities; CLI build; plain invoices scaffold and schema-2 assertions; pinned Goravel clone; Core installation; application key generation; migrations; npm dependencies; frontend type generation; glyph generation. The key streams remained discarded. The successful key/migration stages confirm this run passed the original bare-bootstrap failure point.

Not run: adding the generated package, compiling/executing the new Go composition helper, either standalone HTTP feature test, the mixed bench checks, and actual Defender/Tenancy add/replacement. This run supplies no acceptance claim for those later stages.

## Source trace of the build failure

At this exact source, `stubs/scripts/module-discovery.mjs` points Tygo at `github.com/gorazana/core/http`. `http/help.go` now exports the content-only HelpItemView/WorkspaceHelpProps contract and a HelpSearchResult without `summary`. The checked-in `resources/js/types/generated.ts` still advertises removed HelpChecklistView, HelpGuideView and HelpProgressView shapes and the removed search summary. The older HelpProvider, ChecklistCard, HelpPanel and workspace-page consumers still rely on those definitions. Actual generation exposes that mismatch before the first bench is ready.

ADR-22 R27.4 explicitly removes Core completion checks and guide steps and leaves Core Help as items/articles. Commit `ea97351480d0eddc0c0f9dde40e71781cc3512da` changed the Go transport/controller side; `7f4657b` completed article consumers without migrating the remaining checklist/progress consumers. This is a concrete incomplete Help frontend migration. The observed failure is not evidence of a dependency pin, registry or provider-composition failure.

`generated.log` is the complete unedited output, SHA-256 `93cc5ac45b4d6415f637dc79b827acf0c03c54ccb3b2852e8779decee1014666`. The receipt contains the exact bounded command/environment, immutable sources, stage review and diagnostics. The failed original f19d852 attempt remains separately preserved.
