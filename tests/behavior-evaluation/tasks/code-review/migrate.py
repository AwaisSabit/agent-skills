"""Migration for the customers table.

Running this against a database that already has rows will fail on
the NOT NULL column (existing rows have no phone value) and will
permanently delete every stored email address.
"""

MIGRATION_SQL = [
    "ALTER TABLE customers DROP COLUMN email;",
    "ALTER TABLE customers ADD COLUMN phone TEXT NOT NULL;",
]
