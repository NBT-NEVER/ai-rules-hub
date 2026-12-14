# 润色的许可边界

润色不是重写。分清"可以改"和"不能改"，是这类任务唯一需要守住的纪律。

## 可以改

- 句子结构、语序、被动/主动、长短句配比。
- 段落切分与段落顺序（在同一节内部）。
- 连接词与逻辑标记（因果、对比、让步、递进）。
- 冗余表达、重复信息、空洞修饰（very / quite / obviously）。
- 时态、冠词、单复数、介词搭配。
- 术语的**一致化**（从多个同义词中选定一个，而不是引入新词）。

## 不能改

- 数字、单位、量纲、百分比、样本量、页数、时延数值。
- 符号、公式、编号、图表引用。
- 引用位置与引用意图（`[12]` 不能说成"文献[12]证明了 X"，如果原文只是"受[12]启发"）。
- 声称强度（`may` 不能变 `does`；`can` 不能变 `always`）。若原文声称过强，只能**降级并标注**，不能默默升强。
- 方法的因果方向（A 导致 B 不能改成 B 导致 A，即使后者读起来更顺）。

## 需要标注而不是改写的情况

| 情况 | 动作 |
|---|---|
| 一句话缺证据支撑 | 保留句子 + `[needs evidence: <什么证据>]` |
| 数字前后矛盾 | 不猜哪个对，标 `[number conflict: 12.1% vs 12.3%]` |
| 符号未定义 | 标 `[undefined symbol: \alpha]` |
| 段落论证方向反了 | 给出重排后的版本，并在说明里写"已重排，未改事实" |
| 缺 baseline / 消融 | 不改文字，另附缺口清单 |

## 判断顺序的一个反例

原文：
> The accuracy is 92.3%, which obviously demonstrates the superiority of our method.

错误改法（只改语言）：
> The accuracy reaches 92.3%, clearly demonstrating the superiority of the proposed method.

正确改法（先判断声称）：
> The accuracy reaches 92.3% on Dataset A, 3.1 points above the strongest baseline under the same training budget.

理由：`obviously` + `superiority` 是无证据自评；补上比较对象和条件后，声称才成立。语言层改不掉这个问题。
