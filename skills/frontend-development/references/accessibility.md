# Accessibility

The full accessibility rules behind Step 5 of the frontend-development skill.

Accessibility is not an extra. A page that cannot be used with a
keyboard or a screen reader is unfinished.

- Semantic HTML first: `button` for actions, `a` for navigation,
  `label` for every input, `h1` once per page with headings in order,
  `main`, `nav`, and `footer` landmarks.
- Every input has a visible label linked with `for` and `id`, and an
  error message linked with `aria-describedby` when there is an error.
- Errors are announced: an error region uses `role="alert"`, and
  status updates use `aria-live="polite"`.
- Everything reachable by mouse is reachable by keyboard, in a
  sensible order, with a visible focus indicator. Never remove the
  focus outline without replacing it with something equally visible.
- Colour is never the only way information is shown. An error needs
  text, not only red. A required field needs a label, not only a
  coloured asterisk.
- Contrast meets the project's standard (the usual bar is 4.5 to 1
  for normal text). Check it; do not guess it.
- Verify with a real check: run an automated accessibility check and
  tab through the page yourself. An automated check catches missing
  labels; it does not catch a confusing order or a misleading label.
