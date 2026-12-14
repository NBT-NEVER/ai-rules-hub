---
name: ieee-response
description: 为 IEEE Transactions 返修（major/minor revision）写逐点回复信、给 Associate Editor 的 cover letter、改动摘要表，并规划标注稿（latexdiff / highlight 宏包 / Word 修订）。用于 返修回复、response letter、rebuttal、审稿意见回复、逐点回复、修改说明、标注稿、latexdiff、cover letter 给编辑、返修截止期。不用于拿到意见前的自我预审（用 ieee-reviewer）、设计补做的实验（用 ieee-experiment）、或纯语言润色（用 ieee-polishing）。
---

# IEEE Transactions 返修回复（response to reviewers）

涉及起草或修改论文文字时，动笔前先读[十篇论文结构性总结与写作参考](../ieee-shared/references/00_十篇论文结构性总结与写作参考.md)和[起草与修改规则](../ieee-shared/references/manuscript-rules.md)。本任务已读可复用。

## 工作流

### 1. 建档：把意见拆成可核对的最小单元

1. 读决定信（decision letter），先抽出 AE 的 meta-review——它是**优先级裁决书**，多条意见冲突时以它为准。
2. 把每位审稿人的意见按编号逐条切分；一条里含两个诉求的（"补实验并解释原因"）拆成 a/b 两条。
3. 给每条一个稳定 ID：`R1-C3`、`R2-C7`、`AE-C1`。后续改动摘要表、标注稿、回复信共用这套 ID。
4. 判定每条的类型：**完全接受 / 部分接受 / 不接受**。拿不准的先标"待定"，不要先写措辞。

### 2. 先做改动，再写回复

回复信是**改动记录**，不是辩论稿。顺序必须是：定位 → 改 → 记录位置 → 写回复。

- 每条意见对应：改了哪一节、哪一页、哪几行；新增了哪张表、哪张图；或"未修改 + 理由 + 补充证据"。
- 页行号以**当轮提交的 PDF** 为准。换版后必须重编页码，不能沿用上一轮的定位。
- 改动落地后再写 Response，避免"信里承诺了但稿里没有"。

### 3. 逐点回复用 R-A-C 三段式

```
R — Reviewer Comment：原文照抄，含编号，不改写、不省略、不选择性摘句
A — Answer/Assessment：第一句就给结论（Accepted / Partially accepted / Not accepted）
C — Change：改在哪（Section IV-B, p.7, lines 12–18），或未改的理由与替代证据
```

- 一条回复 3–8 句。少于 3 句显得敷衍，多于 8 句通常是在辩解。
- 结论必须在第一句出现，AE 只读第一句也能对齐。
- 句型库与完整样例见 [references/response-templates.md](references/response-templates.md)。

### 4. 三类回复的写法

| 类型 | 结构 | 禁止 |
|---|---|---|
| 完全接受 | 结论 → 改了什么 → 位置 → （可选）一句为什么这样改更好 | 辩解、铺垫、"we thank the reviewer for the insightful comment" 连续出现 |
| 部分接受 | 结论（接受了哪部分）→ 改动位置 → 不接受的部分 → 技术理由或范围限定 | 只回应好改的一半，把难的一半略过 |
| 不接受 | 结论 → 技术理由（引证据/引文献/引本文假设）→ 为可核查而补的分析或实验 → 温和措辞 | 情绪、暗示审稿人没读懂、无新证据的重复陈述 |

不接受的模板句：
`We respectfully disagree with this point because <技术理由>. To make our position verifiable, we have added <分析/实验> in <位置>, which shows <数字>.`

### 5. 写 cover letter 给 AE

一页，四段：总体如何回应（1 段）→ 关键改动 3–5 条（列表）→ 新增实验/分析清单（带数字）→ 遗留分歧的声明（若有）。
结构、样例与禁忌见 [references/cover-letter-to-ae.md](references/cover-letter-to-ae.md)。

**顺序**：cover letter 放最前，然后逐 reviewer 回复，最后改动摘要表。AE 的阅读路径就是这个顺序。

### 6. 生成改动摘要表

列：`Reviewer | Comment ID | 改动位置（节/页/行）| 改动类型（新增实验/新增分析/改写/澄清/未改）| 一句话说明`。
模板与版本管理见 [references/revision-tracking.md](references/revision-tracking.md)。

这张表的作用是让 AE 抽查：任意一条意见都能在 10 秒内定位到稿子里的一行。

### 7. 标注稿

三种方式，按目标刊要求选，取舍写在提交说明里：

- **latexdiff**：从源码生成带删除线/下划线的对照 PDF，改动粒度最准；缺点是对多文件工程、`\cite` 与公式改动敏感，需要先能干净编译。
- **highlight 宏包**：人工 `\hl{}` 标出改动，可控、干净；缺点是漏标与多标，且需要作者自己维护。
- **Word 修订模式**：适合 Word 投稿链；缺点是公式与交叉引用在转换中易损。

命令、参数与常见报错处理见 [references/revision-tracking.md](references/revision-tracking.md)。

### 8. 截止期与冲突处理

- 拿到决定信当天就算出截止日，倒排：补实验 → 改稿 → 标注 → 回复信 → 内审 → 提交。
- 需要延期时**在截止前**申请，说明已完成比例、剩余工作、需要多久；措辞见 `references/cover-letter-to-ae.md`。
- 多条意见冲突：以 AE 的 meta-review 为准；若 meta-review 未表态，采纳"成本低且不损害结论"的那条，并在回复信中说明取舍理由。
- 两位审稿人要求相反（一个要删某实验、一个要补同类实验）：不折中删改，向 AE 说明两种诉求并给出你的选择与依据。

## 硬规则

1. **不声称未做的修改。** 没改就写"未修改 + 理由"；写了"we have added"就必须能在稿里指到行。
2. **不遗漏意见。** 每条编号都必须出现一次；合并回复时保留全部原编号（`R1-C3, R1-C4`）。
3. **新增实验必须给数字。** 不允许"additional experiments confirm the effectiveness"这类无数字表述。
4. **每轮只回应本轮意见。** 不借返修重写全文、不引入未在回复中声明的新结果。
5. **禁止把"we will consider in future work"当主要回应。** 只有当意见确实超出本文范围时可用，且必须同时说明"为什么超出范围"与"本文已做的边界声明"。
6. **不奉承、不辩论、不重复原文。** 不写 "We deeply appreciate the reviewer's precious comments"；不把审稿人的话再复述一遍。
7. **不改数字与结论方向。** 补实验后若数字变化，必须同步更新摘要、正文与表格，并在此轮回复中说明变化原因（一致性见 [consistency-sweep.md](../ieee-shared/core/consistency-sweep.md)）。
8. **标注稿与回复信必须同源。** 标注稿里高亮的每一处，摘要表里都要有对应行；反之亦然。

## 输出模板

```
# Response to Reviewers — Manuscript ID <ID>

## A. Letter to the Associate Editor
（1 页，见 references/cover-letter-to-ae.md 骨架）

## B. Response to Reviewer 1

### R1-C1
**Comment**（原文照抄）
> ...

**Response**
Accepted. <一句话结论>
<3–6 句：改了什么、为什么这样改能解决该问题、结果如何。>

**Change**
Section III-B, p.5, lines 18–31; new Table II (p.9); Eq. (12) revised.

### R1-C2
**Comment**
> ...

**Response**
Partially accepted. We agree that ... ; we do not adopt ... because ...
To make this verifiable, we have added ... in Section V-C, which shows ... (± ...).

**Change**
Section V-C, p.11, lines 4–22 (new paragraph + Fig. 7).

## C. Response to Reviewer 2
（同上结构）

## D. Summary of Changes

| Reviewer | Comment ID | Location | Type | One-line note |
|---|---|---|---|---|
| R1 | C1 | Sec. III-B, p.5, l.18–31 | rewrite | clarified the initialization |
| R2 | C5 | Sec. V-C, p.11, l.4–22 | new experiment | <n> seeds, +<a>% ± <b>% |
| R2 | C6 | — | not changed | out of scope; boundary stated in Sec. VI |
```

## references 何时读

| 文件 | 触发条件 |
|---|---|
| [references/response-templates.md](references/response-templates.md) | 每次写具体回复时：三类句型库 + 一封完整样例 |
| [references/cover-letter-to-ae.md](references/cover-letter-to-ae.md) | 写 AE 信、申请延期、报告意见冲突时 |
| [references/revision-tracking.md](references/revision-tracking.md) | 建摘要表、跑 latexdiff、做多轮版本管理时 |
