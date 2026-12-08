---
name: debugging
description: Use when code fails, crashes, or behaves wrongly and the cause is unknown — follow this to reproduce, isolate, fix the root cause, and prove the fix with a regression test. Also use for production, database, distributed-system, and intermittent failures.
---

# Debugging

Fix bugs by evidence, not by guessing. The method below works for a
crashing script, a failing test, or a page that returns the wrong
result. It also covers harder cases: production failures, database
problems, distributed systems, and bugs that only happen sometimes.

Depth adapts to complexity and risk. A small bug in one function needs
only the core steps: reproduce, isolate, one hypothesis, fix, regression
test, suite. A production outage or a failure across several services
gets deeper verification: wider log and trace analysis, deployment
correlation, and the staged verification in Step 6. Do not run a full
architecture investigation for a one-line bug, and do not skip the
deeper checks when users or revenue are affected.

## Before you start — look at the project first

Before touching any code, inspect what is already there:

- Existing project conventions: how the code is organised, naming, and
  error-handling style. Follow them; do not introduce a new style to
  fix one bug.
- Framework and dependency versions actually in use. Read the lock
  file or the dependency list. Never assume a framework or a tool; check
  what the project really uses.
- Architecture: which services, databases, queues, and external systems
  are involved, and how they connect.
- Testing infrastructure: the test runner, how to run one test, and
  how long the suite takes.
- CI/CD configuration and relevant docs: deployment steps, environment
  differences, and any runbook for the failing area.

## Evidence rules

Label everything you record as one of these, and keep the labels
separate:

- **Verified fact:** something you observed directly by running code,
  reading a log line, or executing a test.
- **Observation:** something you saw but have not confirmed as the
  cause, for example a slow query in a log.
- **Hypothesis:** a suspected cause that still needs a check.
- **Recommendation:** an action you suggest, based on the evidence
  above.
- **Unverified assumption:** something you are taking for granted
  without proof. Say so plainly. Never present an assumption as a fact,
  and never fabricate test results or findings. If a test was not run,
  report it as not run.

## When to use

Use this skill when:

- Code crashes, raises an error, or returns the wrong result, and the
  cause is not obvious.
- A test fails and you do not know why.
- A bug was reported with steps to reproduce it.
- Errors rise in production, a service degrades, or a deployment
  correlates with new failures.
- A database query is slow or fails, a transaction rolls back, or data
  looks inconsistent.
- A failure crosses service boundaries, involves a queue, a timeout,
  or a retry.
- A bug happens only sometimes: a flaky test, a timing failure, or a
  race condition.

## When not to use

Do not use this skill when:

- The cause is already known. Fix it, add the regression test, and
  move on; you do not need the full method for a fix you can already
  explain.
- Nothing is broken and you are adding a feature. That is building, not
  debugging.
- The error message already names the exact line and the exact fix, for
  example a missing import. Fix it directly.
- The problem is a security incident that needs forensic investigation,
  or a hardware fault. Those need specialists, not this workflow.

## Workflow

### Step 1 — Reproduce first

Before changing anything, make the failure happen on demand. Write
down the exact steps, the exact input, and the exact error message. A
small script that shows the failure is best, because anyone can run it
again later.

What good looks like: a command that anyone can run, which fails the
same way every time. If the failure is intermittent, write down how
often it happens and what varies between runs, and use the workflow in
"Intermittent and nondeterministic bugs" below.

No fix before a repro exists. A fix for a bug you cannot reproduce is
a guess.

### Step 2 — Isolate

Narrow the failure down until you can point at the cause.

- Find the smallest input that still fails. If a list of ten items
  fails, try one item, then an empty list.
- Read the full stack trace, top to bottom. The last line is the error;
  the lines above it show the path the code took to get there.
- Bisect recent changes: if it worked before, the cause is in what
  changed since. Check the most recent change first.
- Add one targeted log or print at a time, at the point you suspect,
  and run the repro again. One check per run, so you know which check
  told you something.

What good looks like: you can name the one line, or the one change,
that breaks. If you still cannot, go back and shrink the input further.

### Step 3 — Form ONE hypothesis and test it

State the cause in one sentence, then predict what you will see if it
is true. Run one check that confirms or rules it out. Do not form three
hypotheses at once and change three things to match them.

What good looks like: "The function divides by the length of the list,
and the list is empty, so it divides by zero." Then a check that shows
the list is empty at that line.

#### Hypothesis tracking

Record EVERY hypothesis in a table like this. One row per hypothesis,
filled in as you go — including the ones that turn out wrong. A ruled-out
hypothesis is useful evidence, not wasted work.

| # | Suspected cause | Supporting evidence | Contradicting evidence | Verification method | Outcome |
| --- | --- | --- | --- | --- | --- |
| 1 | The function divides by the length of the list, and the list is empty | Stack trace points at the division on line 3 | None | Run the repro with an empty list and print `len(numbers)` at that line | Confirmed: `len(numbers)` is 0 |
| 2 | The caller passes the wrong list | None yet | The caller passes a list built from the same data that works elsewhere | Inspect the caller and print the list before the call | Ruled out: the caller passes the right list |

Rules for the table:

- Fill in supporting and contradicting evidence before you test, not
  after. If a column is empty, write "None yet" so it is clear the
  evidence was not gathered.
- Test one hypothesis at a time. When one is ruled out, record the
  outcome and move to the next.
- If two hypotheses both fit the evidence, test the one that is easiest
  to check first.
- Never delete a ruled-out row. The next person debugging the same area
  needs to know what was already tried.

### Step 4 — Fix the root cause, never the symptom

Fix the thing that is actually wrong. Do not hide the error: catching
an exception and returning a quiet default is not a fix, it is a cover.
If the input is invalid, reject it with a clear error. If the logic is
wrong, correct the logic.

Keep the fix minimal: change only what the root cause requires. Do not
add unneeded dependencies, do not rewrite unrelated code, and preserve
the project's existing conventions. If an essential requirement is
ambiguous, ask instead of guessing.

### Step 5 — Add a regression test

Write a test that fails without the fix and passes with it. Prove both
sides: run the test against the broken code and watch it fail, then run
it against the fixed code and watch it pass. See
[the test-writing skill](../test-writing/SKILL.md) for how to write the
test itself.

### Step 6 — Verify the fix safely

Verify in stages, narrow first and wider after. Stop and investigate
if any stage fails; do not move on and hope the next stage passes.

1. **Targeted tests first.** Run the new regression test and the tests
   for the file or module you changed.
2. **Relevant integration tests next.** Run the tests that cover the
   area around the fix: the service, the endpoint, or the database
   interaction it touches.
3. **The broader suite.** Run the whole test suite, not just the new
   test. Confirm nothing else broke. Report the real count: how many
   tests ran, how many passed, how many failed.
4. **Check for regressions.** Compare the suite result with the result
   before your change. Any test that passed before and fails now is a
   regression, even if it looks unrelated.
5. **Verify the original failure is gone.** Run the repro script from
   Step 1 once more and confirm it no longer fails the old way.
6. **Report tests that could not be executed.** If part of the suite
   could not run — a missing service, a skipped integration test, a
   timeout — list exactly which tests and why. A test you did not run
   is not a test that passed.

## Distributed systems debugging

When the failure crosses service boundaries, the bug may live in the
interaction, not in any one service. Work through these in order:

- **Map the call path.** List every service the request touches, in
  order, and what each one returns. Find the first service whose
  response is wrong; the cause is at or before that point.
- **Follow the trace.** Use the distributed trace ID from the request
  (or the request ID in the logs) to follow one request across services.
  Compare the trace of a failing request with a succeeding one.
- **Check timeouts and retries.** A timeout that is shorter than the
  downstream service's normal response time causes failures that look
  like the downstream service is broken. A retry with no backoff, or a
  retry of a non-idempotent operation, can turn one failure into many.
  Record the timeout values and the retry policy of each hop.
- **Check the circuit breaker.** If a circuit breaker is open, calls
  fail fast without reaching the downstream service. That is the
  breaker working as designed; the cause is whatever opened it.
  Record the breaker state and when it opened.
- **Check the queue.** For message queues, check whether messages are
  stuck, being retried, or landing in a dead-letter queue. A consumer
  that crashes on one bad message can block every message behind it.
- **Account for eventual consistency.** In a system where writes
  propagate with a delay, a read straight after a write can return old
  data. That is expected behaviour, not a bug, unless the delay exceeds
  what the system promises. Measure the delay before calling it a bug.
- **Expect partial failure.** One service can be down while the rest
  work. Check each dependency separately instead of assuming the whole
  system is either up or down. Record which dependencies were up and
  which were down at the time of the failure.

Never assume a service is healthy because another service is healthy.
Verify each one.

## Production debugging

Production failures need care: you are investigating a live system, and
an unverified assumption can make the outage worse.

- **Start with error rates, not guesses.** Compare the current error
  rate with the rate before the problem started. Which endpoint, which
  error, and when did it start? A sharp start time points at a cause.
- **Correlate with deployments.** List deployments, config changes,
  and feature-flag changes in the window before the errors started. The
  most recent change is the first suspect, but check the evidence
  before blaming it.
- **Check feature flags.** A flag that was just turned on can change
  behaviour for a subset of users. Check whether the failures match the
  flagged population.
- **Read logs, metrics, and traces together.** Logs tell you what
  happened, metrics tell you how widespread it is, traces tell you
  where in the call path it happened. One source alone misleads.
- **Check environment differences.** Production differs from local
  development: real data volumes, real concurrency, different config,
  different dependency versions. If it only fails in production, the
  difference between the environments is part of the evidence. List the
  differences you checked.
- **Never make unverified assumptions about production.** Do not assume
  the database is up, the config is the same as staging, or the deploy
  finished. Check each one. If you cannot verify something, label it an
  unverified assumption and say so in the report.
- **Prefer read-only investigation.** Do not restart services, change
  config, or run writes against production to "see what happens"
  without approval. A rollback of the most recent deployment is usually
  safer than a live experiment on a broken system.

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

## Intermittent and nondeterministic bugs

A bug that only happens sometimes needs a different workflow from a
bug that always happens. Do not fix it from a single sighting.

### Workflow

1. **Run repeatedly.** Run the failing test or command many times and
   record the pass and fail counts. A failure rate turns a vague "it
   sometimes fails" into evidence. A small repeat script is enough:

```python
import subprocess
import sys

runs = 10
passed = 0
failed = 0
for i in range(1, runs + 1):
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "test_flaky.py"],
        capture_output=True,
        text=True,
    )
    if result.returncode == 0:
        passed += 1
        print(f"run {i}: passed")
    else:
        failed += 1
        print(f"run {i}: FAILED")
print(f"{passed} passed, {failed} failed out of {runs} runs")
```

   The real run of this script against a test that fails when a random
   value falls below 0.3 gave:

```text
run 1: FAILED
run 2: FAILED
run 3: passed
run 4: passed
run 5: passed
run 6: passed
run 7: passed
run 8: passed
run 9: passed
run 10: passed
8 passed, 2 failed out of 10 runs
```

   The test under it was `assert random.random() > 0.3`, which fails
   about 3 times in 10 by design. A real flaky test will not be this
   clean; the point of the loop is the count, not the pattern.

2. **Capture the environment.** For every run, record the operating
   system, dependency versions, environment variables, seed or random
   state, number of parallel workers, and system load. An intermittent
   bug that only appears with four parallel workers is a different bug
   from one that appears with one.
3. **Bisect.** If the failure started recently, bisect the changes
   since it last passed reliably. If the failure depends on order, run
   the tests in different orders, and run the failing test alone: a
   test that passes alone and fails in the suite is usually affected by
   another test.
4. **Use timestamped logs.** Log with timestamps on every line so the
   order of events can be reconstructed after the fact. Configure the
   logger with a timestamp format, for example:

```python
import logging

logging.basicConfig(
    format="%(asctime)s %(levelname)s %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    level=logging.INFO,
)

logging.info("request started id=42")
logging.info("request finished id=42 status=200")
```

   The real run of this snippet printed:

```text
2026-12-08 17:45:18 INFO request started id=42
2026-12-08 17:45:18 INFO request finished id=42 status=200
```

   Timestamps differ on every run; the format is what matters. Compare
   the timestamps across services and threads to find what happened
   first.

### Common causes to check

- **Flaky tests:** shared state between tests, tests that depend on
  run order, tests that depend on the clock or on random data without a
  fixed seed.
- **Timing failures:** a test that assumes a background task finished,
  a sleep that is shorter than the real delay, a timeout set below the
  normal response time.
- **Race conditions:** two threads or processes writing the same data,
  a read that happens before a write finishes, a resource created after
  it is first used. A race that only fails under load is still a race.
- **Environment-specific issues:** a test that passes on one machine
  and fails on another. Compare the environments line by line: versions,
  config, data, and available services.
- **Randomized failures:** unseeded random data, random test order, or
  hash ordering that changes between runs. Fix the seed and see whether
  the failure becomes reproducible.
- **Resource exhaustion:** file handles, memory, disk space, or
  connections that run out only after many runs. Check usage over time,
  not just at the moment of failure.

Do not declare an intermittent bug fixed after one passing run. Run the
repeat loop again after the fix and report the new counts.

## Rules

- Change one thing at a time. If you change two things and the bug goes
  away, you do not know which change fixed it.
- Never guess-and-commit. Every change must follow from evidence.
- If the repro cannot be reproduced, say so and stop, instead of
  inventing a fix. Report what you tried and what you saw.
- Read the error message fully before searching for the cause. The
  message usually names the line and the kind of failure.
- Check the most recent change first. Most new bugs come from the newest
  code.
- Keep the fix minimal. No unneeded dependencies, no rewriting of
  unrelated code, no new conventions.
- Ask when an essential requirement is ambiguous instead of guessing
  what was wanted.
- Never fabricate a test result, a log line, or a finding. If it was
  not run or not seen, say so.

## Output format

Report a bug fix like this:

- **Root cause:** one sentence.
- **Evidence:** the repro, the trace, and the check that confirmed the
  hypothesis. Label each item as a verified fact, an observation, or an
  unverified assumption.
- **Hypotheses tried:** the hypothesis table, including ruled-out rows.
- **Fix:** what changed, in which file.
- **Regression test:** the test, and proof it fails without the fix and
  passes with it.
- **Verification:** targeted tests, integration tests, and the broader
  suite, each with its real result. List any test that could not be
  executed and why.
- **Suite result:** the full suite count after the fix.

For a production, database, distributed-system, or intermittent bug,
add:

- **Scope of impact:** which users, endpoints, or services were
  affected, and for how long.
- **Deployment or change correlation:** the deployments, config changes,
  or flag changes in the window before the failure, and whether any of
  them is confirmed as the cause.
- **Failure rate:** for intermittent bugs, the pass and fail counts
  before and after the fix.

## Worked example

The module under test is a small function that averages a list of
numbers:

```python
def average(numbers):
    """Return the mean of a list of numbers."""
    return sum(numbers) / len(numbers)
```

Step 1, reproduce. A script calls it with an empty list:

```python
from average import average

print(average([]))
```

The real run:

```text
$ python3 repro.py
Traceback (most recent call last):
  File "/tmp/agent-skills-scratch/debugging/repro.py", line 3, in <module>
    print(average([]))
          ^^^^^^^^^^^
  File "/tmp/agent-skills-scratch/debugging/average.py", line 3, in average
    return sum(numbers) / len(numbers)
           ~~~~~~~~~~~~~^~~~~~~~~~~~~~
ZeroDivisionError: division by zero
```

Step 2, isolate. The smallest input that still fails is the empty list
`[]`. The trace points at one line: the division on line 3 of
`average.py`. No recent change is involved; the function never handled
an empty list.

Step 3, hypothesis. Record it in the table:

| # | Suspected cause | Supporting evidence | Contradicting evidence | Verification method | Outcome |
| --- | --- | --- | --- | --- | --- |
| 1 | The function divides by the length of the list, and an empty list has length zero | Stack trace points at the division on line 3 | None | Run the repro with `[]` and print `len(numbers)` at that line | Confirmed: `len(numbers)` is 0 |

The trace already confirms it: `len(numbers)` is 0.

Step 4, fix the root cause. An empty list has no mean, so reject it
with a clear error instead of crashing with a confusing one:

```python
def average(numbers):
    """Return the mean of a list of numbers."""
    if len(numbers) == 0:
        raise ValueError("cannot average an empty list")
    return sum(numbers) / len(numbers)
```

Step 5, regression test. The test asserts the clear error, not the
crash:

```python
import pytest

from average import average


def test_average_of_numbers():
    assert average([2, 4, 6]) == 4


def test_average_of_empty_list_raises_value_error():
    with pytest.raises(ValueError, match="empty"):
        average([])
```

Run against the broken code, the new test fails — it gets a
`ZeroDivisionError` instead of the `ValueError` it expects. The real
run (pytest 9.2.0, Python 3.12.3):

```text
test_average.py::test_average_of_numbers PASSED                          [ 50%]
test_average.py::test_average_of_empty_list_raises_value_error FAILED    [100%]
=========================== short test summary info ===========================
FAILED test_average.py::test_average_of_empty_list_raises_value_error - ZeroD...
========================= 1 failed, 1 passed in 0.03s ==========================
```

Run against the fixed code, both tests pass:

```text
test_average.py::test_average_of_numbers PASSED                          [ 50%]
test_average.py::test_average_of_empty_list_raises_value_error PASSED    [100%]
============================== 2 passed in 0.01s ===============================
```

Step 6, verify the fix safely. The targeted tests are these two, and
both pass. The broader suite is these two tests, and both pass. The
repro script was run once more against the fixed code; instead of the
`ZeroDivisionError` it now raises the intended error:

```text
Traceback (most recent call last):
  File "/tmp/agent-skills-scratch/debugging/repro.py", line 3, in <module>
    print(average([]))
          ^^^^^^^^^^^
  File "/tmp/agent-skills-scratch/debugging/average.py", line 4, in average
    raise ValueError("cannot average an empty list")
ValueError: cannot average an empty list
```

A valid input still works: `average([2, 4, 6])` returns `4.0`. No
tests could not be executed; the suite is these two tests.

The report for this bug:

- **Root cause:** `average` divides by the length of the list without
  checking for an empty list, so an empty list causes a division by
  zero.
- **Evidence:** the repro script fails with `ZeroDivisionError:
  division by zero` on line 3, and the smallest failing input is `[]`.
- **Hypotheses tried:** one hypothesis, confirmed (see the table in
  Step 3).
- **Fix:** `average.py` now raises `ValueError("cannot average an
  empty list")` for an empty list.
- **Regression test:** `test_average_of_empty_list_raises_value_error`
  fails without the fix and passes with it.
- **Verification:** 2 targeted tests pass, and the broader suite is
  these 2 tests, both passing. No tests could not be executed.
- **Suite result:** 2 passed in 0.01s.

## Checklist

Complete every item before reporting done.

- [ ] The bug was reproduced with exact steps, input, and error message.
- [ ] The smallest failing input was found.
- [ ] One hypothesis was stated and tested, not several at once.
- [ ] Every hypothesis was recorded with evidence, verification method,
  and outcome, including ruled-out ones.
- [ ] Only one thing was changed at a time.
- [ ] The fix addresses the root cause, not the symptom.
- [ ] The fix is minimal: no unneeded dependencies, no rewritten
  unrelated code, project conventions preserved.
- [ ] A regression test exists that fails without the fix and passes
  with it — both sides were actually run.
- [ ] Targeted tests, relevant integration tests, and the broader suite
  were run in that order, and the real counts are reported.
- [ ] The original failure was verified gone by running the repro again.
- [ ] Any test that could not be executed is listed, with the reason.
- [ ] For an intermittent bug, the failure rate was measured before and
  after the fix.
- [ ] For a production bug, deployments, config changes, and flag
  changes in the window were checked and reported.
- [ ] Evidence is labelled: verified facts, observations, hypotheses,
  recommendations, and unverified assumptions are kept separate.

## Anti-patterns

- **Fixing the symptom.** Wrapping the crash in a try/except and
  returning 0 hides the bug and gives the caller a wrong answer. Fix
  the cause.
- **Changing several things at once.** If the bug goes away, you do not
  know which change did it, and the next bug will be harder to find.
- **Guessing and committing.** "Maybe it is the database" is not
  evidence. Reproduce it, isolate it, then fix it.
- **Debugging from memory.** Read the error message. The trace names
  the file, the line, and the kind of failure.
- **Adding prints everywhere.** One targeted check at the suspected
  line tells you more than ten prints scattered through the code.
- **Fixing a bug that was never reproduced.** If you cannot make it
  fail, you cannot prove your fix works. Say so and stop.
- **Blaming the newest deploy without evidence.** A deployment near the
  failure is a suspect, not a verdict. Check the logs and the error
  rate first.
- **Assuming production matches local.** If it only fails in
  production, the environment difference is evidence. List what you
  checked.
- **Declaring an intermittent bug fixed after one passing run.** Run
  the repeat loop again and report the new counts.
- **Deleting ruled-out hypotheses.** The next person needs to know what
  was already tried.
- **Reporting a test as passed when it was never run.** List tests that
  could not be executed instead.

## How to verify before reporting

- Run the repro script once more after the fix and confirm it no
  longer fails the old way.
- Run the regression test against the broken code and the fixed code,
  and keep both results. A test you only ran once proves nothing about
  what it catches.
- Run targeted tests, then relevant integration tests, then the broader
  suite, in that order. Compare the suite result with the result before
  your change and report any regression.
- List every test that could not be executed, with the reason.
- Re-read the root cause sentence. If it is longer than one sentence,
  or if it names a symptom instead of a cause, tighten it.
- Re-read the hypothesis table. Every hypothesis has an outcome, and
  ruled-out rows are still there.
- Check that evidence is labelled: verified facts, observations,
  hypotheses, recommendations, and unverified assumptions are separate.
- For an intermittent bug, run the repeat loop again after the fix and
  compare the failure counts.
- If the fix changed behaviour that other code depends on, ask for a
  review with [the code-review skill](../code-review/SKILL.md).

## Scope and limitations

This skill covers finding and fixing bugs in code and systems you can
investigate: reproduce, isolate, hypothesise, fix, regression test, and
verify in stages. That includes single-service bugs, production
failures, database problems, distributed-system failures, and
intermittent bugs.

It does NOT cover:

- Bugs that cannot be reproduced at all, even after the repeat,
  environment-capture, and bisection steps in the intermittent
  workflow. For those, the honest report is what was tried and what
  was seen, not a fix.
- Hardware faults, such as failing disks or bad memory.
- Security incidents that need forensic investigation, such as a breach
  or a suspected compromise.
- Performance tuning beyond identifying the cause. This skill finds
  why something is slow; making it fast is separate work.
- Fixing a system you cannot observe: without logs, metrics, traces,
  or a way to run the code, the evidence rules in this skill cannot be
  followed.
- Bugs in third-party services or libraries you cannot inspect or
  change. The skill can help you prove the fault is on their side, but
  it cannot fix their code.

A fix proven by a regression test is strong evidence, not a promise
that no other bug exists in the same code. Production systems fail in
ways a local test suite cannot cover, so a verified fix still deserves
monitoring after it ships.

Back to the [skills list](../../README.md).
