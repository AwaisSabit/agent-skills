# Tenant Isolation Models

How tenant data is separated is the first tenancy decision, and the
hardest to reverse. Choose it on tenant count, data size, and
compliance needs — not on fashion.

## Shared database, tenant column

Every table carries `tenant_id`; every query filters by it. One
schema, one migration path, one backup story.

- Serves most products well, from a handful of tenants to very
  many. Cross-tenant reporting for the operator is easy.
- Isolation is enforced by code discipline and indexes, so the
  scoping mechanism must be structural — a scoped repository,
  row-level security, or a framework default — never developer
  memory. See
  [data-scoping-and-queries.md](data-scoping-and-queries.md).
- Index tenant columns with the columns queries filter on:
  `(tenant_id, status)` serves the common "this tenant's records in
  this state" shape. Measure with query plans, as with any index.
- A noisy tenant can slow neighbours through shared tables and
  locks. Rate limits and per-tenant quotas are the usual answer
  before stronger separation is.

## Schema per tenant

One database, a schema per tenant, tables repeated per schema.

- Stronger separation; a tenant's data can be dropped, exported, or
  restored as a unit.
- Migrations run per schema, so deployment cost grows with tenant
  count. Connection routing must set the schema per request,
  correctly, every time — a routing mistake is a cross-tenant leak.
- Fits moderate tenant counts with meaningful separation needs.

## Database per tenant

A separate database for each tenant.

- The strongest separation and the simplest per-tenant backup,
  restore, and residency story.
- The highest operational cost: provisioning, migrations, backups,
  monitoring, and connection management all multiply by tenant
  count. Cross-tenant analytics needs an aggregation pipeline.
- Fits few, large, or heavily regulated tenants. For many small
  tenants it is usually cost without benefit.

## Choosing, and writing it down

- Start from the constraint that actually binds: compliance wording
  that names separation, a tenant whose data dwarfs the rest,
  per-tenant restore requirements. Absent a binding constraint,
  shared database with structural scoping is the honest default.
- Hybrid is legitimate: most tenants shared, a few large or
  regulated ones separated. It is also two systems to operate;
  adopt it when a real tenant demands it, not in advance.
- Record the decision, the reasoning, and what would change it.
  The next engineer should not have to reverse-engineer why
  tenancy looks the way it does.
