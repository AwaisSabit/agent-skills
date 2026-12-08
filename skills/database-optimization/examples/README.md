# Database Optimization — Examples

Two worked examples, both runnable with the standard library only
(`sqlite3`). No new dependencies.

## `orders_index_demo.py` — one index turns a scan into a search

Seeds 20,000 orders in memory, times one query 100 times, adds one
index on `(customer_id, status)`, and times it again.

Run it:

```text
$ python3 orders_index_demo.py
```

Expected output (timings vary a little from run to run; the plan
change and the row count do not):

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

What it shows: the plan changes from `SCAN orders` (read all 20,000
rows) to `SEARCH orders USING INDEX` (read only the matching rows),
and 100 runs fall from about 0.08 seconds to 0.002 seconds. The
result is identical in both cases: 26 rows.

## `library.py` + `measure.py` — fixing an N+1 query and a missing index

A small library database: 50 authors, 20 books each, 1,000 books.
`measure.py` counts the queries `get_books_with_authors` runs and
shows the plan for `books_by_author`.

- `library_before.py` is the starting version, with both problems:
  `get_books_with_authors` runs one query per book, and there is no
  index on `books.author_id`.
- `library.py` is the fixed version: one join fetches books with
  their authors (with `ORDER BY books.id` so the row order stays
  exactly as before), and `connect()` creates
  `idx_books_author_id` with `CREATE INDEX IF NOT EXISTS`, so
  creating it twice is safe.

Run the before measurement in a scratch copy:

```text
$ mkdir /tmp/db-before && cp measure.py library_before.py /tmp/db-before/
$ cd /tmp/db-before && cp library_before.py library.py && python3 measure.py
```

Expected output:

```text
get_books_with_authors: 1000 books, 1001 queries
books_by_author plan:
  SCAN books
```

Run the after measurement with the fixed file — copy `library.py`
from this `examples/` folder into the scratch copy, replacing the
before version, then run again on a fresh database:

```text
$ cp library.py /tmp/db-before/library.py
$ cd /tmp/db-before && rm -f library.db && python3 measure.py
```

Expected output:

```text
get_books_with_authors: 1000 books, 1 queries
books_by_author plan:
  SEARCH books USING INDEX idx_books_author_id (author_id=?)
```

What it shows: the list goes from 1,001 queries to 1, and the
author lookup goes from a full table scan to an index search. The
return shape is unchanged: 1,000 rows of
`{"id", "title", "author"}`, ids 1–1000 in order, and
`books_by_author(1)` returns 20 rows. Running `connect()` a second
time works, and the plan still uses the index.
