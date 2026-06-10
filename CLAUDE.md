# Project: qpaper

This project provides MQSECG-style LaTeX templates and conventions for quantum physics papers.

## Project Guide

Use the project-level qpaper guide:

```text
.codex/skills/qpaper/SKILL.md
```

The guide name is `qpaper`. It covers paper initialization, LaTeX writing, convention review, citations, labels, figures, tables, algorithms, appendices, supplemental material, and `ref.bib` maintenance. The directory is Codex-compatible, but the content is plain Markdown/LaTeX so any AI assistant can follow it.

## Key Files

- `MQSECG.tex` — reference main paper and style source
- `supplement.tex` — reference supplement
- `template_main.tex` — root main-paper template
- `template_supplement.tex` — root standalone supplement template
- `.codex/skills/qpaper/assets/` — templates and snippets copied with shell commands
- `.codex/skills/qpaper/references/` — project writing conventions
- `Roadmap.md` — design decisions and future work

## Quick Rules

- Main document class should match `MQSECG.tex`: `aps,pra`, not `aps,prl`.
- Main body headings use `\emph{Title}---`, not `\section{}`.
- Raw `\cite{}` is allowed for ordinary citations.
- Use `\rcite{}` and `\rscite{}` only when the prose needs `Ref.` or `Refs.`.
- Prefer project macros such as `\bbF`, `\caH`, `\bfx`, `\GHZ`, `\Stab`, and `\Cl`.
- Labels should use typed prefixes such as `eq:`, `thm:`, `fig:`, `tab:`, `alg:`, and `sup:`.

## Initialization

Use shell copies from the repository root:

```bash
cp .codex/skills/qpaper/assets/template_main.tex my_paper.tex
cp .codex/skills/qpaper/assets/template_supplement.tex my_paper_supplement.tex
```

Python is allowed for later checks, data processing, or automation. Only the basic paper initialization flow should remain copy-command based.

## Checks

Run the project consistency checks with:

```bash
python scripts/check_qpaper.py
```

## Reference Files

- `references/style-guide.md` — overall structure and rule priority
- `references/preamble-macros.md` — packages, theorem environments, fonts, macros
- `references/figures-tables-algorithms.md` — figures, tables, captions, algorithms
- `references/appendix-supplement.md` — End Matter, appendices, Supplemental Material
- `references/citation-bib.md` — citations and `ref.bib`
- `references/labels-refs.md` — labels and cross-references
- `references/review-checklist.md` — review checklist
