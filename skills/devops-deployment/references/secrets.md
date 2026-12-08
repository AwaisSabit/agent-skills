# Secrets

- Secrets — passwords, tokens, API keys, private keys — live in a
  secret store or the platform's secret handling, never in the
  repo, never in a container image, never in a log, and never in
  a chat message.
- Secrets are passed to the application through the environment or
  the platform's injection, not baked into config files that are
  committed.
- Rotate a secret the moment it is exposed, and check where else
  it may have spread: logs, artefacts, old images.
- Access to secrets is limited to the people and services that
  need them. A secret every developer can read is a secret that
  has already spread.
