# Authentication and authorization

The full authentication and authorization rules behind Step 4 of the backend-development skill.

- Every route is either public on purpose or requires a logged-in
  user. A route with no check is a finding, not a default.
- Authentication first: confirm who the caller is. Authorization
  second: confirm that caller may do this action on this resource.
- Check authorization on the server, on every path that reaches the
  action — including the path a direct API call takes, not only the
  path the interface takes.
- Authorise the specific resource, not only the login. A logged-in
  user asking for another user's record by ID must be refused.
- A caller must never be able to set their own role, permission, or
  another user's data through a request field.
- In a multi-tenant system, every query and every write is scoped to
  the current tenant. A query that fetches by ID alone can leak one
  tenant's data to another.
- For a deeper check, use
  [the security-audit skill](../../security-audit/SKILL.md) and
  [the code-review skill](../../code-review/SKILL.md).
