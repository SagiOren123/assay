"""Tests for prep-read and mdtable. Run: python3 -m unittest discover -s bin/tests"""

import subprocess
import tempfile
import unittest
from pathlib import Path

BIN = Path(__file__).resolve().parent.parent


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([str(a) for a in args], capture_output=True, text=True)


class PrepReadTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_pdf_text_gets_page_markers_and_no_phantom_last_page(self) -> None:
        src = self.root / "book.txt"
        src.write_text("one\f two \f")  # pdftotext ends every page with a form feed
        r = run(BIN / "prep-read", "-o", self.root / "out", src)
        self.assertEqual(r.returncode, 0, r.stderr)
        fields = r.stdout.rstrip("\n").split("\t")
        self.assertEqual(fields[4], "2")  # extracted pages
        chunk = (self.root / "out" / "book" / "001.txt").read_text()
        self.assertEqual(chunk, "=== [pdf p1] ===\none\n=== [pdf p2] ===\ntwo\n")

    def test_compact_joins_wrapped_pdf_lines_and_keeps_short_lines(self) -> None:
        src = self.root / "book.txt"
        wrapped = "The weight of a well-formed stack expression is defined induc-"
        src.write_text(f"Heading\n{wrapped}\ntively as follows:\nput (s, x)\nnext\f")
        r = run(BIN / "prep-read", "--compact", "-o", self.root / "out", src)
        self.assertEqual(r.returncode, 0, r.stderr)
        chunk = (self.root / "out" / "book" / "001.txt").read_text()
        joined = wrapped.removesuffix("-") + "tively as follows:"
        self.assertEqual(chunk, f"=== [pdf p1] ===\nHeading\n{joined}\nput (s, x)\nnext\n")

    def test_compact_caps_line_length(self) -> None:
        src = self.root / "book.txt"
        src.write_text("\n".join(["x" * 60] * 100) + "\f")
        run(BIN / "prep-read", "--compact", "-o", self.root / "out", src)
        lines = (self.root / "out" / "book" / "001.txt").read_text().splitlines()
        self.assertLess(max(map(len, lines)), 1500)
        self.assertLess(len(lines), 100)

    def test_plain_text_gets_line_anchors_and_splits_by_size(self) -> None:
        src = self.root / "notes.txt"
        src.write_text("\n".join(f"line {i}" for i in range(1, 121)))
        r = run(BIN / "prep-read", "-o", self.root / "out", "--size", "200", src)
        self.assertEqual(r.returncode, 0, r.stderr)
        files = sorted((self.root / "out" / "notes").glob("*.txt"))
        self.assertGreater(len(files), 1)
        text = "".join(f.read_text() for f in files)
        self.assertIn("[L1] line 1\n", text)
        self.assertIn("[L51] line 51\n", text)
        self.assertEqual(r.stdout.split("\t")[-1].strip(), str(len(files)))

    def test_rerun_removes_stale_chunks(self) -> None:
        src = self.root / "notes.txt"
        src.write_text("\n".join(f"line {i}" for i in range(1, 121)))
        run(BIN / "prep-read", "-o", self.root / "out", "--size", "200", src)
        run(BIN / "prep-read", "-o", self.root / "out", src)
        self.assertEqual([f.name for f in (self.root / "out" / "notes").glob("*.txt")], ["001.txt"])

    def test_pages_prints_range(self) -> None:
        src = self.root / "book.txt"
        src.write_text("a\fb\fc\f")
        r = run(BIN / "prep-read", "--pages", "2", "3", src)
        self.assertEqual(r.stdout, "=== [pdf p2] ===\nb\n=== [pdf p3] ===\nc\n")

    def test_missing_file_fails(self) -> None:
        r = run(BIN / "prep-read", "-o", self.root / "out", self.root / "nope.pdf")
        self.assertEqual(r.returncode, 1)
        self.assertIn("no such file", r.stderr)


class MdTableTest(unittest.TestCase):
    DOC = "# T\n\n## Rows\n\n| ID | A | B |\n|---|---|---|\n| R1 | x | y |\n\n## Next\n"

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.file = Path(self.tmp.name) / "t.md"
        self.file.write_text(self.DOC)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_add_row_after_last_row_of_section(self) -> None:
        r = run(BIN / "mdtable", "add-row", self.file, "## Rows", "| R2 | p | q |")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("| R1 | x | y |\n| R2 | p | q |\n\n## Next", self.file.read_text())

    def test_add_row_refuses_wrong_column_count(self) -> None:
        r = run(BIN / "mdtable", "add-row", self.file, "## Rows", "| R2 | p |")
        self.assertEqual(r.returncode, 1)
        self.assertEqual(self.file.read_text(), self.DOC)

    def test_append_cell(self) -> None:
        r = run(BIN / "mdtable", "append-cell", self.file, "R1", "3", "; z")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("| R1 | x | y; z |", self.file.read_text())

    def test_escaped_pipe_is_not_a_column(self) -> None:
        r = run(BIN / "mdtable", "add-row", self.file, "## Rows", "| R2 | `a\\|b` | q |")
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_append_cell_unknown_row(self) -> None:
        r = run(BIN / "mdtable", "append-cell", self.file, "R9", "1", "z")
        self.assertEqual(r.returncode, 1)
        self.assertIn("0 matches", r.stderr)


if __name__ == "__main__":
    unittest.main()
