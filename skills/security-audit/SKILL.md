---
name: security-audit
description: Use when checking a system for security weaknesses — threat modeling, authentication, authorization, input handling, secrets, dependencies, configuration, and data protection — before the system ships or after a suspected issue.
---

# Security Audit

Audit a system the way a careful security reviewer would: decide what
you are protecting and from whom, check each risk with a concrete
test or a read of the code, and report only findings you verified,
ranked by how much damage they can do.

## When to use

Use this skill when:

- A system is about to ship and needs a security check.
- A new feature touches login, payments, user input, file handling,
  or anything that runs a command or a query.
- A suspected vulnerability, a leaked secret, or a strange log entry
  needs investigating.
- Dependencies, configuration, or data handling need a review.
- A past incident needs a check that the same weakness is gone.

## When not to use

Do not use this skill when:

- The task is to fix a known bug without a security angle. Use
  [the debugging skill](../debugging/SKILL.md).
- The task is to review a single code change for correctness and
  style. Use [the code-review skill](../code-review/SKILL.md) — it
  already runs security passes on the diff.
- The task is to build a new feature securely from scratch. Use
  [the backend-development skill](../backend-development/SKILL.md)
  or [the frontend-development skill](../frontend-development/SKILL.md),
  and audit the result afterwards.
- The task is a penetration test against a live production system.
  That needs explicit permission, a defined scope, and a human in
  charge. This skill does not authorise it.

## Workflow

### Step 0 — Inspect the project before auditing anything

Before testing a line, read what is already there:

- Existing conventions, architecture, and where sensitive code lives:
  login, payments, user input, file handling, and anything that runs
  a command or a query.
- Framework and dependency versions in use, and what they already
  protect. Never assume a framework, library, or tool; read the
  project files and see what is actually there. A framework that
  escapes output by default does not have the hole a generic
  checklist assumes.
- Testing infrastructure, CI/CD configuration, and relevant docs.
- What data the system holds, who may see it, and where it is stored
  and sent.

If any of this is unclear, read more before auditing. An audit built
on a wrong assumption about the project produces false alarms and
misses real holes.

### Step 1 — Set the depth and the scope

Depth adapts to complexity and risk. Say which depth you chose and why,
in one sentence, at the top of your report.

- Narrow and low risk (one new endpoint, one new form): check the
  passes that apply to that change.
- Ordinary audit (a feature, a service, a release): run every pass
  below.
- Wide blast radius (auth, payments, a public API, personal data):
  run every pass, trace every caller, verify each finding with a
  concrete check, and test the fix.

Write the scope down first: which code, which routes, which data, and
what is explicitly out of scope. An audit with no written scope
drifts, and a finding outside the scope is reported as a note, not
as a verdict.

### Step 2 — Model the threats

Before checking anything, answer in writing: what is protected,
from whom, the worst realistic outcome, and where untrusted data
enters. The four questions and the full detail are in
[the threat-modeling reference](references/threat-modeling.md).
The threat model decides where to look hardest.

### Step 3 — Check authentication

Check the points in [the authentication reference](references/authentication.md):
public vs protected routes, login resistance, password storage,
sessions and tokens, password reset and recovery, and
multi-factor authentication where the project offers it.

### Step 4 — Check authorization

Check the points in [the authorization reference](references/authorization.md):
role and permission checks before the action, on the server, on
every path; per-resource checks; privilege escalation through
request fields; tenant isolation; and admin-only access.

### Step 5 — Check input validation and injection

For every place untrusted data reaches a dangerous sink, check the
sink. The sinks and what to check are in
[the input-validation reference](references/input-validation.md):
SQL injection, cross-site scripting, command injection, path
traversal, unsafe deserialization, server-side request forgery,
and file uploads.

For each sink, confirm the finding with a concrete check: run the
input, read the code path, or both. A pattern that looks dangerous
but cannot be reached is a note, not a finding.

### Step 6 — Check secrets and configuration

Check the points in
[the secrets-and-configuration reference](references/secrets-and-configuration.md):
no credential in source, tests, example files, or shipped config;
a real secret scan, not only a look by eye; debug mode, error
pages, headers, and cookies in production; default credentials
changed; no secrets in logs; and old accounts and keys removed.

### Step 7 — Check dependencies

List the dependencies and their versions from the project's own
lock file, and check them against a vulnerability source the
project trusts. The full detail is in
[the dependencies reference](references/dependencies.md): reporting
each known vulnerability, judging unmaintained dependencies, and
the update path for each fix.

### Step 8 — Check data protection

Check the points in
[the data-protection reference](references/data-protection.md):
collection only where needed, encryption in transit and at rest,
backups protected like live data, deletion on schedule, and no
personal data in responses, error messages, or logs.

### Step 9 — Test the security, do not only read it

Try the attack, safely, against a local or test instance — never
against live production data or a live system you do not own.
[The security-testing reference](references/security-testing.md)
lists what to try: bad input to each sink, protected routes
without logging in, and another user's record while logged in as
a different user.

Confirm each finding with a concrete check, and label it by how
it was established (see the evidence labels below). A finding
you only read about is static inspection, not a confirmed test
result. After a fix, re-run the same check and confirm the attack
no longer works. A fix that was never re-tested is an assumption.

### Step 10 — Report and verify before reporting

Report findings as a table with one row per finding, using exactly
these fields, then counts, then a verdict.

| Severity | Location | Problem | Evidence | Impact | Recommendation |
|---|---|---|---|---|---|
| Critical | `app.py:42` | ... | ... | ... | ... |

Each field means:

- **Severity** — Critical, High, Medium, or Low, using the
  definitions below.
- **Location** — file and line.
- **Problem** — what is wrong, in one sentence.
- **Evidence** — why this is a valid finding: the code you read, or
  the test you ran and what it showed. Include the evidence label:
  confirmed by executing a test, found by static inspection, or
  potential risk needing verification.
- **Impact** — what could happen if it is left as it is.
- **Recommendation** — how to fix it, concretely.

Severity levels:

| Severity | Definition |
|---|---|
| Critical | A security hole that is reachable now: data loss, money moved, accounts taken over, or secrets exposed. Must fix before shipping. |
| High | A likely exploitable weakness, or a missing control on sensitive code. Must fix before shipping unless the owner gives a written reason not to. |
| Medium | A weakness that needs another condition to matter, or a control that is weak but present. Should fix, but it does not block shipping on its own. |
| Low | Hardening only. Fix it if it is cheap, or leave it. |

Counts by severity: Criticals: n, Highs: n, Mediums: n, Lows: n.

Verdict, exactly one of:

- **Pass** — no findings at all.
- **Pass with low-severity items** — only Low findings, nothing else.
- **Needs changes** — at least one Critical or High finding, or
  enough Medium findings that the system is not ready as it stands.

## Evidence labels

Label every finding by how it was established, and never blur the
labels apart:

- **Verified fact** — you ran a test, a request, or a reproduction
  and saw the behaviour. Say which command you ran and what it
  showed.
- **Observation** — you read the code and the finding follows from
  what is there. Say which file and lines.
- **Hypothesis** — a likely explanation you have not confirmed. Say
  what would confirm or rule it out.
- **Recommendation** — what you suggest doing, based on the facts
  and observations above.
- **Unverified assumption** — something you assumed because the
  project did not say. State it, so it can be corrected.

Never fabricate a test result, an execution result, or a repository
finding. If you did not run it, say so. Never report a guess as a
finding.

## Output format

Report the audit in this shape:

1. **Depth and scope** — which depth from Step 1, what was in scope,
   and what was out of scope.
2. **Threat model** — what is protected, from whom, and the worst
   realistic outcome.
3. **Findings table** — one row per finding, in the six-field format
   above.
4. **Counts by severity and verdict** — exactly one verdict.
5. **Fix verification** — for each fixed finding, the check that was
   re-run and what it showed.
6. **Known limits** — anything you did not check and why, and any
   unverified assumption you made.

## Worked example

### Example — A small audit script finds two planted issues

The task: audit a small sample module. It contains two planted
issues — a hardcoded credential and a query built by joining user
input into the SQL string — plus one safe query for comparison.
The full files are in [examples/](examples/README.md):
`sample_vulnerable.py`, `audit_sample.py`, and
`confirm_injection.py`.

The audit script uses the syntax tree. It finds names assigned a
string literal that look like secrets, and it finds `execute()`
calls whose query is built by joining strings — either inline, or
in a variable assigned from a joined string. It deliberately does
not print the secret value: an audit tool that prints secrets into
its own output creates a new leak while reporting one.

Running it on the sample file gives this real output — both planted
issues found, with file and line:

```text
$ python3 audit_sample.py sample_vulnerable.py
sample_vulnerable.py:7: hardcoded secret assigned to ADMIN_PASSWORD (value not shown)
sample_vulnerable.py:17: query built by joining strings instead of parameters
findings: 2
```

The query finding was then confirmed by actually running the attack,
not only by reading the code. `confirm_injection.py` runs the same
input through the vulnerable function and the safe one:

```text
normal lookup: [('Ali', 'ali@example.com')]
injection lookup: [('Ali', 'ali@example.com')]
safe lookup with the same input: []
```

The injection input was `' OR '1'='1`. Through the vulnerable
function it returns the row; through the parameterised function it
returns nothing. That turns the finding from static inspection into
a confirmed test result.

Running the same script on a clean file — the order handler from
[the backend-development skill](../backend-development/SKILL.md),
copied to `examples/backend_handler.py` so this skill stays
self-contained — gives this real output:

```text
$ python3 audit_sample.py backend_handler.py
findings: 0
```

The audit findings, in the report format:

| Severity | Location | Problem | Evidence | Impact | Recommendation |
|---|---|---|---|---|---|
| Critical | `sample_vulnerable.py:7` | A credential is written in source code. | Found by static inspection: the syntax-tree scan reported a hardcoded secret assigned to `ADMIN_PASSWORD` at line 7. | Anyone who can read the repo can log in as the admin. | Move the credential to an environment variable or a secret store, rotate it, and remove it from the repo history. |
| Critical | `sample_vulnerable.py:17` | User input is joined into a SQL query, so a caller can change the query. | Confirmed by executing a test: the input `' OR '1'='1` returned the row through the vulnerable function and nothing through the parameterised one. | A caller can read, change, or delete data they should not reach. | Use a parameterised query, as `find_user_by_name_safe` already does. |

Counts: Criticals: 2, Highs: 0, Mediums: 0, Lows: 0. Verdict: needs
changes. The safe function in the same file shows the fix is already
known in the codebase — the vulnerable function should follow it.

Run every example with `bash validate.sh` from this skill's folder.

## Checklist

Complete every item before reporting done.

- [ ] Step 0 ran: project conventions, architecture, framework and
  dependency versions, testing infrastructure, and CI/CD config
  were checked, not assumed.
- [ ] The depth and the scope were set, written down, and stated in
  one sentence.
- [ ] The threat model is written down: what is protected, from
  whom, and the worst realistic outcome.
- [ ] Authentication was checked: public vs protected routes, login
  resistance, password storage, sessions, tokens, and recovery.
- [ ] Authorization was checked: role and permission checks before
  the action, per-resource checks, privilege escalation, and tenant
  isolation.
- [ ] Every input-to-sink path was checked: SQL injection, XSS,
  command injection, path traversal, unsafe deserialization, SSRF,
  and file uploads.
- [ ] Secrets were scanned with a real scan, not only by eye, and
  configuration was checked: debug mode, error pages, headers,
  cookies, defaults, and logs.
- [ ] Dependencies were listed from the lock file and checked
  against a vulnerability source.
- [ ] Data protection was checked: collection, encryption, backups,
  deletion, and what responses and logs return.
- [ ] Each finding was confirmed with a concrete check, or labelled
  as static inspection or a potential risk needing verification.
- [ ] No guess is reported as a finding.
- [ ] The report has the findings table in the six-field format, the
  counts by severity, and exactly one verdict.
- [ ] After a fix, the same attack was re-run and the result is
  reported.
- [ ] Every claim in the report carries its evidence label: verified
  fact, observation, hypothesis, recommendation, or unverified
  assumption.

## Anti-patterns

- **Reporting a guess as a finding.** "This might break if..." is not
  a finding. Run the input, read the code path, and then report what
  you saw.
- **Auditing without a scope.** An audit with no written scope drifts
  into everything and finishes nothing.
- **Applying a generic checklist without checking the framework.** A
  framework that escapes output by default does not have the XSS
  hole a generic checklist assumes. Confirm before reporting.
- **Trusting a scan result without confirming it.** A scanner reports
  patterns; a finding is confirmed only by reading the code path or
  running the input.
- **Printing secrets in the audit output.** An audit tool that prints
  a secret creates a new leak while reporting one.
- **Testing against live production.** Try the attack on a local or
  test instance, never against live data or a system you do not own.
- **Treating a clean scan as proof of safety.** A scan finds known
  patterns; it does not prove the system is free of holes.
- **Raising a hardening note as a Critical finding.** Severity
  follows the definitions in the table, not how strongly you feel
  about it.
- **Fixing a finding without re-testing it.** A fix that was never
  re-tested is an assumption.
- **Adding a dependency to fix a finding that a small change fixes.**
  Prefer the smallest change that removes the risk.

## How to verify before reporting

- Re-read each finding against the code one more time. If the code
  does not support it, drop it.
- Confirm every Critical and High finding has a file and line number.
- Confirm every finding carries its evidence label, and that the
  label is honest: a finding you only read about is static
  inspection, not a confirmed test result.
- Confirm the verdict matches the counts: any Critical or High
  finding means "needs changes"; only Low findings means "pass with
  low-severity items".
- Confirm the scope and the threat model are written down, and that
  findings outside the scope are reported as notes, not as verdicts.
- If a fix was applied, re-run the same attack and report the real
  result. If a check could not be run, say so instead of reporting
  a result.

## Scope and limitations

This skill covers auditing a system for security weaknesses: threat
modeling, OWASP risks, authentication, authorization, input
validation, secrets management, dependency vulnerabilities, secure
configuration, data protection, and security testing. It does not
cover:

- Penetration testing against a live production system, or any
  testing without explicit permission and a defined scope.
- Proving a system is free of vulnerabilities. An audit reduces
  risk; it does not remove it. A clean scan is evidence that known
  patterns were not found, nothing more.
- Reviewing a single code change for correctness and style — see
  [the code-review skill](../code-review/SKILL.md).
- Fixing a known bug without a security angle — see
  [the debugging skill](../debugging/SKILL.md).
- Building a new feature securely from scratch — see
  [the backend-development skill](../backend-development/SKILL.md)
  and [the frontend-development skill](../frontend-development/SKILL.md).
- Legal compliance review, privacy law, or data-protection
  certification. This skill checks technical controls; it does not
  certify compliance.
- Any specific framework, language, or scanner. The examples use
  Python and the standard library, but the guidance applies to the
  stack the project already uses — inspect the project first and
  follow its conventions.

The skill is written for a reviewer who reads the code, runs the
checks, and reports only what was verified. It does not replace
that judgement.

Back to the [skills list](../../README.md).
