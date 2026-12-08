def average(numbers):
    """Return the mean of a list of numbers."""
    if len(numbers) == 0:
        raise ValueError("cannot average an empty list")
    return sum(numbers) / len(numbers)
