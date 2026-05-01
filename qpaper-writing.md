# Skill: QPaper LaTeX Writing Conventions

Comprehensive reference for writing quantum physics papers following the
conventions established in MQSECG.tex and supplement.tex.  When writing or
editing `.tex` files in this project, follow these rules exactly.

---

## 1. Document Class

```latex
\documentclass[aps,pra,twocolumn,nofootinbib,superscriptaddress,10pt,floatfix,longbibliography]{revtex4-2}
```

The option `longbibliography` is specific to this paper (allows longer ref
list). For shorter papers, it can be omitted.

---

## 2. Package List (load order matters)

```
float
minitoc
appendix      — options: [toc,page,header]
physics
xfrac
graphicx
subfigure
mathdots
amsfonts, amssymb, amsmath
bm            — main paper only, NOT in standalone supplement
mathrsfs
graphics, graphicx, epsfig
amsthm
csquotes      — followed by \MakeOuterQuote{"}
epstopdf
tikz
algorithm2e   — options: [ruled,linesnumbered]
paralist
diagbox
enumitem      — options: [inline]
qcircuit
dsfont
hyperref      — main paper only
xr            — supplement only, with \externaldocument{<main>}
```

---

## 3. Page Geometry (fixed, do not change)

```latex
\addtolength{\textwidth}{-0.5in}
\addtolength{\oddsidemargin}{0.25in}
\addtolength{\evensidemargin}{0.25in}
```

---

## 4. Custom Macro Naming — The Prefix System

### 4.1 Single-Letter Font Commands

Every letter gets its own macro. The naming is `<font-prefix><LETTER>`:

| Prefix | Font | Convention | Examples |
|--------|------|------------|----------|
| `\bb`  | `\mathbb` | `\bb<Capital>` | `\bbZ`, `\bbN`, `\bbF`, `\bbI`, `\bbE` |
| `\bf`  | `\mathbf` | `\bf<lowercase>` | `\bfa`–`\bfz`, also `\bmS` for `\bm{S}` |
| `\ca`  | `\mathcal` | `\ca<Capital>` | `\caA`–`\caW` (A–W) |
| `\fk`  | `\mathfrak` | `\fk<Capital>` | `\fkA`, `\fkM` |
| `\rm`  | `\mathrm` | `\rm<lowercase>` | `\rmd`, `\rmi`, `\rms`, `\rmA`, `\rmB`, `\rme`, `\rmG`, `\rmU`, `\rmW` |
| `\scr` | `\mathscr` | `\scr<Capital>` | `\scrA`, `\scrS`, `\scrT`, `\scrV`, `\scrX`, `\scrY`, `\scrZ` |

**Rule**: Never write `\mathbb{Z}` directly in the document body. Define
`\bbZ` in the preamble and use that. If you need a new letter, add it to
the preamble following the same pattern.

### 4.2 Accented Symbols — Prefix System

| Prefix | Accent | Example |
|--------|--------|---------|
| `\b`   | `\bar` | `\bQ` = \bar{Q}, `\bcaQ` = \bar{\mathcal{Q}} |
| `\h`   | `\hat` | `\ho` = \hat{o}, `\hrho` = \hat{\rho} |
| `\t`   | `\tilde` | `\tW`, `\tcaW`, `\tbfx`, `\tOb`, `\tomega`, `\ta`, `\tn`, `\tB`, `\tP`, `\tOmega` |
| `\o`   | `\overline` | `\ocaW` = \overline{\mathcal{W}}, `\oCl` = \overline{\mathrm{Cl}} |

**Naming pattern for multi-letter**: `\<prefix><base-command-name>`.
Example: `\t` + `\bfx` = `\tbfx` (tilde bold x).

### 4.3 Named Mathematical Objects (mathrm)

For multi-letter names that should appear upright:

```latex
\GHZ, \Bell, \Stab, \Cl, \Var, \Sp, \NOT, \Pauli, \AKLT
\score  — exception, uses \mathbf
\swap   — \mathbb{S}
\Ob     — \mathfrak{O} (special object)
```

### 4.4 Operator Names (operatorname)

```latex
\spa  = span     \supp = supp
\mmod = !\mod    \Sch  = Sch
\diag = diag     \rme  = e (natural exp base)
```

### 4.5 Algorithm-related Terms (textit, not texttt)

```latex
\Ech   = Echelon      \REch   = R-Echelon
\Echz  = Echelon-z    \REchz  = R-Echelon-z
\Echx  = Echelon-x    \REchx  = R-Echelon-x
\cut   = cut          \cutz   = cut-z         \cutx  = cut-x
```

### 4.6 Other Important Macros

```latex
\proj{#1}           — \ket{#1}\bra{#1} (projector)
\half               — ½ in textstyle
\smallfrac[<num>]{<den>} — textstyle fraction, num defaults to 1
\identity           — blackboard 𝟙
\<  and  \>         — \langle and \rangle (OVERRIDES LaTeX originals!)
\epsilon            — redefined to \varepsilon
\eqref{#1}          — \textup{(\ref{#1})}  (parentheses only)
```

---

## 5. Reference Commands — Complete Table

### 5.1 Equation References

| Command | Output | When |
|---------|--------|------|
| `\eqref{eq:X}` | `(1)` | Inside text, just parentheses |
| `\eref{eq:X}` | `Eq.~(1)` | Mid-sentence |
| `\Eref{eq:X}` | `Equation~(1)` | Start of sentence |
| `\eqsref{eq:A}{eq:B}` | `Eqs.~(1) and (2)` | Two equations |

### 5.2 Theorem/Proposition/Lemma/Corollary References

| Command | Output | Plural |
|---------|--------|--------|
| `\thref{thm:X}` | `Theorem~1` | `\thsref{thm:A}` → `Theorems~1` |
| `\Thref{thm:X}` | `Theorem~1` (sentence start) | `\Thsref{thm:A}` |
| `\lref{lem:X}` | `Lemma~1` | `\lsref{lem:A}` → `Lemmas~1` |
| `\Lref{lem:X}` | `Lemma~1` (sentence start) | `\Lsref{lem:A}` |
| `\pref{pro:X}` | `Proposition~1` | `\psref{pro:A}` → `Propositions~1` |
| `\Pref{pro:X}` | `Proposition~1` (start) | `\Psref{pro:A}` |
| `\coref{cor:X}` | `Corollary~1` | — |

### 5.3 Figure/Table/Section/Appendix References

| Command | Output | Plural / Variant |
|---------|--------|-------------------|
| `\fref{fig:X}` | `Fig.~1` | `\fsref{fig:A}{fig:B}` → `Figs.~1 and 2` |
| `\Fref{fig:X}` | `Figure~1` (start) | `\Fsref{fig:A}` → `Figures~1` |
| `\tref{tab:X}` | `Table~1` | `\Tref{tab:X}` (start) |
| `\sref{sec:X}` | `Sec.~1` | — |
| `\aref{app:X}` | `Appendix~1` | `\asref{app:A}` → `Appendices~1` |

### 5.4 Citation Commands

| Command | Output | Usage |
|---------|--------|-------|
| `\rcite{Key}` | `Ref.~\cite{Key}` | Single reference |
| `\rscite{Key1,Key2}` | `Refs.~\cite{Key1,Key2}` | Multiple references |
| `\cite{Key}` | Raw cite | Use only inside `\rcite`/`\rscite` definitions |
| `\nocite{...}` | Uncited entries | Used once for supplement refs |

> **IMPORTANT**: Never use raw `\cite{}` in body text. Always use `\rcite{}`
> or `\rscite{}`.

---

## 6. Label Naming Conventions (with actual examples from MQSECG)

### 6.1 Prefix by Type

| Object | Prefix | Examples from the paper |
|--------|--------|------------------------|
| Equation | `eq:` | `eq:meabudget_new`, `eq:sndef`, `eq:GHZ`, `eq:GlobalLinear` |
| Theorem | `thm:` | `thm:GlobalCl`, `thm:LocalCl`, `thm:Clifford+T`, `thm:GlobalStabProj` |
| Proposition | `pro:` | `pro:LocalCl` |
| Lemma | `lem:` | `lem:WuWv`, `lem:MomentCl`, `lem:MomentClT` |
| Corollary | `cor:` | `cor:Example` |
| Section | `sec:` | `sec:Clifford+T`, `sec:tableau` |
| Supplement section | `sup:` | `sup:empiricalMeans`, `sup:LocalCl`, `sup:Simulation` |
| Figure | `fig:` | `fig:stabstatenorm1`, `fig:GHZ`, `fig:Cl_magic_circuit` |
| Table | `tab:` | `tab:nu`, `tab:Ttype` |
| Algorithm | `alg:` | `alg:sim_Clifford`, `alg:tableau`, `alg:ConStab` |

### 6.2 Naming Style

- Use **camelCase** for multi-word labels: `eq:meabudget_new` mixes snake
  and camel — consistency preferred but not strictly enforced
- **No bare numbers** as the sole identifier (not `eq:1`). Use descriptive names
- Punctuation like `+` is allowed: `thm:Clifford+T`
- Commas are allowed (rarely): `fig:GHZ,mom`

---

## 7. Bibliography Key Naming Conventions

### 7.1 Pattern: `AuthorInitialsYearSuffix`

Each key follows `<AuthorAbbrev><YY>` with optional suffix for
disambiguation:

| Pattern | Example | Meaning |
|---------|---------|---------|
| `FirstAuthor4Letter+YY` | `HuangKP20` | Huang, Kueng, Preskill 2020 |
| `FirstAuthor4Letter+YY` | `Zhu17` | Zhu 2017 (short name = 3 letters) |
| `FirstAuthor4Letter+YY` | `Gros06` | Gross 2006 |
| `2Authors+YY` | `GrosNW21` | Gross+Nezami+Walter 2021 |
| `3Authors+YY` | `HaahHJW16` | Haah, Harrow, Ji, Wu, Yu 2016 |
| `Disambiguation` | `CramPFS10` | Cramer, Plenio, Flammia, Somma... |
| `Disambiguation` | `ChenYZF21` | Chen, Yu, Zeng, Flammia |
| `PhD thesis` | `Gott97` | Gottesman 1997 |
| `PhD thesis` | `Hein21` | Heinrich 2021 |
| `Book` | `NielC10` | Nielsen & Chuang 2010 |
| `Book` | `Foll89` | Folland 1989 |
| `Misc` | `supp` | Supplemental Material reference |

### 7.2 Rules

- **Max ~8 characters** for author part, then 2-digit year
- Author name abbreviation: typically first 4 letters of first author's
  last name + initials of co-authors (1 letter each, capitalized)
- For papers with many authors, use the first few authors' initials
- Two-digit year: `20` → `20`, `2024` → `24`
- Disambiguation: if same first author + year exists, add more co-author
  initials or use a distinguishing suffix

### 7.3 Sorting in ref.bib

Entries are listed in order of first citation appearance in the paper,
NOT alphabetically.

---

## 8. Content Structure

### 8.1 Main Paper Sections (in order)

```
\title{...}
\author{...} / \affiliation{...} / \email{...}    — 3 authors max
\abstract{...}
\date{\today}
\maketitle

[Body]
\emph{Introduction}--- ...
\emph{<Topic 1>}--- ...
\emph{<Topic 2>}--- ...
\emph{Summary}--- ...
\emph{Acknowledgments}--- ...

[Bibliography]
\let\oldaddcontentsline\addcontentsline
\renewcommand{\addcontentsline}[3]{}
\bibliography{ref}
\let\addcontentsline\oldaddcontentsline

[End Matter — Appendices]
\onecolumngrid
\vspace{1cm}
\begin{center}
\textbf{\large End Matter}
\end{center}
\twocolumngrid

\setcounter{equation}{0}
\renewcommand{\theequation}{A\arabic{equation}}
\emph{Appendix A: <Title>}--- ...

\setcounter{equation}{0}
\renewcommand{\theequation}{B\arabic{equation}}
\emph{Appendix B: <Title>}--- ...
...

[Supplemental Material (embedded)]
\clearpage
\newpage
% Reset ALL counters
\setcounter{equation}{0}
\setcounter{figure}{0}
\setcounter{table}{0}
\setcounter{theorem}{0}
\setcounter{lemma}{0}
\setcounter{section}{0}
\setcounter{page}{1}

% Prefix ALL with S
\renewcommand{\theequation}{S\arabic{equation}}
\renewcommand{\thefigure}{S\arabic{figure}}
\renewcommand{\thetable}{S\arabic{table}}
\renewcommand{\thetheorem}{S\arabic{theorem}}
\renewcommand{\thelemma}{S\arabic{lemma}}
\renewcommand{\theproposition}{S\arabic{proposition}}
\renewcommand{\thecorollary}{S\arabic{corollary}}
\renewcommand{\thesection}{S\arabic{section}}

\onecolumngrid
\begin{center}
\textbf{\large <Title>: Supplemental Material}
\end{center}
\tableofcontents
\bigskip
...
```

### 8.2 Section Headings — APS Style (no \section)

Use `\emph{<Title>}---` for section headings in the main paper body.
Appendices use `\emph{Appendix <Letter>: <Title>}---`.
Supplement sections use `\section{<Title>}` with S-prefixed labels.

---

## 9. Theorem/Proof Formatting

### 9.1 Theorem Statement

```latex
\begin{theorem}\label{thm:GlobalCl}
    Suppose $\caE = \Cl(n,d)$ and $\Ob$ is ...
    \begin{equation}\label{eq:GlobalLinear}
        \|\Ob\|_2^2 \leq \|\Ob\|^2_\sh \leq (2d-3)\|\Ob\|_2^2+2\|\Ob\|^2.
    \end{equation}
\end{theorem}
```

Theorems enclose their equations and text.

### 9.2 Proof Format

```latex
\begin{proof}[Proof of \thref{thm:GlobalCl}]
    ...
\end{proof}
```

- Always use `\thref`, `\pref`, `\lref` inside the proof title
- Proof body uses `align` or `equation` environments
- End with `\end{proof}` — no tombstone customization needed

### 9.3 Lemma Reference in Proof Body

```latex
\Lref{lem:WuWv} shows that ...
```

Use `\Lref` (capitalized) when referring to a lemma at the start of a
sentence within a proof.

---

## 10. Figure Conventions

### 10.1 Naming

```
Main paper figures:   fig1.png, fig2.png, ..., fig6.png
Supplement figures:   figS1.png, figS2.png, ..., figS6.pdf
Other:                gadget.png
```

### 10.2 Sizing

| Context | Width |
|---------|-------|
| Single-column figure | `0.48\textwidth` |
| Slightly smaller single-col | `0.44\textwidth` |
| Wide figure* (main) | `0.8\textwidth` |
| Wide figure* (supplement) | `0.85\textwidth` |
| Narrow supplement figure | `0.7\textwidth` |
| Inline diagram (gadget) | `0.35\textwidth` |
| Full-width supplement | `0.95\textwidth` |

### 10.3 Placement Options

- Regular figures: `[tb]` or `[tbp]`
- Wide figures: `[tbp]` (figure* environment)
- Placement is always specified

### 10.4 Captions

```
\caption{Shadow norm associated with the projector $\Ob$ onto a stabilizer
state with respect to the Clifford circuit (upper plot) and Clifford circuit
supplemented by one canonical $T$ gate (lower plot). Here $\Ob_0$ denotes
the traceless part of $\Ob$.}
```

- Descriptive, can be multi-sentence
- Period at end
- Math mode for symbols

---

## 11. Table Conventions

### 11.1 Environment

Always use `table*` for wide tables spanning both columns:

```latex
\begin{table*}
\renewcommand{\arraystretch}{1.8}
\caption{\label{tab:nu} Specific choice of a primitive element ...}
\centering
\begin{tabular}{{p{1.2cm}<{\centering}|p{0.8cm}<{\centering}...}}
    \hline\hline
    $d$ & $3$ & $5$ & ... \\
    \hline
    $\nu$ & $2$ & $2$ & ... \\
    \hline\hline
\end{tabular}
\end{table*}
```

### 11.2 Style Details

- `\renewcommand{\arraystretch}{1.8}` for vertical spacing
- `\hline\hline` at top and bottom
- Column type: `p{<width>}<{\centering}` for centered fixed-width columns
- `\caption{\label{tab:X} Caption text}` — label inside caption
- Use `\centering` inside the float

---

## 12. Algorithm Conventions

### 12.1 Standard Boilerplate

```latex
\begin{algorithm}[tb]
\SetAlgoLined
\SetKwInOut{Input}{Input}
\SetKwInOut{Output}{Output}
\Input{...}
\Output{...}
<body>\;
\caption{Data acquisition for a Clifford circuit}
\label{alg:sim_Clifford}
\end{algorithm}
```

### 12.2 Inline Comments

```latex
\tcp*{See \sref{sec:construct tableau}}       % inline comment
\tcp*[f]{See \sref{sec:zbasismeasure}}         % comment after line
```

- `\tcp*{...}` — inline comment on its own line
- `\tcp*[f]{...}` — comment on the same line as code ("follows")
- Use `\sref` inside comments for cross-references

---

## 13. Equation Environment Preferences

- `\begin{equation}...\end{equation}` for single equations (numbered)
- `\begin{align}...\end{align}` for multi-line equations (each line numbered
  by default)
- Use `\nonumber` to suppress numbering on specific lines
- `\begin{aligned}...\end{aligned}` inside `\begin{equation}` for
  multi-line single-numbered equations

---

## 14. Spacing Commands

| Command | Usage |
|---------|-------|
| `\bigskip` | After `\tableofcontents` in supplement, before appendix content |
| `\vspace{1cm}` | Before "End Matter" heading |
| `\medskip` | Not used; prefer `\bigskip` |
| `\quad` | Inline spacing in math |
| `\,` | Thin space in math (e.g., `a,b\in \bbF_d`) |

---

## 15. Author Block Format

```latex
\author{<Full Name>}
\affiliation{<Institution>, <City> <Zip>, <Country>}
\affiliation{<Second Affiliation>}
\affiliation{<Third Affiliation>}

\author{<Corresponding Author>}
\email{<email@example.edu>}
\affiliation{...}
```

- Three authors maximum in the template
- Corresponding author gets `\email{}` placed between `\author{}` and
  `\affiliation{}`
- Multiple affiliations: list sequentially

---

## 16. Supplement-Specific Conventions

### 16.1 Counter Prefixing

All supplement counters use "S" prefix:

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

### 16.2 Standalone Supplement (supplement.tex)

When supplement is a separate file:
- Add `\externaldocument{MQSECG}` (or main file name) via `xr` package
- All the same macros as main file (copy preamble exactly)
- `\onecolumngrid` layout (different from main's twocolumn)
- Use `\maketitle` with full author block (not just `\begin{center}`)
- Counter reset happens BEFORE `\begin{document}`

### 16.3 Embedded Supplement (at end of main .tex)

When supplement is embedded in main file:
- `\clearpage` then `\newpage`
- Reset all counters
- Use `\begin{center}...\end{center}` heading (no `\maketitle`)
- `\tableofcontents` then `\bigskip`

---

## 17. Cross-Referencing Supplement from Main

Use `\sref{sup:label}` in the main text:
```latex
see \sref{sup:empiricalMeans} in Supplemental Material (SM) \cite{supp}
```

The `\cite{supp}` is always included alongside the first SM reference to
point readers to the SM section of the paper.

---

## 18. Equation Tagging for Important Equations

Key equations use `\label` for cross-referencing. Derivative/intermediate
equations may be left unlabeled or labeled with the `\label` inside
`\begin{equation}`.

In supplement proofs, equations from the main paper are re-referenced
using `\eref{eq:...}` via the `xr` cross-reference mechanism.

---

## 19. Naming Conventions Summary for New Content

### 19.1 When Adding a New Definition/Command

| What | Pattern | Example |
|------|---------|---------|
| New mathbb letter | `\bb<X>` | `\bbK` for \mathbb{K} |
| New mathbf letter | `\bf<x>` | `\bfk` for \mathbf{k} |
| New mathcal letter | `\ca<X>` | `\caK` for \mathcal{K} |
| New named object (mathrm) | `\<Name>` | `\Bell`, `\GHZ` |
| New operator | `\<name>` (operatorname) | `\spa`, `\supp` |
| New accented symbol | `<prefix><base>` | `\tbfx` = \tilde{\mathbf{x}} |

### 19.2 When Adding a New Theorem

```latex
\newtheorem{<name>}{<Display Name>}    % in preamble
\label{thm:<CamelCase>}                 % on the environment
```

### 19.3 When Adding a New Label

- Always include a type prefix
- Be descriptive (someone should understand what it refers to from the name)
- Use camelCase for multi-word names
- Avoid spaces; use underscores as word separators if needed

### 19.4 When Adding a New Bibliography Entry

- Key: `FirstAuthor4Letter<CoAuthorInitials><YY>`
- Co-author initials: 1 capital letter each
- If the same key already exists, add more author initials or a suffix
- Two-digit year (e.g., `24` for 2024)
- Place in ref.bib in first-citation order

---

## 20. Common Pitfalls to Avoid

1. **Don't write** `\langle`, always use `\<` (which is redefined)
2. **Don't write** raw `\cite{}` in body text; use `\rcite{}` or `\rscite{}`
3. **Don't write** `\varepsilon`; the macro `\epsilon` is already redefined
4. **Don't write** `\frac{1}{2}` in inline text; use `\half` or `\smallfrac`
5. **Don't write** `\mathbb{Z}` directly; define and use `\bbZ`
6. **Don't write** `\text{span}`; use `\spa`
7. **Don't use** `\section{}` in main paper body; use `\emph{Title}---`
8. **Don't forget** to reset equation counters for each appendix
9. **Don't forget** to suppress `\addcontentsline` around the bibliography
10. **Don't use** `\begin{proof}` without the optional `[Proof of ...]` title
