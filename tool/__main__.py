"""Command-line entry point for python -m tool."""

import argparse
from pathlib import Path
from zipfile import BadZipFile

from openpyxl.utils.exceptions import InvalidFileException

from .excel import read_entries, write_report
from .matching import reconcile


def main():
    parser = argparse.ArgumentParser(description="Reconcile two local Excel workbooks.")
    parser.add_argument("bank", type=Path, help="Bank statement (.xlsx)")
    parser.add_argument("books", type=Path, help="Book entries (.xlsx)")
    parser.add_argument("-o", "--output", type=Path, default=Path("reconciliation-result.xlsx"))
    args = parser.parse_args()

    try:
        if args.output.suffix.lower() != ".xlsx":
            parser.error("Choose an .xlsx output file.")
        if args.bank.samefile(args.books):
            parser.error("Choose separate files for the bank and books.")
        if args.output.exists() and any(args.output.samefile(p) for p in (args.bank, args.books)):
            parser.error("The report would overwrite an input. Choose another output path.")
        result = reconcile(read_entries(args.bank), read_entries(args.books))
        write_report(result, args.output)
    except (OSError, ValueError, BadZipFile, InvalidFileException, KeyError) as exc:
        parser.error(str(exc))

    print(f"Matched {len(result.matched)} | Review candidates {len(result.review)} | "
          f"Bank only {len(result.bank_only)} | Books only {len(result.book_only)}")
    print(f"Report saved to {args.output}")


if __name__ == "__main__":
    main()
