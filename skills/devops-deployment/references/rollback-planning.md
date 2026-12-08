# Rollback planning

Every deployment carries a rollback plan, written before the
deploy starts:

- How to roll back: the previous artefact, the previous config,
  and the exact command or button.
- How to know a rollback is needed: the error rate, the latency,
  or the health check that says the release is bad, and who
  decides.
- How long a rollback takes, and whether data written by the new
  version is still readable by the old version. A migration that
  the old code cannot read makes rollback unsafe — that must be
  known before the deploy, not discovered during it.
- Roll back on evidence, not on hope. If the health checks fail
  after a deploy, roll back first and investigate after. A live
  experiment on a broken system makes the outage longer.
