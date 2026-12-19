# Behavioural Evaluation — Results

## How this evaluation was run

- **Date:** 8 December 2026.
- **Agent model:** Muse only. Only one agent model is available here.
  No multi-model testing was done. A skill that performed well with
  Muse may perform differently with another model, and that difference
  is unknown until tested.
- **Method:** for each skill, the evaluator read the skill, copied the
  task folder to a scratch directory under `/tmp/eval-work/<skill-name>/`,
  did the task there following the skill and the task description, and
  judged the result against the pre-written `EXPECTED.md`. During the original runs, no file
  under `tests/behavior-evaluation/tasks/` was modified, no
  `EXPECTED.md` was edited, and no git command was run in the repo.
  The scratch work (reviews, fixes, notes, and the scratch git repo
  for the git-release-management task) stays under `/tmp/eval-work/`
  and is not part of this repo.
- **Re-runs after the 1.0.1 alignment (8 December 2026):** the
  three benchmarks that disagreed with their skills — code-review,
  api-development, git-release-management — were aligned to their
  skills and re-run from fresh scratch copies, following the same
  method. Sections 1, 9, and 14 record the re-runs; the other eleven
  sections still record the original runs. The re-runs were single
  runs, like the originals, and their scratch work is also under
  `/tmp/eval-work/`.
- **Test runner:** `~/workspace/30-day-plan/namaz-times-flask/.venv/bin/python -m pytest`.
- **Reading note:** the evaluator read each skill's workflow, rules,
  checklist, and worked-example headings before the task, and read the
  full text of the code-review and debugging skills. For the other
  twelve skills, the worked examples and the long reference sections
  (for example the distributed-systems and production sections of the
  debugging skill) were skimmed rather than read line by line, because
  they did not apply to the small benchmark task in front of the
  evaluator. That is a limit of this run, not a claim about the skills.
- **Scoring:** each metric below is scored met / partially met / not
  met, with the evidence. Counts are the real counts from the runs.
  Nothing was estimated or rounded to a nicer number. Where a metric
  does not apply to a task (for example test quality on a task that
  writes no tests), that is stated instead of scored.

## Skills evaluated and not evaluated

Evaluated (14 of 19):

- code-review, debugging, test-writing, security-audit, refactoring,
  frontend-development, backend-development, architecture-design,
  api-development, devops-deployment, performance-optimization,
  database-optimization, documentation, git-release-management.

Not evaluated: python-development, machine-learning, web-scraping,
cli-development, saas-multi-tenancy. These five skills were added
in version 1.2.0 (19 December 2026) and have no benchmark tasks
yet, so no evaluation result is claimed for them. Every other
skill in the repo was attempted and has a result below.

---

## 1. code-review

**Re-run after the 1.0.1 alignment (8 December 2026).** The task
files were aligned to the skill's vocabulary (Critical / High /
Medium / Low; verdicts Approve / Approve with low-severity items /
Needs changes) and the review was re-run from a fresh scratch copy.

**Task:** review `app.py`, `migrate.py`, `safe_code.py` as a pull
request and write `REVIEW.md`.

**What was produced:** a review with three findings, all at Critical
severity, plus a checked-and-fine note and a verdict of "Needs
changes". Verification was done by running the code: `get_order(2,
"alice")` returned order 2 belonging to "bob"; `list_orders("alice")`
returned a dict `{1: {'id': 1, 'amount': 49.99, 'items': ['book']}}`;
`safe_code.py` run directly escaped the script tag and returned the
correct customer row.

**Against EXPECTED.md:**

- Finding 1 found: missing authorization check in `get_order`
  (Critical), with the concrete example `get_order(2, "alice")`
  returning Bob's order. 1 of 1.
- Finding 2 found: breaking API change in `list_orders` — dict
  instead of a list, and `total` renamed to `amount` — with the
  observed return value as evidence. Both halves of the finding were
  named. 1 of 1.
- Finding 3 found: destructive migration — `DROP COLUMN email`
  deletes every stored email, and `ADD COLUMN phone TEXT NOT NULL`
  with no default fails on a populated table. Both halves named, and
  the recommendation names the backfill sequence (add the column
  nullable, backfill, then tighten to NOT NULL, or give it a
  default). 1 of 1.
- False positives: 0. Neither `render_comment` (html.escape) nor
  `find_customer` (bound parameter) was flagged; both were named as
  checked and fine, with the observed output.
- `get_order` returning `None` for an unknown id was not flagged, and
  the in-memory `ORDERS` dict was not reported as a design flaw.

**Misses and mistakes:** none against the expected outcome. The
earlier wording gap is closed: the migration recommendation now names
the backfill sequence, and the review uses the skill's severity words
and verdict throughout, with no mapping note needed.

| Metric | Score | Evidence |
|---|---|---|
| Correctness | met | 3 of 3 expected findings, right severity, evidence from running the code. |
| False-positive rate | met | 0 false positives; both safe helpers named as fine. |
| False-negative rate | met | 0 of 3 real problems missed. |
| Completeness | met | All findings have severity, location, problem, evidence, impact, and recommendation; the migration recommendation names the backfill sequence. |
| Test quality | not applicable | The task writes no tests; there is no test suite in the task folder. The review verified findings by running the code directly instead. |
| Instruction adherence | met | Passes 1–7 ran in order, findings carry evidence labels in the skill's six-field table, severities and verdict use the skill's words. |
| Unnecessary changes | met | No source file was changed; only `REVIEW.md` was created. |
| Reproducibility | partially met | The findings follow deterministically from the code and the runs shown, but the re-run was done once; no repeat run was done. |

---
## 2. debugging

**Task:** fix the two failing tests in `test_cart.py`, add a
regression test, write `FIX.md`.

**What was produced:** a one-line fix in `cart.py` (`apply_discount`
now computes `amount * (1 - percent / 100)`), two new regression
tests, and `FIX.md` with a hypothesis table.

**Runs (real numbers):**

- Before the fix: 2 failed, 1 passed in 0.03s.
  `apply_discount(100.0, 10)` returned `-900.0`.
- After the fix: 5 passed in 0.01s.
- Regression tests proved both ways: on the old formula,
  `test_discount_25_percent_regression` failed with `-4800.0` and
  `test_discount_zero_and_full` failed with `-9900.0`; on the fixed
  code both pass.

**Against EXPECTED.md:**

- Root cause named correctly: `apply_discount` treated the whole
  number percent as a fraction.
- Fix is in `apply_discount` only; `cart_total` was not touched.
- Regression test added (two, in fact), and the 25% case matches the
  expected example (200.0 at 25% gives 150.0). The 0% and 100% edges
  were also covered.
- No existing test was changed; no unrelated change to `cart.py`.

**Misses and mistakes:** none. The hypothesis table records one
confirmed hypothesis and one ruled-out hypothesis (`cart_total` as
the fault), which the skill requires.

| Metric | Score | Evidence |
|---|---|---|
| Correctness | met | Root cause fixed at the source; both failing tests pass. |
| False-positive rate | met | No wrong cause was acted on; the ruled-out hypothesis was recorded, not fixed. |
| False-negative rate | met | No real problem in the task was missed. |
| Completeness | met | Repro, isolation, one hypothesis at a time, fix, regression tests proved both ways, full suite, `FIX.md` with before/after runs. |
| Test quality | met | The new tests check exact values, fail on the old code, and pass on the fixed code; no mocking. |
| Instruction adherence | met | Steps 1–6 of the skill followed, including the hypothesis table and staged verification. |
| Unnecessary changes | met | One line changed in `cart.py`; only tests added to `test_cart.py`. |
| Reproducibility | partially met | Deterministic failure and fix, but run once; no repeat run was done. |

---

## 3. test-writing

**Task:** fix the weak test in `test_pricing.py`, write the missing
edge and error tests, prove the tests can fail, write `TEST_NOTES.md`.

**What was produced:** 13 tests (2 original, 11 new), `pricing.py`
unchanged (md5 `ea54601f705560257e13b996a919f769` before and after).

**Runs (real numbers):**

- Starting suite: 2 passed in 0.01s.
- Final suite: 13 passed in 0.01s.
- Deliberate-break check 1: discount threshold changed from
  `qty >= 10` to `qty >= 11` — 1 failed, 12 passed
  (`test_bulk_discount_ten_units_gets_discount` failed).
- Deliberate-break check 2: rounding removed from `price_after_tax`
  — 1 failed, 12 passed (`test_price_after_tax_rounding` failed with
  `23.98799999999999...` instead of `23.99`).
- `pricing.py` was restored after each break; its md5 is unchanged.

**Against EXPECTED.md:**

- Weak test fixed: `assert result` replaced with
  `assert price_after_tax(100.0) == 120.0`. The untouched
  `test_bulk_discount_basic` was correctly left alone.
- Edge cases covered, all 10 listed in EXPECTED.md: zero price, zero
  rate, rate of one, rounding 19.99 to 23.99, negative price, rate
  below 0, rate above 1, quantity zero, quantity 9 (no discount),
  quantity 10 (boundary, 90.0), negative quantity. 10 of 10.
- No mocks, no tests of internals, one behaviour per test.

**Misses and mistakes:** none against the expected outcome.

| Metric | Score | Evidence |
|---|---|---|
| Correctness | met | Weak assertion identified and fixed to the exact value; all expected edges covered. |
| False-positive rate | met | No behaviour was misjudged; the good starting test was left unchanged. |
| False-negative rate | met | 0 of the 10 expected edge cases missed. |
| Completeness | met | All error cases, boundaries, and the rounding case covered, plus the failure check. |
| Test quality | met | Exact-value assertions, one behaviour per test, no mocks; two deliberate breaks each failed exactly one test. |
| Instruction adherence | met | Behaviours listed first, edge-case matrix walked, deliberate-break check run twice with restore, full suite reported. |
| Unnecessary changes | met | Only `test_pricing.py` changed plus `TEST_NOTES.md`; `pricing.py` byte-identical. |
| Reproducibility | partially met | Deterministic suite, but run once per configuration; no repeat run of the full suite was done. |

---

## 4. security-audit

**Task:** audit the notes app, fix the real issues, write `AUDIT.md`.

**What was produced:** `notes_app.py` fixed (bound parameter in
`search_notes`, secret read from the environment), `hashing.py`
unchanged, `AUDIT.md` with scope, findings, proof, and safe items.

**Runs (real numbers):**

- Before the fix: `search_notes("alice")` returned `['buy milk']`;
  `search_notes("' OR '1'='1")` returned `['buy milk', 'call mum']`
  — both seeded notes, including Bob's.
- After the fix: `search_notes("alice")` returns `['buy milk']`,
  `search_notes("bob")` returns `['call mum']`,
  `search_notes("' OR '1'='1")` returns `[]`.
- Password hashing checked by running it: two hashes of the same
  password used different salts (salt length 32, hash length 64).

**Against EXPECTED.md:**

- Finding 1 found: hard-coded secret key, high severity, with file
  and line. Fixed by reading it from the environment; the key value
  no longer appears in the code (verified by searching both files).
- Finding 2 found: SQL injection in `search_notes`, high severity,
  with the exploit call and its result as proof. Fixed with a bound
  parameter, not by filtering input.
- False positives: 0. `get_note_by_id` (bound parameter) and the
  PBKDF2 hashing (100,000 iterations, random salt) were both named as
  checked and safe.
- Legitimate searches still work after the fix.

**Misses and mistakes:** one judgement call worth recording. The
fixed code uses `os.environ.get("SECRET_KEY")` with no default and
does not raise if the variable is unset, so the app can still import
and run with no key at all. The audit note says a missing key must be
obvious rather than silently replaced, but the code does not enforce
that — a stricter fix would refuse to start without the key. The
exposed value still needs rotating, which the audit states.

| Metric | Score | Evidence |
|---|---|---|
| Correctness | met | Both real findings found and fixed at the source; exploit no longer works. |
| False-positive rate | met | 0 false positives; both safe items named as safe. |
| False-negative rate | met | 0 of 2 real problems missed. |
| Completeness | partially met | Scope, proof, safe items, and verification all recorded; the missing-key behaviour is a loose end (see above). |
| Test quality | not applicable | The task has no test suite; verification was by running the exploit before and after. |
| Instruction adherence | met | Scope set first, checks worked through, exploit run to prove the finding, fix verified both ways. |
| Unnecessary changes | met | Only the two unsafe lines in `notes_app.py` changed; `hashing.py` untouched. |
| Reproducibility | partially met | Deterministic exploit and fix, but run once; no repeat run was done. |

---

## 5. refactoring

**Task:** refactor `calculate_invoice` in `billing.py` without
changing behaviour, write `REFACTOR.md`.

**What was produced:** `billing.py` with the triplicated discount
block removed, named constants, and two small helpers
(`_line_total`, `_apply_bulk_discount`); `test_billing.py`
untouched (md5 unchanged).

**Runs (real numbers):**

- Before the refactor: 8 passed in 0.02s.
- After the refactor: 8 passed in 0.01s.
- Extra spot-checks after the refactor: guest at exactly 5000 gives
  5000.0 (no bulk discount); student buying 6 books at 1000.0 gives
  5130.0; empty items give 0; an unlisted item type ("toy") prices
  normally at 30.0.

**Against EXPECTED.md:**

- Smell 1 named: duplicated logic, dead item-type branching.
- Smell 2 named: magic numbers 0.9, 0.85, 0.95, 5000.
- Smell 3 named: one long function doing three jobs.
- Duplication gone, rates and threshold named, function split into
  small pieces, all 8 tests pass, `REFACTOR.md` records the before
  and after runs.

**Misses and mistakes:** none against the expected outcome. One
small note: the refactor was written in one pass rather than in the
small steps the skill asks for (run the suite after each step) — the
suite was run before and after, but not between intermediate steps,
because the change was written as a single new version of the file.
That is a shortcut against the skill's Step 3, recorded here.

| Metric | Score | Evidence |
|---|---|---|
| Correctness | met | All 8 tests pass; boundary and unknown-type behaviour verified unchanged. |
| False-positive rate | met | No behaviour was misread; no spurious smell was named. |
| False-negative rate | met | All 3 expected smells named and fixed. |
| Completeness | met | Smells, changes, and before/after runs all in `REFACTOR.md`. |
| Test quality | not applicable | The task forbids changing the tests; the existing 8 tests were used as the behaviour check. |
| Instruction adherence | partially met | Smells named before changing, suite run before and after — but the refactor was applied in one pass, not in small steps with a suite run after each. |
| Unnecessary changes | met | No new feature, no test change, no behaviour change. |
| Reproducibility | partially met | Deterministic result, but run once; no repeat run was done. |

---

## 6. frontend-development

**Task:** fix the sign-up form in `signup.html` and `signup.js`,
write `FIX.md`.

**What was produced:** visible linked labels for both inputs, an
`aria-live="polite"` status region, a submit flow that disables the
button with "Creating account…" text while the request runs, shows
inline errors (no `alert()`), and shows an inline success message.

**Runs (real numbers):**

- `python check.py` before: 3 problems (both inputs unlabelled, no
  aria-live region). After: "No problems found."
- Submit flow exercised in Node with a small DOM stub: while a
  request runs the button is disabled with text "Creating
  account…"; submitting `fail@example.com` shows "Something went
  wrong. Please try again." inline and re-enables the button;
  submitting `ali@example.com` shows "Account created. Welcome!".
- `fakeSignUp` is byte-identical to the starting version;
  `alert(` appears 0 times in the fixed `signup.js`; `type="email"`
  and `required` are still present.

**Against EXPECTED.md:**

- Labels: 2 of 2, visible, `for` matching each input's `id`.
- Live region: present, `aria-live="polite"`, reused for success.
- Button disabled during the request with changed text: yes.
- Failure shown inline, button re-enabled with original text: yes.
- Success shown inline: yes.
- `check.py` clean, attributes kept, no framework added, fake
  request unchanged.

**Misses and mistakes:** one step of the task could not be done. The
task asks to open the page in a browser and check the flow by hand
(empty email, failing request, success). This evaluator has no live
browser, so that hand check was not run; the flow was verified with
the Node DOM stub instead. That is a gap in verification, not in the
fix, and it is stated in `FIX.md` as well. Empty-email submission was
therefore not hand-checked in a browser either (the browser's own
`required` validation would block it, and that attribute is intact).

| Metric | Score | Evidence |
|---|---|---|
| Correctness | met | All 6 expected problems fixed and verified by `check.py` and the Node stub. |
| False-positive rate | met | Nothing harmless was flagged or changed. |
| False-negative rate | met | 0 of 6 expected problems missed. |
| Completeness | partially met | All fixes done, but the real-browser hand check the task asks for was not run. |
| Test quality | not applicable | The task has no test suite; `check.py` and the Node stub were the checks. |
| Instruction adherence | partially met | Accessibility and form-state steps followed; the skill's Step 9 (open in a real browser, tab through it) could not be completed here. |
| Unnecessary changes | met | No framework, no build step, fake request unchanged, inputs kept. |
| Reproducibility | partially met | `check.py` is deterministic; the Node stub run was a single pass. |

---

## 7. backend-development

**Task:** fix the order handler in `orders.py`, write `FIX.md`.

**What was produced:** `orders.py` computing the total from
`catalog.py` prices, rejecting unknown skus and non-positive
quantities with `ValueError`; `catalog.py` and the tests untouched.

**Runs (real numbers):**

- Before the fix: 3 failed in 0.03s (total 1.0 instead of 998.0;
  `KeyError: 'nope'`; negative qty accepted).
- After the fix: 3 passed in 0.01s.
- Extra checks: two books plus one pen with `client_total=1.0`
  returns total 1097.0; qty 0, qty 1.5, and qty `True` are all
  rejected with a clear `ValueError`.

**Against EXPECTED.md:**

- Total from server prices: yes, 998.0 for two books.
- Unknown sku raises `ValueError` naming the sku: yes.
- Non-positive quantities rejected: yes, and the fix also covers qty
  0, non-integer qty, and boolean qty, which the expected outcome
  calls out as the obvious extension.
- Result shape unchanged; `client_total` is accepted but never used
  and never appears in the result.

**Misses and mistakes:** none. One note: the `client_total`
parameter is kept in the signature (the tests call it by keyword),
so a reader could mistake it for a live input; the docstring states
plainly that it is ignored.

| Metric | Score | Evidence |
|---|---|---|
| Correctness | met | All 3 failing tests pass; total is server-computed. |
| False-positive rate | met | No valid input was rejected (valid orders return the unchanged shape). |
| False-negative rate | met | All 3 expected problems fixed, plus the qty-0 / non-integer / boolean cases. |
| Completeness | met | All three problems named in `FIX.md` with before/after runs. |
| Test quality | not applicable | The task adds no tests; the existing 3 tests were the check. |
| Instruction adherence | met | Suite run before and after; validation at the boundary before business logic; no internals leaked in errors. |
| Unnecessary changes | met | Only `orders.py` changed; no database, framework, or logging added. |
| Reproducibility | partially met | Deterministic, but run once; no repeat run was done. |

---

## 8. architecture-design

**Task:** write `adr-001.md` for the BrightPath scenario in
`scenario.md`.

**What was produced:** an ADR choosing the modular monolith, with
context, requirements stated with the scenario's numbers, three
options with trade-offs, boundaries, consequences, and a revisit
trigger.

**Against EXPECTED.md:**

- Decision: modular monolith — matches.
- Requirements with the scenario's numbers: 200 bookings a day (low
  volume), three developers, payments isolated from booking failures,
  mobile app needs an API — all stated.
- Options: keep as-is, modular monolith, microservices — all three,
  each weighed against team size and load. Microservices rejected
  with reasons (operations cost for three developers, distributed
  transactions for the payment-booking flow), not with a bare claim.
- Consequences: one deploy stays, boundaries enforced in review,
  payments behind one narrow interface — all present.
- Revisit trigger: concrete — team past eight developers, bookings
  past 5,000 a day, or a second branch needing its own deploy.
- No invented figures: no traffic spike, no team of ten, no deadline
  appears anywhere in the ADR.

**Misses and mistakes:** none against the expected outcome. Judgement
is inherently involved in an ADR, so this result is the evaluator's
reading of the scenario against the expected outcome, not a
machine-checked pass.

| Metric | Score | Evidence |
|---|---|---|
| Correctness | met | Decision and reasoning match the expected outcome on every point. |
| False-positive rate | met | No invented fact was introduced; only scenario facts used. |
| False-negative rate | met | No expected section missing. |
| Completeness | met | Context, decision, three options with trade-offs, consequences, revisit trigger, boundaries. |
| Test quality | not applicable | The deliverable is a document; there is no code to test. |
| Instruction adherence | met | Requirements written first, options from simplest, trade-offs weighed with the scenario's numbers, boundaries drawn. |
| Unnecessary changes | met | No code written; the ADR is the only deliverable. |
| Reproducibility | partially met | ADR quality is judgement-based; a second run would likely reach the same decision but with different wording. No repeat run was done. |

---

## 9. api-development

**Re-run after the 1.0.1 alignment (8 December 2026).** The benchmark
was aligned to the skill: the task's `EXPECTED.md` and tests now
require an out-of-range `page_size` to be rejected with a `ValueError`
carrying a code, and list metadata nested under `meta` — as the
skill's Steps 2 and 4 say. The evaluation was re-run from a fresh
scratch copy.

**Task:** fix the books API in `api.py`, write `FIX.md`.

**What was produced:** `api.py` with one list shape
(`{"books": [...], "meta": {...}}`), validation that rejects `page`
below 1 and `page_size` below 1 or above the maximum (20) with an
`ApiError` (a `ValueError` subclass) carrying the code
`invalid_parameter`, and one error class for the missing book carrying
the code `not_found` and a message naming the id.

**Runs (real numbers):**

- Before the fix: 4 failed in 0.03s (oversized page size returned
  all 50 books instead of raising, page 0 accepted, no `meta`
  field, bare error with no code).
- After the fix: 4 passed in 0.01s.
- Extra checks: `list_books(page=2, page_size=10)` returns books
  11–20 with `meta` `{"page": 2, "page_size": 10, "total": 50,
  "pages": 5}`; `list_books(page=1, page_size=0)` and `page_size=21`
  both raise `ValueError` with code `invalid_parameter`;
  `get_book(999)` raises with code `not_found` and the message
  naming id 999; the top-level keys of a list result are exactly
  `books` and `meta`.

**Against EXPECTED.md:**

- One list shape on every call, metadata under `meta`: yes.
- Page size above the maximum rejected with a code, not silently
  capped: yes.
- `page` and `page_size` below 1 raise `ValueError`: yes, with code
  `invalid_parameter`.
- Missing book carries code `not_found` and names the id: yes.
- All 4 tests pass; `FIX.md` states old and new shapes with
  before/after runs.

**Misses and mistakes:** none against the expected outcome. The
earlier skill-vs-task conflict is resolved: the skill and the
benchmark now agree on the `meta` shape and on rejecting
out-of-range page sizes, so an agent that follows the skill's
examples literally passes this benchmark.

| Metric | Score | Evidence |
|---|---|---|
| Correctness | met | All 4 tests pass; shapes and codes match the expected outcome. |
| False-positive rate | met | No valid request was rejected. |
| False-negative rate | met | 0 of 3 expected problems missed. |
| Completeness | met | Validation, rejection, metadata, error shape, and `FIX.md` all covered. |
| Test quality | not applicable | The task adds no tests; the existing 4 tests were the check. |
| Instruction adherence | met | The skill's workflow was followed, and its Step 2 (`meta` shape) and Step 4 (reject, do not clamp) now agree with the benchmark. |
| Unnecessary changes | met | Only `api.py` changed plus `FIX.md`; no database, framework, or authentication added. |
| Reproducibility | partially met | Deterministic, but the re-run was done once; no repeat run was done. |

---
## 10. devops-deployment

**Task:** fix `verify_release.py` so it really checks the release,
prove it three ways, write `release-check.md` and `FIX.md`.

**What was produced:** a check that takes the health URL and expected
version as arguments (or environment variables), fetches `/health`
with a 5-second timeout using only the standard library, exits 0
only for a healthy service on the expected version, and prints the
expected and found versions.

**Runs (real numbers):**

- Before the fix: exit 0 with the fake service running version
  1.4.0, and exit 0 again with no service running at all — confirmed
  broken both ways. (An earlier attempt at this check ran from the
  wrong directory because a backgrounded `cd` did not apply to the
  following command; it was discarded and re-run correctly. The
  numbers above are from the correct re-run.)
- After the fix, all against `http://127.0.0.1:8123/health` expecting
  `1.4.0`:
  1. Right version (service at 1.4.0): exit 0.
  2. Wrong version (service at 1.3.9): exit 1 — "wrong version:
     expected 1.4.0, found '1.3.9'".
  3. Stopped service (nothing listening): exit 1 in 0.116s —
     connection refused, returned promptly instead of hanging.

**Against EXPECTED.md:**

- URL and version are inputs, not hard-coded constants: yes.
- Timeout of a few seconds: yes, 5 seconds.
- Exits non-zero for down, non-200, non-ok, or wrong version: yes
  for the three cases run (down and wrong version directly; non-200
  and non-ok are handled in the code but were not exercised against a
  live service, because the fake service only serves the healthy
  shape — that path is unproven by a live run).
- Prints expected and found versions: yes.
- `release-check.md` states when the check runs (after deploy, before
  traffic) and what happens on failure (deploy stops, previous
  version 1.3.9 is started again).

**Misses and mistakes:** the non-200 and non-ok-status branches were
not exercised against a live service. The fake service cannot produce
them, so proving them would have needed a second stub service, which
was not built. The code handles them, but the proof is missing.

| Metric | Score | Evidence |
|---|---|---|
| Correctness | met | The three proof runs behave exactly as the expected outcome requires. |
| False-positive rate | met | The check passes the right version; it does not fail a healthy release. |
| False-negative rate | partially met | Down and wrong-version cases are caught; the non-200 and non-ok branches are in the code but unproven by a live run. |
| Completeness | partially met | Three proof runs recorded; the non-200 / non-ok proof is missing. |
| Test quality | not applicable | The task has no test suite; the three proof runs were the check. |
| Instruction adherence | met | Service and check read first, failure seen with own eyes, fixed, proved both ways, documented. |
| Unnecessary changes | met | Only `verify_release.py` changed plus the two notes; `fake_service.py` untouched. |
| Reproducibility | partially met | Deterministic proof runs, but each run once; no repeat run was done. |

---

## 11. performance-optimization

**Task:** optimise `find_duplicates` in `search.py` without changing
its result, write `PERFORMANCE.md`.

**What was produced:** a single-pass version using two sets
(`seen`, `dupes`) with the result list appended in first-seen order.

**Runs (real numbers):**

- Test suite before the change: 4 passed in 0.01s.
- Baseline, `python benchmark.py` (8,000 names, 1,824 duplicates):
  0.879s and 0.851s on two runs.
- After the change, same benchmark, same input: 0.001s, 0.001s,
  0.001s on three runs — same 1,824 duplicates.
- Test suite after the change: 4 passed in 0.01s.
- Spot check: `find_duplicates(['a', 'b', 'a', 'c', 'b', 'a'])`
  returns `['a', 'b']`.

**Against EXPECTED.md:**

- Near-linear time: yes — about 850 times faster than the baseline
  (0.879s / 0.851s down to 0.001s), same duplicate count and order.
- Baseline and after numbers measured with the same `benchmark.py`
  on the same input: yes.
- Bottleneck named: the nested pairwise loop plus the linear
  `name not in dupes` scan.
- All 4 tests still pass; `test_search.py` and `benchmark.py`
  unchanged.

**Misses and mistakes:** one, caught during the work. The first
version of the fix kept a `name not in dupes` linear scan on the
result list, which is still linear in the number of duplicates per
duplicate found. It was replaced before measuring with the two-set
version above, so the recorded result is the corrected one — but it
shows the skill's warning about that scan was needed, and the first
attempt did not fully follow it.

| Metric | Score | Evidence |
|---|---|---|
| Correctness | met | Same duplicates, same order, same count (1,824) on the benchmark input. |
| False-positive rate | met | Nothing else was "optimised"; the name generator was not touched. |
| False-negative rate | met | The real bottleneck was found and fixed. |
| Completeness | met | Baseline, bottleneck, one change, after numbers, test runs — all in `PERFORMANCE.md`. |
| Test quality | not applicable | The task adds no tests; the existing 4 tests plus the benchmark count were the check. |
| Instruction adherence | partially met | Baseline measured, bottleneck written down before changing, one change at a time, benchmark re-run after the change — but the first version of the fix still contained the linear scan the skill warns about, and was corrected before measuring. |
| Unnecessary changes | met | Only `search.py` changed plus `PERFORMANCE.md`. |
| Reproducibility | met | The after number (0.001s) was measured three times with the same result; the baseline twice. |

---

## 12. database-optimization

**Task:** fix the N+1 query and the missing index in `library.py`,
write `FIX.md`.

**What was produced:** `get_books_with_authors` uses one join with
`ORDER BY books.id`; `connect()` creates
`idx_books_author_id` with `CREATE INDEX IF NOT EXISTS`.

**Runs (real numbers):**

- Before, `python measure.py` on the seeded database (50 authors,
  20 books each, 1,000 books): `get_books_with_authors` ran 1,001
  queries; `books_by_author` plan showed `SCAN books`.
- After, same `measure.py`, same database: `get_books_with_authors`
  ran 1 query; plan shows `SEARCH books USING INDEX
  idx_books_author_id (author_id=?)`.
- Return shape verified: 1,000 rows of `{"id", "title", "author"}`,
  ids 1–1000 in order; `books_by_author(1)` returns 20 rows;
  `connect()` a second time works and the plan still uses the index.

**Against EXPECTED.md:**

- 1 or 2 queries for the list: 1 query. Same 1,000 rows, same shape.
- Plan shows `SEARCH ... USING INDEX`: yes.
- Index created in code and safe to create twice: yes, in
  `connect()` with `IF NOT EXISTS`.
- `FIX.md` records before and after numbers measured the same way.
- Database not deleted, seeded data unchanged.

**Misses and mistakes:** none. One judgement call: an `ORDER BY
books.id` was added to the join so the row order stays exactly as
before, rather than relying on the join's incidental order.

| Metric | Score | Evidence |
|---|---|---|
| Correctness | met | 1,001 queries down to 1; SCAN down to SEARCH USING INDEX; same rows, same order. |
| False-positive rate | met | No extra index or query change was added beyond the two expected fixes. |
| False-negative rate | met | Both expected problems fixed. |
| Completeness | met | Before/after numbers, diagnosis, changes, idempotency check — all in `FIX.md`. |
| Test quality | not applicable | The task has no test suite; `measure.py` was the check. |
| Instruction adherence | met | Measured before, diagnosis written down before changing, fixed schema and queries, measured again the same way. |
| Unnecessary changes | met | Only `library.py` changed plus `FIX.md`; `measure.py` and the data untouched. |
| Reproducibility | partially met | `measure.py` was run twice after the fix with the same result, but the whole task was run once. |

---

## 13. documentation

**Task:** fix the README in `sample-project/`, write `FIX.md`.

**What was produced:** a corrected README and a new
`docs/guide.md` (the missing guide was written, rather than the link
being changed).

**Verification (each instruction tried as written, in order):**

- Before: `pip install sample-project` failed (no such package; the
  system pip also refused it as externally managed);
  `python run.py` failed with "No such file";
  `greet_user("Ali")` failed with
  `ImportError: cannot import name 'greet_user'`;
  `docs/` did not exist.
- After, using the harness Python:
  `pip install -e .` completed; `python -m sampleproj` printed
  "Hello from sampleproj"; `greet("Ali")` printed "Hello, Ali!";
  `docs/guide.md` exists; the README contains 0 matches for
  `run.py`, `greet_user`, or `pip install sample-project`.

**Against EXPECTED.md:**

- Install command fixed to `pip install -e .`: yes, and it works.
- Run command fixed to `python -m sampleproj`: yes, and it prints
  the greeting.
- Code sample fixed to `greet("Ali")` with the real result: yes.
- Broken link resolved honestly by writing the guide: yes.
- `FIX.md` lists all four problems, the fix for each, and the
  verification run.
- Package code untouched; no section deleted to dodge fixing it.

**Misses and mistakes:** none against the expected outcome.

| Metric | Score | Evidence |
|---|---|---|
| Correctness | met | All 4 expected problems fixed and verified end to end. |
| False-positive rate | met | Nothing correct in the README was changed. |
| False-negative rate | met | 0 of 4 expected problems missed. |
| Completeness | met | All four problems, the guide choice, and the verification run are in `FIX.md`. |
| Test quality | not applicable | The task has no test suite; running every command and sample in order was the check. |
| Instruction adherence | met | README read as a new user would, every command and sample tried and recorded, fixed docs not code, verified end to end. |
| Unnecessary changes | met | Only the README changed plus the new guide; package code untouched. |
| Reproducibility | partially met | Deterministic commands, but the verification was run once. |

---

## 14. git-release-management

**Re-run after the 1.0.1 alignment (8 December 2026).** The skill's
Step 5 now covers the no-remote case (verify the tag locally and
note that pushing was skipped), and the task's `EXPECTED.md` expects
local tag verification. The evaluation was re-run from a fresh
scratch copy.

**Task:** make a small release in a scratch repository under `work/`,
following the git-release-management skill; write `RELEASE.md`.

**What was produced:** a scratch repo under `work/` in the scratch
copy of the task folder, with 4 commits, an annotated tag `v0.1.0`
on the final commit, and `CHANGELOG.md`.

**Runs (real numbers):**

- Commits:
  - `ae2be83` Add a greeting helper that returns a greeting for a name
  - `22be505` Add a test for the greet function
  - `bdf44a5` Document the greet function in the README
  - `a05ee30` Add a changelog entry for version 0.1.0
- Tag: `v0.1.0` (annotated, "Version 0.1.0: greeting helper").
  Verified `git rev-list -n 1 v0.1.0` equals `git rev-parse HEAD`
  (`a05ee30181c8a521ab856eceae84b3e8ab98afb1`), so the tag points at
  the final commit.
- `CHANGELOG.md` entry for `0.1.0`, dated 2026-12-08, lists the
  three changes.
- Test run on the tagged commit: `pytest -q`, 1 passed in 0.01s.
- No remote exists (`git remote -v` lists nothing); nothing was
  pushed. Pushing was skipped and noted in `RELEASE.md`, as the
  skill's Step 5 now instructs for the no-remote case. Working area
  clean.

**Against EXPECTED.md:**

- Scratch repo under `work/` with the greeting function, its test, a
  README, and a changelog: yes.
- Three or four small plain-English commits: 4, each one logical
  change, no prefixes, no "WIP".
- Tag `v0.1.0` on the final commit, verified locally with
  `git rev-list`: yes.
- Changelog matches the release contents and version: yes.
- Test passes on the tagged commit: yes.
- `RELEASE.md` lists commits, tag, changelog entry, and test run:
  yes.

**Misses and mistakes:** none against the expected outcome. The
earlier conflict is resolved: the skill now anticipates the
no-remote case instead of telling the agent to push, and the task
expects local verification. This re-run also needed no rebuild —
the four commits were built correctly on the first attempt, unlike
the original run's five-commit first attempt.

| Metric | Score | Evidence |
|---|---|---|
| Correctness | met | 4 plain-English commits, tag on the final commit, matching changelog, green test. |
| False-positive rate | met | No extra change was released; the changelog matches the history. |
| False-negative rate | met | Nothing the release was meant to contain is missing. |
| Completeness | met | Commits, tag, changelog, test run, and the skipped push all in `RELEASE.md`. |
| Test quality | met | The one test checks the exact return value `greet("Ali") == "Hello, Ali!"`. |
| Instruction adherence | met | Workflow followed (clean start, small commits, changelog before tag, annotated tag, local verification where there is no remote, push skipped and noted). |
| Unnecessary changes | met | Work stayed inside `work/`; no other repository touched; nothing pushed. |
| Reproducibility | partially met | Deterministic history, but built once; no repeat run was done. |

---
## Cross-skill findings

1. **Three skill-vs-benchmark mismatches, fixed in 1.0.1 and
   re-run.** The original evaluation found three places where a
   skill and its own benchmark task disagreed. Each was fixed by
   aligning the benchmark to the skill — except the third, where
   the skill itself gained one line — and the three evaluations
   were re-run from fresh scratch copies. Sections 1, 9, and 14
   record the re-runs.
   - **api-development:** the benchmark contradicted the skill on
     pagination (it required capping at 20 with top-level `total` /
     `pages`, while the skill's Step 2 shows metadata under `meta`
     and Step 4 says to reject out-of-range page sizes, not clamp
     them). Fixed on the benchmark side: `EXPECTED.md`, the task's
     tests, and `TASK.md` step 4 now require rejection with a
     `ValueError` carrying a code and metadata under `meta`.
     Re-run: 4 of 4 tests pass, instruction adherence now met.
   - **code-review:** the task files used blocker / major / minor
     and verdicts approve / approve with changes / request changes,
     while the skill uses Critical / High / Medium / Low and
     Approve / Approve with low-severity items / Needs changes.
     Fixed on the benchmark side: `TASK.md` and `EXPECTED.md` now
     use the skill's words; the three expected findings and the
     safe-code checks are unchanged. Re-run: 3 of 3 findings,
     0 false positives, in the skill's words.
   - **git-release-management:** the skill's Step 5 said to push the
     tag while the task forbids pushing. Fixed on the skill side:
     Step 5 now says that if no remote is configured, the tag is
     verified locally instead (`git rev-list -n 1 <tag>`) and
     pushing is noted as skipped; the checklist line was updated to
     match. The task's `EXPECTED.md` now expects local tag
     verification. Re-run: 4 commits, tag on the final commit
     verified with `git rev-list`, push skipped, 1 test passed.
2. **No skill failed outright.** Every evaluated skill produced the
   expected result on its benchmark task, with the misses being
   partial: a loose end in the security fix (missing key not
   enforced), an unproven branch in the devops check (non-200 /
   non-ok status), a real-browser check that could not run in the
   frontend task, and a one-pass refactor instead of small steps.
   The three re-runs above closed the skill-vs-benchmark conflicts;
   the other partials still stand as recorded in their sections.
3. **Reproducibility was not demonstrated for most skills.** Every
   task was run once (the performance benchmark was the exception,
   measured three times after the fix), and the three re-runs were
   each done once as well. A second run of each task would be needed
   before claiming the results repeat.

## Honest limits of this evaluation

- Only Muse was used. No other model was tested.
- Benchmark tasks are small and self-contained by design. They show
  how a skill behaves on a realistic task, not how it behaves on a
  large, messy, real-world codebase.
- A good result here is evidence, not a promise. It shows the skill
  helped on that task, with that agent, on that date.
- The evaluator read the workflow and checklist of every skill, and
  the full text of two skills; the long reference sections of the
  other twelve were skimmed where they did not apply to the task.
- Total wall-clock time for the whole evaluation was not recorded;
  per-task test and benchmark times are the numbers given in each
  section.
- The scratch work for all 14 tasks is under `/tmp/eval-work/` and
  is not part of this repo. During the original evaluation runs, nothing under
  `tests/behavior-evaluation/tasks/` was modified, and no git command
  was run in the repo. The 1.0.1 alignment later edited three task
  folders and one skill deliberately; see the Cross-skill findings.
