#!/bin/bash
# Validate the refactoring worked example: the same suite passes
# before and after, and both versions agree on sampled inputs.
# Run with: bash validate.sh   (from skills/refactoring/)
set -u
cd "$(dirname "$0")/examples" || exit 1
PY=~/workspace/30-day-plan/namaz-times-flask/.venv/bin/python
fail=0

# 1. Before: the smelly version passes all 8 tests.
out=$("$PY" -m pytest test_invoice.py -q 2>&1); code=$?
echo "$out"
echo "$out" | grep -Fq "8 passed" || fail=1
[ "$code" -eq 0 ] || fail=1

# 2. After: the refactored version passes the same 8 tests, unchanged.
TMP=$(mktemp -d)
cp test_invoice.py invoice_refactored.py "$TMP/"
cp invoice_refactored.py "$TMP/invoice.py"
out=$(cd "$TMP" && "$PY" -m pytest test_invoice.py -q 2>&1); code=$?
echo "$out"
echo "$out" | grep -Fq "8 passed" || fail=1
[ "$code" -eq 0 ] || fail=1
rm -rf "$TMP"

# 3. Both versions agree on the same seven inputs.
out=$(python3 check_agreement.py); code=$?
echo "$out"
echo "$out" | grep -Fqx "smelly and refactored agree on all sampled inputs" || fail=1
[ "$code" -eq 0 ] || fail=1

if [ "$fail" -eq 0 ]; then
  echo "refactoring examples: OK"
else
  echo "refactoring examples: FAILED"
  exit 1
fi
