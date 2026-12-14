# 架构图（Fig. 1 型系统图）

## 职责

一张图让读者在 30 秒内复述出系统有几个模块、数据怎么流、本文新在哪。IEEE Transactions 的 Fig. 1 几乎都是它，且必须是自绘图而非截图拼贴。

## 设计规则

1. **模块层次**：输入 → 处理模块 → 输出，从左到右或从上到下，方向全文一致；层数不超过 3 层，模块数不超过 8–10 个，超出就拆图。
2. **数据流箭头**：实线 = 推理/运行时路径，虚线 = 仅训练/离线路径；箭头语义全文统一，并在图注中说明。反馈/控制流可用点线，但不超过三种线型。
3. **与正文一一对应**：模块名与正文小节标题、变量名完全一致（对照 `../../../../ieee-shared/core/terminology-ledger.md`）；正文按图上编号叙述。
4. **标注本文新增**：用底色或加粗框标出贡献模块，图注一句说明；不要用闪烁式强调（渐变、阴影堆叠）。
5. **文字**：模块名用名词短语，不加句点；缩写必须正文已定义；字号 8 pt 终稿。

## 工具与导出

- 推荐：draw.io（导出 PDF，勾选裁剪）、Inkscape（SVG→PDF）、TikZ（直接进 LaTeX，字号天然一致）。
- PPT 只作为草稿；导出必须走"另存为 PDF"并检查是矢量。
- 禁止：截图、位图粘贴后缩放、中文界面残留的默认字体。

## 图注模板

`Fig. 1. Overall architecture of the proposed ... . Solid arrows denote the inference path; dashed arrows denote the training-only path. The shaded block is the contribution of this paper.`

## 自检

- [ ] 闭上方法节，只看图能否说出系统流程。
- [ ] 每个模块在正文有对应小节或段落。
- [ ] 导出为矢量 PDF，宽度 3.5 in 或 7.16 in。
