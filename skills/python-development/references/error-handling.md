# Error Handling

Errors are part of a module's interface. A caller should be able to
tell, from the exception type and message, what failed and whether
retrying could help.

## Raise specifically

- Raise the narrowest built-in that fits (`ValueError` for a bad
  value, `KeyError` for a missing key, `FileNotFoundError` for a
  missing file), or a small custom exception subclassing the closest
  built-in when callers need to catch your errors as a group.
- The message names the value that failed and the rule it broke:
  "quantity must be at least 1", "unit price cannot be negative:
  Broken". A message that could come from anywhere helps nobody.
- Validate at the boundary — construction, parsing, the public
  function entry — so invalid data fails once, early, close to its
  source.

## Catch narrowly, where you can act

- Catch the specific exception you expect, at the level that can do
  something about it: retry, fall back, convert to a user-facing
  message, or add context and re-raise.
- `raise ... from error` when converting one exception to another,
  so the original cause stays in the traceback.
- Never a bare `except:` — it also catches `KeyboardInterrupt` and
  `SystemExit`. `except Exception` is nearly as broad; use it only
  at a top-level boundary that logs and reports, never around a
  block whose failures you have not thought about.
- Never swallow silently. An empty `except: pass` turns a loud bug
  into wrong data later. If ignoring is genuinely correct, comment
  why, in the code, at that spot.

## Do not hide failure in return values

- Returning `None`, `-1`, or an empty list to mean "it failed" forces
  every caller to remember to check, and the one that forgets
  corrupts data quietly. Raise instead.
- The exception: `None` as a documented, expected answer ("no such
  user") is fine when the type says `User | None` and callers handle
  it. The difference is whether absence is a normal outcome or a
  failure.

## Context managers for resources

Files, connections, locks, and temporary directories are opened with
`with`, so they close on every path, including exceptions:

```python
with path.open(encoding="utf-8") as handle:
    text = handle.read()
```

A resource closed only on the happy path leaks exactly when the
program is already in trouble.
