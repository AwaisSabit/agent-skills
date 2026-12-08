# Security review

The full Pass 2 checks from the code-review skill: authentication, authorization, and language-specific security checks. A missing check is a finding.

#### Pass 2 — Security: authentication, authorization, and language-specific checks

Check every one of these. A missing check is a finding.

**Authentication and authorization**

- Public vs protected routes: every page and API endpoint is either
  public on purpose or requires a logged-in user. A route with no
  check is a finding even if the page looks harmless. Confirm which
  routes are meant to be public; do not assume.
- Role and permission checks: where a route or action is restricted to
  a role or permission, confirm the check runs before the action, on
  the server, on every path that reaches it — including the path a
  direct API call takes, not only the path the user interface takes.
- Privilege escalation: look for any place where a user can set their
  own role, permission, or another user's data — for example a role
  field accepted from a request, or an admin-only action reachable
  without the admin check.
- Tenant isolation: in a multi-tenant app, confirm every query and
  every write is scoped to the current tenant. A query that fetches by
  ID alone, without the tenant, can leak one tenant's data to another.
- Resource-level authorization: confirm the current user is allowed to
  act on the specific resource, not only that they are logged in. A
  logged-in user asking for another user's record by ID must be
  refused.

**Language-specific security**

Adapt these checks to the language and framework in use; do not apply
generic patterns blindly. A check that makes sense in one stack may
not apply in another, and a framework may already handle one of these
for you — confirm that before reporting it.

- SQL injection: user input joined into a query string. Input must be
  parameterised, or passed through the framework's query builder.
- Cross-site scripting (XSS): user input rendered as HTML without
  escaping, or marked safe without a reason. Check the templating
  engine's escaping rules for the project.
- Command injection: user input reaching a shell command, a system
  call, or a subprocess without a fixed argument list.
- Path traversal: a file path built from user input without checking
  that the result stays inside the intended directory.
- Unsafe deserialization: data from an untrusted source passed to a
  deserializer that can run code or build arbitrary objects.
- Server-side request forgery (SSRF): a URL from user input fetched by
  the server without an allowlist or a check against internal
  addresses.
- Insecure crypto: weak or home-made encryption, hard-coded keys,
  predictable random values where randomness matters, or passwords
  stored without a proper hashing algorithm.
- Sensitive data exposure: passwords, tokens, keys, or personal data
  written in source, tests, or example files; printed to logs or
  error pages; or returned in an API response the caller does not
  need. Secrets belong in environment variables or a secret store,
  never in the repo.

Back to [the code-review skill](../SKILL.md).
