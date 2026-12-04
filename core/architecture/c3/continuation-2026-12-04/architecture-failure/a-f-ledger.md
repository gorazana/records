# C3 architecture A/F source audit

**Base:** `a85314201f51e2a9a232d36b12c02378032a470d`. This audits 64 of the 139 new findings in the actual Core architecture run. The candidate has not been built or tested. Counts below describe expected effects from source inspection, not an acceptance result.

## Prepared narrow corrections

| Concern | Findings | Correction and limit |
|---|---:|---|
| Scoped-store fake and contract suite | 5 | Classify only `contracts/tenancy/fake` and `contracts/tenancy/contracttest` as testing. C-4 and the proposed structure require these helpers; R27.3 requires the final port now. Production imports still fail A-7, lookalike paths stay L1, and helper/external-test edges stay in A-5. |
| Package documentation | 3 | Move the existing package sentence into a proper `doc.go`; declare L1 for the port and testing for its two helpers. |
| Three high-layer facade reads | 3 | Read the identical Goravel `foundation.App` value directly in purge input, Inertia route projection and workspace sign-in. `facades.App()` returns that exact value; `facades.Config()` calls its `MakeConfig`. Do not use Goravel `facades.App()`, which panics for nil. A missing-app purge regression protects the fail-closed result. |

Expected scoped delta: **11 fixed, 53 remain**. Expected remaining A-1=21, A-3=2, A-5=26, A-6=4. No baseline, peer, API, or R30 source changes.

The existing protocol collector excludes testing-context code. Consequently its errors inventory should lose only `sample.cleanup.unavailable` and `sample.store.unavailable`. Those are fixture literals; root owns the snapshot update. Public Go declarations are unchanged.

## Remaining owner decisions or source redesign

### `module` → `module/manifest`: 5 A-1 findings

ADR-22 R13 explicitly keeps `module/manifest` at L2 and standard-library-only; target architecture §2 agrees. ADR-19 Decision 4 requires the manifest types in the final module API, but the current exact peer table has no `module → module/manifest` edge. Reclassifying manifest to L0 contradicts the binding ruling. The owner must authorize that exact same-layer edge or define a replacement public package shape; this patch does neither.

### Retained root contracts → final security port: 2 A-1 plus 2 A-3 findings

`contracts/access.go` and `contracts/api.go` now use final `security.Permission` as required for step 5. The old consumer ports remain until security step 14, while A-3 permits L1 to import only L0. An A-1 peer alone would not solve A-3. The owner must specify the transition dependency or relocate the retained ports. No alias, duplicate permission type or premature port rewrite is introduced.

### New same-layer runtime edges: 14 A-1 occurrences

These are exact new dependencies under the current package-layer table. A broad peer allowance would hide unrelated imports. Each edge requires the owner to identify the approved composition/helper boundary or require a narrow source redesign. The feature-test dependency retrieves the real `jobs:work` command and must retain that assertion.

| Source file | Imported package |
|---|---|
| `console/module_purge_target.go:11` | `github.com/gorazana/core/console/moduletools/catalogue` |
| `console/module_purge_target.go:12` | `github.com/gorazana/core/console/moduletools/purge` |
| `console/moduletools/moduleops/observation.go:9` | `github.com/gorazana/core/console/moduletools/catalogue` |
| `console/moduletools/moduleops/toolchain.go:11` | `github.com/gorazana/core/console/moduletools/catalogue` |
| `http/featuretest/browser.go:22` | `github.com/gorazana/core/console` |
| `http/pipeline/validation.go:9` | `github.com/gorazana/core/http` |
| `providers/module.go:5` | `github.com/gorazana/core/workspace/providers` |
| `uihttp/startup.go:20` | `github.com/gorazana/core/http/pipeline` |
| `workspace/database/migrations/tenant/workspace.go:6` | `github.com/gorazana/core/database` |
| `workspace/http/controllers/help_article.go:14` | `github.com/gorazana/core/http` |
| `workspace/http/controllers/help_markdown.go:11` | `github.com/gorazana/core/http` |
| `workspace/http/controllers/help_reader.go:12` | `github.com/gorazana/core/http` |
| `workspace/http/controllers/help_reader.go:13` | `github.com/gorazana/core/http/pipeline` |
| `workspace/http/controllers/sign_in.go:7` | `github.com/gorazana/core/http` |

### Tooling → runtime catalogue: 4 A-6 findings

R13 says helpers shared by in-application commands and the CLI must be pure and live in L0–L2; file operations belong under `internal` and reach L4 through explicit inputs. The current CLI doctor and upgrader import L4 catalogue for live observation and lock types. Moving them needs a defined pure wire/model boundary and tooling execution boundary. Mapping catalogue as tooling or allowing these imports would violate R13. Existing wire names and real checks must remain unchanged.

| Source file | Exact use |
|---|---|
| `cmd/gorazana/doctor_observation.go` | `catalogue.Registrations`, `DecodeLock` |
| `cmd/gorazana/utilities.go` | `catalogue.Run` for real stage-1 `module:check`, `ObserveLive` |
| `internal/appupgrade/release.go` | `catalogue.Registrations`, `ObserveLive` |
| `internal/appupgrade/retained_v072.go` | `catalogue.Lock`, `RetiredSourcePath` |

### All 26 A-5 pairs remain real new pairs

Decision 6 is already implemented: identity is the directed top-level pair (plus severity), independent of file/line/import count. All 26 reported pairs are absent from the 44 unique directed pairs in the existing baseline. The checker deliberately includes external test imports using `ForTest` ownership. Rebaselining, excluding tests or changing pair identity is not justified.

There is a concrete tension with the required tests: ADR-19 Decision 5 and ADR-22 R19/R22 endorse `testing/fakes.App` with the real module registry; the resulting `module → testing → module` pair is new and forbidden. The owner must decide the exact testing graph policy or its replacement source shape. Retain current failures until ruled.

| New directed pair | Representative source |
|---|---|
| `authz -> testing` | `authz/permission_registration_test.go:14` |
| `console -> authz` | `console/module_purge.go:17` |
| `console -> contracts` | `console/demo_seed.go:16` |
| `console -> database` | `console/demo_seed.go:17` |
| `console -> facades` | `console/module_describe.go:10` |
| `console -> http` | `console/routes_generate_test.go:19` |
| `console -> module` | `console/demo_seed.go:19` |
| `console -> testing` | `console/demo_seed_fixture_test.go:19` |
| `database -> module` | `database/owned.go:8` |
| `facades -> module` | `facades/modules.go:3` |
| `facades -> subjects` | `facades/subjects.go:5` |
| `http -> console` | `http/featuretest/browser.go:22` |
| `http -> testing` | `http/client_registry_test.go:15` |
| `http -> ui` | `http/client_registry_test.go:16` |
| `installer -> module` | `installer/installer.go:26` |
| `internal -> module` | `internal/apppackages/composition_keys.go:12` |
| `internal -> ui` | `internal/appui/config.go:10` |
| `module -> testing` | `module/config_test.go:15` |
| `profiles -> module` | `profiles/profiles_test.go:8` |
| `subjects -> module` | `subjects/binding.go:7` |
| `testing -> module` | `testing/archtest/rules_package_manifest.go:16` |
| `testing -> subjects` | `testing/fakes/app.go:14` |
| `ui -> module` | `ui/help_test.go:17` |
| `ui -> testing` | `ui/help_test.go:19` |
| `workspace -> testing` | `workspace/http/controllers/help_reader_fixture_test.go:17` |
| `workspace -> ui` | `workspace/http/controllers/help_article_test.go:27` |

## Planned focused proof (waiting for Go slot)

- New embedded-policy tests: accepted test helpers, forbidden production imports, near-name paths still L1, external-test/helper cycles retained, accurate Layer docs required, fixture-only error strings omitted.
- Existing layer, cycle-baseline and folder-doc regressions.
- Purge nil-app and existing purge authority controls; HTTP client-route/host-tenant controls; workspace published/unusable sign-in-route tests.
- Parent owns the final composed Core architecture run against `916e35fb1548cd051475a1ff9541d8063a3262f1` and all broad gates.

## Exact evidence ledger

The sibling `architecture-a853142-a-f-audit.json` retains all 64 raw findings, original source locations, origin commits and subjects, classification, binding references, and explicit unvalidated status. `architecture-a853142-a-f-audit-input.json` is the untouched source/blame input. This review changes no Records entry and grants no overall acceptance.
