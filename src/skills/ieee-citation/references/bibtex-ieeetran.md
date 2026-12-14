# BibTeX 与 IEEEtran.bst 字段映射与排错

`.bib` 是参考文献的唯一事实源；格式由 `IEEEtran.bst` 决定，`.bib` 里只需要字段正确。本文件给字段映射、条目类型选择与排错顺序。

## 1. 条目类型选择（最常见的错）

| 实际来源 | 正确类型 | 常见误用 |
|---|---|---|
| 期刊论文 | `@article` | 把会议论文写成 `@article`（无 vol/no 时报错） |
| 会议论文 | `@inproceedings` | 把期刊写成 `@inproceedings`；把 `booktitle` 写成 `journal` |
| 专著 | `@book` | — |
| 章节 | `@incollection` | 写成 `@inproceedings` |
| 预印本 | `@misc`（`eprint`/`archivePrefix`）或按刊惯例 | 编造假的卷期页 |
| 标准 | `@misc` + `howpublished`，或手写 `@techreport` 变体【核：bst 版本行为不同】 | — |
| 学位论文 | `@phdthesis` / `@mastersthesis` | — |

判断口诀：**有 journal 字段的是 `@article`，有 booktitle 的是 `@inproceedings`**。两者都报 `empty journal` 类警告时，多半是类型选错。

## 2. 字段映射（@article）

```bibtex
@article{key2023,
  author  = {Author, A. B. and Author, C. D. and Author, E. F.},
  title   = {Title of the Paper},
  journal = {IEEE Trans. Mob. Comput.},
  volume  = {22},
  number  = {4},
  pages   = {2101--2114},
  month   = apr,
  year    = {2023},
  doi     = {10.1109/TMC.2022.0000000}
}
```

- `author` 内用 `and` 分隔；"Lastname, F. M." 形式最稳（避免姓含空格被拆错）。
- `pages` 用 en dash：`2101--2114`。
- `month` 写三字母缩写宏（`apr`，不带花括号也不加句点），bst 会渲染为 `Apr.`。
- 期刊名**直接写 IEEE 官方缩写**入 `journal` 字段（对照 `ieee-reference-formats.md` 第 11 节），不要依赖 bst 缩写。
- 标题大小写保护：专有名词加花括号 `{MIMO}`，否则 bst 的小写化会破坏它。

## 3. 字段映射（@inproceedings）

```bibtex
@inproceedings{key2023b,
  author    = {Author, A. and Author, C.},
  title     = {Title of the Paper},
  booktitle = {Proc. IEEE INFOCOM},
  pages     = {1--10},
  year      = {2023}
}
```

`booktitle` 含 `Proc.`；不要重复写 `Proceedings of the`。

## 4. `[?]` 排错顺序

`[?]` 或 `(citation undefined)` 按序检查：

1. **编译链没跑全**：`pdflatex → bibtex → pdflatex → pdflatex`，缺一不可；只跑 pdflatex 永远是 `[?]`。
2. **`.blg` 文件**：bibtex 日志，逐行看 error（`I couldn't open style file`、重复 key、缺字段）。
3. **key 拼写**：`\cite{key2023}` 与 `.bib` 中 `key2023` 逐字符核对（大小写敏感）。
4. **`.bst` 缺失**：确认 `IEEEtran.bst` 在工程目录或 TEXMF 中；投稿工程应随附【核：部分刊要求提交 .bst/.cls 文件】。
5. **`\bibliography{refs}` 路径**：不含扩展名，多文件逗号分隔。

## 5. 常见警告与含义

| .blg / log 警告 | 原因 | 修法 |
|---|---|---|
| `empty year in ...` | 条目缺 `year` | 补全；不确定年份的条目回核验流程 |
| `empty journal in ...` | `@article` 缺 `journal`，或类型选错 | 改类型或补字段 |
| `I'm skipping whatever remains` | 条目内括号/逗号失衡 | 检查上一行标点 |
| `Repeated entry` | 同 key 两条 | 删或改名 |
| `Warning--to sort, author/editor is needed` | 缺 author | 补全 |

## 6. 与手写 thebibliography 的取舍

- 期刊投稿默认用 `.bib` + `IEEEtran.bst`（编号、排序、缩写自动处理）。
- 只有单两条引用或刊方要求手排时用 `thebibliography`；此时格式规则全部手工负责，逐条对照 `ieee-reference-formats.md`。
- 不要混用：`\bibitem` 与 `\bibliography` 同文档共存会导致编号混乱。
