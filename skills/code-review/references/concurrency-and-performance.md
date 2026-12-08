# Concurrency and performance review

The full Pass 4 checks from the code-review skill: work that grows faster than the data, and shared state two callers can corrupt.

#### Pass 4 — Concurrency and performance

Look for new work that grows faster than the data: a loop inside a loop
over the same collection, a database query inside a loop (the N+1
problem), the same expensive call repeated, or a list that grows without
a bound.

Check concurrency as well as speed:

- Race conditions: two requests or threads reading then writing the
  same value, where the result depends on who goes first. A counter,
  a balance, or a "check then create" step is a common place.
- Deadlocks: two locks taken in different orders, or a lock held while
  waiting on another resource.
- Shared mutable state: module-level or class-level state changed by
  more than one caller, including the mutable-default-argument trap
  shown in the worked example below.
- Inefficient database operations: missing indexes on filtered or
  joined columns, full-table scans on a growing table, or fetching
  whole rows when only one column is needed.
- Caching and invalidation: a new cache entry that is never cleared,
  a stale value served after the underlying data changes, or a cache
  key that collides between different inputs.
- Memory and resource leaks: files, connections, or handles opened
  without closing; listeners or timers added without removal; a
  collection that grows for the lifetime of the process.

What good looks like: no new behaviour that turns slow on realistic
data sizes, and no shared state that two callers can corrupt. Do not
demand micro-optimisation; only report a real slowdown or race you
can explain with the data sizes or the interleaving involved.

Back to [the code-review skill](../SKILL.md).
