import random
import string
import time

from search import find_duplicates


def make_names(n, unique=2000):
    random.seed(7)
    pool = ["".join(random.choices(string.ascii_lowercase, k=8)) for _ in range(unique)]
    return [random.choice(pool) for _ in range(n)]


if __name__ == "__main__":
    names = make_names(8000)
    start = time.perf_counter()
    result = find_duplicates(names)
    elapsed = time.perf_counter() - start
    print(f"names: {len(names)}, duplicates found: {len(result)}, time: {elapsed:.3f}s")
