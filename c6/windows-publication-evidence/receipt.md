# C6 independent Windows publication evidence

Date: 2026-12-06 (UTC). Execution: GitHub-hosted Windows only.

This receipt verifies the linked-publication timeout mechanism and the exact Windows fix below. It does not certify a later complete Core release candidate or authorize merges, tags, or releases.

## Immutable inputs

| Input | Git commit |
| --- | --- |
| Released Core baseline | `1732258b21761fb34f91f35c1bc6329e2555caa2` |
| Core Windows fix | `d38d833fbcbab2d13463df00a391b394f9f93129` |
| Defender | `25b2289a18d6bca8e6dbba2d877c6faeab62c45b` |
| Tenancy | `e1f986ddfab5a41a977ef2160c902ad8e258a42d` |

The package replays used Go 1.26.11, Goravel 1.18.0, Node 22.23.5, and the exact checked-out Core `.github/scripts/verify-windows.ps1`.

## Results

| Proof | Hosted result | Evidence |
| --- | --- | --- |
| Baseline regression | **RED as expected**: actual assertion failure, 1 failed / 0 skipped | [Run 47661584647, job 146120096941](https://github.com/gorazana/records/actions/runs/47661584647/job/146120096941); [full log](logs/regression-red-47661584647.log) |
| Identical regression suite on fix | **GREEN**: 63 passed / 0 failed / 0 skipped | [Run 47662293544, job 146122332614](https://github.com/gorazana/records/actions/runs/47662293544/job/146122332614); [full log](logs/regression-green-47662293544.log) |
| Released Core diagnostic replay and controlled timeout | **PASS**; natural failure did not recur, controlled timeout reproduced | [Run 47661404721, job 146119533079](https://github.com/gorazana/records/actions/runs/47661404721/job/146119533079); [full log](logs/diagnostic-47661404721.log) |
| Uninstrumented fixed-Core Defender/Tenancy pair | **PASS**: routes generated, package tests completed, testbench reset completed | [Run 47662293544, job 146122332364](https://github.com/gorazana/records/actions/runs/47662293544/job/146122332364); [full log](logs/defender-pair-47662293544.log) |

The baseline and green runs use the [same recorded test file](https://github.com/gorazana/records/blob/5061af93026f4930910c9e40153e6793ab3ec7b1/c6/windows-publication-regression/package-paths-linked.test.mjs). The named delayed-inspection test failed after 3,280 ms on the baseline because `sources.notes` remained present while `publications.notes` was absent. The identical test passed after 4,595 ms on the fix. The complete green suite also passed the junction, missing/malformed/mismatched ownership, and failed-discriminator denial controls.

## Native inspection evidence

The fresh released-Core package replay passed with the original 3,000 ms budget and unchanged admission rules. Access inspections took **2,171 ms** and **284 ms**; Tenancy inspections took **283 ms** and **260 ms**. All returned `SymbolicLink`, with accepted linked records and equal target/recorded realpaths.

The separate controlled fixture used a real symbolic link to the same Defender checkout and a matching lock. Its normal native inspection took **318 ms** and admitted the publication. Adding a four-second delay only to the fixture's copied PowerShell helper produced actual **ETIMEDOUT after 3,014 ms**, status `null`, signal `SIGTERM`, and empty stdout/stderr. The admission then returned false, retaining `sources.access` and omitting `publications.access`, although both resolved paths were exactly:

```text
D:\a\records\records\defender
```

The product helper and the 3,000 ms baseline budget were unchanged. See [controlled receipt](controlled-probe-receipt.json) and [selected native/admission events](probe-events.jsonl). Selected events omit duplicated full lock bodies; the original artifact contains the complete JSONL and lock/inventory snapshots captured before rollback.

**The historical Defender release failure did not retain a discriminator exception. The controlled timeout proves this failure mechanism; it does not prove the historical failure's cause.**

## Fixed-Core pair and retained artifacts

The uninstrumented pair used the exact Core Windows-fix, Defender, and Tenancy commits above. It generated both Access and Tenancy routes at 14:49:40 UTC and completed testbench reset at 14:53:49 UTC. The archived Core diff was empty. Generated route/type output was written into the disposable Defender and Tenancy checkouts, as the testbench normally does.

| Artifact | ID | SHA-256 of ZIP |
| --- | --- | --- |
| [Baseline RED](https://github.com/gorazana/records/actions/runs/47661584647/artifacts/15992926727) | 15992926727 | `f3cd34caccb9263d870d8a1d78eea8064576092d569ebbff1ae9d97a2921cb52` |
| [Diagnostic](https://github.com/gorazana/records/actions/runs/47661404721/artifacts/15992659439) | 15992659439 | `7545886df8ee600134d7ec1e648cbbaaa57046b5d9839ad21b61b1894ee4b276` |
| [Regression GREEN](https://github.com/gorazana/records/actions/runs/47662293544/artifacts/15993177835) | 15993177835 | `9521c72b3498ffbb1e03ff6aeeb0cbc4db78ed9b2b5a77aee396580274a49fe0` |
| [Fixed-Core pair](https://github.com/gorazana/records/actions/runs/47662293544/artifacts/15993309419) | 15993309419 | `deff20a7903cea23cabbe4d32066ec7d10c7172c1d68568edbfa78891c889b47` |

Actions artifacts expire on 2026-12-20. Complete decoded job logs are archived alongside this receipt; the pair's PowerShell transcript alone omitted native-process stdout.

Workflow source commits in records: diagnostic `e5b34192b9e8c19a3b1b375a4bd3ba2edadfe64b`; RED `5061af93026f4930910c9e40153e6793ab3ec7b1`; GREEN/pair `abadbd7a837b56c145c188a8b6ecc8428ed55b39`. All writes were confined to the isolated records evidence branch. No local tests or product-repository writes were performed by this independent verification.
