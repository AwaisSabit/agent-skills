# Authentication

- Every route is either public on purpose or requires a logged-in
  user. A route with no check is a finding.
- Login must resist guessing: limit attempts, delay repeated
  failures, and never say whether the username or the password was
  wrong.
- Passwords are stored with a proper hashing algorithm, never in
  plain text and never with a fast hash. Password rules must match
  what the project actually enforces.
- Sessions and tokens expire, can be revoked, and are not accepted
  after logout or a password change.
- Password reset and account recovery links expire, work once, and
  do not reveal whether an account exists.
- Multi-factor authentication, where the project offers it, is
  enforced for the accounts that need it — especially admin accounts.
