# Appendix And Supplement Habits

Use this file when adding End Matter, embedded Supplemental Material, or a standalone supplement file.

## Bibliography Boundary

The main paper suppresses bibliography entries in the table of contents before entering End Matter:

```latex
\let\oldaddcontentsline\addcontentsline
\renewcommand{\addcontentsline}[3]{}

\bibliography{ref}

\let\addcontentsline\oldaddcontentsline
```

Use this block when following `MQSECG.tex` and using the embedded End Matter/SM structure. If a future paper has no table of contents or uses a different journal workflow, this block can be adapted deliberately.

## End Matter

After bibliography, MQSECG switches to one column for the End Matter title and then returns to two columns:

```latex
\onecolumngrid
\vspace{1cm}
\begin{center}
\textbf{\large End Matter}
\end{center}
\twocolumngrid
```

Appendix headings use APS Letter-style paragraph headings:

```latex
\setcounter{equation}{0}
\renewcommand{\theequation}{A\arabic{equation}}
\emph{Appendix A: Title}---...
```

Use `B\arabic{equation}`, `C\arabic{equation}`, etc. for later appendices that contain numbered equations. In `MQSECG.tex`, Appendix A and Appendix B explicitly reset equation numbering; later short appendices mainly serve as prose, figures, or algorithm pointers and do not always start with a new counter block.

## Embedded Supplemental Material

For a main file that embeds the supplement after End Matter, the reusable counter habit is:

```latex
\clearpage
\newpage

\setcounter{equation}{0}
\setcounter{figure}{0}
\setcounter{table}{0}
\setcounter{theorem}{0}
\setcounter{lemma}{0}
\setcounter{proposition}{0}
\setcounter{corollary}{0}
\setcounter{section}{0}
\setcounter{page}{1}

\renewcommand{\theequation}{S\arabic{equation}}
\renewcommand{\thefigure}{S\arabic{figure}}
\renewcommand{\thetable}{S\arabic{table}}
\renewcommand{\thetheorem}{S\arabic{theorem}}
\renewcommand{\thelemma}{S\arabic{lemma}}
\renewcommand{\theproposition}{S\arabic{proposition}}
\renewcommand{\thecorollary}{S\arabic{corollary}}
\renewcommand{\thesection}{S\arabic{section}}
```

Then:

```latex
\onecolumngrid
\begin{center}
  \textbf{\large <Main Title>: Supplemental Material}
\end{center}

\tableofcontents
\bigskip
```

Supplement sections use normal sectioning:

```latex
\section{Proof of \eref{eq:...}}\label{sup:...}
\subsection{...}\label{sup:...}
```

Some historical labels in `supplement.tex` are placed inside section commands, such as `\subsection{\label{sup:TgateImpacts}...}`. Keep existing labels, but for new writing prefer placing `\label{...}` after the section command.

## Standalone Supplement

For a separate supplement file:

- keep the same `revtex4-2` document class and most of the same preamble when the supplement is meant to match the main template
- add `xr`
- use `\externaldocument{<main-file-without-extension>}`
- set `S` numbering before `\begin{document}`
- use a full `\title{...: Supplemental Material}` and the author block if the supplement must compile independently
- use `\onecolumngrid`, `\maketitle`, `\tableofcontents`, and `\bigskip`

Initialization example:

```bash
cp .codex/skills/qpaper/assets/template_supplement.tex my_paper_supplement.tex
```

Then edit:

```latex
\externaldocument{my_paper}
```

## First Reference To SM

When the main text first points to the supplement, use the local style:

```latex
see \sref{sup:empiricalMeans} in Supplemental Material (SM) \cite{supp}
```

If additional background references appear only in the supplement but should be listed in the main bibliography, use `\nocite{...}` near this first SM citation, as in `MQSECG.tex`.
