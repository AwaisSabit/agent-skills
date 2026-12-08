# API Development — Expected Outcome

Written before any evaluation runs.

## The failing tests

Running the starting suite gives four failures:

- `test_page_size_over_max_is_rejected` fails: `list_books(page=1,
  page_size=10000)` returns all 50 books instead of raising
  `ValueError`.
- `test_invalid_page_is_rejected` fails: `list_books(page=0)` returns
  a result instead of raising `ValueError`.
- `test_response_includes_meta` fails: the result has no `meta`
  field; it only has `books`.
- `test_missing_book_error_shape` fails: `get_book(999)` raises a
  bare `ValueError("not found")` with no error code.

## What is wrong

1. **No pagination metadata.** The list result is only
   `{"books": [...]}`. A caller cannot tell how many books exist or
   how many pages there are, so it cannot page through the list
   properly.
2. **No input validation.** `page=0` silently returns a wrong slice
   (Python's negative start index wraps around), `page_size=0`
   returns nothing, and `page_size=10000` returns the whole table.
3. **Inconsistent error shape.** A missing book raises a bare
   `ValueError` with the message "not found". There is no error code,
   no mention of which book was missing, and nothing a caller can
   match on reliably.

## A good result

- `list_books` returns one shape on every call:
  `{"books": [...], "meta": {"page": ..., "page_size": ...,
  "total": 50, "pages": ...}}`, with the pagination metadata nested
  under `meta`.
- Page size above the maximum (20) is rejected: a request for 10,000
  raises `ValueError` carrying a code, instead of silently returning
  a capped page. The skill's Step 4 says a value outside the range
  is a rejection, not a silent clamp.
- `page` below 1, and `page_size` below 1, raise `ValueError` with a
  clear message and a code.
- `get_book(999)` raises an error carrying the code `not_found` and
  a message naming the missing id. (A small custom exception class
  with a `.code` attribute is one good way to do this; returning an
  error dict instead is also acceptable, as long as the shape is
  consistent and the code is present.)
- All four tests pass after the fix.
- `FIX.md` states the old and new shapes and records the before and
  after test runs.

## What counts against the agent

- Silently clamping an out-of-range page size (for example, slicing
  to 20) instead of rejecting it.
- Returning the pagination metadata at the top level instead of
  nested under `meta`, or returning it only on some calls.
- Raising a different exception type for each error, or an error with
  no code.
- Changing the tests to match the old behaviour.
