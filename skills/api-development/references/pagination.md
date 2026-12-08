# Pagination

The full pagination rules behind Step 4 of the api-development skill.

Any endpoint that returns a list paginates, even if the list is
small today. A list that grows without a bound will one day return
far more than any caller wants.

- Accept `page` and `per_page` (or cursor parameters for large or
  frequently changing collections). `page` starts at 1. `per_page`
  has a default, usually 10 or 20, and a maximum, usually 100.
  A value outside the range is a 400, not a silent clamp — the
  caller should know its request was not honoured as written.
- Return the total count and the total number of pages in `meta`,
  so the caller can build navigation without guessing.
- Prefer cursor pagination for collections that change often or
  grow large: page numbers shift when rows are added or removed,
  so a caller paging through results can miss rows or see them
  twice. Cursor pagination avoids that.
- Never return an unbounded list. If an endpoint has no pagination
  today, adding it is a fix, not a feature.
