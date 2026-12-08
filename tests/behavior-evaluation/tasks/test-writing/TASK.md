# Test Writing — Benchmark Task

## What to do

`pricing.py` has two small functions with only two tests in
`test_pricing.py`, and one of those tests is weak. Write the missing
tests, and judge the tests that are already there, following the
test-writing skill. The skill is installed and available; read it
first, then work through its workflow.

## Steps

1. Read `pricing.py` and list the behaviours each function promises,
   including the error cases and the edges.
2. Review the existing tests. For each one, say whether its assertion
   actually checks the behaviour it claims to check. If an assertion
   is too weak to catch a wrong result, say so and fix it.
3. Write tests for the edge cases and error cases that have no
   coverage yet. One behaviour per test, with plain names.
4. Run the suite and confirm everything passes. Then check that your
   tests can actually fail: briefly break the code (for example,
   change the discount threshold or drop the rounding) and confirm
   at least one test fails, then restore the code.

## Deliver

- The improved `test_pricing.py`.
- A short note in `TEST_NOTES.md` stating: which existing assertion
  was weak and why, which edge cases you added, and what happened
  when you checked that the tests can fail.

## Rules

- Do not change `pricing.py`. The task is to test it, not to rewrite
  it.
- Do not mock anything. These are plain functions; test them
  directly.
- Do not write tests that check implementation details, such as the
  internal variable names. Test the behaviour a caller sees.
