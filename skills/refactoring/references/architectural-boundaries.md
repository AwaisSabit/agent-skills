# Architectural boundaries

Layers exist so a change in one place does not ripple everywhere.
When a boundary has blurred, restore it in small steps:

- Find the misplaced code: database queries in a handler, HTTP
  details in a service, business rules in a template.
- Move the code to the layer that owns it, behind a function or
  interface the caller already uses where possible.
- After each move, run the tests. A boundary move that breaks a
  test has changed behaviour or a contract — find out which before
  continuing.
- Do not invent a new layer to fix one smell. Use the layers the
  project already has unless the project genuinely has none, in
  which case say so and keep the new structure small.
