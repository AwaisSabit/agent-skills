#!/usr/bin/env bash
# Validate the python-development skill: run its examples and check
# the key output lines. Run from this skill folder:
#   bash validate.sh
# Exits non-zero if any example does not produce its expected output.

set -u
cd "$(dirname "$0")"

failures=0

check() { # check <label> <file-with-output> <pattern>
    if grep -q "$3" "$2"; then
        echo "  ok: $1"
    else
        echo "  FAIL: $1 (missing '$3')"
        failures=$((failures + 1))
    fi
}

echo "== orders.py =="
python3 examples/orders.py > /tmp/py_dev_orders.out
check "subtotal" /tmp/py_dev_orders.out "subtotal: 5111.50"
check "discount before tax" /tmp/py_dev_orders.out "discount (student): -511.15"
check "total" /tmp/py_dev_orders.out "total: 5336.41"
check "invalid line rejected" /tmp/py_dev_orders.out "rejected: unit price cannot be negative: Broken"

echo "== test_orders.py =="
(cd examples && python3 -m unittest test_orders) > /tmp/py_dev_tests.out 2>&1
check "7 tests ran" /tmp/py_dev_tests.out "Ran 7 tests"
check "tests passed" /tmp/py_dev_tests.out "^OK"

if [ "$failures" -ne 0 ]; then
    echo "validate.sh: $failures check(s) FAILED"
    exit 1
fi
echo "validate.sh: all checks passed"
