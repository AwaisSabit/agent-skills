# API compatibility review

The full Pass 7 checks from the code-review skill. Run this pass when the change touches a public or internal API.

#### Pass 7 — API compatibility

Run this pass when the change touches a public or internal API: its
routes, its request or response shape, or its validation.

- Breaking changes: a removed or renamed field, a changed type, a new
  required field, a changed status code, or a changed error shape.
  Any of these breaks existing callers.
- Request and response schemas: the code, the validation, and the
  documentation agree on what is accepted and returned. A field the
  docs promise but the code never sends is a finding.
- Validation consistency: the same input is validated the same way on
  every endpoint that accepts it. A rule enforced on one endpoint and
  missing on another is a finding.
- Undocumented behaviour changes: a change in what an endpoint does
  that is not reflected in its docs or its changelog.
- Backward compatibility: existing clients keep working without
  changes, or the change is versioned and the old version keeps its
  contract.

Back to [the code-review skill](../SKILL.md).
