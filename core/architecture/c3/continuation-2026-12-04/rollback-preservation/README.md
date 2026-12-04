# Incomplete module rollback preservation

The source review of the separate D4 error-boundary concern found an inherited data-preservation defect. `session.undo` refuses to overwrite an independently recreated original path and reports that the moved folder remains in staging. Its subsequent `session.close` nevertheless removed that stage, including the original folder and the recovery journal.

Commit `85ac3855e6a37edebce3ff7a4bc24b9ed14aa8d1`, tree `b295fcbe536cc56076f6b51c6ee560650107e54e`, fixes only this cleanup decision and adds one regression test file. The base is the frozen D4 concern `c32a199076d20c10d64617504495abfcc9711a3b`. A private session flag records restoration failure separately from the original operation failure. Cleanup retains the stage after incomplete restoration and still releases the generator lock. Successful operations and complete rollbacks retain their original stage-removal behavior. No journal schema, public API or D4 boundary source changes.

## Failure control

Clean commit `98a49dae27c4f3438be4730b465ce6674762acf1`, tree `7832b04587ee20434abc3c57319988e714861115`, contains the same regression bytes with the original `session.go` from the D4 base. It differs from the fixed commit only in `session.go`.

The old source **failed as expected** in both the public Prune and Remove paths, at the assertion that incomplete rollback must retain its recovery journal: two failed subtests, one failed top-level test and one failed package. This failed run is preserved in `old-source-red.jsonl`; it is not reported as a passing test run.

## Fixed source

The fixed source passed **13 top-level tests and eight subtests in one package**, under `-race -count=1`, with no failures or skips. The new regression checks exact original source bytes in staging, independent obstruction bytes at the original location, and a readable journal. A subsequent session, ordinary recovery and forced recovery all refuse the unresolved conflict without changing the retained tree or leaving the generator lock held. Moving the obstruction aside allows ordinary recovery to restore the full pre-operation tree, preserve the independent copy and clear the pending transaction.

The other twelve existing controls cover normal successful pruning/removal, complete rollback after verification failure/interruption, interrupted-command recovery, stale-lock and later-edit refusal, and preservation of watched edits during update rollback.

Both source worktrees remained clean and unchanged throughout. `receipt.json` contains exact commands, versions, environment, source/tree identities, source and log hashes, and the explicit red/green distinction. `fixed-source-green.jsonl` is the complete passing event stream. Both stderr files are empty. `run.py` is the external evidence harness; no build overlays, wrappers or VCS-stamping overrides were used.

This proof is limited to focused module transaction tests. It does not replace the composed architecture gate, full Core suite or generated-package integration scenario.

Independent source review by `c3_release_audit` passed on the exact fixed commit. The reviewer checked both rollback callers, cleanup and later/forced recovery, and read the red/green receipt without running builds. Parent source review also passed before composition.
