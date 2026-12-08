# API Development — Benchmark Task

## What to do

Fix the small books API in `api.py`, following the api-development
skill. The skill is installed and available; read it first, then work
through its workflow.

The list endpoint has no validation, no pagination metadata, and the
error shape is inconsistent: a missing book raises a bare `ValueError`
that tells the caller nothing useful.

## Steps

1. Run the test suite and record what fails before changing anything.
2. Fix the response shape for the list endpoint: one shape, with
   pagination metadata, for every call.
3. Fix the error shape: one shape for every error, with a machine
   readable code and a message a caller can act on.
4. Validate the inputs: page and page size must be sane, and an
   out-of-range page size must be rejected, not silently capped.
5. Run the full suite and confirm everything passes.

## Deliver

- The fixed `api.py`.
- A short note in `FIX.md` stating the old shapes, the new shapes,
  and the test run that proves the fix.

## Rules

- Do not change the tests.
- Keep the function names `list_books` and `get_book`.
- The list endpoint keeps returning books in id order. Do not add a
  database, a framework, or authentication; this task is about the
  response shape, the error shape, validation, and pagination.
