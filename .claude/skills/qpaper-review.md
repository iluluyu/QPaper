---
name: qpaper-review
description: "中文版 QPaper LaTeX 写作规范审阅技能。用于检查量子物理论文是否符合 MQSECG.tex 模板的全部约定，包括自定义命令命名、交叉引用、label、参考文献key、图表格式、定理证明环境、附录与补充材料结构等。USE FOR: 审阅 .tex 文件、检查命名规范、验证格式一致性、人工对照检查。DO NOT USE FOR: 一般性 LaTeX 问题、Python 代码审查。"
metadata:
  author: iluluyu
  version: "1.0.0"
---

# QPaper 写作规范审阅（中文版）

基于 [MQSECG.tex](../../MQSECG.tex) 和 [supplement.tex](../../supplement.tex) 的全部细节规范。
用于写作/修改后的人工检查和审阅。

---

## 1. 文档类（不可修改）

```latex
\documentclass[aps,pra,twocolumn,nofootinbib,superscriptaddress,10pt,floatfix,longbibliography]{revtex4-2}
```

短论文可省略 `longbibliography`。

---

## 2. 宏包加载顺序

```
float → minitoc → appendix[toc,page,header] → physics → xfrac →
graphicx → subfigure → mathdots → amsfonts,amssymb,amsmath → bm* →
mathrsfs → graphics,graphicx,epsfig → amsthm → csquotes +
\MakeOuterQuote{"} → epstopdf → tikz → algorithm2e[ruled,linesnumbered]
→ paralist → diagbox → enumitem[inline] → qcircuit → dsfont →
hyperref*
```

- `*` = 仅主论文。独立 supplement 用 `xr` + `\externaldocument{<主文件名>}` 代替。

---

## 3. 页面边距（固定）

```latex
\addtolength{\textwidth}{-0.5in}
\addtolength{\oddsidemargin}{0.25in}
\addtolength{\evensidemargin}{0.25in}
```

---

## 4. 自定义命令前缀体系

### 4.1 单字母字体前缀

| 前缀 | 字体 | 命名 | 已定义 |
|------|------|------|--------|
| `\bb` | `\mathbb` | `\bb<大写>` | Z, N, F, I, E |
| `\bf` | `\mathbf` | `\bf<小写>` | a–z (全部26个) |
| `\ca` | `\mathcal` | `\ca<大写>` | A–W |
| `\fk` | `\mathfrak` | `\fk<大写>` | A, M |
| `\rm` | `\mathrm` | `\rm<小写>` | d, i, s, A, B, e, G, U, W |
| `\scr` | `\mathscr` | `\scr<大写>` | A, S, T, V, X, Y, Z |

**规则**：绝不在正文直接写 `\mathbb{Z}`。需要新字母时按前缀规则添加。

### 4.2 重音前缀

| 前缀 | 重音 | 示例 |
|------|------|------|
| `\b` | `\bar` | `\bQ`, `\bcaQ` |
| `\h` | `\hat` | `\ho`, `\hrho` |
| `\t` | `\tilde` | `\tW`, `\tcaW`, `\tbfx`, `\tOb`, `\tomega`, `\ta`, `\tn`, `\tB`, `\tP`, `\tOmega` |
| `\o` | `\overline` | `\ocaW`, `\oCl` |

**多字母命名**：`\<前缀><基础命令>`。如 `\t` + `\bfx` = `\tbfx`。

### 4.3 命名数学对象

- **mathrm 体**：`\GHZ`, `\Bell`, `\Stab`, `\Cl`, `\Var`, `\Sp`, `\NOT`, `\Pauli`, `\AKLT`
- **operatorname 运算符**：`\spa` (span), `\supp`, `\diag`, `\Sch`, `\rme`
- **mathfrak 特殊对象**：`\Ob` (𝔒)
- **textit 算法术语**：`\Ech`, `\Echz`, `\Echx`, `\REch`, `\REchz`, `\REchx`, `\cut`, `\cutz`, `\cutx`

### 4.4 其他重要宏

| 宏 | 含义 | 注意 |
|----|------|------|
| `\proj{#1}` | `\ket{#1}\bra{#1}` | 投影算符 |
| `\half` | ½ | textstyle |
| `\smallfrac[<分子>]{<分母>}` | 小分数 | 分子默认1 |
| `\<` `\>` | `\langle` `\rangle` | **覆盖了LaTeX原生命令！** |
| `\epsilon` | `\varepsilon` | 已重定义 |

---

## 5. 交叉引用命令速查

### 5.1 公式引用

| 句中 | 句首 | 复数 |
|------|------|------|
| `\eref{eq:X}` → `Eq.~(1)` | `\Eref{eq:X}` → `Equation~(1)` | `\eqsref{eq:A}{eq:B}` |
| `\eqref{eq:X}` → `(1)` | — | — |

### 5.2 定理/引理/命题引用

| 类型 | 句中 | 句首 | 复数(句中) | 复数(句首) |
|------|------|------|-----------|-----------|
| 定理 | `\thref` | `\Thref` | `\thsref` | `\Thsref` |
| 引理 | `\lref` | `\Lref` | `\lsref` | `\Lsref` |
| 命题 | `\pref` | `\Pref` | `\psref` | `\Psref` |
| 推论 | `\coref` | — | — | — |

### 5.3 图表/章节引用

| 句中 | 句首 | 复数 |
|------|------|------|
| `\fref{fig:X}` → `Fig.~1` | `\Fref` → `Figure~1` | `\fsref{}{}` / `\Fsref` |
| `\tref{tab:X}` → `Table~1` | `\Tref` | — |
| `\sref{sec:X}` → `Sec.~1` | — | — |
| `\aref{app:X}` → `Appendix~1` | — | `\asref` |

### 5.4 参考文献引用

- `\rcite{Key}` → `Ref.~\cite{Key}` (单篇)
- `\rscite{Key1,Key2}` → `Refs.~\cite{Key1,Key2}` (多篇)
- **正文绝不直接使用 `\cite{}`**

---

## 6. Label 命名规范

### 6.1 类型前缀（附论文实际标签）

| 类型 | 前缀 | 论文中的实例 |
|------|------|-----------|
| 公式 | `eq:` | `eq:meabudget_new`, `eq:sndef`, `eq:GHZ`, `eq:CaM`, `eq:ZX`, `eq:C+T` |
| 定理 | `thm:` | `thm:GlobalCl`, `thm:LocalCl`, `thm:Clifford+T`, `thm:GlobalStabProj` |
| 命题 | `pro:` | `pro:LocalCl` |
| 引理 | `lem:` | `lem:WuWv`, `lem:MomentCl`, `lem:MomentClT` |
| 主文章节 | `sec:` | `sec:Clifford+T`, `sec:tableau` |
| 补充材料 | `sup:` | `sup:empiricalMeans`, `sup:Simulation`, `sup:Numerical` |
| 图 | `fig:` | `fig:stabstatenorm1`, `fig:GHZ`, `fig:aklt`, `fig:sn7` |
| 表 | `tab:` | `tab:nu`, `tab:Ttype` |
| 算法 | `alg:` | `alg:sim_Clifford`, `alg:tableau`, `alg:ConStab` |

### 6.2 命名风格

- camelCase 多词命名
- **禁止纯数字**标签（如 `eq:1`）
- 允许 `+` 和 `,`：`thm:Clifford+T`, `fig:GHZ,mom`

---

## 7. 参考文献 Key 命名规范

### 7.1 模式：`<作者缩写><两位年份>`

```
第一作者前4字母 + 合作者首字母(大写) + 两位数年份
```

| Key | 解读 | 类型 |
|-----|------|------|
| `HuangKP20` | Huang, Kueng, Preskill 2020 | article |
| `Zhu17` | Zhu 2017 (短名=3字母) | article |
| `Gros06` | Gross 2006 | article |
| `GrosNW21` | Gross, Nezami, Walter 2021 | article |
| `HaahHJW16` | Haah, Harrow, Ji, Wu, Yu 2016 | inproceedings |
| `CramPFS10` | Cramer, Plenio, Flammia, Somma... | article |
| `Gott97` | Gottesman 1997 | phdthesis |
| `Hein21` | Heinrich 2021 | phdthesis |
| `NielC10` | Nielsen, Chuang 2010 | book |
| `Foll89` | Folland 1989 | book |
| `supp` | Supplemental Material | misc |

### 7.2 规则

- 作者部分 ≤ ~8字符
- 年份用后两位数字
- 消歧义：添加更多合作者首字母
- **ref.bib 按首次引用顺序排列**，非字母顺序

---

## 8. 论文结构模板

### 8.1 主论文

```
\title → \author/\affiliation/\email → \abstract → \maketitle

\emph{Introduction}--- ...          (APS风格，不用\section)
\emph{<主题>}--- ...
\emph{Summary}--- ...
\emph{Acknowledgments}--- ...

参考文献（抑制目录条目）
\let\oldaddcontentsline\addcontentsline
\renewcommand{\addcontentsline}[3]{}
\bibliography{ref}
\let\addcontentsline\oldaddcontentsline

End Matter
\onecolumngrid → \vspace{1cm} →
\begin{center}\textbf{\large End Matter}\end{center} →
\twocolumngrid

\setcounter{equation}{0}
\renewcommand{\theequation}{A\arabic{equation}}
\emph{Appendix A: <标题>}--- ...

\setcounter{equation}{0}
\renewcommand{\theequation}{B\arabic{equation}}
\emph{Appendix B: <标题>}--- ...

嵌入Supplement
\clearpage → \newpage → 重置所有计数器 → S前缀 →
\onecolumngrid → 标题 → \tableofcontents → \bigskip → 正文
```

### 8.2 作者块格式

通讯作者的 `\email{}` 放在 `\author{}` 和 `\affiliation{}` **之间**。

---

## 9. 定理和证明格式

```latex
\begin{theorem}\label{thm:X}
    陈述。可在内部包含公式。
\end{theorem}

\begin{proof}[Proof of \thref{thm:X}]
    证明过程。
\end{proof}
```

- 始终为 `\begin{proof}` 添加 `[Proof of ...]` 标题
- 可用环境：`theorem`, `lemma`, `proposition`, `corollary`, `definition`, `problem`

---

## 10. 图表规范

### 10.1 命名和宽度

| 文件模式 | 宽度 | 环境 | 浮动位置 |
|----------|------|------|---------|
| `figN.png`（主论文） | `0.48\textwidth` | `figure` | `[tb]` |
| `figN.png`（主论文，偏小） | `0.44\textwidth` | `figure` | `[tb]` |
| `figN.png`（主论文，跨栏） | `0.8\textwidth` | `figure*` | `[tbp]` |
| `figSN.png`（补充材料） | `0.7\textwidth` | `figure` | `[bp]` |
| `figSN.png/pdf`（补充材料，跨栏） | `0.85\textwidth` | `figure*` | `[tbp]` |
| `gadget.png`（行内示意图） | `0.35\textwidth` | — | — |

### 10.2 表格

- 始终用 `table*`（跨栏宽表）
- `\arraystretch}{1.8}` 行间距
- `\hline\hline` 表头表尾
- `\label` 放在 `\caption` 内部

---

## 11. 算法环境

```latex
\begin{algorithm}[tb]
\SetAlgoLined
\SetKwInOut{Input}{Input}
\SetKwInOut{Output}{Output}
...
\caption{...}\label{alg:...}
\end{algorithm}
```

注释：`\tcp*{...}`（行内），`\tcp*[f]{...}`（行后）。

---

## 12. 公式环境

- `equation` — 单行。`align` — 多行（用 `\nonumber` 取消编号）。
- `aligned`（在 `equation` 内）— 多行共享编号。
- `cases` — 分段函数。

---

## 13. 间距

| 命令 | 位置 |
|------|------|
| `\bigskip` | 目录后、附录前 |
| `\vspace{1cm}` | "End Matter" 前 |
| `\quad` | 数学行内 |
| `\,` | 数学细间距 |

---

## 14. 补充材料特殊规则

### 14.1 计数器 S 前缀

所有计数器重置并加 `S` 前缀（equation, figure, table, theorem, lemma, proposition, corollary, section）。

### 14.2 独立文件

- 复制主文件完整导言区
- `xr` 包 + `\externaldocument{<主文件名>}`
- `\onecolumngrid` 布局
- 完整 `\maketitle`（含作者信息）

### 14.3 嵌入在主文件末尾

- `\clearpage` → `\newpage`
- 重置计数器 → S 前缀
- `\begin{center}...\end{center}` 标题（不用 `\maketitle`）

### 14.4 从主论文引用

```latex
see \sref{sup:xxx} in Supplemental Material (SM) \cite{supp}
```

---

## 15. 常见错误检查清单

| # | 错误 | 正确 |
|---|------|------|
| 1 | 写 `\langle` | 用 `\<` |
| 2 | 正文写 `\cite{}` | 用 `\rcite{}` / `\rscite{}` |
| 3 | 写 `\varepsilon` | 用 `\epsilon`（已重定义） |
| 4 | 行内 `\frac{1}{2}` | 用 `\half` 或 `\smallfrac` |
| 5 | 直接写 `\mathbb{Z}` | 定义 `\bbZ` 后使用 |
| 6 | 写 `\text{span}` | 用 `\spa` |
| 7 | 主论文用 `\section{}` | 用 `\emph{Title}---` |
| 8 | 附录忘记重置计数器 | 每次加 `\setcounter{equation}{0}` |
| 9 | 参考文献忘记抑制目录 | 加 `\let\oldaddcontentsline...` |
| 10 | `\begin{proof}` 无标题 | 加 `[Proof of ...]` |
| 11 | 补充材料标签忘加 `sup:` | 用 `sup:` 前缀 |
| 12 | 作者 `\email` 位置错误 | 放在 `\author` 和 `\affiliation` 之间 |
