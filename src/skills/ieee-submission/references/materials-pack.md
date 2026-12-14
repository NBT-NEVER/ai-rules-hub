# 投稿材料包：cover letter、推荐审稿人、补充材料

材料的作用不是复述稿件，而是**替编辑做分派判断**：这篇属于本刊、值得送审、送给谁最合适。

## 1. 首次投稿 cover letter 的结构

一页，四段，无套话：

| 段 | 内容 | 长度 |
|---|---|---|
| 1 | 稿件信息：标题、类型（Regular / Correspondence / Letter）、是否会议版扩展 | 2–3 句 |
| 2 | 问题与贡献：现有方法在什么条件下失效，本文给了什么机制，证据是什么 | 4–6 句，含 1–2 个数字 |
| 3 | 与本刊的适配：为什么本刊读者会关心；与近两年本刊 1–2 篇工作的关系 | 2–3 句 |
| 4 | 合规声明：未一稿多投、全体作者同意、利益冲突、AI 使用（如适用） | 3–4 句 |

```
Dear Editor-in-Chief,
We submit the enclosed manuscript, "<Title>", for consideration as a Regular Paper in <Journal>.
[若为扩展稿] It extends our conference paper [1] by <新增内容>; the delta is described in
Section I and the new results appear in Sections <X>–<Y>.
The paper addresses <具体失效条件>. Existing <路线> fail when <条件>, because <机制原因>. We show
that <关键洞察>, and instantiate it as <方法名>, which <机制一句话>. On <benchmark>, it improves
<指标> by <Δ>% over <最强 baseline> under the same tuning budget (<n> seeds, <检验>, *p* <p>).
We believe this fits <Journal> because <本刊读者关心的问题>, and it relates directly to
<本刊近两年一篇工作> by <差异一句话>.
This manuscript is not under consideration elsewhere, all authors have approved the submission,
and we declare no conflict of interest. [如适用] AI-assisted text editing is disclosed in the
Acknowledgment.
Sincerely,
<通讯作者>, on behalf of all authors
```

禁忌：复制摘要、写"该领域非常重要"、写"我们首次"（除非有检索证据）、写超过一句的感谢。

## 2. 推荐审稿人

只在该刊要求时提供【核：是否需要、需要几位】。合格推荐人的四个条件，全部满足才写：

1. 同领域且发表过**直接相关**的工作（近 3 年有可查论文）。
2. 与全部作者**不同机构**，近 3 年无合作论文、无共同项目、无师生关系。
3. 有审稿经验或至少在该刊/同级刊有发表。
4. 能读懂方法层（不是只做应用的合作者）。

写法（每位 2–3 行，给理由，不给私人评价）：

```
Dr. <Name>, <Institution>, <email>, <ORCID 若要求>
Reason: works on <具体方向>; recent papers [X], [Y] address <与本文直接相关的子问题>,
and Section <Z> of our manuscript engages with that line.
```

**不要做**：推荐同机构同事、近三年合作者、导师/学生、编辑本人；不要编造邮箱；不要把推荐人写成"会给我好评的人"。

回避审稿人（若该刊允许）：给一句技术性理由（"competes on the same benchmark with an unpublished
submission"），不写"个人原因"，也不要列一长串——列太多会被视为规避评审。

## 3. 补充材料

组织原则：正文必须自足，补充材料只放"支撑但不承载论证"的内容。适合放：

- 完整超参搜索空间与最优值、额外的敏感性曲线。
- 长证明、推导细节、引理的标准变形。
- 额外的数据集结果、失败案例的完整记录、复现包说明（环境、种子、运行脚本）。

不适合放：关键定理的证明（正文必须自足）、主结果表（会被要求在正文）、与结论无关的图。

命名与引用：`supplementary.pdf` 单独上传；正文首次需要处写 "see the supplementary material"，补充材料首页给目录与"对应正文第 X 节"的映射。

## 4. highlight 与 graphical abstract

部分刊要求【核：是否强制、尺寸与格式、字数】。做法：

- highlight：3–5 条，每条一句、≤ 约 85 字符（按当期模板要求【核】），只写结果不写方法名。
- graphical abstract：一张能独立看懂的图，避免直接截取正文 Fig. 1 的子图；图内文字在缩略尺寸下仍可读。

不确定是否要求时，去投稿系统的 "Instructions" 页看必填项标记，不要凭猜测准备。

## 5. 版权与作者声明

- 版权表 / eCopyright 通常在录用阶段签署【核：部分刊投稿时即需】。
- 作者顺序与通讯作者以系统提交为准，提交后修改需全体作者同意——投稿前让每位作者回一句"确认"。
- 基金与致谢：只写实际资助，编号与项目名一致；不写未参与的基金。

## 6. 材料自检

- [ ] cover letter 未复制摘要，含 1–2 个具体数字
- [ ] 扩展稿已引用会议版并说明新增内容
- [ ] 推荐审稿人满足四条独立性条件，未编造邮箱
- [ ] 补充材料有目录与正文映射，正文可自足
- [ ] 所有材料版本与当次提交的 PDF 一致（改稿后重出材料）
