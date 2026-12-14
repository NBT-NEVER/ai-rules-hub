---
name: ieee-citation
description: Format, verify, and quality-check the reference list of an IEEE Transactions manuscript under the numeric citation style - IEEEtran.bst usage, per-type reference formats, journal name abbreviations, DOI verification workflow, and citation-quality audit. Use for IEEE 参考文献格式、BibTeX 排错、文献核验、期刊名缩写、引用质量审计、[?] 与引用编号问题. Use ieee-latex for the surrounding .log and page issues, ieee-reviewer for judging whether the related-work coverage is persuasive.
---

# IEEE Transactions Citation — Workflow

涉及起草或修改论文文字时，动笔前先读[十篇论文结构性总结与写作参考](../ieee-shared/references/00_十篇论文结构性总结与写作参考.md)和[起草与修改规则](../ieee-shared/references/manuscript-rules.md)。本任务已读可复用。

## Workflow steps

### 1. Load the core layer

- `../ieee-shared/core/stance.md` — default stance; the no-fabrication refusal.
- `../ieee-shared/core/ethics-ai-policy.md` — citation-integrity red lines
  (no invented references, no coercive citation, no unread citations).
- `../ieee-shared/core/style-rules.md` §10 — the condensed reference formats.
- `../ieee-shared/core/consistency-sweep.md` §2.6 — orphan entries and
  undefined citations.

### 2. Classify the task

- **Formatting** (entries exist, format is wrong): go to step 3.
- **BibTeX debugging** (`[?]`, missing fields, `IEEEtran.bst` issues): go to
  step 4.
- **Verification** (entries must be checked against reality): go to step 5.
- **Quality audit** (freshness, self-citations, coverage): go to step 6.

### 3. Format per type

Read `references/ieee-reference-formats.md`. Apply the numeric style rules:

- Numbered by first appearance in the text: `[1]`, ranges `[1], [3]–[5]`.
- Authors: initials + surname; more than 6 authors → first author +
  `et al.`【核: threshold wording varies slightly across journals】.
- Journal names use the official IEEE abbreviation, italicized
  (`IEEE Trans. Inf. Forensics Security`). Never abbreviate by guessing —
  check the list or the journal's own site.
- Every type (journal, conference, book, chapter, preprint, standard, patent,
  dataset, webpage, thesis) has a fixed field order; follow the recipes, do
  not improvise.

### 4. Fix BibTeX

Read `references/bibtex-ieeetran.md`. Common fixes: choosing the right entry
type (`@inproceedings` is not `@article`), `month` field syntax, protecting
capitalization in titles, and why `[?]` means the compile chain did not
converge (rerun `pdflatex → bibtex → pdflatex → pdflatex`).

### 5. Verify every entry

Read `references/verification-workflow.md`. For each entry:

1. Resolve the DOI (or search Crossref / the publisher page).
2. Confirm title, authors, year, volume, issue, pages against the landing page.
3. Check for retractions or errata.
4. Mark the status: `verified` / `partially` / `unverifiable` / `retracted`.

**Hard rule:** entries that cannot be verified are flagged and reported, never
 silently completed, never replaced with plausible-looking fabrications.

### 6. Run the quality audit

Report, with numbers and locations:

- Freshness: share of references from the last 3 years.
- Self-citation ratio and whether each self-citation is load-bearing.
- Coverage: key recent works of the target journal from the last 2 years —
  missing them is the fastest way to annoy an editor【核: target list must be
  supplied by the author or gathered from the journal site】.
- "Cited but unread" risk: entries whose claim in the text does not match
  what the source plausibly contains.

### 7. Return

Deliver: the corrected reference list (or `.bib` entries), the per-entry
verification status table, and the quality-audit numbers. Unverifiable and
retracted entries are listed at the top — they block submission, format
issues do not.

## Hard rules

- Never invent a reference, a DOI, a page range, or a year. A missing fact is
  a `[needs verification]` flag, not a guess.
- Do not convert secondary citations into primary ones silently; if the
  author only read a survey, the survey is cited (or the original is retrieved
  and verified).
- Do not pad the list to hit a count; do not add the target journal's papers
  as flattery.
- Numeric style details (et al. threshold, DOI placement) vary slightly across
  journals【核】; state this rather than asserting one variant as universal.
