# 改动追踪：摘要表、标注稿、版本管理

返修期最容易崩的不是写作，是**对不上号**：回复信说改了 p.7，稿子重编后变成 p.8；表 IV 改成表 V，摘要表没跟着改。以下是把这件事变成机械流程的做法。

## 1. 改动摘要表（提交必备）

| Reviewer | Comment ID | 位置（节 / 页 / 行） | 类型 | 一句话说明 |
|---|---|---|---|---|
| AE | C1 | Abstract, p.1, l.14–18 | 声称收窄 | 去掉 "always"，限定到 <条件> |
| R1 | C2 | Sec. III-B, p.5, l.18–31 | 改写 | 补初始化说明与伪代码第 3 行 |
| R1 | C5 | Sec. V-C, p.11, l.4–22 | 新增实验 | 5 seeds，Δ = <a>% ± <b>% |
| R2 | C1 | Table III, p.9; App. B, p.15 | 重算 | baseline 同预算重跑，排序不变 |
| R2 | C6 | — | 未修改 | 超出本文假设范围，见 Sec. VI 边界声明 |

规则：

- 行数与意见条数**相等**，一条不漏；合并回复的写成 `R1-C3, R1-C4` 但保留原编号。
- 「类型」只用六个值：`新增实验 / 新增分析 / 改写 / 澄清 / 重算 / 未修改`，便于 AE 扫读。
- 位置以**本轮 PDF** 为准；改动后重新编译再回填，不要先填后改。
- 表放回复信末尾，同时在 cover letter 里指向它。
- 需要 LaTeX 版时用 `booktabs` 的 `tabular{@{}llll@{}}` 转写，四列同名，不加竖线。

## 2. latexdiff

```bash
# 基础：旧稿 → 新稿，输出对照 PDF 源
latexdiff v1/main.tex v2/main.tex > diff.tex
# 常用组合：下划线标注 + 粗略公式标注（公式内部不逐字符标）
latexdiff --type=UNDERLINE --math-markup=coarse v1/main.tex v2/main.tex > diff.tex
# 多文件工程：把 \input 展开后再比
latexdiff --flatten v1/main.tex v2/main.tex > diff.tex
# 图片不参与标注（避免生成占位图导致编译失败）
latexdiff --graphics-markup=none v1/main.tex v2/main.tex > diff.tex
# 与 git 结合：直接对比两个提交
latexdiff-vc --git -r <old-commit> -r <new-commit> main.tex
```

编译：`pdflatex diff → bibtex diff → pdflatex diff → pdflatex diff`。

**已知坑与处理**

| 现象 | 原因 | 处理 |
|---|---|---|
| `Undefined control sequence` 指向自定义宏 | latexdiff 不认新宏 | `--append-safecmd="mycmd"` 追加，或把该宏改成标准命令 |
| 参考文献全变红/全变蓝 | `.bbl` 差异被整体标记 | 两次提交用同一个 `.bbl`，只比正文 |
| 图片处出现灰框 | 图形被当作改动对象 | `--graphics-markup=none` |
| 编译后包冲突 | 新旧稿宏包不同 | 以新稿导言区为准，手工合并 |
| 改动太多、整页花 | 同时改了结构与文字 | 拆成两轮提交，或改用 highlight 手工标 |

取舍：latexdiff 的改动粒度最可信（AE 认这个），但对工程结构敏感；源码不能干净编译时不要硬上。

## 3. highlight 宏包（手工标注）

```latex
\usepackage{xcolor}
\usepackage{soul}
\newcommand{\rev}[1]{\textcolor{blue}{#1}}      % 新增
\newcommand{\del}[1]{\textcolor{red}{\st{#1}}}  % 删除（仅用于说明，正式稿应真删）
```

- 只标**实质性改动**：新增句子、改动的数字、重写的段落。标点与拼写修正不标，进摘要表。
- 颜色只用一种（蓝色）标新增，避免彩色满页；灰度打印后仍要能看出差异。
- 提交前跑一次"反向检查"：搜 `\rev{` 的处数，与摘要表条数对照。

## 4. Word 修订模式

- 打开"修订"，全程不关；交稿前用"显示标记：所有标记"导出 PDF。
- 公式与交叉引用在 `.docx → PDF` 时最易错位，导出后必须逐页比对公式编号。
- 若期刊要求 LaTeX 源文件，Word 修订只能作为辅助说明，不能替代标注稿。

## 5. 版本与命名

```
paper/
  v1_submitted/      # 首次投稿快照：PDF + 源文件 + cover letter
  v2_revision1/      # 本轮工作区
  v2_submitted/      # 提交快照（冻结，不再改）
  reviews/           # 决定信 + 各审稿人意见原文（不改写）
```

- 每次提交打一次 git tag（`v2-submitted`），并把提交用 PDF 一并归档——期刊系统里的版本必须可回溯。
- 意见原文单独存一份纯文本，回复信里的 `Comment` 段从这里复制，避免二次转述。
- 冻结规则：`*_submitted/` 目录只读。发现错字也开新版本，不改历史。

## 6. 多轮返修

- 第二轮回复要**引用第一轮的承诺**："As stated in our response to R1-C3 in the previous round, …"，让 AE 看到连续性。
- 上一轮"未修改"的条目，若本轮审稿人再次提出，必须给新证据或明确接受，不能重复同一段理由。
- 每轮结束更新同一张摘要表，加一列 `Round`，不要每轮新建表——AE 需要看到累积视图。
