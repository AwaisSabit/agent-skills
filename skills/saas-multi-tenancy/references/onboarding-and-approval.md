# Onboarding and Approval

A tenant has a lifecycle, and every transition is a rule enforced
by the backend — not a flag flipped in a database console.

## States and transitions

A typical lifecycle, adapted to the product:

- **Pending**: signed up, not yet approved. Can complete a profile;
  cannot trade, publish, or invite staff until approved, if the
  product requires approval at all.
- **Active**: full use within plan entitlements.
- **Suspended**: access blocked or read-only, data preserved. Used
  for non-payment, abuse review, or the tenant's own request.
  Suspension is reversible and audited.
- **Closed**: the tenant has left. Data export offered, then
  deletion or retention per the stated policy and the law that
  applies.

Each transition names who may perform it — the tenant owner, an
operator role, an automated billing event — and writes an audit
entry. A transition nobody is authorised to make does not happen
through a side door.

## Approval, when the product needs it

- Approval exists to keep the platform trustworthy: verifying a
  real business, checking documents, preventing impersonation of a
  known name. State what the approver actually checks; a checklist
  that can be ticked without evidence is theatre.
- The applicant sees their state honestly: pending, what is missing,
  what happens next. Silence after sign-up reads as rejection.
- Rejection states a reason and a path to reapply or appeal.
- Operator tooling shows the evidence beside the decision, so
  approval is a judgement, not a coin flip.

## Duplicates and look-alikes

- The same business may sign up twice; different businesses may
  share a display name. Both are normal. Display names may repeat;
  identifiers must not.
- Give every tenant and branch a unique, stable identifier, and a
  public code customers can verify where impersonation is a risk.
- Duplicate detection at sign-up — same phone, same address, same
  name in the same area — flags for review rather than silently
  merging or silently allowing. Merging two tenants' data after the
  fact is far harder than reviewing at the door.

## Roles inside a tenant

Owner, manager, staff: roles scope what a user may do inside their
tenant, and role changes are audited. The tenant boundary and the
role boundary are separate checks; passing one never substitutes
for the other. Operator roles that can view tenant data for support
are designed explicitly — approval, time limit, audit — never as a
standing silent capability.
