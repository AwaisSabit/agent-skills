---
name: machine-learning
description: Use when building or evaluating a machine-learning model — framing the problem, splitting data, avoiding leakage, choosing baselines and metrics, comparing models, or reporting results — to produce honest held-out numbers instead of impressive-looking ones.
---

# Machine Learning

A model is only as honest as its evaluation. Most machine-learning
mistakes are not modelling mistakes; they are measurement mistakes —
data leaking from the future into training, a test set quietly used
for tuning, a metric that flatters an imbalanced problem, a complex
model compared against nothing. This skill is about earning the
number you report: frame the problem, split before you look, beat a
simple baseline on data the model never saw, and report weak results
as plainly as strong ones.

## When to use

Use this skill when:

- Framing a prediction problem: what is predicted, from what, and
  when the prediction will be made.
- Splitting data into train, validation, and test sets.
- A model's score looks too good, and leakage is suspected.
- Choosing metrics for a classification or regression problem.
- Comparing models, or deciding whether a model is worth its
  complexity at all.
- Reporting results to someone who will act on them.

## When not to use

Do not use this skill when:

- A rule would do. If the answer follows deterministically from the
  inputs — a tax table, a lookup, a formula — write the rule. A
  model adds uncertainty where none is needed.
- There is no labelled data and no way to get any. That is a data
  problem first; modelling on invented labels produces invented
  results.
- The task is collecting the data itself. Gathering records from
  websites is [the web-scraping skill](../web-scraping/SKILL.md);
  this skill starts once data exists.
- The task is serving a trained model in production — APIs,
  deployment, monitoring. Use
  [the backend-development skill](../backend-development/SKILL.md)
  and [the devops-deployment skill](../devops-deployment/SKILL.md);
  this skill ends at an honestly evaluated model.
- The task is general data analysis with no prediction involved.
  Summaries and charts do not need a train/test split.

## Workflow

### Step 0 — Get oriented before modelling anything

Inspect what exists before choosing a model:

- The data: how many rows, what each column means, when each column
  becomes known, how the label was produced, and what is missing.
- Existing work: notebooks, prior models, reported numbers, and how
  they were measured. A number without a method is not a baseline.
- The decision the prediction feeds, and the cost of each kind of
  error. A false alarm and a missed case rarely cost the same.
- The environment: libraries available, versions, and whether the
  work must reproduce on another machine.

If the label's meaning or a column's timing is unclear, resolve that
first. Modelling on a misunderstood label wastes everything after it.

### Step 1 — Set the depth to the risk

Depth adapts to complexity and risk. Say which depth you chose and
why, in one sentence, at the top of the report.

- Small and low risk (exploration, a throwaway analysis): one split,
  one baseline, one model, honest numbers.
- Ordinary change (a model others will use or build on): every step
  below, cross-validation for model choice, a test set touched once.
- High risk (decisions about people, money, or safety ride on the
  output): every step, plus error analysis by subgroup, a written
  statement of where the model should not be used, and review by
  someone who did not build it.

### Step 2 — Frame the problem in one paragraph

Write down, before touching a model: what is predicted, at what
moment, from which inputs available at that moment, and what action
the prediction triggers. "Predict churn" is not a frame. "On the
first of each month, predict which current customers will cancel
within 30 days, from data available on the first, so retention offers
can be sent" is. The frame decides which columns are legal inputs
and which are leakage. Full detail:
[references/framing-and-baselines.md](references/framing-and-baselines.md).

### Step 3 — Split first, then look

Split into train and test before exploring, fitting, or cleaning
with statistics from the whole dataset. The test set is touched
once, at the end, to report. Tuning decisions use a validation split
or cross-validation inside the training data. When rows are not
independent — repeated customers, time order, grouped records —
split by group or by time, not at random. Full detail:
[references/train-test-discipline.md](references/train-test-discipline.md).

### Step 4 — Build the baseline before the model

Always: the majority class, the median, last period's value, or a
simple rule a domain expert would write. The baseline is the price
of admission — a model that cannot beat it on held-out data has not
earned its complexity, and the report must say so. Baselines also
catch broken evaluation early: if the baseline scores impossibly
well, the split or the label is wrong. Full detail:
[references/framing-and-baselines.md](references/framing-and-baselines.md).

### Step 5 — Hunt leakage before believing any score

For every feature ask: is this known at prediction time, exactly in
this form? Columns recorded after the outcome, aggregates computed
over the whole dataset, duplicates straddling the split, and
preprocessing fitted on test data all leak. A held-out score near
perfect is a warning sign, not a result — investigate it before
reporting it. Full detail:
[references/leakage-traps.md](references/leakage-traps.md).

### Step 6 — Choose metrics that match the cost of errors

Accuracy alone flatters imbalanced problems: predicting "no churn"
for everyone can score 0.79 while finding nobody. Report the metric
that matches the decision — precision and recall, MAE in the units
people think in, error by subgroup — and show the confusion counts
or error distribution behind any single number. Full detail:
[references/metrics-and-reporting.md](references/metrics-and-reporting.md).

### Step 7 — Compare models fairly

Same split, same metrics, same preprocessing discipline for every
candidate. Tune on validation data or cross-validation folds, never
on the test set. Prefer the simpler model when scores are close: it
is easier to explain, cheaper to run, and usually more robust when
the data shifts. Full detail:
[references/cross-validation.md](references/cross-validation.md).

### Step 8 — Report honestly, including the weak parts

Report the baseline beside the model, the held-out numbers with the
split described, where the model fails, and what the data cannot
support. A weak result reported plainly is useful; a strong-looking
result built on leakage is a liability. Label every claim:

- **Verified fact** — a number from a run you did, with the split
  and seed stated.
- **Observation** — a pattern seen in the data, not yet measured as
  an effect.
- **Hypothesis** — a suspected explanation, stated as a guess.
- **Recommendation** — what you advise, and why.
- **Unverified assumption** — something taken for granted, such as
  "next quarter's customers resemble last quarter's". Say it out
  loud.

## Output format

Report the work in this fixed shape, so the reader can check it:

```text
Problem: <what is predicted, when, from what, for which decision>
Depth: <small / ordinary / high risk, and why, in one sentence>
Data: <rows, source, label meaning, known gaps>
Split: <how train/test were divided, sizes, seed>
Baseline: <the simple rule and its held-out score>
Model: <what was trained, and its held-out score>
Evidence:
  - Verified fact: <measured number with its split>
  - Observation: <pattern seen, not yet measured>
  - Unverified assumption: <what was taken for granted>
Weaknesses: <where the model fails, and for whom>
Recommendation: <use it, improve it, or drop it — and why>
```

## Worked example

Two worked examples live in [examples/](examples/README.md). Both
use seeded synthetic data and the standard library only, so the
numbers reproduce exactly.

**Leakage makes a useless model look perfect** —
[examples/leakage_demo.py](examples/leakage_demo.py) predicts
customer churn. One column, `account_closed`, is recorded after the
customer leaves: it is the answer wearing a feature's clothes.

```text
train rows: 1600, test rows: 400
baseline (always predict False): 0.785
honest feature (support_tickets >= 3): 0.792
leaky feature (account_closed): 1.000
```

The leaky model scores a perfect 1.000 on held-out data and would
fail completely in production, because at prediction time that
column does not exist. Note also the honest feature: 0.792 barely
beats the 0.785 baseline, and accuracy hides how few churners it
actually finds — which is why the metric choice in Step 6 matters.

**A model must beat a simple rule** —
[examples/baseline_demo.py](examples/baseline_demo.py) predicts a
house price from its area, comparing two baselines against a
one-feature linear regression on 300 held-out houses:

```text
baseline: median price: MAE 164.5 lakh, R2 -0.094
baseline: median price per marla: MAE 42.0 lakh, R2 0.910
model: linear regression: MAE 41.8 lakh, R2 0.911
```

The model wins by 0.2 lakh of MAE — real, but small. The honest
report shows all three numbers and lets the reader judge whether
the model earns its complexity over the rule.

## Checklist

Complete every item before reporting done.

- [ ] Step 0 ran: data meaning, label origin, column timing, and
  existing numbers were inspected, not assumed.
- [ ] The depth was set to the risk and stated in one sentence.
- [ ] The problem is framed in one paragraph: what, when, from
  which inputs, for which decision.
- [ ] The split happened before exploration and fitting; the test
  set was touched once, for reporting.
- [ ] Grouped or time-ordered data was split by group or time, not
  at random.
- [ ] A simple baseline was built and its held-out score is reported
  beside the model's.
- [ ] Every feature passes the prediction-time question; leakage
  traps were checked before any score was believed.
- [ ] Preprocessing (scaling, imputation, encoding) was fitted on
  training data only.
- [ ] Metrics match the cost of errors; accuracy is not reported
  alone on an imbalanced problem.
- [ ] Model comparison used the same split and metrics for every
  candidate; tuning never touched the test set.
- [ ] Weaknesses and failure subgroups are reported, not only the
  headline score.
- [ ] Every number states its split and seed; every claim is
  labelled fact, observation, hypothesis, recommendation, or
  assumption.

## Anti-patterns

- **Reporting training score as performance.** A model can memorise
  its training data. Only held-out numbers describe the future.
- **Tuning on the test set.** Each peek turns the test set into
  training data by selection. Tune on validation folds; report on
  test once.
- **Fitting preprocessing on all the data.** A scaler or imputer
  fitted before the split leaks test information into training.
  Fit inside the training fold, every time.
- **Random splits on grouped or time-ordered data.** The same
  customer in train and test, or tomorrow's rows training yesterday's
  prediction, inflates every score.
- **Accuracy on an imbalanced problem.** A model that predicts the
  majority class forever can look accurate and be useless. Show
  precision, recall, and the counts.
- **Comparing a model against nothing.** Without a baseline, any
  score can be made to sound good. The rule comes first.
- **Believing a perfect score.** Near-perfect held-out performance
  almost always means leakage. Investigate before celebrating.
- **Hiding the weak subgroups.** A good average can conceal a model
  that fails for one region, one segment, or one price band. Report
  the breakdown.
- **Inventing data to fill gaps.** Synthetic rows presented as real,
  or labels guessed where none exist, produce numbers nobody can
  act on. State what the data does not contain.

## How to verify before reporting

- Re-run the evaluation from a clean state with the stated seed and
  confirm the reported numbers reproduce.
- Confirm the test set was not used for any decision: feature
  choice, threshold, hyperparameter, or model selection.
- Confirm every feature exists at prediction time in the form the
  model consumes it.
- Confirm the baseline was evaluated on the same held-out data with
  the same metric.
- Check the failure cases by eye: read a sample of the worst errors
  and confirm they are understood, not just counted.
- If a number could not be reproduced or a check could not run, say
  so instead of reporting around it.

## Scope and limitations

This skill covers framing, splitting, leakage, baselines, metrics,
model comparison, and honest reporting. It does not cover:

- Deep learning architecture design, or any specific library's API.
  The discipline here applies to those tools; their documentation
  covers their use.
- Collecting or labelling data. Data gathering has its own rules;
  see [the web-scraping skill](../web-scraping/SKILL.md) for one
  source of it.
- Serving, monitoring, or retraining models in production. That is
  backend and operations work.
- Deciding whether a prediction should be made at all. Some
  decisions should not be automated; this skill makes the numbers
  honest, and a human still owns the decision.

The skill is written for someone who would rather report a true
0.79 than a leaked 1.00. It does not make a weak dataset strong, and
following it does not by itself make a model good — it makes the
evaluation trustworthy, which is where good models start.

Back to the [skills list](../../README.md).
