#!/bin/bash
# Validate the devops-deployment worked example in its three states:
# right version, wrong version, stopped service.
# Run with: bash validate.sh   (from skills/devops-deployment/)
set -u
cd "$(dirname "$0")/examples" || exit 1
fail=0
SRV=""

cleanup() {
  if [ -n "$SRV" ]; then kill "$SRV" 2>/dev/null; wait "$SRV" 2>/dev/null; SRV=""; fi
}
trap cleanup EXIT

# Clear any scratch server left behind by an earlier run.
pkill -f "python3 server.py" 2>/dev/null; sleep 0.5

# 1. Right version: server reports 1.4.2, every check passes.
python3 server.py 1.4.2 & SRV=$!
sleep 1
out=$(python3 verify_release.py release.json); code=$?
echo "$out"
cleanup
echo "$out" | grep -Fq "4/4 checks passed" || fail=1
echo "$out" | grep -Fq "[PASS] live version matches release — live=1.4.2, expected=1.4.2" || fail=1
[ "$code" -eq 0 ] || fail=1

# 2. Wrong version: server reports 9.9.9, the version check fails.
python3 server.py 9.9.9 & SRV=$!
sleep 1
out=$(python3 verify_release.py release.json); code=$?
echo "$out"
cleanup
echo "$out" | grep -Fq "3/4 checks passed" || fail=1
echo "$out" | grep -Fq "[FAIL] live version matches release — live=9.9.9, expected=1.4.2" || fail=1
[ "$code" -eq 1 ] || fail=1

# 3. Stopped service: the health and version checks fail.
out=$(python3 verify_release.py release.json); code=$?
echo "$out"
echo "$out" | grep -Fq "2/4 checks passed" || fail=1
echo "$out" | grep -Fq "[FAIL] health endpoint returns ok" || fail=1
[ "$code" -eq 1 ] || fail=1

if [ "$fail" -eq 0 ]; then
  echo "devops-deployment examples: OK"
else
  echo "devops-deployment examples: FAILED"
  exit 1
fi
