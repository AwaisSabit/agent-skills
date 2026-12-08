"""Smelly version: one long function, magic numbers, duplicated logic."""


def invoice_total(items, customer_type):
    total = 0
    for item in items:
        price = item["price"] * item["qty"]
        if item["qty"] >= 10:
            price = price * 0.9
        total = total + price
    if customer_type == "vip":
        total = total * 0.95
    elif customer_type == "staff":
        total = total * 0.8
    if total > 1000:
        total = total - 50
    elif total > 500:
        total = total - 20
    return round(total, 2)
