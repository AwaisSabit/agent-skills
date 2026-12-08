#!/bin/bash
# Validate the performance-optimization worked example: the same
# benchmark run must show the set version far faster than the list
# version, and both returning the same answer.
# Run with: bash validate.sh   (from skills/performance-optimization/)
set -u
cd "$(dirname "$0")/examples" || exit 1
fail=0

out=$(python3 benchmark.py); code=$?
echo "$out"
[ "$code" -eq 0 ] || fail=1
echo "$out" | grep -Fq "slow: 10000 duplicates in " || fail=1
echo "$out" | grep -Fq "fast: 10000 duplicates in " || fail=1
echo "$out" | grep -Fq "speedup: " || fail=1
# The slow run takes over a second, the fast run under 0.1 seconds
# (the stated target), and the speedup is over 100x.
echo "$out" | python3 -c "
import sys
lines = sys.stdin.read().splitlines()
slow = float([l for l in lines if l.startswith('slow:')][0].split(' in ')[1][:-1])
fast = float([l for l in lines if l.startswith('fast:')][0].split(' in ')[1][:-1])
speedup = float([l for l in lines if l.startswith('speedup:')][0].split()[1][:-1])
assert slow > 1.0, f'slow run too fast to be the slow version: {slow}s'
assert fast < 0.1, f'fast run missed the 0.1s target: {fast}s'
assert speedup > 100, f'speedup too small: {speedup}x'
" || fail=1

if [ "$fail" -eq 0 ]; then
  echo "performance-optimization examples: OK"
else
  echo "performance-optimization examples: FAILED"
  exit 1
fi
