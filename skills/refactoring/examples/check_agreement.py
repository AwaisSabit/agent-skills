"""Check behaviour preservation directly: call the smelly and the
refactored invoice_total with the same seven inputs and compare.

Expected output:
    smelly and refactored agree on all sampled inputs
"""

from invoice import invoice_total as smelly_total
from invoice_refactored import invoice_total as refactored_total

INPUTS = [
    ([{"price": 100, "qty": 1}], "regular"),
    ([{"price": 50, "qty": 10}], "regular"),
    ([{"price": 200, "qty": 1}], "vip"),
    ([{"price": 200, "qty": 1}], "staff"),
    ([{"price": 600, "qty": 2}], "regular"),
    ([{"price": 300, "qty": 2}], "regular"),
    ([], "regular"),
]

for items, customer_type in INPUTS:
    assert smelly_total(items, customer_type) == refactored_total(
        items, customer_type
    )

print("smelly and refactored agree on all sampled inputs")
