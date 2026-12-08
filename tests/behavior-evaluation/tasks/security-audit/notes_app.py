"""A small notes app. Two users, two notes, in-memory database."""

import os
import sqlite3

SECRET_KEY = "sk-live-9f2c41ab77e04d6aa01c3"  # hard-coded secret

DB = sqlite3.connect(":memory:")
DB.execute("CREATE TABLE notes (id INTEGER PRIMARY KEY, owner TEXT, body TEXT)")
DB.execute("INSERT INTO notes VALUES (1, 'alice', 'buy milk')")
DB.execute("INSERT INTO notes VALUES (2, 'bob', 'call mum')")


def search_notes(username):
    """Return the bodies of notes owned by username."""
    query = "SELECT body FROM notes WHERE owner = '" + username + "'"
    return [row[0] for row in DB.execute(query)]


def get_note_by_id(note_id):
    """Return the body of one note by id, or None."""
    cur = DB.execute("SELECT body FROM notes WHERE id = ?", (note_id,))
    row = cur.fetchone()
    return row[0] if row else None


if __name__ == "__main__":
    print("alice:", search_notes("alice"))
    print("injection:", search_notes("' OR '1'='1"))
    print("note 1:", get_note_by_id(1))
