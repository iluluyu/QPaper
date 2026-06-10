# Review Checklist

Use this checklist when the user asks to review a qpaper manuscript or template. Report in Chinese by default.

## Template Invariants

- The document class is `aps,pra` when the manuscript is using the qpaper/MQSECG PRA template.
- The preamble keeps the package support, theorem environments, geometry adjustment, and macros needed by the current manuscript.
- Package changes are intentional; do not remove legacy duplicate-looking graphics packages during a style-only review.
- Main body uses `\emph{Title}---` rather than `\section{}` when it is a Letter-style qpaper draft.
- Appendix equation counters reset and use `A1`, `B1`, etc. when an appendix introduces separately numbered equations.
- Supplemental Material counters use `S` prefixes.
- Bibliography uses `\bibliography{ref}` with the local `\addcontentsline` suppression block when needed.
- Labels have typed prefixes and are descriptive.
- Cross-reference commands match the object and sentence position.
- New bibliography keys follow compact author-year naming unless the manuscript already has another consistent key convention.

## Correct Earlier Overrules

- Do not flag ordinary raw `\cite{}` as wrong.
- Do not flag every `\langle`/`\rangle`; only prefer `\<`/`\>` for bra-ket-style notation.

## Stable Habits

- Figure widths and placements follow nearby MQSECG patterns.
- Tables use the wide-table style when content benefits from it.
- Proofs include `[Proof of ...]` when ambiguity is possible.
- New macros follow the prefix system.
- Captions include enough context: observable/state/protocol, fixed parameters, averaging convention, and plotted metric when relevant.
- Supplement-only references are retained with `\nocite{...}` or visible citations.
- Standalone supplement uses `xr` and `\externaldocument{<main>}` correctly.

## Do Not Over-Enforce

- Do not require every MQSECG package, macro, or named object if the new manuscript does not use it.
- Do not require figure filenames like `fig1.png`; they are drafting examples.
- Do not treat MQSECG's subject-specific labels or notation as mandatory for unrelated quantum physics topics.

## Focused File Checks

- For preamble changes, read `preamble-macros.md`.
- For figure/table/algorithm changes, read `figures-tables-algorithms.md`.
- For End Matter or SM changes, read `appendix-supplement.md`.
- For references, read `citation-bib.md`.
- For labels and refs, read `labels-refs.md`.
