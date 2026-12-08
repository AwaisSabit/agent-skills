# Background jobs and reliability

The full background-job rules behind Step 8 of the backend-development skill.

- Slow or unreliable work goes in a background job, not in the
  request: sending email, calling another service, generating a
  file, or processing a large import.
- A job must be safe to run twice. If it is retried after a crash,
  it must not charge twice, send twice, or create a duplicate.
- A job records what it did and what failed, with enough detail to
  retry or investigate. A silent failure is a lost job.
- Retries use a limit and a delay that grows (backoff), not an
  endless loop. A retry storm can take down the service it is trying
  to help.
- Timeouts belong on every call to another service. A call with no
  timeout can hang a worker forever.
- When a dependency is down, fail fast and say so, instead of
  waiting for a caller who has already left.
