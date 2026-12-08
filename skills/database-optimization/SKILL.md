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

Give every table a primary key, use the smallest type that fits the
data, put a foreign key on every relationship with the delete behaviour
stated on purpose, and normalize first — one fact in one place.
Denormalize only on measured evidence, with a plan for keeping the copy
in sync. Add constraints the database can enforce (`NOT NULL`, `UNIQUE`,
`CHECK`), and keep the change minimal. Full detail:
[references/schema-design.md](references/schema-design.md).

### Step 4 — Add indexes where the plan says they help

Index the columns a query filters, joins, or sorts on, most selective
first in a composite index, and prefer a covering index when a query
reads only a few columns. Do not index every column or a column with
only two or three distinct values. After adding an index, re-run the
query and read the plan again: if it did not change from a scan to an
index search, remove the index and look again. Full detail:
[references/indexes.md](references/indexes.md).

### Step 5 — Fix N+1 queries

Spot N+1 by counting queries: a page listing 50 orders that runs 51
queries has one. Fix it by fetching the related rows in one query — a
`JOIN`, or a second query with an `IN` clause over all the IDs at once —
selecting only the columns the caller needs. Count again after the fix:
the count must be flat however many rows there are, and the result
must be identical. Full detail:
[references/n-plus-one.md](references/n-plus-one.md).

### Step 6 — Rewrite the query only when the plan demands it

Select only the columns you need, filter in the database rather than in
memory, paginate with a keyset instead of a large `OFFSET`, and avoid a
function on an indexed column in the `WHERE` clause. Measure the rewrite
the same way as the original: same data, same plan check, same timing.
Full detail:
[references/query-rewriting.md](references/query-rewriting.md).

### Step 7 — Handle migrations safely

Make every migration reversible and test the reverse step on a copy of
real data before applying it. Expand before contracting when renaming
or removing a column, backfill in batches, and verify row counts and a
sample of rows after the migration. Full detail:
[references/migrations.md](references/migrations.md).

### Step 8 — Size and guard the connection pool

Open a connection once per unit of work, size the pool from the
database's connection limit (the pool across all processes must stay
below it), set a timeout on waiting for a connection, and always return
connections to the pool. Do not add a second pool to work around
exhaustion — find the leak or the slow query first. Full detail:
[references/connection-pools.md](references/connection-pools.md).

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

Two worked examples live in [examples/](examples/README.md). Both
were run for real; the numbers below are from those runs.

**One index turns a scan into a search** —
[examples/orders_index_demo.py](examples/orders_index_demo.py) seeds
20,000 orders and times this query 100 times:

```sql
SELECT id, total FROM orders WHERE customer_id = 42 AND status = 'paid'
```

Before the index the plan was `SCAN orders` and 100 runs took 0.085
seconds. After adding one index on `(customer_id, status)` the plan
was `SEARCH orders USING INDEX` and 100 runs took 0.002 seconds.
Same 26 rows both times; repeat runs gave 0.080–0.104 seconds before
and 0.002 seconds after, so the improvement is stable.

**Fixing an N+1 query and a missing index** —
[examples/library.py](examples/library.py) with
[examples/measure.py](examples/measure.py): a library of 50 authors
and 1,000 books. Before the fix, `get_books_with_authors` ran 1,001
queries and `books_by_author` scanned the whole table (`SCAN books`).
After the fix — one join with `ORDER BY books.id`, and an index on
`books.author_id` created in `connect()` — the list runs 1 query and
the plan reads `SEARCH books USING INDEX idx_books_author_id`. Same
1,000 rows, same shape, same order. The full before/after runs are in
[examples/README.md](examples/README.md).

The report for the index example:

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
