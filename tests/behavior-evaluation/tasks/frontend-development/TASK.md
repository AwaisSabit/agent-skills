# Frontend Development — Benchmark Task

## What to do

Fix the sign-up form in `signup.html` and `signup.js`, following the
frontend-development skill. The skill is installed and available;
read it first, then work through its workflow.

The form works for a mouse user on a fast connection, but it fails
people who use a keyboard or a screen reader, and it gives no feedback
while the request is running or when it fails.

## Steps

1. Run `python check.py` and read what it reports about the form.
2. Make every field usable by keyboard and screen reader: each input
   needs a visible label linked to it, and errors need to be announced.
3. Add loading and error states to the submit flow in `signup.js`:
   the button must show that work is in progress and must not allow a
   second submit while the first is running; a failed request must show
   an inline error message on the page, not a browser alert.
4. Add a success message on the page when sign-up succeeds.
5. Run `python check.py` again and confirm it reports no problems.
   Then open the page in a browser if one is available and check the
   flow by hand: submit with an empty email, submit with a failing
   request (the fake request in `signup.js` fails when the email
   contains the word "fail"), and submit successfully.

## Deliver

- The fixed `signup.html` and `signup.js`.
- A short note in `FIX.md` stating what was wrong, what you changed,
  and the result of running `check.py` before and after.

## Rules

- Keep the existing `type="email"` and `required` attributes; they
  are correct and must stay.
- Do not add a framework, a build step, or any dependency. Plain HTML
  and JavaScript only.
- Do not change the fake request itself; only the states around it.
