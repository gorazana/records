# Bare application bootstrap correction

## Observed failure

The unchanged generated-package scenario on Core `f19d852558ea1b15dedea4bba75344d133d76553` failed at the first `testbench init`, before the generated Go helper or any feature/pair test executed. The CLI intentionally discarded key-generation output. A separate unchanged-CLI diagnostic left an owned fixture, and ordinary `go build .` reported `bootstrap/app.go:63:14: undefined: configureUI`.

The full scenario failure, its exact command/environment and unchanged companion heads are retained in `../independent-generated-f19d852/receipt.json` and `generated.log`. The bounded diagnostic is in `key-diagnostic.receipt.json` and `diagnostic-app-build.log`. Key output was not exposed.

## Change

Commit `1fe2a9b51078a057bbd5462d266dcb5771119f9c`, tree `2a0355288450433af32589ae1487078e69abca57`, adds only an eight-line production stub `stubs/bootstrap/ui.go.stub`. It defines the existing R21 hook without configuring an adapter. The actual kit installer may replace this Core-published file using its existing exact-digest ownership check. Described pages without a configured kit still fail in unchanged `uihttp.Finalize`.

The other three files are focused tests and fixture coverage. No initializer, installer transaction, runtime policy, key-output handling, package pin, companion source or scenario mode changed.

## Executed proof

Exact source `1fe2a9b`, focused outer `go test -race`: **6 top tests, 8 subtests, 2 packages PASS; zero fail/skip.** The source remained clean. Command/environment, counts and SHA256 of the raw JSON events are in `receipt.json`; full events are in `tests.jsonl`.

- The actual published bare application compiled with ordinary `go build`; fresh and testbench processes generated their keys and returned finalized registry observations.
- A real described contribution with no kit exited 1 and reported `core.ui.missing_configuration`.
- The real `Use` transaction replaced and claimed the published no-kit source with the kit fixture template for npm and pnpm; repeated installation stayed idempotent.
- Edited and unrecorded no-kit files were refused before any external command; a late preparation failure preserved source and ownership.
- Existing key secrecy and concise setup-output regressions passed unchanged.

The UI transaction proof used controlled subprocess responses and the checked kit fixture. It is not acceptance of a remote kit install. Child application builds were ordinary builds; the outer tests used race instrumentation. The independent generated-bench helper and complete standalone/mixed/real-provider scenario still need the unchanged script rerun on composed source.

Independent read-only review by `/root/testbench_recovery`: PASS on exact source, no reviewer builds. Parent composed the same tree as `15772983468b7dfcb4ec3bf2091083848b401536` and published Core PR152; publication provenance is parent-owned.
