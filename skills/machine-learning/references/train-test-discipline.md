# Train, Validation, and Test Discipline

The split is the contract between the model and the future. Break
it, and every number after it is fiction.

## The three sets

- **Train** fits the model and every preprocessing step.
- **Validation** (or cross-validation folds inside train) chooses
  between models, features, thresholds, and hyperparameters.
- **Test** is touched once, at the end, to report. Every decision
  made by looking at test results converts test data into training
  data by selection, and the final number stops meaning "unseen".

## Split before you look

- Split first, explore second. Summary statistics, outlier rules,
  imputation values, and category lists computed from the whole
  dataset carry test information into training.
- Preprocessing is part of the model: fit scalers, imputers, and
  encoders on training folds only, then apply them to validation
  and test. Pipelines that bundle preprocessing with the model make
  this the default instead of a discipline to remember.
- Record the seed and the split sizes with every reported number,
  so the result can be reproduced and challenged.

## Split the way the future arrives

- **Grouped data** — repeated customers, patients, devices, outlets:
  split by group, so no group appears on both sides. A random split
  lets the model memorise the group and call it prediction.
- **Time-ordered data**: train on the past, test on the future.
  Random splits let tomorrow explain yesterday and inflate every
  score.
- **Duplicates**: exact or near-duplicate rows straddling the split
  are leakage with extra steps. Deduplicate before splitting, or
  group duplicates onto one side.
- **Stratification** keeps class proportions similar across splits
  for imbalanced classification. It does not fix grouping or time
  problems; it only balances the label.

## How much test data

Enough that the reported metric is stable: a test set where one row
swings the score by a point cannot distinguish two close models.
When data is scarce, cross-validation gives a better estimate than
one small split — and the report should state the uncertainty
instead of pretending the third decimal is real.
