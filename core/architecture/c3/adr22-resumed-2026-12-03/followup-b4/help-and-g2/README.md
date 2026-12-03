# Core C3 Help and G2 verification

The composed tree was clean at `34e3f40f42803adec7f1439c3990be974dd7d408` for both bounded G2 comparisons. The Help component tests ran against the client changes committed as `9d54f4af1d5d087021761c91be6f4b4b4939357f`. This commit is a parent of the composed tree. The seven component test files, changed production components, generated article type, Vitest fixture/configuration and npm lock were checked byte-for-byte against both commits.

## Bounded G2

| Baseline | Incompatibilities before published-tag filter | Published changes | Missing migration records | Identifiable cohort-only rules |
| --- | ---: | ---: | ---: | ---: |
| PR base `b24b3f6f9df331b8498e3ad0586c41f45a4f3e0f` | 398 | 394 | 0 | 0 |
| Main `1ea0e811ee096c77a08da8f50e36b662b67f20e3` | 489 | 489 | 0 | 0 |

Both comparisons used tag `v0.7.2` at `c3fd50a3f501c1532a0b109e79135748fc35e06b`. Go typed 100 of 102 current packages, including 84 public packages. The held projection in `github.com/gorazana/core/testbench` prevented that package and its dependent `github.com/gorazana/core/cmd/gorazana` from type-checking. The comparison omitted the same package paths from the historical side. The JSON files list the concrete compiler errors. The full architecture gate remains open.

The overlay invokes the repository's historical package loader, incompatible-API comparison, published-tag filter, published-table preservation, migration release validation, and exact Breaking-line and rule lookup. It writes a diagnostic JSON file and does not edit a checker or allowance. Each invocation ran from `/workspace/scratch/f71682a25aad/core-tooling22` after sourcing `../c3-work/c3-env.sh` for Go 1.26.11. The runner used a temporary Go cache view for disk space.

```bash
GOCACHE=/tmp/c3-acquisition-g2/cache \
GORAZANA_ARCHTEST_BASE=b24b3f6f9df331b8498e3ad0586c41f45a4f3e0f \
C3_GO_API_REPORT=/tmp/c3-acquisition-g2/pr-base.json \
go test -overlay /tmp/c3-acquisition-g2/overlay.json -count=1 \
  -run '^TestC3LocalBoundedG2$' -v ./testing/archtest

GOCACHE=/tmp/c3-acquisition-g2/cache \
GORAZANA_ARCHTEST_BASE=1ea0e811ee096c77a08da8f50e36b662b67f20e3 \
C3_GO_API_REPORT=/tmp/c3-acquisition-g2/main.json \
go test -overlay /tmp/c3-acquisition-g2/overlay.json -count=1 \
  -run '^TestC3LocalBoundedG2$' -v ./testing/archtest
```

The receipt contains the command logs, emitted JSON files, overlay configuration and the exact overlay Go source under `g2/`. For a new checkout, map the virtual package file in that configuration to the saved `checker-overlay.go` and set the report output to an existing writable directory.

## Help component

The runner used Node 22.23.5 and Vitest 3.2.7. The application staging directory `/tmp/c3-acquisition-help/app` held the repository's published stubs and `core/resources` layout. The dependency directory was copied from an existing pinned installation. The runtime versions and file hashes are in `help/provenance.json`. The backend contract came from PR 123, head `5e793807ad0a3ccc7f9cab20e95347fc2c8e307b`; the release guidance is `337bdaeb23180e96aca48f4be8d46db277516754`.

| Evidence | Source exercised | Result |
| --- | --- | --- |
| `help/route-red.log` | New four-field fixture and published route key, old client lookup | The expected GET for `access.invitation` was missing. One selected test failed. |
| `help/response-red.log` | Corrected client lookup, old panel | The four-field response reached the panel and its read of `guides.map` threw. One selected test failed. |
| `help/help-green.log` | Client, panel and four-field type at `9d54f4a` | All 100 tests in seven Help component files passed. This includes the existing unsafe-markup, safe-link and scoped-heading tests. |

```bash
# Run from the published-layout application staging directory.
npm test -- core/resources/js/components/Help/Help.test.tsx -t 'opens the four-field article'
npm test -- --maxWorkers=1 core/resources/js/components/Help/Help.test.tsx -t 'opens the four-field article'
npm test -- --maxWorkers=1 core/resources/js/components/Help/
```

The regression checks the article key in the requested URL, rendered HTML, the table-of-contents link targeting the rendered heading, and absence of a feedback write. The broader A4 checklist, guide, progress, feedback, optional HTML article-page and authorized-only link consumers still need integration with their owning modules. The component suite is a subset of the frontend test surface.

## Generated article type

The actual tygo command ran from `/workspace/scratch/f71682a25aad/core-acquisition22` using the Core HTTP package from the client commit's parent. The HTTP source was unchanged in the client and composed trees. The configuration specifies its package and output file. The generator produced `help/http.generated.ts` with an empty diagnostic log. Only the `HelpArticleView` declaration from that output was applied to the client mirror.

```bash
/workspace/scratch/21f5df764368/bin/tygo generate \
  --config /tmp/c3-acquisition-help/article-tygo.yaml
```

The resulting declaration contains `key: string`, `title: string`, `html: string`, and `toc: HelpHeadingView[]`. Its bytes match the declaration in `resources/js/types/generated.ts` at both commits. The binary checksum and embedded module build information are in the provenance file.
