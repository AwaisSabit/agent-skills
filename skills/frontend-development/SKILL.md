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

Accessibility is not an extra: a page that cannot be used with a
keyboard or a screen reader is unfinished. In short: semantic HTML
first (`button` for actions, `label` for every input, one `h1`,
landmarks); errors linked with `aria-describedby` and announced
with `role="alert"`; status updates in an `aria-live="polite"`
region; everything keyboard-reachable with a visible focus
indicator; colour never the only signal; contrast checked, not
guessed; and a real automated check plus a manual tab-through.

Detail: [Accessibility reference](references/accessibility.md) — the full checklist: semantic HTML, labels and error links, keyboard access, colour and contrast, and how to verify.

### Step 6 — Handle forms, loading, and errors

Validate on the client for fast feedback and on the server for
truth — client-side validation is a convenience, never the security
boundary. In short: errors sit next to their field in plain words,
user input is kept when a submission fails, the submit button is
disabled (or the second click ignored) while a request is in
flight, and every waiting screen has loading, loaded, and failed
states plus an empty state that says what to do next.

Detail: [Forms, loading, and errors reference](references/forms-loading-errors.md) — the full rules for validation, error wording, double submission, and loading, empty, and error states.

### Step 7 — Keep it fast

Render only what changed, ship only the code the page runs, size
images to how they are shown and lazy-load below-the-fold ones, and
wait for a pause (debounce) or limit the rate (throttle) on
keystroke and scroll handlers. Measure before optimising, and
report the measurement, not the feeling.

Detail: [Performance reference](references/performance.md) — the full rules for rendering, bundles, images, debouncing and throttling, and measuring first.

### Step 8 — Frontend security

Never trust the client: anything the browser sends can be changed,
so the server must validate and authorise every request. In short:
escape user content instead of inserting it as HTML, keep secrets
out of frontend code and bundled files, use `rel="noopener"` on
`target="_blank"` links, and respect the project's CSRF protection
on forms that change data.

Detail: [Frontend security reference](references/frontend-security.md) — the full rules for escaping, secrets, links, and forms, with a pointer to the security-audit skill for a deeper check.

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

The full example lives in [examples/](examples/README.md):
`signin.html` (the form), `signin.js` (the submit behaviour),
`check_form.py` (a standard-library check of the form's structure),
and `check_signin.js` (a Node check that also drives the submit flow
with a small DOM stub). The key lines: each `label` is linked to its
input with `for` and `id`, each input points at its error element
with `aria-describedby`, errors use `role="alert"`, form status is
reported in an `aria-live="polite"` region, and the submit script
disables the button and changes its text to "Signing in…" while the
request is in flight, showing errors inline instead of with
`alert()`.

Running the checks gives this real output:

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
$ /usr/bin/node check_signin.js
PASS  every input has a matching label
PASS  error elements use role=alert
PASS  a polite live region reports form status
PASS  the form loads signin.js
PASS  the submit script never uses alert()
PASS  the submit script disables the button during the request
PASS  the submit script changes the button text during the request
PASS  the submit script shows errors inline
PASS  valid submit disables the button and changes its text during the request
PASS  successful submit sets a status message and restores the button
PASS  invalid submit shows an inline error and never sends the request
PASS  invalid submit leaves the button enabled
PASS  failed submit disables the button during the request
PASS  failed submit shows an inline error and restores the button
checks passed: 14/14
```

What the example shows: labels linked to inputs, errors linked with
`aria-describedby` and announced with `role="alert"`, a polite live
region for status, autocomplete values so the browser can help, and
a submit button with an explicit type, disabled while the request
runs. The checks prove the structure is present and the submit
behaviour runs, but they do not prove a screen reader announces it
well — that still needs a manual pass with a keyboard and a screen
reader.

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
