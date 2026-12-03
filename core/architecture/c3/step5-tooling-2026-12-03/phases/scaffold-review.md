# Bounded independent template review

Reviewer: `/root/toolchain`; production author: `/root/security_preflight`.

The review covered the actual descriptor, provider, routes, permission declarations and plain/scoped migration templates against the published types. It found that the provisional permission labels were English descriptions even though `security.Permission.Label` is a translation key. The compiled generated-package regression then failed on `inventory.items.view` / `View inventory items` in the English catalogue. The corrected shared template uses owned `inventory.permissions.view` / `.edit` keys (rendered from the package name), with matching entries in both embedded locale files. The compiled regression checks every typed permission contribution against both catalogues.

The reviewer confirmed this correction follows the actual catalogue namespace rule and reported no other actionable finding in the bounded template scope. The reviewed module construction handles only embedded values; provider point types and route callback arguments match the actual APIs; dependencies remain explicit; both migration callbacks retain their signatures, columns and primary keys; `Installation: true` for the plain declaration does not decide the held permission-reader policy.

The reviewer did not repeat the generated tests and did not claim full application boot, provider selection, lifecycle/retirement acceptance or catalogue package compilation.
