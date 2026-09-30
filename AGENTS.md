# Project: QPaper

这是从两篇量子信息论文的源码学习写作习惯并维护可移植 skill 的资料库，不是待投稿的论文目录。

## 权威入口与职责

- `skills/qpaper/SKILL.md`：写作/符号/引用/审阅时读取；详细规则按需加载。
- `skills/qpaper/references/source-evidence.md`：共同观察、单篇差异及导言区定义/实际使用证据。
- `src/mqsecg/` 与 `src/2606.20003/`：原文快照；默认只读，保留原字节与文件名。
- `src/*/SOURCE.json`：来源、版本、限制与文件 SHA-256。
- `docs/using-the-skill.md`：在其他项目安装、调用与初始化 skill。

## 维护原则

1. 规则必须区分共同观察、单篇差异、项目建议；不能因两份导言区复制了宏就假定正文同样使用。
2. 目标期刊和用户项目约定优先，不把 PRA 类选项、段落标题、图宽、所有宏包或 topic macros 当普适硬要求。
3. 普通 `\cite` 合法；`\rcite` / `\rscite` 只在句法需要 Ref./Refs. 时用。符号改动先查宏定义与语义。
4. 唯一维护目录是 `skills/qpaper/`。`.agents/skills/qpaper` 与 `.codex/skills/qpaper` 只是兼容链接，不创建模板副本。
5. 新论文初始化用 skill 内 assets 的复制流程；公共导言区与空文献库一起复制。不复制来源作者、正文或旧参考文献库。
6. 修改源码档案需用户明确要求，并记录新版本/来源而不是静默重写证据。第一篇缺图，第二篇无原始 ref.bib；不隐瞒限制。
7. 保留用户已有改动。Python 使用 8 空格缩进；运行 `python scripts/check_qpaper.py` 与 `python -m unittest discover -s tests -v`，明确编译跳过或失败。

不要恢复旧 `CLAUDE.md` / `Agent.md` 指令副本。后续新增样本先更新来源与对照证据，再更新默认规则。
