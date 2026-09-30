# 符号、字体与导言区

先建立目标论文的“对象 → 含义 → 字体 → 宏”小表，再修改；字体惯例不能替代数学定义。共同源码证据见 [source-evidence.md](source-evidence.md)。

## 共同的字体族

| 家族 | 展开形式 | 两篇均定义的例子 | 适用注意 |
| --- | --- | --- | --- |
| `bb` | `\mathbb` | `\bbF`, `\bbN`, `\bbZ`, `\bbE` | 域/数集、期望；使用时解释含义 |
| `bf` | `\mathbf` | `\bfx`, `\bfy`, `\bfu`, `\bfv` | 正体粗体向量；不自动把所有矩阵改成粗体 |
| `ca` | `\mathcal` | `\caH`, `\caM`, `\caO`, `\caE` | 空间、映射、集合等；各对象含义需独立定义 |
| `rm` | 正体 | `\rmd`, `\rmi`, `\rme` | 微分、虚数单位、指数常数；实现有差异 |
| `scr` | `\mathscr` | `\scrS`, `\scrT`, `\scrV` | 与 calligraphic 区别，保留现有语义 |
| `fk` | `\mathfrak` | 第一篇 `\fkA,\fkM`；第二篇 `\fkB` | 字体族同型，**不是**共同的具体字母集 |

例（仅在目标项目尚无同名宏时定义）：

```latex
\newcommand{\bbF}{\mathbb{F}}
\newcommand{\bbE}{\mathbb{E}}
\newcommand{\bfx}{\mathbf{x}}
\newcommand{\caH}{\mathcal{H}}
\newcommand{\caM}{\mathcal{M}}
\newcommand{\rmi}{\mathrm{i}}
\newcommand{\rmd}{\mathrm{d}}
```

两篇实际用法包括：`\caM` 表示测量映射、`\bbE` 表示期望、`\caO(d)` 表示渐近阶。`\bfx\in\bbF_d^{2n}` 则是第一篇的向量/有限域示例，第二篇这两个宏仅定义；这些不规定另一个项目的物理意义。希腊字母若需粗体用 `\bm{...}`，不要假定 `\mathbf` 能处理所有符号。

## 正体名称与算符

两篇均定义 `\Cl`、`\Stab`、`\GHZ`、`\Pauli`、`\Var` 等正体名称；只添加主题确实需要的项。不要把缩写误排成多个相乘的斜体变量。算法名的字体只在对应算法存在时讨论。

`span`、`supp`、`diag` 应有算符字体与间距。第一篇用 `\newcommand{\spa}{\operatorname{span}}`，第二篇用 `\DeclareMathOperator{\spa}{span}`；输出目标共同，实现不必相同。

```latex
\DeclareMathOperator{\spa}{span}
\DeclareMathOperator{\supp}{supp}
\DeclareMathOperator{\diag}{diag}
```

已有 `physics` 等宏包时先查冲突，尤其 `\tr`、`\ket`。**不要机械移植 `\rk`**：旧文展开为 `\mathrm{rk}`，新文为 `rank`；`\rme` 旧文用 `\operatorname{e}`，新文用 `\mathrm{e}`。这不是可忽略的同名实现差异。

描述性上下标倾向正体（如 shadow / Haar / iso），计数索引仍按变量处理。`\sh` 等具体宏不一定在两篇同时存在；优先目标项目既有约定。

## Bra/ket：共享语义，不共享全部实现

- 第一篇加载 `physics`，定义 `\proj{...}=\ket{...}\bra{...}`，另有 `\<`、`\>` 表示角括号。
- 第二篇用 `mathtools` 的 paired delimiters 定义 `\ket`、`\bra`、双参数 `\braket`，并为向量化算符定义 double-Dirac `\dket` / `\dbra`。
- `\proj{\psi}` 表示 `|\psi\rangle\langle\psi|` 的语义是共同的；double-Dirac 是第二篇技术记号，不是所有论文的必需品。

因此没有“必须把所有角括号改成 `\<...\>`”的共同规则。检查 `\braket{a}{b}` 与宏包接口后再迁移；普通期望值 `\langle A\rangle` 可以保留。帽、横线、波浪线保留对象原字体，但装饰含义需说明。

## 模板中的实现选择

提供的 [公共导言区](../assets/qpaper-preamble.tex) 是精简工程起点，采用 `mathtools` 风格的 Dirac 宏，不复制两篇全部包列表。两篇都用的 PRA 类选项是模板默认而非期刊要求。`physics`、`algorithm2e`、`qcircuit`、`mleftright`、表格包按需求选择；不为“像原论文”加入未使用的包、重定义 `\epsilon` 或更改页宽。
