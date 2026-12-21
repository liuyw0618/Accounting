"""Read transaction rows and write a four-sheet reconciliation snapshot."""

import re
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path
from tempfile import NamedTemporaryFile

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from .matching import Entry, Result

HEADERS = ("date", "description", "amount")
# Also accept the column names used by the original demo archive.
ALIASES = {"\u65e5\u671f": "date", "\u6458\u8981": "description", "\u91d1\u989d": "amount"}
MONEY = '#,##0.00;[Red](#,##0.00);0.00'


def parse_date(value) -> date:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    text = str(value).strip()
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", text):
        raise ValueError("Use an Excel date or YYYY-MM-DD.")
    return date.fromisoformat(text)


def parse_amount(value) -> Decimal:
    text = str(value).strip()
    if not re.fullmatch(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)", text):
        raise ValueError("Use a signed numeric amount.")
    amount = Decimal(text)
    if abs(amount) >= 10**13 or amount != amount.quantize(Decimal("0.01")):
        raise ValueError("Use up to 13 integer digits and whole cents.")
    return amount


def read_entries(path: Path) -> list[Entry]:
    workbook = load_workbook(path, read_only=True, keep_links=False)
    try:
        if not workbook.worksheets:
            raise ValueError(f"{path.name}: missing worksheet.")
        sheet = workbook.worksheets[0]
        # Some export tools leave a stale used range that hides later rows.
        sheet.reset_dimensions()
        rows = sheet.iter_rows()
        header = [str(cell.value).strip().lower() for cell in next(rows, ())]
        names = [ALIASES.get(name, name) for name in header]
        if any(names.count(name) != 1 for name in HEADERS):
            raise ValueError(f"{path.name}: expected Date, Description and Amount once each in row 1.")
        columns = [names.index(name) for name in HEADERS]
        entries = []
        for number, row in enumerate(rows, 2):
            if all(cell.value is None for cell in row):
                continue
            try:
                cells = [row[index] if index < len(row) else None for index in columns]
                if any(cell is not None and cell.data_type in ("f", "e") for cell in cells):
                    raise ValueError("Replace formulas and Excel errors with values.")
                when, description, amount = (cell.value if cell is not None else None for cell in cells)
                text = "" if description is None else str(description)
                entries.append(Entry(number, parse_date(when), text, parse_amount(amount)))
            except ValueError as exc:
                raise ValueError(f"{path.name}, row {number}: {exc}") from exc
        return entries
    finally:
        workbook.close()


def add_sheet(workbook, title, headers, widths, rows):
    sheet = workbook.create_sheet(title)
    sheet.append(headers)
    sheet.row_dimensions[1].height = 24
    for cell, width in zip(sheet[1], widths):
        sheet.column_dimensions[cell.column_letter].width = width
        cell.font = Font(name="Helvetica Neue", size=10, bold=True, color="123D55")
        cell.fill = PatternFill("solid", fgColor="D7E9EF")
        cell.alignment = Alignment(horizontal="center", vertical="center")

    for number, values in enumerate(rows, 2):
        if number > 1_048_576:
            raise ValueError(f"{title} exceeds the Excel row limit. Split the input.")
        sheet.append(values)
        for column, value in enumerate(values, 1):
            cell = sheet.cell(number, column)
            if isinstance(value, str):
                # Preserve literal descriptions even when they start with '='.
                cell.data_type = "s"
                cell.alignment = Alignment(wrap_text=True, vertical="center")
            elif isinstance(value, Decimal):
                cell.number_format = MONEY
            elif isinstance(value, date):
                cell.number_format = "yyyy-mm-dd"
            cell.font = Font(name="Helvetica Neue", size=10)
    if title != "Summary":
        sheet.freeze_panes = "A2"
        sheet.auto_filter.ref = f"A1:{get_column_letter(len(headers))}{sheet.max_row}"
    return sheet


def totals(label, bank, books):
    return (label, len(bank), sum((e.amount for e in bank), Decimal(0)),
            len(books), sum((e.amount for e in books), Decimal(0)))


def write_report(result: Result, output: Path):
    workbook = Workbook()
    workbook.remove(workbook.active)
    matched_bank = [bank for bank, _ in result.matched]
    matched_books = [book for _, book in result.matched]
    # Multiple suggestions can refer to one transaction. Count each source row once.
    review_bank = list(dict.fromkeys(bank for bank, _ in result.review))
    review_books = list(dict.fromkeys(book for _, book in result.review))
    summary = [
        totals("Matched", matched_bank, matched_books),
        totals("Needs review", review_bank, review_books),
        totals("Differences", result.bank_only, result.book_only),
    ]
    summary.append(totals("Total", matched_bank + review_bank + result.bank_only,
                          matched_books + review_books + result.book_only))
    sheet = add_sheet(workbook, "Summary",
                      ["Status", "Bank rows", "Bank amount", "Book rows", "Book amount"],
                      [22, 16, 24, 16, 24], summary)
    for cell in sheet[5]:
        cell.font = Font(name="Helvetica Neue", size=10, bold=True)
        cell.fill = PatternFill("solid", fgColor="E6F3EE")

    for title, pairs in [("Matched", result.matched), ("Needs review", result.review)]:
        headers = ["Bank row", "Book row", "Bank date", "Book date", "Days apart",
                   "Amount", "Bank description", "Book description"]
        rows = ((bank.row, book.row, bank.date, book.date, abs((bank.date - book.date).days),
                 bank.amount, bank.description, book.description) for bank, book in pairs)
        add_sheet(workbook, title, headers, [15, 15, 17, 17, 17, 24, 34, 34], rows)

    differences = (
        (source, entry.row, entry.date, entry.description, entry.amount)
        for source, items in [("Bank only", result.bank_only), ("Books only", result.book_only)]
        for entry in items
    )
    add_sheet(workbook, "Differences", ["Source", "Source row", "Date", "Description", "Amount"],
              [19, 18, 17, 36, 24], differences)

    # Replace the previous report only after a successful write in the same directory.
    with NamedTemporaryFile(dir=output.parent, suffix=".xlsx", delete=False) as temporary:
        staged = Path(temporary.name)
    try:
        workbook.save(staged)
        staged.replace(output)
    finally:
        staged.unlink(missing_ok=True)
