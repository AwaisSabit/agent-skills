# Contract testing

The full contract testing rules behind Step 8 of the api-development skill.

Write the tests with [the test-writing skill](../../test-writing/SKILL.md).
For an API, the minimum set is:

- Unit tests for validation, pagination maths, and the error shape.
- Integration tests that call the real endpoint through the test
  client or a local server: status code, response shape, and error
  responses for bad input, missing authentication, and missing
  resources.
- Contract tests: the real response matches the published schema
  exactly, including that no unexpected field appears and no
  required field is missing. A field that changes type or a renamed
  key breaks every consumer that depends on the old shape.
- Auth tests: no credentials, expired credentials, and credentials
  for the wrong role are all refused; valid credentials are
  accepted.
- Pagination tests: first page, last page, page past the end, and
  the boundary values for page size.
- A rate-limit test where a limit exists: the limit is enforced and
  the 429 response carries `Retry-After`.

Run the suite and report the real count. Never claim tests passed
unless they were actually executed.
