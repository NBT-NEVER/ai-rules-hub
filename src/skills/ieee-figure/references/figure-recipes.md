# matplotlib 配方（IEEE Transactions 出图）

rcParams 基线取 `../../ieee-shared/templates/figures.py`（本文件不复述），以下片段均可独立运行，假设已执行该模板的 `plt.rcParams.update(IEEE_RC)`。所有片段按终稿尺寸绘制，导出矢量 PDF。

## 1. 误差带（多次重复实验）

```python
import numpy as np

def curve_with_band(ax, x, runs, style):
    """runs: shape (n_seeds, len(x))"""
    mean, std = runs.mean(axis=0), runs.std(axis=0)
    ax.plot(x, mean, label=style["label"], **style)
    ax.fill_between(x, mean - std, mean + std,
                    color=style["color"], alpha=0.25, linewidth=0)
```

要求：图注必须写明 n 次独立运行与 std 含义；单次实验不画误差带。

## 2. 误差棒（柱状对比）

```python
def bars_with_err(ax, labels, means, stds, colors):
    xs = np.arange(len(labels))
    ax.bar(xs, means, yerr=stds, capsize=2.5,
           color=colors, width=0.6,
           error_kw=dict(linewidth=0.8, ecolor="black"))
    ax.set_xticks(xs, labels)
```

要求：误差棒方向必须与指标方向一致（纵向指标竖向误差棒）；写清是 std 还是 95% CI；不要 3D 柱、不要渐变填充。

## 3. 对数轴

```python
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("Number of users $N$")
ax.set_ylabel("Runtime (s)")
```

要求：对数轴必须在轴标签或图注中说明（"log scale"），刻度用 10^k 而不是 1e5 风格（`ax.ticklabel_format` 不适用于 log，用 `ax.set_xticks([1, 10, 100])` + `ScalarFormatter`）。

## 4. 双 y 轴

```python
ax2 = ax.twinx()
ax2.plot(x, cost, color="0.5", ls="--", marker="s", markevery=2)
ax2.set_ylabel("Cost (USD)")
```

要求：两条 y 轴必须颜色/线型配对清晰，图注说明左右轴各对应哪条线；能用归一化合并成一轴就不用双轴（双轴易被审稿人质疑操纵视觉比例）。

## 5. 热力图（混淆矩阵 / 谱图）

```python
im = ax.imshow(mat, cmap="viridis", aspect="auto",
               extent=[x0, x1, y1, y0])
cbar = fig.colorbar(im, ax=ax, fraction=0.046)
cbar.set_label("Accuracy")
```

要求：colorbar 必须有带单位的标签；cmap 明度单调（`viridis`、`Greys`），禁用 `jet`/`rainbow`；若印成灰度后仍需读数，改用 `Greys` 并在关键等值线上加数值标注。

## 6. 多面板对齐（通栏 (a)(b)(c)）

```python
fig, axes = plt.subplots(1, 3, figsize=(7.16, 2.2), sharey=True)
for i, (ax, panel) in enumerate(zip(axes, panels)):
    for s in panel["series"]:
        ax.plot(panel["x"], s["y"], **s["style"])
    ax.set_xlabel(panel["xlabel"])
    ax.text(0.03, 0.92, f"({chr(97 + i)})", transform=ax.transAxes)
axes[0].set_ylabel("Accuracy")          # sharey=True 时只标一次
fig.tight_layout(pad=0.4, w_pad=0.8)
```

要求：`(a)(b)(c)` 用小写字母加括号，位置统一（左上角图内）；共享 y 轴只标最左；面板顺序与正文叙述顺序一致；图注逐面板说明。

## 7. 导出

```python
fig.savefig("fig/fig2_perf.pdf")            # 矢量，投稿首选
fig.savefig("fig/fig2_perf.tiff", dpi=600)  # 仅当刊要求栅格
```

导出后运行 `../scripts/ieee_figure_check.py fig/fig2_perf.pdf` 核查尺寸、字号与矢量属性。
