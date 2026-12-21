# Product Specification — Bank Reconciliation Tool

| | |
|---|---|
| Status | Draft for review by Muse; final decisions by Martin |
| Owner (product) | Claude |
| Decision maker | Martin |
| Related docs | [matching-rules.md](matching-rules.md), [acceptance-tests.md](acceptance-tests.md), [compliance.md](compliance.md) |
| Licence (open-source core) | MIT — decided by Martin, 2026-12-21 |

## 1. Core positioning (use verbatim)

> **Exact matching is done by deterministic code — no AI guessing with your numbers. AI only explains the fuzzy items.**

Every piece of copy (README, landing page, launch posts, FAQ) uses this
sentence exactly as written above. Do not paraphrase it, shorten it, or
add "helps" or "powered by". Any feature that would make this sentence
untrue is out of scope.

## 2. Problem

Each month, a bookkeeper exports the bank statement and the cash-account
ledger, puts them side by side in Excel, and ticks off pairs by hand.
Most lines pair up trivially (same amount, same date). The work that
needs judgment is the small remainder: timing differences, bank fees,
missing entries, duplicates. Today the trivial part eats most of the
time, and manual ticking introduces its own errors.

## 3. Users

| Segment | Situation | What they need from us |
|---|---|---|
| Small-business bookkeeper | Reconciles 1–5 bank accounts monthly in Excel, often for one employer | Fast, trustworthy tick-off of exact pairs; a clean list of what is left |
| Accounting firm staff | Reconciles many clients' accounts at month end | Batch runs across accounts and months; a workpaper they can file and a reviewer can sign |
| Entry-level accountant | Learning reconciliation; afraid of missing something | Transparent rules, every row accounted for, nothing hidden |

Not the target user: anyone who wants the tool to decide what the books
*should* say, to make a reconciliation "balance", or to replace a
qualified accountant's review. See [compliance.md](compliance.md).

## 4. Value proposition

1. **Exact pairs ticked off by deterministic code.** Same input, same
   output, every time. No model, no probability, no network call.
2. **Every row accounted for.** Each input row appears exactly once in
   the output. Control totals prove it.
3. **Leftovers listed, not hidden.** Two-sided difference lists show
   what is in the bank but not in the books, and vice versa.
4. **Your data stays on your machine.** The open-source core makes no
   network connections.
5. **Judgment calls surfaced, never made for you.** Likely pairs the
   code cannot prove — same amount, dates a few days apart — are flagged
   *needs review*; the user decides. The paid version reads the
   descriptions as well, to label these pairs and to sort out rows
   that have more than one possible partner.

## 5. Scope principles

1. **Never paywall correctness or integrity.** Input validation, row-level
   error reporting, control totals, and the guarantee that every row is
   accounted for are in the free core.
2. **The free core is genuinely useful on its own.** No row limits, no
   watermarks, no time limits, no nag screens.
3. **Paid features save time on judgment and paperwork**, not on getting
   a correct answer.
4. **No feature may change, create, or delete a transaction amount.** The
   tool reads data and classifies rows; it never writes back to the
   user's books or statements.
5. **AI never decides a match.** AI output is an explanation shown next
   to a needs-review item. It does not change any status, amount, or date.

## 6. Feature split

### 6.1 Open-source core (free)

| # | Feature | Notes |
|---|---|---|
| F1 | Exact matching | Same signed amount (to the cent) and same calendar date. Rules: [matching-rules.md §4](matching-rules.md#4-exact-matching). |
| F2 | Two-sided difference lists | "In bank, not in books" and "In books, not in bank". Rules: [§6](matching-rules.md#6-difference-lists). |
| F3 | Input validation | Required columns, date and amount parsing, row-level errors with file / row / reason. Invalid input stops the run; nothing is guessed. |
| F4 | Basic result workbook | One `.xlsx` with sheets: `Matched`, `Needs review`, `In bank not in books`, `In books not in bank`, `Input issues`, `Totals`. Plain formatting. |
| F5 | Control totals | Counts and sums per category for each side; run aborts if every input row is not accounted for exactly once. |
| F6 | Local-only operation | No network calls. Runs from the command line on Windows and macOS with Python. |
| F7 | Synthetic example data | `examples/` contains synthetic bank and book files plus the expected output. |
| F8 | Date-tolerance needs-review flags | Same amount, date off by 1–3 days (default 3; configurable 0–7), and exactly one possible partner on each side. Descriptions are not used. Never auto-confirmed. Rules: [matching-rules.md §5.2](matching-rules.md#52-date-tolerance-free-core). |

Free-core scope limits (by design, not to cripple the product):
one bank account and one period per run; `.xlsx` input only; one
currency per run.

### 6.2 Paid version (US$19; ¥99 on Chinese channels)

| # | Feature | Notes |
|---|---|---|
| P1 | Description-based fuzzy matching | Builds on F8. Labels every needs-review pair with shared description keywords (or "no shared keyword"), and uses shared keywords to pair rows that have several same-amount candidates within the tolerance, which F8 leaves as differences. Never auto-confirmed. Never removes or changes an F8 pair. Rules: [matching-rules.md §5.3](matching-rules.md#53-description-evidence-paid). |
| P2 | Multi-account / multi-month batch | One run over many (account, period) pairs from a folder or a manifest file; per-pair results plus a consolidated summary. |
| P3 | Workpaper export | Formatted reconciliation workpaper: summary sheet across accounts, balance proof (when the user supplies ending balances), needs-review decision column, notes column, preparer / reviewer / date fields, print layout. |
| P4 | AI explanations for needs-review items (optional) | Off by default. Uses the user's own API key. Sends only the fields of the needs-review pair being explained; the user can preview the exact payload. Output is labelled "AI explanation — not verified". Rules: [matching-rules.md §7](matching-rules.md#7-ai-explanations-paid-optional). |

P4 explains needs-review items (the fuzzy items) and nothing else. It
never touches exact matches, difference lists, or totals.

### 6.3 Explicitly out of scope for the first release

- Matching where amounts differ (fees netted from deposits, FX, partial
  payments). These rows land in the difference lists.
- One-to-many and many-to-many matching (one deposit covering several
  invoices).
- Direct bank feeds, accounting-software APIs, OCR of PDF statements.
- CSV, `.xls`, OFX/QFX/MT940 input (candidates for a later release).
- Multi-currency and FX conversion.
- Generating journal entries, adjusting entries, or any write-back to the
  books.
- Tax advice, categorisation for tax purposes, or any tax filing.
- Cloud hosting, accounts, or uploading user data anywhere.

## 7. Input contract (both tiers)

Each side (bank, books) is one `.xlsx` file whose first worksheet has a
header row with three required columns:

| Column | Meaning | Accepted values |
|---|---|---|
| `date` | Transaction date (bank: posting date; books: entry date) | Excel date cell, or text in ISO format `YYYY-MM-DD`. Time of day is ignored. |
| `description` | Free text | Any Unicode text; may be empty. |
| `amount` | Signed amount from the bank account's point of view: positive = money in, negative = money out | Numeric cell, or text with optional leading `-`, optional parentheses for negatives, optional comma thousands separators, at most 2 decimal places. |

Header names are matched case-insensitively after trimming spaces.
Extra columns are allowed and carried through to the output unchanged.
A column-mapping option (e.g. `--bank-columns "Posting Date,Memo,Amount"`)
may be offered; the tool must never guess which column is which.

Full parsing rules and rejections: [matching-rules.md §3](matching-rules.md#3-input-normalisation).

## 8. Output contract (free core)

`reconciliation-result.xlsx` (name configurable; never overwrites an
input file; refuses to overwrite an existing output unless told to).

| Sheet | Rows | Columns (minimum) |
|---|---|---|
| `Matched` | One per exact pair | `match_id`, `date`, `amount`, `bank_description`, `book_description`, `bank_row`, `book_row`, `rule` |
| `Needs review` | One per date-tolerance pair | `review_id`, `bank_date`, `book_date`, `offset_days` (bank − book), `amount`, `bank_description`, `book_description`, `bank_row`, `book_row`, `rule` |
| `In bank not in books` | Unpaired bank rows | `date`, `description`, `amount`, `bank_row`, `note` |
| `In books not in bank` | Unpaired book rows | `date`, `description`, `amount`, `book_row`, `note` |
| `Input issues` | Rows excluded or warned about | `file`, `row`, `issue`, `detail` |
| `Totals` | Control totals | Count and sum per category per side; blank rows skipped; input file names; min/max date per side; result of each integrity check (`OK` / `FAILED`) |

`bank_row` / `book_row` are the 1-based Excel row numbers in the source
file (header = row 1), so a user can find the line in the original.

The paid version adds keyword evidence and description-evidence pairs
to `Needs review` (P1), the optional `ai_explanation` column (P4), and
the workpaper format (P3).

## 9. Pricing, licence, and terms

| Item | Proposal | Status |
|---|---|---|
| Price | US$19 one-time; ¥99 on Chinese channels | From task book |
| What the buyer gets | P1–P4 above, plus all 1.x updates | Proposal |
| Delivery date | **A specific calendar date must be stated before any pre-sale.** | Deferred until the core ships |
| Refund | Full refund within 14 days if it does not work on the buyer's data, no questions beyond that | Deferred until the core ships |
| Licence of the core | MIT. The paid features (P1–P4) are not part of the MIT-licensed core. | **Decided** (Martin, 2026-12-21). Codex adds the `LICENSE` file. |
| Where paid code lives | Not in the public repository | Distribution channel deferred until the core ships |

A pre-sale page must not say "download within 24 hours of payment"
unless the paid version is actually finished and deliverable on that
timeline. Until then it states the delivery date.

## 10. Success metrics (7-day validation)

From the task book, unchanged: **10 people leave contact details, or 3
real payments.** If neither is met by Day 7, stop feature work and
package the repository as a portfolio piece. No new features are added
during Days 6–7.

Secondary signals worth recording (not success criteria): number of
strangers who report a successful run of the example; number of
questions about fuzzy matching vs. other features.

## 11. Decisions and open items

### 11.1 Decision log

| Date | Decision | By |
|---|---|---|
| 2026-12-21 | Date-tolerance needs-review flags (same amount, date off by 1–3 days) move to the free core (F8), because the public demo already shows them. Description-based fuzzy matching stays paid (P1). | Martin |
| 2026-12-21 | The open-source core is licensed under MIT. | Martin |
| 2026-12-21 | Delivery date, refund wording, and distribution channel are deferred until the core ships. | Martin |

### 11.2 Still open

1. Delivery date for the paid version (deferred until the core ships).
2. Refund wording (deferred until the core ships).
3. Distribution channel for the paid build (deferred until the core
   ships; no real payment link goes live before approval).
4. Whether ¥99 pricing and US$19 pricing launch at the same time.

## 12. Known inconsistencies in the repository (for Muse to route)

These are in files owned by other collaborators; this spec does not
edit them.

| # | Issue | Status |
|---|---|---|
| 1 | `README.md` listed *Needs review* in the free demo while the first draft of this spec made it paid. | Resolved by the 2026-12-21 split: date-tolerance needs review is free (F8). |
| 2 | `README.md` says "AI only helps explain the fuzzy items", which is not the verbatim positioning sentence. | Codex fixes in [PR #4](https://github.com/liuyw0618/Accounting/pull/4). |
| 3 | `README.md` promises a "download link within 24 hours of payment" for a version that is not built yet (see §9). | Codex fixes in [PR #4](https://github.com/liuyw0618/Accounting/pull/4). |
| 4 | `reconcile-demo-free.zip` contains Chinese code comments, column headers, sheet names, and output file name; repository material must be English-only. | The zip will be replaced by the v1 build. |
| 5 | The demo compares amounts as floating-point numbers and pairs rows greedily by row order. See [matching-rules.md §9](matching-rules.md#9-known-gaps-in-the-current-demo). | Closed by the v1 build if it follows matching-rules.md. |
