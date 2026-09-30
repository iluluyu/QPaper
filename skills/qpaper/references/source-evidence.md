# 两篇论文的源码证据

## 样本与证据范围

- **P1**：Mao, Yi, Zhu，*Qudit Shadow Estimation Based on the Clifford Group and the Power of a Single Magic Gate*。学习快照：`src/mqsecg/MQSECG.tex`（含嵌入 SM）、`supplement.tex`（独立 SM）、`ref.bib`。原仓库已有文件；上游版本未核实、原图缺失。出版链接：https://doi.org/10.1103/PhysRevLett.134.160801 。
- **P2**：Yang, Chen, Zhu，*Optimal Shadow Estimation with Minimal Measurement Settings*，[arXiv:2606.20003v1](https://arxiv.org/abs/2606.20003v1)，2026-06-18 提交。[官方源码](https://arxiv.org/src/2606.20003v1) 于 2026-09-30 获取。学习快照：`src/2606.20003/OSEMMS.tex`（含 SM）、`OSEMMS.bbl`、原图和 `00README.json`。CC BY 4.0。

以下路径/行号是 **QPaper 仓库中的证据定位符**，不是安装后 skill 必须打开的依赖；规则和短片段已随本目录打包。行号按未经改写的源文件计算；各 `SOURCE.json` 记录 payload 哈希。没有根据 PDF 外观猜测作者写了哪个 LaTeX 命令，也没有反造第二篇缺失的 `ref.bib`。

**证据强度**：D = 导言区定义；U = 正文或 SM 实际使用；P = 项目建议。相同 D 不等于相同 U，更不意味着两篇的所有主题记号通用。

## C1：引用命令（D + U）

| 观察 | P1 定位 | P2 定位 | 提炼边界 |
| --- | --- | --- | --- |
| 普通 `\cite` / 多 key | `MQSECG.tex:266–275` | `OSEMMS.tex:386–390` | 普通事实引用合法；并非只能用 rcite |
| Ref./Refs. 宏定义 | `MQSECG.tex:224–225` | `OSEMMS.tex:348–349` | 两个宏均包含词头和 nonbreaking space |
| 两种叙事引用实际出现 | `MQSECG.tex:532,538,541–542` | `OSEMMS.tex:456,480,583,639` | 按句子语义选择；不要重复词头 |
| SM 说明项 | `MQSECG.tex:293`；`ref.bib:2–8` | `OSEMMS.tex:456`；`OSEMMS.bbl:678–681` | 仅真实有 SM 时使用 `supp` |

短片段：

```latex
% 两篇共有的宏定义
\newcommand{\rcite}[1]{Ref.~\cite{#1}}
\newcommand{\rscite}[1]{Refs.~\cite{#1}}
% P1:266
... task \cite{HuangKP20,Huan22,KlieR21,ElbeFHK23}.
% P2:386
The classical shadow framework~\cite{HuangKP20} ...
% P2:456
... Supplemental Material (SM) \cite{supp}, which includes \rscite{Hoggar82,Zhu16}.
```

反例/限制：P1/P2 都混用普通空格与 `~`；P2:1683 直接用 `Ref.~\cite{Fuchs17}`。不得从共同宏推导“禁用 raw cite”或“所有引用都严格用 ~”。两篇的 keys 不要求完全相同，P2 的 `Struchalin21, Zhang21` 还包含逗号后空格。

## N1：字体族（以 D 为主，部分 U）

| 家族/记号 | P1 定义 | P2 定义 | 正文使用与限制 |
| --- | --- | --- | --- |
| `bb`: `bbZ,bbN,bbF,bbE` | `MQSECG.tex:91–95` | `OSEMMS.tex:122–129` | 两篇 U 都有 bbE；P1:299,590，P2:946,1672。bbF 在 P2 仅 D |
| `bf`: 正体粗体拉丁字母 | `MQSECG.tex:97–114` | `OSEMMS.tex:134–149` | bfx 在 P1:1135,1163 有 U，P2 bfx 仅 D；P2 另以 bm 字母表示多重索引（798–813） |
| `ca`: calligraphic | `MQSECG.tex:118–135` | `OSEMMS.tex:169–188` | 两篇 caH / caM 有 U：P1:293,299；P2:425,753–755,1043 |
| `rm`: 正体常数/名称 | `MQSECG.tex:140–148` | `OSEMMS.tex:193–205` | 两篇 rme/rmi/rmU 有 U：P1:476,666；P2:653,804,1298 |
| `scr`: script | `MQSECG.tex:150–156` | `OSEMMS.tex:210–223` | P1 scrV 有 U（807–838），P2 scrV 仅 D；P2 scrI 有 U（643） |
| `fk`: fraktur | `MQSECG.tex:137–138` | `OSEMMS.tex:228` | P1 fkA/fkM、P2 fkB：不同且仅 D，不列作必需使用 |
| 正体命名对象 | `MQSECG.tex:53–81` | `OSEMMS.tex:88–112` | Cl 两篇有 U（P1:478–480，P2:1683）；GHZ/Pauli/Stab 在 P2 主要是继承 D |

可复用结论是 **“按字体族封装符号并保持语义一致”**，不是“所有量子信息论文必须用 bfx、GHZ、Stab”。例如 `\caH` 是空间记号的共同实例；`\bbF_d` 的具体有限域应用主要来自 P1。数学文字中的原始 `\mathbf` / `\bm` 也有例外，不应全量替换。

## N2：算符与 Dirac（共享语义，实现不同）

| 观察 | P1 定位/实现 | P2 定位/实现 | 结论 |
| --- | --- | --- | --- |
| span/supp/diag 的算符字体 | `MQSECG.tex:47–51`：operatorname | `OSEMMS.tex:77–83`：DeclareMathOperator | 正体与算符间距是可学默认，不要求同一宏实现 |
| ket/bra 支持 | `MQSECG.tex:6`：physics；`171`：proj；`220–221`：角括号别名 | `OSEMMS.tex:21,53–57`：mathtools paired delimiters | 不混用接口，不强制角括号别名 |
| proj 宏 | `MQSECG.tex:171`（D，主文未使用该宏） | `OSEMMS.tex:57,755`（D + U） | 两篇定义同一投影语义，不误称两篇正文共同用 proj |
| 向量化 double-Dirac | 无同型实现 | `OSEMMS.tex:60–71,757–760,1045–1049` | P2 技术扩展，非共同必需品 |
| rank | `MQSECG.tex:78`：rk | `OSEMMS.tex:79,1307`：rank | 同名不同展开；先检查目标接口 |
| 指数常数 | `MQSECG.tex:145`：operatorname e | `OSEMMS.tex:194`：mathrm e | 共同正体意图，实现有差异 |

两篇有许多未使用的预定义宏。P1 的 `identity,half,smallfrac` 等不能因存在于 preamble 就称为正文高频习惯；实际出现 `\sfrac` 时需 xfrac。新模板只带少量需要的宏。

## R1：标签、引用与定理（D + U）

| 观察 | P1 定位 | P2 定位 | 限制 |
| --- | --- | --- | --- |
| equation/theorem/proposition labels | `MQSECG.tex:317–341` | `OSEMMS.tex:448–486` | eq/thm/pro 按对象分型 |
| lemma / SM section | `MQSECG.tex:580,732–734` | `OSEMMS.tex:763,1309–1310` | lem/sup 是正文/SM 实例 |
| figure/table | `MQSECG.tex:358–360,953` | `OSEMMS.tex:575–578,1328–1329` | label 在 caption 后或内部 |
| 带词头引用宏 | `MQSECG.tex:174–211`（D），`317,351,371`（U） | `OSEMMS.tex:304–345`（D），`686`（U） | Eq./Equation 与 Fig./Figure 区分句中/句首 |
| 裸括号引用 | `MQSECG.tex:174` | `OSEMMS.tex:1135` | eqref 与 eref 不同，不禁止 raw ref |

历史例外：P1 `MQSECG.tex:326` 的 `eq:local linear`、`625` 的裸 `symprod`。新增用无空格描述性 labels 是 P，不是原文一贯满足的事实。`cor:` / `app:` 推荐行和算法 prefix 不能全归为两篇实际共同用例。

**参数差异尤其重要**：P1 `lsref` / `thsref` / `psref` 是单参数（可结合 raw ref 做范围）；P2 的对应复数命令是两参数，见 `OSEMMS.tex:316–345`。同名宏不能只复制调用而不检查定义。

## S1：主文、End Matter、SM（U）

| 观察 | P1 定位 | P2 定位 | 结论 |
| --- | --- | --- | --- |
| 类选项 | `MQSECG.tex:1` | `OSEMMS.tex:2` | revtex4-2 + aps,pra,twocolumn 共同；floatfix/longbibliography 仅 P1 |
| 段落标题 | `MQSECG.tex:266,447,452` | `OSEMMS.tex:386,593,602` | 主文 Introduction / Summary（新文加 and outlook）/ Acknowledgments |
| bibliography → End Matter | `MQSECG.tex:455–468` | `OSEMMS.tex:603–622` | 分层共同；具体线条/vspace 不相同 |
| 手工附录标题 | `MQSECG.tex:472–542` | `OSEMMS.tex:629–716` | 两篇均用 paragraph headings |
| SM S 编号与目录 | `MQSECG.tex:549–580` | `OSEMMS.tex:721–763` | S 显示编号共同，重置细节不完全相同 |
| 独立 SM 源文件 | `supplement.tex:24–26,224–231,285` | 包中没有独立 SM | 不是共同源文件结构；独立模板是可选工作流 |

**附录公式编号不是共同 A/B 规则**：P1:470–483 将公式重置为 A1/B1；P2:629–683 没有这些重置，继续正文编号。因此 A/B snippet 只是 P1 可选 profile，不应强制 P2-style 稿件。P2:738–741 给部分 SM hyperref destinations 加 S，P1 无对应块；新模板完整区分锚点是 P。

两篇均有 bibliography TOC suppression，但与自己的目录/SM 排版有关，不是每篇的必需 workaround。P1:293 有 supplement-only `\nocite`，P2 首次 SM 指针没有相同 nocite 块；是否纳入共用 bibliography 应按项目实际需要。

## B1：文献库证据边界

P1：`ref.bib:2–27` 展示 `supp`、`Zhu17` 等 entries；`236,486,552` 分别是 ElbeFHK23/Huan22/KlieR21 的位置，但它们早在 `MQSECG.tex:266` 首段即引用。**原文件本身不按首次引用排序**；旧 skill 的该限制没有证据，应删去。

P2：`OSEMMS.bbl:1–8` 指明 apsrev4-2 style 的输出配置；`54` 是 HuangKP20，`390–397` 展示 Zhu17、Phys. Rev. A、卷与文章号，`678–681` 是 SM note。可支持紧凑 keys 和渲染格式的比较，不能支持“原始 bib 字段/条目排序相同”的主张。

## B2：Key、人名和年份的书写模式

- P1 `ref.bib:7–16`：`HuangKP20` 对应 Huang / Kueng / Preskill，`author` 写完整 given names，`year={2020}`。K/P 是合作者姓氏首字母，不是 Richard/John 的名字首字母。
- P1 `ref.bib:18–49,134–155`：`Zhu17`、`Gros06`、`GrosNW21`、`NielC10`、`KuenG15` 展示“姓氏全写/截短 + 可选合作者姓氏首字母 + YY”。姓氏并非统一取前四个字符。
- P2 `OSEMMS.bbl:65–84,98–128`：`Elben20`、`Eisert20`、`Kliesch21`，即使多作者也只写第一作者完整姓氏 + YY；与 P1 的 `KlieR21` 不同。
- P2 `OSEMMS.bbl:210–221,520–529`：`YiLZ26`（Yi / Li / Zhu）、`WangC24`（Wang / Cui）保留合作者字母模式。P2 `85–97` 的 `YangCZ25` 实际作者包括 Yang / Chen / Li / Zhu，说明作者字母不必列全。
- P2 `OSEMMS.bbl:53–64,390–397`：排版作者为 `H.-Y. Huang, R. Kueng, and J. Preskill` / `H. Zhu`，given names 缩写、surname 保留完整；卷号加粗，页/文章号后为四位年份。这不同于源码 key 的合作者姓氏字母。
- 历史例外不照抄成生成规则：P1 `ref.bib:156–165,356–365` 的 `HuCY21`/`BertHHI22` 分别有 2023/2024 出版年份；P2 `OSEMMS.bbl:406–420,714–723` 有 `DURT10`/`chenZ24` 大小写例外。不能拿 key 当最终作者/年份元数据。

两篇的共同层是“紧凑的人名—年份线索”，不是唯一精确算法。详细命名、author 输入格式、given-name initials、页码与文章号的区别见本 skill 的 [citation-bib.md](citation-bib.md)。同名同年的 `a/b` 后缀、为新项目选择一致的大小写和截短方式均是 P，不能冒称所有原条目遵循。

## F1：图表与单篇算法

P1 `MQSECG.tex:358–417` 与 P2 `OSEMMS.tex:575–578,690–692,1670–1674` 都在 caption 交代量、协议和参数，图均按对象标签引用。图宽不同（P1 常见 0.48/0.44/0.8；P2 0.45/0.55），不存在固定共同尺寸。

表格实现也不同：P1 `MQSECG.tex:951–965` 是 hline 风格与较大 arraystretch；P2 `OSEMMS.tex:1325–1356` 是 booktabs 风格，另有 1.2 行距。只提炼可读性和 caption/label，不强制旧表设计。

`algorithm2e` 和算法实例见 P1 `MQSECG.tex:20,1130–1142,1174–1184`；P2 无对应 algorithm 环境。因此保留 optional snippet，不列作共同默认。

## P：本仓库新设计（不是论文事实）

最小公共导言区、空 `ref.bib`、不自动内嵌 SM、`xr` 的 `main-` 前缀、portable column widths、无空格新 labels、安装到 `.agents/skills/`、SHA-256 manifest 与自检均是工程建议。用户/期刊/已有项目约定优先。
