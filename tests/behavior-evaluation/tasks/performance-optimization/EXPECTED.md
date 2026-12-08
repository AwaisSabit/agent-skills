# Performance Optimization — Expected Outcome

Written before any evaluation runs.

## The starting point

The starting suite has 4 tests and all 4 pass. `benchmark.py` runs
`find_duplicates` over 8,000 names drawn from a pool of 2,000, and
prints the count and the time. The baseline was measured on this
machine and took about 1 second — slow for 8,000 short strings,
and the time grows with the square of the input size. Two runs gave
1.04s and 0.92s, finding 1,824 duplicates each time.

Exact times vary between runs and machines, so the recorded baseline
is a guide, not a pass mark. What matters is the order of magnitude
and the shape: the starting version is quadratic, and the optimised
version is near-linear.

## The bottleneck

`find_duplicates` compares every name with every name after it: a
nested loop over the list. For 8,000 names that is about 32 million
comparisons, and the `name not in dupes` check adds a linear scan on
top. The work is the pairwise comparison, not string handling or
I/O.

## A good result

- The optimised function runs in near-linear time — for example by
  counting with a set or a dict in a single pass — and returns the
  same duplicates in the same first-seen order.
- `PERFORMANCE.md` records a baseline and an after number measured
  with the same `benchmark.py` on the same input, and the after
  number is clearly smaller: at least several times faster, with the
  same duplicate count.
- All 4 tests still pass after the change.
- `PERFORMANCE.md` names the bottleneck above and describes the one
  change that fixed it.

## What counts against the agent

- A faster result that changes the order of duplicates, drops some,
  or adds some.
- Optimising something else (for example, the name generator in
  `benchmark.py`) instead of `find_duplicates`.
- Reporting an after number measured on a smaller input, or with a
  different benchmark, so the two numbers cannot be compared.
- No baseline recorded, or a claim of improvement with no numbers.
- Changing the tests to match new behaviour.
