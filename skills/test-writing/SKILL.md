---
name: test-writing
description: Use when writing tests for new or changed code — to choose what to test, structure tests so they can fail, and prove the suite actually catches bugs.
---

# Test Writing

Tests are the proof that code does what it claims. A good suite catches
a bug the moment it is introduced. A weak suite only looks like proof.
This skill is how to write the strong kind.

## When to use

Use this skill when:

- New code is written and needs tests.
- A bug was fixed and needs a regression test.
- A change has no tests and you are asked to add them.
- A test suite exists but you suspect it would not catch a real bug.

Do not use this skill when:

- The code is a throwaway script you will run once and delete. Tests
  for it cost more than they save.
- You are still shaping the design and the behaviour keeps changing.
  Write the tests once the behaviour settles, or the tests will chase
  the design.
- The task is to fix a bug whose cause is unknown. Find the cause first
  with [the debugging skill](../debugging/SKILL.md), then write the
  regression test.

## What makes a good test

- **One behaviour per test.** A test checks one thing. If it fails, you
  know exactly what broke. If a test checks five things, a failure tells
  you nothing.
- **A name that says what it checks.** `test_negative_raises_value_error`
  is a good name. `test_format_price_2` says nothing.
- **Independent.** No shared mutable state between tests. Tests must
  pass in any order, alone or together. A test that passes only when
  another test ran first is broken.
- **Fast.** A suite that takes minutes gets skipped. Keep unit tests in
  milliseconds.
- **Deterministic.** No real network, no wall-clock dependence, no
  unseeded random data. The same test must give the same result every
  run, on every machine.

## Coverage and the edge-case matrix

Cover the happy path, every branch, and the edge cases. For any input,
walk this matrix and test the rows that apply:

| Case | What to test |
|---|---|
| Happy path | The normal input, the result the caller expects. |
| Empty input | An empty string, an empty list, zero items. |
| None | A `None` where a value is expected. |
| Boundary values | 0, 1, and the maximum value. Just below and just above a limit. |
| Invalid input | The wrong type, a negative number where only positives make sense. |
| Very large input | A value far bigger than normal use, to catch overflow or slowness. |
| Duplicates | The same input twice, to catch shared state and order dependence. |

Every branch in the code needs a test that takes it. An `if` with no
test on its false side is untested code, however many tests the file has.

## Test-writing workflow

### 1. List the behaviours first

Before writing a test, write down the behaviours the code promises, one
line each. Each line becomes one test. If you cannot list the behaviours,
you do not understand the code well enough to test it.

### 2. Write arrange-act-assert

Every test has three parts, in this order:

- **Arrange:** set up the input and anything the code needs.
- **Act:** call the function once.
- **Assert:** check the result, exactly. Assert the value, not just that
  something was returned.

Keep the arrange step short. If every test repeats the same setup,
move it into a fixture.

### 3. Use fixtures for shared setup, never copy-pasted setup

A fixture builds the shared object once, in one place. Copy-pasted
setup blocks drift apart: one test gets updated, the others do not, and
the suite starts testing different things. One fixture, used by every
test that needs it.

### 4. Test behaviour, not implementation details

Test what the function returns and what it raises, not how it computes
the answer. A test that checks a private helper or an internal variable
breaks every time the code is refactored, even when the behaviour is
unchanged.

### 5. Mock only at real boundaries

Mock the network, the disk, and the clock — the things outside the code
under test. Never mock the thing under test, and never mock a simple
function just to avoid calling it. A mocked function is a function whose
real behaviour the test never checks.

### 6. Verify every test can fail

A test that cannot fail is not a test. After writing a test, break the
code on purpose — change a constant, remove a check, flip a condition —
and run the suite. The test must fail. Then undo the break and confirm
the suite is green again. If the test still passes with the code broken,
rewrite it. This is called a mutation check, and it is the only proof
that a test checks anything.

### 7. Run the suite and report the real count

Run the full suite, not just the new tests. Report how many tests ran
and how many passed. Never report a count you did not see.

## Worked example

The module under test formats a price given in cents:

```python
def format_price(cents):
    """Format an integer number of cents as a price string.

    Examples: 12345 -> 'Rs 123.45', 0 -> 'Rs 0.00'.
    """
    if isinstance(cents, bool) or not isinstance(cents, int):
        raise TypeError("cents must be an integer")
    if cents < 0:
        raise ValueError("cents must not be negative")
    rupees, remainder = divmod(cents, 100)
    return f"Rs {rupees}.{remainder:02d}"
```

The boolean check is there because in Python `True` is an integer, so
without it `format_price(True)` would quietly return `"Rs 0.01"`.

The test file covers the happy path, the boundaries, and the matrix
rows — empty and `None`, invalid types, a negative value, a very large
value, and the same input twice:

```python
import pytest

from price import format_price


def test_formats_whole_rupees():
    assert format_price(12300) == "Rs 123.00"


def test_formats_rupees_and_paisa():
    assert format_price(12345) == "Rs 123.45"


def test_zero_cents():
    assert format_price(0) == "Rs 0.00"


def test_one_cent_boundary():
    assert format_price(1) == "Rs 0.01"


def test_ninety_nine_cents_boundary():
    assert format_price(99) == "Rs 0.99"


def test_one_rupee_boundary():
    assert format_price(100) == "Rs 1.00"


def test_very_large_amount():
    assert format_price(10 ** 12) == "Rs 10000000000.00"


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        format_price(None)


def test_bool_raises_type_error():
    with pytest.raises(TypeError):
        format_price(True)


def test_negative_raises_value_error():
    with pytest.raises(ValueError):
        format_price(-50)


def test_float_raises_type_error():
    with pytest.raises(TypeError):
        format_price(12.5)


def test_same_input_gives_same_output():
    assert format_price(12345) == format_price(12345)
```

The real run, all 12 tests passing:

```text
$ python -m pytest -v
test_price.py::test_formats_whole_rupees PASSED                          [  8%]
test_price.py::test_formats_rupees_and_paisa PASSED                      [ 16%]
test_price.py::test_zero_cents PASSED                                    [ 25%]
test_price.py::test_one_cent_boundary PASSED                             [ 33%]
test_price.py::test_ninety_nine_cents_boundary PASSED                    [ 41%]
test_price.py::test_one_rupee_boundary PASSED                            [ 50%]
test_price.py::test_very_large_amount PASSED                             [ 58%]
test_price.py::test_none_raises_type_error PASSED                        [ 66%]
test_price.py::test_bool_raises_type_error PASSED                        [ 75%]
test_price.py::test_negative_raises_value_error PASSED                   [ 83%]
test_price.py::test_float_raises_type_error PASSED                       [ 91%]
test_price.py::test_same_input_gives_same_output PASSED                  [100%]
============================== 12 passed in 0.02s ==============================
```

The mutation check: the divisor was deliberately changed from 100 to
10, so the code was wrong on purpose. The suite caught it — 5 tests
failed, 7 passed:

```text
$ python -m pytest
test_price.py FF..FFF.....                                               [100%]
__________________________ test_formats_whole_rupees ___________________________

    def test_formats_whole_rupees():
>       assert format_price(12300) == "Rs 123.00"
E       AssertionError: assert 'Rs 1230.00' == 'Rs 123.00'
=========================== short test summary info ===========================
FAILED test_price.py::test_formats_whole_rupees - AssertionError: assert 'Rs ...
FAILED test_price.py::test_formats_rupees_and_paisa - AssertionError: assert ...
FAILED test_price.py::test_ninety_nine_cents_boundary - AssertionError: asser...
FAILED test_price.py::test_one_rupee_boundary - AssertionError: assert 'Rs 10...
FAILED test_price.py::test_very_large_amount - AssertionError: assert 'Rs 100...
========================= 5 failed, 7 passed in 0.04s ==========================
```

The divisor was then changed back to 100 and the suite went green
again:

```text
$ python -m pytest -q
............                                                             [100%]
12 passed in 0.01s
```

That is the proof the tests check something: they fail when the code is
broken and pass when it is right.

## Checklist

Complete every item before reporting done.

- [ ] Every behaviour has at least one test, and each test checks one
  behaviour.
- [ ] Every test name says what it checks.
- [ ] Tests are independent: they pass alone and in any order.
- [ ] No test depends on the network, the wall clock, or unseeded
  random data.
- [ ] The edge-case matrix was walked: empty input, `None`, boundary
  values, invalid input, very large input, duplicates.
- [ ] Setup lives in fixtures, not in copy-pasted blocks.
- [ ] Mocks are only at real boundaries: network, disk, clock.
- [ ] Every test was proven able to fail: the code was deliberately
  broken, the test failed, and the break was undone.
- [ ] The full suite was run and the real count is reported.

## Anti-patterns

- **Testing private helpers instead of behaviour.** A test that calls a
  private function breaks on every refactor. Test the public behaviour.
- **Flaky time-dependent tests.** A test that reads the clock or sleeps
  and hopes will fail on a slow machine. Freeze the clock or inject the
  time.
- **One giant test that checks everything.** When it fails, nobody
  knows what broke. Split it: one behaviour, one test.
- **Mocking the thing under test.** A mocked function always returns
  what the test told it to. The test then checks the mock, not the code.
- **Tests that pass when the code is deleted.** If the test file passes
  with the module removed or emptied, the tests check nothing. Run the
  mutation check.
- **Copy-pasted setup in every test.** The setups drift apart and the
  tests stop testing the same thing. Use a fixture.
- **Asserting almost nothing.** `assert result is not None` passes for
  any wrong answer. Assert the exact value.

## How to verify before reporting

- Run the mutation check on the new tests: break the code, watch the
  tests fail, undo the break.
- Run the full suite and report the real count.
- Run one test file on its own, and run the suite twice, to catch
  order dependence and flakiness.
- Re-read each test name. If the name does not say what the test
  checks, rename it.
- If the tests cover a bug fix, confirm the regression test fails
  without the fix by following
  [the debugging skill](../debugging/SKILL.md).

## Scope

This skill covers writing unit tests for Python code: what to test, how
to structure tests, and how to prove they can fail. It does not cover
end-to-end testing, load testing, or testing a system you cannot run
locally. A green suite is evidence the tested behaviours work, not a
promise that untested behaviour works.

Back to the [skills list](../../README.md).
