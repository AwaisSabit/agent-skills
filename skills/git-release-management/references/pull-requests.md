# Pull Requests

- Keep the pull request small. A reviewer can give a careful review
  to a few hundred lines; a thousand-line pull request gets skimmed.
  Split a large change into stacked or sequential pull requests.
- Describe what changed and why, in plain English. Link the issue or
  request it answers, if there is one. A pull request with no
  description makes the reviewer guess the intent.
- List how it was tested: the command run and the real result. Never
  claim tests passed unless they were actually run. See
  [the test-writing skill](../../test-writing/SKILL.md) for what good
  tests look like.
- Wait for the checks to pass and for the review. Do not merge a pull
  request with failing checks, and do not merge your own pull request
  without a review when the project requires one.
- Review the diff yourself before asking anyone else to. Read it as
  a stranger would. See
  [the code-review skill](../../code-review/SKILL.md) for how to review
  it.
- Merge with a clean history: one merge commit per pull request, or a
  squash into one plain-English commit, following the project's
  convention. Do not leave a trail of half-finished commits with
  messages like "fix typo" and "try again" in the shared history.
