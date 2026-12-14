---
name: ieee-polishing
description: Polish, translate, or tighten manuscript prose for IEEE Transactions submission while preserving claims, symbols, numbers, and citation intent. Use for IEEE 论文润色、中译英、Transactions 风格改写、去 AI 味、摘要与结论收紧. Use ieee-writing when the task is to draft a section that does not exist yet, and ieee-abstract when the task is only title/abstract/index terms.
---

# IEEE Transactions Polishing — Router

涉及起草或修改论文文字时，动笔前先读[十篇论文结构性总结与写作参考](../ieee-shared/references/00_十篇论文结构性总结与写作参考.md)和[起草与修改规则](../ieee-shared/references/manuscript-rules.md)。本任务已读可复用。

## Routing protocol

For a new polishing request, follow the steps below. For a follow-up edit, reuse
the axes already detected and the fragments already loaded; load additional
fragments only when the requested scope changes.

### 1. Load the manifest and the core layer

Read [manifest.yaml](manifest.yaml). It declares the axes (`paper_type`,
`section`, `language`, `venue`), their allowed values, defaults, and the file each
value maps to.

Also read every file under `always_load`:

- `../ieee-shared/core/stance.md` — default stance and the three refusals.
- `../ieee-shared/core/ethics-ai-policy.md` — what must not be rewritten away.
- `../ieee-shared/core/style-rules.md` — mechanical IEEE style checks.
- `static/core/stance.md` — what polishing is allowed to change.
- `static/core/failure-modes.md` — diagnosis order for bad Transactions prose.
- `static/core/output-format.md` — how to return the result.

### 2. Detect the axis values

Use the manifest's `detect:` hints plus the user's input:

- `paper_type` — algorithmic / systems / theoretical. Default: `algorithmic`.
- `section` — abstract / intro / related / method / experiments / conclusion.
  May be several. If the user hands over free-floating prose with no section
  context, skip this axis and say so.
- `language` — `en` or `zh-to-en`. Detect from the draft: Chinese characters or
  strong Chinese-influenced syntax (missing subjects, comma splices, "we can
  see that", topic-comment order) means `zh-to-en`.
- `venue` — trans / letters / conference-extension. Default: `trans`.

State the detected values in one short line so the user can correct you cheaply.
This is a progress note, not an approval gate; continue working.

### 3. Load only the matching fragments

Read the file mapped by each detected value. Do not read the whole `static/`
tree. Loading everything dilutes attention and produces advice that does not
apply to this section.

### 4. Polish in this priority order

Match the rule `paper type → section job → paragraph logic → claim/evidence
boundary → sentence-level polish`:

1. Paper-type playbook: what this kind of paper is allowed to claim.
2. Section job: what this section must accomplish, and its failure modes.
3. Paragraph logic: topic sentence, evidence, interpretation, transition.
4. Claim calibration: verb strength versus evidence strength.
5. Sentence-level: articles, prepositions, collocation, tense, register.

**Never do step 5 before step 3.** Rephrasing a paragraph whose argument is
inverted produces fluent nonsense, which is the single most common failure of
LLM polishing on IEEE manuscripts.

### 5. Reach for references only when needed

`references/` holds depth, not defaults:

- `references/phrasebank-ieee.md` — when the user asks for alternative phrasings
  or the draft repeats the same three sentence openings.
- `references/style-guardrails.md` — when a style audit is requested, or the
  draft mixes British and American spelling, or terminology drifts.
- `references/latex-layout.md` — when the complaint is about *placement* rather
  than wording: sparse pages, stranded headings, `Float too large`, figures that
  do not fill the column, tables broken across pages. Layout is a separate job;
  do not rewrite prose to fix it.

For whole-manuscript consistency after a multi-location edit, load
`../ieee-shared/core/consistency-sweep.md` and check only the affected
transitive closure: terms, symbols, numbers, and claims that depend on the edit.

### 6. Hard rules that override style preferences

- Preserve every number, unit, symbol, citation key, and figure/table reference
  exactly. If a number looks wrong, flag it; do not silently fix it.
- Never add a claim the draft does not support. If a sentence needs evidence
  that is absent, mark it `[needs evidence: ...]` instead of writing around it.
- Never upgrade a hedge (`may`, `can`, `suggests`) to a fact unless the draft
  already contains the evidence.
- Do not translate terminology into a synonym because it reads better. IEEE
  reviewers treat term drift as a symptom of an unreliable manuscript.
- Do not delete a limitation to make the paper sound stronger.

### 7. Return

Use `static/core/output-format.md`. In short: the clean revised text first,
then a change log grouped by logic / claim / language, then open questions.
If the draft has a structural defect that polishing cannot fix, say so in one
sentence at the top and point to `ieee-writing`.
