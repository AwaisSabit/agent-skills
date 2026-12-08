"""Price helpers for a small shop."""


def price_after_tax(price, rate=0.20):
    """Return price with tax added. rate is a fraction: 0.20 means 20%."""
    if price < 0:
        raise ValueError("price must not be negative")
    if not 0 <= rate <= 1:
        raise ValueError("rate must be between 0 and 1")
    return round(price * (1 + rate), 2)


def bulk_discount(unit_price, qty):
    """Return the total for qty units, with 10% off when qty is 10 or more."""
    if qty < 0:
        raise ValueError("qty must not be negative")
    total = unit_price * qty
    if qty >= 10:
        total *= 0.9
    return round(total, 2)
