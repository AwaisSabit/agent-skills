"""Tests for the order handler in backend_handler.py."""

from backend_handler import handle_create_order


def test_valid_order_returns_201_with_server_price():
    status, body = handle_create_order({"item": "tea", "quantity": 3})
    assert status == 201
    assert body == {"item": "tea", "quantity": 3, "total_pkr": 360}


def test_caller_supplied_price_is_ignored():
    # A caller who sends a price of 1 must still be charged the real price.
    status, body = handle_create_order(
        {"item": "coffee", "quantity": 2, "total_pkr": 1})
    assert status == 201
    assert body["total_pkr"] == 360


def test_unknown_item_returns_400_with_field():
    status, body = handle_create_order({"item": "pizza", "quantity": 1})
    assert status == 400
    assert body["error"]["field"] == "item"


def test_zero_quantity_returns_400():
    status, body = handle_create_order({"item": "cake", "quantity": 0})
    assert status == 400
    assert body["error"]["field"] == "quantity"


def test_non_object_body_returns_400_not_a_crash():
    status, body = handle_create_order(["tea", 2])
    assert status == 400
    assert body["error"]["field"] == "payload"


def test_bool_quantity_is_rejected():
    # True is an int subclass in Python; it must not pass as a quantity.
    status, body = handle_create_order({"item": "tea", "quantity": True})
    assert status == 400
    assert body["error"]["field"] == "quantity"
