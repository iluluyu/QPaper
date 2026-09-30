# QPaper

从量子信息论文的 **LaTeX 源码** 学习可复用的写作习惯：符号字体与宏、引用句法、标签、证明、图表、附录和补充材料。不是强制的单篇论文模板，也不复制样本的科学内容。

目前样本：

1. Mao, Yi, Zhu — *Qudit Shadow Estimation Based on the Clifford Group and the Power of a Single Magic Gate*：仓库原有源码快照。
2. Yang, Chen, Zhu — *Optimal Shadow Estimation with Minimal Measurement Settings*：[arXiv:2606.20003v1](https://arxiv.org/abs/2606.20003v1)，官方源码包。

## 结构

```text
src/                         # 原论文源码，只读证据层
├── mqsecg/                  # MQSECG.tex、supplement.tex、ref.bib
└── 2606.20003/              # OSEMMS.tex（内含 SM）、.bbl、全部原图
skills/qpaper/               # 唯一维护的、自包含 skill
├── SKILL.md                 # 场景、流程与规则边界
├── references/              # 主题规范及源码证据
└── assets/                  # 最小模板、公共导言区、空 bib、可选片段
.agents/skills/qpaper        # → ../../skills/qpaper，项目发现入口
.codex/skills/qpaper         # → ../../skills/qpaper，旧路径兼容入口
docs/                        # 学习入口与跨项目使用说明
scripts/check_qpaper.py      # 源码哈希、链接、结构与模板验证
tests/                      # 检查脚本回归测试
AGENTS.md                    # 仓库维护约定，不等于论文风格规范
```

源码不再放根目录；模板只有 skill assets 一份，不维护根目录副本。旧 `CLAUDE.md` / `Agent.md` 删除状态保留，统一使用 `AGENTS.md`。

## 先看什么

- 学习概览：[两篇共同惯例与差异](docs/conventions.md)。
- 具体证据：[源码对照表](skills/qpaper/references/source-evidence.md)。
- **在自己的论文项目中用 skill**：[完整安装、调用与初始化说明](docs/using-the-skill.md)。
- AI 入口：[SKILL.md](skills/qpaper/SKILL.md)。
- 来源、版本及限制：[源码说明](src/README.md)。

共同默认包括：`bb` / `bf` / `ca` 等字体族宏；普通 `\cite` 与语义 Ref./Refs. 的区别；typed labels 与 `\eref` 等引用宏；简洁主文与技术 SM 分层。它们是两个样本的观察，不凌驾于目标期刊、项目既有记号或用户选择。

不再强制旧文全部宏包、固定图宽、bib 文件排序或主题宏。特别是 bra/ket 实现：旧文 `physics`，新文 `mathtools`；学习语义与字体一致性，不混用接口。

## 快速使用

Pi 在本仓库可通过 `.agents/skills/qpaper` 发现 skill；已运行的会话用 `/reload`。例如：

```text
/skill:qpaper 比较并解释 main.tex 的引用和符号写法，先不修改。
```

其他项目复制整个 `skills/qpaper/` 到项目的 `.agents/skills/qpaper/`，或显式让助手读取其 `SKILL.md`。工具的发现路径可能不同，详见安装说明；无需把 `src/` 带入论文项目。

## 检查

```bash
python scripts/check_qpaper.py
# CI 中若必须实际编译，使用 python scripts/check_qpaper.py --require-latex
python -m unittest discover -s tests -v
```

需 Python 3.14（项目环境）；模板实际编译还需 `latexmk` 和提供 REVTeX/相关宏包的 TeX 发行版。无 TeX 工具时检查会说明跳过，不能视为编译通过。检查在临时目录初始化主文/SM，不污染来源源码。

限制：第一篇原快照缺原图、来源版本及授权未核实；第二篇下载包有 `.bbl` 而无原始 `.bib`。保留并记录这些事实，不假称两篇原稿均已重编译。新模板不复制作者单位、不附带未经核实的引用。

本轮实际验证：11 个回归测试通过；主文、独立 SM、内嵌 SM、真实文献引用示例均编译成功，另验证了临时论文项目中的原生 `cp` 安装流程。测试未跳过编译。本机 MiKTeX 有用户/管理员更新状态提示，最终日志有 REVTeX/nameref 的 label 定义兼容警告；未发现未定义引用、重复锚点或溢出问题。这不表示原论文已重编译或数学内容自动验证。

维护决策见 [Roadmap.md](Roadmap.md)。
