# C3 simulated-major fixture verification

This is the historical bounded proof at the source below. The later R29
stand-in replacement and current continuation status are recorded in the
[parent index](../README.md).

Source commit: `16d179f29859fb524522f483514ca2040acdf441`. Fixture tree: `26ef0fed31bc3cba08fdd92f94d1d6ad37c3e536`.

The previous fixture, copied by Git blob from `7f4657b2502af2738e9d89d6eb8cc1d97db68c37`, fails to compile against current Core on its nine removed module/permission names (`before-fixture.log`). The updated fixture compiles all nine packages (`after-fixture.log`), and full nested-module vet passes (`committed-fixture-vet.log`).

The unchanged `TestGeneratedPackageMigratesToSimulatedMajor` passes after the immutable commit (`committed-harness.jsonl`): actual current generation, actual major import/range rewrite, and actual generated-package build, vet and tests. All original assertions are intact. `harness/` preserves the exact seven source/test files used plus two unchanged helper functions; `source-receipt.json` checks their bytes against the committed source.

The source harness was temporarily placed in `cmd/upgradefixturecheck` so the existing test's `../..` source-root lookup is unchanged. It has been removed from the worktree. This bounded proof does not claim the whole CLI package loads: the unrelated schema-1 automatic stand-in projection still blocks `testbench`, `cmd/gorazana` and complete architecture loading.

Commands used exact Go 1.26.11, GOMAXPROCS=2, GOCACHE=/workspace/scratch/1df10443455f/go-cache and GOFLAGS=-p=2.

```sh
go test -p=2 -mod=mod -modfile=/workspace/scratch/1df10443455f/core-v2-check/after.mod ./...
go vet -p=2 -mod=mod -modfile=/workspace/scratch/1df10443455f/core-v2-check/after.mod ./...
go test -json -count=1 -run '^TestGeneratedPackageMigratesToSimulatedMajor$' ./cmd/upgradefixturecheck
```

The first two commands run in `testing/fixtures/core-v2`. Their external modfile sets the explicit local Core replacement and leaves the tracked fixture go.mod untouched. The last runs at the repository root after restoring the preserved harness. Earlier cold-cache commands were interrupted; one initial harness setup had an unused import, fixed before the passing runs. Those attempts are not acceptance evidence.

The separate original direct stand-in race suite at `7f4657b` passed 10 top-level tests and eight subtests, zero failures/skips, plus vet. Its preserved logs are [the race stream](testbench-standins-race.jsonl.gz) and [stderr](testbench-standins-race.stderr.gz). No stand-in source was changed by this commit.
