# Documenting an API

API docs describe what the code actually accepts and returns.

- List every endpoint or function, its inputs, its outputs, and its
  error cases. An endpoint with no documented error is an endpoint
  whose errors will surprise someone.
- Give one working example per endpoint: a real request and the real
  response it produces. An example copied from memory is usually
  wrong; run it and paste the real output.
- Document the failure modes: what happens on bad input, on a missing
  record, on a permission failure — and which status code or error
  each one returns.
- Keep the docs next to the code they describe, in the same change.
  A doc in a separate place, updated later, is a doc that drifts.
- When the code and the docs disagree, the code is right and the doc
  is wrong — until the code is fixed. Say which one you changed and
  why.
- Contract tests lock the doc to the code. See
  [the test-writing skill](../../test-writing/SKILL.md) for how to write
  them.
