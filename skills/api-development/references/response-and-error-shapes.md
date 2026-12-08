# Response and error shapes

The full response and error shape rules behind Step 2 of the api-development skill.

Every response, success or failure, follows the same shape. Callers
write one parser for the whole API, not one per endpoint.

- Success: the data plus, where it applies, a `meta` object for
  pagination. For example:
  `{"data": [...], "meta": {"page": 1, "per_page": 10, "total": 25,
  "total_pages": 3}}`. A single resource returns its fields under
  `data`, not bare at the top level, so the shape stays the same
  when pagination or metadata is added later.
- Error: a stable shape with a machine-readable code and a
  human-readable message, for example:
  `{"error": {"code": "invalid_parameter", "message": "page must be
  1 or greater."}}`. The code is stable across releases; the message
  may change. Never return a different error shape from different
  endpoints, and never return a bare string or a stack trace.
- Status codes mean what the standard says they mean. Use 200 for a
  successful read, 201 for a successful create, 204 for a
  successful delete with no body, 400 for invalid input, 401 for
  missing or invalid credentials, 403 for a caller who is logged in
  but not allowed, 404 for a missing resource, 409 for a conflict
  with current state, 422 for input that is well-formed but fails
  a rule the server enforces, 429 for rate limiting, and 500 only
  for a failure the caller did not cause. Do not return 200 with an
  error body, and do not return 500 for bad input.
- Never leak internals in an error: no stack traces, no database
  error text, no file paths, no secret values. Log the detail on
  the server; send the caller the code and a plain message.
