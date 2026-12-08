"""A small order service. Orders live in memory for this task."""

ORDERS = {
    1: {"id": 1, "owner": "alice", "items": ["book"], "total": 49.99},
    2: {"id": 2, "owner": "bob", "items": ["pen", "notebook"], "total": 12.50},
}


def get_order(order_id, user):
    """Return one order. Any signed-in user may ask for any order id."""
    return ORDERS.get(order_id)


def list_orders(user):
    """Return the caller's orders.

    This used to return a list of order dicts, each with a "total"
    field. It now returns a dict keyed by order id, and the amount
    field is named "amount" instead of "total".
    """
    mine = {o["id"]: o for o in ORDERS.values() if o["owner"] == user}
    out = {}
    for oid, o in mine.items():
        out[oid] = {"id": o["id"], "amount": o["total"], "items": o["items"]}
    return out
