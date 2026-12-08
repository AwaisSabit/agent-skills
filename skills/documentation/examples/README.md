# Documentation — Examples

## `doc_check.py` — the mechanical doc check

Reads a Markdown file, parses every fenced Python sample, and
confirms every relative link points at a file that exists. Run it:

```text
$ python3 doc_check.py <doc.md>
```

It prints `OK` and exits 0 when the doc passes, or `FAIL` with the
exact problems and exits 1.

A good doc passes — `good_doc.md` in this folder:

```text
$ python3 doc_check.py good_doc.md
good_doc.md: OK — all Python samples parse, all relative links resolve.
```

A doc with a broken sample and a broken link fails with the exact
problems listed — `bad_doc.md` in this folder:

```text
$ python3 doc_check.py bad_doc.md
bad_doc.md: FAIL
  - line 3: code sample does not parse: '(' was never closed (<unknown>, line 1)
  - broken link: MISSING.md
```

The script catches a sample that does not parse and a link that
points nowhere. It does not check whether a sample is true — only
the human check in the skill does that, by running the example and
comparing the output with what the doc claims.

## `sample-project/` — a README fixed end to end

A tiny example package (`sampleproj`) whose README sent the reader
down wrong paths. The package code is untouched; only the docs were
fixed.

What was wrong with the starting README (running `doc_check.py`
on it failed on the broken link, and running its sample raised
`ImportError`):

1. **Wrong install command.** It said `pip install sample-project`.
   There is no such package; the local package is named
   `sampleproj`. The fix: `pip install -e .` from inside
   `sample-project/`.
2. **Wrong run command.** It said `python run.py`. There is no
   `run.py` in the project. The fix: `python -m sampleproj`, which
   prints `Hello from sampleproj`.
3. **Broken code sample.** It showed `greet_user("Ali")`. There is no
   function called `greet_user`; the package has `greet`. The fix:
   `greet("Ali")`, which returns `Hello, Ali!`.
4. **Broken link.** It linked to `docs/guide.md`, and there was no
   `docs/` folder at all. The fix: the missing guide was written, at
   `docs/guide.md`, rather than the link being changed.

The fixed `README.md` is in `sample-project/` now. Verify it:

```text
$ python3 doc_check.py sample-project/README.md
sample-project/README.md: OK — all Python samples parse, all relative links resolve.
$ cd sample-project && python3 -m sampleproj
Hello from sampleproj
$ python3 -c "from sampleproj import greet; print(greet('Ali'))"
Hello, Ali!
```
