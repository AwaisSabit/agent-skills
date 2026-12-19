"""Baselines first: a simple rule the model has to beat.

Predict a house price from its area. Before any model, build two
baselines: always predict the median price, and predict the median
price per unit area times the area. Then fit a one-feature linear
regression (closed form, no libraries) and compare all three on
held-out data the fitting never saw.

The point is the comparison, not the winner. A model that cannot
beat a simple rule on held-out data has not earned its complexity,
and the honest report says so.

Run it:

    python3 baseline_demo.py
"""

import random
import statistics

SEED = 7
ROWS = 1500


def make_houses() -> list[tuple[float, float]]:
    """(area in marla, price in lakh) with noise and a location effect
    the single feature cannot see — so no model here can be perfect."""
    rng = random.Random(SEED)
    houses = []
    for _ in range(ROWS):
        area = rng.choice([3, 5, 7, 10, 14, 20])
        location_factor = rng.choice([0.8, 1.0, 1.0, 1.25])
        price = area * 32 * location_factor + rng.gauss(0, 18)
        houses.append((float(area), max(price, 20.0)))
    return houses


def split(rows: list) -> tuple[list, list]:
    rng = random.Random(SEED)
    shuffled = rows[:]
    rng.shuffle(shuffled)
    cut = int(len(shuffled) * 0.8)
    return shuffled[:cut], shuffled[cut:]


def mae(actual: list[float], predicted: list[float]) -> float:
    return sum(abs(a - p) for a, p in zip(actual, predicted)) / len(actual)


def r2(actual: list[float], predicted: list[float]) -> float:
    mean = statistics.fmean(actual)
    total = sum((a - mean) ** 2 for a in actual)
    residual = sum((a - p) ** 2 for a, p in zip(actual, predicted))
    return 1 - residual / total


def fit_linear(train: list[tuple[float, float]]) -> tuple[float, float]:
    """Least-squares slope and intercept for one feature."""
    mean_x = statistics.fmean(x for x, _ in train)
    mean_y = statistics.fmean(y for _, y in train)
    slope = sum((x - mean_x) * (y - mean_y) for x, y in train) / sum(
        (x - mean_x) ** 2 for x, _ in train
    )
    return slope, mean_y - slope * mean_x


def main() -> None:
    train, test = split(make_houses())
    actual = [price for _, price in test]
    print(f"train rows: {len(train)}, test rows: {len(test)}")

    median_price = statistics.median(price for _, price in train)
    pred_median = [median_price] * len(test)

    median_per_marla = statistics.median(price / area for area, price in train)
    pred_rule = [area * median_per_marla for area, _ in test]

    slope, intercept = fit_linear(train)
    pred_linear = [slope * area + intercept for area, _ in test]

    for name, predicted in [
        ("baseline: median price", pred_median),
        ("baseline: median price per marla", pred_rule),
        ("model: linear regression", pred_linear),
    ]:
        print(f"{name}: MAE {mae(actual, predicted):.1f} lakh, R2 {r2(actual, predicted):.3f}")

    print("Report all three numbers. The model earns its place only")
    print("by beating the rule on data it never saw.")


if __name__ == "__main__":
    main()
