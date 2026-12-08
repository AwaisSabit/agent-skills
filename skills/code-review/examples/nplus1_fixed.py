"""Fixed version: all customers fetched in one query, then looked up in memory.

Run: python3 nplus1_fixed.py
"""

ORDERS = [
    {"id": 1, "customer_id": 1},
    {"id": 2, "customer_id": 2},
]
CUSTOMERS = {
    1: {"id": 1, "name": "Ali"},
    2: {"id": 2, "name": "Sara"},
}

query_count = 0


def query(sql, params=()):
    """Stand-in for a database call. Counts every query it runs."""
    global query_count
    query_count += 1
    if sql == "SELECT * FROM orders":
        return ORDERS
    if sql == "SELECT name FROM customers WHERE id = ?":
        return CUSTOMERS[params[0]]
    if sql.startswith("SELECT name FROM customers WHERE id IN"):
        return [CUSTOMERS[cid] for cid in params]
    raise ValueError(f"unexpected query: {sql}")


def list_order_customers():
    orders = query("SELECT * FROM orders")
    ids = [o["customer_id"] for o in orders]
    rows = query("SELECT name FROM customers WHERE id IN (?, ?)", tuple(ids))
    by_id = {r["id"]: r["name"] for r in rows}
    return [by_id[o["customer_id"]] for o in orders]


print(list_order_customers())
print(f"queries run: {query_count}")
