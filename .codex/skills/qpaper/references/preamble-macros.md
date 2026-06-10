# Preamble, Packages, And Macros

Use this file when editing the LaTeX preamble, adding macros, or checking whether a manuscript still follows the `MQSECG.tex` style. Treat package order and macro families as reusable habits, while treating topic-specific commands as examples to keep only when useful.

## Document Class

Main paper and standalone supplement both use:

```latex
\documentclass[aps,pra,twocolumn,nofootinbib,superscriptaddress,10pt,floatfix,longbibliography]{revtex4-2}
```

`aps,pra` is the project default when using this template. Change it only with an explicit journal target or advisor instruction.

## Main-Paper Package Habit

Keep package order close to `MQSECG.tex` when starting from the project templates:

```latex
\usepackage{float}
\usepackage{minitoc}
\usepackage[toc,page,header]{appendix}
\usepackage{physics}
\usepackage{xfrac}
\usepackage{graphicx}
\usepackage{subfigure}
\usepackage{mathdots}
\usepackage{amsfonts,amssymb,amsmath}
\usepackage{bm}
\usepackage{mathrsfs}
\usepackage[]{graphics,graphicx,epsfig}
\usepackage{amsthm}
\usepackage{csquotes}
\MakeOuterQuote{"}
\usepackage{epstopdf}
\usepackage{tikz}
\usepackage[ruled,linesnumbered]{algorithm2e}
\usepackage{paralist}
\usepackage{diagbox}
\usepackage[inline]{enumitem}
\usepackage{qcircuit}
\usepackage{dsfont}
\usepackage{hyperref}
```

During a style-only pass, do not deduplicate legacy `graphicx`/`graphics` package lines just because they look redundant. In a deliberate cleanup or a different journal template, package choices can be revisited.

## Supplement Package Habit

The standalone supplement is close to the main preamble, but uses cross-document references:

```latex
\usepackage{xr}
\usepackage{dsfont}
\externaldocument{MQSECG}
```

Replace `MQSECG` with the main `.tex` filename without extension when creating a new project. If the supplement needs `\bmS` or other bold math symbols copied from the main paper, keep or add `\usepackage{bm}` deliberately.

## Geometry

Use the same text-width adjustment as the reference paper when staying with the qpaper template:

```latex
\addtolength{\textwidth}{-0.5in}
\addtolength{\oddsidemargin}{0.25in}
\addtolength{\evensidemargin}{0.25in}
```

## Theorem Environments

Keep these environments available in qpaper templates:

```latex
\newtheorem{theorem}{Theorem}
\newtheorem{problem}{Problem}
\newtheorem{lemma}{Lemma}
\newtheorem{proposition}{Proposition}
\newtheorem{definition}{Definition}
\newtheorem{corollary}{Corollary}
```

## Font Prefix System

Use the existing prefix families instead of inventing unrelated macro names. New papers do not need every listed command; they should keep the family pattern for the symbols they actually use.

| Family | Meaning | Current examples |
| --- | --- | --- |
| `\bb` | `\mathbb` | `\bbZ`, `\bbN`, `\bbF`, `\bbI`, `\bbE` |
| `\bf` | `\mathbf` lowercase vectors | `\bfa`, `\bfb`, `\bfe`, `\bfg`, `\bfh`, `\bfi`, `\bfj`, `\bfm`, `\bfp`, `\bfq`, `\bfr`, `\bfs`, `\bfu`, `\bfv`, `\bfw`, `\bfx`, `\bfy`, `\bfz` |
| `\bm` | `\bm` bold symbols | `\bmS` in the main paper |
| `\ca` | `\mathcal` | `\caB`, `\caC`, `\caD`, `\caE`, `\caG`, `\caH`, `\caJ`, `\caL`, `\caM`, `\caO`, `\caP`, `\caQ`, `\caR`, `\caS`, `\caT`, `\caU`, `\caV`, `\caW` |
| `\fk` | `\mathfrak` | `\fkA`, `\fkM` |
| `\rm` | upright roman or exponential | `\rmd`, `\rmi`, `\rms`, `\rmA`, `\rmB`, `\rme`, `\rmG`, `\rmU`, `\rmW` |
| `\scr` | `\mathscr` | `\scrA`, `\scrS`, `\scrT`, `\scrV`, `\scrX`, `\scrY`, `\scrZ` |

When adding a new macro, follow the closest existing family and avoid redefining a command already provided by a package.

## Operators And Named Objects

Use `\operatorname` for mathematical operators:

```latex
\spa
\Sch
\supp
\diag
```

When the corresponding concepts appear, keep project-style upright/named objects in `\mathrm`, `\mathbb`, `\mathbf`, or `\mathfrak` form:

```latex
\score \NOT \GHZ \AKLT \Bell \Pauli \Stab
\pos \N \pro \LD \RD \Var \Sp \orb \sh
\even \odd \Cl \oCl \Ob \swap \sym \ns \rk \len
```

Algorithmic names use italic text commands when the manuscript uses those tableau/echelon algorithms:

```latex
\Ech \Echz \Echx \REch \REchz \REchx \cut \cutz \cutx
```

## Accents And Special Symbols

The MQSECG main paper uses these accents:

```latex
\bQ \bcaQ \ho \hrho \tW \tcaW \ocaW \tbfx \tcaG \tcaJ \tOb \tomega
```

The MQSECG standalone supplement also uses:

```latex
\ta \tn \tB \tP \tOmega
```

Keep these special macros when the notation needs them:

```latex
\def\identity{\leavevmode\hbox{\small1\kern-3.8pt\normalsize1}}
\newcommand{\half}{\mbox{$\textstyle \frac{1}{2}$}}
\newcommand{\smallfrac}[2][1]{\mbox{$\textstyle \frac{#1}{#2}$}}
\newcommand{\proj}[1]{\ket{#1}\bra{#1}}
\renewcommand{\epsilon}{\varepsilon}
```

`MQSECG.tex` overrides:

```latex
\def\<{\langle}
\def\>{\rangle}
```

Use `\<...\>` for bra-ket-style brackets and compact inner products. Do not mechanically rewrite ordinary expectation values if the surrounding text already uses standard `\langle...\rangle` notation consistently.

The project also redefines `\eqref`:

```latex
\def\eqref#1{\textup{(\ref{#1})}}
```

This is intentional in the template. For prose references, prefer `\eref{...}` or `\Eref{...}` instead.
