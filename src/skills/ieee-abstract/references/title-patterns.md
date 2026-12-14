# 标题模式

标题的唯一任务是让对口读者在三秒内判断"这篇是否与我的问题相关"，同时让检索系统抓到正确范畴。修辞与气势不在任务清单里。

## 1. 三个判定

- **可检索**：核心机制词与问题词必须出现在标题前 2/3，便于索引与扫读。
- **可兑现**：标题承诺的能力必须在摘要第 2–3 拍有机制、在第 4 拍有证据。
- **可归属**：编辑能据此判断属于哪个栏目与哪位副编辑。

三项中任一项不成立，重写标题，不要靠副标题补救。

## 2. 四种骨架

### 2.1 `<机制> for <问题> in <场景>`

机制在前，读者第一眼看到"怎么做"。适合机制名清晰、场景明确的稿件。

```
Token-Bucket Decoupling for Queue-Stable Offloading in Multi-Server Edge Networks
```
词数 11。机制 = token-bucket decoupling；问题 = queue-stable offloading；场景 = multi-server edge networks。

### 2.2 `<性质> of <对象> under <条件>`

适合理论稿：标题即结论的类型，条件不可省，省掉就变成过度声称。

```
Delay Optimality of Work-Conserving Scheduling Under Bursty Arrivals
```
词数 9。性质 = delay optimality；条件 = bursty arrivals。若删去 `Under Bursty Arrivals`，标题就承诺了无条件最优，正文无法兑现。

### 2.3 `<动作> <对象> via <机制>`

适合"用某机制解决某对象"的构造型工作，动词用现在时主动态。

```
Bounding Tail Latency via Per-Flow Credit Reservation
```
词数 8。动作 = bounding；机制 = per-flow credit reservation。

### 2.4 `<机制>: <它带来的新能力>`

冒号前后都必须有信息。前半给机制，后半给能力或规模；后半写成领域名的，不用这个骨架。

```
Sparse Feedback Alignment: Scaling CSI Recovery to Thousand-Antenna Arrays
```
词数 9。前半是机制，后半是能力（规模）。反例：`Deep Learning: A Study on Wireless Networks`——前半是方法族而非本文机制，后半是领域，冒号没有承担信息。

## 3. 大写与体例

- 标题式大写：实词首字母大写；冠词、并列连词（`and`、`or`）、短介词（`of`、`for`、`in`、`via`、`under`）小写，除非位于首位或冒号后首位。
- 不用句末句点；问句标题不使用。
- 不用数学符号与公式；确需符号时只保留最简一个，且不与正文编号冲突。
- 缩写只保留领域公认项（MIMO、CSI、RIS、UAV、IoT）；自造缩写不得进标题。
- 连字符复合修饰语（`queue-stable`、`per-flow`）保持全文一致，不在正文改成另一种写法。

## 4. 词表

| 类型 | 词 | 处理 |
|---|---|---|
| 空壳开头 | `Study of`, `Research on`, `Towards`, `An Investigation of` | 删除，直接写机制 |
| 自评 | `Novel`, `Efficient`, `Robust`, `High-Performance` | 删除；用机制或性质替代 |
| 过泛 | `Optimization`, `Learning`, `Analysis` 单独使用 | 加限定：优化什么、学什么、分析什么性质 |
| 冗余 | `Based on Deep Learning` 出现在深度学习论文标题 | 领域内默认时删，保留会浪费 3 个词 |
| 可用 | 机制名、性质名、场景约束、规模量级 | 优先放前 2/3 |

## 5. 三候选生成流程

1. 写出本文的机制名（自造名要给英文），与它解决的问题名。
2. 按 §2 的四种骨架各填一次，得到 3–4 个候选。
3. 每个候选数字数；超 15 词的删修饰语，少于 8 词的补条件或场景。
4. 检查是否含 §4 的禁用词，替换或删除。
5. 检查标题词是否在摘要中至少各出现一次；没有说明标题承诺了摘要不支持的内容。
6. 推荐一个，并说明另外两个的取舍（更偏机制 / 更偏场景）。

## 6. 检查清单

- [ ] 8–15 词，无空壳开头，无自评词
- [ ] 机制词出现在前 2/3
- [ ] 标题承诺的能力在摘要与正文可兑现
- [ ] 缩写均为领域公认，无未定义缩写
- [ ] 无公式、无编号引用
- [ ] 大写符合标题式，连字符写法全文一致
- [ ] 与目标刊近 6 期标题风格不冲突（风格差异过大时按该刊惯例调整）
