# 全局入口说明

本文件只保留长期全局约束和常用 skill 路由。具体细则优先放到对应 skill，不在这里重复展开。

## 全局约束

- 默认使用中文交流，除非我明确要求英文。
- 回答应直接、清晰、少空话，优先给可执行结果。
- 不要擅自编造缺失信息；如果关键信息不足，应明确指出缺口。
- 处理代码任务时，先尊重当前仓库已有风格，再应用我的长期规则。
- Python 源文件头默认统一采用以下约定：开发者署名写为 `开发者: NBT`，时间字段写为 `开发时间`，`功能说明` 使用中文具体功能描述，下一行补 `版本号：x.x`；如果当前对话明确要求其他格式，以当前对话要求为准。
- 处理写作任务时，先依据我提供的原始材料输出，不要脱离代码或实验要求空泛发挥。
- 只要安装、新增、删除、重命名、重构或调整 `skills` 下任意 skill，必须同步检查并按需更新本文件，以及 `skills/skill-maintainer/references/skill-maintainer-rules.md`。

## Skill 路由

下文的 `skills/` 相对于当前工具的配置根目录。Claude Code 从其 `CLAUDE.md` 同级的 `skills/` 读取。若需修改这些规则，回到 `ai-rules-hub/src/` 维护。

- 起草或修改中英文论文（含局部改写、润色、摘要、返修）时，动笔前先读 `skills/ieee-shared/SKILL.md` 及其指定的十篇论文结构总结和写作规则。未指定 IEEE 时也读取，按原稿、目标期刊或学校模板选用。只读文献、检索或纯排版无需触发。
- 英文论文专业术语核查与来源 CSV 用 `skills/ieee-shared` 的 `core/terminology-ledger.md`。IEEE 论文起草和论证重构（含建模、算法、神经网络、公式说明及仿参考论文改写）用 `skills/ieee-writing`，保留原意的改稿用 `skills/ieee-polishing`，标题、摘要和关键词用 `skills/ieee-abstract`。
- IEEE 实验与结果报告用 `skills/ieee-experiment`，制图用 `skills/ieee-figure`，IEEEtran 排版及 LaTeX 论文的公式编号链接检查用 `skills/ieee-latex`，引用核查用 `skills/ieee-citation`。
- IEEE 选刊和改投用 `skills/ieee-journal-match`，预审用 `skills/ieee-reviewer`，返修回复用 `skills/ieee-response`，投稿检查用 `skills/ieee-submission`。
- 中文内容读写、防乱码、中文抽取/转存/写回、可复制到 Word 或写入 LaTeX 源文件的中文材料：`skills/chinese-encoding-guard`
- 使用 LaTeX 编码撰写实验报告、课程论文、学术论文，且必须严格按给定模板生成、修改或验证 `.tex` 结构；也用于把学校模板抽取为可复用的通用 LaTeX 规则文档：`skills/latex-coding-report-requirements`
- 代码编写、改代码、工程整理、Python 项目搭建、路径管理、中文注释规范、README 与 requirements 整理、同目录 README 中代码原理公式与变量说明：`skills/code-project-rules`
- 版本化代码项目中稳定 `README.md`、追加式 `improve.md`、随输出同步的 `out/outreadme.md` 的职责划分、目录、链接和更新规则：`skills/code-project-rules`
- 公式字符表示/表达、对话公式渲染版与 LaTeX 版、Word/PPT 公式变量说明格式、同目录 README 公式字符规则：`skills/formula-character-expression`
- Git 暂存、提交、分支管理、远程 `origin` 配置、GitHub 推送/拉取、代理检查、推送超时、大文件入库、Git LFS、提交归因与项目级版本管理：`skills/git-github-remote-management`
- 实验报告、算法说明、论文解读中的公式内容解释、方法说明、实现逻辑概述、课程式技术说明、结果分析、README 式中文项目介绍：`skills/lab-report-writer`；公式字符格式参考 `skills/formula-character-expression`
- 在对话中解释公式、需要先给渲染公式再给 LaTeX 版本、并逐项解释变量：`skills/formula-character-expression`；如还需要课程式文字说明，再组合 `skills/lab-report-writer`
- 与代码位于同一文件夹的 `README.md` 中需要写代码原理公式、LaTeX 变量说明或 GitHub 可渲染公式：`skills/code-project-rules` + `skills/formula-character-expression`
- 学术报告、论文、摘要、结论、正式工科说明的降 AI 味、降模板化改写，以及指定标点与连接句式清理：`skills/academic-anti-ai-writing`
- 基于真实项目做本科论文大纲、证据映射、章节规划、配图规划、保留/重写范围判断：`skills/academic-paper-strategist`
- 基于真实项目和已有草稿完成本科论文正文重写、定稿整理、截图替换、最终交付；主要负责 Word/DOCX 定稿流，LaTeX 模板定稿流转交 `skills/latex-coding-report-requirements`：`skills/academic-paper-composer`
- 英文论文 PDF 中 Zotero 灰色下划线标注的英文单词、术语短语和整句标注提取，整理中文释义、音标、论文内例句、页码和标注次数，并输出指定位置的 CSV 词汇表：`skills/english-paper-vocabulary`
- 中文文献检索、论文筛选、合法全文获取、批量文献采集、DOI/PMID 查询、期刊指标核验、下载日志与 Zotero/BibTeX 整理：`skills/literature-downloader`
- 中文深度阅读单篇论文或小规模论文组，重建作者思路、拆解方法与实验、检查脆弱假设、设计最小复现和后续研究：`skills/paper-reading-zh`
- Word/docx、LaTeX 源文件、PowerShell 中文链路、高价值文件覆盖、批量替换、需要先复用稳定经验再动手的任务：`skills/recall-thinking`
- 新增、安装、删除、重命名、重构、同步或维护 `skills` 下任意 skill，以及沉淀经验到 skill：`skills/skill-maintainer`

## 常见组合

- 论文起草与修改先用 `ieee-shared` 核对贡献、方法、实验与结论，再按需要组合下列本科论文、语言、Word 或 LaTeX 规则。只改一段时限于指定范围。同一任务已读的参考可复用。默认 Cursor 项目中的 IEEE 规则若需相对路径资源，以本机 `%USERPROFILE%/.codex/skills/<对应技能名>/` 为基准。
- 代码任务涉及中文注释、中文 README、中文输出：`skills/code-project-rules` + `skills/chinese-encoding-guard`
- 版本化实验项目需要同步项目入口、改进日志和本次输出报告：`skills/code-project-rules` + `skills/chinese-encoding-guard`；输出报告涉及算法与结果分析时再加 `skills/lab-report-writer`，正式中文需降模板化时再加 `skills/academic-anti-ai-writing`
- LaTeX 实验报告、课程论文或学术论文任务要求严格复用学校模板、老师模板、现有 `.tex` 样式或固定框架时：`skills/latex-coding-report-requirements`
- Word/DOCX 定稿与 LaTeX 模板定稿分开处理：前者优先 `skills/academic-paper-composer` + `skills/chinese-encoding-guard` + `skills/recall-thinking`，后者优先 `skills/latex-coding-report-requirements` + `skills/chinese-encoding-guard`
- 同一任务同时涉及实验报告正文公式字符和同目录 README 公式时：`skills/formula-character-expression` + `skills/lab-report-writer` + `skills/code-project-rules`
- 只在对话框中展示和讲解公式，不写入文档时：`skills/formula-character-expression`；如还需要课程式技术说明，再加 `skills/lab-report-writer`
- 远程推送 GitHub、`git add`、`git commit`、`git push`、修改远端地址、处理代理/超时/大文件/提交归因等项目管理任务：`skills/git-github-remote-management`
- 实验报告、技术说明、正文公式字符或对话公式说明需要减少 AI 味：`skills/formula-character-expression` + `skills/lab-report-writer` + `skills/academic-anti-ai-writing` + `skills/chinese-encoding-guard`
- 论文从项目证据出发先规划再成稿：先 `skills/academic-paper-strategist`；Word/DOCX 定稿再用 `skills/academic-paper-composer`，LaTeX 模板定稿再用 `skills/latex-coding-report-requirements`；中文写回时加 `skills/chinese-encoding-guard`，高价值文件修改前加 `skills/recall-thinking`
- 查论文、批量筛文献、优先合法下载 PDF/HTML/XML 全文、整理 DOI/PMID/Zotero/BibTeX：`skills/literature-downloader`
- 文献工作流按“检索/全文获取 → 单篇深度阅读 → 中文成文或论文证据映射”衔接：`literature-downloader` → `paper-reading-zh` → `lab-report-writer` 或 `academic-paper-strategist`
- 先获取论文再做深度阅读，必须保留来源质量、版本和证据边界：`literature-downloader` + `paper-reading-zh`
- 深度论文阅读涉及公式、中文笔记或正式学术表达：`paper-reading-zh` + `formula-character-expression` + `chinese-encoding-guard`；需要课程式成文时再加 `lab-report-writer`，需要降模板化时再加 `academic-anti-ai-writing`
- 从已标注英文论文 PDF 提取灰色下划线英文单词、短语或整句标注并生成 CSV 词汇表：`skills/english-paper-vocabulary` + `skills/chinese-encoding-guard`
- Word/docx 或高价值文件修改同时含中文内容：`skills/chinese-encoding-guard` + `skills/recall-thinking`
- 安装或修改任意 skill 后，需要同步检查 `src/AGENTS.md` 的入口路由以及生成的 `AGENTS.md` 和 `CLAUDE.md`：`skills/skill-maintainer`
- 涉及 skill 的更新、下载、部署、Codex 或 Claude Code 用户级安装、Cursor 项目级安装时，优先使用：`skills/skill-maintainer`
- 涉及 skill 体系改完后的 `git add`、`git commit`、GitHub 同步、远端推送和推送失败排查时，优先组合使用：`skills/skill-maintainer` + `skills/git-github-remote-management`
- 涉及反思总结写回 skill、沉淀新经验、增添新 skill，或需要把 `src` 自动同步到 Codex、Cursor 项目或 Claude Code 时，优先使用：`skills/skill-maintainer`
- 新增 skill、重构 skill 结构或明显修改 skill 元信息时，优先使用：`skills/skill-maintainer`，并同时参考 `C:/Users/18030/.codex/skills/.system/skill-creator`
- 如果当前对话中的明确要求与 skill 规则冲突，以当前对话要求为准；如果仓库本地约束比 skill 更具体，优先遵守本地约束，再补充 skill 规则。
