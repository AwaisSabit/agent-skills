#!/usr/bin/env bash
# Validate the frontend-development worked example.
# Run from this skill folder: bash validate.sh
# Exits non-zero if any example check fails.
set -euo pipefail
cd "$(dirname "$0")/examples"

out=$(python3 check_form.py)
echo "$out"
echo "$out" | grep -q "checks passed: 9/9"

out=$(/usr/bin/node check_signin.js)
echo "$out"
echo "$out" | grep -q "checks passed: 14/14"

echo "frontend-development examples: OK"
