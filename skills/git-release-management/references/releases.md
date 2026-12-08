# Cutting a Release

A release is a versioned, tagged point in history plus notes that say
what changed. Cut it in this order:

1. **Confirm main is green.** Run the full test suite and confirm the
   checks pass. A release cut on a red suite ships a known-broken
   state.
2. **Choose the version.** Use semantic versioning:
   `vMAJOR.MINOR.PATCH`. Raise MAJOR for a breaking change, MINOR
   for a new feature that keeps compatibility, PATCH for a fix.
   Never reuse a version number, and never move a tag to a different
   commit after the release is announced.
3. **Write the changelog first, then tag.** The changelog entry lists
   what changed in this version, in plain English, grouped by what
   matters to the reader: new features, fixes, and breaking changes.
   Write it before tagging, so the tag points at a commit that
   already contains the notes.
4. **Tag with an annotated tag.** An annotated tag carries a message
   and a date, and it is the record of the release. A lightweight tag
   carries neither. Use `git tag -a v1.0.0 -m "First release"`.
5. **Push the tag.** A tag that stays on one machine is not a
   release. Push it where the project publishes releases. If no
   remote is configured, there is nothing to push to: verify the tag
   locally instead (`git rev-list -n 1 <tag>` must equal the release
   commit), and note in the release record that pushing was skipped
   because there is no remote.
6. **Announce it.** Say where the project announces releases: a
   release note, a message, or the project's usual channel. Include
   the version, the headline changes, and anything the reader must do
   to upgrade.

A changelog entry looks like this:

```text
# Changelog

## v1.0.0

- Add the project README
- Add a greeting helper
```

Each line is plain English, and each line matches a commit in the
release. A changelog that describes changes nobody can find in the
history is a claim without evidence.
