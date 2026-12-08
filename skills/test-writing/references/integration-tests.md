# Integration tests

The full section 9 from the test-writing skill: writing integration tests at the real boundaries.

### 9. Write integration tests at the real boundaries

Unit tests prove a piece of code works alone. Integration tests prove
the pieces work together. Write them where the code crosses a boundary:

- **Database.** Run against a real test database, not a mock. Test
  that a write can be read back, that a constraint rejects bad data,
  that a transaction rolls back on failure, and that a migration
  leaves existing data intact. Clean up after each test so tests stay
  independent — a fresh database, a rolled-back transaction, or a
  deleted fixture row.
- **API.** Call the real endpoint through the test client or a local
  server. Test the status code, the response shape, and the error
  responses for bad input, missing authentication, and missing
  resources — not just the happy path.
- **External services.** Test the code that talks to the service
  against a test instance or a sandbox of that service where one
  exists. Where none exists, test the boundary with a fake whose
  behaviour is taken from the service's real documentation, and say
  clearly in the report that the real service was not exercised.
- **Authentication.** Test that a protected route rejects a request
  with no credentials, with expired credentials, and with credentials
  for the wrong role — and that it accepts valid credentials. An auth
  test that only checks the happy path has not tested auth.
- **Event-driven workflows.** Test the whole chain: the event is
  published, the handler receives it, and the expected side effect
  happens. Test the failure side too: a malformed event, a handler
  that throws, a message delivered twice. A handler that is not
  idempotent will corrupt data on a redelivery.

Integration tests are slower than unit tests, so keep them focused on
the boundary. Do not re-test every unit-level edge case through the
integration layer.

Back to [the test-writing skill](../SKILL.md).
