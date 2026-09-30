---
name: qpaper
description: Write and review quantum-information LaTeX using evidence-backed shared habits from the MQSECG paper and arXiv:2606.20003v1. Use for 论文写作、符号与字体、引用、标签、证明、图表、附录和补充材料, or initializing a manuscript. Preserve the target project's notation and journal requirements; do not impose either paper's topic-specific choices.
metadata:
  version: "0.2.0"
---

# QPaper：从两篇论文学习写作

本 skill 提供写作与审阅默认，不是强制的期刊模板，也不是两篇论文的科学结论摘要。详细规则均随 skill 打包；使用时不需要下载论文或访问原仓库。

## 工作流

1. 先读目标项目的 `AGENTS.md`、主文导言区、现有宏与文献库。确定是润色、审阅、补充符号/引用，还是初始化；能从现有文件判断就不重复询问。
2. 读 [style-guide.md](references/style-guide.md) 明确规则层级。期刊要求和用户指定的项目约定优先；不覆盖已有一致的记号。
3. 按任务加载，不把所有参考文档一次塞入上下文：
   - 符号、字体、宏/导言区 → [preamble-macros.md](references/preamble-macros.md)。
   - 文献与 BibTeX → [citation-bib.md](references/citation-bib.md)。
   - 标签与交叉引用 → [labels-refs.md](references/labels-refs.md)。
   - 图、表、算法 → [figures-tables-algorithms.md](references/figures-tables-algorithms.md)。
   - 附录/SM → [appendix-supplement.md](references/appendix-supplement.md)。
   - 审阅 → [review-checklist.md](references/review-checklist.md)。
   - 想追溯“为什么这样写” → [source-evidence.md](references/source-evidence.md)。
4. 修改前列出已有记号的语义与字体，检查新增宏是否冲突；文献元数据必须核实，绝不编造引用、DOI、定理或证明。
5. 只修改任务所需部分。报告位置、原因、建议；区分真实错误和可选风格建议。有 TeX 工具时编译并检查未定义引用；没有工具时明确未编译。

## 最重要的共同默认

- 反复出现的符号用语义一致的宏；`bb` / `bf` / `ca` / `rm` / `scr` 表达字体族，而不是规定每个字母必须表示什么。
- 普通参考文献用 `\cite{...}`；句法需要 **Ref.** / **Refs.** 时才用 `\rcite` / `\rscite`。不要重复写 `Ref.~\rcite`。
- 使用描述性 typed labels（`eq:`、`thm:`、`lem:`、`pro:`、`fig:`、`tab:`、`sup:`）；正文引用优先已有 `\eref`、`\thref` 等宏，注意句首形式。
- 公式是句子的一部分，标点随语法；符号先定义再使用，证明说明条件与依据。
- 两篇正文都有 `\emph{Title}---` 段落标题，SM 用正式 sectioning 与 `S` 编号；这是样本共同布局，不强迫其他期刊采用。

## 初始化（仅在用户需要时）

路径相对于 **本 SKILL.md 所在目录**，不相对于目标项目的当前工作目录。完整模板资产在 [assets](assets/)；新论文不复制 `src/` 中的作者、正文或参考文献。

```bash
# QPAPER_SKILL 指向本 SKILL.md 的父目录，PAPER 指向新的工作目录
mkdir -p "$PAPER"
cp -i "$QPAPER_SKILL/assets/template_main.tex" "$PAPER/main.tex"
cp -i "$QPAPER_SKILL/assets/qpaper-preamble.tex" "$PAPER/qpaper-preamble.tex"
cp -i "$QPAPER_SKILL/assets/ref.bib" "$PAPER/ref.bib"
# 需要独立 SM 才复制；externaldocument 默认指向 main
cp -i "$QPAPER_SKILL/assets/template_supplement.tex" "$PAPER/supplement.tex"
```

检查目标文件不存在或确认覆盖；无人值守环境不要默认覆盖。按目标期刊调整 documentclass，按论文实际需求添加宏包。模板是本项目设计的最小起点，不是两篇导言区的逐行交集。

## 边界

- **共同观察**、**单篇差异**、**项目建议**不得混写；证据区分“定义了宏”和“正文用了宏”。
- 不强制全部宏包、图宽、作者单位、`\GHZ` 等主题记号、bib 文件排序或每一个宏定义。
- 不把旧文 `physics` 与新文 `mathtools` 的 bra/ket 参数约定混用；先检查调用形式。
- 安装后的 skill 不依赖原仓库检查脚本。Python 可用于校验，不把初始化流程锁死在脚本上。
