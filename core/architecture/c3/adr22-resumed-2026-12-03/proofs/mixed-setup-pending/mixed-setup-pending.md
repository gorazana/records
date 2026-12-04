# Mixed module replacement in starter:init

The final selection keeps payroll and selects locator, a local catalogue module that provides payroll’s required fixtures.lookup capability. It removes both previously installed providers. The final manifest selection passes in System.CheckModules. Its follow-up call to ApplyModulePlan calculates module:add and Prune dry-runs separately against the original filesystem. Prune sees payroll after removing both providers and before adding locator, so CheckModules reports core.capability.missing and blocks the valid final selection.

The reproduction exercises the shipped System.CheckModules, ApplyModulePlan, moduleops.Add, moduleops.Prune and selected-Core manifest reader. It uses an overlay on the setup integration fixture, the exact Go 1.26.11 environment, a local catalogue, and no added providers beyond the explicit selection. All source root writes are confined to the test’s t.TempDir().

Run in core-acquisition22 after sourcing ../c3-work/c3-env.sh:

    go test -overlay ../c3-work/acquisition22/mixed_setup_overlay.json -count=1 -run '^TestSetupChecksSelectedDescriptorsAndKeepsProviderChoiceExplicit$' ./console/moduletools/setup

The mixed-explicit-setup files record the command, environment, exit status and failure. ADR-22 R17 requires gorazana add to validate the installed and explicitly named manifests before writing. It does not define an atomic mixed starter:init add/prune transaction. The verified gorazana add coverage and the open starter:init case are separate. The checkpoint includes no changes to the mixed transaction.
