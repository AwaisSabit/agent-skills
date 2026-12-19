# Performance Habits

Everyday Python performance is mostly data-structure choice and not
doing work twice. Measure before optimizing: `timeit` for a small
piece, a profiler (`cProfile`) for a program. A change made without
a measurement is a guess, and the guess is often wrong about where
the time goes.

## Choose the structure that matches the access

- Membership tests in a loop: a `set`, not a `list`. Checking
  `x in some_list` inside a loop over another list is quadratic and
  is the single most common accidental slowdown.
- Lookup by key: a `dict`. Build the index once, then look up in
  constant time instead of scanning.
- Counting and grouping: `collections.Counter` and
  `collections.defaultdict` say the intent and avoid hand-rolled
  bookkeeping.
- A queue: `collections.deque`; popping from the front of a list
  shifts every element.

## Do work once

- Hoist loop-invariant work out of the loop: attribute lookups,
  function calls with the same arguments, parsing the same value.
- Build strings with `"".join(parts)`, not repeated `+=` in a loop.
- Read a file once and process the content; do not reopen it per
  record.
- Cache a pure function's results with `functools.lru_cache` when
  the same inputs repeat and the function is actually expensive —
  and say so in a comment, because caching changes memory use and
  can hide stale-data bugs when inputs are mutable.

## Comprehensions and generators

- A comprehension is for building a collection; a `for` loop is for
  side effects. A comprehension used only for its side effects is
  harder to read and builds a list nobody wants.
- A generator expression streams large data without holding it all
  in memory: `sum(line.total for line in lines)`. Reach for it when
  the input is big or unbounded.
- Deeply nested comprehensions stop being readable. When a reader
  has to simulate the code to follow it, write the loop.

## What not to do

- Do not rewrite clear code into dense code for speed you have not
  measured. Clarity is the default; speed is bought where the
  profiler points.
- Do not add threads to speed up CPU-bound Python and expect cores
  to multiply; the global interpreter lock limits that. Threads
  help when the work waits on I/O. CPU-bound parallelism is
  processes or a different design, and it needs its own measurement.
- Do not cache to hide an algorithmic problem. A quadratic loop with
  a cache is still quadratic on a cold cache.
