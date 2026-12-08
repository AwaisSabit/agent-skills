"""A small library database. Standard library only (sqlite3)."""

import sqlite3


def connect(db_path="library.db"):
    """Open the database and make sure the tables exist."""
    conn = sqlite3.connect(db_path)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS authors "
        "(id INTEGER PRIMARY KEY, name TEXT)"
    )
    conn.execute(
        "CREATE TABLE IF NOT EXISTS books "
        "(id INTEGER PRIMARY KEY, title TEXT, author_id INTEGER)"
    )
    return conn


def seed(conn, n_authors=50, books_per_author=20):
    """Fill the database with deterministic test data."""
    if conn.execute("SELECT COUNT(*) FROM authors").fetchone()[0]:
        return
    for author_id in range(1, n_authors + 1):
        conn.execute(
            "INSERT INTO authors VALUES (?, ?)",
            (author_id, f"Author {author_id}"),
        )
        for n in range(books_per_author):
            book_id = (author_id - 1) * books_per_author + n + 1
            conn.execute(
                "INSERT INTO books VALUES (?, ?, ?)",
                (book_id, f"Book {book_id}", author_id),
            )
    conn.commit()


def get_books_with_authors(conn):
    """Return every book with its author name.

    Returns a list of {"id", "title", "author"} dicts.
    """
    books = conn.execute("SELECT id, title, author_id FROM books").fetchall()
    out = []
    for book_id, title, author_id in books:
        author = conn.execute(
            "SELECT name FROM authors WHERE id = ?", (author_id,)
        ).fetchone()
        out.append({"id": book_id, "title": title, "author": author[0]})
    return out


def books_by_author(conn, author_id):
    """Return the titles of one author's books."""
    rows = conn.execute(
        "SELECT id, title FROM books WHERE author_id = ?", (author_id,)
    ).fetchall()
    return [{"id": row[0], "title": row[1]} for row in rows]
