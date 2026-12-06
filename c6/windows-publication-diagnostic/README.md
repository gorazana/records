# Windows publication diagnostic

This records-only workflow observes the released Core v0.8.0 testbench on fresh hosted Windows with Defender merge 25b2289a18d6bca8e6dbba2d877c6faeab62c45b and Tenancy e1f986ddfab5a41a977ef2160c902ad8e258a42d. Go 1.26.11, Node 22.23.5, and all existing publication decisions remain unchanged.

The temporary Core checkout receives logging around its native Windows link inspector and publication admission. The inspector retains its original 3000 ms timeout. Receipts include inspector errors and elapsed time, actual/recorded real paths, lock bytes, and generated inventories before rollback. Full replay output is transcribed; its actual PASS/FAIL is retained separately from diagnostic job status.

A separate disposable fixture copies the helper and injects a four-second sleep only into that copy. It uses a real symbolic link to the immutable Defender checkout and a matching linked origin record. It requires a passing undelayed baseline, then the existing ETIMEDOUT and resulting omission, with unchanged path identity. This controlled proof does not establish the cause of the historical failed release job.

No product repository, release guard, tag, main ref, or authorization assertion is changed. Artifacts retain all diagnostic receipts for 14 days.
