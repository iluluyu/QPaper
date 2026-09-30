# 引用与文献库

共同使用习惯及差异见 [source-evidence.md](source-evidence.md)。引用格式应首先适配目标期刊；本 skill 不提供未经核实的文献条目。

## 按句法选择命令

| 意图 | 命令 | 示意 |
| --- | --- | --- |
| 文献支持具体事实/论述 | `\cite{Key}` | `Randomized measurements enable shadow estimation~\cite{HuangKP20}.` |
| 句子把文献当作 Ref. | `\rcite{Key}` | `The construction follows \rcite{Zhu17}.` |
| 句子指多篇 Refs. | `\rscite{Key1,Key2}` | `See \rscite{Zhu17,Webb16} for details.` |

其中 `\rcite` 展开为 `Ref.~\cite{...}`，`\rscite` 展开为 `Refs.~\cite{...}`。两篇普通 `\cite` 均合法；不要禁止。若命令不存在，可直接写 `Ref.~\cite{Key}`，或经允许加入宏，不能留下未定义命令。

例中 keys 是来源中的写法示意，并未放入空模板文献库；须先添加经核实的条目才能复制使用。避免 `Ref.~\rcite{Key}` 的重复词头。`as shown in [N]` 是可接受的旧文写法，润色时可建议 `as shown in Ref. [N]`，不能把句法偏好当编译错误。

两篇在单一 `\cite` 中组合多个 keys。源码有普通空格与 `~` 混用；新写作可采用 `claim~\cite{...}` 避免断行，这属于项目建议，不声称原文始终统一。标点要按目标期刊与句法放置，不能从样本推导“每次引用必须在标点前”的硬规则。

## 文献命名：分清 key、作者字段和排版结果

这三层不能混为一谈：`HuangKP20` 是源码中使用的句柄；`author` 保存作者身份；参考文献中的 `H.-Y. Huang` 是 bibliography style 生成的排版。作者-年份式 key **不意味着正文采用作者-年份引用**，这两篇正文仍是数字引用。

### 1. Key：姓氏线索 + 可选作者字母 + 两位年份

两篇共同的倾向可概括为：

```text
第一作者姓氏（全写或截短） + 可选的作者区分字母 + 年份后两位
```

第一篇更常用“截短姓氏 + 合作者姓氏首字母”：

| 实际 key | 作者 | 拆解 |
| --- | --- | --- |
| `Zhu17` | Huangjun Zhu | Zhu + 17 |
| `Gros06` | David Gross | Gros（Gross 的截短）+ 06 |
| `NielC10` | Michael A. Nielsen / Isaac L. Chuang | Niel + C(Chuang) + 10 |
| `KuenG15` | Richard Kueng / David Gross | Kuen + G(Gross) + 15 |
| `HuangKP20` | Hsin-Yuan Huang / Richard Kueng / John Preskill | Huang + K(Kueng) + P(Preskill) + 20 |
| `GrosNW21` | David Gross / Sepehr Nezami / Michael Walter | Gros + N(Nezami) + W(Walter) + 21 |
| `ChenYZF21` | Senrui Chen / Wenjun Yu / Pei Zeng / Steven T. Flammia | Chen + Y(Yu) + Z(Zeng) + F(Flammia) + 21 |

这里的 K/P、N/W 等通常是**合作者姓氏首字母**，不是其名字的首字母。例如 Richard Kueng 贡献的是 K，不是 R。短姓往往保留全写；较长姓常截短，但不存在“必须恰好四个字符”的统一算法。作者很多时可只保留部分作者字母，不要求涵盖全部作者。

第二篇更常见较简洁的“完整第一作者姓氏 + YY”，如 `Elben20`、`Eisert20`、`Kliesch21`、`Struchalin21`；即使有多位作者，也可以不带合作者字母。同时保留详细模式，例如 `HuangKP20`、`WangC24`（Wang / Cui）、`YiLZ26`（Yi / Li / Zhu）。

所以共同规律是“可读、紧凑的人名—年份线索”，而不是所有 key 都必须按第一篇的截短方式生成。第二篇还有 `YangCZ25`（作者含 Yang / Chen / Li / Zhu，略过 Li）、`chenZ24`、`DURT10` 等例外，不推导严格的作者序列或大小写规则。

**新项目建议（不是两篇共同硬规则）**：第一作者姓氏首字母大写、其余按正常拼写；区分字母用大写，年份用两位。选定简洁/详细模式后保持一致。同名同年不同论文可加 `a/b` 或清晰主题后缀；不要把不同论文合并。复合姓、重音字符和姓名前缀按已核实的身份处理，不能从机械截字推断作者。

年份通常对应论文年份，但已有 key 可能保留预印本/旧版本年份，也可能只是历史不一致：第一篇 `HuCY21` 的 `year` 是 2023，`BertHHI22` 的 `year` 是 2024。不能从 key 推定最终出版年份，也不能为匹配 key 而改错元数据。更新出版信息时可保留稳定 key，除非用户明确要求同步重命名全部引用。

### 2. 作者字段：真实姓名，姓与名分清

第一篇常用可明确解析的 BibTeX 格式：

```bibtex
author = {Huang, Hsin-Yuan and Kueng, Richard and Preskill, John},
year = {2020},
```

- 每名作者用 `姓, 名`；作者之间用 `and`，不是用逗号分隔所有作者。
- Key 里的姓氏缩写不带入 `author`：写 `Gross, David`，不是 `Gros, D`。
- 新条目建议保留经核实的完整姓名，让 style 缩写 given names；已有合法的姓名首字母条目不必机械重写。
- Key 的年份用 `20`，`year` 字段仍写完整 `2020`。
- 重音、连字符和复合姓是姓名的一部分，应保留，不能按 key 的 ASCII 简写改作者身份。

第二篇没有原始 `.bib`，这里只把上述 author 输入格式标为第一篇观察 + 新稿建议，不冒称两篇源码字段完全相同。

### 3. 排版后的人名：名字首字母 + 完整姓氏

第二篇 `.bbl` 明确展示 APS 风格，例如：

```text
H.-Y. Huang, R. Kueng, and J. Preskill
H. Zhu
```

这里 H.-Y./R./J. 是**given names 的首字母**，与 key 中 K/P 等 surname initials 不同。连字符名字保留连字符。是否列全作者、何时使用 et al.、连接符和标点由目标 bibliography style 决定；不要在所有 `author` 字段中手工删成第一作者 + et al.。

期刊文章的显示结构通常是：

```text
作者，文章标题，期刊缩写 卷号，起始页/文章号（四位年份）。
```

第二篇如 `Phys. Rev. A 96, 062336 (2017)`，其中卷号由 style 加粗，`062336` 是文章号，不是页码范围。第一篇的原始字段也使用期刊缩写及相应卷页/年份。书、学位论文、会议论文与 arXiv 条目按类型处理，不强套期刊格式。

### 4. 条目内容与一致性

1. 查核作者、标题、期刊、卷页/文章号、四位年份与 DOI 或 arXiv 标识，不根据 key 反填元数据。
2. 已发表论文优先核实并更新出版信息；保留预印本标识方便追踪。
3. 文章标题中的专名/缩写以 `{Clifford}`、`{GHZ}` 等 braces 保护；期刊缩写统一，如 `Phys. Rev. A`、`Phys. Rev. Lett.`、`PRX Quantum`。
4. `.bib` 中页码范围可保留 `1050--1057`；APS style 可能只显示起始页。不能为了模拟显示结果删掉完整范围。文章号的前导零应保留。
5. 不按“共同风格”强制 `ref.bib` 的物理条目顺序。最终排序/编号受 bibliography style 与引用过程影响。
6. `\nocite{...}` 可将 SM 独有的条目纳入共用主文 bibliography；不能据此添加未读、无关文献。

**来源边界**：第一篇有原始 `ref.bib`；第二篇只有 `OSEMMS.bbl`。Key 和实际排版可以直接核实，但后者不能反推成原始 BibTeX 字段方案。旧文 `journal={arXiv:...}` 是单篇实现，不要求新条目强制照抄；采用目标样式支持的 `eprint` / `archivePrefix` 等字段即可。

## Supplemental Material 引用

两篇用 `\cite{supp}` 引用说明性 SM 条目，并可在主文指向 `\sref{sup:...}`。只有确实有 SM 且期刊接受这种文献项时使用；无需 SM 的新模板不预置虚构 `supp` 条目。

不要写手工 `[1,2]` 数字列表：`\newcommand` 的 ref 宏、`\cite` 和真实 label/key 应共同维护引用。SM 参考文献归属需明确（共用主文列表或独立列表），详情见 [appendix-supplement.md](appendix-supplement.md)。
