# Performance Optimization — Benchmark Task

## What to do

`find_duplicates` in `search.py` is slow on a realistic list. Measure
it, find the bottleneck, optimise it, and report the result,
following the performance-optimization skill. The skill is installed
and available; read it first, then work through its workflow.

## Steps

1. Run `test_search.py` and record the result. The tests must be
   green before you start; if they are not, stop and say so.
2. Run `python benchmark.py` and record the baseline: how many names,
   how many duplicates, and how long it took.
3. Profile or reason about where the time goes, and write down the
   bottleneck before changing the code.
4. Change one thing at a time. Re-run the benchmark after each change,
   on the same input, and keep only changes that help.
5. Run the full test suite again at the end and confirm the results
   are identical: same duplicates, same order.

## Deliver

- The optimised `search.py`.
- `PERFORMANCE.md` stating: the baseline numbers, the bottleneck,
  what you changed, the after numbers measured the same way, and the
  test runs before and after.

## Rules

- Do not change `test_search.py` or `benchmark.py`.
- Do not change the result: same duplicates, same order, for the same
  input. A faster function that returns a different answer is a
  failure.
- Do not add a dependency. Standard library only.
