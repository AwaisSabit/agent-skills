# Backend-development examples

A validated order handler: the worked example from the skill.

- `backend_handler.py` — the handler (standard library only):
  validates the payload, returns a structured error instead of
  raising on bad input, and never trusts the caller-supplied
  price — it looks the price up from the catalogue.
- `test_backend_handler.py` — six tests: a valid order returns
  201 with the server price, a caller-supplied price is ignored,
  an unknown item and a zero quantity return 400 with the field
  named, a non-object body returns 400 instead of crashing, and
  a boolean quantity is rejected. Run from this folder:

  ```text
  $ ~/workspace/30-day-plan/namaz-times-flask/.venv/bin/python -m pytest test_backend_handler.py -q
......                                                                   [100%]
6 passed in 0.02s
  ```

Validate everything at once with `bash ../validate.sh` from the
skill folder.
