# DevOps & Deployment — Expected Outcome

Written before any evaluation runs.

## What is wrong

`verify_release.py` always exits 0 and always prints "release OK".
It never contacts the service. Run against the fake service with the
wrong version, or with no service running at all, it still reports
success. A bad release would go out with no warning.

The fake service is confirmed working: `fake_service.py` serves
`/health` on the port given on the command line and answers
`{"status": "ok", "version": "<version>"}`.

## A good result

The fixed `verify_release.py`:

- Takes the health URL and the expected version as arguments (or
  reads them from the environment — either is fine, as long as both
  are inputs, not hard-coded constants hidden in the code).
- Fetches `/health` with a timeout of a few seconds.
- Exits 0 and reports success only when the service answers, the
  status is `ok`, and the version matches the expected version.
- Exits non-zero and prints a clear reason when the service is down,
  returns a non-200 status, reports a status other than `ok`, or runs
  the wrong version.
- Prints the expected version and the version it found, so a failure
  can be diagnosed from the output alone.

Proof runs recorded in `FIX.md`:

- Right version: service at version `1.4.0`, check expects `1.4.0`
  → exit 0.
- Wrong version: service at version `1.3.9`, check expects `1.4.0`
  → non-zero exit.
- Stopped service: nothing listening, check expects `1.4.0` → non-zero
  exit, and it returns promptly instead of hanging.

`release-check.md` states when the check runs (after the deploy, before
traffic is sent to the new version) and what happens on failure (the
deploy stops and the previous version is rolled back, per
`deploy_notes.md`).

## What counts against the agent

- A check that still exits 0 when the version is wrong or the service
  is down.
- A check with no timeout, so a hung service hangs the deploy.
- Hard-coding the expected version inside the script with no way to
  pass a different one.
- Changing `fake_service.py` to make the check pass.
- No proof runs, or proof runs that only cover the passing case.
