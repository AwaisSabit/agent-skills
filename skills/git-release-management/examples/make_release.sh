#!/usr/bin/env bash
# make_release.sh — the git-release-management worked example, as a
# real runnable script.
#
# Builds a scratch repository in a temporary directory, makes two
# plain-English commits, writes a changelog, cuts the first release
# with an annotated tag, then shows a rollback: a bad commit is made
# and undone with git revert. Prints the verification at each stage.
#
# Usage: bash make_release.sh
# The scratch directory is removed on exit; its path is printed first
# so you can inspect it by commenting out the trap line.

set -eu
cd "$(dirname "$0")"

work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
echo "scratch repo: $work"
cd "$work"

git init -q -b main
# Identity via the environment, so the script does not depend on any
# global git config on the machine running it.
export GIT_AUTHOR_NAME="Release Demo" GIT_AUTHOR_EMAIL="demo@example.invalid"
export GIT_COMMITTER_NAME="Release Demo" GIT_COMMITTER_EMAIL="demo@example.invalid"

# First two commits, in plain English.
echo "# Demo Project" > README.md
git add README.md
git commit -q -m "Add the project README"

printf "def greet(name):\n    return f'Hello, {name}'\n" > app.py
git add app.py
git commit -q -m "Add a greeting helper"

# The changelog is written first, then the release is tagged, so the
# tag points at a commit that already contains the notes.
printf '# Changelog\n\n## v1.0.0\n\n- Add the project README\n- Add a greeting helper\n' > CHANGELOG.md
git add CHANGELOG.md
git commit -q -m "Add the changelog for the first release"
git tag -a v1.0.0 -m "First release"

echo "--- history at the release ---"
git log --format='%d %s'
echo "--- tags ---"
git tag -l

# Verification 1: the tag points at the final (release) commit.
release_commit="$(git rev-parse HEAD)"
tag_commit="$(git rev-list -n 1 v1.0.0)"
if [ "$tag_commit" = "$release_commit" ]; then
    echo "tag v1.0.0 points at release commit: yes"
else
    echo "tag v1.0.0 points at release commit: NO"
    exit 1
fi

# Verification 2: the greeting works on the tagged commit.
python3 -c "from app import greet; assert greet('Ali') == 'Hello, Ali', greet('Ali')"
echo "greet test on the tagged commit: PASS"

# Rollback demonstration: a bad commit changes the greeting so it
# ignores the name, then git revert undoes it with a new commit
# instead of rewriting history.
printf "def greet(name):\n    return 'Hello'\n" > app.py
git add app.py
git commit -q -m "Simplify the greeting"
git revert --no-edit HEAD

echo "--- history after the revert ---"
git log --format='%d %s'

# Verification 3: the tag still points at the release commit.
if [ "$(git rev-list -n 1 v1.0.0)" = "$release_commit" ]; then
    echo "tag v1.0.0 still points at release commit: yes"
else
    echo "tag v1.0.0 still points at release commit: NO"
    exit 1
fi

# Verification 4: the file is back to the good version, and the
# greeting works again.
echo "--- app.py after the revert ---"
cat app.py
python3 -c "from app import greet; assert greet('Ali') == 'Hello, Ali', greet('Ali')"
echo "greet test after the revert: PASS"
