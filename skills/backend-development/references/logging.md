# Logging and observability

The full logging rules behind Step 9 of the backend-development skill.

- Log what happened, not what you think happened: the request ID,
  the user or tenant, the action, the result, and how long it took.
- Log at the right level: errors for failures, warnings for
  degraded behaviour, info for normal operations worth tracing.
  Debug logs are for development, not for production noise.
- Never log a secret, a password, a token, or full personal data.
  Redact before logging, not after.
- Errors are countable. If an operator cannot count how often an
  endpoint fails, the logging is incomplete.
- Keep logs structured (one event, one line, named fields) where the
  project already does so, so they can be searched and counted.
