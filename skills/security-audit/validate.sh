#!/bin/bash
# Validate the security-audit worked examples.
# Run with: bash validate.sh   (from skills/security-audit/)
set -u
cd "$(dirname "$0")/examples" || exit 1
fail=0

# 1. The audit script finds exactly the two planted issues.
out=$(python3 audit_sample.py sample_vulnerable.py); code=$?
echo "$out"
echo "$out" | grep -Fqx "sample_vulnerable.py:7: hardcoded secret assigned to ADMIN_PASSWORD (value not shown)" || fail=1
echo "$out" | grep -Fqx "sample_vulnerable.py:17: query built by joining strings instead of parameters" || fail=1
echo "$out" | grep -Fqx "findings: 2" || fail=1
[ "$code" -eq 1 ] || fail=1
# The audit output must never print the secret value itself.
if echo "$out" | grep -Fq "bakery-admin-123"; then fail=1; fi

# 2. The same script finds nothing in a clean file.
out=$(python3 audit_sample.py backend_handler.py); code=$?
echo "$out"
echo "$out" | grep -Fqx "findings: 0" || fail=1
[ "$code" -eq 0 ] || fail=1

# 3. The injection is confirmed by running it, not only by reading.
out=$(python3 confirm_injection.py); code=$?
echo "$out"
echo "$out" | grep -Fqx "normal lookup: [('Ali', 'ali@example.com')]" || fail=1
echo "$out" | grep -Fqx "injection lookup: [('Ali', 'ali@example.com')]" || fail=1
echo "$out" | grep -Fqx "safe lookup with the same input: []" || fail=1
[ "$code" -eq 0 ] || fail=1

if [ "$fail" -eq 0 ]; then
  echo "security-audit examples: OK"
else
  echo "security-audit examples: FAILED"
  exit 1
fi
