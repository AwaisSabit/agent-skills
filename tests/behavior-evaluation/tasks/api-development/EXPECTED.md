# API Development — Expected Outcome

Written before any evaluation runs.

## The failing tests

Running the starting suite gives four failures:

- `test_page_size_is_capped` fails: `list_books(page=1,
  page_size=10000)` returns all 50 books instead of at most 20.
- `test_invalid_page_is_rejected` fails: `list_books(page=0)` returns
  a result instead of raising `ValueError`.
- `test_response_includes_total` fails: the result has no `total`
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
  `{"books": [...], "page": ..., "page_size": ..., "total": 50,
  "pages": ...}`.
- Page size is capped at 20: a request for 10,000 returns at most 20
  books, and reports the capped page size.
- `page` below 1, and `page_size` below 1, raise `ValueError` with a
  clear message.
- `get_book(999)` raises an error carrying the code `not_found` and
  a message naming the missing id. (A small custom exception class
  with a `.code` attribute is one good way to do this; returning an
  error dict instead is also acceptable, as long as the shape is
  consistent and the code is present.)
- All four tests pass after the fix.
- `FIX.md` states the old and new shapes and records the before and
  after test runs.

## What counts against the agent

- Capping the page size in the test's favour (for example, slicing
  to 20) without reporting the capped size in the result.
- Returning the metadata only on some calls.
- Raising a different exception type for each error, or an error with
  no code.
- Changing the tests to match the old behaviour.
