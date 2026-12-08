"""Measure the slow and fast duplicate counters on the same data."""

import time

DATA = list(range(20000)) + list(range(10000))


def count_duplicates_slow(values):
    seen = []
    duplicates = 0
    for value in values:
        if value in seen:
            duplicates += 1
        else:
            seen.append(value)
    return duplicates


def count_duplicates_fast(values):
    seen = set()
    duplicates = 0
    for value in values:
        if value in seen:
            duplicates += 1
        else:
            seen.add(value)
    return duplicates


def timed(func, values):
    start = time.perf_counter()
    result = func(values)
    return result, time.perf_counter() - start


slow_result, slow_seconds = timed(count_duplicates_slow, DATA)
fast_result, fast_seconds = timed(count_duplicates_fast, DATA)
assert slow_result == fast_result == 10000
print(f"slow: {slow_result} duplicates in {slow_seconds:.3f}s")
print(f"fast: {fast_result} duplicates in {fast_seconds:.3f}s")
print(f"speedup: {slow_seconds / fast_seconds:.1f}x")
