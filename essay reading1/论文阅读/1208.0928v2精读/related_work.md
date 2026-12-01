# 相关工作与对照阅读

核验日期：2026-10-26。下列13项是围绕本论文主线选取的代表性工作，非截至该日全部进展的穷尽综述。以作者预印本或出版社原始论文核对书目信息与主要结论。

## 先选你想解决的问题

| 问题 | 推荐文献 | 与本文对应 |
|---|---|---|
| 理解稳定子与拓扑门限 | W01、W02 | III–VII |
| 用码片替代孔洞编织 | W04、W05 | VIII–XV |
| 对噪声结构和译码进行优化 | W06、W09 | V–VII |
| 检验扩大码距能否改善真实硬件 | W07、W08 | VII、XVII |
| 比较表面码以外的存储开销 | W10 | I、XVII |
| 理解非Clifford资源和工厂 | W03、W12 | XVI、附录L–M |
| 更新整数分解的端到端预算 | W11、W13 | I、附录M |

## 逐篇对应

<a id="W01"></a>
### W01 · Topological quantum memory

Eric Dennis; Alexei Kitaev; Andrew Landahl; John Preskill，Journal of Mathematical Physics 43, 4452–4505（2002）。[原始来源](https://arxiv.org/abs/quant-ph/0110143) · [DOI](https://doi.org/10.1063/1.1499754)

**关联：**拓扑、错误等价类、门限基础；对应本文正文III–VII，p.5–14。以非平凡同调循环表述逻辑操作，讨论带噪恢复和统计物理映射。适合补足本教程刻意省略的数学结构。

**比较边界：**其中关于测量和经典计算速度的假设，应与具体硬件的时延区分。

<a id="W02"></a>
### W02 · Fault-tolerant quantum computation with high threshold in two dimensions

Robert Raussendorf; Jim Harrington，Physical Review Letters 98, 190504（2007）。[原始来源](https://arxiv.org/abs/quant-ph/0610082) · [DOI](https://doi.org/10.1103/PhysRevLett.98.190504)

**关联：**二维局域架构与高门限；对应本文背景I、编织XIV。研究二维局域容错方案，并在其制备、门、存储、测量错误模型下报告0.75%门限，是理解本文高门限与二维操作背景的前置阅读。

**比较边界：**0.75%不能替换本文全错误仿真的0.57%；需同时比较噪声模型与电路。

<a id="W03"></a>
### W03 · Universal Quantum Computation with ideal Clifford gates and noisy ancillas

Sergei Bravyi; Alexei Kitaev，Physical Review A 71, 022316（2005）。[原始来源](https://arxiv.org/abs/quant-ph/0403025) · [DOI](https://doi.org/10.1103/PhysRevA.71.022316)

**关联：**魔态与通用性；对应本文XVI、附录L。建立理想Clifford操作配合适当有噪辅助态实现通用计算的框架，并提出纯化协议。解释为何T门辅助资源与可高效实现的Clifford操作具有不同角色。

**比较边界：**该基础模型假定Clifford操作理想；本教程还要为蒸馏电路本身分配逻辑错误预算。

<a id="W04"></a>
### W04 · Surface code quantum computing by lattice surgery

Dominic Horsman; Austin G. Fowler; Simon Devitt; Rodney Van Meter，New Journal of Physics 14, 123011（2012）。[原始来源](https://arxiv.org/abs/1111.4022) · [DOI](https://doi.org/10.1088/1367-2630/14/12/123011)

**关联：**相同表面码基础，改用晶格手术；对应本文VIII–XV，p.15–34。通过合并和分裂平面码片实现编码相互作用，保持二维近邻结构，结合旋转布局降低资源。它与本教程侧重的孔洞编织，是实现逻辑操作的不同路线。

**比较边界：**比较时要统一码距、布局、辅助区域和逻辑操作任务；并非每种操作都自动获得同一倍数的节省。

<a id="W05"></a>
### W05 · A Game of Surface Codes: Large-Scale Quantum Computing with Lattice Surgery

Daniel Litinski，Quantum 3, 128（2019）。[原始来源](https://arxiv.org/abs/1808.02892) · [DOI](https://doi.org/10.22331/q-2019-03-05-128)

**关联：**码片、工厂与时空排程；对应本文XIV–XVI、附录M。用码片和瓷砖规则组织晶格手术、逻辑计算与魔态供给，突出用更多空间换取更短时间。适合把本教程的物理直觉接到后续架构设计。

**比较边界：**其资源例子对应特定任务与硬件参数；不能仅用比特数量与本文整数分解例子比较。

<a id="W06"></a>
### W06 · The XZZX Surface Code

J. Pablo Bonilla Ataides; David K. Tuckett; Stephen D. Bartlett; Steven T. Flammia; Benjamin J. Brown，Nature Communications 12, 2172（2021）。[原始来源](https://arxiv.org/abs/2009.07851) · [DOI](https://doi.org/10.1038/s41467-021-22274-1)

**关联：**利用噪声偏置的表面码变体；对应本文VII，p.11–14。改变局域稳定子形式以利用Pauli噪声结构，特别是退相干占主导的情形，并研究含不可靠征兆测量的性能。

**比较边界：**偏置噪声下的收益不能直接迁移到本文均匀退极化电路模型；实际门是否保持噪声偏置很关键。

<a id="W07"></a>
### W07 · Suppressing quantum errors by scaling a surface code logical qubit

Google Quantum AI，Nature 614, 676–681（2023）。[原始来源](https://www.nature.com/articles/s41586-022-05434-1) · [DOI](https://doi.org/10.1038/s41586-022-05434-1)

**关联：**扩大码距的实验检验；对应本文VII、XVII。在超导处理器上比较距离5与距离3表面码，距离5的平均每周期逻辑错误率略优，分别约2.914%与3.028%。这是本文“增加比特是否值得”的直接实验对应。

**比较边界：**论文主要验证逻辑存储的规模收益，不能视为完成本文的通用逻辑门与整数分解系统。

<a id="W08"></a>
### W08 · Quantum error correction below the surface code threshold

Google Quantum AI and Collaborators，Nature 638, 920–926; online 9 December 2024（2025）。[原始来源](https://www.nature.com/articles/s41586-024-08449-y) · [DOI](https://doi.org/10.1038/s41586-024-08449-y)

**关联：**低于门限的表面码存储；对应本文VII、XVII。Willow实验报告码距每增加2，逻辑错误率按约2.14的因子降低；101比特的距离7存储每周期错误率约0.143%，并展示距离5实时译码。2024年在线发表、2025年卷期。

**比较边界：**这是存储与译码的进展，仍需区分它与通用逻辑门、极低错误率及完整大规模算法。

<a id="W09"></a>
### W09 · Sparse Blossom: correcting a million errors per core second with minimum-weight matching

Oscar Higgott; Craig Gidney，Quantum 9, 1600（2025）。[原始来源](https://arxiv.org/abs/2303.15933) · [DOI](https://doi.org/10.22331/q-2025-01-20-1600)

**关联：**MWPM译码的工程实现；对应本文V–VII、XVII。提出针对纠错图的稀疏blossom算法，并在PyMatching 2中开源。针对其0.1%电路退极化测试，距离17的双基征兆可在单核上以每轮小于一微秒处理。

**比较边界：**软件基准吞吐不等于整套控制系统的端到端前馈延迟；测量传输和实时调度也需计入。

<a id="W10"></a>
### W10 · High-threshold and low-overhead fault-tolerant quantum memory

Sergey Bravyi; Andrew W. Cross; Jay M. Gambetta; Dmitri Maslov; Patrick Rall; Theodore J. Yoder，Nature 627, 778–782（2024）。[原始来源](https://arxiv.org/abs/2308.07915) · [DOI](https://doi.org/10.1038/s41586-024-07107-7)

**关联：**高编码率qLDPC存储替代路线；对应本文I、VII、XVII。提出高编码率LDPC容错存储协议，在其电路噪声模型下得到约0.8%门限，并展示降低存储物理比特开销的数值例子。

**比较边界：**所需为度6连接图、可分为两个边不重叠的平面子图；不等同于本文单层二维方格最近邻。存储优势也不自动等于完整计算优势。

<a id="W11"></a>
### W11 · How to factor 2048 bit RSA integers in 8 hours using 20 million noisy qubits

Craig Gidney; Martin Ekerå，Quantum 5, 433（2021）。[原始来源](https://arxiv.org/abs/1905.09749) · [DOI](https://doi.org/10.22331/q-2021-04-15-433)

**关联：**更新算术与端到端资源估算；对应本文I、附录M。结合算术、时空布局和容错成本，给出RSA-2048约两千万物理比特、8小时的条件估算。假定二维近邻、物理门错误率10⁻³、周期1微秒、控制反应10微秒。

**比较边界：**改善不仅来自硬件，也来自算法、电路与工厂；不能据此认为本文十亿规模是物理必需下界。

<a id="W12"></a>
### W12 · Magic state cultivation: growing T states as cheap as CNOT gates

Craig Gidney; Noah Shutty; Cody Jones，arXiv preprint（2024）。[原始来源](https://arxiv.org/abs/2409.17595)

**关联：**降低非Clifford态制备成本；对应本文XVI、附录K–M。通过逐渐增长一个态的尺寸与可靠度来制备T态，方案可放入表面码片，并用仿真、枚举和采样评估错误与时空成本。直接对应本文昂贵的A态工厂。

**比较边界：**比较前必须检查噪声假设、输出目标、接受率与最终码距；标题并不保证任意平台或可靠度下都与CNOT同价。

<a id="W13"></a>
### W13 · How to factor 2048 bit RSA integers with less than a million noisy qubits

Craig Gidney，arXiv preprint（2025）。[原始来源](https://arxiv.org/abs/2505.15917)

**关联：**以更长时间换取更小机器；对应本文I、附录M。在与2019估算相同的主要硬件参数下，提出少于百万物理比特、少于一周的RSA-2048估算。主要结合近似余数算术、闲置存储编码和magic state cultivation。

**比较边界：**这是有条件的资源预测，非实验分解纪录；更少工厂和更多Toffoli使运行时间延长。

## 三个整数分解估算怎样比较

| 工作 | 整数规模 | 物理比特数 | 运行时间 | 关键口径 |
|---|---:|---:|---:|---|
| 本文2012 | 2000位 | 约10⁹ | 约26.7小时 | 历史算术电路；测量100 ns、周期目标200 ns；原附录存在误差预算口径疑点 |
| W11，2019预印本/2021发表 | 2048位 | 约2×10⁷ | 约8小时 | 更新算术与布局；物理误差10⁻³，周期1 μs，反应10 μs |
| W13，2025预印本 | 2048位 | 少于10⁶ | 少于一周 | 与2019主要硬件假设相同；减少工厂、更新算术与态制备 |

后两行的参数和结果分别来自[W11](https://arxiv.org/abs/1905.09749)与[W13](https://arxiv.org/abs/2505.15917)。这是设计空间中不同条件下的估算，不代表按年份自动缩小同一台机器。尤其不能把存储实验、理论内存开销和完整算法资源混在一张“性能排行榜”中。

## 可导入参考文献

本目录提供 [related_work.bib](related_work.bib) 与 [related_work.ris](related_work.ris)。它们包括本文及上述13项；网页抽象页与正式卷期年份不同的条目同时保留说明。