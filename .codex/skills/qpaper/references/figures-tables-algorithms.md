# Figures, Tables, And Algorithms

Use this file when inserting or reviewing figures, tables, circuit graphics, and `algorithm2e` blocks.

## Figure Placement And Width

`MQSECG.tex` uses compact plot figures in the main two-column body:

```latex
\begin{figure}[tb]
  \centering
  \includegraphics[width=0.48\textwidth]{fig1.png}
  \caption{...}
  \label{fig:...}
\end{figure}
```

Common starting widths and placements:

| Context | Environment | Placement | Width habit |
| --- | --- | --- | --- |
| Single-column data plot | `figure` | `[tb]`, `[t]`, or omitted | `0.48\textwidth` |
| Circuit diagram | `figure` | `[tb]` | around `0.44\textwidth` |
| Wide main plot | `figure*` | `[bt]` | around `0.8\textwidth` |
| Embedded/standalone supplement plot | `figure` or `figure*` | `[bp]`, `[tbp]`, `[tp]` | `0.7`, `0.8`, `0.85`, or `0.95\textwidth` depending on density |
| Inline gadget image inside prose | `\includegraphics` only | none | around `0.35\textwidth` |

Labels normally come after captions:

```latex
\caption{...}
\label{fig:example}
```

Tables in MQSECG sometimes put the label inside the caption. Do not flag that as wrong.

## Figure Naming

The reference paper uses `fig1.png`, `fig2.png`, ..., and supplement images like `figS1.png` plus one `figS6.pdf`. This is a local habit for fast drafting, not a hard rule. If a manuscript already has descriptive filenames, keep them.

## Caption Style

MQSECG captions are content-heavy and explanatory. Reuse this habit when the figure would otherwise be ambiguous, often naming:

- what is plotted
- what protocol or ensemble is used
- fixed parameters such as `n=100`, `d=7`, `N=5000`
- whether averages, MSE, SD, interpolation lines, or independent runs are involved

Use math mode freely in captions when needed. Examples from MQSECG include `$\|\Ob_0\|_\sh^2$`, `$|\GHZ\>$`, and `$\bbF_d$`.

## Tables

Wide technical tables commonly use:

```latex
\begin{table*}
  \renewcommand{\arraystretch}{1.8}
  \caption{\label{tab:example} Caption text.}
  \centering
  \begin{tabular}{{p{1.5cm}<{\centering}|p{3cm}<{\centering}p{3cm}<{\centering}}}
    \hline\hline
    ...
    \hline\hline
  \end{tabular}
\end{table*}
```

Habits, not universal requirements:

- Use `table*` for dense supplement-style tables when a single column is too tight.
- Use `\renewcommand{\arraystretch}{1.8}` to open vertical spacing.
- Use fixed-width `p{...}<{\centering}` columns for aligned math-heavy cells.
- Use `\hline\hline` at top and bottom.
- Keep `\label{tab:...}` inside or immediately after `\caption{...}`; both are compatible with the project.

## Algorithms

Algorithms use `algorithm2e` with ruled, numbered lines from the preamble when pseudocode is needed:

```latex
\begin{algorithm}[tb]
  \SetAlgoLined
  \SetKwInOut{Input}{Input}
  \SetKwInOut{Output}{Output}
  \Input{...}
  \Output{...}
  ...
  \caption{...}\label{alg:...}
\end{algorithm}
```

Placement is optional. Existing examples use no option, `[tbp]`, and `[tb]`. Keep `\Input` and `\Output` in sentence-style English, and use the existing math macros in algorithm text.

`MQSECG.tex` uses labels such as `alg:sim_Clifford`, `alg:tableau`, `alg:measurement`, `alg:sim_Clifford+T`, and `alg:ConStab`. The `+` in an existing algorithm label is a historical local style; for new labels, prefer descriptive ASCII labels without spaces.
