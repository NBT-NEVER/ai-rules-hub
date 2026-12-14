# 性能曲线（性能/收敛/敏感性折线）

## 职责

展示一个指标随一个自变量的变化，并用方差证明变化不是随机噪声。这是实验节的主力图型。

## 设计规则

1. **轴**：x 轴为自变量（超参、规模、迭代数），y 轴为指标并带单位（`Runtime (s)`、`Accuracy (%)`）。方向性指标在轴标签末尾加 `↑`/`↓` 或在图注说明。
2. **误差必须给**：多次运行画误差带（`fill_between`），单点对比画误差棒。没有重复实验的数据不画误差带，图注如实写 single run——审稿人会问，但伪装更糟。
3. **图例不遮挡数据**：`loc="best"` 后目检；放不下就放到轴外或拆面板。图例文字与正文术语一致。
4. **对数轴标注**：跨数量级用 log 轴，并在轴标签或图注注明；刻度写 `10^2` 不写 `100.0`。
5. **系列数**：单栏图不超过 4–5 条曲线，靠"明度 + marker + linestyle"三重编码区分；更多系列拆面板或删到最有代表性的。
6. **参考线**：baseline 水平线用灰色细点线并标注名称；不要用红色横线（灰度下突兀）。

## matplotlib 要点

rcParams 用 `../../../../ieee-shared/templates/figures.py`；误差带配方见 `../../../references/figure-recipes.md` 第 1 条。导出 `fig.pdf`。

## 图注模板

`Fig. 2. Accuracy versus the number of users N for the proposed scheme and three baselines. Each point is the mean over 10 independent runs; shaded regions show ± one standard deviation. The dashed gray line marks the baseline from [x].`

## 自检

- [ ] 只看曲线走势 + 图注，能否复述结论（含数字）。
- [ ] 灰度打印下 4 条线仍可辨。
- [ ] y 轴范围不夸大差异（从 0 起或注明截断）。
