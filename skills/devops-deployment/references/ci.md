# CI: fast, honest, and blocking

- CI runs on every change: the tests, the linter, and the checks
  the project already has. A check that runs but does not block a
  merge is decoration.
- Keep CI fast enough that people wait for it. A pipeline that
  takes an hour gets skipped, worked around, or ignored. Split
  slow suites, cache dependencies, and run independent jobs in
  parallel.
- A red build blocks the merge. If a failing check can be merged
  anyway, fix the process — do not train the team to ignore red.
- Never commit a fix that only makes CI pass by weakening a check,
  skipping a test, or hiding a failure. That is not a fix.
