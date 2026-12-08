#!/usr/bin/env bash
# Validate the database-optimization skill: run its examples and check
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

echo "== orders_index_demo.py =="
python3 examples/orders_index_demo.py > /tmp/db_opt_orders.out
check "plan before index is a scan" /tmp/db_opt_orders.out "SCAN orders"
check "plan after index is a search" /tmp/db_opt_orders.out "SEARCH orders USING INDEX idx_orders_customer_status"
check "26 rows returned" /tmp/db_opt_orders.out "rows returned: 26"

echo "== library.py / measure.py (before and after) =="
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
cp examples/measure.py examples/library_before.py "$work/"
cp "$work/library_before.py" "$work/library.py"
(cd "$work" && python3 measure.py) > /tmp/db_opt_before.out
check "before: 1001 queries" /tmp/db_opt_before.out "1000 books, 1001 queries"
check "before: plan is a scan" /tmp/db_opt_before.out "SCAN books"
cp examples/library.py "$work/library.py"
rm -f "$work/library.db"
(cd "$work" && python3 measure.py) > /tmp/db_opt_after.out
check "after: 1 query" /tmp/db_opt_after.out "1000 books, 1 queries"
check "after: plan uses the index" /tmp/db_opt_after.out "SEARCH books USING INDEX idx_books_author_id"

if [ "$failures" -ne 0 ]; then
    echo "validate.sh: $failures check(s) FAILED"
    exit 1
fi
echo "validate.sh: all checks passed"
