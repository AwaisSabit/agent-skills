# Leakage Traps

Leakage is information from the future, or from the answer itself,
reaching the model during training or evaluation. It produces the
best-looking numbers and the worst production behaviour.

## The one question

For every feature, ask: **is this known at prediction time, in
exactly this form?** If the honest answer is "not yet", "only
afterwards", or "only because we computed it over everything", the
feature leaks.

## Common traps

- **Post-outcome columns.** `account_closed`, `refund_issued`,
  `days_to_resolution` — fields written after the event being
  predicted. They correlate perfectly because they are the event.
  The worked example in this skill shows one scoring 1.000 on
  held-out data while being unusable in production.
- **Aggregates over the whole dataset.** A customer's average spend
  computed over all their history, including the period being
  predicted. Aggregates must be computed as of the prediction
  moment, from data available then.
- **Preprocessing fitted on everything.** Scalers, imputers,
  target encodings, and vocabulary lists fitted before the split
  carry test-set information into training.
- **Duplicates across the split.** The same record, or a near-copy,
  in both train and test. The model recognises instead of predicts.
- **Group leakage.** Rows from the same customer, outlet, or device
  on both sides of a random split. Split by group.
- **Time leakage.** Features that summarise a window extending past
  the prediction moment, or training rows from after the test
  period. Split by time and compute features as-of.
- **Label leakage through joins.** Joining a table that was updated
  with the outcome — a status table, a "current" snapshot — brings
  the future in through the side door. Join as of the prediction
  time, or not at all.

## Warning signs

- Held-out score near perfect, especially on a problem humans find
  hard.
- One feature dominating importance by an order of magnitude.
- A simple model matching a complex one exactly — both may be
  reading the same leaked column.
- Performance collapsing the moment the model meets live data.

## What to do when you find it

Remove or rebuild the feature so it exists at prediction time,
re-split if the split was the problem, and re-report from scratch.
Numbers produced with leakage are not "approximately right"; they
are discarded, and the report says they were discarded and why.
