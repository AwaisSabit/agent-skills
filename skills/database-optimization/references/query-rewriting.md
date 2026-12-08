# Rewriting Queries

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
