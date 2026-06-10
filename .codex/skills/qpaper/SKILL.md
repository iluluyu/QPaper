---
name: qpaper
description: Project-level AI guide for writing, initializing, and reviewing qpaper quantum physics LaTeX manuscripts in the MQSECG.tex style. Use for creating new papers from templates, editing template_main.tex or template_supplement.tex, summarizing MQSECG conventions, handling macros, labels, references, citations, figures, tables, algorithms, appendices, supplemental material, and ref.bib. Respond in Chinese by default when the user writes Chinese.
metadata:
  short-description: QPaper manuscript templates and MQSECG style
---

# QPaper

Use this project guide for qpaper manuscripts that should follow the writing habits of `MQSECG.tex` and `supplement.tex`. Although the directory is placed under `.codex/skills/`, the contents are plain Markdown and LaTeX assets so any AI assistant can follow them.

## Core Workflow

1. Identify the task type: initialize a paper, edit LaTeX, add references, review conventions, or update templates.
2. For initialization, copy from `assets/template_main.tex` and, when needed, `assets/template_supplement.tex` using shell commands.
3. For local insertions, reuse snippets in `assets/snippets/`.
4. For style decisions, load only the relevant reference file:
   - `references/style-guide.md` for the overall MQSECG writing model and hard/soft rule separation.
   - `references/preamble-macros.md` for document class, packages, theorem environments, font commands, operators, and special macros.
   - `references/figures-tables-algorithms.md` for figure, table, circuit figure, and `algorithm2e` habits.
   - `references/appendix-supplement.md` for End Matter, embedded Supplemental Material, and standalone supplement layout.
   - `references/citation-bib.md` for citation commands, `ref.bib` keys, journal abbreviations, and supplemental reference entries.
   - `references/labels-refs.md` for labels and cross-reference commands.
   - `references/review-checklist.md` for convention reviews.
5. Preserve user changes. Do not rewrite unrelated manuscript content.

## Rule Strength

- Treat template invariants as hard only when the manuscript is intentionally using the qpaper/MQSECG PRA template.
- Treat style habits as defaults that speed up drafting and keep papers uniform; adapt them when the paper's topic, journal, or advisor instruction requires it.
- Treat MQSECG-specific examples, such as figure filenames, subject-specific macros, and particular labels, as examples or historical exceptions rather than rules to impose on new papers.
- When reviewing, flag real inconsistencies and likely mistakes first. Do not turn a useful habit into a blocking error.

## Initialization

From the repository root, create a new main paper with:

```bash
cp .codex/skills/qpaper/assets/template_main.tex my_paper.tex
```

Create a standalone supplement when needed:

```bash
cp .codex/skills/qpaper/assets/template_supplement.tex my_paper_supplement.tex
```

Use `cp -i` instead of `cp` when you want the shell to ask before overwriting an existing file.

Python is allowed for checks, data processing, template validation, and later automation. Keep the basic paper initialization path copy-command based so any AI assistant or human can run it immediately.

## Important Style Corrections

- `MQSECG.tex` uses `aps,pra`, not `aps,prl`.
- Raw `\cite{...}` is allowed for ordinary citations.
- Use `\rcite{...}` and `\rscite{...}` only when the prose explicitly says `Ref.` or `Refs.`.
- Prefer `\<` and `\>` for ket/bra-style brackets, but do not mechanically rewrite every natural `\langle ... \rangle` expectation-value expression.
- Figure names like `fig1.png` and `figS1.png` are useful habits, not mandatory rules.
