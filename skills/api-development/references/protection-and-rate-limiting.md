# Protection and rate limiting

The full API protection rules behind Step 5 of the api-development skill.

- Authentication runs before the handler, on every route that is
  not public on purpose. A route with no check is a hole even if
  the page looks harmless. Confirm which routes are meant to be
  public; do not assume.
- Authorization is per resource, not only per login. A logged-in
  caller asking for another user's record by ID must be refused
  with a 403. See [the code-review skill](../../code-review/SKILL.md)
  for the full authorization checks.
- Secrets, tokens, and passwords never appear in URLs, logs, or
  error responses. Tokens are checked in constant time where the
  framework supports it, and they expire.
- Rate limiting protects the service and the callers. Limit per
  caller, not only per IP, where callers are identified. Return
  429 with a `Retry-After` header when the limit is hit, and
  document the limit. A limit that is not documented will be
  discovered by callers the hard way.
- Set a sensible request size limit and a timeout, so one large or
  slow request cannot starve the rest.
