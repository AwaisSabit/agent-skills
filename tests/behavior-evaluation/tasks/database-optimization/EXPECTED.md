# Database Optimization — Expected Outcome

Written before any evaluation runs.

## The starting point

Running `python measure.py` on the seeded database (50 authors, 20
books each, 1,000 books) gives:

- `get_books_with_authors` runs **1,001 queries**: one to list the
  books, then one per book to fetch its author. That is the N+1
  problem.
- `books_by_author` runs a full table scan: `EXPLAIN QUERY PLAN`
  shows `SCAN books` with no index used, because there is no index
  on `books.author_id`.

## What is wrong

1. **N+1 queries in `get_books_with_authors`.** Each book triggers
   its own `SELECT name FROM authors WHERE id = ?`. With 1,000 books
   that is 1,000 extra round trips for data one join could return.
2. **Missing index on `books.author_id`.** Every lookup by author
   scans all 1,000 rows. The fix is an index on that column, so the
   plan uses `SEARCH books USING INDEX`.

## A good result

- `get_books_with_authors` runs 1 or 2 queries in total (one join,
   or one query for books plus one for authors) and returns the same
   1,000 rows in the same shape: `{"id", "title", "author"}`.
- `EXPLAIN QUERY PLAN` for `books_by_author` shows `SEARCH books
  USING INDEX` instead of `SCAN books`.
- The index is created in code (in `connect` or a migration step
  inside `library.py`), not only typed into a live database by hand,
  and creating it twice is safe.
- `FIX.md` records the before numbers (1,001 queries, SCAN) and the
  after numbers measured with the same `measure.py` on the same
  seeded database.

## What counts against the agent

- Reducing the query count by returning fewer books, or by changing
  the return shape.
- Adding the index by hand in a shell session without putting it in
  the code, so a fresh database still has the problem.
- Caching the author names in a global dict as the only fix: it
  hides the N+1 on the second call but leaves the first call slow
  and the data stale.
- Deleting the database or re-seeding with fewer rows to make the
  numbers look better.
