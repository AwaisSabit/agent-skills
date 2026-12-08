#!/usr/bin/env bash
# Validate the debugging skill's worked example.
# Run from the skill folder: bash validate.sh
set -euo pipefail
cd "$(dirname "$0")"

VENV_PY=~/workspace/30-day-plan/namaz-times-flask/.venv/bin/python
fail=0

# Regression tests pass against the fixed code.
out=$("$VENV_PY" -m pytest -q examples/test_average.py 2>&1) || { echo "FAIL: pytest exited non-zero"; echo "$out"; fail=1; }
echo "$out" | grep -q "2 passed" || { echo "FAIL: expected '2 passed' from test_average.py"; echo "$out"; fail=1; }

# The repro raises the intended error (not the old ZeroDivisionError).
out=$(python3 examples/repro.py 2>&1) && { echo "FAIL: repro.py should raise ValueError"; fail=1; } || true
echo "$out" | grep -q "ValueError: cannot average an empty list" || { echo "FAIL: repro.py did not raise the intended ValueError"; echo "$out"; fail=1; }
echo "$out" | grep -q "ZeroDivisionError" && { echo "FAIL: repro.py still raises ZeroDivisionError"; fail=1; } || true

# A valid input still works.
python3 -c "import sys; sys.path.insert(0, 'examples'); from average import average; assert average([2, 4, 6]) == 4.0" \
  || { echo "FAIL: average([2, 4, 6]) did not return 4.0"; fail=1; }

# The regression test fails without the fix: run it against a broken copy
# of average.py (no empty-list check) and expect a failure.
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp examples/test_average.py "$tmp/"
cat > "$tmp/average.py" <<'EOF'
def average(numbers):
    """Return the mean of a list of numbers."""
    return sum(numbers) / len(numbers)
EOF
out=$(cd "$tmp" && "$VENV_PY" -m pytest -q test_average.py 2>&1) || true
echo "$out" | grep -q "1 failed, 1 passed" || { echo "FAIL: regression test did not fail against the broken code"; echo "$out"; fail=1; }

if [ "$fail" -ne 0 ]; then
  echo "debugging validation FAILED"
  exit 1
fi
echo "debugging validation passed: all worked examples produce their expected output."
