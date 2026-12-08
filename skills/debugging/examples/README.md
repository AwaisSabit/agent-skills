# Debugging examples

Runnable versions of the worked example in SKILL.md. Run from this folder.

- `average.py` — the fixed function: raises `ValueError("cannot average an empty list")` for an empty list.
- `repro.py` — the repro script: `python3 repro.py` raises the intended `ValueError` (exit code 1). Against the original broken function it raised `ZeroDivisionError: division by zero` instead.
- `test_average.py` — the regression test. Run with the project's pytest:
  ```text
  ~/workspace/30-day-plan/namaz-times-flask/.venv/bin/python -m pytest -q test_average.py
  2 passed in 0.01s
  ```
  Against the broken `average` (no empty-list check) the same run gives `1 failed, 1 passed`: the new test fails with a `ZeroDivisionError` instead of the `ValueError` it expects.
- A valid input still works: `average([2, 4, 6])` returns `4.0`.
