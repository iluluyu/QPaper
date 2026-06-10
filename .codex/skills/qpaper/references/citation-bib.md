# Citation And Bibliography Guide

## Citation Commands

`MQSECG.tex` uses three citation styles:

- Raw `\cite{Key}` for ordinary factual citations.
- `\rcite{Key}` when the prose says `Ref. [N]`.
- `\rscite{Key1,Key2}` when the prose says `Refs. [N,M]`.

Do not enforce a blanket ban on raw `\cite{}`. This was an earlier overcorrection and does not match the reference paper.

Examples:

```latex
The classical shadow protocol was proposed in \cite{HuangKP20}.
The construction follows \rcite{Hein21}.
We combine the methods of \rscite{KoenS14,Hein21}.
```

When the main text first refers to Supplemental Material, MQSECG style uses:

```latex
see \sref{sup:empiricalMeans} in Supplemental Material (SM) \cite{supp}
```

## Bib Keys

Use compact author-year keys as the project default:

```text
HuangKP20
Zhu17
Gros06
GrosNW21
HaahHJW16
NielC10
Gott97
Hein21
```

Pattern: first author's surname abbreviation, coauthor initials when useful, and two-digit year. This is a naming habit, not a reason to rename an existing clean bibliography.

More precise habits from `ref.bib`:

- Single-author keys often use a short surname plus year: `Zhu17`, `Gros06`, `Gott97`, `Hein21`, `Pres18`.
- Two-author keys usually use first surname plus coauthor initial: `KuenG15`, `KoenS14`, `KohG22`, `HowaV12`, `AaroG04`.
- Three-author keys usually use first surname plus multiple initials: `HuangKP20`, `GrosNW21`, `RingMPS22`, `ChenYZF21`, `HuanTFS23`.
- Long author lists still keep a compact key based on the visible leading authors, such as `HaahHJW16`, `CramPFS10`, `ChiHZM22`, `StriMPE22`, `ZhanSFZ21`.
- Preserve existing keys even when they are imperfect. Avoid renaming keys across the manuscript unless the user asks for a full bib normalization pass.

The key is a local handle, not a publication title. Do not use verbose keys like `HuangKuengPreskillClassicalShadows2020` in this project unless the existing manuscript has already moved to that convention.

## ref.bib Ordering

Keep `ref.bib` close to first-citation order. Do not alphabetize it unless the user explicitly requests that workflow.

`supp` appears at the top because it supports the Supplemental Material note, even though its visible citation is embedded in the prose. Keep it available for MQSECG-style papers with embedded or standalone supplemental material; omit it when the paper has no SM citation.

When the main text uses `\nocite{...}` to force supplement-only references into the bibliography, keep those keys in `ref.bib` and do not remove them just because they are not in a visible `\cite{...}`.

## Entry Types And Journal Names

Existing entries mix `@article`, `@Article`, `@inproceedings`, `@book`, `@phdthesis`, and `@misc`. Preserve valid existing entries rather than normalizing capitalization mechanically.

Journal names are abbreviated in physics style:

```bibtex
journal={Nat. Phys.}
journal={Phys. Rev. A}
journal={Phys. Rev. Lett.}
journal={PRX Quantum}
journal={J. Math. Phys.}
journal={Commun. Math. Phys.}
journal={Quantum}
```

For arXiv-only references, `MQSECG` style uses the arXiv identifier or archive name in the `journal` field, for example:

```bibtex
journal={arXiv:2410.13575}
```

Keep title capitalization protected with braces when needed, especially for names like `{Clifford}`, `{Greenberger-Horne-Zeilinger}`, `{Hadamard}`, `{Gottesman-Knill}`, and `{C}` in proper names.

## Supplemental Reference Entry

Keep a `supp` entry available when using MQSECG-style embedded supplemental material:

```bibtex
@misc{supp,
  note = {See Supplemental Material, which includes Refs. [...], for proofs and additional results.}
}
```
