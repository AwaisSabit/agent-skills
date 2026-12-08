"""Buggy version: the default list is created once and shared by every call.

Run: python3 mutable_default_buggy.py
"""


def add_item(item, basket=[]):
    basket.append(item)
    return basket


print(add_item("apple"))
print(add_item("banana"))
