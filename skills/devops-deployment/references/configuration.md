# Configuration per environment

- Configuration that changes between environments — URLs, feature
  flags, timeouts, log levels — lives outside the code, in
  environment variables or a config file per environment. The same
  artefact deploys to every environment; only the config changes.
- Every environment is named and documented: what it is for, who
  can deploy to it, and what data it holds. Production data never
  appears in a non-production environment.
- Config changes are reviewed like code changes. A wrong value in
  a config file can take a service down as surely as a wrong line
  of code.
- Check config before deploying, not after: required keys present,
  values in range, URLs reachable where they should be. The
  worked example in ../examples/verify_release.py shows a check
  script doing exactly this.
