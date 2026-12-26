---
name: ieee-shared
description: 起草或修改中英文论文时先读十篇论文结构总结，按研究证据选择章节安排并核查主张。适用于英文专业术语核查与来源 CSV、整稿、单节、摘要、重写、润色和返修，包括未指定期刊的稿件。Use for drafting or revising a paper or manuscript. 仅查文献、读论文或排版时无需加载。
---

# 论文起草与修改入口

动笔前先读 [十篇论文结构性总结与写作参考](references/00_十篇论文结构性总结与写作参考.md)，再按 [起草与修改规则](references/manuscript-rules.md) 处理当前稿件。一次任务中多个技能共用本次读取结果。

按用户指定的语言、修改范围和目标模板交付。非 IEEE 稿件复用结构分析与证据检查，保留原刊或学校要求。若只改一句，只返回请求的修改内容。

IEEE 稿件按需使用下列入口，已有明确任务时直接进入相应步骤，避免重复调用。

- 起草或重新组织论证用 [ieee-writing](../ieee-writing/SKILL.md)，保留原意润色用 [ieee-polishing](../ieee-polishing/SKILL.md)，单改标题、摘要或关键词用 [ieee-abstract](../ieee-abstract/SKILL.md)。
- 实验、制图、排版和引用分别用 `ieee-experiment`、`ieee-figure`、`ieee-latex`、`ieee-citation`。
- 选刊、预审、返修回复和投稿检查分别用 `ieee-journal-match`、`ieee-reviewer`、`ieee-response`、`ieee-submission`。
