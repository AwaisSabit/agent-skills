#!/usr/bin/env bash
# Validate the documentation skill: run its examples and check the
# key output lines. Run from this skill folder:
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

expect_fail() { # expect_fail <label> <command...>
    local label="$1"; shift
    if "$@" > /tmp/doc_check.out 2>&1; then
        echo "  FAIL: $label (expected failure, got success)"
        failures=$((failures + 1))
    else
        echo "  ok: $label"
    fi
}

echo "== doc_check.py on a good doc =="
python3 examples/doc_check.py examples/good_doc.md > /tmp/doc_good.out
check "good doc passes" /tmp/doc_good.out "good_doc.md: OK"

echo "== doc_check.py on a bad doc =="
expect_fail "bad doc fails" python3 examples/doc_check.py examples/bad_doc.md
check "bad doc reports the unparsable sample" /tmp/doc_check.out "code sample does not parse"
check "bad doc reports the broken link" /tmp/doc_check.out "broken link: MISSING.md"

echo "== doc_check.py on the fixed sample project =="
python3 examples/doc_check.py examples/sample-project/README.md > /tmp/doc_sample.out
check "fixed README passes" /tmp/doc_sample.out "README.md: OK"
python3 examples/doc_check.py examples/sample-project/docs/guide.md > /tmp/doc_guide.out
check "guide passes" /tmp/doc_guide.out "guide.md: OK"

echo "== the sample project's own commands =="
# PYTHONDONTWRITEBYTECODE keeps the runs from leaving __pycache__
# files inside the skill folder.
(cd examples/sample-project && PYTHONDONTWRITEBYTECODE=1 python3 -m sampleproj) > /tmp/doc_run.out
check "python -m sampleproj prints the greeting" /tmp/doc_run.out "Hello from sampleproj"
(cd examples/sample-project && PYTHONDONTWRITEBYTECODE=1 python3 -c "from sampleproj import greet; print(greet('Ali'))") > /tmp/doc_greet.out
check "greet sample prints Hello, Ali!" /tmp/doc_greet.out "Hello, Ali!"

if [ "$failures" -ne 0 ]; then
    echo "validate.sh: $failures check(s) FAILED"
    exit 1
fi
echo "validate.sh: all checks passed"
