# 标签与交叉引用

## 共同观察与新增建议

两篇都有 `eq:`、`thm:`、`lem:`、`pro:`、`fig:`、`tab:`、`sup:` 等类型标签，语义引用宏见下表。新标签应描述对象而不是最终编号；既有标签不无故重命名。

| 对象 | 推荐 prefix | 文中命令 | 句首命令 |
| --- | --- | --- | --- |
| 公式 | `eq:` | `\eref` → Eq. (N) | `\Eref` → Equation (N) |
| 定理 | `thm:` | `\thref` | `\Thref` |
| 引理 | `lem:` | `\lref` | `\Lref` |
| 命题 | `pro:` | `\pref` | `\Pref` |
| 图 | `fig:` | `\fref` → Fig. N | `\Fref` → Figure N |
| 表 | `tab:` | `\tref` | `\Tref` |
| SM 章节 | `sup:` | `\sref` → Sec. N | 显式 `Section~\ref{...}` |
| 普通章节 | `sec:` | `\sref` | 显式 `Section~\ref{...}` |
| 推论 | `cor:` | `\coref`（若已定义） | 显式 Corollary |
| 附录 | `app:` | `\aref`（若已定义） | 显式 Appendix |
| 算法 | `alg:` | `Algorithm~\ref{...}` | 同左 |

后几行是项目推荐的完整命名表，不能声称每种 prefix 在两个样本里都有实际用例。旧文算法多、新文未采用相同算法环境。正文是段落标题时不能随意 `\label{sec:...}` 并期待自动获得 section 编号；给 numbered section 环境才有对应计数器。

## 位置与语法

```latex
\begin{equation}\label{eq:measurement-map}
  \caM(\rho)=\rho.
\end{equation}

\begin{theorem}\label{thm:example}
  State the assumptions and conclusion here.
\end{theorem}

\section{Additional derivations}\label{sup:derivations}
```

图表 label 放在 caption 之后或其内部，使其捕获正确计数器。`\eqref{...}` 只产生括号数字，不自动加 Eq.；`\eref` 与 `\Eref` 带词头。`~` 表示 nonbreaking space：命令内部提供后，不再重复硬编码编号。

复数对象使用 `\eqsref{eq:a}{eq:b}`（两参数）或显式 `Eqs.~\eqref{eq:a} and~\eqref{eq:b}`；范围可结合 raw `\ref`。检查每个复数宏的参数数目，不能从名字猜测所有 `sref` 变体都接收两个参数。

## 保留旧例外

第一篇有含空格、逗号或 `+` 的历史 label，以及无类型前缀的 `symprod`；不要为了美化破坏所有引用。新增标签建议 ASCII kebab-case 或目标项目一致命名，不含空格（项目建议）。

## 跨文件

独立 SM 用 `xr` / `\externaldocument` 读取主文 `.aux`，需要先编译主文。模板采用 `\externaldocument[main-]{main}`，SM 中主文引用写 `\eref{main-eq:example}`，本地仍写 `\eref{eq:...}`，降低重名风险。若主文也要引用独立 SM，按项目需求配置反向导入并重新编译双方，不能认为单向导入自动解决所有交叉引用。

更多编译与编号注意事项见 [appendix-supplement.md](appendix-supplement.md)；来源见 [source-evidence.md](source-evidence.md)。
