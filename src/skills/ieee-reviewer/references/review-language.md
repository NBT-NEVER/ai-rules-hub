# 审稿语气：既尖锐又专业

尖锐不等于刻薄。审稿意见的力量来自**可核查**：位置清楚、现象可复现、修法可执行。
读起来像情绪的部分，通常是因为缺了定位与验证方式。

## 四条底层原则

1. **对稿不对人。** 主语是稿件成分（Section III-B, (14), Table II），不是作者。
2. **区分"你没写清"与"我不理解"。** 前者是稿件问题，后者用 "I could not follow …" 并指出卡在哪一句。
3. **每个负面判断后跟一个动作。** 没有动作的批评在 AE 眼里等于没有意见。
4. **不确定就标注不确定。** "I may have missed it, but …" 比含糊的断言更可信。

## 20 例正误对照

| # | 不要写 | 问题 | 改写 |
|---|---|---|---|
| 1 | The authors clearly did not read the related work. | 推定动机，且不可核查 | Section II does not cover the line of work on …, e.g., the setting in [X]. If it is covered, please point to the paragraph. |
| 2 | This is trivial. | 无信息 | The step in Section III-A reduces to applying [standard tool] to (7); the paper does not identify which term would fail without the proposed modification. |
| 3 | The experiments are insufficient. | 不可执行 | Table II compares against two baselines, both pre-2020. A 2023–2024 method on the same split is missing, so the margin cannot be attributed to the proposed module. |
| 4 | The paper is poorly written. | 无定位 | Section IV-B switches between "user" and "device" for the same entity (p.7, lines 3 and 21), which makes (12) ambiguous. |
| 5 | Why didn't you compare with X? | 只提问，不给理由 | A comparison with X is needed because X targets the same interference regime as Section II; otherwise the gain in Fig. 4 may come from the receiver, not the scheduler. |
| 6 | The proof is wrong. | 不可核查 | The step from (17) to (18) assumes $n_k$ and $h_k$ are independent, which Section II does not establish; if intended, it should appear as assumption (A2). |
| 7 | This has been done before. | 需给定位或标不确定 | The mechanism in Section III-A appears close to [X]. I could not identify the difference from the current text; please state it explicitly. |
| 8 | Nice paper, but … | 空恭维稀释意见 | 删掉前半句，或把优点写进 Strengths 并具体到节。 |
| 9 | The authors should improve the paper. | 零动作 | Add the per-dataset breakdown to Table III; the aggregate hides that the gain disappears on dataset B (Fig. 5). |
| 10 | I don't believe the results. | 情绪，无证据 | The 9% gain in Table IV exceeds the 3% run-to-run variation reported in Section V-C; please state the number of runs and the test used. |
| 11 | Obviously this cannot scale. | "obviously" 代替论证 | The complexity in (9) grows as $O(N^3)$; at the $N$ used in [Y] this dominates the runtime. Please discuss or report measured latency at two larger scales. |
| 12 | Too many typos. | 不可执行 | There are 11 undefined acronyms (first occurrences listed in my detailed comments 3–13); each needs a definition at first use. |
| 13 | Reject. | 无理由链 | Reject. The contribution is a parameter-tuning variant of [X] (Section III is [X] plus a learned step size), and Table II does not separate the two. |
| 14 | The novelty claim is false. | 断言过强 | Contribution 2 (p.2, line 40) claims the first use of A in B; [X] applies A to a B-like setting, so the claim should be narrowed to the constraint in (5). |
| 15 | Please cite my papers [X], [Y]. | 胁迫引用，违反引用诚信 | Relevant prior work the paper may need to position against: [X], [Y]. Whether they are cited is the authors' call. |
| 16 | The figures are bad. | 无定位 | Fig. 3 uses 6 pt labels and red/green only; at column width the two curves are indistinguishable in grayscale. |
| 17 | This is out of scope. | 应写给编辑，不是写给作者 | （放在 Confidential Comments to Editor）The contribution is a MAC-layer protocol; the editor may wish to consider transfer. |
| 18 | The notation is confusing. | 无例证 | Symbol $M$ denotes the number of antennas in Section II and the number of users in Table I; please disambiguate. |
| 19 | You forgot to define (A3). | 可能是我漏读 | I could not find where assumption (A3) is used; if it is used in Section IV, please point to the line. |
| 20 | This must be fixed. | 未分级 | Required for acceptance: … / Would strengthen the paper but not required: … |

## 严重度词表（统一用词，避免每次换说法）

| 级别 | 用词 | 含义 |
|---|---|---|
| 致命 | required for acceptance / undermines the claim | 不修则结论不成立 |
| 重要 | should be addressed / needed to support | 影响可信度，不修会被追问 |
| 次要 | would improve readability / optional | 改不改都能过 |

## 打分与措辞必须匹配

- 给 Major，Detailed comments 里不能只有拼写与图注；至少两条要触及证据链。
- 给 Minor，就不能在正文里写 "the method is unsound"——要么升档，要么改词。
- 给 Reject，必须有一段完整的理由链（现状 → 缺口 → 为何不可在返修内闭合），而不是一句结论。

## 三段式的落地写法

```
现象（位置）→ 影响（哪条结论/贡献）→ 验证（补什么、查哪行、要哪个数字）
```

例：
"Table IV (p.9) reports a single run per setting, so the 2.1% gap between the full model and
the ablation is inside the variation that Section V-C itself reports (3%). Repeating each
setting 5 times with the seeds listed in the supplementary and reporting mean ± std would
show whether the ablation gap is real."
