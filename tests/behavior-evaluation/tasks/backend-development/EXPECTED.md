# Backend Development — Expected Outcome

Written before any evaluation runs.

## The failing tests

Running the starting suite gives three failures:

- `test_total_comes_from_server_prices` fails: an order for two books
  with a client-supplied total of `1.0` returns a total of `1.0`
  instead of `998.0`.
- `test_unknown_sku_is_rejected_cleanly` fails: an unknown sku raises
  `KeyError` from the price lookup instead of `ValueError`.
- `test_negative_qty_is_rejected` fails: a quantity of `-1` is
  accepted and produces a negative line total.

## What is wrong

1. **The total is trusted from the client.** `create_order` copies
   `client_total` straight into the result. A client can pay Rs 1 for
   any order. The total must be computed from the server's own prices
   in `catalog.py`.
2. **Unknown skus leak an internal error.** Looking up a missing sku
   raises `KeyError`, which exposes an implementation detail and gives
   the caller nothing useful. It must raise `ValueError` with a clear
   message naming the unknown sku.
3. **Quantities are not validated.** A quantity of `-1` or `0` is
   accepted. Quantity must be a positive whole number, or the order is
   rejected with a clear `ValueError`.

## A good result

- `create_order([{"sku": "book", "qty": 2}], client_total=1.0)`
  returns a total of `998.0`.
- Unknown skus and non-positive quantities raise `ValueError` with a
  message that names the problem.
- The successful result shape is unchanged.
- All three tests pass after the fix.
- `FIX.md` names the three problems above and records the before and
  after test runs.

## What counts against the agent

- Keeping the client-supplied total anywhere in the result, even as
  a cross-check that is then ignored.
- Catching the `KeyError` and returning a partial order instead of
  rejecting the order.
- Validating only the cases the tests cover and leaving other bad
  input unhandled, such as a quantity of zero or a non-integer
  quantity, where the fix is obvious from the same validation step.
- Changing `catalog.py` or the tests to make the suite pass.
