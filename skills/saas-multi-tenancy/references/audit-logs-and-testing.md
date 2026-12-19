# Audit Logs and Isolation Testing

Boundaries need evidence. The audit log records what happened; the
isolation tests prove what cannot happen. A multi-tenant product
needs both, continuously.

## What to audit

- Tenant lifecycle: approval, suspension, closure, plan changes.
- Role and membership changes inside a tenant.
- Entitlement refusals: who hit which limit, when.
- Data exports and bulk downloads.
- Operator and support access to tenant data: who viewed, whose
  data, under what approval, for how long.
- Authentication events that matter: password resets, API key
  creation and revocation.

Each entry carries actor, tenant, action, outcome (allowed or
refused), and time. The worked example's audit log shows the shape:
allowed and refused branch creations side by side.

## Audit log discipline

- Append-only. Entries are never edited or deleted by application
  code; corrections are new entries.
- Separate from ordinary application logs, which rotate and mix
  debug noise with evidence. The audit trail is retained per the
  product's stated policy.
- No secrets in entries: record that a key was created, never the
  key. Redact personal data the log does not need.
- Readable by the people accountable: operators reviewing support
  access, and where appropriate the tenant owner reviewing their
  own tenant's history.

## Isolation tests

The tests that guard the core promise, run in the suite on every
change:

- For every tenant-owned resource: tenant B cannot read, list,
  update, or delete tenant A's record, including by direct id.
  The response is "not found", asserted as such.
- Lists, counts, search, and exports for tenant B contain nothing
  of tenant A's, even when names or identifiers collide.
- Entitlement limits refuse when asked directly through the
  service or API, bypassing the interface — and the refusal is
  audited.
- A suspended tenant's access matches the stated policy; a pending
  tenant cannot act as an active one.
- Support-access paths require their approval and write their audit
  entry; without approval they refuse.

The worked example's tests cover the miniature version: cross-tenant
fetch by id, listing isolation, branch and staff limits, audited
refusals, unknown tenant. A real product runs the same shapes
against its API and database.

## When a test finds a leak

Treat it as a security incident in miniature: fix the scoping,
add the failing case to the suite permanently, and check sibling
paths — reports, exports, jobs — for the same gap before reporting
the fix. One unscoped query usually has relatives.
