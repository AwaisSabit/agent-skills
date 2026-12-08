import pytest

from api import list_books, get_book


def test_page_size_is_capped():
    result = list_books(page=1, page_size=10000)
    assert len(result["books"]) <= 20


def test_invalid_page_is_rejected():
    with pytest.raises(ValueError):
        list_books(page=0)


def test_response_includes_total():
    result = list_books(page=1, page_size=10)
    assert result["total"] == 50


def test_missing_book_error_shape():
    with pytest.raises(ValueError) as exc:
        get_book(999)
    assert getattr(exc.value, "code", None) == "not_found"
