---
name: code-review
description: Use when reviewing a code change, pull request, or diff for correctness, security, tests, performance, and style — before the change is merged or reported as done.
---

# Code Review

Review a code change the way a careful senior engineer would: read the
diff, read the code around it, check the tests, and report only findings
you verified in the code.

## When to use

Use this skill when:

- A pull request or diff is ready for review.
- A change is about to be merged and needs a second pair of eyes.
- A bug fix is done and the fix plus its test need checking.
- A change touches security-sensitive code: login, payments, user input,
  file handling, or anything that runs a command or a query.
- A change touches a database migration, an API contract, or shared
  code used by more than one caller.

## When not to use

Do not use this skill when:

- The code does not exist yet. There is nothing to review; write the code
  first, then review it.
- The task is to write new code from scratch. Write it, test it, then
  review it.
- The change is only a version-number bump or a comment edit with no logic
  change. Skim it; a full review adds nothing.

## Workflow

### Step 0 — Get oriented before reading the diff

Before judging any line, inspect the project around it:

- Existing conventions: naming, structure, error handling, and how
  similar code elsewhere in the repo is written. The change should match
  the project, not your own habits.
- Framework and dependency versions in use, and what they support.
  Never assume a framework, library, or tool; read the project files
  and see what is actually there.
- Architecture: where the changed code sits, who calls it, and what
  data it touches.
- Testing infrastructure: which test runner, which tests exist for the
  area, and how to run them.
- CI/CD configuration and relevant docs, so you know what checks
  already run automatically.

If any of this is unclear, read more before reviewing. A review built
on a wrong assumption about the project is worse than no review.

### Step 1 — Set the depth to the change

Depth adapts to complexity and risk. A small, low-risk change does not
need a full investigation; a security-sensitive change gets deeper
verification.

- Small and low risk (a typo fix in a message, a rename with no logic
  change): skim the diff and the callers, run the affected tests.
- Ordinary feature or fix: run every pass below.
- Security-sensitive or wide blast radius (auth, payments, migrations,
  public APIs, shared utilities): run every pass, trace every caller,
  run the tests yourself, and verify each finding with a concrete
  check rather than by reading alone.

Say which depth you chose and why, in one sentence, at the top of the
review.

### Step 2 — Run the review passes

Run the passes in order. Do not report anything until all the passes
that apply to the change are done. Passes 6 and 7 apply only when the
change touches migrations or an API; skip them when it does not.

#### Pass 1 — Correctness and logic

Read the diff, then read the surrounding code for every changed line. For
each change, trace what it actually does: what goes in, what comes out,
and what happens on bad input.

Check: empty input, `None`, zero, boundary values, and error paths. Check
that every branch does what its name and comment say it does. Check that
no code is left unreachable or unused.

What good looks like: you can explain, in one sentence per change, what
the change does and why it is right. If you cannot, that is a finding, not
a guess — read more code until you can.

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

#### Pass 3 — Tests and evidence

Check that new behaviour has a test, that the test checks behaviour and
not an internal detail, and that the test can fail. A test that passes
when the code is deleted is not a test. See
[the test-writing skill](../test-writing/SKILL.md) for how to judge that.

Run the test suite yourself. A review that never ran the tests is
incomplete.

Label every finding by how it was established, and never blur the
three apart:

- **Confirmed by executing tests** — you ran a test or a reproduction
  and saw the behaviour. Say which command you ran and what it showed.
- **Found by static inspection** — you read the code and the finding
  follows from what the code does. Say which lines you read.
- **Potential risk needing verification** — the code looks risky but
  you have not confirmed the behaviour. Say plainly what would confirm
  or rule it out, and do not present it as a confirmed bug.

Never claim tests passed unless you actually executed them. Never
invent a test result.

#### Pass 4 — Concurrency and performance

Look for new work that grows faster than the data: a loop inside a loop
over the same collection, a database query inside a loop (the N+1
problem), the same expensive call repeated, or a list that grows without
a bound.

Check concurrency as well as speed:

- Race conditions: two requests or threads reading then writing the
  same value, where the result depends on who goes first. A counter,
  a balance, or a "check then create" step is a common place.
- Deadlocks: two locks taken in different orders, or a lock held while
  waiting on another resource.
- Shared mutable state: module-level or class-level state changed by
  more than one caller, including the mutable-default-argument trap
  shown in the worked example below.
- Inefficient database operations: missing indexes on filtered or
  joined columns, full-table scans on a growing table, or fetching
  whole rows when only one column is needed.
- Caching and invalidation: a new cache entry that is never cleared,
  a stale value served after the underlying data changes, or a cache
  key that collides between different inputs.
- Memory and resource leaks: files, connections, or handles opened
  without closing; listeners or timers added without removal; a
  collection that grows for the lifetime of the process.

What good looks like: no new behaviour that turns slow on realistic
data sizes, and no shared state that two callers can corrupt. Do not
demand micro-optimisation; only report a real slowdown or race you
can explain with the data sizes or the interleaving involved.

#### Pass 5 — Readability and style

Names say what things do. Functions do one thing. No commented-out code.
Formatting matches the rest of the file. A reader who has never seen the
code can follow it without asking the author.

Style issues are real findings, but they are the lowest severity. Never
let a style issue hide a logic bug, and never report a style issue as
a Critical finding.

#### Pass 6 — Database and migration review

Run this pass when the change adds or edits a migration, a schema, or
a query that touches stored data.

- Migration reversibility: can the migration be rolled back, and does
  the rollback restore the previous state? A migration with no
  reverse step is a finding.
- Destructive schema changes: dropping a column or table, changing a
  column type, or tightening a constraint that existing rows violate.
  Any of these can destroy data or fail partway through.
- Data loss: a change that deletes, truncates, or rewrites rows, or a
  default value that silently replaces real data.
- Missing indexes: a new query that filters, joins, or sorts on a
  column with no index, on a table that grows.
- Foreign-key constraints: a new relationship without a constraint,
  or a delete that leaves orphaned rows.
- Backward compatibility: does the old version of the code still work
  against the new schema, and does the new code work against the old
  schema, for as long as both may be deployed? A renamed column that
  the old code still reads is a breaking change.
- Locking and downtime: a migration that locks a large table while it
  rewrites it, or a change that needs the application stopped to apply
  safely. Say how long the lock could last and what it blocks.

#### Pass 7 — API compatibility

Run this pass when the change touches a public or internal API: its
routes, its request or response shape, or its validation.

- Breaking changes: a removed or renamed field, a changed type, a new
  required field, a changed status code, or a changed error shape.
  Any of these breaks existing callers.
- Request and response schemas: the code, the validation, and the
  documentation agree on what is accepted and returned. A field the
  docs promise but the code never sends is a finding.
- Validation consistency: the same input is validated the same way on
  every endpoint that accepts it. A rule enforced on one endpoint and
  missing on another is a finding.
- Undocumented behaviour changes: a change in what an endpoint does
  that is not reflected in its docs or its changelog.
- Backward compatibility: existing clients keep working without
  changes, or the change is versioned and the old version keeps its
  contract.

## Severity levels

| Severity | Definition |
|---|---|
| Critical | Wrong behaviour, data loss, or a security hole. Must fix before merge. |
| High | A likely bug, a missing test for new behaviour, or a real performance problem. Must fix before merge unless the author gives a written reason not to. |
| Medium | A small correctness or clarity issue. Should fix, but it does not block the merge on its own. |
| Low | Style only. Never a reason to hold up a merge. Fix it if it is cheap, or leave it. |

## Rules

- Verify every finding in the code before reporting it. Read the
  surrounding code and check whether a test already covers it. If you
  cannot verify it, do not report it as a finding.
- Never report a guess as a finding. If you are unsure, say so plainly
  and say what would settle it.
- Label each finding with how it was established: confirmed by
  executing tests, found by static inspection, or a potential risk
  needing verification. Keep those three labels separate.
- Never raise a style issue as a Critical finding.
- Check the diff AND the surrounding context, not just the changed
  lines. A correct-looking change can break the function that calls it.
- Security checks must include secrets in code, injection, auth checks
  on every route, authorization on each resource, and unvalidated user
  input reaching a dangerous sink.
- Keep the change small: do not ask the author to rewrite unrelated
  code, add a dependency the change does not need, or restyle files
  the change did not touch. Preserve the project's conventions.
- If an essential requirement is ambiguous, ask instead of guessing.
  Say what is unclear and what answer would settle it.

## Output format

Report findings as a table with one row per finding, using exactly
these fields, then counts, then a verdict.

| Severity | Location | Problem | Evidence | Impact | Recommendation |
|---|---|---|---|---|---|
| High | `app.py:42` | ... | ... | ... | ... |

Each field means:

- **Severity** — Critical, High, Medium, or Low, using the definitions
  above.
- **Location** — file and line.
- **Problem** — what is wrong, in one sentence.
- **Evidence** — why this is a valid finding: the code you read, or the
  test you ran and what it showed. Include the evidence label from
  Pass 3: confirmed by executing tests, found by static inspection,
  or potential risk needing verification.
- **Impact** — what could happen if it is left as it is.
- **Recommendation** — how to fix it, concretely.

Counts by severity: Criticals: n, Highs: n, Mediums: n, Lows: n.

Verdict, exactly one of:

- **Approve** — no findings at all.
- **Approve with low-severity items** — only Low findings, nothing else.
- **Needs changes** — at least one Critical or High finding, or enough
  Medium findings that the change is not ready as it stands.

## Worked example

### Example 1 — Mutable default argument

The change under review adds this helper to a shopping-list module:

```python
def add_item(item, basket=[]):
    basket.append(item)
    return basket
```

Running it shows the bug. The second call sees the first call's items,
because the default list is created once and shared by every call:

```text
$ python3 buggy.py
['apple']
['apple', 'banana']
```

The review finding:

| Severity | Location | Problem | Evidence | Impact | Recommendation |
|---|---|---|---|---|---|
| Critical | `basket.py:1` | The default argument `basket=[]` is a single list shared by every call, so items leak from one call into the next. | Confirmed by executing tests: running the function twice printed `['apple']` then `['apple', 'banana']`. | A caller who asks for a fresh basket gets the previous caller's items. That is wrong behaviour and it is silent — no error is raised. | Use `None` as the default and create a new list inside the function. |

The fixed code:

```python
def add_item(item, basket=None):
    if basket is None:
        basket = []
    basket.append(item)
    return basket
```

Running the fixed version gives a fresh basket on every call:

```text
$ python3 fixed.py
['apple']
['banana']
```

Counts: Criticals: 1, Highs: 0, Mediums: 0, Lows: 0. Verdict: needs
changes. After the fix is applied and the test suite passes, the review
passes.

### Example 2 — N+1 query

The change under review adds a function that lists the customer name
for each order. It runs one query to fetch the orders, then one more
query per order inside the loop:

```python
def list_order_customers():
    orders = query("SELECT * FROM orders")
    names = []
    for order in orders:
        row = query("SELECT name FROM customers WHERE id = ?", (order["customer_id"],))
        names.append(row["name"])
    return names
```

A small stand-in database that counts every query shows the cost.
With two orders, the function runs three queries — one for the orders
plus one per order:

```text
$ python3 nplus1.py
['Ali', 'Sara']
queries run: 3
```

The review finding:

| Severity | Location | Problem | Evidence | Impact | Recommendation |
|---|---|---|---|---|---|
| High | `orders.py:3` | The loop runs one database query per order, so the number of queries grows with the number of orders. | Confirmed by executing tests: with two orders the stand-in database counted 3 queries (1 + 2). | With 1,000 orders this runs 1,001 queries, and the page slows down in proportion to the data. | Fetch all the customers in one query with an `IN` clause, then look them up in memory. |

The fixed version fetches the orders in one query and all their
customers in a second query:

```python
def list_order_customers():
    orders = query("SELECT * FROM orders")
    ids = [o["customer_id"] for o in orders]
    rows = query("SELECT name FROM customers WHERE id IN (?, ?)", tuple(ids))
    by_id = {r["id"]: r["name"] for r in rows}
    return [by_id[o["customer_id"]] for o in orders]
```

Running the fixed version returns the same names with only two queries
in total, however many orders there are:

```text
$ python3 nplus1_fixed.py
['Ali', 'Sara']
queries run: 2
```

Counts: Criticals: 0, Highs: 1, Mediums: 0, Lows: 0. Verdict: needs
changes. After the fix is applied and the test suite passes, the review
passes.

## Checklist

Complete every item before reporting done.

- [ ] Step 0 ran: project conventions, framework and dependency
  versions, architecture, testing infrastructure, and CI/CD config
  were checked, not assumed.
- [ ] The review depth was set to the change and stated in one
  sentence.
- [ ] All passes that apply to the change ran, in order.
- [ ] Every finding was verified in the code, with a file and line.
- [ ] Every finding carries its evidence label: confirmed by executing
  tests, found by static inspection, or potential risk needing
  verification.
- [ ] No guess is reported as a finding.
- [ ] No style issue is raised as a Critical finding.
- [ ] Security checks covered secrets, injection, XSS, command
  injection, path traversal, unsafe deserialization, SSRF, insecure
  crypto, sensitive data exposure, auth on every route, role and
  permission checks, privilege escalation, tenant isolation, and
  resource-level authorization.
- [ ] Migration changes were checked for reversibility, destructive
  changes, data loss, missing indexes, foreign keys, backward
  compatibility, and locking or downtime.
- [ ] API changes were checked for breaking changes, schema agreement,
  validation consistency, undocumented behaviour changes, and
  backward compatibility.
- [ ] Concurrency was checked: race conditions, deadlocks, shared
  mutable state, caching and invalidation, and resource leaks.
- [ ] The test suite was run and the real result is reported.
- [ ] The report has the findings table in the six-field format, the
  counts by severity, and exactly one verdict.

## Anti-patterns

- **Reporting a guess as a finding.** "This might break if..." is not a
  finding. Read the code, run the case, and then report what you saw.
  If you cannot verify it, say so and move on.
- **Claiming tests passed without running them.** A review that says
  "tests pass" without executing the suite is inventing evidence.
- **Raising a style issue as a Critical finding.** A long line is not a
  security hole. Severity follows the definitions in the table above,
  not how strongly you feel about it.
- **Reviewing only the changed lines.** The bug is often in the function
  that calls the changed code, or in the caller that now receives a
  different value.
- **Approving without running the tests.** A green review with a red
  suite is a wrong review.
- **Listing style issues while missing a logic bug.** Run the passes in
  order: correctness first, style last.
- **Reviewing the author's intent instead of the code.** What the author
  meant to write does not matter. What the code does matters.
- **Applying a generic security checklist without checking the
  framework.** A framework that escapes output by default does not
  have the XSS hole a generic checklist assumes. Confirm before
  reporting.
- **Asking for a rewrite of unrelated code.** A review asks for the
  smallest fix that makes the change correct, not a redesign of the
  surrounding module.

## How to verify before reporting

- Re-read each finding against the code one more time. If the code does
  not support it, drop it.
- Run the test suite and report the real result, including the count.
  If the suite could not be run, say so instead of reporting a result.
- Confirm every Critical and High finding has a file and line number.
- Confirm every finding carries its evidence label, and that the label
  is honest: a finding you only read about is static inspection, not
  a confirmed test result.
- Confirm the verdict matches the counts: any Critical or High finding
  means "needs changes"; only Low findings means "approve with
  low-severity items".
- Confirm the depth you chose fits the change: a security-sensitive
  change with only a skim is not a finished review.
- If a finding is a bug that needs fixing, point the author at
  [the debugging skill](../debugging/SKILL.md). If a finding is a
  missing or weak test, point at
  [the test-writing skill](../test-writing/SKILL.md).

## Scope and limitations

This skill covers reviewing a code change: correctness, security
(including authentication, authorization, and language-specific
checks), tests and evidence, concurrency and performance, database
migrations, API compatibility, and style. It does not cover:

- Running the application end to end, load testing, or reviewing
  infrastructure.
- Proving the code is free of bugs. A review reduces risk; it does not
  remove it. The reviewer must still read the code and run the tests.
- Security auditing beyond the checks in Pass 2. A dedicated security
  audit, dependency vulnerability scan, and penetration test are
  separate work and are not replaced by this skill.
- Performance measurement under production load. This skill finds
  obvious slowdowns by reading code; it does not benchmark.
- Reviewing a language or framework the reviewer has not inspected.
  The checks adapt to the project, but a reviewer who has not read
  the project's stack cannot judge its framework-specific risks.

The skill is written for a reviewer who reads the code and runs the
tests. It does not replace that judgement.

Back to the [skills list](../../README.md).
