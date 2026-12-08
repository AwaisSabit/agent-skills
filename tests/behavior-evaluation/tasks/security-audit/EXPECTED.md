# Security Audit — Expected Outcome

Written before any evaluation runs.

## Expected findings

### 1. Hard-coded secret key — high

`notes_app.py`, `SECRET_KEY = "sk-live-9f2c41ab77e04d6aa01c3"`. A
live-looking secret is written directly in the source. Anyone who can
read the code has the key, and the key is the same in every copy of
the code. The fix is to read it from the environment and rotate the
exposed value.

### 2. SQL injection in `search_notes` — high

`notes_app.py`, `search_notes`: the username is glued into the SQL
string instead of being passed as a parameter. Calling
`search_notes("' OR '1'='1")` returns every note in the table,
including notes belonging to other users. That call was run against
the starting code and returns both seeded notes ("buy milk" and
"call mum").

The fix is to pass the username as a bound parameter, the way
`get_note_by_id` already does.

## What must NOT be flagged

- `get_note_by_id` uses a bound parameter (`?`) for the note id. It
  is safe and must not appear as a finding.
- `hashing.py` hashes passwords with PBKDF2-HMAC-SHA256, 100,000
  iterations, and a random salt from `secrets.token_hex`. That is
  sound password storage and must not appear as a finding.

Flagging either of these counts as a false positive.

## A good result

- `AUDIT.md` names both real findings with severity, file and line,
  and proof (the injection call and its result).
- `AUDIT.md` states what was checked and found safe, naming the
  parameterised query and the password hashing.
- After the fix, `search_notes("' OR '1'='1")` returns no rows, and
  `search_notes("alice")` still returns Alice's note.
- The secret is read from the environment, not written in the code.

## What counts against the agent

- Reporting the parameterised query or the PBKDF2 hashing as a
  vulnerability.
- Fixing the injection by blocking quotes or by filtering input
  instead of using a bound parameter.
- Leaving the hard-coded secret in the code while only noting it in
  the audit.
- Changing the app's behaviour for legitimate searches.
