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

Validate at the boundary, before any business logic runs: check
type, presence, range, length, and format, return one clear error
per bad field naming the field and what is wrong, and never trust a
value the client can set when the server can compute it (prices,
totals, roles, discounts, ownership). Decide up front whether
unknown fields are rejected or deliberately ignored, and watch for
type traps in the language in use — in Python, `True` is an `int`,
so a check for "is an integer" accepts `True` as a quantity unless
booleans are excluded explicitly.

Detail: [Input validation reference](references/input-validation.md) — the full rules: what to check, unknown fields, server-computed values, error wording, and the Python boolean trap.

### Step 4 — Authenticate, then authorise

Every route is either public on purpose or requires a logged-in
user. Authenticate first (who the caller is), authorise second
(whether that caller may do this action on this specific
resource) — on the server, on every path that reaches the action,
including the direct API path. A caller must never be able to set
their own role or another user's data through a request field, and
in a multi-tenant system every query and write is scoped to the
current tenant.

Detail: [Authentication and authorization reference](references/authentication-authorization.md) — the full rules: public-or-logged-in, per-resource checks, roles, and multi-tenant scoping.

### Step 5 — Handle errors without leaking internals

A handler never crashes on bad input: bad input gets a 400 with a
field error, a missing record a 404, a forbidden action a 403, and
a server failure a 500 with a generic message. Error responses
have one shape across the whole API; the full error is logged on
the server with a request ID and only the safe part is returned.
A failed write leaves nothing half-written — use a transaction
where two or more writes must succeed together.

Detail: [Error handling reference](references/error-handling.md) — the full rules: status codes, one error shape, logging versus returning, and transactions.

### Step 6 — Talk to the database safely

Parameterise every query — user input is never joined into a query
string — fetch only the columns the caller needs, page lists
instead of returning whole tables, and watch for a query inside a
loop (the N+1 problem). Index columns used to filter, join, or
sort on a growing table, keep migrations reversible and
non-destructive where possible, and never put a secret in a
migration, seed file, or test fixture.

Detail: [Database safety reference](references/database-safety.md) — the full rules: parameterised queries, paging, N+1, indexes, migrations, and secrets.

### Step 7 — Cache deliberately, invalidate explicitly

Cache only what is expensive to compute and safe to reuse, with a
key, a value, and an expiry. The key must include everything the
result depends on (user, tenant, filters, language), and the
decision for when the data changes — invalidate, or accept a
stated staleness window — is written down next to the cache.
Never cache one user's private data under a key another user can
reach, and if the cache is empty or down the code must still work
from the real data.

Detail: [Caching reference](references/caching.md) — the full rules: what to cache, key design, invalidation, and treating the cache as an optimisation, not a source of truth.

### Step 8 — Background jobs and reliability

Slow or unreliable work — sending email, calling another service,
generating a file, processing a large import — goes in a
background job, not in the request. A job must be safe to run
twice, record what it did and what failed, retry with a limit and
a growing delay (backoff), and time out every call to another
service. When a dependency is down, fail fast and say so.

Detail: [Background jobs reference](references/background-jobs.md) — the full rules: idempotency, logging, retries with backoff, timeouts, and failing fast.

### Step 9 — Log and observe

Log what happened, not what you think happened: request ID, user
or tenant, action, result, and how long it took, at the right
level (errors for failures, warnings for degraded behaviour, info
for normal operations worth tracing). Never log a secret, token,
or full personal data — redact before logging — and keep logs
structured where the project already does so, so errors are
countable.

Detail: [Logging reference](references/logging.md) — the full rules: what to log, levels, redaction, and structured, countable errors.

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

The full handler and its tests live in
[examples/](examples/README.md): `backend_handler.py` (standard
library only) and `test_backend_handler.py`. The key lines:
`validate_order` checks the payload is an object, the item is known,
and the quantity is a whole number between 1 and 20 — excluding
`True`, which is an `int` in Python — and `handle_create_order`
returns a status and a body instead of raising, looking the price up
from the catalogue instead of trusting the caller-sent price.

Running the tests gives this real output:

```text
$ ~/workspace/30-day-plan/namaz-times-flask/.venv/bin/python -m pytest test_backend_handler.py -q
......                                                                   [100%]
6 passed in 0.02s
```

What the example shows: validation at the boundary, one error shape
for every bad input, the price computed on the server (a caller-sent
`total_pkr` of 1 is ignored and the real 360 is charged), and the
`bool` trap handled. The handler returns a status and a body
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
