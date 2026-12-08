# Dependencies

- List the dependencies and their versions from the project's own
  lock file, not from memory.
- Check them against a vulnerability source the project trusts
  (the language's advisory database, or the project's own scanner).
  Report each known vulnerability with its severity and whether the
  project actually uses the vulnerable part.
- A dependency with no maintainer, no recent release, or a known
  unpatched issue is a risk. Say so, and say what replaces it.
- Do not add a new dependency to fix an audit finding unless the
  finding needs one. Prefer the smallest change that removes the
  risk.
- Pin versions where the project pins them, and say what the update
  path is: which version fixes it, and what breaks by updating.
