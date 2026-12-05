# Hosted Core verification diagnosis: b68fc21

Both requested Core verification runs completed with failure. All 16 completed failing-job logs have been retrieved and preserved here. The causes are the existing 53 unresolved architecture A findings, one F-2 package-file-budget finding, three ST1005 error-message findings, the Prune planning-conflict wording regression, and the Help frontend migration mismatch. No additional failure cause was found in these logs.

This is a separate hosted Core evidence bundle. It does not replace the hosted CLI bundle, the incomplete local full-race architecture result, or the later local remaining-gate receipts. No Go command, build, type load, root source edit, or remote mutation was performed for this diagnosis. The narrowly authorized capitalization source correction was prepared independently in another worktree and is not covered by these historical hosted runs.

## Source provenance

Both runs have event `pull_request`, run attempt 1, and head `b68fc21aa0bc5706ac7540b3c0660c42162d6e4c`.

| Run | Observed Core checkout in every failed-job log | PR ref | Checkout tree |
| --- | --- | --- | --- |
| [47325714854](https://github.com/gorazana/core/actions/runs/47325714854) | `4d07807c2bb286d7944317867354bc2d46befb9b` | `pull/109/merge` | `fb539154edf8440affca7214fceddb833c7583f1` |
| [47325706128](https://github.com/gorazana/core/actions/runs/47325706128) | `f4af7973d0257a0b64a354f9f6172e4108fde0a5` | `pull/160/merge` | `fb539154edf8440affca7214fceddb833c7583f1` |

The first merge's parents are `b24b3f6f9df331b8498e3ad0586c41f45a4f3e0f` and the head; the second merge's parents are `202aee9204d85737df0bff09e8a2db4989d4dac2` and the head. The GitHub commit responses are preserved as `merge-4d07807.json` and `merge-f4af797.json`.

That tree is also the verified local tree of `13b28a5b61a332652736faaf63c460015fff2f03`. Local source references in this analysis are read from that immutable equivalent commit, not from the changing root HEAD. `diagnosis.json` records each referenced Git blob and SHA256.

Every failed log's Core checkout is identified by its `Syncing repository: gorazana/core` section and subsequent `git log -1 --format=%H` output. Companion checkout sections are recorded separately. Successful and skipped job logs were not fetched; their conclusions and step statuses are GitHub job-API evidence only.

## Priority job outcomes

| Job | Run 47325714854 job | Run 47325706128 job | Observed result |
| --- | --- | --- | --- |
| architecture | `145016249511` | `145016219722` | FAIL: TestCore completes and emits the same 54 new records in both runs |
| staticcheck | `145016249522` | `145016220203` | FAIL: the same three ST1005 diagnostics |
| govulncheck | `145016249160` | `145016219900` | SUCCESS in job API, including exception-enforcement and exact-expiring-exceptions steps |
| ui_contract | `145016249362` | `145016219628` | SUCCESS in job API, including concrete UI contracts and response-adoption step |
| go | `145016249667` | `145016219860` | FAIL: Prune assertion and TestCore; subsequent complete vet step skipped |

Each run additionally has five failed Linux package jobs, and three skipped downstream jobs (`windows`, `cli_acceptance`, `tag_minor_release`). Neither run demonstrates downstream Windows, CLI acceptance, release-tag success, or a complete vet result.

## Architecture: actual findings, not a killed process

The standalone architecture jobs run `go test -count=1 -v ./testing/archtest/...` (`.github/workflows/ci.yml:108–110`). They reach and fail TestCore with actual records. The hosted complete Go jobs also reach TestCore and emit exactly the same records; those jobs invoke the complete race suite through `.github/scripts/verify-go.py` (`ci.yml:68–69`).

All four reports have 1,859 total active findings, 3,087 baseline records, and 54 new records. `architecture-findings.txt` preserves the exact 54 new finding lines, without timestamp prefixes.

| Rule | New records | Interpretation |
| --- | ---: | --- |
| A-1 | 21 | Existing layer-direction question |
| A-3 | 2 | Existing contracts/security port-dependency question |
| A-5 | 26 | Existing top-level directed-cycle findings, including external test edges |
| A-6 | 4 | Existing runtime/tooling boundary question |
| F-2 | 1 | `testing/archtest` exceeds the maximum of 15 non-test Go files |

The 53 A records match the previously retained D2 ledger exactly by rule, path, symbol, and detail; only line numbers are excluded from that historical comparison. The four current hosted reports match each other including line numbers. No new B, D, F-5, or G record is present in these reports. These 54 records are enforced errors, not advisory: the emitted lines do not have the `WARNING` prefix, and `testing/archtest/doc.go:68–74` routes them to `t.Error`.

The F-2 rule is the unchanged `count > 15` check in `testing/archtest/rules_layers.go:376–379`. Parent is handling its source-file consolidation independently. The unresolved A findings remain the existing D2 question; this evidence does not authorize peer allowances, test exclusions, or baseline regeneration.

This completed hosted evidence is distinct from the local full-race attempt on the same tree: that local TestCore process was killed before emitting any findings. The hosted result must not be retroactively attributed to the local raw log.

## Staticcheck: three message openings

Both jobs install the pinned `honnef.co/go/tools/cmd/staticcheck@v0.8.2` and report:

| Source location | Diagnostic |
| --- | --- |
| `testbench/selected_checkout.go:60:14` | error strings should not be capitalized (ST1005) |
| `testbench/source_selection.go:38:21` | error strings should not be capitalized (ST1005) |
| `testbench/source_selection.go:53:21` | error strings should not be capitalized (ST1005) |

The later isolated correction is `7909e2f5370c4e848eb35191198f610ba94265b4`, based on `3662d70`, and adds only the lowercase prefix `the ` before each leading `Go`. Exact byte proof and independent source review pass; tests, conditions, arguments, and returns are unchanged. Its receipt is in `verification/testbench-error-capitalization-7909e2f/receipt.json`. No staticcheck rerun was performed by this diagnosis, and the hosted jobs predate that correction.

## Complete Go jobs: known Prune assertion plus architecture

The only named test failures in either complete Go log are:

1. `TestRemoveAndMoveRefuseALockChangedWhilePlanning/prune`;
2. its parent `TestRemoveAndMoveRefuseALockChangedWhilePlanning`;
3. `TestCore`.

The only failed packages are `console/moduletools/moduleops` and `testing/archtest`. The Prune failure is the same `move_add_test.go:285` assertion seen locally: the safe wrapper's text omitted `changed while this command was planning`. Its later one-literal correction is `3662d70aa228a3dc4133f27775d562ffae4d4626`; these hosted runs test its predecessor tree. The logs contain no `WARNING: DATA RACE`, `signal: killed`, or test-timeout panic. This statement describes the fetched output, not unobserved artifacts.

## Linux package gates: all ten stop in the Help frontend

| Scenario | Run 47325714854 job | Run 47325706128 job | Observed stopping point |
| --- | --- | --- | --- |
| profiles | `145016249464` | `145016219725` | First `education` profile application creation, npm build |
| lifecycle | `145016249539` | `145016219867` | Initial `nested/myapp` creation, npm build |
| generated | `145016249632` | `145016219729` | First `testbench init`, npm build |
| defender-signin | `145016249638` | `145016219937` | Initial landlord `new`, npm build |
| fakeauth-tenancy | `145016249713` | `145016219913` | First `testbench init`, npm build |

Every log has exactly the same 33 normalized TypeScript diagnostics as `verification/independent-generated-13b28a5/generated.log`, compared by file, line, column, code, and message: TS7006 ×21, TS2305 ×4, TS2724 ×3, TS2339 ×2, TS18046 ×3. They refer to the Help completion/guide/progress client types and removed search `summary`, whose A4 migration diagnosis is already preserved in the separate CLI bundle. The concrete UI-contract job's success does not imply that the complete generated application frontend builds.

The generated checkout actions use the workflow's existing published companion pins: Defender `ee7fd4801c8220f0bc3a3950e38c9cf1e29f0e8b`, Tenancy `80d81317f5c257f2a6ebcd0ffc72369efeb0ed32` (`ci.yml:210–224`). Those are distinct from the read-only current B5 heads used by the local original scenario. Each action checkout is preserved in the normalized provenance. The jobs stop before substantive paired acceptance; no successful current cohort, sign-in, SQL, lifecycle, or profile acceptance is inferred, and no pin was changed.

## Evidence and reproduction

`run-*.json` contains the two run responses; `jobs-*.json` contains both complete job lists and step conclusions. `job-*.log` contains the 16 complete decoded failed-job logs. `retrieval.json` records the account, retrieval time, source, and completed-failure filter. `diagnosis.json` contains normalized failures, comparisons, source hashes, and checkout provenance. `files.sha256.json` hashes all bundle files except itself.

The deterministic Python normalization can be rerun with:

```text
python3 /workspace/scratch/1df10443455f/verification/hosted-core-b68fc21/analyze.py
```

It reads the preserved evidence and immutable source objects, verifies all stated matches, and writes only normalized files in this evidence directory. It performs no network request or Go invocation.
