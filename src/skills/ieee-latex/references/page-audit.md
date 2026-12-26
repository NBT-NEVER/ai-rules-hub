# 页数审计手册（log 诊断）

每次版面修改后重跑一次：编译全链 → `python ../scripts/page_audit.py main.log --target 12`（target 可选，为你的页数上限）。本手册解释每条输出的含义与修法。

## 1. 总页数与目标差距

- `Output written on main.pdf (14 pages` 是页数唯一权威来源，不要数 PDF 阅读器。
- 差距为正（超页）：按 `../../ieee-shared/core/page-budget.md` 的删除优先级处理，先删弱背景与重复表述。
- 差距为负（富余）：不要为凑页加内容；富余常意味着图太小或结论单薄。

## 2. Overfull \hbox（超过 5 pt 才算问题）

含义：一行文字/公式伸出栏边界，超过 5 pt 在打印稿上肉眼可见。

常见原因与修法：

| 原因 | 修法 |
|---|---|
| 长公式/长 URL 无法断行 | 公式拆行或用 `\allowbreak`；URL 用 `\url{}` |
| 行内公式紧邻标点 | 调整句子，把公式移到句尾 |
| 表格列太宽 | 缩 `\tabcolsep`、去 `@{}` 外的列、改横向 |
| 不可断的长复合词 | 加显式连字符 `hyphenation` 或改写 |
| 两栏平衡问题 | 最后手段 `\.hbadness` 不动，改写句子最稳 |

不要用 `\sloppy` 全局稀释断行标准；局部 `\begin{sloppypar}` 可接受。

## 3. Float too large

含义：浮动体高度超过 `\textheight`，被挤到独立页或丢失。

修法顺序：

1. 回绘图脚本把 `figsize` 改矮（正确解法——保持字号 ≥8 pt）。
2. 临时约束 `height=0.9\textheight,keepaspectratio`，仅用于确认版面可行。
3. 多面板改横排，减少总高。

**不要**在 LaTeX 里 `\includegraphics[height=...]` 硬压矢量图——字号与线宽同步缩水。

## 4. 未定义引用（undefined references / citations）

症状：`LaTeX Warning: Reference ... undefined`、`Citation ... undefined`、正文出现 `[?]`。

处理顺序：

1. 确认跑完 `pdflatex → bibtex → pdflatex → pdflatex` 全链。
2. 查 `.blg`：bibtex 报错（缺字段、`@string` 未定义、重复 key）逐一修复。
3. `Warning: There were undefined references` 在第三遍编译后仍在 → 检查 `\cite{}` 的 key 拼写与 `.bib` 是否一致。

## 5. 定位稀疏页

log 只给文字线索，稀疏页要靠视觉：

1. PDF 导出低分辨率缩略图墙（2–4 页/屏），找半页以上空白的页。
2. 回 log 对照该页附近的浮动体放置信息（`Float too large`、`LaTeX Warning: Float(s) lost`）。
3. 修法见 `float-troubleshooting.md` 故障 1。

## 6. 其他值得扫的 log 行

| log 行 | 含义 | 动作 |
|---|---|---|
| `LaTeX Font Warning: Size substitutions` | 字号被替换（常见 Type3/位图字） | 查该字体嵌入，通常无害但投稿检查会抓 |
| `Float(s) lost` | 浮动体在 parbox/环境内声明 | 把 figure 移出该环境 |
| `Multiply defined labels` | 重复 label | 逐个改名，优先查复制粘贴的段落 |
| `Destination with the same identifier` | hyperref 重复锚点 | 通常由重复 label 引起，同上 |

## 7. 审计通过线

- 0 error；overfull hbox > 5 pt 条目为 0；无 `Float too large`。
- 页数 ≤ 目标；无半页以上空白页（首页与结论后允许少量）。
- 全部引用与交叉引用解析成功。

## 8. 公式编号链接

编译后检查 PDF 中的正文公式引用和公式旁的编号。点击范围须覆盖左右括号、数字和字母后缀，例如完整的 `(15a)`。核对链接目标的页码、栏位和纵向位置，确保跳转后能看到对应公式的首行。多行公式尤其要检查首行是否被截掉。编译日志无法证明点击范围和跳转位置正确。
