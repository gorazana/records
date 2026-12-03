# Core v0.7.2 release gate — 3 December 2026

**PASS — immutable Core v0.7.2 was published at the exact verified main commit.**
This patch contains the generated-host title correction and the coordinated React
kit pin needed to complete UI Phase 4 acceptance. Its pre-tag release gate passed
all 17 actual verification jobs. Main still matched that commit and the tag was
absent immediately before creation. No existing tag was moved.

| Identity | Value |
| --- | --- |
| Released Core | [v0.7.2](https://github.com/gorazana/core/tree/v0.7.2), `c3fd50a3f501c1532a0b109e79135748fc35e06b` |
| Normal merge | [Core PR 58](https://github.com/gorazana/core/pull/58), source `e3c8a88a57addcd9afa3673ada2b56250813ecbd` |
| Tree | `67d81789f64d15022575303efa68941849fc029d`, identical to the tested PR merge tree |
| Selected React kit and fixture | `b216d7202cede706406aff8d38e17519a9f546e6` |
| Public Go module checksum | `h1:wA/ac5S0T8kvnnrJZX+tYM3aGT2m+8LIdhxpxhnKL54=` |

Exact Go 1.26.11 resolves the public version `v0.7.2` to that Git hash and
`refs/tags/v0.7.2`; [public-go-origin.json](public-go-origin.json) retains the
version, checksums and origin without local cache paths. The complete safe
manual-gate metadata, job results, counts, skips and artifact references are
in [manual-gate.json](manual-gate.json).

This is Core release evidence. Final UI publication separately requires the
complete released-pair npm/pnpm application runs and standard verification
on the UI candidate and resulting main. The older v0.7.1/kit721 proof remains
[separate evidence](../../../ui-react/phase4/core-v0.7.1-2026-12-03/README.md).

## Pre-tag manual gate

**SUCCESS: all 17 required verification jobs passed, with zero failed or skipped verification jobs.** The minor-release helper was skipped separately.

## Exact source and dispatch

- Run: [47075162769](https://github.com/gorazana/core/actions/runs/47075162769), attempt 1; completed 2026-12-03T09:55:24Z.
- Event: `workflow_dispatch`; ref: `refs/heads/main`; workflow: `.github/workflows/ci.yml`.
- Input: `release_minor=false` (boolean). The authenticated dispatch command supplied this input; run REST metadata does not echo inputs. The helper's final skip is separately recorded.
- Commit: `c3fd50a3f501c1532a0b109e79135748fc35e06b`; tree: `67d81789f64d15022575303efa68941849fc029d`.
- Parents: `c55c8e72ba6a454674d0e0098d97c75706544ff5`, `e3c8a88a57addcd9afa3673ada2b56250813ecbd`.
- UI candidate: `b216d7202cede706406aff8d38e17519a9f546e6`. Every one of the 17 checkout logs and all nine artifact records identify the exact source commit.
- Tools: Go 1.26.11; Node 22.23.5; pnpm 10.11.0; Wails 3.0.0; Goravel framework v1.18.0.

## Required jobs

| Job | ID | Result | Observed platform |
|---|---:|---|---|
| go | [144144382400](https://github.com/gorazana/core/actions/runs/47075162769/job/144144382400) | success | Ubuntu / ubuntu-24.04 |
| govulncheck | [144144382508](https://github.com/gorazana/core/actions/runs/47075162769/job/144144382508) | success | Ubuntu / ubuntu-24.04 |
| staticcheck | [144144382517](https://github.com/gorazana/core/actions/runs/47075162769/job/144144382517) | success | Ubuntu / ubuntu-24.04 |
| architecture | [144144382577](https://github.com/gorazana/core/actions/runs/47075162769/job/144144382577) | success | Ubuntu / ubuntu-24.04 |
| ui_contract | [144144382657](https://github.com/gorazana/core/actions/runs/47075162769/job/144144382657) | success | Ubuntu / ubuntu-24.04 |
| Linux packages (generated) | [144144382658](https://github.com/gorazana/core/actions/runs/47075162769/job/144144382658) | success | Ubuntu / ubuntu-24.04 |
| Linux packages (profiles) | [144144382707](https://github.com/gorazana/core/actions/runs/47075162769/job/144144382707) | success | Ubuntu / ubuntu-24.04 |
| Linux packages (lifecycle) | [144144382747](https://github.com/gorazana/core/actions/runs/47075162769/job/144144382747) | success | Ubuntu / ubuntu-24.04 |
| windows | [144144382781](https://github.com/gorazana/core/actions/runs/47075162769/job/144144382781) | success | Microsoft Windows Server 2025 / windows-2025-vs2026 |
| Linux packages (defender-signin) | [144144382865](https://github.com/gorazana/core/actions/runs/47075162769/job/144144382865) | success | Ubuntu / ubuntu-24.04 |
| Linux packages (fakeauth-tenancy) | [144144382916](https://github.com/gorazana/core/actions/runs/47075162769/job/144144382916) | success | Ubuntu / ubuntu-24.04 |
| cli_acceptance / native | [144144382922](https://github.com/gorazana/core/actions/runs/47075162769/job/144144382922) | success | Ubuntu / ubuntu-24.04 |
| cli_acceptance / Windows Native task cancellation | [144144383132](https://github.com/gorazana/core/actions/runs/47075162769/job/144144383132) | success | Microsoft Windows Server 2025 / windows-2025-vs2026 |
| cli_acceptance / cli (ubuntu-24.04, npm) | [144144383155](https://github.com/gorazana/core/actions/runs/47075162769/job/144144383155) | success | Ubuntu / ubuntu-24.04 |
| cli_acceptance / cli (windows-latest, npm) | [144144383289](https://github.com/gorazana/core/actions/runs/47075162769/job/144144383289) | success | Microsoft Windows Server 2025 / windows-2025-vs2026 |
| cli_acceptance / cli (windows-latest, pnpm) | [144144383345](https://github.com/gorazana/core/actions/runs/47075162769/job/144144383345) | success | Microsoft Windows Server 2025 / windows-2025-vs2026 |
| cli_acceptance / cli (ubuntu-24.04, pnpm) | [144144383351](https://github.com/gorazana/core/actions/runs/47075162769/job/144144383351) | success | Ubuntu / ubuntu-24.04 |

**Excluded helper:** [tag_minor_release (144164098473)](https://github.com/gorazana/core/actions/runs/47075162769/job/144164098473) — skipped; it is not included in the 17 verification passes.

## Test counts

| Scope | Pass events | Top-level | Nested | Skips | Failures |
|---|---:|---:|---:|---:|---:|
| Linux complete Go (race) | 3909 | 1552 | 2357 | 8 | 0 |
| Windows complete Go | 3869 | 1545 | 2324 | 10 | 0 |
| Linux appui (subset) | 105 | 51 | 54 | 0 | 0 |
| Windows appui (subset) | 104 | 50 | 54 | 0 | 0 |
| Architecture | 575 | 142 | 433 | 0 | 0 |
| Linux native packaging | 145 | 28 | 117 | 0 | 0 |
| Windows native cancellation | 1 | 1 | 0 | 0 | 0 |

Both full Go suites passed 71 packages and full vet. The Linux suite used the race detector; the Windows suite used the regular test invocation. Counts overlap across jobs and must not be summed as unique tests.

The UI contract passed 103 JavaScript tests across three files, five Go packages, and five concrete Go → Node → Go responses. The gate also passed 11 architecture-base selection tests and 15 vulnerability-policy tests. The scan accepted six exact exception scopes and no unlisted findings.

Each of the four CLI matrix jobs passed eight Go packages, the b216 React lifecycle, fixture add/remove, and repeated-selection identity checks. Both pnpm lanes passed offline frozen follow-up installs. Individual test counts are unavailable from those nonverbose runs. Native packaging's 145 records include real task cancellation once; separate real npm/pnpm Wails-manager invocations also passed.

Windows application/standalone proofs additionally reported eight passing Go package records and two JavaScript tests per generated plain/tenant fixture (four total). Profiles reported three passing packages. Other package-proof logs expose scenario success without per-test totals.

## Linux versus Windows

The pass-set comparison has 70 Linux-only records and 30 Windows-only records, a net difference of 40. Platform-specific Windows tests cover process handles, descendant shutdown, journal identity, junctions and rollback behavior; the platform sets are not simple subsets. The appui difference is exactly one test:
`TestUIPublicationWholeApplicationRebasesExternalRelativeLink`, from [`publication_application_unix_test.go`](https://github.com/gorazana/core/blob/c3fd50a3f501c1532a0b109e79135748fc35e06b/internal/appui/publication_application_unix_test.go), constrained by `//go:build !windows`.

### Skipped tests

These are test-event skips inside successful jobs; no verification job was skipped.

| Test | Linux | Windows | Recorded reason |
|---|---|---|---|
| `TestNativeManagerRealBuild` | skip | skip | real native-manager execution requires the pinned Wails v3.0.0 CLI |
| `TestNativeManagerRealBuildFailureCleansAdapter` | skip | skip | real native-manager execution requires the pinned Wails v3.0.0 CLI |
| `TestNativeManagerRealDevCleansAdapterOnCancel` | skip | skip | real native-manager execution requires the pinned Wails v3.0.0 CLI |
| `TestNativePackagingDispatchesExperimentalAndroidPackage` | — | skip | the Android recipe requires Linux amd64 or macOS |
| `TestNativePackagingRealTaskCancellation` | skip | skip | real task cancellation requires the pinned Wails v3.0.0 CLI |
| `TestDatabaseDoctorChildFailureNeverIncludesRawStderrAndKeepsValidPartialOutput` | — | skip | synthetic child uses a local POSIX shell |
| `TestGeneratedModuleBuildsAndRunsTwoTenantFeature` | skip | skip | set GORAZANA_SCAFFOLD_TEST_APP to an app with Defender and Tenancy |
| `TestInspectPostgresSchemaPrivilegesAndSSLMode` | skip | skip | STARTER_INIT_TEST_PG_ADMIN is not set |
| `TestWizardEndToEnd` | skip | skip | STARTER_INIT_E2E_ROOT is not set |
| `TestDetachAccountForeignKeysPostgresSchemaIsolation` | skip | skip | set GORAZANA_TEST_POSTGRES_DSN for the PostgreSQL migration gate |

The real task-cancellation test separately passed in both Linux native packaging and the dedicated Windows job. The Linux native job's two manager invocations enabled the three real-manager cases.

## Artifacts

All nine artifact records identify the exact source commit. Digests below are the GitHub ZIP SHA-256 values. Windows Go results and native ZIP bytes were independently rehashed; other digests are retained from GitHub metadata, with no broad extra hashing.

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| real-package-verification-logs | [15706121607](https://github.com/gorazana/core/actions/runs/47075162769/artifacts/15706121607) | 8518 | `e900520fe56c4a75364fee68cdb16537e9bad8149d8d03ab576047461c29ef8f` |
| core-source-and-go-results | [15705742564](https://github.com/gorazana/core/actions/runs/47075162769/artifacts/15705742564) | 3281413 | `2dad246c388e3d20670df4fa5f41418950be1015e1b26bbcba3c905b09bccd8d` |
| cli-help-windows-latest-pnpm | [15705570995](https://github.com/gorazana/core/actions/runs/47075162769/artifacts/15705570995) | 935 | `8a0c11019ef75813257b3647c149e4818549f9443fdac79806713f3d5ede70da` |
| core-vulnerability-report | [15704947732](https://github.com/gorazana/core/actions/runs/47075162769/artifacts/15704947732) | 97329 | `da72ae7f8bab1387f5cac970800abed169c4300df8a42dc5e129ea592cca2ea1` |
| cli-help-windows-latest-npm | [15704713895](https://github.com/gorazana/core/actions/runs/47075162769/artifacts/15704713895) | 935 | `b97c89d468d70c8d9a06388beeb387fb00b631ecba60535ea0aa86b58cae47ca` |
| cli-help-ubuntu-24.04-pnpm | [15704647121](https://github.com/gorazana/core/actions/runs/47075162769/artifacts/15704647121) | 914 | `f960043fa75be3a14593c986fa3d4539c26c9223eb6277ae96d003e13a5620f3` |
| native-linux | [15704611165](https://github.com/gorazana/core/actions/runs/47075162769/artifacts/15704611165) | 24727963 | `0c9f37ca856836624e95c5b027ee2a51134dbcef5bcc8c8a89963d1d6a2289f3` |
| windows-core-go-results | [15704013124](https://github.com/gorazana/core/actions/runs/47075162769/artifacts/15704013124) | 208990 | `0d895f4e43a31d4fe7e4cef4ce73c18d17d64ee48888dd732a3cd077cae27c75` |
| cli-help-ubuntu-24.04-npm | [15703479680](https://github.com/gorazana/core/actions/runs/47075162769/artifacts/15703479680) | 914 | `8b01967ad13d145daa48b0c543d643ce098a14f582b85f3c41f42f0880f5bd2c` |

Native contained-file checksums were independently verified against SHA256SUMS:

- `artifacts.json`: 265 bytes; SHA-256 `2b293f64e3762805a6c7edb6ea191eb71d8247e71a186f43aa1ba88b47359b2e`.
- `cli-native-linux-amd64-local.deb`: 24839216 bytes; SHA-256 `d39b6e555e4e03d54ba62e09afc32669b6ec10bbe47de052a067ad4bf026cd44`.

## Post-tag verification

**PASS: all 18 verification and proof jobs at the immutable v0.7.2 tag.**
The later tag-push runs use the same Core commit and tree as the pre-tag gate
above. [tag-verification.json](tag-verification.json) retains their exact run,
job, checkout, platform, count and artifact identities.

| Tag workflow | Run | Verification result |
| --- | --- | --- |
| Core | [47081219566](https://github.com/gorazana/core/actions/runs/47081219566) | 11 of 11 PASS |
| CLI | [47081219569](https://github.com/gorazana/core/actions/runs/47081219569) | 6 of 6 PASS |
| Anonymous public installation | [47081219621](https://github.com/gorazana/core/actions/runs/47081219621) | 1 of 1 PASS |

The Core reusable-CLI job and minor-release helper are conditionally skipped
and excluded from these 18 passes. The separate CLI workflow supplies all
six CLI results. Test-event counts overlap across jobs and are not a unique
test total.

The [anonymous installation job 144165368787](https://github.com/gorazana/core/actions/runs/47081219621/job/144165368787)
explicitly removes GitHub credentials and private-module bypass settings,
resolves public Core v0.7.2, installs `cmd/gorazana@v0.7.2`, checks the binary's
module provenance, and passes Defender sign-in plus authenticated `/api/me`
without Tenancy. It provides actual-tag installation evidence in addition to
the earlier public module-origin check. No unit-test count is inferred from
that end-to-end proof.

All ten tag-artifact digests in the JSON are **GitHub metadata digests**. These
tag archives were not independently rehashed for this record. The two
independently rehashed pre-tag archives remain identified in the earlier
Artifacts section.
