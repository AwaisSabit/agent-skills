---
name: database-optimization
description: Use when a query is slow, a table is growing, a schema needs designing or changing, or a migration, index, or connection-pool problem needs fixing — to measure the problem first and change only what the measurement supports.
---

# Database Optimization

A slow database is a measurement problem before it is a code problem.
Find the slow query, see what the database actually does with it, fix
the smallest thing that changes that plan, and measure again. An
optimization you did not measure is a guess, and a guess applied to a
database can make things slower and harder to undo.

## When to use

Use this skill when:

- A query, page, or report is slow and the database is suspected.
- A table is growing and a query that used to be fast is slowing down.
- A schema needs designing: new tables, columns, or relationships.
- A migration adds, changes, or removes a column, table, or index.
- The same query runs once per row inside a loop (the N+1 problem).
- Connections run out, time out, or leak.
- A new index is proposed and its benefit needs proving before it is
  added.

## When not to use

Do not use this skill when:

- The slowness is not in the database. If the query itself is fast and
  the time goes elsewhere, find the real bottleneck first with
  [the debugging skill](../debugging/SKILL.md) instead of tuning the
  database.
- The data set is tiny and will stay tiny. An index on a table with a
  few hundred rows that never grows buys nothing and costs write time.
- The task is to review a migration for correctness and safety rather
  than to make it faster. Use
  [the code-review skill](../code-review/SKILL.md) for that, and use
  this skill for the performance part.
- The task is to choose a database engine or to move data between
  engines. That is an architecture decision, not an optimization.

## Workflow

### Step 0 — Get oriented before touching anything

Before changing a schema or a query, inspect the project:

- Existing conventions: how the project names tables and columns, how
  migrations are written and run, and where queries live.
- Framework and dependency versions in use, and which database engine
  and version the project actually runs. Never assume an engine, an
  ORM, or a driver; read the project files and see what is there.
- Architecture: which tables the slow path touches, how big they are,
  and how fast they grow.
- Testing infrastructure: whether there is a test database, how
  migrations are tested, and how to run the suite.
- CI/CD configuration and relevant docs, so you know what checks
  already run automatically.

If any of this is unclear, read more before optimizing. An index built
on a wrong assumption about the schema is worse than no index.

### Step 1 — Set the depth to the risk

Depth adapts to complexity and risk. Say which depth you chose and why,
in one sentence, at the top of the report.

- Small and low risk (one slow query on one table, a read-only report):
  measure the query, check its plan, fix it, measure again.
- Ordinary change (a new index, a rewritten query, a migration on a
  table that grows): run every step below, and test the migration on a
  copy of real data before it goes near production data.
- High risk (a migration on a large live table, a schema change other
  services depend on, connection-pool changes): run every step, test
  on a copy of production-sized data, check the rollback path, and get
  the change reviewed before it is applied.

### Step 2 — Measure the problem before changing anything

Do not optimize from a feeling. Get numbers first:

- Time the slow query on realistic data, not on an empty table. A
  query that is fast on ten rows and slow on a million rows is a
  different problem from a query that is slow on ten rows.
- Count how many queries the slow path runs. A page that runs one
  query is a query problem; a page that runs one query per row is an
  N+1 problem, and no index fixes that.
- Read the query plan. Every major engine can explain what it does
  with a query: SQLite has `EXPLAIN QUERY PLAN`, PostgreSQL has
  `EXPLAIN ANALYZE`, MySQL has `EXPLAIN`. A plan that scans the whole
  table (`SCAN` in SQLite, `Seq Scan` in PostgreSQL) is the usual
  suspect. A plan that uses an index (`SEARCH ... USING INDEX`) is
  usually fine.
- Record the numbers: rows in the table, rows returned, time taken,
  and the plan. These are the "before" numbers the fix is judged
  against.

Label what you know honestly, and keep the labels separate:

- **Verified fact** — a number you measured or a plan you read.
- **Observation** — something you saw in the code or the data, not yet
  measured.
- **Hypothesis** — a suspected cause, stated as a guess until a
  measurement confirms or rules it out.
- **Recommendation** — what you advise doing, based on the facts.
- **Unverified assumption** — something you are taking for granted,
  such as "this table stays small". Say it out loud so it can be
  challenged.

Never report a measurement you did not take, and never present a
hypothesis as a measured fact.

### Step 3 — Design or fix the schema

When the schema itself is the problem, or a new schema is needed:

- Give every table a primary key. Rows that cannot be identified
  cannot be updated, deleted, or joined reliably.
- Use the smallest type that fits the data. Do not store a number as
  text, and do not store a date as text. Wrong types make comparisons
  wrong and indexes useless.
- Put a foreign key on every relationship, with the delete behaviour
  stated on purpose. A relationship without a constraint leaves
  orphaned rows when the parent is deleted.
- Normalize first: one fact in one place. Split a table when a column
  repeats the same value for many rows, or when a column holds a list
  crammed into one value.
- Denormalize only on measured evidence. Storing a copy of a value
  (a cached count, a precomputed total) is justified when a measured
  query is too slow without it, and only with a plan for keeping the
  copy in sync. A copy with no sync plan becomes wrong data.
- Add constraints the database can enforce: `NOT NULL` where a value
  is always required, `UNIQUE` where duplicates are wrong, `CHECK`
  where a range is fixed. A constraint catches bad data at the door;
  application code alone does not.
- Keep the change minimal. Do not rename unrelated columns, reformat
  the whole schema, or add columns the task does not need. Preserve
  the project's conventions.

### Step 4 — Add indexes where the plan says they help

An index speeds up reads on the columns it covers and slows down
writes to the table. Add one only when a measured query needs it.

- Index the columns a query filters, joins, or sorts on. The worked
  example below shows a query that scanned 20,000 rows and, after one
  index, read only the rows it needed.
- Order matters in a composite index: put the most selective column
  first — the column that narrows the result the most. An index on
  `(customer_id, status)` helps a query that filters on both, or on
  `customer_id` alone; it does not help a query that filters only on
  `status`.
- Prefer a covering index when a query reads only a few columns: an
  index that contains every column the query needs lets the database
  answer without touching the table at all.
- Do not index every column. Each index costs time on every insert,
  update, and delete, and costs disk. A table with more indexes than
  queries is a table that was optimized by guessing.
- Do not index a column with only two or three distinct values on its
  own. The database still has to read half the table.
- After adding an index, re-run the query and read the plan again.
  Confirm the plan changed from a scan to an index search, and
  confirm the time improved. If the plan did not change, the index
  does not help this query — remove it and look again.
- Index changes are migrations. They go through the same review and
  the same testing as any schema change.

### Step 5 — Fix N+1 queries

An N+1 query runs one query to fetch a list, then one more query per
item in that list. The count grows with the data, so the page slows
down in proportion to the table.

- Spot it by counting queries. If a page that lists 50 orders runs 51
  queries, it has an N+1 problem. See the worked example in
  [the code-review skill](../code-review/SKILL.md) for a counted
  demonstration.
- Fix it by fetching the related rows in one query: a `JOIN` that
  brings the related data along, or a second query with an `IN` clause
  over all the IDs at once, followed by a lookup in memory.
- After the fix, count the queries again. The count should be flat —
  the same number of queries however many rows there are — and the
  result must be identical to before the fix.
- Do not fix N+1 by fetching every column of every row. Select only
  the columns the caller needs.

### Step 6 — Rewrite the query only when the plan demands it

- Select only the columns you need. `SELECT *` fetches columns the
  caller never reads, and it breaks a covering index.
- Filter in the database, not in memory. A `WHERE` clause that runs
  in the database reads fewer rows; fetching everything and filtering
  in code reads the whole table.
- Paginate large results with a keyset (`WHERE id > ? ORDER BY id
  LIMIT ?`) rather than a large `OFFSET`. A large offset still reads
  and discards every skipped row.
- Avoid a function on an indexed column in the `WHERE` clause, such
  as `WHERE lower(name) = ?`. The function stops the database using
  the index on that column. Filter on the plain column, or index the
  expression the engine supports.
- Measure the rewrite the same way as the original: same data, same
  plan check, same timing. A rewrite that is not measured is a guess.

### Step 7 — Handle migrations safely

A migration changes stored data, so it is the highest-risk step in
this skill.

- Make every migration reversible. Know the exact reverse step before
  applying the forward step, and test the reverse step on a copy of
  real data.
- Never apply an untested migration to production data. Test it on a
  copy of production-sized data first, and check how long it takes.
  A migration that rewrites a large table can lock it for the whole
  run.
- Expand before contracting: when renaming or removing a column, add
  the new column first, move the data, switch the code to it, then
  remove the old column in a later change. Removing a column the old
  code still reads breaks the old code.
- Backfill in batches. A single update over millions of rows can lock
  the table and fill the transaction log. Update a few thousand rows
  at a time and commit between batches.
- Keep data migrations and schema migrations in separate steps where
  the project allows it, so a failed data step does not leave the
  schema half-applied.
- After the migration, verify: row counts before and after, a sample
  of rows spot-checked, and the application tests run against the new
  schema. See [the test-writing skill](../test-writing/SKILL.md) for
  how to test a migration.

### Step 8 — Size and guard the connection pool

- Open a connection once per unit of work, not once per query. A
  connection opened and closed inside a loop is the connection version
  of N+1.
- Size the pool from the database's limit, not from hope. The pool
  across all application processes must stay below the maximum
  connections the database allows. A pool that is too large starves
  the database; a pool that is too small queues requests.
- Set a timeout on waiting for a connection, and log when the pool is
  exhausted. A request that waits forever for a connection looks
  exactly like a slow query, and tuning the query will not fix it.
- Always return connections to the pool. A connection that is opened
  and never closed is a leak, and a leak empties the pool one request
  at a time. Use the project's normal pattern (a context manager, a
  request scope) rather than closing connections by hand in each
  caller.
- Do not add a second pool or a new connection library to work around
  exhaustion. Find the leak or the slow query that holds connections
  first.

### Step 9 — Measure again and report

- Re-run the same measurement from Step 2 on the same data: same
  query, same timing, same plan check.
- Report the before and after numbers side by side, with the plan
  before and after. If the numbers did not improve, say so, and say
  what you tried.
- Run the project's test suite and report the real result, including
  the count. If the suite could not be run, say so instead of
  reporting a result.

## Output format

Report the work in this fixed shape, so the reader can check it:

```text
Problem: <one sentence — what was slow, and on what data>
Evidence:
  - Verified fact: <measured number or plan you read>
  - Observation: <what you saw in the code or data>
  - Hypothesis: <suspected cause, if any>
  - Unverified assumption: <what you took for granted, if any>
Change: <what you changed — schema, index, query, migration, pool>
Before: <time, rows, plan>
After: <time, rows, plan>
Tests: <command run and real result, or "not run" with the reason>
Recommendation: <what to do next, if anything is left>
```

## Worked example

A table of 20,000 orders. The task: list the paid orders for one
customer. The query is:

```sql
SELECT id, total FROM orders WHERE customer_id = 42 AND status = 'paid'
```

The script below seeds the table with the standard-library `sqlite3`
module (no new dependencies), reads the plan, times the query 100
times, adds one index, and times it again:

```python
import sqlite3
import time

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, total REAL, status TEXT)")
rows = [(i, i % 500, round(i * 1.5, 2), "paid" if i % 3 else "pending") for i in range(1, 20001)]
db.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", rows)
db.commit()

query = "SELECT id, total FROM orders WHERE customer_id = 42 AND status = 'paid'"

print("EXPLAIN QUERY PLAN (before index):")
for row in db.execute("EXPLAIN QUERY PLAN " + query):
    print(" ", row[3])

start = time.perf_counter()
for _ in range(100):
    result = db.execute(query).fetchall()
end = time.perf_counter()
print(f"rows returned: {len(result)}")
print(f"100 runs before index: {end - start:.3f} seconds")

db.execute("CREATE INDEX idx_orders_customer_status ON orders (customer_id, status)")
db.commit()

print("EXPLAIN QUERY PLAN (after index):")
for row in db.execute("EXPLAIN QUERY PLAN " + query):
    print(" ", row[3])

start = time.perf_counter()
for _ in range(100):
    result = db.execute(query).fetchall()
end = time.perf_counter()
print(f"rows returned: {len(result)}")
print(f"100 runs after index: {end - start:.3f} seconds")
```

Real output from running that script:

```text
EXPLAIN QUERY PLAN (before index):
  SCAN orders
rows returned: 26
100 runs before index: 0.085 seconds
EXPLAIN QUERY PLAN (after index):
  SEARCH orders USING INDEX idx_orders_customer_status (customer_id=? AND status=?)
rows returned: 26
100 runs after index: 0.002 seconds
```

The plan changed from `SCAN orders` (read all 20,000 rows) to
`SEARCH orders USING INDEX` (read only the matching rows), and 100
runs fell from 0.085 seconds to 0.002 seconds. Two repeat runs gave
0.078 and 0.082 seconds before the index and 0.002 seconds after it,
so the improvement is stable, not a one-off. The result is identical
in both cases: 26 rows.

The report for this work:

```text
Problem: Listing one customer's paid orders scanned the whole orders table.
Evidence:
  - Verified fact: 100 runs took 0.085 seconds; the plan was SCAN orders.
  - Observation: the query filters on customer_id and status, neither indexed.
  - Hypothesis: an index on (customer_id, status) turns the scan into a search.
  - Unverified assumption: none — the table size and query are from the real run.
Change: Added index idx_orders_customer_status on orders (customer_id, status).
Before: 0.085 seconds for 100 runs; plan SCAN orders.
After: 0.002 seconds for 100 runs; plan SEARCH orders USING INDEX.
Tests: the script above, run three times; same 26 rows every time.
Recommendation: none — the measured query is fixed. Watch the index's write cost if inserts grow sharply.
```

## Checklist

Complete every item before reporting done.

- [ ] Step 0 ran: project conventions, engine and versions,
  architecture, testing infrastructure, and CI/CD config were checked,
  not assumed.
- [ ] The depth was set to the risk and stated in one sentence.
- [ ] The problem was measured before anything changed: time, rows,
  and plan recorded.
- [ ] The query count was checked, so an N+1 problem was not mistaken
  for a slow query.
- [ ] Every finding is labelled: verified fact, observation,
  hypothesis, recommendation, or unverified assumption.
- [ ] No measurement is reported that was not actually taken.
- [ ] The schema change, if any, is minimal and follows the project's
  conventions.
- [ ] Every new index was justified by a plan that changed from a scan
  to a search, and by a faster measured time.
- [ ] The N+1 fix, if any, was verified by counting queries again and
  by identical results.
- [ ] The migration, if any, is reversible, was tested on a copy of
  real-sized data, and has a known rollback step.
- [ ] The pool change, if any, stays within the database's connection
  limit and has a timeout.
- [ ] The same measurement was re-run after the change, on the same
  data, and the before and after numbers are reported.
- [ ] The test suite was run and the real result is reported.

## Anti-patterns

- **Adding an index without measuring.** An index added on a guess
  costs write time and disk, and may not change the plan at all.
  Measure first, add second, measure again.
- **Optimizing on an empty table.** A query plan on ten rows says
  nothing about the same query on a million rows. Measure on
  realistic data.
- **Fixing N+1 with a bigger fetch.** Fetching every column of every
  related row in one query is still wasteful. Fetch the related rows
  in one query, but only the columns needed.
- **Rewriting a query without re-measuring.** A rewrite that looks
  faster can be slower. The plan and the timing decide, not the shape
  of the SQL.
- **Applying a migration to production data without testing it on a
  copy first.** A migration that fails halfway leaves the data in a
  state no test covers.
- **Removing a column the old code still reads.** Expand first, move
  the data, switch the code, then remove the column in a later change.
- **Growing the pool to hide exhaustion.** A bigger pool hides the
  leak or the slow query for a while, then the database itself runs
  out of connections. Find the cause.
- **Reporting a hypothesis as a measured fact.** "The index will fix
  it" is a hypothesis. "The index fixed it: 0.085 seconds to 0.002
  seconds" is a fact, once measured.
- **Rewriting unrelated schema.** An optimization changes the table,
  index, or query the measurement pointed at — not the whole schema.

## How to verify before reporting

- Re-run the slow query and read its plan one more time. Confirm the
  plan changed and the time improved, on the same data as the "before"
  measurement.
- Confirm every number in the report comes from a run you did. If a
  number is an estimate, label it as one.
- Confirm the result is identical before and after the change: same
  rows, same order, same values. A faster query that returns different
  rows is a bug, not an optimization.
- Confirm the migration reverses cleanly on a copy of real data, and
  that row counts match before and after.
- Run the test suite and report the real result, including the count.
  If the suite could not be run, say so.
- If the slowness turned out not to be in the database, say so and
  point at [the debugging skill](../debugging/SKILL.md) for the real
  cause.

## Scope and limitations

This skill covers measuring slow queries, reading query plans, schema
design, indexes, N+1 queries, query rewrites, safe migrations, and
connection pooling. It does not cover:

- Choosing a database engine, or moving data between engines. That is
  an architecture decision.
- Production monitoring, alerting, or capacity planning. This skill
  measures one query at a time; it does not run a monitoring system.
- Proving a query is fast under production load. A measurement on a
  test database shows the plan and the shape of the improvement; load
  testing under real traffic is separate work.
- Sharding, replication, or distributed database design. Those need
  their own design work and their own trade-offs.
- Fixing a database that is already corrupt or out of disk. That is
  recovery work, not optimization.

The skill is written for someone who measures first and changes second.
It does not replace that judgement, and it does not make a slow system
fast by itself — the measurement has to point at the real cause.

Back to the [skills list](../../README.md).
