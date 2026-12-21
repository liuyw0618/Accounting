import subprocess
import sys
import unittest
from datetime import date, datetime, timedelta
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory

from openpyxl import Workbook, load_workbook

from tool.excel import read_entries, write_report
from tool.matching import Entry, reconcile

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"


def entry(row, offset=0, amount="12.34", text="Deposit"):
    return Entry(row, date(2026, 1, 31) + timedelta(days=offset), text, Decimal(amount))


def snapshot(path):
    workbook = load_workbook(path, data_only=True)
    return {sheet.title: list(sheet.values) for sheet in workbook}


class MatchingTests(unittest.TestCase):
    def test_exact_first_and_duplicate_order(self):
        bank = [entry(2, 1), entry(3), entry(4), entry(5)]
        books = [entry(2), entry(3)]
        result = reconcile(bank, books)
        self.assertEqual(result.matched, [(bank[1], books[0]), (bank[2], books[1])])
        self.assertEqual(result.bank_only, [bank[0], bank[3]])
        self.assertEqual(result.review, [])
        self.assertEqual(result.book_only, [])

    def test_calendar_window_in_both_directions(self):
        for gap in (-4, -3, -2, -1, 1, 2, 3, 4):
            with self.subTest(gap=gap):
                bank, book = entry(2), entry(9, gap, text="Unrelated wording")
                result = reconcile([bank], [book])
                self.assertFalse(result.matched)
                if abs(gap) <= 3:
                    self.assertEqual(result.review, [(bank, book)])
                    self.assertFalse(result.bank_only or result.book_only)
                else:
                    self.assertFalse(result.review)
                    self.assertEqual(result.bank_only, [bank])
                    self.assertEqual(result.book_only, [book])

    def test_amounts_keep_sign_and_cents(self):
        bank = [entry(2, amount="-12.34"), entry(3, amount="12.35")]
        books = [entry(2), entry(3, 1)]
        result = reconcile(bank, books)
        self.assertEqual(result.bank_only, bank)
        self.assertEqual(result.book_only, books)


class WorkbookTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.output = Path(directory.name) / "result.xlsx"

    def run_cli(self, *args):
        return subprocess.run([sys.executable, "-m", "tool", *args], cwd=ROOT,
                              text=True, capture_output=True)

    def test_readme_example(self):
        run = self.run_cli("examples/bank.xlsx", "examples/book.xlsx", "-o", self.output)
        self.assertEqual(run.returncode, 0, run.stderr)
        actual = snapshot(self.output)
        self.assertEqual(list(actual), ["Summary", "Matched", "Needs review", "Differences"])
        self.assertEqual(actual, snapshot(EXAMPLES / "expected.xlsx"))
        self.assertEqual(actual["Summary"][1:], [
            ("Matched", 6, 2475.07, 6, 2475.07),
            ("Needs review", 2, 2454.01, 2, 2454.01),
            ("Differences", 2, -204, 2, 590),
            ("Total", 10, 4725.08, 10, 5519.08),
        ])
        self.assertEqual([r[:2] for r in actual["Needs review"][1:]], [(5, 5), (8, 8)])

    def test_ambiguous_candidates_preserve_each_source_total(self):
        bank = [entry(2), entry(3)]
        books = [entry(2, 1), entry(3, -3), entry(4, 2)]
        result = reconcile(bank, books)
        self.assertEqual(len(result.review), 6)
        write_report(result, self.output)
        sheets = snapshot(self.output)
        self.assertEqual(sheets["Summary"][2], ("Needs review", 2, 24.68, 3, 37.02))
        self.assertEqual(len(sheets["Differences"]), 1)

    def test_empty_inputs_keep_all_sheet_headers(self):
        write_report(reconcile([], []), self.output)
        sheets = snapshot(self.output)
        self.assertEqual(sheets["Summary"][-1], ("Total", 0, 0, 0, 0))
        for title in ("Matched", "Needs review", "Differences"):
            self.assertEqual(len(sheets[title]), 1)

    def test_input_types_and_original_headers(self):
        workbook = Workbook()
        sheet = workbook.active
        sheet.append(["\u91d1\u989d", "\u65e5\u671f", "\u6458\u8981"])
        sheet.append([None, None, None])
        sheet.append(["12.340", "2026-01-31", None])
        sheet.append([0, datetime(2026, 2, 1, 15, 30), "Cash"])
        workbook.save(self.output)
        self.assertEqual(read_entries(self.output), [
            entry(3, text=""), entry(4, 1, "0", "Cash")
        ])

    def test_invalid_inputs_report_file_and_row(self):
        for when, amount in [("2026-02-30", 10), ("2026-01-02", 1.001),
                             ("2026-01-02", None), ("2026-01-02", "=1+1")]:
            with self.subTest(when=when, amount=amount):
                workbook = Workbook()
                workbook.active.append(["Date", "Description", "Amount"])
                workbook.active.append([when, "Service", amount])
                workbook.save(self.output)
                with self.assertRaisesRegex(ValueError, "result.xlsx, row 2"):
                    read_entries(self.output)

    def test_bad_header_preserves_existing_report(self):
        bad = self.output.with_name("bad.xlsx")
        workbook = Workbook()
        workbook.active.append(["Date", "Amount", "Amount"])
        workbook.save(bad)
        self.output.write_bytes(b"previous report")
        run = self.run_cli(bad, EXAMPLES / "book.xlsx", "-o", self.output)
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("row 1", run.stderr)
        self.assertEqual(self.output.read_bytes(), b"previous report")

    def test_output_cannot_overwrite_input(self):
        original = (EXAMPLES / "bank.xlsx").read_bytes()
        self.output.write_bytes(original)
        run = self.run_cli(self.output, EXAMPLES / "book.xlsx", "-o", self.output)
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("overwrite", run.stderr)
        self.assertEqual(self.output.read_bytes(), original)

    def test_literal_description_stays_text(self):
        write_report(reconcile([entry(2, text="=1+2")], []), self.output)
        cell = load_workbook(self.output)["Differences"]["D2"]
        self.assertEqual((cell.data_type, cell.value), ("s", "=1+2"))


if __name__ == "__main__":
    unittest.main()
