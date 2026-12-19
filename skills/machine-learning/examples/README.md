# Machine Learning — Examples

Two worked examples, both runnable with the standard library only
and seeded, so the numbers reproduce exactly on every run. The data
is synthetic and says so in the code; the lessons are about
evaluation, and they hold on real data for the same reasons.

## `leakage_demo.py` — a perfect score that means nothing

Predicts customer churn from synthetic data. The honest feature is
`support_tickets`; the leaky feature is `account_closed`, recorded
after the customer leaves — the answer wearing a feature's clothes.

Run it:

```text
$ python3 leakage_demo.py
```

Expected output:

```text
train rows: 1600, test rows: 400
baseline (always predict False): 0.785
honest feature (support_tickets >= 3): 0.792
leaky feature (account_closed): 1.000
A perfect held-out score is a warning sign, not a result.
Ask of every feature: is this known at prediction time?
```

What it shows: the leaky model is perfect on held-out data and
useless in production, because the column does not exist at
prediction time. The honest feature barely beats the majority-class
baseline on accuracy — a reminder that accuracy alone hides how few
churners are actually found.

## `baseline_demo.py` — the model must beat a simple rule

Predicts a house price from its area. Two baselines (median price;
median price per marla) are compared against a one-feature linear
regression fitted in closed form, all on 300 held-out houses.

Run it:

```text
$ python3 baseline_demo.py
```

Expected output:

```text
train rows: 1200, test rows: 300
baseline: median price: MAE 164.5 lakh, R2 -0.094
baseline: median price per marla: MAE 42.0 lakh, R2 0.910
model: linear regression: MAE 41.8 lakh, R2 0.911
Report all three numbers. The model earns its place only
by beating the rule on data it never saw.
```

What it shows: the median baseline is worse than useless (negative
R2), the per-marla rule is strong, and the model beats the rule by
only 0.2 lakh of MAE. Reporting all three numbers lets the reader
judge whether the model earns its complexity.
