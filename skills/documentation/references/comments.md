# Writing Code Comments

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
