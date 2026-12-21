# Acceptance Tests

| | |
|---|---|
| Status | Draft for review by Muse; final decisions by Martin |
| Owner (criteria) | Claude |
| Implemented / automated by | Engineering (`tests/`) |
| Related docs | [product-spec.md](product-spec.md), [matching-rules.md](matching-rules.md), [compliance.md](compliance.md) |

Every test here can be run by a stranger with a computer, a spreadsheet
program, and the published instructions. No test requires real bank or
book data; all fixtures below are synthetic.

**How to read a test:** build the fixture files exactly as listed (row 1
is the header `date | description | amount`; the "Row" column is the
Excel row number), run the tool as described in the README, open the
result workbook, and compare. A test passes only if **every** expected
line holds.

Engineering may commit these fixtures under `tests/fixtures/` using the
file names given, and automate the checks. The written expectations here
remain the reference.

Tier tags: **[FREE]** must pass on the open-source core.
**[PAID]** must pass on the paid version. All [FREE] tests must also
pass on the paid version, except where a [FREE] test checks that a paid
feature is absent.

---

## Fixtures

### Fixture A — basic month (`a-bank.xlsx`, `a-book.xlsx`)

Bank:

| Row | date | description | amount |
|---|---|---|---|
| 2 | 2026-12-01 | ACH RENT PAYMENT | -1500.00 |
| 3 | 2026-12-02 | AMZN MKTP US*2K4 | -86.43 |
| 4 | 2026-12-03 | CLIENT PAYMENT INV-101 | 5000.00 |
| 5 | 2026-12-05 | NETFLIX.COM | -45.99 |
| 6 | 2026-12-06 | PG&E UTILITY | -320.00 |
| 7 | 2026-12-08 | DELTA AIR LINES | -129.00 |
| 8 | 2026-12-10 | CLIENT PAYMENT INV-102 | 2500.00 |
| 9 | 2026-12-12 | STARBUCKS STORE 123 | -18.50 |
| 10 | 2026-12-15 | PAYROLL TAX | -600.00 |
| 11 | 2026-12-16 | BANK SERVICE FEE | -75.00 |

Books:

| Row | date | description | amount |
|---|---|---|---|
| 2 | 2026-12-01 | Rent December | -1500.00 |
| 3 | 2026-12-02 | Amazon office supplies | -86.43 |
| 4 | 2026-12-03 | Client receipt INV-101 | 5000.00 |
| 5 | 2026-12-04 | Netflix subscription | -45.99 |
| 6 | 2026-12-06 | PG&E utilities | -320.00 |
| 7 | 2026-12-09 | Office Depot stationery | -210.00 |
| 8 | 2026-12-11 | Client receipt INV-102 | 2500.00 |
| 9 | 2026-12-12 | Starbucks client meeting | -18.50 |
| 10 | 2026-12-14 | Client receipt INV-103 | 800.00 |
| 11 | 2026-12-15 | Payroll tax | -600.00 |

Totals: bank 10 rows, 4,725.08; books 10 rows, 5,519.08.

### Fixture B — duplicates and reversals (`b-bank.xlsx`, `b-book.xlsx`)

Bank:

| Row | date | description | amount |
|---|---|---|---|
| 2 | 2026-12-05 | STARBUCKS 123 | -18.50 |
| 3 | 2026-12-05 | STARBUCKS 456 | -18.50 |
| 4 | 2026-12-05 | UBER TRIP | -18.50 |
| 5 | 2026-12-06 | AMZN MKTP | -42.00 |
| 6 | 2026-12-07 | AMZN REFUND | 42.00 |

Books:

| Row | date | description | amount |
|---|---|---|---|
| 2 | 2026-12-05 | Coffee with client | -18.50 |
| 3 | 2026-12-05 | Team coffee | -18.50 |

### Fixture C — input validation (`c-bank-bad.xlsx`, `c-bank-good.xlsx`; books = `a-book.xlsx`)

`c-bank-bad.xlsx` — cells marked *(text)* must be stored as text, not
numbers or dates:

| Row | date | description | amount |
|---|---|---|---|
| 2 | 2026-12-01 | OK ROW | -10.00 |
| 3 | 03/04/2026 *(text)* | AMBIGUOUS DATE | -20.00 |
| 4 | 2026-12-02 | THREE DECIMALS | 86.435 |
| 5 | 2026-12-02 | EURO FORMAT | 1.234,56 *(text)* |
| 6 | 2026-12-03 | PARENTHESES | (75.00) *(text)* |
| 7 | | | |
| 8 | 2026-12-04 | ZERO | 0 |
| 9 | 2026-12-05 | | 12.00 |
| 10 | | MISSING DATE | 5.00 |

`c-bank-good.xlsx` — the same file with rows 3, 4, 5 and 10 deleted
(so the remaining rows renumber to 2–6: OK ROW, PARENTHESES, blank,
ZERO, empty description).

### Fixture D — needs-review cases (`d-bank.xlsx`, `d-book.xlsx`)

Bank:

| Row | date | description | amount |
|---|---|---|---|
| 2 | 2026-12-10 | ACME SUPPLY CO | -400.00 |
| 3 | 2026-12-20 | CHECK 1047 | -250.00 |
| 4 | 2026-12-22 | CHECK 1048 | -90.00 |
| 5 | 2026-12-28 | GUSTO PAYROLL | -1200.00 |
| 6 | 2026-12-15 | STRIPE TRANSFER | 995.00 |

Books:

| Row | date | description | amount |
|---|---|---|---|
| 2 | 2026-12-08 | Acme Supply invoice 55 | -400.00 |
| 3 | 2026-12-11 | Office cleaning | -400.00 |
| 4 | 2026-12-19 | Window repair | -250.00 |
| 5 | 2026-12-21 | Plumber | -250.00 |
| 6 | 2026-12-20 | Courier | -90.00 |
| 7 | 2026-12-24 | Gusto payroll | -1200.00 |
| 8 | 2026-12-15 | Stripe payout | 1000.00 |

### Fixture E — reversed signs (`e-book.xlsx`; bank = `a-bank.xlsx`)

`a-book.xlsx` with every amount multiplied by −1.

### Fixture P — performance (generated)

10,000 bank rows and 10,000 book rows for one month; 9,000 exact pairs,
500 pairs with the same amount and a 1–3 day offset (each row with
exactly one same-amount partner within ±3 days), 500 unpaired rows
per side; amounts between −5,000.00 and 5,000.00 with two decimals;
descriptions of 10–40 characters. Engineering provides a generator
script with a fixed random seed in `tests/` and states the expected
counts it produces for each tier.

---

## 1. Installation and documentation

| ID | Tier | Steps | Expected |
|---|---|---|---|
| AT-INST-01 | FREE | A person who has not seen the project, on a clean Windows 10/11 machine, follows only the README / installation guide from the repository page and runs the bundled example. | Result workbook produced within **10 minutes** of opening the README, including installing prerequisites. Tester records the time. |
| AT-INST-02 | FREE | Same as AT-INST-01 on a clean macOS machine (current or previous major version). | Same as AT-INST-01. |
| AT-INST-03 | FREE | Run the bundled example and compare with the expected output shipped in `examples/`. | Every sheet's cell values are identical. |
| AT-DOC-01 | FREE | Read README and landing page. | States: what the free core does; what the paid version adds (exactly P1–P4 of the product spec); price; delivery date (a calendar date, not "soon"); refund terms; that data stays local; that sample data is synthetic. |
| AT-DOC-02 | FREE | Search README, landing page, docs, and launch copy for the positioning sentence. | Each customer-facing document contains, verbatim: "Exact matching is done by deterministic code — no AI guessing with your numbers. AI only explains the fuzzy items." No paraphrased variant appears. |

## 2. Exact matching (F1)

| ID | Tier | Steps | Expected |
|---|---|---|---|
| AT-EX-01 | FREE | Run free core on Fixture A. | `Matched` has **6** rows: bank rows 2, 3, 4, 6, 9, 10 paired with book rows 2, 3, 4, 6, 9, 11 respectively. Each pair has equal date and equal amount. Sum of matched amounts = **2,475.07** on each side. |
| AT-EX-02 | FREE | Same run as AT-EX-01. | `Matched` does not contain bank row 5 (NETFLIX.COM, 12-05) ↔ book row 5 (12-04), nor bank row 8 ↔ book row 8: their dates differ, so they are not exact matches (see AT-NR-01). |
| AT-EX-03 | FREE | Run free core on Fixture B. | `Matched` has **2** rows: bank row 2 ↔ book row 2, bank row 3 ↔ book row 3. Both labelled `exact (duplicate group of 3 bank / 2 book)`. |
| AT-EX-04 | FREE | Reverse the order of data rows in `b-bank.xlsx` (keep header), run again. | Same 2 pairs by description text (STARBUCKS 123 ↔ Coffee with client; STARBUCKS 456 ↔ Team coffee); row numbers reflect the new positions; all `Totals` values unchanged. |
| AT-EX-05 | FREE | Run Fixture A twice into two output files. | All cell values in all sheets identical between the two outputs. |
| AT-EX-06 | FREE | In `a-bank.xlsx`, replace the amount in row 3 with the formula `=-(0.02+86.41)`, whose stored binary value is −86.42999999999999, not exactly −86.43. Save and run. | Bank row 3 still matches book row 3 exactly. |
| AT-EX-07 | FREE | In `a-bank.xlsx`, give row 2 a date-time `2026-12-01 23:59`. Run. | Bank row 2 still matches book row 2. |
| AT-EX-08 | FREE | Use `a-bank.xlsx` as both bank and book input. | 10 matched rows, no differences, and a visible warning that the two inputs are identical. |

## 3. Difference lists (F2)

| ID | Tier | Steps | Expected |
|---|---|---|---|
| AT-DIF-01 | FREE | Run free core on Fixture A (default tolerance 3). | `In bank not in books`: bank rows 7, 11 (sum **−204.00**). `In books not in bank`: book rows 7, 10 (sum **590.00**). |
| AT-DIF-02 | FREE | Run free core on Fixture B. | `In bank not in books`: rows 4 (UBER TRIP), 5 (−42.00), 6 (+42.00). The charge and refund are not paired or netted. `In books not in bank` is empty. |
| AT-DIF-03 | FREE | Inspect any difference row. | Shows original date, original description text unchanged, amount, source row number. No category, no suggested journal entry, no AI text. |
| AT-DIF-04 | FREE | Run free core on Fixture D (default tolerance 3). | `Matched` is empty (no bank row has the same date **and** amount as a book row). `In bank not in books`: bank rows 2, 3, 5, 6. `In books not in bank`: book rows 2, 3, 4, 5, 7, 8. |

## 4. Input validation (F3)

| ID | Tier | Steps | Expected |
|---|---|---|---|
| AT-VAL-01 | FREE | Run with `c-bank-bad.xlsx` and `a-book.xlsx`. | Run stops with errors and **no result workbook is written**. Errors name the file and rows **3** (ambiguous date), **4** (more than 2 decimal places), **5** (unrecognised amount format), **10** (missing date). All four are reported in one run, not one at a time. |
| AT-VAL-02 | FREE | Run with `c-bank-good.xlsx` and `a-book.xlsx`. | Run completes. PARENTHESES is read as **−75.00**. ZERO appears in `Input issues` as excluded (zero amount) and in no other sheet. The blank row is counted as "blank rows skipped: 1" in `Totals`. The empty-description row is processed normally. |
| AT-VAL-03 | FREE | Rename the `amount` header in `a-bank.xlsx` to `amt`. Run. | Error naming the missing column `amount` and listing the headers found. No output. |
| AT-VAL-04 | FREE | Rename headers to `Date`, ` DESCRIPTION `, `Amount`. Run. | Accepted (case-insensitive, trimmed). Same result as AT-EX-01. |
| AT-VAL-05 | FREE | Add a column `reference` with values to `a-bank.xlsx`. Run. | Run completes; `reference` values appear unchanged next to their rows in the output. |
| AT-VAL-06 | FREE | Pass a `.csv` file as bank input. | Clear error that only `.xlsx` is supported. |
| AT-VAL-07 | FREE | Give an output path equal to the bank input path. | Error before processing; input file unchanged (same modified time and size). |
| AT-VAL-08 | FREE | Run Fixture A twice to the same output path without the overwrite option. | Second run refuses to overwrite and says how to allow it. |
| AT-VAL-09 | FREE | Put descriptions containing Chinese characters, Arabic text and an emoji into `a-bank.xlsx`. Run. | No crash; descriptions appear byte-for-byte identical in the output. |
| AT-VAL-10 | FREE | Duplicate bank row 7 of `a-bank.xlsx` (same date, description, amount) as a new row 12. Run. | Warning lists rows 7 and 12 as identical; both rows remain and appear in `In bank not in books`. |

## 5. Control totals and integrity (F5)

| ID | Tier | Steps | Expected |
|---|---|---|---|
| AT-INT-01 | FREE | Run Fixture A; open `Totals`. | Bank: 10 rows / 4,725.08 = matched 6 / 2,475.07 + needs review 2 / 2,454.01 + differences 2 / −204.00. Books: 10 rows / 5,519.08 = matched 6 / 2,475.07 + needs review 2 / 2,454.01 + differences 2 / 590.00. All checks show `OK`. |
| AT-INT-02 | FREE | For any fixture, count rows across all output sheets per side. | Every data row of each input file appears exactly once (in one category, in `Input issues`, or in the blank-rows count). |
| AT-INT-03 | FREE | `Totals` shows both input file names and the min/max date per side. | Present. |
| AT-INT-04 | FREE | Run Fixture A with `a-bank.xlsx` and `e-book.xlsx`. | Run completes; a warning says the book sign convention appears reversed. The tool does **not** flip any sign; amounts in output equal the input amounts. |

## 6. Free/paid boundary and privacy (F4, F6)

| ID | Tier | Steps | Expected |
|---|---|---|---|
| AT-FREE-01 | FREE | Run the free core on Fixtures A and D. | `Needs review` contains only rows labelled `needs review: date tolerance`. No keyword-evidence text, no `needs review: description evidence` rows, no AI column. |
| AT-FREE-02 | FREE | Run the free core on Fixture P. | Completes with no row limit, watermark, or upgrade prompt that blocks the result. |
| AT-PRIV-01 | FREE | Disconnect the computer from the network (Wi-Fi off, cable out). Run Fixture A. | Run completes with the same output as AT-EX-01. |
| AT-PRIV-02 | FREE | Search the free core's source code for network libraries or URLs used at runtime. | None, other than in documentation or comments. |
| AT-PRIV-03 | PAID | Run the paid version on Fixture A with AI explanations off (default) and the network monitored (e.g. a firewall log or the operating system's network activity view). | No outbound connection is made by the tool. |

## 7. Needs review (F8 free, P1 paid)

Free core — date tolerance only:

| ID | Tier | Steps | Expected |
|---|---|---|---|
| AT-NR-01 | FREE | Run free core on Fixture A with default tolerance (3 days). | `Matched`: same 6 as AT-EX-01. `Needs review`: **2** pairs, both labelled `needs review: date tolerance` — bank row 5 ↔ book row 5 (offset **+1** day) and bank row 8 ↔ book row 8 (offset **−1** day). Differences as in AT-DIF-01. |
| AT-NR-02 | FREE | Same run; open `Totals`. | Needs-review pairs are a separate category with their own count (2) and sum (2,454.01 each side). They are **not** included in the matched count or sum. |
| AT-NR-03 | FREE | Run free core on Fixture D, tolerance 3. | `Needs review`: exactly **1** pair, bank row 4 ↔ book row 6 (offset **+2**). Bank row 2 is not paired (two candidates): its `note` says `possible partners: book rows 2, 3`, and book rows 2 and 3 each note bank row 2. Bank row 3 is not paired: its `note` lists book rows 4, 5, and each of those notes bank row 3. |
| AT-NR-04 | FREE | Same run as AT-NR-03. | Bank row 5 (GUSTO PAYROLL, 12-28) and book row 7 (12-24, offset 4) are differences. Bank row 6 (995.00) and book row 8 (1,000.00) are differences — amounts differ, so never a candidate. |
| AT-NR-05 | FREE | Re-run Fixture D with tolerance 4. | Bank row 5 ↔ book row 7 now appears in `Needs review` (offset **+4**). Nothing else changes. |
| AT-NR-06 | FREE | Re-run Fixture A with tolerance 0. | `Needs review` is empty. Differences: bank rows 5, 7, 8, 11 (sum **2,250.01**); book rows 5, 7, 8, 10 (sum **3,044.01**). `Matched` unchanged. |
| AT-NR-07 | FREE | Inspect every needs-review row. | Has both dates, the signed offset, both descriptions, the amount, both source rows, and the rule label. No needs-review pair is ever placed in `Matched`. |

Paid version — description evidence on top:

| ID | Tier | Steps | Expected |
|---|---|---|---|
| AT-NR-08 | PAID | Run paid version on Fixture A, tolerance 3. | Same 6 matched and the same 2 needs-review pairs as AT-NR-01, now annotated: bank 5 ↔ book 5 `shared keyword: NETFLIX`; bank 8 ↔ book 8 shared keywords including CLIENT and 102. Differences as in AT-DIF-01. |
| AT-NR-09 | PAID | Run paid version on Fixture D, tolerance 3. | `Needs review`: **2** pairs — bank 4 ↔ book 6 (`needs review: date tolerance`, `no shared keyword`, offset +2) and bank 2 ↔ book 2 (`needs review: description evidence`, shared keywords ACME, SUPPLY, offset +2, `ambiguous — other candidates: book rows 3`). Book row 3 is a difference. Bank row 3 is still not paired (no shared keyword with book rows 4 or 5), with the same notes as AT-NR-03. |
| AT-NR-10 | PAID | Run paid version on Fixture D with tolerance 4. | As AT-NR-09, plus bank 5 ↔ book 7 (`needs review: date tolerance`, shared keywords GUSTO, PAYROLL, offset +4). |
| AT-NR-11 | PAID | For Fixtures A, B and D at tolerances 0, 3 and 4, compare free and paid outputs. | Every exact pair and every date-tolerance pair in the free output appears in the paid output with the same two rows (matching-rules §8, invariant 8). The paid output only adds pairs and annotations. |

## 8. Batch processing (P2)

Setup: a folder with Fixture A as account `acct-1`, month `2026-12`;
Fixture D as account `acct-2`, month `2026-12`; Fixture B as account
`acct-1`, month `2026-11`. File naming or manifest format as documented
by engineering.

| ID | Tier | Steps | Expected |
|---|---|---|---|
| AT-BAT-01 | PAID | Run batch over the folder. | Three (account, month) results. Each is identical (cell values) to running that pair alone. |
| AT-BAT-02 | PAID | Open the consolidated summary. | One line per (account, month) with matched / needs-review / difference counts and sums; grand totals equal the sum of the lines. |
| AT-BAT-03 | PAID | Remove the book file for `acct-2`. Run. | Error naming the missing file for `acct-2 / 2026-12`. Nothing is silently skipped. Whether the other pairs still run is stated in the output. |
| AT-BAT-04 | PAID | Run batch. | Items are not carried across months: a December book entry is never paired with a January bank line in the first release. |

## 9. Workpaper export (P3)

| ID | Tier | Steps | Expected |
|---|---|---|---|
| AT-WP-01 | PAID | Export the workpaper for Fixture A with bank ending balance **10,000.00** and book ending balance **10,794.00**, and the "prior period reconciled" option set. | Balance proof: (10,000.00 − 10,794.00) − (−204.00 − 590.00) = **0.00**; shown as reconciled. |
| AT-WP-02 | PAID | Same, with book ending balance **10,800.00**. | Unexplained difference **−6.00** shown prominently. No balancing, plug, or rounding line is added anywhere. |
| AT-WP-03 | PAID | Inspect the workpaper. | Contains: summary sheet, per-category sheets, preparer name/date, reviewer name/date (empty), notes column, needs-review `decision` column (empty), input file names, run date, tool version, and the matching settings used (tolerance, stop-words). |
| AT-WP-04 | PAID | Print preview the summary sheet. | Fits on one page width; headers repeat on each page. |

## 10. AI explanations (P4)

| ID | Tier | Steps | Expected |
|---|---|---|---|
| AT-AI-01 | PAID | Run with no AI setting and no API key. | No AI column, no outbound connection (see AT-PRIV-03). |
| AT-AI-02 | PAID | Run Fixture A with AI on, then off. | All sheets identical apart from the `ai_explanation` column. |
| AT-AI-03 | PAID | Run the AI dry-run on Fixture A. | Prints exactly 2 payloads (one per needs-review pair). Each contains only both dates, both descriptions, the amount, and the evidence label. No file names, other rows, balances, or account numbers. |
| AT-AI-04 | PAID | Run with AI on and an invalid API key. | Run completes; `ai_explanation` says the explanation is unavailable; all matching results identical to AT-NR-08. |
| AT-AI-05 | PAID | Inspect the AI column header and any AI text. | Labelled "AI explanation — not verified". AI text never appears in `Matched`, difference sheets, or `Totals`. |

## 11. Performance

| ID | Tier | Steps | Expected |
|---|---|---|---|
| AT-PERF-01 | FREE | Run free core on Fixture P on a laptop no more than 5 years old. | Completes in under **60 seconds**; matched and needs-review counts equal the generator's stated free-tier counts. |
| AT-PERF-02 | PAID | Run paid version on Fixture P. | Completes in under **120 seconds**; needs-review count equals the generator's stated paid-tier count. |

## 12. Language and compliance

| ID | Tier | Steps | Expected |
|---|---|---|---|
| AT-LANG-01 | FREE | Search all committed text files, sheet names, column headers, code comments, and output file names for CJK characters, e.g. on macOS/Linux `LC_ALL=C.UTF-8 git grep -nP '[\x{3040}-\x{30ff}\x{3400}-\x{4dbf}\x{4e00}-\x{9fff}\x{ac00}-\x{d7af}]'` (no output = pass). | No matches, except inside test fixtures explicitly marked as Unicode tests, and quoted source text / proper nouns with an English summary next to them. |
| AT-COMP-01 | FREE | Check all customer-facing copy against the prohibited-claims list in [compliance.md §3](compliance.md#3-claims-we-never-make). | No prohibited claim appears. |
| AT-COMP-02 | FREE | Check the README and landing page footer. | The disclaimer from [compliance.md §6](compliance.md#6-standard-disclaimer) is present. |
| AT-COMP-03 | FREE | Check `examples/`. | Every data file is synthetic and the README says so. |

---

## Sign-off

A release is acceptable when all [FREE] tests pass for the free release,
and all [FREE] and [PAID] tests pass for the paid release. Muse records
the result of each test (pass / fail / not run, with the tester and the
date) in the release checklist.
