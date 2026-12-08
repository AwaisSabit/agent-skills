"""Helpers that look risky at first glance but are safe."""

import html
import sqlite3


def render_comment(text):
    """Escape user text before putting it into HTML."""
    return "<p>" + html.escape(text) + "</p>"


def find_customer(conn, email):
    """Look a customer up by email using a bound parameter."""
    cur = conn.execute(
        "SELECT id, name FROM customers WHERE email = ?", (email,)
    )
    return cur.fetchone()


if __name__ == "__main__":
    print(render_comment('<script>alert("hi")</script>'))
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE customers (id INTEGER, name TEXT, email TEXT)")
    conn.execute(
        "INSERT INTO customers VALUES (1, 'Ali', 'ali@example.com')"
    )
    print(find_customer(conn, "ali@example.com"))
