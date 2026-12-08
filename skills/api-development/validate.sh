#!/usr/bin/env bash
# Validate the api-development worked example.
# Run from this skill folder: bash validate.sh
# Exits non-zero if any example check fails.
set -euo pipefail
cd "$(dirname "$0")/examples"

PY="$HOME/workspace/30-day-plan/namaz-times-flask/.venv/bin/python"
out=$("$PY" -m pytest test_api.py -q)
echo "$out"
echo "$out" | grep -q "8 passed"

echo "api-development examples: OK"
