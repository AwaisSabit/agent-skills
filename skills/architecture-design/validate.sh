#!/usr/bin/env bash
# Validate the architecture-design worked example.
# Run from this skill folder: bash validate.sh
# Exits non-zero if any example check fails.
set -euo pipefail
cd "$(dirname "$0")/examples"

out=$(python3 arch_tradeoff.py)
echo "$out"
echo "$out" | grep -q "microservices cost 4x the hosting"
echo "$out" | grep -q "5x the weekly ops time"

echo "architecture-design examples: OK"
