# 定性可视化（热力图、样例图、注意力/显著图）

## 职责

展示方法"在真实数据上长什么样"：样例输出、失败案例、注意力分布、重构对比。这类图说服力来自可核对的细节，不来自美化。

## 设计规则

1. **cmap 明度单调**：热力图用 `viridis` 或 `Greys`；禁 `jet`/`rainbow`（明度非单调、色盲不可辨）。colorbar 必须有带单位的标签。
2. **对比公平**：并排对比的子图必须同一 colormap、同一色标范围（`vmin/vmax` 统一），否则视觉差异是伪造的——这是图像完整性红线（`../../../../ieee-shared/core/ethics-ai-policy.md`）。
3. **亮度/对比度调整**：只能全图一致地做，且在图注或正文说明；不得只增强本文方法的输出。
4. **标注在图外**：用箭头 + 图外文字指向关键区域，不要在图上贴大块文字框；字号 8 pt 终稿。
5. **失败案例如实放**：选例标准写进图注（"typical failure cases"），不放 cherry-picked 完美样例。
6. **照片类**：300 dpi，TIFF 或矢量内嵌照片；屏幕截图重制。

## 常见退稿级问题

- 子图各自用不同色标范围，视觉上夸大差异。
- 用红框圈"我们的更好"却裁掉相邻失败帧。
- 生成式模型合成的"示意图"混进实验结果区（合规红线，见 `../../../../ieee-shared/core/ethics-ai-policy.md` 第 4 节）。

## 图注模板

`Fig. 4. Qualitative comparison on ... . All panels share the same color scale. Arrows highlight regions where the baseline misses ... . Panels (e)–(h) show typical failure cases of the proposed method.`

## 自检

- [ ] 所有并排子图同色标同范围。
- [ ] 灰度打印下热力图仍可读出高低。
- [ ] 图注说明选例标准与任何图像处理。
