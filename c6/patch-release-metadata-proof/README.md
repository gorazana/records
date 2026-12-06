# C6 patch release metadata proof

This isolated evidence branch tests immutable Core commit
1732258b21761fb34f91f35c1bc6329e2555caa2 with one additional same-package regression file.

The hosted Linux workflow checks the expected R14 behavior for a forward, stable,
same-minor CoreVersion change with matching old and new Core descriptors. It also
requires G-2 for ordinary constant changes, removal/type/variable changes, other
packages or module identities, reverse/minor/major transitions, malformed versions,
and missing, malformed or inconsistent descriptors.

The regression refreshes its fixture snapshots; a G-1 mismatch cannot stand in for
the semantic G-2 result. There is no production implementation overlay. Core refs,
tags, minor-release helpers, baseline data, budgets and allowlists are unchanged.

The actual test exit status is preserved. A failing baseline is expected; it is not
converted to a successful workflow. The artifact contains the formatted regression,
exact source/proof commits, Go version, log, exit code and source checksum.

## Sources

- [R14 source-version contract](https://github.com/gorazana/core/blob/1732258b21761fb34f91f35c1bc6329e2555caa2/docs/architecture/adr/22-step5-rulings.md#r14--static-manifest-check-and-the-core-version).
- [G-2 semantic API gate](https://github.com/gorazana/core/blob/1732258b21761fb34f91f35c1bc6329e2555caa2/testing/archtest/rules_surface.go).
- [Strict API diff](https://github.com/gorazana/core/blob/1732258b21761fb34f91f35c1bc6329e2555caa2/testing/archtest/surface.go).
- [Unchanged migration-release rules](https://github.com/gorazana/core/blob/1732258b21761fb34f91f35c1bc6329e2555caa2/testing/archtest/history.go).

## Observed baseline

[Run 47662075181](https://github.com/gorazana/records/actions/runs/47662075181),
job 146121649203, failed with exit 1 on the three positive patch-version cases.
All 21 negative controls passed by retaining G-2. This is an expected red
regression result against unchanged Core 1732258, not a failed setup.

The formatted runner source and actual output are archived in hosted/.
The original [artifact 15993630491](https://github.com/gorazana/records/actions/runs/47662075181/artifacts/15993630491)
has SHA-256 d2310b12a9da32f56e53c32477ab568fb3d456770b1c9080b3bbb2073c887dc5.

Descriptor-coherence controls in this isolated regression model one proposed
enforcement location. Core PR #173 checks source/descriptor agreement in ordinary
CI outside the semantic comparator, so those isolated cases alone do not
establish a bypass of the complete candidate gate. This evidence demonstrates
the original patch metadata obstacle without prescribing that implementation.
