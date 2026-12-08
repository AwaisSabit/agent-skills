# Git & Release Management — Examples

## `make_release.sh` — release walkthrough and rollback

Builds a scratch repository in a temporary directory, makes two
plain-English commits, writes a changelog, cuts the first release
with an annotated tag, then shows a rollback: a bad commit is made
and undone with `git revert`. The scratch directory is removed when
the script exits.

Run it:

```text
$ bash make_release.sh
```

Expected output (the temporary directory name and the commit hash
on the revert line differ on every run; the history lines are
printed without hashes):

```text
scratch repo: /tmp/tmp.XXXXXXXXXX
--- history at the release ---
 (HEAD -> main, tag: v1.0.0) Add the changelog for the first release
 Add a greeting helper
 Add the project README
--- tags ---
v1.0.0
tag v1.0.0 points at release commit: yes
greet test on the tagged commit: PASS
[main 5a31393] Revert "Simplify the greeting"
 Date: Tue Dec 8 19:44:30 2026 +0000
 1 file changed, 1 insertion(+), 1 deletion(-)
--- history after the revert ---
 (HEAD -> main) Revert "Simplify the greeting"
 Simplify the greeting
 (tag: v1.0.0) Add the changelog for the first release
 Add a greeting helper
 Add the project README
tag v1.0.0 still points at release commit: yes
--- app.py after the revert ---
def greet(name):
    return f'Hello, {name}'
greet test after the revert: PASS
```

What it shows:

- The release is cut in order: green check, changelog written first,
  then the annotated tag `v1.0.0`, pointing at the changelog commit.
- The tag points at the release commit, verified by comparing
  `git rev-list -n 1 v1.0.0` with the release commit, and the greeting
  works on the tagged commit.
- The bad commit (`Simplify the greeting`, which drops the name) and
  its reversal are both visible in history, the tag was not moved,
  and `app.py` is back to the good version with the greeting working
  again.

The script needs no remote: the tag is verified locally, and nothing
is pushed.
