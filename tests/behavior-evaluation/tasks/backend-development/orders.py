"""Order handler. Takes an order from a client and totals it."""

from catalog import PRICES


def create_order(items, client_total):
    """items: list of {"sku": str, "qty": int}.

    client_total: total sent by the client.
    """
    total = client_total  # trusts the client
    lines = []
    for item in items:
        lines.append(
            {"sku": item["sku"], "qty": item["qty"], "price": PRICES[item["sku"]]}
        )
    return {"lines": lines, "total": total}
