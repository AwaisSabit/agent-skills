# Database safety

The full database safety rules behind Step 6 of the backend-development skill.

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
