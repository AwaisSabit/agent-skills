# Dependency management

- Map the dependencies before moving code: what the module imports,
  and what imports it. Moving a function without its dependencies
  breaks the build; moving it with too many creates a tangle.
- Break a dependency cycle by introducing a boundary: the shared
  piece moves to a lower layer both sides can use, or one side
  depends on an interface instead of the concrete code.
- When replacing a dependency, keep the old one working until the
  new one is proven: the tests pass against the new dependency, and
  the old one is removed only after that.
- Never add a dependency to support a refactor. If the refactor
  needs a new library, the refactor is doing too much.
- Check the versions the project already pins. A refactor that
  quietly upgrades a dependency is a different change.
