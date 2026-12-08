"""Measure the two slow spots. Run with: python measure.py"""

from library import books_by_author, connect, get_books_with_authors, seed


def count_queries(conn, fn, *args):
    count = [0]
    conn.set_trace_callback(lambda sql: count.__setitem__(0, count[0] + 1))
    result = fn(conn, *args)
    conn.set_trace_callback(None)
    return result, count[0]


if __name__ == "__main__":
    conn = connect()
    seed(conn)

    books, queries = count_queries(conn, get_books_with_authors)
    print(f"get_books_with_authors: {len(books)} books, {queries} queries")

    plan = conn.execute(
        "EXPLAIN QUERY PLAN SELECT id, title FROM books WHERE author_id = 1"
    ).fetchall()
    print("books_by_author plan:")
    for row in plan:
        print(f"  {row[3]}")
