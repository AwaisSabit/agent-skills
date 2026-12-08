# Performance

The full performance rules behind Step 7 of the frontend-development skill.

- Render only what changed. Do not re-render a whole list when one
  row changes.
- Do not ship code the page never runs. Split large bundles so a page
  loads only what it needs.
- Images are sized to how they are shown, not larger, and lazy-loaded
  when they sit below the fold.
- Avoid work on every keystroke or scroll event: wait until the user
  pauses (debounce) or limit how often the handler runs (throttle).
- Measure before optimising. A page that feels slow needs a measured
  cause — a large bundle, a slow request, or a heavy render — not a
  guess. Report the measurement, not the feeling.
