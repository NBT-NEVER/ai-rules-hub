---
name: ieee-latex
description: Build, audit, and repair the LaTeX layout of an IEEE Transactions manuscript - IEEEtran usage, page-count audit, float rescue, booktabs tables, algorithm and theorem environments, and submission file lists. Use for IEEE LaTeX 排版、页数超限、图片乱跑、浮动体修复、表格三线表、算法伪代码、公式编号链接核查与修复、overfull 修复. Use ieee-figure when the figure content itself must change (size, fonts, encoding), ieee-polishing when text compression is the lever, and ieee-writing when a section must be rewritten.
---

# IEEE Transactions LaTeX — Workflow

涉及起草或修改论文文字时，动笔前先读[十篇论文结构性总结与写作参考](../ieee-shared/references/00_十篇论文结构性总结与写作参考.md)和[起草与修改规则](../ieee-shared/references/manuscript-rules.md)。本任务已读可复用。

## Workflow steps

### 1. Load the core layer

Read these shared files before touching any source:

- `../ieee-shared/core/stance.md` — default stance and the three refusals.
- `../ieee-shared/core/page-budget.md` — page arithmetic and deletion priorities.
- `../ieee-shared/core/style-rules.md` — captions, cross-references, heading levels.
- `../ieee-shared/templates/main.tex` — the skeleton all edits must stay inside.

### 2. Confirm the template basis

- Class: `\documentclass[journal]{IEEEtran}`; add `compsoc` only for Computer
  Society venues【核: confirm on the journal's author guide】.
- Compile chain: `pdflatex → bibtex → pdflatex → pdflatex`, bibliography style
  `IEEEtran.bst`.
- Do not add packages beyond need; extra packages break the class. Check any
  new package against the skeleton's comment rules.

### 3. Compile and audit

1. Run the full compile chain and open the `.log`.
2. Run `scripts/page_audit.py main.log` (pass the PDF page count if the script
   cannot parse it). It reports total pages, `Overfull \hbox` above 5 pt,
   `Float too large` warnings, undefined references, and the gap to a stated
   page target with a fix-suggestion mapping.
3. Triage in this order: undefined references → `Float too large` → overfull
   boxes → page count → sparse pages. Undefined references mean the bibtex
   loop did not converge; rerun the chain before diagnosing anything else.

### 4. Fix floats before touching text

Layout problems are not solved by deleting sentences. Apply, in order:
placement options (`[!t]`, `[!tb]`), `\FloatBarrier` from `placeins` at section
ends, `needspace` for stranded headings, and `figure*` for double-column
figures (page top only). For `Float too large`, the correct fix is to redraw
the figure smaller in its plotting script (`figsize`), never to squeeze it in
LaTeX — squeezing pushes in-figure fonts below 8 pt. Details:
`references/float-troubleshooting.md`.

### 5. Fix tables, algorithms, theorems

- Tables: `booktabs` three-line style, `TABLE I` caption above, `@{}`
  column padding trim, decimal alignment via `siunitx` `S` columns,
  double-column tables in `table*`. Recipes: `references/ieeetran-recipes.md`.
- Algorithms: `algorithm` + `algpseudocode`, line numbers, explicit
  Input/Output lines, complexity note at the end.
- Theorems: `amsthm` with `\newtheorem{theorem}{Theorem}`; end proofs with
  `\qed`.

### 6. Close the page gap

If pages exceed the target, apply `../ieee-shared/core/page-budget.md`
deletion priorities: weak background first, duplicated statements second,
mergeable figures third. Never compress with `\vspace`, negative
`\baselineskip`, or sub-8 pt fonts — the production stage rejects these.

### 7. Verify and hand over

For equation numbers and cross-references, apply [the PDF link checks in §8](references/page-audit.md).

Recompile the full chain, rerun `scripts/page_audit.py`, and confirm zero
errors and no overfull boxes above 5 pt. Deliver the submission file list:
`.tex` + `.bib` + figure sources (PDF/EPS) + a note of the IEEEtran class
version used【核: some journals pin a specific class version】.

## Hard rules

- Never fabricate page limits; numbers like "8 pages" are per-journal and
  per-year【核】. Ask for the target or check the current author guide.
- Do not modify `IEEEtran.cls` or hand-edit the `.bbl`.
- In-figure fonts must stay ≥ 8 pt after any layout change; if a fix would
  shrink them, the fix is wrong.
- Keep `\thanks` block order: received date / funding / corresponding author,
  affiliation and e-mail, DOI. Keep `\markboth` running heads present.
- Do not remove limitations or merge Experiments+Conclusion to save space.
