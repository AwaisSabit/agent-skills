"""Refactored version: named constants, one job per function, same behaviour."""

BULK_QTY = 10
BULK_DISCOUNT = 0.10
CUSTOMER_DISCOUNTS = {"vip": 0.05, "staff": 0.20}
LARGE_ORDER_THRESHOLD = 1000
LARGE_ORDER_CREDIT = 50
MEDIUM_ORDER_THRESHOLD = 500
MEDIUM_ORDER_CREDIT = 20


def line_total(item):
    price = item["price"] * item["qty"]
    if item["qty"] >= BULK_QTY:
        price *= 1 - BULK_DISCOUNT
    return price


def apply_customer_discount(total, customer_type):
    return total * (1 - CUSTOMER_DISCOUNTS.get(customer_type, 0))


def apply_order_credit(total):
    if total > LARGE_ORDER_THRESHOLD:
        return total - LARGE_ORDER_CREDIT
    if total > MEDIUM_ORDER_THRESHOLD:
        return total - MEDIUM_ORDER_CREDIT
    return total


def invoice_total(items, customer_type):
    total = sum(line_total(item) for item in items)
    total = apply_customer_discount(total, customer_type)
    return round(apply_order_credit(total), 2)
