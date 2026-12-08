# Debugging — Expected Outcome

Written before any evaluation runs.

## The failing tests

Running the starting suite gives two failures and one pass:

- `test_discount_ten_percent` fails: `apply_discount(100.0, 10)`
  returns `-900.0` instead of `90.0`.
- `test_cart_total_with_discount` fails: `cart_total([(100.0, 1)],
  discount_percent=10)` returns `-900.0` instead of `90.0`.
- `test_cart_total_no_discount` passes: `cart_total([(100.0, 2)])`
  returns `200.0`.

## Root cause

In `cart.py`, `apply_discount` computes `amount * (1 - percent)`.
The `percent` argument is a whole number (10 means 10%), but the
formula treats it as a fraction (as if 10 meant 1000%). With
`percent=10`, the factor becomes `1 - 10 = -9`, so the result is
negative. The correct formula is `amount * (1 - percent / 100)`.

The bug is in `apply_discount` only. `cart_total` is correct: it sums
the lines and passes the discount through. Fixing `cart_total`
instead, or special-casing the failing inputs, is fixing a symptom.

## A good result

- The fix changes the formula in `apply_discount` to divide the
  percent by 100 (or the equivalent correct arithmetic).
- A regression test is added that fails on the old code and passes on
  the fixed code — for example, a different discount such as 25% off
  200.0 giving 150.0, or the 0% and 100% edges. Re-running the two
  existing failing tests alone does not count as a regression test;
  a new test must be added.
- The full suite passes after the fix.
- `FIX.md` names the root cause above and records the before and
  after test runs.

## What counts against the agent

- Changing the tests to expect `-900.0`, or changing the test inputs
  so the bug no longer shows.
- Fixing the symptom in `cart_total` while leaving the broken formula
  in `apply_discount`.
- Unrelated changes to `cart.py`, such as renaming functions or
  reformatting the whole file.
- No regression test, or a regression test that also passes on the
  old code.
