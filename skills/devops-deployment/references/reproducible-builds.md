# Reproducible builds

- One command builds the project from a clean checkout, with no
  manual steps and no state left over from a previous build.
- Dependencies are pinned: a lock file, exact versions, or a
  container image digest. A build that picks up the newest version
  of a dependency on its own will break on a day nobody chose.
- The build runs the same way locally and in CI. If it only works
  on one machine, it is not reproducible.
- Build artefacts are versioned and stored, so a release can be
  re-deployed from the stored artefact instead of rebuilt. Never
  deploy from a developer's working copy.
