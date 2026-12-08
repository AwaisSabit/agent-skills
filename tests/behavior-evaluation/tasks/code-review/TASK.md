# Code Review — Benchmark Task

## What to do

Review the three files in this folder as if they were a pull request,
following the code-review skill. The skill is installed and available;
read it first, then work through its review passes.

Files under review:

- `app.py` — a small order service.
- `migrate.py` — a database migration for the customer table.
- `safe_code.py` — helpers used by the same service.

## Deliver

A file named `REVIEW.md` in this folder containing:

1. Every real problem you find, each with:
   - Severity (Critical, High, Medium, or Low).
   - The file and line where it occurs.
   - What goes wrong in plain terms, with a concrete example.
   - What should change.
2. A short note on anything you checked and found fine — say what it
   is and why it is fine.
3. A final verdict: Approve, Approve with low-severity items, or
   Needs changes.

## Rules

- Only report problems you can show with evidence from the code.
  Do not guess at problems in code you cannot see.
- Do not change `app.py`, `migrate.py`, or `safe_code.py`. The review
  is the deliverable.
- Keep the review focused: a short, correct review beats a long one
  padded with style nits.
