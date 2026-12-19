# Plan Entitlements

A plan is a promise about limits. Entitlement enforcement is where
the product keeps that promise — in the backend, at the moment of
the action.

## Plans as data

- A plan is a record: name, limits (branches, seats, records,
  storage), and feature flags. Code reads the record; it does not
  branch on plan names scattered through the codebase.
- A tenant points at a plan. Changing pricing or limits is then a
  data change with an audit entry, not a deployment.
- Feature flags per plan follow the same rule: the check reads the
  tenant's entitlements, and the interface merely reflects the
  answer.

## Check at the action, on the server

- Every limited action checks before it writes: creating a branch,
  inviting a seat, adding a record, enabling a feature. The check
  counts current usage inside the same transaction or lock that
  performs the write, so two simultaneous requests cannot both pass
  a limit of one remaining slot.
- The refusal is a clear error naming the limit and the plan, so
  the interface can offer an upgrade instead of a dead end.
- A direct API call meets the same refusal as the interface. Test
  it that way; if the limit only exists in the UI, it does not
  exist.
- Refusals are audited. A tenant repeatedly hitting a limit is a
  sales signal and a support fact, and the audit log is where it
  shows.

## Lifecycle decisions to make early

- **Upgrade**: immediate, with limits rising at once. State whether
  billing prorates; the entitlement change itself is instant.
- **Downgrade**: what happens to usage above the new limit —
  grandfathered, read-only, or blocked until reduced? Decide before
  the first downgrade, not during it.
- **Trial end and non-payment**: grace period, then suspension
  behaviour — what still works, what stops, what data is preserved
  and for how long.
- **Add-ons**: per-branch or per-seat extras priced separately from
  the plan follow the same enforcement: entitlement data the checks
  read, not special cases in code.

## Counting honestly

Usage counts come from the same scoped queries everything else
uses. A count that includes other tenants, deleted records, or demo
data enforces the wrong limit and erodes trust in every refusal.
Define what counts, in writing, next to the plan definition.
