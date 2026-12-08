# Intermittent and nondeterministic bugs

The full reference from the debugging skill for bugs that only happen sometimes. Includes the repeat-run script, timestamped logging, and the common causes to check.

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

Back to [the debugging skill](../SKILL.md).
