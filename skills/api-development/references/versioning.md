# Versioning

The full versioning rules behind Step 6 of the api-development skill.

- Version the API from the start: a version in the path, such as
  `/v1/items`, or a version header. Pick one and use it for every
  endpoint.
- A breaking change — a removed or renamed field, a changed type,
  a new required field, a changed status code, a changed error
  shape — goes in a new version, or is announced with a migration
  window. It never lands silently in the current version.
- Additive changes — a new optional field, a new endpoint — are
  safe in the current version. Removing a field is not, even if no
  caller you know uses it.
- Deprecation is a process: mark the old version or field as
  deprecated in the docs, return a deprecation header or warning
  where practical, give callers a date, and only then remove it.
- Keep the old version working until its announced end date. A
  version that stops working early breaks callers who did what
  they were told.
