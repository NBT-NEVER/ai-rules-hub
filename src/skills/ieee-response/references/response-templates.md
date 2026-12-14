# 回复句型库与完整样例

样例中的数字、文献编号、章节号均为**占位符**，替换为真实数据；不得照抄未做过的实验。

## 1. 通用骨架

```
Comment  （原文照抄，含编号）
Response 结论句 → 做了什么 / 为什么 → 证据（数字或位置）
Change   位置（Section / p. / lines）或 "Not changed: 理由"
```

结论句只有三种开头：`Accepted.` / `Partially accepted.` / `We respectfully disagree.` 不要用 "We thank the reviewer..." 开头——它不携带信息，20 条连着写会让 AE 找不到结论。

## 2. 完全接受（Accepted）

```
Accepted. We have <动作> in <位置>. Specifically, <一句具体改动>, which addresses <具体担忧>.
```

- `Accepted. The notation is now unified to $M$ for the number of antennas throughout Sections II–V; the conflicting use in Table I is corrected.`
- `Accepted. We added the 2024 method [X] as a baseline under the same tuning budget (grid in Appendix B); it reaches <a>% against <b>% for ours on the same split.`
- `Accepted. Section V-D now reports the per-dataset breakdown (Table V): the gain holds on <n> of <m> datasets and reverses on <dataset>.`

## 3. 部分接受（Partially accepted）

必须显式切开两半：先给接受的一半（带位置），再给不接受的一半（带理由），最后做范围限定。

```
Partially accepted. We agree that <可接受的部分> and have <改动 + 位置>.
We do not, however, <不接受的部分>, because <技术理由：假设 / 定义 / 文献 / 成本>.
To keep the claim within what our evidence supports, we have <范围限定动作> in <位置>.
```

## 4. 不接受（Respectfully disagree）

三段：技术理由 → 让理由可核查的补充 → 温和收尾。绝不出现"审稿人误解了"。

```
We respectfully disagree with this assessment because <理由：本文假设 / 文献 / 数据>.
To make our position verifiable rather than assertive, we have added <分析或实验> in <位置>,
which shows <数字>. We have also added a sentence in <位置> clarifying <被误解的那一点>.
```

- 增量不足：`The distinction is not the module itself but <机制差异>; to make it checkable, Table II now isolates <变量> while holding <其他因素> fixed.`

不能"不接受"的情况：事实错误（数字不符、引用不存在、图与正文矛盾）必须改；补实验成本超期不是"不接受"，而是"部分接受 + 收窄声称 + 说明成本"；与另一位审稿人相反时不在回复里裁决，写清两种诉求与依据，提请 AE 裁定。

## 5. 完整样例（一位审稿人，三条意见，含三种回复类型）

```
## Response to Reviewer 2

### R2-C1
**Comment**
> The comparison in Table III uses baselines that were not tuned; the margin may therefore
> reflect an unfair configuration rather than the proposed mechanism.
**Response**
Accepted. All four baselines were re-run under the same budget as our method (random search,
<N> trials, identical splits and seeds); search spaces and selected values are in Appendix B.
The margin changes from <a>% to <b>% (mean ± std, 5 seeds), and the ordering is unchanged.
**Change**
Table III (p.9) re-computed; new Appendix B (p.15, l.1–28); Section V-A, p.8, l.12–20.

### R2-C2
**Comment**
> The paper should report inference latency on hardware; otherwise the complexity analysis in
> Section IV is of limited practical value.
**Response**
Partially accepted. We added a latency table on <GPU model>, batch size <B>, mean over <K> runs
after warm-up (Table VI). We did not add an embedded-device measurement: our implementation uses
<kernel> unavailable on the suggested <device class>, and porting it would change the algorithm
rather than measure it. Section VI states this scope limit, with FLOPs scaled to that class.
**Change**
Table VI (p.11); Section V-E, p.11, l.2–24; Section VI, p.13, l.11–15.

### R2-C3
**Comment**
> The improvement over [X] is within noise, so the claim of superiority in the abstract is not
> supported.
**Response**
We respectfully disagree with the reading that the gap is within noise: the comparison is paired
over identical seeds, and the paired difference is <d>% with a Wilcoxon signed-rank test giving
*p* = <p> (n = 5, effect size <r>). We agree the abstract sentence was stronger than the evidence
for <setting>, so it now reads "outperforms [X] on <setting A> and matches it on <setting B>"; the
test and per-seed values are in Appendix C.
**Change**
Abstract, p.1, l.18–21; Table III footnote (test and n); new Appendix C (p.16, l.1–22).
```
