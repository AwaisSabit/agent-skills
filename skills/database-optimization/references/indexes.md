# Indexes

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
