# Security testing

- Try the attack, safely, against a local or test instance — never
  against live production data or a live system you do not own.
- Send bad input to each sink from Step 5 and record what happens.
- Try to reach a protected route without logging in, and another
  user's record while logged in as a different user.
- Confirm each finding with a concrete check, and label it by how
  it was established (see the evidence labels in SKILL.md). A finding
  you only read about is static inspection, not a confirmed test
  result.
- After a fix, re-run the same check and confirm the attack no
  longer works. A fix that was never re-tested is an assumption.
