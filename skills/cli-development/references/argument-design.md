# Argument Design

The command surface is the tool's public interface. Design it the
way an API is designed: consistent, discoverable, and hard to misuse.

## Subcommands or flags

- Several distinct jobs: subcommands (`tool count`, `tool columns`).
  Each gets its own help, its own options, and room to grow.
- One job with variations: options on a single command. Do not
  invent subcommands to hold one flag each.
- Keep verbs consistent across subcommands and sibling tools:
  `add`, `remove`, `list`, `show` mean the same thing everywhere
  they appear.
- A subcommand name is typed often; keep it short, lowercase, and
  free of underscores. Aliases help discoverability only when they
  are documented in the help.

## Positionals and options

- One positional for the one obvious input — usually the file or
  the name being acted on. Two positionals only when their order is
  unmistakable (`tool copy SOURCE DEST`).
- Everything else is an option. Every option has a long form
  (`--output`); short forms (`-o`) only for options used constantly,
  because short letters are a scarce namespace.
- Boolean options are flags, not values: `--json`, not
  `--json=true`. Negations are explicit where needed (`--no-cache`),
  not a second spelling of the same switch.
- Defaults do the common thing, so the shortest invocation is the
  most frequent one. A required option that is always given the same
  value is a default waiting to happen.
- Accept `-` for stdin or stdout where a file is expected, when the
  tool's data flows that way. It is the convention pipelines expect.

## Help text teaches

- The top-level help states what the tool does in one line, lists
  subcommands with one-line purposes, and shows the common
  invocation.
- Each subcommand's help describes its options with defaults stated,
  and includes an example for anything a new user would guess wrong.
- Error messages for bad usage show the relevant help fragment, not
  the entire manual and not a bare "invalid argument".

## Stability

- Once callers depend on a flag, renaming it is a breaking change.
  Add the new spelling, keep the old one working, and deprecate in
  the help before removing anything.
- Output shape is part of the surface too. Human-readable output may
  evolve; a `--json` mode's shape is a contract and changes only
  with a version decision.
