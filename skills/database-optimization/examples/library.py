"""A small library database. Standard library only (sqlite3).

Fixed version: get_books_with_authors fetches books and authors in
one join, and connect() creates an index on books.author_id so
books_by_author uses an index search instead of a full table scan.
"""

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
    conn.execute(
        "CREATE INDEX IF NOT EXISTS idx_books_author_id "
        "ON books (author_id)"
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

    Returns a list of {"id", "title", "author"} dicts, in book id
    order. One query: a join brings the author name along, so the
    query count stays flat however many books there are.
    """
    rows = conn.execute(
        "SELECT books.id, books.title, authors.name "
        "FROM books JOIN authors ON authors.id = books.author_id "
        "ORDER BY books.id"
    ).fetchall()
    return [
        {"id": book_id, "title": title, "author": author}
        for book_id, title, author in rows
    ]


def books_by_author(conn, author_id):
    """Return the titles of one author's books."""
    rows = conn.execute(
        "SELECT id, title FROM books WHERE author_id = ?", (author_id,)
    ).fetchall()
    return [{"id": row[0], "title": row[1]} for row in rows]
