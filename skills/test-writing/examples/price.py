def format_price(cents):
    """Format an integer number of cents as a price string.

    Examples: 12345 -> 'Rs 123.45', 0 -> 'Rs 0.00'.
    """
    if isinstance(cents, bool) or not isinstance(cents, int):
        raise TypeError("cents must be an integer")
    if cents < 0:
        raise ValueError("cents must not be negative")
    rupees, remainder = divmod(cents, 100)
    return f"Rs {rupees}.{remainder:02d}"
