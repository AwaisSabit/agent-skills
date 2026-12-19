---
name: saas-multi-tenancy
description: Use when designing or building a multi-tenant SaaS product — tenant isolation, plan entitlements, tenant-scoped data access, onboarding and approval flows, or audit logging — to enforce every boundary in the backend where it cannot be bypassed.
---

# SaaS Multi-Tenancy

A multi-tenant product is one system serving many separate
businesses, and its defining promise is that each business sees
only its own world. That promise is kept in the backend or not at
all: every record carries its tenant, every query is scoped to the
caller's tenant, every plan limit is checked on the server at the
moment of the action. A boundary drawn only in the interface is a
suggestion, and the first curious user with a changed URL will find
that out.

## When to use

Use this skill when:

- Designing a product where multiple businesses or organisations
  share one system — a restaurant platform, an office attendance
  system, a booking tool for clinics.
- Adding tenancy to a product that started single-tenant.
- Defining plans and enforcing what each plan allows: branches,
  seats, records, features.
- Scoping data access so one tenant can never read another's data.
- Designing tenant onboarding: sign-up, approval, activation,
  suspension.
- Adding audit logging for sensitive or cross-tenant actions.

## When not to use

Do not use this skill when:

- The product serves one organisation. Internal tools and
  single-company systems need roles and permissions, not tenancy;
  adding a tenant layer there is cost without benefit.
- The task is general backend structure — services, jobs, caching —
  with no tenant boundary involved. Use
  [the backend-development skill](../backend-development/SKILL.md).
- The task is the overall system shape: monolith or services,
  scaling, data stores. That is
  [the architecture-design skill](../architecture-design/SKILL.md);
  this skill decides how tenants are separated inside that shape.
- The task is a security review of an existing system. Use
  [the security-audit skill](../security-audit/SKILL.md), with this
  skill's isolation rules as part of what gets audited.
- The task is schema performance — indexes, slow queries. Use
  [the database-optimization skill](../database-optimization/SKILL.md);
  tenant columns are indexed like any other, by measurement.

## Workflow

### Step 0 — Get oriented before designing boundaries

Inspect the product and its current state:

- Who a tenant is in this product — a business, a branch network, a
  team — and what sits under a tenant: users, branches, records.
- Existing data model and access paths: where queries are written,
  how the caller's identity is established, what roles exist.
- Plans and pricing as the business states them, including what
  happens on upgrade, downgrade, and non-payment.
- Regulatory or contractual constraints on data separation, if any.
- How the system is tested today, and where tenant-aware tests would
  live.

If what a tenant is cannot be stated in one sentence, resolve that
first. Every later decision hangs on it.

### Step 1 — Set the depth to the risk

Depth adapts to complexity and risk. Say which depth you chose and
why, in one sentence, at the top of the report.

- Small and low risk (a prototype, demo data only): tenant id on
  every record, scoped queries, limits checked in the service
  layer.
- Ordinary product (real tenants, real data): every step below,
  isolation tests in the suite, audit log for sensitive actions.
- High risk (payments, personal data, regulated industries, staff
  who can view tenant data for support): every step, plus reviewed
  support-access rules, tenant data export and deletion paths, and
  isolation tested at every release.

### Step 2 — Choose the isolation model deliberately

Shared database with a tenant column on every table is the default
that serves most products: one schema, one migration path, scoping
enforced in code and indexes. Schema-per-tenant and
database-per-tenant buy stronger separation at real operational
cost — migrations, backups, and connection counts multiply.
Choose on tenant count, data size, and compliance needs, and write
the reasoning down. Full detail:
[references/tenant-isolation.md](references/tenant-isolation.md).

### Step 3 — Scope every data access to the caller

The caller's tenant is derived from their authenticated identity,
never from a parameter the client can change. Every query filters
by that tenant — by construction, through a scoped repository or a
framework mechanism, not by each developer remembering. Asking for
another tenant's record returns "not found", exactly as if it did
not exist; confirming it exists is already a leak. Full detail:
[references/data-scoping-and-queries.md](references/data-scoping-and-queries.md).

### Step 4 — Enforce plan entitlements in the backend

Plans are data: limits on branches, seats, records, and features,
checked on the server at the moment of the action. Hiding a button
is presentation; the check that refuses the second branch on a
one-branch plan lives in the service layer, and a direct API call
meets the same refusal. Decide and document upgrade, downgrade,
and over-limit behaviour before selling the first plan. Full
detail: [references/plan-entitlements.md](references/plan-entitlements.md).

### Step 5 — Design onboarding as a lifecycle

Sign-up, approval, activation, suspension, and closure are states
with rules, not flags flipped by hand. Who may approve a tenant,
what a pending tenant can and cannot do, what suspension blocks
and preserves, and what happens to data on closure — each is a
decision made before the first real tenant arrives. Duplicate and
look-alike tenants need a stated policy too. Full detail:
[references/onboarding-and-approval.md](references/onboarding-and-approval.md).

### Step 6 — Audit sensitive actions

Record who did what, for which tenant, and whether it was allowed —
for plan changes, role changes, data exports, support access, and
refused entitlement checks. The audit log is append-only, separate
from ordinary application logs, and readable by the people
accountable for it. Full detail:
[references/audit-logs-and-testing.md](references/audit-logs-and-testing.md).

### Step 7 — Test isolation like it matters

Isolation tests are not optional coverage; they are the product's
core promise under test. For every tenant-owned resource: tenant B
cannot read, list, update, or delete tenant A's record, including
by guessing its id. Entitlement tests ask directly, bypassing the
interface, and expect refusal. Full detail:
[references/audit-logs-and-testing.md](references/audit-logs-and-testing.md).

### Step 8 — Report the boundaries honestly

State the isolation model, where scoping is enforced, which limits
are checked where, and what is not yet enforced. Label every claim:

- **Verified fact** — an isolation test result, a refused request
  observed, a query inspected.
- **Observation** — something seen in the code, not yet tested.
- **Hypothesis** — a suspected gap, stated as a guess with a way to
  check it.
- **Recommendation** — what you advise, and why.
- **Unverified assumption** — something taken for granted, such as
  "every query goes through the scoped repository". Say it out
  loud; in tenancy, that assumption is where breaches live.

## Output format

Report the work in this fixed shape, so the reader can check it:

```text
Task: <what was designed or built>
Depth: <small / ordinary / high risk, and why, in one sentence>
Tenant: <what a tenant is, in one sentence>
Isolation: <model chosen, and where scoping is enforced>
Entitlements: <plans, limits, and where each is checked>
Evidence:
  - Verified fact: <test result or refused request observed>
  - Observation: <what was seen in the code>
  - Unverified assumption: <what was taken for granted>
Gaps: <boundaries not yet enforced, stated plainly>
Recommendation: <what to do next, if anything is left>
```

## Worked example

The worked example lives in [examples/](examples/README.md). It is
an in-memory sketch of the shape — the same rules a real service
enforces in its database queries and request handlers — and it was
run for real.

**Isolation, entitlements, and audit in miniature** —
[examples/tenancy.py](examples/tenancy.py) puts two generic
businesses, a bakery on a starter plan and a cafe on a growth plan,
into one shared store. Every access goes through a tenant scope:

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

Three rules are visible: the cafe cannot fetch the bakery's branch
even knowing its exact id, and the answer is "not found", not
"forbidden"; the one-branch starter limit is refused by the
service, not by a hidden button; and both the allowed and refused
actions are in the audit log.
[examples/test_tenancy.py](examples/test_tenancy.py) checks the same
rules as tests — cross-tenant fetch, listing isolation, branch and
staff limits, audited refusals — six tests, all passing.

## Checklist

Complete every item before reporting done.

- [ ] Step 0 ran: what a tenant is, the current data model, plans,
  and constraints were inspected, not assumed.
- [ ] The depth was set to the risk and stated in one sentence.
- [ ] The isolation model was chosen deliberately and the reasoning
  is written down.
- [ ] Every tenant-owned record carries its tenant id; there is no
  table where ownership is implied.
- [ ] The caller's tenant comes from authenticated identity, never
  from a client-supplied parameter.
- [ ] Every query is scoped by construction — a scoped repository
  or framework mechanism — not by developer memory.
- [ ] Another tenant's record returns "not found", never a response
  confirming it exists.
- [ ] Plan limits are checked in the backend at the moment of the
  action; a direct API call meets the same refusal as the
  interface.
- [ ] Upgrade, downgrade, suspension, and closure behaviour is
  decided and documented.
- [ ] Sensitive and refused actions write audit entries: who, which
  tenant, what, allowed or refused.
- [ ] Isolation and entitlement tests exist and pass; the real
  result, with count, is reported.
- [ ] Gaps — boundaries designed but not yet enforced — are stated
  plainly in the report.
- [ ] Every claim is labelled: verified fact, observation,
  hypothesis, recommendation, or unverified assumption.

## Anti-patterns

- **Scoping in the interface.** Hiding another tenant's data in the
  UI while the API returns it to anyone who asks. The backend is
  the boundary; the interface is decoration.
- **Tenant id from the client.** Accepting `tenant_id` as a request
  parameter and trusting it lets any caller name any tenant. Derive
  it from the authenticated identity.
- **"Forbidden" for another tenant's record.** A 403 confirms the
  record exists and invites enumeration. "Not found" says nothing.
- **Entitlements as presentation.** A disabled button with no
  server check is a limit that lasts until the first direct API
  call. Check in the service, at the action.
- **One unscoped query.** Background jobs, reports, exports, and
  admin screens are where scoping is forgotten, because they do not
  look like tenant traffic. Every path that touches tenant data is
  scoped or explicitly justified.
- **Support access without rules.** Staff viewing tenant data "to
  help" with no approval, no time limit, and no audit entry is a
  breach with good intentions. Design the support path like any
  other boundary.
- **Plans as hard-coded branches.** `if plan == "starter"` scattered
  through the code makes every pricing change a code change in ten
  places. Plans are data; checks read the data.
- **Testing isolation only through the UI.** The interface hides
  what the API might leak. Isolation tests ask the backend
  directly, as another tenant, by id.

## How to verify before reporting

- Run the isolation tests: for each tenant-owned resource, tenant B
  reading, listing, updating, and deleting tenant A's record by id
  must fail as "not found".
- Ask for an over-limit action directly, bypassing the interface,
  and confirm the backend refuses it and audits the refusal.
- Search the codebase for data access that bypasses the scoped
  path — raw queries, background jobs, reports, exports — and
  account for every hit.
- Confirm the tenant is derived from identity on every entry point,
  including API keys, webhooks, and scheduled work acting for a
  tenant.
- Run the full test suite and report the real result, including
  the count. If part of the boundary could not be tested, say so.

## Scope and limitations

This skill covers tenant isolation, plan entitlements, scoped data
access, onboarding lifecycle, and audit logging for multi-tenant
products. It does not cover:

- Billing and payments. Plans and limits are here; charging cards,
  invoices, and tax are their own discipline with their own rules.
- Overall system architecture. Monolith or services, scaling, and
  data-store choice belong to
  [the architecture-design skill](../architecture-design/SKILL.md);
  this skill separates tenants inside the chosen shape.
- Legal and compliance duties. Data-protection law, retention
  rules, and residency requirements vary by place; this skill
  builds the boundaries such duties usually require, and a lawyer
  decides what applies.
- Migrating a live single-tenant product's data into tenancy
  without downtime. The design rules apply; the migration itself
  needs its own plan and rehearsal.

The skill is written for someone who treats tenant separation as a
promise the backend keeps. It does not make a product compliant or
secure by itself — the isolation tests and the audit trail are how
the promise is proven, release after release.

Back to the [skills list](../../README.md).
