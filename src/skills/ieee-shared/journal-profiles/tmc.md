# 画像：IEEE Transactions on Mobile Computing（TMC）

## 定位

移动计算与无线网络系统。偏好"机制 + 系统 + 可测性能"的组合，纯理论文章一般不在其 Scope。

Scope 关键词：mobility, wireless networks, edge/cloud computing, localization, energy, mobile systems, protocol design。

## 审稿重心【软】

1. **系统现实性**：模型是否反映真实移动环境（轨迹、信道、能耗、干扰）。
2. **公平比较**：baseline 是否包含近 2 年同刊方法，参数是否调过。
3. **可测性**：仿真之外是否有 testbed / trace-driven 验证；只有仿真的稿件需要更强的分析支撑。
4. **协议细节**：涉及协议设计时，必须给消息流、开销、失败处理。

## 结构偏好

- 必备 `System Model` 与 `Problem Formulation` 两节。
- 实验节通常拆为 `Performance Evaluation`，含：仿真设置表、对比方法表、主结果、开销分析。
- 常需 `Discussion` 或 `Lessons Learned` 段（系统类论文的加分项）。

## 常见拒稿理由

- 只在 NS-3 默认参数下验证，未做敏感性分析。
- 能耗/时延模型是教科书式简化，未讨论其对结论的影响。
- 与作者会议版差异主要是篇幅。

## 写作提示

TMC 读者对"复杂度 O(n^3) 但 n=10"这类设定非常敏感：必须给出规模上界与实测时间。
