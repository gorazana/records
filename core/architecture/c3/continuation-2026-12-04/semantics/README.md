# C3 architecture semantics evidence

The three authored commits are `1d94d605aeb01f38b05e3f3474b3277833c32ddd` (D-5), `f9a0457945f76ce9344099d75299da489a3efb0e` (B-1) and `c3a750fb232bf59d058f02b541b979c77af803cc` (B-7), based on `f9cdc83bf0cac1762082e888da3beb9038fe228d`. Final source tree: `e1870406037d6ed25b47ad9525dd743ebb686462`. The worktree was clean and unchanged during each immutable final check.

## Proven checks

- D-5 original-checker regression control: expected failure in four new cases. The corrected checker passes 4 top-level / 29 subtests under the race detector, including the old controls. This initial source check is identified separately from the final immutable check.
- Final focused race selection: 45 top-level / 186 subtests in five packages, zero failures/skips.
- Final complete purge package race: 25 top-level / 13 subtests, zero failures/skips.
- Final actual `audit.checkSurface`: zero findings. Final actual B-1/B-7/D-5: zero unbaselined findings. The two diagnostic harness tests passed against the immutable source, using a full load of 274 package variants, 86 public packages and 1054 source files with no exclusions or errors.
- Public source comparison against main `916e35fb1548cd051475a1ff9541d8063a3262f1` and published `v0.7.2`: exactly three additional Core field removals, 511 required Core changes matched by 511 exact Core records, no missing evidence. Four unchanged companion records are separate, giving 515 total release-table entries. Only the catalogue and purge API snapshots changed.

## Evidence boundaries

`receipt.json` lists exact commands, environments, logs and source states. `b1-field-renames.json` records 130 object-bound identifier edits across 35 Go files. `b1-source-replay-proof.json` replays those edits and checks exact formatted output for 34 files; the remaining file is the explicitly tested shared wire-label validator. The four historical v0.7.2 fixtures and migration guard remain unchanged. The lock schema and JSON keys remain unchanged.

`b1-baseline-provenance.json` records seven literal relocations and 36 deleted occurrences (35 identifiers plus one consolidated label), reducing B-1 from 815 to 779. B-7 remains 210 entries with one exact historical product-label relocation. No new baseline allowance or exception was added. D-5 changes no baseline.

The reused supplementary API report helper compares Core declarations only. Its two `CohortOnly` flags belong to external companion declarations; `b1-api-reconciliation.json` preserves and explains them. The four companion records have their separate published-source evidence and were not removed. The actual surface checker passed.

The source was independently reviewed: D-5 by the parent, and B-1/B-7 by the testbench agent and parent. These are source reviews, not additional test executions.

This evidence does not claim that the later composed C3 branch passed the complete repository race suite, full architecture gate, paired companion acceptance, UI contract gate or Windows release gate. Those remain parent-owned acceptance work. The original failing/interrupted runs remain separate evidence.
