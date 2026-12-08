# DevOps & Deployment — Worked Example

## Files

- `server.py` — a scratch server: a small stand-in for a deployed
  service, standard library only. Serves `/health` and `/version`
  on `127.0.0.1:8765`. Usage: `python3 server.py [version]`; the
  version defaults to `1.4.2`. Pass a different version to stand in
  for a wrong deployment. Not a real deployment, and no container
  image is built here.
- `release.json` — the release config the check reads: the health
  URL, the version URL, and the expected version `1.4.2`.
- `verify_release.py` — the release-verification script. It checks
  the config loads and has its required keys, the health endpoint
  answers ok, and the live version matches the release. Exit code 0
  means every check passed, 1 means at least one failed. It reads
  no secrets and prints no secret values.

## Expected output

Right version, server running with 1.4.2:

```text
$ python3 verify_release.py release.json
[PASS] config file loads — release.json
[PASS] config has required keys — all present
[PASS] health endpoint returns ok — HTTP 200, status=ok
[PASS] live version matches release — live=1.4.2, expected=1.4.2
4/4 checks passed
```

Exit code 0.

Wrong version, server running with 9.9.9:

```text
$ python3 verify_release.py release.json
[PASS] config file loads — release.json
[PASS] config has required keys — all present
[PASS] health endpoint returns ok — HTTP 200, status=ok
[FAIL] live version matches release — live=9.9.9, expected=1.4.2
3/4 checks passed
```

Exit code 1.

Stopped service:

```text
$ python3 verify_release.py release.json
[PASS] config file loads — release.json
[PASS] config has required keys — all present
[FAIL] health endpoint returns ok — <urlopen error [Errno 111] Connection refused>
[FAIL] live version matches release — <urlopen error [Errno 111] Connection refused>
2/4 checks passed
```

Exit code 1. That last run is the point of the script: a
verification step that cannot fail is not a verification step.

Run `bash ../validate.sh` from this skill's folder to check all
three states at once.
