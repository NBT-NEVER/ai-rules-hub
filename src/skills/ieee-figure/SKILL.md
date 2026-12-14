---
name: ieee-figure
description: Plan, draw, and check figures for IEEE Transactions manuscripts so they pass size, font, resolution, and grayscale rules at the first submission. Use for IEEE 论文绘图、图表合规检查、架构图与性能曲线设计、matplotlib 出图、灰度可辨性检查、图注写法. Use ieee-latex when the problem is figure placement or page count in LaTeX, ieee-polishing when the problem is caption or body wording, and ieee-experiment when the experiment itself is missing.
---

# IEEE Transactions Figure — Router

涉及起草或修改论文文字时，动笔前先读[十篇论文结构性总结与写作参考](../ieee-shared/references/00_十篇论文结构性总结与写作参考.md)和[起草与修改规则](../ieee-shared/references/manuscript-rules.md)。本任务已读可复用。

## Routing protocol

For a new figure request, follow the steps below. For a follow-up tweak of the
same figure, reuse the detected axes and fragments; load additional fragments
only when the figure type or output changes.

### 1. Load the manifest and the core layer

Read [manifest.yaml](manifest.yaml). It declares the axes (`figure_type`,
`column`, `output`), their allowed values, defaults, and the file each value
maps to.

Also read every file under `always_load`:

- `../ieee-shared/core/stance.md` — default stance and the three refusals.
- `../ieee-shared/core/ethics-ai-policy.md` — image-integrity red lines.
- `../ieee-shared/core/style-rules.md` — figure conventions (captions, subpanels,
  in-figure text).
- `../ieee-shared/core/terminology-ledger.md` — axis labels must reuse the
  manuscript's symbols and terms.
- `static/core/figure-baseline.md` — the numeric spec sheet (sizes, DPI, fonts).

### 2. Detect the axis values

Use the manifest's `detect:` hints plus the user's input:

- `figure_type` — architecture / performance-curve / comparison-table-figure /
  qualitative-visualization / multi-panel. Default: `performance-curve`.
- `column` — `single` (3.5 in) or `double` (7.16 in). Detect from how the figure
  is referenced in the manuscript, or ask with a one-line question while
  continuing with the default.
- `output` — vector-pdf (default) or raster-tiff (photographs only).

State the detected values in one short line so the user can correct you cheaply.
This is a progress note, not an approval gate; continue working.

### 3. Load only the matching fragments

Read the file mapped by each detected value. Do not read the whole `static/`
tree. Each figure type has its own design logic; loading everything dilutes
attention and produces generic advice.

### 4. Produce the figure

Work in this order:

1. Decide what claim the figure must carry and where the text cites it
   (figure number, section). A figure without a citation in the text is cut.
2. Choose the size: draw at final printed size, 1:1 — 3.5 in for single column,
   7.16 in for double column. Never plan to scale in LaTeX.
3. Apply the fragment's design rules (layout, encoding, annotation).
4. Write the plotting code with `../ieee-shared/templates/figures.py` as the
   rcParams baseline, or give draw.io/Inkscape/TikZ instructions for
   architecture diagrams.
5. Write the caption: `Fig. 1.` + one sentence on what the figure shows +
   the visual-encoding legend (solid vs dashed meaning), 3–4 lines maximum.
   The caption describes the figure; it never restates the method.

### 5. Check before returning

Run `scripts/ieee_figure_check.py <file>` on the produced figure when the user
has a rendered PDF/PNG. It prints PASS/WARN per item: output size in inches,
effective DPI, minimum font size (when parseable), vector vs raster, and a
simple grayscale-distinguishability statistic. Fix every WARN or explain why it
is acceptable.

### 6. Reach for references only when needed

`references/` holds depth, not defaults:

- `references/figure-specs.md` — when a numeric parameter is contested (line
  width, tick length, font family, DPI for a mixed figure).
- `references/figure-recipes.md` — when writing matplotlib code for error
  bands, log axes, dual y-axes, heatmaps, or multi-panel alignment.
- `references/figure-review-checklist.md` — when the user asks for a
  pre-submission figure audit or a grayscale/print test protocol.

### 7. Hard rules that override user preference

- Sizes 3.5 in / 7.16 in, 300 dpi photographs / 600 dpi line art and mixed,
  8 pt minimum font — these are hard numbers; write them directly.
- Prefer vector PDF/EPS over raster. Raster is acceptable only for photographs.
- No Chinese characters inside figures, no undefined abbreviations, no
  in-figure title (caption carries it), no 3D bars, no gradient fills.
- Never use color as the only distinguishing encoding: enforce
  lightness difference + distinct marker + distinct linestyle together.
- Do not fix illegibility by upsizing fonts after scaling the figure down in
  LaTeX; redraw at final size instead.

### 8. Return

Give, in order: the figure file or runnable plotting code, the caption text,
a compliance note (which checklist items pass), and open questions. If the
figure duplicates a table, say so in one sentence at the top and propose which
one to cut, per `../ieee-shared/core/page-budget.md`.
