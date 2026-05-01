# Agent: QPaper — 量子物理论文 LaTeX 模板使用指南

## 概述

本指南记录了基于 [MQSECG.tex](MQSECG.tex) 和 [supplement.tex](supplement.tex) 总结的 LaTeX 写作规范与模板使用方法。后续撰写新论文时，可直接从 [template_main.tex](template_main.tex) 和 [template_supplement.tex](template_supplement.tex) 出发。

---

## 1. 文档类

```latex
\documentclass[aps,pra,twocolumn,nofootinbib,superscriptaddress,10pt,floatfix,longbibliography]{revtex4-2}
```

使用 `revtex4-2`，选项固定为 APS Physical Review A 的投稿格式。**不要修改这些选项**，除非投稿目标期刊不同。

---

## 2. 必须加载的宏包（按顺序）

```
float, minitoc, appendix (带 toc,page,header), physics, xfrac,
graphicx, subfigure, mathdots, amsfonts/amssymb/amsmath, bm,
mathrsfs, graphics/graphicx/epsfig, amsthm, csquotes (带
\MakeOuterQuote{"}), epstopdf, tikz, algorithm2e (带
ruled,linesnumbered), paralist, diagbox, enumitem (带 inline),
qcircuit, dsfont, hyperref
```

**补充材料（standalone supplement）注意项：**
- 额外添加 `xr` 包，并通过 `\externaldocument{<主文件名>}` 引用主文件
- **不需要** `hyperref` 和 `bm`

---

## 3. 页面边距

```latex
\addtolength{\textwidth}{-0.5in}
\addtolength{\oddsidemargin}{0.25in}
\addtolength{\evensidemargin}{0.25in}
```

固定配置，不要修改。

---

## 4. 自定义命令命名规范

### 4.1 单字母字体前缀（系统化命名）

每个字母独立定义一条命令，遵循严格的前缀约定：

| 前缀     | 字体         | 示例              | 含义           |
|----------|-------------|-------------------|----------------|
| `\bb`    | `\mathbb`   | `\bbZ` → ℤ        | 黑板粗体        |
| `\bf`    | `\mathbf`   | `\bfx` → **x**    | 粗体向量        |
| `\ca`    | `\mathcal`  | `\caH` → ℋ        | 花体/mathcal    |
| `\fk`    | `\mathfrak` | `\fkA` → 𝔄        | 哥特体/Fraktur  |
| `\rm`    | `\mathrm`   | `\rmd` → d        | 罗马正体        |
| `\scr`   | `\mathscr`  | `\scrA` → 𝒜       | 手写体/Script   |

**规则**：如果文章中用到了某个字母的某种字体，就必须为该字母定义对应的快捷命令。例如需要 `\mathbb{K}`，就定义 `\bbK`。不要直接在正文中写 `\mathbb{K}`。

### 4.2 重音符号前缀（描述性命名）

| 前缀 | 重音命令      | 示例                  |
|------|-------------|----------------------|
| `\b`  | `\bar`      | `\bQ` → Q̄           |
| `\h`  | `\hat`      | `\ho` → ô           |
| `\t`  | `\tilde`    | `\tW` → W̃           |
| `\o`  | `\overline` | `\ocaW` → overline(𝒲) |

### 4.3 命名操作符和对象

- **`\mathrm`** 用于多字母命名对象：`\GHZ`, `\Bell`, `\Stab`, `\Cl`, `\Var`, `\Sp`, `\NOT`, `\Pauli`, `\AKLT`
- **`\operatorname`** 用于数学运算符：`\spa` (span), `\supp` (support), `\diag` (diag), `\Sch` (Sch)
- **`\mathfrak`** 用于特殊对象：`\Ob` (𝔒), `\fkA` (𝔄)
- **`\mathbf`** 用于 `\score`
- **`\textit`** 用于算法术语：`\Ech` (Echelon), `\cut` (cut)

### 4.4 特殊宏

- `\proj{#1}` → `\ket{#1}\bra{#1}` — 投影算符
- `\half` → `½` (textstyle 分数)
- `\smallfrac[<分子>]{<分母>}` → textstyle 分数
- `\identity` → 𝟙 符号
- `\<` 和 `\>` → `\langle` 和 `\rangle`（覆盖了 LaTeX 原生命令）
- `\epsilon` → `\varepsilon`（已重定义）

---

## 5. 交叉引用命令（大小写对应句首/句中）

| 命令           | 输出                            | 用途              |
|----------------|--------------------------------|-------------------|
| `\eqref{}`     | `(\ref{})`                     | 仅括号            |
| `\eref{}`      | `Eq.~(\ref{})`                 | 句中引用公式       |
| `\Eref{}`      | `Equation~(\ref{})`            | 句首引用公式       |
| `\thref{}`     | `Theorem~\ref{}`               | 句中引用定理       |
| `\Thref{}`     | `Theorem~\ref{}`               | 句首引用定理       |
| `\thsref{}`    | `Theorems~\ref{}`              | 复数形式           |
| `\lref{}`      | `Lemma~\ref{}`                 | 引用引理           |
| `\Lref{}`      | `Lemma~\ref{}`（句首）          |                    |
| `\pref{}`      | `Proposition~\ref{}`           | 引用命题           |
| `\Pref{}`      | `Proposition~\ref{}`（句首）    |                    |
| `\coref{}`     | `Corollary~\ref{}`             | 引用推论           |
| `\fref{}`      | `Fig.~\ref{}`                  | 引用图             |
| `\Fref{}`      | `Figure~\ref{}`（句首）         |                    |
| `\fsref{}{}`   | `Figs.~\ref{} and \ref{}`     | 同时引用两张图      |
| `\tref{}`      | `Table~\ref{}`                 | 引用表             |
| `\Tref{}`      | `Table~\ref{}`（句首）          |                    |
| `\sref{}`      | `Sec.~\ref{}`                  | 引用章节           |
| `\aref{}`      | `Appendix~\ref{}`              | 引用附录           |
| `\eqsref{}{}`  | `Eqs.~(\ref{}) and (\ref{})`  | 同时引用两个公式    |
| `\rcite{}`     | `Ref.~\cite{}`                 | 引用参考文献        |
| `\rscite{}`    | `Refs.~\cite{}`                | 引用多篇参考文献    |

**大写版本**（如 `\Thref` vs `\thref`）仅在**句首**使用。正常行文中使用小写版本。

---

## 6. Label 命名规范

| 类型       | 前缀   | 示例                        |
|------------|--------|-----------------------------|
| 公式       | `eq:`  | `eq:meabudget_new`          |
| 章节       | `sec:` | `sec:introduction`          |
| 补充材料   | `sup:` | `sup:empiricalMeans`        |
| 图         | `fig:` | `fig:stabstatenorm1`        |
| 表         | `tab:` | `tab:nu`                    |
| 定理       | `thm:` | `thm:GlobalCl`              |
| 命题       | `pro:` | `pro:LocalCl`               |
| 引理       | `lem:` | `lem:WuWv`                  |
| 推论       | `cor:` | `cor:example`               |
| 算法       | `alg:` | `alg:sim_Clifford`          |

**规则**：
- 描述使用 camelCase 或 snake_case，保持一致性
- 不要用无意义的编号（如 `eq:1`），用有意义的描述

---

## 7. 定理环境

可用环境：`theorem`, `problem`, `lemma`, `proposition`, `definition`, `corollary`

证明使用：
```latex
\begin{proof}[Proof of \thref{thm:X}]
    ...
\end{proof}
```

---

## 8. 内容结构

### 8.1 主论文 ([template_main.tex](template_main.tex))

1. **标题、作者、affiliation、摘要** → `\maketitle`
2. **Introduction** — 以 `\emph{Introduction}---` 开头（APS 风格不使用 `\section`）
3. **正文各节** — 使用 `\emph{Section title}---` 格式
4. **Summary** — 总结与展望
5. **Acknowledgments** — 致谢
6. **Bibliography** — 参考文献（`\addcontentsline` 被抑制以去除目录中的参考文献条目）
7. **End Matter (附录)** — 如 A, B, C...
   - 每个附录重置方程计数器：`\setcounter{equation}{0}` 然后 `\renewcommand{\theequation}{A\arabic{equation}}`
8. **Supplemental Material**（嵌入在主文件末尾，所有计数器加 S 前缀）

### 8.2 补充材料 ([template_supplement.tex](template_supplement.tex))

1. 标题 + "Supplemental Material" 后缀
2. `\tableofcontents` 目录
3. S 前缀章节
4. 所有计数器重置并以 "S" 为前缀

---

## 9. 图表规范

- **单栏图**：`\begin{figure}[tb]`，宽度 `0.48\textwidth`
- **跨栏图**：`\begin{figure*}[tbp]`，宽度 `0.8\textwidth`
- **跨栏表**：`\begin{table*}`
- 标题以句号结尾
- 子图使用 `subfigure` 包

---

## 10. 算法环境 (algorithm2e)

```latex
\begin{algorithm}[tb]
\SetAlgoLined
\SetKwInOut{Input}{Input}
\SetKwInOut{Output}{Output}
\Input{...}
\Output{...}
...
\caption{...}
\label{alg:...}
\end{algorithm}
```

- 行内注释：`\tcp*{...}`
- 行后注释：`\tcp*[f]{...}`

---

## 11. 参考文献

- 文献文件：`ref.bib`
- 引用命令：`\bibliography{ref}`（放在 `\addcontentsline` 抑制之后）
- 引用风格：`\rcite{Key}` 产生 "Ref.~[N]"，`\rscite{K1,K2}` 产生 "Refs.~[N1,N2]"

---

## 12. Python 代码

- 使用 8 空格缩进（来自 `~/CLAUDE.md` 的全局规范）
- 项目元数据使用 `pyproject.toml`

---

## 13. 快速开始

1. 复制 [template_main.tex](template_main.tex) 作为主论文
2. 复制 [template_supplement.tex](template_supplement.tex) 作为补充材料（如需要独立文件）
3. 替换所有 `<...>` 占位符为实际内容
4. 按照上述命名规范添加新的 label 和命令
5. 如需新的数学符号命令，严格遵循前缀约定
