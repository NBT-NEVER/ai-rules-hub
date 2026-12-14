# 多面板图（(a)(b)(c) 组合图）

## 职责

把相关的几个子图合并为一个图号：节省页数（对照 `../../../../ieee-shared/core/page-budget.md` 的合并策略）、共享图例、便于横向对比。

## 设计规则

1. **面板标注**：`(a) (b) (c)` 小写字母加括号，位置统一（约定左上角图内，`transform=ax.transAxes`），不得有的在图内有的在图下。正文引用写 `Fig. 1(a)`。
2. **面板顺序 = 正文叙述顺序**：正文先讲 (b) 就把 (b) 放第一，或改叙述顺序；错位是审稿人最容易指出的小毛病。
3. **共享轴**：`sharey=True` 时只在最左面板标 y 轴标签；`sharex=True` 时只在底行标 x 轴。共享轴的数据范围必须真实一致。
4. **统一比例与刻度**：同排面板的 x 轴范围一致（除非语义不同，需图注说明）；刻度密度一致。
5. **布局**：通栏（7.16 in）横排 ≤4 面板；单栏（3.5 in）纵排 ≤3 面板。面板过多时先问能否砍掉一个。
6. **共享图例**：多面板同系列只放一个图例（放图外顶部或首个面板），逐面板重复图例是浪费。
7. **子图标题**：可以用简短面板标题（如数据集名），但结论句仍在总图注。

## matplotlib 要点

`plt.subplots(..., sharey=True)` + `fig.tight_layout(pad=0.4, w_pad=0.8)`；完整配方见 `../../../references/figure-recipes.md` 第 6 条。

## 图注模板

`Fig. 5. Sensitivity of the proposed scheme to (a) the learning rate, (b) the batch size, and (c) the number of layers on Dataset X. Each point is the mean over 5 runs; shaded regions show ± one standard deviation.`

## 自检

- [ ] (a)(b)(c) 位置与字体统一。
- [ ] 共享轴只标一次且范围一致。
- [ ] 面板顺序与正文叙述一致。
- [ ] 单个图例服务全部面板。
