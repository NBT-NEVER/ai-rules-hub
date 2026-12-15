# Skill Maintainer Rules

本文件是 `I:/STUDY/python/project/backup-test-cursor/ai-rules-hub` 这套共享 skill 规则仓库的权威维护规则。以后凡是新增、修改、重命名、安装、同步、部署、迁移自定义 skill，或把新经验写回 `recall-thinking`，都以本文件为准。

## 一、当前架构与单一真源

### 1. 仓库根目录

- `I:/STUDY/python/project/backup-test-cursor/ai-rules-hub`

### 2. 单一真源目录

- 全局入口源文件：`I:/STUDY/python/project/backup-test-cursor/ai-rules-hub/src/AGENTS.md`
- 自定义 skill 源目录：`I:/STUDY/python/project/backup-test-cursor/ai-rules-hub/src/skills`

### 3. 生成产物目录

- Codex 产物：`I:/STUDY/python/project/backup-test-cursor/ai-rules-hub/dist/codex`
- Cursor 产物：`I:/STUDY/python/project/backup-test-cursor/ai-rules-hub/dist/cursor`

- Claude Code 产物：`dist/claude/CLAUDE.md` 与 `dist/claude/skills/`

### 4. 安装目标

- Codex 安装目标：默认按当前机器的 `%USERPROFILE%/.codex` 自动判断，不再写死某个用户名目录
- Claude Code 用户级安装目标用 `local_claude_root` 指定。未保存时先用 `CLAUDE_CONFIG_DIR`，否则用 `%USERPROFILE%/.claude`。
- 默认 Cursor 项目级安装目标：按当前机器自动判断
  - 本机：`I:/STUDY/python/project/backup-test-cursor/cursor-workplace`
  - 远程电脑：`I:/PYTHON/OWN_PROJECT/backup-test-cursor/workplace`
- Cursor 项目级安装产物：`<ProjectPath>/AGENTS.md` 与 `<ProjectPath>/.cursor/rules`

### 5. 创建与元信息参考

- 新增或大改 skill 时，先读：`C:/Users/18030/.codex/skills/.system/skill-creator/SKILL.md`
- 修改 `agents/openai.yaml` 时，再读：`C:/Users/18030/.codex/skills/.system/skill-creator/references/openai_yaml.md`
- `.system/skill-creator` 是创建方法参考，不属于这套自定义 skill 源仓库，不要把它复制进 `src/skills`

### 6. 规则边界

- 只纳入自定义 skill，不纳入 `.system`。
- 以后只改 `src/`，不要手改 `dist/`，也不要手改已安装到 Codex、Claude Code 或 Cursor 项目里的受管产物。
- `.codex` 下的已安装 skill、副本规则、`AGENTS.md` 和其它受管产物都视为安装结果，不视为维护源；除读取 `.system/skill-creator` 一类系统参考外，不要把新的 skill 规则、反思总结或职责调整直接写进 `.codex`。
- 如果发现 `.codex` 中内容与 `src/` 不一致，应回到仓库根目录下的 `src/` 修正，再通过 `build -> install` 覆盖安装产物，而不是就地修改 `.codex`。
- 正确路径始终是：`src -> build -> dist -> install`。
- 以后凡是反思、总结、写回经验、修改 skill、重命名 skill、增添新 skill，都必须只改 `src/`，改完后自动执行默认同步脚本，把 `src` 更新到 Codex、默认 Cursor 项目和 Claude Code。用户指定目标时只更新选中的端。
- 入口脚本必须先判断当前是哪一台电脑，再自动选择该机器对应的仓库默认路径、Cursor 项目路径、Codex 和 Claude Code 配置根目录。

## 二、当前自定义 skill 清单与职责介绍

以后只要修改任意 skill，输出中都必须先列出当前受管 skill 清单，并对本次相关 skill 给出详细介绍，再说明修改动作。

当前受管自定义 skill：

- `academic-anti-ai-writing`
  负责学术报告、论文、实验报告、正式工科说明等中文正式文本的降模板化、降 AI 味、增强证据边界与工程细节表达。用户指定的标点和连接句式偏好放在该 skill 的 `references/anti-ai-writing-rules.md`，推荐示例与规则保持一致，清理时保留动作依赖、技术条件、数据和引用。
- `academic-paper-composer`
  负责基于真实项目和既有草稿完成本科软件/计算机类论文正文重写、Word/DOCX 定稿整理、截图替换、图表恢复和改稿说明；如果最终目标是 LaTeX 模板，应把 `.tex` 结构和编译验证交给 `latex-coding-report-requirements`。
- `academic-paper-strategist`
  负责基于真实项目证据规划本科软件/计算机类论文的大纲、证据映射、章节重写范围、配图方案和最终格式路径，需区分 Word/DOCX 定稿流与 LaTeX 模板定稿流。
- `chinese-encoding-guard`
  负责中文读写、防乱码、UTF-8 约束、中文中间文件链路与临时目录管理，覆盖 Word/DOCX、Markdown、纯文本和 LaTeX 源文件。
- `code-project-rules`
  负责 Python 项目结构、路径管理、中文注释、requirements、工程交付规范，以及版本化项目中稳定 `README.md`、追加式 `improve.md`、随输出同步的 `out/outreadme.md` 三类文档职责；同时负责项目 Markdown 中代码原理公式、LaTeX 变量说明和 GitHub 可渲染公式规则。
- `english-paper-vocabulary`
  负责从 Zotero 标注的英文论文 PDF 中提取灰色下划线英文单词、术语短语和整句标注，整理中文释义、音标、论文内例句、页码和标注次数，并按论文名输出指定位置的 CSV 词汇表。
- `git-github-remote-management`
  负责 Git 暂存、提交、分支、远端仓库、GitHub 推送/拉取、代理检查、超时处理、大文件推送策略、Git LFS 取舍，以及 Cursor attribution 清理与禁用规则。
- `formula-character-expression`
  负责公式字符表示/表达、对话中公式的完全渲染版与 LaTeX 版顺序、Word/PPT LaTeX 版选择逻辑、变量解释格式，以及同目录 README 中 GitHub 可渲染公式规则的转接说明。
- `ieee-shared`
  负责中英文论文起草与修改的共同入口。先读 `references/00_十篇论文结构性总结与写作参考.md` 与 `references/manuscript-rules.md`，核对研究证据、节次安排与结论范围。非 IEEE 稿件保留目标模板和原有论文技能的职责。
- `ieee-writing`
  负责 IEEE 全稿或单节起草、论证重构与贡献证据映射，按实际研究选择结构。本地增补 `references/model-algorithm-from-reference.md`：仿参考论文改写系统模型与算法两节，逐段逐句判断能用、改写或舍弃，写全决策变量、约束、目标、算子与自适应层的公式，按 where 从句逐式讲解变量（不设 Nomenclature）。
- `ieee-polishing`
  负责 IEEE 既有正文润色、翻译、压缩与主张强度核对，保留技术含义、符号、数字与引用。
- `ieee-abstract`
  负责标题、摘要和 Index Terms 的起草与修改，核对正文证据和结论。
- `ieee-experiment`
  负责实验设计、基线公平性、消融、统计报告和结果表组织。
- `ieee-figure`
  负责论文图件设计、尺寸、分辨率与灰度检查，保留配套检查脚本。
- `ieee-latex`
  负责 IEEEtran 排版、页数审计与浮动体问题，明确给定的模板仍优先。
- `ieee-citation`
  负责 IEEE 数字引用、BibTeX 格式、题录与引文核查。
- `ieee-journal-match`
  负责选刊、稿件与期刊范围匹配及改投方案。
- `ieee-reviewer`
  负责投稿前模拟审稿，按方法、实验和写作定位风险。
- `ieee-response`
  负责逐条回复审稿意见、修订说明、编辑信和修订位置追踪。
- `ieee-submission`
  负责投稿材料、伦理披露和提交前的合规核查。
- `lab-report-writer`
  负责实验报告、算法说明、论文解读、README 式项目介绍、方法说明、实现逻辑概述和结果分析等中文说明性技术写作；深度论文先消费 `paper-reading-zh` 的阅读判断卡；涉及公式字符表示、渲染版与 LaTeX 版顺序、Word/PPT 格式选择时转接 `formula-character-expression`。
- `latex-coding-report-requirements`
  也适合把学校模板抽取为可复用的通用 LaTeX 规则文档，并把这类长期规则沉淀到对应 `references/`。
  负责使用 LaTeX 编码撰写实验报告、课程论文、学术论文等场景下的模板约束；重点保证严格按照用户给定模板、现有 `.tex` 文件、学校格式或固定框架生成、修改和验证 LaTeX 代码，而不是擅自改成通用结构；同时明确 Word/DOCX 工作流不套用到 LaTeX 源文件。
- `literature-downloader`
  负责中文文献检索、论文筛选、合法全文获取、批量采集、DOI/PMID 查询、影响因子/分区核验、下载日志整理，以及 Zotero/BibTeX 相关整理；深度阅读前产出题录卡和全文状态；明确禁止绕过付费墙或盗版下载。
- `paper-reading-zh`
  负责中文深度阅读单篇论文或小规模论文组，重建作者思路、解释方法机制、按问题链核对实验、识别脆弱假设、设计最小复现和最强反例，并提出有证据边界的后续研究；接收 `literature-downloader` 的题录卡和全文状态，不复制下载脚本；需要成文时把阅读判断卡交给 `lab-report-writer`，需要本科论文证据映射时交给 `academic-paper-strategist`。
- `recall-thinking`
  负责复用长期经验、踩坑记录、核验方法和稳定操作链路，包括 Word/DOCX、LaTeX 源文件、中文写回、PowerShell 链路和高价值文件修改。
- `skill-maintainer`
  负责维护整套 skill 体系本身，包括命名、分层、GitHub 仓库、构建脚本、安装脚本、同步部署流程、新 skill 的正确源目录落点，以及把新经验回写到 `recall-thinking`；在新增或大改 skill 时要联动参考系统 `skill-creator`。

文献相关 skill 采用三段式职责链：`literature-downloader` 解决“找到并合法取得材料”，`paper-reading-zh` 解决“形成可核验的阅读判断”，`lab-report-writer` 或 `academic-paper-strategist` 解决“按目标文档写出或映射这些判断”。除非未来出现共同脚本、共同输入和共同输出，不能仅因主题相近就把三者合成一个 skill。

### 论文写作技能组的分工与合并原则

论文写作类 skill 按“写什么、写给谁、用什么格式”分工，不按主题相近合并。

| 任务 | 入口 skill | 不属于它的内容 |
|---|---|---|
| 整稿或单节的结构、贡献与证据映射 | `ieee-shared`、`ieee-writing` | 模型与算法两节的逐式写法 |
| 模型与算法两节仿参考论文改写、公式与变量讲解 | `ieee-writing`（`references/model-algorithm-from-reference.md`） | 摘要、润色 |
| 标题、摘要、Index Terms | `ieee-abstract` | 正文章节 |
| 既有英文正文的润色、翻译、压缩 | `ieee-polishing` | 新起草的论证 |
| 中文说明性文字、实验报告、算法说明 | `lab-report-writer` | 英文期刊稿 |
| 中文正式文本降模板化 | `academic-anti-ai-writing` | 英文稿 |
| 本科论文从项目证据出发的规划与 Word 定稿 | `academic-paper-strategist`、`academic-paper-composer` | 英文期刊稿 |
| 严格按模板的 `.tex` 文件 | `latex-coding-report-requirements` | 内容写作 |

合并判断：只有出现共同脚本、共同输入和共同输出时才合并。IEEE 十一个原名技能及 `ieee-shared` 为上游导入，按下一节保持原名，不并入其他 skill，也不在其外另建同类写作 skill。本地新增的写作规则以 reference 形式并入对应 IEEE 技能，并在 `manifest.yaml` 或 `SKILL.md` 登记读取条件。`academic-paper-strategist` 与 `academic-paper-composer` 是规划到定稿的前后两步，各自带不同的 references 和检查步骤，也保持独立。新增的写作类能力先判断能否并入上表已有行，放不进时再新建 skill。

### IEEE 技能组的维护

上游为 [NBUSAI-INSSLab/ieee-trans-skills](https://github.com/NBUSAI-INSSLab/ieee-trans-skills)，导入版本见 `ieee-shared/references/manuscript-rules.md`。保留 11 个原名技能及同级 `ieee-shared` 共享资源目录。共享目录增加本地 `SKILL.md`，供构建脚本识别并作为论文通用入口。保留上游 MIT 许可、共享模板、规则、期刊资料、脚本与各技能依赖的相对路径。

本地增补文件（`ieee-shared/references/00_十篇论文结构性总结与写作参考.md`、`ieee-writing/references/model-algorithm-from-reference.md`）不来自上游，更新时保留。

更新时合并本地入口和读取规则，保留 `ieee-writing`、`ieee-polishing` 的 `always_load` 及专项技能改文前的读取提示。十篇总结是从 `papers-LaTex/src/PDF/format/` 导入的完整快照，更新该参考时以用户指定版本核对内容和哈希。不要用上游目录覆盖本地增补。检查跨目录链接、清单路径及默认 Cursor 项目借用的本机 Codex 资源后按标准流程部署。

## 三、各层职责

### 1. `src/AGENTS.md`

作用：

- 存放长期全局约束
- 存放常见场景到 skill 的入口路由
- 指明哪些场景优先命中哪些 skill

不要写入：

- 单个 skill 的大段细则
- 构建脚本实现细节
- 某类规则的完整 references 内容
- 公式排版模板、变量解释样式、MathType 对应 LaTeX 行序这类具体输出格式

### 2. `src/skills/<skill>/SKILL.md`

作用：

- 定义 skill 名称
- 定义触发描述
- 定义命中后的读取入口

要求：

- 重点描述“什么时候该用这个 skill”
- 不要把所有长期细则堆进这里
- 触发描述需要覆盖相邻高频场景，避免写得过窄

### 3. `src/skills/<skill>/references/*-rules.md`

作用：

- 存放该 skill 的长期细则
- 作为真正的维护主文件

要求：

- 职责单一
- 便于长期人工维护
- 不混入无关 skill 的规则
- 像论文公式解读、变量说明顺序、LaTeX 代码区分离这类长期输出模板，应优先放在对应 skill 的 `references/*-rules.md`
- 公式字符表示/表达、对话公式双版本展示、Word/PPT LaTeX 选择逻辑和变量说明格式放入 `formula-character-expression`；实验报告、论文解读和算法说明的正文解释仍放入 `lab-report-writer`；版本化项目的 `README.md`、`improve.md`、`out/outreadme.md` 职责和 GitHub Markdown 公式落地规则放入 `code-project-rules`，公式字符规则由 `formula-character-expression` 转接并保持一致；如入口命中范围发生变化，同步更新 `src/AGENTS.md`

### 4. `src/skills/<skill>/agents/openai.yaml`

作用：

- 保留 Codex 侧 UI 元信息
- 作为源仓库中该 skill 的元数据组成部分

### 5. `scripts/*.ps1`

作用：

- 根目录入口脚本负责完成本机同步、跨机器部署和 GitHub 发布
- `scripts/core` 下的底层脚本负责构建与安装
- 不承载 skill 业务规则文本

## 四、修改时的基本判断规则

预读要求：

- 只要任务是新增、重构或明显修改某个 skill，先读取：
  - `src/skills/skill-maintainer/SKILL.md`
  - `C:/Users/18030/.codex/skills/.system/skill-creator/SKILL.md`
- 只要任务会修改 `agents/openai.yaml`，再读取：
  - `C:/Users/18030/.codex/skills/.system/skill-creator/references/openai_yaml.md`

1. 如果是长期全局约束或总入口路由，改 `src/AGENTS.md`。
2. 如果是某个 skill 的触发范围、适用场景、入口说明，改该 skill 的 `SKILL.md`。
3. 如果是某个 skill 的长期细则，改该 skill 的 `references/*-rules.md`。
4. 如果是 Codex 展示名称或界面元信息，改该 skill 的 `agents/openai.yaml`。
5. 如果是构建、安装、同步、部署流程，改 `scripts/*.ps1`，必要时同步更新本文件。
6. 如果是 Python 文件头、开发者署名等长期代码写作约定，至少同时检查并按需更新：
   - `src/AGENTS.md`
   - `src/skills/code-project-rules/references/coding-rules.md`
   - 本文件
   - 如果格式发生变化涉及字段名、功能说明写法或版本号行，也按同一类长期文件头约定处理
7. 如果是自定义 skill 名称、目录结构或职责变化，同时更新：
   - `src/AGENTS.md`
   - 对应 skill 的 `SKILL.md`
   - 必要时相关 skill 的 `references/*-rules.md`
   - 本文件
8. 如果是从外部仓库安装 skill 进入这套受管体系，同时检查：
   - 目录名是否与 skill 的规范名称一致
   - 是否需要保留或清理无关的仓库辅助文件
   - `src/AGENTS.md` 是否需要补充入口路由
   - 当前受管 skill 清单是否需要补充该 skill
9. 如果是本轮经验、踩坑、错误路径、验证方法的长期沉淀，由本 skill 负责流程控制，并把内容写到：
   - `src/skills/recall-thinking/references/recall-rules.md`

## 五、修改 skill 时的输出要求

只要任务涉及 skill 的新增、删除、重命名、安装、修改、同步、下载或部署，输出中必须包含以下内容：

1. 当前受管 skill 清单。
2. 与本次任务直接相关的 skill 详细介绍。
3. 修改了哪些文件。
4. 为什么应该修改这些文件而不是其它层。
5. 新增、删除或改写了哪些规则。
6. 如果涉及重命名、结构调整或职责调整，如何同步更新了 `src/AGENTS.md` 和本文件。
7. 如果涉及部署，说明构建结果、实际选择的安装目标及验证情况。

## 六、标准工作流

### 0. 新增 skill 的正确落点、流程与同步链路

1. 先读取 `src/skills/skill-maintainer/SKILL.md` 与 `C:/Users/18030/.codex/skills/.system/skill-creator/SKILL.md`。
2. 如果会新建或修改 `agents/openai.yaml`，再读取 `C:/Users/18030/.codex/skills/.system/skill-creator/references/openai_yaml.md`。
3. 新 skill 的唯一正确源目录落点是：`I:/STUDY/python/project/backup-test-cursor/ai-rules-hub/src/skills/<skill-name>`。
4. 不要把新 skill 直接创建到 `dist/`、`C:/Users/18030/.codex/skills`、`<ClaudeRoot>/skills`、`<ProjectPath>/.cursor/rules` 或任何已安装产物目录。
5. 目录结构至少包含 `SKILL.md`；如有需要，再补 `agents/openai.yaml`、`references/`、`scripts/`、`assets/`。
6. 如果 skill 来自外部仓库，先检查目录名是否应与 `SKILL.md` frontmatter 中的 `name` 对齐；默认应优先对齐，除非用户明确要求保留外部仓库名。
7. 如果新增 skill 改变了常见入口路由、职责边界或维护说明，同时更新：
   - `src/AGENTS.md`
   - `src/skills/skill-maintainer/references/skill-maintainer-rules.md`
8. 完成 `src/` 修改后，立即运行 `scripts/update-from-src.ps1`。
9. 默认同步链路始终是：`src -> scripts/core/build/build.ps1 -> dist -> scripts/core/install/install-codex.ps1 / scripts/core/install/install-cursor-project.ps1 / scripts/core/install/install-claude.ps1`。
10. 只有在确认本地同步和安装产物都正确后，才按需要继续 Git 提交或 GitHub 推送。

### 1. 本机修改并本地生效

1. 只修改 `src/` 下的源文件。
2. 运行默认同步脚本 `scripts/update-from-src.ps1`。
3. 本机默认维护时选择 `7` 一次构建并更新三端。按用户指定的范围部署时只执行对应安装步骤。
   - `scripts/core/build/build.ps1`
   - `scripts/core/install/install-codex.ps1`
   - `scripts/core/install/install-cursor-project.ps1`，目标为选定的 Cursor 项目路径
   - `scripts/core/install/install-claude.ps1`，目标为选定的 Claude Code 配置根目录
4. 只有在确实需要覆盖其它 Cursor 项目时，才额外手动执行 `scripts/core/install/install-cursor-project.ps1 -ProjectPath <其它项目路径>`。

### 2. 发布到 GitHub

1. 完成本地修改与必要验证。
2. 运行 `scripts/github-push.ps1 -CommitMessage "update skill xxx"`。
3. 进入 Git 暂存、提交、推送、代理排查、超时排查、大文件判定或提交归因清理阶段时，同时参考 `git-github-remote-management`。
4. `github-push.ps1` 必须自动完成：
   - `scripts/update-from-src.ps1`
   - `git add .`
   - `git commit`
   - `git push`
5. 如果工作区没有可提交的变化，脚本应停止提交并明确提示。

### 3. 另一台机器拉取并部署

第二台机器仓库路径固定为：

- `I:/PYTHON/OWN_PROJECT/backup-test-cursor/ai-rules-hub`

第二台机器默认 Cursor 项目路径固定为：

- `I:/PYTHON/OWN_PROJECT/backup-test-cursor/workplace`

标准动作：

1. `git pull`
2. 运行 `scripts/core/build/build.ps1`
3. 如果该机安装了 Codex，运行 `scripts/core/install/install-codex.ps1`
4. 如果要让默认 Cursor 项目生效，可直接运行 `scripts/pull-and-deploy.ps1`。
5. 如果要让其它 Cursor 项目生效，运行 `scripts/core/install/install-cursor-project.ps1 -ProjectPath <项目路径>`
6. `scripts/pull-and-deploy.ps1` 必须先自动判断当前机器，再套用该机器对应的默认路径。

### 4. Cursor 项目级安装

当前约定只做 Cursor 项目级安装，不做全局覆盖所有项目。

安装目标：

- `<ProjectPath>/AGENTS.md`
- `<ProjectPath>/.cursor/rules/*.mdc`

规则：

- 由 `dist/cursor/project-template` 统一生成
- 安装脚本负责覆盖本仓库管理的规则文件
- 不手改项目中的生成产物，改动应回到 `src/`
- 根目录入口脚本保留分层，底层构建与安装脚本统一收纳到 `scripts/core` 分类目录。

### 5. Claude Code 用户级安装

- 从 `src/AGENTS.md` 生成 `dist/claude/CLAUDE.md`。安装时只更新用户 `CLAUDE.md` 内的 `ai-rules-hub` 标记区块，保留区块外个人指令。标记缺失一侧或重复时停止。
- 保留完整技能目录和相对引用。只替换或清理本仓库用 `.ai-rules-hub-managed` 标记的技能。保留无关技能、插件和设置，遇到同名个人技能或目标链接则停止。不要把个人文件放入受管技能目录。
- 通过 `scripts/tests/claude.ps1` 在隔离目录回归菜单组合、重复更新、个人内容保留及同名冲突。

## 七、自动执行与双渠道更新逻辑

### 1. 默认自动执行脚本

- 默认脚本：`scripts/update-from-src.ps1`
- 默认用途：只要 `src/` 中任何受管 skill 或 `src/AGENTS.md` 发生变化，就把最新规则自动同步到本机 Codex、默认 Cursor 项目与 Claude Code。菜单 1、2、3 保留 Codex、Cursor、两者同步，4 为 Claude Code，5 和 6 分别为 Codex 或 Cursor 加 Claude Code，7 为三端同步。
- 默认目标按机器自动判断：
  - 本机：
    - Codex：`%USERPROFILE%/.codex`
    - Claude Code：`%USERPROFILE%/.claude`（可按配置更改）
    - Cursor：`I:/STUDY/python/project/backup-test-cursor/cursor-workplace`
  - 远程电脑：
    - Codex：`%USERPROFILE%/.codex`
    - Claude Code：`%USERPROFILE%/.claude`（可按配置更改）
    - Cursor：`I:/PYTHON/OWN_PROJECT/backup-test-cursor/workplace`

### 1.1 GitHub 发布脚本

- 发布脚本：`scripts/github-push.ps1`
- 用途：在本机完成默认同步后，把当前仓库暂存、提交并推送到 GitHub。
- 若任务重点进入 Git 版本管理、远端推送、代理排查、超时排查、大文件策略或 Cursor attribution 处理，同时参考 `git-github-remote-management`。
- 默认顺序：
  - `update-from-src.ps1`
  - `git add .`
  - `git commit`
  - `git push -u origin <当前分支>`

### 2. 渠道一：skill 更新渠道

适用场景：

- 新增 skill
- 修改已有 skill
- 重命名 skill
- 调整 skill 触发描述、规则细则、脚本、路由

执行逻辑：

1. 先按预读要求读取 `skill-maintainer` 与系统 `skill-creator`；如涉及 `openai.yaml`，再读 `openai_yaml.md`。
2. 判断本次需求属于 `SKILL.md`、`references/*-rules.md`、`agents/openai.yaml`、`src/AGENTS.md` 还是 `scripts/*.ps1`。
3. 只修改 `src/`。
4. 修改后立即执行 `scripts/update-from-src.ps1`。
5. 核对所选目标的安装目录和入口，三端同步时检查 Codex、Cursor 项目和 Claude Code。
6. 如需长期保留，再执行 Git 提交与推送。

### 3. 渠道二：反思总结渠道

适用场景：

- 用户要求“总结经验到 skill”
- 用户要求“把这次踩坑沉淀下来”
- 用户要求“把反思写回长期规则”

执行逻辑：

1. 优先读取 `src/skills/recall-thinking/references/recall-rules.md`。
2. 把经验主内容写回 `src/skills/recall-thinking/references/recall-rules.md`。
3. 如果这次反思改变了维护方式、同步方式、触发范围或部署规则，再同步修改：
   - `src/skills/skill-maintainer/SKILL.md`
   - `src/skills/skill-maintainer/references/skill-maintainer-rules.md`
   - 必要时 `src/AGENTS.md`
4. 修改后立即执行 `scripts/update-from-src.ps1`。
5. 再说明这次经验属于“仅经验扩充”还是“经验扩充 + 维护流程变更”。

## 八、构建与安装约束

1. `scripts/core/build/build.ps1` 只负责从 `src/` 生成 `dist/`，不直接安装到用户目录。
2. `scripts/core/install/install-codex.ps1` 只负责安装到 `C:/Users/18030/.codex`。
3. `scripts/core/install/install-cursor-project.ps1` 只负责安装到指定 Cursor 项目。
4. `scripts/core/env/resolve-machine-context.ps1` 负责判断当前是哪一台电脑，并返回对应默认路径。
5. `sync-local.ps1` 与 `update-from-src.ps1` 负责串联本机构建与安装。
6. `update-from-src.ps1` 应作为默认入口，优先用于 skill 更新与反思总结后的自动部署。
7. `github-push.ps1` 负责串联默认同步与 GitHub 发布，不应绕过 `update-from-src.ps1` 直接推送未同步的源改动。
8. 产物目录 `dist/` 允许被重建覆盖，不应手工维护。
9. `scripts/core/install/install-claude.ps1` 负责用户级 Claude Code 规则区块和技能安装。
10. 如果 skill 被重命名，安装脚本应负责清理旧的受管目录，例如从 `codex-skill-maintainer` 迁移到 `skill-maintainer`。
11. 删除或重命名 skill 后，三端安装脚本自动清理旧产物。Claude Code 按 `.ai-rules-hub-managed` 标记识别。Codex 和 Cursor 项目没有目录内标记，改在目标目录写 `.ai-rules-hub-installed.json`（Codex 在 `skills/`，Cursor 在 `.cursor/rules/`），记录本脚本上次装入的名字，下次安装时只删除“上次装入、本次清单已不含”的项，个人 skill 和项目自有规则不受影响。该文件由脚本维护，不要手改。首次运行没有状态文件，不会清理更早遗留的旧产物，这类旧产物需手动删除一次。

## 九、必须同步更新本文件的场景

以下任一情况发生时，必须同步检查并按需更新本文件：

- 新增自定义 skill
- 从外部仓库安装自定义 skill
- 删除自定义 skill
- 重命名自定义 skill
- 调整 skill 职责定位
- 调整新增 skill 的默认落点、标准目录结构或预读要求
- 修改 `src -> dist -> install` 这条链路
- 增加、删除或重构构建与安装脚本
- 修改默认自动部署入口或默认 Cursor 项目路径
- 改变 Codex、Cursor 或 Claude Code 的安装策略
- 调整 Python 文件头中的默认开发者署名或其他长期文件头约定
- 调整 Python 文件头中的时间字段名、功能说明格式或版本号行规范

## 十、禁止项

1. 不要直接手改 `dist/`。
2. 不要直接手改 Codex、Cursor 或 Claude Code 中受管 skill 的安装产物，除非是在调试安装脚本且之后会回写 `src/`。
3. 不要把 `.system` 技能混入这套自定义规则仓库。
4. 不要在没有同步更新 `src/AGENTS.md` 与本文件的情况下重命名或重构 skill。
5. 除非用户明确要求，否则不要推送到 GitHub；需要推送时优先使用 `scripts/github-push.ps1`。
