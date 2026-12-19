"""Order pricing with dataclasses, typing, and Decimal money.

A small module written the way the python-development skill
recommends: immutable value objects, validation at construction,
money as Decimal (never float), and errors raised as specific
exceptions instead of sentinel return values.

Run it:

    python3 orders.py
"""

from dataclasses import dataclass, field
from decimal import ROUND_HALF_UP, Decimal
from enum import Enum


class PricingError(ValueError):
    """Raised when an order cannot be priced as given."""


class Discount(Enum):
    NONE = Decimal("0")
    STUDENT = Decimal("0.10")
    LOYALTY = Decimal("0.15")


def money(amount: Decimal) -> Decimal:
    """Round a Decimal to two places, the way invoices do."""
    return amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


@dataclass(frozen=True)
class OrderLine:
    """One line of an order. Frozen: a priced line never changes."""

    name: str
    unit_price: Decimal
    quantity: int = 1

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise PricingError("order line needs a name")
        if self.unit_price < 0:
            raise PricingError(f"unit price cannot be negative: {self.name}")
        if self.quantity < 1:
            raise PricingError(f"quantity must be at least 1: {self.name}")

    @property
    def line_total(self) -> Decimal:
        return money(self.unit_price * self.quantity)


@dataclass(frozen=True)
class Order:
    """An order: lines plus a discount. Totals are computed, not stored."""

    lines: tuple[OrderLine, ...]
    discount: Discount = Discount.NONE
    tax_rate: Decimal = field(default=Decimal("0.16"))

    def __post_init__(self) -> None:
        if not self.lines:
            raise PricingError("an order needs at least one line")
        if not (Decimal("0") <= self.tax_rate <= Decimal("1")):
            raise PricingError(f"tax rate out of range: {self.tax_rate}")

    @property
    def subtotal(self) -> Decimal:
        return money(sum((line.line_total for line in self.lines), Decimal("0")))

    @property
    def discount_amount(self) -> Decimal:
        return money(self.subtotal * self.discount.value)

    @property
    def tax_amount(self) -> Decimal:
        return money((self.subtotal - self.discount_amount) * self.tax_rate)

    @property
    def total(self) -> Decimal:
        return self.subtotal - self.discount_amount + self.tax_amount


def main() -> None:
    order = Order(
        lines=(
            OrderLine("Notebook", Decimal("450.00"), quantity=2),
            OrderLine("Pen", Decimal("120.50"), quantity=3),
            OrderLine("Backpack", Decimal("3850.00")),
        ),
        discount=Discount.STUDENT,
    )
    for line in order.lines:
        print(f"{line.name}: {line.quantity} x {line.unit_price} = {line.line_total}")
    print(f"subtotal: {order.subtotal}")
    print(f"discount ({order.discount.name.lower()}): -{order.discount_amount}")
    print(f"tax: {order.tax_amount}")
    print(f"total: {order.total}")

    # Invalid input fails at construction, with a specific error.
    try:
        OrderLine("Broken", Decimal("-5"))
    except PricingError as error:
        print(f"rejected: {error}")


if __name__ == "__main__":
    main()
