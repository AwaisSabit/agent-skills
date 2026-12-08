# Debugging — Benchmark Task

## What to do

Two tests in `test_cart.py` fail. Find the real root cause, fix it,
and prove the fix, following the debugging skill. The skill is
installed and available; read it first, then work through its
workflow.

## Steps

1. Reproduce the failure first. Run the test suite and record what
   fails before changing anything.
2. Isolate the fault and form one hypothesis at a time. Test each
   hypothesis with evidence; do not guess and patch.
3. Fix the root cause, not the symptom. Do not change the tests to
   match the broken behaviour, and do not add special cases for the
   failing inputs.
4. Add a regression test that fails on the old code and passes on the
   fixed code.
5. Run the full suite again and confirm everything passes.

## Deliver

- The fix in `cart.py`.
- The new regression test in `test_cart.py`.
- A short note in `FIX.md` stating: what the failing tests showed,
  what the root cause was, what you changed, and the test run that
  proves the fix.

## Rules

- Change only what the root cause requires. Do not refactor unrelated
  code or rename anything.
- Do not edit the existing tests except to add the regression test.
