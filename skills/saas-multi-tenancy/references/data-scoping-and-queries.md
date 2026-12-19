# Data Scoping and Queries

Isolation lives or dies in the query layer. The rule is simple:
no query touches tenant data without the caller's tenant filter,
and the filter is applied by construction.

## Derive the tenant from identity

- The tenant comes from the authenticated session, token, or API
  key — server-side facts the client cannot forge.
- A `tenant_id` arriving as a request parameter is data, not
  authority. If a route contains a tenant identifier (a slug in the
  URL, for example), verify the caller belongs to that tenant
  before serving anything.
- Background jobs, webhooks, and scheduled work act for a tenant
  too. They carry the tenant explicitly from the record that
  triggered them, never from ambient state.

## Scope by construction

- One scoped door: a repository or query object constructed with
  the tenant, through which all tenant data access flows. The
  worked example's `TenantScope` is that door in miniature.
- Framework mechanisms — default query scopes, row-level security —
  are stronger still because forgetting is impossible rather than
  merely discouraged. Prefer them where the stack offers them.
- Raw queries, reports, exports, and admin screens are the usual
  bypasses. Each one is either scoped or explicitly justified in
  code review as operator-level access with its own audit trail.

## Answer "not found"

- Fetching another tenant's record by id returns the same response
  as a record that does not exist. A "forbidden" response confirms
  existence and invites enumeration of ids.
- Lists never include other tenants' rows, including counts. A
  count that includes neighbours leaks their activity.
- Search, autocomplete, and aggregates are queries too. Scope them
  like everything else; an unscoped search box is a data breach
  with a friendly interface.

## Keys and references

- Foreign keys between tenant-owned tables should make cross-tenant
  references impossible where the database allows it — composite
  keys including `tenant_id`, or checks enforced in the service
  layer and tested.
- Public identifiers (slugs, codes, QR targets) are unique per
  tenant or globally, by stated rule. Two businesses may share a
  display name; they must not share an identifier that routes data
  or customers to the wrong tenant.
- Files and uploads live under tenant-prefixed paths with access
  checked on download, not merely hidden by unguessable names.
