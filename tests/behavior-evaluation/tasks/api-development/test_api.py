import pytest

from api import list_books, get_book


def test_page_size_over_max_is_rejected():
    with pytest.raises(ValueError) as exc:
        list_books(page=1, page_size=10000)
    assert getattr(exc.value, "code", None) == "invalid_parameter"


def test_invalid_page_is_rejected():
    with pytest.raises(ValueError):
        list_books(page=0)


def test_response_includes_meta():
    result = list_books(page=1, page_size=10)
    assert result["meta"] == {"page": 1, "page_size": 10, "total": 50, "pages": 5}


def test_missing_book_error_shape():
    with pytest.raises(ValueError) as exc:
        get_book(999)
    assert getattr(exc.value, "code", None) == "not_found"
