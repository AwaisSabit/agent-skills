---
name: documentation
description: Use when writing or fixing technical docs — a README, API docs, an architecture decision record, or code comments — or when docs have drifted from the code and need bringing current.
---

# Documentation

Good documentation answers the reader's next question before they ask
it: what this is, how to run it, how to use it, and why it works this
way. Bad documentation states the obvious, describes code that no
longer exists, or shows examples that do not run. The test of a doc is
not how long it is. The test is whether a reader can follow it and get
the result it promises.

## When to use

Use this skill when:

- A project needs a README, or the existing README is out of date.
- An API needs documenting: endpoints, requests, responses, and
  errors.
- A significant technical decision needs recording as an architecture
  decision record (ADR).
- A reader reports that a doc is wrong, unclear, or missing a step.
- Code needs a comment that explains why it works this way, not what
  it does.
- A change alters behaviour, an interface, or a setup step, and the
  docs must change with it.
- Docs are being checked as part of a review or a release.

## When not to use

Do not use this skill when:

- The task is to write the code itself. Write the code, test it, then
  document what it does.
- The task is to review code for defects. Use
  [the code-review skill](../code-review/SKILL.md) for that.
- The doc is a marketing page or a sales page. This skill covers
  technical documentation for people who build with or maintain the
  code.
- The change is a typo fix in a single sentence. Fix it directly; a
  full documentation pass adds nothing.

## Workflow

### Step 0 — Get oriented before writing a word

Before writing or fixing a doc, inspect the project:

- Existing conventions: where docs live, what format they use, how
  headings are written, and whether there is a style the docs already
  follow. A new doc should match the project's docs, not your own
  habits.
- Framework and dependency versions in use, and what they actually
  support. Never assume a framework, library, or tool; read the
  project files and see what is actually there.
- Architecture: what the system does, who calls it, and what the
  reader needs to know to use it.
- Testing infrastructure: how the project's tests run, so examples in
  the docs can be checked against real behaviour.
- CI/CD configuration and relevant docs, so you know whether docs are
  checked automatically already.
- The existing docs themselves: read them before rewriting them. A
  rewrite that ignores the current docs usually repeats their
  mistakes.

If any of this is unclear, read more before writing. A doc written
from a wrong assumption about the project teaches the wrong thing.

### Step 1 — Set the depth to the change

Depth adapts to complexity and risk. Say which depth you chose and why,
in one sentence, at the top of the work.

- Small and low risk (a typo, a wrong command, one stale paragraph):
  fix the passage, run the check in Step 6, and stop.
- Ordinary change (a new README section, an API endpoint, a new ADR):
  run every step below.
- Wide blast radius (a new project's docs from scratch, a public API
  reference, docs other teams rely on): run every step, have someone
  else follow the doc from a clean setup, and fix every place they
  get stuck.

### Step 2 — Decide who the reader is and what they need

A doc fails when it is written for the wrong reader. Before writing,
answer these in one line each:

- Who reads this: a new user, a contributor, an operator, or a future
  maintainer?
- What does the reader need to do after reading it: install it, call
  it, change it, or decide about it?
- What does the reader already know? Do not explain what they know,
  and do not skip what they do not.

Write for that reader and that job. A README for a new user does not
need the internal design; an ADR for a future maintainer does not need
installation steps.

### Step 3 — Write the README first, and keep it short

The README is the front door. It answers, in order:

1. What this project is, in one or two sentences.
2. How to install or run it, with commands that work when copied.
3. How to use it, with one short working example.
4. How to run the tests.
5. Where to find more detail: API docs, ADRs, contributing notes.

Rules for the whole README:

- Every command must be copy-paste runnable. A command that needs
  editing before it runs is a broken command.
- Every claim must be checkable. If the README says the project has
  tests, the tests exist and pass. If it says a feature exists, the
  feature exists.
- Say what the project does not do, where that saves the reader a
  surprise. One honest sentence beats a missing feature discovered
  later.
- Keep it short enough to read in one sitting. Detail belongs in
  linked pages next to the code, not in the README.

### Step 4 — Document the API from the code, not from memory

API docs describe what the code actually accepts and returns.

- List every endpoint or function, its inputs, its outputs, and its
  error cases. An endpoint with no documented error is an endpoint
  whose errors will surprise someone.
- Give one working example per endpoint: a real request and the real
  response it produces. An example copied from memory is usually
  wrong; run it and paste the real output.
- Document the failure modes: what happens on bad input, on a missing
  record, on a permission failure — and which status code or error
  each one returns.
- Keep the docs next to the code they describe, in the same change.
  A doc in a separate place, updated later, is a doc that drifts.
- When the code and the docs disagree, the code is right and the doc
  is wrong — until the code is fixed. Say which one you changed and
  why.
- Contract tests lock the doc to the code. See
  [the test-writing skill](../test-writing/SKILL.md) for how to write
  them.

### Step 5 — Record decisions as ADRs

An architecture decision record (ADR) exists so a future maintainer
knows why a choice was made, not only what was chosen. Write one for
every decision that is hard to reverse: a framework choice, a database
choice, a public API shape, a security approach.

One ADR per decision, with these parts:

- **Title and date** — what was decided, and when.
- **Context** — the situation that forced a decision, and the
  constraints that mattered.
- **Options considered** — at least two, with their honest trade-offs.
  An ADR that lists one option is a justification, not a decision
  record.
- **Decision** — what was chosen, in one sentence.
- **Consequences** — what becomes easier, what becomes harder, and
  what must be watched. Include the cost, not only the benefit.

Keep ADRs short — one page is enough — and never rewrite history in
one. When a decision changes, write a new ADR that supersedes the old
one and link the two.

### Step 6 — Write comments that explain why

A comment should say what the code cannot say by itself.

- Explain why: the reason for a strange-looking choice, the business
  rule behind a number, the bug a workaround avoids, the trade-off
  that was accepted.
- Do not explain what: a comment that restates the code adds noise
  and drifts when the code changes. If the code needs a comment to be
  understood, rename things first; comment second.
- Do not leave commented-out code. Version control remembers it; a
  reader does not know whether it is a note, a backup, or a mistake.
  Delete it.
- Do not write a comment that promises what the code does not do.
  A comment that lies is worse than no comment.

### Step 7 — Keep docs current, in the same change

Docs drift because they are updated later, and later never comes.

- Change the doc in the same change as the code. A pull request that
  changes behaviour and leaves the docs untouched is incomplete; see
  [the code-review skill](../code-review/SKILL.md).
- When a feature is removed, remove its docs. A doc for a feature
  that no longer exists sends the reader down a dead end.
- When a setup step changes, change the README in the same change.
  The setup steps are the most-read part of any doc and the fastest
  to go stale.
- Re-read the doc after the change, as a new reader would. If a
  sentence refers to something that no longer exists, fix it now.

### Step 8 — Check the doc mechanically, then by hand

A doc check has two parts, and neither replaces the other.

Mechanical checks — run a script like the one in the worked example:

- Every code sample in the doc parses in its language.
- Every relative link points at a file that exists.
- Every command in the setup steps runs from a clean checkout.
- Every example produces the output the doc claims.

Human check — read the doc as the intended reader:

- Follow the setup steps from a clean checkout, or ask someone else
  to. Fix every place they get stuck.
- Check that each example does what the text around it says it does.
- Check that nothing the reader needs is missing: a prerequisite, a
  version requirement, a permission, a setting.

Label what you know honestly, and keep the labels separate:

- **Verified fact** — a check you ran, or a step you followed
  yourself.
- **Observation** — something you noticed in the doc or the code.
- **Hypothesis** — a suspected gap, stated as a guess until someone
  follows the doc and confirms it.
- **Recommendation** — what you advise changing, based on the facts.
- **Unverified assumption** — something you took for granted, such as
  "the reader knows this tool". Say it out loud so it can be
  challenged.

Never claim a doc was checked unless the checks actually ran, and never
present a hypothesis as a verified fact.

### Step 9 — Avoid unnecessary work

- Write the doc the reader needs, not every doc imaginable. A small
  project does not need a full documentation site.
- Do not add a new documentation tool, generator, or dependency to
  fix a doc that is wrong. Fix the words first; the tooling comes
  later, if at all.
- Do not rewrite unrelated docs in the same change. Fix the doc the
  change touches; leave the rest alone.
- Preserve the project's conventions: same format, same place, same
  voice.
- If an essential requirement is ambiguous — who the reader is, what
  the doc must cover, what "done" means — ask instead of guessing.

## Output format

Report the work in this fixed shape, so the reader can check it:

```text
Doc: <file and section changed>
Reader: <who this is for, and what they need to do>
Change: <what changed, in one sentence per item>
Checks run:
  - Verified fact: <check run and real result>
  - Observation: <what was noticed>
  - Hypothesis: <suspected gap, if any>
  - Unverified assumption: <what was taken for granted, if any>
Recommendation: <what to do next, if anything is left>
```

## Worked example

A small project's README had a setup section that was wrong in two
ways: it told the reader to run a command that no longer exists, and
its code sample called a function with the wrong number of arguments.
The code sample would fail if a reader ran it, and the setup step
would stop them before they started.

Before — the setup section as it was:

```text
## Setup

Run the server with: python3 start.py

Then greet a user with this Python sample:

    greet()
```

The file `start.py` does not exist in the project, and `greet()` needs
a name: the real function is `greet(name)`. The before text fails both
ways a doc can fail: a command that does not run, and an example that
does not work.

After — the same section rewritten to be useful:

```text
## Setup

Run the server with: python3 run.py

Then greet a user with this Python sample:

    print(greet("Ali"))

This prints: Hello, Ali
```

The after text names the real file, shows a real call with a real
argument, and states the real output — each of which can be checked.

The check that catches this kind of drift is a small script: it reads a
Markdown file, parses every fenced Python sample, and confirms every
relative link points at a file that exists. The script below is the one
that was actually run:

```python
"""Check a Markdown doc: every Python code sample must parse,
and every relative link must point at a file that exists."""
import ast
import re
import sys
from pathlib import Path

doc = Path(sys.argv[1])
text = doc.read_text(encoding="utf-8")
problems = []

fence = re.compile(r"^```(\w*)\s*$")
in_block = False
language = ""
block_lines = []
start_line = 0
for number, line in enumerate(text.splitlines(), start=1):
    match = fence.match(line)
    if match and not in_block:
        in_block, language, block_lines, start_line = True, match.group(1), [], number
    elif match and in_block:
        in_block = False
        if language == "python":
            try:
                ast.parse("\n".join(block_lines))
            except SyntaxError as error:
                problems.append(f"line {start_line}: code sample does not parse: {error}")
    elif in_block:
        block_lines.append(line)

for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
    if target.startswith(("http://", "https://", "mailto:", "#")):
        continue
    path = target.split("#", 1)[0]
    if path and not (doc.parent / path).is_file():
        problems.append(f"broken link: {target}")

if problems:
    print(f"{doc}: FAIL")
    for problem in problems:
        print(f"  - {problem}")
    sys.exit(1)
print(f"{doc}: OK — all Python samples parse, all relative links resolve.")
```

Real output from running it. A good doc passes:

```text
$ python3 doc_check.py README.md
README.md: OK — all Python samples parse, all relative links resolve.
```

A doc with a broken sample and a broken link fails with the exact
problems listed:

```text
$ python3 doc_check.py BAD.md
BAD.md: FAIL
  - line 3: code sample does not parse: '(' was never closed (<unknown>, line 1)
  - broken link: MISSING.md
```

The script catches the two failures the "before" excerpt had: a sample
that does not parse, and a link that points nowhere. It does not check
whether a sample is true — only the human check in Step 8 does that,
by running the example and comparing the output with what the doc
claims.

The report for this work:

```text
Doc: README.md, Setup section
Reader: a new user installing the project for the first time
Change: replaced a command naming a file that does not exist with the real command; fixed the code sample to pass a name and state the real output
Checks run:
  - Verified fact: doc_check.py run on README.md — OK, all Python samples parse, all relative links resolve.
  - Verified fact: doc_check.py run on a broken doc — FAIL, listing the unparsable sample and the broken link.
  - Observation: the old setup section named a file that is not in the project.
  - Hypothesis: none.
  - Unverified assumption: the reader has Python 3 installed.
Recommendation: run the same check in CI so a future change cannot break a sample or a link without failing the build.
```

## Checklist

Complete every item before reporting done.

- [ ] Step 0 ran: project conventions, framework and dependency
  versions, architecture, testing infrastructure, CI/CD config, and
  the existing docs were checked, not assumed.
- [ ] The depth was set to the change and stated in one sentence.
- [ ] The reader and their job are stated in one line each.
- [ ] Every command in the doc was copied and run, or is a command
  already known to run.
- [ ] Every code sample parses, and every example produces the output
  the doc claims.
- [ ] Every relative link points at a file that exists.
- [ ] The doc was changed in the same change as the code it describes.
- [ ] Removed features had their docs removed too.
- [ ] Every claim in the doc is checkable, and every checkable claim
  was checked.
- [ ] Comments explain why, not what; no commented-out code remains.
- [ ] An ADR, if one was written, lists at least two options with
  honest trade-offs and states the consequences.
- [ ] Every finding is labelled: verified fact, observation,
  hypothesis, recommendation, or unverified assumption.
- [ ] No check is reported that was not actually run.
- [ ] The change is minimal: no unrelated docs rewritten, no new
  documentation tooling added without a reason.

## Anti-patterns

- **Documenting from memory.** An example written from memory is
  usually wrong. Run it, paste the real output.
- **Restating the code in a comment.** A comment that says what the
  code already says adds noise and drifts. Explain why, or say
  nothing.
- **Leaving commented-out code.** Version control remembers it. A
  reader cannot tell whether it is a note, a backup, or a mistake.
  Delete it.
- **Updating docs later.** Later never comes. Change the doc in the
  same change as the code, or the doc drifts.
- **Writing for the wrong reader.** A README that explains the
  internals to a new user, or an ADR that explains installation to a
  future maintainer, serves neither.
- **Hiding a missing feature.** A doc that skips what the project
  cannot do sends the reader into a dead end. One honest sentence
  saves them the trip.
- **Claiming a check that never ran.** "Examples verified" means the
  examples were run and the output matched. Saying it without running
  them invents evidence.
- **Rewriting unrelated docs.** Fix the doc the change touches. A
  rewrite of the whole documentation set in one change hides the real
  change and creates new drift.
- **Adding tooling to fix words.** A new generator or plugin does not
  fix a wrong sentence. Fix the words first.

## How to verify before reporting

- Run the mechanical check (the script in the worked example, or the
  project's own check) and report the real output. If it fails, fix
  the doc and run it again.
- Follow the setup steps from a clean checkout yourself, or have
  someone else follow them. Fix every place they get stuck.
- Run every example in the doc and compare the real output with what
  the doc claims. A mismatch is a doc bug.
- Re-read the doc as the intended reader. If a sentence refers to
  something that no longer exists, fix it.
- Confirm every claim labelled as a verified fact comes from a check
  you ran. A claim you only read about is an observation, not a
  verified fact.
- If a code change came with the doc change, point the reader at
  [the code-review skill](../code-review/SKILL.md) for the review and
  [the test-writing skill](../test-writing/SKILL.md) for the tests.

## Scope and limitations

This skill covers technical documentation: READMEs, API docs,
architecture decision records, and code comments; keeping docs next to
the code and current; and checking docs mechanically and by hand. It
does not cover:

- Marketing pages, sales pages, or user-facing product guides. Those
  have a different reader and different rules.
- Choosing or setting up a documentation generator or hosting tool.
  This skill fixes the words; tooling is a separate decision.
- Proving a doc is clear to every possible reader. A mechanical check
  proves samples parse and links resolve; clarity is proven only by a
  real reader following the doc.
- Translating docs into other languages, or maintaining translations.
- Reviewing code for defects. That is
  [the code-review skill](../code-review/SKILL.md).

The skill is written for someone who treats a doc as a promise to the
reader: every command runs, every example works, every link resolves.
It does not replace reading the doc as the reader would.

Back to the [skills list](../../README.md).
