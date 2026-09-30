# 两篇论文：应该学习什么？

这是人类阅读入口。完整规则与源码证据只有一份，维护在可移植的 [qpaper skill](../skills/qpaper/SKILL.md) 中。

## 最有用的共同点

| 问题 | 汇总 | 详细说明 |
| --- | --- | --- |
| 符号怎么写？ | 按对象含义保持字体一致；用 bb/bf/ca/rm/scr 等族名封装重复记号。不能由宏名猜科学含义 | [符号与宏](../skills/qpaper/references/preamble-macros.md) |
| 引用怎么写？ | 普通引用 `\cite`；Ref./Refs. 按句法选择。Key 偏“姓氏线索 + 可选作者字母 + 两位年份”，区别于排版人名的“名字首字母 + 完整姓氏” | [引用与 BibTeX](../skills/qpaper/references/citation-bib.md) |
| label 怎么写？ | eq/thm/lem/pro/fig/tab/sup 等类型区分对象，描述性名称；用已有引用宏匹配对象与句法 | [标签与引用](../skills/qpaper/references/labels-refs.md) |
| 主文与证明怎么安排？ | 两篇主文用 em-dash 段落标题，长技术内容在 End Matter / SM，SM 有正式 sectioning 与 S 编号 | [结构](../skills/qpaper/references/style-guide.md)、[附录/SM](../skills/qpaper/references/appendix-supplement.md) |
| 图表怎么写？ | caption 解释对象、协议、参数和统计量，正确放 label；不限定原文图片名/宽度 | [图表与可选算法](../skills/qpaper/references/figures-tables-algorithms.md) |
| 怎么检查稿件？ | 先正确，再清楚、一致、简洁；格式建议不能改变数学内容 | [审阅清单](../skills/qpaper/references/review-checklist.md) |

## 最重要的差异

1. **Bra/ket**：第一篇 `physics`，第二篇 `mathtools` paired delimiters 与向量化 double-Dirac。共享语义，不共享全部接口。
2. **宏定义 ≠ 正文用法**：第二篇定义了 `bbF`、`bfx`、`GHZ` 等，但不代表正文使用；`fk` 等更不能变成必需符号表。
3. **附录编号**：第一篇给 A/B 公式重置；第二篇附录继续主文公式编号。不能要求所有稿件用 A1/B1。
4. **文献库**：第一篇有 `ref.bib`；第二篇官方包只有 `.bbl`。不能声称已比较它的原始 BibTeX 写法，也不能按文件顺序规定引用编号。
5. **包、图表、算法**：不同 preamble 和 table 实现；algorithm2e 是第一篇扩展，不是共同依赖。

逐项定义/使用证据、反例及精确路径/行号见 [源码对照表](../skills/qpaper/references/source-evidence.md)。新模板、无空格标签、跨文件引用前缀等“项目建议”另行标记，不冒充原文的共同事实。

## 学习顺序

先读相关主题指南，再沿证据表定位原文的一段定义、公式或句子；比较它在上下文中为什么这样写。写自己的稿件时先建立符号表和引用归属，再选宏/模板。想直接让 AI 应用这些约定，见 [跨项目使用说明](using-the-skill.md)。
