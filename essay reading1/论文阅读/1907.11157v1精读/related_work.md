# 相关工作：沿着本文的问题继续阅读

以下是精选的可核对工作，按“入门补充 → 逻辑运算 → 后续方向”组织，不是截至 2026 年的穷尽综述。链接核对日期：2026-10-26。中文比较属于本阅读稿的分析；2019 年后的成果均为补充，不属于原论文。

| 工作 | 与本文的关系 | 建议带着什么问题读 |
|---|---|---|
| Gottesman, **An Introduction to Quantum Error Correction and Fault-Tolerant Quantum Computation**，2009。[原文](https://arxiv.org/abs/0904.2557) | 本文 [28]，更系统地连接稳定子、经典码与容错 | 为什么逻辑算符要看稳定子群的正规化子／中心化子？ |
| Devitt、Nemoto、Munro, **Quantum Error Correction for Beginners**，2013，预印本初版 2009。[原文](https://arxiv.org/abs/0905.2794) | 本文 [30]，适合接着学习纠错和容错的更广泛方法 | 检测、恢复与容错到底分别保证什么？ |
| Terhal, **Quantum Error Correction for Quantum Memories**，2015。[原文](https://arxiv.org/abs/1302.3428) | 本文 [32]，覆盖稳定子、子系统码、纠错条件和二维拓扑存储 | 如何从简单例子走向更一般的量子存储理论？ |
| Gottesman, **Stabilizer Codes and Quantum Error Correction**，1997 博士论文。[原文](https://arxiv.org/abs/quant-ph/9705052) | 本文 [40]，稳定子形式体系的基础材料 | 如何用二元辛代数而非手画电路构造码与逻辑门？ |
| Fowler 等，**Surface codes: Towards practical large-scale quantum computation**，2012。[原文](https://arxiv.org/abs/1208.0928) | 本文 [34]，比本综述更深入地讨论表面码逻辑运算和规模估算 | 如何从存储一个逻辑比特转到运行完整算法？ |
| Horsman 等，**Surface code quantum computing by lattice surgery**，2012，预印本初版 2011。[原文](https://arxiv.org/abs/1111.4022) | 本文 [54]，补上合并／分裂平面码和局域逻辑操作 | 如何在保持二维最近邻连接的同时耦合逻辑比特？ |
| O’Gorman、Campbell, **Quantum computation with realistic magic-state factories**，2017。[原文](https://arxiv.org/abs/1605.07197) | 本文 [75]，细化魔态工厂资源问题 | 逻辑存储成本与非 Clifford 计算成本为什么不同？ |
| Bonilla Ataides 等，**The XZZX surface code**，2021。[原文](https://arxiv.org/abs/2009.07851) | 在表面码路线内利用噪声偏置，说明“码—噪声—解码器”需要共同设计 | 退相干占主导时，为什么换校验的局域 Pauli 排列会改变资源与阈值？ |
| Panteleev、Kalachev, **Asymptotically Good Quantum and Locally Testable Classical LDPC Codes**，2021/2022。[原文](https://arxiv.org/abs/2111.03654) | 承接本文第 7 节关于非零码率的展望；构造渐近良好的 qLDPC 码 | k、d 可同时随 n 线性增长意味着什么？为什么这还不等于二维硬件上的低成本实现？ |
| Bravyi 等，**High-threshold and low-overhead fault-tolerant quantum memory**，Nature 2024。[原文](https://arxiv.org/abs/2308.07915) | 给出具体有限规模 qLDPC 存储协议、综合征电路和解码方案；特定标准电路噪声模型下报告约 0.8% 阈值 | 较高码率能否转化为端到端开销优势？连接图与普通二维方格有何不同？ |
| Google Quantum AI，**Suppressing quantum errors by scaling a surface code logical qubit**，Nature 2023。[原文](https://arxiv.org/abs/2207.06431) | 实验对照第 6.2 节：距离 5 相比距离 3 出现小幅平均性能改善 | 如何用不同距离和多轮数据证明扩大编码确实有益？ |
| Google Quantum AI 等，**Quantum error correction below the surface code threshold**，2024 年 12 月在线发表、Nature 2025 卷期。[期刊原文](https://www.nature.com/articles/s41586-024-08449-y) | 距离 7 的 101 比特表面码存储实验体现随距离增加的抑错，并包含距离 5 的实时解码 | 低于阈值、超过物理寿命与通用逻辑计算各自还差哪一步？ |

## 三个特别值得做的对照

**Roffe 与 Devitt：**两者都是入门综述。Roffe 的教学主线更集中于少量可手算例子以及通向表面码的路径；Devitt 更适合作为纠错与容错领域的扩展阅读。这是阅读定位上的比较，不是实验性能比较。

**Roffe 与 Fowler：**前者帮助读者理解稳定子为什么可以测；后者继续讨论怎样在表面码上组织实际逻辑运算、布局与资源。读完前者不能自动声称已掌握完整表面码计算架构。[Fowler 原文](https://arxiv.org/abs/1208.0928)

**表面码与 qLDPC：**本文采用的平面表面码族单 patch 编码 k=1，距离随线性尺寸增加而提高，数据比特数约为 2d²。qLDPC 可追求更高码率，但“低密度校验”只要求每个校验和每个比特的关联数受限，不自动保证普通二维平面的几何局域性。比较时要固定目标逻辑错误率、故障模型、辅助比特、连线与解码成本。[Panteleev–Kalachev](https://arxiv.org/abs/2111.03654)，[Bravyi 等](https://arxiv.org/abs/2308.07915)

## 用后续实验重新读第 6.5 节

原文 p.22 对“首批逻辑比特需上千物理比特”的说法是当时特定假设下的预测。后续 Willow 论文报告距离 7 的 101 比特表面码，每增加两个距离单位，逻辑错误率获得约 2.14 倍抑制；它证明量子存储方面的进展，但没有等价证明完整通用容错算法已经实现。该论文在线发表于 2024 年、卷期年份为 2025 年，期刊页面还标有 2026 年作者更正，阅读时应以更新后的期刊版本为准。这里仅概述其已核实的核心结果，未将它当作“截至今天最新成果”。[更新后的期刊页面](https://www.nature.com/articles/s41586-024-08449-y)

建议顺序：本篇第 3–4 节 → Gottesman 2009 或 Devitt 2013 → Fowler 2012／晶格手术 → 2023、2024 表面码实验 → XZZX 或 qLDPC，按自己的硬件与噪声兴趣选择。
