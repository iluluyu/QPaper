---
name: qpaper-writing
description: "Comprehensive LaTeX writing conventions for quantum physics papers based on MQSECG.tex. Covers document class, package loading order, custom macro naming with prefix system (\\bb, \\bf, \\ca, \\fk, \\rm, \\scr), cross-reference commands, label naming, bibliography key conventions, figure/table/algorithm formatting, theorem/proof environments, and content structure for main paper, appendices, and supplemental material. USE FOR: writing new quantum physics papers, editing .tex files in this project, adding new macros or labels, formatting theorems and proofs, creating figures/tables/algorithms, setting up supplement files, checking naming conventions, bibliography entry formatting. DO NOT USE FOR: general LaTeX questions unrelated to this project, Python code formatting (see CLAUDE.md), non-APS journal submissions."
metadata:
  author: iluluyu
  version: "1.0.0"
---

# QPaper Writing Skill

Comprehensive LaTeX writing conventions extracted from [MQSECG.tex](../../MQSECG.tex) and
[supplement.tex](../../supplement.tex).  Follow these rules exactly when writing or
editing `.tex` files in this project.

---

## 1. Document Class (do not change)

```latex
\documentclass[aps,pra,twocolumn,nofootinbib,superscriptaddress,10pt,floatfix,longbibliography]{revtex4-2}
```

`longbibliography` can be omitted for short papers.

---

## 2. Package Loading Order

```
float → minitoc → appendix[toc,page,header] → physics → xfrac →
graphicx → subfigure → mathdots → amsfonts,amssymb,amsmath → bm* →
mathrsfs → graphics,graphicx,epsfig → amsthm → csquotes +
\MakeOuterQuote{"} → epstopdf → tikz → algorithm2e[ruled,linesnumbered]
→ paralist → diagbox → enumitem[inline] → qcircuit → dsfont →
hyperref*
```

`*` = main paper only. Standalone supplement: replace `bm` + `hyperref` with `xr` + `\externaldocument{<main>}`.

---

## 3. Page Geometry (fixed)

```latex
\addtolength{\textwidth}{-0.5in}
\addtolength{\oddsidemargin}{0.25in}
\addtolength{\evensidemargin}{0.25in}
```

---

## 4. Custom Macro Naming System

### 4.1 Single-Letter Font Prefixes

Every letter gets its own macro: `<prefix><LETTER>`. Never use raw
`\mathbb{Z}` etc. in the body.

| Prefix | Font | Pattern | Defined |
|--------|------|---------|---------|
| `\bb`  | `\mathbb` | `\bb<Capital>` | Z, N, F, I, E |
| `\bf`  | `\mathbf` | `\bf<lowercase>` | a–z (all 26) |
| `\ca`  | `\mathcal` | `\ca<Capital>` | A–W |
| `\fk`  | `\mathfrak` | `\fk<Capital>` | A, M |
| `\rm`  | `\mathrm` | `\rm<lowercase>` | d, i, s, A, B, e, G, U, W |
| `\scr` | `\mathscr` | `\scr<Capital>` | A, S, T, V, X, Y, Z |

`\bmS` = `\bm{S}` is a one-off for bold S.

### 4.2 Accent Prefixes

| Prefix | Accent | Pattern | Examples |
|--------|--------|---------|----------|
| `\b`   | `\bar` | `\b<base>` | `\bQ`, `\bcaQ` |
| `\h`   | `\hat` | `\h<base>` | `\ho`, `\hrho` |
| `\t`   | `\tilde` | `\t<base>` | `\tW`, `\tcaW`, `\tbfx`, `\tOb`, `\tomega`, `\ta`, `\tn`, `\tB`, `\tP`, `\tOmega` |
| `\o`   | `\overline` | `\o<base>` | `\ocaW`, `\oCl` |

Multi-letter: `\<prefix><existing-command-name>`. E.g. `\t` + `\bfx` = `\tbfx`.

### 4.3 Named Objects

- **`\mathrm` for multi-letter**: `\GHZ`, `\Bell`, `\Stab`, `\Cl`, `\Var`, `\Sp`, `\NOT`, `\Pauli`, `\AKLT`
- **`\operatorname` for operators**: `\spa` (span), `\supp`, `\diag`, `\Sch`, `\rme`
- **`\mathfrak` for special**: `\Ob` (𝔒), `\fkA`, `\fkM`
- **`\textit` for algorithm terms**: `\Ech`, `\Echz`, `\Echx`, `\REch`, `\REchz`, `\REchx`, `\cut`, `\cutz`, `\cutx`
- **`\mathbf`**: `\score`, `\swap` (=`\mathbb{S}`)

### 4.4 Other Important Macros

```latex
\proj{#1}           → \ket{#1}\bra{#1}
\half               → ½ (textstyle)
\smallfrac[<num>]{<den>} → textstyle fraction (num defaults to 1)
\identity           → blackboard 𝟙
\<  /  \>           → \langle / \rangle  (OVERRIDES LaTeX originals!)
\epsilon            → redefined to \varepsilon
\eqref{#1}          → \textup{(\ref{#1})}  (bare parentheses)
```

---

## 5. Cross-Reference Commands

### 5.1 Equation

| Command | Output | When |
|---------|--------|------|
| `\eqref{eq:X}` | `(1)` | Bare parentheses |
| `\eref{eq:X}` | `Eq.~(1)` | Mid-sentence |
| `\Eref{eq:X}` | `Equation~(1)` | Sentence start |
| `\eqsref{eq:A}{eq:B}` | `Eqs.~(1) and (2)` | Two equations |

### 5.2 Theorems / Propositions / Lemmas / Corollaries

| Mid-sentence | Sentence start | Plural (mid) | Plural (start) |
|-------------|---------------|--------------|----------------|
| `\thref{thm:X}` | `\Thref{thm:X}` | `\thsref{thm:A}` | `\Thsref{thm:A}` |
| `\lref{lem:X}` | `\Lref{lem:X}` | `\lsref{lem:A}` | `\Lsref{lem:A}` |
| `\pref{pro:X}` | `\Pref{pro:X}` | `\psref{pro:A}` | `\Psref{pro:A}` |
| `\coref{cor:X}` | — | — | — |

**Capitalized = sentence start only.**

### 5.3 Figures / Tables / Sections / Appendices

| Command | Output | Variant |
|---------|--------|---------|
| `\fref{fig:X}` | `Fig.~1` | `\Fref{fig:X}` = `Figure~1` (start) |
| `\fsref{fig:A}{fig:B}` | `Figs.~1 and 2` | `\Fsref{fig:A}` = `Figures~1` |
| `\tref{tab:X}` | `Table~1` | `\Tref{tab:X}` (start) |
| `\sref{sec:X}` | `Sec.~1` | — |
| `\aref{app:X}` | `Appendix~1` | `\asref{app:A}` = `Appendices~1` |

### 5.5 Citations

| Command | Output | When |
|---------|--------|------|
| `\rcite{Key}` | `Ref.~\cite{Key}` | Single reference |
| `\rscite{Key1,Key2}` | `Refs.~\cite{Key1,Key2}` | Multiple references |

**Never use raw `\cite{}` in body text.**

---

## 6. Label Naming (with actual examples)

### 6.1 Type Prefixes

| Object | Prefix | Examples |
|--------|--------|----------|
| Equation | `eq:` | `eq:meabudget_new`, `eq:sndef`, `eq:GHZ`, `eq:GlobalLinear`, `eq:CaM`, `eq:ZX` |
| Theorem | `thm:` | `thm:GlobalCl`, `thm:LocalCl`, `thm:Clifford+T`, `thm:GlobalStabProj` |
| Proposition | `pro:` | `pro:LocalCl` |
| Lemma | `lem:` | `lem:WuWv`, `lem:MomentCl`, `lem:MomentClT` |
| Corollary | `cor:` | `cor:Example` |
| Section | `sec:` | `sec:Clifford+T`, `sec:tableau` |
| Supplement | `sup:` | `sup:empiricalMeans`, `sup:LocalCl`, `sup:Simulation`, `sup:Numerical` |
| Figure | `fig:` | `fig:stabstatenorm1`, `fig:GHZ`, `fig:Cl_magic_circuit`, `fig:aklt` |
| Table | `tab:` | `tab:nu`, `tab:Ttype` |
| Algorithm | `alg:` | `alg:sim_Clifford`, `alg:tableau`, `alg:ConStab`, `alg:measurement` |

### 6.2 Style Rules

- camelCase for multi-word: `eq:meabudget_new` (mix of snake/camel ok)
- **Never bare numbers**: not `eq:1`, always descriptive
- `+` and `,` allowed in labels: `thm:Clifford+T`, `fig:GHZ,mom`

---

## 7. Bibliography Key Naming

### 7.1 Pattern: `<AuthorAbbrev><YY>`

```
FirstAuthor4letters + CoAuthorInitials + 2-digit-year
```

| Key | Decoded | Type |
|-----|---------|------|
| `HuangKP20` | Huang, Kueng, Preskill 2020 | article |
| `Zhu17` | Zhu 2017 (3-letter name) | article |
| `Gros06` | Gross 2006 | article |
| `GrosNW21` | Gross, Nezami, Walter 2021 | article |
| `HaahHJW16` | Haah, Harrow, Ji, Wu, Yu 2016 | inproceedings |
| `CramPFS10` | Cramer, Plenio, Flammia, Somma... | article |
| `Gott97` | Gottesman 1997 | phdthesis |
| `Hein21` | Heinrich 2021 | phdthesis |
| `NielC10` | Nielsen, Chuang 2010 | book |
| `Foll89` | Folland 1989 | book |
| `supp` | Supplemental Material | misc |

### 7.2 Rules

- Author part ≤ ~8 chars: first author first 4 letters + co-author initials (1 capital each)
- Year: last 2 digits (`2020` → `20`, `2024` → `24`)
- Disambiguation: add more co-author initials
- **ref.bib ordering**: first-citation order, NOT alphabetical

---

## 8. Content Structure

### 8.1 Main Paper

```
\title → \author/\affiliation/\email → \abstract → \maketitle

\emph{Introduction}--- ...
\emph{<Topic>}--- ...
\emph{Summary}--- ...
\emph{Acknowledgments}--- ...

% Bibliography (suppress toc entry)
\let\oldaddcontentsline\addcontentsline
\renewcommand{\addcontentsline}[3]{}
\bibliography{ref}
\let\addcontentsline\oldaddcontentsline

% End Matter
\onecolumngrid → \vspace{1cm} →
\begin{center}\textbf{\large End Matter}\end{center} →
\twocolumngrid

% Appendix A
\setcounter{equation}{0}
\renewcommand{\theequation}{A\arabic{equation}}
\emph{Appendix A: <Title>}--- ...

% Appendix B (repeat counter reset with B)
...

% Embedded Supplement
\clearpage → \newpage → reset all counters → S-prefix →
\onecolumngrid → \begin{center}...\end{center} →
\tableofcontents → \bigskip → content
```

### 8.2 Section Headings

- **Main body**: `\emph{Title}---` (APS style, no `\section`)
- **Appendices**: `\emph{Appendix <Letter>: <Title>}---`
- **Supplement**: `\section{<Title>}` with S-prefixed labels

### 8.3 Author Block

```latex
\author{Full Name}
\affiliation{Institution, City Zip, Country}
\affiliation{Second institution}

\author{Corresponding Author}
\email{email@example.edu}
\affiliation{...}
```

---

## 9. Theorem / Proof Format

```latex
\begin{theorem}\label{thm:X}
    Statement. Can include \begin{equation}...\end{equation} inside.
\end{theorem}

\begin{proof}[Proof of \thref{thm:X}]
    Proof body. Use \Lref{lem:Y} at sentence start.
\end{proof}
```

Available: `theorem`, `lemma`, `proposition`, `corollary`, `definition`, `problem`.

---

## 10. Figure Conventions

### 10.1 Naming and Sizing

| File Pattern | Width | Environment | Placement |
|-------------|-------|-------------|-----------|
| `figN.png` (main) | `0.48\textwidth` | `figure` | `[tb]` |
| `figN.png` (main, smaller) | `0.44\textwidth` | `figure` | `[tb]` |
| `figN.png` (main, wide) | `0.8\textwidth` | `figure*` | `[tbp]` |
| `figSN.png` (supplement) | `0.7\textwidth` | `figure` | `[bp]` |
| `figSN.png` (supplement, wide) | `0.85\textwidth` | `figure*` | `[tbp]` |
| `figSN.pdf` (supplement, full) | `0.95\textwidth` | `figure` | `[tbp]` |
| `gadget.png` (inline diagram) | `0.35\textwidth` | (inline) | — |

### 10.2 Captions

Descriptive, multi-sentence ok, period at end. Math in `$...$`.

```latex
\caption{Description with $\Ob$ math symbols. More detail.}
```

---

## 11. Table Conventions

```latex
\begin{table*}
\renewcommand{\arraystretch}{1.8}
\caption{\label{tab:X} Caption text.}
\centering
\begin{tabular}{{p{W}<{\centering}|p{W}<{\centering}|...}}
    \hline\hline
    Header & ... \\
    \hline
    Data & ... \\
    \hline\hline
\end{tabular}
\end{table*}
```

- Always `table*` (wide). `\arraystretch}{1.8}`. `\hline\hline` top/bottom.
- Column: `p{<width>}<{\centering}`. `\label` inside `\caption`.

---

## 12. Algorithm Conventions

```latex
\begin{algorithm}[tb]
\SetAlgoLined
\SetKwInOut{Input}{Input}
\SetKwInOut{Output}{Output}
\Input{...}
\Output{...}
<body>\;
\caption{Description}\label{alg:X}
\end{algorithm}
```

- `\tcp*{...}` — inline comment. `\tcp*[f]{...}` — comment after line.
- Use `\sref` inside comments for cross-references.

---

## 13. Equation Environments

- `equation` — single numbered. `align` — multi-line (use `\nonumber` to suppress).
- `aligned` inside `equation` — multi-line single number.
- `cases` — piecewise definitions.

---

## 14. Spacing

| Command | Where |
|---------|-------|
| `\bigskip` | After `\tableofcontents`, before appendix content |
| `\vspace{1cm}` | Before "End Matter" heading |
| `\quad` | Inline math spacing |
| `\,` | Thin math space |

---

## 15. Supplement-Specific Rules

### 15.1 Counter Prefixing (always S)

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

### 15.2 Standalone Supplement

- Copy full preamble from main file.
- Add `\externaldocument{<main>}` via `xr` package.
- `\onecolumngrid` layout. Full `\maketitle` with author block.
- Counters reset in preamble (before `\begin{document}`).

### 15.3 Embedded Supplement (end of main file)

- `\clearpage` → `\newpage` → reset counters → S-prefix.
- `\begin{center}...\end{center}` heading (no `\maketitle`).
- `\tableofcontents` → `\bigskip` → content.

### 15.4 Cross-Referencing from Main

```latex
see \sref{sup:empiricalMeans} in Supplemental Material (SM) \cite{supp}
```

---

## 16. Common Mistakes Checklist

1. Use `\<` / `\>`, never `\langle` / `\rangle`
2. Use `\rcite{}` / `\rscite{}`, never raw `\cite{}`
3. Use `\epsilon`, not `\varepsilon` (already redefined)
4. Use `\half` or `\smallfrac`, not `\frac{1}{2}` inline
5. Define and use `\bbZ` etc., never raw `\mathbb{Z}`
6. Use `\spa`, not `\text{span}`
7. Use `\emph{Title}---` in main body, not `\section{}`
8. Reset equation counters for each appendix
9. Suppress `\addcontentsline` around bibliography
10. Always `[Proof of ...]` title on `\begin{proof}`
11. Use `sup:` prefix for supplement labels
