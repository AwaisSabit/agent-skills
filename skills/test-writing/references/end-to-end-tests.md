# End-to-end tests

The full section 10 from the test-writing skill: end-to-end tests for the critical user journeys only.

### 10. Write end-to-end tests for the critical user journeys only

End-to-end tests drive the system the way a user does — through the
browser or the app — and check the outcome the user sees. They are the
slowest, most brittle kind of test, so use them sparingly and only for
the journeys that matter most:

- **Critical user journeys.** Sign up, log in, complete a purchase,
  submit a form, view the result. If this journey breaks, the product
  is broken.
- **Browser testing.** Drive a real browser where the behaviour under
  test is in the browser: rendering, navigation, client-side
  validation. Keep the number of browser tests small; most behaviour
  belongs in unit or integration tests.
- **Auth flows.** Log in with valid credentials, log in with wrong
  credentials, log out, and revisit a protected page after the
  session ends. Check what the user sees at each step, including the
  error message.
- **Form validation.** Submit a form with each required field missing,
  with invalid values, and with valid values. Check the error shown
  for each invalid case and the success state for the valid one.
- **Error states.** A page that fails to load, a request that times
  out, a service that is down. The test checks that the user sees a
  clear error, not a blank page or a crash.
- **Cross-browser considerations.** Where the project supports more
  than one browser, run the critical journeys on each supported
  browser. Do not run the whole suite on every browser — that cost
  buys almost nothing over running the critical journeys.

One end-to-end test per critical journey, not one per screen and not
one per edge case. When an end-to-end test fails, first check whether
the failure is in the product or in the test setup — a slow page load
or a changed label is a test problem, not a product bug — and say
which it is.

Back to [the test-writing skill](../SKILL.md).
