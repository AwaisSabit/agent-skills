# Branching

- Start from the main branch, up to date. A branch started from stale
  code collects conflicts that have nothing to do with the change.
- Use a short-lived branch with a plain name that says what the work
  is, for example `greeting-helper` or `fix-login-error`. A branch
  name is a label, not a sentence.
- One branch, one change. A branch that fixes a bug, adds a feature,
  and reformats a file is three changes wearing one name, and it
  cannot be reviewed or rolled back cleanly.
- Keep the branch current while the work goes on. If main moves far
  ahead, merge or rebase main into the branch and re-run the tests,
  so the merge at the end is small.
