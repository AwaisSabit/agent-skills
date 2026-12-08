from cart import apply_discount, cart_total


def test_discount_ten_percent():
    assert apply_discount(100.0, 10) == 90.0


def test_cart_total_no_discount():
    assert cart_total([(100.0, 2)]) == 200.0


def test_cart_total_with_discount():
    assert cart_total([(100.0, 1)], discount_percent=10) == 90.0
