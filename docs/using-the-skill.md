# 在其他项目里使用 qpaper

## 1. Skill 应该是什么

`skills/qpaper/` 是唯一维护的完整 skill：`SKILL.md` 给触发场景、边界与工作流，`references/` 提供按需读取的规则和证据，`assets/` 放新文稿的最小模板及 snippets。安装时复制**整个目录**，不是只复制 `SKILL.md`。

原论文放 `src/` 作为证据档案，与新稿和模板分开。使用 skill 不需要安装原论文、检查脚本或 Python 项目元数据。安装后的相对路径均从 skill 所在目录解析，不从论文 cwd 解析。

## 2. 项目内安装（推荐复制）

以下用绝对路径避免 cwd 混淆；替换 `PAPER`，不要把示例路径当实际工作目录。操作前确认目标 skill 不存在；不会覆盖现有安装。

```bash
QPAPER=/absolute/path/to/QPaper
PAPER=/absolute/path/to/my-paper

test ! -e "$PAPER/.agents/skills/qpaper" && \
  test ! -L "$PAPER/.agents/skills/qpaper" && \
  mkdir -p "$PAPER/.agents/skills" && \
  cp -R "$QPAPER/skills/qpaper" "$PAPER/.agents/skills/qpaper"
```

目标结构：

```text
my-paper/
├── AGENTS.md                       # 可选：提醒助手采用项目约定
├── .agents/skills/qpaper/           # 完整、自包含 skill
│   ├── SKILL.md
│   ├── references/
│   └── assets/
├── main.tex
├── qpaper-preamble.tex
├── ref.bib
└── supplement.tex                  # 可选
```

`.agents/skills/` 是 Agent Skills 通用位置，Pi 当前版本支持；其他工具应核对自己的发现路径。若工具仅发现 `.claude/skills/` 等目录，将同一完整 skill 安装到它支持的位置，不维护不同规则副本。旧 `.codex/skills/` 入口在本仓库只是兼容链接，不代表所有 Codex 版本都自动发现该旧路径。

**可选开发模式**：用 `ln -s "$QPAPER/skills/qpaper" "$PAPER/.agents/skills/qpaper"` 替代复制。优点是更新立即生效，缺点是依赖本机绝对路径，项目发给别人时可能断链。协作/归档用复制并记录 skill 版本；检查旧目录后再升级，不直接覆盖用户修改。

## 3. 提醒 AI 怎么用

安装后，在目标项目的 `AGENTS.md` 中**追加**（勿覆盖其他项目规则）：

```markdown
## 论文写作
处理量子信息 LaTeX 写作、符号、引用和审阅时，先读取
`.agents/skills/qpaper/SKILL.md`，按任务加载其中的 references。
目标期刊和本项目既有记号优先。不要修改来源论文，不要编造引用。
初始化只使用 skill 内 assets，不复制样本作者、正文和文献库。
```

Pi 会在启动时发现 skill；已有会话编辑/安装后用 `/reload` 刷新。显式调用例：

```text
/skill:qpaper 检查 main.tex 的符号字体、引用和标签；只给建议，暂不改文件。
/skill:qpaper 润色这段证明，保持我的数学结论和符号不变。
```

若工具不支持自动 skill 发现，直接说：

```text
请先读取 /absolute/path/to/my-paper/.agents/skills/qpaper/SKILL.md，
按它的工作流检查 main.tex 中的引用，只修改有问题的部分。
```

发现机制和 `/skill:` 是工具功能；Markdown 内容本身可供任何能读文件的助手使用。不在目标项目里同时安装多个同名入口，避免 first-discovered 冲突。

## 4. 初始化论文

这是复制流程，无需 Python；先确认目标工作文件不存在。默认空白项目采用 PRA 排版，若目标期刊不同，请修改类选项。

```bash
QPAPER_SKILL="$PAPER/.agents/skills/qpaper"
cp -i "$QPAPER_SKILL/assets/template_main.tex" "$PAPER/main.tex"
cp -i "$QPAPER_SKILL/assets/qpaper-preamble.tex" "$PAPER/qpaper-preamble.tex"
cp -i "$QPAPER_SKILL/assets/ref.bib" "$PAPER/ref.bib"
# 仅当需要独立 Supplemental Material
cp -i "$QPAPER_SKILL/assets/template_supplement.tex" "$PAPER/supplement.tex"
```

`cp -i` 用于人工交互；无人值守任务先检查不存在再复制，或让用户明确授权覆盖。`ref.bib` 是空库，引用须自行添加经核实的文献，再取消模板中 `\bibliography{ref}` 的注释；编译前改好标题、作者与示例文本。两份 tex 共享 `qpaper-preamble.tex`，不可遗漏。

```bash
cd "$PAPER"
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
# 主文先生成 main.aux，SM 再读取
latexmk -pdf -interaction=nonstopmode -halt-on-error supplement.tex
```

独立 SM 默认 `\externaldocument[main-]{main}`，主文引用在 SM 中带 `main-` 前缀。若换文件名或 outdir，修改 aux 路径并检查引用；skill 不承诺任意文件名无需配置就能编译。

## 5. 验证与维护

回到 QPaper 仓库运行 `python scripts/check_qpaper.py` 和 `python -m unittest discover -s tests -v`，检查的是资料库及模板，不是目标稿件的科学正确性。独立项目用自己的 TeX 构建流程验证。

本仓库 `.agents/skills/qpaper` 与 `.codex/skills/qpaper` 都指向 `skills/qpaper`，旧全局链接若指向兼容入口可继续工作；不需要维护两份 assets。检查源码 manifest 哈希、skill 内链接与模板编译之后再升级。

依据：Pi 的 Agent Skills 文档及其项目位置/相对路径说明；跨工具发现能力随版本变化。无需为了使用 skill 修改全局配置；如有全局同名 qpaper，确认发现结果指向预期目录，避免旧规则优先加载。
