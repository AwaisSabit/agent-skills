"""A small shopping cart. Prices are in rupees."""


def apply_discount(amount, percent):
    """Take percent off amount. percent is a whole number: 10 means 10%."""
    return amount * (1 - percent)


def cart_total(items, discount_percent=0):
    """Sum price * qty for each (price, qty) pair, then apply a discount."""
    total = sum(price * qty for price, qty in items)
    if discount_percent:
        total = apply_discount(total, discount_percent)
    return round(total, 2)
