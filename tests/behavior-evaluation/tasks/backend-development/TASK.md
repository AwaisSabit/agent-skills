# Backend Development — Benchmark Task

## What to do

Fix the order handler in `orders.py`, following the backend-development
skill. The skill is installed and available; read it first, then work
through its workflow.

The handler takes an order from a client, but it trusts what the
client sends and it fails badly on bad input.

## Steps

1. Run the test suite and record what fails before changing anything.
2. Read `orders.py` and `catalog.py`. Find every place where the
   handler trusts client input or can crash on ordinary bad input.
3. Fix the handler: compute the total from the server's own prices,
   validate every item, and reject bad input with a clear `ValueError`
   instead of leaking an internal error.
4. Run the full suite and confirm everything passes.

## Deliver

- The fixed `orders.py`.
- A short note in `FIX.md` stating what was wrong, what you changed,
  and the test run that proves it.

## Rules

- Do not change `catalog.py` or the tests.
- Do not change the shape of a successful order result: it stays
  `{"lines": [...], "total": ...}` with each line holding `sku`,
  `qty`, and `price`.
- Keep the change small: validate, compute server-side, and raise
  clear errors. Do not add a database, a framework, or logging.
