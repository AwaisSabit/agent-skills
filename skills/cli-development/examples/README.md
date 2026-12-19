# CLI Development — Examples

One worked example, runnable with the standard library only
(`argparse`, `csv`, `json`). No new dependencies.

## `csvtool.py` — subcommands, streams, and exit codes

A small tool that inspects a CSV file. Two subcommands, `count` and
`columns`; data on stdout, errors on stderr; exit 0 on success, 1
when the work fails, 2 when the command line itself is wrong.
`main(argv)` returns the exit code instead of calling `sys.exit`
deep inside, so the tool can be tested in-process.

The fixture `outlets.csv` has a header and four data rows.

Run it:

```text
$ python3 csvtool.py count outlets.csv
4
$ python3 csvtool.py count --json outlets.csv
{"file": "outlets.csv", "rows": 4}
$ python3 csvtool.py columns outlets.csv
name
area
rating
$ python3 csvtool.py count missing.csv
error: no such file: missing.csv
$ echo $?
1
```

The error line goes to stderr, so `csvtool.py count outlets.csv |
wc -l` pipes only the number. A usage error — `python3 csvtool.py
count` with no file — prints usage to stderr and exits 2.

## `test_csvtool.py` — testing the contract

Five tests with the standard library's `unittest`, calling
`main(argv)` in-process and capturing stdout and stderr separately:
the count on stdout, JSON mode parsing cleanly, column names, a
missing file exiting 1 with nothing on stdout, and a usage error
exiting 2.

Run it:

```text
$ python3 -m unittest test_csvtool -v
```

Expected output ends with:

```text
Ran 5 tests in 0.004s

OK
```

The elapsed time varies; the count and the `OK` do not.
