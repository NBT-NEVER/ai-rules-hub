---
name: ieee-submission
description: 投稿前对 IEEE Transactions 稿件做四组合规检查（稿件本体 / 伦理与合规 / 投稿材料 / 系统操作），逐项判定 PASS / FAIL / N/A，输出投稿就绪度总表、阻塞项与建议项，避免 desk reject。用于 投稿前检查、submission checklist、能不能投、desk reject、被拒稿风险、cover letter、推荐审稿人、PDF eXpress、ORCID、查重、AI 使用声明、补充材料。不用于判断技术贡献是否够（用 ieee-reviewer）、设计实验（用 ieee-experiment）、写返修回复（用 ieee-response）。
---

# IEEE Transactions 投稿前合规检查

涉及起草或修改论文文字时，动笔前先读[十篇论文结构性总结与写作参考](../ieee-shared/references/00_十篇论文结构性总结与写作参考.md)和[起草与修改规则](../ieee-shared/references/manuscript-rules.md)。本任务已读可复用。

## 工作流

### 1. 先定三件事，否则检查无意义

1. **目标刊**：具体到刊名，不接受"某个 Transactions"。页数、字数、材料要求、是否接受补充材料都随刊变化。
2. **稿件类型**：Regular / Correspondence / Letter / 会议版扩展。篇幅上限与审稿轮次不同【核】。
3. **投稿系统**：IEEE Author Portal 或 ScholarOne【核：以该刊投稿页当前跳转为准】，决定最后一组检查项。

把这三项写在产出开头。任何一项缺失，相关检查项判 `N/A（待定）`，不猜。

### 2. 第一组：稿件本体

按 [references/submission-checklist.md](references/submission-checklist.md) 的 A 组逐项过：

- **页数**：对照目标刊当期 Author Guide 的篇幅条款【核】。本技能不替你断言上限，只给核对动作：打开 Author Guide → 找 "Length" / "Page charges" → 记录触发计费的页数与硬上限 → 与实际编译页数比对。
- **模板**：`IEEEtran.cls` 版本、`\documentclass[journal]`、是否误用会议模板、是否改动模板间距。
- **摘要**：词数、单段、无引用无公式；Index Terms 是否取自 IEEE Taxonomy、是否字母序、是否 5–8 个。
- **图**：源文件是否齐（矢量优先）、图内字号是否 ≥8 pt、是否有中文、灰度是否可辨。
- **表**：三线表、表注在上、编号连续。
- **参考文献**：格式、编号连续、无 `[?]`、无孤儿条目、DOI 是否补全。
- **作者与脚注区**：姓名/单位/邮箱/ORCID、收稿日期占位、基金、通讯作者标注。
- **LaTeX 编译**：`pdflatex → bibtex → pdflatex → pdflatex` 无 error，`Overfull \hbox` 已处理。

体例细则查 [style-rules.md](../ieee-shared/core/style-rules.md)；页数分配查 [page-budget.md](../ieee-shared/core/page-budget.md)。

### 3. 第二组：合规与伦理

按 [ethics-ai-policy.md](../ieee-shared/core/ethics-ai-policy.md) 逐条对：

- **查重**：Crossref Similarity Check 报告是否已看；逐段确认高相似段落的来源（自己的会议版、方法描述、通用背景）。
- **AI 使用声明**：若使用 AI 生成文本，致谢中是否声明；AI 不得列为作者。
- **会议版披露**：是否引用会议版、是否在引言或脚注披露、新增内容是否有实质说明。
- **利益冲突**：基金、企业合作、专利、编委身份。
- **数据与代码可得性**：声明是否存在，不能公开时是否说明原因与获取条件【核：是否强制按刊】。
- **伦理审批**：涉及人体/动物数据时的审批号与知情同意表述。
- **图像完整性**：是否选择性裁剪、局部增强、拼接不同条件；定量图是否给误差来源。

### 4. 第三组：投稿材料

- **cover letter**：一页，说清贡献与为什么适合本刊，不重复摘要。结构见 [references/materials-pack.md](references/materials-pack.md)。
- **推荐/回避审稿人**：部分刊要求【核】。推荐人须非同机构、非近三年合作者、非亲属；回避需给一句技术理由，不写"利益冲突"了事。
- **highlight / graphical abstract**：部分刊要求【核】。有尺寸与格式约束，按当期模板做。
- **补充材料**：是否被接受、是否需单独上传、是否在正文引用。
- **版权表 / eCopyright**：通常录用后签署，部分刊投稿时即需【核】。

### 5. 第四组：系统操作

- 账号与 ORCID 关联（通讯作者通常必须关联）。
- 文件命名与格式：主文件、图源、补充材料分开；PDF 是否为系统生成的审稿版。
- **PDF eXpress**：上传转换并取回通过回执；字体嵌入错误是最常见失败原因。
- 作者顺序与通讯作者：全体作者确认，顺序一经提交修改成本高。
- 元数据：标题、摘要、关键词在系统表单里与 PDF 一致（系统里常需单独填一遍）。

### 6. desk reject 六大触发点自检

逐条读 [references/desk-reject.md](references/desk-reject.md)：主题偏离、增量不足、只在自造数据上验证、baseline 未调参、格式严重不合规、与已发表工作重叠未披露。

前四条属内容判断，本技能只给自检问句与指向（技术判断交 `ieee-reviewer`），后两条是本技能的直接责任范围。

### 7. 判定与排序

每个检查项只允许三种状态：`PASS` / `FAIL` / `N/A`。`FAIL` 必须附带修法（改哪个文件、哪一节、哪一行）。

最后分两栏：

- **阻塞项（Blocker）**：不修就不能投——会被系统拒绝、被编辑退回、或构成合规风险。
- **建议项（Advisory）**：可以投，但审稿人大概率会提——写清"会被谁以什么理由提"。

### 8. 终检

提交前 30 分钟再跑一遍只读检查：页数、`[?]`、作者顺序、PDF 与系统元数据一致性、附件是否全部上传成功。这一步不做内容判断，只做机械核对。

## 硬规则

1. **不断言页数/字数/费用上限。** 一律写成"目标刊当期 Author Guide 的 X 条款规定为【核】"，并给出核对动作；凭记忆说"最多 8 页"是错误来源。
2. **不替作者确认。** 作者顺序、通讯作者、版权归属、伦理审批，只能由作者确认；本技能只检查"是否已确认"。
3. **不生成假信息。** 不编 ORCID、基金号、伦理审批号、审稿人邮箱、DOI。
4. **不判断查重百分比是否安全。** 只给"哪几段相似、来源可能是什么、改写方向是什么"；阈值由期刊与编辑判断【核】。
5. **不把内容问题伪装成格式问题。** 增量不足不是格式能修的，必须显式归入 desk reject 风险并说明。
6. **每个 FAIL 必须有修法。** 只说"不符合要求"等于没检查。
7. **区分"刊方要求"与"本仓库惯例"。** 前者标【核】并给核对路径，后者标【软】。

## 输出模板

```
# 投稿就绪度报告 — <刊名> / <稿件类型>

结论：<可投 | 修 N 项后可投 | 不建议投（内容层风险）>
阻塞项 N 项，建议项 M 项。检查时间 <日期>，依据 <Author Guide 版本/日期>。

## 总表

| 组 | 项 | 状态 | 依据 | 修法 / 位置 |
|---|---|---|---|---|
| A 稿件本体 | 页数 ≤ 上限【核】 | PASS | 编译 11 页；Guide "Length" 条款 | — |
| A | Index Terms 字母序 | FAIL | p.1 第 3–9 词 | 调整为 a, b, c…；见 style-rules §3 |
| B 合规 | AI 使用声明 | FAIL | 致谢缺失 | 若使用过 AI，补一句声明；未使用则标 N/A |
| C 材料 | cover letter | FAIL | 未准备 | 按 materials-pack §2 生成 |
| D 系统 | PDF eXpress | N/A | 尚未上传 | 提交时执行，取回通过回执 |

## 阻塞项（必须修）
1. [A-07] Index Terms 未按字母序 → 改法：…（预计 5 分钟）
2. [B-03] 会议版未披露 → 改法：引言末段加一句 + 参考文献补会议版

## 建议项（可投，但会被提）
1. [A-12] 图 3 图内字号约 7 pt → 重画为 8 pt；审稿人常以此质疑可读性
2. [C-04] 未推荐审稿人 → 该刊为可选项，但推荐 3 位同领域非合作者可缩短分派时间

## 需作者确认（本技能不代答）
- 作者顺序：<列出>，是否全体同意？
- 通讯作者：<姓名>，ORCID 是否已关联？
```

## references 何时读

| 文件 | 触发条件 |
|---|---|
| [references/submission-checklist.md](references/submission-checklist.md) | 每次检查都读：四组完整清单，可直接打印勾选 |
| [references/desk-reject.md](references/desk-reject.md) | 判断"会不会被编辑直接退回"、或稿件有明显内容层风险时 |
| [references/materials-pack.md](references/materials-pack.md) | 准备 cover letter、推荐审稿人、highlight、补充材料时 |
