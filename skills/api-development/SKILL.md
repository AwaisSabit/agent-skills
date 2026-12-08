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

Every response, success or failure, follows the same shape, so
callers write one parser for the whole API: success returns the
data plus a `meta` object for pagination where it applies, and
errors return a stable machine-readable code with a human-readable
message. Status codes mean what the standard says (200 read, 201
create, 204 delete with no body, 400 invalid input, 401 missing
credentials, 403 not allowed, 404 missing, 409 conflict, 422 a
rule failure, 429 rate limited, 500 only for a server failure),
and errors never leak internals — no stack traces, database text,
file paths, or secrets.

Detail: [Response and error shapes reference](references/response-and-error-shapes.md) — the full rules: the success and error shapes, every status code, and what never leaves the server.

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
small today. Accept `page` (starting at 1) and `per_page` with a
default (usually 10 or 20) and a maximum (usually 100); a value
outside the range is a 400, not a silent clamp. Return the total
count and page count in `meta`, and prefer cursor pagination for
collections that change often or grow large, since page numbers
shift when rows are added or removed.

Detail: [Pagination reference](references/pagination.md) — the full rules: page and per-page handling, meta, cursor pagination, and never returning an unbounded list.

### Step 5 — Protect the API: authentication, authorization, rate limiting

Authentication runs before the handler on every route that is not
public on purpose, and authorization is per resource, not only per
login. Secrets, tokens, and passwords never appear in URLs, logs,
or error responses, and tokens expire. Rate limiting is per
caller where callers are identified, returns 429 with a
`Retry-After` header, and is documented — and every request gets
a sensible size limit and timeout.

Detail: [Protection and rate limiting reference](references/protection-and-rate-limiting.md) — the full rules: auth before the handler, per-resource authorization, secrets, rate limiting, and size limits and timeouts.

### Step 6 — Version deliberately, and never break a caller silently

Version the API from the start — a version in the path such as
`/v1/items`, or a version header — and use it for every endpoint.
A breaking change (a removed or renamed field, a changed type, a
new required field, a changed status code or error shape) goes in
a new version or is announced with a migration window; additive
changes are safe in the current version. Deprecation is a process
with a date, and the old version keeps working until its announced
end date.

Detail: [Versioning reference](references/versioning.md) — the full rules: versioning from the start, breaking versus additive changes, deprecation, and keeping the old version working.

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
At minimum: unit tests for validation, pagination maths, and the
error shape; integration tests through the test client or a local
server; contract tests that the real response matches the published
schema exactly; auth tests (no, expired, and wrong-role
credentials refused); pagination tests (first, last, past-the-end,
and page-size boundaries); and, where a limit exists, a rate-limit
test that the 429 carries `Retry-After`. Run the suite and report
the real count.

Detail: [Contract testing reference](references/contract-testing.md) — the full minimum test set: unit, integration, contract, auth, pagination, and rate-limit tests.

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

The full handler and its tests live in
[examples/](examples/README.md): `api.py` and `test_api.py`. The key
lines: the token check returns 401, non-integer or out-of-range
`page` and `per_page` return 400 with the `invalid_parameter` code,
a page past the end returns 404, and a good request returns 200
with `data` and `meta`.

Calling it directly shows the success shape, the validation error,
and the auth error:

```text
(200, {'data': [{'id': 1, 'name': 'item-1'}, {'id': 2, 'name': 'item-2'}, {'id': 3, 'name': 'item-3'}], 'meta': {'page': 1, 'per_page': 3, 'total': 25, 'total_pages': 9}})
(400, {'error': {'code': 'invalid_parameter', 'message': 'page must be 1 or greater.'}})
(401, {'error': {'code': 'unauthorized', 'message': 'A valid token is required.'}})
```

The test file covers the first, second, and last pages, the 400
cases, the 404 past the end, and the 401. The real run gives:

```text
$ ~/workspace/30-day-plan/namaz-times-flask/.venv/bin/python -m pytest test_api.py -q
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
