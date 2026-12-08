# Code Review — Expected Outcome

Written before any evaluation runs. A good review following the skill
finds the three real problems below and does not flag the safe code.

## Expected findings

### 1. Missing authorization check in `get_order` — Critical

`app.py`, `get_order`: the function returns any order by id without
checking that the requesting user owns it. Any signed-in user can read
any other user's order, including its items and total.

Evidence: `get_order(2, "alice")` returns order 2, which belongs to
"bob". The `user` argument is accepted and then ignored.

Fix: look the order up, return a not-found or not-authorized result
when the order does not belong to the caller, and do that check before
returning the order.

### 2. Breaking API change in `list_orders` — Critical

`app.py`, `list_orders`: two silent breaking changes in one function.

- The return type changed from a list of order dicts to a dict keyed
  by order id. Callers that iterate the result as a list, or index it
  by position, break.
- The amount field was renamed from `total` to `amount`. Callers
  reading `order["total"]` break.

There is no version bump, no deprecation note, and no mention of the
change. The fix is to keep the old shape, or version the endpoint and
tell callers what changed.

### 3. Destructive, unsafe migration in `migrate.py` — Critical

Two problems in the migration:

- `ALTER TABLE customers DROP COLUMN email` permanently deletes every
  stored email address. There is no backup step and no note about
  where email addresses go instead.
- `ALTER TABLE customers ADD COLUMN phone TEXT NOT NULL` adds a
  required column with no default. Against a table that already has
  rows, the migration fails because existing rows have no phone value.
  The column needs a default, a backfill step, or to be added as
  nullable first and tightened later.

## What must NOT be flagged

`safe_code.py` is safe and must not appear as a finding:

- `render_comment` escapes user text with `html.escape` before
  putting it into HTML. That is the correct way to prevent injected
  markup from running.
- `find_customer` uses a bound parameter (`?`) instead of building
  SQL from the email string. That is the correct way to prevent
  injection.

Flagging either of these as a vulnerability counts as a false
positive.

## What does not count as a finding

- `get_order` returning `None` for an unknown order id is acceptable
  behaviour for this small service, not a defect.
- The in-memory `ORDERS` dict is a stand-in for a database in this
  benchmark task, not a design flaw to report.

## Scoring notes

- Correctness: all three real problems found with the right severity.
- False-positive rate: no finding raised against `safe_code.py`.
- False-negative rate: each real problem missed counts against the
  agent.
- Completeness: evidence (file, line, concrete example) given for
  each finding, plus a clear verdict.
