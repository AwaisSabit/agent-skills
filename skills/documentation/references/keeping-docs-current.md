# Keeping Docs Current

Docs drift because they are updated later, and later never comes.

- Change the doc in the same change as the code. A pull request that
  changes behaviour and leaves the docs untouched is incomplete; see
  [the code-review skill](../../code-review/SKILL.md).
- When a feature is removed, remove its docs. A doc for a feature
  that no longer exists sends the reader down a dead end.
- When a setup step changes, change the README in the same change.
  The setup steps are the most-read part of any doc and the fastest
  to go stale.
- Re-read the doc after the change, as a new reader would. If a
  sentence refers to something that no longer exists, fix it now.
