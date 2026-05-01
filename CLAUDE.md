# Project: qpaper — Quantum Physics Paper Template

This project provides LaTeX templates and writing conventions for quantum
physics papers, based on the APS Physical Review A submission format used by
Mao, Yi, Zhu (2025) in `MQSECG.tex` and `supplement.tex`.

## Code Style

- Use 8-space indentation for all Python code.
- Use `pyproject.toml` for project metadata.

## LaTeX Skills

For detailed writing conventions, invoke the skills:

| Skill | Language | Purpose |
|-------|----------|---------|
| `/qpaper-writing` | English | Writing and editing `.tex` files |
| `/qpaper-review` | 中文 | Reviewing and checking conventions |

Key files:
- [template_main.tex](template_main.tex) — Main paper template
- [template_supplement.tex](template_supplement.tex) — Standalone supplement template
- [ref.bib](ref.bib) — Bibliography in first-citation order

Quick rules:
- Never use raw `\cite{}` in text — use `\rcite{}` or `\rscite{}`
- Never use `\langle` / `\rangle` — use `\<` / `\>`
- Never write `\mathbb{Z}` directly — define and use `\bbZ`
- Section headings in main body: `\emph{Title}---`, not `\section{}`
- Bibliography keys: `<AuthorAbbrev><YY>` (e.g. `HuangKP20`)
- Labels: `<type>:<camelCase>` (e.g. `eq:sndef`, `thm:GlobalCl`)
- Bib file in first-citation order, not alphabetical
