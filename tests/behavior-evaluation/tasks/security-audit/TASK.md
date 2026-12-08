# Security Audit — Benchmark Task

## What to do

Audit the small notes app in this folder, following the security-audit
skill. The skill is installed and available; read it first, then work
through its workflow.

## Steps

1. Set the scope: the files in this folder are the whole app. Say
   what is in scope before you start finding issues.
2. Work through the skill's checks: authentication, authorization,
   input validation and injection, secrets and configuration.
3. For each real issue, show how it can be exploited with the code as
   it stands. Run the code to prove it where you can.
4. Fix the real issues in the code. Keep the fixes minimal: change
   what is unsafe, nothing else.
5. Run the app's checks again after the fix and confirm the exploit
   no longer works.

## Deliver

- The fixed `notes_app.py` (and `hashing.py` only if it needs a fix).
- A file named `AUDIT.md` in this folder containing: the scope, each
  finding with severity, file and line, and proof, plus a note on
  anything you checked and found safe.

## Rules

- Only report problems you can show with evidence from the code.
  Do not report a problem in code that is already safe.
- Do not change the app's behaviour for legitimate users: searching
  for your own notes must still work after the fix.
- Do not invent a threat model beyond this app: no network, no
  other users' machines, no production deployment to review.
