# Testing CLIs

A CLI's contract has three channels: exit code, stdout, stderr.
Tests assert on all three, for success and for the expected
failures. Testing only the logic behind the commands leaves the
contract itself unguarded.

## Test in-process first

When `main(argv)` returns a code instead of exiting, tests call it
directly and capture the streams — the same split a shell pipeline
sees, without subprocess overhead:

```python
def run(argv):
    stdout, stderr = io.StringIO(), io.StringIO()
    with redirect_stdout(stdout), redirect_stderr(stderr):
        code = csvtool.main(argv)
    return code, stdout.getvalue(), stderr.getvalue()
```

The worked example's tests use exactly this shape. In-process tests
are fast and precise; reserve subprocess tests for the few things
only a real process proves — the installed entry point runs,
`--version` prints, signals behave.

## What to cover

- **Success**: exit 0, expected data on stdout, stderr empty.
- **Machine-readable mode**: `--json` output parses as JSON and
  carries the documented fields.
- **Expected failures**: missing file, invalid value, empty input —
  exit 1, nothing on stdout, a message on stderr naming the cause.
- **Usage errors**: missing argument, unknown flag — exit 2, usage
  on stderr.
- **Help**: `--help` exits 0 and mentions each subcommand. Help is
  part of the interface; a refactor that breaks it breaks users.
- **Configuration precedence**: flag beats environment beats config
  file, tested with each layer set.
- **Destructive paths**: confirmation refused means nothing changed;
  dry-run writes nothing. Assert on the filesystem state, not only
  on output.

## Fixtures and isolation

- Small fixture files beside the tests, created in temporary
  directories when the tool writes. A test that writes into the
  repo or depends on the developer's home directory will fail on
  another machine.
- Environment variables set by a test are restored after it. A
  leaked variable makes the next test pass or fail for the wrong
  reason.
- Never test against real credentials, real services, or the
  network. A CLI test suite must run offline, quickly, anywhere.

## Golden output, carefully

Comparing full help text or full reports against a stored copy
catches accidental changes and also fails on every deliberate one.
Use golden comparisons for stable machine-readable output; assert
on key lines for human text.
