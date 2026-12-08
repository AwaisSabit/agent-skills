# Profiling

Find where the time or the memory actually goes. Do not guess.

- Profile the real workload, not a guess at it. A profiler, a
  slow-query log, or a timing breakdown of the request path tells
  you which part costs the most.
- Rank the costs. Optimise the biggest cost first; a 5 percent
  saving on the biggest cost beats a 50 percent saving on a part
  that costs 1 percent of the total.
- Distinguish the kinds of cost: CPU time, waiting on the network
  or the database, memory allocation, and disk reads are different
  problems with different fixes. A fix for one does nothing for
  the others.
- Check the common bottlenecks in order: a loop inside a loop over
  the same collection, a database query inside a loop (the N+1
  problem), the same expensive call repeated, a missing index, a
  full-table scan, fetching whole rows when one column is needed,
  and work repeated for every request that could be done once.
