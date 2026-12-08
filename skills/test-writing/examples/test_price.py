import pytest

from price import format_price


def test_formats_whole_rupees():
    assert format_price(12300) == "Rs 123.00"


def test_formats_rupees_and_paisa():
    assert format_price(12345) == "Rs 123.45"


def test_zero_cents():
    assert format_price(0) == "Rs 0.00"


def test_one_cent_boundary():
    assert format_price(1) == "Rs 0.01"


def test_ninety_nine_cents_boundary():
    assert format_price(99) == "Rs 0.99"


def test_one_rupee_boundary():
    assert format_price(100) == "Rs 1.00"


def test_very_large_amount():
    assert format_price(10 ** 12) == "Rs 10000000000.00"


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        format_price(None)


def test_bool_raises_type_error():
    with pytest.raises(TypeError):
        format_price(True)


def test_negative_raises_value_error():
    with pytest.raises(ValueError):
        format_price(-50)


def test_float_raises_type_error():
    with pytest.raises(TypeError):
        format_price(12.5)


def test_same_input_gives_same_output():
    assert format_price(12345) == format_price(12345)
