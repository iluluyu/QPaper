# Labels And Cross-References

## Label Prefixes

Use descriptive labels with type prefixes as the default for new writing.

| Type | Prefix | Example |
| --- | --- | --- |
| Equation | `eq:` | `eq:meabudget_new` |
| Theorem | `thm:` | `thm:GlobalCl` |
| Proposition | `pro:` | `pro:LocalCl` |
| Lemma | `lem:` | `lem:WuWv` |
| Corollary | `cor:` | `cor:example` |
| Figure | `fig:` | `fig:stabstatenorm1` |
| Table | `tab:` | `tab:nu` |
| Algorithm | `alg:` | `alg:sim_Clifford` |
| Main/technical section | `sec:` | `sec:tableau` |
| Supplement section | `sup:` | `sup:empiricalMeans` |

Prefer meaningful names over numeric labels. Mixed camelCase and underscores exist in MQSECG; preserve nearby style rather than renaming old labels.

Historical exceptions exist:

- `\label{symprod}` appears without an `eq:` prefix in the supplement. Treat it as legacy and do not create new bare equation labels.
- Some labels contain spaces, commas, or plus signs, such as `eq:local linear`, `fig:GHZ,mom`, `thm:Clifford+T`, and `alg:sim_Clifford+T`. Preserve existing labels to avoid breaking references. For new labels, prefer descriptive ASCII names without spaces.
- Supplement labels may use both `sup:` for supplement sections and `sec:` for technical sections. Prefer `sup:` when the label is primarily used from the main paper to point into SM.

## Reference Commands

Use the project macros instead of raw `\ref` where they make the prose clearer. Raw `\ref` is acceptable for ranges or object types without a project macro.

| Object | Mid-sentence | Sentence start |
| --- | --- | --- |
| Equation | `\eref{eq:x}` | `\Eref{eq:x}` |
| Theorem | `\thref{thm:x}` | `\Thref{thm:x}` |
| Proposition | `\pref{pro:x}` | `\Pref{pro:x}` |
| Lemma | `\lref{lem:x}` | `\Lref{lem:x}` |
| Figure | `\fref{fig:x}` | `\Fref{fig:x}` |
| Table | `\tref{tab:x}` | `\Tref{tab:x}` |
| Section | `\sref{sec:x}` | context-dependent |
| Appendix | `\aref{app:x}` | context-dependent |
| Corollary | `\coref{cor:x}` | context-dependent |

For two equations use:

```latex
\eqsref{eq:a}{eq:b}
```

Use `\eqref{eq:x}` only when the prose needs bare parentheses.

Plural variants exist and are useful when the prose names multiple objects:

```latex
\thsref{thm:a}-\ref{thm:b}
\Thsref{thm:a}
\psref{pro:a}
\Psref{pro:a}
\lsref{lem:a}
\Lsref{lem:a}
\fsref{fig:a}{fig:b}
\Fsref{fig:a}
\asref{app:a}
```

`MQSECG.tex` sometimes combines a plural macro with a raw `\ref` range, e.g. `\thsref{thm:GlobalCl}-\ref{thm:Clifford+T}`. This is acceptable when the built-in macro set has no dedicated range command.

For algorithms, no project macro is defined. Use prose with raw references, such as:

```latex
Algorithm~\ref{alg:sim_Clifford}
```

## Equation Labels

Place labels inside equation environments close to `\begin{equation}` or the displayed expression:

```latex
\begin{equation}\label{eq:example}
...
\end{equation}
```

For theorem statements, put theorem/proposition labels immediately after `\begin{theorem}` or `\begin{proposition}`:

```latex
\begin{theorem}\label{thm:example}
...
\end{theorem}
```

Equations inside theorem statements can also have equation labels when they are cited later. Keep both the theorem label and the equation label.
