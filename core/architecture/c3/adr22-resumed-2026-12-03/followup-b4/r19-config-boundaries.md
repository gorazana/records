# R19 configuration boundaries — read-only evidence

Date: 2026-12-03. Scope: the two questions in [Core PR54 comment 7392109815](https://github.com/gorazana/core/pull/54#issuecomment-7392109815), also retained in `latest-b4-handoff.json`.

- **Reviewed source:** `9c0d850b80dfd456b4694aefc01f209abb7e0dc6`.
- **Confirmed current source:** `34e3f40f42803adec7f1439c3990be974dd7d408` (`core-tooling22` HEAD when this note was written).
- A read-only `git diff --name-only` confirmed no changes between those commits in the cited configuration, bootstrap, installer, package-add, inspector, manifest, and ADR paths.

**Conclusion: neither question is closed by an existing concrete C3 production path. Both narrow holds remain.** This note records existing authority and missing implementation boundaries; it adds no ruling, policy, or proposed hook.

## 1. Passive Tenancy inspection has no placement-configuration producer

### Existing authority and implementation

ADR-20 R2 (`docs/architecture/adr/20-step5-and-ports-rulings.md`, line 15) places inspection before ordinary module configuration and provider registration/boot. ADR-22 R21 (`docs/architecture/adr/22-step5-rulings.md`, line 387) preserves that diagnostic path and forbids calling `SetupFor` from it.

The current production path is `main` → `RunDatabaseDoctor` → passive `Modules()` → `StoreInspector()` → `InspectTables()`:

- `stubs/main.go.stub`, `main`, line 17: the database-doctor branch returns before `bootstrap.Boot()`.
- `stubs/bootstrap/diagnostics.go.stub`, `RunDatabaseDoctor` at line 16, `storeInspectorFor` at line 39, and `inspectDiagnosticTables` at line 84: no registry or configuration-preparation phase is present.
- `module/providers.go`, `Registry.Providers` at line 32: the owner-bound `ownerConfig` view is created at line 78 during ordinary provider selection/configuration. The passive path does not enter this method.

Application configuration is initialized by importing the application's `config` package (`stubs/bootstrap/app.go.stub`, line 22). `config.Boot()` itself is empty (`stubs/config/app.go.stub`, line 10), so calling it cannot materialize missing module configuration. The database template supplies the ordinary PostgreSQL/SQLite profiles, not Tenancy's placement-server values (`stubs/config/database.go.stub`, line 41).

Core's default inspector deliberately reads already-populated application configuration without replaying environment defaults or module configuration hooks (`console/moduletools/catalogue/doctor_default_config.go`, `singleStoreConfiguration`, line 47). It does not prepare a selected store owner's configuration.

### Concrete missing path and hold

No approved existing caller/source/API prepares **`tenancy.shared_connection`, `tenancy.servers`, and `database.connections.tsrv_<key>`** for passive Tenancy inspection. Therefore `TestRetainedDiagnosticInspectionReadsConfiguredServerWithoutConnecting` cannot yet be mapped to an existing producer that preserves **`TENANT_DATABASE_SERVERS=extra` → `tsrv_extra`** together with the no-driver/no-files assertions.

The separate metadata-description preparation is not that producer: `stubs/bootstrap/module_description.go.stub`, line 51, deliberately clears `TENANT_DATABASE_SERVERS` for an isolated metadata child that subsequently boots. It is not the passive doctor path.

The remaining question is precisely which authoritative production configuration source/caller supplies these resolved facts before inspection. Existing R19/R21 boundaries remain unchanged.

## 2. Defender auth ownership is settled; application provisioning is missing

### Existing authority and implementation

ADR-22 R19 (`docs/architecture/adr/22-step5-rulings.md`, line 247) permits neutral claims for new `auth.guards.<name>` entries. It does not permit Defender to write `auth`, `auth.defaults`, or `auth.providers`. Framework roots belong to the application, and pre-existing application claims cannot be taken over. `module/providers.go` enforces this in `ownerConfig.Add` at line 163 and `ownerConfig.claim` at line 206. `module/config_test.go`, `TestConfigurerCannotTakeApplicationValues`, preserves the refusal behavior.

There is no inherited Goravel auth file supplying the missing values after Core installation:

- `internal/appinit/create.go`, line 141, clones the pinned Goravel skeleton, then invokes the Core installer at line 163 or 165.
- `installer/installer.go`, `Replaced` at line 47, includes the entire `config` directory. `Install` moves it to the backup before rendering and writing the Core publication (line 98).
- `internal/corepublication/publication.go`, `Render` at line 31, publishes the exact stub/resource trees. Those trees contain no `config/auth.go` template.
- `internal/apppackages/manager.go`, `Add` at line 55, registers the composition and publishes package source/declared target files. No selected-Defender auth-default/provider writer exists in the inspected production install/add/bootstrap paths.

### Concrete missing path and hold

The application-owned installation/configuration source for **`auth.defaults.guard=user`, `auth.providers.tenant.driver=tenant`, and `auth.providers.user.driver=orm`**, including how it is supplied when Defender is selected, is not implemented in current C3 source. Moving Defender's allowed guard entries into `Configure` does not supply those application-owned entries.

Application ownership is already approved; the selected-Defender provisioning mechanism and its production fixture mapping remain unresolved. Seeding values directly in a test would exercise claim protection, but would not prove the missing production installation path.

## Review limits

This was source/document inspection only. No repository source was edited, no tests were run, and no external message was sent. No initialization hook, fallback registry, module-name special case, diagnostic boot, or broader configuration permission was introduced.
