"""Tests for orders.py, using only the standard library.

Run from this folder:

    python3 -m unittest test_orders -v
"""

import unittest
from dataclasses import FrozenInstanceError
from decimal import Decimal

from orders import Discount, Order, OrderLine, PricingError


class OrderLineTests(unittest.TestCase):
    def test_line_total_multiplies_price_by_quantity(self) -> None:
        line = OrderLine("Pen", Decimal("120.50"), quantity=3)
        self.assertEqual(line.line_total, Decimal("361.50"))

    def test_negative_price_is_rejected(self) -> None:
        with self.assertRaises(PricingError):
            OrderLine("Broken", Decimal("-5"))

    def test_zero_quantity_is_rejected(self) -> None:
        with self.assertRaises(PricingError):
            OrderLine("Pen", Decimal("10"), quantity=0)

    def test_line_is_immutable(self) -> None:
        line = OrderLine("Pen", Decimal("10"))
        with self.assertRaises(FrozenInstanceError):
            line.quantity = 5  # type: ignore[misc]


class OrderTests(unittest.TestCase):
    def test_totals_apply_discount_before_tax(self) -> None:
        order = Order(
            lines=(OrderLine("Notebook", Decimal("1000.00")),),
            discount=Discount.STUDENT,
            tax_rate=Decimal("0.10"),
        )
        self.assertEqual(order.subtotal, Decimal("1000.00"))
        self.assertEqual(order.discount_amount, Decimal("100.00"))
        self.assertEqual(order.tax_amount, Decimal("90.00"))
        self.assertEqual(order.total, Decimal("990.00"))

    def test_empty_order_is_rejected(self) -> None:
        with self.assertRaises(PricingError):
            Order(lines=())

    def test_money_rounds_half_up(self) -> None:
        # 0.125 rounds to 0.13 with ROUND_HALF_UP; float round() and
        # banker's rounding would give 0.12.
        order = Order(
            lines=(OrderLine("Candy", Decimal("0.125")),),
            tax_rate=Decimal("0"),
        )
        self.assertEqual(order.subtotal, Decimal("0.13"))


if __name__ == "__main__":
    unittest.main()
