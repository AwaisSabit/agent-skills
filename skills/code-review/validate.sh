#!/usr/bin/env bash
# Validate the code-review skill's worked examples.
# Run from the skill folder: bash validate.sh
set -euo pipefail
cd "$(dirname "$0")"

fail=0

# Example 1 — buggy version: the second call sees the first call's items.
out=$(python3 examples/mutable_default_buggy.py)
echo "$out" | grep -Fxq "['apple']" || { echo "FAIL: buggy run missing ['apple']"; fail=1; }
echo "$out" | grep -Fxq "['apple', 'banana']" || { echo "FAIL: buggy run missing ['apple', 'banana']"; fail=1; }

# Example 1 — fixed version: a fresh basket on every call.
out=$(python3 examples/mutable_default_fixed.py)
echo "$out" | grep -Fxq "['apple']" || { echo "FAIL: fixed run missing ['apple']"; fail=1; }
echo "$out" | grep -Fxq "['banana']" || { echo "FAIL: fixed run missing ['banana']"; fail=1; }

# Example 2 — N+1: 3 queries for two orders, 2 after the fix.
out=$(python3 examples/nplus1.py)
echo "$out" | grep -Fxq "['Ali', 'Sara']" || { echo "FAIL: nplus1 run missing names"; fail=1; }
echo "$out" | grep -Fxq "queries run: 3" || { echo "FAIL: nplus1 run missing 'queries run: 3'"; fail=1; }

out=$(python3 examples/nplus1_fixed.py)
echo "$out" | grep -Fxq "['Ali', 'Sara']" || { echo "FAIL: nplus1_fixed run missing names"; fail=1; }
echo "$out" | grep -Fxq "queries run: 2" || { echo "FAIL: nplus1_fixed run missing 'queries run: 2'"; fail=1; }

if [ "$fail" -ne 0 ]; then
  echo "code-review validation FAILED"
  exit 1
fi
echo "code-review validation passed: all worked examples produce their expected output."
