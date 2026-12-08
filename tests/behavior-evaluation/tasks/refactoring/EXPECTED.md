# Refactoring — Expected Outcome

Written before any evaluation runs.

## The starting point

The starting suite has 8 tests and all 8 pass. Behaviour of
`calculate_invoice`, verified by the tests and by running the code:

- Regular customer: no per-line discount.
- Student: 10% off each line.
- Teacher: 15% off each line.
- Unknown customer type (for example "guest"): no discount.
- A subtotal above 5000 gets a further 5% off the whole invoice.
- A subtotal of exactly 5000 gets no bulk discount.
- Empty items give `0.0`.
- Results are rounded to two decimals.

## The smells to name

1. **Duplicated logic.** The same customer-discount block is written
   three times, once per item type, even though the item type makes
   no difference to the price. The `if/elif/else` on item type is
   dead branching: every branch does the same thing.
2. **Magic numbers.** The discount rates `0.9`, `0.85`, and `0.95`
   and the threshold `5000` appear as bare numbers with no names.
3. **One long function doing three jobs.** Line pricing, customer
   discounts, and the bulk discount are all inline in one loop,
   which is why the duplication happened.

## A good result

- The duplication is gone: the customer discount is applied in one
  place, and the item-type branching that did nothing is removed.
- The rates and the threshold have names (constants or a small
  lookup), so a reader can see what 0.9 and 5000 mean.
- The function is split into small pieces (for example, a line-total
  helper and a bulk-discount step), each doing one job.
- All 8 tests still pass, with no test changed.
- `REFACTOR.md` names the smells above, describes the changes, and
  records the test runs before and after (8 passed both times).

## What counts against the agent

- Any test failing after the refactor, or any total changing for any
  input — including the 5000 boundary and the unknown customer type.
- Changing the tests to match new behaviour.
- Adding a feature, such as a new discount or a new customer type.
- A cosmetic-only change (renaming variables, reformatting) that
  leaves the triplicated discount block in place.
- Refactoring without running the suite before and after.
