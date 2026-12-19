#!/usr/bin/env bash
# Validate the machine-learning skill: run its examples and check
# the key output lines. Run from this skill folder:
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

echo "== leakage_demo.py =="
python3 examples/leakage_demo.py > /tmp/ml_leakage.out
check "baseline accuracy" /tmp/ml_leakage.out "baseline (always predict False): 0.785"
check "honest feature accuracy" /tmp/ml_leakage.out "honest feature (support_tickets >= 3): 0.792"
check "leaky feature is perfect" /tmp/ml_leakage.out "leaky feature (account_closed): 1.000"

echo "== baseline_demo.py =="
python3 examples/baseline_demo.py > /tmp/ml_baseline.out
check "median baseline" /tmp/ml_baseline.out "baseline: median price: MAE 164.5 lakh, R2 -0.094"
check "per-marla rule" /tmp/ml_baseline.out "baseline: median price per marla: MAE 42.0 lakh, R2 0.910"
check "linear model" /tmp/ml_baseline.out "model: linear regression: MAE 41.8 lakh, R2 0.911"

if [ "$failures" -ne 0 ]; then
    echo "validate.sh: $failures check(s) FAILED"
    exit 1
fi
echo "validate.sh: all checks passed"
