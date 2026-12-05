# Completed final-source hosted race suites: 354fd52 / 241c1f3

Both final-source hosted complete Go race suites finished. **Each fails solely on `TestCore`, with the exact 53 previously recorded enforced A-rule findings.** No unrelated test or package failure appears. F-2 is absent. The overall Go gates remain **FAIL**; no architecture baseline, rule, or acceptance threshold was changed.

The single final status observation was **2026-12-04 12:21:51 UTC**. The prior **12:17:01 UTC** pending observation is retained separately and is not rewritten. After observing completed jobs, this diagnosis fetched their final logs and uploaded result archives; it used no further status polling and executed no Go command or tests.

## Source and execution identity

```text
Published head: 354fd52fb0009d61713da25ec8634e0fa54afbb6
Local equivalent: 241c1f34df324048ec7111342c13d91d1532831d
Exact tree: 8232099a25b91ea3c01095d78acfceb3dc77d272
```

| Run / completed Go job | Actual checkout from the job log | Result |
| --- | --- | --- |
| [47331086748 / 145034582163](https://github.com/gorazana/core/actions/runs/47331086748/job/145034582163) | `8248a78a8f6ad542230de75fa3a1d9a3c98d3ec7` | FAIL: TestCore only |
| [47331076153 / 145034546457](https://github.com/gorazana/core/actions/runs/47331076153/job/145034546457) | `39a4b88011a809b7a73e7a3ee876e86d694c4ec3` | FAIL: TestCore only |

Both fetched GitHub commit objects have the final tree above. The original source archives' PAX comments identify those same actual checkout commits. Independently, **all 2,110 tracked source files** in each archive match the final local Git tree by Git blob content hash and executable/symlink mode. Source archives were inspected without extracting or executing their contents.

Both logs show Go **1.26.11** on `linux/amd64` and the actual command:

```text
python3 .github/scripts/verify-go.py --race
```

The preserved final-source wrapper invokes `go test -json -count=1 -race ./...`. The full raw `go-tests.jsonl` output is preserved for each run. These are two distinct hosted executions; their counts must not be summed into one suite or reported as additional local runs.

## Exact counts per run

Both raw JSONL streams independently give the following counts:

| Level | PASS | FAIL | SKIP |
| --- | ---: | ---: | ---: |
| Top-level tests | **2,125** | **1** | **9** |
| Subtests | **5,179** | **0** | **0** |
| Packages | **81** | **1** | **20** |

Each CI wrapper summary agrees: `{"fail": 1, "pass": 7304, "skip": 9}`. The only named failure is `github.com/gorazana/core/testing/archtest.TestCore`; the only failed package is `github.com/gorazana/core/testing/archtest`.

There are no duplicate terminal test events within either run, no build-fail or build-output events, no `WARNING: DATA RACE`, and no process-kill or test-timeout output in either raw stream. The 20 package skips all explicitly report `[no test files]`.

The nine top-level skips cover four opt-in Native controls, three PostgreSQL acceptance controls, the generated-module two-tenant feature acceptance, and the wizard end-to-end acceptance. Their exact test names and emitted reasons are retained in `diagnosis.json`. They are not counted as passes. The downstream complete vet step is skipped in both jobs after the suite failure, so these jobs do not supply a vet PASS.

Seven passing catalogue subtest names in each run embed generated `T.TempDir` paths and therefore differ literally between runs. All original names are retained. The analysis discloses those exact differences and verifies outcome identity after normalizing only the numeric temporary-directory suffixes for the three explicitly named tests. Counts and outcomes are never normalized. No claim of literal identity for every raw subtest name is made.

An independent agent (`/root/testbench_recovery`) re-counted both raw JSONL files read-only and confirmed the totals, sole failure, skips, and absence of duplicate terminal keys, build failures, race warnings, and killed-process output. That review did not run the analyzer, tests, or any build.

## Exact architecture residuals

Both completed TestCore executions report **1,858 active findings**, **3,087 baseline records**, and **53 new records**. All 53 are the already recorded enforced A findings:

| Rule | New enforced records |
| --- | ---: |
| A-1 | 21 |
| A-3 | 2 |
| A-5 | 26 |
| A-6 | 4 |
| F-2 | 0 |

Their full path, line, symbol, and message multisets are identical to the completed local final-source architecture reference in `verification/remaining-core-gates-241c1f3/architecture.findings.txt`. The two hosted record lists are also identical to each other. The reference bytes, per-run extracted finding lists, and full TestCore output are preserved here.

This confirms that the reviewed file consolidation removed F-2 and that no unrelated failure appeared in these two complete final-source suites. It does not resolve the 53 pending A-rule owner decisions or authorize test exclusions, new peer allowances, or baseline regeneration.

## Original artifact integrity

| Run | Source-and-results artifact | Original ZIP SHA256, matched to GitHub |
| --- | --- | --- |
| `47331086748` | `15840995502` | `6aef4615b08591291ede35fc967b53dbf71e6f067561b98a1b91227c74b0db38` |
| `47331076153` | `15840676241` | `412b24751a32e0578a085cc4c643816f3035ed1c55a340753604b5400fb7f2cc` |

Each original ZIP contains exactly `candidate-source.tar.gz` and `go-tests.jsonl`. Both originals and extracted files are retained. The raw JSONL SHA256 values are:

```text
47331086748: 28bdf965fdd47892fe90477302f18088b38a6f943b83f8ebb66f4d17db145b04
47331076153: 20ea011dae6fed2fbc46fcb38b763f10bfdc3b85297c42ebaaa0199fee929d63
```

`artifact-downloads.json` records the file sizes, digests, run and artifact associations. `artifacts-*.json` preserves GitHub's original digest and head ownership. `commit-*.json` preserves checkout/tree provenance. `run-*-completed.json` and `jobs-*-completed.json` preserve the final observed conclusions and steps.

## Reproduction and boundaries

`diagnosis.json` contains the complete per-run counts, skipped test output, source-archive verification, exact residuals, raw terminal-name differences, and provenance. The deterministic analysis can be repeated without a network request or Go invocation:

```text
python3 /workspace/scratch/1df10443455f/verification/hosted-go-final-354fd52/analyze.py
```

`files.sha256.json` hashes all preserved files except itself. The initial pending observations remain unchanged alongside the final evidence. The two earlier local scanner kills, the earlier local race kill, older hosted trees, and complete final hosted vulnerability successes remain separate executions in their respective bundles.

These results do not claim acceptance for skipped integrations, the Help frontend, generated applications, companion cohort, platform packaging, or release tagging. Both overall Core workflow runs concluded failure.
