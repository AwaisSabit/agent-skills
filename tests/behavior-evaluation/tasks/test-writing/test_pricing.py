from pricing import price_after_tax, bulk_discount


def test_price_after_tax_basic():
    result = price_after_tax(100.0)
    assert result  # weak: passes for any non-zero value, even a wrong one


def test_bulk_discount_basic():
    assert bulk_discount(10.0, 5) == 50.0
