# Deploy notes: notes service, release 1.4.0

## The service

A small notes service. It serves one endpoint:

- `GET /health` returns `{"status": "ok", "version": "<version>"}`.

`fake_service.py` stands in for the real service during this task.
Run it with a port and a version:

```text
python fake_service.py 8123 1.4.0
```

## The release

- Version `1.4.0` is ready to deploy to staging.
- The deploy steps are: stop the old version, start the new one,
  run the release check, then send traffic to it.
- If the release check fails, the deploy stops and the previous
  version (`1.3.9`) is started again. That rollback is the safety net;
  the check is what triggers it.

## The problem

`verify_release.py` is supposed to be the release check. It currently
always reports success without contacting the service. A release of
the wrong version, or a release that never started, would pass the
check.
