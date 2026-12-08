# Performance Optimization — Worked Example

## Files

- `benchmark.py` — measures the slow and fast duplicate counters on
  the same data: 30,000 numbers, 10,000 of them repeats. The slow
  version keeps the numbers seen so far in a list and checks
  membership with `in` — a scan of the whole list for every value.
  The fast version keeps them in a set, where membership is a hash
  lookup. The code, the data, and the answer are the same in both
  cases; only the container changes. An `assert` checks both
  versions return 10,000 duplicates on every run.

## Expected output

```text
$ python3 benchmark.py
slow: 10000 duplicates in 2.288s
fast: 10000 duplicates in 0.003s
speedup: 694.1x
```

That is the run quoted in SKILL.md (Python 3.12.3). Timings vary
between runs, machines, and system load, so the exact numbers move:
three verification runs on this machine gave slow 2.887s / 2.527s /
2.347s, fast 0.003s / 0.003s / 0.005s, speedup 919.9x / 800.1x /
438.7x. What does not vary is the reason: the list version scans up
to 20,000 entries for each of 30,000 values, while the set version
does one hash lookup per value. The target — under 0.1 seconds —
was met on every run.

Run `bash ../validate.sh` from this skill's folder to check this at
once. It requires the slow run to take over a second, the fast run
to take under 0.1 seconds, and the speedup to be over 100x.
