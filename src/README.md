# 论文源码档案

这里是学习用的证据层，不是新论文的工作目录。保留原始文件名和字节；勿在这里做风格润色。

| 目录 | 论文 | 来源状态 |
| --- | --- | --- |
| [mqsecg](mqsecg/SOURCE.json) | Qudit Shadow Estimation Based on the Clifford Group and the Power of a Single Magic Gate — Mao, Yi, Zhu | 原仓库快照迁移；主文、独立 SM、`ref.bib`；版本及授权未核实，缺原图 |
| [2606.20003](2606.20003/SOURCE.json) | Optimal Shadow Estimation with Minimal Measurement Settings — Yang, Chen, Zhu | 官方 arXiv v1 源码包；主文含 SM、8 张图、`.bbl`；CC BY 4.0 |

`SOURCE.json` 记录元数据、已知限制和每个原始文件的 SHA-256。校验脚本可发现后续意外修改；哈希并不是上游真实性的独立证明。第一篇没有重新下载，不能假定它是某个 arXiv 版本。第二篇源码中的 `\bibliography{ref}` 不代表下载包里有 `ref.bib`；保留 `.bbl` 作为现有参考文献证据。

复现第二篇下载：在 https://arxiv.org/abs/2606.20003v1 点击 **TeX Source**（https://arxiv.org/src/2606.20003v1），保存源码压缩包并核对 `archive_sha256` 后，用支持安全路径过滤的解压器解包。压缩包不重复提交，全部原始载荷均保存在该目录。

添加第三篇时：建立独立目录、固定版本、记录链接和许可证、保留载荷、更新证据比较，再决定哪些规则值得提升为共同默认。不要仅因导言区复制了宏定义就声称正文采用该符号。

模板编译和原论文编译是两回事：本项目只验证新模板；第一篇缺图，第二篇无原始 `.bib`。再次传播原论文时保留作者和来源署名，并先核对各自授权。
