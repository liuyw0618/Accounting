# User Pain Points — Bank Reconciliation Automation

**Role:** Market & Demo Lead (Gemini)  
**Owner:** Martin | **Commander:** Muse  
**Core positioning:** Exact matching is done by deterministic code — no AI guessing with your numbers. AI only explains the fuzzy items.  
**Data rule:** All examples are synthetic or qualitative summaries from public practitioner discussions. No real bank statements or book data are included. Quantitative estimates without a cited source are marked `unverified`.

## Ranking Methodology

Each scenario is scored on three dimensions from 1 (low) to 5 (high):
- **Frequency:** How often a small-business bookkeeper or accounting firm hits this issue during monthly or weekly closes.
- **Pain:** Time lost, error risk, rework, or client friction caused.
- **Willingness to Pay (WTP):** Likelihood of paying US$19 (one-time) for a local, deterministic tool that eliminates or materially reduces the bottleneck.

Composite score = Frequency + Pain + WTP (max 15). Scores are qualitative analyst assessments based on public practitioner feedback (`unverified` as survey percentages).

## Top 10 Reconciliation Pain Points (Ranked)

| Rank | Scenario | Target User | Frequency (1–5) | Pain (1–5) | WTP (1–5) | Total | How Our Tool Addresses It |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | **Timing differences (1–3+ day clearing lag)** — Payments/deposits recorded on one date in the books clear days later on the bank statement, breaking exact matches. | SMB bookkeepers, firms | 5 | 4 | 5 | 14 | Free demo isolates them as differences; US$19 adds fuzzy matching (`same amount, date off by 1–3 days`) with needs-review flags. |
| 2 | **Two-sided missing entries ("needle in a haystack")** — Finding which items exist in the bank but not in the books (bank fees, auto-debits, interest) or in the books but not in the bank (uncleared checks, unrecorded deposits). | Entry-level accountants, SMBs | 5 | 5 | 4 | 14 | Core two-sided `Differences` sheet splits "in bank, not in books" and "in books, not in bank" automatically via deterministic code. |
| 3 | **Multi-account / multi-month batch catch-up** — Bookkeeping firms cleaning up 6–12 months of backlogs across checking, savings, and credit card accounts one tab at a time. | Accounting firms, cleanup bookkeepers | 4 | 5 | 5 | 14 | US$19 full version adds multi-account / multi-month batch processing and a summary sheet across runs. |
| 4 | **Duplicate transactions & messy bank feeds** — Bank feed reconnects or accidental CSV double-imports create duplicate rows that silently throw off balances. | QBO/Xero users, SMB bookkeepers | 4 | 5 | 4 | 13 | Deterministic row-by-row matching surfaces unmatched duplicate lines immediately in `Differences` rather than hiding them behind an auto-match rule. |
| 5 | **Distrust of black-box AI on financial numbers** — Practitioners refuse to upload raw client bank statements to cloud AI tools or let an LLM guess dollar amounts. | Firms, privacy-conscious bookkeepers | 5 | 4 | 4 | 13 | Runs locally on the user's machine with zero uploads; exact matching is pure deterministic code, and AI only explains fuzzy items (optional, user's own API key). |
| 6 | **Opaque description strings** — Truncated bank memos (`ACH DEBIT 88421 SQ *MERCH`) don't match clean ledger vendor names, forcing manual cross-checking. | Entry-level accountants, SMBs | 5 | 4 | 3 | 12 | US$19 fuzzy matching flags similar descriptions + optional AI explanation summarizes likely correspondence for human review. |
| 7 | **No clear reconciliation summary for review/handoff** — Junior accountants finish matching in Excel but spend extra time building a clean tie-out summary for a manager or client. | Junior accountants, firms | 4 | 4 | 4 | 12 | US$19 exports a structured Excel workbook (`Matched` / `Needs review` / `Differences` + `Summary` sheet). |
| 8 | **Broken historical reconciliations ("client interference")** — Clients edit or delete past reconciled transactions, causing beginning-balance discrepancies with poor diagnostic hints. | QBO/Xero bookkeepers | 3 | 5 | 3 | 11 | Out-of-scope for automated repair in v1; running deterministic Excel comparisons period-by-period provides a fast, independent cross-check. |
| 9 | **Lump-sum processor payouts (Stripe / PayPal / Square)** — Gross sales minus fees/refunds land as a single deposit, failing 1-to-1 matching against individual invoices. | E-commerce bookkeepers | 4 | 5 | 2 | 11 | Out of scope for v1 (requires gateway settlement parsing, served by specialists like A2X/Link My Books). Noted as a known boundary. |
| 10 | **Multi-currency & hidden wire-fee micro-variances** — FX conversion differences and intermediary bank fees create small penny/dollar variances on international transfers. | Cross-border SMBs | 3 | 4 | 2 | 9 | Out of scope for v1 exact matching; documented as a future candidate format/tolerance feature rather than silently forced. |

## Key Patterns from Public Practitioner Discussions

Summary of recurring themes observed in public Reddit communities (`r/Bookkeeping`, `r/QuickBooks`) and accounting software discussions:
- **Exact matching should be boring and reliable:** Bookkeepers express frustration when built-in auto-match misses obvious items due to rigid date windows or suggests unreliable matches.
- **Diagnostics matter more than automation alone:** Users repeatedly complain that accounting platforms tell them *that* they are out of balance, not *which exact rows* explain the gap.
- **Privacy and local control are non-negotiable for small firms:** Uploading client bank statements to unknown third-party SaaS tools raises compliance and client-trust friction.
- **Price sensitivity is real at the solo/SMB tier:** Enterprise reconciliation suites cost tens of thousands of dollars annually, leaving an underserved gap for simple, low-cost Excel workflows.

## Sources

- Reddit `r/Bookkeeping` & `r/QuickBooks` practitioner discussions (summarized themes: bank feed glitches, rigid matching windows, client interference, undo limits, phantom discrepancies):
  - Search reference: [QuickBooks Online bank reconciliation limitations (Reddit search summary)](https://www.reddit.com/r/Bookkeeping/)
  - Xero reconciliation workflow discussions: [r/Bookkeeping / r/Xero](https://www.reddit.com/r/xero/)
- Note: Specific frequency/pain/WTP scores (1–5) and estimated monthly hours saved are qualitative product hypotheses and are marked `unverified` pending real user interviews or Day 1–7 validation feedback.
