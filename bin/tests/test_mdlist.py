"""Tests for mdlist. Temp files only — never a repo markdown file.

Run: python3 -m unittest discover -s bin/tests -p 'test_mdlist.py'
"""

import subprocess
import tempfile
import unittest
from pathlib import Path

BIN = Path(__file__).resolve().parent.parent


def mdlist(*args: str, stdin: str | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run([str(BIN / "mdlist"), *args], capture_output=True, text=True, input=stdin)


TABLE = """\
# Example

Some text before.

| Name | Age | Role |
|---|---:|---|
| Alice | 30 | Engineer |
| Bob | 25 | Designer |

Some text after.
"""

LIST = """\
# Example

Some text before.

- Name: Alice
  Age: 30
  Role: Engineer

- Name: Bob
  Age: 25
  Role: Designer

Some text after.
"""

CANON = """\
# Example

Some text before.

| Name | Age | Role |
| --- | --- | --- |
| Alice | 30 | Engineer |
| Bob | 25 | Designer |

Some text after.
"""


class MdListTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def write(self, name: str, text: str) -> Path:
        path = self.root / name
        path.write_text(text)
        return path

    def test_table_to_list_rewrites_dummy_file(self) -> None:
        src = self.write("table.md", TABLE)
        listed = mdlist("-l", str(src))
        self.assertEqual(listed.returncode, 0, listed.stderr)
        self.assertEqual(listed.stdout, "")
        self.assertEqual(src.read_text(), LIST)

    def test_list_to_table_rewrites_dummy_file(self) -> None:
        src = self.write("list.md", LIST)
        restored = mdlist("-t", str(src))
        self.assertEqual(restored.returncode, 0, restored.stderr)
        self.assertEqual(restored.stdout, "")
        self.assertEqual(src.read_text(), CANON)
        again = mdlist("-l", str(src))
        self.assertEqual(again.returncode, 0, again.stderr)
        self.assertEqual(src.read_text(), LIST)

    def test_stdin_prints_to_stdout(self) -> None:
        result = mdlist("-l", "-", stdin=TABLE)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, LIST)

    def test_fenced_blocks_stay(self) -> None:
        text = LIST + "\n```\n| Name |\n| --- |\n| keep |\n- Name: keep\n```\n"
        result = mdlist("-t", "-", stdin=text)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("| Name | Age | Role |", result.stdout)
        self.assertIn("```\n| Name |\n| --- |\n| keep |\n- Name: keep\n```\n", result.stdout)

    def test_output_flag_writes_a_different_dummy_file(self) -> None:
        src = self.write("in.md", "| A |\n| --- |\n| z |\n")
        dest = self.root / "out.md"
        result = mdlist("-l", "-o", str(dest), str(src))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "")
        self.assertEqual(src.read_text(), "| A |\n| --- |\n| z |\n")
        self.assertEqual(dest.read_text(), "- A: z\n")

    def test_escaped_pipe_round_trips(self) -> None:
        text = "| Name | Note |\n| --- | --- |\n| Ada | a \\| b |\n| Bob |  |\n"
        listed = mdlist("-l", "-", stdin=text)
        self.assertEqual(listed.stdout, "- Name: Ada\n  Note: a | b\n\n- Name: Bob\n  Note:\n")
        self.assertEqual(mdlist("-t", "-", stdin=listed.stdout).stdout, text)

    def test_different_headings_stay_separate(self) -> None:
        text = "- A: 1\n\n- B: 2\n"
        result = mdlist("-t", "-", stdin=text)
        self.assertEqual(result.stdout, "| A |\n| --- |\n| 1 |\n\n| B |\n| --- |\n| 2 |\n")

    def test_prose_and_header_only_stay(self) -> None:
        text = "use | pipes | here\n\n| A | B |\n| --- | --- |\n\n- a bullet\n"
        self.assertEqual(mdlist("-l", "-", stdin=text).stdout, text)
        self.assertEqual(mdlist("-t", "-", stdin=text).stdout, text)

    def test_short_row_is_not_swallowed(self) -> None:
        text = "| A | B |\n| --- | --- |\n| 1 | 2 |\n| 3 |\n"
        result = mdlist("-l", "-", stdin=text)
        self.assertEqual(result.stdout, "- A: 1\n  B: 2\n| 3 |\n")

    def test_refuses_colon_in_heading(self) -> None:
        src = self.write("colon.md", "| URL:path | X |\n| --- | --- |\n| a | b |\n")
        result = mdlist("-l", str(src))
        self.assertEqual(result.returncode, 1)
        self.assertIn("contains ':'", result.stderr)
        self.assertEqual(src.read_text(), "| URL:path | X |\n| --- | --- |\n| a | b |\n")

    def test_refuses_empty_heading(self) -> None:
        src = self.write("empty.md", "|  | B |\n| --- | --- |\n| a | b |\n")
        result = mdlist("-l", str(src))
        self.assertEqual(result.returncode, 1)
        self.assertIn("empty table heading", result.stderr)
        self.assertEqual(src.read_text(), "|  | B |\n| --- | --- |\n| a | b |\n")

    def test_missing_file(self) -> None:
        result = mdlist("-l", str(self.root / "nope.md"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("No such file", result.stderr)
        self.assertEqual(result.stdout, "")

    def test_help_and_version(self) -> None:
        help_out = mdlist("--help")
        self.assertEqual(help_out.returncode, 0, help_out.stderr)
        self.assertEqual(help_out.stderr, "")
        self.assertIn("-l", help_out.stdout)
        self.assertIn("-t", help_out.stdout)
        version = mdlist("--version")
        self.assertEqual(version.returncode, 0)
        self.assertEqual(version.stdout, "mdlist 0.1\n")
        usage = mdlist("--bogus")
        self.assertEqual(usage.returncode, 64)
        self.assertEqual(usage.stdout, "")
        both = mdlist("-l", "-t", "-")
        self.assertEqual(both.returncode, 64)
        neither = mdlist("-")
        self.assertEqual(neither.returncode, 64)


if __name__ == "__main__":
    unittest.main()
