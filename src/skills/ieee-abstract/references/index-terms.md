# Index Terms

Index Terms 决定两件事：编辑把稿件分给哪位副编辑，以及检索时谁会遇到你。它是一个受控词表任务，不是自由标签。

## 1. 数量与排序

- 5–8 个【硬】。少于 5 个检索面太窄；多于 8 个说明没做取舍。
- 按字母序排列（IEEE 体例），除专有名词与缩写外小写。
- 缩写只在领域内无歧义时使用（`IoT`、`MIMO`）；不确定时写全称。
- 词之间用逗号分隔，最后一项前用 `and`。

## 2. 三层覆盖

| 层 | 数量 | 作用 | 例子 |
|---|---|---|---|
| 问题域 | 1–2 | 让对口编辑与读者命中 | `edge computing`, `industrial Internet of Things` |
| 机制 | 2–3 | 让同机制的研究者命中 | `resource allocation`, `scheduling`, `convex optimization` |
| 方法族 | 1–2 | 让方法向的检索命中 | `deep reinforcement learning`, `graph neural networks` |

只堆问题域词（`networks`, `communication`, `optimization`）是最常见的失败：编辑看不出你的机制，审稿人也难匹配。

## 3. 取词流程

1. **抽短语**：从标题与摘要圈出名词短语，去掉形容词修饰与动词化表达（`efficiently decoupling` → `decoupling`）。
2. **合并同义**：`edge node` / `edge server` / `MEC server` 合并为一个概念，只留最通用的表述。
3. **过 Taxonomy**：逐个到 IEEE Taxonomy（IEEE Thesaurus）检索；命中的用原词条拼写，不改成自己习惯的说法。
4. **无命中则上溯**：`token-bucket shaping` 无词条时，用最近的合法上位词（如 `traffic shaping`），并在正文保留具体机制名——具体名属于正文，不属于索引。
5. **查本刊高频**：读目标刊近 6 期目录，找 1 个反复出现的范畴词补入；这是给编辑的分派信号。
6. **排序去冗**：字母序排列，删除包含关系（有 `edge computing` 就不再加 `edge`），数量落在 5–8。

## 4. 常见错误

| 错误 | 症状 | 修法 |
|---|---|---|
| 自造复合词 | `edge-intelligent offloading`, `AI-empowered IoT` | 拆成 Taxonomy 中的两个合法词条 |
| 大小写混乱 | `Internet of Things` 与 `internet of things` 混用 | 统一按 Taxonomy 词条写法 |
| 词性错误 | `optimize`, `scheduling-aware` | 改为名词或名词短语 |
| 层级重复 | `networks`, `wireless networks`, `wireless sensor networks` 同时出现 | 只留最具体的一个，其余删 |
| 过泛 | `optimization`, `machine learning` 单独使用 | 加限定词，或换成具体机制 |
| 与正文脱节 | 索引词在摘要中未出现 | 要么改摘要，要么换词 |
| 排序错误 | 按重要性排 | 改字母序 |
| 数量失控 | 9–12 个 | 删最泛的，保留最具体的 8 个 |

## 5. 分领域候选词表

以下为**候选起点**，每个词都必须在 IEEE Taxonomy 检索确认拼写与存在性后再用；表中不含自造词，但也不保证覆盖你的具体机制。

**网络与通信**：`computer networks`, `network optimization`, `resource allocation`, `scheduling`, `wireless communication`, `mobile computing`, `edge computing`, `network topology`, `quality of service`, `energy efficiency`

**物联网与传感**：`Internet of Things`, `wireless sensor networks`, `sensor fusion`, `edge intelligence`, `low-power electronics`, `networked control systems`, `data collection`, `localization`, `fault tolerance`, `protocols`

**计算机视觉**：`computer vision`, `image classification`, `object detection`, `image segmentation`, `feature extraction`, `convolutional neural networks`, `transformers`, `image reconstruction`, `visual tracking`, `domain adaptation`

**工业信息学**：`industrial Internet of Things`, `industrial automation`, `predictive maintenance`, `digital twin`, `fault diagnosis`, `industrial control`, `manufacturing systems`, `condition monitoring`, `cyber-physical systems`, `industrial electronics`

## 6. 交付格式

每个词后标来源，便于返修时替换：

```
edge computing (Taxonomy), resource allocation (Taxonomy),
scheduling (本轮高频), deep reinforcement learning (方法族)
```

若某个词是"本刊高频"但不在 Taxonomy 中，先用 Taxonomy 的最近词条，再在交付说明里注明这一取舍。
