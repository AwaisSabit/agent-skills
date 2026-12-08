# Authorization

- Role and permission checks run before the action, on the server,
  on every path that reaches it — including the path a direct API
  call takes, not only the path the interface takes.
- Authorization is per resource, not only per login. A logged-in
  user asking for another user's record by ID must be refused.
- A caller must never be able to set their own role, permission, or
  another user's data through a request field.
- In a multi-tenant system, every query and every write is scoped to
  the current tenant. A query that fetches by ID alone can leak one
  tenant's data to another.
- Admin actions are reachable only through the admin check, and
  admin pages are not reachable by guessing a URL.
