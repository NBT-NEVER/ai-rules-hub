# IEEE 参考文献格式全表（顺序编码制）

顺序编码制：按正文首次出现顺序编号；正文引用写 `[1]`，并列写 `[1], [3]–[5]`（en dash）。作者格式统一为 `F. M. Lastname`；超过 6 人用首位 + `et al.`【核：不同刊阈值表述略有差异】。以下格式为 IEEE 编辑部排版惯例，作者与题名用占位符，字段顺序与标点必须照抄。

## 1. 期刊论文

```
A. Author, B. Author, and C. Author, "Title of the paper," IEEE Trans. Mob. Comput., vol. 22, no. 4, pp. 2101–2114, Apr. 2023, doi: 10.1109/TMC.2022.0000000.
```

要点：刊名斜体缩写；卷（vol.）期（no.）页（pp.）月年齐全；DOI 推荐补全（`doi:` 后不留空格）。

## 2. 会议论文

```
A. Author and B. Author, "Title of the paper," in Proc. IEEE INFOCOM, London, U.K., 2023, pp. 1–10.
```

要点：`in Proc.`；会议名用官方缩写并保留 `IEEE` 前缀（若原名如此）；页码常为 `pp. 1–10` 形式；地点可选。

## 3. 专著

```
A. Author, Title of Book, 3rd ed. New York, NY, USA: Springer, 2020.
```

要点：书名斜体实词大写；版次在书名后；出版地：州/国：出版社。

## 4. 专著中的章节

```
A. Author, "Title of chapter," in Title of Book, 2nd ed. Boston, MA, USA: Academic, 2019, ch. 4, pp. 77–101.
```

## 5. 预印本（arXiv）

```
A. Author, "Title of the paper," 2023, arXiv:2301.00000.
```

要点：`arXiv:` 后为新式编号（YYMM.NNNNN）；已正式发表的优先引正式版。

## 6. 标准

```
IEEE Standard for Information Technology, IEEE Std 802.11-2020, 2021.
```

或带编号引用：`[1] IEEE Standard for ..., IEEE Std 802.11-2020, Feb. 2021.`

## 7. 专利

```
A. Inventor, "Title of the patent," U.S. Patent 1 234 567, Jan. 1, 2023.
```

要点：专利号数字每三位空格；国别前缀按实际（U.S. / Chinese / European Patent ...）。

## 8. 数据集

```
A. Author, "Name of the dataset," 2022. [Online]. Available: https://dx.doi.org/10.0000/xxxxx
```

要点：优先引数据集的正式 DOI 论文；仅引在线数据时给 `[Online]. Available:` + 访问路径。

## 9. 网页

```
Name of Organization, "Title of page," accessed Oct. 20, 2026. [Online]. Available: https://...
```

要点：必须给访问日期；组织名可作作者；避免引维基类可变页面。

## 10. 学位论文

```
A. Author, "Title of thesis," Ph.D. dissertation, Dept. Elect. Eng., Tsinghua Univ., Beijing, China, 2021.
```

要点：`Ph.D. dissertation` 或 `M.S. thesis`；院系与学校全称。

## 11. 常见期刊名缩写对照（IEEE 官方缩写）

| 全称 | IEEE 缩写 |
|---|---|
| IEEE Transactions on Mobile Computing | IEEE Trans. Mob. Comput. |
| IEEE Transactions on Industrial Informatics | IEEE Trans. Ind. Informat. |
| IEEE Internet of Things Journal | IEEE Internet Things J. |
| IEEE Transactions on Information Forensics and Security | IEEE Trans. Inf. Forensics Security |
| IEEE Journal on Selected Areas in Communications | IEEE J. Sel. Areas Commun. |
| IEEE Transactions on Wireless Communications | IEEE Trans. Wireless Commun. |
| IEEE Transactions on Signal Processing | IEEE Trans. Signal Process. |
| IEEE Transactions on Neural Networks and Learning Systems | IEEE Trans. Neural Netw. Learn. Syst. |

规则：缩写一律查 ISO 4 / IEEE 官方缩写表（每个 IEEE 期刊页面 "About journal" 处可查），不凭记忆造缩写；单词刊名不缩写（Nature, Science）。

## 12. 正误对照（20 条）

| # | 错 | 对 |
|---|---|---|
| 1 | `IEEE Transactions on Mobile Computing`（正文引用表未缩写） | `IEEE Trans. Mob. Comput.` |
| 2 | `et al` 或 `Et Al.` | `et al.`（斜体不必，句点必须有） |
| 3 | `pp. 1234-48` | `pp. 1234–1248`（起止页都全写，en dash） |
| 4 | `vol. 22, n. 4` | `vol. 22, no. 4` |
| 5 | `Apr, 2023` | `Apr. 2023`（月份缩写带句点，May/June/July 不缩写） |
| 6 | `"Title," In Proc. of INFOCOM` | `"Title," in Proc. IEEE INFOCOM` |
| 7 | 预印本写成期刊（无卷期页） | 明确标 `arXiv:2301.00000` |
| 8 | 书名只用首字母大写 | 书名实词大写（title case） |
| 9 | 论文题名首词后不大写 | 题名 sentence case，首词大写、专名大写 |
| 10 | `doi:10.1109/...` 缺少条目内位置随意 | 置于条目末尾，`doi: 10.1109/...` |
| 11 | 中文文献不译直接排 | 给英文译名 + 原语言标注（按刊要求）【核】 |
| 12 | `[1-5]` 连续压缩 | `[1]–[5]` 或列举 `[1], [3]–[5]` |
| 13 | 7 位作者全列 | 首位 + `et al.` |
| 14 | 同一条目作者分隔用 `&` | 逗号 + `and` |
| 15 | 会议无页码也无 DOI | 至少补 DOI 或论文集页码 |
| 16 | `IEEE Std` 与年份混乱 | `IEEE Std 802.11-2020, 2021`（标准号年≠发布年时分别写） |
| 17 | 网页无访问日期 | `accessed Mon. DD, YYYY.` |
| 18 | 期刊刊名漏斜体 | 刊名斜体，题名正体加引号 |
| 19 | 学位论文学校写缩写 | 学校全称 + 院系 + 城市 |
| 20 | 引用未读综述代替原始出处 | 引原始出处；确需转引明示 |
