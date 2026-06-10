# QPaper

QPaper 是一个用于快速撰写量子物理论文的 LaTeX 项目模板。当前规范从 `MQSECG.tex` 和 `supplement.tex` 中提炼，目标不是机械复制旧论文，而是保留老师写作中稳定、可复用、能提升交付速度的习惯。

## 项目结构

```text
qpaper/
├── MQSECG.tex                         # 参考主论文，作为写作习惯来源
├── supplement.tex                     # 参考补充材料
├── template_main.tex                  # 根目录主论文模板
├── template_supplement.tex            # 根目录独立补充材料模板
├── ref.bib                            # 参考文献库，倾向首次引用顺序
├── README.md                          # 项目使用说明
├── Roadmap.md                         # skill 设计、变更记录、后续计划
└── .codex/skills/qpaper/
    ├── SKILL.md                       # AI 项目指南入口
    ├── assets/
    │   ├── template_main.tex          # AI 初始化主论文模板
    │   ├── template_supplement.tex    # AI 初始化补充材料模板
    │   └── snippets/                  # 图、表、定理、算法等片段
    ├── references/
    │   ├── style-guide.md             # MQSECG 写作风格与模板规范
    │   ├── preamble-macros.md         # 文档类、宏包、字体宏、特殊命令
    │   ├── figures-tables-algorithms.md # 图片、表格、算法环境习惯
    │   ├── appendix-supplement.md     # End Matter、附录、补充材料
    │   ├── citation-bib.md            # 引用与 ref.bib 规则
    │   ├── labels-refs.md             # label 与交叉引用规则
    │   └── review-checklist.md        # 审阅检查清单
```

## AI 项目指南

项目级指南名称统一为 `qpaper`。不再拆分成 `qpaper-writing` 和 `qpaper-review`，因为写作、初始化、审阅本质上共享同一套项目规范。

标准结构是：

```text
.codex/skills/qpaper/SKILL.md
```

目录名保留 `.codex/skills` 是为了兼容 Codex 的 skill 发现机制；但内容本身是普通 Markdown 和 LaTeX 模板，任何 AI 助手都可以按同样方式读取、复制、审阅和修改。

`SKILL.md` 只保存触发条件和工作流程；详细规范放在 `references/`；可复制模板和片段放在 `assets/`。这样任何 AI 在普通写作时都不需要一次加载过多规则，需要细节时再读取对应参考文件。

## 初始化新论文

从项目根目录直接复制模板即可：

```bash
cp .codex/skills/qpaper/assets/template_main.tex my_paper.tex
```

如果需要独立补充材料：

```bash
cp .codex/skills/qpaper/assets/template_supplement.tex my_paper_supplement.tex
```

如果担心覆盖已有文件，使用 `cp -i`：

```bash
cp -i .codex/skills/qpaper/assets/template_main.tex my_paper.tex
cp -i .codex/skills/qpaper/assets/template_supplement.tex my_paper_supplement.tex
```

也可以从根目录模板开始：

```bash
cp template_main.tex my_paper.tex
cp template_supplement.tex my_paper_supplement.tex
```

说明：Python 可以用于后续检查、数据处理或自动化；这里只是把“初始化新论文”保持为最简单的 bash 复制流程，方便任何 AI 或人工直接执行。

## 模板来源

主模板和补充材料模板来自 MQSECG 风格：

- 主论文使用 `revtex4-2`
- 默认目标为 APS PRA：`aps,pra`
- 双栏正文：`twocolumn`
- 作者单位使用 `superscriptaddress`
- 正文采用 APS Letter 风格的 `\emph{Title}---` 小节标题
- 参考文献使用 `\bibliography{ref}`
- 末尾保留 End Matter 与可嵌入 Supplemental Material 的结构

## 写作规范速览

### 文档类

主论文应使用：

```latex
\documentclass[aps,pra,twocolumn,nofootinbib,superscriptaddress,10pt,floatfix,longbibliography]{revtex4-2}
```

注意：`MQSECG.tex` 是 `aps,pra`，不是 `aps,prl`。

### 正文结构

主论文正文不用 `\section{}`，而使用：

```latex
\emph{Introduction}---...
\emph{Shadow estimation}---...
\emph{Summary}---...
\emph{Acknowledgments}---...
```

附录使用：

```latex
\setcounter{equation}{0}
\renewcommand{\theequation}{A\arabic{equation}}
\emph{Appendix A: Title}---...
```

补充材料使用 `\section{...}`，并将公式、图、表、定理、引理、命题、推论、section 计数器加 `S` 前缀。

### 数学宏命名

沿用项目中的前缀体系：

| 前缀 | 含义 | 示例 |
| --- | --- | --- |
| `\bb` | `\mathbb` | `\bbF`, `\bbI`, `\bbE` |
| `\bf` | `\mathbf` | `\bfx`, `\bfy`, `\bfu` |
| `\ca` | `\mathcal` | `\caH`, `\caE`, `\caM` |
| `\fk` | `\mathfrak` | `\fkA`, `\fkM` |
| `\rm` | upright roman | `\rmd`, `\rmi`, `\rme` |
| `\scr` | `\mathscr` | `\scrV`, `\scrT`, `\scrZ` |

常用对象使用正体命令，例如 `\GHZ`, `\AKLT`, `\Bell`, `\Pauli`, `\Stab`, `\Cl`, `\Var`, `\Sp`。

### 引用规则

这里修正了旧文档中的过度规则：

- 普通事实性引用可以使用 `\cite{Key}`。
- 当句子语义需要 “Ref.” 时使用 `\rcite{Key}`。
- 当句子语义需要 “Refs.” 时使用 `\rscite{Key1,Key2}`。

示例：

```latex
The classical shadow protocol was proposed in \cite{HuangKP20}.
The construction follows \rcite{Hein21}.
We combine the methods of \rscite{KoenS14,Hein21}.
```

### Label 与交叉引用

常用 label 前缀：

| 类型 | 前缀 | 示例 |
| --- | --- | --- |
| 公式 | `eq:` | `eq:sndef` |
| 定理 | `thm:` | `thm:GlobalCl` |
| 命题 | `pro:` | `pro:LocalCl` |
| 引理 | `lem:` | `lem:WuWv` |
| 图 | `fig:` | `fig:stabstatenorm1` |
| 表 | `tab:` | `tab:nu` |
| 算法 | `alg:` | `alg:sim_Clifford` |
| 补充材料章节 | `sup:` | `sup:empiricalMeans` |

优先使用项目交叉引用命令：

```latex
\eref{eq:x}
\thref{thm:x}
\pref{pro:x}
\lref{lem:x}
\fref{fig:x}
\tref{tab:x}
\sref{sup:x}
```

句首使用大写变体，如 `\Thref{...}`、`\Fref{...}`。

## 审阅流程

让任意 AI 审阅论文时，建议指定：

```text
使用 qpaper skill，按照 references/review-checklist.md 检查 template_main.tex。
```

审阅重点：

1. 是否偏离 `MQSECG.tex` 的硬性模板结构
2. 文档类、宏包、计数器、bibliography 是否正确
3. 宏包、字体宏、公式宏、theorem 环境是否符合项目模板
4. label 与交叉引用是否符合前缀体系
5. citation 是否按语义使用 `\cite`、`\rcite`、`\rscite`
6. 图表、表格、定理、算法、附录和补充材料是否接近项目习惯

## 自动检查

运行项目级检查：

```bash
python scripts/check_qpaper.py
```

这个脚本会检查：

1. `qpaper` skill 文件结构和 reference 索引是否完整
2. 根目录模板与 skill assets 模板是否同步
3. `cp` 初始化是否能复制主文档和补充材料
4. 文档中是否残留过度硬化规则，例如错误限制普通 `\cite{}` 或 Python
5. MQSECG 习惯是否按“模板不变量 / 稳定习惯 / 单篇特例”分层
6. Supplemental Material 计数器、snippets、Python 项目元数据是否一致
7. 如果本机有 `latexmk`，在临时目录实际编译主模板和补充材料模板

## 参考文件

- `MQSECG.tex`：最权威的主论文习惯来源
- `supplement.tex`：最权威的补充材料习惯来源
- `.codex/skills/qpaper/references/style-guide.md`：结构与风格
- `.codex/skills/qpaper/references/preamble-macros.md`：文档类、宏包、字体宏与特殊命令
- `.codex/skills/qpaper/references/figures-tables-algorithms.md`：图片、表格、算法环境
- `.codex/skills/qpaper/references/appendix-supplement.md`：End Matter、附录、嵌入/独立补充材料
- `.codex/skills/qpaper/references/citation-bib.md`：引用与 bib
- `.codex/skills/qpaper/references/labels-refs.md`：label 与交叉引用
- `.codex/skills/qpaper/references/review-checklist.md`：审阅清单

## 后续维护

所有设计取舍和后续计划记录在 `Roadmap.md`。如果之后要进一步自动化，例如 bash/rg 检查命令、Python 检查脚本、模板变量替换、编译验证、bib 顺序检查，都应先更新 `Roadmap.md` 再实现。
