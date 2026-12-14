# IEEE Transactions 规范基线

本文件是全仓库唯一的事实基线。所有技能文件中的数字、体例、流程，都以本文件为准；本文件与目标期刊最新 Author Guide 冲突时，以期刊 Author Guide 为准。

标注约定：

- **【硬】** 由 IEEE 官方模板、Author Guidelines 或 PSPB Operations Manual 确定的规则，跨刊稳定。
- **【软】** 由 IEEE Transactions 语料归纳出的写作惯例，不是官方政策，可被目标刊、编辑偏好或领域（通信/信号/网络/电力电子/医工）覆盖。
- **【核】** 会随期刊、年份变化，必须在使用时核对当期 Author Guide 或 Template Selector，不得凭记忆断言。

---

## 1. 期刊族与稿件类型

| 载体 | 定位 | 篇幅【核】 | 审稿 | 关键约束【软】 |
|---|---|---|---|---|
| **Transactions**（Regular Paper） | 完整、可复现的方法贡献 | 常 8–14 页；超页进入 mandatory overlength page charge | 3–5 位审稿人，1–3 轮 | 必须有完整方法、充分实验、与会议版本的实质差异 |
| **Transactions**（Correspondence / Short Paper） | 单点新结果、评论、勘误 | 常 4–6 页 | 2–3 位 | 不承载完整系统；不允许把长文拆成短文 |
| **Letters**（如 IEEE TWC/TSP Letters） | 快速、单点 | 常 4–5 页 | 2 位，周期短 | 通常无 revision 轮次或仅一轮 |
| **Magazine**（如 IEEE Communications Magazine） | 面向读者的综述与观点 | 常 4,500 词 / 图数受限 | 编辑 + 2 位 | 教程化、图示化，不适合新定理 |
| **Conference → Journal 扩展** | 会议版升级 | Trans 常规篇幅 | 常规 | 必须引用会议版、披露新增内容，新增实质内容一般需 ≥30%【核】 |

**类型对写作的支配作用**【软】：Transactions 论文的隐含契约是"一个清晰的新机制 + 可验证的证据链 + 可复现的实验设置"。审稿人第一轮会同时问三个问题：新在哪、凭什么信、别人能不能复现。任何章节如果回答不了其中之一，就是冗余。

---

## 2. 模板与排版【硬，除标注外】

- 官方类文件：`IEEEtran.cls`。期刊论文用 `\documentclass[journal]{IEEEtran}`；双栏为默认；Computer Society 部分刊用 `compsoc` 选项。
- 版心：单栏 3.5 in（88.9 mm），双栏通栏 7.16 in（181.9 mm）。**所有图表按这两个宽度设计**，不要用"看起来差不多"的尺寸。
- 编译链：`pdflatex → bibtex → pdflatex → pdflatex`；参考文献用 `IEEEtran.bst`。
- 已被广泛弃用的写法不要用：手写 `\thanks` 代替模板字段、`\vspace` 凑版面、`\baselineskip` 强压行距。
- 投稿 PDF 需通过 **IEEE PDF eXpress**（部分期刊在 Author Portal 内嵌检查）。

### 2.1 标题层级【硬】

- 一级：`I. INTRODUCTION`（IEEEtran 渲染为小型大写），罗马数字。
- 二级：`A. Subsection Title`，字母。
- 三级：`1) Subsubsection Title:`，数字加右括号，**习惯上以 run-in 方式与正文同段**。
- 交叉引用写 `Section II`、`Section II-A`、`Fig. 1`、`Table I`、`(1)`、`Theorem 1`、`Remark 2`。不要写 "the above figure"、"see below"。

### 2.2 图表体例【硬】

- 图注在图**下方**，`Fig. 1.`  后接句首大写；表注在表**上方**，`TABLE I` 独立一行（小型大写），表题另起。
- 表格用罗马数字编号；表格线用三线表（`booktabs` 风格），不要用 Excel 默认全框线。
- 图内字号 **≥8 pt 终稿尺寸**；低于 8 pt 通常在排版阶段被退回。
- 分辨率：照片类 **300 dpi**、线条图/曲线图 **600 dpi**、混合 **600 dpi** 以上；优先提交 **矢量 PDF/EPS**。
- 图内不得出现中文、不得出现未定义缩写、不得复制正文整句。
- 颜色需在灰度打印下仍可区分（色盲友好 + 明度差）；IEEE 读者大量打印阅读。

### 2.3 摘要与索引词【硬，字数为典型值【核】】

- Abstract：单段，常 150–250 词；**不含引用、不含公式、不含未展开的缩写、不含 "In this paper, we..." 之外的自我指涉套话堆叠**。
- Index Terms：从 **IEEE Taxonomy**（IEEE Thesaurus）取词，按字母序排列，除专有名词外小写，5–8 个；**不得自造词**。
- 首屏脚注区依次是：manuscript received date、 funding、corresponding author 标注、作者单位。

### 2.4 参考文献【硬】

- 顺序编码制，按正文首次出现顺序编号，正文用 `[1]`、`[1], [3]–[5]`。
- 作者写法：`A. B. Author, C. D. Author, and E. F. Author`；超过 6 人用首位 + `et al.`。
- 期刊：`A. Author, "Title of paper," *IEEE Trans. Inf. Forensics Security*, vol. 18, no. 4, pp. 1234–1248, Apr. 2023.`
- 会议：`A. Author, "Title," in *Proc. IEEE INFOCOM*, 2023, pp. 1–10.`
- 预印本：`A. Author, "Title," 2023, *arXiv:2301.00000*.`
- 标准：`*IEEE Standard for ...*, IEEE Std 802.11-2020, 2021.`
- DOI 建议补全；`et al.` 用于 6 人以上【核：不同刊对阈值表述略有差异】。
- **不得引用未读文献**；不得用二手引用替代原始出处（除史料性转引并明确标注）。

### 2.5 语言【硬】

- 美式拼写（`modeling` / `behavior` / `analyze`），全篇统一。
- 时态：方法与推导用现在时；实验操作用过去时；图表陈述用现在时。
- 数字与单位之间留空格（`10 dB`、`5 ms`），百分号不留空格（`5%`），`p < 0.05` 斜体 *p*。
- 缩写首次出现必须定义，摘要与正文各自定义一次。

---

## 3. 投稿流程【硬，界面名称【核】】

1. **选刊**：按 scope fit → 审稿周期 → 篇幅政策 → 社区可见度排序，而不是先看影响因子。
2. **准备**：模板 → 图表源文件 → 作者信息（姓名/单位/邮箱/ORCID）→ 摘要与索引词 → cover letter → 推荐/回避审稿人（部分刊）。
3. **提交**：多数刊走 **IEEE Author Portal** 或 **ScholarOne Manuscripts**；需 ORCID iD（通讯作者必须关联）。
4. **合规检查**：页数、模板版本、PDF eXpress、查重（IEEE 使用 Crossref Similarity Check）、AI 使用声明、利益冲突、版权表。
5. **审稿**：单盲为默认；少数刊提供双盲选项【核】。首轮周期常 8–16 周。
6. **决定**：Accept / Minor Revision / Major Revision / Reject（部分刊含 Reject and Resubmit）。
7. **返修**：逐点回复信 + 标注修改稿（highlighted / latexdiff），在截止期内提交；逾期需向 AE 申请延期。
8. **录用后**：IEEE eCopyright、作者校样（proof）、超页费、开放获取选项（可选）、最终源文件（LaTeX + 图源）。

---

## 4. 伦理与政策【硬】

- **AI 使用**：AI 不得列为作者；使用 AI 生成文本须在致谢中声明（IEEE 现行政策表述为 "The use of artificial intelligence (AI)–generated text in an article shall be disclosed in the acknowledgments section"）。AI 不能替代作者对内容、引用、图像真实性负责。
- **重复发表**：同一工作不得同时投多处；会议版扩展须引用并实质性扩展。
- **自我抄袭**：复用自己此前的句子/图需引用并改写；整段复制即违规。
- **图像完整性**：不得选择性裁剪、拼接、擦除、局部增强以误导；所有图像处理须可说明。
- **作者资格**：实质性贡献者才署名；顺序需全体同意；通讯作者负责通信与数据可得性。
- **数据与代码**：越来越多 Transactions 要求 data/code availability 说明或复现包【核】。
- **利益冲突**： funding、企业合作、专利关系必须披露。

---

## 5. 审稿人视角【软，来自 IEEE 审稿表单结构】

IEEE 系审稿意见通常由五块构成，回复信也应按这五块组织，才能让 AE 一眼对齐：

1. **Scope & relevance**：是否属于本刊范畴；是否只是会议版的放大。
2. **Originality & significance**：与最近 3 年同刊/同领域工作的差异；增量是否值得一整篇。
3. **Technical soundness**：假设是否成立、推导是否可查、baseline 是否公平、消融是否充分、统计是否支撑结论。
4. **Presentation**：结构、图、语言、符号表、可读性；是否存在无法复现的设置缺口。
5. **References**：漏引关键工作、引用不当、自引比例。

**结论档位**：Accept / Minor Revision / Major Revision / Reject。审稿人给 Major 的常见理由是"机制有新意但证据链在 X 处断裂"，给 Reject 的常见理由是"增量属于工程调参"。

---

## 6. 十条最常被援引的 IEEE Transactions 写作惯例【软】

1. Introduction 的落点是"现有方法在什么条件下失效"，不是"某领域很重要"。
2. 贡献列表 3–4 条，每条都要能在正文定位到证据（章节号/图表号）。
3. 系统类论文必须有 System Model + Problem Formulation 两节，符号表统一。
4. 算法类论文必须给复杂度分析与收敛性/最优性说明，缺一即被质疑。
5. 实验必须含：至少 3 个强 baseline（近 2 年 SOTA）、消融、超参敏感性、失败案例分析。
6. 所有报告数字带均值 ± 标准差与重复次数；关键结论给显著性检验。
7. 图 1 通常是系统架构图，必须是自绘图而非截图拼贴。
8. 结论不引入新结果，只回收贡献并给可验证的边界。
9.  Limitations 不要写成免责声明，要写成"哪个假设在什么条件下先破"。
10. 全文符号、缩写、单位、术语四处一致；不一致是审稿人最快抓到的把柄。
