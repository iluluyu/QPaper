# QPaper Style Guide

This guide summarizes stable habits in `MQSECG.tex` and `supplement.tex`. The goal is to preserve useful, repeatable habits without freezing every local choice from one paper. For detailed package, macro, figure, table, algorithm, appendix, supplement, citation, and label rules, load the focused files in this same `references/` directory.

## Rule Strength

| Strength | Meaning | Review behavior |
| --- | --- | --- |
| Template invariant | Needed when using this qpaper/MQSECG PRA template | Flag as a real issue unless the manuscript explicitly targets another format |
| Stable habit | Repeated style that improves consistency or drafting speed | Suggest or apply when useful, but do not treat as a fatal error |
| Local example | A choice tied to MQSECG's topic, figures, or existing labels | Preserve existing uses; do not force onto new manuscripts |

## Template Invariants

- Main paper document class:
  ```latex
  \documentclass[aps,pra,twocolumn,nofootinbib,superscriptaddress,10pt,floatfix,longbibliography]{revtex4-2}
  ```
- Standalone supplement uses `xr` and `\externaldocument{<main>}` for cross-file references; see `appendix-supplement.md`.
- Theorem environments needed by the templates: `theorem`, `problem`, `lemma`, `proposition`, `definition`, `corollary`.
- Embedded supplement resets equation, figure, table, theorem, lemma, proposition, corollary, section, and page counters, then prefixes them with `S`.

## Stable Defaults

- Main paper packages follow the MQSECG order by default; see `preamble-macros.md`.
- Page geometry follows the reference paper by default:
  ```latex
  \addtolength{\textwidth}{-0.5in}
  \addtolength{\oddsidemargin}{0.25in}
  \addtolength{\evensidemargin}{0.25in}
  ```
- Main body headings use `\emph{Title}---` in the Letter-style two-column body. If a future manuscript is a long article rather than a Letter-style draft, sectioning can be revisited deliberately.
- Appendices use `\emph{Appendix A: Title}---`. Reset equation numbering before appendices that need independent appendix equation numbers; MQSECG explicitly resets Appendix A and Appendix B, while later short appendices do not always introduce a new counter block.

## Macro Habits

Define frequently used mathematical symbols in the preamble, then use short commands in the body. The complete MQSECG macro habit is in `preamble-macros.md`; this table is only the quick memory aid.

| Prefix | Meaning | Examples |
| --- | --- | --- |
| `\bb` | blackboard bold | `\bbF`, `\bbI`, `\bbE` |
| `\bf` | bold vectors | `\bfx`, `\bfy`, `\bfu` |
| `\ca` | calligraphic | `\caH`, `\caE`, `\caM` |
| `\fk` | fraktur | `\fkA`, `\fkM` |
| `\rm` | upright roman | `\rmd`, `\rmi`, `\rme` |
| `\scr` | script | `\scrV`, `\scrT`, `\scrZ` |

Use `\operatorname` for operators such as `\spa`, `\supp`, `\diag`, and `\Sch`. Use upright `\mathrm` commands for named objects such as `\GHZ`, `\AKLT`, `\Bell`, `\Pauli`, `\Stab`, `\Cl`, `\Var`, and `\Sp`.

Use special macros from MQSECG when they match the manuscript notation:

```latex
\proj{#1}
\half
\smallfrac[<num>]{<den>}
\identity
\epsilon
\< and \>
```

These macros are conveniences. Do not add unused subject-specific commands just to mimic MQSECG.

## Structure

Main paper order:

1. title, authors, affiliations, corresponding email
2. abstract, date, `\maketitle`
3. `\emph{Introduction}---`
4. topical sections with `\emph{Section title}---`
5. `\emph{Summary}---`
6. `\emph{Acknowledgments}---`
7. bibliography block
8. End Matter appendices
9. optional embedded Supplemental Material

The End Matter title follows MQSECG by default:

```latex
\onecolumngrid
\vspace{1cm}
\begin{center}
\textbf{\large End Matter}
\end{center}
\twocolumngrid
```

## Figures, Tables, Algorithms

Use `figures-tables-algorithms.md` for the detailed habits. In short: single-column plots often sit around `0.48\textwidth`, circuit diagrams can be slightly narrower, wide simulation plots use `figure*`, and long supplement figures/tables are allowed to use much wider values in one-column layout. These are layout starting points, not fixed dimensions.

## Proofs

Use named proof headings when the proof is not immediately obvious:

```latex
\begin{proof}[Proof of \thref{thm:example}]
...
\end{proof}
```

Use `\Lref`, `\Thref`, and `\Pref` at sentence start; use lowercase variants mid-sentence.
