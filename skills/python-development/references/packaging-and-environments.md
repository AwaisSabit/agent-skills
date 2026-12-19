# Packaging and Environments

A project that only runs on its author's machine is not finished.
The environment must be reproducible from files in the repo.

## Virtual environments

- One virtual environment per project, created inside or beside it
  and never committed:

  ```text
  python3 -m venv .venv
  .venv/bin/python -m pip install -e .
  ```

  On Windows the interpreter is `.venv\Scripts\python.exe`; the
  layout is the same idea.
- Run tools through the environment's interpreter
  (`.venv/bin/python -m pytest`) so "works on my machine" means the
  project's environment, not whatever is installed globally.
- Never install project dependencies into the system Python. Version
  clashes between projects follow sooner or later.

## Declaring dependencies

- `pyproject.toml` is the declaration: project name, version,
  supported Python versions, dependencies, and entry points in one
  file.
- Declare version ranges you have actually tested. An untested
  "any version" claim breaks the day a dependency ships a breaking
  release; an over-tight pin blocks security fixes. A common honest
  shape: a floor at the oldest version you test, and a ceiling
  below the next major version.
- Applications that deploy pin exact versions in a lock or
  requirements file, so production runs what was tested. Libraries
  declare ranges, so they can coexist with other packages.
- Before adding a dependency, check the standard library. CSV,
  JSON, dates, paths, arguments, HTTP clients for simple cases, and
  testing basics are built in. Each dependency is a supply-chain
  risk and an upgrade obligation; it should buy something real.

## Configuration and secrets

- Configuration comes from the environment or a config file the
  deployment supplies — never from constants edited per machine.
- Secrets never enter the repo: no keys in code, no committed
  `.env` with real values. Commit an example file with placeholder
  names only, and read the real values at runtime.
- Fail loudly at startup when required configuration is missing,
  naming the missing variable. A program that starts with a silent
  default secret is worse than one that refuses to start.

## Linting and formatting

- One formatter, run automatically, ends style arguments. Configure
  it in `pyproject.toml` so every contributor and CI run the same
  rules.
- A linter catches real bugs (unused imports, undefined names,
  mutable defaults) as well as style. Fix findings in code you
  touched; do not reformat or "fix" the whole repo in an unrelated
  change.
- Silencing a warning takes a comment at that line saying why the
  warning is wrong there. A bare ignore comment with no reason is a
  future bug with a permission slip.
