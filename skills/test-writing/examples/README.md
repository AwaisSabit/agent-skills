# Test-writing examples

Runnable versions of the worked examples in SKILL.md. Run the tests from this folder with the project's pytest:

```text
~/workspace/30-day-plan/namaz-times-flask/.venv/bin/python -m pytest -q test_price.py
12 passed in 0.02s
```

- `price.py` — `format_price(cents)`: formats an integer number of cents as a price string, e.g. `12345 -> 'Rs 123.45'`, `0 -> 'Rs 0.00'`. Rejects booleans and non-integers with `TypeError`, negatives with `ValueError`.
- `test_price.py` — 12 unit tests: happy path, boundaries (0, 1, 99, 100), a very large value, `None`, bool, negative, float, and the same input twice. Expected: `12 passed`.
- `test_price_properties.py` — property-based tests for the round-trip invariant (formatting a price and parsing it back gives the original cents) and the two-decimal-places invariant, over 506 inputs (6 boundary values plus 500 generated with a fixed seed). Expected: `1012 passed`.
- Deliberate-break check: change `divmod(cents, 100)` to `divmod(cents, 10)` in a copy of `price.py` and the unit tests give `5 failed, 7 passed` and the property tests give `504 failed, 508 passed`. Restore the divisor and both suites go green again.
