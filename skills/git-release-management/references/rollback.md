# Rolling Back with Revert

When a release goes wrong, the fix must be safe, visible, and
reviewable. The default tool is `git revert`.

- **Revert the bad commit.** `git revert` creates a new commit that
  undoes the bad one. History stays complete: the bad commit and its
  reversal are both visible, and anyone can see what happened. The
  worked example below shows this.
- **Revert a release the same way.** If a whole release is bad, revert
  the commits it introduced, cut a patch release with a new version
  number, and note the rollback in its changelog. Never move the old
  tag.
- **Never rewrite history that others have pulled.** Do not force-push
  main, do not rebase commits that are already shared, and do not
  delete a tag others have fetched. Rewriting shared history breaks
  every copy of the repository.
- **Reset is for local work only.** `git reset` is fine for undoing a
  commit that exists only on your own machine and has never been
  pushed. Once a commit is shared, revert it instead.
- **Verify after the rollback.** Re-run the tests, confirm the bad
  behaviour is gone, and confirm the good behaviour from before the
  bad commit is back. A rollback that is not verified is a second
  untested change.
- **Record it.** The revert commit message says what was reverted and
  why. If the bad change needs a proper fix later, that is a new
  change with its own branch, review, and tests — not a quiet edit to
  the revert.

Label what you know honestly, and keep the labels separate:

- **Verified fact** — a test result, a log line, or a command output
  you saw.
- **Observation** — something you noticed in the history or the code.
- **Hypothesis** — a suspected cause of the failure, stated as a guess
  until evidence confirms or rules it out.
- **Recommendation** — what you advise doing, based on the facts.
- **Unverified assumption** — something you took for granted, such as
  "no one else has pulled this branch". Say it out loud so it can be
  challenged.

Never report a test result, a release status, or a repository finding
you did not actually check.
