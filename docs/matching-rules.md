# Matching Rules

| | |
|---|---|
| Status | Draft for review by Muse; final decisions by Martin |
| Owner (rules) | Claude |
| Implemented by | Engineering (`tool/`) |
| Related docs | [product-spec.md](product-spec.md), [acceptance-tests.md](acceptance-tests.md) |

> **Exact matching is done by deterministic code — no AI guessing with your numbers. AI only explains the fuzzy items.**

This document is normative. Where it says **must**, the tool must behave
exactly that way and an acceptance test checks it. Where the tool cannot
follow a rule, it stops with an error; it does not fall back to a guess.

## 1. Outcomes

Every valid input row ends in exactly one of these categories:

| Category | Tier | Meaning |
|---|---|---|
| **Matched** | Free | A bank row and a book row with the same amount and the same date, paired by code. |
| **Needs review** | Free (date tolerance, §5.2); paid adds description evidence (§5.3) | A bank row and a book row with the same amount and nearby dates that are *probably* the same transaction. The user decides. |
| **In bank, not in books** | Free | A bank row with no pair. |
| **In books, not in bank** | Free | A book row with no pair. |
| **Input issue** | Free | A row that could not be used (see §3). Listed with the reason; never silently dropped. |

The paid version only **adds** needs-review pairs and annotations. It
never removes, re-pairs, or relabels a pair the free core makes
(invariant 8, §8).

## 2. Processing order

1. Read and validate both files (§3). If any **error** is found, stop
   and report all errors; produce no result workbook.
2. Exact matching (§4).
3. Needs-review matching on the remaining rows (§5): date tolerance
   (free, §5.2), then description evidence (paid, §5.3).
4. Everything left goes to the difference lists (§6).
5. Integrity check (§8). If it fails, stop; do not write a result.
6. Write the output.

Steps 2 and 3 never revisit each other's decisions: an exact pair is
final, and needs-review matching only sees rows left over from step 2.

## 3. Input normalisation

### 3.1 Files and headers

- Input is `.xlsx`. The first worksheet is read unless a sheet name is
  given. Other file types: **error**.
- Row 1 must be the header row. Required headers `date`, `description`,
  `amount`, matched case-insensitively after trimming whitespace. Missing
  required header: **error** naming the missing column and the headers
  found.
- Duplicate required header (two `amount` columns): **error**.
- Extra columns: allowed; carried through to the output unchanged.
- A file with a header but no data rows: **error** ("no transactions").

### 3.2 Rows

- A row where all three required cells are empty is skipped and counted
  as "blank rows skipped" in `Totals`. It is not an input issue.
- A row where `date` or `amount` is empty but the row is not entirely
  blank: **error** for that row.
- Empty `description`: allowed.

### 3.3 Dates

- Accepted: an Excel date/datetime cell, or text exactly `YYYY-MM-DD`.
- Time of day is discarded; comparison uses the calendar date only.
- Any other text format (`03/04/2026`, `4 Dec 2026`, `20261204`):
  **error**. Rationale: `03/04` means March 4 in the US and 3 April
  elsewhere; a silent mis-parse is the single most dangerous failure in
  this tool. A future option `--date-format` may make a format explicit.
- Excel serial numbers stored as plain numbers in a cell not formatted as
  a date: **error** (cannot be distinguished from a typo).
- Dates outside an optional `--period` range: **warning** in `Input
  issues`; the row is still matched normally.

### 3.4 Amounts

- Amounts are converted to an integer number of cents. All comparisons
  use integers. Floating-point equality must never be used.
- Numeric cell: multiply by 100; if the result is within 0.000001 of a
  whole number, round to that whole number; otherwise **error** ("more
  than 2 decimal places"). This absorbs binary-float noise such as
  `86.43000000000001` and rejects genuine values such as `86.435`.
- Text cell: after trimming, accept an optional leading `-` or wrapping
  parentheses `( )` for negative, an optional single currency symbol
  (`$`, `€`, `£`, `¥`) directly before the digits, digits with optional
  comma thousands separators in groups of three, and an optional `.`
  followed by one or two digits. Anything else — including `1.234,56`,
  trailing minus `75.00-`, `CR`/`DR` suffixes — is an **error**.
- Zero amount: **warning**; the row is excluded from matching and listed
  in `Input issues`. A zero-amount line has no reconciliation effect and
  pairing it would be meaningless.
- Sign convention: both files use the bank account's point of view
  (positive = money into the account). The tool does not flip signs. See
  failure mode FM-1 for detection.

### 3.5 Descriptions (used only by paid description evidence)

For keyword comparison, a description is normalised by: Unicode NFKC,
upper-casing, then extracting tokens that are either 3+ consecutive
letters (`A–Z`) or 3+ consecutive digits. Tokens in the stop-word list
are removed. Default stop-word list (configurable, documented in the
tool's help):

`THE AND FOR INC LLC LTD CORP COM WWW HTTP HTTPS PAYMENT PAYMENTS POS ACH DEBIT CREDIT CARD PURCHASE TRANSFER ONLINE STORE`

The original description text is always shown unchanged in the output.

## 4. Exact matching

### 4.1 Rule

A bank row *b* and a book row *k* are an **exact match** when:

- `amount_cents(b) == amount_cents(k)` (sign included), **and**
- `date(b) == date(k)`.

Description is **not** used in exact matching.

### 4.2 Pairing is one-to-one

Each row can be in at most one pair. Group rows on each side by
`(date, amount_cents)`. For each group present on both sides with `m`
bank rows and `n` book rows, exactly `min(m, n)` pairs are created.
The remaining `|m − n|` rows go to the next step.

### 4.3 Deterministic tie-break inside a group

Within a group, sort each side by (sort key of the description, source
row number) and pair the 1st with the 1st, 2nd with the 2nd, and so on.
The sort key is the description after Unicode NFKC normalisation,
upper-casing, trimming, and collapsing runs of whitespace to one space,
compared by Unicode code point.

Consequences that must hold (tested):

- Running twice on the same files gives byte-identical sheet contents.
- Shuffling the row order of either input does not change the number of
  matches, the set of matched amounts and dates, or any category total.
- When `min(m, n) ≥ 2`, every pair in that group is labelled
  `rule = exact (duplicate group of m bank / n book)` so the user knows
  which pair is which was decided by tie-break, not by evidence. The
  amounts and dates are identical, so reconciliation totals are
  unaffected.

### 4.4 Why description is ignored

Bank descriptions (`AMZN MKTP US*2K4`) and book descriptions (`Amazon
office supplies`) rarely share text, so requiring description agreement
would push most correct pairs into review. Two unrelated transactions
with the same date and the same amount to the cent can be paired; this
has no effect on the reconciled balance and is shown in the output for
the user to see.

## 5. Needs review

Runs only on rows not paired in §4. Produces candidate pairs; it never
produces a "matched" status. It has two layers:

| Layer | Tier | Uses descriptions? |
|---|---|---|
| Date tolerance (§5.2) | Free core | No |
| Description evidence (§5.3) | Paid | Yes |

### 5.1 Candidate rule (both tiers)

A bank row *b* and a book row *k* are a **candidate** when:

- `amount_cents(b) == amount_cents(k)`, **and**
- `1 ≤ |date(b) − date(k)| ≤ T` calendar days, where `T` is the date
  tolerance: default **3**, configurable from 0 to 7 in both tiers.
  `T = 0` disables needs-review matching.

Calendar days are used, not business days. The offset is reported with
its sign (`bank date − book date`), because a positive offset (bank
later) is the usual posting lag and a negative one deserves a closer
look.

Amounts that differ are **never** candidates, in either tier,
regardless of how close they are or how similar the descriptions are.

### 5.2 Date tolerance (free core)

A candidate (*b*, *k*) becomes a **needs-review pair** when *b* and *k*
are each other's only candidate: *b* has exactly one candidate, *k*, and
*k* has exactly one candidate, *b*.

- Rule label: `needs review: date tolerance`.
- Descriptions are not read. The pair rests on the amount and the date
  alone, which is why it is flagged for review and not matched.

A row with two or more candidates is **not** paired by the free core.
It goes to the difference lists, and its `note` column lists the
possible partners' row numbers (e.g. `possible partners: book rows 2,
3`). Reason: with only the amount and the date to go on, choosing one
partner over another would be a guess.

### 5.3 Description evidence (paid)

The paid version runs §5.2 first, unchanged, and then:

1. **Annotates** every §5.2 pair with keyword evidence (§3.5):
   `shared keyword: NETFLIX` or `no shared keyword`. The annotation never
   removes or re-pairs a §5.2 pair.
2. **Resolves ambiguous rows.** Rows left over from §5.2 because they
   had two or more candidates are considered again. Only candidates with
   at least one shared keyword are eligible.
   - Rank eligible candidates by: more shared keywords; then smaller
     `|offset|`; then earlier book date; then lower book row number;
     then lower bank row number.
   - Process bank rows in order of (date, amount_cents, source row). For
     each, take the highest-ranked eligible candidate whose book row is
     still free.
   - Rule label: `needs review: description evidence`, plus the shared
     keywords and `ambiguous — other candidates: book rows 12, 15` (or
     bank rows).
3. Rows that are still unpaired go to the difference lists with the
   `possible partners` note from §5.2.

A row with several candidates and no shared keyword with any of them is
never paired, in either tier: there is nothing for a human to confirm
except a coin toss.

### 5.4 What the user does with them

- Each needs-review pair shows both sides in full (dates, descriptions,
  source rows), the amount, the signed date offset, and the rule label.
- The paid workpaper export (P3) adds an empty `decision` column for
  `confirmed` / `rejected` and a notes column.
- The tool never changes the status on its own. Summary totals report
  needs-review pairs as their own category, not as matched.
- Re-running the tool does not read back decisions in the first release.

## 6. Difference lists

- Every valid row not in an exact pair and not in a needs-review pair is
  listed in `In bank not in books` or `In books not in bank`.
- Rows are listed in (date, amount, source row) order with their original
  description, source row number, and a `note` column (empty unless §5.2,
  §5.3 or FM-4 adds a note).
- The tool does **not** classify differences (e.g. "bank fee", "deposit
  in transit"), does not suggest adjusting entries, and does not send
  them to AI. Classification is the accountant's job.

## 7. AI explanations (paid, optional)

- Off by default. Enabled only by an explicit setting together with the
  user's own API key.
- Applies only to needs-review pairs. Never to exact matches, difference
  lists, totals, or balances.
- The payload for one pair contains only: both dates, both descriptions,
  the amount, and the evidence label. No file names, no other rows, no
  balances, no account numbers. The user can print the exact payload
  with a dry-run option before anything is sent.
- The AI response is written to an `ai_explanation` column labelled
  "AI explanation — not verified". It cannot change any status, amount,
  date, or pairing. If the AI call fails or times out, the column says
  so and the run still completes with identical matching results.
- Running with AI on and AI off must yield identical sheets apart from
  the `ai_explanation` column (acceptance test AT-AI-02).

## 8. Integrity invariants

Checked after matching, before writing. Any failure aborts the run with
a message naming the failed check; no result workbook is written.

For each side (bank, books):

1. `valid rows = matched rows + needs-review rows + difference rows`
2. `sum(valid amounts) = sum(matched) + sum(needs-review) + sum(differences)` (in cents)
3. Every valid source row number appears in exactly one output row.
4. `valid rows + rows with errors/exclusions + blank rows skipped = data rows in file`

Across sides:

5. Each exact pair has equal amounts and equal dates.
6. Each needs-review pair has equal amounts.
7. `sum(matched bank) = sum(matched books)` and
   `sum(needs-review bank) = sum(needs-review books)`.

Across tiers (checked by acceptance tests, not at run time):

8. On the same input and tolerance, every exact pair and every
   date-tolerance pair the free core produces is produced, with the same
   two rows, by the paid version.

The `Totals` sheet shows each check and its result.

### 8.1 Balance proof (workpaper, P3)

If the user supplies the bank statement ending balance and the book
ending balance for the period, and states that the prior period was
fully reconciled, the workpaper shows:

```
unexplained = (bank ending − book ending)
            − (sum "In bank not in books" − sum "In books not in bank")
```

If `unexplained ≠ 0`, it is shown as **unexplained difference** in red.
The tool must never insert a balancing line, plug, or "rounding"
adjustment to make it zero.

## 9. Known gaps in the current demo

Observed in `reconcile-demo-free.zip` (`reconcile.py`); listed so the
engineering rewrite closes them.

| Gap | Rule it violates |
|---|---|
| Amounts compared with float `==` | §3.4 |
| Pairing is greedy in file row order, so shuffling rows can change which rows pair | §4.3 |
| No handling of duplicate (date, amount) groups beyond first-come-first-served | §4.2 |
| No input validation; any parse problem becomes a crash or a silent mis-read | §3 |
| No integrity check | §8 |
| Needs-review step requires a shared keyword, so date-only pairs are missed, and it pairs ambiguous rows greedily without flagging them | §5.2, §5.3 |
| Output overwrites any existing file of the same name | product-spec §8 |

## 10. Edge cases

| ID | Case | Required behaviour |
|---|---|---|
| EC-01 | Same date and amount appears twice in bank, once in books | One exact pair, labelled duplicate group (2 bank / 1 book); one bank row to differences |
| EC-02 | Two different payees, same date, same amount | Paired exactly (description ignored); see §4.4 |
| EC-03 | Charge and its refund both in bank, neither in books | Both in `In bank not in books`; totals net to zero; no auto-cancel |
| EC-04 | Deposit of 3 invoices in bank; 3 separate receipts in books | No match (one-to-many is out of scope); all four rows in differences |
| EC-05 | Bank deposit net of a card fee (995.00) vs. book receipt (1,000.00) | No match; both in differences |
| EC-06 | Book entry dated 31 Dec, bank posts 2 Jan, single-month run | Book row in `In books not in bank` (outstanding item); correct reconciliation behaviour |
| EC-07 | Same transaction, date off by 4 days, `T = 3` | Not a candidate; both in differences |
| EC-08 | Date off by 2 days, two book rows with same amount within tolerance, one shares a keyword | Free: no pair; all three rows to differences with `possible partners` notes. Paid: description-evidence pair with the keyword row, labelled ambiguous; other book row to differences |
| EC-09 | Date off by 1 day, two book rows with same amount, neither shares a keyword | Both tiers: no pair; all to differences with `possible partners` notes |
| EC-09a | Date off by 2 days, one bank row and one book row with that amount in range, no shared text | Both tiers: needs-review pair (date tolerance); paid annotates `no shared keyword` |
| EC-10 | Amount stored as `86.43000000000001` in Excel | Read as 8643 cents; matches `86.43` |
| EC-11 | Amount `86.435` | Error: more than 2 decimal places |
| EC-12 | Amount text `(75.00)` | −7500 cents |
| EC-13 | Amount text `1.234,56` | Error |
| EC-14 | Date text `03/04/2026` | Error: ambiguous date format |
| EC-15 | Datetime `2026-12-05 23:59` vs date `2026-12-05` | Same date; exact match possible |
| EC-16 | Zero-amount row | Warning; excluded; listed in `Input issues` |
| EC-17 | Description in Chinese, Arabic, or with emoji | Preserved byte-for-byte in output; no crash |
| EC-18 | Extra columns (`reference`, `category`) | Carried through unchanged |
| EC-19 | Same file passed as bank and books | Runs; every row matched; **warning**: "bank and book inputs are identical" |
| EC-20 | Output path equals an input path | Error before any processing |
| EC-21 | 10,000 rows per side | Completes; see performance test AT-PERF-01 |
| EC-22 | Formula cell with cached value | Cached value used. Formula with no cached value: error for that row |

## 11. Failure modes

These are the ways a reconciliation can be wrong while the tool appears
to work. Each has a detection or mitigation.

| ID | Failure | Effect | Detection / mitigation |
|---|---|---|---|
| FM-1 | Book file uses the opposite sign convention | Almost nothing matches; everything is a difference | If fewer than 20% of rows match exactly but more than 50% would match with book signs flipped, print a **warning** suggesting the sign convention is reversed. Never flip automatically. |
| FM-2 | Day/month swapped in dates | Wrong or missing pairs | Ambiguous text dates are rejected (§3.3) |
| FM-3 | Bank file and book file swapped | Difference lists swap labels | Output and `Totals` show both input file names prominently |
| FM-4 | Same bank export imported twice into one file | Duplicates inflate differences | **Warning** listing rows that are identical on all three required columns within one file; rows are not removed |
| FM-5 | Wrong period (December bank vs November books) | Mostly differences | `--period` warnings (§3.3); `Totals` shows min/max date per side |
| FM-6 | Float rounding makes 0.1 + 0.2 ≠ 0.3 | Missed exact matches | Integer cents only (§3.4) |
| FM-7 | Row order changes pairing | Non-reproducible results | Deterministic tie-break (§4.3) |
| FM-8 | User treats needs-review as matched | Unverified pairs accepted | Separate category, separate total, decision column empty by default |
| FM-9 | AI explanation read as a verdict | Over-trust | Label "not verified"; AI cannot change status (§7) |
| FM-10 | Partial output after crash | User reads an incomplete file | Write to a temporary file and rename on success; never leave a half-written result under the final name |
| FM-11 | Silent row loss in parsing | Under-reported differences | Invariant 4 (§8) |
| FM-12 | Columns guessed wrongly | Meaningless results | Required headers or explicit mapping; never guess (§3.1) |
