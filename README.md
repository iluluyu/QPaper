# QPaper — Quantum Physics Paper LaTeX Template

LaTeX templates and writing conventions for quantum physics papers, based on
the APS Physical Review A submission format used in:

> **Qudit Shadow Estimation Based on the Clifford Group and the Power of a
> Single Magic Gate** — Mao, Yi, Zhu (2025)

## File Overview

```text
qpaper/
├── MQSECG.tex              # Original paper (reference)
├── supplement.tex           # Original supplement (reference)
├── template_main.tex        # Main paper template
├── template_supplement.tex  # Standalone supplement template
├── ref.bib                  # Bibliography (first-citation order)
├── main.py                  # Python entry point
├── pyproject.toml           # Project metadata
├── CLAUDE.md                # Project config (auto-loaded by Claude Code)
├── README.md                # This file
└── .claude/skills/
    ├── qpaper-writing.md    # English writing skill
    └── qpaper-review.md     # Chinese review skill
```

## Quick Start

### Start a new paper

```bash
cp template_main.tex my_paper.tex
cp template_supplement.tex my_supplement.tex
```

Replace all `<...>` placeholders with actual content.

### In Claude Code

Use the built-in skills for guidance when writing or reviewing:

- `/qpaper-writing` — Get help with LaTeX conventions, macro naming,
  cross-references, figure formatting, etc.
- `/qpaper-review` — Review papers against all template conventions (in Chinese)

## Key Conventions at a Glance

### Naming System

Every math symbol follows a prefix convention:

| Prefix | Font | Example |
| ------ | ---- | ------- |
| `\bb`  | `\mathbb` | `\bbZ` → ℤ |
| `\bf`  | `\mathbf` | `\bfx` → **x** |
| `\ca`  | `\mathcal` | `\caH` → ℋ |
| `\rm`  | `\mathrm` | `\rmd` → d |
| `\scr` | `\mathscr` | `\scrA` → 𝒜 |

### Cross-References

| Command | Output | When |
| ------- | ------ | ---- |
| `\eref{eq:X}` | `Eq.~(1)` | Mid-sentence |
| `\Eref{eq:X}` | `Equation~(1)` | Sentence start |
| `\thref{thm:X}` | `Theorem~1` | Mid-sentence |
| `\fref{fig:X}` | `Fig.~1` | Mid-sentence |
| `\rcite{Key}` | `Ref.~[N]` | Citation |

Capitalized versions (`\Thref`, `\Fref`, etc.) are for sentence starts only.

### Labels

```text
eq:meabudget_new    thm:GlobalCl       fig:stabstatenorm1
lem:WuWv            pro:LocalCl        alg:sim_Clifford
sup:empiricalMeans  tab:nu             sec:introduction
```

### Bibliography Keys

Pattern: `<FirstAuthor4Letters><CoAuthorInitials><YY>`

```text
HuangKP20   Gros06      HaahHJW16   NielC10
Zhu17       GrosNW21    Gott97      Foll89
```

Entries in `ref.bib` are ordered by first citation appearance.

### Section Headings

Main body uses APS style (no `\section`):

```latex
\emph{Introduction}--- ...
\emph{Summary}--- ...
\emph{Acknowledgments}--- ...
```

Appendices and supplement use `\section{}`.

### Figure Sizing

| Context | Width |
| ------- | ----- |
| Single column | `0.48\textwidth` |
| Wide (figure*) | `0.8\textwidth` |
| Supplement wide | `0.85\textwidth` |

### Proof Format

```latex
\begin{proof}[Proof of \thref{thm:X}]
    ...
\end{proof}
```

## Dependencies

- LaTeX distribution with `revtex4-2` class
- Standard packages: `physics`, `algorithm2e`, `tikz`, `qcircuit`, etc.
- Python >= 3.14 (for auxiliary scripts)

## Reference

For complete conventions, see the skill files in `.claude/skills/` or
the [qpaper-writing.md](qpaper-writing.md) reference document.

## License

MIT
