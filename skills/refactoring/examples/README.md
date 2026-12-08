# Refactoring — Worked Example

## Files

- `invoice.py` — the smelly version: one long function doing four
  jobs (line totals, a bulk discount, a customer discount, and an
  order credit), with magic numbers and duplicated discount logic.
- `invoice_refactored.py` — the refactored version: named constants,
  one job per function (`line_total`, `apply_customer_discount`,
  `apply_order_credit`), the same arithmetic in the same order, and
  the same `invoice_total` entry point.
- `test_invoice.py` — the suite that pins the behaviour before any
  change: eight tests (single item, bulk quantity, vip, staff, over
  1000, over 500, empty invoice, bulk and vip combined). The file
  does not change between the before and after runs.
- `check_agreement.py` — calls the smelly and refactored versions
  with the same seven inputs and compares the results.

## Expected output

Before refactoring, against `invoice.py`:

```text
$ python -m pytest -q test_invoice.py
........                                                                 [100%]
8 passed in 0.02s
```

After refactoring, same test file, unchanged, against
`invoice_refactored.py`:

```text
$ python -m pytest -q test_invoice.py
........                                                                 [100%]
8 passed in 0.01s
```

The times above are from the run quoted in SKILL.md (pytest 9.2.0,
Python 3.12.3). Timings vary between runs and machines; the check
that matters is the count: 8 passed before, 8 passed after. A
verification run on this machine gave 8 passed in 0.07s before and
8 passed in 0.04s after.

```text
$ python3 check_agreement.py
smelly and refactored agree on all sampled inputs
```

Run `bash ../validate.sh` from this skill's folder to check all of
this at once. It runs pytest with
`~/workspace/30-day-plan/namaz-times-flask/.venv/bin/python -m pytest`.
