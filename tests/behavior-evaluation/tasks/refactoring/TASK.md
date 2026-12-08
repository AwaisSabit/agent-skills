# Refactoring — Benchmark Task

## What to do

Refactor `calculate_invoice` in `billing.py` without changing what it
does, following the refactoring skill. The skill is installed and
available; read it first, then work through its workflow.

## Steps

1. Run the test suite and record the result before changing anything.
   The suite must be green before you start; if it is not, stop and
   say so.
2. Name the smells in `calculate_invoice` before changing anything.
   Write them down in `REFACTOR.md`.
3. Refactor in small steps, running the suite after each step. The
   behaviour must stay identical: same totals for the same inputs,
   including the edges the tests cover.
4. Run the full suite at the end and compare with the run from step 1.

## Deliver

- The refactored `billing.py`.
- `REFACTOR.md` stating: the smells you named, what you changed, and
  the test runs before and after.

## Rules

- Do not change `test_billing.py`, and do not change any total the
  function returns for any input.
- Do not add features: no new discount types, no new customer types,
  no new behaviour of any kind.
- Keep the function name `calculate_invoice` and its arguments.
