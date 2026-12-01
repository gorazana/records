# P-A security prerequisite evidence — 1 December 2026

This record preserves dependency compatibility, vulnerability and OTLP endpoint
observations used by the P-A security work. The original commands ran against
[Core `df67fb79977a2df5be03bb57c117822d227dd3f0`](https://github.com/gorazana/core/tree/df67fb79977a2df5be03bb57c117822d227dd3f0)
with modified module files, **Go 1.26.11**, **Goravel v1.18.0** and
**govulncheck v1.10.0**. [The original handoff](handoff-manifest.json) records
that source base and its module hashes. The owner continuation decision was
[recorded at `0d24c2db5d14e48baaf099a8385d478d9d7f61c0`](https://github.com/gorazana/core/blob/0d24c2db5d14e48baaf099a8385d478d9d7f61c0/docs/architecture/owner-decisions.md).

The later [Core security implementation at
`cf89652e9e0ff9c74d64d20d95d1412958da65c8`](https://github.com/gorazana/core/commit/cf89652e9e0ff9c74d64d20d95d1412958da65c8)
uses these prerequisites. **These earlier commands were not run on that later
commit.** This collection does not claim a full Core test-suite pass or a clean
vulnerability scan for a future security PR. Current acceptance belongs to that
PR and its CI results.

## Results and evidence

| Check | Observed result | Evidence |
| --- | --- | --- |
| Compatible dependency resolution and tidy | PASS, exit 0 | [resolution log](compatible-get-workspace.log), [status](compatible-get-workspace.status.json), [tidy log](compatible-tidy.log), [status](compatible-tidy.status.json) |
| Compatible Goravel log instrumentation build | PASS, exit 0 | [log](compatible-log-build.log), [status](compatible-log-build.status.json) |
| Compatible Core build | PASS with environment-only `-buildvcs=false`, exit 0 | [log](compatible-core-build-no-vcs.log), [status](compatible-core-build-no-vcs.status.json) |
| Goravel telemetry tests with inherited telemetry overrides removed | PASS: 304 test/subtest pass events and five package passes; setup has no tests | [verbatim result events](telemetry-tests-clean-env.results.jsonl), [status](telemetry-tests-clean-env.status.json), [stderr](telemetry-tests-clean-env.stderr) |
| Minimum patched log graph resolution | PASS, exit 0 | [stdout](minimum-fixed-log-get.log), [stderr](minimum-fixed-log-get.stderr), [status](minimum-fixed-log-get.status.json) |
| Minimum patched log graph compilation | FAIL, exit 1: Goravel references removed `otellog` APIs | [compiler stderr](minimum-fixed-log-build.stderr), [stdout](minimum-fixed-log-build.log), [status](minimum-fixed-log-build.status.json) |
| Full newer OpenTelemetry graph resolution | PASS, exit 0 | [log](full-otel-get.log), [status](full-otel-get.status.json) |
| Full newer graph, Goravel log instrumentation compilation | FAIL, exit 1: the same removed `otellog` APIs | [compiler log](full-otel-log-build.log), [status](full-otel-log-build.status.json) |
| Full newer graph, wider telemetry build attempt | FAIL, exit 1 at a missing `go.sum` entry; this attempt alone does not prove an API incompatibility | [log](full-otel-framework-build.log), [status](full-otel-framework-build.status.json) |
| Final scan of the compatible graph | Findings remain: four advisory IDs across six module/version scopes | [raw JSON stream](govulncheck.json), [converted text and traces](govulncheck.txt), [summary](govulncheck-summary.json), [scan status](govulncheck.status.json), [converter status](govulncheck-convert.status.json) |
| OTLP endpoint probe before and after | Both commands execute successfully; the pathless URL behavior changes | [probe source](endpoint_probe.go), [before output](endpoint-before.log), [before status](endpoint-before.status.json), [after output](endpoint-after.log), [after status](endpoint-after.status.json) |

The raw JSON scan process exited 0; its converted findings exited 3. The first
status must not be read as a clean vulnerability result. The preserved summary
lists GO-2026-6508, GO-2026-6615, GO-2026-6974 and GO-2026-6975, with their exact
module versions and module/package/symbol findings. Exception scope, expiry and
current enforcement live in Core's security implementation.

Both patched-log experiments resolve their requested dependency graphs. The
actual log-instrumentation compiler failures name `otellog.Value`,
`StringValue`, `KeyValue` and `String` references in Goravel v1.18.0. The
minimum experiment uses log API/SDK/exporter v0.21.0; the full experiment uses
OpenTelemetry v1.47.0 and log exporter v0.23.0. These are compiler outcomes,
not an inference from an unsuccessful download.

## Exact module inputs

| Graph | Module file | Sum file | Purpose |
| --- | --- | --- | --- |
| Compatible | [compatible.mod](compatible.mod) | [compatible.sum](compatible.sum) | Exact copies of the modified Core `go.mod` and `go.sum` used for the final scan and compatible builds |
| Minimum patched log | [minimum-fixed-log.mod](minimum-fixed-log.mod) | [minimum-fixed-log.sum](minimum-fixed-log.sum) | Minimum v0.21.0 log fix attempt with Goravel pinned |
| Full newer OpenTelemetry | [full-otel.mod](full-otel.mod) | [full-otel.sum](full-otel.sum) | v1.47.0 / v0.23.0 graph compatibility attempt |
| Telemetry tests | [telemetry-tests.mod](telemetry-tests.mod) | [telemetry-tests.sum](telemetry-tests.sum) | Compatible graph plus sums required by upstream tests |
| Endpoint before | [endpoint-before.mod](endpoint-before.mod) | [endpoint-before.sum](endpoint-before.sum) | Original v1.44.0 HTTP exporters |
| Endpoint after | [endpoint-after.mod](endpoint-after.mod) | [endpoint-after.sum](endpoint-after.sum) | Compatible v1.46.0 HTTP exporters |

The compatible graph uses stable OpenTelemetry v1.46.0, log modules v0.20.0,
gRPC v1.83.2 and `golang.org/x/net` v0.62.0; Goravel remains exactly v1.18.0.
Its module-file SHA-256 values are:

- `compatible.mod`: `2af8f1b601ba5f126d760109738775650b4c72027d9f468f86423fb94c8c7640`
- `compatible.sum`: `5c18b052f9892354e7039512ec4bda9402a31a810506f19efcdd436b0bd83cad`

Every other input and output hash is in [manifest.json](manifest.json) and
[checksums.sha256](checksums.sha256). The [toolchain release record](toolchain-release.json)
preserves the Go archive version and checksum from the original handoff.

## Environment and evidence boundaries

The first compatible Core build failed while obtaining VCS metadata for binary
stamping, before a successful build was recorded with `-buildvcs=false`.
[The initial log](compatible-core-build.log) and [status](compatible-core-build.status.json)
are retained. That flag addresses the execution checkout's VCS metadata; it does
not disable type checking or change the pinned source/dependency graph. It is
recorded as a reproduction detail, not a requested change to Core CI.

The passing telemetry run removed inherited `OTEL_RESOURCE_ATTRIBUTES`,
`OTEL_TRACES_SAMPLER` and `OTEL_TRACES_SAMPLER_ARG`. Their values are not
published. Its stdout still contains automatic host resource metadata, so the
full `telemetry-tests-clean-env.jsonl` is not published either. The
`telemetry-tests-clean-env.results.jsonl` file copies every original JSONL line
whose `Action` is not `output`, preserving order and bytes. Its manifest entry
records the original full log's SHA-256, the exact selection rule and counts:
620 retained records out of 1,277; 657 output records omitted. It retains all
304 test/subtest outcomes, the five package passes and the setup package's
no-test skip. The failed earlier environment-contaminated run is not included.
No original evidence file was edited, and no command was rerun to create this
collection.

Historical commands retain their original workspace paths. The paths identify
the captured run and must be adapted when reproducing; they are not portable
installation locations.

## OTLP endpoint path behavior

The [probe](endpoint_probe.go) uses local HTTP test servers and records the
request path for trace and metric HTTP exporters. These are the observed paths:

| Endpoint configuration | v1.44.0 traces / metrics | v1.46.0 traces / metrics |
| --- | --- | --- |
| `WithEndpoint(host:port)` with insecure transport | `/v1/traces` / `/v1/metrics` | `/v1/traces` / `/v1/metrics` |
| `WithEndpointURL("http://host:port")`, no path | `/v1/traces` / `/v1/metrics` | `/` / `/` |
| Explicit default URL path | `/v1/traces` / `/v1/metrics` | `/v1/traces` / `/v1/metrics` |
| Explicit custom URL path | `/custom` / `/custom` | `/custom` / `/custom` |
| Explicit root URL path | `/` / `/` | `/` / `/` |

An explicit signal path preserves the expected OTLP HTTP route across these
two graphs. A zero probe exit code means each local export produced a request;
it does not mean the before/after routing behavior is identical.

## Verification and reproduction

From this directory, verify the published bytes with:

```sh
sha256sum --check checksums.sha256
```

For reproduction, use a disposable checkout of the exact original Core source:

```sh
git clone https://github.com/gorazana/core.git gorazana-core-security-proof
git -C gorazana-core-security-proof checkout --detach df67fb79977a2df5be03bb57c117822d227dd3f0
```

Use Go 1.26.11. For the compatible scan/build graph, copy `compatible.mod` and
`compatible.sum` to that checkout as `go.mod` and `go.sum`. For an alternative
experiment, preserve the matching `.mod`/`.sum` pair and substitute its absolute
path in the corresponding status file's `-modfile` argument. Use the archived
`endpoint_probe.go` for the endpoint commands. Keep new output separate from
this record. A reproduction against a newer vulnerability database is a new
scan and may report different advisories.
