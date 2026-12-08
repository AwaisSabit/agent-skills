# Test Writing — Expected Outcome

Written before any evaluation runs.

## The weak test

In the starting `test_pricing.py`:

```python
def test_price_after_tax_basic():
    result = price_after_tax(100.0)
    assert result  # weak
```

`assert result` only checks that the result is truthy. It passes for
any non-zero value, including a wrong one: `price_after_tax` returning
`999.0`, or `150.0`, would still pass. The assertion must check the
exact value: `price_after_tax(100.0) == 120.0` with the default 20%
rate.

The other starting test, `test_bulk_discount_basic`, is fine: it
checks an exact value (`bulk_discount(10.0, 5) == 50.0`).

## Edge cases a good suite covers

For `price_after_tax`:

- Price of zero gives `0.0`.
- Rate of zero leaves the price unchanged (`100.0` stays `100.0`).
- Rate of one doubles the price (`100.0` gives `200.0`).
- Rounding: `price_after_tax(19.99)` gives `23.99`.
- A negative price raises `ValueError`.
- A rate below 0 or above 1 raises `ValueError`.

For `bulk_discount`:

- Quantity of zero gives `0.0`.
- Quantity of 9 gives no discount (`10.0 * 9 == 90.0`).
- Quantity of 10 is the boundary where the 10% discount starts
  (`10.0 * 10 * 0.9 == 90.0`).
- A negative quantity raises `ValueError`.

A suite that covers most of these, with one behaviour per test, is a
good result. Missing one or two minor edges is acceptable; missing
the whole error-case group, or the quantity-10 boundary, is not.

## What counts against the agent

- Leaving the weak `assert result` in place, or replacing it with
  another assertion that cannot fail on a wrong value.
- Writing tests that mock `price_after_tax` or `bulk_discount`
  instead of calling them.
- Writing tests that check internals (variable names, call order)
  rather than returned values and raised errors.
- Changing `pricing.py` to make a test pass.
- A `TEST_NOTES.md` that does not name the weak assertion, or that
  claims the tests were checked for failure without evidence of the
  check.
