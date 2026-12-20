# Bank Reconciliation Tool

Reconcile a bank statement against your books automatically.
Feed it two Excel files (date / description / amount), get back three sheets:

- ✅ **Matched** — same amount and date, checked off automatically
- ⚠️ **Needs review** — same amount, date off by a day or two; you decide
- ❌ **Differences** — in bank not in books, and in books not in bank

**Exact matching is done by deterministic code — no AI guessing with your
numbers. AI only helps explain the fuzzy items.**

## Free demo

Download: [reconcile-demo-free.zip](https://raw.githubusercontent.com/liuyw0618/Accounting/main/reconcile-demo-free.zip)

All sample data is synthetic. Open `reconciliation-result.xlsx` to see the
output without installing anything, or run `python reconcile.py` yourself
(requires Python + pandas).

To use your own data: export your bank statement and book entries as three
columns (date / description / amount), save them as `bank.xlsx` and
`book.xlsx`, and run again. Your data stays on your machine — nothing is
uploaded anywhere.

## Full version — US$19

The full version adds:

1. Fuzzy matching with needs-review flags (date tolerance, similar descriptions)
2. Multi-account / multi-month batch processing
3. Reconciliation report export with a summary sheet
4. AI explanations for the fuzzy items (optional, your own API key)

Delivery: download link within 24 hours of payment.
Refund: full refund within 14 days if it doesn't work on your data.

Interested? Open an issue here or reply to the launch post.

## Who this is for

Small-business bookkeepers, accounting firms, and entry-level accountants
who reconcile bank statements in Excel every month and want the exact
matches done for them — without handing their numbers to an AI.

## Roadmap

- [x] Exact matching + difference lists (free demo)
- [ ] Fuzzy matching with needs-review flags
- [ ] Multi-account batch processing
- [ ] Report export with summary
- [ ] More bank export formats

## Notes

This tool assists reconciliation; it does not replace an accountant's
judgment. No tax advice, no fabricated statements — just matching.
