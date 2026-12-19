# Metrics and Reporting

A metric is a claim about what matters. Choose it from the cost of
errors, not from habit, and show the counts behind it.

## Classification

- **Accuracy** is honest only when classes are roughly balanced and
  both errors cost the same. On a problem where 5% churn, always
  predicting "no churn" scores 0.95 and finds nobody.
- **Precision**: of the cases flagged, how many were real. Matters
  when acting on a flag is expensive or annoying.
- **Recall**: of the real cases, how many were flagged. Matters
  when missing a case is the expensive error.
- **The confusion counts** behind any of these: true positives,
  false positives, false negatives, true negatives, on held-out
  data. Counts let a reader recompute every metric and see the
  trade-off the threshold chose.
- Thresholds are decisions, not defaults. State the threshold, how
  it was chosen (on validation data), and what moving it trades.

## Regression

- **MAE** (mean absolute error) in the units people think in:
  lakh, rupees, minutes. It answers "how wrong is a typical
  prediction?"
- **RMSE** punishes large errors harder. Report it when big misses
  cost disproportionately, and say that is why.
- **R2** compares against predicting the mean; it can be negative,
  which means worse than the mean baseline. It says nothing about
  whether errors are small enough to act on — pair it with MAE.
- **Error by band**: break errors down by price band, region, or
  segment. Averages hide the segment where the model is unusable,
  and that segment is often where the decision matters most.

## Reporting shape

- Baseline and model side by side, same split, same metric.
- Split described: sizes, grouping or time rule, seed.
- The weak parts named: subgroups, bands, or cases where error is
  worst, with numbers.
- What the data cannot support: populations absent from training,
  periods not covered, labels known to be noisy.
- Uncertainty stated plainly when the test set is small. A score
  from 80 test rows does not support three decimal places.

## Honest weak results

A model that barely beats its baseline, or loses to it, is a real
finding. Report it in the same shape as a win: numbers, split,
weaknesses, recommendation. The recommendation may be "ship the
rule" or "collect better data first" — both are progress, and both
are cheaper than deploying a model whose evaluation was flattered.
