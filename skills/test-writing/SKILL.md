---
name: test-writing
description: Use when writing tests for new or changed code — to choose what to test, pick the right kind of test for the risk, structure tests so they can fail, and prove the suite actually catches bugs.
---

# Test Writing

Tests are the proof that code does what it claims. A good suite catches
a bug the moment it is introduced. A weak suite only looks like proof.
This skill is how to write the strong kind — and how to choose the
right kind of test for the code in front of you, instead of writing the
same kind of test for everything.

The detail for sections 9–13 lives in references/, and the worked examples are runnable files in examples/ — each section and example below links to its file.

## When to use

Use this skill when:

- New code is written and needs tests.
- A bug was fixed and needs a regression test.
- A change has no tests and you are asked to add them.
- A test suite exists but you suspect it would not catch a real bug.
- You need to decide between unit, integration, end-to-end, contract,
  or property-based tests for a piece of work.

## When not to use

Do not use this skill when:

- The code is a throwaway script you will run once and delete. Tests
  for it cost more than they save.
- You are still shaping the design and the behaviour keeps changing.
  Write the tests once the behaviour settles, or the tests will chase
  the design.
- The task is to fix a bug whose cause is unknown. Find the cause first
  with [the debugging skill](../debugging/SKILL.md), then write the
  regression test.
- The task is to review code for defects rather than to test it. Use
  [the code-review skill](../code-review/SKILL.md) for that.

## Workflow

### 0. Look at the project before writing a test

Never assume a framework, a test runner, or a convention. Before
writing anything, inspect the project:

- The existing test layout, naming, and fixtures — follow them.
- The framework and dependency versions in use.
- The test runner the project actually uses. Do not assume pytest if
  the project uses another runner, and do not add a new runner or a
  new test dependency without a reason.
- The architecture: where the boundaries are, what talks to a
  database, an API, or an external service.
- The testing infrastructure that already exists: test databases,
  test doubles, CI configuration.
- Any relevant documentation about how the system is supposed to
  behave.

If the essential requirements are ambiguous — what the correct
behaviour is, which cases matter, what "done" means — ask before
writing tests. A test written against a guessed requirement proves
the guess, not the code.

### 1. Choose the depth from the complexity and the risk

The depth of testing adapts to what is at stake. A small helper needs
unit tests only. A payment flow needs unit, integration, and
end-to-end tests. Do not apply the same depth to everything.

| Work | Depth that fits |
|---|---|
| A pure helper (formatting, parsing, calculation) | Unit tests only. |
| A function that reads or writes the database | Unit tests plus integration tests against a real test database. |
| An API endpoint | Unit tests, integration tests, and contract tests for the request and response shape. |
| A flow that moves money, personal data, or permissions | All of the above, plus end-to-end tests of the critical path. |
| A parser, encoder, or function with a wide input range | Unit tests plus property-based tests. |
| A throwaway script | No tests. |

More tests are not always better. Each test has a maintenance cost.
Match the depth to the risk, and stop when the risk is covered.

### 2. List the behaviours first

Before writing a test, write down the behaviours the code promises, one
line each. Each line becomes one test. If you cannot list the behaviours,
you do not understand the code well enough to test it.

### 3. Write unit tests: one behaviour per test

A good unit test:

- **Checks one behaviour.** A test checks one thing. If it fails, you
  know exactly what broke. If a test checks five things, a failure
  tells you nothing.
- **Has a name that says what it checks.**
  `test_negative_raises_value_error` is a good name.
  `test_format_price_2` says nothing.
- **Is independent.** No shared mutable state between tests. Tests
  must pass in any order, alone or together. A test that passes only
  when another test ran first is broken.
- **Is fast.** A suite that takes minutes gets skipped. Keep unit
  tests in milliseconds.
- **Is deterministic.** No real network, no wall-clock dependence, no
  unseeded random data. The same test must give the same result every
  run, on every machine.

### 4. Cover the edge cases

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

### 5. Write arrange-act-assert

Every test has three parts, in this order:

- **Arrange:** set up the input and anything the code needs.
- **Act:** call the function once.
- **Assert:** check the result, exactly. Assert the value, not just
  that something was returned.

Keep the arrange step short. If every test repeats the same setup,
move it into a fixture.

### 6. Use fixtures for shared setup, never copy-pasted setup

A fixture builds the shared object once, in one place. Copy-pasted
setup blocks drift apart: one test gets updated, the others do not, and
the suite starts testing different things. One fixture, used by every
test that needs it.

### 7. Test behaviour, not implementation details

Test what the function returns and what it raises, not how it computes
the answer. A test that checks a private helper or an internal variable
breaks every time the code is refactored, even when the behaviour is
unchanged.

### 8. Decide what to mock, what stays real, and what is a fake

Mocking is a trade-off, not a default. Mock too little and the test is
slow and flaky. Mock too much and the test checks the mocks, not the
code, and gives false confidence: everything passes while the real
system is broken.

| Approach | Use it when | Risk |
|---|---|---|
| Real dependency | The dependency is fast, local, and deterministic — a real test database, a real in-memory store. | Slower, needs setup. |
| Fake | A small in-memory stand-in for a real component, for example a fake payment gateway that records calls. The fake must behave like the real thing for the cases the test uses. | A fake that drifts from the real behaviour hides real bugs. |
| Mock | The dependency is outside the code under test and cannot run in a test: the network, the disk, the clock, a third-party API. | A mocked function always returns what the test told it to. Over-mocking means the test never checks the real behaviour. |

Rules that follow from this:

- **Mock only at real boundaries.** Mock the network, the disk, and
  the clock — the things outside the code under test. Never mock the
  thing under test, and never mock a simple function just to avoid
  calling it.
- **Do not mock the database for a test whose point is the database.**
  A query test against a mock proves nothing about the query. Run it
  against a real test database.
- **Prefer a fake over a mock when the interaction matters.** A fake
  that records what it was asked to do still checks the interaction,
  while a mock only repeats the answer the test scripted.
- **Use an integration environment when the boundary is the risk.**
  If the danger is that the real service behaves differently from the
  mock — a changed response field, a new error code — no amount of
  mocking will catch it. That is what integration and contract tests
  are for.
- **Keep the number of mocks small.** If a test needs five mocks, the
  code under test probably has too many dependencies, or the test is
  testing at the wrong level. Say so in the report instead of
  silently piling on mocks.

### 9. Write integration tests at the real boundaries

Unit tests prove a piece of code works alone. Integration tests prove the pieces work together. Write them where the code crosses a boundary: database, API, external service, authentication, and event-driven workflows. The full guidance is in [the integration-tests reference](references/integration-tests.md). Keep integration tests focused on the boundary; do not re-test every unit-level edge case through the integration layer.

### 10. Write end-to-end tests for the critical user journeys only

End-to-end tests drive the system the way a user does and check the outcome the user sees. They are the slowest, most brittle kind of test, so use them sparingly and only for the journeys that matter most. The full guidance is in [the end-to-end-tests reference](references/end-to-end-tests.md). One end-to-end test per critical journey, not one per screen and not one per edge case.

### 11. Write contract tests where two sides must agree

A contract test checks that a producer and a consumer agree on the shape of a request or a response, without running the whole system. The full guidance, including a small contract check that needs no extra dependency, is in [the contract-tests reference](references/contract-tests.md). A contract test is not an integration test: it checks that the two sides agree on the shape, not that the endpoint does the right thing. Both kinds are needed.

### 12. Write property-based tests for invariants

Some code has a rule that must hold for every input, not just the examples you thought of. That rule is an invariant, and a property-based test checks it against many generated inputs. The full guidance is in [the property-based-tests reference](references/property-based-tests.md), including a worked round-trip example and a note on property-testing libraries. Property tests do not replace example tests — use both.

### 13. Prove the tests can fail — with more than one kind of proof

A test that cannot fail is not a test. After writing a test, break the code on purpose and run the suite: the test must fail, then undo the break and confirm the suite is green again. That deliberate-break check is one technique among several; the full list is in [the proving-tests-can-fail reference](references/proving-tests-can-fail.md). Coverage percentages are never a substitute for meaningful tests.

### 14. Run the suite and report the real count

Run the full suite, not just the new tests. Report how many tests ran
and how many passed. Never report a count you did not see.

## Output format

Report test work in this format, every time:

```text
Tests written
- <file>: <number> tests — <what they cover>

Evidence
- Verified fact: <something you ran and saw, e.g. "12 passed in 0.03s">
- Observation: <something you saw in the code or the run, without
  running a further check>
- Hypothesis: <a suspected cause or explanation you have not verified>
- Recommendation: <what should be done, and why>
- Unverified assumption: <something you took as given without
  checking — name it plainly>

Proof the tests can fail
- <technique used, e.g. deliberate-break check> — <what broke, what
  failed, what the result was>

Not covered
- <what was not tested, and why — e.g. the real payment service was
  not exercised, the browser matrix was not run>
```

Rules for the report:

- Distinguish verified facts, observations, hypotheses,
  recommendations, and unverified assumptions. Never present a
  hypothesis as a verified fact, and never fabricate a test result.
- Report only counts and outputs you actually saw from a real run.
- Name what was not tested. Silence about an untested area is not
  the same as coverage.
- Keep the change minimal: do not add unneeded dependencies, do not
  rewrite unrelated code, and preserve the project's conventions.

## Worked example

The module under test formats a price given in cents. Full runnable files: [price.py](examples/price.py), [test_price.py](examples/test_price.py), and [test_price_properties.py](examples/test_price_properties.py).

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

The boolean check is there because in Python `True` is an integer, so without it `format_price(True)` would quietly return `"Rs 0.01"`.

The test file covers the happy path, the boundaries, and the matrix rows — empty and `None`, invalid types, a negative value, a very large value, and the same input twice. The full file has 12 tests; three of them:

```python
def test_formats_rupees_and_paisa():
    assert format_price(12345) == "Rs 123.45"


def test_bool_raises_type_error():
    with pytest.raises(TypeError):
        format_price(True)


def test_negative_raises_value_error():
    with pytest.raises(ValueError):
        format_price(-50)
```

The real run, all 12 tests passing:

```text
$ python -m pytest -q test_price.py
12 passed in 0.02s
```

### The deliberate-break check (one proof technique, optional)

The divisor was deliberately changed from 100 to 10, so the code was wrong on purpose. The suite caught it — 5 tests failed, 7 passed. The divisor was then changed back to 100 and the suite went green again: 12 passed. That is one piece of proof the tests check something: they fail when the code is broken and pass when it is right. It is optional — branch coverage, integration coverage, and assertion quality, from step 13, are equally valid proof.

### A property-based example: the round-trip invariant

The invariant is: formatting a price and parsing it back gives the original number of cents. The test checks that rule for 506 inputs — 6 boundary values plus 500 generated values — using only the standard library, with a fixed seed so the run is reproducible. The full file is [test_price_properties.py](examples/test_price_properties.py); the core of it:

```python
import random

import pytest

from price import format_price

# Fixed seed: the same inputs are generated on every run.
rng = random.Random(20261208)

CASES = [0, 1, 99, 100, 101, 10 ** 12]
CASES += [rng.randrange(0, 10 ** 9) for _ in range(500)]


def parse_price(text):
    """Parse a 'Rs 123.45' string back into cents."""
    assert text.startswith("Rs ")
    rupees, paisa = text[3:].split(".")
    return int(rupees) * 100 + int(paisa)


@pytest.mark.parametrize("cents", CASES)
def test_format_price_round_trips(cents):
    assert parse_price(format_price(cents)) == cents


@pytest.mark.parametrize("cents", CASES)
def test_format_price_has_two_decimal_places(cents):
    text = format_price(cents)
    assert text.startswith("Rs ")
    assert len(text.rsplit(".", 1)[1]) == 2
```

The real run — 1012 tests passing (506 inputs times 2 invariants). The run was repeated and gave the same count, which is the point of the fixed seed:

```text
$ python -m pytest -q test_price_properties.py
1012 passed in 0.80s
```

The same deliberate-break check was run against these property tests: with the divisor changed from 100 to 10, 504 tests failed and 508 passed — the round-trip invariant caught the broken code across the generated inputs, while the decimal-places invariant still held. The divisor was then restored.

A property-testing library such as Hypothesis can generate inputs and shrink failures automatically; an illustrative Hypothesis version is shown in [the property-based-tests reference](references/property-based-tests.md). It was not run, and the skill does not require adding Hypothesis or any other dependency.

## Checklist

Complete every item before reporting done.

- [ ] The project was inspected first: conventions, framework and
  dependency versions, test runner, architecture, test infrastructure,
  CI configuration, and relevant docs.
- [ ] The depth of testing matches the complexity and the risk: a
  small helper gets unit tests only, a payment flow gets integration
  and end-to-end tests.
- [ ] Every behaviour has at least one test, and each test checks one
  behaviour.
- [ ] Every test name says what it checks.
- [ ] Tests are independent: they pass alone and in any order.
- [ ] No test depends on the network, the wall clock, or unseeded
  random data.
- [ ] The edge-case matrix was walked: empty input, `None`, boundary
  values, invalid input, very large input, duplicates.
- [ ] Setup lives in fixtures, not in copy-pasted blocks.
- [ ] Mocks are only at real boundaries: network, disk, clock. What
  stays real, what is a fake, and what is mocked is a deliberate
  choice, and excessive mocking was avoided.
- [ ] Integration tests cover the real boundaries the change touches:
  database, API, external service, authentication, events.
- [ ] End-to-end tests cover the critical user journeys only, not
  every screen.
- [ ] Contract tests check the request and response shapes where two
  sides must agree.
- [ ] Property tests, where used, state an invariant, use a fixed
  seed, and include boundary values.
- [ ] The tests were proven able to fail, using one or more of the
  techniques in step 13 — a deliberate-break check is one option, not
  the only proof.
- [ ] The full suite was run and the real count is reported.
- [ ] The report separates verified facts, observations, hypotheses,
  recommendations, and unverified assumptions, and names what was not
  tested.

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
- **Excessive mocking.** A suite where every dependency is mocked
  passes while the real system is broken. The mocks agree with each
  other; nothing checks reality. Keep mocks at real boundaries and
  cover the boundaries with integration or contract tests.
- **Tests that pass when the code is deleted.** If the test file passes
  with the module removed or emptied, the tests check nothing. Prove
  the tests can fail, using one of the techniques in step 13.
- **Copy-pasted setup in every test.** The setups drift apart and the
  tests stop testing the same thing. Use a fixture.
- **Asserting almost nothing.** `assert result is not None` passes for
  any wrong answer. Assert the exact value.
- **Treating a coverage percentage as proof.** A suite can cover every
  line and still miss the bug. Coverage shows which lines ran, not
  whether any test checked what they produced.
- **Testing everything through the browser.** End-to-end tests are the
  slowest and most brittle kind. Most behaviour belongs in unit or
  integration tests; the browser is for the critical journeys only.
- **Unseeded random data in tests.** A test that fails once in a
  hundred runs cannot be debugged or trusted. Fix the seed.

## How to verify before reporting

- Prove the tests can fail, using one or more of the techniques in
  step 13: break the code and watch the tests fail, then undo the
  break; or check branch and integration coverage and the quality of
  the assertions.
- Run the full suite and report the real count.
- Run one test file on its own, and run the suite twice, to catch
  order dependence and flakiness.
- Re-read each test name. If the name does not say what the test
  checks, rename it.
- If the tests cover a bug fix, confirm the regression test fails
  without the fix by following
  [the debugging skill](../debugging/SKILL.md).
- Check the report against the evidence rules: every claimed result
  comes from a run you actually did, hypotheses are labelled as
  hypotheses, and what was not tested is named.
- Confirm the cross-links still resolve:
  [the debugging skill](../debugging/SKILL.md) and
  [the code-review skill](../code-review/SKILL.md).

## Scope and limitations

This skill covers choosing and writing tests for code you can run:
unit tests, integration tests at database, API, external-service,
authentication, and event boundaries, end-to-end tests of critical
user journeys, contract tests, and property-based tests, plus how to
decide what to mock and how to prove a test can fail.

It does not cover:

- Load testing, stress testing, or performance benchmarking.
- Security testing or penetration testing — see
  [the code-review skill](../code-review/SKILL.md) for security
  checks on the code itself.
- Manual exploratory testing, usability testing, or accessibility
  testing.
- Testing a system you cannot run locally, where no test instance,
  sandbox, or fake exists for its dependencies.
- Running a full cross-browser matrix — the skill covers running the
  critical journeys on each supported browser, not the whole suite
  everywhere.
- Any claim that a green suite proves untested behaviour works. A
  green suite is evidence the tested behaviours work, nothing more.
- Any specific test runner, framework, or library. The examples use
  pytest and the standard library, but the guidance applies to any
  runner the project already uses — inspect the project first and
  follow its conventions.

Back to the [skills list](../../README.md).
