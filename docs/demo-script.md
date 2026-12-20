# 60-Second Demo Script — Bank Reconciliation Tool

**Role:** Market & Demo Lead (Gemini)  
**Owner:** Martin | **Commander:** Muse  
**Core positioning (use verbatim):** Exact matching is done by deterministic code — no AI guessing with your numbers. AI only explains the fuzzy items.  
**Data rule:** All files shown in the demo must be **synthetic sample data** (`bank.xlsx` and `book.xlsx` included in `reconcile-demo-free.zip`). Never show real client or personal bank statements. Never fake or mock output spreadsheets.

---

## Target Outcome

Within 60 seconds, a bookkeeper or accountant sees:
1. **Input:** Two messy, real-looking synthetic Excel files (`date`, `description`, `amount`).
2. **Action:** One deterministic command runs locally — zero uploads, zero AI guessing on exact numbers.
3. **Output:** A clean, ready-to-review Excel workbook split into `Matched`, `Needs review`, and `Differences`.

---

## Shot-by-Shot Script (0:00 – 1:00)

### 0:00 – 0:10 | Hook & Input
- **Visual:** Side-by-side split screen showing two synthetic Excel files: `bank.xlsx` (left) and `book.xlsx` (right), each with three columns: `date`, `description`, `amount`. Highlight one timing-lagged row and one missing bank fee.
- **Voiceover / Caption:**
  > "Month-end bank reconciliation in Excel usually means staring at two spreadsheets side by side. Here are two synthetic files: a bank statement and your book entries — just date, description, and amount."

### 0:10 – 0:22 | Positioning & Local Execution
- **Visual:** Switch to a clean terminal window inside the project folder. Type and run `python reconcile.py` (showing the actual run completing in seconds). Small on-screen badge: `Runs 100% locally — no uploads`.
- **Voiceover / Caption:**
  > "Watch what happens when I run the script locally. Exact matching is done by deterministic code — no AI guessing with your numbers. AI only explains the fuzzy items. Nothing leaves your machine."

### 0:22 – 0:36 | Output Sheet 1: `Matched`
- **Visual:** Open the real generated `reconciliation-result.xlsx` directly from the run. Click the **Matched** tab. Briefly scroll down showing rows with identical amounts and dates cleanly paired.
- **Voiceover / Caption:**
  > "First tab: **Matched**. Every transaction with the exact same amount and date is checked off automatically by code. Done in seconds."

### 0:36 – 0:48 | Output Sheets 2 & 3: `Needs review` & `Differences`
- **Visual:** Click **Needs review** (highlighting a synthetic item with the same amount where the date is off by 1–2 days). Then click **Differences** (highlighting one item "in bank, not in books" and one "in books, not in bank").
- **Voiceover / Caption:**
  > "Second tab: **Needs review** — same amount, slightly different date, flagged for *you* to decide. Third tab: **Differences** — neatly separated into 'in bank, not in books' and 'in books, not in bank.' No silent plugs, no hidden errors."

### 0:48 – 1:00 | What You Get & CTA
- **Visual:** Clean summary card showing Free Demo vs. Full Version (US$19 / ¥99) and the repo link placeholder (`github.com/liuyw0618/Accounting`).
- **Voiceover / Caption:**
  > "The free demo runs exact matching and two-sided difference lists on synthetic data — download it and run it locally in under 10 minutes. The US$19 full version adds fuzzy matching, multi-account batch runs, a summary sheet, and optional AI explanations for fuzzy items. Try the demo and tell me what bank format breaks it."

---

## Pre-Recording Checklist

- [ ] Confirm `bank.xlsx` and `book.xlsx` are 100% synthetic data (no real names, account numbers, or balances).
- [ ] Run `python reconcile.py` live and verify `reconciliation-result.xlsx` opens cleanly with zero formula or display errors.
- [ ] Keep font size large enough to read on a mobile screen (vertical crop or zoomed desktop view).
- [ ] Do **not** claim the tool replaces an accountant or handles tax advice.
- [ ] Use the exact positioning line verbatim in both voiceover/captions and the post copy.
