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

## Keys 与 BibTeX

两篇都能看到紧凑作者-年份句柄，如 `HuangKP20`、`Zhu17`、`Gros06`。这是默认命名习惯，不要求重命名已有清晰一致的 keys。新增重名用清晰后缀，避免只因年份相同合并不同论文。

1. 查核作者、标题、期刊、卷页/文章号、年份与 DOI 或 arXiv 标识。
2. 已发表论文优先核实并更新出版信息；保留预印本标识方便追踪。
3. proper names / 缩写大小写以 `{Clifford}` 等 braces 保护；期刊缩写保持统一，如 `Phys. Rev. A`、`Phys. Rev. Lett.`、`PRX Quantum`。
4. 不按“共同风格”强制 `ref.bib` 的物理条目顺序。最终排序/编号受 bibliography style 与引用过程影响，BibTeX 文件顺序通常不决定首次引用编号。
5. `\nocite{...}` 可将 SM 独有的条目纳入共用主文 bibliography；不能据此添加未读、无关文献。

**来源边界**：第一篇有原始 `ref.bib`；第二篇下载包只有 `OSEMMS.bbl`。可以从 `.bbl` 验证渲染后的 key/期刊/标题格式，不能把它反推成两篇共同的 BibTeX 字段方案。旧文 `journal={arXiv:...}` 是单篇实现，不推荐为所有新条目强制照抄；采用目标样式支持的 `eprint` / `archivePrefix` 等字段即可。

## Supplemental Material 引用

两篇用 `\cite{supp}` 引用说明性 SM 条目，并可在主文指向 `\sref{sup:...}`。只有确实有 SM 且期刊接受这种文献项时使用；无需 SM 的新模板不预置虚构 `supp` 条目。

不要写手工 `[1,2]` 数字列表：`\newcommand` 的 ref 宏、`\cite` 和真实 label/key 应共同维护引用。SM 参考文献归属需明确（共用主文列表或独立列表），详情见 [appendix-supplement.md](appendix-supplement.md)。
