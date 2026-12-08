---
name: api-development
description: Use when designing, building, or changing an HTTP API — REST or GraphQL — including its routes, validation, pagination, errors, versioning, authentication, documentation, and contract tests.
---

# API Development

Build APIs that callers can rely on: one consistent shape for success
and for errors, validation that rejects bad input early, pagination
that works on large collections, and changes that do not silently
break existing callers.

## When to use

Use this skill when:

- A new endpoint, resource, or API is being designed or built.
- An existing endpoint changes its request or response shape.
- A caller reports confusing, inconsistent, or undocumented API
  behaviour.
- Pagination, rate limiting, versioning, or error handling needs to
  be added or fixed.
- API documentation or contract tests are missing or out of date.
- Authentication or authorization on an endpoint needs to be added
  or checked.

## When not to use

Do not use this skill when:

- The work is only inside the application, with no HTTP boundary —
  that is ordinary application code, not API work.
- The task is to fix a bug whose cause is unknown. Find the cause
  first with [the debugging skill](../debugging/SKILL.md), then
  change the API.
- The task is to review an API change for defects rather than to
  build it. Use [the code-review skill](../code-review/SKILL.md)
  for that.
- The API belongs to a third-party service you cannot change. Read
  its documentation and adapt the calling code instead.

## Workflow

### Step 0 — Inspect the project before designing anything

Depth adapts to complexity and risk: a single new endpoint on a small
app needs only the steps that apply to it, while a public API or a
breaking change gets the full workflow below. Say which depth you
chose and why, in one sentence, at the top of the report.

Before writing any route, inspect what is already there:

- Existing project conventions: how routes are named, how responses
  are shaped, how errors are returned, and how similar endpoints
  elsewhere in the project behave. A new endpoint should match the
  project, not your own habits.
- Framework and dependency versions in use, and what they already
  provide — routing, validation, serialization, authentication.
  Never assume a framework, library, or tool; read the project
  files and see what is actually there.
- Architecture: where the API sits, who calls it, what data it
  touches, and which parts are shared with other callers.
- Testing infrastructure: the test runner, the test client or local
  server the project uses, and how existing endpoints are tested.
- CI/CD configuration and relevant docs, including any existing API
  documentation and any published contract or schema.
- The current contract: the live request and response shapes, the
  status codes in use, and what existing callers depend on. Do not
  change a shape you have not read.

If an essential requirement is ambiguous — what the endpoint should
return, who may call it, what "done" means — ask instead of guessing.

### Step 1 — Design the resource and the routes

Design resources, not actions. A resource is a thing the caller
works with; the HTTP method says what to do with it.

- Use nouns for resources and the standard methods for actions:
  `GET /items` lists, `GET /items/42` reads one, `POST /items`
  creates, `PUT /items/42` replaces, `PATCH /items/42` updates
  part of it, `DELETE /items/42` removes.
- Do not put verbs in paths. `POST /items/42/publish` is a
  sub-resource or an action on a resource, and is acceptable where
  no plain method fits; `GET /getItems` is not.
- Use plural resource names consistently, and keep nesting shallow:
  one level of nesting at most, for example
  `/orders/7/items`. Deeper nesting is hard to call and hard to
  authorize.
- Keep the URL stable. A URL that changes breaks every caller that
  saved it. Renaming a resource is a versioning decision, not a
  tidy-up.
- For GraphQL, design the schema the same way: types for the
  resources, queries for reads, mutations for writes, and fields
  that return what the caller asked for — no more, no less. A
  GraphQL field that returns a whole object graph on every query
  has the same cost problem as an endpoint that returns every
  column.

### Step 2 — Fix one response shape and one error shape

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

### Step 3 — Validate every request, in one place

Validation runs before any business logic, and the same input is
validated the same way on every endpoint that accepts it.

- Validate types, required fields, allowed values, and ranges.
  Reject unknown fields or ignore them — pick one rule for the
  whole API and apply it everywhere. Rejecting unknown fields
  catches caller typos; ignoring them is friendlier to older
  callers. Either is defensible; mixing the two is not.
- Validate identifiers the caller supplies: an ID that does not
  exist is a 404, an ID of the wrong type is a 400.
- Validate at the boundary, not deep in the code. The handler
  checks the request; the service underneath receives values that
  are already known to be valid.
- Return all validation problems at once where that is practical,
  so the caller fixes them in one round instead of one at a time.
- For GraphQL, validate arguments the same way, and return errors
  in the standard GraphQL error shape with a code in `extensions`,
  not as a successful response carrying wrong data.

### Step 4 — Paginate every list, and cap page size

Any endpoint that returns a list paginates, even if the list is
small today. A list that grows without a bound will one day return
far more than any caller wants.

- Accept `page` and `per_page` (or cursor parameters for large or
  frequently changing collections). `page` starts at 1. `per_page`
  has a default, usually 10 or 20, and a maximum, usually 100.
  A value outside the range is a 400, not a silent clamp — the
  caller should know its request was not honoured as written.
- Return the total count and the total number of pages in `meta`,
  so the caller can build navigation without guessing.
- Prefer cursor pagination for collections that change often or
  grow large: page numbers shift when rows are added or removed,
  so a caller paging through results can miss rows or see them
  twice. Cursor pagination avoids that.
- Never return an unbounded list. If an endpoint has no pagination
  today, adding it is a fix, not a feature.

### Step 5 — Protect the API: authentication, authorization, rate limiting

- Authentication runs before the handler, on every route that is
  not public on purpose. A route with no check is a hole even if
  the page looks harmless. Confirm which routes are meant to be
  public; do not assume.
- Authorization is per resource, not only per login. A logged-in
  caller asking for another user's record by ID must be refused
  with a 403. See [the code-review skill](../code-review/SKILL.md)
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

### Step 6 — Version deliberately, and never break a caller silently

- Version the API from the start: a version in the path, such as
  `/v1/items`, or a version header. Pick one and use it for every
  endpoint.
- A breaking change — a removed or renamed field, a changed type,
  a new required field, a changed status code, a changed error
  shape — goes in a new version, or is announced with a migration
  window. It never lands silently in the current version.
- Additive changes — a new optional field, a new endpoint — are
  safe in the current version. Removing a field is not, even if no
  caller you know uses it.
- Deprecation is a process: mark the old version or field as
  deprecated in the docs, return a deprecation header or warning
  where practical, give callers a date, and only then remove it.
- Keep the old version working until its announced end date. A
  version that stops working early breaks callers who did what
  they were told.

### Step 7 — Document the API as you build it

Documentation is written with the endpoint, not after it, and it
describes what the code actually does.

- For each endpoint: method, path, authentication, request fields
  with types and which are required, response fields, status codes,
  error codes, and one example request and response.
- Keep the docs, the validation, and the code in agreement. A field
  the docs promise but the code never sends is a bug; a field the
  code sends but the docs omit will be relied on anyway.
- Prefer a machine-readable schema (such as OpenAPI) generated
  from the code or kept beside it, so the docs cannot drift from
  the implementation without a visible diff.
- For GraphQL, the schema is the documentation. Keep its
  descriptions current, and do not leave deprecated fields
  undocumented.

### Step 8 — Test the contract, not just the happy path

Write the tests with [the test-writing skill](../test-writing/SKILL.md).
For an API, the minimum set is:

- Unit tests for validation, pagination maths, and the error shape.
- Integration tests that call the real endpoint through the test
  client or a local server: status code, response shape, and error
  responses for bad input, missing authentication, and missing
  resources.
- Contract tests: the real response matches the published schema
  exactly, including that no unexpected field appears and no
  required field is missing. A field that changes type or a renamed
  key breaks every consumer that depends on the old shape.
- Auth tests: no credentials, expired credentials, and credentials
  for the wrong role are all refused; valid credentials are
  accepted.
- Pagination tests: first page, last page, page past the end, and
  the boundary values for page size.
- A rate-limit test where a limit exists: the limit is enforced and
  the 429 response carries `Retry-After`.

Run the suite and report the real count. Never claim tests passed
unless they were actually executed.

## Evidence rules

Label everything recorded during API work as one of these, and keep
the labels separate:

- **Verified fact:** something observed directly by running code, a
  test, or a real request against the endpoint.
- **Observation:** something seen in the code or the docs but not
  confirmed as the cause or the behaviour, for example a field the
  docs promise.
- **Hypothesis:** a suspected cause or explanation that still needs
  a check.
- **Recommendation:** an action suggested, based on the evidence
  above.
- **Unverified assumption:** something taken for granted without
  proof. Say so plainly. Never present an assumption as a fact,
  and never fabricate test results, execution evidence, or
  repository findings.

## Output format

Report API work in this format, every time:

```text
Endpoints
- <method> <path> — <what it does, and what changed>

Contract
- Request fields: <field (type, required or optional)>
- Response shape: <fields, and the meta or error shape used>
- Status codes: <which codes, and when each is returned>

Evidence
- Verified fact: <something run and seen, e.g. "8 passed in 0.02s">
- Observation: <something seen in the code or docs, without a
  further check>
- Hypothesis: <a suspected cause or explanation not yet verified>
- Recommendation: <what should be done, and why>
- Unverified assumption: <something taken as given without
  checking — name it plainly>

Tests
- <file>: <number> tests — <what they cover>, <real result>

Not covered
- <what was not tested or not documented, and why>
```

Rules for the report:

- Distinguish verified facts, observations, hypotheses,
  recommendations, and unverified assumptions.
- Report only counts and outputs actually seen from a real run.
- Name what was not tested or documented.
- Keep the change minimal: do not add unneeded dependencies, do
  not rewrite unrelated code, and preserve the project's
  conventions.

## Worked example

A small items handler with no framework and no network: it takes a
plain dict of query parameters and an optional token, and returns a
status code plus a payload. The handler validates the token first,
then the pagination parameters, then returns one page plus a `meta`
object — or a consistent error shape.

```python
"""A small items API handler: validation, pagination, consistent errors.

No framework and no network: the handler takes a plain dict of query
parameters and an optional auth token, and returns (status, payload).
"""

ITEMS = [{"id": i, "name": f"item-{i}"} for i in range(1, 26)]


def error(status, code, message):
    return status, {"error": {"code": code, "message": message}}


def list_items(params, token=None):
    """List items with pagination. token must be "secret-token"."""
    if token != "secret-token":
        return error(401, "unauthorized", "A valid token is required.")
    try:
        page = int(params.get("page", 1))
        per_page = int(params.get("per_page", 10))
    except (TypeError, ValueError):
        return error(400, "invalid_parameter", "page and per_page must be integers.")
    if page < 1:
        return error(400, "invalid_parameter", "page must be 1 or greater.")
    if per_page < 1 or per_page > 100:
        return error(400, "invalid_parameter", "per_page must be between 1 and 100.")
    total = len(ITEMS)
    total_pages = (total + per_page - 1) // per_page
    if page > total_pages:
        return error(404, "not_found", f"Page {page} does not exist.")
    start = (page - 1) * per_page
    return 200, {
        "data": ITEMS[start:start + per_page],
        "meta": {"page": page, "per_page": per_page, "total": total, "total_pages": total_pages},
    }
```

Calling it directly shows the success shape, the validation error,
and the auth error:

```text
$ python3 -c "from api import list_items; ..."
(200, {'data': [{'id': 1, 'name': 'item-1'}, {'id': 2, 'name': 'item-2'}, {'id': 3, 'name': 'item-3'}], 'meta': {'page': 1, 'per_page': 3, 'total': 25, 'total_pages': 9}})
(400, {'error': {'code': 'invalid_parameter', 'message': 'page must be 1 or greater.'}})
(401, {'error': {'code': 'unauthorized', 'message': 'A valid token is required.'}})
```

The test file covers the first, second, and last pages, the 400
cases, the 404 past the end, and the 401:

```python
import pytest

from api import list_items

TOKEN = "secret-token"


def test_first_page_returns_ten_items():
    status, payload = list_items({}, TOKEN)
    assert status == 200
    assert len(payload["data"]) == 10
    assert payload["meta"] == {"page": 1, "per_page": 10, "total": 25, "total_pages": 3}


def test_second_page_returns_next_items():
    status, payload = list_items({"page": 2, "per_page": 10}, TOKEN)
    assert status == 200
    assert payload["data"][0]["id"] == 11
    assert payload["meta"]["page"] == 2


def test_last_page_returns_five_items():
    status, payload = list_items({"page": 3, "per_page": 10}, TOKEN)
    assert status == 200
    assert len(payload["data"]) == 5


def test_page_zero_is_a_400_with_error_shape():
    status, payload = list_items({"page": 0}, TOKEN)
    assert status == 400
    assert payload == {"error": {"code": "invalid_parameter", "message": "page must be 1 or greater."}}


def test_per_page_over_100_is_a_400():
    status, payload = list_items({"per_page": 101}, TOKEN)
    assert status == 400
    assert payload["error"]["code"] == "invalid_parameter"


def test_non_integer_page_is_a_400():
    status, payload = list_items({"page": "two"}, TOKEN)
    assert status == 400
    assert payload["error"]["code"] == "invalid_parameter"


def test_page_past_the_end_is_a_404():
    status, payload = list_items({"page": 4, "per_page": 10}, TOKEN)
    assert status == 404
    assert payload["error"]["code"] == "not_found"


def test_missing_token_is_a_401():
    status, payload = list_items({}, None)
    assert status == 401
    assert payload["error"]["code"] == "unauthorized"
```

The real run (pytest 9.2.0, Python 3.12.3), all 8 tests passing:

```text
$ python -m pytest -q test_api.py
........                                                                 [100%]
8 passed in 0.02s
```

## Checklist

Complete every item before reporting done.

- [ ] The project was inspected first: conventions, framework and
  dependency versions, architecture, testing infrastructure, CI/CD
  configuration, existing docs, and the current contract.
- [ ] The depth was set to the complexity and the risk, and stated
  in one sentence.
- [ ] Resources use nouns and standard methods; nesting is at most
  one level deep.
- [ ] Success and error shapes are the same on every endpoint.
- [ ] Status codes follow their standard meanings; no 200 with an
  error body and no 500 for bad input.
- [ ] Every request is validated at the boundary, the same way on
  every endpoint that accepts it.
- [ ] Every list paginates, with a default and a maximum page size,
  and out-of-range values are 400s.
- [ ] Authentication runs on every non-public route, and
  authorization is checked per resource.
- [ ] No secret, token, stack trace, or database error text is
  returned to the caller.
- [ ] Rate limiting, request size limits, and timeouts are set
  where the API needs them, and the limits are documented.
- [ ] Breaking changes go in a new version; deprecations carry a
  date and the old version keeps working until then.
- [ ] The docs, the validation, and the code agree on every field.
- [ ] Contract tests, auth tests, and pagination tests exist and
  were run, with the real count reported.
- [ ] Evidence is labelled: verified facts, observations,
  hypotheses, recommendations, and unverified assumptions are kept
  separate.
- [ ] The change is minimal: no unneeded dependencies, no rewritten
  unrelated code, project conventions preserved.

## Anti-patterns

- **A different error shape per endpoint.** Callers cannot write
  one error handler, so each endpoint gets its own, and one of
  them will be wrong.
- **Returning 200 with an error body.** Monitoring sees success,
  callers see failure, and nobody can tell the two apart.
- **Returning 500 for bad input.** A 500 means the server failed.
  Bad input is the caller's mistake; it is a 400.
- **Unbounded lists.** An endpoint that returns everything works
  until the data grows, then it times out for every caller at once.
- **Validating in the service layer instead of at the boundary.**
  Every caller has to remember the rules, and one of them will
  forget.
- **Silent clamping of bad pagination values.** A caller that asks
  for page 0 and silently gets page 1 has a bug it cannot see.
- **Changing a response field without versioning.** Renaming a
  field breaks every caller that reads it, and the breakage shows
  up in their code, not yours.
- **Auth on the web route but not on the API route.** A direct API
  call takes the path the user interface never takes, and reaches
  the action without the check.
- **Documenting the API from memory.** Docs written without reading
  the code promise fields the code never sends.
- **Secrets in URLs or logs.** A token in a query string ends up in
  server logs, proxy logs, and browser history.
- **Adding a dependency for one endpoint.** A new validation or
  serialization library for a single route is cost the whole
  project pays. Use what the project already has unless there is
  a concrete reason it cannot do the job.

## How to verify before reporting

- Run the test suite and report the real count. If the suite could
  not be run, say so instead of reporting a result.
- Call the endpoint yourself — happy path, bad input, missing auth,
  missing resource, page past the end — and confirm each status
  code and each response shape matches the docs.
- Re-read the docs against the code: every documented field is
  sent, every sent field is documented, and the error codes match.
- Confirm no breaking change landed in the current version: compare
  the old and new response shapes field by field.
- Confirm the evidence labels are honest: a claim from a real run
  is a verified fact; anything else is labelled as an observation,
  a hypothesis, or an unverified assumption.
- Confirm the depth chosen fits the work: a public API with only a
  skim is not a finished design.
- If the change altered behaviour other code depends on, ask for a
  review with [the code-review skill](../code-review/SKILL.md).
  If the change fixed a bug, the regression test follows
  [the debugging skill](../debugging/SKILL.md).

## Scope and limitations

This skill covers designing and building HTTP APIs: REST and
GraphQL design, request validation, response and error consistency,
pagination, rate limiting, versioning, authentication and
authorization checks, documentation, and contract testing.

It does not cover:

- The internal business logic behind an endpoint. This skill
  designs the boundary; what the service does with valid input is
  separate work.
- Load testing or performance benchmarking of the API under
  production traffic. It sets timeouts and page-size caps; it does
  not measure how the API behaves under load.
- A full security audit. The auth checks here are the API-level
  checks; dependency vulnerabilities, penetration testing, and
  infrastructure security are separate work.
- Designing an API for a protocol other than HTTP, such as a
  message queue or a binary protocol.
- Proving that no caller anywhere depends on a field being removed.
  The skill requires a new version and a deprecation window; it
  cannot see callers outside the project.
- Any specific framework, library, or API tool. The examples use
  plain Python and the standard library, but the guidance applies
  to whatever stack the project already uses — inspect the project
  first and follow its conventions.

Back to the [skills list](../../README.md).
