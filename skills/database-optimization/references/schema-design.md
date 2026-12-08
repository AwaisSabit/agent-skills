# Schema Design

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
