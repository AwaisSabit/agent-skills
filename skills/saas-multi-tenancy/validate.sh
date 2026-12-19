#!/usr/bin/env bash
# Validate the saas-multi-tenancy skill: run its example and its
# tests, checking the key output lines. Run from this skill folder:
#   bash validate.sh
# Exits non-zero if any check fails.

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

echo "== tenancy.py =="
python3 examples/tenancy.py > /tmp/tenancy.out
check "branch created" /tmp/tenancy.out "created: branch-1 for City Bakery"
check "cross-tenant fetch is not found" /tmp/tenancy.out "cafe fetching bakery branch by id: not found"
check "plan limit refused" /tmp/tenancy.out "second branch refused: starter plan allows 1 branch(es)"
check "growth plan has room" /tmp/tenancy.out "cafe branches now: 2"
check "refusal audited" /tmp/tenancy.out "tenant-a owner@city-bakery create_branch: refused"

echo "== test_tenancy.py =="
(cd examples && python3 -m unittest test_tenancy) > /tmp/tenancy_tests.out 2>&1
check "6 tests ran" /tmp/tenancy_tests.out "Ran 6 tests"
check "tests passed" /tmp/tenancy_tests.out "^OK"

if [ "$failures" -ne 0 ]; then
    echo "validate.sh: $failures check(s) FAILED"
    exit 1
fi
echo "validate.sh: all checks passed"
