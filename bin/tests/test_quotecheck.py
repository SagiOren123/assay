"""Tests for quotecheck. Run: python3 -m unittest discover -s bin/tests"""

import subprocess
import tempfile
import unittest
from pathlib import Path

BIN = Path(__file__).resolve().parent.parent


def run(*args: object) -> subprocess.CompletedProcess[str]:
    return subprocess.run([str(a) for a in args], capture_output=True, text=True)


class QuotecheckTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def write(self, name: str, text: str) -> Path:
        p = self.root / name
        p.write_text(text)
        return p

    def pdf_book(self) -> Path:
        # pdf p1-p3 are front matter; printed p1 = pdf p4 (offset 3)
        pages = ["cover", "toc", "preface", "Keep a Gateway as simple as you can.", "The ﬁrst rule of dis-\n  tribution is don't.", "end"]
        return self.write("book.txt", "\f".join(pages) + "\f")

    def test_pdf_cite_and_inferred_printed_offset_pass(self) -> None:
        book = self.pdf_book()
        digest = self.write("d.md", '| G1 | "Keep a Gateway as simple as you can." | p1 |\n| G2 | “The first rule of distribution is don’t” | pdf p5 |\n')
        r = run(BIN / "quotecheck", digest, book)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("ok 2", r.stdout)
        self.assertIn("offset 3", r.stdout)

    def test_wrong_page_is_moved_and_fails(self) -> None:
        book = self.pdf_book()
        digest = self.write("d.md", '| G1 | "Keep a Gateway as simple as you can." | pdf p6 |\n')
        r = run(BIN / "quotecheck", digest, book)
        self.assertEqual(r.returncode, 1)
        self.assertIn("moved\tdigest l.1\tfound page 4", r.stdout)

    def test_own_wording_in_quote_marks_is_missing(self) -> None:
        book = self.pdf_book()
        digest = self.write("d.md", '| C1 | "never distribute without a reason" | pdf p5 |\n')
        r = run(BIN / "quotecheck", digest, book)
        self.assertEqual(r.returncode, 1)
        self.assertIn("missing", r.stdout)

    def test_elision_and_line_cites_in_plain_text(self) -> None:
        book = self.write("book.txt", "\n".join(["intro"] * 50 + ["Program to an interface, not an implementation. Then more text follows here."]))
        digest = self.write("d.md", 'Rule: "Program to an interface ... more text follows here" [L51]\n')
        r = run(BIN / "quotecheck", digest, book)
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("ok 1", r.stdout)

    def test_quote_without_cite_is_uncited_not_failure(self) -> None:
        book = self.pdf_book()
        digest = self.write("d.md", '- "Keep a Gateway as simple as you can."\n')
        r = run(BIN / "quotecheck", digest, book)
        self.assertEqual(r.returncode, 0)
        self.assertIn("uncited 1", r.stdout)

    def test_missing_file_is_usage_error(self) -> None:
        r = run(BIN / "quotecheck", self.root / "nope.md", self.root / "nope.txt")
        self.assertEqual(r.returncode, 64)


if __name__ == "__main__":
    unittest.main()
