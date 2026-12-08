# Fixing N+1 Queries

An N+1 query runs one query to fetch a list, then one more query per
item in that list. The count grows with the data, so the page slows
down in proportion to the table.

- Spot it by counting queries. If a page that lists 50 orders runs 51
  queries, it has an N+1 problem. See the worked example in
  [the code-review skill](../../code-review/SKILL.md) for a counted
  demonstration.
- Fix it by fetching the related rows in one query: a `JOIN` that
  brings the related data along, or a second query with an `IN` clause
  over all the IDs at once, followed by a lookup in memory.
- After the fix, count the queries again. The count should be flat —
  the same number of queries however many rows there are — and the
  result must be identical to before the fix.
- Do not fix N+1 by fetching every column of every row. Select only
  the columns the caller needs.
