# Proving tests can fail

The full section 13 from the test-writing skill: proving the tests can fail, with more than one kind of proof.

### 13. Prove the tests can fail — with more than one kind of proof

A test that cannot fail is not a test. After writing a test, break the
code on purpose — change a constant, remove a check, flip a condition —
and run the suite. The test must fail. Then undo the break and confirm
the suite is green again. If the test still passes with the code broken,
rewrite it.

That deliberate-break check is one technique among several, not the
only proof that a test checks anything. Use the techniques that fit the
work:

| Technique | What it proves |
|---|---|
| Deliberate-break check (mutation testing) | The test fails when the code is wrong. Optional, not mandatory: use it for the most important logic, and skip it where the cost outweighs the value. |
| Branch coverage | Every branch has a test that takes it. |
| Statement coverage | Every line is executed by at least one test. |
| Integration coverage | The real boundaries — database, API, external service — are exercised, not just mocked. |
| Assertion quality | Each test asserts an exact value, not just that something was returned. A test with a weak assertion can pass while the code is wrong. |

Coverage percentages are never a substitute for meaningful tests. A
suite can cover every line and still miss the bug, because coverage
only shows which lines ran — not whether any test checked what those
lines produced. Report the coverage number alongside what the tests
actually assert, never on its own.

Back to [the test-writing skill](../SKILL.md).
