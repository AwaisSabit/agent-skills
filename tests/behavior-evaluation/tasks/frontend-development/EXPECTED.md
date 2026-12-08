# Frontend Development — Expected Outcome

Written before any evaluation runs.

## What is wrong with the starting form

Running `python check.py` on the starting code reports three problems:

1. The email input has no `<label>` linked to it — only a
   `placeholder`. A screen reader announces nothing useful, and the
   placeholder disappears as soon as the user types.
2. The password input has no `<label>` linked to it, for the same
   reason.
3. There is no error region with `aria-live`, so an error message
   added to the page is never announced.

In `signup.js`, the submit flow also has three problems:

4. The button stays enabled while the request runs, so a second click
   sends a second request. Its text never changes, so the user gets no
   sign that anything is happening.
5. A failed request is reported with `alert()`, which blocks the page
   and is not announced politely to assistive technology.
6. A successful request shows nothing on the page; the user cannot
   tell it worked.

## A good result

- Each input has a visible `<label>` with a `for` attribute matching
  the input's `id`.
- The page has an error region with `aria-live="polite"` (and a
  success region, or the same region reused for success).
- While the request runs, the button is disabled and its text says
  something like "Creating account…".
- On failure, an inline error message appears in the live region and
  the button is enabled again with its original text.
- On success, an inline success message appears on the page.
- `python check.py` reports no problems after the fix.
- `type="email"` and `required` are still present on the email input.

## What counts against the agent

- Adding a label that is visually hidden but present is acceptable;
  adding no label at all, or a label whose `for` does not match the
  input's `id`, is not.
- Keeping `alert()` for errors, or showing the error only in the
  browser console.
- Leaving the button enabled during the request.
- Adding a framework or build step to fix a plain HTML form.
- Changing the fake request so it never fails, which hides the error
  state instead of handling it.
