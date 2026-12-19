# Configuration and Environment

A tool that grows beyond a few flags needs configuration. The rules
are about precedence and secrets, and both must be stated, not
discovered.

## Precedence, stated once

A common, defensible order, highest first:

1. Command-line flags — the explicit, per-run choice.
2. Environment variables — the deployment's choice.
3. A config file — the user's standing choice.
4. Built-in defaults — the tool's choice.

Whatever order a project picks, write it in the help and the README,
and apply it uniformly to every setting. A setting that quietly
follows a different order is a bug report waiting to happen.

## Config files

- One documented location, following platform convention, with a
  flag to point elsewhere (`--config PATH`) for testing and for
  users who keep dotfiles their own way.
- A missing config file is normal, not an error. A malformed one is
  an error that names the file and the line.
- Unknown keys in the config warn or fail — silently ignoring a
  misspelled key leaves the user believing a setting is active when
  it is not.
- Show the effective configuration on request (`tool config show`
  or a `--verbose` line) with secrets redacted. Debugging "why did
  it use that value" should take one command.

## Environment variables

- Prefix them with the tool's name (`CSVTOOL_TIMEOUT`) so they do
  not collide with other tools or the shell.
- Parse and validate them like flag values, with the same error
  messages naming the variable when the value is bad.

## Secrets

- Secrets come from the environment or a secret store, never from a
  flag value: flags land in shell history, process listings, and
  logs.
- Never echo a secret back — not in errors, not in config dumps,
  not in debug output. Redact to a fixed marker.
- Fail at startup, naming the missing variable, when a required
  secret is absent. Starting with a silent placeholder secret is
  worse than refusing to start.
