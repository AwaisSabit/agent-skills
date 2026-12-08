---
name: backend-development
description: Use when building or changing server-side code — request handlers, business logic, authentication, validation, database access, background jobs, caching, or logging — so the server is correct, safe, and observable.
---

# Backend Development

Build server-side code the way a careful backend engineer would:
validate every input, authorise every action, keep business rules in
one place, handle errors without leaking internals, and leave logs
that explain what happened when something goes wrong.

## When to use

Use this skill when:

- Building a new endpoint, handler, service, or background job.
- Changing business logic: pricing, rules, workflows, or calculations.
- Adding or changing authentication or authorization.
- Adding or changing input validation or error handling.
- Changing how the server reads or writes the database.
- Adding caching, a queue, or a scheduled job.
- Adding logging, metrics, or tracing.
- Fixing a server-side bug, a slow endpoint, or an unreliable
  integration.

## When not to use

Do not use this skill when:

- The change is only in the interface with no server behaviour. Use
  [the frontend-development skill](../frontend-development/SKILL.md)
  instead.
- The task is to design a system or choose an architecture. Use
  [the architecture-design skill](../architecture-design/SKILL.md).
- The task is only to write tests for existing server code. Use
  [the test-writing skill](../test-writing/SKILL.md).
- The task is a security audit of an existing system rather than
  building a feature. Use
  [the security-audit skill](../security-audit/SKILL.md).

## Workflow

### Step 0 — Inspect the project before writing anything

Before writing a line, read what is already there:

- Existing conventions: how handlers are structured, where business
  logic lives, how errors are returned, and how similar endpoints are
  written. New code should match the project, not your own habits.
- Framework and dependency versions in use, and what they support.
  Never assume a framework, library, or tool; read the project files
  and see what is actually there.
- Architecture: where the changed code sits, who calls it, and what
  data it touches.
- Database: schema, migrations, and how queries are written.
- Testing infrastructure: which test runner, which tests exist for
  the area, and how to run them.
- CI/CD configuration and relevant docs, so you know what checks
  already run automatically.
- Existing observability: what is logged, what is measured, and
  where alerts come from.

If any of this is unclear, read more before building. A handler built
on a wrong assumption about the project is worse than no handler.

### Step 1 — Set the depth to the change

Depth adapts to complexity and risk. Say which depth you chose and why,
in one sentence, at the top of your report.

- Small and low risk (a message change, a new read-only field, a log
  line): make the change, run the affected tests.
- Ordinary feature or fix (a new endpoint, a rule change, a new job):
  run every step below.
- High risk (auth, payments, migrations, a public API, shared code):
  run every step, trace every caller, write tests first where the
  behaviour is unclear, and verify each security claim with a
  concrete check rather than by reading alone.

### Step 2 — Put business logic in one place

- A business rule lives in exactly one function or module. If the
  same rule appears in two places, they will disagree.
- Handlers are thin: they parse the request, call the business logic,
  and shape the response. They do not contain pricing rules, state
  machines, or calculations.
- The business logic does not know about HTTP. It takes plain values
  and returns plain values, so it can be tested without a request and
  reused by a job, a script, or another handler.
- Name functions after the rule they enforce, not after the route
  they serve: `calculate_total`, not `handle_order_post`.
- Keep related rules together: all the rules for one entity or
  workflow live in the same module, in the order the workflow runs.

### Step 3 — Validate every input

- Validate at the boundary, before any business logic runs. A
  handler that trusts its input will eventually be given bad input.
- Check type, presence, range, length, and format. A quantity must
  be a whole number in range; an email must look like an email; an
  ID must exist.
- Reject unknown fields or ignore them deliberately — decide, and
  say which. Silently accepting a field the caller thinks matters
  is a bug.
- Never trust a value the client can set when the server can compute
  it: prices, totals, roles, discounts, and ownership all come from
  the server's own data, never from the request body.
- Return one clear error per bad field, naming the field and saying
  what is wrong. Do not return a stack trace or an internal message.
- Watch for type traps in the language in use. In Python, `True` is
  an `int`, so a check for "is an integer" accepts `True` as a
  quantity unless you exclude booleans explicitly.

### Step 4 — Authenticate, then authorise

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
  [the security-audit skill](../security-audit/SKILL.md) and
  [the code-review skill](../code-review/SKILL.md).

### Step 5 — Handle errors without leaking internals

- A handler never crashes on bad input. Bad input gets a 400 with a
  field error; a missing record gets a 404; a forbidden action gets
  a 403; a server failure gets a 500 with a generic message.
- Error responses have one shape across the whole API, so callers can
  rely on it. Do not invent a new error shape per endpoint.
- Log the full error on the server, with a request ID, and return
  only the safe part to the caller. Stack traces, SQL, file paths,
  and internal names never leave the server.
- Distinguish errors the caller can fix (bad input, missing record)
  from errors only the operator can fix (database down, dependency
  down). The response and the log should make clear which one it is.
- A failed write leaves nothing half-written. Use a transaction
  where two or more writes must succeed together, and roll back on
  failure.

### Step 6 — Talk to the database safely

- Parameterise every query. User input is never joined into a query
  string. Use the framework's query builder or placeholders.
- Fetch only what you need: select the columns the caller needs, and
  page lists instead of returning whole tables.
- Watch for a query inside a loop (the N+1 problem). Fetch the
  related rows in one query and look them up in memory.
- Put an index on columns used to filter, join, or sort on a table
  that grows. A missing index is a slowdown that arrives quietly.
- Keep migrations reversible and non-destructive where possible.
  Dropping a column or changing a type can destroy data or fail
  partway through; say what the migration does to existing rows.
- Never put a secret, a password, or a key in a migration, a seed
  file, or a test fixture that ships in the repo.

### Step 7 — Cache deliberately, invalidate explicitly

- Cache only what is expensive to compute and safe to reuse. A cache
  entry needs a key, a value, and an expiry — a cache with no expiry
  is a stale value waiting to happen.
- The cache key must include everything the result depends on: the
  user, the tenant, the filters, the language. A key that collides
  between different inputs serves one user another user's data.
- Decide what happens when the underlying data changes: invalidate
  the entry, or accept a stated staleness window. Write the decision
  down next to the cache, not only in your head.
- Never cache a response that contains one user's private data under
  a key another user can reach.
- A cache is an optimisation, not a source of truth. If the cache is
  empty or down, the code must still work by reading the real data.

### Step 8 — Background jobs and reliability

- Slow or unreliable work goes in a background job, not in the
  request: sending email, calling another service, generating a
  file, or processing a large import.
- A job must be safe to run twice. If it is retried after a crash,
  it must not charge twice, send twice, or create a duplicate.
- A job records what it did and what failed, with enough detail to
  retry or investigate. A silent failure is a lost job.
- Retries use a limit and a delay that grows (backoff), not an
  endless loop. A retry storm can take down the service it is trying
  to help.
- Timeouts belong on every call to another service. A call with no
  timeout can hang a worker forever.
- When a dependency is down, fail fast and say so, instead of
  waiting for a caller who has already left.

### Step 9 — Log and observe

- Log what happened, not what you think happened: the request ID,
  the user or tenant, the action, the result, and how long it took.
- Log at the right level: errors for failures, warnings for
  degraded behaviour, info for normal operations worth tracing.
  Debug logs are for development, not for production noise.
- Never log a secret, a password, a token, or full personal data.
  Redact before logging, not after.
- Errors are countable. If an operator cannot count how often an
  endpoint fails, the logging is incomplete.
- Keep logs structured (one event, one line, named fields) where the
  project already does so, so they can be searched and counted.

### Step 10 — Verify before reporting

- Run the affected tests, then the wider suite, and report the real
  results.
- Exercise the endpoint or job with good input, bad input, missing
  input, and a caller who is not allowed to use it.
- Confirm the error responses have the project's shape and leak
  nothing internal.
- If a step could not be run — no test runner, no database available
  — say so plainly instead of reporting a result you do not have.

## Evidence labels

Label everything you report, and never blur the labels apart:

- **Verified fact** — you ran a test, a request, or a reproduction
  and saw the result. Say which command you ran and what it showed.
- **Observation** — you read the code and the finding follows from
  what is there. Say which file and lines.
- **Hypothesis** — a likely explanation you have not confirmed. Say
  what would confirm or rule it out.
- **Recommendation** — what you suggest doing, based on the facts
  and observations above.
- **Unverified assumption** — something you assumed because the
  project did not say. State it, so it can be corrected.

Never fabricate a test result, an execution result, or a repository
finding. If you did not run it, say so.

## Output format

Report the work in this shape:

1. **Depth chosen** — one sentence: which depth from Step 1 and why.
2. **What changed** — files changed, and what each change does.
3. **Decisions** — where the business logic lives, what was validated
   and authorised, what was cached or queued, and why.
4. **Verification** — the tests you ran and their real results, and
   the manual checks you ran (good input, bad input, unauthorised
   caller).
5. **Known limits** — anything you did not check and why, and any
   unverified assumption you made.

## Worked example

### Example — A validated order handler

The task: an endpoint that creates an order for a small shop. It must
validate the request, refuse bad input with a clear error, never trust
a price the caller sends, and never crash on a malformed body.

The handler, `backend_handler.py` (standard library only):

```python
"""A small validated request handler: create an order.

Pure standard library, so it runs anywhere. The handler validates the
payload, returns a structured error instead of raising on bad input,
and never trusts the caller-supplied price: it looks the price up
from the catalogue.
"""

CATALOGUE = {"tea": 120, "coffee": 180, "cake": 350}


class ValidationError(Exception):
    def __init__(self, field, message):
        super().__init__(message)
        self.field = field
        self.message = message


def validate_order(payload):
    if not isinstance(payload, dict):
        raise ValidationError("payload", "request body must be an object")
    item = payload.get("item")
    if not isinstance(item, str) or not item.strip():
        raise ValidationError("item", "item is required and must be text")
    if item not in CATALOGUE:
        raise ValidationError("item", f"unknown item: {item!r}")
    quantity = payload.get("quantity")
    if not isinstance(quantity, int) or isinstance(quantity, bool):
        raise ValidationError("quantity", "quantity must be a whole number")
    if quantity < 1 or quantity > 20:
        raise ValidationError("quantity", "quantity must be between 1 and 20")
    return item, quantity


def handle_create_order(payload):
    """Return (status_code, body). Never raises on bad input."""
    try:
        item, quantity = validate_order(payload)
    except ValidationError as err:
        return 400, {"error": {"field": err.field, "message": err.message}}
    total = CATALOGUE[item] * quantity
    return 201, {"item": item, "quantity": quantity, "total_pkr": total}
```

The tests, `test_backend_handler.py`:

```python
"""Tests for the order handler in backend_handler.py."""

from backend_handler import handle_create_order


def test_valid_order_returns_201_with_server_price():
    status, body = handle_create_order({"item": "tea", "quantity": 3})
    assert status == 201
    assert body == {"item": "tea", "quantity": 3, "total_pkr": 360}


def test_caller_supplied_price_is_ignored():
    # A caller who sends a price of 1 must still be charged the real price.
    status, body = handle_create_order(
        {"item": "coffee", "quantity": 2, "total_pkr": 1})
    assert status == 201
    assert body["total_pkr"] == 360


def test_unknown_item_returns_400_with_field():
    status, body = handle_create_order({"item": "pizza", "quantity": 1})
    assert status == 400
    assert body["error"]["field"] == "item"


def test_zero_quantity_returns_400():
    status, body = handle_create_order({"item": "cake", "quantity": 0})
    assert status == 400
    assert body["error"]["field"] == "quantity"


def test_non_object_body_returns_400_not_a_crash():
    status, body = handle_create_order(["tea", 2])
    assert status == 400
    assert body["error"]["field"] == "payload"


def test_bool_quantity_is_rejected():
    # True is an int subclass in Python; it must not pass as a quantity.
    status, body = handle_create_order({"item": "tea", "quantity": True})
    assert status == 400
    assert body["error"]["field"] == "quantity"
```

Running the tests gives this real output:

```text
$ ~/workspace/30-day-plan/namaz-times-flask/.venv/bin/python -m pytest test_backend_handler.py -q
......                                                                   [100%]
6 passed in 0.02s
```

What the example shows: validation at the boundary, one error shape
for every bad input, the price computed on the server (a caller-sent
`total_pkr` of 1 is ignored and the real 360 is charged), and the
`bool` trap handled — `True` is an `int` in Python, so the check
excludes it explicitly. The handler returns a status and a body
instead of raising, so a bad request is a 400, never a crash.

## Checklist

Complete every item before reporting done.

- [ ] Step 0 ran: project conventions, framework and dependency
  versions, architecture, database, testing infrastructure, and
  CI/CD config were checked, not assumed.
- [ ] The depth was set to the change and stated in one sentence.
- [ ] Business logic lives in one place, separate from the handler.
- [ ] Every input is validated at the boundary: type, presence,
  range, length, and format.
- [ ] No server-computed value (price, total, role, ownership) is
  taken from the request.
- [ ] Every route is public on purpose or requires login, and
  authorization is checked per resource on the server.
- [ ] Error responses have one shape, name the bad field, and leak
  nothing internal.
- [ ] Every query is parameterised; no user input is joined into a
  query string.
- [ ] No query runs inside a loop without a reason; lists are paged.
- [ ] Every cache entry has a key that covers all its inputs and an
  expiry or an invalidation rule.
- [ ] Background jobs are safe to run twice, have a retry limit with
  backoff, and log failures.
- [ ] Every call to another service has a timeout.
- [ ] No secret, password, or token is logged or stored in the repo.
- [ ] The test suite was run and the real result is reported.
- [ ] Every claim in the report carries its evidence label: verified
  fact, observation, hypothesis, recommendation, or unverified
  assumption.

## Anti-patterns

- **Fat handlers.** A handler that contains pricing rules, state
  machines, and SQL is untestable and unreusable. Move the rules
  into business logic.
- **Trusting the request body for server values.** A caller can send
  any price, role, or discount they like. Compute it on the server.
- **Validating only in the interface.** Client-side validation is a
  convenience. The server is the boundary.
- **Returning a stack trace to the caller.** Log it on the server;
  return a safe message.
- **Joining user input into a query.** Parameterise it, or the query
  is an injection hole.
- **A query inside a loop.** Fetch the related rows once and look
  them up in memory.
- **Caching without an expiry or an invalidation rule.** The stale
  value is a matter of time.
- **A job that is not safe to run twice.** A retry after a crash
  must not charge twice or send twice.
- **A call to another service with no timeout.** One slow dependency
  can hang a worker forever.
- **Logging secrets or full personal data.** Redact before logging.
- **Adding a dependency for a small job.** Use what the project
  already has unless the job clearly needs more.
- **Rewriting unrelated code while fixing a handler.** Minimal
  changes keep the review small and the risk low.
- **Claiming tests passed without running them.** Run the suite and
  report the real result.

## How to verify before reporting

- Run the affected tests, then the wider suite, and report the real
  results, including the counts.
- Exercise the endpoint or job with good input, bad input, missing
  input, and a caller who is not allowed to use it. Confirm the
  status codes and the error shape.
- Send a request with a forged server value (a lower price, another
  user's ID, an admin role) and confirm the server ignores or
  refuses it.
- Re-read the report and confirm every claim carries its evidence
  label, and that nothing labelled "verified fact" was only read
  about, not run.
- If a check could not be run, say so instead of reporting a result.

## Scope and limitations

This skill covers building and changing server-side code: application
architecture, business logic organisation, authentication and
authorization, input validation, error handling, background jobs,
caching, database interactions, logging and observability, and API
reliability. It does not cover:

- User interfaces — see
  [the frontend-development skill](../frontend-development/SKILL.md).
- System architecture decisions — see
  [the architecture-design skill](../architecture-design/SKILL.md).
- A full security audit, dependency vulnerability scan, or
  penetration test — see
  [the security-audit skill](../security-audit/SKILL.md).
- Database design and query optimisation beyond the checks in Step 6.
  Index design, schema design, and tuning a slow query are separate
  work.
- Running the system under production load. This skill finds
  obvious reliability problems by reading code and running tests;
  it does not load-test.
- Any specific framework or language. The examples use Python and
  the standard library, but the guidance applies to the stack the
  project already uses — inspect the project first and follow its
  conventions.

The skill is written for an agent that reads the project, builds the
server code, and runs the tests. It does not replace that judgement.

Back to the [skills list](../../README.md).
