# 审阅流程

按 Correct → Clear → Consistent → Concise 检查。只报告适用于当前稿件的项；本列表结合共同习惯和一般数学写作建议，不声称原论文没有例外。先看 [style-guide.md](style-guide.md) 的优先级。

## Correct：正确

- 数学定义、条件、量词与结论匹配；证明每步有依据，不用风格修改替代技术验证。
- 引用 keys 有真实条目，元数据可核查；labels 唯一，引用命令/参数正确。
- 宏已定义且没有包冲突，bra/ket 接口匹配；跨文件 aux 来源存在。
- 编译无 undefined control sequence、undefined citation/reference、重复 hyperlink destination 等；缺工具明确标记未验证。

## Clear：清楚

- 说明问题、动机、已有工作、新贡献和适用范围。
- 符号、字体、上下标首次出现时解释；SM 首次出现时定义缩写。
- theorem 自包含，proof 条件齐全，复杂推导有叙述与分步。
- caption 说明对象、参数、统计含义；引用贴合具体主张。

## Consistent：一致

- 同一对象的符号与字体统一；新宏沿用目标项目族名而不重命名所有旧宏。
- 普通 `\cite` 与 Ref./Refs. 按句法选择，避免重复词头。
- 新 labels 有类型和含义；句首 Equation/Figure 与句中 Eq./Fig. 合理。
- 内嵌/独立 SM 的编号、外部引用、文献归属一致。

## Concise：简洁

- 公式作为句子组成部分带合适标点，不堆裸符号。
- 主文给必要定义、结果和解释；长证明放适合的位置，不仅凭长度机械删减。
- 不加载不使用的包/宏、不重复维护模板副本；同一句式可简化时提出建议。

## 不要过度检查

不因稿件使用 `\section`、普通 `\cite`、`\langle`、不同图宽/文件名、长而清晰的 bib key、不同期刊类选项而直接报错。不要求每个源论文宏、所有 theorem 环境、固定包顺序、TOC suppression 或 bib 条目排序。先确认目标项目自己的约定。

## 输出格式

默认跟随用户语言；中文用户用中文。每项含文件:行号或章/式编号、问题、原因和最小修复；标注“错误”还是“可选建议”。跨多个 C 的问题只放在最根本的一类，不重复计数。

```text
Correct
- main.tex:42 [错误] 引用了 eq:bound 但无相应标签；补正确 label 或修正 key。
Consistent
- main.tex:58 [可选建议] 同一向量混用 x 与 bfx；核实语义后统一字体。
验证
- 运行了哪些编译/检查；哪些项目未验证，以及原因。
```

小范围润色无需输出所有空标题。证据来源可追溯至 [source-evidence.md](source-evidence.md)，不以“来源也是这样”掩盖真实错误。
