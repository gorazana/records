# Combined-source repository verification

## Result

The single complete repository invocation exited **1**. It used exact source `b4c73d6f33730d1d7140a38be08e6b437324779b` in the new detached worktree `/workspace/scratch/f71682a25aad/core-resumed-verify2`. The worktree was clean before and after. No tests were disabled, and no source, architecture baseline, or budget was changed.

This receipt applies only to that exact source. It does not validate any subsequent historical-upgrade fix or future integrated source.

## Invocation

Pinned environment was sourced from `/workspace/scratch/f71682a25aad/c3-work/c3-env.sh`. Go was `/workspace/scratch/f71682a25aad/c3-work/toolchain/go1.26.11/bin/go` (`go version go1.26.11 linux/amd64`). The explicit architecture base was `b24b3f6f9df331b8498e3ad0586c41f45a4f3e0f`.

```bash
source /workspace/scratch/f71682a25aad/c3-work/c3-env.sh
export GORAZANA_ARCHTEST_BASE=b24b3f6f9df331b8498e3ad0586c41f45a4f3e0f
cd /workspace/scratch/f71682a25aad/core-resumed-verify2
go test -count=1 -json ./...
```

The exact argv, inherited toolchain settings, stdout/stderr paths and timestamps are recorded in `command.json`. `-count=1` bypassed test-result caching; the pinned compilation/module caches remained available.

Started: 2026-12-03T21:19:54.375364+00:00. Finished: 2026-12-03T21:22:11.470157+00:00. Elapsed: **137.088 seconds**.

## Counts

| Outcome | Packages | Top-level tests | Subtests |
|---|---:|---:|---:|
| Pass | 78 | 1,858 | 4,373 |
| Fail | 3 | 1 | 0 |
| Skip | 19 | 5 | 0 |
| Total | 100 | 1,864 | 4,373 |

The 19 skipped package outcomes are packages with no test files. Passing test events total **6,231**. The two build-failed packages executed no tests.

## Every failure

| Package / test | Observed cause |
|---|---|
| `github.com/gorazana/core/testbench` | Build failure in the held automatic fixture projection, still using removed schema1 fields and contracts. |
| `github.com/gorazana/core/cmd/gorazana` | Transitive build failure; Go JSON identifies `github.com/gorazana/core/testbench` as `FailedBuild`. |
| `github.com/gorazana/core/testing/archtest` / `TestCore` | Fails with `architecture package loading failed (never baselined)`, from those same testbench errors and the held test variant at `fixture_rollback_test.go:108`. |

Exact remaining source areas reported by compiler/package loading:

| Source location | Missing or incompatible schema1 shape |
|---|---|
| `testbench/fixtures.go:30` | `real.Provides.Bindings` |
| `testbench/fixtures.go:33` | `real.Permissions` |
| `testbench/fixtures.go:39` | `real.Requires.Bindings`, `real.RuntimeRequires` |
| `testbench/fixtures.go:41` | `real.Routes` |
| `testbench/fixtures.go:43` | `module.ValidateOwnedRoutePath`, `real.LegacyNames` |
| `testbench/fixtures.go:75` | Old `localPackage` literal fields `Key`, `Group`, `Provides`, `Permissions`, `mod`, `name`, and removed `catalogue.Provides` |
| `testbench/fixtures.go:82` | `p.Provides.Bindings`, `p.Permissions` |
| `testbench/fixture_rollback_test.go:108` | `cfg.Provides.Bindings` |

All observed failures belong to the held automatic-projection blocker. No unexpected failure appeared in this invocation. The architecture package separately recorded 184 passing top-level tests and 715 passing subtests, but `TestCore` cannot validate the repository's architecture rules past the package-loading gate. This is not a green repository or a completed architecture check.

## Existing environment-gated skips

| Test | Recorded skip reason |
|---|---|
| `catalogue.TestSingleStorePostgresAcceptance` | `STARTER_INIT_TEST_PG_ADMIN` unset |
| `scaffold.TestGeneratedModuleBuildsAndRunsTwoTenantFeature` | `GORAZANA_SCAFFOLD_TEST_APP` unset; requires an app with Defender and Tenancy |
| `setup.TestInspectPostgresSchemaPrivilegesAndSSLMode` | `STARTER_INIT_TEST_PG_ADMIN` unset |
| `setup.TestWizardEndToEnd` | `STARTER_INIT_E2E_ROOT` unset |
| `database.TestDetachAccountForeignKeysPostgresSchemaIsolation` | `GORAZANA_TEST_POSTGRES_DSN` unset |

No published companion composition or external PostgreSQL acceptance is established by this run.

## Evidence files

- `source.json`: exact commit, tree, parents, detached worktree and pre-run clean status.
- `command.json`: exact invocation, environment, toolchain and log paths.
- `result.json`: exit code, timestamps, elapsed time, final commit and post-run clean status.
- `stdout.jsonl`: complete Go JSON output; 5,796,086 bytes; SHA-256 `29d741828f28d91630fccf75c2a26e386ffe7825de0cf2002f5a69f218b4e4db`.
- `stderr.log`: complete stderr, empty; SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- `summary.json`: parsed package/test counts, every failed/skipped test and its output, build diagnostics and log hashes.
- `failure-details.txt`: full failure diagnostic output.
- `run.py` and `summarize.py`: reproducible runner and parser. No non-JSON stdout lines were found.
