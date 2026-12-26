# IEEE 体例细则（可机械检查）

每条都写成"检查什么 → 怎么改"。标【核】的随刊变化。

## 1. 标题

- 词数：常 8–15 词；超过 18 词几乎必被要求精简【软】。
- 不要以 "On the ..." 开头除非是纯理论文章；不要用 "Study of"、"Research on" 这类空壳词。
- 避免公式；必须用时只保留最简符号。
- 避免缩写（除领域公认：MIMO、UAV、RIS、CSI）。
- 大小写：标题式大写（实词首字母大写），冒号后首词大写。

## 2. 摘要

- 单段，150–250 词【核】。
- 不含 `[1]` 类引用、不含公式编号、不含未定义缩写、不含 "This paper is organized as follows"。
- 结构四拍：问题与局限 → 本文做什么 → 关键机制（一句） → 量化结果（1–2 个数字） → 边界或意义（一句）。
- 不以 "In this paper" 开头三句之内连续出现两次。

## 3. Index Terms

- 5–8 个，字母序，除专有名词外小写。
- 取自 IEEE Taxonomy；不得自造复合词。
- 至少 1 个来自本刊高频范畴词（便于编辑分派）。

## 4. 章节标题与层级

- `I. INTRODUCTION`、`A. Subsection`、`1) Subsubsection:`（run-in）。
- Reference 段标题为 `REFERENCES`，Acknowledgement 为 `ACKNOWLEDGMENT`（单数，IEEE 拼写）。
- 英文章节标题只写一个主题，明确研究对象或方法，不用连词 `and`。涉及独立内容时拆分小节，分别命名。

## 5. 交叉引用

- `Section II`、`Section II-A`、`Fig. 1`、`Figs. 1 and 2`、`Table I`、`Tables I and II`、`(3)`、`Theorem 1`、`Lemma 2`、`Remark 1`。
- 禁止 `the figure above`、`as shown below`、`the former/latter`（跨句易歧义）。

## 6. 图表

- 图注：`Fig. 1. System architecture of ...`  句首大写，整句式，句末有句点。
- 表注：`TABLE I` 单独一行 + 表题一行，置于表上方。
- 图内不得出现中文；字号 ≥8 pt；矢量优先；灰度可辨。
- 子图用 `(a)` `(b)`，正文引用写 `Fig. 1(a)`。

## 7. 公式

- 编号右对齐、连续 `(1)`–`(n)`；多行用 `align` 并只在整体编号处给号。
- 正文引用写 `in (1)`，不写 `in Equation (1)`（模板会把 Equation 缩写为 Eq. 的用法仅限句首）。
- 符号首次出现即定义；向量粗体小写 `**x**`，矩阵粗体大写 `**X**`，集合花体，标量斜体。
- 单位用 SI，数值与单位间留空格。

## 8. 语言

- 美式拼写，全文统一（`modeling` 不是 `modelling`）。
- 时态：方法/推导用现在时，实验操作用过去时，图表结论用现在时。
- 英文用完整短句，一句表达一个主要意思。拆开逗号串联的分句和多层从句，保留句间的因果、条件或递进关系。
- 减少以 `We` 开头的句子。作者的动作可用 `we`，描述结果时直接以图表或研究对象作主语（`we can see` → `Fig. 1 shows`）。
- 禁止 `obviously`、`clearly`、`of course`、`it is well known that` 作为论证替代。

## 9. 常见扣分词表

| 弱表述 | 问题 | 替换方向 |
|---|---|---|
| very / quite / rather | 无信息量 | 删或给数值 |
| performs better | 未量化 | 给百分比或绝对差 |
| significantly | 未做检验 | 给 *p* 值，或改为 "noticeably" |
| novel / innovative | 自评 | 用"与 [x] 相比，本文首次把 A 用于 B" |
| can be seen | 逃避陈述 | 直接陈述图/表结论 |
| etc. | 未穷举 | 补全或删 |

## 10. 参考文献格式（摘要版）

```
期刊：A. B. Author, C. D. Author, and E. F. Author, "Paper title," IEEE Trans. Wireless Commun., vol. 22, no. 3, pp. 1123–1137, Mar. 2023.
会议：A. B. Author and C. D. Author, "Paper title," in Proc. IEEE INFOCOM, 2023, pp. 1–10.
专著：A. B. Author, Book Title, 3rd ed. New York, NY, USA: Springer, 2020, pp. 45–67.
预印本：A. B. Author, "Paper title," 2023, arXiv:2301.00000.
标准：IEEE Standard for Wireless LAN MAC and PHY Specifications, IEEE Std 802.11-2020, 2021.
```

规则：6 人以上用首位 + `et al.`；期刊名斜体并用 IEEE 官方缩写；卷期页齐全；DOI 可选但推荐。
