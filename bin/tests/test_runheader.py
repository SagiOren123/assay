"""Tests for runheader. Run: python3 -m unittest discover -s bin/tests"""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import runheader  # noqa: E402

PLAIN = "# T\nStatus: review\nDate: 2026-01-01\nRun by: me\nContract: v0.2\nType: trial\n"


class ReadTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def run_dir(self, readme: str | None, name: str = "2026-01-01-x", parent: Path | None = None) -> Path:
        d = (parent or self.root) / name
        d.mkdir(parents=True)
        if readme is not None:
            (d / "README.md").write_text(readme)
        return d

    def test_plain_header_reads_values(self) -> None:
        h = runheader.read(self.run_dir(PLAIN))
        self.assertEqual(
            (h.status, h.date, h.run_by, h.contract, h.type, h.errors), ("review", "2026-01-01", "me", "v0.2", "trial", [])
        )

    def test_bold_fields_are_errors_not_values(self) -> None:
        bold = PLAIN.replace("Contract: v0.2", "**Contract:** v0.2").replace("Type: trial", "**Type:** trial")
        h = runheader.read(self.run_dir(bold))
        self.assertIsNone(h.contract)
        self.assertIsNone(h.type)
        self.assertEqual(
            h.errors,
            [
                "header field must be plain 'Contract: <value>', not bold",
                "header field must be plain 'Type: <value>', not bold",
            ],
        )

    def test_whole_bold_line_is_an_error(self) -> None:
        h = runheader.read(self.run_dir(PLAIN.replace("Status: review", "**Status: review**")))
        self.assertEqual(h.errors, ["header field must be plain 'Status: <value>', not bold"])

    def test_bold_line_beside_plain_one_is_ignored(self) -> None:
        h = runheader.read(self.run_dir(PLAIN + "**Status: applied 2026-07-06.** more text\n"))
        self.assertEqual((h.status, h.errors), ("review", []))

    def test_missing_field(self) -> None:
        h = runheader.read(self.run_dir(PLAIN.replace("Date: 2026-01-01\n", "")))
        self.assertEqual(h.errors, ["header field missing: Date:"])

    def test_field_past_header_window_is_missing(self) -> None:
        late = PLAIN.replace("Date: 2026-01-01\n", "") + "x\n" * runheader.HEADER_LINES + "Date: 2026-01-01\n"
        self.assertEqual(runheader.read(self.run_dir(late)).errors, ["header field missing: Date:"])

    def test_status_note(self) -> None:
        h = runheader.read(self.run_dir(PLAIN.replace("Status: review", "Status: wip — stopped at quota")))
        self.assertEqual((h.status, h.note, h.errors), ("wip", "— stopped at quota", []))

    def test_unknown_status(self) -> None:
        h = runheader.read(self.run_dir(PLAIN.replace("Status: review", "Status: reviewed")))
        self.assertEqual(h.status, "reviewed")
        self.assertTrue(h.errors[0].startswith("unknown Status: reviewed"))

    def test_status_with_unseparated_note_is_unknown(self) -> None:
        h = runheader.read(self.run_dir(PLAIN.replace("Status: review", "Status: done but not really")))
        self.assertTrue(h.errors[0].startswith("unknown Status:"))

    def test_done_needs_reviewed_by_with_date(self) -> None:
        done = PLAIN.replace("Status: review", "Status: done")
        self.assertIn("Reviewed by", runheader.read(self.run_dir(done, "a")).errors[0])
        self.assertIn("Reviewed by", runheader.read(self.run_dir(done + "Reviewed by: sagi\n", "b")).errors[0])
        h = runheader.read(self.run_dir(done + "Reviewed by: sagi, 2026-10-06\n", "c"))
        self.assertEqual((h.reviewed_by, h.errors), ("sagi, 2026-10-06", []))

    def test_no_readme(self) -> None:
        h = runheader.read(self.run_dir(None))
        self.assertEqual((h.text, h.errors), (None, ["no README.md"]))

    def test_group_needs_only_status(self) -> None:
        group = self.run_dir("# G\nStatus: review\n", "2026-01-01-g")
        self.run_dir(PLAIN, "2026-01-01-a", group)
        self.run_dir(PLAIN, "2026-01-01-b", group)
        self.assertTrue(runheader.is_group(group))
        self.assertEqual(runheader.read(group).errors, [])


class GroupStatusTest(unittest.TestCase):
    def test_least_finished_wins(self) -> None:
        self.assertEqual(runheader.group_status(["done", "wip", "review"]), "wip")

    def test_abandoned_ignored(self) -> None:
        self.assertEqual(runheader.group_status(["abandoned", "done", "review"]), "review")

    def test_all_abandoned(self) -> None:
        self.assertEqual(runheader.group_status(["abandoned", "abandoned"]), "abandoned")


if __name__ == "__main__":
    unittest.main()
