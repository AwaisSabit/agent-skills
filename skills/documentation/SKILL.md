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
  fix the passage, run the check in Step 8, and stop.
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

The README answers, in order: what the project is, how to install or
run it, how to use it with one short working example, how to run the
tests, and where to find more detail. Every command must be
copy-paste runnable, every claim checkable, and the project must say
what it does not do where that saves the reader a surprise. Detail
belongs in linked pages next to the code, not in the README. Full
detail: [references/readme.md](references/readme.md).

### Step 4 — Document the API from the code, not from memory

List every endpoint or function, its inputs, outputs, and error cases,
with one working example per endpoint — a real request and the real
response, run and pasted, never copied from memory. Document the
failure modes and their status codes, keep the docs next to the code
in the same change, and use contract tests to lock the doc to the code.
Full detail: [references/api-docs.md](references/api-docs.md).

### Step 5 — Record decisions as ADRs

Write one ADR per hard-to-reverse decision, with title and date,
context, at least two options with honest trade-offs, the decision in
one sentence, and the consequences including the cost. Keep it to one
page, and never rewrite history in one — a changed decision gets a new
ADR that supersedes the old one. Full detail:
[references/adrs.md](references/adrs.md).

### Step 6 — Write comments that explain why

A comment says what the code cannot say by itself: the reason for a
strange-looking choice, the business rule behind a number, the bug a
workaround avoids. Do not restate the code, do not leave commented-out
code, and do not write a comment that promises what the code does not
do. Full detail: [references/comments.md](references/comments.md).

### Step 7 — Keep docs current, in the same change

Change the doc in the same change as the code. When a feature is
removed, remove its docs; when a setup step changes, change the README
in the same change. Re-read the doc after the change, as a new reader
would. Full detail:
[references/keeping-docs-current.md](references/keeping-docs-current.md).

### Step 8 — Check the doc mechanically, then by hand

Run the mechanical checks — every code sample parses, every relative
link resolves, every setup command runs from a clean checkout, every
example produces the output the doc claims — then read the doc as the
intended reader and follow the setup steps yourself. Full detail:
[references/checking-docs.md](references/checking-docs.md).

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

A small project's README had a setup section that was wrong in three
ways: it told the reader to run a command that no longer exists, its
code sample called a function that does not exist, and it linked to a
guide that was never written. The fixed project is in
[examples/sample-project/](examples/sample-project/README.md), with
the full before-and-after story in
[examples/README.md](examples/README.md).

Before — the setup section as it was:

```text
## Install

pip install sample-project

## Run it

python run.py

## Use it in code

from sampleproj import greet_user
print(greet_user("Ali"))

## Learn more

See the user guide (docs/guide.md) for details.
```

The package is named `sampleproj`, not `sample-project`; there is no
`run.py`; there is no function called `greet_user` — running the
sample raises `ImportError`; and there was no `docs/` folder at all,
so the "Learn more" line (a link to `docs/guide.md` in the real file)
pointed nowhere.

After — the same section rewritten to be useful:

```text
## Install

From inside this folder:

pip install -e .

## Run it

python -m sampleproj

This prints: Hello from sampleproj

## Use it in code

from sampleproj import greet
print(greet("Ali"))

This prints: Hello, Ali!
```

The after text names the real install command, the real run command,
and the real function, and states the real output — each of which was
checked by running it. The missing guide was written at
`docs/guide.md` rather than the link being changed.

The check that catches this kind of drift is a small script,
[examples/doc_check.py](examples/doc_check.py): it reads a Markdown
file, parses every fenced Python sample, and confirms every relative
link points at a file that exists. Real output from running it. A good
doc passes:

```text
$ python3 doc_check.py good_doc.md
good_doc.md: OK — all Python samples parse, all relative links resolve.
```

A doc with a broken sample and a broken link fails with the exact
problems listed:

```text
$ python3 doc_check.py bad_doc.md
bad_doc.md: FAIL
  - line 3: code sample does not parse: '(' was never closed (<unknown>, line 1)
  - broken link: MISSING.md
```

The script catches the two failures a doc can have mechanically: a
sample that does not parse, and a link that points nowhere. It does
not check whether a sample is true — only the human check in Step 8
does that, by running the example and comparing the output with what
the doc claims.

The report for this work:

```text
Doc: README.md, Setup section
Reader: a new user installing the project for the first time
Change: replaced a command naming a package that does not exist with the real install command; replaced a run command naming a file that does not exist with the real command; fixed the code sample to call the real function and state the real output; wrote the missing guide the README links to
Checks run:
  - Verified fact: doc_check.py run on README.md — OK, all Python samples parse, all relative links resolve.
  - Verified fact: doc_check.py run on a broken doc — FAIL, listing the unparsable sample and the broken link.
  - Verified fact: python -m sampleproj prints "Hello from sampleproj"; greet("Ali") prints "Hello, Ali!".
  - Observation: the old setup section named a package and a file that are not in the project.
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
