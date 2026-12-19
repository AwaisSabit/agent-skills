---
name: cli-development
description: Use when building or improving a command-line tool — argument and subcommand design, exit codes, stdout and stderr discipline, configuration, packaging entry points, or testing a CLI — to make a tool that composes in pipelines and fails clearly.
---

# CLI Development

A command-line tool is an interface other programs depend on. Its
contract is small and strict: arguments in, data on stdout, errors
on stderr, an exit code that tells the truth, and help text that
teaches the tool without a manual. Get those right and the tool
composes in pipelines, scripts, and cron jobs. Get them wrong and
every caller wraps it in workarounds.

## When to use

Use this skill when:

- Building a new command-line tool or adding a command to one.
- Designing arguments, options, and subcommands.
- A tool's output is hard to pipe, parse, or script against.
- Exit codes, error messages, or stream handling need fixing.
- A tool needs configuration: files, environment variables, flags,
  and their precedence.
- Packaging a tool so it installs as a command, and testing it.

## When not to use

Do not use this skill when:

- The interface is a web API or a graphical interface. HTTP design
  is [the api-development skill](../api-development/SKILL.md);
  interface design is
  [the frontend-development skill](../frontend-development/SKILL.md).
  The stream and exit-code contract here is specific to terminals.
- The task is a one-off script only its author will run once. A
  plain script with a `main()` guard is enough; the full contract
  matters when other people or programs call the tool.
- The task is the logic behind the commands — the parsing, the
  computation, the storage. Build that with
  [the python-development skill](../python-development/SKILL.md) or
  the relevant language skill; this skill wraps it in a command
  line.
- The task is automating an existing tool from a shell script. That
  is shell work; this skill is for the tool being called.

## Workflow

### Step 0 — Get oriented before designing commands

Inspect the context the tool will live in:

- Who calls it: humans at a terminal, scripts, cron, other tools —
  and on which operating systems.
- Existing conventions: tools in the same project or family, their
  flag styles, config locations, and output shapes. A new command
  that matches its siblings is learned for free.
- The language and packaging already in use, and how the tool will
  be installed.
- What the tool must never do: overwrite without asking, print
  secrets, or succeed silently while doing nothing.

### Step 1 — Set the depth to the risk

Depth adapts to complexity and risk. Say which depth you chose and
why, in one sentence, at the top of the report.

- Small and low risk (a personal utility, read-only): arguments,
  help text, correct streams and exit codes.
- Ordinary tool (others depend on it, it writes files): every step
  below, configuration precedence stated, tests for the contract.
- High risk (destructive actions, credentials, production systems):
  every step, plus confirmation or dry-run for destructive work, an
  audit trail of what ran, and review of the failure modes.

### Step 2 — Design the command surface

Nouns as subcommands when the tool does several jobs (`tool count`,
`tool columns`), verbs kept consistent across them. Positional
arguments for the one obvious input; options for everything else.
Every option has a long form; short forms only for the frequent
ones. Defaults do the common thing. `--help` at every level teaches
the tool, with examples in the help text for anything non-obvious.
Full detail:
[references/argument-design.md](references/argument-design.md).

### Step 3 — Honour the stream and exit-code contract

Data to stdout, errors and progress to stderr, always. Exit 0 on
success, 1 when the work failed, 2 when the command line itself was
wrong. Error messages name the file, value, or flag that failed and
say what to do about it. A tool that prints errors to stdout breaks
every pipeline downstream of it. Full detail:
[references/exit-codes-and-streams.md](references/exit-codes-and-streams.md).

### Step 4 — Layer configuration with stated precedence

Flags beat environment variables, environment beats a config file,
config file beats built-in defaults — or whatever order the project
states, stated once and documented in the help. Secrets come from
the environment, never from a flag value that lands in shell
history and process listings. Full detail:
[references/config-and-environment.md](references/config-and-environment.md).

### Step 5 — Package it as a command

Declare a console-script entry point so installation puts the
command on the path. Keep the entry point thin: parse, dispatch,
return an exit code. The logic lives in importable functions that
tests can call without a subprocess. Full detail:
[references/packaging-entry-points.md](references/packaging-entry-points.md).

### Step 6 — Test the contract, not just the logic

Tests call `main(argv)` in-process and assert on all three channels:
exit code, stdout, stderr. Cover success, the expected failures
(missing file, bad value), and usage errors. A CLI whose tests only
check the happy path will break its callers on the first bad input.
Full detail:
[references/testing-clis.md](references/testing-clis.md).

### Step 7 — Verify by using it

Run the tool the way its callers will: `--help` at every level, a
real command piped into another tool, a deliberate failure to see
the message and exit code. Report what was run and what it printed.

Label what you know honestly, and keep the labels separate:

- **Verified fact** — a command run and its real output or exit code.
- **Observation** — something seen in the code or help text.
- **Hypothesis** — a suspected usability problem, stated as a guess.
- **Recommendation** — what you advise, and why.
- **Unverified assumption** — something taken for granted, such as
  "callers always pass absolute paths". Say it out loud.

## Output format

Report the work in this fixed shape, so the reader can check it:

```text
Task: <the tool or command built or changed>
Depth: <small / ordinary / high risk, and why, in one sentence>
Commands: <subcommands and key options, one line each>
Contract: <stdout carries what, stderr carries what, exit codes>
Evidence:
  - Verified fact: <command run, output, exit code>
  - Observation: <what was seen>
  - Unverified assumption: <what was taken for granted>
Tests: <command run and real result, or "not run" with the reason>
Recommendation: <what to do next, if anything is left>
```

## Worked example

The worked example lives in [examples/](examples/README.md). It was
run for real; the outputs below are from those runs.

**csvtool: subcommands, streams, and exit codes** —
[examples/csvtool.py](examples/csvtool.py) inspects a CSV file with
two subcommands. Data goes to stdout; the missing-file error goes to
stderr with exit code 1; a usage error exits 2:

```text
$ python3 csvtool.py count outlets.csv
4
$ python3 csvtool.py count --json outlets.csv
{"file": "outlets.csv", "rows": 4}
$ python3 csvtool.py columns outlets.csv
name
area
rating
$ python3 csvtool.py count missing.csv
error: no such file: missing.csv
$ echo $?
1
```

[examples/test_csvtool.py](examples/test_csvtool.py) tests the same
contract in-process — five tests asserting exit code, stdout, and
stderr separately, including that a missing file writes nothing to
stdout. All five pass.

The report for this example:

```text
Task: Built csvtool with count and columns subcommands.
Depth: small — read-only inspection, no writes, no credentials.
Commands: count [--json] FILE; columns FILE.
Contract: data on stdout, errors on stderr, exit 0 success, 1 work failed, 2 usage error.
Evidence:
  - Verified fact: count printed 4; missing file exited 1 with the error on stderr.
  - Observation: --json output parses as JSON with the row count.
  - Unverified assumption: input CSVs have a header row; stated in the help.
Tests: python3 -m unittest test_csvtool — 5 tests, OK.
Recommendation: none for the example; a real tool would state its config precedence in --help.
```

## Checklist

Complete every item before reporting done.

- [ ] Step 0 ran: callers, operating systems, sibling-tool
  conventions, and packaging were checked, not assumed.
- [ ] The depth was set to the risk and stated in one sentence.
- [ ] Subcommands and options are consistent; every option has a
  long form; defaults do the common thing.
- [ ] `--help` works at every level and includes an example for
  anything non-obvious.
- [ ] Data goes to stdout only; errors and progress go to stderr.
- [ ] Exit codes tell the truth: 0 success, 1 work failed, 2 usage
  error; no failure path exits 0.
- [ ] Error messages name the file, value, or flag that failed.
- [ ] Configuration precedence is stated in the help; secrets come
  from the environment, not flag values.
- [ ] Destructive actions confirm, dry-run, or both, at the depth
  the risk demands.
- [ ] Tests assert exit code, stdout, and stderr for success and
  expected failures; the real result is reported.
- [ ] The tool was run by hand the way callers will run it,
  including one deliberate failure.
- [ ] Every claim is labelled: verified fact, observation,
  hypothesis, recommendation, or unverified assumption.

## Anti-patterns

- **Errors on stdout.** The first pipeline that consumes the tool
  ingests the error message as data. Errors and progress belong on
  stderr.
- **Exiting 0 on failure.** Scripts and cron jobs trust the exit
  code. A tool that fails quietly corrupts whatever runs after it.
- **A flag for everything, positionals for anything.** Ten
  positional arguments nobody can order correctly, or a flag
  required for the one obvious input. One obvious positional;
  options for the rest.
- **Secrets as flag values.** They land in shell history, process
  listings, and logs. Read secrets from the environment.
- **Interactive prompts in a scriptable path.** A tool that stops to
  ask a question hangs every cron job that calls it. Prompt only
  when attached to a terminal, and provide a flag that answers in
  advance.
- **Help text that lists flags without teaching.** `--help` is the
  manual most users will ever read. Include what the tool does, the
  common invocation, and an example.
- **Breaking output shape silently.** Callers parse stdout. Changing
  its format is a breaking change; version it, or offer a `--json`
  mode whose shape is the stable contract.
- **Logic inside the argument parser.** Business rules tangled into
  parsing callbacks cannot be tested without a subprocess. Parse,
  dispatch to importable functions, return a code.

## How to verify before reporting

- Run `--help` for the tool and every subcommand; confirm it teaches
  the common case.
- Run one real command and pipe its stdout into another tool;
  confirm only data flows through the pipe.
- Run one deliberate failure of each kind — missing file, bad
  value, usage error — and confirm the message, the stream, and the
  exit code.
- Run the test suite and report the real result, including the
  count. If it could not be run, say so.
- Confirm no failure path exits 0 and no error text reaches stdout,
  by test or by inspection of every return path.

## Scope and limitations

This skill covers the command-line contract: arguments, subcommands,
streams, exit codes, configuration, packaging, and CLI testing. It
does not cover:

- The logic behind the commands. Parsing, computation, and storage
  belong to the language and domain skills; this skill wraps them.
- Full-screen terminal interfaces. Menus, panes, and live redraws
  are a different discipline from a pipeline-friendly command.
- Shell scripting itself. Calling tools well from bash is its own
  topic; this skill is for the tool being called.
- Choosing a CLI framework. The contract here is framework-neutral;
  a framework's own documentation covers its use.

The skill is written for someone whose tool will be called by
programs as well as people. It does not make a tool useful by
itself — the commands still have to do work worth scripting — but it
keeps a useful tool from breaking its callers.

Back to the [skills list](../../README.md).
