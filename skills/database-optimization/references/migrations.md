# Safe Migrations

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
  schema. See [the test-writing skill](../../test-writing/SKILL.md) for
  how to test a migration.
