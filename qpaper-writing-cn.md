# Skill: QPaper LaTeX 写作规范（中文审阅版）

基于 MQSECG.tex 和 supplement.tex 总结的全部细节规范。
后续撰写或修改 `.tex` 文件时，应严格遵守以下规则。

---

## 1. 文档类

```latex
\documentclass[aps,pra,twocolumn,nofootinbib,superscriptaddress,10pt,floatfix,longbibliography]{revtex4-2}
```

- `longbibliography` 选项允许更长的参考文献列表，短论文可省略
- 其余选项为 APS Physical Review A 标准投稿格式，**不可修改**

---

## 2. 宏包列表（加载顺序固定）

```
float
minitoc
appendix      — 选项: [toc,page,header]
physics
xfrac
graphicx
subfigure
mathdots
amsfonts, amssymb, amsmath
bm            — 仅主论文，独立 supplement 不加
mathrsfs
graphics, graphicx, epsfig
amsthm
csquotes      — 后接 \MakeOuterQuote{"}
epstopdf
tikz
algorithm2e   — 选项: [ruled,linesnumbered]
paralist
diagbox
enumitem      — 选项: [inline]
qcircuit
dsfont
hyperref      — 仅主论文
xr            — 仅 supplement，配合 \externaldocument{<主文件名>}
```

---

## 3. 页面边距（固定，不可修改）

```latex
\addtolength{\textwidth}{-0.5in}
\addtolength{\oddsidemargin}{0.25in}
\addtolength{\evensidemargin}{0.25in}
```

---

## 4. 自定义命令命名体系——前缀规则

### 4.1 单字母字体命令

每个字母一个独立命令，格式为 `<字体前缀><字母>`：

| 前缀   | 字体         | 约定                  | 已定义示例 |
|--------|-------------|----------------------|-----------|
| `\bb`  | `\mathbb`   | `\bb<大写字母>`       | `\bbZ`, `\bbN`, `\bbF`, `\bbI`, `\bbE` |
| `\bf`  | `\mathbf`   | `\bf<小写字母>`       | `\bfa`–`\bfz` (a–z 全有) |
| `\ca`  | `\mathcal`  | `\ca<大写字母>`       | `\caA`–`\caW` (A–W) |
| `\fk`  | `\mathfrak` | `\fk<大写字母>`       | `\fkA`, `\fkM` |
| `\rm`  | `\mathrm`   | `\rm<小写字母>`       | `\rmd`, `\rmi`, `\rms`, `\rmA`, `\rmB`, `\rme`, `\rmG`, `\rmU`, `\rmW` |
| `\scr` | `\mathscr`  | `\scr<大写字母>`      | `\scrA`, `\scrS`, `\scrT`, `\scrV`, `\scrX`, `\scrY`, `\scrZ` |

**规则**：绝不在正文直接写 `\mathbb{Z}`，必须在导言区定义 `\bbZ` 然后在正文中使用。需要新字母时按上述前缀规则添加。`\bf` 还有一个例外 `\bmS`（= `\bm{S}`）。

### 4.2 重音符号命令

| 前缀 | 含义         | 示例 |
|------|-------------|------|
| `\b`  | `\bar`      | `\bQ` = Q̄, `\bcaQ` = \bar{\mathcal{Q}} |
| `\h`  | `\hat`      | `\ho` = ô, `\hrho` = \hat{\rho} |
| `\t`  | `\tilde`    | `\tW`, `\tcaW`, `\tbfx`, `\tOb`, `\tomega`, `\ta`, `\tn`, `\tB`, `\tP`, `\tOmega` |
| `\o`  | `\overline` | `\ocaW`, `\oCl` |

**多字母命名规则**：`\<前缀><基础命令名>`。例如 `\t` + `\bfx` = `\tbfx`（带波浪线的粗体x）。

### 4.3 命名数学对象（mathrm 体）

多字母名称应使用正体（非斜体）：

```latex
\GHZ, \Bell, \Stab, \Cl, \Var, \Sp, \NOT, \Pauli, \AKLT
\score  — 例外，用 \mathbf
\swap   — 例外，用 \mathbb{S}
\Ob     — 例外，用 \mathfrak{O}
```

### 4.4 运算符名（operatorname）

```latex
\spa  = span (张成空间)     \supp = supp (支集)
\mmod = !\mod (取模)        \Sch  = Sch
\diag = diag (对角线)       \rme  = e (自然对数的底)
```

### 4.5 算法术语（textit，非 texttt）

```latex
\Ech   = Echelon        \REch   = R-Echelon
\Echz  = Echelon-z      \REchz  = R-Echelon-z
\Echx  = Echelon-x      \REchx  = R-Echelon-x
\cut   = cut            \cutz   = cut-z         \cutx  = cut-x
```

### 4.6 其他重要宏

```latex
\proj{#1}           — \ket{#1}\bra{#1} （投影算符）
\half               — ½（textstyle 分数）
\smallfrac[<分子>]{<分母>} — textstyle 分数，分子默认为 1
\identity           — blackboard 𝟙 符号
\<  和  \>           — \langle 和 \rangle（已覆盖 LaTeX 原生命令！）
\epsilon            — 已重定义为 \varepsilon
\eqref{#1}          — \textup{(\ref{#1})}（仅括号，无 "Eq." 前缀）
```

---

## 5. 交叉引用命令——完整对照表

### 5.1 公式引用

| 命令 | 输出 | 使用场景 |
|------|------|---------|
| `\eqref{eq:X}` | `(1)` | 仅括号，嵌入文中 |
| `\eref{eq:X}` | `Eq.~(1)` | 句中引用 |
| `\Eref{eq:X}` | `Equation~(1)` | 句首引用（首字母大写） |
| `\eqsref{eq:A}{eq:B}` | `Eqs.~(1) and (2)` | 同时引用两个公式 |

### 5.2 定理/命题/引理/推论引用

| 命令 | 输出 | 复数形式 |
|------|------|---------|
| `\thref{thm:X}` | `Theorem~1` (句中) | `\thsref{thm:A}` → `Theorems~1` |
| `\Thref{thm:X}` | `Theorem~1` (句首) | `\Thsref{thm:A}` |
| `\lref{lem:X}` | `Lemma~1` (句中) | `\lsref{lem:A}` → `Lemmas~1` |
| `\Lref{lem:X}` | `Lemma~1` (句首) | `\Lsref{lem:A}` |
| `\pref{pro:X}` | `Proposition~1` (句中) | `\psref{pro:A}` → `Propositions~1` |
| `\Pref{pro:X}` | `Proposition~1` (句首) | `\Psref{pro:A}` |
| `\coref{cor:X}` | `Corollary~1` | 无复数形式 |

**关键规则**：大写版本（`\Thref`, `\Lref`, `\Pref`）**仅**在句首使用。

### 5.3 图表/章节/附录引用

| 命令 | 输出 | 变体 |
|------|------|------|
| `\fref{fig:X}` | `Fig.~1` (句中) | `\fsref{fig:A}{fig:B}` → `Figs.~1 and 2` |
| `\Fref{fig:X}` | `Figure~1` (句首) | `\Fsref{fig:A}` → `Figures~1` |
| `\tref{tab:X}` | `Table~1` (句中) | `\Tref{tab:X}` (句首) |
| `\sref{sec:X}` | `Sec.~1` | — |
| `\aref{app:X}` | `Appendix~1` | `\asref{app:A}` → `Appendices~1` |

### 5.4 参考文献引用

| 命令 | 输出 | 用途 |
|------|------|------|
| `\rcite{Key}` | `Ref.~\cite{Key}` | 单篇引用 |
| `\rscite{Key1,Key2}` | `Refs.~\cite{Key1,Key2}` | 多篇引用 |

> **重要**：正文中**绝不**直接使用 `\cite{}`，必须通过 `\rcite{}` 或 `\rscite{}`。

---

## 6. Label 命名规范（附 MQSECG 中的所有实际标签）

### 6.1 按类型分类

| 对象 | 前缀 | 论文中的实际标签 |
|------|------|---------------|
| 公式 | `eq:` | `eq:meabudget_new`, `eq:sndef`, `eq:GHZ`, `eq:GlobalLinear`, `eq:CaM`, `eq:ZX`, `eq:reconstruction`, `eq:means`, `eq:C+T`, `eq:gamma` 等 |
| 定理 | `thm:` | `thm:GlobalCl`, `thm:LocalCl`, `thm:Clifford+T`, `thm:GlobalStabProj` |
| 命题 | `pro:` | `pro:LocalCl` |
| 引理 | `lem:` | `lem:WuWv`, `lem:MomentCl`, `lem:MomentClT` |
| 推论 | `cor:` | (论文中未使用，但支持 `\coref`) |
| 主文章节 | `sec:` | `sec:Clifford+T`, `sec:tableau`, `sec:construct tableau` |
| 补充材料章节 | `sup:` | `sup:empiricalMeans`, `sup:LocalCl`, `sup:Simulation`, `sup:SimStab`, `sup:PartialTrace`, `sup:Numerical` 等 |
| 图 | `fig:` | `fig:stabstatenorm1`, `fig:GHZ`, `fig:Cl_magic_circuit`, `fig:aklt`, `fig:fide`, `fig:sn7` 等 |
| 表 | `tab:` | `tab:nu`, `tab:Ttype` |
| 算法 | `alg:` | `alg:sim_Clifford`, `alg:tableau`, `alg:ConStab`, `alg:measurement`, `alg:sim_Clifford+T` |

### 6.2 命名风格

- 多词使用 **camelCase**（驼峰命名），如 `eq:meabudget_new`（部分使用下划线与驼峰混合，尽量保持一致即可）
- **不用纯数字**作为标签（不用 `eq:1`），必须用描述性名称
- 允许使用特殊字符：`thm:Clifford+T`（含 `+`）
- 极少情况下使用逗号：`fig:GHZ,mom`
- 补充材料用 `sup:` 前缀而非 `sec:`，以便和主文章节区分

---

## 7. 参考文献 Key 命名规范

### 7.1 命名模式：`<作者缩写><两位年份>`

| 模式 | 示例 | 说明 |
|------|------|------|
| 第一作者前4字母+合作者首字母+YY | `HuangKP20` | Huang, Kueng, Preskill 2020 |
| 短姓氏3字母+YY | `Zhu17` | Zhu 2017 |
| 第一作者4字母+YY | `Gros06` | Gross 2006 |
| 多合作者 | `GrosNW21` | Gross+Nezami+Walter 2021 |
| 多合作者 | `HaahHJW16` | Haah, Harrow, Ji, Wu, Yu 2016 |
| 多合作者（消歧义） | `CramPFS10` | Cramer, Plenio, Flammia, Somma... |
| 多合作者（消歧义） | `ChenYZF21` | Chen, Yu, Zeng, Flammia |
| 博士论文 | `Gott97`, `Hein21` | Gottesman 1997, Heinrich 2021 |
| 书籍 | `NielC10`, `Foll89` | Nielsen & Chuang 2010, Folland 1989 |
| 杂项 | `supp` | 补充材料引用 |

### 7.2 规则总结

- **作者部分最多约8字符**：第一作者姓氏前4字母 + 其他合作者姓氏首字母（大写，每人1字母）
- **年份部分为后两位数字**：2020 → `20`，2024 → `24`
- **消歧义**：如果同一第一作者+同一年份已存在，添加更多合作者首字母
- **ref.bib 中的排序**：按论文中**首次引用顺序**排列，**非**按字母顺序

---

## 8. 论文结构

### 8.1 主论文各节（按顺序）

```
\title{...}
\author{...} / \affiliation{...} / \email{...}
\begin{abstract}...\end{abstract}
\date{\today}
\maketitle

\emph{Introduction}--- ...
\emph{<主题 1>}--- ...
\emph{<主题 2>}--- ...
\emph{Summary}--- ...
\emph{Acknowledgments}--- ...

% 参考文献（抑制目录中的条目）
\let\oldaddcontentsline\addcontentsline
\renewcommand{\addcontentsline}[3]{}
\bibliography{ref}
\let\addcontentsline\oldaddcontentsline

% End Matter（附录）
\onecolumngrid
\vspace{1cm}
\begin{center}
\textbf{\large End Matter}
\end{center}
\twocolumngrid

\setcounter{equation}{0}
\renewcommand{\theequation}{A\arabic{equation}}
\emph{Appendix A: <标题>}--- ...

\setcounter{equation}{0}
\renewcommand{\theequation}{B\arabic{equation}}
\emph{Appendix B: <标题>}--- ...

% Supplemental Material（嵌入在主文件末尾）
\clearpage
\newpage
\setcounter{equation}{0}
...
\renewcommand{\theequation}{S\arabic{equation}}
...
\onecolumngrid
\begin{center}\textbf{\large <标题>: Supplemental Material}\end{center}
\tableofcontents
\bigskip
...
```

### 8.2 节标题——APS 风格（不使用 \section）

- 主论文正文：`\emph{<标题>}---`（破折号分隔）
- 附录：`\emph{Appendix <字母>: <标题>}---`
- 补充材料：使用 `\section{<标题>}`，标签带 `S` 前缀

---

## 9. 定理/证明格式

### 9.1 定理陈述

```latex
\begin{theorem}\label{thm:GlobalCl}
    Suppose $\caE = \Cl(n,d)$ and $\Ob$ is ...
    \begin{equation}\label{eq:GlobalLinear}
        \|\Ob\|_2^2 \leq \|\Ob\|^2_\sh \leq (2d-3)\|\Ob\|_2^2+2\|\Ob\|^2.
    \end{equation}
\end{theorem}
```

定理内部可以包含公式，公式在定理内编号。

### 9.2 证明环境

```latex
\begin{proof}[Proof of \thref{thm:GlobalCl}]
    ...
\end{proof}
```

- 始终使用 `[Proof of \thref{...}]`（或 `\pref`、`\lref`）作为可选标题
- 证明内引用引理时，句首用 `\Lref`（大写）

---

## 10. 图表规范

### 10.1 图片文件命名

```
主论文图:   fig1.png, fig2.png, ..., fig6.png
补充材料图: figS1.png, figS2.png, ..., figS5.png, figS6.pdf
其他:      gadget.png
```

### 10.2 宽度约定

| 场景 | 宽度 |
|------|------|
| 单栏图 | `0.48\textwidth` |
| 稍小单栏图 | `0.44\textwidth` |
| 跨栏图 figure*（主论文） | `0.8\textwidth` |
| 跨栏图 figure*（补充材料） | `0.85\textwidth` |
| 较窄补充材料图 | `0.7\textwidth` |
| 行内示意图（gadget） | `0.35\textwidth` |
| 满宽补充材料图 | `0.95\textwidth` |

### 10.3 浮动体位置

- 普通图：`[tb]` 或 `[tbp]`
- 跨栏宽图：`[tbp]` + `figure*` 环境
- 位置选项总是显式指定

### 10.4 表格

```latex
\begin{table*}
\renewcommand{\arraystretch}{1.8}
\caption{\label{tab:nu} <标题>}
\centering
\begin{tabular}{{p{1.2cm}<{\centering}|p{0.8cm}<{\centering}|...}}
    \hline\hline
    ...
    \hline
    ...
    \hline\hline
\end{tabular}
\end{table*}
```

- 始终用 `table*`（跨栏宽表）
- `\arraystretch}{1.8}` 增加行间距
- `\hline\hline` 表头和表尾双线
- `p{<宽度>}<{\centering}` 定宽居中列
- `\caption{\label{tab:X} ...}` — label 放在 caption 内部

---

## 11. 算法环境规范

```latex
\begin{algorithm}[tb]
\SetAlgoLined
\SetKwInOut{Input}{Input}
\SetKwInOut{Output}{Output}
\Input{...}
\Output{...}
<算法体>\;
\caption{<描述>}
\label{alg:...}
\end{algorithm}
```

- 行内注释：`\tcp*{...}`（独占一行）
- 行后注释：`\tcp*[f]{...}`（跟在前面的代码行之后，"f" = follow）
- 注释内可用 `\sref` 引用章节

---

## 12. 公式环境偏好

- `equation` — 单行公式（编号）
- `align` — 多行公式（每行编号），用 `\nonumber` 取消特定行编号
- `aligned`（在 `equation` 内）— 多行共享一个编号
- `\begin{cases}` — 分段函数 / 条件表达式

---

## 13. 间距命令

| 命令 | 用途 |
|------|------|
| `\bigskip` | 补充材料目录后、附录内容前 |
| `\vspace{1cm}` | "End Matter" 标题前 |
| `\quad` | 数学模式中的行内间距 |
| `\,` | 数学模式中的细间距（如 `a,b\in \bbF_d`） |

---

## 14. 作者信息块格式

```latex
\author{<全名>}
\affiliation{<机构>, <城市> <邮编>, <国家>}
\affiliation{<第二单位>}
\affiliation{<第三单位>}

\author{<通讯作者>}
\email{<邮箱>}
\affiliation{...}
```

- 最多三位作者
- 通讯作者的 `\email{}` 放在 `\author{}` 和 `\affiliation{}` 之间
- 多个 affiliation 依次列出

---

## 15. 补充材料特有规范

### 15.1 计数器加 "S" 前缀

```latex
\renewcommand{\theequation}{S\arabic{equation}}
\renewcommand{\thefigure}{S\arabic{figure}}
\renewcommand{\thetable}{S\arabic{table}}
\renewcommand{\thetheorem}{S\arabic{theorem}}
\renewcommand{\thelemma}{S\arabic{lemma}}
\renewcommand{\theproposition}{S\arabic{proposition}}
\renewcommand{\thecorollary}{S\arabic{corollary}}
\renewcommand{\thesection}{S\arabic{section}}
```

### 15.2 独立补充材料文件 (supplement.tex)

- 复制主文件**完全相同的导言区**
- 通过 `\externaldocument{<主文件名>}` (xr 包) 引用主文件标签
- 使用 `\onecolumngrid` 单栏布局
- 使用 `\maketitle` 生成标题（完整作者信息）

### 15.3 嵌入补充材料（主文件末尾）

- `\clearpage` 后 `\newpage`
- 重置所有计数器
- `\begin{center}...\end{center}` 标题（不用 `\maketitle`）
- `\tableofcontents` 后 `\bigskip`

---

## 16. 从主论文引用补充材料

```latex
see \sref{sup:empiricalMeans} in Supplemental Material (SM) \cite{supp}
```

- 使用 `\sref{sup:xxx}` 引用补充材料的章节/公式
- 首次引用 SM 时附带 `\cite{supp}` 或 `\nocite{supp}`

---

## 17. 添加新内容的命名规则速查

### 17.1 新命令

| 需求 | 命名模式 | 示例 |
|------|---------|------|
| 新 mathbb | `\bb<X>` | `\bbK` |
| 新 mathbf | `\bf<x>` | `\bfk` |
| 新 mathcal | `\ca<X>` | `\caK` |
| 新 mathrm 对象 | `\<Name>` | `\GHZ` |
| 新 operatorname | `\<name>` | `\spa` |
| 新 accent + 基础命令 | `<accent前缀><基础命令>` | `\tbfx` |

### 17.2 新标签

- 始终加类型前缀（`eq:`, `thm:`, `fig:` 等）
- 命名要描述性（别人看到名字就知道是什么）
- 多词使用 camelCase
- 不用空格，必要时用下划线分隔

### 17.3 新 bib 条目

- Key: `<第一作者4字母><合作者首字母><YY>`
- 合作者首字母大写，各 1 个字母
- 如已存在相同 key，增加更多作者首字母或后缀
- 年份用后两位数字
- 在 ref.bib 中按首次引用顺序排列

---

## 18. 常见错误检查清单

1. ~~写 `\langle`~~ → 应使用 `\<`
2. ~~正文直接写 `\cite{}`~~ → 应使用 `\rcite{}` 或 `\rscite{}`
3. ~~写 `\varepsilon`~~ → 应使用 `\epsilon`（已重定义）
4. ~~行内写 `\frac{1}{2}`~~ → 应使用 `\half` 或 `\smallfrac`
5. ~~直接写 `\mathbb{Z}`~~ → 定义 `\bbZ` 后使用
6. ~~写 `\text{span}`~~ → 使用 `\spa`
7. ~~主论文正文用 `\section{}`~~ → 使用 `\emph{Title}---`
8. ~~忘记在每个附录前重置公式计数器~~
9. ~~忘记在参考文献前后抑制 `\addcontentsline`~~
10. ~~`\begin{proof}` 不带 `[Proof of ...]` 可选标题~~
11. ~~补充材料的标签不加 `sup:` 前缀~~
12. ~~作者超过3人未处理~~
