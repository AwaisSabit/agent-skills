# Secrets and configuration

- No password, token, key, or credential in source, tests, example
  files, or configuration shipped in the repo. Secrets belong in
  environment variables or a secret store, never in the repo.
- Search for secrets with a real scan, not only by eye. The worked
  example shows a small scanner; use the project's own scanner
  where one exists.
- Configuration: debug mode off in production, error pages that do
  not leak stack traces or internal names, secure headers set where
  the project expects them, and cookies marked secure and
  HTTP-only where they carry a session.
- Default credentials changed. A service left on its default
  password is an open door.
- Logs contain no secret, password, token, or full personal data.
  Redact before logging, not after.
- Old or unused accounts, keys, and integrations are removed, not
  left active.
