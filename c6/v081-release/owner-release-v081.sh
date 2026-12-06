#!/usr/bin/env bash
# Owner-only release sequence. Review the immutable published copy before running.
# Exact candidate pins are fixed below; pending or failed source CI stops preflight.
# It performs GitHub operations and runs the pinned cleanup; tests run on GitHub.
set -Eeuo pipefail

readonly API_VERSION=2026-03-10
readonly EXPECTED_LOGIN=elcomware
readonly CORE_OLD=1732258b21761fb34f91f35c1bc6329e2555caa2
readonly DEFENDER_OLD=25b2289a18d6bca8e6dbba2d877c6faeab62c45b
readonly TENANCY_OLD=9746b8409b55d84e2f0cfeedac03d96e45e20557
readonly NATIVE_OLD=33a156406edf3a6b688aefb35312f23806027fd2
readonly UI_HEAD=387161ca6267d1759d67487db1d89c58106ece22
readonly UI_RUN=47654088233
readonly CLEANUP_COMMIT=d3ecea78e3b8ef3655f18cc09d1eb2460ceda0f9
readonly CLEANUP_PATH=c6/v080-release

# Reviewed immutable candidates and exact-head CI receipts; all must pass preflight.
readonly CORE_FIX_PR=172
readonly CORE_FIX_HEAD=d38d833fbcbab2d13463df00a391b394f9f93129
readonly CORE_FIX_RUN=47661911245
readonly CORE_CLI_HEAD=5a81469f6c5df92ae80b14c9a0dd50acb247d554
readonly CORE_META_PR=173
readonly CORE_META_HEAD=46bfc0ead70ac54b6728f0eca9e10c8da34305a9
readonly CORE_META_TREE=10b3d33c440c0542ce9dc31d85a10f22b995ad26
readonly CORE_META_RUN=47664920067
readonly DEFENDER_PR=3
readonly DEFENDER_HEAD=f365461f00c610fca97fa778b683ee6379758ca5
readonly DEFENDER_RUN=47663531236
readonly TENANCY_PR=3
readonly TENANCY_HEAD=5c9f8455935ac28c24301d8d29b037043f46c6a4
readonly TENANCY_RUN=47663536678
readonly NATIVE_PR=3
readonly NATIVE_HEAD=1e84a94585a18ed5a5f4a325c9e93d824a770696
readonly NATIVE_RUN=47663442184

die() { printf 'STOP: %s\n' "$*" >&2; exit 1; }
say() { printf '%s\n' "$*" >&2; }
for tool in bash gh git jq; do command -v "$tool" >/dev/null || die "Missing $tool"; done
for name in CORE_FIX_HEAD CORE_CLI_HEAD CORE_META_HEAD CORE_META_TREE DEFENDER_HEAD TENANCY_HEAD NATIVE_HEAD; do
  [[ ${!name} =~ ^[0-9a-f]{40}$ ]] || die "Fill and review $name before execution"
done
for name in CORE_FIX_PR CORE_FIX_RUN CORE_META_PR CORE_META_RUN DEFENDER_PR DEFENDER_RUN TENANCY_PR TENANCY_RUN NATIVE_PR NATIVE_RUN; do
  [[ ${!name} =~ ^[1-9][0-9]*$ ]] || die "Fill and review $name before execution"
done
[[ $CORE_FIX_PR != "$CORE_META_PR" ]] || die 'The fix and metadata PRs must be distinct'

export GH_HOST=github.com GH_PROMPT_DISABLED=1
release_work=$(mktemp -d)
state_log='(no mutations started)'
finish() {
  local status=$?
  rm -rf -- "$release_work"
  if (( status != 0 )); then
    say "Stopped without automatic retries. Inspect GitHub and the receipt: $state_log"
    say 'This sequence is not transactional. Earlier successful merges or tags remain.'
  fi
  exit "$status"
}
trap finish EXIT
api() { gh api --hostname github.com -H "X-GitHub-Api-Version: $API_VERSION" "$@"; }
record() { printf '%s\t%s\t%s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$1" "$2" >> "$state_log"; }
main_sha() { api "repos/gorazana/$1/git/ref/heads/main" --jq '.object | select(.type == "commit") | .sha'; }
tree_sha() { api "repos/gorazana/$1/git/commits/$2" --jq .tree.sha; }
require_main() {
  local actual
  actual=$(main_sha "$1")
  [[ $actual == "$2" ]] || die "gorazana/$1 main moved: expected $2, found $actual"
}
require_tag() {
  local value
  value=$(api "repos/gorazana/$1/git/ref/tags/$2")
  jq -e --arg ref "refs/tags/$2" --arg sha "$3" \
    '.ref == $ref and .object.type == "commit" and .object.sha == $sha' <<< "$value" >/dev/null \
    || die "gorazana/$1 $2 does not have the expected immutable commit target $3"
  say "VERIFIED gorazana/$1 $2 -> $3"
}
require_absent_tag() {
  local repo=$1 tag=$2 status
  # A failed API call alone is not proof of absence. Require its actual HTTP 404.
  if api --include "repos/gorazana/$repo/git/ref/tags/$tag" \
      > "$release_work/tag-response" 2> "$release_work/tag-error"; then
    die "gorazana/$repo $tag already exists; refusing this release step"
  fi
  status=$(sed -n '1{s/\r$//;p;}' "$release_work/tag-response")
  if [[ ! $status =~ ^HTTP/[0-9.]+[[:space:]]404([[:space:]]|$) ]]; then
    cat "$release_work/tag-error" >&2
    die "Could not establish that gorazana/$repo $tag is absent ($status)"
  fi
}
check_pr() {
  local repo=$1 number=$2 head=$3 base=$4 value
  value=$(api "repos/gorazana/$repo/pulls/$number")
  jq -e --arg repo "gorazana/$repo" --arg head "$head" --arg base "$base" \
    '.state == "open" and .merged == false and (.draft | type == "boolean") and
     .base.repo.full_name == $repo and .base.ref == "main" and .base.sha == $base and
     .head.repo.full_name == $repo and .head.sha == $head and .mergeable != false' \
    <<< "$value" >/dev/null || die "PR gorazana/$repo#$number changed, is closed, or cannot merge"
  PR_BRANCH=$(jq -er .head.ref <<< "$value")
  PR_DRAFT=$(jq -r .draft <<< "$value")
}
required_jobs() {
  case $1 in
    core) cat <<'JOBS'
go
architecture
Resolve Step-5 Go cohort (defender)
Resolve Step-5 Go cohort (tenancy)
Resolve Step-5 Go cohort (native)
Resolve Step-5 Go cohort (ui-react)
Real PostgreSQL and shared-lock race
staticcheck
govulncheck
Linux packages (generated)
Linux packages (defender-signin)
Linux packages (fakeauth-tenancy)
Linux packages (lifecycle)
Linux packages (profiles)
windows
ui_contract
cli_acceptance / cli (ubuntu-24.04, npm)
cli_acceptance / cli (ubuntu-24.04, pnpm)
cli_acceptance / cli (windows-latest, npm)
cli_acceptance / cli (windows-latest, pnpm)
cli_acceptance / native
cli_acceptance / Windows Native task cancellation
JOBS
      ;;
    defender) printf '%s\n' 'testbench (landlord)' 'testbench (tenancy)' windows ;;
    tenancy) printf '%s\n' 'testbench (defender)' 'testbench (fakeauth)' windows ;;
    native) cat <<'JOBS'
verify
windows
package_linux / linux / amd64 / npm
package_windows / windows / amd64 / npm
package_darwin / darwin / arm64 / pnpm
package_android / android / arm64 / npm
package_ios / ios / arm64 / pnpm
JOBS
      ;;
    ui-react) printf '%s\n' kit renderers installation ;;
    *) die "No reviewed job inventory for $1" ;;
  esac
}
check_run() {
  local repo=$1 run=$2 sha=$3 branch=$4 kind=$5 tag_result=$6 value jobs required workflow
  value=$(api "repos/gorazana/$repo/actions/runs/$run")
  workflow=$(api "repos/gorazana/$repo/actions/workflows/ci.yml" --jq .id)
  jq -e --arg repo "gorazana/$repo" --arg sha "$sha" --arg branch "$branch" \
    --arg kind "$kind" --argjson workflow "$workflow" \
    '.repository.full_name == $repo and .head_sha == $sha and .head_branch == $branch and
     .workflow_id == $workflow and .path == ".github/workflows/ci.yml" and
     .status == "completed" and .conclusion == "success" and
     (if $kind == "dispatch" then .event == "workflow_dispatch"
      elif $kind == "main-push" then .event == "push"
      else (.event == "push" or .event == "pull_request" or .event == "workflow_dispatch") end)' \
    <<< "$value" >/dev/null || die "Run $repo/$run is not the required successful exact-head CI"
  required=$(required_jobs "$repo" | jq -R . | jq -s .)
  if [[ $repo != ui-react ]]; then required=$(jq '. + ["tag_minor_release"]' <<< "$required"); fi
  jobs=$(api "repos/gorazana/$repo/actions/runs/$run/jobs?filter=latest&per_page=100")
  jq -e --argjson required "$required" --arg tag_result "$tag_result" \
    '.total_count == (.jobs | length) and
     (.jobs | map(.name) | sort) == ($required | sort) and
     all(.jobs[]; .status == "completed" and
       (if .name == "tag_minor_release" and $tag_result == "skipped" then .conclusion == "skipped"
        else .conclusion == "success" and .runner_group_name == "GitHub Actions" and
          (.runner_name | startswith("GitHub Actions ")) and
          (.labels | index("self-hosted") | not) and
          any(.labels[]; test("^(ubuntu|windows|macos)-")) end))' \
    <<< "$jobs" >/dev/null || die "Run $repo/$run has missing, changed, failed, skipped, or non-hosted required jobs"
  if [[ $repo == core ]]; then
    jq -e '[.jobs[] | select(.name == "windows") | .steps[] |
      select(.name == "Verify linked publication provenance on Windows")] |
      length == 1 and .[0].status == "completed" and .[0].conclusion == "success"' \
      <<< "$jobs" >/dev/null || die "Core run $run did not pass the native Windows publication regression step"
  fi
  say "PASS https://github.com/gorazana/$repo/actions/runs/$run @ $sha"
}
preflight_pr() {
  local repo=$1 number=$2 head=$3 base=$4 run=$5
  require_main "$repo" "$base"
  check_pr "$repo" "$number" "$head" "$base"
  check_run "$repo" "$run" "$head" "$PR_BRANCH" source skipped
}
check_companion_candidate() {
  local repo=$1 head=$2 tag=$3 manifest workflow
  manifest=$(api -H 'Accept: application/vnd.github.raw+json' "repos/gorazana/$repo/contents/module.json?ref=$head")
  jq -e --arg package "github.com/gorazana/$repo" --arg version "${tag#v}" \
    '.package == $package and .version == $version' <<< "$manifest" >/dev/null \
    || die "$repo declares a different release version"
  workflow=$(api -H 'Accept: application/vnd.github.raw+json' "repos/gorazana/$repo/contents/.github/workflows/ci.yml?ref=$head")
  [[ $(awk '$1 == "CORE_CANDIDATE:" {print $2}' <<< "$workflow") == "$CORE_CLI_HEAD" ]] \
    || die "$repo CI does not pin the reviewed Core CLI candidate"
  if [[ $repo == native ]]; then
    workflow=$(api -H 'Accept: application/vnd.github.raw+json' "repos/gorazana/native/contents/.github/workflows/package-proof.yml?ref=$head")
    [[ $(awk '$1 == "repository:" {core = ($2 == "gorazana/core")} core && $1 == "ref:" {print $2; core = 0}' <<< "$workflow") == "$CORE_CLI_HEAD" ]] \
      || die 'Native package-proof.yml does not pin the reviewed Core CLI candidate'
  fi
}
merge_pr() {
  local repo=$1 number=$2 head=$3 before=$4 subject=$5 expected_tree value commit
  require_main "$repo" "$before"
  check_pr "$repo" "$number" "$head" "$before"
  if [[ $PR_DRAFT == true ]]; then
    record "$repo mark ready #$number" "$head"
    gh pr ready "$number" --repo "gorazana/$repo"
    check_pr "$repo" "$number" "$head" "$before"
    [[ $PR_DRAFT == false ]] || die "$repo#$number is still a draft"
  fi
  expected_tree=$(tree_sha "$repo" "$head")
  record "$repo merge attempt #$number" "$head"
  gh pr merge "$number" --repo "gorazana/$repo" --merge --match-head-commit "$head" --subject "$subject"
  value=$(api "repos/gorazana/$repo/pulls/$number")
  jq -e --arg head "$head" '.merged == true and .head.sha == $head' <<< "$value" >/dev/null \
    || die "$repo#$number was not merged at the reviewed head"
  MERGED_SHA=$(jq -er .merge_commit_sha <<< "$value")
  [[ $MERGED_SHA =~ ^[0-9a-f]{40}$ ]] || die 'Unexpected merge commit SHA'
  record "$repo merge #$number" "$MERGED_SHA"
  commit=$(api "repos/gorazana/$repo/git/commits/$MERGED_SHA")
  jq -e --arg before "$before" --arg head "$head" --arg tree "$expected_tree" \
    '.parents | length == 2' <<< "$commit" >/dev/null || die 'Expected an ordinary two-parent merge'
  jq -e --arg before "$before" --arg head "$head" --arg tree "$expected_tree" \
    '.parents[0].sha == $before and .parents[1].sha == $head and .tree.sha == $tree' \
    <<< "$commit" >/dev/null || die "$repo merge ancestry/tree differs from the reviewed candidate"
  require_main "$repo" "$MERGED_SHA"
}
dispatch_ci() {
  local repo=$1 sha=$2 release=$3 response run_value
  require_main "$repo" "$sha"
  record "$repo dispatch attempt release_minor=$release" "$sha"
  response=$(api --method POST "repos/gorazana/$repo/actions/workflows/ci.yml/dispatches" \
    -f ref=main -F "inputs[release_minor]=$release")
  DISPATCH_RUN_ID=$(jq -er '.workflow_run_id | select(type == "number" and . > 0 and floor == .)' <<< "$response")
  [[ $DISPATCH_RUN_ID =~ ^[1-9][0-9]*$ ]] || die 'Dispatch did not return one exact workflow run ID'
  record "$repo dispatch release_minor=$release" "https://github.com/gorazana/$repo/actions/runs/$DISPATCH_RUN_ID"
  run_value=$(api "repos/gorazana/$repo/actions/runs/$DISPATCH_RUN_ID")
  if ! jq -e --arg sha "$sha" \
      '.head_sha == $sha and .head_branch == "main" and .event == "workflow_dispatch"' \
      <<< "$run_value" >/dev/null; then
    # Cancel only the run this helper just created if main raced the dispatch.
    api --method POST "repos/gorazana/$repo/actions/runs/$DISPATCH_RUN_ID/cancel" >/dev/null || true
    die "$repo main changed during dispatch; requested cancellation of $DISPATCH_RUN_ID"
  fi
  say "DISPATCHED https://github.com/gorazana/$repo/actions/runs/$DISPATCH_RUN_ID"
}
new_tag() {
  local repo=$1 tag=$2 sha=$3 response
  require_main "$repo" "$sha"
  require_absent_tag "$repo" "$tag"
  record "$repo tag attempt $tag" "$sha"
  response=$(api --method POST "repos/gorazana/$repo/git/refs" -f "ref=refs/tags/$tag" -f "sha=$sha")
  jq -e --arg ref "refs/tags/$tag" --arg sha "$sha" \
    '.ref == $ref and .object.type == "commit" and .object.sha == $sha' <<< "$response" >/dev/null \
    || die "Unexpected response while creating $repo $tag; inspect GitHub before any retry"
  record "$repo tag $tag" "$sha"
  require_tag "$repo" "$tag" "$sha"
}

say 'Preflight: checking account, immutable source, full hosted CI, and absent release tags.'
login=$(api user --jq .login)
[[ $login == "$EXPECTED_LOGIN" ]] || die "Expected GitHub account $EXPECTED_LOGIN, found $login"
require_main core "$CORE_OLD"
require_main defender "$DEFENDER_OLD"
require_main tenancy "$TENANCY_OLD"
require_main native "$NATIVE_OLD"
require_main ui-react "$UI_HEAD"
require_tag core v0.8.0 "$CORE_OLD"
require_absent_tag core v0.8.1
require_absent_tag defender v0.5.0
require_absent_tag tenancy v0.5.0
require_absent_tag native v0.4.0
require_absent_tag ui-react v0.2.0
preflight_pr core "$CORE_FIX_PR" "$CORE_FIX_HEAD" "$CORE_OLD" "$CORE_FIX_RUN"
preflight_pr core "$CORE_META_PR" "$CORE_META_HEAD" "$CORE_OLD" "$CORE_META_RUN"
[[ $(tree_sha core "$CORE_META_HEAD") == "$CORE_META_TREE" ]] || die 'Combined Core candidate tree changed'
ancestry=$(api "repos/gorazana/core/compare/$CORE_FIX_HEAD...$CORE_META_HEAD")
jq -e --arg head "$CORE_FIX_HEAD" '.status == "ahead" and .merge_base_commit.sha == $head' \
  <<< "$ancestry" >/dev/null || die 'Core metadata candidate must include the complete fix head'
# Companion CI tested this exact CLI. The final Core candidate only relocates
# an unchanged private architecture helper to satisfy the source-file-count gate.
cli_delta=$(api "repos/gorazana/core/compare/$CORE_CLI_HEAD...$CORE_META_HEAD")
jq -e --arg head "$CORE_CLI_HEAD" \
  '.status == "ahead" and .merge_base_commit.sha == $head and
   (.files | map({filename, status}) | sort_by(.filename)) ==
     [{"filename":"testing/archtest/history.go","status":"modified"},
      {"filename":"testing/archtest/surface_patch_version.go","status":"removed"}]' \
  <<< "$cli_delta" >/dev/null \
  || die 'Core metadata candidate changes files outside the reviewed architecture-only relocation'
preflight_pr defender "$DEFENDER_PR" "$DEFENDER_HEAD" "$DEFENDER_OLD" "$DEFENDER_RUN"
preflight_pr tenancy "$TENANCY_PR" "$TENANCY_HEAD" "$TENANCY_OLD" "$TENANCY_RUN"
preflight_pr native "$NATIVE_PR" "$NATIVE_HEAD" "$NATIVE_OLD" "$NATIVE_RUN"
check_companion_candidate defender "$DEFENDER_HEAD" v0.5.0
check_companion_candidate tenancy "$TENANCY_HEAD" v0.5.0
check_companion_candidate native "$NATIVE_HEAD" v0.4.0
check_run ui-react "$UI_RUN" "$UI_HEAD" main main-push none

# Preserve the exact commits/run IDs if an external action later fails.
state_log=$(mktemp "$PWD/gorazana-release-v081.XXXXXX.tsv")
printf 'utc\taction\tresult\n' > "$state_log"
say "Owner receipt: $state_log"

merge_pr core "$CORE_FIX_PR" "$CORE_FIX_HEAD" "$CORE_OLD" 'fix: preserve Windows linked publication inspection'
core_fix_merge=$MERGED_SHA
merge_pr core "$CORE_META_PR" "$CORE_META_HEAD" "$core_fix_merge" 'Release core v0.8.1'
core_release=$MERGED_SHA
[[ $(tree_sha core "$core_release") == "$CORE_META_TREE" ]] || die 'Merged Core tree differs from the verified combined candidate'
dispatch_ci core "$core_release" false
core_run=$DISPATCH_RUN_ID
gh run watch "$core_run" --repo gorazana/core --interval 30 --exit-status
check_run core "$core_run" "$core_release" main dispatch skipped
require_main core "$core_release"
new_tag core v0.8.1 "$core_release"

merge_pr defender "$DEFENDER_PR" "$DEFENDER_HEAD" "$DEFENDER_OLD" '[release:next-minor] Release defender v0.5.0'
defender_release=$MERGED_SHA
merge_pr tenancy "$TENANCY_PR" "$TENANCY_HEAD" "$TENANCY_OLD" '[release:next-minor] Release tenancy v0.5.0'
tenancy_release=$MERGED_SHA
merge_pr native "$NATIVE_PR" "$NATIVE_HEAD" "$NATIVE_OLD" '[release:next-minor] Release native v0.4.0'
native_release=$MERGED_SHA
require_absent_tag defender v0.5.0
require_absent_tag tenancy v0.5.0
require_absent_tag native v0.4.0
dispatch_ci defender "$defender_release" true
defender_run=$DISPATCH_RUN_ID
dispatch_ci tenancy "$tenancy_release" true
tenancy_run=$DISPATCH_RUN_ID
dispatch_ci native "$native_release" true
native_run=$DISPATCH_RUN_ID

# All three run IDs are captured before waiting. Observe every outcome.
release_failed=0
gh run watch "$defender_run" --repo gorazana/defender --interval 30 --exit-status || release_failed=1
gh run watch "$tenancy_run" --repo gorazana/tenancy --interval 30 --exit-status || release_failed=1
gh run watch "$native_run" --repo gorazana/native --interval 30 --exit-status || release_failed=1
(( release_failed == 0 )) || die 'A companion release failed; UI tagging and cleanup were not started'
check_run defender "$defender_run" "$defender_release" main dispatch success
check_run tenancy "$tenancy_run" "$tenancy_release" main dispatch success
check_run native "$native_run" "$native_release" main dispatch success
require_main ui-react "$UI_HEAD"
check_run ui-react "$UI_RUN" "$UI_HEAD" main main-push none
new_tag ui-react v0.2.0 "$UI_HEAD"

require_tag defender v0.5.0 "$defender_release"
require_tag tenancy v0.5.0 "$tenancy_release"
require_tag native v0.4.0 "$native_release"
require_tag ui-react v0.2.0 "$UI_HEAD"
require_tag core v0.8.1 "$core_release"
require_tag core v0.8.0 "$CORE_OLD"
require_main core "$core_release"
require_main defender "$defender_release"
require_main tenancy "$tenancy_release"
require_main native "$native_release"
require_main ui-react "$UI_HEAD"

for file in cleanup-core.sh merged-branches.tsv superseded-open-prs.tsv; do
  api -H 'Accept: application/vnd.github.raw+json' \
    "repos/gorazana/records/contents/$CLEANUP_PATH/$file?ref=$CLEANUP_COMMIT" > "$release_work/$file"
done
record 'core cleanup snapshot' "$CLEANUP_COMMIT"
bash "$release_work/cleanup-core.sh" --apply --include-release
record 'completed' 'Core v0.8.1 and all four companion tags verified; pinned cleanup completed'
say "Completed. Receipt: $state_log"
