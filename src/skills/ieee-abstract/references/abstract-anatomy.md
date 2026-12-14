# 摘要解剖

四个匿名化的结构范例，每句标出功能。数字一律用占位符：真实摘要里这些位置必须是作者表格中的值。

## 1. 读法

先看每句"在干什么"，再看句数分布。IEEE 摘要的失败几乎都不是句子差，而是某一拍整拍缺失（常见是第 3 拍机制缺失，直接从句 2 跳到结果）。

## 2. 范例 A：算法类（构造 + 对照）

```
S1  <系统> must <能力> when <条件>, yet <指标> degrades sharply once <触发条件>.   <- 失效条件
S2  Existing <family> avoids this by <做法>, which assumes <前提>.                <- 失效机制
S3  We remove that premise with <机制名>, a <一句话定义>.                          <- 本文动作
S4  <机制> converts <难处理的量> into <可处理的量>, so that <关键性质>.            <- 关键机制
S5  On <N> datasets, it reduces <指标> by <X>% over <baseline> at <Y>% extra <代价>. <- 量化结果
S6  The gain vanishes when <条件>, which marks the operating limit.               <- 边界
```

可复用点：S2 的 `which assumes <前提>` 是整段的支点，没有它，S3 的"移除前提"就没有对象。S6 用 `vanishes when` 给边界，比 `future work will address` 有信息。

## 3. 范例 B：系统类（权衡 + 实测）

```
S1  <部署场景> faces a tension between <指标A> and <指标B>.                        <- 问题张力
S2  Tuning <参数> moves the operating point along <曲线>, but <单项优化> cannot    <- 失效条件
    shift the curve itself.
S3  We introduce <机制>, which <在哪个环节解耦>.                                   <- 本文动作
S4  The decoupling lets <模块> act on <局部信息>, avoiding <全局协调代价>.          <- 关键机制
S5  In a <规模> testbed, <指标A> improves by <X>% while <指标B> stays within <ε>.  <- 量化结果
S6  The improvement holds up to <规模/负载>, beyond which <瓶颈> dominates.         <- 边界
```

可复用点：系统类摘要必须同时出现 A 与 B 两个指标（S5），只报一个就无法证明"前沿移动"。S2 的"不能移动曲线本身"是把工程调参和机制贡献区分开的关键句。

## 4. 范例 C：理论类（界 + 条件）

```
S1  Whether <性质> holds under <条件> has remained open for <对象类>.              <- 开放问题
S2  Prior bounds require <强假设>, and they become vacuous when <条件>.            <- 失效机制
S3  We establish <上界/下界> for <对象类> under <假设集>.                          <- 本文动作
S4  The proof combines <工具一> with <工具二>, which handles <难点>.               <- 关键机制
S5  The bound is tight up to <常数/因子>, as <构造> attains it.                    <- 结果与紧性
S6  Tightness fails when <条件>, where <替代界> applies.                           <- 边界
```

可复用点：理论摘要的"结果"是界本身，不是实验数字；但紧性必须给（S5），否则界可能空转。S1 用 `has remained open` 而不是"很重要"，把缺口写成可判定的事实。

## 5. 范例 D：学习类（机制 + 泛化）

```
S1  <模型> trained on <源分布> loses <能力> under <分布偏移>.                       <- 失效条件
S2  <主流做法> closes the gap by <做法>, at the cost of <代价>.                    <- 失效机制/代价
S3  We replace <被替换组件> with <机制>, keeping <其余部分> frozen.                 <- 本文动作
S4  <机制> aligns <表示> with <目标>, which makes <不变性> explicit rather than     <- 关键机制
    emergent.
S5  Across <N> benchmarks and <M> backbones, <指标> improves by <X> points, with   <- 量化结果
    <代价> within <ε>.
S6  The gain shrinks when <条件>, indicating <机制> targets <特定类型偏移>.          <- 边界
```

可复用点：S5 同时给"多 benchmark + 多 backbone"，这是学习类稿件抵挡"只在一个设置上有效"质疑的最小证据；S6 说明机制针对哪类偏移，避免被读成通用增强。

## 6. 共同结构

四个范例的句数分布一致：1–2 句失效、1 句动作、1–2 句机制、1 句结果、1 句边界。差异只在"结果"的形态：算法与学习类是百分比，系统类是双指标，理论类是界与紧性。

写作时的自检：把每句贴一个功能标签，若出现两个连续句子同为"背景"，删一句；若"机制"标签缺失，摘要必然读起来像引言压缩版。
