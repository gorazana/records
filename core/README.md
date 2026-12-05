# Core records

This collection preserves the **113 files (1,685,601 bytes)** moved from
[Gorazana Core at `a8f0dbfb2058114e74062fc8b6d88e7da58f7cca`](https://github.com/gorazana/core/tree/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca)
on 1 December 2026 for architecture step P-A 3 and owner decision D-12.

The `docs/` subtree keeps the original relative layout. Every imported file,
including twelve screenshots and the three isolated proof modules, retains its
original bytes and Git file mode. The [manifest](manifest.json) records source
paths, immutable source links, sizes, Git blob identities and SHA-256 checksums.

## Architecture verification

- [P-A security prerequisites, 1 December 2026](architecture/phase-a/security-2026-12-01/README.md): pinned dependency graphs, compiler outcomes, vulnerability findings and OTLP endpoint behavior, with exact source provenance and checksums.
- [P-A continuation, 2 December 2026 — provisional](architecture/phase-a/continuation-2026-12-02/README.md): merged guardrails, corrected archive status, pending hosted acceptance, exact expiring exceptions and held cutover prerequisites.

## Reading and reproducing historical evidence

These are records of earlier work. Their old instructions, versions, outcomes,
workspace paths and relative links describe those runs; they do not override
[current Core owner decisions](https://github.com/gorazana/core/blob/main/docs/architecture/owner-decisions.md).
The current [UI plan](https://github.com/gorazana/core/blob/main/docs/ui-react-plan.md)
and [source tree](https://github.com/gorazana/core) stay in Core. Links from the
records to source files outside this copied collection are mapped in
[the source-link index](REFERENCE-LINKS.md). Original backlinks in the table
below also render each record in its complete historical Core tree.

To verify all imported bytes from the records repository root:

```sh
sha256sum --check core/checksums.sha256
python3 core/docs/ui/phase0/inventory/verify.py
```

The second command verifies the captured 257-file inventory, not a new UI
acceptance run. To reproduce commands in their original checkout layout,
check out the immutable Core source before following the historical guide:

```sh
git clone https://github.com/gorazana/core.git gorazana-core-records
git -C gorazana-core-records checkout --detach a8f0dbfb2058114e74062fc8b6d88e7da58f7cca
cd gorazana-core-records
```

Follow `docs/ui/phase0/REPRODUCING.md` in that checkout. This retains the
original relative paths and nested module `replace` directives. Use its
specified toolchain and a disposable proof copy so a reproduction does not
overwrite historical evidence.

The record collection also preserves the complete self-contained proof tree.
When copying it directly from this repository, interpret the guide's old
`docs/ui/phase0/` path as `core/docs/ui/phase0/`. Keep any new run's evidence in
a new dated collection instead of overwriting these imported records.

## Complete file index

| Record | Bytes | Original Core record |
| --- | ---: | --- |
| [docs/LEAD-NOTICE.md](docs/LEAD-NOTICE.md) | 1,791 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/LEAD-NOTICE.md) |
| [docs/release-v0.6-evidence.md](docs/release-v0.6-evidence.md) | 8,250 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/release-v0.6-evidence.md) |
| [docs/evidence/cli/README.md](docs/evidence/cli/README.md) | 702 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/evidence/cli/README.md) |
| [docs/evidence/cli/bash-root-help.png](docs/evidence/cli/bash-root-help.png) | 120,498 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/evidence/cli/bash-root-help.png) |
| [docs/evidence/cli/powershell-root-help.png](docs/evidence/cli/powershell-root-help.png) | 35,860 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/evidence/cli/powershell-root-help.png) |
| [docs/development/auth-contracts-verification.md](docs/development/auth-contracts-verification.md) | 5,849 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/development/auth-contracts-verification.md) |
| [docs/development/native-headless-verification.md](docs/development/native-headless-verification.md) | 5,475 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/development/native-headless-verification.md) |
| [docs/development/single-tool-verification.md](docs/development/single-tool-verification.md) | 8,680 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/development/single-tool-verification.md) |
| [docs/ui/phase0/.gitignore](docs/ui/phase0/.gitignore) | 29 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/.gitignore) |
| [docs/ui/phase0/OWNER-APPROVAL.md](docs/ui/phase0/OWNER-APPROVAL.md) | 3,015 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/OWNER-APPROVAL.md) |
| [docs/ui/phase0/PROVENANCE.md](docs/ui/phase0/PROVENANCE.md) | 4,134 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/PROVENANCE.md) |
| [docs/ui/phase0/README.md](docs/ui/phase0/README.md) | 15,948 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/README.md) |
| [docs/ui/phase0/REPRODUCING.md](docs/ui/phase0/REPRODUCING.md) | 3,361 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/REPRODUCING.md) |
| [docs/ui/phase0/WORK-PLAN.md](docs/ui/phase0/WORK-PLAN.md) | 6,451 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/WORK-PLAN.md) |
| [docs/ui/phase0/evidence/browser-startup-fixed.json](docs/ui/phase0/evidence/browser-startup-fixed.json) | 2,018 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/evidence/browser-startup-fixed.json) |
| [docs/ui/phase0/evidence/ci-reruns.json](docs/ui/phase0/evidence/ci-reruns.json) | 1,922 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/evidence/ci-reruns.json) |
| [docs/ui/phase0/evidence/codegen-verification.txt](docs/ui/phase0/evidence/codegen-verification.txt) | 7,005 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/evidence/codegen-verification.txt) |
| [docs/ui/phase0/evidence/described-desktop.png](docs/ui/phase0/evidence/described-desktop.png) | 62,390 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/evidence/described-desktop.png) |
| [docs/ui/phase0/evidence/described-phone.png](docs/ui/phase0/evidence/described-phone.png) | 45,201 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/evidence/described-phone.png) |
| [docs/ui/phase0/evidence/go-verification.txt](docs/ui/phase0/evidence/go-verification.txt) | 962 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/evidence/go-verification.txt) |
| [docs/ui/phase0/evidence/handwritten-desktop.png](docs/ui/phase0/evidence/handwritten-desktop.png) | 62,390 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/evidence/handwritten-desktop.png) |
| [docs/ui/phase0/evidence/handwritten-phone.png](docs/ui/phase0/evidence/handwritten-phone.png) | 45,193 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/evidence/handwritten-phone.png) |
| [docs/ui/phase0/evidence/inventory-verification.json](docs/ui/phase0/evidence/inventory-verification.json) | 347 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/evidence/inventory-verification.json) |
| [docs/ui/phase0/evidence/launcher-lifecycle.json](docs/ui/phase0/evidence/launcher-lifecycle.json) | 279 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/evidence/launcher-lifecycle.json) |
| [docs/ui/phase0/evidence/launcher-smoke.json](docs/ui/phase0/evidence/launcher-smoke.json) | 191 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/evidence/launcher-smoke.json) |
| [docs/ui/phase0/evidence/launcher-verification.txt](docs/ui/phase0/evidence/launcher-verification.txt) | 575 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/evidence/launcher-verification.txt) |
| [docs/ui/phase0/evidence/results.json](docs/ui/phase0/evidence/results.json) | 25,446 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/evidence/results.json) |
| [docs/ui/phase0/evidence/runtime-verification.txt](docs/ui/phase0/evidence/runtime-verification.txt) | 4,467 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/evidence/runtime-verification.txt) |
| [docs/ui/phase0/evidence/styling-cssmodules-dark.png](docs/ui/phase0/evidence/styling-cssmodules-dark.png) | 28,603 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/evidence/styling-cssmodules-dark.png) |
| [docs/ui/phase0/evidence/styling-cssmodules-phone.png](docs/ui/phase0/evidence/styling-cssmodules-phone.png) | 25,792 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/evidence/styling-cssmodules-phone.png) |
| [docs/ui/phase0/evidence/styling-radix-dark.png](docs/ui/phase0/evidence/styling-radix-dark.png) | 28,719 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/evidence/styling-radix-dark.png) |
| [docs/ui/phase0/evidence/styling-radix-phone.png](docs/ui/phase0/evidence/styling-radix-phone.png) | 25,912 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/evidence/styling-radix-phone.png) |
| [docs/ui/phase0/evidence/styling-tailwind-dark.png](docs/ui/phase0/evidence/styling-tailwind-dark.png) | 28,612 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/evidence/styling-tailwind-dark.png) |
| [docs/ui/phase0/evidence/styling-tailwind-phone.png](docs/ui/phase0/evidence/styling-tailwind-phone.png) | 25,792 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/evidence/styling-tailwind-phone.png) |
| [docs/ui/phase0/evidence/verification-history.json](docs/ui/phase0/evidence/verification-history.json) | 2,567 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/evidence/verification-history.json) |
| [docs/ui/phase0/import-manifest.json](docs/ui/phase0/import-manifest.json) | 24,908 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/import-manifest.json) |
| [docs/ui/phase0/import-validation.json](docs/ui/phase0/import-validation.json) | 1,292 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/import-validation.json) |
| [docs/ui/phase0/inventory/README.md](docs/ui/phase0/inventory/README.md) | 129,706 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/inventory/README.md) |
| [docs/ui/phase0/inventory/pages.csv](docs/ui/phase0/inventory/pages.csv) | 117,414 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/inventory/pages.csv) |
| [docs/ui/phase0/inventory/pages.json](docs/ui/phase0/inventory/pages.json) | 192,356 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/inventory/pages.json) |
| [docs/ui/phase0/inventory/review-a.md](docs/ui/phase0/inventory/review-a.md) | 11,783 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/inventory/review-a.md) |
| [docs/ui/phase0/inventory/review-b.md](docs/ui/phase0/inventory/review-b.md) | 14,520 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/inventory/review-b.md) |
| [docs/ui/phase0/inventory/source-files.txt](docs/ui/phase0/inventory/source-files.txt) | 15,392 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/inventory/source-files.txt) |
| [docs/ui/phase0/inventory/source-tree.json](docs/ui/phase0/inventory/source-tree.json) | 18,327 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/inventory/source-tree.json) |
| [docs/ui/phase0/inventory/summary.json](docs/ui/phase0/inventory/summary.json) | 323 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/inventory/summary.json) |
| [docs/ui/phase0/inventory/verify.py](docs/ui/phase0/inventory/verify.py) | 1,527 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/inventory/verify.py) |
| [docs/ui/phase0/proof/.gitignore](docs/ui/phase0/proof/.gitignore) | 126 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/.gitignore) |
| [docs/ui/phase0/proof/README.md](docs/ui/phase0/proof/README.md) | 9,466 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/README.md) |
| [docs/ui/phase0/proof/browser/index.html](docs/ui/phase0/proof/browser/index.html) | 393 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/browser/index.html) |
| [docs/ui/phase0/proof/browser/input/token-mapping.json](docs/ui/phase0/proof/browser/input/token-mapping.json) | 989 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/browser/input/token-mapping.json) |
| [docs/ui/phase0/proof/browser/input/tokens.source.json](docs/ui/phase0/proof/browser/input/tokens.source.json) | 27,993 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/browser/input/tokens.source.json) |
| [docs/ui/phase0/proof/browser/package-lock.json](docs/ui/phase0/proof/browser/package-lock.json) | 109,165 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/browser/package-lock.json) |
| [docs/ui/phase0/proof/browser/package.json](docs/ui/phase0/proof/browser/package.json) | 988 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/browser/package.json) |
| [docs/ui/phase0/proof/browser/scripts/run-isolated.mjs](docs/ui/phase0/proof/browser/scripts/run-isolated.mjs) | 4,261 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/browser/scripts/run-isolated.mjs) |
| [docs/ui/phase0/proof/browser/scripts/tokens.mjs](docs/ui/phase0/proof/browser/scripts/tokens.mjs) | 3,294 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/browser/scripts/tokens.mjs) |
| [docs/ui/phase0/proof/browser/scripts/verify-ownership.mjs](docs/ui/phase0/proof/browser/scripts/verify-ownership.mjs) | 1,432 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/browser/scripts/verify-ownership.mjs) |
| [docs/ui/phase0/proof/browser/scripts/verify.mjs](docs/ui/phase0/proof/browser/scripts/verify.mjs) | 18,858 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/browser/scripts/verify.mjs) |
| [docs/ui/phase0/proof/browser/src/baseline/HandwrittenPage.tsx](docs/ui/phase0/proof/browser/src/baseline/HandwrittenPage.tsx) | 684 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/browser/src/baseline/HandwrittenPage.tsx) |
| [docs/ui/phase0/proof/browser/src/generated/tokens.css](docs/ui/phase0/proof/browser/src/generated/tokens.css) | 32,639 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/browser/src/generated/tokens.css) |
| [docs/ui/phase0/proof/browser/src/kit/DescribedPage.tsx](docs/ui/phase0/proof/browser/src/kit/DescribedPage.tsx) | 1,667 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/browser/src/kit/DescribedPage.tsx) |
| [docs/ui/phase0/proof/browser/src/kit/Styling.tsx](docs/ui/phase0/proof/browser/src/kit/Styling.tsx) | 3,915 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/browser/src/kit/Styling.tsx) |
| [docs/ui/phase0/proof/browser/src/kit/base.css](docs/ui/phase0/proof/browser/src/kit/base.css) | 1,228 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/browser/src/kit/base.css) |
| [docs/ui/phase0/proof/browser/src/kit/field-registry.tsx](docs/ui/phase0/proof/browser/src/kit/field-registry.tsx) | 1,173 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/browser/src/kit/field-registry.tsx) |
| [docs/ui/phase0/proof/browser/src/kit/kit.module.css](docs/ui/phase0/proof/browser/src/kit/kit.module.css) | 4,070 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/browser/src/kit/kit.module.css) |
| [docs/ui/phase0/proof/browser/src/kit/parts.tsx](docs/ui/phase0/proof/browser/src/kit/parts.tsx) | 5,499 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/browser/src/kit/parts.tsx) |
| [docs/ui/phase0/proof/browser/src/kit/tailwind.css](docs/ui/phase0/proof/browser/src/kit/tailwind.css) | 338 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/browser/src/kit/tailwind.css) |
| [docs/ui/phase0/proof/browser/src/main.tsx](docs/ui/phase0/proof/browser/src/main.tsx) | 1,360 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/browser/src/main.tsx) |
| [docs/ui/phase0/proof/browser/src/plugins/amount.tsx](docs/ui/phase0/proof/browser/src/plugins/amount.tsx) | 891 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/browser/src/plugins/amount.tsx) |
| [docs/ui/phase0/proof/browser/src/types.ts](docs/ui/phase0/proof/browser/src/types.ts) | 1,660 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/browser/src/types.ts) |
| [docs/ui/phase0/proof/browser/tsconfig.json](docs/ui/phase0/proof/browser/tsconfig.json) | 343 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/browser/tsconfig.json) |
| [docs/ui/phase0/proof/browser/vite.config.ts](docs/ui/phase0/proof/browser/vite.config.ts) | 257 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/browser/vite.config.ts) |
| [docs/ui/phase0/proof/codegen/README.md](docs/ui/phase0/proof/codegen/README.md) | 8,530 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/codegen/README.md) |
| [docs/ui/phase0/proof/codegen/cmd/roundtrip/main.go](docs/ui/phase0/proof/codegen/cmd/roundtrip/main.go) | 1,064 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/codegen/cmd/roundtrip/main.go) |
| [docs/ui/phase0/proof/codegen/failed-generic/draft.ts](docs/ui/phase0/proof/codegen/failed-generic/draft.ts) | 15,712 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/codegen/failed-generic/draft.ts) |
| [docs/ui/phase0/proof/codegen/failed-generic/phone.ts](docs/ui/phase0/proof/codegen/failed-generic/phone.ts) | 386 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/codegen/failed-generic/phone.ts) |
| [docs/ui/phase0/proof/codegen/failed-generic/wire.ts](docs/ui/phase0/proof/codegen/failed-generic/wire.ts) | 1,802 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/codegen/failed-generic/wire.ts) |
| [docs/ui/phase0/proof/codegen/go.mod](docs/ui/phase0/proof/codegen/go.mod) | 261 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/codegen/go.mod) |
| [docs/ui/phase0/proof/codegen/package.json](docs/ui/phase0/proof/codegen/package.json) | 200 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/codegen/package.json) |
| [docs/ui/phase0/proof/codegen/plugin/phone/options.go](docs/ui/phase0/proof/codegen/plugin/phone/options.go) | 782 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/codegen/plugin/phone/options.go) |
| [docs/ui/phase0/proof/codegen/proof.json](docs/ui/phase0/proof/codegen/proof.json) | 6,684 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/codegen/proof.json) |
| [docs/ui/phase0/proof/codegen/proof.roundtrip.json](docs/ui/phase0/proof/codegen/proof.roundtrip.json) | 6,684 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/codegen/proof.roundtrip.json) |
| [docs/ui/phase0/proof/codegen/test-runtime.cjs](docs/ui/phase0/proof/codegen/test-runtime.cjs) | 2,909 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/codegen/test-runtime.cjs) |
| [docs/ui/phase0/proof/codegen/ts/decoder.ts](docs/ui/phase0/proof/codegen/ts/decoder.ts) | 4,078 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/codegen/ts/decoder.ts) |
| [docs/ui/phase0/proof/codegen/ts/generated/draft.ts](docs/ui/phase0/proof/codegen/ts/generated/draft.ts) | 15,712 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/codegen/ts/generated/draft.ts) |
| [docs/ui/phase0/proof/codegen/ts/generated/phone.ts](docs/ui/phase0/proof/codegen/ts/generated/phone.ts) | 386 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/codegen/ts/generated/phone.ts) |
| [docs/ui/phase0/proof/codegen/ts/generated/wire.ts](docs/ui/phase0/proof/codegen/ts/generated/wire.ts) | 1,435 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/codegen/ts/generated/wire.ts) |
| [docs/ui/phase0/proof/codegen/ts/narrowing.ts](docs/ui/phase0/proof/codegen/ts/narrowing.ts) | 2,443 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/codegen/ts/narrowing.ts) |
| [docs/ui/phase0/proof/codegen/tsconfig.generic.json](docs/ui/phase0/proof/codegen/tsconfig.generic.json) | 277 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/codegen/tsconfig.generic.json) |
| [docs/ui/phase0/proof/codegen/tsconfig.json](docs/ui/phase0/proof/codegen/tsconfig.json) | 354 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/codegen/tsconfig.json) |
| [docs/ui/phase0/proof/codegen/tygo-generic.yaml](docs/ui/phase0/proof/codegen/tygo-generic.yaml) | 1,339 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/codegen/tygo-generic.yaml) |
| [docs/ui/phase0/proof/codegen/tygo.yaml](docs/ui/phase0/proof/codegen/tygo.yaml) | 1,232 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/codegen/tygo.yaml) |
| [docs/ui/phase0/proof/codegen/wire/fixture.go](docs/ui/phase0/proof/codegen/wire/fixture.go) | 2,715 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/codegen/wire/fixture.go) |
| [docs/ui/phase0/proof/codegen/wire/generic_probe.go](docs/ui/phase0/proof/codegen/wire/generic_probe.go) | 408 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/codegen/wire/generic_probe.go) |
| [docs/ui/phase0/proof/codegen/wire/proof.go](docs/ui/phase0/proof/codegen/wire/proof.go) | 1,890 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/codegen/wire/proof.go) |
| [docs/ui/phase0/proof/contract/DESIGN.md](docs/ui/phase0/proof/contract/DESIGN.md) | 35,291 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/contract/DESIGN.md) |
| [docs/ui/phase0/proof/contract/README.md](docs/ui/phase0/proof/contract/README.md) | 5,108 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/contract/README.md) |
| [docs/ui/phase0/proof/contract/benchmark-schema.json](docs/ui/phase0/proof/contract/benchmark-schema.json) | 2,658 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/contract/benchmark-schema.json) |
| [docs/ui/phase0/proof/contract/cmd/fixtures/main.go](docs/ui/phase0/proof/contract/cmd/fixtures/main.go) | 1,463 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/contract/cmd/fixtures/main.go) |
| [docs/ui/phase0/proof/contract/contract.go](docs/ui/phase0/proof/contract/contract.go) | 18,306 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/contract/contract.go) |
| [docs/ui/phase0/proof/contract/contract_test.go](docs/ui/phase0/proof/contract/contract_test.go) | 10,249 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/contract/contract_test.go) |
| [docs/ui/phase0/proof/contract/examples.go](docs/ui/phase0/proof/contract/examples.go) | 18,732 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/contract/examples.go) |
| [docs/ui/phase0/proof/contract/examples.json](docs/ui/phase0/proof/contract/examples.json) | 18,805 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/contract/examples.json) |
| [docs/ui/phase0/proof/contract/go.mod](docs/ui/phase0/proof/contract/go.mod) | 63 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/contract/go.mod) |
| [docs/ui/phase0/proof/contract/registry.go](docs/ui/phase0/proof/contract/registry.go) | 4,633 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/contract/registry.go) |
| [docs/ui/phase0/proof/contract/validate.go](docs/ui/phase0/proof/contract/validate.go) | 18,640 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/contract/validate.go) |
| [docs/ui/phase0/proof/server/go.mod](docs/ui/phase0/proof/server/go.mod) | 407 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/server/go.mod) |
| [docs/ui/phase0/proof/server/go.sum](docs/ui/phase0/proof/server/go.sum) | 839 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/server/go.sum) |
| [docs/ui/phase0/proof/server/main.go](docs/ui/phase0/proof/server/main.go) | 12,678 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase0/proof/server/main.go) |
| [docs/ui/phase1/PLAN.md](docs/ui/phase1/PLAN.md) | 6,894 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase1/PLAN.md) |
| [docs/ui/phase1/README.md](docs/ui/phase1/README.md) | 27,288 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase1/README.md) |
| [docs/ui/phase1/REPORT.md](docs/ui/phase1/REPORT.md) | 14,551 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase1/REPORT.md) |
| [docs/ui/phase1/verification-summary.json](docs/ui/phase1/verification-summary.json) | 5,014 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase1/verification-summary.json) |
| [docs/ui/phase2/AUTHORIZATION.md](docs/ui/phase2/AUTHORIZATION.md) | 2,036 | [source](https://github.com/gorazana/core/blob/a8f0dbfb2058114e74062fc8b6d88e7da58f7cca/docs/ui/phase2/AUTHORIZATION.md) |

## C3 resumed ADR-22 integration

See the [3 December 2026 resumed C3 checkpoint](architecture/c3/adr22-resumed-2026-12-03/README.md) for exact source identities, bounded verification, preserved hosted failures, and outstanding release prerequisites.

The [4 December 2026 continuation](architecture/c3/continuation-2026-12-04/README.md)
records the R28/R29/R30 and R13/R26 source mappings through PR161, 511 Core and
four separate companion migration records, browser/VCS environment diagnoses,
the complete architecture failure and scoped corrections, preserved interrupted
runs, the 53-finding owner question, and pending complete composed/cohort acceptance.

The separate [4 December gate follow-up](architecture/c3/gates-2026-12-04/README.md)
preserves the completed immutable gate sequence, PR162–163 corrections, exact
53 remaining architecture findings, and hosted CLI/Core and vulnerability
evidence. It leaves the earlier checkpoint unchanged and keeps each result
bound to the source that was actually checked.
