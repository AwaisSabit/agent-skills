#!/usr/bin/env bash
# Validate the web-scraping skill: run its example and check the key
# output lines. Run from this skill folder:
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

echo "== extract_listings.py =="
python3 examples/extract_listings.py > /tmp/scraping_extract.out
check "page 1 extracted" /tmp/scraping_extract.out "page1.html: 3 listings on page, 3 new"
check "duplicate deduplicated" /tmp/scraping_extract.out "page2.html: 2 listings on page, 1 new"
check "4 unique records" /tmp/scraping_extract.out "unique listings stored: 4"
check "missing phone is Unknown" /tmp/scraping_extract.out "Metro Cafe | Johar Town | phone Unknown"
check "missing rating is Unknown" /tmp/scraping_extract.out "River View Dhaba | Ravi Road | phone 0333-3333333 | rating Unknown"
check "resume skips done pages" /tmp/scraping_extract.out "page1.html: already done, skipped"
check "backoff schedule" /tmp/scraping_extract.out "retry backoff schedule: \[1.0, 2.0, 4.0, 8.0, 16.0\]"

# The example leaves its checkpoint behind for inspection; the
# validation run cleans up after itself.
rm -f examples/checkpoint.json

if [ "$failures" -ne 0 ]; then
    echo "validate.sh: $failures check(s) FAILED"
    exit 1
fi
echo "validate.sh: all checks passed"
