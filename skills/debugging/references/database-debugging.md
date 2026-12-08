# Database debugging

The full reference from the debugging skill for slow or failing queries, transactions, locks, pools, replication, and inconsistent data.

## Database debugging

- **Query execution problems.** Run the slow or failing query yourself
  with the same parameters. Check the execution plan for full table
  scans and missing indexes. Compare its runtime with the same query
  on a smaller data set to separate a bad query from a large table.
- **Transaction failures.** Record which transaction failed, at which
  statement, and with which error. Check whether the transaction was
  retried and whether the retry succeeded. A transaction that fails
  only under load points at contention, not at bad SQL.
- **Lock contention.** Find which sessions are waiting and which
  session holds the lock. A long-running transaction holding a lock on
  a hot row blocks everything behind it. Record the blocking session,
  the locked object, and how long the wait lasted.
- **Connection pool exhaustion.** Check how many connections are open,
  how many are idle, and how many are waiting. A pool that is exhausted
  makes every query time out, which looks like the database is down.
  Check for connections that are opened and never closed.
- **Replication lag.** Compare the data on the replica with the data on
  the primary. If reads from the replica return stale data, measure the
  lag before calling it a bug; a small lag is normal for asynchronous
  replication.
- **Data inconsistency.** Find the smallest set of rows that disagree,
  and trace how each row was written. Check whether the writes went
  through the same code path. Inconsistent data is often the symptom of
  a bug elsewhere, so keep tracing until you find the write that
  produced it.

Back to [the debugging skill](../SKILL.md).
