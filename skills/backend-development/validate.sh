#!/usr/bin/env bash
# Validate the backend-development worked example.
# Run from this skill folder: bash validate.sh
# Exits non-zero if any example check fails.
set -euo pipefail
cd "$(dirname "$0")/examples"

PY="$HOME/workspace/30-day-plan/namaz-times-flask/.venv/bin/python"
out=$("$PY" -m pytest test_backend_handler.py -q)
echo "$out"
echo "$out" | grep -q "6 passed"

echo "backend-development examples: OK"
