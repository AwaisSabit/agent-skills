"""Tests for csvtool.py: exit codes, streams, and JSON output.

The CLI is tested in-process by calling main(argv) and capturing
stdout and stderr separately — the same split a shell pipeline sees.

Run from this folder:

    python3 -m unittest test_csvtool -v
"""

import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

import csvtool

HERE = Path(__file__).parent


def run(argv: list[str]) -> tuple[int, str, str]:
    stdout, stderr = io.StringIO(), io.StringIO()
    with redirect_stdout(stdout), redirect_stderr(stderr):
        code = csvtool.main(argv)
    return code, stdout.getvalue(), stderr.getvalue()


class CsvToolTests(unittest.TestCase):
    def test_count_prints_row_count_to_stdout(self) -> None:
        code, out, err = run(["count", str(HERE / "outlets.csv")])
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), "4")
        self.assertEqual(err, "")

    def test_count_json_is_machine_readable(self) -> None:
        code, out, _ = run(["count", "--json", str(HERE / "outlets.csv")])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["rows"], 4)

    def test_columns_lists_header_names(self) -> None:
        code, out, _ = run(["columns", str(HERE / "outlets.csv")])
        self.assertEqual(code, 0)
        self.assertEqual(out.splitlines(), ["name", "area", "rating"])

    def test_missing_file_exits_1_with_error_on_stderr(self) -> None:
        code, out, err = run(["count", str(HERE / "missing.csv")])
        self.assertEqual(code, 1)
        self.assertEqual(out, "")
        self.assertIn("no such file", err)

    def test_bad_usage_exits_2(self) -> None:
        with self.assertRaises(SystemExit) as caught:
            run(["count"])  # missing the required file argument
        self.assertEqual(caught.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
