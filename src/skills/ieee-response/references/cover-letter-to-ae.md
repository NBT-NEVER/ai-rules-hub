# 给 Associate Editor 的 cover letter

AE 平均只花几分钟决定"送不送下一轮"。这封信的唯一任务是：让他在读完第一页时就相信**每条意见都被处理了，且关键改动可核查**。

## 1. 一页四段结构

| 段 | 内容 | 长度 | 必须出现 |
|---|---|---|---|
| 1 | 总体回应：这轮做了什么、是否接受全部意见 | 3–5 句 | 意见总数、接受/部分接受/不接受各几条 |
| 2 | 关键改动 3–5 条（对应最重的意见） | 列表，每条 1–2 句 | 改动位置 + 效果数字 |
| 3 | 新增实验/分析清单 | 列表 3–5 条 | 数据集、baseline、重复次数、指标变化 |
| 4 | 遗留分歧与请求 | 2–4 句 | 哪条不接受、为什么、是否需要 AE 裁定 |

信末：稿件 ID、标题、作者列表、通讯作者联系方式。不写感谢套话超过一句。

## 2. 骨架（可直接改写）

```
Dear Associate Editor,

We thank you and the reviewers for the detailed assessment of <Manuscript ID>. We have revised
the manuscript accordingly: of the <N> comments, <n1> are accepted, <n2> partially accepted, and
<n3> not accepted with technical justification. All changes are marked in the highlighted
manuscript, and Section D summarizes them with page and line numbers.

The main changes are:
1. <最重的 soundness 意见> — <改动> (Section <X>, p.<p>). <效果数字>.
2. <第二条> — ...
3. <第三条> — ...

New experiments and analyses:
- <实验 1>: <设置>, <重复次数>, <结果变化>.
- <实验 2>: ...

We note one point of disagreement. <一句话说哪条、为什么>. We have narrowed the corresponding
claim to what our evidence supports (Abstract, p.1, lines <a>–<b>) and will follow your guidance
if you prefer the alternative.

Sincerely,
<通讯作者>, on behalf of all authors
```

## 3. 关键改动的选择标准

写进信里的 3–5 条，必须满足至少一条：

- 涉及**结论方向**（baseline 重跑后排序变化、显著性结论变化）。
- 涉及**声称范围**（从"always"收窄到具体条件）。
- 涉及**新增证据**（新实验、新证明、新数据）。
- 是**多位审稿人共同提出**的问题。

不要把"修正了 12 处拼写""统一了符号"放进关键改动——它们进摘要表就够了。

## 4. 延期申请

时机：在截止日**之前**提出，不要等到过期。内容四句：已完成比例 → 剩余工作 → 需要额外多久 → 承诺提交日期。

```
Dear Associate Editor,

We are writing to request an extension of the revision deadline for <Manuscript ID>, currently
due on <date>. The revision is <p>% complete: the manuscript text and <k> of <m> reviewer points
are addressed. The remaining work is <具体：一组对比实验，预计 <t>>. We would be grateful for an
extension to <new date>, by which we will submit the complete revision, response letter, and
highlighted manuscript.

Sincerely,
<name>
```

不要写"due to unforeseen circumstances"这类无信息理由；给具体工作项，AE 才能判断是否合理。
是否批准由期刊决定；本仓库不对可延长的时长作任何断言【核：见目标刊 Author Guide 与决定信】。

## 5. 意见冲突时怎么写给 AE

当两位审稿人要求相反时，信里必须显式列出，不要私下选一个装作没冲突。模板：
`R1 asks for <A> (R1-C4), while R2 asks for <B> (R2-C6). We adopted <选择>, because <与 meta-review 的一致性 / 与本文假设的一致性 / 成本>, and added a sentence in Section <X> making the resulting scope explicit.`

裁决依据的优先级：**meta-review > 与本文假设的一致性 > 修复成本 > 审稿人资历**。资历不作为依据。

## 6. 常见错误

| 错误 | 后果 | 修法 |
|---|---|---|
| 把回复信全文塞进 cover letter | AE 不读，且与正文重复 | 只留 3–5 条关键改动，细节指向回复信 |
| 只写"we have addressed all comments" | 无法核查，等于没写 | 给条数与位置 |
| 把不接受的意见藏在最后一段一句带过 | 被认为回避 | 单独一段，给理由与范围限定 |
| 声称"显著提升"但没给检验 | 触发第二轮质疑 | 给 *p* 值与效应量，或改为描述性表述 |
| 信里提到的新表/新图编号与稿内不一致 | 直接损害可信度 | 提交前用摘要表逐条对号 |
