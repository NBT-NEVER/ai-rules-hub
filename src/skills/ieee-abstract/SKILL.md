---
name: ieee-abstract
description: 生成或重写 IEEE Transactions 的标题、摘要与 Index Terms 三件套：标题走机制优先，摘要走四拍结构并带量化结果，索引词从 IEEE Taxonomy 取词并按字母序排列，最后做摘要与结论的强度一致性检查。用于"写摘要""摘要太长压到 200 词""起个标题""选关键词/Index Terms""摘要和结论说法不一致""审稿人说摘要像引言压缩版"等请求。章节草稿尚不存在时先用 ieee-writing；已有全文只改语言与声称强度时用 ieee-polishing；选刊与改投用 ieee-journal-match。
---

# 标题 · 摘要 · Index Terms — 路由

涉及起草或修改论文文字时，动笔前先读[十篇论文结构性总结与写作参考](../ieee-shared/references/00_十篇论文结构性总结与写作参考.md)和[起草与修改规则](../ieee-shared/references/manuscript-rules.md)。本任务已读可复用。

这三件套是编辑决定是否送审的唯一依据，也是读者决定是否继续读的唯一依据。它们不是正文的压缩，而是正文的**索引**：只放能被正文兑现的机制与数字。

## 1. 读共享层

- [../ieee-shared/core/stance.md](../ieee-shared/core/stance.md) — 三条不做，尤其"不为好看而升高声称"；摘要是最容易升声称的地方。
- [../ieee-shared/core/style-rules.md](../ieee-shared/core/style-rules.md) — 第 1–3 节即标题、摘要、Index Terms 的机械规则，逐条对照。
- [../ieee-shared/core/section-jobs.md](../ieee-shared/core/section-jobs.md) — 摘要的职责与失败模式（写成引言压缩版、只有方法没有数字）。
- [../ieee-shared/core/ethics-ai-policy.md](../ieee-shared/core/ethics-ai-policy.md) — 不得代写证据、不得生成不存在的数字。

## 2. 采集输入

按此顺序取，缺哪项就问哪项，不要先索要全文：

1. **贡献列表**（3–4 条）与它们的定位（定理号、表号、图号）。
2. **关键数字**：主结果表里最强的一组对比，含 baseline 名称、数据集、指标、提升幅度、方差或显著性。数字必须来自作者的实验记录。
3. **机制一句话**：本文靠什么机制达成，而不是"提出了一个框架"。
4. **失效条件**：现有方法在什么条件下失效，这是摘要第一拍的原料。
5. **目标刊**与现有摘要/结论全文；刊名决定篇幅与范畴词【核】。
6. **缩写清单**：哪些缩写是领域公认（MIMO、CSI、RIS），哪些必须在摘要内展开。

只有摘要没有全文时，产出会退化为"改写"而非"重写"：在输出开头说明这一点。

## 3. 标题

规则：

- 8–15 词【软，超 18 词几乎必被要求精简】。
- 标题式大写：实词首字母大写，冒号后首词大写，冠词、并列连词、短介词小写。
- 不用公式、不用未定义缩写（领域公认除外）、不用 `Study of` / `Research on` / `Towards` 这类空壳开头。
- **机制优先于领域**：读者从标题要能判断"你怎么做"，而不只是"你在哪个领域"。
- 冒号结构只在需要"机制 + 场景"两段时用，冒号前后都要有信息，不能前半是领域、后半是重复。

四种可用骨架，各给一个匿名示例：

```
<机制> for <问题> in <场景>
  Token-Bucket Decoupling for Queue-Stable Offloading in Multi-Server Edge Networks

<性质> of <对象> under <条件>
  Delay Optimality of Work-Conserving Scheduling Under Bursty Arrivals

<动作> <对象> via <机制>
  Bounding Tail Latency via Per-Flow Credit Reservation

<机制>: <它带来的新能力>
  Sparse Feedback Alignment: Scaling CSI Recovery to Thousand-Antenna Arrays
```

交付时给 3 个候选，标注各自强调什么（机制 / 场景 / 结果），并说明推荐哪个及理由。不要给 3 个同义变体。

## 4. 摘要四拍

| 拍 | 句数 | 词数 | 必须回答 |
|---|---|---|---|
| 1 失效条件 | 1–2 | 25–45 | 现有方法在什么条件下、因为什么机制而失效 |
| 2 本文动作 | 1–2 | 25–45 | 本文做什么（机制级动词），一句说清 |
| 3 关键机制 | 2–3 | 50–80 | 凭什么能绕开第 1 拍的失效（这是摘要的信息核心） |
| 4 量化结果 + 边界 | 2–3 | 50–80 | 在什么设置下、相对谁、改善多少；一句边界 |

硬规则：

- 单段，150–250 词【核：以目标刊当期 Author Guide 为准】。
- 不含文献引用、不含公式编号、不含未展开缩写、不含 "This paper is organized as follows"。
- 缩写首次出现即展开；摘要与正文各自定义一次（IEEE 惯例）。
- `In this paper, we` 最多出现一次，且不放在前三句连续位置。
- 结果句必须带对照对象与条件：`reduce <X>% over <baseline> on <datasets>`，不写 `achieves good performance`。
- 末句不许是"实验验证了有效性"式空结尾；末句要么给边界，要么给适用条件。
- 数字必须与正文表格一致；不一致时以表为准，并列出冲突位置。

### 三组"弱 → 强"改写

```
弱  In this paper, we study task offloading in edge networks and propose a novel
    algorithm. Extensive experiments show that our method is effective.
强  Queue-agnostic offloading collapses when task arrivals are bursty, because
    per-server backlog is invisible to the global scheduler. We decouple admission
    from placement through a token-bucket interface, which bounds per-server backlog
    without global state exchange. On <N> public traces, the 95th-percentile latency
    drops by <X>% relative to <baseline>, at <Y>% extra bandwidth.

弱  A large number of experiments are conducted to verify the superiority of the
    proposed method over existing approaches.
强  The gain persists across <N> datasets and <M> network scales, and shrinks to
    <X>% only when <condition>, which locates the regime where the mechanism stops
    paying off.

弱  The proposed framework is efficient and robust.
强  Overhead grows linearly in the number of users, and the worst-case deviation
    stays within <ε> under <condition>, as predicted by Theorem 2.
```

`<X>`、`<N>` 等占位符必须替换为作者数据；不得用估计值填充。

## 5. Index Terms

规则：

- 5–8 个【硬】，按字母序排列，除专有名词与缩写外小写。
- 取自 **IEEE Taxonomy / IEEE Thesaurus** 的既有词条，不自造复合词（`edge-intelligent offloading` 这类自造词会被排版与检索双重惩罚）。
- 至少 1 个本刊高频范畴词，便于编辑分派（如网络类刊的 `network optimization`，工业信息学类刊的 `industrial Internet of Things`）。
- 覆盖三层：**问题域**（1–2 个）、**机制**（2–3 个）、**方法族**（1–2 个）。只堆问题域词会让编辑找不到对口审稿人。

从摘要抽词的流程：

1. 从摘要与标题中圈出所有名词短语，去掉形容词修饰与动词化表达。
2. 合并同义短语，每个概念只留一个候选。
3. 逐个到 IEEE Taxonomy 检索；无对应词条的，上溯到最近的合法上位词。
4. 检查是否命中目标刊近 6 期论文的高频词；没有则补 1 个范畴词。
5. 按字母序排列，去掉重复与包含关系（有 `edge computing` 就不再加 `edge`）。
6. 数量不足 5 个时补上位词；超过 8 个时删最泛的（`optimization`、`machine learning` 这类）。

## 6. 三者互相校验

按顺序查，前一项不过不进入下一项：

1. **标题 ↔ 摘要**：标题里的机制词必须在摘要第 2 或第 3 拍出现；摘要的主结果必须能回填标题所承诺的能力。
2. **摘要 ↔ 贡献列表**：摘要提到的每条贡献在正文有定位；正文有定位的贡献若未进摘要，判断是否属于次要贡献（次要贡献不进摘要）。
3. **摘要 ↔ 结论强度**：抓绝对词（`always`、`never`、`guarantee`、`first`、`optimal`），逐个在结论与实验里找对应证据；找不到就降级。
4. **摘要 ↔ 表格数字**：所有百分比、绝对差、倍数逐个回查表格；冲突列出位置。
5. **缩写**：摘要内所有缩写是否在本段内展开；正文首次出现是否再展开一次。

## 7. 硬规则

- 不生成数字。缺数据时写 `[needs number: 指标 / 对照 / 数据集]`。
- 不写没有定理支撑的 `guarantee`、`optimal`、`always`；不写没有对比实验支撑的 `outperforms`。
- 不把会议版摘要直接扩写投稿：会议版若有，需说明新增内容。
- 摘要不含引用：需要指向具体工作时，用机制描述替代（`prior queue-agnostic designs`），不写 `[3]`。
- 篇幅、是否允许图形摘要（graphical abstract）、Index Terms 数量偏好随刊变化，标【核】。

## 8. 输出

```
【判断】现有材料是否足以写出可送审的摘要；缺哪一项。

【标题】3 个候选 + 推荐项与理由（强调机制/场景/结果）。

【摘要】成品单段，标出词数与四拍边界（用注释标 [拍1]…[拍4]，交付版删除）。

【Index Terms】字母序列表 + 每个词的来源（Taxonomy 词条 / 本刊高频 / 上位词）。

【一致性检查】摘要↔结论、摘要↔表格、缩写三张 PASS/FAIL 清单，FAIL 项给位置。

【待确认】[needs number: ...]、[strength conflict: ...]、[core: 核对当期 Author Guide]
```

成品是英文；说明与清单是中文。用户要求中文摘要时（少数中文期刊或内部评审）按其要求输出，但 Index Terms 仍用英文。
