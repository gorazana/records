# Core B4 integration of #118, #122 and #123

Source worktree: `/workspace/scratch/f71682a25aad/core-observation22`. The integration started at `11bf266c83c538bcea7ddd3fdd84aebf32e43365`. The full six-package run and final route-file verification were performed at the specific commits below. The later parent composition already contains `3c058b7`.

| Source | Published head | Local merge |
| --- | --- | --- |
| #118 Help actor fixture | 27746849ee7cda01c44425fbad6880f66e27a43c | 854e00ae97c7e48e9b12445952b851f227e956c5 |
| #122 fail closed after late registry writes | 2ea471791b01b4ec4430e8be59da59064558136c | cabe4d95af6b8851f2ad764ad5feb3e3d38c3eb4 |
| #123 Help article wire | 5e793807ad0a3ccc7f9cab20e95347fc2c8e307b | 8b8fccc56a9ad93fb0ff8a50d3ce96cd63934bc8 |
| Generated Core route helper | 3c058b7b8c9457b80534581c1f9ad7f50f6c549d | One generated TypeScript line after the three merges |

## Verification

At `8b8fccc`, all six packages passed under the race detector, followed by vet and staticcheck. Counts are Go test pass events, so the inclusive total includes both top-level and nested tests. No tests were skipped or failed.

| Package | Top-level passes | Passes including subtests |
| --- | ---: | ---: |
| module | 81 | 503 |
| http/pipeline | 11 | 35 |
| ui | 28 | 163 |
| workspace/http/controllers | 18 | 82 |
| workspace/providers | 4 | 27 |
| internal/appui | 59 | 147 |
| **Total** | **201** | **957** |

`six-packages.race.jsonl.gz` contains the unabridged original JSON event stream. `counts.json` records its uncompressed SHA-256 and the results. `checks/original-terminal-receipt.txt` documents the exact commands, successful terminal status, and the limits of the original vet/staticcheck receipts. The two later cache-related logs are labeled separately.

## Request authorization and article rendering

The endpoint at `workspace/providers/routes.go` registers semantic key `core.help.article`, Goravel route `core.workspace.help.article`, and `GET /api/help/articles/{key}`. `TestWorkspaceRoutesPreserveNamesMethodsAndConditionalSearch` inspects the client route from the owning application's finalized registry and verifies its owner, method, path and `key` parameter.

`workspace/http/controllers/help_article.go` sets `Cache-Control: no-store` and calls `readHelpArticle` from `help_reader.go` before opening the body. `TestHelpArticleEndpointRechecksPermissionBeforeReadingContent` and `TestHelpArticleEndpointDoesNotReuseARevokedGrant` verify Gate decisions, 404 for denied/hidden articles, that a revoked permission prevents another body read, and the successful response's four fields `key`, `title`, `html`, `toc`. The locale and translation test uses two applications. The declaration, rendering and missing-content tests cover both required locale files, selected content, escaped Markdown, and the 64 KiB limit. `focused-passing-events.jsonl` extracts their actual test result events.

## Late registry writes

`module/registry.go` joins a late error into the finalized registry status. #122 makes `Enabled`, `NamedRoutes`, `NamedRoute`, and `RouteOwner` consult that status. The tests `TestRuntimeReadersRejectLateContributionsWithoutCrossingApplications` and `TestHTTPReadersRejectLateRegistryWrites` exercise late route callbacks and contributions, the previously healthy runtime readers and an unaffected second application. The HTTP-side coverage includes GET/HEAD route rules and the client route table. Both test families are in the focused and raw event files.

## Generated route proof

`route/core-only.log` is the raw terminal output from the final route check at `3c058b7`; its fixture code is included as `route/generated_test.go`. It boots a generated Core-only Go application with an explicit nonconfiguring UI callback, invokes the actual artisan generator in check/write/check order, and reads the resulting route helper. All three calls reported that generated routes were current. `route/core-only.ts` matches the committed route helper byte-for-byte. The configured React host had a separate verification in write/check order at `8b8fccc`; its raw output and generated helper are `route/react-host.log` and `route/react-host.ts`. Both forms publish the Help article route. The React host additionally publishes its UI schema route.

This bundle covers these published Core changes and the generated helper. The parent is running wider composition checks separately.
