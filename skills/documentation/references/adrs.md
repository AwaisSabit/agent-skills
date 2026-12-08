# Architecture Decision Records

An architecture decision record (ADR) exists so a future maintainer
knows why a choice was made, not only what was chosen. Write one for
every decision that is hard to reverse: a framework choice, a database
choice, a public API shape, a security approach.

One ADR per decision, with these parts:

- **Title and date** — what was decided, and when.
- **Context** — the situation that forced a decision, and the
  constraints that mattered.
- **Options considered** — at least two, with their honest trade-offs.
  An ADR that lists one option is a justification, not a decision
  record.
- **Decision** — what was chosen, in one sentence.
- **Consequences** — what becomes easier, what becomes harder, and
  what must be watched. Include the cost, not only the benefit.

Keep ADRs short — one page is enough — and never rewrite history in
one. When a decision changes, write a new ADR that supersedes the old
one and link the two.
