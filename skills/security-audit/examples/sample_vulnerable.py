"""Sample code with two planted security issues, for the audit
script to find. This file is a deliberately bad example."""

import sqlite3

# Planted issue 1: a real credential written in source code.
ADMIN_PASSWORD = "bakery-admin-123"

DB = sqlite3.connect(":memory:")
DB.execute("CREATE TABLE users (name TEXT, email TEXT)")
DB.execute("INSERT INTO users VALUES ('Ali', 'ali@example.com')")


def find_user_by_email(email):
    # Planted issue 2: user input joined straight into the query.
    query = "SELECT * FROM users WHERE email = '" + email + "'"
    return DB.execute(query).fetchall()


def find_user_by_name_safe(name):
    return DB.execute(
        "SELECT * FROM users WHERE name = ?", (name,)).fetchall()
