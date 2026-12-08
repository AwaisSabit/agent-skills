"""Invoice totals for a small shop. All prices in rupees."""


def calculate_invoice(items, customer_type):
    """Total an invoice.

    items: list of {"type": str, "price": float, "qty": int}.
    customer_type: "regular", "student", "teacher", or anything else.
    """
    total = 0
    for item in items:
        if item["type"] == "book":
            price = item["price"] * item["qty"]
            if customer_type == "student":
                price = price * 0.9
            elif customer_type == "teacher":
                price = price * 0.85
            total += price
        elif item["type"] == "pen":
            price = item["price"] * item["qty"]
            if customer_type == "student":
                price = price * 0.9
            elif customer_type == "teacher":
                price = price * 0.85
            total += price
        else:
            price = item["price"] * item["qty"]
            if customer_type == "student":
                price = price * 0.9
            elif customer_type == "teacher":
                price = price * 0.85
            total += price
    if total > 5000:
        total = total * 0.95
    return round(total, 2)
