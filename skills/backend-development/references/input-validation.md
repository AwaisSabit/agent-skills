# Input validation

The full input validation rules behind Step 3 of the backend-development skill.

- Validate at the boundary, before any business logic runs. A
  handler that trusts its input will eventually be given bad input.
- Check type, presence, range, length, and format. A quantity must
  be a whole number in range; an email must look like an email; an
  ID must exist.
- Reject unknown fields or ignore them deliberately — decide, and
  say which. Silently accepting a field the caller thinks matters
  is a bug.
- Never trust a value the client can set when the server can compute
  it: prices, totals, roles, discounts, and ownership all come from
  the server's own data, never from the request body.
- Return one clear error per bad field, naming the field and saying
  what is wrong. Do not return a stack trace or an internal message.
- Watch for type traps in the language in use. In Python, `True` is
  an `int`, so a check for "is an integer" accepts `True` as a
  quantity unless you exclude booleans explicitly.
