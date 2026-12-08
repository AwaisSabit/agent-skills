#!/usr/bin/env bash
# Validate the git-release-management skill: run its example and check
# the key output lines. Run from this skill folder:
#   bash validate.sh
# Exits non-zero if the example does not produce its expected output.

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

echo "== make_release.sh =="
if bash examples/make_release.sh > /tmp/git_rel.out 2>&1; then
    echo "  ok: make_release.sh exits 0"
else
    echo "  FAIL: make_release.sh exits non-zero"
    failures=$((failures + 1))
fi
check "release tagged" /tmp/git_rel.out "tag: v1.0.0"
check "tag points at release commit" /tmp/git_rel.out "tag v1.0.0 points at release commit: yes"
check "greet test passes on the tagged commit" /tmp/git_rel.out "greet test on the tagged commit: PASS"
check "bad commit reverted" /tmp/git_rel.out 'Revert "Simplify the greeting"'
check "tag still points at release commit after revert" /tmp/git_rel.out "tag v1.0.0 still points at release commit: yes"
check "greet test passes after the revert" /tmp/git_rel.out "greet test after the revert: PASS"
check "app.py restored to the good version" /tmp/git_rel.out "return f'Hello, {name}'"

if [ "$failures" -ne 0 ]; then
    echo "validate.sh: $failures check(s) FAILED"
    exit 1
fi
echo "validate.sh: all checks passed"
