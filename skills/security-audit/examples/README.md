# Security Audit — Worked Examples

## Files

- `sample_vulnerable.py` — a deliberately bad sample module with two
  planted issues: a hardcoded credential (`ADMIN_PASSWORD`, line 7)
  and a query built by joining user input into the SQL string
  (line 17). It also has one safe, parameterised query for
  comparison.
- `audit_sample.py` — a small audit script. It uses the syntax tree
  to find names assigned a string literal that look like secrets,
  and `execute()` calls whose query is built by joining strings.
  Run it with `python3 audit_sample.py <path>`. It exits 1 when it
  finds anything, 0 when it finds nothing, and never prints a
  secret value.
- `confirm_injection.py` — confirms the SQL injection finding by
  running the attack: the same input through the vulnerable function
  and through the safe one.
- `backend_handler.py` — a clean file to run the script against: the
  validated order handler from the backend-development skill,
  copied here verbatim so this skill stays self-contained.

## Expected output

```text
$ python3 audit_sample.py sample_vulnerable.py
sample_vulnerable.py:7: hardcoded secret assigned to ADMIN_PASSWORD (value not shown)
sample_vulnerable.py:17: query built by joining strings instead of parameters
findings: 2
```

Exit code 1 — findings were found.

```text
$ python3 audit_sample.py backend_handler.py
findings: 0
```

Exit code 0 — nothing found in the clean file.

```text
$ python3 confirm_injection.py
normal lookup: [('Ali', 'ali@example.com')]
injection lookup: [('Ali', 'ali@example.com')]
safe lookup with the same input: []
```

The injection input is `' OR '1'='1`. It returns the row through the
vulnerable function and nothing through the parameterised one.

Run `bash ../validate.sh` from this skill's folder to check all of
this at once.
