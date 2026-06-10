# QPaper Roadmap

本文档记录本次 skill 重构的设计、已经完成的更改，以及后续可以继续审阅和实现的计划。

## 目标

将 `MQSECG.tex` 和 `supplement.tex` 中稳定、可复用的论文写作习惯整理成一个 AI 通用的项目指南。目录结构兼容 Codex skill，但内容应由普通 Markdown、LaTeX 模板和 bash 复制命令组成，便于任意 AI 助手照着执行。

## 当前设计

### 单一项目级指南

采用一个 skill：

```text
.codex/skills/qpaper/SKILL.md
```

不再使用两个分裂的 `qpaper-writing` / `qpaper-review`。原因是初始化、写作、审阅共享同一套项目习惯，拆开后容易出现规则冲突和重复维护。

这里的 “skill” 是结构名称；内容应避免 Codex 专属逻辑，尽量让 Claude、ChatGPT、Gemini 或其他 AI 助手都能通过读文件和执行 shell 命令完成同样工作。

### 分层结构

```text
.codex/skills/qpaper/
├── SKILL.md
├── assets/
│   ├── template_main.tex
│   ├── template_supplement.tex
│   └── snippets/
├── references/
│   ├── style-guide.md
│   ├── preamble-macros.md
│   ├── figures-tables-algorithms.md
│   ├── appendix-supplement.md
│   ├── citation-bib.md
│   ├── labels-refs.md
│   └── review-checklist.md
├── scripts/
│   └── check_qpaper.py
```

设计原则：

- `SKILL.md` 只保存触发条件、工作流、初始化方式和关键纠偏。
- `references/` 保存可按需加载的详细规范。
- `assets/` 保存 AI 初始化可直接复制的模板和片段。
- `scripts/check_qpaper.py` 保存项目级自动检查，验证模板同步、skill 结构、规则边界和初始化流程。
- 基础论文初始化不依赖 Python 脚本；直接使用 `cp` / `cp -i` 复制模板。
- Python 仍可用于后续检查、数据处理、自动化脚本；只是初始化模板这一步保持 bash-first。

## 已完成更改

- 新建标准 Codex skill 文件夹 `.codex/skills/qpaper/`。
- 新建 `SKILL.md`，将 skill 名称简化为 `qpaper`。
- 将主模板和独立补充材料模板放入 `assets/`。
- 在 skill 内的 `assets/template_main.tex` 中修正主文档类为 `aps,pra`。
- 将根目录 `template_main.tex` 的文档类同步修正为 `aps,pra`。
- 添加 snippets：
  - `figure.tex`
  - `wide_figure.tex`
  - `table.tex`
  - `theorem.tex`
  - `algorithm.tex`
  - `embedded_supplement.tex`
  - `equation.tex`
  - `appendix.tex`
  - `bibliography.tex`
  - `supplement_section.tex`
- 初始化方式改为 bash 复制命令：
  ```bash
  cp .codex/skills/qpaper/assets/template_main.tex my_paper.tex
  cp .codex/skills/qpaper/assets/template_supplement.tex my_paper_supplement.tex
  ```
- 添加 references：
  - `style-guide.md`
  - `preamble-macros.md`
  - `figures-tables-algorithms.md`
  - `appendix-supplement.md`
  - `citation-bib.md`
  - `labels-refs.md`
  - `review-checklist.md`
- 用户确认权威参考文件是 `MQSECG.tex`。
- 根据 `MQSECG.tex`, `supplement.tex`, `ref.bib` 重新审计并补充微习惯：
  - 主论文与补充材料的宏包顺序、`xr`/`\externaldocument`、几何设置、theorem 环境。
  - `\bb`, `\bf`, `\ca`, `\fk`, `\rm`, `\scr`, `\operatorname`, upright object macros、tilde/bar/hat 宏和 `\<` / `\>` 用法。
  - 单栏/双栏图片宽度、图名习惯、caption 信息密度、`table*` 与 `\arraystretch{1.8}`、`algorithm2e` 输入输出格式。
  - End Matter、bibliography 边界、嵌入补充材料计数器、独立补充材料 `S` 编号。
  - `ref.bib` key 缩写、journal abbreviation、`supp` 条目和 supplement-only references 的 `\nocite` 习惯。
  - label/ref 历史例外与新写作推荐分离，避免把旧例外误写成新硬规则。
- 再次审阅规则强度，明确区分：
  - 模板不变量：使用 qpaper/MQSECG PRA 模板时应保留。
  - 稳定习惯：默认采用，但可按论文主题、期刊或导师要求调整。
  - 单篇特例：只作为 MQSECG 的例子或历史例外，不强加给新论文。
- 添加 `scripts/check_qpaper.py`，用于验证 skill 结构、模板同步、初始化复制、规则边界、reference 覆盖、SM 计数器、snippets、Python 元数据，并在本机有 `latexmk` 时实际编译模板。
- 删除旧的 `.claude/skills/qpaper-writing.md` 和 `.claude/skills/qpaper-review.md`。
- 删除旧的长文档副本 `qpaper.md` 和 `qpaper_cn.md`；这些文件包含已经纠正过的过度规则，继续保留会干扰 `qpaper` skill。
- 保持旧的 `qpaper-writing.md` 和 `qpaper-writing-cn.md` 删除状态；规范已迁移到 `.codex/skills/qpaper/references/`。
- 保持 `main.py` 删除状态；它只是默认 hello-world 入口，不再被 README、skill 或项目流程引用。
- 删除 Python 初始化脚本 `.codex/skills/qpaper/scripts/init_qpaper.py`，并移除空的 `scripts/` 目录；初始化改用 bash `cp`。
- 保留 Python 项目元数据 `pyproject.toml` 和 `.python-version`，以便后续添加检查、数据处理或自动化脚本。
- 清理 LaTeX 构建产物：`build/`, `template_main.pdf`, `template_main.synctex.gz`。
- 更新 `README.md`，说明项目结构、skill 使用、初始化、写作规范和审阅流程。
- 更新 `CLAUDE.md` 和 `Agent.md`，移除旧 skill 名称，统一指向 `qpaper` skill。
- 保留全局链接 `/home/luyu/.codex/skills/qpaper -> /home/luyu/qpaper/.codex/skills/qpaper`，便于 Codex 重启后发现该 skill；这只是兼容入口，不影响其他 AI 读取项目文件。
- 在临时目录验证直接 `cp` 可生成主论文和补充材料，且两份模板文档类均为 `aps,pra`。

## 从 MQSECG 提炼出的核心习惯

### 硬性规则

- 主论文文档类为 `revtex4-2`，选项使用 `aps,pra,twocolumn,nofootinbib,superscriptaddress,10pt,floatfix,longbibliography`。
- 主正文小节使用 `\emph{Title}---`。
- 附录使用 End Matter；包含独立公式编号的附录应重置公式计数器并使用 `A1`, `B1` 等编号。
- 补充材料计数器使用 `S` 前缀。
- 参考文献使用 `\bibliography{ref}`。
- label 使用 typed prefix，如 `eq:`, `thm:`, `fig:`, `tab:`, `alg:`, `sup:`。

### 重要纠偏

- 普通事实性引用允许使用 `\cite{}`。
- `\rcite{}` 和 `\rscite{}` 只用于需要 “Ref.” 或 “Refs.” 的语义场景。
- `\<` / `\>` 优先用于 ket/bra 风格括号，但不机械替换所有 `\langle` / `\rangle`。
- `fig1.png` 这类命名是局部习惯，不作为硬性规则。
- `symprod`、含空格或 `+` 的 label 是历史例外；新增 label 应尽量使用 typed prefix 和无空格描述性名称。

## 后续计划

### Phase 1: 模板稳定化

- 将根目录模板与 skill assets 模板同步，避免两套模板长期分叉。
- 将模板中的 `<...>` 占位符替换为更容易编译的注释式占位内容。

### Phase 2: 自动检查

已添加项目级 Python 检查脚本：

```bash
python scripts/check_qpaper.py
```

该脚本覆盖：

- 文件结构和必要 reference/snippet 是否存在
- 根目录模板与 skill assets 模板是否同步
- 基础 `cp` 初始化是否可用
- 是否残留拼错的参考文件名、错误限制普通 `\cite{}` 或 Python 等过度硬规则
- rule strength 是否写入文档
- supplement 计数器是否完整重置并使用 `S` 前缀
- snippets 是否保留可复制结构
- Python 元数据是否保留
- 本机有 `latexmk` 时，主模板和补充材料模板是否能在临时目录编译成 PDF

后续如需更细的 manuscript-level 检查，可以继续增加 bash/rg 或 Python 检查。例如：

```bash
rg -n '^\\documentclass' *.tex
rg -n '\\section\\{' template_main.tex
rg -n '\\label\\{(?!eq:|thm:|pro:|lem:|fig:|tab:|alg:|sec:|sup:)' *.tex
```

候选检查项：

- 文档类是否为 `aps,pra`
- 主正文是否误用 `\section{}`
- label 是否缺少类型前缀
- 是否存在明显错误的引用命令用法
- supplement 计数器是否缺少 `S` 前缀
- bibliography block 是否存在

### Phase 3: 初始化增强

增强 bash 初始化说明；如果未来需要更复杂的批量初始化，可以再单独设计 Python 辅助脚本，但不能替代最基础的 `cp` 流程：

- 给出 `cp -i` 防覆盖版本。
- 给出 `mkdir -p figures` 的可选命令。
- 给出 `sed` 替换 `\externaldocument{<main_tex_filename>}` 的命令。
- 给出复制最小 `ref.bib` 的命令。

### Phase 4: 编译验证

- 增加 `latexmk` 或等价命令说明。
- 为初始化出的最小论文建立一次编译验证流程。
- 将 build artifacts 保持在 `.gitignore` 中。

## 审阅重点

后续审阅本项目时优先看：

1. `.codex/skills/qpaper/SKILL.md` 是否足够短，是否只做流程导航。
2. `references/` 是否存在重复、冲突或过度绝对化规则。
3. `assets/` 模板是否能直接用于初始化。
4. README 是否能让新会话快速理解项目结构。
5. 根目录模板是否需要与 skill assets 同步。
