# 论文类型：算法/方法类（algorithmic）

IEEE Transactions 中最常见的类型：提出一个新模型、新优化、新学习方案。

## 这类论文允许的声称

| 可以 | 不可以 |
|---|---|
| 在给定假设下性能更优（给数值与条件） | 泛化的"更优"（未限定数据集与设置） |
| 复杂度更低（给阶数与常数） | 只给 Big-O 而不给实测时间 |
| 收敛到驻点（有证明） | "保证收敛"但假设强于实验设置 |
| 在 X 条件下优于 Y | "取代 Y"或"普适优于所有方法" |

## 段落级检查点

1. **动机段**：是否指出了现有方法在**具体条件**下的失效（而非"仍有提升空间"）？
2. **设计段**：每个模块前是否有一句"为什么需要它"？没有动机的模块是调参，不是贡献。
3. **公式段**：每个符号是否已定义？公式之间是否有文字说明"这一步做了什么"？
4. **复杂度段**：是否给了时间/空间复杂度，并与 baseline 对比？
5. **实验段**：是否说明了超参搜索空间与随机种子？

## 高频语言问题

- `we design a novel ...` → `we design ...`，novelty 由对比体现，不由形容词体现。
- `the proposed method can effectively improve ...` → 直接给数值：`improves X by 3.1 points`。
- `in order to solve this problem, we propose ...` → `to address <specific failure>, we ...`。
- 方法节第一句常写成 "The framework is shown in Fig. 1."，应改为"为什么是这个结构"。

## 术语一致性

算法类论文最容易出现三种漂移：模块名（module/block/component）、损失名（loss/objective/criterion）、指标名（accuracy/precision）。润色时必须锁定一套，写入术语表。
