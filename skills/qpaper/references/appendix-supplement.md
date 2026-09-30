# 附录与 Supplemental Material

## 共同观察

两篇主文件均包含正文 → bibliography → End Matter → 嵌入 SM 的边界；主文/附录用 `\emph{Title}---`，SM 用 sectioning、目录及 `S` 前缀。这是一种两篇共有的安排，不是新论文必须全部预生成的结构。对应源码位置见 [source-evidence.md](source-evidence.md)。

SM 首次出现时拼出 Supplemental Material (SM)，若采用来源论文的说明性文献项可用 `\cite{supp}`，随后指向具体章节 `\sref{sup:...}`。没有真实 `supp` 条目不要复制引用。

## 按目标选择一种组织方式

- **内嵌 SM**：所有标签可在同一文档中直接引用，需重置计数器并防止 hyperref 锚点重名。
- **独立 SM**：第一篇另有 `supplement.tex` 可供学习；第二篇源码包没有独立 SM 文件。这是可选工作流，不是两篇共同的源文件结构。
- **普通长论文附录**：若期刊要求 `\appendix` / `\section`，遵循期刊而非 End Matter 排版。

不要把同一补充内容既内嵌又独立输出而不说明哪份提交；从一种结构迁移到另一种要检查全部 labels、引用、计数器和 bibliography。

## 附录与编号

**编号有差异**：第一篇的 A/B 附录重置公式为 A1/B1，第二篇附录继续主文编号。A/B 不是共同要求。若目标采用第一篇的手工编号 profile，可用：

```latex
\setcounter{equation}{0}
\renewcommand{\theequation}{A\arabic{equation}}
\emph{Appendix A: Additional bounds}---...
```

后续附录有编号公式才按需重置；不能让 Appendix B 的公式继续显示 A。hyperref 下同时确保 `\theHequation` 唯一（例如按 A/B 前缀），仅改变显示格式并不会必然改变内部锚点。

## SM 计数器

公式、图、表、定理等采用 `S` 编号是共同习惯；重置**实际已定义并使用的**计数器，不要求两篇不同的 theorem 环境集合完全一致。

```latex
\setcounter{equation}{0}
\renewcommand{\theequation}{S\arabic{equation}}
\setcounter{figure}{0}
\renewcommand{\thefigure}{S\arabic{figure}}
\setcounter{table}{0}
\renewcommand{\thetable}{S\arabic{table}}
```

对 lemma / theorem / proposition / corollary / section 采用相同思路；对 conjecture 等只在已有环境需要时添加。嵌入模式下必须让 hyperref 的 `\theH...` 锚点也与正文区分；不推荐直接全局关闭 `pageanchor` 来掩盖所有重名问题。

[embedded_supplement.tex](../assets/snippets/embedded_supplement.tex) 是可选起点，检查它与目标文件的计数器定义兼容，不在最小主模板自动启用。

## 独立 SM 的编译与参考文献

模板假定文件名是 `main.tex`，`\externaldocument[main-]{main}` 读取相同工作目录中的 `main.aux`。重命名主文时修改该路径；使用 `-outdir` 时也须配置 aux 路径，不能只改 tex 文件名。

```bash
cd "$PAPER"
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
latexmk -pdf -interaction=nonstopmode -halt-on-error supplement.tex
```

在 SM 引入主文参考文献的模式里，主文可用 `\nocite{...}` 纳入只在 SM 出现的引用；若 SM 用独立文献列表，则需它自己的 bibliography 构建。先确定归属，检查遗漏和重复，不强制默认添加 `\nocite{*}`。

两篇 bibliography 附近有 TOC suppression 等本地处理；没有该目录结构时无需复制此 workaround。本项目模板不默认附上 End Matter、SM 或 bibliography TOC hack（工程设计，不是来源变化）。
