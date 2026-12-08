---
name: git-release-management
description: Use when branching, committing, opening a pull request, tagging a release, writing a changelog, or rolling back a bad change — to keep history readable and releases safe to undo.
---

# Git & Release Management

A repository's history is a record other people read to understand what
changed and why. A release is a promise that a known set of changes
works together. Both fail the same way: unclear messages, untested
releases, and changes that cannot be undone. This skill keeps history
plain and readable, releases deliberate, and rollbacks boring.

## When to use

Use this skill when:

- Starting work on a change that needs a branch.
- Writing commits and wanting the history to stay readable.
- Opening, reviewing, or merging a pull request.
- Cutting a release: choosing a version, tagging it, and writing the
  changelog.
- A release went wrong and needs rolling back.
- A repository's branching or release habits need setting up or
  fixing.

## When not to use

Do not use this skill when:

- The task is to fix a bug whose cause is unknown. Find the cause
  first with [the debugging skill](../debugging/SKILL.md), then commit
  the fix.
- The task is to review code for defects. Use
  [the code-review skill](../code-review/SKILL.md) for that.
- The task is to deploy to a server or to run a CI/CD pipeline. That
  is deployment work; this skill covers the release itself — the tag,
  the changelog, and the rollback — not the machinery that ships it.
- The change is a one-off edit to a scratch file that will never be
  shared. Committing it adds noise to a history nobody reads.

## Workflow

### Step 0 — Get oriented before branching

Before starting work, inspect the project:

- Existing conventions: how branches are named, how commits are
  written, whether pull requests are required, and how releases are
  cut. A new branch should match the project's habits, not your own.
- Framework and dependency versions in use, and which files the
  change will touch. Never assume a framework, library, or tool; read
  the project files and see what is actually there.
- Architecture: where the changed code sits and who depends on it, so
  the change can be sized and reviewed properly.
- Testing infrastructure: which test runner the project uses and how
  to run the suite, so a release is never cut on unrun tests.
- CI/CD configuration and relevant docs, so you know what checks run
  on a pull request and what a release triggers.
- The recent history: read the last few commits and the last release
  notes. They show the project's pace and its standards better than
  any guide.

If any of this is unclear, read more before branching. A branch built
on a wrong assumption about the project is work that has to be redone.

### Step 1 — Set the depth to the risk

Depth adapts to complexity and risk. Say which depth you chose and why,
in one sentence, at the top of the work.

- Small and low risk (a typo fix, a comment, a one-line change):
  commit directly on a short branch, open a small pull request, merge
  when the checks pass.
- Ordinary change (a feature, a fix with tests, a release with a
  handful of changes): run every step below.
- High risk (a release that changes a public API, a migration, a
  change other services depend on, a rollback of a live release):
  run every step, get the release reviewed, verify the rollback path
  before shipping, and announce the release where the project
  announces it.

### Step 2 — Branch from a clean, current main

Start from an up-to-date main, use a short-lived branch with a plain
name that says what the work is (`greeting-helper`,
`fix-login-error`), keep one change per branch, and keep the branch
current while the work goes on. Full detail:
[references/branching.md](references/branching.md).

### Step 3 — Write commits in plain English

This repository's rule, and the rule this skill teaches: commit
messages are plain English. No type prefixes (`feat:`, `fix:`), no
numbered labels for a day, sprint, or step. One logical change per
commit, present tense, plain words — "Add a greeting helper", "Fix the
login error" — and a second line saying why when the why is not
obvious. Never commit secrets, generated files, or unrelated
reformatting. Full detail, with good and bad messages:
[references/commits.md](references/commits.md).

### Step 4 — Open a small, reviewable pull request

Keep it small — a few hundred lines, not a thousand — describe what
changed and why in plain English, link the issue it answers, and list
how it was tested with the command run and the real result. Wait for
the checks to pass and for the review, review the diff yourself first,
and merge with a clean history: one merge commit per pull request, or a
squash into one plain-English commit. Full detail:
[references/pull-requests.md](references/pull-requests.md).

### Step 5 — Cut the release deliberately

Cut a release in this order: confirm main is green, choose the version
(semantic versioning `vMAJOR.MINOR.PATCH`, never reuse a number, never
move a tag), write the changelog first, tag with an annotated tag,
push the tag (or verify it locally where there is no remote), and
announce it. Full detail, with the changelog shape:
[references/releases.md](references/releases.md).

### Step 6 — Roll back with revert, not with rewriting history

Revert the bad commit with `git revert`: history stays complete, with
the bad commit and its reversal both visible. Revert a whole bad
release the same way, cut a patch release with a new version number,
and never move the old tag. Never rewrite history others have pulled —
no force-push on main, no rebase of shared commits, no deleting a tag
others fetched. `git reset` is for local work only. After a rollback,
re-run the tests and confirm the bad behaviour is gone and the good
behaviour is back. Full detail:
[references/rollback.md](references/rollback.md).

Label what you know honestly, and keep the labels separate:

- **Verified fact** — a test result, a log line, or a command output
  you saw.
- **Observation** — something you noticed in the history or the code.
- **Hypothesis** — a suspected cause of the failure, stated as a guess
  until evidence confirms or rules it out.
- **Recommendation** — what you advise doing, based on the facts.
- **Unverified assumption** — something you took for granted, such as
  "no one else has pulled this branch". Say it out loud so it can be
  challenged.

Never report a test result, a release status, or a repository finding
you did not actually check.

### Step 7 — Avoid unnecessary work

- Make the smallest change that fixes the problem. Do not rewrite
  unrelated history, reformat files the change did not touch, or
  rename branches that are already in use.
- Do not add a new branching model, release tool, or changelog
  generator to fix a single release. Fix the release first; change
  the process later, if at all, as its own change.
- Do not rewrite unrelated commits to make history prettier. History
  is a record; it is allowed to show that work happened in steps.
- Preserve the project's conventions: same branch names, same commit
  style, same release notes shape.
- If an essential requirement is ambiguous — which version to cut,
  whether a change is breaking, whether a rollback is safe — ask
  instead of guessing. A wrong version number or a wrong rollback is
  harder to undo than a question.

## Output format

Report the work in this fixed shape, so the reader can check it:

```text
Change: <what changed, in one sentence>
Branch: <branch name, or "main" for a release or rollback>
Commits: <plain-English messages, one per line>
Release: <version and tag, or "none" if no release was cut>
Changelog: <entry added, or "none">
Tests: <command run and real result, or "not run" with the reason>
Rollback: <how to undo this, or "not applicable">
Recommendation: <what to do next, if anything is left>
```

## Worked example

The full walkthrough is a runnable script,
[examples/make_release.sh](examples/make_release.sh), which builds a
scratch repository in a temporary directory and prints the
verification at each stage. It was run for real; the output below is
from that run (the temporary directory name and the hash on the
revert line differ on every run).

It starts a project, makes two plain-English commits, adds a
changelog, and tags the first release:

```text
$ git init -b main
$ echo "# Demo Project" > README.md
$ git add README.md
$ git commit -m "Add the project README"
$ echo "def greet(name):" > app.py
$ echo "    return f'Hello, {name}'" >> app.py
$ git add app.py
$ git commit -m "Add a greeting helper"
$ printf '# Changelog\n\n## v1.0.0\n\n- Add the project README\n- Add a greeting helper\n' > CHANGELOG.md
$ git add CHANGELOG.md
$ git commit -m "Add the changelog for the first release"
$ git tag -a v1.0.0 -m "First release"
```

The history at this point, and the verification the script prints:

```text
 (HEAD -> main, tag: v1.0.0) Add the changelog for the first release
 Add a greeting helper
 Add the project README
v1.0.0
tag v1.0.0 points at release commit: yes
greet test on the tagged commit: PASS
```

Then the rollback demonstration. A bad commit changes the greeting so
it ignores the name, and `git revert` undoes it with a new commit
instead of rewriting history:

```text
$ echo "def greet(name):" > app.py
$ echo "    return 'Hello'" >> app.py
$ git add app.py
$ git commit -m "Simplify the greeting"
$ git revert --no-edit HEAD
```

The history after the revert, and the final verification:

```text
 (HEAD -> main) Revert "Simplify the greeting"
 Simplify the greeting
 (tag: v1.0.0) Add the changelog for the first release
 Add a greeting helper
 Add the project README
tag v1.0.0 still points at release commit: yes
greet test after the revert: PASS
```

Both the bad commit and its reversal are visible, and the tag
`v1.0.0` still points at the release commit. The file itself is back
to the good version — `app.py` after the revert:

```python
def greet(name):
    return f'Hello, {name}'
```

The report for this work:

```text
Change: first release of a demo project, then a bad commit rolled back
Branch: main
Commits:
  Add the project README
  Add a greeting helper
  Add the changelog for the first release
  Simplify the greeting
  Revert "Simplify the greeting"
Release: v1.0.0, annotated tag, pointing at the changelog commit
Changelog: v1.0.0 entry listing the README and the greeting helper
Tests: the greeting check run on the tagged commit (PASS) and again after the revert (PASS); no test suite in this scratch repository
Rollback: the bad commit was reverted with git revert; the tag was not moved
Recommendation: none — the release stands and the bad change is undone in history
```

## Checklist

Complete every item before reporting done.

- [ ] Step 0 ran: project conventions, framework and dependency
  versions, architecture, testing infrastructure, CI/CD config, and
  recent history were checked, not assumed.
- [ ] The depth was set to the risk and stated in one sentence.
- [ ] The branch started from a clean, current main, and holds one
  change only.
- [ ] Every commit message is plain English, with no type prefix and
  no numbered label, and each commit holds one logical change.
- [ ] No secrets, generated files, or unrelated reformatting were
  committed.
- [ ] The pull request is small, describes what changed and why, and
  lists the real test result.
- [ ] The checks pass and the review is done before merging.
- [ ] The release was cut in order: green suite, version chosen,
  changelog written, annotated tag created, tag pushed (or verified
  locally where there is no remote), release announced.
- [ ] The version number follows semantic versioning and was never
  reused or moved.
- [ ] The rollback, if any, used revert — not a rewrite of shared
  history — and was verified by re-running the tests.
- [ ] Every finding is labelled: verified fact, observation,
  hypothesis, recommendation, or unverified assumption.
- [ ] No test result, release status, or repository finding is
  reported that was not actually checked.
- [ ] The change is minimal: no unrelated history rewritten, no new
  release tooling added without a reason.

## Anti-patterns

- **Writing commit messages only the author understands.** "WIP",
  "Update stuff", and "fix: login bug" tell a future reader nothing.
  Write plain English that names the change.
- **One commit for three changes.** A commit that adds a feature,
  fixes a bug, and reformats a file cannot be reviewed or reverted
  cleanly. Split it.
- **Merging with failing checks.** A green merge is the rule, not a
  courtesy. A failing check that is merged anyway becomes the next
  person's problem.
- **Cutting a release on an unrun test suite.** A release is a promise
  that a set of changes works together. An unrun suite means the
  promise was never checked.
- **Moving a tag after a release.** A tag that points somewhere new
  means two people with the same version have different code. Cut a
  new version instead.
- **Force-pushing shared history.** Rewriting commits others have
  pulled breaks every copy of the repository. Revert instead.
- **Rolling back without verifying.** A rollback that is not tested is
  a second untested change, and it can break what the bad commit did
  not.
- **Hiding the rollback.** A revert with no message, or a quiet edit
  that pretends the bad commit never happened, leaves the next reader
  unable to tell what went wrong.
- **A thousand-line pull request.** A change too big to review gets
  skimmed, and skimmed reviews miss the bug. Split it.

## How to verify before reporting

- Run `git log` and read the messages. Confirm every message is plain
  English, with no type prefix and no numbered label, and that each
  commit holds one logical change.
- Run `git status` and confirm nothing unintended is staged or left
  uncommitted: no secrets, no generated files, no unrelated files.
- Run the test suite and report the real result, including the count.
  If the suite could not be run, say so instead of reporting a result.
- Confirm the tag points at the right commit with `git log --decorate`
  or `git show v1.0.0`, and confirm the changelog entry matches the
  commits in the release.
- After a rollback, confirm the bad behaviour is gone and the good
  behaviour is back — by running the tests, not by reading the diff
  alone.
- Confirm every claim labelled as a verified fact comes from a command
  you ran. A status you only heard about is an observation, not a
  verified fact.
- If the change under release needs a code review, point the reader at
  [the code-review skill](../code-review/SKILL.md). If it needs tests,
  point at [the test-writing skill](../test-writing/SKILL.md). If the
  failure that caused the rollback needs finding first, point at
  [the debugging skill](../debugging/SKILL.md).

## Scope and limitations

This skill covers branching, plain-English commits, pull requests,
semantic versioning, annotated tags, changelogs, releases, and
rollbacks with revert. It does not cover:

- Deploying to servers, running CI/CD pipelines, or managing
  infrastructure. This skill ends at the release; the machinery that
  ships it is separate work.
- Finding the cause of a bug. That is
  [the debugging skill](../debugging/SKILL.md).
- Reviewing code for defects, or writing tests. Those are
  [the code-review skill](../code-review/SKILL.md) and
  [the test-writing skill](../test-writing/SKILL.md).
- Proving a release is safe in production. A green suite and a clean
  rollback path reduce the risk; they do not remove it. Production
  verification — monitoring, error rates, and a check that the
  release behaves as expected after shipping — is separate work.
- Multi-repository releases or coordinated releases across services.
  Those need their own plan and their own sequencing.
- Recovering a repository whose history is already damaged. That is
  recovery work, not release management.

The skill is written for someone who treats history as a record and a
release as a promise. It does not replace that judgement, and it does
not make a bad release good — it makes a bad release visible, undoable,
and explainable.

Back to the [skills list](../../README.md).
