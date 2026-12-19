"""csvtool: a small command-line tool done properly.

Habits this example demonstrates:

- Subcommands with argparse; ``--help`` works at every level.
- Data goes to stdout, errors and progress go to stderr, so the
  tool composes in a pipeline: ``csvtool count data.csv | wc -l``
  never mixes an error message into the data.
- Exit codes mean something: 0 success, 1 the work failed (missing
  file, bad column), 2 the command line itself was wrong (argparse
  uses 2 for usage errors, and this tool keeps that convention).
- ``main(argv)`` returns the exit code instead of calling
  ``sys.exit`` deep inside, so the tool can be tested in-process.

Run it:

    python3 csvtool.py --help
    python3 csvtool.py count outlets.csv
    python3 csvtool.py columns outlets.csv
    python3 csvtool.py count missing.csv ; echo "exit: $?"
"""

import argparse
import csv
import json
import sys
from pathlib import Path


def read_rows(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def cmd_count(args: argparse.Namespace) -> int:
    rows = read_rows(args.file)
    if args.json:
        print(json.dumps({"file": str(args.file), "rows": len(rows)}))
    else:
        print(len(rows))
    return 0


def cmd_columns(args: argparse.Namespace) -> int:
    rows = read_rows(args.file)
    if not rows:
        print(f"error: {args.file} has no data rows", file=sys.stderr)
        return 1
    for column in rows[0]:
        print(column)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="csvtool",
        description="Inspect a CSV file from the command line.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    count = subparsers.add_parser("count", help="print the number of data rows")
    count.add_argument("file", type=Path, help="CSV file to read")
    count.add_argument(
        "--json", action="store_true", help="print the result as JSON"
    )
    count.set_defaults(func=cmd_count)

    columns = subparsers.add_parser("columns", help="print the column names")
    columns.add_argument("file", type=Path, help="CSV file to read")
    columns.set_defaults(func=cmd_columns)

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except FileNotFoundError:
        print(f"error: no such file: {args.file}", file=sys.stderr)
        return 1
    except OSError as error:
        print(f"error: could not read {args.file}: {error.strerror}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
