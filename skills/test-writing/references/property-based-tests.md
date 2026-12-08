# Property-based tests

The full section 12 from the test-writing skill: property-based tests for invariants.

### 12. Write property-based tests for invariants

Some code has a rule that must hold for every input, not just the
examples you thought of. That rule is an invariant, and a
property-based test checks it against many generated inputs:

- **Invariants.** State the rule first, in one sentence: "formatting
  a price and parsing it back gives the original amount", "sorting a
  list keeps the same elements", "encoding then decoding returns the
  original value". If you cannot state the invariant, do not write a
  property test.
- **Generated inputs.** Generate hundreds of inputs across the range:
  small values, large values, boundaries, empty inputs. The generator
  finds the case you would not have written by hand.
- **Boundary exploration.** Include the boundaries explicitly in the
  generated set — 0, 1, the maximum — because generators alone may
  never hit them.
- **Reproducible seeds.** Use a fixed seed so the same inputs are
  generated on every run. A failing property test must be
  reproducible, or nobody can fix what it found. When a failure is
  found, shrink it: reduce the failing input to the smallest case
  that still fails, and add that case as a plain example test so the
  regression is pinned down.

Property tests do not replace example tests. An example test shows
what the code does for a known input; a property test shows the rule
holds across many inputs. Use both.

### A property-testing library (illustrative only — not run)

A dedicated property-testing library such as Hypothesis can generate
inputs and shrink failures automatically. The example below is
illustrative only — it was not run, and the skill does not require
adding Hypothesis or any other dependency to demonstrate the idea:

```python
# Illustrative only — not run, and no new dependency is required.
from hypothesis import given
from hypothesis import strategies as st


@given(st.integers(min_value=0, max_value=10 ** 9))
def test_format_price_round_trips(cents):
    assert parse_price(format_price(cents)) == cents
```

Back to [the test-writing skill](../SKILL.md).
