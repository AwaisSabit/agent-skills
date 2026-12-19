---
name: python-development
description: Use when writing, reviewing, or restructuring Python code — a new module or package, typing and dataclasses, error handling, project layout, packaging, virtual environments, linting, or everyday performance habits — to write idiomatic modern Python that matches the project it lands in.
---

# Python Development

Good Python is mostly about making the next reader's job easy: small
modules with clear names, data modelled as typed objects instead of
loose dictionaries, errors raised specifically instead of returned as
sentinel values, and a project layout a stranger can navigate. The
language rewards plain, explicit code. Write the plain version first,
and reach for cleverness only when a measurement or a real constraint
demands it.

## When to use

Use this skill when:

- Writing a new Python module, package, or script.
- Restructuring a Python project: layout, imports, entry points.
- Adding type hints, dataclasses, or enums to model data properly.
- Designing error handling: which exceptions to raise, catch, or let
  propagate.
- Setting up a virtual environment, dependencies, or packaging
  (`pyproject.toml`, console scripts, wheels).
- Choosing or configuring a linter and formatter for a project.
- A Python program is slower than it should be and the cause is
  everyday code, not architecture.

## When not to use

Do not use this skill when:

- The task is a bug hunt. Reproduce and isolate first with
  [the debugging skill](../debugging/SKILL.md); use this skill for
  the shape of the fix once the cause is known.
- The task is restructuring working code without changing behaviour.
  That is [the refactoring skill](../refactoring/SKILL.md); this
  skill supplies the Python idioms the refactor moves towards.
- The task is a web framework's own conventions — routing, ORM
  models, request handling. Follow the framework's documentation and
  [the backend-development skill](../backend-development/SKILL.md);
  this skill covers the Python underneath.
- The task is proving behaviour with tests. Use
  [the test-writing skill](../test-writing/SKILL.md); this skill
  only asks that code be written so it can be tested.
- The bottleneck is measured and structural — an algorithm, a query,
  a network call. Use
  [the performance-optimization skill](../performance-optimization/SKILL.md)
  and [the database-optimization skill](../database-optimization/SKILL.md)
  for that; everyday habits are covered here.

## Workflow

### Step 0 — Get oriented before writing anything

Inspect the project before adding code to it:

- Python version in use, and the versions the project promises to
  support. Syntax and standard-library features differ by version;
  check `pyproject.toml`, CI configuration, or the README instead of
  assuming the version on this machine.
- Existing layout and conventions: package name, module naming, how
  imports are ordered, whether type hints are used, which linter and
  formatter run, and how tests are laid out and run.
- Dependencies already present. A problem the project already solves
  with a library does not need a second library, and a problem the
  standard library solves does not need a first one.
- Entry points: how the program is started, and where configuration
  comes from.

Match what is there. A new module that follows the project's
conventions is worth more than a new module that follows this skill
against them.

### Step 1 — Set the depth to the risk

Depth adapts to complexity and risk. Say which depth you chose and
why, in one sentence, at the top of the report.

- Small and low risk (a script, a helper function, a one-off tool):
  plain functions, a `main()` guard, errors that say what failed.
- Ordinary change (a module other code imports, a package others
  install): type hints on the public surface, dataclasses for data,
  specific exceptions, tests for the behaviour, lint and format clean.
- High risk (a public API, money or data handling, code other teams
  depend on): every step below, plus a compatibility decision stated
  out loud — what may change, what must not, and how callers migrate.

### Step 2 — Lay out the project so it can grow

One package, one job per module, tests beside the code they test or
in a `tests/` folder mirroring it. Keep import-time side effects out:
importing a module must not read files, open connections, or print.
Put the runnable part behind `if __name__ == "__main__":` or a
console-script entry point. Full detail:
[references/project-layout.md](references/project-layout.md).

### Step 3 — Model data as typed objects

When a dictionary with fixed keys travels through the code, it wants
to be a dataclass. Type the public functions, use `Enum` for a fixed
set of choices, `Decimal` for money, `pathlib.Path` for paths, and
validate at construction so an invalid object cannot exist. Prefer
frozen dataclasses for values that should not change after creation.
Full detail:
[references/typing-and-dataclasses.md](references/typing-and-dataclasses.md).

### Step 4 — Handle errors specifically

Raise specific exceptions with messages that name the value that
failed. Catch narrowly, at the level that can act on the failure.
Never swallow an exception silently, never return `None` or `-1` to
mean "it failed" when the caller cannot tell failure from a real
answer, and never use a bare `except:` that also catches keyboard
interrupts and programming errors. Full detail:
[references/error-handling.md](references/error-handling.md).

### Step 5 — Set up the environment and packaging honestly

One virtual environment per project, dependencies declared in
`pyproject.toml` with versions the project was actually tested
against, and a lock or pinned requirements file when the project
deploys as an application. Secrets come from the environment, never
from committed files. Full detail:
[references/packaging-and-environments.md](references/packaging-and-environments.md).

### Step 6 — Lint, format, and type-check with the project's tools

Run what the project runs — formatter, linter, type checker — and
fix what they report in the code you touched. Do not reformat files
you did not change, and do not silence a warning without a comment
saying why the warning is wrong here. If the project has no tools
configured, say so and propose the smallest setup rather than
imposing one silently.

### Step 7 — Keep everyday performance habits

Use the data structure that matches the access pattern (a set for
membership, a dict for lookup), build strings with `join`, read
files with context managers, and avoid re-computing inside loops
what can be computed once. Do not micro-optimize by feel: if speed
matters, measure with `timeit` or a profiler first, then change the
hot spot. Full detail:
[references/performance-habits.md](references/performance-habits.md).

### Step 8 — Verify and report

- Run the project's tests and report the real result, including the
  count.
- Run the linter, formatter check, and type checker the project
  uses, and report what they said.
- If you added a module, import it fresh and run its example or
  entry point once, so "it works" is observed, not assumed.

Label what you know honestly, and keep the labels separate:

- **Verified fact** — a test result, a command output, a version you
  read from the project files.
- **Observation** — something you saw in the code, not yet proven.
- **Hypothesis** — a suspected cause or benefit, stated as a guess.
- **Recommendation** — what you advise, and why.
- **Unverified assumption** — something taken for granted, such as
  "callers never pass an empty list". Say it out loud.

## Output format

Report the work in this fixed shape, so the reader can check it:

```text
Task: <one sentence — what was written or changed>
Depth: <small / ordinary / high risk, and why, in one sentence>
Evidence:
  - Verified fact: <test result, command output, version read>
  - Observation: <what you saw in the project>
  - Unverified assumption: <what you took for granted, if any>
Change: <modules added or changed, and the shape of the code>
Tests: <command run and real result, or "not run" with the reason>
Checks: <linter / formatter / type checker run and result>
Recommendation: <what to do next, if anything is left>
```

## Worked example

The worked example lives in [examples/](examples/README.md). It was
run for real; the numbers below are from that run.

**Order pricing with dataclasses and Decimal money** —
[examples/orders.py](examples/orders.py) models an order line and an
order as frozen dataclasses. Money is `Decimal`, never `float`. A
discount is an `Enum`, validation happens in `__post_init__`, and an
invalid line raises a specific `PricingError` at construction:

```text
Notebook: 2 x 450.00 = 900.00
Pen: 3 x 120.50 = 361.50
Backpack: 1 x 3850.00 = 3850.00
subtotal: 5111.50
discount (student): -511.15
tax: 736.06
total: 5336.41
rejected: unit price cannot be negative: Broken
```

[examples/test_orders.py](examples/test_orders.py) checks the same
module with the standard library's `unittest`: line totals, discount
before tax, half-up rounding (`0.125` becomes `0.13`, where float
rounding would give `0.12`), rejection of invalid input, and
immutability. Seven tests, all passing.

The report for this example:

```text
Task: Wrote an order-pricing module with typed, immutable data.
Depth: ordinary — other code will import it, so the public surface is typed and tested.
Evidence:
  - Verified fact: python3 orders.py printed total 5336.41; 7 unittest tests passed.
  - Observation: money as float would mis-round the 0.125 case; Decimal with ROUND_HALF_UP does not.
  - Unverified assumption: tax applies after discount; stated in the code and the test.
Change: orders.py — frozen dataclasses, Discount enum, PricingError, computed totals.
Tests: python3 -m unittest test_orders — 7 tests, OK.
Checks: standard library only; no linter configured in the example folder.
Recommendation: none for the example; in a real project, run the project's own checks.
```

## Checklist

Complete every item before reporting done.

- [ ] Step 0 ran: Python version, layout, conventions, dependencies,
  and test setup were read from the project, not assumed.
- [ ] The depth was set to the risk and stated in one sentence.
- [ ] New code follows the project's existing conventions; any
  deliberate departure is named and justified.
- [ ] Importing each new module has no side effects.
- [ ] Data with a fixed shape is a typed object, not a loose dict;
  money is `Decimal`, paths are `Path`, fixed choices are an `Enum`.
- [ ] Invalid input fails at construction or at the boundary, with a
  specific exception naming the bad value.
- [ ] No bare `except:`, no silently swallowed exception, no sentinel
  return value hiding a failure.
- [ ] Dependencies are declared with tested versions; no secret is
  committed; the environment setup is reproducible from the docs.
- [ ] The project's linter, formatter, and type checker were run on
  the changed code and their real output is reported.
- [ ] The test suite was run and the real result, with count, is
  reported. If it could not be run, that is stated instead.
- [ ] Every finding is labelled: verified fact, observation,
  hypothesis, recommendation, or unverified assumption.

## Anti-patterns

- **Mutable default arguments.** `def add(item, items=[])` shares one
  list across every call. Default to `None` and create the list
  inside.
- **Money as float.** `0.1 + 0.2` is not `0.3`, and rounding drift in
  totals is a bug customers find. Use `Decimal` and state the
  rounding mode.
- **Dictionaries as data models.** A dict with fixed keys passed
  through five functions has no validation, no types, and no
  discoverable shape. Make it a dataclass.
- **Catching everything.** A broad `except Exception` around a whole
  block hides programming errors as if they were expected failures.
  Catch the specific exception, where you can act on it.
- **Import-time side effects.** Code that reads config, connects, or
  prints at import time makes the module untestable and slow to load.
- **Adding a dependency for a standard-library job.** Parsing CSV,
  JSON, dates, paths, and arguments are all in the standard library.
  Each dependency is a supply-chain and upgrade cost; spend it where
  it buys something real.
- **Reformatting untouched files.** A change that reformats the whole
  project buries the real diff and breaks blame history. Format what
  you touched.
- **Optimizing by feel.** Rewriting a loop into a comprehension
  because it "should be faster" without measuring adds churn and may
  change nothing. Measure, then change the hot spot.
- **Claiming checks that did not run.** "Tests pass" means the suite
  was executed and its output seen. Anything else is an assumption
  and must be labelled one.

## How to verify before reporting

- Run the test suite and report the real result, including the count.
  If the suite could not be run, say so instead of reporting one.
- Import each new or changed module in a fresh interpreter and run
  its entry point or example once.
- Run the project's formatter check, linter, and type checker on the
  changed files; report what they printed, including warnings you
  chose not to fix and why.
- Re-read the diff. Confirm it contains only the change the task
  needed, in the project's conventions, with no debug prints, no
  commented-out code, and no unrelated reformatting.
- Confirm every number and version in the report came from a run or
  a file you read. Label anything else as an assumption.

## Scope and limitations

This skill covers writing idiomatic Python: layout, typing,
dataclasses, error handling, environments, packaging, linting, and
everyday performance habits. It does not cover:

- Any framework's own conventions. Web, ORM, and async framework
  guidance lives in those projects' documentation; this skill is the
  Python underneath them.
- Choosing between competing libraries or tools. It says how to
  declare and pin what a project uses, not which one a project
  should adopt.
- Performance engineering. Everyday habits are here; measured
  bottlenecks belong to
  [the performance-optimization skill](../performance-optimization/SKILL.md).
- Proving code correct. Type hints and tests reduce whole classes of
  error; neither proves the logic right. The verification steps
  still have to run.

The skill is written for someone who reads the project before writing
into it. It does not replace that judgement, and following it does
not by itself make code correct — the tests and checks still decide.

Back to the [skills list](../../README.md).
