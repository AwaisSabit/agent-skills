# Cross-Validation and Model Comparison

One split gives one number, and that number has luck in it.
Cross-validation spends the training data more carefully — but only
if the folds respect the same rules as the final split.

## How it works

Divide the training data into k folds. Train on k-1, evaluate on
the held-out fold, rotate, and average. The spread across folds is
information too: a model whose score swings wildly between folds is
telling you something a single average hides.

## Rules that keep it honest

- **Preprocessing inside the fold.** Scalers, imputers, encoders,
  and feature selection are refitted on each training portion.
  Fitting them once on all training data before cross-validation
  leaks between folds and flatters every candidate.
- **Folds respect structure.** Grouped data uses group folds;
  time-ordered data uses forward-chaining folds (train on earlier,
  validate on later). Random folds on structured data measure the
  wrong future.
- **Same folds for every candidate.** Comparing model A on one set
  of folds against model B on another compares luck as much as
  models.
- **Tuning is part of training.** Choosing hyperparameters by
  cross-validation score is fitting by selection; with many choices
  and small data, the winning score is optimistic. Keep the test
  set untouched for the final report, and be suspicious of large
  searches over small data.
- **Nested validation** — an outer loop for evaluation, an inner
  loop for tuning — is the careful answer when tuning is extensive
  and data is scarce. It costs compute; spend it when the decision
  riding on the number justifies it.

## Choosing between close models

- Prefer the simpler model when scores are within noise of each
  other: fewer features, a rule over a model, a linear model over
  an ensemble. Simpler is easier to explain, cheaper to serve, and
  usually degrades more gracefully when data shifts.
- Compare on the metric that matches error costs, and look at the
  failure breakdown, not only the headline. Two models with equal
  averages can fail on different people.
- State the margin and the fold spread. "Model B beat model A by
  0.002, with fold scores ranging 0.71 to 0.78" is an honest tie,
  and should be reported as one.
