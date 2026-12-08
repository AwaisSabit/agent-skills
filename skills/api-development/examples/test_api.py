import pytest

from api import list_items

TOKEN = "secret-token"


def test_first_page_returns_ten_items():
    status, payload = list_items({}, TOKEN)
    assert status == 200
    assert len(payload["data"]) == 10
    assert payload["meta"] == {"page": 1, "per_page": 10, "total": 25, "total_pages": 3}


def test_second_page_returns_next_items():
    status, payload = list_items({"page": 2, "per_page": 10}, TOKEN)
    assert status == 200
    assert payload["data"][0]["id"] == 11
    assert payload["meta"]["page"] == 2


def test_last_page_returns_five_items():
    status, payload = list_items({"page": 3, "per_page": 10}, TOKEN)
    assert status == 200
    assert len(payload["data"]) == 5


def test_page_zero_is_a_400_with_error_shape():
    status, payload = list_items({"page": 0}, TOKEN)
    assert status == 400
    assert payload == {"error": {"code": "invalid_parameter", "message": "page must be 1 or greater."}}


def test_per_page_over_100_is_a_400():
    status, payload = list_items({"per_page": 101}, TOKEN)
    assert status == 400
    assert payload["error"]["code"] == "invalid_parameter"


def test_non_integer_page_is_a_400():
    status, payload = list_items({"page": "two"}, TOKEN)
    assert status == 400
    assert payload["error"]["code"] == "invalid_parameter"


def test_page_past_the_end_is_a_404():
    status, payload = list_items({"page": 4, "per_page": 10}, TOKEN)
    assert status == 404
    assert payload["error"]["code"] == "not_found"


def test_missing_token_is_a_401():
    status, payload = list_items({}, None)
    assert status == 401
    assert payload["error"]["code"] == "unauthorized"
