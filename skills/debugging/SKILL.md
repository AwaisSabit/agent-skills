---
name: debugging
description: Use when code fails, crashes, or behaves wrongly and the cause is unknown — follow this to reproduce, isolate, fix the root cause, and prove the fix with a regression test.
---

# Debugging

Fix bugs by evidence, not by guessing. The method below works for a
crashing script, a failing test, or a page that returns the wrong result.
Follow the steps in order.

## When to use

Use this skill when:

- Code crashes, raises an error, or returns the wrong result, and the
  cause is not obvious.
- A test fails and you do not know why.
- A bug was reported with steps to reproduce it.

Do not use this skill when:

- The cause is already known. Fix it, add the regression test, and move
  on; you do not need the full method for a fix you can already explain.
- Nothing is broken and you are adding a feature. That is building, not
  debugging.
- The error message already names the exact line and the exact fix, for
  example a missing import. Fix it directly.

## Debugging workflow

### Step 1 — Reproduce first

Before changing anything, make the failure happen on demand. Write down
the exact steps, the exact input, and the exact error message. A small
script that shows the failure is best, because anyone can run it again
later.

What good looks like: a command that anyone can run, which fails the
same way every time. If the failure is intermittent, write down how
often it happens and what varies between runs.

No fix before a repro exists. A fix for a bug you cannot reproduce is a
guess.

### Step 2 — Isolate

Narrow the failure down until you can point at the cause.

- Find the smallest input that still fails. If a list of ten items
  fails, try one item, then an empty list.
- Read the full stack trace, top to bottom. The last line is the error;
  the lines above it show the path the code took to get there.
- Bisect recent changes: if it worked yesterday, the cause is in what
  changed since. Check the most recent change first.
- Add one targeted log or print at a time, at the point you suspect, and
  run the repro again. One check per run, so you know which check told
  you something.

What good looks like: you can name the one line, or the one change,
that breaks. If you still cannot, go back and shrink the input further.

### Step 3 — Form ONE hypothesis and test it

State the cause in one sentence, then predict what you will see if it
is true. Run one check that confirms or rules it out. Do not form three
hypotheses at once and change three things to match them.

What good looks like: "The function divides by the length of the list,
and the list is empty, so it divides by zero." Then a check that shows
the list is empty at that line.

### Step 4 — Fix the root cause, never the symptom

Fix the thing that is actually wrong. Do not hide the error: catching
an exception and returning a quiet default is not a fix, it is a cover.
If the input is invalid, reject it with a clear error. If the logic is
wrong, correct the logic.

### Step 5 — Add a regression test

Write a test that fails without the fix and passes with it. Prove both
sides: run the test against the broken code and watch it fail, then run
it against the fixed code and watch it pass. See
[the test-writing skill](../test-writing/SKILL.md) for how to write the
test itself.

### Step 6 — Run the full suite

Run the whole test suite, not just the new test. Confirm nothing else
broke. Report the real count: how many tests ran, how many passed.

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

## Output format

Report a bug fix like this:

- **Root cause:** one sentence.
- **Evidence:** the repro, the trace, and the check that confirmed the
  hypothesis.
- **Fix:** what changed, in which file.
- **Regression test:** the test, and proof it fails without the fix and
  passes with it.
- **Suite result:** the full suite count after the fix.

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
  File "/tmp/agent-skills-scratch/debugging/average.py", line 3, in average
    return sum(numbers) / len(numbers)
ZeroDivisionError: division by zero
```

Step 2, isolate. The smallest input that still fails is the empty list
`[]`. The trace points at one line: the division on line 3 of
`average.py`. No recent change is involved; the function never handled
an empty list.

Step 3, hypothesis. "The function divides by the length of the list,
and an empty list has length zero, so it divides by zero." The trace
already confirms it: `len(numbers)` is 0.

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
`ZeroDivisionError` instead of the `ValueError` it expects:

```text
$ python -m pytest -v
test_average.py::test_average_of_numbers PASSED                          [ 50%]
test_average.py::test_average_of_empty_list_raises_value_error FAILED    [100%]
=========================== short test summary info ===========================
FAILED test_average.py::test_average_of_empty_list_raises_value_error - ZeroD...
========================= 1 failed, 1 passed in 0.02s ==========================
```

Run against the fixed code, both tests pass:

```text
$ python -m pytest -v
test_average.py::test_average_of_numbers PASSED                          [ 50%]
test_average.py::test_average_of_empty_list_raises_value_error PASSED    [100%]
============================== 2 passed in 0.01s ===============================
```

Step 6, the full suite is these two tests, and both pass.

The report for this bug:

- **Root cause:** `average` divides by the length of the list without
  checking for an empty list, so an empty list causes a division by
  zero.
- **Evidence:** the repro script fails with `ZeroDivisionError:
  division by zero` on line 3, and the smallest failing input is `[]`.
- **Fix:** `average.py` now raises `ValueError("cannot average an
  empty list")` for an empty list.
- **Regression test:** `test_average_of_empty_list_raises_value_error`
  fails without the fix and passes with it.
- **Suite result:** 2 passed in 0.01s.

## Checklist

Complete every item before reporting done.

- [ ] The bug was reproduced with exact steps, input, and error message.
- [ ] The smallest failing input was found.
- [ ] One hypothesis was stated and tested, not several at once.
- [ ] Only one thing was changed at a time.
- [ ] The fix addresses the root cause, not the symptom.
- [ ] A regression test exists that fails without the fix and passes
  with it — both sides were actually run.
- [ ] The full suite was run and the real count is reported.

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

## How to verify before reporting

- Run the repro script once more after the fix and confirm it no
  longer fails.
- Run the regression test against the broken code and the fixed code,
  and keep both results. A test you only ran once proves nothing about
  what it catches.
- Run the full suite and report the real count.
- Re-read the root cause sentence. If it is longer than one sentence,
  or if it names a symptom instead of a cause, tighten it.
- If the fix changed behaviour that other code depends on, ask for a
  review with [the code-review skill](../code-review/SKILL.md).

## Scope

This skill covers finding and fixing a bug in code you can run: repro,
isolate, hypothesise, fix, regression test, full suite. It does not
cover bugs you cannot reproduce, production incidents that need
monitoring and rollback, or hardware faults. A fix proven by a
regression test is strong evidence, not a promise that no other bug
exists in the same code.

Back to the [skills list](../../README.md).
