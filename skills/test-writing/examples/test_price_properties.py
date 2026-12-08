import random

import pytest

from price import format_price

# Fixed seed: the same inputs are generated on every run.
rng = random.Random(20261208)

CASES = [0, 1, 99, 100, 101, 10 ** 12]
CASES += [rng.randrange(0, 10 ** 9) for _ in range(500)]


def parse_price(text):
    """Parse a 'Rs 123.45' string back into cents."""
    assert text.startswith("Rs ")
    rupees, paisa = text[3:].split(".")
    return int(rupees) * 100 + int(paisa)


@pytest.mark.parametrize("cents", CASES)
def test_format_price_round_trips(cents):
    assert parse_price(format_price(cents)) == cents


@pytest.mark.parametrize("cents", CASES)
def test_format_price_has_two_decimal_places(cents):
    text = format_price(cents)
    assert text.startswith("Rs ")
    assert len(text.rsplit(".", 1)[1]) == 2
