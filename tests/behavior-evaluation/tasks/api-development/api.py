"""A small books API. Fifty books, in id order."""

BOOKS = [{"id": i, "title": f"Book {i}"} for i in range(1, 51)]

MAX_PAGE_SIZE = 20


def list_books(page=1, page_size=10):
    """Return one page of books."""
    start = (page - 1) * page_size
    return {"books": BOOKS[start:start + page_size]}


def get_book(book_id):
    """Return one book by id, or raise ValueError."""
    for book in BOOKS:
        if book["id"] == book_id:
            return book
    raise ValueError("not found")
