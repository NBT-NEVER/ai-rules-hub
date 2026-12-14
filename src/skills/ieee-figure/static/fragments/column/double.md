# 通栏图（7.16 in）

## 规格

- 宽 7.16 in（181.9 mm），按终稿尺寸 1:1 绘制。
- 典型高度 2.0–3.5 in；超过 `\textheight` 会触发 `Float too large`，修法见 `../../../../ieee-latex/references/float-troubleshooting.md`。
- LaTeX 必须用 `figure*`（或 `table*`），**只能出现在页顶**，且 LaTeX 会把它推迟到下一页顶部——引用页与出现页可能错开一页，属正常现象。

## 设计取舍

- 面积是单栏的 2 倍，优先给：多面板敏感性分析、宽架构流水线、需要共享图例的对比组。
- 字号仍按终稿 8 pt；通栏下 8 pt 视觉上比单栏更小，标注密度可以更高但不要小于 8 pt。
- 通栏图成本约 0.4–0.6 页（`../../../../ieee-shared/core/page-budget.md`），放之前确认它值得这个预算。

## 放置策略

- 源码位置尽量靠近首次引用处，减少浮动距离。
- 若通栏图堆积在文末，逐节加 `\FloatBarrier`（`placeins` 包）。
