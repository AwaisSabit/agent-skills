# Project Layout

A layout a stranger can navigate beats a clever one. The goal: from
the folder names alone, a reader can guess where a thing lives.

## A small package

```text
project/
  pyproject.toml
  README.md
  src/
    mypackage/
      __init__.py
      core.py
      cli.py
  tests/
    test_core.py
    test_cli.py
```

- The `src/` layout keeps the package out of the working directory,
  so tests import the installed package, not whatever happens to sit
  beside them. Import mistakes surface in testing instead of after
  release.
- One job per module. A module named for its contents (`pricing.py`,
  `storage.py`) ages better than `utils.py`, which collects unrelated
  helpers until nobody knows what is in it. When a helper is used by
  one module, it lives in that module.
- `__init__.py` stays small: re-export the public names if the
  package has a public surface, and nothing else. Logic in
  `__init__.py` runs on every import and surprises readers.
- Tests mirror the package: `tests/test_core.py` tests
  `mypackage/core.py`. A test file nobody can find is a test nobody
  updates.

## Scripts and entry points

- A runnable module ends with the guard, and the work lives in a
  `main()` function that can be imported and tested:

  ```python
  def main() -> int:
      ...
      return 0

  if __name__ == "__main__":
      raise SystemExit(main())
  ```

- An installed tool declares a console script in `pyproject.toml`
  pointing at that `main()`. Users run the command name, not a file
  path.
- Importing any module must be free of side effects: no file reads,
  no network calls, no printing, no argument parsing at import time.
  Side effects belong in `main()`.

## Naming

- Modules and functions: `snake_case`. Classes: `PascalCase`.
  Constants: `UPPER_SNAKE_CASE`. A leading underscore means private
  to the module; respect it from outside.
- Names say what a thing is, not how it is stored: `pending_orders`,
  not `order_list2`. Boolean names read as questions: `is_paid`,
  `has_discount`.
- Follow the project's existing names when they differ from these
  defaults. Consistency inside one codebase beats any external rule.
