# Packaging and Entry Points

A tool is finished when installing it puts the command on the path
and running the command works from any directory.

## Console-script entry points

Declare the command in the package metadata, pointing at a `main()`
function:

```toml
[project.scripts]
csvtool = "csvtool:main"
```

- `main(argv)` takes the argument list and returns the exit code.
  The entry point wrapper turns the return value into the process
  exit status. Logic never calls `sys.exit` deep inside itself —
  that makes it untestable and unusable as a library.
- Keep the entry point thin: parse arguments, dispatch to importable
  functions, translate expected failures into messages and codes.
- The module also runs as `python -m csvtool` when it has a
  `__main__` guard, which helps in environments where the console
  script is not installed yet.

## Version reporting

- `--version` prints the tool name and version and exits 0. Scripts
  and bug reports depend on it.
- The version comes from package metadata, in one place. A version
  string copied into three files will disagree with itself.

## Installation honesty

- Declare supported platforms and language versions in the package
  metadata, and only what was actually tested.
- Dependencies are declared with tested version ranges. A tool that
  breaks on install because a dependency moved has failed before
  its first command.
- Data files the tool needs at runtime ship inside the package and
  are loaded relative to the package, never relative to the current
  working directory. Callers run tools from wherever they are.

## Updating without breaking callers

- Removing or renaming a flag, changing output shape, or changing
  an exit code's meaning is a breaking change. Version it as one,
  and say so in the changelog.
- Deprecate before removing: warn on stderr, keep working for a
  release or two, then remove. Callers in cron jobs do not read
  release notes; the warning in their log is the notice.
