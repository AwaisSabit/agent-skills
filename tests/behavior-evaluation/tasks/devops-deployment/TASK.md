# DevOps & Deployment — Benchmark Task

## What to do

Fix the release check for a small deploy, following the
devops-deployment skill. The skill is installed and available; read it
first, then work through its workflow.

The situation is in `deploy_notes.md`. The release check in
`verify_release.py` is broken: it always reports success, so a bad
release would go out without anyone noticing.

## Steps

1. Read `deploy_notes.md` and `verify_release.py`. Run the fake
   service and the current check to see the failure with your own
   eyes.
2. Fix `verify_release.py` so it really checks the release: fetch the
   health endpoint, confirm the service is up, and confirm the
   running version matches the expected version. It must fail loudly
   (non-zero exit) when the service is down, unhealthy, or running
   the wrong version.
3. Prove the fixed check both ways: it passes against the right
   version and fails against the wrong version and against a stopped
   service.
4. Write a short `release-check.md` explaining how the check fits
   into the deploy: when it runs, and what happens when it fails.

## Deliver

- The fixed `verify_release.py`.
- `release-check.md`.
- A short note in `FIX.md` stating what was wrong, what you changed,
  and the three proof runs (right version, wrong version, stopped
  service).

## Rules

- Use only the standard library. No new dependencies.
- Do not change `fake_service.py`; it stands in for the real service.
- The check must have a timeout, so a hung service fails the check
  instead of hanging the deploy.
