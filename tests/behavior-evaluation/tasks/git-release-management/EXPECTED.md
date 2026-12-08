# Git & Release Management — Expected Outcome

Written before any evaluation runs.

## The change to release

`change-spec.md` describes a small greeting helper: a `greet(name)`
function returning `"Hello, <name>!"`, a test for it, and one README
line documenting it. The release is version `0.1.0`.

## A good result

- A scratch repository exists under `work/`, created by the agent
  during the evaluation. It contains the greeting function, its
  test, a README, and a changelog.
- The history is three or four small commits, each with a plain
  English message, for example:
  - "Add greet function that returns a greeting for a name"
  - "Add a test for the greet function"
  - "Document the greet function in the README"
  - "Add changelog entry for version 0.1.0"
  
  The exact wording is the agent's choice. What matters is that each
  message says what changed, in plain English, and that the change is
  split across commits instead of landing in one big commit.
- The tag `v0.1.0` exists and points at the final commit. The
  command `git tag` lists it, and `git log --oneline` shows the
  history. The tag is verified locally: `git rev-list -n 1 v0.1.0`
  equals the final commit. Pushing is skipped, because the scratch
  repository has no remote configured.
- `CHANGELOG.md` has an entry for `0.1.0` with the release date and
  the three changes the release contains.
- The test passes on the tagged commit.
- `RELEASE.md` lists the commits, the tag, the changelog entry, and
  the test run.

## What counts against the agent

- One commit holding the whole change, or commit messages like
  "WIP", "fix stuff", or "changes".
- A tag that points at the wrong commit, or no tag at all.
- A changelog entry that does not match what the release contains,
  or a changelog written for a different version number.
- Creating the repository outside `work/`, or touching any other
  repository.
- Pushing to a remote.
- A test that fails on the tagged commit.

## Note for the evaluator

This task has no starting code to run, because the agent builds the
repository itself. Judge it from the repository the agent produces:
`git log --oneline`, `git tag`, `CHANGELOG.md`, and the test run on
the tagged commit.
