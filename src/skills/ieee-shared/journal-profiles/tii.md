# 画像：IEEE Transactions on Industrial Informatics（TII）

## 定位

工业场景的信息学：工业 IoT、边缘智能、数字孪生、预测性维护、工业视觉检测、工控安全。强调**工业场景约束**（实时性、可靠性、异构设备、恶劣环境）与**落地价值**。

Scope 关键词：industrial IoT, edge intelligence, digital twin, predictive maintenance, industrial vision, real-time, cybersecurity for CPS。

## 审稿重心【软】

1. **工业相关性**：是否真的解决工业问题，而不是把通用方法换一个工业数据集。
2. **实时性与资源约束**：是否有端到端时延、吞吐、显存/功耗的实测。
3. **部署可行性**：模型能否在边缘设备跑（参数量、推理时延、量化/剪枝）。
4. **数据真实性**：用公开工业数据集（如 CWRU、PHM、MVTec AD）或真实产线数据；纯 MNIST 类实验会被直接质疑。

## 结构偏好

- `Introduction` 后紧跟工业场景描述（常配产线/系统示意图）。
- 方法节常与"系统架构"合并为 `Proposed Framework`。
- 实验节需含**部署实验**或**推理开销表**，而不只有精度对比。

## 常见拒稿理由

- 创新点是通用 CV/DL 方法的直接套用，工业约束只在实验设置里提一句。
- 无边缘部署开销，精度 SOTA 但延迟不满足产线节拍。
- 数据集自造且不公开，无法复现。

## 写作提示

TII 的"贡献"通常要写成三段式：工业痛点 → 机制 → 实测收益（含节拍/时延/成本）。只写精度提升不足以支撑一篇 TII。
