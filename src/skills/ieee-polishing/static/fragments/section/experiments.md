# 章节片段：实验（experiments）

## 必须回答的五个问题

1. **设置可复现吗**：数据集/仿真器、划分、硬件、超参搜索空间、重复次数、指标定义。
2. **比较公平吗**：baseline 选择理由、是否同调参预算、是否同数据划分。
3. **主结果站得住吗**：均值 ± 标准差、显著性、多个数据集。
4. **每个部件都有用吗**：消融逐项对应方法模块。
5. **边界在哪**：失败案例、超参敏感性、开销上界。

## 语言层面的常见病

| 症状 | 改法 |
|---|---|
| `extensive experiments demonstrate the effectiveness` | 换成具体结论句 |
| `our method achieves the best performance`（表里只有 2 个 baseline） | 补 baseline 或限定"among the compared methods" |
| `significantly better` 无检验 | 给 *p* 值或改 `consistently better` |
| 只报最优结果 | 报均值 ± 标准差 + 重复次数 |
| 表注缺失 | 每个表注说明：指标、箭头方向、加粗规则、运行次数 |

## 描述结果的句式

推荐："在 X 条件下，Y 从 a 降到 b（−c%），主要因为 Z。"——现象、数字、机制三者齐备。

避免："Fig. 3 shows the performance. It can be seen that our method performs better."——两句都没有信息。

## 消融的写法

消融不是"去掉模块看掉多少分"，而是"验证某个机制假设"。每条消融应写明它检验的假设，例如："去掉门控后，在低 SNR 区间性能下降 6.2 点，说明门控主要作用于噪声抑制。"

## 开销与部署

IEEE Transactions 越来越看重部署可行性。至少给一张表：参数量、推理时延、显存/功耗、在目标硬件上的实测。

## 长度

12 页论文常 2.5–3 页。其中主结果 1 页、消融 0.5 页、敏感性 0.5 页、开销 0.3 页。图多于 6 张时考虑合并多面板。
