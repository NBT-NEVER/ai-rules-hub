# IEEEtran 版面与浮动体急救

排版问题不要用改文字解决。以下是 Transactions 稿件最常见的五类版面故障及其处理顺序。

## 诊断流程

1. **编译**：`pdflatex → bibtex → pdflatex → pdflatex`，看 `.log` 里的 `Overfull \hbox` 与 `Float too large`。
2. **渲染**：把 PDF 按 2–4 页拼成 contact sheet（缩略图墙），一次性看全局空白分布。逐页滚动看不出"页面稀疏"。
3. **定位**：记录问题页号、类型（稀疏 / 孤行标题 / 图裂页 / 浮动体堆积）、涉及对象。

## 五类故障

### 1. 页面稀疏（半页空白）

原因：图/表被 `\clearpage` 或浮动体队列顶到下一页，正文没填满。

处理顺序：

```latex
\usepackage{placeins}   % 提供 \FloatBarrier
\FloatBarrier           % 放在节末，阻止浮动体跨节
```

- 调整 `\begin{figure}[!t]` → `[t]` 或 `[!tb]`，让 LaTeX 有更多放置选择。
- 图尺寸略缩 5–10%（`width=0.95\columnwidth`）常能立刻解决。
- 最后手段：`\enlargethispage{\baselineskip}` 只对当前页增加一行，慎用。

### 2. 标题孤行（heading at page bottom）

```latex
\usepackage{needspace}
\needspace{4\baselineskip}
\section{...}
```

或在节前 `\FloatBarrier`。

### 3. 图裂页（figure splits / 图跑到文末）

- 双栏图跨页：确认用 `figure*` 而非 `figure`，并注意 `figure*` 只能出现在页顶。
- 图永远堆在文末：说明浮动体队列已满，逐节插 `\FloatBarrier`。

### 4. Float too large

- 图高超过 `\textheight`。按 `height=0.9\textheight, width=\columnwidth, keepaspectratio` 约束。
- 多面板图应重画成更扁的纵横比（在绘图脚本里改 `figsize`），而不是在 LaTeX 里硬压——硬压会导致字号小于 8 pt。

### 5. 表格跨页

- 短表：`\begin{table}[!t]` + 缩字号 `\footnotesize`。
- 长表：`\begin{table*}` + `\usepackage{longtable}`（注意 longtable 与双栏混排需 `\onecolumn` 或转 `table*`）。
- 三线表用 `booktabs`：`\toprule / \midrule / \bottomrule`，不要 `\hline` 连排。

## 页数超限的处理顺序

1. 先看是否有稀疏页（修版面可能直接省 1 页）。
2. 再按 `../../../ieee-shared/core/page-budget.md` 的删除优先级动内容。
3. 最后才考虑缩小图、合并表。

**不要**用 `\vspace{-2mm}` 批量压行距、不要把 `\baselineskip` 调到模板默认以下——排版阶段会被退回，且违反模板一致性要求。

## 投稿前必查

- [ ] 编译无 error，warning 中 `Overfull \hbox > 5pt` 已处理
- [ ] 所有图 `width` 用 `\columnwidth` 或固定 3.5 in / 7.16 in
- [ ] 图内字号 ≥8 pt（打印 100% 检查）
- [ ] 参考文献用 `IEEEtran.bst`，编号连续
- [ ] 页码与行号（若期刊要求行号，用 `lineno` 或模板自带选项）
