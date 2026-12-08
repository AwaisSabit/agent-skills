import sqlite3
import time

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, total REAL, status TEXT)")
rows = [(i, i % 500, round(i * 1.5, 2), "paid" if i % 3 else "pending") for i in range(1, 20001)]
db.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", rows)
db.commit()

query = "SELECT id, total FROM orders WHERE customer_id = 42 AND status = 'paid'"

print("EXPLAIN QUERY PLAN (before index):")
for row in db.execute("EXPLAIN QUERY PLAN " + query):
    print(" ", row[3])

start = time.perf_counter()
for _ in range(100):
    result = db.execute(query).fetchall()
end = time.perf_counter()
print(f"rows returned: {len(result)}")
print(f"100 runs before index: {end - start:.3f} seconds")

db.execute("CREATE INDEX idx_orders_customer_status ON orders (customer_id, status)")
db.commit()

print("EXPLAIN QUERY PLAN (after index):")
for row in db.execute("EXPLAIN QUERY PLAN " + query):
    print(" ", row[3])

start = time.perf_counter()
for _ in range(100):
    result = db.execute(query).fetchall()
end = time.perf_counter()
print(f"rows returned: {len(result)}")
print(f"100 runs after index: {end - start:.3f} seconds")
