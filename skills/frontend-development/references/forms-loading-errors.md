# Forms, loading, and errors

The full rules for forms, loading, and error states behind Step 6 of the frontend-development skill.

- Validate on the client for fast feedback and on the server for
  truth. Client-side validation is a convenience, never the security
  boundary.
- Show errors next to the field they belong to, in plain words that
  say what is wrong and how to fix it. "Enter a valid email address"
  is useful; "Invalid input" is not.
- Keep the user's input when a submission fails. Never clear a form
  because the server rejected it.
- Disable the submit button while a request is in flight, or ignore
  the second click, so a double click does not submit twice.
- Every screen that waits for data has three states: loading,
  loaded, and failed. A blank screen is not a loading state. A
  failed load says what happened and offers a way to retry.
- An empty list says the list is empty and what to do next, instead
  of showing a blank page.
