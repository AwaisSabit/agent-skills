# Database and migration review

The full Pass 6 checks from the code-review skill. Run this pass when the change adds or edits a migration, a schema, or a query that touches stored data.

#### Pass 6 — Database and migration review

Run this pass when the change adds or edits a migration, a schema, or
a query that touches stored data.

- Migration reversibility: can the migration be rolled back, and does
  the rollback restore the previous state? A migration with no
  reverse step is a finding.
- Destructive schema changes: dropping a column or table, changing a
  column type, or tightening a constraint that existing rows violate.
  Any of these can destroy data or fail partway through.
- Data loss: a change that deletes, truncates, or rewrites rows, or a
  default value that silently replaces real data.
- Missing indexes: a new query that filters, joins, or sorts on a
  column with no index, on a table that grows.
- Foreign-key constraints: a new relationship without a constraint,
  or a delete that leaves orphaned rows.
- Backward compatibility: does the old version of the code still work
  against the new schema, and does the new code work against the old
  schema, for as long as both may be deployed? A renamed column that
  the old code still reads is a breaking change.
- Locking and downtime: a migration that locks a large table while it
  rewrites it, or a change that needs the application stopped to apply
  safely. Say how long the lock could last and what it blocks.

Back to [the code-review skill](../SKILL.md).
