# Why Nobody Might Pay — Top 3 Commercial Risks

**Role:** Market & Demo Lead (Gemini)  
**Owner:** Martin | **Commander:** Muse  
**Context:** 7-day validation test (success line: 10 contact sign-ups OR 3 real payments at US$19 / ¥99).  
**Evidence rule:** Quantitative hypotheses without market test data are marked `unverified`.

---

## Risk 1: "Excel / QBO / Xero Is Already Good Enough" (Low Urgency to Switch)

- **The objection:** Most small-business bookkeepers already have bank feeds in QuickBooks/Xero or a familiar Excel `VLOOKUP` / `XLOOKUP` template. Spending even US$19 plus 10 minutes learning a Python tool feels like extra friction if they only reconcile 1–2 accounts per month.
- **Who is most likely to pass:** Solo business owners or low-volume bookkeepers with <100 transactions/month (`unverified` threshold).
- **Mitigation:**
  - Target **cleanup bookkeepers, accounting firms, and entry-level accountants** handling messy exports, multiple accounts, or multi-month backlogs where manual Excel breaks down.
  - Emphasize time-to-first-output: a stranger must run the synthetic example in under 10 minutes.
  - Lead with the auditability wedge: deterministic code + clean `Matched` / `Needs review` / `Differences` + `Summary` workbook.

## Risk 2: Setup Friction Kills Conversion Before Value Is Seen (Python Dependency)

- **The objection:** Many target buyers (SMB bookkeepers, entry-level accountants) are Excel-native, not developers. If running the free demo requires installing Python, configuring `pip`/`pandas`, or troubleshooting PATH errors on Windows/macOS, they will bounce before seeing a single reconciled sheet.
- **Why it is fatal in a 7-day test:** A single bad install experience produces zero sign-ups and zero referrals, even when the underlying tool works.
- **Mitigation:**
  - Include a pre-generated `reconciliation-result.xlsx` inside `reconcile-demo-free.zip` so prospects can inspect the real output *without installing anything*.
  - Make the Windows/macOS installation guide copy-paste simple and explicitly verified by a non-author.
  - Note clearly if a packaged executable (e.g., no-Python bundle) is planned for the paid version — do **not** promise it until tested.

## Risk 3: Narrow One-Time Value & Missing Trust Signals for a Pre-Sale

- **The objection:** Asking strangers to pay US$19 upfront for a **pre-sale** tool from an unknown solo creator triggers two doubts:
  1. *"Will this actually work on my bank's messy CSV/Excel format (headers, debit/credit split columns, weird date formats)?"*
  2. *"Will the creator still maintain it, or vanish after taking $19?"*
- **Why it matters:** Without visible proof of handling real-world formatting quirks (using synthetic edge-case samples), buyers assume they will hit an error on day one.
- **Mitigation:**
  - Show only **real tool outputs** on synthetic data (never mock screenshots).
  - State delivery timing, exact included features, and the 14-day full refund policy clearly in both `README.md` and the landing page.
  - Keep the free demo genuinely useful (exact matching + two-sided differences) so trust is earned before asking for US$19.
  - Respect the stop-loss rule: if Day 7 misses 10 contacts or 3 real payments, stop building features and turn the repo into a clean job-search portfolio piece.

---

## Validation Signal Checklist (Day 1–7)

| Signal | What It Means | Action |
|---|---|---|
| People ask *how to install* or *what columns it accepts* | Real intent, possible friction | Fix README / demo script; do not add features |
| People ask *does it handle X bank format?* | Specific demand | Document clearly in FAQ; consider for v1.x only after validation |
| Likes/reposts with 0 questions or sign-ups | Audience curiosity only, weak buying intent | Test a sharper angle once on Day 1, or prepare stop-loss |
| ≥10 contacts or ≥3 real US$19 payments | Validation passed | Proceed beyond Day 7 |
