# Writing Commits in Plain English

This repository's rule, and the rule this skill teaches: commit
messages are plain English. No prefixes, no codes, no shorthand that
only the author understands.

- **No type prefixes.** Do not write `feat:`, `fix:`, `test:`,
  `chore:`, or any other prefix. The message says what the commit
  does; the diff shows what kind of change it is.
- **No numbered labels.** Do not put a number in the message to
  stand for a day, a sprint, or a step in a plan. The message
  describes the change, not its place in a schedule.
- **One logical change per commit.** A commit that adds a feature and
  fixes an unrelated bug is two commits. Split it, so each commit can
  be read, reviewed, and reverted on its own.
- **Present tense, plain words.** "Add a greeting helper", "Fix the
  login error", "Remove the unused import". A reader should know what
  the commit does without opening the diff.
- **Say why when the why is not obvious.** If a change looks odd — a
  workaround, a reversal of an earlier decision — add a second line
  that says why. The why is what a future reader needs most.
- **Never commit secrets, generated files, or unrelated reformatting.**
  Secrets belong in environment variables or a secret store, never in
  history. Generated files are rebuilt, not stored. Reformatting
  unrelated files hides the real change in the diff.

Good messages, all in plain English:

```text
Add the project README
Add a greeting helper
Fix the login error for locked accounts
Remove the unused import in the billing module
```

Bad messages, and why they fail:

```text
fix: login bug
```

The prefix adds nothing, and "bug" says nothing about what was wrong
or what changed.

```text
WIP
```

Nobody, including the author a week later, knows what work was in
progress.

```text
Update stuff
```

"Stuff" is not a change. Name the thing that changed.
