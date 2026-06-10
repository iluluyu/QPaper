# Agent: QPaper

本项目的论文写作、初始化和审阅规范已经收敛到单一项目级 `qpaper` 指南：

```text
.codex/skills/qpaper/SKILL.md
```

目录名兼容 Codex skill，但内容是普通 Markdown 和 LaTeX 模板；后续让任意 AI 处理本项目 LaTeX 时，都可以要求它读取 `qpaper` 指南。

## Skill 职责

- 从 `assets/template_main.tex` 复制初始化主论文
- 从 `assets/template_supplement.tex` 复制初始化独立补充材料
- 使用 `assets/snippets/` 插入图、表、定理、算法、嵌入补充材料等片段
- 使用 `references/style-guide.md` 对齐 `MQSECG.tex` 的写作习惯
- 使用 `references/preamble-macros.md` 处理文档类、宏包、字体宏和特殊命令
- 使用 `references/figures-tables-algorithms.md` 处理图片、表格、算法环境
- 使用 `references/appendix-supplement.md` 处理 End Matter、附录和补充材料
- 使用 `references/citation-bib.md` 处理引用与 `ref.bib`
- 使用 `references/labels-refs.md` 处理 label 与交叉引用
- 使用 `references/review-checklist.md` 审阅格式一致性

## 初始化

```bash
cp .codex/skills/qpaper/assets/template_main.tex my_paper.tex
cp .codex/skills/qpaper/assets/template_supplement.tex my_paper_supplement.tex
```

Python 可以用于后续检查、数据处理或自动化；这里只要求初始化论文时优先使用 bash 复制模板。

## 自动检查

```bash
python scripts/check_qpaper.py
```

## 关键修正

- `MQSECG.tex` 使用 `aps,pra`，不是 `aps,prl`。
- 普通事实引用可以使用 `\cite{}`。
- `\rcite{}` / `\rscite{}` 只在句子需要 “Ref.” / “Refs.” 时使用。
- `\<` / `\>` 优先用于 ket/bra 风格括号，但不要机械替换所有 `\langle` / `\rangle`。
- 图片命名如 `fig1.png` 是习惯，不是硬性规范。

## 后续维护

设计说明、已经完成的改动和后续计划见 `Roadmap.md`。
