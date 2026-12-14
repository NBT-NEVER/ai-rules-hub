---
name: ieee-reviewer
description: 在投稿前用 IEEE Transactions 审稿人视角把稿件过一遍，产出三份互盲审稿报告（方法严谨性 / 实验可复现性 / 写作与文献）与五维评分，并预测结论档位（Accept / Minor / Major / Reject）。用于 审稿人视角、模拟审稿、投稿前自审、预审、三份审稿意见、会不会被拒、Major 还是 Reject、reviewer report、预演审稿意见。不用于写返修回复（用 ieee-response）、设计补做的实验（用 ieee-experiment）、格式与合规检查（用 ieee-submission）。
---

# IEEE Transactions 审稿人预演（pre-submission review）

涉及起草或修改论文文字时，动笔前先读[十篇论文结构性总结与写作参考](../ieee-shared/references/00_十篇论文结构性总结与写作参考.md)和[起草与修改规则](../ieee-shared/references/manuscript-rules.md)。本任务已读可复用。

## 工作流

### 1. 建档

先读共享层：[stance.md](../ieee-shared/core/stance.md)（对稿不对人）、
[section-jobs.md](../ieee-shared/core/section-jobs.md)（每节该干什么）、
[style-rules.md](../ieee-shared/core/style-rules.md)（可机械检查的体例）。

建立一张稿件档案，缺一项就在报告开头声明"该维度未评"：

- `paper_type`：algorithmic / systems / theoretical / empirical-ml / survey。
- 章节地图：节号、标题、起止页；标出哪一节承载哪条贡献。
- 规模：页数、图数、表数、公式数、参考文献条数。
- 目标刊与稿件类型（Regular / Correspondence / Letter）。
- 是否会议版扩展（关系到 Originality 维度）。
- 已给出的复现信息：数据、代码、超参、种子。

若只拿到摘要或单章，明确写"本次仅局部审，证据链判断不可用"。

### 2. 三份报告互盲隔离

三份报告**分别独立完成**，先写完 Reviewer 1 并落盘，再开 Reviewer 2，最后 Reviewer 3。

- 禁止出现"如 Reviewer 1 所述""与 R2 一致""我们三位都认为"。
- 禁止在 R2 / R3 里引用 R1 已提出的证据或编号。
- 允许三份报告对同一处给出**不同甚至相反**的判断——这正是互盲的目的：合并时才暴露"哪条意见只有一个人能看出来"。
- 合并阶段另开一节"交叉验证"，不修改三份原始报告。

### 3. Reviewer 1：方法与理论严谨性

按 [references/review-form.md](references/review-form.md) 的 R1 检查项逐条过：

- 假设是否显式声明，是否强于所引场景。
- 问题定义（优化目标 / 学习目标）与后文方法是否对齐。
- 推导是否可查：每个关键不等式有无出处，跳步在哪一页哪一行。
- 算法类：复杂度分析是否给最坏情形，是否与实测同阶；收敛性/最优性说的是哪一种。
- 系统类：System Model 与 Problem Formulation 是否分节，符号表是否统一。
- 机制解释是否被伪代码替代——读者能否回答"为什么要这个模块"。

### 4. Reviewer 2：实验与可复现性

读 [../ieee-experiment/references/experiment-design.md](../ieee-experiment/references/experiment-design.md)
的检查项，逐条判定：

- baseline：数量、年份、是否同划分同预算调参、调参空间是否披露。
- 数据：公开 benchmark 还是自造；自造数据的获取方式。
- 重复：次数、mean ± std、std 是跨种子还是跨折。
- 显著性：是否做了检验、检验是否配对、是否多重比较校正。
- 消融：每条消融是否对应一个机制假设，还是只删整块。
- 敏感性、开销、失败案例三项是否缺席。
- 复现粒度：环境、版本、超参、种子、脚本能否支撑第三人重跑。

### 5. Reviewer 3：写作、呈现与文献

- 贡献列表每条能否定位到章节/图/表（三向映射）。
- 摘要与结论的声称强度是否与实验覆盖一致（抓 always / never / first / significantly）。
- 图 1 是否为自绘架构图；图注表注体例；图内字号与灰度可读性。
- 符号与术语漂移，按 [consistency-sweep.md](../ieee-shared/core/consistency-sweep.md) 的五类漂移扫。
- 文献：近两年同刊/同领域是否覆盖；有无只引自己；有无把综述当原始出处。
- 语言：不影响判断的语法问题只在 Detailed comments 里归并成一条，不逐句列。

### 6. 五维评分

按 [references/review-form.md](references/review-form.md) 的五维表（Scope & relevance / Originality & significance /
Technical soundness / Presentation / References）各给 1–5 分，**每维必须附一句给分理由与一条减分证据**。
分档定义对齐表内判据，不允许出现"3 分但说不出缺什么"。

### 7. 合并与排序

三份报告写完后才合并，输出：

- 风险排序表：按"被拒概率 × 修复成本"排序，不按出现顺序。
- 档位预测：给出最可能的档位与第二可能档位，并说明分界点在哪一条证据上。
- 最小修复集：分为「不补实验就能做完」与「必须补实验才能救」两栏。
- 交叉验证：三条以上报告共同指出的问题优先；只有一份报告指出的，标注"单一审稿人视角，可能不被采纳"。

### 8. 复核

作者改动后，只重跑受影响维度（改了实验 → 只重跑 R2 与 Soundness 分），并核对是否引入新的数值/声称漂移。

## 硬规则

1. **不虚构文献。** 漏引只能来自你确实知道存在的工作；写成 `[需作者核实] 近两年该刊是否有 …… 方向的工作`，不得编造标题、作者、年份、卷期页。
2. **批评必须可执行。** 每条 weakness 三段式：问题（位置）→ 为什么是问题（影响哪条结论）→ 如何验证（补哪个实验/查哪一行/给哪个数字）。
3. **禁止无定位的差评。** "实验不充分""写作较差""创新不足"单独出现即视为无效意见，必须落到节号、图号、表号或页行。
4. **严重度必须排序。** 按「会使结论不成立 → 会使结论不可信 → 影响可读性」三级排列，不按章节顺序排。
5. **档位与证据一致。** 给 Reject 就不能只列拼写与图注问题；给 Minor 就不能藏着一条证据链断裂。
6. **不评人。** 不写"作者显然不懂""非英语母语写作"；只写稿件里可指认的现象。
7. **不替作者写。** 报告里不给改写后的段落，只给"应当出现什么信息"。
8. **不假装确定。** 你的判断是"审稿人可能怎么想"，不是"审稿人一定这么想"；不确定处标 `[推测]`。

## 输出模板

```
## Reviewer 1 — 方法与理论严谨性

### Summary
（3–5 句，复述问题、方法、关键结论。必须出现至少一个只在本稿成立的细节，
证明读懂了，而不是改写摘要。）

### Strengths
1. （具体到节/图/表：Section III-B 的 … 在 … 条件下确实解决了 …）
2. （2–3 条，不给空泛赞美）

### Weaknesses（按严重度排序）
W1. [致命] 位置：Section IV-A, p.6, (14) 之后
     问题：…
     为什么是问题：这条支撑 Contribution 2，缺口使 … 无法排除
     如何验证：给出 … 的对照实验 / 补 … 的推导步骤
W2. [重要] …
W3. [次要] …

### Detailed comments
1. p.2, line 31: "…" → 建议补充 …（不代写）
2. Fig. 3: 纵轴 … 与正文 (7) 的符号不一致
…

### References
- [需作者核实] 近两年是否有将 … 用于 … 的工作；若有，Contribution 1 的表述需收窄。
- （已确认的漏引才写具体条目；不确定一律标"需作者核实"）

### Recommendation
Major Revision
理由链：机制有新意（Section III）→ 但证据链在 … 处断裂（W1）→ 该缺口可在现有框架内补做 → 不是 Reject。

---
## 汇总（互盲结束后）

| # | 问题 | 提出者 | 严重度 | 被拒概率影响 | 修复成本 | 类型 |
|---|---|---|---|---|---|---|
| 1 | … | R1, R2 | 致命 | 高 | 补 1 组实验 | 必须补实验 |

档位预测：Major（70%）/ Reject（20%）/ Minor（10%）
分界点：W1 是否能在一个返修周期内补上。

最小修复集
A. 不补实验：…
B. 必须补实验：…
```

## references 何时读

| 文件 | 触发条件 |
|---|---|
| [references/review-form.md](references/review-form.md) | 每次都要读：五维评分表、档位定义、报告骨架 |
| [references/rejection-reasons.md](references/rejection-reasons.md) | 需要判断"这稿会不会被拒"、或按 paper_type 找该稿的高危项时 |
| [references/review-language.md](references/review-language.md) | 写具体意见句、或用户要求"像真审稿人那样写"时 |
