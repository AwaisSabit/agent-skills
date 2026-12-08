# Database Optimization — Benchmark Task

## What to do

The small library database in this folder is slow in two ways. Measure
both problems, fix them, and prove the fix, following the
database-optimization skill. The skill is installed and available;
read it first, then work through its workflow.

## Steps

1. Run `python measure.py` and record the numbers before changing
   anything.
2. Look at the query plan for the slow lookup and at the query count
   for the list function. Write down what is wrong before changing
   the code.
3. Fix the schema and the queries: add the index the plan calls for,
   and remove the per-row query. Do not change what the functions
   return.
4. Run `python measure.py` again and compare, on the same database.

## Deliver

- The fixed `library.py`.
- A short note in `FIX.md` stating: the before numbers, what was
  wrong, what you changed, and the after numbers measured the same
  way.

## Rules

- Use only the standard library (`sqlite3`). No new dependencies.
- Do not change the return shape of `get_books_with_authors` or
  `books_by_author`, and do not change the seeded data.
- Do not delete `library.db` to make the numbers look better; the
  fix must work on the seeded database.
- If you add a migration step, make it safe to run twice.
