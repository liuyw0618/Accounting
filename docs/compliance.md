# Compliance Boundaries

| | |
|---|---|
| Status | Draft for review by Muse; final decisions by Martin |
| Owner (boundaries) | Claude |
| Applies to | The tool, all repository material, the landing page, launch posts, support replies, and any paid-version material |
| Related docs | [product-spec.md](product-spec.md), [matching-rules.md](matching-rules.md), [acceptance-tests.md](acceptance-tests.md) |

This document sets the lines the project does not cross. It is not legal
advice. Where a point depends on the law of a specific country (consumer
protection for pre-sales, data protection, tax), Martin should confirm it
with a qualified adviser before launch.

## 1. What this product is

A local tool that compares two lists of transactions — a bank statement
export and a book (ledger) export — and sorts every row into matched,
needs review (paid), or differences. It reads data. It does not create,
change, or delete financial records.

> **Exact matching is done by deterministic code — no AI guessing with your numbers. AI only explains the fuzzy items.**

## 2. What the product will never do

These are design constraints. A feature request that breaks one of them
is rejected, whoever asks.

| # | The tool never… | Why | Enforced by |
|---|---|---|---|
| N1 | Writes to, edits, or overwrites an input file | Inputs are the user's records | [acceptance-tests.md](acceptance-tests.md) AT-VAL-07 |
| N2 | Generates a bank statement, or any document styled to look like one | Prevents use for forged statements | Scope (product-spec §6.3) |
| N3 | Adds a balancing line, plug, "rounding" entry, or any figure that makes a reconciliation look balanced | A hidden difference is the main way a reconciliation misleads | [matching-rules.md §8.1](matching-rules.md#81-balance-proof-workpaper-p3); AT-WP-02 |
| N4 | Drops, merges, or nets rows without showing them | Every row must be visible to a reviewer | Integrity invariants, [matching-rules.md §8](matching-rules.md#8-integrity-invariants); AT-INT-02 |
| N5 | Lets AI decide, confirm, or change a match, amount, or date | Core positioning | [matching-rules.md §7](matching-rules.md#7-ai-explanations-paid-optional); AT-AI-02 |
| N6 | Proposes journal entries, tax categories, or tax treatments | Outside scope; would be accounting/tax advice | Scope (product-spec §6.3); AT-DIF-03 |
| N7 | Sends data over the network in the free core, or without explicit opt-in in the paid version | Users' financial data stays local | AT-PRIV-01 to AT-PRIV-03 |
| N8 | Hides the run's provenance | Workpapers must be traceable | Output shows input file names, run date, tool version, settings (AT-INT-03, AT-WP-03) |

## 3. Claims we never make

Applies to the README, landing page, launch posts, replies, FAQ,
screenshots, and anything said on Martin's behalf, in any language and
on any channel.

| Never say (or imply) | Why | Say instead |
|---|---|---|
| "Replaces your accountant / bookkeeper", "No accountant needed", "Fire your bookkeeper" | Untrue; review and judgment remain human work | "Does the tick-off for you, so your time goes to the items that need judgment." |
| "Fully automated reconciliation", "Reconciles your books for you" | Differences and needs-review items still need a person | "Matches the exact pairs automatically and lists everything else." |
| "100% accurate", "Error-free", "Never makes mistakes" | Output depends on input quality | "Deterministic: the same input always gives the same output, and every row is accounted for." |
| "AI-powered reconciliation", "AI matches your transactions", "Smart AI matching" | Contradicts the core positioning | Use the positioning sentence verbatim. |
| "Audit-ready", "Audit-proof", "Passes any audit" | We cannot promise an auditor's conclusion | "Exports a workpaper with a summary, sign-off fields and the settings used." (paid) |
| "GAAP / IFRS compliant", "Certified", "Approved by [any body]" | No such certification exists | Do not mention standards or bodies. |
| "Tax-ready", "Saves you tax", "Helps with your tax return" | Tax is out of scope | Do not mention tax. |
| "Bank-grade / military-grade security", "100% secure" | Unverifiable | "Runs on your computer. The free version makes no network connections." |
| "Trusted by N firms", "Used by thousands", "Saves 10 hours a month" | Unverifiable unless sourced | State a number only with a linked, verifiable source; otherwise omit. |
| "Only 10 copies left", "Price goes up tomorrow" (unless true and decided by Martin) | Fake scarcity | State the actual price and terms. |
| Any testimonial, review, or quote not given by a real, identifiable person who agreed to its use | Fabricated endorsement | Leave the section empty until real feedback exists. |

## 4. Prohibited uses and how we respond

The tool must not be marketed for, documented for, or supported in:

1. **Tax evasion or concealment** — hiding income, moving transactions
   out of view, preparing figures for a return that differ from the
   records.
2. **Fabricated or altered statements** — creating, editing, or
   "fixing" bank statements or books so they agree.
3. **Misleading reconciliations** — presenting a reconciliation as
   complete when differences or needs-review items are unresolved.
4. **Backdating** — producing records dated to look contemporaneous when
   they were not.

If a user asks for help with any of these (in an issue, email, comment,
or DM), the reply declines in one sentence, does not explain how it
could be done, and does not continue the thread on that topic. Muse
logs the request; Martin decides whether anything further is needed.

Example data must not imitate a real bank's statement layout, logo, or
account-number format. Synthetic merchant names in example transactions
are fine; example files must be labelled as synthetic.

## 5. Data handling

- **Free core:** runs locally; no telemetry, no analytics, no update
  checks, no network calls.
- **Paid version:** same, except the optional AI explanations (P4),
  which are off by default and send only the fields listed in
  [matching-rules.md §7](matching-rules.md#7-ai-explanations-paid-optional)
  to the AI provider the user chose, under the user's own API key and
  that provider's terms. The documentation names this plainly.
- **We never ask for real data.** Bug reports and support use synthetic
  or redacted files. Issue templates and support replies say so. If a
  user posts real statements or book data in a public issue, a
  maintainer hides or deletes it and tells the user why.
- **Contact details** (for the pre-sale success metric) are collected
  only after Martin approves the method. Collect the minimum (an email
  address), state the purpose next to the form, use it only for that
  purpose, and delete on request.
- No AI collaborator uploads real bank or book data to the repository or
  to any external service.

## 6. Standard disclaimer

Placed in the README, the landing page footer, the paid-version
documentation, and the workpaper's summary sheet:

> This tool compares a bank statement export with your book records and
> lists matches and differences. It does not provide accounting, audit,
> legal, or tax advice, and it does not replace the judgment of a
> qualified accountant. Review every result — including matched pairs —
> before relying on it. Sample data in this repository is synthetic.

## 7. AI disclosure

Wherever AI explanations are mentioned:

- Say they are optional, off by default, and limited to needs-review
  items.
- Say which data is sent and to whom (the provider the user configures).
- Label AI text in the output as "AI explanation — not verified".
- Never describe AI output as a decision, a confirmation, or advice.

## 8. Pre-sale and payment

Nothing in this section happens without Martin's explicit approval
(task book: no real payments, no publishing, no real user data, no
public posts before approval).

Before any payment link goes live, the sales page states:

1. Price and currency (US$19; ¥99 on Chinese channels).
2. Exactly what is included (product-spec §6.2) — and that it is a
   **pre-sale** if the paid version is not yet finished.
3. A specific delivery date.
4. Refund terms, including what happens if the delivery date is missed
   (proposal: the buyer is offered a full refund immediately, without
   having to ask twice).
5. How to contact Martin.

The page must not show features that do not exist as if they were
available today. Screenshots and demo output must come from real runs on
synthetic data, never from mock-ups presented as real results.

## 9. Evidence rules for copy and research

- Every revenue, user, price, or competitor number in the repository has
  a link to its source; anything without one is marked `unverified`.
- No fake engagement, bought followers, automated DMs, or invented
  social proof.
- When citing a non-English source, keep an English summary and the
  link only.

## 10. Review checklist (for Muse before any publish)

- [ ] Positioning sentence present verbatim in every customer-facing piece (AT-DOC-02).
- [ ] No phrase from §3 "Never say" column, in any language (AT-COMP-01).
- [ ] Disclaimer from §6 present (AT-COMP-02).
- [ ] Price, contents, delivery date, refund terms explicit (AT-DOC-01).
- [ ] Sample data labelled synthetic; no real bank layouts (AT-COMP-03).
- [ ] All repository material in English (AT-LANG-01).
- [ ] Every number has a source or is marked `unverified`.
- [ ] Martin has approved publishing, payment, and contact collection.

## 11. Changes to this document

Changes to §2 (never-do list) or §3 (claims) need Martin's approval.
Other sections may be updated by pull request with Muse's review.
