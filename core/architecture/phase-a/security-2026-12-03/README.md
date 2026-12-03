# C3 security renewal evidence — 3 December 2026

This collection records fresh dependency compatibility and vulnerability
observations for [Core `b4e0f9184d61c16f4230e10aceffd40baeadd4eb`](https://github.com/gorazana/core/tree/b4e0f9184d61c16f4230e10aceffd40baeadd4eb),
the source published in [Core PR #55](https://github.com/gorazana/core/pull/55).
The accepted source tree is `e0fe03e5dceb1a21faeb1c97f4c9bf9abeb2d168`.
The source scan and compatible builds began with a clean tracked checkout of
that exact commit. [Accepted-source metadata](accepted-source.json) and every
command's adjacent status file preserve the source identity and module hashes.

The toolchain is **Go 1.26.11**, with **govulncheck v1.10.0**. Node **22.23.5**
was present; these commands performed no frontend or Wails build. All seven
Goravel modules remain **v1.18.0** in every captured graph. The Core module
inputs did not change during any command.

## Results

| Check | Observed result | Evidence |
| --- | --- | --- |
| Compatible selected modules and full dependency graph | PASS, exit 0; all seven Goravel pins remain v1.18.0, no main-module replacements | [selected modules](compatible-modules.log), [graph](compatible-graph.log), [pin checks](compatible-pins.json) |
| Install the pinned scanner | PASS, exit 0; installed module version and binary hash recorded | [status](govulncheck-install.status.json), [toolchain identity](toolchain.json) |
| Minimum fixed logging graph resolution | PASS, exit 0 | [stdout](minimum-fixed-log-get.log), [stderr](minimum-fixed-log-get.stderr), [status](minimum-fixed-log-get.status.json), [selected modules](minimum-fixed-log-modules.log), [graph](minimum-fixed-log-graph.log), [pins](minimum-fixed-log-pins.json) |
| Minimum fixed logging graph compilation | FAIL, exit 1: Goravel references removed `otellog` APIs | [compiler stderr](minimum-fixed-log-build.stderr), [status](minimum-fixed-log-build.status.json) |
| Fully patched OTel graph resolution | PASS, exit 0 | [stdout](full-otel-get.log), [stderr](full-otel-get.stderr), [status](full-otel-get.status.json), [selected modules](full-otel-modules.log), [graph](full-otel-graph.log), [pins](full-otel-pins.json) |
| Fully patched OTel graph compilation | FAIL, exit 1: the same removed `otellog` APIs | [compiler stderr](full-otel-build.stderr), [status](full-otel-build.status.json) |
| Compatible Goravel log instrumentation build | PASS, exit 0 | [stdout](compatible-log-build.log), [stderr](compatible-log-build.stderr), [status](compatible-log-build.status.json) |
| Compatible Core `go build ./...` | PASS, exit 0, without a VCS-stamping override | [stdout](compatible-core-build.log), [stderr](compatible-core-build.stderr), [status](compatible-core-build.status.json) |
| Full source/symbol vulnerability scan | Completed, exit 0; four advisory IDs across six exact module/version scopes remain | [complete JSON](govulncheck.json), [stderr](govulncheck.stderr), [status](govulncheck.status.json), [summary](govulncheck-summary.json) |
| Conversion of that same JSON into text and traces | Exit 3: known findings remain | [report](govulncheck.txt), [status](govulncheck-convert.status.json) |
| Existing exact exception policy evaluated against the captured stream and actual scanner status | PASS; six allowed scopes, no unlisted or unused exceptions | [evaluation](exception-gate-evaluation.json) |

`govulncheck` JSON mode returning zero means that analysis completed. The
converted report and exact-scope policy evaluation establish the finding
outcome. The text report was converted from the captured JSON; it was not
produced by another source scan. The database timestamp reported by the fresh
scan is `2026-11-24T15:56:00Z`.

## Findings retained by the fresh scan

| Advisory | Exact module | Version | Module findings | Package findings | Symbol findings | First fixed version |
| --- | --- | --- | ---: | ---: | ---: | --- |
| [GO-2026-6508](https://pkg.go.dev/vuln/GO-2026-6508) | `go.opentelemetry.io/otel/exporters/otlp/otlplog/otlploggrpc` | v0.20.0 | 1 | 6 | 15 | v0.21.0 |
| [GO-2026-6615](https://pkg.go.dev/vuln/GO-2026-6615) | `go.opentelemetry.io/otel/sdk/log` | v0.20.0 | 1 | 3 | 14 | v0.21.0 |
| [GO-2026-6974](https://pkg.go.dev/vuln/GO-2026-6974) | `go.opentelemetry.io/otel/sdk` | v1.46.0 | 1 | 1 | 1 | v1.47.0 |
| [GO-2026-6974](https://pkg.go.dev/vuln/GO-2026-6974) | `go.opentelemetry.io/otel/sdk/log` | v0.20.0 | 1 | 0 | 0 | v1.47.0 |
| [GO-2026-6974](https://pkg.go.dev/vuln/GO-2026-6974) | `go.opentelemetry.io/otel/trace` | v1.46.0 | 1 | 1 | 2 | v1.47.0 |
| [GO-2026-6975](https://pkg.go.dev/vuln/GO-2026-6975) | `go.opentelemetry.io/otel` | v1.46.0 | 1 | 2 | 0 | v1.47.0 |

Totals are **6 module, 13 package, and 32 symbol findings**. The logging-SDK
scope for GO-2026-6974 is module-only and remains independently represented.
The complete JSON includes advisory definitions and the source inventory.
The converted text includes the scanner's example call traces. Finding level
records the scanner's reachability result; this collection does not claim an
independently demonstrated exploit in a deployed application.

## Exact-pin compatibility conflict

The minimum experiment selects log API, logging SDK, and gRPC logging exporter
**v0.21.0** while retaining the compatible stable tracing/metrics generation.
The full experiment selects stable OTel API/SDK modules **v1.47.0**, including
the now-stable logging API/SDK, and logging exporters **v0.23.0**. All requested
module arguments are in the corresponding graph-resolution status files.

Both graphs resolve successfully. Both subsequent builds of
`github.com/goravel/framework/telemetry/instrumentation/log` fail on
`otellog.Value`, `StringValue`, `KeyValue`, and `String` references in Goravel
v1.18.0. These are compiler failures after resolution, with no main-module
`replace` directives and no Goravel source edits.

The [Goravel source identity record](goravel-source-identity.json) verifies
the cached mapper, handler, and telemetry logger files against the GitHub blob
identities fetched from the upstream v1.18.0 tag during preflight. The source
links are [mapper.go](https://github.com/goravel/framework/blob/v1.18.0/telemetry/instrumentation/log/mapper.go),
[handler.go](https://github.com/goravel/framework/blob/v1.18.0/telemetry/instrumentation/log/handler.go),
and [telemetry/log.go](https://github.com/goravel/framework/blob/v1.18.0/telemetry/log.go).

The fixed gRPC logging exporter and logging SDK v0.21.0 require log API
v0.21.0. Root OTel v1.47.0 requires log API v1.47.0; the fixed tracing SDK and
trace API require this root generation. The selected graphs preserve the
resulting version requirements. This evidence supports an exact-pin
compilation conflict, rather than an unreachability claim.

## Module inputs and unchanged compatible graph

| Graph | Module file | Sum file |
| --- | --- | --- |
| Compatible Core source | [compatible.mod](compatible.mod) | [compatible.sum](compatible.sum) |
| Minimum patched logging | [minimum-fixed-log.mod](minimum-fixed-log.mod) | [minimum-fixed-log.sum](minimum-fixed-log.sum) |
| Fully patched OTel | [full-otel.mod](full-otel.mod) | [full-otel.sum](full-otel.sum) |

The compatible files are byte-identical copies of Core's committed module
inputs. Their SHA-256 values are:

- `go.mod`: `2af8f1b601ba5f126d760109738775650b4c72027d9f468f86423fb94c8c7640`
- `go.sum`: `5c18b052f9892354e7039512ec4bda9402a31a810506f19efcdd436b0bd83cad`

These also match the compatible inputs in the
[1 December record](../security-2026-12-01/README.md). The new commands were run
on the newer checker commit named above. This collection therefore refreshes
source/compatibility evidence without changing Core dependency versions.

## Evidence handling and reproduction

Each status file records the executed argument vector, exit code, UTC start
and finish times, source commits before/after, Core module hashes before/after,
and stream hashes. Named placeholders replace task-local absolute paths in
published streams and command vectors. Raw stream hashes remain in the status
files; each stream states whether normalization changed it. The complete
`govulncheck.json` is byte-identical to the captured scanner stdout.

Inherited telemetry overrides were removed by key for each command:
`OTEL_RESOURCE_ATTRIBUTES`, `OTEL_TRACES_SAMPLER`, and
`OTEL_TRACES_SAMPLER_ARG`. Their values and other inherited environment values
are not recorded. Source scanning and compatible builds used read-only module
resolution. Go workspace selection and automatic toolchain switching were
disabled. Resource limits only bounded process concurrency/memory use.

To reproduce, use a disposable checkout of the exact Core commit, Go 1.26.11,
and govulncheck v1.10.0. Substitute the checkout for `${CORE_CHECKOUT}` and
this directory for `${EVIDENCE_DIR}` in the status-file commands. The
`${GOPATH}/bin/govulncheck` placeholder identifies the installed pinned scanner.
Alternate graph `.mod`/`.sum` files are external inputs used through
`-modfile`; Core's own module files remain the compatible pair. Re-run graph
resolution before interpreting a compiler failure as compatibility evidence.
A later vulnerability database can produce a different finding set.

Verify the published file bytes with:

```sh
sha256sum --check checksums.sha256
```

[The manifest](manifest.json) identifies every evidence file and its digest.
Exception reasons and expiry are maintained in
[Core's security policy](https://github.com/gorazana/core/blob/b4e0f9184d61c16f4230e10aceffd40baeadd4eb/docs/security/vuln-exceptions.md).
Core test-suite and CI acceptance belong to the relevant Core PRs. The source
scan's scope is the root module's `./...` packages; it does not include separate
nested fixture modules or generated Wails application module graphs.
