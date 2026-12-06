# Core v0.8.0 — owner-only cleanup inventory

Snapshot of main `1732258b21761fb34f91f35c1bc6329e2555caa2` after #109 and #54 merged. No branch, pull request or tag has been changed by preparing this record.

- 516 commits reachable from the exact main commit, fully paginated to the initial commit.
- 168 remote branches at inspection: main + 159 merged non-main branches + 8 branches not proven merged.
- 158 merged branches are deletion candidates after superseded PR closure; keep `release/v0.8` by default under the existing release-branch retention rule. It is included in the merged inventory but separately marked retain.
- Of the 33 original superseded slice PRs, GitHub already marked 19 merged during #54 integration: #63, #64, #65, #66, #70, #72, #73, #74, #75, #78, #81, #82, #83, #88, #91, #101, #105, #106, #108.
- Only 14 still open and all of their head commits are reachable from main: #80, #84, #85, #86, #87, #92, #93, #97, #102, #103, #104, #107, #115, #120. Close only those with “Included in #54”; do not close newly created PRs.
- Keep all 8 non-ancestor branches and any branch which changed, is protected, or is the head/base of an open PR at execution.

## Files

- [merged-branches.tsv](merged-branches.tsv): full names and exact SHAs, with retention disposition.
- [superseded-open-prs.tsv](superseded-open-prs.tsv): exact remaining open PR heads and bases.
- [not-merged-branches.tsv](not-merged-branches.tsv): non-ancestor refs, keep.
- [cleanup-core.sh](cleanup-core.sh): dry run by default; explicit --apply closes only the recorded PRs and deletes only unchanged, merged, unprotected branches without open PR dependencies. The release branch is retained unless the owner explicitly adds --include-release. It backs up the branch tips; no tags are ever deleted.

## Owner commands (after release and companion acceptance)

From a fresh clone or downloaded snapshot of these records files (all TSVs beside the script):

```bash
bash cleanup-core.sh
# Review all candidates and retained branches, then explicitly:
bash cleanup-core.sh --apply
```

A fresh anonymous Core Git clone is used to re-check ancestry; authenticated `gh` is used solely for the owner-approved close/delete operations. Nothing is deleted by the dry run. Do not run concurrently with branch writers.
