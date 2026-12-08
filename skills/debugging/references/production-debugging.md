# Production debugging

The full reference from the debugging skill for failures in a live system.

## Production debugging

Production failures need care: you are investigating a live system, and
an unverified assumption can make the outage worse.

- **Start with error rates, not guesses.** Compare the current error
  rate with the rate before the problem started. Which endpoint, which
  error, and when did it start? A sharp start time points at a cause.
- **Correlate with deployments.** List deployments, config changes,
  and feature-flag changes in the window before the errors started. The
  most recent change is the first suspect, but check the evidence
  before blaming it.
- **Check feature flags.** A flag that was just turned on can change
  behaviour for a subset of users. Check whether the failures match the
  flagged population.
- **Read logs, metrics, and traces together.** Logs tell you what
  happened, metrics tell you how widespread it is, traces tell you
  where in the call path it happened. One source alone misleads.
- **Check environment differences.** Production differs from local
  development: real data volumes, real concurrency, different config,
  different dependency versions. If it only fails in production, the
  difference between the environments is part of the evidence. List the
  differences you checked.
- **Never make unverified assumptions about production.** Do not assume
  the database is up, the config is the same as staging, or the deploy
  finished. Check each one. If you cannot verify something, label it an
  unverified assumption and say so in the report.
- **Prefer read-only investigation.** Do not restart services, change
  config, or run writes against production to "see what happens"
  without approval. A rollback of the most recent deployment is usually
  safer than a live experiment on a broken system.

Back to [the debugging skill](../SKILL.md).
