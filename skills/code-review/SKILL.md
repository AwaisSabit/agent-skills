---
name: code-review
description: Use when reviewing a code change, pull request, or diff for correctness, security, tests, performance, and style — before the change is merged or reported as done.
---

# Code Review

Review a code change the way a careful senior engineer would: read the
diff, read the code around it, check the tests, and report only findings
you verified in the code.

## When to use

Use this skill when:

- A pull request or diff is ready for review.
- A change is about to be merged and needs a second pair of eyes.
- A bug fix is done and the fix plus its test need checking.
- A change touches security-sensitive code: login, payments, user input,
  file handling, or anything that runs a command or a query.

Do not use this skill when:

- The code does not exist yet. There is nothing to review; write the code
  first, then review it.
- The task is to write new code from scratch. Write it, test it, then
  review it.
- The change is only a version-number bump or a comment edit with no logic
  change. Skim it; a full review adds nothing.

## Review workflow

Run the five passes in this order. Do not skip a pass, and do not report
anything until all five are done.

### Pass 1 — Correctness and logic

Read the diff, then read the surrounding code for every changed line. For
each change, trace what it actually does: what goes in, what comes out,
and what happens on bad input.

Check: empty input, `None`, zero, boundary values, and error paths. Check
that every branch does what its name and comment say it does. Check that
no code is left unreachable or unused.

What good looks like: you can explain, in one sentence per change, what
the change does and why it is right. If you cannot, that is a finding, not
a guess — read more code until you can.

### Pass 2 — Security

Check every one of these. A missing check is a finding.

- Secrets in code: passwords, API keys, tokens, or private keys written
  in source, tests, or example files. Secrets belong in environment
  variables or a secret store, never in the repo.
- SQL or command injection: user input joined into a query, a shell
  command, or a system call. Input must be parameterised or escaped.
- Auth checks on every route: every page and API endpoint that needs a
  logged-in user must check it. A route with no check is a finding even
  if the page looks harmless.
- Unvalidated user input reaching a dangerous sink: `eval`, `exec`,
  shell calls, file paths built from input, or raw HTML built from input.
- Sensitive data in logs: passwords, tokens, or personal data printed to
  logs or error pages.

### Pass 3 — Tests

Check that new behaviour has a test, that the test checks behaviour and
not an internal detail, and that the test can fail. A test that passes
when the code is deleted is not a test. See
[the test-writing skill](../test-writing/SKILL.md) for how to judge that.

Run the test suite yourself. A review that never ran the tests is
incomplete.

### Pass 4 — Performance

Look for new work that grows faster than the data: a loop inside a loop
over the same collection, a database query inside a loop (the N+1
problem), the same expensive call repeated, or a list that grows without
a bound.

What good looks like: no new behaviour that turns slow on realistic
data sizes. Do not demand micro-optimisation; only report a real
slowdown you can explain with the data sizes involved.

### Pass 5 — Readability and style

Names say what things do. Functions do one thing. No commented-out code.
Formatting matches the rest of the file. A reader who has never seen the
code can follow it without asking the author.

Style issues are real findings, but they are the lowest severity. Never
let a style nit hide a logic bug, and never report a style nit as a
Blocker.

## Severity levels

| Severity | Definition |
|---|---|
| Blocker | Wrong behaviour, data loss, or a security hole. Must fix before merge. |
| Major | A likely bug, a missing test for new behaviour, or a real performance problem. Must fix before merge unless the author gives a written reason not to. |
| Minor | A small correctness or clarity issue. Should fix, but it does not block the merge on its own. |
| Nit | Style only. Never a blocker. Fix it if it is cheap, or leave it. |

## Rules

- Verify every finding in the code before reporting it. Read the
  surrounding code and check whether a test already covers it. If you
  cannot verify it, do not report it as a finding.
- Never report a guess as a finding. If you are unsure, say so plainly
  and say what would settle it.
- Never raise a style nit as a Blocker.
- Check the diff AND the surrounding context, not just the changed
  lines. A correct-looking change can break the function that calls it.
- Security checks must include secrets in code, SQL or command
  injection, auth checks on every route, and unvalidated user input
  reaching a dangerous sink.

## Output format

Report findings as a table, then counts, then a verdict.

| File and line | Severity | What is wrong | Why it matters | Suggested fix |
|---|---|---|---|---|
| `app.py:42` | Major | ... | ... | ... |

Counts by severity: Blockers: n, Majors: n, Minors: n, Nits: n.

Verdict, exactly one of:

- **Approve** — no Blockers, Majors, Minors, or Nits.
- **Approve with nits** — only Nits, nothing else.
- **Needs changes** — at least one Blocker or Major, or enough Minors
  that the change is not ready as it stands.

## Worked example

The change under review adds this helper to a shopping-list module:

```python
def add_item(item, basket=[]):
    basket.append(item)
    return basket
```

Running it shows the bug. The second call sees the first call's items,
because the default list is created once and shared by every call:

```text
$ python3 buggy.py
['apple']
['apple', 'banana']
```

The review finding:

| File and line | Severity | What is wrong | Why it matters | Suggested fix |
|---|---|---|---|---|
| `basket.py:1` | Blocker | The default argument `basket=[]` is a single list shared by every call, so items leak from one call into the next. | A caller who asks for a fresh basket gets the previous caller's items. That is wrong behaviour and it is silent — no error is raised. | Use `None` as the default and create a new list inside the function. |

The fixed code:

```python
def add_item(item, basket=None):
    if basket is None:
        basket = []
    basket.append(item)
    return basket
```

Running the fixed version gives a fresh basket on every call:

```text
$ python3 fixed.py
['apple']
['banana']
```

Counts: Blockers: 1, Majors: 0, Minors: 0, Nits: 0. Verdict: needs
changes. After the fix is applied and the test suite passes, the review
passes.

## Checklist

Complete every item before reporting done.

- [ ] All five passes ran, in order.
- [ ] Every finding was verified in the code, with a file and line.
- [ ] No guess is reported as a finding.
- [ ] No style nit is raised as a Blocker.
- [ ] Security checks covered secrets, injection, auth on every route,
  and unvalidated input reaching a dangerous sink.
- [ ] The test suite was run and the result is reported.
- [ ] The report has the findings table, the counts by severity, and
  exactly one verdict.

## Anti-patterns

- **Reporting a guess as a finding.** "This might break if..." is not a
  finding. Read the code, run the case, and then report what you saw.
  If you cannot verify it, say so and move on.
- **Raising a style nit as a Blocker.** A long line is not a security
  hole. Severity follows the definitions in the table above, not how
  strongly you feel about it.
- **Reviewing only the changed lines.** The bug is often in the function
  that calls the changed code, or in the caller that now receives a
  different value.
- **Approving without running the tests.** A green review with a red
  suite is a wrong review.
- **Listing style issues while missing a logic bug.** Run the passes in
  order: correctness first, style last.
- **Reviewing the author's intent instead of the code.** What the author
  meant to write does not matter. What the code does matters.

## How to verify before reporting

- Re-read each finding against the code one more time. If the code does
  not support it, drop it.
- Run the test suite and report the real result, including the count.
- Confirm every Blocker and Major has a file and line number.
- Confirm the verdict matches the counts: any Blocker or Major means
  "needs changes"; only Nits means "approve with nits".
- If a finding is a bug that needs fixing, point the author at
  [the debugging skill](../debugging/SKILL.md). If a finding is a
  missing or weak test, point at
  [the test-writing skill](../test-writing/SKILL.md).

## Scope

This skill covers reviewing a code change: correctness, security, tests,
performance, and style. It does not cover running the application
end to end, load testing, reviewing infrastructure, or proving the code
is free of bugs. A review reduces risk; it does not remove it. The
reviewer must still read the code and run the tests.

Back to the [skills list](../../README.md).
