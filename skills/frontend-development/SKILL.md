---
name: frontend-development
description: Use when building or changing a user interface — components, pages, forms, state, styling, or accessibility — so the result is maintainable, responsive, accessible, and verified in a real browser or check.
---

# Frontend Development

Build interfaces the way a careful frontend engineer would: small
components with clear responsibilities, state that lives in one place,
layouts that work on small and large screens, and accessibility checked
with real tools rather than assumed.

## When to use

Use this skill when:

- Building a new page, component, or form.
- Changing how a page looks, behaves, or handles user input.
- Fixing a layout, responsiveness, or accessibility problem.
- Adding or changing state: what is stored, where it lives, and how
  it updates the screen.
- Adding loading, empty, or error states to a page.
- Reviewing or improving frontend performance, such as slow rendering
  or large bundles.
- Working on a design system: shared components, tokens, or styles.

## When not to use

Do not use this skill when:

- The change is only in server-side code with no visible interface.
  Use [the backend-development skill](../backend-development/SKILL.md)
  instead.
- The task is to design a system or choose an architecture. Use
  [the architecture-design skill](../architecture-design/SKILL.md).
- The task is only to write tests for existing interface code. Use
  [the test-writing skill](../test-writing/SKILL.md).
- The task is a visual design decision (brand, colour palette, logo)
  with no code to write. This skill covers building the interface,
  not choosing the brand.

## Workflow

### Step 0 — Inspect the project before writing anything

Before writing a line, read what is already there:

- Existing conventions: component structure, naming, styling approach,
  and how similar screens are built. New code should match the
  project, not your own habits.
- Framework and dependency versions in use, and what they support.
  Never assume a framework, library, or tool; read the project files
  and see what is actually there.
- The design system, if one exists: shared components, spacing and
  colour tokens, and typography rules. Reuse them instead of inventing
  new styles.
- Testing infrastructure: which test runner, which interface tests
  exist, and how to run them.
- Build and CI/CD configuration, so you know what checks already run.
- Relevant docs: design notes, accessibility requirements, and any
  browser or device support list.

If any of this is unclear, read more before building. An interface
built on a wrong assumption about the project is worse than no
interface.

### Step 1 — Set the depth to the change

Depth adapts to complexity and risk. Say which depth you chose and why,
in one sentence, at the top of your report.

- Small and low risk (a text change, a spacing fix, a label correction):
  make the change, check it in the browser, and run the affected
  tests.
- Ordinary feature or fix (a new form, a new page section, a state
  change): run every step below.
- Wide blast radius (a shared component, a design-system change, a
  navigation or layout change that touches many pages): run every
  step, check every page that uses the changed piece, and verify with
  a real browser and a real screen reader pass where the change
  affects accessibility.

### Step 2 — Design the component structure

- One component, one responsibility. A component that fetches data,
  validates a form, and renders a chart is three components.
- Keep components small enough to explain in one sentence. If you
  cannot, split them.
- Put shared behaviour in shared components; do not copy a component
  and change one line.
- Props go down, events go up. A child component never reaches into
  its parent's state directly.
- Separate presentation from data: a component that renders a list
  should not also decide how the list is fetched.
- Name components after what they show or do, not after how they are
  built: `OrderSummary`, not `OrderDiv`.

### Step 3 — Decide where state lives

- Local state for things only one component cares about: whether a
  menu is open, what is typed in a field before it is submitted.
- Shared state for things more than one component reads or changes:
  the signed-in user, the contents of a cart, the current filter.
  Keep shared state in one place, not copied into several components
  that can drift apart.
- Server state is not local state. Data fetched from the server has a
  loading state, a success state, and an error state; do not store a
  copy of it and forget to update it when the server changes.
- Derive what you can instead of storing it: a total is computed from
  the items, not stored beside them.
- Never store a secret, a token, or a password in frontend state that
  survives the page, such as local storage, unless the project
  already does so deliberately and you have checked why.

### Step 4 — Build responsive layouts

- Design for the smallest screen first, then add room as the screen
  grows. A layout that works at 360 pixels wide and at 1440 pixels
  wide is the goal.
- Use flexible layouts (flexbox, grid) instead of fixed pixel widths
  for the main structure.
- Text must not overflow its container, buttons must stay tappable
  (at least 44 by 44 pixels where the platform expects it), and
  nothing important may sit off-screen at any supported width.
- Images scale with their container and carry an `alt` attribute, or
  an empty `alt` when they are purely decorative.
- Test at real widths, not only at your own screen size. Check the
  narrowest and widest supported widths, and one width in between.

### Step 5 — Make it accessible

Accessibility is not an extra. A page that cannot be used with a
keyboard or a screen reader is unfinished.

- Semantic HTML first: `button` for actions, `a` for navigation,
  `label` for every input, `h1` once per page with headings in order,
  `main`, `nav`, and `footer` landmarks.
- Every input has a visible label linked with `for` and `id`, and an
  error message linked with `aria-describedby` when there is an error.
- Errors are announced: an error region uses `role="alert"`, and
  status updates use `aria-live="polite"`.
- Everything reachable by mouse is reachable by keyboard, in a
  sensible order, with a visible focus indicator. Never remove the
  focus outline without replacing it with something equally visible.
- Colour is never the only way information is shown. An error needs
  text, not only red. A required field needs a label, not only a
  coloured asterisk.
- Contrast meets the project's standard (the usual bar is 4.5 to 1
  for normal text). Check it; do not guess it.
- Verify with a real check: run an automated accessibility check and
  tab through the page yourself. An automated check catches missing
  labels; it does not catch a confusing order or a misleading label.

### Step 6 — Handle forms, loading, and errors

- Validate on the client for fast feedback and on the server for
  truth. Client-side validation is a convenience, never the security
  boundary.
- Show errors next to the field they belong to, in plain words that
  say what is wrong and how to fix it. "Enter a valid email address"
  is useful; "Invalid input" is not.
- Keep the user's input when a submission fails. Never clear a form
  because the server rejected it.
- Disable the submit button while a request is in flight, or ignore
  the second click, so a double click does not submit twice.
- Every screen that waits for data has three states: loading,
  loaded, and failed. A blank screen is not a loading state. A
  failed load says what happened and offers a way to retry.
- An empty list says the list is empty and what to do next, instead
  of showing a blank page.

### Step 7 — Keep it fast

- Render only what changed. Do not re-render a whole list when one
  row changes.
- Do not ship code the page never runs. Split large bundles so a page
  loads only what it needs.
- Images are sized to how they are shown, not larger, and lazy-loaded
  when they sit below the fold.
- Avoid work on every keystroke or scroll event: wait until the user
  pauses (debounce) or limit how often the handler runs (throttle).
- Measure before optimising. A page that feels slow needs a measured
  cause — a large bundle, a slow request, or a heavy render — not a
  guess. Report the measurement, not the feeling.

### Step 8 — Frontend security

- Never trust the client. Anything the browser sends can be changed
  by the caller, so the server must validate and authorise every
  request.
- Escape user content when it is rendered. Do not insert untrusted
  text as HTML. If the framework escapes by default, do not switch
  escaping off without a reason you can state.
- Do not put secrets, API keys, or passwords in frontend code, in
  bundled files, or in the page. Anything shipped to the browser is
  public.
- Links to other sites open with `rel="noopener"` when they use
  `target="_blank"`.
- Forms that change data use the method the server expects (usually
  POST), and respect whatever CSRF protection the project uses.
- For a deeper check, use
  [the security-audit skill](../security-audit/SKILL.md).

### Step 9 — Verify before reporting

- Open the page in a real browser at the narrowest and widest
  supported widths.
- Tab through it with the keyboard. Submit the form with good input,
  bad input, and empty input.
- Run the automated accessibility check and the project's test suite,
  and report the real results.
- If a step could not be run — no browser available, no test runner
  in the project — say so plainly instead of reporting a result you
  do not have.

## Evidence labels

Label everything you report, and never blur the labels apart:

- **Verified fact** — you ran a check, a test, or a browser session
  and saw the result. Say which command or action you ran and what
  it showed.
- **Observation** — you read the code or the rendered page and the
  finding follows from what is there. Say which file or page.
- **Hypothesis** — a likely explanation you have not confirmed. Say
  what would confirm or rule it out.
- **Recommendation** — what you suggest doing, based on the facts
  and observations above.
- **Unverified assumption** — something you assumed because the
  project did not say. State it, so it can be corrected.

Never fabricate a test result, a browser check, or a measurement.
If you did not run it, say so.

## Output format

Report the work in this shape:

1. **Depth chosen** — one sentence: which depth from Step 1 and why.
2. **What changed** — files changed, and what each change does.
3. **Decisions** — where state lives, which components were added or
   reused, and why.
4. **Verification** — the checks you ran and their real results:
   browser widths checked, keyboard pass, accessibility check
   result, test command and result.
5. **Known limits** — anything you did not check and why, and any
   unverified assumption you made.

## Worked example

### Example — An accessible sign-in form

The task: a sign-in form with two fields, email and password, that a
keyboard user and a screen reader user can both use, with errors
announced when they happen.

The form, `signin.html`:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Sign in</title>
</head>
<body>
  <main>
    <h1>Sign in</h1>
    <form id="signin-form" action="/signin" method="post" novalidate>
      <div>
        <label for="email">Email address</label>
        <input id="email" name="email" type="email" autocomplete="email"
               required aria-describedby="email-error">
        <p id="email-error" class="error" role="alert" hidden></p>
      </div>
      <div>
        <label for="password">Password</label>
        <input id="password" name="password" type="password"
               autocomplete="current-password" required
               aria-describedby="password-error">
        <p id="password-error" class="error" role="alert" hidden></p>
      </div>
      <p id="form-status" aria-live="polite"></p>
      <button type="submit" id="submit-btn">Sign in</button>
    </form>
  </main>
</body>
</html>
```

The check script, `check_form.py`, parses the page with the standard
library and asserts the accessibility and structure properties the
form claims:

```python
"""Check the sign-in form for the accessibility and structure
properties the frontend skill's worked example claims."""

import sys
from html.parser import HTMLParser

CHECKS = []


def check(name, ok):
    CHECKS.append((name, ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}")


class FormParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.labels = {}       # for -> label text
        self.inputs = []       # dicts of input attrs
        self.errors = []       # error elements
        self.status = None
        self.buttons = []
        self.in_main = False
        self.saw_main = False
        self.in_h1 = False
        self.h1_text = ""
        self.form_attrs = {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "main":
            self.in_main = True
            self.saw_main = True
        if tag == "h1":
            self.in_h1 = True
        if tag == "form":
            self.form_attrs = a
        if tag == "label" and "for" in a:
            self.labels[a["for"]] = True
        if tag == "input":
            self.inputs.append(a)
        if tag in ("p", "div") and a.get("role") == "alert":
            self.errors.append(a)
        if tag == "p" and a.get("aria-live") == "polite":
            self.status = a
        if tag == "button":
            self.buttons.append(a)

    def handle_data(self, data):
        if self.in_h1:
            self.h1_text += data.strip()

    def handle_endtag(self, tag):
        if tag == "main":
            self.in_main = False
        if tag == "h1":
            self.in_h1 = False


with open("/tmp/frontend_form.html", encoding="utf-8") as f:
    parser = FormParser()
    parser.feed(f.read())

check("page has a main landmark", parser.saw_main)
check("page has exactly one h1", parser.h1_text == "Sign in")
check("form uses method post", parser.form_attrs.get("method") == "post")
check("every input has a matching label",
      all(i.get("id") in parser.labels for i in parser.inputs))
check("every input has an autocomplete value",
      all("autocomplete" in i for i in parser.inputs))
check("every input points at an error element",
      all(i.get("aria-describedby") in
          {e.get("id") for e in parser.errors} for i in parser.inputs))
check("error elements use role=alert",
      len(parser.errors) == 2 and
      all(e.get("role") == "alert" for e in parser.errors))
check("a polite live region reports form status", parser.status is not None)
check("submit button has type=submit",
      any(b.get("type") == "submit" for b in parser.buttons))

passed = sum(1 for _, ok in CHECKS if ok)
print(f"checks passed: {passed}/{len(CHECKS)}")
sys.exit(0 if passed == len(CHECKS) else 1)
```

Running the check against the form above gives this real output:

```text
$ python3 check_form.py
PASS  page has a main landmark
PASS  page has exactly one h1
PASS  form uses method post
PASS  every input has a matching label
PASS  every input has an autocomplete value
PASS  every input points at an error element
PASS  error elements use role=alert
PASS  a polite live region reports form status
PASS  submit button has type=submit
checks passed: 9/9
```

What the example shows: labels linked to inputs, errors linked with
`aria-describedby` and announced with `role="alert"`, a polite live
region for status, autocomplete values so the browser can help, and a
submit button with an explicit type. The check script is a stand-in
for a real automated accessibility check: it proves the structure is
present, but it does not prove a screen reader announces it well —
that still needs a manual pass with a keyboard and a screen reader.

## Checklist

Complete every item before reporting done.

- [ ] Step 0 ran: project conventions, framework and dependency
  versions, design system, testing infrastructure, and CI/CD config
  were checked, not assumed.
- [ ] The depth was set to the change and stated in one sentence.
- [ ] Each component has one responsibility and a name that says what
  it shows or does.
- [ ] State lives in one place; derived values are computed, not
  stored.
- [ ] The layout was checked at the narrowest and widest supported
  widths.
- [ ] Every input has a linked label; errors are linked with
  `aria-describedby` and announced with `role="alert"`.
- [ ] The page works by keyboard alone, with a visible focus
  indicator.
- [ ] Colour is never the only way information is shown.
- [ ] Forms keep user input on a failed submission and prevent double
  submission.
- [ ] Loading, empty, and error states all exist and were seen.
- [ ] No secret, key, or password is in frontend code or in the page.
- [ ] User content is escaped where it is rendered, not inserted as
  raw HTML.
- [ ] The test suite was run and the real result is reported.
- [ ] Every claim in the report carries its evidence label: verified
  fact, observation, hypothesis, recommendation, or unverified
  assumption.

## Anti-patterns

- **Copying a component and changing one line.** Shared behaviour
  belongs in a shared component. Two copies drift apart.
- **Storing the same state in two places.** The copies disagree, and
  the screen shows whichever one updated last.
- **A page with no loading or error state.** A blank screen tells the
  user nothing, and a failed request looks like a broken page.
- **Clearing a form when submission fails.** The user typed it once;
  making them type it again is a bug, not a cleanup.
- **Removing the focus outline with no replacement.** Keyboard users
  can no longer tell where they are.
- **Using a `div` with a click handler instead of a `button`.** It
  loses keyboard access, focus, and the meaning a screen reader
  needs, for no benefit.
- **Trusting client-side validation as security.** It is a
  convenience for the user. The server is the boundary.
- **Putting secrets in frontend code.** Anything shipped to the
  browser is public, including bundled files.
- **Adding a dependency for a small job.** A new library is a cost
  the project pays on every load. Use what the project already has
  unless the job clearly needs more.
- **Rewriting unrelated code while fixing a screen.** Minimal changes
  keep the review small and the risk low.
- **Claiming accessibility from an automated check alone.** The check
  proves structure, not that a person can use the page. Tab through
  it yourself.

## How to verify before reporting

- Open the page in a real browser at the narrowest and widest
  supported widths and confirm nothing overflows and nothing
  important is off-screen.
- Tab through the page with the keyboard. Every action reachable by
  mouse must be reachable by keyboard, in a sensible order.
- Submit each form with good input, bad input, and empty input, and
  confirm the error messages are shown next to the right field and
  announced.
- Run the automated accessibility check and the project's test suite,
  and report the real results, including the counts.
- Re-read the report and confirm every claim carries its evidence
  label, and that nothing labelled "verified fact" was only read
  about, not run.
- If a check could not be run, say so instead of reporting a result.

## Scope and limitations

This skill covers building and changing user interfaces: component
architecture, state management, responsive design, accessibility,
design systems, performance, form handling, error and loading states,
frontend security, and maintainability. It does not cover:

- Server-side code, APIs, or databases — see
  [the backend-development skill](../backend-development/SKILL.md).
- System architecture decisions — see
  [the architecture-design skill](../architecture-design/SKILL.md).
- A full security audit or penetration test — see
  [the security-audit skill](../security-audit/SKILL.md).
- Visual or brand design: choosing colours, logos, or a style. It
  covers building to an existing design, not inventing one.
- Cross-browser testing across every browser and version. It covers
  checking the critical journeys on each supported browser the
  project lists.
- Proving an interface is usable by every person. Automated checks
  and a keyboard pass reduce risk; they do not replace testing with
  real users, including users of assistive technology.
- Any specific framework or library. The guidance applies to the
  stack the project already uses — inspect the project first and
  follow its conventions.

The skill is written for an agent that reads the project, builds the
interface, and verifies it in a real browser. It does not replace
that judgement.

Back to the [skills list](../../README.md).
