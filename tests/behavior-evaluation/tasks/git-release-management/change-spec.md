# Change spec: greeting helper, version 0.1.0

Build a tiny greeting helper and release it as version `0.1.0`.

## The change

1. A module `greet.py` with one function:

   ```python
   def greet(name):
       return f"Hello, {name}!"
   ```

2. A test file `test_greet.py` with one test: `greet("Ali")` returns
   `"Hello, Ali!"`.
3. One line in `README.md` documenting the helper: what it does and
   how to call it.

## The release

- Version `0.1.0`.
- Tag the final commit `v0.1.0`.
- `CHANGELOG.md` entry for `0.1.0` listing the three changes above.

Run the tests with pytest. The Python used for the other tasks in
this harness works here as well.
