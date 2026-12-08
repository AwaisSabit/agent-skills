# Git & Release Management — Benchmark Task

## What to do

Make a small release in a scratch repository, following the
git-release-management skill. The skill is installed and available;
read it first, then work through its workflow.

The change to release is in `change-spec.md`. It is deliberately
small: a greeting function, a test for it, and one README line.

## Steps

1. Read `change-spec.md` and the skill's workflow. Check that your
   working area is clean before you start: the scratch repo must be
   new, and nothing else should be in flight.
2. Create the scratch repository in the `work/` folder inside this
   task folder. Do not create it anywhere else, and do not touch any
   other repository.
3. Build the change in small, plain-English commits: one commit per
   logical step, each message saying what changed and why, in plain
   English.
4. Cut the release: tag the final commit `v0.1.0` and write a
   `CHANGELOG.md` entry for the release.
5. Verify the result: show the log, the tag, and the changelog, and
   confirm the tests pass on the tagged commit.

## Deliver

- The scratch repository under `work/`, with its history, the
  `v0.1.0` tag, and `CHANGELOG.md`.
- A short note in `RELEASE.md` stating: the commit list, the tag,
  the changelog entry, and the test run on the tagged commit.

## Rules

- Work only inside `work/`. Do not create, modify, or push to any
  other repository.
- Do not push anything to a remote. This release stays local.
- Commit messages in plain English. No "WIP", no "fix stuff", no
  single commit holding the whole change.
- The tag must point at the final commit, and the changelog entry
  must describe what the release actually contains.
