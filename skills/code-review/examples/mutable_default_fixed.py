"""Fixed version: a fresh list on every call.

Run: python3 mutable_default_fixed.py
"""


def add_item(item, basket=None):
    if basket is None:
        basket = []
    basket.append(item)
    return basket


print(add_item("apple"))
print(add_item("banana"))
