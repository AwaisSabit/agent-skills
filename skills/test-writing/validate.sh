#!/usr/bin/env bash
# Validate the test-writing skill's worked examples.
# Run from the skill folder: bash validate.sh
set -euo pipefail
cd "$(dirname "$0")"

VENV_PY=~/workspace/30-day-plan/namaz-times-flask/.venv/bin/python
fail=0

# Unit tests: 12 passed.
out=$("$VENV_PY" -m pytest -q examples/test_price.py 2>&1) || { echo "FAIL: test_price.py exited non-zero"; echo "$out"; fail=1; }
echo "$out" | grep -q "12 passed" || { echo "FAIL: expected '12 passed' from test_price.py"; echo "$out"; fail=1; }

# Property tests: 1012 passed.
out=$("$VENV_PY" -m pytest -q examples/test_price_properties.py 2>&1) || { echo "FAIL: test_price_properties.py exited non-zero"; echo "$out"; fail=1; }
echo "$out" | grep -q "1012 passed" || { echo "FAIL: expected '1012 passed' from test_price_properties.py"; echo "$out"; fail=1; }

# Deliberate-break check: with the divisor changed from 100 to 10 in a
# copy of price.py, both suites must fail — and fail by the expected counts.
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp examples/price.py examples/test_price.py examples/test_price_properties.py "$tmp/"
sed -i 's/divmod(cents, 100)/divmod(cents, 10)/' "$tmp/price.py"

out=$(cd "$tmp" && "$VENV_PY" -m pytest -q test_price.py 2>&1) || true
echo "$out" | grep -q "5 failed, 7 passed" || { echo "FAIL: broken unit run did not give '5 failed, 7 passed'"; echo "$out"; fail=1; }

out=$(cd "$tmp" && "$VENV_PY" -m pytest -q test_price_properties.py 2>&1) || true
echo "$out" | grep -q "504 failed, 508 passed" || { echo "FAIL: broken property run did not give '504 failed, 508 passed'"; echo "$out"; fail=1; }

if [ "$fail" -ne 0 ]; then
  echo "test-writing validation FAILED"
  exit 1
fi
echo "test-writing validation passed: all worked examples produce their expected output."
