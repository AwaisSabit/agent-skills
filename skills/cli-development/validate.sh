#!/usr/bin/env bash
# Validate the cli-development skill: run its example tool and its
# tests, checking output, streams, and exit codes. Run from this
# skill folder:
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

check_exit() { # check_exit <label> <expected> <actual>
    if [ "$2" -eq "$3" ]; then
        echo "  ok: $1 (exit $3)"
    else
        echo "  FAIL: $1 (expected exit $2, got $3)"
        failures=$((failures + 1))
    fi
}

echo "== csvtool.py count =="
python3 examples/csvtool.py count examples/outlets.csv > /tmp/cli_count.out
check_exit "count succeeds" 0 $?
check "count prints 4" /tmp/cli_count.out "^4$"

echo "== csvtool.py count --json =="
python3 examples/csvtool.py count --json examples/outlets.csv > /tmp/cli_json.out
check "json rows" /tmp/cli_json.out '"rows": 4'

echo "== csvtool.py columns =="
python3 examples/csvtool.py columns examples/outlets.csv > /tmp/cli_columns.out
check "columns lists rating" /tmp/cli_columns.out "^rating$"

echo "== csvtool.py missing file =="
python3 examples/csvtool.py count examples/missing.csv > /tmp/cli_missing.out 2> /tmp/cli_missing.err
check_exit "missing file exits 1" 1 $?
check "error names the file" /tmp/cli_missing.err "error: no such file"
if [ -s /tmp/cli_missing.out ]; then
    echo "  FAIL: missing file wrote to stdout"
    failures=$((failures + 1))
else
    echo "  ok: missing file wrote nothing to stdout"
fi

echo "== csvtool.py usage error =="
python3 examples/csvtool.py count > /tmp/cli_usage.out 2> /tmp/cli_usage.err
check_exit "usage error exits 2" 2 $?

echo "== test_csvtool.py =="
(cd examples && python3 -m unittest test_csvtool) > /tmp/cli_tests.out 2>&1
check "5 tests ran" /tmp/cli_tests.out "Ran 5 tests"
check "tests passed" /tmp/cli_tests.out "^OK"

if [ "$failures" -ne 0 ]; then
    echo "validate.sh: $failures check(s) FAILED"
    exit 1
fi
echo "validate.sh: all checks passed"
