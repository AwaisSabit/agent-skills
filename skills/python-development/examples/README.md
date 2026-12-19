# Python Development — Examples

One worked example, runnable with the standard library only. No new
dependencies.

## `orders.py` — typed, immutable data with Decimal money

An order-pricing module: frozen dataclasses for the order line and
the order, an `Enum` for the discount, `Decimal` for money,
validation in `__post_init__`, and a specific `PricingError` raised
at construction when input is invalid. Totals are computed
properties, never stored fields that could disagree with the lines.

Run it:

```text
$ python3 orders.py
```

Expected output:

```text
Notebook: 2 x 450.00 = 900.00
Pen: 3 x 120.50 = 361.50
Backpack: 1 x 3850.00 = 3850.00
subtotal: 5111.50
discount (student): -511.15
tax: 736.06
total: 5336.41
rejected: unit price cannot be negative: Broken
```

What it shows: discount applies before tax, money rounds half-up to
two places, and an invalid line is rejected where it is created,
with a message naming the bad value.

## `test_orders.py` — the same module under test

Seven tests with the standard library's `unittest`: line totals,
discount-before-tax arithmetic, half-up rounding (`0.125` becomes
`0.13`, where float rounding would give `0.12`), rejection of a
negative price, a zero quantity, and an empty order, and
immutability of a frozen line.

Run it:

```text
$ python3 -m unittest test_orders -v
```

Expected output ends with:

```text
Ran 7 tests in 0.001s

OK
```

The elapsed time varies; the count and the `OK` do not.
