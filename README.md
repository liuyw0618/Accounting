# Bank Reconciliation Tool

Compare a bank statement with your books for one account. The free v1 core
reads two Excel files and writes a four-sheet report on your computer.
It runs offline after installation. It has no accounts, telemetry or uploads.

**Exact matching is done by deterministic code — no AI guessing with your numbers. AI only explains the fuzzy items.**

The free core runs without AI or API keys. AI explanations are planned for a future release.

[Open the expected report](examples/expected.xlsx) to see the synthetic
example before installing anything.

## Quick start

Install [Python 3.11 or newer](https://www.python.org/downloads/). Download
the repository with **Code → Download ZIP**, extract it, and open a terminal
in the folder that contains this README and the `tool` directory.
The [free demo ZIP](./reconcile-demo-free.zip?raw=true) includes the v1
tool, synthetic bank and book workbooks, and the expected Excel report.

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r tool/requirements.txt
.\.venv\Scripts\python.exe -m tool examples/bank.xlsx examples/book.xlsx
```

If Windows uses the Python launcher, use `py -3 -m venv .venv` for the first command.

### macOS or Linux

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r tool/requirements.txt
.venv/bin/python -m tool examples/bank.xlsx examples/book.xlsx
```

Open `reconciliation-result.xlsx` in the current folder. With the included
[bank statement](examples/bank.xlsx) and [book entries](examples/book.xlsx),
the terminal should print

```text
Matched 6 | Review candidates 2 | Bank only 2 | Books only 2
```

The **Summary** should account for all 10 rows on each side. The bank total
is 4,725.08 and the book total is 5,519.08. The two bank-only entries total
−204.00 and the two books-only entries total 590.00, explaining the 794.00 gap.

## Reconcile your own files

Use two different `.xlsx` files for the same account, period and currency.
Use the same sign convention on both sides. Put these headers in row 1 of
the first worksheet, in any order. Capitalization and surrounding spaces
are ignored. The original demo's column names also work.

| Date | Description | Amount |
| --- | --- | ---: |
| 2026-12-01 | Office rent | -1500.00 |
| 2026-12-03 | Payment for INV-101 | 5000.00 |

- Use Excel dates or `YYYY-MM-DD` text. Time of day is ignored.
- Use signed numbers with up to 13 integer digits and whole cents. For text
  amounts, use a decimal point and omit currency symbols and thousands separators.
- A description can be blank. The tool skips empty rows. Paste formulas as
  values first and correct any Excel errors in the three input columns.

Replace the two sample paths in the last quick-start command with your bank
file first and book file second. Quote paths containing spaces. To choose
a destination, append `-o "December report.xlsx"`. Close the previous report
in Excel before rerunning. A successful run replaces the file at that path.
The tool rejects either input as the output path.

## Read the report

| Sheet | How to use it |
| --- | --- |
| Summary | Check the row count and signed amount for each side and status. Each source row counts once. |
| Matched | Same date and signed amount. Identical keys pair one-to-one in original row order. |
| Needs review | **Included in the free core.** After exact matching, the tool flags equal amounts 1–3 calendar days apart in either direction. Compare the descriptions and source row numbers before deciding. |
| Differences | Filter by **Bank only** or **Books only** to find entries with neither an exact match nor a review candidate. |

The core uses decimal amounts and calendar dates. Descriptions are displayed
for human review and do not affect matching. A row with several possible
counterparts appears in several candidate pairs. Use **Summary** for totals
instead of adding the candidate amounts. The report is a snapshot. Rerun
the command after changing the inputs.

## Run the tests

From the repository root, use the same environment as the quick start.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

On macOS or Linux, run `.venv/bin/python -m unittest discover -s tests -v`.
The tests compare the generated report with the expected workbook and
check date boundaries, duplicates, invalid rows and file protection.

## Paid edition pre-sale preview — US$19

**Delivery date to be confirmed.** Pre-orders are not yet open.

### Planned paid features

- Fuzzy matching based on similar transaction descriptions
- Batch reconciliation across multiple accounts
- Workpaper export

The repository includes [interface definitions](tool/extensions.py) for these planned features.
