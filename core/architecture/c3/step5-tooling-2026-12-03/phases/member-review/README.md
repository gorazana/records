# Independent member-removal review

Reviewer: `/root/toolchain`, read-only. Final reviewed source:
`417e26fb1b2b5e4dff6d8bfc0344446f95ef3470`, tree
`b381ebb981dcb44257c3aaba2a24183950fecdaa`. The reviewer used a fresh exact Git
archive and Go 1.26.11. Result: **PASS**, no actionable finding in the corrected
member matching. This correction is included in final catalogue #97, whose
publication/tree linkage is retained in [catalogue-publication.json](../../catalogue-publication.json).

| Existing log | Observed test/subtest results | Meaning |
| --- | --- | --- |
| [Original field RED](catalogue-review-fields-red.jsonl) | Seven failures: six field cases plus their parent | The old matcher failed to report actual removed option fields. |
| [Original interface RED](catalogue-review-member-interface-red.jsonl) | One pass, two failures | An unresolved shallower embedded interface was incorrectly treated as known member selection. |
| [Final original probes](catalogue-review-final-probes-green.jsonl) | Ten passes, no failures/skips | Both original probe files were rerun unchanged against the exact final archive. |
| [Final focused controls](catalogue-review-final-controls-green.jsonl) | Four passes, no failures/skips | Declared type identity and unrelated/shadowed member controls. |

The final probes SHA-256 is
`658169b1c7f3dd09abff04c4561a7ab122bdd877d17cb81f29554e1a72f853c6`;
the final controls SHA-256 is
`90366b0ba3f22ab005d9dbb8b16f48049614fa4882d8e15c4112cd1d695df8c7`.
The reviewer confirmed both original probe hashes were unchanged. No production
edits, broad suite, race run, merge or publication were performed by the reviewer.
These are existing review executions, not new runs during record preparation.
Their events overlap the tested behavior in the final 430-event upgrader suite
and must not be added as distinct coverage.
