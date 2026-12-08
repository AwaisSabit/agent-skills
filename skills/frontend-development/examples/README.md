# Frontend-development examples

An accessible sign-in form: the worked example from the skill.

- `signin.html` — the form: two fields (email, password), each
  `label` linked to its input with `for` and `id`, each input
  pointing at its error element with `aria-describedby`, errors
  using `role="alert"`, a polite `aria-live` region for form
  status, and a submit button with an explicit type. It loads
  `signin.js`.
- `signin.js` — the submit behaviour: validates inline, disables
  the button and changes its text to "Signing in…" while the
  request is in flight, shows errors inline next to the field,
  and never uses `alert()`. It runs in a browser and in Node,
  where it exports `setupSigninForm` for the check below.
- `check_form.py` — checks the form's structure with the standard
  library only. Run `python3 check_form.py` from this folder.
  (Adapted from the version printed in the skill: it reads
  `signin.html` next to itself instead of a fixed /tmp path.)
  Expected output:

  ```text
  $ python3 check_form.py
PASS  page has a main landmark
PASS  page has exactly one h1
PASS  form uses method post
PASS  every input has a matching label
PASS  every input has an autocomplete value
PASS  every input points at an error element
PASS  error elements use role=alert
PASS  a polite live region reports form status
PASS  submit button has type=submit
checks passed: 9/9
  ```

- `check_signin.js` — checks the form and the script as text, then
  drives the real submit flow with a small DOM stub: a valid
  submit disables the button during the request and restores it
  with a status message on success, an invalid submit shows an
  inline error without sending anything, and a failed submit
  shows an inline error and restores the button. Run
  `/usr/bin/node check_signin.js` from this folder. Expected
  output:

  ```text
  $ /usr/bin/node check_signin.js
PASS  every input has a matching label
PASS  error elements use role=alert
PASS  a polite live region reports form status
PASS  the form loads signin.js
PASS  the submit script never uses alert()
PASS  the submit script disables the button during the request
PASS  the submit script changes the button text during the request
PASS  the submit script shows errors inline
PASS  valid submit disables the button and changes its text during the request
PASS  successful submit sets a status message and restores the button
PASS  invalid submit shows an inline error and never sends the request
PASS  invalid submit leaves the button enabled
PASS  failed submit disables the button during the request
PASS  failed submit shows an inline error and restores the button
checks passed: 14/14
  ```

What is not verified here: no browser is involved, so nothing here
proves a screen reader announces the form well — that still needs a
manual pass with a keyboard and a screen reader, as the skill says.

Validate everything at once with `bash ../validate.sh` from the
skill folder.
