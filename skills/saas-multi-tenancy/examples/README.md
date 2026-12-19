# SaaS Multi-Tenancy — Examples

One worked example, runnable with the standard library only. It is
an in-memory sketch of the shape — the same rules a real service
enforces in its database queries and request handlers — with fully
generic tenants.

## `tenancy.py` — isolation, entitlements, and audit in miniature

Two businesses share one store: a bakery on a starter plan (one
branch, three staff) and a cafe on a growth plan (five branches,
twenty-five staff). Every access goes through a `TenantScope`
constructed with the caller's tenant, so queries are pre-filtered
by construction.

Run it:

```text
$ python3 tenancy.py
```

Expected output:

```text
created: branch-1 for City Bakery
cafe sees 0 branches of its own
cafe fetching bakery branch by id: not found
second branch refused: starter plan allows 1 branch(es)
cafe branches now: 2
audit log:
  tenant-a owner@city-bakery create_branch: allowed
  tenant-a owner@city-bakery create_branch: refused
  tenant-b owner@metro-cafe create_branch: allowed
  tenant-b owner@metro-cafe create_branch: allowed
```

What it shows: the cafe cannot fetch the bakery's branch even
knowing its exact id, and the answer is "not found" — the same as
a record that does not exist, so existence is never confirmed. The
starter plan's one-branch limit is refused by the service layer,
not by a hidden button. Allowed and refused actions both land in
the audit log.

## `test_tenancy.py` — the same rules as tests

Six tests with the standard library's `unittest`: cross-tenant
fetch by id returns not found, listings never include another
tenant's branches, the starter plan refuses a second branch and a
fourth staff member, refusals are audited, and an unknown tenant
is not found.

Run it:

```text
$ python3 -m unittest test_tenancy -v
```

Expected output ends with:

```text
Ran 6 tests in 0.000s

OK
```

The elapsed time varies; the count and the `OK` do not.
