# 矢量 PDF 输出（默认）

## 规则

- 一切绘制类图（曲线、柱状、架构、多面板）默认导出矢量 PDF；EPS 仅当刊明确要求【核：部分老系统仍收 EPS】。
- matplotlib：`fig.savefig("fig.pdf")`；设置 `pdf.fonttype=42` 嵌入 TrueType 字体，避免 Type 3 字体（IEEE PDF 检查的常见失败原因）。
- draw.io / Inkscape：导出 PDF 并勾选"裁剪到内容"，确认导出的不是"PDF 内嵌位图"。
- TikZ：直接编译进正文，天然矢量、字号与正文一致；编译慢但最稳。

## 检查

导出后运行 `../../../scripts/ieee_figure_check.py fig.pdf` 核查：实际尺寸是否 3.5/7.16 in、是否真矢量、最小字号是否 ≥8 pt（若可解析）。

## 陷阱

- LaTeX 里对矢量图做非 1:1 缩放，字号与线宽随之失效——回到绘图脚本改 `figsize` 重导出。
- 矢量图内嵌了大量半透明层时，部分打印机/转换器渲染出错；导出前拍平透明度（Inkscape"拍平"或 matplotlib 减少 alpha 使用）。
