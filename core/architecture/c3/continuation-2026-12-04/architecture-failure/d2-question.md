## C3 actual architecture gate: complete remaining A-rule question (53 enforced findings)

At Core `a85314201f51e2a9a232d36b12c02378032a470d`, the real `archtest.Core` run against `916e35fb1548cd051475a1ff9541d8063a3262f1` reported 139 new findings. This question covers the complete remaining A-rule set after 11 narrow C3 corrections (exact scoped-store fake/contracttest contexts, missing layer docs, three value-preserving removal of facade dependencies). It does not request a baseline refresh or broader test exclusion.

**All 53 are hard failures, none advisory:** A-1=21, A-3=2, A-5=26, A-6=4. `rules_layers.go` uses `add`, which leaves `Warning=false` (`helpers.go:47-86`); `doc.go:68-74` calls `t.Error` for these new records. The actual report logs zero advisory for all these rules.

### 1. Final module API imports its L2 manifest: 5 A-1

Paths: `module/capabilities.go`, `module/core_version.go`, `module/module.go`, `module/registry.go`, `module/version.go`, each importing `module/manifest`.

ADR-19 Decision 4 requires these final manifest types; ADR-22 R13 and target architecture §2 explicitly assign `module/manifest` L2. The current same-layer policy requires an exact peer and has none for `module → module/manifest`. **Should that one exact edge be approved, or what package shape replaces it?** Reclassifying manifest as L0 would contradict R13; the implementation does not do that.

### 2. Retained security consumers import the final permission type: 2 A-1 + 2 A-3

Paths: `contracts/access.go` and `contracts/api.go`, each importing `contracts/security` for `security.Permission` in retained consumer ports.

Step 5/ADR-19 Decision 7/R24 require the final permission shape now, while security port replacement is step 14. Both packages are L1; A-3 allows L1 to import only L0. **What exact transition dependency or port relocation is authorized?** A peer alone does not solve A-3; duplicate types and compatibility aliases are excluded.

### 3. Other exact same-layer edges: 14 A-1 occurrences

Target architecture §2 and ADR-19 Decision 6 require an explicit reviewed peer. These are exact source edges, not a request for top-level or prefix-wide peers:

| Importing source | Imported package |
|---|---|
| `console/module_purge_target.go` | `console/moduletools/catalogue` |
| `console/module_purge_target.go` | `console/moduletools/purge` |
| `console/moduletools/moduleops/observation.go` | `console/moduletools/catalogue` |
| `console/moduletools/moduleops/toolchain.go` | `console/moduletools/catalogue` |
| `http/featuretest/browser.go` | `console` |
| `http/pipeline/validation.go` | `http` |
| `providers/module.go` | `workspace/providers` |
| `uihttp/startup.go` | `http/pipeline` |
| `workspace/database/migrations/tenant/workspace.go` | `database` |
| `workspace/http/controllers/help_article.go` | `http` |
| `workspace/http/controllers/help_markdown.go` | `http` |
| `workspace/http/controllers/help_reader.go` | `http` |
| `workspace/http/controllers/help_reader.go` | `http/pipeline` |
| `workspace/http/controllers/sign_in.go` | `http` |

**Which exact edges are approved composition/helper dependencies, and which require a source relocation/interface boundary?** In particular `http/featuretest/browser.go` gets the real registered `jobs:work` command; deleting that check is not a correction. No blanket same-layer allowance is proposed.

### 4. Tooling imports the runtime catalogue: 4 A-6

| Importing source | Imported L4 surface |
|---|---|
| `cmd/gorazana/doctor_observation.go` | `console/moduletools/catalogue.Registrations`, `DecodeLock` |
| `cmd/gorazana/utilities.go` | `catalogue.Run` (real `module:check --all --stage=1`), `ObserveLive` |
| `internal/appupgrade/release.go` | `catalogue.Registrations`, `ObserveLive` |
| `internal/appupgrade/retained_v072.go` | `catalogue.Lock`, `RetiredSourcePath` |

R13 already says pure helpers shared by CLI and runtime commands belong in L0–L2, and file operations belong in `internal` reached from L4 through explicit inputs; it also forbids a layer, baseline or allow-list workaround. **Please specify the package/API boundary for the shared lock/observation values and tooling execution before these runtime wire types are relocated.** Existing retained-lock wire names, stage-1 validation and live drift checks must remain.

### 5. Twenty-six new directed cycle pairs: 26 A-5

Decision 6 is already implemented in `helpers.go:239`: the identity is the directed top-level pair, independent of location/count. All 26 pairs below are absent from the 44 unique directed pairs in the current baseline. The checker includes external test imports using `ForTest` ownership (`rules_layers.go:213-224`), as its existing tests require.

| New directed pair | Representative source |
|---|---|
| `authz -> testing` | `authz/permission_registration_test.go` |
| `console -> authz` | `console/module_purge.go` |
| `console -> contracts` | `console/demo_seed.go` |
| `console -> database` | `console/demo_seed.go` |
| `console -> facades` | `console/module_describe.go` |
| `console -> http` | `console/routes_generate_test.go` |
| `console -> module` | `console/demo_seed.go` |
| `console -> testing` | `console/demo_seed_fixture_test.go` |
| `database -> module` | `database/owned.go` |
| `facades -> module` | `facades/modules.go` |
| `facades -> subjects` | `facades/subjects.go` |
| `http -> console` | `http/featuretest/browser.go` |
| `http -> testing` | `http/client_registry_test.go` |
| `http -> ui` | `http/client_registry_test.go` |
| `installer -> module` | `installer/installer.go` |
| `internal -> module` | `internal/apppackages/composition_keys.go` |
| `internal -> ui` | `internal/appui/config.go` |
| `module -> testing` | `module/config_test.go` |
| `profiles -> module` | `profiles/profiles_test.go` |
| `subjects -> module` | `subjects/binding.go` |
| `testing -> module` | `testing/archtest/rules_package_manifest.go` |
| `testing -> subjects` | `testing/fakes/app.go` |
| `ui -> module` | `ui/help_test.go` |
| `ui -> testing` | `ui/help_test.go` |
| `workspace -> testing` | `workspace/http/controllers/help_reader_fixture_test.go` |
| `workspace -> ui` | `workspace/http/controllers/help_article_test.go` |

ADR-19 Decision 5 and ADR-22 R19/R22 explicitly endorse `testing/fakes.App` with the real application registry; `module` tests importing `testing/fakes` and testing helpers importing `module` therefore produce a new directed cycle pair under the current inclusive rule. Other pairs likewise come from final registry/contribution consumers and the preserved executable tests.

**What exact testing graph policy and runtime source changes satisfy these 26 pairs?** Current C3 corrections preserve all external-test/helper edges. We will not exclude tests, change pair identity, clone fixtures solely to evade the graph, or rebaseline the new pairs. If the intended policy distinguishes testing contexts, please rule its exact boundary and required negative controls; otherwise identify the approved package boundaries for breaking these source cycles.

The complete 64-record source ledger preserves source locations, originating commits, classifications and binding references. Eleven fixes are independent and continuing; the 53 findings above remain enforced until this complete ruling/source-design question is resolved.
