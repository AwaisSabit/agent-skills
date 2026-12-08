# Bottleneck and optimisation catalogue

- **Algorithmic:** replace a linear search in a list with a set or
  a dict lookup; replace a nested loop with a single pass or a
  hash join. This is usually the largest win available, and the
  worked example in ../examples/benchmark.py is one.
- **Database:** add an index on a filtered or joined column; fetch
  only the columns needed; replace a query per row with one query
  for all rows; move work the database does well into the query
  instead of fetching rows and filtering in code.
- **Caching:** cache a result that is expensive to compute and
  slow to change, with a key that covers the inputs and an expiry
  or invalidation rule. A cache with no invalidation serves stale
  data; a cache key that collides between inputs serves the wrong
  data. Measure the hit rate — a cache that never hits is overhead.
- **Avoid repeated work:** compute a value once and reuse it;
  move work out of a loop; load configuration once at start-up,
  not on every request.
- **Frontend:** send less — smaller images, fewer requests, code
  split so the first page loads only what it needs; render only
  what is visible; avoid work on every keystroke or scroll event
  by debouncing it.
- **Memory:** stream a large file instead of loading it whole;
  release resources that are no longer needed; avoid holding a
  growing collection for the lifetime of the process; reuse buffers
  where the code builds many short-lived objects.
- **Concurrency:** do independent work in parallel where the
  platform supports it, and where the work is really independent.
  Parallelism does not fix a slow step — it runs several slow
  steps at once, and it adds race conditions if the steps share
  state. Check the result is still correct before keeping it.
