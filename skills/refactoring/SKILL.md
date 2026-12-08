---
name: refactoring
description: Use when improving existing code without changing what it does — removing smells and technical debt, restructuring safely, and proving behaviour is preserved with tests run before and after.
---

# Refactoring

Refactoring changes how code is written, not what it does. The
discipline is in the proof: the same tests pass before and after,
and anything that changes behaviour is a feature change, not a
refactor — and is treated as one.

## When to use

Use this skill when:

- Code is hard to read, hard to change, or duplicated, and the
  behaviour it produces is correct.
- A function or module has grown too long, does too many things, or
  mixes levels of detail.
- Technical debt is slowing down new work in a specific area.
- A change is blocked because the surrounding code is tangled, and
  a small restructure would unblock it.
- Dependencies need to be untangled, replaced, or updated without
  changing behaviour.
- An architectural boundary has blurred — for example, database
  code inside a web handler, or business rules inside a template —
  and needs to be restored.

## When not to use

Do not use this skill when:

- The behaviour is wrong. Fix the bug first with
  [the debugging skill](../debugging/SKILL.md); a refactor that
  hides a bug makes it harder to find.
- The code does not exist yet. Write it cleanly the first time;
  there is nothing to refactor.
- The change is meant to add a feature or change behaviour. That is
  a feature change: design it, test the new behaviour, and do not
  call it a refactor.
- The code is a throwaway script that will run once and be deleted.
  Cleaning it costs more than it saves.
- The tests for the area do not exist and cannot be written first.
  Without tests, there is no proof the behaviour survived. Write
  the tests first, with [the test-writing skill](../test-writing/SKILL.md),
  or do not refactor.

## Workflow

### Step 0 — Inspect the project before touching the code

Depth adapts to complexity and risk: renaming one function needs
only the steps that apply to it, while restructuring a module or
moving an architectural boundary gets the full workflow below. Say
which depth you chose and why, in one sentence, at the top of the
report.

Before changing anything, inspect what is already there:

- Existing project conventions: naming, structure, error handling,
  and how similar code elsewhere in the repo is written. The
  refactored code should match the project, not your own habits.
- Framework and dependency versions in use. Never assume a
  framework, library, or tool; read the project files and see what
  is actually there.
- Architecture: where the code sits, who calls it, what data it
  touches, and where the boundaries are between layers.
- Testing infrastructure: the test runner, which tests cover the
  area, and how to run them.
- CI/CD configuration and relevant docs, so you know what checks
  run automatically.
- The dependency graph around the code: who depends on it, and what
  depends on it. A function with one caller is safe to reshape; a
  function with twenty callers is not.

If an essential requirement is ambiguous — what the correct
behaviour is, which callers matter, what "done" means — ask instead
of guessing.

### Step 1 — Name the smell before changing anything

A refactor starts from a named problem, not a feeling. Read the
code and name what is wrong with it, using the catalogue below.
One refactor fixes one kind of problem at a time.

| Smell | What it looks like | Usual fix |
|---|---|---|
| Long function | One function does several jobs and runs past a screenful | Extract functions, one job each |
| Duplicated code | The same logic in two or more places, drifting apart | Extract the shared logic once |
| Magic numbers and strings | Numbers or strings whose meaning is not in the code | Named constants |
| Long parameter list | A function takes many arguments that travel together | Group them into one object |
| Deep nesting | Conditionals inside conditionals, hard to follow | Guard clauses, early returns |
| Feature envy | A function uses another object's data more than its own | Move the logic to the object that owns the data |
| Shotgun surgery | One small change needs edits in many files | Group the related logic together |
| Dead code | Code that never runs, or is commented out | Delete it |
| Primitive obsession | Raw strings and numbers where a small type would say more | A small dedicated type or value object |
| Leaky boundary | Database, network, or file code inside a handler or a template | Move it behind the layer that owns it |
| God object | One class or module knows and does everything | Split by responsibility |

Technical debt is the same catalogue, accumulated: each item is a
shortcut that was taken once and is now paid for on every change.
Record each debt item as a fact — where it is, what it costs — not
as a complaint. Fix the debt that blocks current work first; a
full clean-up of everything at once is a rewrite, not a refactor.

### Step 2 — Prove the current behaviour first

Before changing a line, run the tests for the area and record the
real result. If the area has no tests, write characterization tests
first: tests that pin down what the code actually does today, even
where today is not ideal. A characterization test that passes on
the old code and on the new code is the proof the behaviour did
not change.

- Run the targeted tests, then the broader suite, and record both
  counts.
- If a test fails before the refactor, stop: the code is already
  broken, and a refactor will hide that. Fix it or report it first.
- Keep the test run output. It is the "before" half of the proof,
  and the report quotes it.

### Step 3 — Refactor in small, verifiable steps

One step at a time, and the tests run after each step:

1. Make one small change: extract one function, rename one thing,
   replace one magic number with a constant, move one piece of
   code across a boundary.
2. Run the targeted tests. They must still pass. If they do not,
   undo the step — the change was not behaviour-preserving.
3. Commit, or at least record, the step before starting the next
   one. A refactor that cannot be split into working steps cannot
   be reviewed or rolled back step by step.

Rules for every step:

- Keep the change minimal: change only what the smell requires.
  Do not add unneeded dependencies, do not rewrite unrelated code,
  and preserve the project's existing conventions.
- Do not change behaviour and structure in the same step. If a
  step changes what the code returns, it is not a refactor step —
  stop and treat it as a feature change.
- Do not change public names, signatures, or return shapes unless
  that is the stated goal of the refactor, and unless every caller
  has been found and updated. A rename with a missed caller is a
  breaking change, not a clean-up.
- Keep the tests green at every step. A refactor that ends green
  but was red in the middle cannot prove which step broke what.

### Step 4 — Manage dependencies deliberately

- Map the dependencies before moving code: what the module imports,
  and what imports it. Moving a function without its dependencies
  breaks the build; moving it with too many creates a tangle.
- Break a dependency cycle by introducing a boundary: the shared
  piece moves to a lower layer both sides can use, or one side
  depends on an interface instead of the concrete code.
- When replacing a dependency, keep the old one working until the
  new one is proven: the tests pass against the new dependency, and
  the old one is removed only after that.
- Never add a dependency to support a refactor. If the refactor
  needs a new library, the refactor is doing too much.
- Check the versions the project already pins. A refactor that
  quietly upgrades a dependency is a different change.

### Step 5 — Restore architectural boundaries

Layers exist so a change in one place does not ripple everywhere.
When a boundary has blurred, restore it in small steps:

- Find the misplaced code: database queries in a handler, HTTP
  details in a service, business rules in a template.
- Move the code to the layer that owns it, behind a function or
  interface the caller already uses where possible.
- After each move, run the tests. A boundary move that breaks a
  test has changed behaviour or a contract — find out which before
  continuing.
- Do not invent a new layer to fix one smell. Use the layers the
  project already has unless the project genuinely has none, in
  which case say so and keep the new structure small.

### Step 6 — Run the full suite and compare with before

- Run the targeted tests, then the relevant integration tests,
  then the broader suite, in that order.
- Compare the result with the result from Step 2. The counts must
  match, and any test that passed before must still pass. A test
  that passed before and fails now is a regression, even if it
  looks unrelated.
- If the suite is slower or the behaviour differs in any way the
  tests can see, say so. A refactor that changes performance is
  still a behaviour change in the broad sense, and the owner of
  the code should know.

## Evidence rules

Label everything recorded during refactoring as one of these, and
keep the labels separate:

- **Verified fact:** something observed directly by running code or
  a test, for example a suite result before and after.
- **Observation:** something seen in the code but not confirmed,
  for example a function that looks duplicated.
- **Hypothesis:** a suspected cause or explanation that still needs
  a check, for example that two code paths do the same thing.
- **Recommendation:** an action suggested, based on the evidence
  above.
- **Unverified assumption:** something taken for granted without
  proof, for example that no caller outside the repo uses a
  function. Say so plainly. Never present an assumption as a fact,
  and never fabricate test results, execution evidence, or
  repository findings.

## Output format

Report refactoring work in this format, every time:

```text
Smells found
- <smell> — <file:line> — <what it costs>

Steps taken
- <step> — <what changed, and why>

Evidence
- Verified fact: <something run and seen, e.g. "8 passed before,
  8 passed after">
- Observation: <something seen in the code, without a further check>
- Hypothesis: <a suspected cause or explanation not yet verified>
- Recommendation: <what should be done, and why>
- Unverified assumption: <something taken as given without checking>

Tests
- Before: <real result, e.g. "8 passed in 0.02s">
- After: <real result, e.g. "8 passed in 0.01s">

Not covered
- <what was not refactored, not tested, or not verified, and why>
```

Rules for the report:

- Distinguish verified facts, observations, hypotheses,
  recommendations, and unverified assumptions.
- Report only counts and outputs actually seen from a real run.
- Name what was not refactored. Silence about an untouched area is
  not the same as a clean area.

## Worked example

An invoice total function that does four jobs at once: line totals,
a bulk discount, a customer discount, and an order credit — with
magic numbers and duplicated discount logic. The same test suite
runs before and after, and must pass both times.

The smelly version:

```python
"""Smelly version: one long function, magic numbers, duplicated logic."""


def invoice_total(items, customer_type):
    total = 0
    for item in items:
        price = item["price"] * item["qty"]
        if item["qty"] >= 10:
            price = price * 0.9
        total = total + price
    if customer_type == "vip":
        total = total * 0.95
    elif customer_type == "staff":
        total = total * 0.8
    if total > 1000:
        total = total - 50
    elif total > 500:
        total = total - 20
    return round(total, 2)
```

Smells: long function doing four jobs; magic numbers `10`, `0.9`,
`0.95`, `0.8`, `1000`, `50`, `500`, `20` with no names; the
discount logic is inline and cannot be tested or reused on its own.

The test suite, which pins the behaviour before any change:

```python
import pytest

from invoice import invoice_total


def test_single_item_no_discount():
    assert invoice_total([{"price": 100, "qty": 1}], "regular") == 100


def test_bulk_qty_gets_ten_percent_off():
    assert invoice_total([{"price": 50, "qty": 10}], "regular") == 450


def test_vip_gets_five_percent_off():
    assert invoice_total([{"price": 200, "qty": 1}], "vip") == 190


def test_staff_gets_twenty_percent_off():
    assert invoice_total([{"price": 200, "qty": 1}], "staff") == 160


def test_over_1000_gets_50_off():
    assert invoice_total([{"price": 600, "qty": 2}], "regular") == 1150


def test_over_500_gets_20_off():
    assert invoice_total([{"price": 300, "qty": 2}], "regular") == 580


def test_empty_invoice_is_zero():
    assert invoice_total([], "regular") == 0


def test_bulk_and_vip_combine():
    assert invoice_total([{"price": 100, "qty": 10}], "vip") == 835
```

The real run before refactoring (pytest 9.2.0, Python 3.12.3):

```text
$ python -m pytest -q test_invoice.py
........                                                                 [100%]
8 passed in 0.02s
```

The refactored version — named constants, one job per function, the
same arithmetic in the same order:

```python
"""Refactored version: named constants, one job per function, same behaviour."""

BULK_QTY = 10
BULK_DISCOUNT = 0.10
CUSTOMER_DISCOUNTS = {"vip": 0.05, "staff": 0.20}
LARGE_ORDER_THRESHOLD = 1000
LARGE_ORDER_CREDIT = 50
MEDIUM_ORDER_THRESHOLD = 500
MEDIUM_ORDER_CREDIT = 20


def line_total(item):
    price = item["price"] * item["qty"]
    if item["qty"] >= BULK_QTY:
        price *= 1 - BULK_DISCOUNT
    return price


def apply_customer_discount(total, customer_type):
    return total * (1 - CUSTOMER_DISCOUNTS.get(customer_type, 0))


def apply_order_credit(total):
    if total > LARGE_ORDER_THRESHOLD:
        return total - LARGE_ORDER_CREDIT
    if total > MEDIUM_ORDER_THRESHOLD:
        return total - MEDIUM_ORDER_CREDIT
    return total


def invoice_total(items, customer_type):
    total = sum(line_total(item) for item in items)
    total = apply_customer_discount(total, customer_type)
    return round(apply_order_credit(total), 2)
```

The real run after refactoring, same test file, unchanged:

```text
$ python -m pytest -q test_invoice.py
........                                                                 [100%]
8 passed in 0.01s
```

Behaviour preservation was also checked directly: the smelly and
refactored versions were called with the same seven inputs, and the
results agreed on every one — the script printed
`smelly and refactored agree on all sampled inputs`.

The report for this example: smells found — long function, magic
numbers, inline discount logic; steps taken — extracted
`line_total`, `apply_customer_discount`, and `apply_order_credit`,
and replaced magic numbers with named constants; tests before —
8 passed in 0.02s; tests after — 8 passed in 0.01s. Nothing else
changed, and no behaviour changed.

## Checklist

Complete every item before reporting done.

- [ ] The project was inspected first: conventions, framework and
  dependency versions, architecture, testing infrastructure, CI/CD
  configuration, and the dependency graph around the code.
- [ ] The depth was set to the complexity and the risk, and stated
  in one sentence.
- [ ] Each smell was named before it was changed, one kind of
  problem at a time.
- [ ] The tests were run before the refactor and the real result
  recorded; failing tests were fixed or reported first, not
  refactored around.
- [ ] Where no tests existed, characterization tests were written
  first.
- [ ] The refactor ran in small steps, with the targeted tests run
  after each step and still passing.
- [ ] No step changed behaviour and structure together.
- [ ] No public name, signature, or return shape changed without
  finding and updating every caller.
- [ ] Dependencies were mapped before moving code; no new
  dependency was added for the refactor.
- [ ] Architectural boundaries were restored using the layers the
  project already has.
- [ ] The full suite was run after the refactor and compared with
  the before result; every test that passed before still passes.
- [ ] Evidence is labelled: verified facts, observations,
  hypotheses, recommendations, and unverified assumptions are kept
  separate.
- [ ] The change is minimal: no unneeded dependencies, no rewritten
  unrelated code, project conventions preserved.

## Anti-patterns

- **Refactoring without tests.** Without a before-and-after run,
  there is no proof the behaviour survived — only a hope.
- **Changing behaviour and structure in one step.** When the tests
  fail, nobody knows whether the structure or the new behaviour
  broke them.
- **The big-bang rewrite.** Rewriting a whole module at once cannot
  be reviewed step by step, cannot be rolled back step by step,
  and hides behaviour changes inside the restructure.
- **Renaming without finding every caller.** A missed caller is a
  breaking change, not a clean-up.
- **Refactoring code that is already broken.** A refactor on top of
  a failing test hides the failure and makes the bug harder to
  find.
- **Cleaning up unrelated code along the way.** A refactor that
  touches files it did not need to touch is harder to review and
  harder to roll back.
- **Extracting a function that is only used once, for its own sake.**
  Extraction earns its place when it names a job, removes
  duplication, or makes a piece testable — not by default.
- **Adding a dependency to support a refactor.** If the refactor
  needs a new library, the refactor is doing too much.
- **Inventing a new layer for one smell.** Use the layers the
  project already has; a new layer is a design decision, not a
  tidy-up.
- **Deleting code that looks dead without checking.** Commented-out
  code can go, but a function with no callers in the repo may still
  be a public entry point. Check before deleting.

## How to verify before reporting

- Run the targeted tests, then the relevant integration tests, then
  the broader suite, in that order, and compare each count with
  the before result. Any test that passed before and fails now is
  a regression.
- Confirm the test file itself did not change in a way that hides a
  behaviour change: a test edited to match new behaviour is not
  proof the old behaviour survived.
- Re-read the diff: every changed line serves the named smell, and
  no unrelated code was rewritten.
- Confirm every renamed function or moved piece has its callers
  updated — search the repo, do not rely on memory.
- Confirm the evidence labels are honest: a suite result from a
  real run is a verified fact; anything else is labelled as an
  observation, a hypothesis, or an unverified assumption.
- Confirm the depth chosen fits the work: a module restructure with
  only a skim is not a finished refactor.
- If the refactor exposed a bug, follow
  [the debugging skill](../debugging/SKILL.md) instead of folding
  the fix into the refactor. If new tests were needed, follow
  [the test-writing skill](../test-writing/SKILL.md).

## Scope and limitations

This skill covers improving existing code without changing what it
does: naming and removing code smells, paying down technical debt
in the area being changed, managing dependencies, restructuring
safely, preserving behaviour, preventing regressions, refactoring
in small steps, and restoring architectural boundaries.

It does not cover:

- Fixing bugs. A refactor proves the old behaviour survives; it
  does not correct behaviour that was wrong.
- Adding features or changing behaviour. A change that alters what
  the code returns is a feature change, even if it is made during
  a refactor.
- Rewriting a whole system or replacing an architecture. This skill
  works in small steps inside the architecture the project already
  has.
- Performance work. A refactor may make code clearer and sometimes
  faster, but measuring and improving speed is separate work — see
  [the performance-optimization skill](../performance-optimization/SKILL.md).
- Refactoring code with no tests and no way to write them. Without
  a test run before and after, there is no proof, and the honest
  report is that the refactor was not verified.
- Any specific language or framework. The examples use Python and
  the standard library, but the guidance applies to whatever stack
  the project already uses — inspect the project first and follow
  its conventions.

Back to the [skills list](../../README.md).
