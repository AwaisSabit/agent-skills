# Framing and Baselines

Most modelling failures are decided before the first model is
trained, in how the problem was framed.

## The framing paragraph

Write these four things down before modelling:

1. **What** is predicted, in units a decision-maker recognises.
2. **When** the prediction is made, and how far ahead it looks.
3. **From what** — only inputs that exist at that moment, in the
   form they will have then.
4. **For which decision** — what action changes based on the output,
   and what each kind of error costs.

The frame settles arguments later: a column is legal or leakage
depending on the "when"; a metric is right or wrong depending on
the error costs; a model is good enough or not depending on the
decision it feeds.

## Baselines worth building

- **Majority class / median value.** The score for knowing nothing.
  Any model must beat it; if it barely does, say so.
- **Last value / same period last cycle.** For time-ordered
  problems, "tomorrow equals today" is often embarrassingly strong.
- **A simple domain rule.** Median price per unit area, a threshold
  an expert would set, a ratio. Rules encode real knowledge and set
  the bar complexity must clear.
- **The current process.** If humans or an existing system already
  make this decision, their measured accuracy is the baseline that
  matters, not a statistical straw man.

## Reading baseline results

- A baseline that scores impossibly well means the evaluation is
  broken: leakage, a duplicated target, or a split that does not
  resemble the future. Fix the evaluation before modelling.
- A model that ties the baseline is telling you the extra features
  or complexity add nothing on this data. That is a finding, not a
  failure to hide — report it and prefer the simpler thing.
- A model that beats the baseline by a little may still not be
  worth running: weigh the gain against serving cost, maintenance,
  and the risk of silent failure when data shifts.

## When not to model

- The relationship is deterministic: write the rule.
- The label does not exist yet and cannot be collected: collect
  data first, or reframe to a prediction whose outcome is observed.
- The decision does not change with the prediction: a forecast
  nobody acts on is decoration.
