"""Tests for intake. Run: python3 -m unittest discover -s bin/tests"""

import hashlib
import subprocess
import tempfile
import unittest
from pathlib import Path

BIN = Path(__file__).resolve().parent.parent
HEADING = "## Local inputs: books (Batch 3)"
LOG = f"""# Fetch log

{HEADING}

| Time | Path (programming_books/) | sources/ name | sha256 | mtime (stat -c %y) |
|---|---|---|---|---|
| t0 | `old.pdf` | `old.pdf` | x | y |

## Text extraction

| Time | Command | Result |
|---|---|---|
| t0 | `bin/totext` | exit 0 |
"""


def run(*args: object) -> subprocess.CompletedProcess[str]:
    return subprocess.run([str(a) for a in args], capture_output=True, text=True)


class IntakeTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.run_dir = self.root / "run"
        (self.run_dir / "sources").mkdir(parents=True)
        (self.run_dir / "fetch-log.md").write_text(LOG)
        self.book = self.root / "My Book.txt"
        self.book.write_text("one\ftwo\f")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def intake(self, *items: str) -> subprocess.CompletedProcess[str]:
        return run(BIN / "intake", "-o", self.root / "chunks", self.run_dir, HEADING, *items)

    def test_links_chunks_and_logs_rows(self) -> None:
        r = self.intake(f"{self.book}:my-book")
        self.assertEqual(r.returncode, 0, r.stderr)
        dest = self.run_dir / "sources" / "my-book.txt"
        self.assertTrue(dest.samefile(self.book))
        self.assertTrue((self.root / "chunks" / "my-book" / "001.txt").is_file())
        log = (self.run_dir / "fetch-log.md").read_text().split("\n")
        sha = hashlib.sha256(self.book.read_bytes()).hexdigest()
        row = next(line for line in log if "`My Book.txt`" in line)
        self.assertEqual(log.index(row), log.index("| t0 | `old.pdf` | `old.pdf` | x | y |") + 1)
        self.assertIn(f"| `my-book.txt` | {sha} |", row)
        self.assertTrue(any("`bin/intake` (1 files)" in line and "my-book.txt: pages" in line for line in log))

    def test_rerun_on_same_link_logs_input_row_once(self) -> None:
        self.assertEqual(self.intake(f"{self.book}:my-book").returncode, 0)
        self.assertEqual(self.intake(f"{self.book}:my-book").returncode, 0)
        self.assertEqual((self.run_dir / "fetch-log.md").read_text().count("`My Book.txt`"), 1)

    def test_missing_file_fails_and_logs_nothing_for_it(self) -> None:
        r = self.intake(f"{self.root / 'nope.pdf'}:nope")
        self.assertEqual(r.returncode, 1)
        self.assertEqual((self.run_dir / "fetch-log.md").read_text(), LOG)

    def test_unknown_heading_is_usage_error_before_linking(self) -> None:
        r = run(BIN / "intake", "-o", self.root / "chunks", self.run_dir, "## Nope", f"{self.book}:my-book")
        self.assertEqual(r.returncode, 64)
        self.assertFalse((self.run_dir / "sources" / "my-book.txt").exists())


if __name__ == "__main__":
    unittest.main()
