#!/usr/bin/env bash
set -euo pipefail
repo=gorazana/core
here="$(cd "$(dirname "$0")" && pwd)"
apply=0
include_release=0
for arg in "$@"; do
  case "$arg" in
    --apply) apply=1 ;;
    --include-release) include_release=1 ;;
    *) echo "Unknown argument: $arg" >&2; exit 2 ;;
  esac
done
for tool in git gh jq; do command -v "$tool" >/dev/null; done
work="$(mktemp -d)"
trap 'rm -rf -- "$work"' EXIT
git clone --quiet --no-checkout --no-tags --filter=blob:none "https://github.com/$repo.git" "$work/core"
git -C "$work/core" fetch --quiet origin '+refs/heads/*:refs/remotes/origin/*'
main="$(git -C "$work/core" rev-parse refs/remotes/origin/main)"
git -C "$work/core" merge-base --is-ancestor 1732258b21761fb34f91f35c1bc6329e2555caa2 "$main" || { echo 'Main no longer contains the verified release; stop.' >&2; exit 1; }
stamp="$(date -u +%Y%m%dT%H%M%SZ)"
backup="$PWD/core-prune-backup-$stamp.tsv"
if (( apply )); then
  gh auth status >/dev/null
  printf 'repository\tbranch\tsha\n' > "$backup"
  echo "Backup: $backup"
fi
while IFS=$'\t' read -r number expected branch base; do
  pr="$(gh api "repos/$repo/pulls/$number")"
  state="$(jq -r .state <<<"$pr")"
  actual="$(jq -r .head.sha <<<"$pr")"
  if [[ "$state" != open ]]; then echo "KEEP closed/merged PR #$number"; continue; fi
  if [[ "$actual" != "$expected" ]] || ! git -C "$work/core" merge-base --is-ancestor "$actual" "$main"; then
    echo "KEEP changed or unmerged PR #$number"; continue
  fi
  echo "CLOSE #$number ($branch) — Included in #54"
  if (( apply )); then gh pr close "$number" --repo "$repo" --comment 'Included in #54 (the merged v0.8.0 cohort); closing this superseded slice.'; fi
done < "$here/superseded-open-prs.tsv"
while IFS=$'\t' read -r branch expected disposition; do
  if [[ "$branch" == main || ( "$branch" == release/* && "$include_release" == 0 ) ]]; then
    echo "KEEP release/default branch $branch"; continue
  fi
  actual="$(git -C "$work/core" rev-parse --verify "refs/remotes/origin/$branch" 2>/dev/null || true)"
  if [[ "$actual" != "$expected" ]] || ! git -C "$work/core" merge-base --is-ancestor "$actual" "$main"; then
    echo "KEEP missing/changed/unmerged $branch"; continue
  fi
  remote="$(gh api "repos/$repo/branches/$(jq -rn --arg branch "$branch" '$branch|@uri')")"
  if [[ "$(jq -r .commit.sha <<<"$remote")" != "$expected" || "$(jq -r .protected <<<"$remote")" != false ]]; then
    echo "KEEP changed/protected $branch"; continue
  fi
  # Refresh every dependency check immediately before a destructive action.
  # In dry-run, known superseded PRs remain open and their refs are displayed
  # as conditional candidates, not silently treated as closed.
  open_refs="$(gh api --paginate "repos/$repo/pulls?state=open&per_page=100" --jq '.[] | [.number,.head.ref,.base.ref] | @tsv')"
  blockers="$(awk -F '\t' -v branch="$branch" '$2 == branch || $3 == branch {print $1}' <<< "$open_refs")"
  if [[ -n "$blockers" ]]; then
    echo "KEEP until open PR(s) $blockers closed: $branch"; continue
  fi
  echo "DELETE $branch @ $expected"
  if (( apply )); then
    printf '%s\t%s\t%s\n' "$repo" "$branch" "$expected" >> "$backup"
    gh api --method DELETE "repos/$repo/git/refs/heads/$branch" >/dev/null
  fi
done < "$here/merged-branches.tsv"
echo "Done. No tags were changed."
