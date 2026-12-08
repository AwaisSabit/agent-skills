---
name: performance-optimization
description: Use when something is too slow, uses too much memory, or needs to scale — measure first, find the real bottleneck, optimise it, and prove the gain with real before-and-after numbers.
---

# Performance Optimization

Never optimise on a guess. Measure first, find the one place that
actually costs the time or the memory, change that, and prove the
gain with numbers from a real run. An optimisation without a
before-and-after measurement is a story, not a result.

## When to use

Use this skill when:

- A page, endpoint, job, or script is too slow for its users.
- Memory use grows without bound, or the process runs out of
  memory.
- A system needs to handle more load, more data, or more users
  than it does today.
- A profile, a slow-query log, or a metric points at a specific
  bottleneck.
- A change is proposed "for performance" and needs to be proven
  before it is kept.

## When not to use

Do not use this skill when:

- Nothing is slow. Optimising code that already meets its target
  adds complexity for no benefit.
- The cause of the slowness is unknown and nothing has been
  measured. Measure first; this skill starts with measurement, and
  a guess is not a measurement.
- The problem is a bug — wrong results, crashes, or failures. Find
  the cause first with [the debugging skill](../debugging/SKILL.md).
- The problem is that the code is hard to read or change. That is
  refactoring — see
  [the refactoring skill](../refactoring/SKILL.md) — not
  performance work.
- The fix is a bigger machine. Buying capacity is sometimes the
  right answer, but it is a purchasing decision, not an
  optimisation, and it should be named as one.

## Workflow

### Step 0 — Inspect the project before measuring anything

Depth adapts to complexity and risk: a slow helper function needs
only the steps that apply to it, while a slow system under load
gets the full workflow below. Say which depth you chose and why,
in one sentence, at the top of the report.

Before profiling anything, inspect what is already there:

- Existing project conventions: how the code is organised, and how
  similar code elsewhere in the repo handles speed and memory.
- Framework and dependency versions in use, and what they already
  provide — caching, connection pooling, query tools. Never assume
  a framework, library, or tool; read the project files and see
  what is actually there.
- Architecture: where the slow work sits, what it depends on, and
  which parts are shared with other callers.
- Testing infrastructure: the test runner, and which tests cover
  the area, so the optimisation can be checked for regressions.
- CI/CD configuration and relevant docs, including any existing
  performance targets, budgets, or service-level objectives.
- The current numbers, if any exist: dashboards, logs, or past
  measurements. A target without a current number is not a target.

If an essential requirement is ambiguous — how fast is fast enough,
which load matters, what "done" means — ask instead of guessing.

### Step 1 — Define the target, then measure the baseline

- State the target in numbers before changing anything: "this
  endpoint answers in under 200 milliseconds for 95 out of 100
  requests", or "this job finishes 10,000 records in under 30
  seconds". A target of "faster" cannot be tested.
- Measure the baseline with the same input, the same data size,
  and the same machine that the after-measurement will use. A
  baseline measured on one machine and an after-measurement on
  another proves nothing.
- Use realistic data: production-like sizes, not a list of three
  items. A function that is fast on ten rows and slow on ten
  thousand rows has a scaling problem, and only realistic data
  shows it.
- Measure more than once and report the spread. One run is noise;
  timings vary between runs, machines, and system load. The worked
  example below was run several times and the numbers moved
  between runs — that is normal, and it is why the report gives
  the run it quotes and says timings vary.
- Record the baseline exactly: what was run, on what data, and
  what it showed. It is the "before" half of the proof.

### Step 2 — Profile before optimising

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

### Step 3 — Optimise the bottleneck, one change at a time

Change one thing, measure, and keep it only if the numbers improve.
If the numbers do not improve, undo the change — it added
complexity for nothing.

Common fixes, matched to the bottleneck they fix:

- **Algorithmic:** replace a linear search in a list with a set or
  a dict lookup; replace a nested loop with a single pass or a
  hash join. This is usually the largest win available, and the
  worked example below is one.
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

Rules for every change:

- Keep the change minimal: change only what the bottleneck
  requires. Do not add unneeded dependencies, do not rewrite
  unrelated code, and preserve the project's existing conventions.
- Do not trade correctness for speed. An optimisation that changes
  the result is a bug, not a win. Run the tests after every change.
- Do not optimise for a load the system will never see. A fix for
  ten million rows on a table that will never hold ten thousand is
  wasted work.

### Step 4 — Measure the after, on the same terms

- Run the same measurement, on the same input, the same data size,
  and the same machine as the baseline.
- Run it more than once. If the after-numbers vary, report the
  range, not only the best run. Reporting only the fastest run is
  presenting a best case as a typical case.
- Compare like with like: same input, same data, same conditions.
  A faster number on smaller data is not an improvement.
- State the gain plainly: before, after, and the factor or the
  percentage. Say whether the target from Step 1 was met.

### Step 5 — Check for regressions, then keep or revert

- Run the tests for the area, then the broader suite. An
  optimisation that breaks a test is not kept, however fast it is.
- Check the behaviour is unchanged: the same inputs give the same
  outputs. Where the optimisation changes a result — for example
  a cache serving a slightly older value — say so plainly and get
  agreement that the change is acceptable.
- Check the cost of the optimisation itself: memory used, code
  complexity added, and a new dependency or cache to maintain. A
  10 percent speedup that doubles the memory use or adds a service
  to operate is a trade-off, and the report says so.
- If the target was not met, say so, and say what the next
  bottleneck is. Do not keep optimising past the point where the
  gain is smaller than the cost of the change.

## Evidence rules

Label everything recorded during performance work as one of these,
and keep the labels separate:

- **Verified fact:** something observed directly by running a
  measurement, a profile, or a test.
- **Observation:** something seen in a log, a dashboard, or the
  code but not confirmed as the cause, for example a slow query
  in a log.
- **Hypothesis:** a suspected bottleneck that still needs a check.
- **Recommendation:** an action suggested, based on the evidence
  above.
- **Unverified assumption:** something taken for granted without
  proof, for example that the test data matches production data.
  Say so plainly. Never present an assumption as a fact, and never
  fabricate test results, execution evidence, timings, or
  repository findings. Never quote a timing that was not measured.

## Output format

Report performance work in this format, every time:

```text
Target
- <the target in numbers, stated before any change>

Baseline (measured)
- <what was run, on what data, on which machine> — <result>

Bottleneck
- <where the time or memory goes, and how that was found>

Change
- <what changed, and why this fix matches this bottleneck>

After (measured)
- <same measurement, same data, same machine> — <result>

Gain
- Before: <number> — After: <number> — <factor or percentage>
- Target met: <yes or no>

Evidence
- Verified fact: <something run and seen>
- Observation: <something seen without a further check>
- Hypothesis: <a suspected cause or explanation not yet verified>
- Recommendation: <what should be done, and why>
- Unverified assumption: <something taken as given without checking>

Tests
- <file>: <number> tests — <real result>

Not covered
- <what was not measured, not tested, or not optimised, and why>
```

Rules for the report:

- Distinguish verified facts, observations, hypotheses,
  recommendations, and unverified assumptions.
- Report only numbers actually measured from a real run, and say
  which run they came from.
- Name what was not measured. Silence about an unmeasured area is
  not the same as a fast area.

## Worked example

Counting duplicates in a list of 30,000 numbers, where 10,000 of
them are repeats. The slow version keeps the numbers seen so far
in a list and checks membership with `in` — a scan of the whole
list for every value. The fast version keeps them in a set, where
membership is a hash lookup. The code, the data, and the answer are
the same in both cases; only the container changes.

```python
"""Measure the slow and fast duplicate counters on the same data."""

import time

DATA = list(range(20000)) + list(range(10000))


def count_duplicates_slow(values):
    seen = []
    duplicates = 0
    for value in values:
        if value in seen:
            duplicates += 1
        else:
            seen.append(value)
    return duplicates


def count_duplicates_fast(values):
    seen = set()
    duplicates = 0
    for value in values:
        if value in seen:
            duplicates += 1
        else:
            seen.add(value)
    return duplicates


def timed(func, values):
    start = time.perf_counter()
    result = func(values)
    return result, time.perf_counter() - start


slow_result, slow_seconds = timed(count_duplicates_slow, DATA)
fast_result, fast_seconds = timed(count_duplicates_fast, DATA)
assert slow_result == fast_result == 10000
print(f"slow: {slow_result} duplicates in {slow_seconds:.3f}s")
print(f"fast: {fast_result} duplicates in {fast_seconds:.3f}s")
print(f"speedup: {slow_seconds / fast_seconds:.1f}x")
```

The target, stated before measuring: count the duplicates in under
0.1 seconds. The baseline run, on this machine, Python 3.12.3:

```text
$ python3 bench.py
slow: 10000 duplicates in 2.288s
fast: 10000 duplicates in 0.003s
speedup: 694.1x
```

The same script was run four times in total, and the numbers moved
between runs: the slow version took 2.376s, 2.279s, 2.334s, and
2.288s across runs, and the fast version took 0.003s or 0.004s.
The run quoted above is the last run, and the speedup across runs
was between roughly 520x and 740x. Timings vary between runs,
machines, and system load, so the exact numbers here are evidence
from this machine on this run — not a promise about any other
machine. What does not vary is the reason: the list version scans
up to 20,000 entries for each of 30,000 values, while the set
version does one hash lookup per value.

The report for this example: target — under 0.1 seconds; baseline —
2.288s; bottleneck — membership testing against a growing list,
found by reading the code and confirmed by the timing; change —
list replaced with a set; after — 0.003s; gain — about 694x faster;
target met — yes. The two versions return the same answer, 10,000
duplicates, which the `assert` in the script checks on every run.
No test suite existed for this scratch script, and no production
load was measured — both are listed under "Not covered".

## Checklist

Complete every item before reporting done.

- [ ] The project was inspected first: conventions, framework and
  dependency versions, architecture, testing infrastructure, CI/CD
  configuration, and any existing performance targets.
- [ ] The depth was set to the complexity and the risk, and stated
  in one sentence.
- [ ] The target was stated in numbers before any change was made.
- [ ] The baseline was measured on realistic data, more than once,
  and recorded exactly.
- [ ] The bottleneck was found by profiling or by a timing
  breakdown, not by guessing.
- [ ] One change was made at a time, and the numbers were measured
  after each change.
- [ ] The after-measurement used the same input, data size, and
  machine as the baseline.
- [ ] The gain is stated as before, after, and a factor or a
  percentage, and whether the target was met.
- [ ] The tests were run after the change, and the behaviour is
  unchanged — the same inputs give the same outputs.
- [ ] The cost of the optimisation was checked: memory, complexity,
  and any new dependency or cache to maintain.
- [ ] Evidence is labelled: verified facts, observations,
  hypotheses, recommendations, and unverified assumptions are kept
  separate.
- [ ] No timing is quoted that was not measured, and the run it
  came from is named.
- [ ] The change is minimal: no unneeded dependencies, no rewritten
  unrelated code, project conventions preserved.

## Anti-patterns

- **Optimising before measuring.** A change made on a guess usually
  optimises a part that was never the bottleneck, and adds
  complexity for no gain.
- **Quoting a timing that was not measured.** An estimated speedup
  is not a result. Run it, then report it.
- **Reporting only the fastest run.** The best run is not the
  typical run. Report the run quoted and the spread across runs.
- **Measuring on toy data.** A function that is fast on ten rows
  and slow on ten thousand rows has a scaling problem that toy
  data hides.
- **Comparing a baseline and an after on different data.** A faster
  number on smaller data is not an improvement.
- **Caching without invalidation.** A cache that never clears
  serves stale data, and a cache key that collides serves the
  wrong data.
- **Trading correctness for speed.** An optimisation that changes
  the result is a bug, not a win.
- **Optimising past the target.** Once the target is met, further
  optimisation costs complexity for a gain nobody asked for.
- **Adding parallelism to fix a slow step.** Parallelism runs
  several slow steps at once; it does not make any one step fast,
  and it adds races if the steps share state.
- **A cache that never hits.** An unmeasured cache is overhead
  dressed as an optimisation. Measure the hit rate.
- **Micro-optimising while the N+1 query runs.** A faster loop
  around a query per row is still a query per row.

## How to verify before reporting

- Re-run the measurement yourself, on the same input and the same
  machine, and confirm the before and after numbers are the ones
  in the report.
- Confirm the two versions return the same results on the same
  inputs. Where the optimisation changes a result, say so plainly
  and get agreement that the change is acceptable.
- Run the tests for the area and report the real count. If the
  suite could not be run, say so instead of reporting a result.
- Re-read the report against the evidence rules: every timing comes
  from a run actually done, the run is named, hypotheses are
  labelled as hypotheses, and what was not measured is named.
- Confirm the target was stated before the change, not chosen
  after the numbers came in to fit them.
- Confirm the depth chosen fits the work: a slow system under load
  with only a single timing is not a finished investigation.
- If the optimisation changed code other work depends on, ask for
  a review with [the code-review skill](../code-review/SKILL.md).
  If the slowness turned out to be a bug, follow
  [the debugging skill](../debugging/SKILL.md).

## Scope and limitations

This skill covers making software faster and leaner: measuring a
baseline, profiling to find the bottleneck, common fixes for
algorithmic, database, caching, frontend, memory, and concurrency
costs, and proving the gain with real before-and-after numbers.

It does not cover:

- Fixing bugs. An optimisation proves the same behaviour runs
  faster; it does not correct behaviour that was wrong.
- Load testing or capacity planning. The measurements here are
  before-and-after comparisons on defined inputs; they are not a
  prediction of how the system behaves under production load.
- Hardware, network, or infrastructure sizing. A bigger machine or
  a faster network is a purchasing or operations decision, not an
  optimisation in this skill.
- Frontend rendering measurement in a real browser. The frontend
  guidance here is about what to send and when to do work; it does
  not measure paint times or interaction delays.
- Database administration, such as server tuning, replication, or
  backup design. The database guidance here is about queries,
  indexes, and what the application fetches.
- Any claim that a measured gain holds on another machine, under
  other data, or under other load. The numbers in the worked
  example are from one machine on the runs quoted; timings vary
  between runs, machines, and system load.

Back to the [skills list](../../README.md).
