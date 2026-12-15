---
name: ieee-writing
description: 为 IEEE Transactions 从零起草或重建章节论证：先建立贡献-证据映射，再按 Fig. 1 → System Model → Method → Analysis → Experiments → Introduction → Abstract → Related Work 的顺序成文，交付可直接进 LaTeX 的草稿与缺口清单。用于"起草引言""写方法节""搭论文骨架""贡献列表怎么写""Related Work 怎么分族""审稿人说增量不足、重写论证"等请求。给出参考论文、要求仿其系统模型与算法两节逐段改写并逐式讲解变量时，同样用本技能。已有文本只改语言与声称强度时用 ieee-polishing；只做标题、摘要、Index Terms 时用 ieee-abstract；投稿前的选刊与改投用 ieee-journal-match。
---

# IEEE Transactions 章节起草 — 路由

涉及起草或修改论文文字时，动笔前先读[十篇论文结构性总结与写作参考](../ieee-shared/references/00_十篇论文结构性总结与写作参考.md)和[起草与修改规则](../ieee-shared/references/manuscript-rules.md)。本任务已读可复用。

以下为 IEEE 整稿建议。局部起草只处理指定部分。图未定时可先按已知模块和接口写作，标出待核对处。按真实贡献与证据选择节次、条数及图表，不为满足配额增加内容。

起草不是"从第一节写到最后一节"。Transactions 的说服力来自**贡献与证据一一对应**，而证据只在 Method、Analysis、Experiments 定稿后才存在。因此本技能先建映射表，再按证据成熟的顺序成文，Introduction 与 Related Work 最后写。

## 1. 读 manifest 与共享层

先读 [manifest.yaml](manifest.yaml)，它声明三个轴（`paper_type`、`section`、`venue`）的取值、默认值与每个取值要读的文件和读法。

再读 `always_load` 全部文件，顺序不要颠倒：

- [../ieee-shared/core/stance.md](../ieee-shared/core/stance.md) — 默认立场与三条不做，决定你能替作者写到哪一步。
- [../ieee-shared/core/ethics-ai-policy.md](../ieee-shared/core/ethics-ai-policy.md) — 不得代写的内容：证据、引用、图像真实性。
- [../ieee-shared/core/section-jobs.md](../ieee-shared/core/section-jobs.md) — 每节的唯一职责与失败模式，是判断"这段该不该在这里"的依据。
- [../ieee-shared/core/page-budget.md](../ieee-shared/core/page-budget.md) — 12 页论文的分配基准，写作前先定预算，避免写完再删三轮。
- [../ieee-shared/core/style-rules.md](../ieee-shared/core/style-rules.md) — 标题层级、交叉引用写法、公式与符号体例，起草时同步遵守，不留到排版阶段。

## 2. 识别三个轴

用 manifest 的 `detect` 提示加用户输入判定：

- `paper_type` — algorithmic / systems / theoretical，默认 `algorithmic`。判据是"本文最硬的证据是什么"：新算法与收敛性 → algorithmic；协议、架构、部署、实测 → systems；界、不可能性、渐近分析 → theoretical。
- `section` — intro / related / system-model / method / analysis / experiments / conclusion，可多选。用户只要"整篇骨架"时，七节全选。
- `venue` — trans / letters / magazine，默认 `trans`。用户说"投某个 Letter"或"写 Magazine 稿"时按对应值处理。

用一行说明判定结果（`paper_type=algorithmic, section=method+analysis, venue=trans`），让用户可以低成本纠正。这是进度说明，不是审批关卡，说完继续。

## 3. 先建贡献-证据映射表（写任何句子之前）

这张表是写作的入口，不是写作的产出。先填表，空格子就是缺口。

```
| # | 贡献（一句话，必须含机制） | 支撑证据（节/定理/图/表） | 证据强度 | 缺口 |
|---|---|---|---|---|
| C1 | 用 X 机制把 A 条件下的误差上界从 O(n) 降到 O(log n) | Section IV, Theorem 1 | 定理 | — |
| C2 | 在 3 个公开数据集上相对最强 baseline 降低 18% 时延 | Table II, Fig. 5 | 多数据集实验 | 缺跨域数据集 |
| C3 | 给出该机制在非稳态负载下的适用边界 | Section V-B, Fig. 7 | 单数据集实验 | 仅 1 组负载轨迹 |
```

填表规则：

- **一条贡献一行，不超过 4 行。** 超过 4 条说明本文没有主轴，读者记不住；先合并再写。
- **每条贡献必须有机制动词**：`reduce`、`bound`、`decouple`、`guarantee`、`eliminate`。写"提出了一个框架"的行直接删掉，框架不是贡献。
- **证据强度按 定理 > 多数据集实验 > 单数据集实验 > 仅推理/示意 排序。** 强度决定这条贡献在 Introduction 里能用多强的动词（见第 8 节）。
- **缺口列写"缺什么"，不写"待补充"。** 缺口要么进 Experiments 的待办，要么把这条贡献降级成"观察"。
- 表里出现的每个编号必须真实存在；尚不存在的，写 `[未定]` 并在缺口列说明。

## 4. 先定 Fig. 1，再写正文

Fig. 1 是全文的空间索引。读者与审稿人先靠它建立心智模型，之后每读一段都在往这张图上挂信息。

- Fig. 1 必须是自绘的机制图，不是软件截图拼贴，也不是把论文标题贴在方框里。
- 图上出现的每个模块，正文必须有对应小节；正文每个新模块，图上必须有位置。缺一边就是结构漏洞。
- 图定稿后，Method 的分段顺序、System Model 的符号顺序、Experiments 的对比对象都围绕它排列。
- 图未定时先核对模块输入输出，待图完成后再核对图文一致性。

图形合规细节（尺寸、字号、DPI、灰度）交给 `ieee-figure`；本节只要求"图的语义结构先定"。

## 5. 整稿的建议起草顺序

顺序：**Fig. 1 → System Model → Method → Analysis → Experiments → Introduction → Abstract → Related Work**。这不是节号顺序，理由逐条如下。

| 步 | 写什么 | 为什么排在这里 | 完成判据 |
|---|---|---|---|
| 1 | Fig. 1 机制图 | 全文的空间索引，后写的每一节都要指向它 | 图上模块与正文小节能一一对应 |
| 2 | System Model 与问题形式化 | 先把现实压成数学对象，后面所有定理与实验都在这个对象上说话 | 每条假设有现实对应；符号表无二义 |
| 3 | Method 四拍 | 机制是本稿的核心资产，先把它写清楚，才知道能声称什么 | 每个模块有动机、有形式化、有性质 |
| 4 | Analysis 定理链 | 定理决定贡献的强度上限；先有定理，Introduction 才能用强动词 | 每条定理找到假设、证明位置、紧性讨论 |
| 5 | Experiments 表骨架 | 实验决定"凭什么信"；表和图的槽位定下来，才知道还缺哪组对照 | 主表、消融、敏感性、成本四类齐全 |
| 6 | Introduction 五拍 | 此时才确切知道失效条件、机制、证据强度，写出的每句承诺都能兑现 | 每条贡献带定位；无一句超前承诺 |
| 7 | Abstract | 摘要只能压缩已经成立的东西，不能提前于正文 | 四拍齐全；数字与 Table 一致 |
| 8 | Related Work | 分族依据是你在 Method 里定下的机制差异，最后写才不会退化成时间线 | 每族有共同局限，且该局限是本文入口 |

**为什么不能先写 Introduction。** 先写引言时，贡献强度只能靠想象；Method 与 Experiments 定型后往往兑现不了，返修时被迫逐条降级，审稿人会把降级读成"作者自己也不确定"。倒过来写，引言是在陈述已发生的事实，语气自然稳。

**为什么 Related Work 最后。** 先写文献综述，人会自动按时间或按作者排队；机制分族要求你先知道自己与别人的机制差异在哪，这个差异在 Method 定稿后才说得准。

## 6. 各节的骨架要点

完整骨架、句子槽位与篇幅配额见 [references/section-skeletons.md](references/section-skeletons.md)。以下是必须落到草稿里的硬结构。

### 6.1 Introduction 五拍

1. **场景与需求**（1 段，≤5 句）：谁在什么条件下需要什么能力。不写"某领域很重要"。
2. **现有路线**（1–2 段）：分 2–3 类，每类给代表工作与它解决的问题。
3. **失效条件**（1–2 段，全文落点）：每类在什么条件下失效，失效的机制原因是什么。这一段决定本文是否必要。
4. **本文思路与关键洞察**（1 段）：一句话说清机制，配 Fig. 1 的前向引用。
5. **贡献列表与组织说明**（1 段 + 列表）：3–4 条，每条后缀定位；组织说明 2–3 句，不写"本文结构如下"式逐节复述。

### 6.2 Related Work 按机制分族

- 分 3 族左右，族名是机制名（`learning-based offloading`、`Lyapunov-based scheduling`），不是年份或作者。
- 每族 2–4 句：这一族怎么做 → 做到什么程度 → 共同局限。
- 每族结尾的共同局限必须与 Introduction 第 3 拍的失效条件对得上，但措辞不能重复：引言讲"这条路为什么走不通"，Related Work 讲"这条路具体走到哪、卡在哪"。
- 必须覆盖近 2 年同刊同主题工作；漏掉是审稿人最快抓到的失分点。
- 不得逐篇摘要式罗列（"文献 [5] 提出了…文献 [6] 提出了…"），一段内出现两次这种句式就重写。

### 6.3 System Model 的假设清单

每条假设写成四栏，缺任何一栏都不合格：

```
| 编号 | 数学表述 | 现实中对应什么 | 何时先破 | 破了以后结论怎么变 |
|---|---|---|---|---|
| A1 | 信道在一个 coherence block 内恒定 | 低速移动或静态部署的室内场景 | 高速移动、> 30 km/h | 定理 1 的界需加一个由 Doppler 引起的修正项 |
| A2 | 任务到达服从泊松过程 | 独立用户发起的请求 | 突发同步请求（如告警） | 队列稳定性结论退化为平均情形 |
```

规则：

- "现实中对应什么"必须指向具体场景或测量依据，不能写"为简化分析"。
- 有测量或文献支撑的假设，给出引用；没有的，在缺口列写明需要用哪组数据验证。
- 假设编号后文必须被引用（定理、实验设置都要引用 A1/A2），从未被引用的假设要么删，要么说明它约束了什么。
- 符号表与假设表同时交付；同一字母不得两义（见 [../ieee-shared/core/terminology-ledger.md](../ieee-shared/core/terminology-ledger.md)）。

### 6.4 Method 四拍

每个模块按"动机 → 设计 → 形式化 → 性质"写，四拍缺一就会被问"为什么要有这一层"。

1. **动机**：现有做法在这一步的具体困难，一句机制级原因。
2. **设计**：做什么，配 Fig. 1 的子图或算法框。
3. **形式化**：公式或伪代码，符号与 System Model 一致。
4. **性质**：这个模块带来的可验证性质（复杂度、单调性、误差界、收敛条件），指向 Analysis 的定理号。

整节先给总体框架段（配 Fig. 1），再逐个模块，最后一段写模块间如何协同、与现有方法的机制差异。伪代码不能代替解释：每个 `for` 循环都要有一句"为什么这样迭代"。

### 6.5 Analysis 的定理链

```
| 定理 | 前提（引用假设编号） | 结论 | 证明位置 | 紧性/松弛讨论 |
|---|---|---|---|---|
| Theorem 1 | A1, A3 | 收敛速率 O(1/√T) | Appendix A | 常数含 1/μ，μ 小时界松 |
| Theorem 2 | A1–A4 | 相对最优策略的 gap ≤ ε | Section V-C | ε 随负载方差线性增长 |
```

- 定理的前提只能引用假设表里的编号，不得临时新增未声明条件。
- 每条定理必须有证明位置（正文或附录）；证明在附录时，正文要给证明思路三句。
- "紧性讨论"是必填项：这个界在什么条件下接近真实、什么条件下松弛。只给 Big-O 不给常数与实测印证，会被判为装饰性分析。
- 定理与实验的对应关系写进表里：哪张图验证了哪条定理的哪个趋势。

### 6.6 Experiments 的表格骨架

先把表头与行标签排好，再填数字；空表能直接暴露缺哪组对照。

- **Table I 主结果**：行 = 方法（含 ≥3 个近 2 年 SOTA baseline），列 = 数据集/场景 × 指标；单元格 `均值 ± 标准差`，最优加粗，显著性用符号标注并在表注说明检验方法。
- **Table II 消融**：行 = 去掉某个模块或其变体，列 = 关键指标；必须能回答"每个模块各自贡献多少"。
- **Table III 成本与敏感性**：训练/推理时间、显存、通信开销，加 1–2 个关键超参的扫描。
- **图**：收敛曲线、随规模变化的趋势、失败案例。趋势图必须与定理的预测方向对照。
- 表注写清重复次数、随机种子策略、硬件；可复现粒度不足是常见拒稿理由。
- 实验设计本身的公平性（baseline 调参预算、数据划分）交给 `ieee-experiment`，本节只保证结构完整。

### 6.7 Conclusion 回收式三段

1. **一句**：本文做了什么（机制级，不重复摘要原句）。
2. **一到两句**：得到什么可验证结论，带关键数字或界。
3. **一到两句**：哪个假设在什么条件下先破，下一步针对它做什么。

不引入新结果，不写"未来我们将继续深入研究"，不把摘要再抄一遍。

## 7. 按需读 references

- [references/section-skeletons.md](references/section-skeletons.md) — 每节的骨架模板、句子槽位、篇幅配额、压缩优先级。写任何一节前读对应小节。
- [references/model-algorithm-from-reference.md](references/model-algorithm-from-reference.md) — 本地增补。用户给出参考论文，要求仿其系统模型与算法两节逐段逐句改写、写全决策变量与约束公式并逐式讲解变量时读。
- [references/argument-patterns.md](references/argument-patterns.md) — 对照式、构造式、下界式、权衡式四种论证模式，含 IEEE 语境例句与所需证据。审稿人说"增量不足""论证跳跃"时读。
- [references/opening-and-transitions.md](references/opening-and-transitions.md) — 段落开头的功能位、可复用过渡模式、反例清单。同一段开头连续三次同型，或过渡靠 `Moreover`/`Furthermore` 堆叠时读。
- [../ieee-shared/core/terminology-ledger.md](../ieee-shared/core/terminology-ledger.md) — 需要建术语表或符号表时。
- [../ieee-shared/core/consistency-sweep.md](../ieee-shared/core/consistency-sweep.md) — 多节写完后的收尾复查，只查受影响的传递闭包。
- [../ieee-shared/journal-profiles/generic.md](../ieee-shared/journal-profiles/generic.md) — 用户未指定目标刊时的载体判断与通用投稿策略。

## 8. 硬规则（覆盖任何风格偏好）

- **不造证据。** 缺 baseline、缺消融、缺显著性检验时，输出缺口与最小补做方案；不写"实验表明""大量实验验证"来填空。
- **贡献强度不得超过证据强度。** 只有单数据集实验时，动词用 `observe`/`indicate`，不用 `guarantee`/`eliminate`；只有定理没有实验时，不写"在实际系统中有效"。
- **每条贡献必须带定位。** Introduction 里出现无法定位到节/定理/图/表的贡献条目，直接删或降级。
- **不承诺未证明的性质。** Introduction 与 Abstract 中出现的界、保证、最优性，必须能在 Analysis 找到对应定理；找不到就改词。
- **假设必须给现实对应。** 写不出"现实中对应什么"的假设，是分析便利而非建模，要么删，要么在正文明确标注为"分析用简化"并在结论回收。
- **符号先登记后使用。** 新符号在符号表登记后才出现在公式里；同一字母不得两义。
- **数字来自作者的实验记录。** 任何百分比、绝对提升、时间都标 `[来源: 用户提供]`；用户没给就留 `[needs number]`，不估算。
- **篇幅与体例随刊变化。** 页数上限、摘要字数、是否接受 supplementary、定理环境体例，一律标【核】并提示核对当期 Author Guide；不凭记忆断言。
- **会议版扩展须披露。** 若稿件基于已发表会议论文，在 Introduction 或脚注写明新增内容（新增理论/实验/系统），不只改句子。

## 9. 输出要求

按以下顺序交付，不要只给"建议清单"：

```
【判断】一句话：现有材料能支撑到哪一节；哪一节缺证据、缺到什么程度。

【贡献-证据映射表】第 3 节的表，缺口列填满。

【章节草稿】按第 5 节顺序给出，每节可直接进 LaTeX：
  - 一级标题用 I. INTRODUCTION 体例，交叉引用写 Section IV-B / Fig. 1 / Table II / Theorem 1。
  - 公式给编号占位 (1)–(n)，不写具体推导过程。
  - 图给"图注 + 图上应出现的元素"清单，不生成图片。

【节间接口】新增符号、前向引用、跨节承诺三张清单：
  - 新增符号 → 需登记进符号表的位置
  - 前向引用 → 本节引用了哪一节的哪个编号
  - 跨节承诺 → 本节声称了什么，后文哪一节兑现

【缺口清单】按严重度排序：
  - 致命：没有它这一节不能成立（缺 baseline、缺定理证明）
  - 重要：审稿人会要求补（缺消融、缺敏感性）
  - 次要：体例与表述

【页数估算】按 page-budget.md 的换算给出各节占用，标出超预算的节与建议的压缩位。
```

草稿按用户要求或原稿语言撰写，明确准备英文投稿时使用英文。其余默认中文。
