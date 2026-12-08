import pytest

from orders import create_order


def test_total_comes_from_server_prices():
    order = create_order([{"sku": "book", "qty": 2}], client_total=1.0)
    assert order["total"] == 998.0


def test_unknown_sku_is_rejected_cleanly():
    with pytest.raises(ValueError):
        create_order([{"sku": "nope", "qty": 1}], client_total=0)


def test_negative_qty_is_rejected():
    with pytest.raises(ValueError):
        create_order([{"sku": "book", "qty": -1}], client_total=0)
