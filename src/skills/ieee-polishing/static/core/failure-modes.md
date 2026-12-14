# 失败模式诊断表

按此顺序诊断。上一层没解决，不要动下一层。

## 第 1 层：贡献与证据不对齐（最致命，语言改不了）

症状：

- 贡献列表说"首次提出 X"，正文只在 Related Work 里提了一句。
- 摘要有具体数字，实验节没有对应的表。
- 结论说"在多种场景下鲁棒"，实验只覆盖单一场景。

动作：输出"贡献 → 证据"映射表，缺的标红。建议降级表述或补实验，不要改写措辞掩盖。

## 第 2 层：段落逻辑断裂

症状：

- 段首句不是论点，而是背景或过渡。
- 一段里塞了两个不相关的主张。
- 因果用并列连词连接（`and`、`also`）掩盖了真实的依赖关系。
- 举例在论点之前出现（读者不知道例子在证明什么）。

动作：给出段落骨架（论点 / 证据 / 解读 / 过渡），再按骨架重写。

## 第 3 层：声称与动词强度失配

| 证据 | 允许的动词 |
|---|---|
| 单数据集、单种子、无检验 | `is observed to`, `in our setting`, `appears to` |
| 多数据集、多种子、有方差 | `improves`, `reduces`（带数值和 ± ） |
| 有显著性检验 | `significantly`（必须给 *p* 值） |
| 有定理/证明 | `guarantees`, `is bounded by`, `converges to` |
| 只有仿真 | 不得用 `guarantees`、`always`、`in practice` 作等同 |

动作：逐个抓绝对词与情感词（outperform / superior / remarkable / excellent / novel），按表校准。

## 第 4 层：句法层面

高频中式英语模式（IEEE 稿件中最常见）：

| 模式 | 症状 | 修法 |
|---|---|---|
| 主语缺失 | "By using X, the accuracy is improved." | 补施动者："Using X improves the accuracy by ..." |
| 逗号拼接 | "... is small, so it can be ignored, and we can see ..." | 断句，只保留一条主干 |
| 名词堆叠 | "the proposed edge computing task offloading strategy design" | 拆成 `the proposed strategy for offloading tasks at the edge` |
| 通过/从而直译 | "Through ... , thereby ..." 连用三遍 | 换 `by` / `which` / 直接陈述结果 |
| 冗余对偶 | "not only ... but also ..." 用于单点 | 删 |
| 空主语 | "It is worth noting that" / "It can be seen that" | 删，直接陈述 |
| 时态漂移 | 方法与实验混用过去时 | 方法现在时，操作用过去时，图表陈述现在时 |

## 第 5 层：体例细节

冠词、单复数、单位空格、美式拼写、缩写定义、图表引用格式。见
`../../../ieee-shared/core/style-rules.md`。

**这一层永远最后做。** 前四层没稳定就修语法，会产出"语法正确但论证错误"的句子，比原稿更危险。
