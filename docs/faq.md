# Frequently Asked Questions (FAQ)

**Role:** Market & Demo Lead (Gemini)  
**Owner:** Martin | **Commander:** Muse  
**Core positioning:** Exact matching is done by deterministic code — no AI guessing with your numbers. AI only explains the fuzzy items.

---

### 1. Is my financial data safe? Does anything get uploaded to the cloud?
No. The tool runs **100% locally on your own computer**. Your `bank.xlsx` and `book.xlsx` files are read from your local disk and the output workbook is written back to your local disk. Nothing is uploaded to our servers or any third party.

If you later choose to enable **optional AI explanations** for fuzzy items in the US$19 full version, only those specific flagged fuzzy rows are sent to the AI provider using **your own API key**. You can leave AI explanations turned off completely and use deterministic matching alone.

### 2. Does this tool replace an accountant or bookkeeper?
**No.** This tool automates the repetitive line-by-line matching step in Excel and flags exceptions for human review. It does not replace an accountant's judgment, sign off on financial statements, provide tax advice, or perform tax filing. It also does not fabricate statements, alter records, or "force" balances to zero.

### 3. Why not just use AI to do the entire reconciliation?
Because LLMs are probabilistic — they can hallucinate, drop rows, or misread decimal places. Our rule is simple: **exact matching is done by deterministic code — no AI guessing with your numbers. AI only explains the fuzzy items.** Every exact match is reproducible and verifiable in code.

### 4. What bank statement and book formats are supported right now?
The current **free demo** expects two Excel files (`.xlsx`): `bank.xlsx` and `book.xlsx`, each containing three standard columns:
- `date`
- `description`
- `amount`

If your bank exports CSV, PDF, or separate debit/credit columns, you will need to convert or combine them into those three `.xlsx` columns first. Support for additional bank export formats is on the roadmap, not yet shipped in v1.

### 5. What do I need to install to run the free demo?
You need **Python** and **pandas** (plus an Excel reader/writer such as `openpyxl`). You can also open the pre-generated `reconciliation-result.xlsx` included in `reconcile-demo-free.zip` to inspect the synthetic output without installing anything.

### 6. What is the difference between the Free Demo and the US$19 Full Version?
- **Free demo:** Exact matching (same amount and date) + two-sided difference lists (`in bank, not in books` and `in books, not in bank`) on Excel inputs, plus synthetic sample files.
- **Full version (US$19 one-time / ¥99 on Chinese channels):** Adds:
  1. Fuzzy matching with needs-review flags (date tolerance, similar descriptions)
  2. Multi-account / multi-month batch processing
  3. Reconciliation report export with a summary sheet
  4. Optional AI explanations for fuzzy items (using your own API key)

*Note: Pricing, delivery date, and final feature list are subject to Owner confirmation before public release.*

### 7. How is the paid version delivered, and what is the refund policy?
- **Delivery:** Download link delivered within 24 hours of confirmed payment.
- **Refund policy:** Full refund within 14 days if the tool does not work on your data.

*(Pre-sale checkout is not yet live; no real payments are accepted until Martin publishes the final terms.)*

### 8. Will I get updates if bank formats or Python packages change?
Minor bug fixes and documentation updates for the v1 scope will be shared via the repository/download link (`unverified` long-term SLA — this is an independent v1 tool, not an enterprise SaaS subscription). Major future modules beyond v1 are not guaranteed as free lifetime upgrades.

### 9. How is my privacy handled if I contact you or leave feedback?
Please **never** send real bank statements, account numbers, client names, or unredacted book files via GitHub issues, comments, or email. If you want to report a formatting bug, recreate the issue using 2–3 rows of **synthetic/fake data**. We do not collect user telemetry or real financial data in the tool.

### 10. Can I use this with QuickBooks Online or Xero?
This tool does not connect directly to QuickBooks Online or Xero via OAuth/API. It works alongside them as a lightweight, independent Excel cross-check: export your bank statement and ledger register to Excel, map them to `date` / `description` / `amount`, and run the local matcher to audit differences.
