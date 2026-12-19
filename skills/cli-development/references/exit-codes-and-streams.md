# Exit Codes and Streams

Two output streams and one exit code carry the whole contract with
scripts. Keep them clean and the tool composes; mix them and every
caller pays.

## The streams

- **stdout is data.** Only the result the caller asked for: the
  count, the rows, the JSON. Nothing else, ever — no banners, no
  progress, no "done" messages.
- **stderr is for humans.** Errors, warnings, progress, and prompts
  go here, so a pipeline consuming stdout never ingests them.
- Progress output is off or minimal when stderr is not a terminal.
  A cron log full of spinner frames helps nobody; a single summary
  line does.
- Colour and decoration only when the stream is a terminal, and
  never in data output. A `--no-color` flag and respect for the
  `NO_COLOR` convention cost little.

## Exit codes

- **0** — the work succeeded. Only then.
- **1** — the work failed: file missing, value invalid, service
  unreachable. The message on stderr says which and why.
- **2** — the command line itself was wrong: unknown flag, missing
  argument, bad combination. This is the convention argument
  parsers already use; keep it.
- Distinct codes beyond these only when callers genuinely branch on
  them, documented in the help. A code per error type that nobody
  checks is noise; one truthful non-zero is the contract.

## Error messages

- Name the thing that failed: the path, the value, the flag.
  "error: no such file: missing.csv" beats "error: operation
  failed" every time.
- Say what to do about it when there is an obvious remedy: the
  expected format, the flag that overrides, the command that shows
  valid values.
- One clear line for expected failures. A traceback is for bugs;
  when one escapes, it should still exit non-zero, and the message
  above it should say the tool hit an internal error.
- Never print a secret back in an error message, a log line, or a
  config dump. Redact by default.

## Partial success

When a tool processes many items and some fail, decide and document:
fail fast on the first error, or continue and report the failures
with a non-zero exit at the end. Either is defensible. Exiting 0
after partial failure is not.
