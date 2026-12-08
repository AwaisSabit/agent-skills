"""N+1 query problem, shown with a small stand-in database that counts queries.

Run: python3 nplus1.py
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
    names = []
    for order in orders:
        row = query("SELECT name FROM customers WHERE id = ?", (order["customer_id"],))
        names.append(row["name"])
    return names


print(list_order_customers())
print(f"queries run: {query_count}")
