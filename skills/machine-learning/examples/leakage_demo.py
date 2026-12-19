"""Target leakage: a feature that secretly contains the answer.

We predict whether a customer churns. One column, ``account_closed``,
is recorded after the customer leaves — it is the label wearing a
feature's clothes. A model that uses it scores perfectly on held-out
data and is useless in production, because at prediction time that
column does not exist yet.

The honest feature is ``support_tickets``: customers who raised many
tickets churn more often. It predicts imperfectly, which is what
real signal looks like.

Run it:

    python3 leakage_demo.py
"""

import random

SEED = 42
ROWS = 2000


def make_customers() -> list[dict]:
    """Synthetic customers. Churn depends on support tickets, noisily."""
    rng = random.Random(SEED)
    customers = []
    for _ in range(ROWS):
        tickets = rng.choices([0, 1, 2, 3, 4, 5], weights=[40, 25, 15, 10, 6, 4])[0]
        churn_probability = 0.05 + 0.11 * tickets
        churned = rng.random() < churn_probability
        customers.append(
            {
                "support_tickets": tickets,
                # Recorded after the fact: only known once the
                # customer has already left. This is the leak.
                "account_closed": churned,
                "churned": churned,
            }
        )
    return customers


def split(rows: list[dict]) -> tuple[list[dict], list[dict]]:
    rng = random.Random(SEED)
    shuffled = rows[:]
    rng.shuffle(shuffled)
    cut = int(len(shuffled) * 0.8)
    return shuffled[:cut], shuffled[cut:]


def accuracy(rows: list[dict], predict) -> float:
    correct = sum(1 for row in rows if predict(row) == row["churned"])
    return correct / len(rows)


def main() -> None:
    train, test = split(make_customers())
    print(f"train rows: {len(train)}, test rows: {len(test)}")

    # Baseline first: always predict the majority class.
    majority = sum(row["churned"] for row in train) > len(train) / 2
    print(f"baseline (always predict {majority}): {accuracy(test, lambda r: majority):.3f}")

    # Honest model: churn if the customer raised 3+ tickets.
    # The threshold is chosen on train, then applied once to test.
    def honest(row: dict) -> bool:
        return row["support_tickets"] >= 3

    print(f"honest feature (support_tickets >= 3): {accuracy(test, honest):.3f}")

    # Leaky model: predict from the column that is the answer.
    def leaky(row: dict) -> bool:
        return row["account_closed"]

    print(f"leaky feature (account_closed): {accuracy(test, leaky):.3f}")
    print("A perfect held-out score is a warning sign, not a result.")
    print("Ask of every feature: is this known at prediction time?")


if __name__ == "__main__":
    main()
