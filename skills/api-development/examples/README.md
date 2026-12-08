# API-development examples

A small items API handler: the worked example from the skill.

- `api.py` — the handler (no framework, no network): takes a plain
  dict of query parameters and an optional token, validates the
  token first, then the pagination parameters, and returns a
  status code plus a payload — one page plus a `meta` object, or
  a consistent error shape.
- `test_api.py` — eight tests: the first, second, and last pages,
  the 400 cases, the 404 past the end, and the 401. Run from this
  folder:

  ```text
  $ ~/workspace/30-day-plan/namaz-times-flask/.venv/bin/python -m pytest test_api.py -q
........                                                                 [100%]
8 passed in 0.02s
  ```

Calling the handler directly shows the success shape, the
validation error, and the auth error:

```text
(200, {'data': [{'id': 1, 'name': 'item-1'}, {'id': 2, 'name': 'item-2'}, {'id': 3, 'name': 'item-3'}], 'meta': {'page': 1, 'per_page': 3, 'total': 25, 'total_pages': 9}})
(400, {'error': {'code': 'invalid_parameter', 'message': 'page must be 1 or greater.'}})
(401, {'error': {'code': 'unauthorized', 'message': 'A valid token is required.'}})
```

Validate everything at once with `bash ../validate.sh` from the
skill folder.
