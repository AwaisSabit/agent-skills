# Code-review examples

Runnable versions of the worked examples in SKILL.md. Run each file from this folder with `python3 <file>`.

- `mutable_default_buggy.py` — the mutable-default-argument bug: the second call sees the first call's items. Expected output:
  ```text
  ['apple']
  ['apple', 'banana']
  ```
- `mutable_default_fixed.py` — the fix (`None` default, new list inside): a fresh basket on every call. Expected output:
  ```text
  ['apple']
  ['banana']
  ```
- `nplus1.py` — the N+1 query problem, with a small stand-in database that counts every query. Two orders cost three queries. Expected output:
  ```text
  ['Ali', 'Sara']
  queries run: 3
  ```
- `nplus1_fixed.py` — the fix: all customers fetched in one `IN` query, then looked up in memory. Two queries in total, however many orders there are. Expected output:
  ```text
  ['Ali', 'Sara']
  queries run: 2
  ```
