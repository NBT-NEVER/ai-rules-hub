# 统计报告：选检验、写句子、避误用

**先问"比较的结构是什么"，再问"用什么检验"。** 结构错了，检验再标准也没有意义。

## 1. 决策树

```
要比较几个方法？
├─ 2 个
│   ├─ 是否配对（同数据/同划分/同种子，或同一批受试者）？
│   │   ├─ 是 → 差值是否近似正态（n ≥ 10 时可粗判，或做 Shapiro-Wilk）？
│   │   │        ├─ 是 → paired t-test
│   │   │        └─ 否 / n < 10 → Wilcoxon signed-rank
│   │   └─ 否 → 独立样本 t-test（正态）或 Mann-Whitney U
│   └─ 只关心"是否超过某个阈值" → 给差值置信区间（自助法），不要只报 p
└─ ≥ 3 个
    ├─ 在多个数据集上比较 → Friedman 检验（按数据集分块）→ 显著则 Nemenyi 后置（或 Holm 校正的成对检验）
    └─ 只有一个数据集 → 重复测量 ANOVA → 后置校正；非参数则 Friedman + 成对 Wilcoxon + Holm
```

选完必须写一句"为什么不用另一种"：`We use the Wilcoxon signed-rank test rather than the paired t-test because n = 5 and the per-dataset differences are not approximately normal (Shapiro-Wilk *p* = <p>).`

## 2. 检验对照表

| 检验 | 前提 | 回答什么 | 报告什么 | 典型误用 |
|---|---|---|---|---|
| paired t-test | 配对、差值近似正态、独立配对 | 均值差是否为 0 | 均值差、*t*、df、*p*、Cohen's *d* | n 很小仍用；配对关系不成立 |
| Wilcoxon signed-rank | 配对、差值分布近似对称 | 中位差是否为 0 | *W* 统计量、*p*、Cliff's δ 或秩双列相关 | 把它当"小样本 t 检验"万能替代 |
| Mann-Whitney U | 两组独立 | 分布位置是否相同 | *U*、*p*、Cliff's δ | 用于配对数据（丢失配对信息） |
| Friedman | ≥3 方法、≥多个数据集（区组） | 方法间是否存在整体差异 | 平均秩、χ²、df、*p* | 数据集太少（如 3 个）导致检验力不足 |
| Nemenyi | Friedman 显著后、各方法数据集数相同 | 两两差异（基于秩） | 平均秩差、临界差 CD | 直接用它替代校正后的成对检验而不说明 |
| Holm | 多次成对比较 | 控制族错误率 | 校正后 *p* | 与 Bonferroni 混用后重复校正 |

## 3. 报告模板

正文句：

```
Averaged over n = 5 seeds, <Method> reaches <m1> ± <s1>, against <m2> ± <s2> for <Baseline>.
The paired difference is <d> (95% CI [<lo>, <hi>]), significant under a two-sided Wilcoxon
signed-rank test (*p* = <p>, Cliff's δ = <δ>).
```

多数据集多方法：

```
Friedman test across <k> datasets rejects the null of equal rank (χ² = <chi2>, df = <k−1>,
*p* = <p>). Nemenyi post-hoc (critical difference CD = <CD> at α = 0.05) separates <A> from
<B> and <C>, but not from <D>; we therefore do not claim superiority over <D>.
```

表注（必须自解释）：

```
Mean ± std over 5 runs with different random seeds. † and ‡ mark significant improvement over
the strongest baseline and the second strongest, respectively (paired Wilcoxon signed-rank,
Holm-corrected, α = 0.05). Best in bold, second best underlined.
```

## 4. 八条常见误用

1. **用误差棒是否重叠判断显著性。** ±1 std 的误差棒重叠时差异仍可能显著。要么给检验，要么给差值的 CI。
2. **多次两两 t-test 不校正。** 5 个方法 = 10 次比较，族错误率约 40%。用 Holm 或 Nemenyi。
3. **检验单位错位（伪重复）。** 把同一次运行的多个 batch/epoch 当独立样本，n 虚增数十倍。n 必须是独立重复的次数。
4. **std 口径混用。** 跨折 std 反映数据划分差异，不能拿来给"跨种子"的结论做检验。
5. **只写 `p < 0.05`。** 给具体值；只有 `p < 0.001` 可以截断。
6. **只报 *p* 不报效应量。** 大 n 下 0.2% 的差异也会显著；给 Cohen's *d* 或 Cliff's δ，让读者判断实际意义。
7. **在测试集上选超参后再做检验。** 这不是检验问题而是泄漏，审稿人一旦发现，全部数字失效。
8. **方法数或数据集数太少仍做 Friedman/Nemenyi。** 秩检验在 k 很小时几乎没有检验力，此时应老实报描述统计与逐对 CI。

## 5. 检验力与样本量

- n = 5 是 Transactions 语料中的常见下限【软】，不是充分条件；效应量小、方差大时需要更多重复。
- 无法增加重复时，改用置信区间报告并明确"本研究不足以检出小于 X% 的差异"，比强行给 *p* 更可信。
- 不要做事后检验力计算（observed power）来为不显著辩护——它与 *p* 值一一对应，不提供新信息。

## 6. 一句话底线

结论的强度 = min(效应量, 显著性, 重复次数, 方差)。四者中任一薄弱，句子里就必须出现限定词，而不是 `significantly`。
