# Bank Reconciliation Tool — Four-AI Task Book (2026-12-20)

**Owner:** Martin
**Commander:** Muse (Chrome/Google account)
Martin makes only the final decisions on publishing and payments. Muse
handles task assignment, acceptance review, conflict resolution, the
ledger, and stop-loss calls.
All four AIs work in the same **GitHub** repository. The repository URL
will be provided or confirmed by Martin (a new repo, e.g.
`reconcile-tool`, separate from the research Skills repo `skill-test`).
Language rules: instructions to **Claude** must be entirely in English;
instructions to **ChatGPT/Codex**, **Gemini**, and **Grok** may be in
Chinese; **all material any AI uploads to the GitHub repository must be
entirely in English**, including the README, tool documentation, docs,
example descriptions, landing-page copy, test notes, commit messages,
and pull-request descriptions. Chinese discussion may stay in chat but
must not be committed to the repository. Proper nouns, code identifiers,
and quoted source text are exceptions; when citing a Chinese post, keep
only an English summary and the link in the repository.

## Objective

### Validate, in 7 days, a bank-reconciliation automation tool for
small-business bookkeepers, accounting firms, and entry-level accountants:
- Publish a free, runnable reconciliation tool (synthetic-data demo);
- Pre-sell the full version at US$19 (¥99 on Chinese channels), with the
  delivery date, contents, and refund terms stated clearly;
- Success line: 10 people leave contact details, or 3 real payments;
- If the line is not met, stop; the work becomes a job-search portfolio
  piece instead of piling on features;
- No tax evasion, no fabricated books or statements, no
  "replace your accountant" claims.

### First-release feature candidates:
1. Exact matching (same amount and date, matched automatically);
2. Fuzzy matching with needs-review flags (same amount, date off by
   1–3 days; similar descriptions);
3. Two-sided difference lists (in bank not in books; in books not in bank);
4. Multi-account / multi-month batch processing;
5. Reconciliation report export (Excel: matched / needs-review /
   differences, plus a summary sheet).

Core positioning, use verbatim in all copy: **Exact matching is done by
deterministic code — no AI guessing with your numbers. AI only explains
the fuzzy items.**

## GitHub collaboration rules

Suggested repository structure:

```
tool/  examples/  docs/  landing/  tests/  research/  launch/
```

Division of labor:
- Claude: `docs/product-spec.md`, `docs/matching-rules.md`,
  `docs/acceptance-tests.md`
- ChatGPT / Codex: repository skeleton, `tool/`, `README.md`,
  `landing/`, `tests/`, installation guide
- Gemini: `research/`, `docs/demo-script.md`, `docs/faq.md`
- Grok: `launch/`, `research/x-signals.md`

Each AI uses its own branch and pull request; never commit directly to
`main`. Branch names in English, e.g. `claude/product-spec`,
`codex/tool-core`, `gemini/market-research`, `grok/x-launch`.
Do not overwrite another AI's files; Muse resolves conflicts, Martin
confirms.
Without Martin's explicit approval: do not publish the repository, do
not connect real payments, do not collect real user data, do not post
publicly.

| AI | Responsibility | Deliverables | Must not |
|---|---|---|---|
| Claude | Product definition, matching rules, English copy quality, financial-compliance boundaries | Feature list (free/paid split), matching-rules spec, final English landing-page copy, acceptance criteria | Write tool code |
| ChatGPT / Codex | The tool itself, repository, install scripts, landing page, tests | Runnable reconciliation tool, README, installation guide, landing page, test records | Change product positioning |
| Gemini | User and competitor research, demo material, bulk organization | Pain-point table, competitor table (QuickBooks/Xero reconciliation gaps), demo script, FAQ | Upload real bank/book data |
| Grok | X market signals, launch copy, live feedback | X demand posts, English launch-post drafts, comment-question list | Fake engagement, auto-DM, exaggerate revenue |
| Muse | Command, acceptance, ledger, stop-loss | Daily conclusions, conflict rulings, final release checklist | Publish or take payments for Martin |

## Instructions for Claude (send as-is, all English)

You are the product owner for a bank-reconciliation automation tool for
small-business bookkeepers, accounting firms, and entry-level accountants.
Owner: Martin. Commander: Muse. All four AI collaborators will work in
the same GitHub repository (URL to be confirmed by Martin).
Language rule: this instruction is in English, and every file, document,
example, commit message, and pull-request description you upload to the
repository must be in English only.

Scope the first release to five features:
1. Exact matching (same amount and date);
2. Fuzzy matching with needs-review flags (same amount, date off by 1–3
   days; similar descriptions);
3. Two-sided difference lists (in bank not in books, in books not in bank);
4. Multi-account / multi-month batch processing;
5. Reconciliation report export (Excel: matched / needs-review /
   differences + summary).

Core positioning, use it verbatim in all copy: exact matching is done by
deterministic code — no AI guessing with your numbers. AI only explains
the fuzzy items.

Deliver in your own branch and open a pull request. Do not overwrite the
other collaborators' files. Do not publish the repository, connect real
payments, or collect real user data.
1. `docs/product-spec.md`: define the user, value proposition, and the
   free vs. paid (US$19) feature split;
2. `docs/matching-rules.md`: exact / fuzzy / needs-review rules, edge
   cases, failure modes;
3. `docs/compliance.md`: boundaries — no tax evasion, no fabricated
   statements, no "replace your accountant" claims;
4. `docs/acceptance-tests.md`: testable acceptance criteria for each
   feature. Quality first; no marketing filler.

## Instructions for ChatGPT / Codex (repo material in English)

You are the engineering lead. Owner: Martin; Commander: Muse.
All four AIs work in the same GitHub repository (URL to be confirmed by
Martin). Language rule: your brief may be in Chinese, but everything you
upload to the repository must be in English — README, installation guide,
landing-page copy, test notes, commit messages, PR descriptions. For
 sources, keep only an English summary and the link.
Use your own branch and PR; never commit to `main`; do not overwrite
other AIs' files.

Turn the existing reconciliation demo into a minimal publishable version:
1. Structure: `tool/`, `examples/`, `docs/`, `landing/`, `tests/`,
   `research/`, `launch/`;
2. The tool: Excel in (date / description / amount) → Excel out
   (matched / needs-review / differences + summary). A stranger must be
   able to run the example within 10 minutes by following the README;
3. `README.md`: what problem it solves, how to install the free version,
   what the paid version (US$19) includes;
4. English installation guide for Windows/macOS, stating the Python
   environment or packaging approach;
5. One-page English landing page: headline, demo section, features,
   US$19 pre-sale section, FAQ, refund terms, contact placeholder.
   Restrained, professional, clear — not a template-farm look;
6. Basic tests: links, file paths, example input/output, mobile display;
7. Do not connect real payments, collect real user data, or publish.

## Instructions for Gemini (repo material in English)

You are the market and demo lead. Owner: Martin; Commander: Muse.
All four AIs work in the same GitHub repository (URL to be confirmed by
Martin). Language rule: your brief may be in Chinese, but everything you
upload must be in English — research tables, demo script, FAQ, commit
messages, PR descriptions. For sources, keep only an English
summary and the link.
Use your own branch and PR; never commit to `main`; do not overwrite
other AIs' files. Never upload or request real bank statements or book
data. Mark any number without evidence as `unverified`.

Research the real demand for bank-reconciliation automation and deliver:
1. `research/user-pain-points.md`: the 10 most painful reconciliation
   scenarios for small-business bookkeepers and accounting firms, ranked
   by frequency, pain, and willingness to pay;
2. `research/competitors.md`: gaps in QuickBooks' and Xero's built-in
   reconciliation, plus standalone tools' pricing, users, and differences;
3. `docs/demo-script.md`: a 60-second demo script — input, tool actions,
   output improvement;
4. `docs/faq.md`: data safety (runs locally / no uploads), whether it
   replaces an accountant, supported bank formats, refunds, updates,
   privacy;
5. `research/risks.md`: the 3 most likely reasons nobody pays.

## Instructions for Grok (repo material in English)

You are the X market-signals and launch lead. Owner: Martin;
Commander: Muse.
All four AIs work in the same GitHub repository (URL to be confirmed by
Martin). Language rule: your brief may be in Chinese, but everything you
upload must be in English — X research summaries, launch-post drafts,
objection replies, commit messages, PR descriptions. For Chinese posts,
keep only an English summary and the link; if alaunch post is
needed, give it to Martin in chat first, do not commit it.
Use your own branch and PR; never commit to `main`; do not overwrite
other AIs' files.
Strictly forbidden: fake engagement, auto-DMs, buying followers,
exaggerating revenue. Report only verifiable signals; revenue and user
numbers must link to the original post or official site.

Research real demand for accounting automation and reconciliation tools
on X and deliver:
1. `research/x-signals.md`: posts from the last 90 days — author, link,
   user pain point, product, price, feedback — especially complaints
   about QuickBooks/Xero reconciliation;
2. `launch/x-posts.md`: 3 English launch posts (Build in Public style),
   core line: "Exact matching by deterministic code — no AI guessing
   with your numbers";
3. `launch/objections.md`: the 10 most likely comment objections with
   English reply drafts;
4. Separate posts that actually brought inquiries or payments from
   posts that only drew onlookers.

## 7-day schedule

- Day 1: Test distribution first. Martin posts the existing demo (copy
  and images ready); Grok delivers X signals, Gemini the competitor
  table. Proceed to Day 2 only if ≥3 people ask about price or usage;
  if 0, change the angle and post once more.
- Day 2: Claude finalizes the feature list and matching rules; Codex
  organizes the tool and repository skeleton.
- Day 3: Full demo on synthetic data; Muse reviews item by item.
- Day 4: Martin confirms price, refund terms, contact method, and
  publishing accounts; nothing is published or sold before that.
- Day 5: Publish the free tool and the pre-sale page; real demo only.
- Day 6: Collect questions, fix installation and docs; no new features.
- Day 7: Judge by 10 contact sign-ups or 3 real payments — continue or
  stop. If stopping, package the work as a job-search portfolio piece.

## Acceptance criteria

- All repository material in English; Claude's instructions in English;
- Demo input/output is real (synthetic data), never mock results passed
  off as real;
- A stranger can install the free tool from the instructions and run
  the example;
- Paid-version contents, delivery date, and refund terms are explicit;
- No "replace your accountant" claims; no tax evasion, fabricated books,
  or forged statements;
- Every revenue, user, and competitor number has a source;
- The paper and the job search are not crowded out: ≤1 hour per day.
