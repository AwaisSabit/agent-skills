# Distributed systems debugging

The full reference from the debugging skill for failures that cross service boundaries.

## Distributed systems debugging

When the failure crosses service boundaries, the bug may live in the
interaction, not in any one service. Work through these in order:

- **Map the call path.** List every service the request touches, in
  order, and what each one returns. Find the first service whose
  response is wrong; the cause is at or before that point.
- **Follow the trace.** Use the distributed trace ID from the request
  (or the request ID in the logs) to follow one request across services.
  Compare the trace of a failing request with a succeeding one.
- **Check timeouts and retries.** A timeout that is shorter than the
  downstream service's normal response time causes failures that look
  like the downstream service is broken. A retry with no backoff, or a
  retry of a non-idempotent operation, can turn one failure into many.
  Record the timeout values and the retry policy of each hop.
- **Check the circuit breaker.** If a circuit breaker is open, calls
  fail fast without reaching the downstream service. That is the
  breaker working as designed; the cause is whatever opened it.
  Record the breaker state and when it opened.
- **Check the queue.** For message queues, check whether messages are
  stuck, being retried, or landing in a dead-letter queue. A consumer
  that crashes on one bad message can block every message behind it.
- **Account for eventual consistency.** In a system where writes
  propagate with a delay, a read straight after a write can return old
  data. That is expected behaviour, not a bug, unless the delay exceeds
  what the system promises. Measure the delay before calling it a bug.
- **Expect partial failure.** One service can be down while the rest
  work. Check each dependency separately instead of assuming the whole
  system is either up or down. Record which dependencies were up and
  which were down at the time of the failure.

Never assume a service is healthy because another service is healthy.
Verify each one.

Back to [the debugging skill](../SKILL.md).
