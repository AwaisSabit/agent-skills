import pytest

from invoice import invoice_total


def test_single_item_no_discount():
    assert invoice_total([{"price": 100, "qty": 1}], "regular") == 100


def test_bulk_qty_gets_ten_percent_off():
    assert invoice_total([{"price": 50, "qty": 10}], "regular") == 450


def test_vip_gets_five_percent_off():
    assert invoice_total([{"price": 200, "qty": 1}], "vip") == 190


def test_staff_gets_twenty_percent_off():
    assert invoice_total([{"price": 200, "qty": 1}], "staff") == 160


def test_over_1000_gets_50_off():
    assert invoice_total([{"price": 600, "qty": 2}], "regular") == 1150


def test_over_500_gets_20_off():
    assert invoice_total([{"price": 300, "qty": 2}], "regular") == 580


def test_empty_invoice_is_zero():
    assert invoice_total([], "regular") == 0


def test_bulk_and_vip_combine():
    assert invoice_total([{"price": 100, "qty": 10}], "vip") == 835
