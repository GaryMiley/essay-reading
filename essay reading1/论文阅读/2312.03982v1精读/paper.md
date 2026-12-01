# 基于可重构原子阵列的逻辑量子处理器

**Logical quantum processor based on reconfigurable atom arrays** · Bluvstein et al. · arXiv:2312.03982v1

本阅读版完整处理用户提供的 32 页 PDF：正文、Methods、作者信息、111 条参考文献及 15 幅图的图注。英文原文和中文逐段对应；旁注与文末分析属于独立解读。数学上下标采用 Unicode/线性数学或 TeX 记法，精确排版可核对源页。

推荐打开 [三栏阅读版](reader.html)，另有 [详细分析与相关工作](analysis.md)、[翻译说明](translation_notes.md) 和 [源 PDF](original.pdf)。

## 章节目录

- [论文信息 / Paper information](#sec-1)
- [摘要 / Abstract](#sec-2)
- [引言 / Introduction](#sec-3)
- [基于原子阵列的逻辑处理器 / Logical processor based on atom arrays](#sec-4)
- [通过增加码距改善纠缠门 / Improving entangling gates with code distance](#sec-5)
- [容错逻辑算法 / Fault-tolerant logical algorithms](#sec-6)
- [使用三维码的复杂逻辑电路 / Complex logical circuits using 3D codes](#sec-7)
- [使用逻辑量子比特的量子模拟 / Quantum simulations with logical qubits](#sec-8)
- [展望 / Outlook](#sec-9)
- [参考文献 / References](#sec-10)
- [方法 / METHODS](#sec-11)
- [系统概述 / System overview](#sec-12)
- [电路编程 / Programming circuits](#sec-13)
- [可编程单量子比特门 / Programmable single-qubit gates](#sec-14)
- [电路中途读出与前馈 / Midcircuit readout and feedforward](#sec-15)
- [关联解码 / Correlated decoding](#sec-16)
- [直接保真度估计与层析 / Direct fidelity estimation and tomography](#sec-17)
- [可调阈值错误检测 / Sliding-scale error detection](#sec-18)
- [量子纠错方法概述 / Overview of QEC methods](#sec-19)
- [[[8,3,2]] 电路实现 / [[8,3,2]] circuit implementation](#sec-20)
- [采用 [[8,3,2]] 码的经典困难电路 / Classically hard circuits with [[8,3,2]] codes](#sec-21)
- [比特串概率的模拟 / Simulation of bitstring probabilities](#sec-22)
- [物理量子比特电路实现 / Physical qubit circuit implementations](#sec-23)
- [双副本测量 / Two-copy measurements](#sec-24)
- [数据可用性 / Data Availability](#sec-25)
- [Data Availability](#sec-26)
- [Acknowledgements](#sec-27)
- [Author contributions](#sec-28)
- [Competing interests](#sec-29)
- [Correspondence](#sec-30)
- [术语表](#terminology)
- [详细分析与相关工作](#critical-notes)

## 页码索引

[p.1](#S001) · [p.2](#S010) · [p.3](#S012) · [p.4](#S017) · [p.5](#S021) · [p.6](#S026) · [p.7](#S028) · [p.8](#S033) · [p.9](#R001) · [p.10](#R041) · [p.11](#R085) · [p.12](#S038) · [p.13](#S046) · [p.14](#S053) · [p.15](#S062) · [p.16](#S069) · [p.17](#S078) · [p.18](#S084) · [p.19](#S090) · [p.20](#S097) · [p.21](#S105) · [p.22](#S114) · [p.23](#S121) · [p.24](#F007) · [p.25](#F008) · [p.26](#F009) · [p.27](#F010) · [p.28](#F011) · [p.29](#F012) · [p.30](#F014) · [p.31](#F013) · [p.32](#F015)

<a id="sec-1"></a>

## 论文信息 / Paper information


<a id="S001"></a>

**Source:** p.1 S001 · [核对 PDF](original.pdf#page=1)

**Original:** Logical quantum processor based on reconfigurable atom arrays

**中文:** 基于可重构原子阵列的逻辑量子处理器

**解读（非原文）:** 题名中的“逻辑”指由多个物理量子比特编码而成的信息自由度；“可重构”主要指在计算中搬运原子、改变连接关系。


---


<a id="S002"></a>

**Source:** p.1 S002 · [核对 PDF](original.pdf#page=1)

**Original:** Dolev Bluvstein¹, Simon J. Evered¹, Alexandra A. Geim¹, Sophie H. Li¹, Hengyun Zhou¹˒², Tom Manovitz¹, Sepehr Ebadi¹, Madelyn Cain¹, Marcin Kalinowski¹, Dominik Hangleiter³, J. Pablo Bonilla Ataides¹, Nishad Maskara¹, Iris Cong¹, Xun Gao¹, Pedro Sales Rodriguez², Thomas Karolyshyn², Giulia Semeghini⁴, Michael J. Gullans³, Markus Greiner¹, Vladan Vuletić⁵, and Mikhail D. Lukin¹

**中文:** Dolev Bluvstein¹、Simon J. Evered¹、Alexandra A. Geim¹、Sophie H. Li¹、Hengyun Zhou¹˒²、Tom Manovitz¹、Sepehr Ebadi¹、Madelyn Cain¹、Marcin Kalinowski¹、Dominik Hangleiter³、J. Pablo Bonilla Ataides¹、Nishad Maskara¹、Iris Cong¹、Xun Gao¹、Pedro Sales Rodriguez²、Thomas Karolyshyn²、Giulia Semeghini⁴、Michael J. Gullans³、Markus Greiner¹、Vladan Vuletić⁵、Mikhail D. Lukin¹。

**解读（非原文）:** 上标对应下列机构。保留作者姓名原文，便于检索。


---


<a id="S003"></a>

**Source:** p.1 S003 · [核对 PDF](original.pdf#page=1)

**Original:** ¹ Department of Physics, Harvard University, Cambridge, MA 02138, USA. ² QuEra Computing Inc., Boston, MA 02135, USA. ³ Joint Center for Quantum Information and Computer Science, NIST/University of Maryland, College Park, Maryland 20742, USA. ⁴ John A. Paulson School of Engineering and Applied Sciences, Harvard University, Cambridge, MA 02138, USA. ⁵ Department of Physics and Research Laboratory of Electronics, Massachusetts Institute of Technology, Cambridge, MA 02139, USA.

**中文:** ¹ 美国哈佛大学物理系，马萨诸塞州剑桥，02138。² 美国 QuEra Computing 公司，马萨诸塞州波士顿，02135。³ 美国国家标准与技术研究院（NIST）/马里兰大学量子信息与计算机科学联合中心，马里兰州大学公园市，20742。⁴ 美国哈佛大学 John A. Paulson 工程与应用科学学院，马萨诸塞州剑桥，02138。⁵ 美国麻省理工学院物理系及电子学研究实验室，马萨诸塞州剑桥，02139。

**解读（非原文）:** 机构编号对应作者署名；这是源文元数据，不是实验合作关系的额外推断。


---


<a id="S004"></a>

**Source:** p.1 S004 · [核对 PDF](original.pdf#page=1)

**Original:** arXiv:2312.03982v1 [quant-ph] 7 Dec 2023

**中文:** arXiv:2312.03982v1 [quant-ph]，2023 年 12 月 7 日。

**解读（非原文）:** 本阅读稿对应 v1 预印本；后续正式发表版本的文字和数据可能有所不同。


---


<a id="sec-2"></a>

## 摘要 / Abstract


<a id="S005"></a>

**Source:** p.1 S005 · [核对 PDF](original.pdf#page=1)

**Original:** Suppressing errors is the central challenge for useful quantum computing [1], requiring quantum error correction [2–6] for large-scale processing. However, the overhead in the realization of error-corrected “logical” qubits, where information is encoded across many physical qubits for redundancy [2–4], poses significant challenges to large-scale logical quantum computing. Here we report the realization of a programmable quantum processor based on encoded logical qubits operating with up to 280 physical qubits. Utilizing logical-level control and a zoned architecture in reconfigurable neutral atom arrays [7], our system combines high two-qubit gate fidelities [8], arbitrary connectivity [7, 9], as well as fully programmable single-qubit rotations and mid-circuit readout [10–15]. Operating this logical processor with various types of encodings, we demonstrate improvement of a two-qubit logic gate by scaling surface code [6] distance from d = 3 to d = 7, preparation of color code qubits with break-even fidelities [5], fault-tolerant creation of logical GHZ states and feedforward entanglement teleportation, as well as operation of 40 color code qubits. Finally, using three-dimensional [[8,3,2]] code blocks [16, 17], we realize computationally complex sampling circuits [18] with up to 48 logical qubits entangled with hypercube connectivity [19] with 228 logical two-qubit gates and 48 logical CCZ gates [20]. We find that this logical encoding substantially improves algorithmic performance with error detection, outperforming physical qubit fidelities at both cross-entropy benchmarking and quantum simulations of fast scrambling [21, 22]. These results herald the advent of early error-corrected quantum computation and chart a path toward large-scale logical processors.

**中文:** 抑制错误是实现实用量子计算的核心挑战 [1]，大规模处理需要量子纠错 [2–6]。然而，实现经过纠错的“逻辑”量子比特需要将信息冗余编码到许多物理量子比特上 [2–4]，由此产生的开销给大规模逻辑量子计算带来了重大挑战。本文报告了一种基于编码逻辑量子比特的可编程量子处理器，其运行使用多达 280 个物理量子比特。通过在可重构中性原子阵列 [7] 中采用逻辑层面的控制和分区架构，我们的系统将高双量子比特门保真度 [8]、任意连接能力 [7, 9]、完全可编程的单量子比特旋转以及电路中途读出 [10–15] 结合起来。利用不同类型的编码运行这一逻辑处理器，我们展示了：将表面码 [6] 的码距从 d = 3 增加到 d = 7 可改善双量子比特逻辑门；制备达到物理基准（收支平衡）保真度的颜色码量子比特 [5]；以容错方式产生逻辑 GHZ 态并进行带前馈的纠缠隐形传态；以及对 40 个颜色码量子比特的操作。最后，使用三维 [[8,3,2]] 码块 [16, 17]，我们实现了计算上复杂的采样电路 [18]：多达 48 个逻辑量子比特通过超立方体连接结构 [19] 实现纠缠，包含 228 个逻辑双量子比特门和 48 个逻辑 CCZ 门 [20]。我们发现，借助错误检测，这种逻辑编码显著改善了算法性能，在交叉熵基准测试和快速扰乱的量子模拟 [21, 22] 中，均取得了超越物理量子比特保真度的表现。这些结果预示着早期纠错量子计算的到来，并勾勒了通往大规模逻辑处理器的道路。

**解读（非原文）:** 摘要并列概括了不同编码、不同规模的实验；不能把“280 个物理量子比特”“48 个逻辑量子比特”和“40 个颜色码量子比特”当作同一个电路的同时配置。后文的大型采样主要借助错误检测与后选择，并未实现运行全过程中的反复纠错。


---


<a id="sec-3"></a>

## 引言 / Introduction


<a id="S006"></a>

**Source:** p.1 S006 · [核对 PDF](original.pdf#page=1)

**Original:** Quantum computers have the potential to significantly outperform their classical counterparts for solving certain problems [1]. However, executing large-scale, useful algorithms on quantum processors requires very low gate error rates (generally below ∼ 10⁻¹⁰) [23], far below those that will likely ever be achievable with any physical device [2]. The landmark development of quantum error correction (QEC) theory provides a conceptual solution to this challenge [2–4]. The key idea is to use entanglement to delocalize a logical qubit degree of freedom across many redundant physical qubits, such that if any given physical qubit fails, it does not corrupt the underlying logical information. In principle, with sufficiently low physical error rates and sufficiently many qubits, a logical qubit can be made to operate with extremely high fidelity, providing a path to realizing large-scale algorithms [4]. However, in practice useful QEC poses many challenges, ranging from significant overhead in physical qubit numbers [23] to highly complex gate operations between the delocalized logical degrees of freedom [24]. Recent experiments have achieved milestone demonstrations of two logical qubits and one entangling gate [5, 6], and explorations of novel encodings [25–28].

**中文:** 对于某些问题，量子计算机有望显著超越经典计算机 [1]。然而，在量子处理器上执行大规模且实用的算法，需要极低的门错误率（通常低于约 10⁻¹⁰）[23]，这远低于任何物理器件可能达到的水平 [2]。量子纠错（QEC）理论这一里程碑式的发展，为应对该挑战提供了概念上的解决方案 [2–4]。其核心思想是利用纠缠，将一个逻辑量子比特的自由度非局域地分布在许多冗余物理量子比特上，使任何一个物理量子比特发生故障时，都不会破坏底层的逻辑信息。原则上，只要物理错误率足够低、量子比特数量足够多，就能让逻辑量子比特以极高保真度运行，从而为实现大规模算法提供途径 [4]。但在实践中，实用的 QEC 面临诸多挑战，既包括物理量子比特数量上的显著开销 [23]，也包括非局域分布的逻辑自由度之间高度复杂的门操作 [24]。近期实验已经完成了两个逻辑量子比特和一个纠缠门的里程碑式演示 [5, 6]，并探索了新的编码方案 [25–28]。

**解读（非原文）:** 约 10⁻¹⁰ 是作者对大规模实用算法需求的背景性估计，并非本文实验的物理门错误率。“任一物理比特故障不破坏信息”需在具体码的可纠正错误范围内理解。


---


<a id="S007"></a>

**Source:** p.1 S007 · [核对 PDF](original.pdf#page=1)

**Original:** One specific challenge for realizing large-scale logical processors involves efficient control. Unlike modern classical processors that can efficiently access and manipulate many bits of information [29], quantum devices are typically built such that each physical qubit requires multiple classical control lines. While suitable to the implementation of physical qubit processors, this approach poses a significant obstacle to the control of logical qubits redundantly encoded over many physical qubits.

**中文:** 实现大规模逻辑处理器的一个具体挑战是高效控制。现代经典处理器能够高效访问和操纵大量信息位 [29]，而量子器件通常采用每个物理量子比特需要多条经典控制线的构建方式。尽管这种方式适用于物理量子比特处理器，但对于冗余编码在许多物理量子比特上的逻辑量子比特而言，它会成为控制方面的重大障碍。

**解读（非原文）:** 这里讨论的是随物理量子比特数增长的经典控制负担，而不只是量子门数量。后文的光学频分复用将同一逻辑操作并行送达整个码块。


---


<a id="S008"></a>

**Source:** p.1 S008 · [核对 PDF](original.pdf#page=1)

**Original:** Here, we describe the realization of a programmable quantum processor based on hardware-efficient control over logical qubits in reconfigurable neutral atom arrays [7]. We use this logical processor to demonstrate key building blocks of QEC and realize programmable logical algorithms. In particular, we explore important features of logical operations and circuits, including scaling to large codes, fault-tolerance, and complex non-Clifford circuits.

**中文:** 本文介绍了一种可编程量子处理器的实现，它在可重构中性原子阵列 [7] 中以硬件高效的方式控制逻辑量子比特。我们使用这一逻辑处理器展示 QEC 的关键构件，并实现可编程逻辑算法。具体而言，我们考察逻辑操作和电路的重要特性，包括扩展到更大的码、容错性以及复杂的非 Clifford 电路。

**解读（非原文）:** 这段界定了三条证据线：码距扩展、容错构件、含非 Clifford 门的复杂电路；三者分别由后面的表面码、二维颜色码和三维码实验展开。


---


<a id="sec-4"></a>

## 基于原子阵列的逻辑处理器 / Logical processor based on atom arrays


<a id="S009"></a>

**Source:** p.1 S009 · [核对 PDF](original.pdf#page=1)

**Original:** Logical processor based on atom arrays

**中文:** 基于原子阵列的逻辑处理器

**解读（非原文）:** 本节介绍支撑后续各类编码实验的共同硬件与控制结构。


---


<a id="S010"></a>

**Source:** p.1,2 S010 · [核对 PDF](original.pdf#page=1)

**Original:** Our logical processor architecture, illustrated in Fig. 1a, is segmented into three zones. The storage zone is used for dense qubit storage, free from entangling gate errors and featuring long coherence times. The entangling zone is used for parallel logical qubit encoding, stabilizer measurements, and logical gate operations. Finally, the readout zone enables mid-circuit readout of desired logical or physical qubits, without disturbing the coherence of the computation qubits still in operation. This architecture is implemented using arrays of individual ⁸⁷Rb atoms trapped in optical tweezers, which can be dynamically reconfigured in the middle of the computation while preserving qubit coherence [7, 9].

**中文:** 如图 1a 所示，我们的逻辑处理器架构分为三个区域。存储区用于密集存储量子比特，不受纠缠门错误影响，并具有较长相干时间。纠缠区用于并行进行逻辑量子比特编码、稳定子测量以及逻辑门操作。最后，读出区支持在电路中途读出指定的逻辑或物理量子比特，同时不扰动仍在运行的计算量子比特的相干性。该架构通过囚禁在光镊中的单个 ⁸⁷Rb 原子阵列实现；这些阵列可在计算过程中动态重构，同时保持量子比特相干性 [7, 9]。

**解读（非原文）:** 分区使“正在读出”“正在做门”“等待使用”的原子在空间上分离。“不受纠缠门错误影响”描述的是存储区避开纠缠脉冲，并不表示存储区完全没有任何退相干。


---


<a id="F001"></a>

**Source:** p.2 F001 · [核对 PDF](original.pdf#page=2)

<a id="C001"></a>

**Placed near:** [S010](#S010)

![fig1](assets/fig1.png)

**Original:** FIG. 1. A programmable logical processor based on reconfigurable atom arrays. a, Schematic of the logical processor, segmented into three zones: storage, entangling, and readout (see ED Fig. 1 for detailed layout). Logical single-qubit and two-qubit operations are realized transversally with efficient, parallel operations. Transversal CNOTs are realized by interlacing two logical qubit grids and performing a single global entangling pulse that excites atoms to Rydberg states. Physical qubits are encoded in hyperfine ground states of ⁸⁷Rb atoms trapped in optical tweezers. b, Fully programmable single-qubit rotations are implemented using Raman excitation through a 2D AOD; parallel grid illumination delivers the same instruction to multiple atomic qubits. c, Mid-circuit readout and feedforward. The imaging histogram shows high-fidelity state discrimination (500 µs imaging time, readout fidelity ≈ 99.8%, Methods), and the Ramsey fringe shows that qubit coherence is unaffected by measuring other qubits in the readout zone (error probability p ∼ 10⁻³, Methods). The FPGA performs real-time image processing, state decoding, and feedforward (Fig. 4).

**中文:** 图 1｜基于可重构原子阵列的可编程逻辑处理器。a，逻辑处理器示意图，分为存储、纠缠和读出三个区域（详细布局见扩展数据图 1）。通过高效的并行操作，以横向方式实现逻辑单量子比特和双量子比特操作。将两个逻辑量子比特网格交错排列，再施加一次将原子激发到里德伯态的全局纠缠脉冲，即可实现横向 CNOT。物理量子比特编码在光镊所囚禁的 ⁸⁷Rb 原子的超精细基态中。b，通过二维声光偏转器（AOD）进行拉曼激发，实现完全可编程的单量子比特旋转；并行网格照明将同一指令传送给多个原子量子比特。c，电路中途读出和前馈。成像直方图显示出高保真度的状态区分能力（成像时间 500 µs，读出保真度约 99.8%，见方法）；拉姆齐条纹表明，测量读出区的其他量子比特不会影响目标量子比特的相干性（错误概率 p ∼ 10⁻³，见方法）。FPGA 执行实时图像处理、状态解码和前馈（图 4）。

**解读（非原文）:** 读图时将 a 的三区架构、b 的并行单比特控制和 c 的读出隔离串起来。99.8% 是读出保真度，p ∼ 10⁻³ 则刻画对其他量子比特的影响，两者不是同一个误差指标。


---


<a id="S011"></a>

**Source:** p.2 S011 · [核对 PDF](original.pdf#page=2)

**Original:** Our experiments make use of the apparatus described previously in Refs. [7, 8, 30], with key upgrades enabling universal digital operation. Physical qubits are encoded in clock states within the ground-state hyperfine manifold (T₂ > 1 s [7]), and stored in optical tweezer arrays created by a spatial light modulator (SLM) [30, 31]. We utilize systems of up to 280 atomic qubits, combining high-fidelity two-qubit gates [8], enabled by fast excitation into atomic Rydberg states interacting through robust Rydberg blockade [32], with arbitrary connectivity enabled by atom transport via 2D acousto-optic deflectors (AODs) [7]. Central to our approach of scalable control, AODs [10–15, 31, 33] use frequency multiplexing to take in just two voltage waveforms (one for each axis) to create large, dynamically programmable grids of light. Fully programmable local single-qubit rotations are realized via qubit-specific, parallel Raman excitation through an additional 2D AOD (Fig. 1b) [34]. Mid-circuit readout is enabled by moving selected qubits ∼ 100 µm away to a readout zone and illuminating with a focused imaging beam [7, 35], resulting in high-fidelity imaging as well as negligible decoherence on stored qubits (Fig. 1c). The mid-circuit [10–15] image is collected with a CMOS camera and sent to an FPGA for real-time decoding and feedforward.

**中文:** 我们的实验使用文献 [7, 8, 30] 此前描述的装置，并进行了使通用数字操作成为可能的关键升级。物理量子比特编码在基态超精细能级流形内的钟态中（T₂ > 1 s [7]），并存储于空间光调制器（SLM）产生的光镊阵列中 [30, 31]。我们使用多达 280 个原子量子比特的系统：通过快速激发到由稳健里德伯阻塞机制 [32] 相互作用的原子里德伯态，实现高保真度双量子比特门 [8]；同时利用二维声光偏转器（AOD）搬运原子，实现任意连接 [7]。AOD [10–15, 31, 33] 是我们可扩展控制方案的核心，它利用频分复用，仅接收两路电压波形（每个轴一路），就能产生大规模、可动态编程的光束网格。通过另一个二维 AOD，对指定量子比特实施并行拉曼激发，即可实现完全可编程的局域单量子比特旋转（图 1b）[34]。将选定量子比特移到约 100 µm 之外的读出区，并用聚焦成像光束照明 [7, 35]，即可实现电路中途读出，既获得高保真度成像，又使存储量子比特上的退相干可忽略（图 1c）。电路中途的图像 [10–15] 由 CMOS 相机采集，并发送至 FPGA，供其实时解码和前馈。

**解读（非原文）:** 相干存储、两比特相互作用、可重构连接和反馈分别依赖不同硬件环节。AOD 的“两路波形”通过多频成分编码光束阵列，不能理解成只用两个频率就能寻址任意多个原子。


---


<a id="S012"></a>

**Source:** p.2,3 S012 · [核对 PDF](original.pdf#page=2)

**Original:** The central aspect of our logical processor is the control of individual logical qubits as the fundamental units, instead of individual physical qubits. To this end, we observe that during a vast majority of error-corrected operations, the physical qubits of a logical block are supposed to realize the same operation, and this instruction can be delivered in parallel with only a few control lines. This approach naturally multiplexes with optical techniques. For example, to realize a logical single-qubit gate [2], we use the Raman 2D AOD (Fig. 1b) to create a grid of light beams and simultaneously illuminate the physical qubits of the logical block with the same instruction. Such a gate is transversal [2], meaning that operations act on physical qubits of the code block independently. This transversal property further implies the gate is inherently fault-tolerant [2], meaning that errors cannot spread within the code block (see Methods), thereby preventing a physical error from spreading into a logical fault. Crucially, a similar approach can realize logical entangling gates [2, 4]. Specifically, we use the grids generated by our moving 2D AOD to pick up two logical qubits, interlace them in the entangling zone, and then pulse our single global Rydberg excitation laser to realize a physical entangling gate on each twin pair of the blocks (Figs. 1a,2a). This process realizes a high-fidelity, fault-tolerant transversal CNOT in a single parallel step.

**中文:** 我们逻辑处理器的核心，是将单个逻辑量子比特作为基本单元进行控制，而不是将单个物理量子比特作为基本单元。为此，我们注意到，在绝大多数经过纠错的操作中，一个逻辑码块内的物理量子比特都应执行相同的操作，而这一指令只需少量控制线即可并行传送。这种方式天然适合光学复用技术。例如，为实现一个逻辑单量子比特门 [2]，我们利用拉曼二维 AOD（图 1b）产生光束网格，并同时照射逻辑码块内的物理量子比特，使其接受相同指令。这样的门是横向的 [2]，即各操作独立地作用于码块内的物理量子比特。这种横向性质进一步意味着，该门天然具有容错性 [2]：错误不能在同一码块内部传播（见方法），因而避免一个物理错误扩散为逻辑故障。关键在于，类似方式也可实现逻辑纠缠门 [2, 4]。具体来说，我们利用移动原子的二维 AOD 所生成的网格，提取两个逻辑量子比特，将它们在纠缠区交错排列，然后对单束全局里德伯激发激光施加脉冲，从而对两个码块的每一对对应物理量子比特实施纠缠门（图 1a、2a）。该过程在一个并行步骤中实现高保真度、容错的横向 CNOT。

**解读（非原文）:** “横向”限制的是错误在同一码块内扩散；两个码块之间仍会有由 CNOT 传播引起的误差关联，因此后文需要关联解码。容错结构也不等于门完全无噪声。


---


<a id="sec-5"></a>

## 通过增加码距改善纠缠门 / Improving entangling gates with code distance


<a id="S013"></a>

**Source:** p.3 S013 · [核对 PDF](original.pdf#page=3)

**Original:** Improving entangling gates with code distance

**中文:** 通过增加码距改善纠缠门

**解读（非原文）:** 本节的关键验证是纠缠操作随码距增加而改善，而不只是静置存储性能改善。


---


<a id="S014"></a>

**Source:** p.3 S014 · [核对 PDF](original.pdf#page=3)

**Original:** A key property of QEC codes is that, for error rates below some threshold, the performance should improve with system size, associated with a so-called code distance [4, 24]. Recently, this property has been experimentally verified by reducing idling errors of a code [6]. Neutral atom qubits can be idly stored for long times with low errors, and the central challenge is to improve entangling operations with code distance. Thus motivated, we realize a transversal CNOT gate using logical qubits encoded in two surface codes (Fig. 2). Surface codes have stabilizers that are used for detecting and correcting errors without disrupting the logical state [4, 24]. The stabilizers form a 2D lattice of 4-body plaquettes of X and Z operators, which commute with the X_L (Z_L) logical operators that run horizontally (vertically) along the lattice (Fig. 2d). By measuring stabilizers one can detect the presence of physical qubit errors, decode (infer what error occured), and correct the error simply by applying a software Z_L/X_L correction [24]. Such a code can detect and correct a certain number of errors determined by the linear dimension of the system (the code distance d).

**中文:** QEC 码的一个关键性质是：当错误率低于某一阈值时，性能应随系统规模——由所谓的码距表征——增大而改善 [4, 24]。近期实验通过降低码在静置期间的错误，验证了这一性质 [6]。中性原子量子比特可以长时间、低错误地静置存储，因此核心挑战是让纠缠操作随码距增加而改善。基于这一动机，我们使用分别编码在两个表面码中的逻辑量子比特，实现横向 CNOT 门（图 2）。表面码具有稳定子，可在不破坏逻辑态的情况下检测和纠正错误 [4, 24]。稳定子由 X 和 Z 算符的四体面元构成二维晶格，并与沿晶格水平方向（竖直方向）延伸的逻辑算符 X_L（Z_L）对易（图 2d）。通过测量稳定子，可以检测物理量子比特错误是否存在，进行解码（推断发生了什么错误），再只需在软件中施加 Z_L/X_L 修正即可纠正错误 [24]。这类码能检测和纠正一定数量的错误，该数量由系统的线性尺寸（码距 d）决定。

**解读（非原文）:** 稳定子测量读取的是错误综合征，而不是直接读取受保护的逻辑信息。软件修正通常表示更新对测量结果的解释或 Pauli 框架，未必需要立即施加物理修正脉冲。


---


<a id="F002"></a>

**Source:** p.3 F002 · [核对 PDF](original.pdf#page=3)

<a id="C002"></a>

**Placed near:** [S014](#S014)

![fig2](assets/fig2.png)

**Original:** FIG. 2. Transversal entangling gates between two surface codes. a, Illustration of transversal CNOT between two d = 7 surface codes based on parallel atom transport. b, The concept of correlated decoding. Physical errors propagate between physical qubit pairs during transversal CNOT gates, creating correlations that can be utilized for improved decoding. We account for these correlations, arising from deterministic error propagation (as opposed to correlated error events), by adding edges and hyperedges that connect the decoding graphs of the two logical qubits. c, Populations of entangled d = 7 surface codes measured in the XX and ZZ basis. d, Measured Bell pair error as a function of code distance, for both conventional (top) and correlated (bottom) decoding. We estimate Bell error with the average of the ZZ populations and the XX parities (Methods). To reduce code distance we simply remove selected atoms the grid, as shown on the right, ensuring unchanged experimental conditions (for d = 3, four logical Bell pairs are generated in parallel). Error bars represent standard error of the mean. See ED Figs. 4, 5 for additional surface code data.

**中文:** 图 2｜两个表面码之间的横向纠缠门。a，利用并行原子搬运，在两个 d = 7 表面码之间实施横向 CNOT 的示意图。b，关联解码的概念。横向 CNOT 门期间，物理错误会在成对的物理量子比特之间传播，产生可用于改善解码的关联。我们通过添加连接两个逻辑量子比特解码图的边和超边，将这些关联纳入考虑；这些关联来自确定性的错误传播，而不是来自关联错误事件。c，在 XX 和 ZZ 基下测得的、处于纠缠态的 d = 7 表面码的布居。d，常规解码（上）和关联解码（下）得到的贝尔对错误随码距的变化。我们使用 ZZ 布居与 XX 宇称的平均值估计贝尔错误（见方法）。为减小码距，我们只从网格中移除选定原子，如右图所示，以保证实验条件不变（当 d = 3 时，并行产生四对逻辑贝尔对）。误差棒表示均值的标准误。更多表面码数据见扩展数据图 4、5。

**解读（非原文）:** “确定性的错误传播”是指一个已有错误经门共轭后如何扩散，不要求底层噪声源本身同时造成多个关联故障。源图注的“remove selected atoms the grid”缺少介词；中文按明显句意译为“从网格中移除”，未改变技术内容。


---


<a id="S015"></a>

**Source:** p.3 S015 · [核对 PDF](original.pdf#page=3)

**Original:** To test the performance of our logical entangling gate, we first initialize the logical qubits by preparing physical qubits of two blocks in |+⟩ and |0⟩ states, respectively, and performing a single round of stabilizer measurements with parallel operations [7]. While this state preparation is non-fault-tolerant (nFT) beyond d = 3, we are still able to probe error suppression of the transversal CNOT (Methods). Specifically, we prepare the two logicals in state |+_L⟩ and |0_L⟩, perform the transversal CNOT, and then projectively measure to evaluate the logical Bell state stabilizers X_L¹X_L² and Z_L¹Z_L² (Fig. 2c). For decoding and correcting the logical state, we observe there are strong correlations between the stabilizers of the two blocks (ED Fig. 4) due to propagation of physical errors between the codes during the transversal CNOT (Fig. 2b) [36]. We utilize these correlations to improve performance by decoding the logical qubits jointly, realized by a joint decoding graph that includes edges and hyperedges connecting the stabilizers of the two logical qubits (Fig. 2b). Using this correlated decoding procedure, we measure ≈ 0.95 populations in the X_LX_L and Z_LZ_L bases (Fig. 2c), showing entanglement between the d = 7 logical qubits.

**中文:** 为测试逻辑纠缠门的性能，我们先将两个码块的物理量子比特分别制备在 |+⟩ 和 |0⟩ 态，并通过并行操作执行一轮稳定子测量 [7]，以初始化逻辑量子比特。尽管当 d > 3 时，这种态制备不具备容错性（nFT），我们仍能检验横向 CNOT 的错误抑制效果（见方法）。具体而言，我们将两个逻辑量子比特制备在 |+_L⟩ 和 |0_L⟩ 态，执行横向 CNOT，再通过投影测量评估逻辑贝尔态稳定子 X_L¹X_L² 和 Z_L¹Z_L²（图 2c）。在对逻辑态进行解码和纠正时，我们观察到两个码块的稳定子之间存在强关联（扩展数据图 4），其原因是横向 CNOT 期间物理错误在两个码之间传播（图 2b）[36]。我们利用这些关联，对两个逻辑量子比特进行联合解码来改善性能；具体通过一个联合解码图实现，其中包含连接两个逻辑量子比特稳定子的边和超边（图 2b）。采用这一关联解码流程，我们在 X_LX_L 和 Z_LZ_L 基下测得约 0.95 的布居（图 2c），表明两个 d = 7 逻辑量子比特之间存在纠缠。

**解读（非原文）:** 单轮制备在较大码距下并非容错，是解读码距标度的重要前提。联合图中的“超边”可同时关联多个稳定子响应；约 0.95 的两个基下布居不能直接各自等同于完整贝尔态保真度。


---


<a id="S016"></a>

**Source:** p.3 S016 · [核对 PDF](original.pdf#page=3)

**Original:** Studying the performance as a function of code size (Fig. 2d) reveals that the logical Bell pair improves with larger code distance, demonstrating improvement of the entangling operation. In contrast, we note that when conventional decoding, i.e. independent minimum-weight perfect matching within both codes [4], is used, the fidelity decreases with code distance. This is in part due to the nFT state preparation, whose effect is partially mitigated by the correlated decoding (Methods).

**中文:** 研究性能随码大小的变化（图 2d）发现，逻辑贝尔对随码距增大而改善，这证明纠缠操作得到了改善。相反，我们注意到，若采用常规解码，即在两个码内分别独立进行最小权完美匹配 [4]，保真度反而会随码距增大而下降。这部分源于非容错态制备；关联解码能够部分减轻其影响（见方法）。

**解读（非原文）:** 码距增大并不自动保证这组实验数据改善：能否利用跨码块的错误传播结构，是图 2 正反两条标度曲线分离的关键。


---


<a id="S017"></a>

**Source:** p.3,4 S017 · [核对 PDF](original.pdf#page=3)

**Original:** We emphasize that while these results demonstrate surpassing an effective threshold for the entire circuit (implying we surpass the threshold of the transversal CNOT), such a threshold is higher due to projective readout after the transversal CNOT. In practice, the transversal CNOT should be used in combination with many repeated rounds of noisy syndrome extraction [6], which is expected to have a somewhat lower threshold and is an important goal for future research.

**中文:** 我们强调，尽管这些结果表明整个电路超过了一个有效阈值（意味着我们也超过了横向 CNOT 的阈值），但由于在横向 CNOT 之后进行了投影读出，这一阈值较高。在实际应用中，横向 CNOT 应与许多轮带噪声的综合征提取结合使用 [6]；预计这种情况下的阈值会略低一些，这也是未来研究的重要目标。

**解读（非原文）:** 这是关键适用范围：终端投影读出使当前电路的有效阈值比反复带噪综合征提取的情形更宽松；不能据此宣称已经验证了长算法中反复纠错的阈值。作者“超过阈值”在这里意指性能进入随码距改善的工作区。


---


<a id="sec-6"></a>

## 容错逻辑算法 / Fault-tolerant logical algorithms


<a id="S018"></a>

**Source:** p.4 S018 · [核对 PDF](original.pdf#page=4)

**Original:** Fault-tolerant logical algorithms

**中文:** 容错逻辑算法

**解读（非原文）:** 本节改用二维 d = 3 颜色码，使全套 Clifford 门均可横向实现。


---


<a id="S019"></a>

**Source:** p.4 S019 · [核对 PDF](original.pdf#page=4)

**Original:** All logical algorithms we perform in this work are built from transversal gates which are intrinsically fault-tolerant [2]. We now also use fault-tolerant state preparation to explore programmable logical algorithms. We use two-dimensional d = 3 color codes [3, 37], which are topological codes akin to the surface code, but with the useful capability of transversal operations of the full Clifford group: Hadamard (H), π/2 phase (S) gate, and CNOT [37]. This transversal gate set can realize any Clifford circuit fault-tolerantly. As a test case, here we create a logical GHZ state. Figure 3a shows the implementation of a 10-logical-qubit algorithm, in which all ten qubits are first encoded by a nFT encoding circuit (Methods). Then, five of the codes are used as ancilla logicals, performing parallel transversal CNOTs in order to fault-tolerantly detect errors on the computation logicals [38], and are then moved into the storage zone where they are safely kept. Subsequently four computation logicals are used to prepare the GHZ state, and logical Clifford rotations are used at the end of the circuit for direct fidelity estimation [39] and full logical state tomography.

**中文:** 本文执行的所有逻辑算法都由天然具有容错性的横向门构建 [2]。现在，我们还采用容错态制备，探索可编程逻辑算法。我们使用二维 d = 3 颜色码 [3, 37]；它与表面码类似，也是一种拓扑码，但具有一项有用能力：可以横向实现完整 Clifford 群中的操作，包括 Hadamard（H）、π/2 相位（S）门以及 CNOT [37]。这套横向门集可以以容错方式实现任意 Clifford 电路。作为测试实例，我们在这里产生一个逻辑 GHZ 态。图 3a 展示了一个 10 逻辑量子比特算法的实现：首先用非容错编码电路对全部十个量子比特编码（见方法）；随后，将其中五个码作为辅助逻辑量子比特，通过并行横向 CNOT，以容错方式检测计算逻辑量子比特上的错误 [38]，再将它们移入存储区安全保存。接着，使用四个计算逻辑量子比特制备 GHZ 态，并在电路末端使用逻辑 Clifford 旋转，进行直接保真度估计 [39] 和完整逻辑态层析。

**解读（非原文）:** 先进行非容错编码，再借助辅助逻辑码块标记并筛除不合格制备，是这里的容错初始化流程。十个编码块不等于十比特 GHZ：最终 GHZ 涉及四个计算逻辑量子比特。


---


<a id="F003"></a>

**Source:** p.4 F003 · [核对 PDF](original.pdf#page=4)

<a id="C003"></a>

**Placed near:** [S019](#S019)

![fig3](assets/fig3.png)

**Original:** FIG. 3. Fault-tolerant logical algorithms. a, Circuit for preparation of logical GHZ state. Ten color codes are encoded non-fault-tolerantly (nFT), and then parallel transversal CNOTs between computation and ancilla logical qubits perform FT initialization. The ancilla logical qubits are moved to storage, and a 4-logical-qubit GHZ state is created between the computation qubits. Logical Clifford operations are applied before readout to probe the GHZ state. b, State-preparation-and-measurement (SPAM) infidelity of the logical qubits without (nFT) and with (FT) the transversal-CNOT-based flagged preparation, compared to physical qubit SPAM. c, Logical GHZ fidelity without postselecting on flags (nFT), postselecting on flags (FT), and postselecting on flags and stabilizers of the computation logical qubits, corresponding to error detection (EDFT). d, GHZ fidelity as a function of sliding-scale error detection threshold (converted into the probability of accepted repetitions) and of number of successful flags in the circuit. e, Density matrix of the 4-logical-qubit GHZ state (with at most 3 flag errors) measured via full state tomography involving all 256 logical Pauli strings.

**中文:** 图 3｜容错逻辑算法。a，逻辑 GHZ 态制备电路。首先以非容错（nFT）方式编码十个颜色码，再通过计算逻辑量子比特与辅助逻辑量子比特之间的并行横向 CNOT，执行容错（FT）初始化。将辅助逻辑量子比特移到存储区后，在计算量子比特之间产生一个四逻辑量子比特 GHZ 态。在读出前施加逻辑 Clifford 操作，以探测 GHZ 态。b，未采用（nFT）和采用（FT）基于横向 CNOT 的标志制备时，逻辑量子比特的态制备与测量（SPAM）不保真度，并与物理量子比特 SPAM 比较。c，不对标志后选择（nFT）、对标志后选择（FT），以及同时对标志和计算逻辑量子比特稳定子后选择时的逻辑 GHZ 保真度；最后一种情况对应错误检测（EDFT）。d，GHZ 保真度随连续可调错误检测阈值（换算为实验重复被接受的概率），以及电路中成功标志的数量而变化。e，通过完整态层析测得的四逻辑量子比特 GHZ 态密度矩阵（至多允许 3 个标志错误）；层析涉及全部 256 个逻辑 Pauli 串。

**解读（非原文）:** b 的指标为不保真度，越低越好；c、d 则为保真度，越高越好。区分仅对辅助标志筛选与额外对计算块稳定子筛选，才能正确比较各柱状条。e 明确采用了允许至多 3 个标志错误的筛选条件。


---


<a id="S020"></a>

**Source:** p.4 S020 · [核对 PDF](original.pdf#page=4)

**Original:** We first benchmark our state initialization (Fig. 3b) [5, 40, 41]. Averaged over the five computation logicals, we find that by using the fault-tolerant initialization (postselecting on the ancilla logical flag not detecting errors) our |0_L⟩ initialization fidelity is 99.91^{+0.04}_{−0.09}%, exceeding both our physical qubit |0⟩ initialization fidelity (99.32(4)% [8]) and physical two-qubit gate fidelity (99.5% [8]). Then, Fig. 3c shows the resulting GHZ state fidelity obtained using the fault-tolerant algorithm is 72(2)% (again using correlated decoding), demonstrating genuine multipartite entanglement. Additionally, one can postselect on all stabilizers of our computation logicals being correct; using this error detection approach, the GHZ fidelity increases to 99.85^{+0.1}_{−1.0}% at the cost of postselection overhead.

**中文:** 我们首先对态初始化进行基准测试（图 3b）[5, 40, 41]。对五个计算逻辑量子比特取平均后发现，采用容错初始化（仅后选择辅助逻辑标志未检测到错误的实验）时，|0_L⟩ 初始化保真度为 99.91%（+0.04/−0.09 个百分点），超过了物理量子比特的 |0⟩ 初始化保真度（99.32(4)% [8]）和物理双量子比特门保真度（99.5% [8]）。随后，图 3c 显示，使用容错算法所得的 GHZ 态保真度为 72(2)%（同样采用关联解码），证明存在真正的多体纠缠。此外，还可以后选择计算逻辑量子比特的所有稳定子均正确的实验；采用这种错误检测方式，GHZ 保真度提高到 99.85%（+0.1/−1.0 个百分点），代价是后选择开销。

**解读（非原文）:** 99.91% 是经辅助标志后选择后的逻辑 |0⟩ 初始化保真度；72(2)% 与 99.85% 分别对应不同后选择强度的 GHZ 结果。更高的条件保真度需同时结合样本接受率判断，不代表所有实验运行都达到该值。括号误差沿用论文记法。


---


<a id="S021"></a>

**Source:** p.4,5 S021 · [核对 PDF](original.pdf#page=4)

**Original:** Since not all nontrivial syndromes are equally likely to cause algorithmic failure, one can perform a partial postselection where syndrome events most likely to have caused algorithmic failure are discarded, given by the weight of the correlated matching in the whole algorithm. Figure 3d shows the measured GHZ fidelity as a function of this sliding threshold converted into a fraction of accepted experimental repetitions, continuously tuning the tradeoff between the success probability of the algorithm and its fidelity; e.g., discarding just 50% of the data improves GHZ fidelity to ≈ 90%. (As discussed below, for certain applications purifying samples can be advantageous in improving algorithmic performance.) Finally, fault-tolerantly measuring all 256 logical Pauli strings, we perform full GHZ state tomography (Fig. 3e).

**中文:** 由于不同的非平凡综合征导致算法失败的可能性并不相同，可以进行部分后选择：依据整个算法中关联匹配的权重，丢弃最有可能导致算法失败的综合征事件。图 3d 将这一连续可调的阈值换算成被接受的实验重复所占比例，展示测得的 GHZ 保真度如何随其变化，从而连续调节算法成功概率与保真度之间的权衡；例如，仅丢弃 50% 的数据，就能将 GHZ 保真度提高到约 90%。（如下文所讨论，对于某些应用，提纯样本有助于改善算法性能。）最后，我们通过以容错方式测量全部 256 个逻辑 Pauli 串，完成了 GHZ 态的完整层析（图 3e）。

**解读（非原文）:** 后选择并非只能“全收”或“全丢”：关联匹配权重提供连续筛选标准。四个逻辑量子比特有 4⁴ = 256 个 Pauli 串，因而这里的层析数量与四比特 GHZ 一致。


---


<a id="S022"></a>

**Source:** p.5 S022 · [核对 PDF](original.pdf#page=5)

**Original:** The use of the zoned architecture directly allows scaling circuits to larger numbers, without increasing the number of controls, by encoding and operating on logical qubits, moving them to storage, and then accessing storage as appropriate. This process is illustrated in Figs. 4a,b, where ten color codes are made and operated on with parallel transversal CNOTs, moved to storage, and then more qubits are accessed from storage. Repeating this process four times, we create 40 color codes with 280 physical qubits, at the cost of slow idling errors of ∼ 1% logical decoherence per additional encoding step (Fig. 4c). These storage idling errors primarily originate from global Raman π pulses applied for dynamical decoupling of atoms in the entangling zone, which could be significantly reduced with zone-specific Raman controls.

**中文:** 采用分区架构可以直接将电路扩展到更多量子比特，而不增加控制通道数量：先对逻辑量子比特编码并实施操作，将其移入存储区，再按需访问存储区。图 4a、b 展示了这一过程：先生成十个颜色码，通过并行横向 CNOT 对其操作，再移入存储区，随后从存储区取用更多量子比特。将该过程重复四次，我们用 280 个物理量子比特产生了 40 个颜色码，代价是缓慢累积的静置错误——每增加一个编码步骤，约产生 1% 的逻辑退相干（图 4c）。这些存储静置错误主要来自为纠缠区原子进行动力学解耦而施加的全局拉曼 π 脉冲；若采用分区专用的拉曼控制，可显著减少这类错误。

**解读（非原文）:** 40 个颜色码由分批编码和存储获得，展示的是控制资源复用能力；等待期间仍会累积退相干。每增加一步约 1% 是本文配置下的实验量级，不是普适的存储误差常数。


---


<a id="F004"></a>

**Source:** p.5 F004 · [核对 PDF](original.pdf#page=5)

<a id="C004"></a>

**Placed near:** [S022](#S022)

![fig4](assets/fig4.png)

**Original:** FIG. 4. Zoned logical processor: scaling and mid-circuit feedforward. a, Atoms in storage and entangling zones, and approach for creating and entangling 40 color codes with 280 physical qubits. b,c, 40 color codes are prepared with an nFT circuit, and then 20 transversal CNOTs are used to fault-tolerantly prepare 20 of the 40 codes, whose fidelity is plotted. Logical decoherence is smaller than the physical idling decoherence experienced during the encoding steps. d, Mid-circuit measurement and feedforward for logical entanglement teleportation. The middle of three logical qubits is measured in the X-basis, and by applying a mid-circuit conditional, locally pulsed logical S rotation on the other two logical qubits, the state |0_L0_L⟩ + |1_L1_L⟩ is prepared. e, Measured logical qubit parity with and without feedforward, showing that feedforward recovers the intended state with Bell fidelity of 77(2)% (ZZ parities of 83(4)% not plotted, Methods). No mid-circuit refers to turning off the mid-circuit readout, and postselecting on the middle logical being in state |+_L⟩ in the final readout. By postselecting on perfect stabilizers of only the two computation logicals (error detection in the final measurement) the feedforward Bell fidelity is 92(2)% (not plotted). In d three of the additional blocks are flag qubits and the other four are prepared but unused for this circuit.

**中文:** 图 4｜分区逻辑处理器：规模扩展与电路中途前馈。a，存储区和纠缠区中的原子，以及利用 280 个物理量子比特产生 40 个颜色码并使其纠缠的方案。b、c，先通过非容错电路制备 40 个颜色码，再使用 20 个横向 CNOT，以容错方式制备其中 20 个码；图中绘制的是这些码的保真度。逻辑退相干小于编码步骤中经历的物理静置退相干。d，用于逻辑纠缠隐形传态的电路中途测量和前馈。在 X 基下测量三个逻辑量子比特中位于中间的一个，再在电路中途对另外两个逻辑量子比特施加有条件的局域脉冲逻辑 S 旋转，从而制备 |0_L0_L⟩ + |1_L1_L⟩ 态。e，有、无前馈时测得的逻辑量子比特宇称，表明前馈以 77(2)% 的贝尔保真度恢复了目标态（ZZ 宇称为 83(4)%，未绘出，见方法）。“No mid-circuit”表示关闭电路中途读出，改为在最终读出时后选择中间逻辑量子比特处于 |+_L⟩ 的实验。若只后选择两个计算逻辑量子比特的稳定子全部正确（最终测量中的错误检测），前馈贝尔保真度为 92(2)%（未绘出）。d 中额外码块的三个是标志量子比特，另外四个虽已制备，但未用于这一电路。

**解读（非原文）:** “40 个码”与“20 个经容错制备的码”是不同计数；图 b、c 评估后者。92(2)% 额外使用了最终稳定子后选择，比较前馈性能时应与没有这一额外筛选的 77(2)% 区分。


---


<a id="S023"></a>

**Source:** p.5 S023 · [核对 PDF](original.pdf#page=5)

**Original:** Since mid-circuit readout [10–15] is an important component of logical algorithms, we next demonstrate a fault-tolerant entanglement teleportation circuit. We first create a three-logical-qubit GHZ state |0_L0_L0_L⟩ + |1_L1_L1_L⟩ (Figs. 4d,e) from fault-tolerantly prepared color codes. Mid-circuit X-basis measurement of the middle logical creates |0_L0_L⟩ + |1_L1_L⟩ if measured as |+_L⟩, and |0_L0_L⟩ − |1_L1_L⟩ if measured as |−_L⟩. One recovers |0_L0_L⟩ + |1_L1_L⟩ by applying a logical S gate to the first and third logicals conditioned real-time on the state of the middle logical, akin to the magic state teleportation circuit [24]. Measurements in Fig. 4e indicate that while ⟨X_LX_L⟩ and ⟨Y_LY_L⟩ indeed vanish without the feedforward step, applying the feedforward correction we recover a Bell state fidelity of 77(2)%, limited by imperfections in the original underlying GHZ state. By repeating this experiment without mid-circuit readout and instead postselecting on the middle logical being in |+_L⟩, we find a similar Bell fidelity of 75(2)%, indicating high-fidelity performance of the readout and feedforward operations.

**中文:** 由于电路中途读出 [10–15] 是逻辑算法的重要组成部分，接下来我们演示一个容错纠缠隐形传态电路。首先，使用经容错制备的颜色码产生三逻辑量子比特 GHZ 态 |0_L0_L0_L⟩ + |1_L1_L1_L⟩（图 4d、e）。在电路中途对中间的逻辑量子比特进行 X 基测量：若结果为 |+_L⟩，则得到 |0_L0_L⟩ + |1_L1_L⟩；若结果为 |−_L⟩，则得到 |0_L0_L⟩ − |1_L1_L⟩。依据中间逻辑量子比特的状态，实时、有条件地对第一个和第三个逻辑量子比特施加逻辑 S 门，即可恢复 |0_L0_L⟩ + |1_L1_L⟩，这与魔术态隐形传态电路类似 [24]。图 4e 的测量表明，不进行前馈步骤时，⟨X_LX_L⟩ 和 ⟨Y_LY_L⟩ 的确消失；而施加前馈修正后，恢复的贝尔态保真度为 77(2)%，其限制来自原始 GHZ 态的不完美。若重复实验时关闭电路中途读出，改为后选择中间逻辑量子比特处于 |+_L⟩ 的实验，则得到相近的贝尔保真度 75(2)%，表明读出和前馈操作具有高保真度表现。

**解读（非原文）:** 实时前馈利用中间测量结果修正剩余两比特的相位；未前馈时把两种结果混合会使相关相干信号消失。态矢按源文省略归一化因子。75(2)% 对照支持反馈附加损失较小，但最终保真度仍受初始 GHZ 制备限制。


---


<a id="sec-7"></a>

## 使用三维码的复杂逻辑电路 / Complex logical circuits using 3D codes


<a id="S024"></a>

**Source:** p.5 S024 · [核对 PDF](original.pdf#page=5)

**Original:** Complex logical circuits using 3D codes

**中文:** 使用三维码的复杂逻辑电路

**解读（非原文）:** 本节以编码与算法协同设计，取得横向非 Clifford 门的效率优势。


---


<a id="S025"></a>

**Source:** p.5 S025 · [核对 PDF](original.pdf#page=5)

**Original:** One important challenge in realizing complex algorithms with logical qubits is that universal computation cannot be implemented transversally [42]. For instance, when using 2D codes such as the surface code, non-Clifford operations cannot be easily performed [37], and relatively expensive techniques are required for nontrivial computation [24, 43] as Clifford circuits can be easily simulated [44]. In contrast, 3D codes can transversally realize non-Clifford operations, but lose the transversal H [37]. However, these constraints do not imply that classically hard or useful quantum circuits cannot be realized transversally or efficiently. Motivated by these considerations, we explore efficient realization of classically hard algorithms that are co-designed with a particular error-correcting code. Specifically, we implement fast scrambling circuits using small 3D codes, which are used for native non-Clifford operations (CCZ).

**中文:** 用逻辑量子比特实现复杂算法的一个重要挑战是，通用计算无法完全以横向方式实现 [42]。例如，使用表面码等二维量子纠错码时，非 Clifford 操作不易实现 [37]；由于 Clifford 电路可以高效模拟 [44]，要进行非平凡计算，就需要使用相对昂贵的技术 [24, 43]。相比之下，三维码可以横向实现非 Clifford 操作，却失去了横向 H 门 [37]。不过，这些约束并不意味着经典计算困难或具有实用价值的量子电路不能以横向方式或高效方式实现。受这些考虑启发，我们探索将算法与特定纠错码协同设计，以高效实现经典计算困难的算法。具体而言，我们使用小型三维码实现快速扰乱电路，并利用这些码原生实现非 Clifford 操作（CCZ）。

**解读（非原文）:** 横向门的限制针对通用门集；特定任务仍可能只需某个可横向实现的门子集。这里的策略是选择适合该码的采样电路，而不是获得任意算法的通用横向执行能力。


---


<a id="S026"></a>

**Source:** p.5,6 S026 · [核对 PDF](original.pdf#page=5)

**Original:** We focus on small 3-dimensional [[8,3,2]] codes (Fig. 5a) [16, 17, 26, 27], which have various appealing features. They encode three logicals per block, feature d = 2 (d = 4) in the Z basis (X basis), implying error detection (correction) capabilites for Z (X) errors, and can realize a transversal CNOT between blocks. Most importantly, by using physical {T, S} rotations (T is π/4 phase gate) one can realize transversal {CCZ, CZ, Z} gates on the logical qubits encoded within each block, as well as intrablock CNOTs by physical permutation [26, 27] (Methods). This gate set allows us to transversally realize the circuits illustrated in Fig. 5a,c, alternating between layers of {CCZ, CZ, Z} within blocks and layers of CNOTs between blocks. Although transversal H is forbidden, initialization and measurement in either the X or Z basis effectively allows H at the beginning and end of the circuit.

**中文:** 我们重点研究小型三维 [[8,3,2]] 码（图 5a）[16, 17, 26, 27]，它具有多项有吸引力的特性。每个码块编码三个逻辑量子比特；在 Z 基（X 基）中的码距为 d = 2（d = 4），意味着具有检测 Z 错误（纠正 X 错误）的能力；并且能在码块之间实现横向 CNOT。最重要的是，使用物理 {T, S} 旋转（T 是 π/4 相位门），可在每个码块内部编码的逻辑量子比特上实现横向 {CCZ, CZ, Z} 门，并通过物理量子比特置换实现块内 CNOT [26, 27]（见方法）。这套门集使我们能够以横向方式实现图 5a、c 所示电路，在码块内的 {CCZ, CZ, Z} 门层和码块间的 CNOT 门层之间交替。尽管不能实现横向 H，但在 X 或 Z 基中初始化和测量，实际上允许在电路开头和末尾实现 H 的作用。

**解读（非原文）:** [[8,3,2]] 表示八个物理比特编码三个逻辑比特、最小码距为二；正文进一步指出对 X、Z 错误保护能力不对称。非 Clifford CCZ 是三逻辑比特门；这里通过同一码块八个物理比特上的单比特相位操作实现。


---


<a id="F005"></a>

**Source:** p.6 F005 · [核对 PDF](original.pdf#page=6)

<a id="C005"></a>

**Placed near:** [S026](#S026)

![fig5](assets/fig5.png)

**Original:** FIG. 5. Complex logical circuits using 3D codes. a, [[8,3,2]] block codes can transversally realize {CCZ, CZ, Z, CNOT} gates within each block, and transversal CNOTs between blocks. By preparing logical qubits in |+_L⟩, performing layers of {CCZ, CZ, Z} alternated with interblock CNOTs, and measuring in the X-basis, we realize classically hard sampling circuits with logical qubits. b, Measured sampling outcomes for a circuit with 12 logical qubits, 8 logical CZs, 12 logical CNOTs, and 8 logical CCZs. By increasing error detection, the measured distribution converges toward the ideal distribution. c, Circuit involving 48 logical qubits with 228 logical CZ / CNOT gates and 48 logical CCZs. d, Classical simulation runtime for calculating an individual bitstring probability; bottom plot is estimated based on matrix multiplication complexity. e, Measured normalized XEB as a function of sliding-scale error-detection for 3, 6, 12, 24, and 48 logical qubits. For all sizes we observe a finite XEB score which improves with increased error detection. Diagram shows 48-logical connectivity, with logical triplets entangled on a 4D hypercube. f, Scaling of raw (red) and fully error-detected (black) XEB from e. Physical upper-bound fidelity (blue) is calculated using best measured physical gate fidelities (see Methods and ED Fig. 7 for scaling discussion). Diagrams show physical connectivity. [[8,3,2]] cubes are entangled on 4D hypercubes, realizing physical connectivity of 7D hypercubes.

**中文:** 图 5｜使用三维码的复杂逻辑电路。a，[[8,3,2]] 块码可在每个码块内横向实现 {CCZ, CZ, Z, CNOT} 门，并在码块间实现横向 CNOT。将逻辑量子比特制备在 |+_L⟩ 态，交替执行 {CCZ, CZ, Z} 门层和块间 CNOT，最后在 X 基下测量，即可用逻辑量子比特实现经典计算困难的采样电路。b，一个含 12 个逻辑量子比特、8 个逻辑 CZ、12 个逻辑 CNOT 和 8 个逻辑 CCZ 的电路，其测得的采样结果。随着错误检测加强，测得分布逐渐趋向理想分布。c，含 48 个逻辑量子比特、228 个逻辑 CZ/CNOT 门和 48 个逻辑 CCZ 的电路。d，计算单个比特串概率所需的经典模拟运行时间；下图基于矩阵乘法复杂度估计。e，对于 3、6、12、24 和 48 个逻辑量子比特，测得的归一化 XEB 随连续可调错误检测程度的变化。所有规模都观察到非零 XEB 得分，且随错误检测加强而提高。示意图显示了 48 个逻辑量子比特的连接结构，其中逻辑三元组在四维超立方体上纠缠。f，e 中原始 XEB（红）和完全错误检测后的 XEB（黑）的规模变化。物理实现的保真度上界（蓝）由测得的最佳物理门保真度计算得到（规模变化的讨论见方法及扩展数据图 7）。示意图显示物理连接结构：[[8,3,2]] 立方体在四维超立方体上纠缠，从而实现七维超立方体的物理连接结构。

**解读（非原文）:** e 同时给出样本接受率与 XEB，是判断后选择收益和代价的核心；f 中蓝线是基于最佳物理门参数的估算上界，并非同等规模物理电路的直接实验曲线。四维逻辑块连接与块内三维结构合成七维物理连接。


---


<a id="S027"></a>

**Source:** p.6 S027 · [核对 PDF](original.pdf#page=6)

**Original:** We use these transversal operations to realize logical algorithms that are difficult to simulate classically [45, 46]. More specifically, these circuits can be mapped to Instantaneous Quantum Polynomial (IQP) circuits [20, 45, 46]. Sampling from the output distribution of such circuits is known to be classically hard in certain instances [20], implying a quantum device can be exponentially faster than a classical computer for this task.

**中文:** 我们使用这些横向操作，实现难以用经典计算机模拟的逻辑算法 [45, 46]。更具体地说，这些电路可以映射为瞬时量子多项式（IQP）电路 [20, 45, 46]。已知在某些实例中，从这类电路的输出分布采样对经典计算而言是困难的 [20]，这意味着在这一任务上，量子器件可能比经典计算机快指数倍。

**解读（非原文）:** 保留“某些实例”和“可能”的限定：电路属于有经典困难性依据的族，不等于本文每个有限规模实例都已证明超越所有经典方法。后文仍使用专门经典算法计算理想概率来做基准测试。


---


<a id="S028"></a>

**Source:** p.6,7 S028 · [核对 PDF](original.pdf#page=6)

**Original:** Figure 5b shows an example implementation of a 12-logical-qubit sampling circuit. Here, we prepare all logical blocks in |+⟩_L, implement a scrambling circuit with 28 logical entangling gates, and then measure all logicals in the X-basis. Figure 5b shows the probability of observing each of the 2¹² = 4096 possible logical bitstring outcomes, showing that as we progressively apply more error detection (i.e. postselection) in postprocessing, the distribution more closely reproduces the ideal theoretical distribution. To characterize the distribution overlap, we use the cross-entropy benchmark (XEB) [18], which is a weighted sum between the measured probability distribution and the ideal calculated distribution, normalized such that XEB=1 corresponds to perfectly reproducing the ideal distribution, and XEB=0 corresponds to the uniform distribution which occurs when circuits are overwhelmed by noise. Consistent with Fig. 5b, the 12-logical-qubit circuit XEB increases from 0.156(2) to 0.616(7) upon applying error detection (Fig. 5e). We note that XEB should be a good fidelity benchmark for IQP circuits (Methods).

**中文:** 图 5b 展示了一个 12 逻辑量子比特采样电路的实现实例。我们先将全部逻辑码块制备在 |+⟩_L 态，执行一个包含 28 个逻辑纠缠门的扰乱电路，再在 X 基下测量所有逻辑量子比特。图 5b 给出了 2¹² = 4096 种可能逻辑比特串结果中每一种的观测概率；随着我们在后处理中逐步加强错误检测（即后选择），测得分布与理想理论分布越来越接近。为表征分布的重叠程度，我们使用交叉熵基准（XEB）[18]；它是测得概率分布与理想计算分布之间的加权和，并经过归一化，使 XEB=1 对应完美复现理想分布，XEB=0 对应电路被噪声淹没时出现的均匀分布。与图 5b 一致，施加错误检测后，12 逻辑量子比特电路的 XEB 从 0.156(2) 提高到 0.616(7)（图 5e）。我们指出，XEB 应能作为 IQP 电路良好的保真度基准（见方法）。

**解读（非原文）:** XEB 衡量采样结果对理想分布的偏好，与量子态保真度并非无条件恒等；作者对 IQP 情形的联系在方法中论证。28 个纠缠门包括图注的 8 个 CZ、12 个 CNOT 和 8 个 CCZ。


---


<a id="S029"></a>

**Source:** p.7 S029 · [核对 PDF](original.pdf#page=7)

**Original:** We next explore scaling to larger systems and circuit depths. To ensure high complexity of our logical circuits, we use nonlocal connections to entangle the logical triplets on up to 4D hypercube graphs (see supplementary movie), which results in fast scrambling [19]. Exploring entangled systems of 3, 6, 12, 24, and 48 logical qubits, in all cases we find a finite XEB score which improves with increased error detection (Figs. 5e,f). The finite XEB indicates successful sampling, and the improvement with error detection shows the benefit of using logical qubits. While this improvement comes at the cost of measurement time due to error detection, improving the sample quality cannot be replaced by simply generating more samples. Thus, improving the XEB score yields significant practical gains. We obtain an XEB of ≈ 0.1 for 48 logical qubits and hundreds of nonlocal logical entangling gates, up to roughly an order of magnitude higher than previous physical qubit implementations of similar complexity [18, 47], showing the benefits of a logical encoding for this application.

**中文:** 接下来，我们探索向更大系统和更深电路扩展。为确保逻辑电路具有较高复杂性，我们利用非局域连接，将逻辑三元组在最高四维的超立方体图上纠缠起来（见补充视频），从而实现快速扰乱 [19]。在研究包含 3、6、12、24 和 48 个逻辑量子比特的纠缠系统时，我们发现，所有情况下 XEB 都非零，并且随错误检测加强而提高（图 5e、f）。非零 XEB 表明采样成功，而错误检测带来的改善则显示出使用逻辑量子比特的益处。尽管这一改善因错误检测而增加了测量时间，但样本质量的提升不能简单地用产生更多样本来替代。因此，提高 XEB 得分能带来显著的实际收益。对于 48 个逻辑量子比特、数百个非局域逻辑纠缠门，我们获得了约 0.1 的 XEB，相较于此前复杂度相近的物理量子比特实现 [18, 47]，最高约高出一个数量级，展示出逻辑编码在这一应用中的优势。

**解读（非原文）:** 作者强调的是采样质量提升，而不是总运行时间的全面领先。XEB 约 0.1 是最大规模电路的关键结果；“最高约一个数量级”比较的是此前相近复杂度实验，需保留比较条件。


---


<a id="S030"></a>

**Source:** p.7 S030 · [核对 PDF](original.pdf#page=7)

**Original:** Assuming our best measured physical fidelities, the estimated upper-bound for an optimized physical qubit implementation in our system is also significantly below the measured logical XEB (blue line in Fig. 5f, Methods). In attempting to run these complex physical circuits, in practice we find that realising non-vanishing XEB is significantly more challenging; we confirm with small physical instances that we measure values well below this upper-bound (Methods). In addition to the error-detecting benefits, it appears the logical circuit is significantly more tolerant to coherent errors, exhibiting operation that is inherently digital, just with imperfect fidelity (see e.g. ED Fig. 7a), consistent with theoretical predictions [48]. We also note that for the logical algorithms we optimize performance by optimizing the stabilizer expectation values (rather than the complex sampling output), providing further advantage for logical implementations.

**中文:** 即使假设采用我们测得的最佳物理保真度，对本系统中优化物理量子比特实现所估计的上界，也显著低于测得的逻辑 XEB（图 5f 蓝线，见方法）。尝试运行这些复杂物理电路时，我们在实践中发现，获得非零 XEB 要困难得多；小规模物理实例证实，测得数值远低于这一上界（见方法）。除错误检测的益处外，逻辑电路似乎也对相干错误有显著更强的容忍度，表现出本质上数字化、只是保真度不完美的操作（例如见扩展数据图 7a），这与理论预测一致 [48]。我们还指出，对于逻辑算法，我们通过优化稳定子的期望值来优化性能，而不是优化复杂的采样输出；这为逻辑实现提供了进一步优势。

**解读（非原文）:** 保留“似乎”这一审慎表述：相干误差容忍性的机制并未在此被表述为普适定理。稳定子可直接观测且有已知目标值，因此能作为调参反馈信号，避免直接优化难算的完整采样分布。


---


<a id="S031"></a>

**Source:** p.7 S031 · [核对 PDF](original.pdf#page=7)

**Original:** Our 48-logical circuit, corresponding to a physical qubit connectivity of a 7D hypercube, contains up to 228 logical two-qubit gates and 48 logical CCZ gates. Simulation of such logical circuits is challenging due to the high connectivity (rendering tensor networks inefficient) and large numbers of non-Cliffords [49]. To benchmark our circuits, we structure them such that we can leverage an efficient simulation method (Methods) which takes ≈ 2 seconds to calculate the probability of each bitstring (Fig. 5d). Modeling noise in our logical circuits is even more complicated, as they are composed from 128 physical qubits and 384 T gates, thereby making experimentation with logical algorithms necessary to understand and optimize performance.

**中文:** 我们的 48 逻辑量子比特电路对应七维超立方体的物理量子比特连接结构，包含多达 228 个逻辑双量子比特门和 48 个逻辑 CCZ 门。由于连接度高（使张量网络方法效率不高），且含有大量非 Clifford 操作 [49]，模拟这类逻辑电路颇具挑战。为进行电路基准测试，我们对电路结构作了安排，使其可以利用一种高效模拟方法（见方法），计算每个比特串的概率约需 2 秒（图 5d）。对这些逻辑电路中的噪声建模更为复杂，因为它们由 128 个物理量子比特和 384 个 T 门构成；因此，要理解并优化性能，就有必要对逻辑算法进行实验。

**解读（非原文）:** 约 2 秒是计算一个指定输出比特串的理想概率，不是生成整个 2⁴⁸ 分布的时间。作者有意选择可用特殊方法验证的电路结构；逻辑电路的可验证性与含物理噪声的完整模拟难度需要分开理解。


---


<a id="sec-8"></a>

## 使用逻辑量子比特的量子模拟 / Quantum simulations with logical qubits


<a id="S032"></a>

**Source:** p.7 S032 · [核对 PDF](original.pdf#page=7)

**Original:** Quantum simulations with logical qubits

**中文:** 使用逻辑量子比特的量子模拟

**解读（非原文）:** 本节使用两个同态副本的联合测量，从采样质量转向纠缠、纯度和非 Clifford 资源的表征。


---


<a id="S033"></a>

**Source:** p.7,8 S033 · [核对 PDF](original.pdf#page=7)

**Original:** Finally, we explore the use of logical qubits as a tool in quantum simulation, probing entanglement properties of our fast scrambling circuits, potentially related to complex systems such as black holes [19, 50]. In particular, we utilize a Bell-basis measurement made on two copies of the quantum state (Fig. 6a), which is a powerful tool that can efficiently extract many properties of an unknown state [21, 22, 51]. With this two-copy technique, in Fig. 6b we plot the measured entanglement entropy in the scrambled system. We observe a characteristic Page curve [50] associated with a maximally entangled, highly scrambled, but globally pure state. These measurements also reveal a final state purity of 0.74(3), compared to the measured XEB of 0.616(7) in Fig. 5f, consistent with XEB being a good proxy for the final state fidelity. Despite postselection overhead, we find error detection significantly improves signal-to-noise here, as near-zero entropies are exponentially faster to measure (ED Fig. 9).

**中文:** 最后，我们探索将逻辑量子比特用作量子模拟工具，考察快速扰乱电路的纠缠性质；这些性质可能与黑洞等复杂系统有关 [19, 50]。具体而言，我们对量子态的两个副本实施贝尔基测量（图 6a），这一强大工具能够高效提取未知量子态的多种性质 [21, 22, 51]。利用这种双副本技术，我们在图 6b 中绘出了扰乱系统中测得的纠缠熵。我们观察到特征性的 Page 曲线 [50]，它与最大纠缠、高度扰乱但整体纯净的量子态相联系。这些测量还显示，最终态纯度为 0.74(3)；与图 5f 测得的 XEB 0.616(7) 相比较，这与 XEB 可作为最终态保真度的良好替代指标相一致。尽管存在后选择开销，我们发现，错误检测在这里仍显著改善了信噪比，因为接近零的熵测量起来会快指数倍（扩展数据图 9）。

**解读（非原文）:** Page 曲线描述子系统规模增加时纠缠熵先升后降的特征；与黑洞的联系是动力学结构上的潜在关联，不是本文直接模拟了实际黑洞。纯度 0.74(3) 与 XEB 0.616(7) 是不同指标，作者用其一致趋势支持 XEB 的保真度代理作用。


---


<a id="F006"></a>

**Source:** p.7 F006 · [核对 PDF](original.pdf#page=7)

<a id="C006"></a>

**Placed near:** [S033](#S033)

![fig6](assets/fig6.png)

**Original:** FIG. 6. Logical two-copy measurement. a, Identical scrambling circuits are performed on two copies of 12 logical qubits, and then measured in the Bell basis to extract information about the state. Z basis measurements are corrected with an [[8,3,2]] decoder (when full error detection is not applied). b, Measured entanglement entropy as a function of subsystem size, showing expected Page-curve behavior [19] for the highly scrambled state, improving with increased error detection. c, Measured and simulated magic (associated with non-Clifford operations) as a function of number of CCZ gates applied, performed on two copies of scrambled 6-logical-qubit systems. d, Pauli string measurement and zero-noise extrapolation using logical qubits. Plot shows the absolute values of all 4¹² Pauli string expectation values, which only have five discrete values for our digital circuit; Pauli strings with the same theory value are grouped. By analyzing with sliding-scale error detection we improve toward the theoretical expectation values (squares) while also improving toward a purity of 1. By extrapolating to perfect purity, we extrapolate the expectation values and better-approximate the ideal values (shaded regions are statistical fit uncertainty).

**中文:** 图 6｜逻辑双副本测量。a，在两个各含 12 个逻辑量子比特的副本上执行相同的扰乱电路，再进行贝尔基测量，提取量子态信息。未采用完全错误检测时，Z 基测量结果用 [[8,3,2]] 解码器修正。b，测得的纠缠熵随子系统大小的变化，呈现高度扰乱态所预期的 Page 曲线行为 [19]，并随错误检测加强而改善。c，在两个经过扰乱、各含 6 个逻辑量子比特的系统副本上，测量并模拟魔性（与非 Clifford 操作相关）随所施加 CCZ 门数量的变化。d，使用逻辑量子比特进行 Pauli 串测量和零噪声外推。图中显示全部 4¹² 个 Pauli 串期望值的绝对值；对于我们的数字电路，它们只有五个离散取值；理论值相同的 Pauli 串被归为一组。通过连续可调错误检测进行分析，结果逐渐接近理论期望值（方形标记），同时纯度也逐渐接近 1。通过向完全纯度外推，我们对期望值进行外推，更好地逼近理想值（阴影区域表示统计拟合不确定性）。

**解读（非原文）:** 两副本之间的贝尔测量允许同一次实验数据用于多种态性质估计。d 将相同理论值的串分组，画的是分组后的绝对期望值；“外推到纯度 1”还涉及拟合，而不表示实验实际制得了纯度恰为 1 的态。


---


<a id="S034"></a>

**Source:** p.8 S034 · [核对 PDF](original.pdf#page=8)

**Original:** Two-copy measurements can also be used to simultaneously extract information about all 4ᴺ Pauli strings [22]. Using this property and an analysis technique known as Bell difference sampling [52] we experimentally evaluate and directly verify the amount of additive Bell magic [52] in our circuits as a function of number of applied logical CCZs (Fig. 6c). This measurement of magic, associated with non-Clifford operations, quantifies the number of T gates (assuming decomposition into T) required to realize the quantum state by observing the probability that sampled Pauli strings commute with each other (see Methods). Moreover, combining encoded qubits and two-copy measurement allows for additional error mitigation techniques. As an example, Fig. 6d shows the measured absolute expectation values of all 4¹² logical Pauli strings with sliding-scale error detection. Since in the two-copy measurements, for each error detection threshold we also measure the overall system purity, we can extrapolate our expectation values to the case of unit-purity (zero-noise) [53]. This procedure evaluates the averaged Pauli expectation values to ≈ 10% relative precision of the ideal theoretical values spanning several orders of magnitude (Methods).

**中文:** 双副本测量也可以同时提取全部 4ᴺ 个 Pauli 串的信息 [22]。利用这一性质和一种称为贝尔差分采样的分析技术 [52]，我们在实验中评估并直接验证了电路中加性贝尔魔性 [52] 随所施加逻辑 CCZ 门数量的变化（图 6c）。这种与非 Clifford 操作相关的魔性测量，通过观察采样得到的 Pauli 串彼此对易的概率，量化实现该量子态所需的 T 门数量（假设将操作分解为 T 门；见方法）。此外，将编码量子比特与双副本测量结合，还能实现额外的误差缓解技术。例如，图 6d 给出了采用连续可调错误检测时，测得的全部 4¹² 个逻辑 Pauli 串期望值的绝对值。由于在双副本测量中，我们还会在每个错误检测阈值下测量整个系统的纯度，因此可以将期望值外推到纯度为 1（零噪声）的情况 [53]。对于跨越数个数量级的理想理论值，这一流程将平均 Pauli 期望值评估到了约 10% 的相对精度（见方法）。

**解读（非原文）:** “魔性”刻画非稳定子资源，与普通纠缠量不同。原文将其与实现状态所需 T 门资源联系起来；具体界和定义应依方法理解，不宜把此测量当作任意电路精确最小 T 门数的直接计数。这里的误差缓解是统计外推，区别于在线纠错。


---


<a id="sec-9"></a>

## 展望 / Outlook


<a id="S035"></a>

**Source:** p.8 S035 · [核对 PDF](original.pdf#page=8)

**Original:** Outlook

**中文:** 展望

**解读（非原文）:** 展望中提及的反复纠错、万比特扩展和进一步降错都是未来方向。


---


<a id="S036"></a>

**Source:** p.8 S036 · [核对 PDF](original.pdf#page=8)

**Original:** These experiments demonstrate key ingredients of scalable error correction and quantum information processing with logical qubits. In addition to implementing the key elements of logical processing, our approach demonstrates practical utility of encoding methods for improving sampling and quantum simulations of complex scrambling circuits. Future work can explore if these methods can be generalized e.g. to more robust, higher-distance codes and if such highly entangled, non-Clifford states could be utilized in practical algorithms. We note the demonstrated logical circuits are approaching the edge of exact simulation methods (Fig. 5d), and can readily be used for exploring error-corrected quantum advantage. These examples demonstrate that the use of novel encoding schemes, co-designed with efficient implementations, can allow one to implement particular logical algorithms at reduced cost.

**中文:** 这些实验展示了可扩展纠错和基于逻辑量子比特的量子信息处理的关键要素。除了实现逻辑处理的关键组成部分，我们的方法还展示了编码方法在改善复杂扰乱电路的采样和量子模拟方面的实际效用。未来可以探索，这些方法能否推广到例如更稳健、更大码距的码，以及这种高度纠缠的非 Clifford 态能否用于实用算法。我们指出，所演示的逻辑电路正接近精确模拟方法的能力边界（图 5d），并可直接用于探索纠错量子优势。这些实例表明，使用与高效实现协同设计的新型编码方案，可以降低特定逻辑算法的实现成本。

**解读（非原文）:** “接近精确模拟边界”和“可用于探索量子优势”是对下一步能力的判断，不能改写为已经实现无条件、端到端的实用量子优势。本文的成本降低针对特定算法与特定编码的匹配。


---


<a id="S037"></a>

**Source:** p.8 S037 · [核对 PDF](original.pdf#page=8)

**Original:** Our observations open the door for exploration of large-scale logical qubit devices. A key future milestone would be to perform repetitive error correction [6] during a logical quantum algorithm to greatly extend its accessible depth. This repetitive correction can be directly realized using the tools demonstrated here by repeating the stabilizer measurement (Fig. 2) in combination with mid-circuit readout (Fig. 4). The use of the zoned architecture and logical-level control should allow our techniques to be readily scaled to over 10000 physical qubits by increasing laser power and optimizing control methods, while QEC efficiency can be improved by reducing two-qubit gate errors to 0.1% [8]. Deep computation will further require continuous reloading of atoms from a reservoir source [11, 15]. Continued scaling will benefit from improving encoding efficiency, e.g. by using quantum low-density-parity-check (qLDPC) codes [54, 55], utilizing erasure conversion [13, 33, 56] or noise bias [35], and optimizing the choice of (possibly multiple) atomic species [11, 14], as well as advanced optical controls [34]. Further advances could be enabled by connecting processors together in a modular fashion using photonic links or transport [10, 57], or more power-efficient trapping schemes such as optical lattices [58]. Although we do not expect clock speed to limit medium-scale logical systems, approaches to speed up processing in hardware [59] or with nonlocal connectivity [60] should also be explored. We expect that such experiments with early-generation logical devices will enable experimental and theoretical advances that dramatically reduce anticipated costs of large-scale error-corrected systems, accelerating development of practical applications of quantum computers.

**中文:** 我们的观测为探索大规模逻辑量子比特器件打开了大门。一个关键的未来里程碑，是在逻辑量子算法执行期间实施反复纠错 [6]，从而大幅增加其可达到的电路深度。利用本文展示的工具，将稳定子测量（图 2）与电路中途读出（图 4）结合并反复执行，即可直接实现这种重复纠错。通过提高激光功率并优化控制方法，分区架构和逻辑层面控制应能使我们的技术容易扩展到超过 10000 个物理量子比特；同时，将双量子比特门错误降至 0.1% [8]，可提高 QEC 效率。深电路计算还需要从储备源持续补充装载原子 [11, 15]。进一步扩展将受益于提高编码效率，例如采用量子低密度奇偶校验（qLDPC）码 [54, 55]，利用擦除转换 [13, 33, 56] 或噪声偏置 [35]，优化原子种类的选择（可能使用多种原子）[11, 14]，以及采用先进光学控制 [34]。利用光子链路或搬运 [10, 57] 将处理器模块化连接，或采用光晶格 [58] 等功率效率更高的囚禁方案，也可能带来进一步进展。尽管我们预计时钟速度不会限制中等规模逻辑系统，仍应探索通过硬件 [59] 或非局域连接 [60] 加快处理的途径。我们预计，对这类早期逻辑器件的实验将推动实验和理论进展，大幅降低预期的大规模纠错系统成本，加速量子计算机实用应用的发展。

**解读（非原文）:** 超过 10000 个物理量子比特、0.1% 双比特门错误和连续补充装载均属于路线图，不是本文已完成的指标。反复纠错被明确列为未来里程碑，说明现有结果主要证明了必要构件和特定任务中的编码收益。


---


<a id="sec-10"></a>

## 参考文献 / References


<a id="R001"></a>

**Source:** p.9 R001 · [核对 PDF](original.pdf#page=9)

**Original:** [1] Preskill, J. Quantum Computing in the NISQ era and beyond. Quantum 2, 79 (2018).

**中文:** [1] NISQ 时代及其后的量子计算。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R002"></a>

**Source:** p.9 R002 · [核对 PDF](original.pdf#page=9)

**Original:** [2] Shor, P. W. Fault-tolerant quantum computation. In Annual Symposium on Foundations of Computer Science - Proceedings, 56–65 (IEEE, 1996).

**中文:** [2] 容错量子计算。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R003"></a>

**Source:** p.9 R003 · [核对 PDF](original.pdf#page=9)

**Original:** [3] Steane, A. Multiple-particle interference and quantum error correction. Proceedings of the Royal Society of London. Series A: Mathematical, Physical and Engineering Sciences 452, 2551–2577 (1996).

**中文:** [3] 多粒子干涉与量子纠错。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R004"></a>

**Source:** p.9 R004 · [核对 PDF](original.pdf#page=9)

**Original:** [4] Dennis, E., Kitaev, A., Landahl, A. & Preskill, J. Topological quantum memory. Journal of Mathematical Physics 43, 4452–4505 (2002). arXiv:0110143 [quantph].

**中文:** [4] 拓扑量子存储器。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R005"></a>

**Source:** p.9 R005 · [核对 PDF](original.pdf#page=9)

**Original:** [5] Ryan-Anderson, C. et al. Implementing Fault-tolerant Entangling Gates on the Five-qubit Code and the Color Code (2022). arXiv:2208.01863.

**中文:** [5] 在五量子比特码和颜色码上实现容错纠缠门。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R006"></a>

**Source:** p.9 R006 · [核对 PDF](original.pdf#page=9)

**Original:** [6] Quantum, G. Suppressing quantum errors by scaling a surface code logical qubit. Nature 614, 676–681 (2023).

**中文:** [6] 通过扩大表面码逻辑量子比特来抑制量子错误。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R007"></a>

**Source:** p.9 R007 · [核对 PDF](original.pdf#page=9)

**Original:** [7] Bluvstein, D. et al. A quantum processor based on coherent transport of entangled atom arrays. Nature 604, 451–456 (2022).

**中文:** [7] 基于纠缠原子阵列相干输运的量子处理器。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R008"></a>

**Source:** p.9 R008 · [核对 PDF](original.pdf#page=9)

**Original:** [8] Evered, S. J. et al. High-fidelity parallel entangling gates on a neutral-atom quantum computer. Nature 622, 268–272 (2023).

**中文:** [8] 中性原子量子计算机上的高保真并行纠缠门。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R009"></a>

**Source:** p.9 R009 · [核对 PDF](original.pdf#page=9)

**Original:** [9] Beugnon, J. et al. Two-dimensional transport and transfer of a single atomic qubit in optical tweezers. Nature Physics 3, 696–699 (2007).

**中文:** [9] 光镊中单个原子量子比特的二维输运与转移。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R010"></a>

**Source:** p.9 R010 · [核对 PDF](original.pdf#page=9)

**Original:** [10] Deist, E. et al. Mid-Circuit Cavity Measurement in a Neutral Atom Array. Physical Review Letters 129, 203602 (2022).

**中文:** [10] 中性原子阵列中的电路中途腔测量。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R011"></a>

**Source:** p.9 R011 · [核对 PDF](original.pdf#page=9)

**Original:** [11] Singh, K. et al. Mid-circuit correction of correlated phase errors using an array of spectator qubits. Science 380, 1265–1269 (2023).

**中文:** [11] 使用旁观量子比特阵列在电路中途校正关联相位错误。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R012"></a>

**Source:** p.9 R012 · [核对 PDF](original.pdf#page=9)

**Original:** [12] Graham, T. M. et al. Mid-circuit measurements on a neutral atom quantum processor (2023). arXiv:2303.10051v2.

**中文:** [12] 中性原子量子处理器上的电路中途测量。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R013"></a>

**Source:** p.9 R013 · [核对 PDF](original.pdf#page=9)

**Original:** [13] Ma, S. et al. High-fidelity gates and mid-circuit erasure conversion in an atomic qubit. Nature 622, 279–284 (2023).

**中文:** [13] 原子量子比特中的高保真门与电路中途擦除转换。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R014"></a>

**Source:** p.9 R014 · [核对 PDF](original.pdf#page=9)

**Original:** [14] Lis, J. W. et al. Mid-circuit operations using the omg-architecture in neutral atom arrays (2023). arXiv:2305.19266.

**中文:** [14] 利用中性原子阵列 omg 架构的电路中途操作。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R015"></a>

**Source:** p.9 R015 · [核对 PDF](original.pdf#page=9)

**Original:** [15] Norcia, M. A. et al. Mid-circuit qubit measurement and rearrangement in a 171 Yb atomic array (2023). arXiv:2305.19119v3.

**中文:** [15] 171Yb 原子阵列中的电路中途量子比特测量与重排。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R016"></a>

**Source:** p.9 R016 · [核对 PDF](original.pdf#page=9)

**Original:** [16] Campbell, E. T. The smallest interesting colour code (2016). URL https://earltcampbell.com/2016/09/ 26/the-smallest-interesting-colour-code/.

**中文:** [16] 最小的有趣颜色码。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R017"></a>

**Source:** p.9 R017 · [核对 PDF](original.pdf#page=9)

**Original:** [17] Vasmer, M. & Kubica, A. Morphing Quantum Codes. Physical Review Applied 10, 030319 (2022).

**中文:** [17] 量子码形变。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R018"></a>

**Source:** p.9 R018 · [核对 PDF](original.pdf#page=9)

**Original:** [18] Arute, F. et al. Quantum supremacy using a programmable superconducting processor. Nature 574, 505–510 (2019).

**中文:** [18] 使用可编程超导处理器实现量子优越性。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R019"></a>

**Source:** p.9 R019 · [核对 PDF](original.pdf#page=9)

**Original:** [19] Kuriyattil, S., Hashizume, T., Bentsen, G. & Daley, A. J. Onset of Scrambling as a Dynamical Transition in Tunable-Range Quantum Circuits. PRX Quantum 4, 030325 (2023).

**中文:** [19] 可调作用范围量子电路中作为动力学相变的扰乱起始。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R020"></a>

**Source:** p.9 R020 · [核对 PDF](original.pdf#page=9)

**Original:** [20] Bremner, M. J., Montanaro, A. & Shepherd, D. J. Average-Case Complexity Versus Approximate Simulation of Commuting Quantum Computations. Physical Review Letters 117, 080501 (2016).

**中文:** [20] 对易量子计算的平均情形复杂性与近似模拟。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R021"></a>

**Source:** p.9 R021 · [核对 PDF](original.pdf#page=9)

**Original:** [21] Daley, A. J., Pichler, H., Schachenmayer, J. & Zoller, P. Measuring Entanglement Growth in Quench Dynamics of Bosons in an Optical Lattice. Physical Review Letters 109, 020505 (2012).

**中文:** [21] 测量光晶格中玻色子淬火动力学的纠缠增长。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R022"></a>

**Source:** p.9 R022 · [核对 PDF](original.pdf#page=9)

**Original:** [22] Huang, H. Y. et al. Quantum advantage in learning from experiments. Science 376, 1182–1186 (2022). arXiv:2112.00778.

**中文:** [22] 从实验中学习的量子优势。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R023"></a>

**Source:** p.9 R023 · [核对 PDF](original.pdf#page=9)

**Original:** [23] Gidney, C. & Eker˚a, M. How to factor 2048 bit RSA integers in 8 hours using 20 million noisy qubits. Quantum 5, 433 (2021).

**中文:** [23] 用两千万个有噪声量子比特在八小时内分解 2048 位 RSA 整数。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R024"></a>

**Source:** p.9 R024 · [核对 PDF](original.pdf#page=9)

**Original:** [24] Fowler, A. G., Mariantoni, M., Martinis, J. M. & Cleland, A. N. Surface codes: Towards practical large-scale quantum computation. Physical Review A 86, 032324 (2012).

**中文:** [24] 表面码：迈向实用的大规模量子计算。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R025"></a>

**Source:** p.9 R025 · [核对 PDF](original.pdf#page=9)

**Original:** [25] Self, C. N., Benedetti, M. & Amaro, D. Protecting Expressive Circuits with a Quantum Error Detection Code (2022). arXiv:2211.06703v1.

**中文:** [25] 使用量子错误检测码保护具有表达能力的电路。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R026"></a>

**Source:** p.9 R026 · [核对 PDF](original.pdf#page=9)

**Original:** [26] Honciuc Menendez, D., Ray, A. & Vasmer, M. Implementing fault-tolerant non-Clifford gates using the [[8,3,2]] color code arXiv:2309.08663v1.

**中文:** [26] 使用 [[8,3,2]] 颜色码实现容错非 Clifford 门。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R027"></a>

**Source:** p.9 R027 · [核对 PDF](original.pdf#page=9)

**Original:** [27] Wang, Y. et al. Fault-Tolerant One-Bit Addition with the Smallest Interesting Colour Code arXiv:2309.09893v1.

**中文:** [27] 使用最小有趣颜色码实现容错一位加法。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R028"></a>

**Source:** p.9 R028 · [核对 PDF](original.pdf#page=9)

**Original:** [28] Andersen, T. I. et al. Non-Abelian braiding of graph vertices in a superconducting processor. Nature 618, 264–269 (2023).

**中文:** [28] 超导处理器中图顶点的非阿贝尔编织。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R029"></a>

**Source:** p.9 R029 · [核对 PDF](original.pdf#page=9)

**Original:** [29] Patterson, D. A. & Hennessy, J. L. Computer Organization and Design: The Hardware Software Interface - RISC-V Edition (2018).

**中文:** [29] 计算机组成与设计：硬件/软件接口，RISC-V 版。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R030"></a>

**Source:** p.9 R030 · [核对 PDF](original.pdf#page=9)

**Original:** [30] Ebadi, S. et al. Quantum phases of matter on a 256- atom programmable quantum simulator. Nature 595, 227–232 (2021).

**中文:** [30] 256 原子可编程量子模拟器上的物质量子相。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R031"></a>

**Source:** p.9 R031 · [核对 PDF](original.pdf#page=9)

**Original:** [31] Scholl, P. et al. Quantum simulation of 2D antiferromagnets with hundreds of Rydberg atoms. Nature 595, 233–238 (2021).

**中文:** [31] 使用数百个里德伯原子模拟二维反铁磁体。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R032"></a>

**Source:** p.9 R032 · [核对 PDF](original.pdf#page=9)

**Original:** [32] Jaksch, D. et al. Fast quantum gates for neutral atoms. Physical Review Letters 85, 2208–2211 (2000).

**中文:** [32] 中性原子的快速量子门。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R033"></a>

**Source:** p.9 R033 · [核对 PDF](original.pdf#page=9)

**Original:** [33] Scholl, P. et al. Erasure conversion in a high-fidelity Rydberg quantum simulator. Nature 622, 273–278 (2023).

**中文:** [33] 高保真里德伯量子模拟器中的擦除转换。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R034"></a>

**Source:** p.9 R034 · [核对 PDF](original.pdf#page=9)

**Original:** [34] Graham, T. M. et al. Multi-qubit entanglement and algorithms on a neutral-atom quantum computer. Nature 604, 457–462 (2022).

**中文:** [34] 中性原子量子计算机上的多量子比特纠缠与算法。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R035"></a>

**Source:** p.9 R035 · [核对 PDF](original.pdf#page=9)

**Original:** [35] Cong, I. et al. Hardware-Efficient, Fault-Tolerant Quantum Computation with Rydberg Atoms. Physical Review X 12, 021049 (2022). arXiv:2105.13501.

**中文:** [35] 基于里德伯原子的硬件高效容错量子计算。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R036"></a>

**Source:** p.9 R036 · [核对 PDF](original.pdf#page=9)

**Original:** [36] Beverland, M. E., Kubica, A. & Svore, K. M. Cost of Universality: A Comparative Study of the Overhead of State Distillation and Code Switching with Color Codes. PRX Quantum 2, 020341 (2021).

**中文:** [36] 通用性的代价：颜色码态蒸馏与码切换开销的比较研究。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R037"></a>

**Source:** p.9 R037 · [核对 PDF](original.pdf#page=9)

**Original:** [37] Bomb´ın, H. Gauge color codes: optimal transversal gates and gauge fixing in topological stabilizer codes. New Journal of Physics 17, 083002 (2015).

**中文:** [37] 规范颜色码：拓扑稳定子码中的最优横向门与规范固定。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R038"></a>

**Source:** p.9 R038 · [核对 PDF](original.pdf#page=9)

**Original:** [38] Goto, H. Minimizing resource overheads for faulttolerant preparation of encoded states of the Steane code. Scientific Reports 6, 19578 (2016).

**中文:** [38] 最小化 Steane 码编码态容错制备的资源开销。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R039"></a>

**Source:** p.9 R039 · [核对 PDF](original.pdf#page=9)

**Original:** [39] Flammia, S. T. & Liu, Y. K. Direct fidelity estimation from few Pauli measurements. Physical Review Letters 106, 230501 (2011).

**中文:** [39] 使用少量 Pauli 测量直接估计保真度。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R040"></a>

**Source:** p.9 R040 · [核对 PDF](original.pdf#page=9)

**Original:** [40] Egan, L. et al. Fault-tolerant control of an errorcorrected qubit. Nature 598, 281–286 (2021).

**中文:** [40] 对纠错量子比特的容错控制。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R041"></a>

**Source:** p.9,10 R041 · [核对 PDF](original.pdf#page=9)

**Original:** [41] Postler, L. et al. Demonstration of fault-tolerant uni- versal quantum gate operations. Nature 605, 675–680 (2022).

**中文:** [41] 容错通用量子门操作的演示。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R042"></a>

**Source:** p.10 R042 · [核对 PDF](original.pdf#page=10)

**Original:** [42] Eastin, B. & Knill, E. Restrictions on transversal encoded quantum gate sets. Physical Review Letters 102, 110502 (2009).

**中文:** [42] 横向编码量子门集合的限制。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R043"></a>

**Source:** p.10 R043 · [核对 PDF](original.pdf#page=10)

**Original:** [43] Brown, B. J. A fault-tolerant non-clifford gate for the surface code in two dimensions. Science Advances 6 (2020).

**中文:** [43] 二维表面码的容错非 Clifford 门。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R044"></a>

**Source:** p.10 R044 · [核对 PDF](original.pdf#page=10)

**Original:** [44] Aaronson, S. & Gottesman, D. Improved simulation of stabilizer circuits. Physical Review A 70, 052328 (2004).

**中文:** [44] 稳定子电路的改进模拟。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R045"></a>

**Source:** p.10 R045 · [核对 PDF](original.pdf#page=10)

**Original:** [45] Mezher, R., Ghalbouni, J., Dgheim, J. & Markham, D. Fault-tolerant quantum speedup from constant depth quantum circuits. Physical Review Research 2, 033444 (2020). arXiv:2005.11539.

**中文:** [45] 恒定深度量子电路的容错量子加速。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R046"></a>

**Source:** p.10 R046 · [核对 PDF](original.pdf#page=10)

**Original:** [46] Paletta, L., Leverrier, A., Sarlette, A., Mirrahimi, M. & Vuillot, C. Robust sparse IQP sampling in constant depth (2023). arXiv:2307.10729v1.

**中文:** [46] 恒定深度下稳健的稀疏 IQP 采样。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R047"></a>

**Source:** p.10 R047 · [核对 PDF](original.pdf#page=10)

**Original:** [47] Wu, Y. et al. Strong Quantum Computational Advantage Using a Superconducting Quantum Processor. Physical Review Letters 127, 180501 (2021).

**中文:** [47] 使用超导量子处理器实现强量子计算优势。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R048"></a>

**Source:** p.10 R048 · [核对 PDF](original.pdf#page=10)

**Original:** [48] Bravyi, S., Englbrecht, M., K¨onig, R. & Peard, N. Correcting coherent errors with surface codes. npj Quantum Information 4, 55 (2018).

**中文:** [48] 使用表面码校正相干错误。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R049"></a>

**Source:** p.10 R049 · [核对 PDF](original.pdf#page=10)

**Original:** [49] Bravyi, S. et al. Simulation of quantum circuits by lowrank stabilizer decompositions. Quantum 3, 181 (2019).

**中文:** [49] 通过低秩稳定子分解模拟量子电路。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R050"></a>

**Source:** p.10 R050 · [核对 PDF](original.pdf#page=10)

**Original:** [50] Sekino, Y. & Susskind, L. Fast scramblers. Journal of High Energy Physics 2008 (2008).

**中文:** [50] 快速扰乱器。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R051"></a>

**Source:** p.10 R051 · [核对 PDF](original.pdf#page=10)

**Original:** [51] Hangleiter, D. & Gullans, M. J. Bell sampling from quantum circuits (2023). arXiv:2306.00083v2.

**中文:** [51] 量子电路的 Bell 采样。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R052"></a>

**Source:** p.10 R052 · [核对 PDF](original.pdf#page=10)

**Original:** [52] Haug, T. & Kim, M. S. Scalable Measures of Magic Resource for Quantum Computers. PRX Quantum 4, 010301 (2023).

**中文:** [52] 量子计算机魔性资源的可扩展度量。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R053"></a>

**Source:** p.10 R053 · [核对 PDF](original.pdf#page=10)

**Original:** [53] Kim, Y. et al. Evidence for the utility of quantum computing before fault tolerance. Nature 618, 500–505 (2023).

**中文:** [53] 容错之前量子计算实用性的证据。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R054"></a>

**Source:** p.10 R054 · [核对 PDF](original.pdf#page=10)

**Original:** [54] Bravyi, S. et al. High-threshold and low-overhead faulttolerant quantum memory (2023). arXiv:2308.07915v1.

**中文:** [54] 高阈值、低开销的容错量子存储器。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R055"></a>

**Source:** p.10 R055 · [核对 PDF](original.pdf#page=10)

**Original:** [55] Xu, Q. et al. Constant-Overhead Fault-Tolerant Quantum Computation with Reconfigurable Atom Arrays arXiv:2308.08648v1.

**中文:** [55] 基于可重构原子阵列的恒定开销容错量子计算。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R056"></a>

**Source:** p.10 R056 · [核对 PDF](original.pdf#page=10)

**Original:** [56] Wu, Y., Kolkowitz, S., Puri, S. & Thompson, J. D. Erasure conversion for fault-tolerant quantum computing in alkaline earth Rydberg atom arrays. Nature Communications 13, 1–7 (2022). arXiv:2201.03540.

**中文:** [56] 碱土金属里德伯原子阵列中用于容错量子计算的擦除转换。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R057"></a>

**Source:** p.10 R057 · [核对 PDF](original.pdf#page=10)

**Original:** [57] Dordevi´c, T. et al. Entanglement transport and a nanophotonic interface for atoms in optical tweezers. Science 373, 1511–1514 (2021).

**中文:** [57] 光镊中原子的纠缠输运与纳米光子接口。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R058"></a>

**Source:** p.10 R058 · [核对 PDF](original.pdf#page=10)

**Original:** [58] Tao, R., Ammenwerth, M., Gyger, F., Bloch, I. & Zeiher, J. High-fidelity detection of large-scale atom arrays in an optical lattice (2023). arXiv:2309.04717v2.

**中文:** [58] 光晶格中大规模原子阵列的高保真探测。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R059"></a>

**Source:** p.10 R059 · [核对 PDF](original.pdf#page=10)

**Original:** [59] Xu, W. et al. Fast Preparation and Detection of a Rydberg Qubit Using Atomic Ensembles. Physical Review Letters 127, 050501 (2021).

**中文:** [59] 利用原子系综快速制备和探测里德伯量子比特。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R060"></a>

**Source:** p.10 R060 · [核对 PDF](original.pdf#page=10)

**Original:** [60] Litinski, D. & Nickerson, N. Active volume: An architecture for efficient fault-tolerant quantum computers with limited non-local connections (2022). arXiv:2211.15465v1.

**中文:** [60] 活动体积：使用有限非局域连接的高效容错量子计算机架构。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R061"></a>

**Source:** p.10 R061 · [核对 PDF](original.pdf#page=10)

**Original:** [61] Barredo, D., De L´es´eleuc, S., Lienhard, V., Lahaye, T. & Browaeys, A. An atom-by-atom assembler of defectfree arbitrary two-dimensional atomic arrays. Science 354, 1021–1023 (2016).

**中文:** [61] 逐原子组装无缺陷任意二维原子阵列。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R062"></a>

**Source:** p.10 R062 · [核对 PDF](original.pdf#page=10)

**Original:** [62] Levine, H. et al. Dispersive optics for scalable Raman driving of hyperfine qubits. Physical Review A 105, 032618 (2022).

**中文:** [62] 用于可扩展超精细量子比特拉曼驱动的色散光学。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R063"></a>

**Source:** p.10 R063 · [核对 PDF](original.pdf#page=10)

**Original:** [63] Jandura, S. & Pupillo, G. Time-Optimal Two- And Three-Qubit Gates for Rydberg Atoms. Quantum 6, 712 (2022).

**中文:** [63] 里德伯原子的时间最优双量子比特与三量子比特门。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R064"></a>

**Source:** p.10 R064 · [核对 PDF](original.pdf#page=10)

**Original:** [64] Levine, H. et al. Parallel Implementation of HighFidelity Multiqubit Gates with Neutral Atoms. Physical Review Letters 123, 170503 (2019).

**中文:** [64] 使用中性原子并行实现高保真多量子比特门。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R065"></a>

**Source:** p.10 R065 · [核对 PDF](original.pdf#page=10)

**Original:** [65] Tan, D. B., Bluvstein, D., Lukin, M. D. & Cong, J. Compiling Quantum Circuits for Dynamically Field-Programmable Neutral Atoms Array Processors arXiv:2306.03487v3.

**中文:** [65] 为动态现场可编程中性原子阵列处理器编译量子电路。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R066"></a>

**Source:** p.10 R066 · [核对 PDF](original.pdf#page=10)

**Original:** [66] Wimperis, S. Broadband, Narrowband, and Passband Composite Pulses for Use in Advanced NMR Experiments. Journal of Magnetic Resonance, Series A 109, 221–231 (1994).

**中文:** [66] 用于先进核磁共振实验的宽带、窄带与通带复合脉冲。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R067"></a>

**Source:** p.10 R067 · [核对 PDF](original.pdf#page=10)

**Original:** [67] Cummins, H. K., Llewellyn, G. & Jones, J. A. Tackling systematic errors in quantum logic gates with composite rotations. Physical Review A 67, 042308 (2003).

**中文:** [67] 使用复合旋转处理量子逻辑门中的系统误差。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R068"></a>

**Source:** p.10 R068 · [核对 PDF](original.pdf#page=10)

**Original:** [68] Barnes, K. et al. Assembly and coherent control of a register of nuclear spin qubits. Nature Communications 13, 2779 (2022).

**中文:** [68] 核自旋量子比特寄存器的组装与相干控制。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R069"></a>

**Source:** p.10 R069 · [核对 PDF](original.pdf#page=10)

**Original:** [69] Le Kien, F., Schneeweiss, P. & Rauschenbeutel, A. Dynamical polarizability of atoms in arbitrary light fields: General theory and application to cesium. European Physical Journal D 67, 92 (2013).

**中文:** [69] 任意光场中原子的动力学极化率：一般理论及其对铯的应用。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R070"></a>

**Source:** p.10 R070 · [核对 PDF](original.pdf#page=10)

**Original:** [70] Hutzler, N. R., Liu, L. R., Yu, Y. & Ni, K. K. Eliminating light shifts for single atom trapping. New Journal of Physics 19, 023007 (2017).

**中文:** [70] 消除单原子俘获中的光移。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R071"></a>

**Source:** p.10 R071 · [核对 PDF](original.pdf#page=10)

**Original:** [71] Shea, M. E., Baker, P. M., Joseph, J. A., Kim, J. & Gauthier, D. J. Submillisecond, nondestructive, timeresolved quantum-state readout of a single, trapped neutral atom. Physical Review A 102, 053101 (2020).

**中文:** [71] 单个俘获中性原子的亚毫秒、非破坏、时间分辨量子态读出。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R072"></a>

**Source:** p.10 R072 · [核对 PDF](original.pdf#page=10)

**Original:** [72] Gidney, C. Stim: a fast stabilizer circuit simulator. Quantum 5, 497 (2021).

**中文:** [72] Stim：快速稳定子电路模拟器。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R073"></a>

**Source:** p.10 R073 · [核对 PDF](original.pdf#page=10)

**Original:** [73] Higgott, O., Bohdanowicz, T. C., Kubica, A., Flammia, S. T. & Campbell, E. T. Improved Decoding of Circuit Noise and Fragile Boundaries of Tailored Surface Codes. Physical Review X 13, 031007 (2023).

**中文:** [73] 改进电路噪声解码与定制表面码的脆弱边界。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R074"></a>

**Source:** p.10 R074 · [核对 PDF](original.pdf#page=10)

**Original:** [74] Gottesman, D. Opportunities and Challenges in Fault-Tolerant Quantum Computation (2022). arXiv:2210.15844.

**中文:** [74] 容错量子计算中的机遇与挑战。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R075"></a>

**Source:** p.10 R075 · [核对 PDF](original.pdf#page=10)

**Original:** [75] Delfosse, N. & Paetznick, A. Spacetime codes of Clifford circuits (2023). arXiv:2304.05943v2.

**中文:** [75] Clifford 电路的时空码。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R076"></a>

**Source:** p.10 R076 · [核对 PDF](original.pdf#page=10)

**Original:** [76] Steane, A. M. Active stabilization, quantum computation, and quantum state synthesis. Physical Review Letters 78, 2252 (1997).

**中文:** [76] 主动稳定、量子计算与量子态合成。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R077"></a>

**Source:** p.10 R077 · [核对 PDF](original.pdf#page=10)

**Original:** [77] McEwen, M., Bacon, D. & Gidney, C. Relaxing Hardware Requirements for Surface Code Circuits using Time-dynamics (2023). arXiv:2302.02192.

**中文:** [77] 利用时间动力学放宽表面码电路的硬件要求。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R078"></a>

**Source:** p.10 R078 · [核对 PDF](original.pdf#page=10)

**Original:** [78] Gurobi Optimization, L. Gurobi Optimizer Reference Manual (2023).

**中文:** [78] Gurobi 优化器参考手册。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R079"></a>

**Source:** p.10 R079 · [核对 PDF](original.pdf#page=10)

**Original:** [79] Landahl, A. J., Anderson, J. T. & Rice, P. R. Faulttolerant quantum computing with color codes (2011). arXiv:1108.5738v1.

**中文:** [79] 使用颜色码进行容错量子计算。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R080"></a>

**Source:** p.10 R080 · [核对 PDF](original.pdf#page=10)

**Original:** [80] Cain, M. et al. Correlated decoding of logical qubit algorithms with transversal gates, in preparation (2023).

**中文:** [80] 具有横向门的逻辑量子算法的关联解码（原文列为准备中）。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R081"></a>

**Source:** p.10 R081 · [核对 PDF](original.pdf#page=10)

**Original:** [81] Monz, T. et al. 14-qubit entanglement: Creation and coherence. Physical Review Letters 106, 130506 (2011).

**中文:** [81] 14 量子比特纠缠：创建与相干性。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R082"></a>

**Source:** p.10 R082 · [核对 PDF](original.pdf#page=10)

**Original:** [82] Gottesman, D. Stabilizer Codes and Quantum Error Correction (1997).

**中文:** [82] 稳定子码与量子纠错。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R083"></a>

**Source:** p.10 R083 · [核对 PDF](original.pdf#page=10)

**Original:** [83] Knill, E. Quantum computing with realistically noisy devices. Nature 434, 39–44 (2005).

**中文:** [83] 使用真实有噪声器件进行量子计算。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R084"></a>

**Source:** p.10 R084 · [核对 PDF](original.pdf#page=10)

**Original:** [84] Shor, P. W. Scheme for reducing decoherence in quantum computer memory. Physical Review A 52, R2493 (1995).

**中文:** [84] 降低量子计算机存储器退相干的方案。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R085"></a>

**Source:** p.11 R085 · [核对 PDF](original.pdf#page=11)

**Original:** [85] Krinner, S. et al. Realizing repeated quantum error correction in a distance-three surface code. Nature 605, 669–674 (2022).

**中文:** [85] 在码距三表面码中实现重复量子纠错。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R086"></a>

**Source:** p.11 R086 · [核对 PDF](original.pdf#page=11)

**Original:** [86] Horsman, C., Fowler, A. G., Devitt, S. & Meter, R. V. Surface code quantum computing by lattice surgery. New Journal of Physics 14, 123011 (2012).

**中文:** [86] 通过晶格手术实现表面码量子计算。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R087"></a>

**Source:** p.11 R087 · [核对 PDF](original.pdf#page=11)

**Original:** [87] T´oth, G. & G¨uhne, O. Entanglement detection in the stabilizer formalism. Physical Review A 72, 022340 (2005).

**中文:** [87] 稳定子形式下的纠缠检测。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R088"></a>

**Source:** p.11 R088 · [核对 PDF](original.pdf#page=11)

**Original:** [88] Kubica, A., Yoshida, B. & Pastawski, F. Unfolding the color code. New Journal of Physics 17, 083026 (2015).

**中文:** [88] 展开颜色码。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R089"></a>

**Source:** p.11 R089 · [核对 PDF](original.pdf#page=11)

**Original:** [89] Chamberland, C., Kubica, A., Yoder, T. J. & Zhu, G. Triangular color codes on trivalent graphs with flag qubits. New Journal of Physics 22, 023019 (2020).

**中文:** [89] 带标志量子比特的三价图三角颜色码。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R090"></a>

**Source:** p.11 R090 · [核对 PDF](original.pdf#page=11)

**Original:** [90] Kubica, A. & Beverland, M. E. Universal transversal gates with color codes: A simplified approach. Physical Review A 91, 032330 (2015).

**中文:** [90] 颜色码的通用横向门：一种简化方法。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R091"></a>

**Source:** p.11 R091 · [核对 PDF](original.pdf#page=11)

**Original:** [91] Mi, X. et al. Information scrambling in quantum circuits. Science 374, 1479–1483 (2021).

**中文:** [91] 量子电路中的信息扰乱。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R092"></a>

**Source:** p.11 R092 · [核对 PDF](original.pdf#page=11)

**Original:** [92] Linke, N. M. et al. Fault-tolerant quantum error detection. Science Advances 3 (2017).

**中文:** [92] 容错量子错误检测。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R093"></a>

**Source:** p.11 R093 · [核对 PDF](original.pdf#page=11)

**Original:** [93] Hashizume, T., Bentsen, G. S., Weber, S. & Daley, A. J. Deterministic Fast Scrambling with Neutral Atom Arrays. Physical Review Letters 126, 200603 (2021).

**中文:** [93] 使用中性原子阵列实现确定性快速扰乱。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R094"></a>

**Source:** p.11 R094 · [核对 PDF](original.pdf#page=11)

**Original:** [94] Jia, Y. & Verbaarschot, J. J. Chaos on the hypercube. Journal of High Energy Physics 2020, 1–46 (2020).

**中文:** [94] 超立方体上的混沌。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R095"></a>

**Source:** p.11 R095 · [核对 PDF](original.pdf#page=11)

**Original:** [95] Bremner, M. J., Jozsa, R. & Shepherd, D. J. Classical simulation of commuting quantum computations implies collapse of the polynomial hierarchy. In Proceedings of the Royal Society A: Mathematical, Physical and Engineering Sciences, vol. 467 (2011).

**中文:** [95] 对易量子计算的经典模拟蕴含多项式层级坍缩。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R096"></a>

**Source:** p.11 R096 · [核对 PDF](original.pdf#page=11)

**Original:** [96] Hangleiter, D., Bermejo-Vega, J., Schwarz, M. & Eisert, J. Anticoncentration theorems for schemes showing a quantum speedup. Quantum 2, 65 (2018).

**中文:** [96] 具有量子加速方案的反集中定理。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R097"></a>

**Source:** p.11 R097 · [核对 PDF](original.pdf#page=11)

**Original:** [97] Bouland, A., Fefferman, B., Nirkhe, C. & Vazirani, U. On the complexity and verification of quantum random circuit sampling. Nature Physics 15, 159–163 (2019).

**中文:** [97] 量子随机电路采样的复杂性与验证。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R098"></a>

**Source:** p.11 R098 · [核对 PDF](original.pdf#page=11)

**Original:** [98] Bremner, M. J., Montanaro, A. & Shepherd, D. J. Achieving quantum supremacy with sparse and noisy commuting quantum computations. Quantum 1, 8 (2017).

**中文:** [98] 使用稀疏有噪声对易量子计算实现量子优越性。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R099"></a>

**Source:** p.11 R099 · [核对 PDF](original.pdf#page=11)

**Original:** [99] Kalinowski, M. et al. Quantum Advantage of Logical Qubits in Random Transversal Circuit Sampling, in preparation (2023).

**中文:** [99] 随机横向电路采样中逻辑量子比特的量子优势（原文列为准备中）。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R100"></a>

**Source:** p.11 R100 · [核对 PDF](original.pdf#page=11)

**Original:** [100] Gao, X. et al. Limitations of Linear Cross-Entropy as a Measure for Quantum Advantage arXiv:2112.01657v1.

**中文:** [100] 线性交叉熵作为量子优势度量的局限性。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R101"></a>

**Source:** p.11 R101 · [核对 PDF](original.pdf#page=11)

**Original:** [101] Morvan, A. et al. Phase transition in Random Circuit Sampling (2023). arXiv:2304.11119.

**中文:** [101] 随机电路采样中的相变。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R102"></a>

**Source:** p.11 R102 · [核对 PDF](original.pdf#page=11)

**Original:** [102] Ware, B. et al. A sharp phase transition in linear crossentropy benchmarking arXiv:2305.04954v1.

**中文:** [102] 线性交叉熵基准测试中的尖锐相变。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R103"></a>

**Source:** p.11 R103 · [核对 PDF](original.pdf#page=11)

**Original:** [103] Shepherd, D. & Bremner, M. J. Temporally unstructured quantum computation. Proceedings of the Royal Society A: Mathematical, Physical and Engineering Sciences 465 (2009).

**中文:** [103] 时间上无结构的量子计算。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R104"></a>

**Source:** p.11 R104 · [核对 PDF](original.pdf#page=11)

**Original:** [104] Pan, F. & Zhang, P. Simulation of Quantum Circuits Using the Big-Batch Tensor Network Method. Physical Review Letters 128, 030501 (2022).

**中文:** [104] 使用大批次张量网络方法模拟量子电路。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R105"></a>

**Source:** p.11 R105 · [核对 PDF](original.pdf#page=11)

**Original:** [105] Boixo, S. et al. Characterizing quantum supremacy in near-term devices. Nature Physics 14, 595–600 (2018).

**中文:** [105] 表征近期器件的量子优越性。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R106"></a>

**Source:** p.11 R106 · [核对 PDF](original.pdf#page=11)

**Original:** [106] Zhong, H.-S. et al. Quantum computational advantage using photons. Science 370, 1460–1463 (2020).

**中文:** [106] 使用光子实现量子计算优势。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R107"></a>

**Source:** p.11 R107 · [核对 PDF](original.pdf#page=11)

**Original:** [107] Madsen, L. S. et al. Quantum computational advantage with a programmable photonic processor. Nature 606, 75–81 (2022).

**中文:** [107] 使用可编程光量子处理器实现量子计算优势。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R108"></a>

**Source:** p.11 R108 · [核对 PDF](original.pdf#page=11)

**Original:** [108] Iverson, J. K. & Preskill, J. Coherence in logical quantum channels. New Journal of Physics 22, 073066 (2020).

**中文:** [108] 逻辑量子通道中的相干性。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R109"></a>

**Source:** p.11 R109 · [核对 PDF](original.pdf#page=11)

**Original:** [109] Iyer, P. & Poulin, D. A Small Quantum Computer is Needed to Optimize Fault-Tolerant Protocols. Quantum Science and Technology 3, 030504 (2017).

**中文:** [109] 优化容错协议需要一台小型量子计算机。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R110"></a>

**Source:** p.11 R110 · [核对 PDF](original.pdf#page=11)

**Original:** [110] Kaufman, A. M. et al. Quantum thermalization through entanglement in an isolated many-body system. Science 353, 794–800 (2016).

**中文:** [110] 孤立多体系统中通过纠缠实现量子热化。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="R111"></a>

**Source:** p.11 R111 · [核对 PDF](original.pdf#page=11)

**Original:** [111] Brydges, T. et al. Probing R´enyi entanglement entropy via randomized measurements. Science 364, 260–263 (2019).

**中文:** [111] 通过随机测量探测 Rényi 纠缠熵。作者、期刊、卷页及版本信息见左栏原始著录。


---


<a id="sec-11"></a>

## 方法 / METHODS


<a id="S038"></a>

**Source:** p.12 S038 · [核对 PDF](original.pdf#page=12)

**Original:** METHODS

**中文:** 方法

**解读（非原文）:** 本节给出实验控制、解码、测量和编码实现的具体方法。


---


<a id="sec-12"></a>

## 系统概述 / System overview


<a id="S039"></a>

**Source:** p.12 S039 · [核对 PDF](original.pdf#page=12)

**Original:** System overview

**中文:** 系统概述

**解读（非原文）:** 系统分为存储、纠缠和读出区域；后文给出各区域的控制约束。


---


<a id="S040"></a>

**Source:** p.12 S040 · [核对 PDF](original.pdf#page=12)

**Original:** Our experimental apparatus (ED Fig. 1a) is described previously in Refs. [7, 8, 30]. To carry out the present experiments, several key upgrades have been made enabling programmable quantum circuits on both physical and logical qubits. A cloud containing millions of cold ⁸⁷Rb atoms is loaded in a magneto-optical trap inside of a glass vacuum cell, which are then loaded stochastically into programmable, static arrangements of 852-nm traps generated with a spatial light modulator (SLM), and then rearranged with a set of 850-nm moving traps generated by a pair of crossed acousto-optic deflectors (AODs, DTSX-400, AA Opto-Electronic) to realize defect-free arrays [30, 31, 61]. Atoms are imaged with a 0.65-NA objective (Special Optics) onto a CMOS camera (Hamamatsu ORCA-Quest C15550-20UP), chosen for fast electronic readout times. The qubit state is encoded in m_F = 0 hyperfine clock states in the ⁸⁷Rb ground-state manifold, with T_2 > 1s [7], and fast, high-fidelity single-qubit control is executed by two-photon Raman excitation [7, 62] (ED Fig. 1b). A global Raman path illuminating the entire array is used for global rotations (Rabi frequency ∼1 MHz, resulting in ∼ 1 µs rotations with composite pulse techniques [7]) as well as for dynamical decoupling throughout the entire circuit (typically 1 global π pulse per movement). Fully programmable local single-qubit rotations are realized with the same Raman light but redirected through a local path which is focused onto targeted atoms by an additional set of 2D AODs. Entangling gates (270-ns duration) between clock qubits are performed with fast two-photon excitation using 420-nm and 1013-nm Rydberg beams to n=53 Rydberg states, utilizing a time-optimal two-qubit gate pulse [63] detailed in Ref. [8]. During the computation, atoms are rearranged with the AOD traps to enable arbitrary connectivity [7]. Mid-circuit readout is carried out by illuminating from the side with a locally focused 780-nm imaging beam, with scattered photons collected on the CMOS and processed real-time by a field-programmable gate array, FPGA (Xilinx ZCU102), with feedforward control signal outputs.

**中文:** 我们的实验装置（扩展数据图1a）已在文献[7, 8, 30]中介绍。为开展本研究的实验，我们进行了几项关键升级，从而能够对物理量子比特和逻辑量子比特执行可编程量子电路。首先在玻璃真空腔内的磁光阱中装载一个包含数百万个冷⁸⁷Rb原子的原子云；随后将原子随机装载进由空间光调制器（SLM）生成的、位置可编程但静态的852 nm光阱阵列中，再利用一对交叉声光偏转器（AOD，DTSX-400，AA Opto-Electronic）生成的一组850 nm移动光阱重新排列原子，实现无缺陷阵列[30, 31, 61]。通过数值孔径为0.65的物镜（Special Optics），将原子成像到CMOS相机（Hamamatsu ORCA-Quest C15550-20UP）上；选择该相机是因为其电子读出速度快。量子比特编码在⁸⁷Rb基态流形中m_F=0的超精细时钟态上，相干时间T₂>1 s[7]，并利用双光子拉曼激发实现快速、高保真度的单量子比特控制[7, 62]（扩展数据图1b）。照亮整个阵列的全局拉曼光路用于全局旋转（拉比频率约1 MHz，结合复合脉冲技术可实现约1 μs的旋转[7]），也用于贯穿整个电路的动力学解耦（通常每次移动施加一个全局π脉冲）。使用同一束拉曼光，将其改道至局域光路，再由另一组二维AOD聚焦到目标原子，即可实现完全可编程的局域单量子比特旋转。利用420 nm和1013 nm里德伯光束，快速双光子激发至n=53的里德伯态，在时钟态量子比特间执行持续270 ns的纠缠门；该过程使用文献[8]详述的时间最优双量子比特门脉冲[63]。计算过程中，利用AOD光阱重新排列原子，实现任意连通性[7]。电路中途读出通过从侧面照射局域聚焦的780 nm成像光束完成；散射光子由CMOS相机收集，再由现场可编程门阵列FPGA（Xilinx ZCU102）实时处理，并输出前馈控制信号。

**解读（非原文）:** 移动原子提供连通性；270 ns是纠缠门脉冲时长，并非包含移动、转移和读出的完整逻辑操作周期。


---


<a id="F007"></a>

**Source:** p.24 F007 · [核对 PDF](original.pdf#page=24)

<a id="C007"></a>

**Placed near:** [S040](#S040)

![ed1](assets/ed1.png)

**Original:** Extended Data Fig. 1. Neutral atom quantum computer architecture. a, Experimental layout, featuring optical tools including static SLM and 2D moving AOD traps, global and local Raman single-qubit laser beams, 420-nm and 1013-nm Rydberg beams, and imaging system for both global and local imaging. b, Level structure for ⁸⁷Rb atoms, with the relevant atomic transitions employed in this work. c, Control infrastructure used for programming quantum circuits, featuring several arbitrary waveform generators (AWGs). In particular, the moving and Raman 2D AODs are each controlled by two waveforms (one for x axis and one for y axis). An additional AWG is used in first-in-first-out (FIFO) mode for rearrangement before the circuit begins, and then the moving AOD control is switched to the Moving AWG. See Ref. [30] for additional SLM and pre-circuit rearrangement details, Ref. [8] for additional Rydberg AWG details and Rydberg excitation details, Refs. [7, 62] for additional Raman laser and microwave control infrastructure details, and Ref. [7] for additional moving AWG details. All AWGs (other than rearrangement AWG) are synchronized to < 10 ns jitter. During Rydberg gates the traps are briefly pulsed off by a TTL. The FPGA processes images from the camera real-time and in this work sends control signals to the Raman 2D AOD for local single-qubit control. d, Example array layout featuring entangling, storage, and readout zones. Zones can be directly reprogrammed and repositioned for different applications, as well as specific tweezer site locations. Tweezer beams and local Raman control are projected from out-of-plane. The entire objective field-of-view is 400-µm diameter, and consequently we do not expect or observe substantial tweezer deformation near the edges of our processor. During two-qubit Rydberg gates, we place atoms ≲ 2 µm apart within a gate site, and gate sites are separated such that atoms in different gate sites are no closer than 10 µm during the gate. At our present n = 53 and two-photon Rabi frequency of 4.6 MHz, the blockade radius is roughly 4.3 µm, such that adjacent atoms are well-within blockade and distant atoms are well-outside blockade.

**中文:** 扩展数据图1｜中性原子量子计算机架构。a，实验布局，展示了静态 SLM 光阱及二维移动 AOD 光阱、全局与局域 Raman 单量子比特激光束、420 nm 和1013 nm Rydberg 光束，以及用于全局和局域成像的成像系统等光学工具。b，⁸⁷Rb 原子的能级结构，以及本工作使用的相关原子跃迁。c，用于编程量子电路的控制基础设施，包含多个任意波形发生器（AWG）。具体而言，移动二维 AOD 和 Raman 二维 AOD 各由两路波形控制（x轴和y轴各一路）。在电路开始前，额外一台 AWG 以先进先出（FIFO）模式进行重排，随后移动 AOD 的控制切换至移动 AWG。更多 SLM 与电路前重排细节见参考文献[30]；更多 Rydberg AWG 与 Rydberg 激发细节见参考文献[8]；更多 Raman 激光及微波控制基础设施细节见参考文献[7, 62]；更多移动 AWG 细节见参考文献[7]。所有 AWG（重排 AWG 除外）同步后的抖动小于10 ns。实施 Rydberg 门时，通过 TTL 短暂脉冲关闭光阱。FPGA 实时处理相机图像，并在本工作中向 Raman 二维 AOD 发送控制信号，实现局域单量子比特控制。d，具有纠缠区、存储区和读出区的阵列布局示例。各分区及特定光镊位点的位置均可针对不同应用直接重新编程和调整。光镊束与局域 Raman 控制光从图面外投射。整个物镜视场直径为400 μm，因此我们既不预期也未观测到处理器边缘附近存在显著光镊形变。实施双量子比特 Rydberg 门时，同一门位点内原子间距设为 ≲ 2 μm；门位点之间的间隔则保证不同位点的原子在门操作期间间距不小于10 μm。在目前 n = 53、双光子 Rabi 频率为4.6 MHz的条件下，阻塞半径约为4.3 μm，因此相邻原子处于阻塞区内，而远处原子充分位于阻塞区外。

**解读（非原文）:** 读图重点是分区架构及控制链路。门内原子间距小于阻塞半径，门位点间隔大于阻塞半径，以兼顾相互作用和串扰隔离。


---


<a id="S041"></a>

**Source:** p.12 S041 · [核对 PDF](original.pdf#page=12)

**Original:** The quantum circuits are programmed with a control infrastructure consisting of five arbitrary waveform generators (AWG) (Spectrum Instrumentation), as illustrated in ED 1c, synchronized to < 10-ns jitter. The 2-channel Rearrangement AWG is used for rearranging into defect-free arrangements [30] before the circuit, the 1 channel of the Rydberg AWG is used for entangling gate pulses, the 4 channels of the Raman AWG are used for IQ (in-phase and quadrature) control of a 6.8 GHz source [7, 62] (the global phase reference for all qubits) and pulse-shaping of the global and local Raman driving, the 2 channels of the Raman AOD AWG are used for displaying tones that create the programmable light grids for local single-qubit control, and the 2 channels of the Moving AOD AWG are used for controlling the positions of all atoms during the circuit. AODs are central to our methods of efficient control [61], where the two voltage waveforms (one for X-axis and one for Y-axis) control many physical or logical qubits in parallel: each row and column of the grid simply corresponds to a single frequency tone, and these tones are then superimposed in the waveform delivered to the AOD (amplified by Minicircuits ZHL-5W-1+). The phase relationship between tones is chosen to minimize interference.

**中文:** 量子电路由包含五台任意波形发生器（AWG，Spectrum Instrumentation）的控制基础设施编程，如扩展数据图1c所示，各设备同步抖动小于10 ns。双通道Rearrangement AWG用于在电路运行前重排出无缺陷阵列[30]；Rydberg AWG的一个通道用于产生纠缠门脉冲；Raman AWG的四个通道用于对6.8 GHz信号源进行IQ（同相与正交）控制[7, 62]（该信号源为所有量子比特提供全局相位参考），并对全局和局域拉曼驱动进行脉冲整形；Raman AOD AWG的两个通道用于输出频率分量，产生实现局域单量子比特控制的可编程光栅格；Moving AOD AWG的两个通道则用于在电路执行过程中控制所有原子的位置。AOD是我们高效控制方法的核心[61]：两路电压波形（X轴和Y轴各一路）可并行控制许多物理或逻辑量子比特。栅格的每一行、每一列都只对应一个频率分量，这些分量叠加成波形，经Minicircuits ZHL-5W-1+放大后输入AOD。各频率分量间的相位关系经过选择，以尽量减小干涉。

**解读（非原文）:** 二维频率梳把大量原子的位置控制压缩到两路模拟波形中，但也导致后文所述的行列移动约束。


---


<a id="sec-13"></a>

## 电路编程 / Programming circuits


<a id="S042"></a>

**Source:** p.12 S042 · [核对 PDF](original.pdf#page=12)

**Original:** Programming circuits

**中文:** 电路编程

**解读（非原文）:** 本节说明硬件参数和电路调度之间的取舍。


---


<a id="S043"></a>

**Source:** p.12 S043 · [核对 PDF](original.pdf#page=12)

**Original:** Most of the system parameters used in our approach do not have hard limits, but instead result from possible trade-offs. In what follows we detail some design decisions made for the circuits used in the present work.

**中文:** 我们的方法中，大多数系统参数并无硬性上限，而是取决于可作出的各种取舍。下文详细说明本研究电路设计中的一些决策。

**解读（非原文）:** 作者把参数视为工程折中，不能将本实验取值直接当成体系固有上限。


---


<a id="S044"></a>

**Source:** p.12 S044 · [核对 PDF](original.pdf#page=12)

**Original:** Zone parameter choices. For simplicity, we keep the entangling zone fixed for all experiments. This conveniently allows to switch between e.g. surface code and [[8,3,2]] code experiments, without additional calibrations. We choose our entangling zone profile, realized by 420-nm and 1013-nm Rydberg “tophat” beams generated by SLM phase profiles [30], to be homogeneous over a 35-µm tall region. As the Rydberg beams propagate longitudinally, the entangling zone is longer than it is tall. We optimize tophats to be homogeneous over roughly 250-µm horizontal extent. Taller regions are also achievable, with a trade-off with reduced laser intensity and greater challenge in homogenization. The 250-µm width of the zones used here is set by the bandwidth of our AOD deflection efficiency. We position the readout zone on the other side of the storage zone to further minimize decoherence on entangling zone atoms.

**中文:** 区域参数选择。为简便起见，所有实验的纠缠区保持不变。这样便能方便地在例如表面码实验与[[8,3,2]]码实验之间切换，而不必额外校准。我们选择的纠缠区光强轮廓由SLM相位分布产生的420 nm和1013 nm里德伯“平顶”光束实现[30]，其在高度35 μm的区域内均匀。由于里德伯光束沿纵向传播，纠缠区的长度大于其高度。我们将平顶光束优化为在大约250 μm的水平范围内保持均匀。也可以实现更高的区域，但代价是激光强度降低、均匀化更加困难。这里采用的区域宽度250 μm由AOD偏转效率的带宽决定。我们将读出区放在存储区的另一侧，以进一步减小纠缠区原子的退相干。

**解读（非原文）:** 统一纠缠区便于多种编码共用校准；区域大小同时受光功率、均匀性和AOD带宽制约。


---


<a id="S045"></a>

**Source:** p.12 S045 · [核对 PDF](original.pdf#page=12)

**Original:** Our two-qubit gate parameters are similar to our prior work in Ref. [8]. During two-qubit Rydberg (n=53) gates, we place atoms ≲ 2 µm apart within a “gate site”, resulting in ≳ 450 MHz interaction strength between pairs, significantly larger than the Rabi frequency of 4.6 MHz. Importantly, due to the use of the Rydberg blockade [32, 64], the gate is largely independent of the exact distance between atoms. Hence, precise inter-atom positioning is not required. Gate sites are separated such that atoms in different gate sites are no closer than 10 µm during the gate, resulting in negligible long-range interactions. Throughout this work we use 4 gate sites vertically (5 for the surface code experiment) and 20 horizontally, performing gates on as many as 160 qubits simultaneously (see ED Fig. 1d). Under various conditions, with proper calibration we measure two-qubit gate fidelities in the range F = 99.3%−99.5%. We do not observe any error on storage-zone atoms when Rydberg gates are executed in the entangling zone. Even though the tail of the tophat Rydberg excitation beams is only suppressed to ∼ 0.1x intensity, the two-photon drive is far off-resonant due to the ∼ 20 MHz 1013 light shift detuning which is present for the entangling zone atoms [8]. We natively realize physical CZ gates; when implementing CNOTs we add physical H gates. We find minimal two-qubit cross-talk between gate sites, as probed with long benchmarking sequences in Ref. [8]. Although Ref. [8] appears to find some small cross-talk seemingly originating from decay into Rydberg P states, this should be considerably suppressed in the practical operation here due to the ∼ 200 µs duration between gates, during which time Rydberg atoms should either fly away or decay back to the ground state.

**中文:** 我们的双量子比特门参数与此前文献[8]相近。执行双量子比特里德伯门（n=53）时，我们将同一“门位点”内的原子间距设为≲2 μm，使原子对之间的相互作用强度达到≳450 MHz，显著大于4.6 MHz的拉比频率。重要的是，使用里德伯阻塞[32, 64]使门基本不依赖原子间的精确距离，因此无需精确定位原子间距。各门位点的间隔使不同位点中的原子在门执行期间至少相距10 μm，从而使远程相互作用可以忽略。本研究始终沿竖直方向使用4个门位点（表面码实验使用5个），水平方向使用20个门位点，最多可同时对160个量子比特执行门（见扩展数据图1d）。在不同条件下，经适当校准后，测得的双量子比特门保真度范围为F=99.3%–99.5%。在纠缠区执行里德伯门时，我们未观察到存储区原子出现任何错误。虽然平顶里德伯激发光束尾部的强度仅被抑制至约0.1倍，但由于纠缠区原子存在约20 MHz的1013 nm光移失谐[8]，存储区的双光子驱动远离共振。硬件原生实现的是物理CZ门；实现CNOT时，我们额外添加物理H门。文献[8]用较长的基准测试序列探测，发现门位点间的双量子比特串扰很小。尽管文献[8]似乎发现了一些源于衰变至里德伯P态的微小串扰，但实际操作中相邻门之间约有200 μs的间隔，这段时间内里德伯原子应当已飞离或衰变回基态，因此这种串扰应受到显著抑制。

**解读（非原文）:** 160是同时参与门的物理量子比特数，通常对应80对；高保真度依靠强阻塞而非纳米级距离精度。


---


<a id="S046"></a>

**Source:** p.12,13 S046 · [核对 PDF](original.pdf#page=12)

**Original:** Shuttling and transfers. The SLM tweezers can have arbitrary positions, but are static. The AOD tweezers are mobile, but have several constraints [7, 65]. In particular, the AOD array creates rectangular grids (but not all sites need to be filled). During the atom moving operations, they are only used for stretches, compressions and translations of the AOD trap array: i.e., atoms move in rows and columns, and rows and columns never cross [7, 65]. Arbitrary qubit motions and permutation is achieved by shuttling atoms around in AOD tweezers, and then transferring atoms between AOD and SLM tweezers as appropriate. We perform gates on pairs of atoms in both AOD-AOD traps and AOD-SLM traps, with no observed difference for gate performance as measured by randomized benchmarking [8].

**中文:** 穿梭移动与转移。SLM光镊的位置可以任意设置，但运行时静止不动。AOD光镊可移动，却存在若干约束[7, 65]。具体而言，AOD阵列形成矩形栅格（但并非所有位点都必须占据）。移动原子的操作仅包括AOD光阱阵列的拉伸、压缩和平移，即原子按行和列移动，而且行与列从不交叉[7, 65]。通过在AOD光镊中穿梭移动原子，并在适当时机于AOD和SLM光镊之间转移原子，可以实现任意量子比特移动和置换。我们既对处于AOD–AOD光阱中的原子对执行门，也对处于AOD–SLM光阱中的原子对执行门；随机基准测试未观察到这两种配置的门性能差异[8]。

**解读（非原文）:** 任意置换由受约束的行列运动与静态光镊暂存组合实现，并非AOD本身允许各原子独立交叉运动。


---


<a id="S047"></a>

**Source:** p.13 S047 · [核对 PDF](original.pdf#page=13)

**Original:** We find that free-space shuttling of atoms (i.e., no transfers) in AOD tweezers comes essentially with no fidelity cost (other than time overhead), consistent with our prior work [7]. Two additional improvements here are the use of a photodiode to calibrate and homogenize the 2D deflection efficiency of our 2D AODs to percent-level homogeneity across our used region, and engineering atomic trajectories and echo sequences to cancel out residual path-dependent inhomogeneities. For example, we move an atom 100 µm away to realize a distant entangling gate, and then before returning the atom, we perform a Raman π pulse, so that differential light shifts accumulated during the return trip cancel with the first trip. Motion is realized with a cubic profile as in Ref. [7], the characteristic free-space movement time between gates is roughly 200 µs, and acoustic lensing effects from the AOD are estimated to be negligible. We pulse the 1013 laser off during motion to remove loss effects from the large light shifts. Note that the 1013-induced differential light shift on the hyperfine qubit is only kHz-scale but we still ensure its effects are properly echoed out.

**中文:** 我们发现，在AOD光镊中进行自由空间穿梭移动（即不发生光阱间转移）基本不损害保真度，只有时间开销；这与我们此前的研究一致[7]。这里另有两项改进：一是使用光电二极管校准并均匀化二维AOD的二维偏转效率，使所用区域内的均匀性达到百分比水平；二是设计原子轨迹和回波序列，抵消剩余的路径依赖不均匀性。例如，我们将原子移动100 μm以执行远距离纠缠门，并在原子返回前施加一个拉曼π脉冲，从而使回程累积的差分光移抵消去程累积的差分光移。移动轨迹采用文献[7]中的三次函数轮廓；门间自由空间移动的特征时间约200 μs，估计AOD的声学透镜效应可以忽略。移动期间关闭1013 nm激光，以消除大光移造成的损失效应。需注意，1013 nm光在超精细量子比特上诱导的差分光移仅为kHz量级，但我们仍确保其影响通过回波得到恰当抵消。

**解读（非原文）:** “基本无保真度代价”专指不转移光阱的移动；移动时间和散射、光移的抵消仍需纳入电路设计。


---


<a id="S048"></a>

**Source:** p.13 S048 · [核对 PDF](original.pdf#page=13)

**Original:** Transferring atoms between tweezers [9] presents additional challenges. We measure the infidelity of each transfer, encompassing both dephasing and loss, to be ≲ 0.1%. To achieve this performance, in our transfer from SLM to AOD, we ramp up the AOD tones’ intensity (with quadratic intensity profile when possible) corresponding to the appropriate sites over a time of 100-200 µs to a trap depth ∼2x larger than the SLM trap depth, and then move the AOD trap 1 − 2 µm away over a time of 50-100 µs. These time scales can likely be shortened considerably while suppressing errors using optimal control techniques. During subsequent motion we leave the AOD trap depth at this 2x value. To transfer an atom AOD to SLM we perform the reversed process. During these transfer processes, the differential light shifts on the transferred atoms are dynamically changing, and can result in large unechoed phase shifts. As such, whenever possible we engineer circuits such that pairs of transfers will echo with appropriately chosen π pulses. When echoing pairs of transfers is not possible, we perform 1 cycle of XY4 or XY8 dynamical decoupling during the transfer. Finally, we note that low-loss transfer is highly sensitive to alignment of the AOD and SLM grid. We fix small optical distortions between the AOD and SLM tweezer grids by fine adjustment of individual SLM grid tweezers, which can be arbitrarily positioned, to overlap with the AOD traps as seen on an image plane reference camera. It is important to adjust the SLM and not the AOD, as small adjustments of individual AOD tones deviating from a frequency comb causes beating and atom loss.

**中文:** 在光镊之间转移原子[9]会带来额外挑战。测得每次转移的不保真度（同时计入退相位和损失）≲0.1%。为达到这一性能，从SLM向AOD转移时，我们在100–200 μs内提高相应位点的AOD频率分量强度（尽可能采用二次强度轮廓），使阱深约为SLM阱深的2倍，再在50–100 μs内将AOD光阱移开1–2 μm。利用最优控制技术，在抑制错误的同时，这些时间尺度很可能还能大幅缩短。后续移动过程中，AOD阱深保持在这一2倍数值。由AOD向SLM转移原子时，执行逆过程。转移过程中，被转移原子的差分光移随时间变化，可能产生较大的、未被回波抵消的相移。因此，只要可行，我们就将电路设计为通过适当选择π脉冲，使成对转移的相移相互抵消。若无法对成对转移进行回波抵消，则在转移期间执行一轮XY4或XY8动力学解耦。最后，低损失转移对AOD和SLM栅格的对准极其敏感。我们精细调整位置可任意设置的单个SLM光镊，使其在像平面参考相机中与AOD光阱重合，从而修正两套光镊栅格之间的微小光学畸变。必须调整SLM而非AOD，因为微调单个AOD频率分量、使其偏离频率梳，会引起拍频和原子损失。

**解读（非原文）:** 转移误差同时包含原子丢失与相位误差；成对回波和单次转移中的XY序列是两种不同的补偿策略。


---


<a id="S049"></a>

**Source:** p.13 S049 · [核对 PDF](original.pdf#page=13)

**Original:** Dynamical decoupling and local gates. In our circuit design, we engineer our echo sequences in order to cancel out as as many deleterious aspects as possible. We ensure that in our dynamical decoupling we have an odd number of π pulses between CZ gates (whenever possible), as this echoes out both systematic and spurious contributions to the single-qubit phase [7, 8]. We apply appropriate X(π) and Z(π) rotations between local addressing with the local Raman to cancel out errors induced by the global π/2 pulses, as well as between pulses of the 420-nm laser (when used for entangling zone single-qubit rotations [7]) to echo out small crosstalk experienced in the storage zone by the tail of the 420-nm beam. For our global decoupling pulses we use both BB1 pulses [66] and “SCROFULOUS” pulses [67]. To benchmark and optimize coherence during our complex circuits, we perform a Ramsey fringe measurement encompassing the entire movement and single-qubit gate sequence and optimize the observed contrast [7]. When performing properly, our total single-qubit error is consistent with SPAM [8], an effective coherence time of 1-2 s, and the Raman scattering error of all the Raman pulses [7, 62]. We note that these measured coherence time include the movement within and between zones; although we use fewer pulses (typically 1 per movement) than the XY16- 128 sequence used to benchmark 1.5s coherence in Ref. [7], the coherence times here are naturally longer due to further-detuned tweezers used (852 nm rather than 830 nm.

**中文:** 动力学解耦与局域门。在电路设计中，我们设计回波序列，以尽量抵消各种有害因素。只要可行，我们就在动力学解耦中确保CZ门之间包含奇数个π脉冲，以通过回波抵消单量子比特相位的系统性贡献和杂散贡献[7, 8]。在使用局域拉曼光进行局域寻址的间隔中，施加适当的X(π)和Z(π)旋转，以抵消全局π/2脉冲引入的错误；在420 nm激光脉冲之间（该激光用于纠缠区的单量子比特旋转时[7]）也施加这些旋转，以通过回波抵消420 nm光束尾部在存储区造成的微弱串扰。全局解耦脉冲同时采用BB1脉冲[66]和“SCROFULOUS”脉冲[67]。为在复杂电路中评测并优化相干性，我们执行覆盖整个移动和单量子比特门序列的拉姆齐条纹测量，并优化观察到的对比度[7]。正常运行时，总单量子比特误差与SPAM[8]、1–2 s的有效相干时间，以及所有拉曼脉冲的拉曼散射误差[7, 62]相符。这里测得的相干时间包括区域内和区域间的移动；虽然所用脉冲数（通常每次移动一个脉冲）少于文献[7]中用于测得1.5 s相干时间的XY16-128序列，但这里使用失谐更大的光镊（852 nm，而非830 nm），因此相干时间自然更长。

**解读（非原文）:** 这里的相干时间是在包含实际移动的控制序列中测得；SPAM指态制备与测量误差。原文末句漏写右括号，译文按语义补全。


---


<a id="S050"></a>

**Source:** p.13 S050 · [核对 PDF](original.pdf#page=13)

**Original:** Local single-qubit gates [34, 68] with the Raman AOD are realized in arbitrary positions in space on both AOD and SLM atoms. Targeted logical qubit blocks are addressed by a grid illumination of the logical block. Arbitrary patterns of rotations on the qubit grid (e.g., during color code preparation) are realized with row-by-row serializing, with the targeted x coordinates in each row simultaneously illuminated. The duration of each row is 5-8 µs (i.e., several 10s of µs for an arbitrary pattern of rotations), which can be sped up considerably as discussed in the next section. For simplicity we carefully calibrate rotations on 80-160 specific sites across the array, but also perform rotations in arbitrary spots utilizing the nearest calibrated values.

**中文:** 利用Raman AOD，可以在空间任意位置对AOD和SLM中的原子执行局域单量子比特门[34, 68]。对目标逻辑量子比特码块，使用覆盖整个逻辑码块的栅格照明进行寻址。量子比特栅格上的任意旋转图案（例如颜色码制备时）通过逐行串行执行实现，同一行中的目标x坐标同时受光照。每行持续5–8 μs（即任意旋转图案需几十微秒），如下一节所述，这一速度还可大幅提高。为简便起见，我们仔细校准整个阵列中的80–160个特定位点上的旋转，也利用最近校准位点的参数在任意位置执行旋转。

**解读（非原文）:** 逻辑块可整体寻址，但任意逐位图案在此采用逐行串行化，不能把它与所有位点完全同时独立旋转混同。


---


<a id="S051"></a>

**Source:** p.13 S051 · [核对 PDF](original.pdf#page=13)

**Original:** With the local single-qubit gates and entangling zone two-qubit gates calibrated, the entire circuit is simply defined by the appropriate trapping SLM phase profile, and waveforms for our several AWG channels and TTL pulse generator. These several channels then program complex, varied circuits on hundreds of physical qubits. Animations of all of our programmed circuits are attached as Supplementary Movies.

**中文:** 局域单量子比特门和纠缠区双量子比特门校准完成后，整个电路只需由相应的俘获SLM相位分布、多个AWG通道波形以及TTL脉冲发生器定义。这些少量通道即可在数百个物理量子比特上编程实现复杂而多样的电路。我们编程实现的所有电路均附有动画，见补充视频。

**解读（非原文）:** 编程对象是SLM相位和少量控制波形；实际逻辑算法落实为原子轨迹与门脉冲的统一调度。


---


<a id="sec-14"></a>

## 可编程单量子比特门 / Programmable single-qubit gates


<a id="S052"></a>

**Source:** p.13 S052 · [核对 PDF](original.pdf#page=13)

**Original:** Programmable single-qubit gates

**中文:** 可编程单量子比特门

**解读（非原文）:** 下文区分以失谐光移实现Z旋转和直接驱动时钟跃迁实现X旋转。


---


<a id="S053"></a>

**Source:** p.13,14 S053 · [核对 PDF](original.pdf#page=13)

**Original:** To enable individual single-qubit gates, we use the same Raman laser system as our global rotation scheme and illuminate only chosen atoms using a pair of crossed AODs. The focused beam waist in the plane of the atoms is 1.9 µm, which is large enough to be robust to fluctuations in atomic positions, and small enough to prevent cross-talk to neighboring atoms separated by ≳ 6 µm. For Raman excitation, polarization needs to be carefully considered. Unlike the global path, the local beam propagation direction is perpendicular to the atom quantization axis (set by the external magnetic field). Therefore the fictitious magnetic field B⃗_fict responsible for driving the transitions, as described in Ref. [62], preferentially drives σ± hyperfine transitions rather than the desired π clock transition [69]. There exist two possible approaches to single-qubit gates, as illustrated in ED Fig. 2a. First, off-resonant σ± dressing generates differential light shifts between qubit states enabling fast local Z(θ) gates. Global π/2 rotations convert these to local X(θ) gates. Second, one can directly apply local X(θ) gates with direct π transitions by slightly rotating the quantization axis towards the local beam direction; this could be achieved with an external field but, conveniently, B⃗_fict has a DC component that naturally rotates the axis. Note that, if the local beam is quickly turned on, this same fictitious DC field causes leakage out of the m_F = 0 subspace, therefore Gaussian-smoothed pulses are used throughout this work.

**中文:** 为实现单独寻址的单量子比特门，我们使用与全局旋转方案相同的拉曼激光系统，并利用一对交叉AOD仅照射选定原子。在原子平面内，聚焦光束的束腰为1.9 μm，既足够大，能对原子位置涨落保持稳健，又足够小，能避免对间距≳6 μm的邻近原子产生串扰。进行拉曼激发时，需要仔细考虑偏振。与全局光路不同，局域光束的传播方向垂直于原子量子化轴（该轴由外磁场确定）。因此，文献[62]所述负责驱动跃迁的虚拟磁场B⃗_fict，会优先驱动σ±超精细跃迁，而非所需的π时钟跃迁[69]。单量子比特门存在两种实现方式，如扩展数据图2a所示。第一，失谐的σ±缀饰在量子比特态之间产生差分光移，从而实现快速局域Z(θ)门。全局π/2旋转可将其转换为局域X(θ)门。第二，将量子化轴略微朝局域光束方向旋转，即可通过直接π跃迁施加局域X(θ)门；这可以借助外磁场实现，而方便的是，B⃗_fict本身具有一个直流分量，会自然地使量子化轴旋转。需注意，如果快速打开局域光束，同一个虚拟直流磁场会导致态泄漏出m_F=0子空间，因此本研究始终使用经高斯平滑的脉冲。

**解读（非原文）:** 这里的π和σ±是跃迁的偏振选择定则，不能与旋转角为π的脉冲混为一谈；最后一句由第13页延续至第14页。


---


<a id="F008"></a>

**Source:** p.25 F008 · [核对 PDF](original.pdf#page=25)

<a id="C008"></a>

**Placed near:** [S053](#S053)

![ed2](assets/ed2.png)

**Original:** Extended Data Fig. 2. Single-qubit Raman addressing. a, 5S₁/₂ hyperfine level diagram illustrating the two possible implementations of local single-qubit gates: resonant X(θ) (purple) and off-resonant Z(θ) (turquoise) rotations with two-photon Rabi frequencies Ω_Raman. In this work, we use the Z rotation scheme and are blue-detuned by 2 MHz from the two-photon resonance. Due to Clebsch-Gordan coefficients, Ω̃_Raman^Z = −√3 Ω_Raman^Z. b, Schematic showing the conversion of local Z(π/2) into local X(±π/2) gates, where the pulses before (after) the central Y (π) have positive (negative) sign, while leaving non-addressed qubit states unchanged. The Gaussian-smoothed local pulses have duration 2.5 µs for π/4 pulses and 5 µs for π/2 pulses, and are performed on single rows at a time with a 3 µs gap between subsequent gates to allow the RF tones in the AODs to be changed (including this, duration is 5-8 µs per row). In this way, arbitrary patterns of qubits, such as the example drawn, can be addressed. c, Calibration procedure used to homogenize the Rabi frequency over a 220 µm × 35 µm array. The position calibration is illustrated for 80 sites: approximate X(π/2) gates are locally performed and the horizontal/vertical position of all tones is scanned in parallel such that a Gaussian fit returns the optimal alignment. After this, powers are iteratively calibrated until the fitted scale factors for the individual RF tones converge to unity. d, Single-qubit randomized benchmarking of local Z(π/2) gates. The local gates are interleaved with random global single-qubit Clifford gates and the final operation Cf is chosen to return to the initial state. Each data point is the average of 100 random sets of Clifford gates, and fitting an exponential decay to the return probability quantifies the fidelity F per local gate. Note that we apply all 51 global Clifford gates for each data point, such that errors from the global Clifford gates (in addition to SPAM errors) do not contribute to the fitted value.

**中文:** 扩展数据图2｜单量子比特 Raman 寻址。a，5S₁/₂ 超精细能级图，展示局域单量子比特门的两种可能实现：双光子 Rabi 频率为 Ω_Raman 的共振 X(θ)（紫色）旋转，以及失谐 Z(θ)（青绿色）旋转。本工作采用 Z 旋转方案，相对双光子共振蓝失谐2 MHz。由于 Clebsch–Gordan 系数，Ω̃_Raman^Z = −√3 Ω_Raman^Z。b，将局域 Z(π/2) 转换为局域 X(±π/2) 门的示意图，其中中央 Y(π) 之前（之后）的脉冲具有正（负）符号，同时使未寻址量子比特的状态保持不变。高斯平滑的局域脉冲中，π/4脉冲持续2.5 μs，π/2脉冲持续5 μs；每次仅对一排施加，相邻门之间留有3 μs间隙，以便改变 AOD 中的射频频率分量（计入该间隙后，每排耗时5–8 μs）。通过这种方式，可寻址图中示例等任意量子比特图样。c，用于使220 μm × 35 μm阵列上的 Rabi 频率均匀化的校准流程。位置校准以80个位点为例：局域施加近似 X(π/2) 门，同时并行扫描全部频率分量的水平／竖直位置，使高斯拟合给出最佳对准位置。随后迭代校准功率，直至各射频频率分量的拟合缩放因子收敛到1。d，局域 Z(π/2) 门的单量子比特随机基准测试。将局域门与随机全局单量子比特 Clifford 门交错施加，最后的操作 C_f 选择为使系统返回初态。每个数据点取100组随机 Clifford 门序列的平均值，通过对返回概率拟合指数衰减，量化每个局域门的保真度 F。注意，每个数据点都施加全部51个全局 Clifford 门，因此全局 Clifford 门误差（以及 SPAM 误差）不会影响拟合值。

**解读（非原文）:** 局域Z旋转经全局Y回波转换成局域X旋转。固定总数的全局门使拟合衰减主要反映插入的局域门；图中拟合保真度为99.912(7)%。


---


<a id="S054"></a>

**Source:** p.14 S054 · [核对 PDF](original.pdf#page=14)

**Original:** Although we realize both the π and σ± versions above, in the present experiments we use the off-resonant σ± dressing procedure due to reduced polarization sensitivity, since our polarization homogeneity was affected by the sharp wavelength edge of a dichroic after the AOD. Furthermore, as for most circuits we perform local rotations row-by-row (only 1 Y tone at a time); this enables arbitrary fine-tuning of X coordinates and powers at each site for homogenizing and calibrating rotations (ED Fig. 2b). We calibrate using the procedure in ED Fig. 2c and find these calibrations are stable on month timescales.

**中文:** 虽然我们实现了上述π和σ±两种方案，但本实验采用失谐σ±缀饰方案，因为其偏振敏感性较低；我们系统中的偏振均匀性受到AOD之后一片二向色镜陡峭波长边缘的影响。此外，与大多数电路一样，我们逐行执行局域旋转（每次只有一个Y方向频率分量），因此可以任意精细调节各位点的X坐标和功率，使旋转均匀化并进行校准（扩展数据图2b）。我们按照扩展数据图2c的流程校准，发现这些校准可稳定维持数月。

**解读（非原文）:** 实验采用的局域门方案由当时的偏振器件条件决定；“实现过两种”不表示后续数据混用两种。


---


<a id="S055"></a>

**Source:** p.14 S055 · [核对 PDF](original.pdf#page=14)

**Original:** To quantify the fidelity, we perform randomized benchmarking using 0, 10, 20, 30, 40, and 50 local Z(π/2) rotations (per site) on 16 sites, obtaining F = 99.912(7)% as shown in ED Fig. 2d (note that the single-qubit gates we execute globally have fidelity closer to 99.99% [7, 8]). This approaches the Raman scattering limit for our σ± scheme (error of ∼ 7 × 10⁻⁴ per π/2 pulse), but when not well-calibrated is limited by inhomogeneity, in particular, associated with distortions of the y position of the rows. In the future, the performance can be further improved by using X(θ) gates, which enables robust composite sequences such as BB1 [66], has an improved Raman scattering contribution, and is faster (∼ 1 µs duration).

**中文:** 为量化保真度，我们在16个位点上进行随机基准测试，每个位点分别施加0、10、20、30、40和50次局域Z(π/2)旋转，得到F=99.912(7)%，如扩展数据图2d所示（全局执行的单量子比特门保真度更接近99.99%[7, 8]）。这一结果接近σ±方案的拉曼散射极限（每个π/2脉冲的误差约7×10⁻⁴）；但校准不充分时，性能受不均匀性限制，尤其是各行y位置畸变带来的不均匀性。未来可改用X(θ)门进一步改善性能：它允许使用BB1等稳健复合序列[66]，拉曼散射贡献更小，且速度更快（持续时间约1 μs）。

**解读（非原文）:** 99.912(7)%表示最后所示位上的统计不确定度；局域门与全局门的保真度不同，不能互相替代。


---


<a id="sec-15"></a>

## 电路中途读出与前馈 / Midcircuit readout and feedforward


<a id="S056"></a>

**Source:** p.14 S056 · [核对 PDF](original.pdf#page=14)

**Original:** Midcircuit readout and feedforward

**中文:** 电路中途读出与前馈

**解读（非原文）:** 读出、经典解码和条件脉冲一起构成前馈周期。


---


<a id="S057"></a>

**Source:** p.14 S057 · [核对 PDF](original.pdf#page=14)

**Original:** To perform midcircuit readout [10–15] of selected qubits without affecting the others, we use a local imaging beam focused on the readout zone which is roughly 100 µm spatially separated from the entangling zone [7, 35]. The local imaging beam consists of 780-nm circularly polarized light, with a near-resonant component from F = 2 to F′ = 3 and a small repump component. This beam is sent through the side of our glass vacuum cell, co-propagating with the global Raman and 1013-nm Rydberg beams (ED Fig. 1a). We use cylindrical lenses to shape the beam with focused beam waists of 30 µm in the plane of the atom array and 80 µm out of the plane. After moving some of the atoms to this readout zone, we first perform local pushout of population in the F = 2 ground state manifold (by turning off the repump laser frequency), followed by local imaging of the remaining F = 1 population. As depicted in ED Fig. 3a, we collect an average of about 50 photons per imaged atom. To avoid losing the atoms too quickly during mid-circuit imaging (which, unlike our global imaging scheme, does not have multi-axis cooling), we use deep (roughly 5-mK) traps (helping retain the atoms), and stroboscopically pulse them on and off out of phase of the local imaging light to avoid deleterious effects of the deep traps such as inhomogeneous light shifts and fluctuating dipole force heating (ED Fig. 3b) [70]. From a double-Gaussian fit to the two distributions in Fig. 3a, we extract an imaging fidelity of over 99.9%. Because this fit can lead to an overestimate of the imaging fidelity (for example due to atom loss during imaging), we compare the total SPAM error (measured by amplitude of Ramsey fringe) with local imaging versus with global imaging for the same state preparation sequence, extracting 0.14(5)% higher error with local imaging; with these considerations we conservatively estimate a local imaging fidelity of around 99.8%.

**中文:** 为在不影响其他量子比特的情况下，对选定量子比特进行电路中途读出[10–15]，我们使用聚焦于读出区的局域成像光束；读出区与纠缠区在空间上约相隔100 μm[7, 35]。局域成像光束为780 nm圆偏振光，包含一个从F=2到F′=3的近共振分量，以及一个较弱的再泵浦分量。该光束从玻璃真空腔侧面入射，与全局拉曼光束和1013 nm里德伯光束同向传播（扩展数据图1a）。我们使用柱面透镜整形，使其聚焦束腰在原子阵列平面内为30 μm、平面外为80 μm。将部分原子移至读出区后，首先通过关闭再泵浦激光频率分量，将F=2基态流形中的布居局域推出，随后对剩余F=1布居进行局域成像。如扩展数据图3a所示，每个被成像原子平均收集约50个光子。为避免原子在电路中途成像时过快丢失（这种成像与全局成像方案不同，不具备多轴冷却），我们使用较深的光阱（约5 mK）帮助保留原子，并以频闪方式使光阱与局域成像光错相开关，以避免深阱造成的非均匀光移和涨落偶极力加热等不利影响（扩展数据图3b）[70]。对图3a中的两个分布进行双高斯拟合，得到超过99.9%的成像保真度。由于这种拟合可能高估成像保真度（例如成像过程中发生原子损失），我们对相同态制备序列比较局域成像和全局成像的总SPAM误差（由拉姆齐条纹振幅测得），发现局域成像的误差高出0.14(5)%；综合这些因素，我们保守估计局域成像保真度约为99.8%。

**解读（非原文）:** 作者采用独立SPAM比较修正双高斯拟合可能过于乐观的问题，因此应引用保守的约99.8%成像保真度。


---


<a id="F009"></a>

**Source:** p.26 F009 · [核对 PDF](original.pdf#page=26)

<a id="C009"></a>

**Placed near:** [S057](#S057)

![ed3](assets/ed3.png)

**Original:** Extended Data Fig. 3. Midcircuit readout and feedforward. a, Single-shot 500 µs local image in the readout zone, where the peak corresponds to roughly 50 photons collected by the CMOS camera. b, Atomic transition and pulse sequence used for local imaging of ancilla qubits. The data qubit trap light shift suppresses data qubit errors, in addition to the large spatial separation between entangling and readout zones. We avoid quickly losing the readout zone atoms during local imaging by using a 5x higher trap depth, and we pulse the ancilla qubit traps and local imaging light to image directly on resonance while avoiding negative effects of large trap light shifts. c, Diagram of components involved in midcircuit readout and feedforward steps. Atom detection and logical state decoding occur using the FPGA, which then outputs a conditional TTL to gate local Raman pulses performed on logical qubits in the entangling zone. d, Diagram of approximate timings for a midcircuit feedforward cycle. First, F = 2 population is pushed out (in 10 µs), and then the remaining F = 1 population is imaged locally for 500 µs. The 24 rows of pixels covering the readout zone are read out to the FPGA in 200 µs, after which processing is performed. Finally, a conditional TTL output based on the decoded state gates on or off local Raman pulses. The whole readout and feedforward cycle takes less than 1 ms, and can be sped up in the future by optimizing local imaging and camera readout. e-g, Characterization of error probability of data qubits during local imaging. e, Data qubit error probability (fraction of population depumped from F = 2 to F = 1) as a function of local imaging duration out to 20 ms to quantify the effect of the local imaging beam on data qubit coherence for very long illumination. f, Data qubit error probability after 20 ms of local imaging, as a function of detuning of the local imaging beam, showing suppression of error both red- or blue-detuned from the data qubit transition. g, Equivalently, increasing the trap depth of the data qubits enables suppression of decoherence due to the local imaging beam. Since qubits in the readout zone are imaged while their traps are pulsed off, any light shift of the data qubit transition from the traps contributes directly to the relative detuning. h, For a long 10.5 ms local beam illumination with optimal local imaging parameters, we observe a 0.7(1)% increase in data qubit error during an XY8 dynamical decoupling sequence. This suggests a roughly 0.034(5)% error probability for the data qubits during the 500 µs midcircuit readout image employed in this work.

**中文:** 扩展数据图3｜电路中途读出与前馈。a，读出区一次500 μs局域成像的单次实验图像，峰值对应 CMOS 相机收集到约50个光子。b，用于辅助量子比特局域成像的原子跃迁与脉冲序列。除纠缠区与读出区之间较大的空间分隔外，数据量子比特光阱的光频移也会抑制数据量子比特错误。我们使用高5倍的光阱深度，避免局域成像时读出区原子迅速丢失；同时，对辅助量子比特光阱与局域成像光施加脉冲，从而在直接共振条件下成像，并避免较大光阱光频移的不利影响。c，电路中途读出及前馈步骤所涉及组件的示意图。原子检测与逻辑态解码由 FPGA 完成，随后输出条件 TTL 信号，控制纠缠区逻辑量子比特上的局域 Raman 脉冲。d，一次电路中途前馈循环的大致时序。首先，推出 F = 2 的布居（耗时10 μs），随后对剩余 F = 1 的布居局域成像500 μs。覆盖读出区的24排像素在200 μs内读入 FPGA，之后进行处理。最后，基于解码态的条件 TTL 输出开启或关闭局域 Raman 脉冲。整个读出与前馈循环耗时不足1 ms，未来可通过优化局域成像和相机读出进一步加速。e–g，表征局域成像期间数据量子比特的错误概率。e，数据量子比特错误概率（从 F = 2 被去泵浦到 F = 1 的布居比例）随局域成像时间的变化，最长达20 ms，用于量化长时间照射下局域成像束对数据量子比特相干性的影响。f，局域成像20 ms之后的数据量子比特错误概率随局域成像束失谐的变化，表明相对于数据量子比特跃迁，无论红失谐还是蓝失谐均可抑制错误。g，类似地，增大数据量子比特光阱深度可抑制局域成像束引起的退相干。由于读出区量子比特在其光阱脉冲关闭时成像，数据量子比特跃迁所受的任何光阱光频移都会直接贡献于相对失谐。h，在局域成像参数最优时，经过长达10.5 ms的局域光束照射，我们观测到 XY8 动力学解耦序列中的数据量子比特错误增加0.7(1)%。这表明，本工作使用的500 μs电路中途读出成像会给数据量子比特带来约0.034(5)%的错误概率。

**解读（非原文）:** 0.034(5)%由长时间照射实验推估为500 μs成像时的误差，不能与20 ms压力测试条件下的错误概率混用。


---


<a id="S058"></a>

**Source:** p.14 S058 · [核对 PDF](original.pdf#page=14)

**Original:** A number of design considerations facilitate local imaging in the readout zone while preserving coherence of the data qubits in the entangling zone (ED Fig. 3e-g) [35]. The main sources of decoherence are rescattering of photons from the locally imaged atoms as well as beam reflections and tails of the local imaging beam hitting the data qubits. As shown in Fig. 1c, for the 500-µs midcircuit imaging used in this work, we are able to achieve unchanged coherence (identical within the errorbars) of the data qubits with the local imaging light on as without it. To understand these effects more quantitatively, we measure the error probability of the data qubits in the entangling zone while the local imaging beam is on in the readout zone for up to 20 ms and with higher intensities than used for local imaging in this work. We suppress decoherence by light shifting the data qubits’ 780-nm transition to be different from that of the locally imaged qubits by several 10s of MHz, as studied in ED Fig. 3f-g. Data qubit decoherence is further suppressed by the large spatial separation between the readout zone and the entangling zone, where intensity from the local imaging beam’s Gaussian tail should theoretically fall off rapidly. Even at large separations, we find that stray beam reflections (e.g. from the glass cell window and other optical elements) can hit the data qubit region. To mitigate this effect, we displace reflections away from the atom array by angling the local imaging beam as it hits the glass cell window. The estimated effects of re-scattered photons from the imaged atoms, especially with the added relative detuning, is negligible. With all these considerations, we find that we are able to suppress data qubit decoherence rates to ≲ 0.1% per 500 µs of local imaging exposure, as illustrated in ED Fig. 3h.

**中文:** 多项设计使得在读出区局域成像的同时，仍能保持纠缠区数据量子比特的相干性（扩展数据图3e–g）[35]。退相干的主要来源是被局域成像原子散射光子的再散射，以及局域成像光束的反射和尾部照射到数据量子比特。如图1c所示，对于本研究采用的500 μs电路中途成像，打开与关闭局域成像光时，数据量子比特的相干性没有变化（在误差条范围内一致）。为更定量地理解这些效应，我们在读出区打开局域成像光束最长20 ms，且采用高于本研究实际局域成像的强度，测量纠缠区数据量子比特的错误概率。我们通过光移使数据量子比特的780 nm跃迁与局域成像量子比特的跃迁相差几十MHz，以抑制退相干，相关研究见扩展数据图3f–g。读出区与纠缠区间较大的空间距离进一步抑制数据量子比特退相干；理论上，局域成像光束的高斯尾部强度应随距离迅速衰减。即使距离很大，我们仍发现杂散光束反射（例如来自玻璃腔窗口和其他光学元件）会照射到数据量子比特区域。为缓解这一影响，我们使局域成像光束倾斜入射玻璃腔窗口，将反射光移离原子阵列。估计被成像原子再散射光子的影响可以忽略，尤其是在加入相对失谐后。综合这些措施，我们能够将每500 μs局域成像照射造成的数据量子比特退相干率压低至≲0.1%，如扩展数据图3h所示。

**解读（非原文）:** 低串扰同时依赖空间隔离、频率失谐和反射光控制；“无变化”是实验误差范围内的结论。


---


<a id="S059"></a>

**Source:** p.14 S059 · [核对 PDF](original.pdf#page=14)

**Original:** The full mid-circuit readout and feedforward cycle occurs in slightly less than 1 ms, including local pushout, local imaging, readout of the camera pixels, decoding of the logical qubit state on the FPGA, and a local Raman pulse which is gated on or off by a conditional trigger (ED Fig. 3d). In future work, this approach to midcircuit readout and feedforward can be considerably improved to enable mid-circuit readout close to 100-µs scale [71]. This method can directly be extended to perform many rounds of measurement and feedforward, where groups of ancilla atoms are consecutively brought to the readout zone throughout a deep quantum circuit.

**中文:** 完整的电路中途读出和前馈周期略短于1 ms，包括局域推出、局域成像、相机像素读出、在FPGA上对逻辑量子比特态进行解码，以及由条件触发信号控制开关的局域拉曼脉冲（扩展数据图3d）。未来可以显著改进这种电路中途读出与前馈方法，使中途读出接近100 μs量级[71]。这一方法可直接扩展到多轮测量与前馈：在深量子电路执行过程中，依次将多组辅助原子送至读出区。

**解读（非原文）:** 略短于1 ms是本实验完整前馈周期；100 μs属于未来改进目标，多轮方案也属于可扩展性陈述。


---


<a id="sec-16"></a>

## 关联解码 / Correlated decoding


<a id="S060"></a>

**Source:** p.14 S060 · [核对 PDF](original.pdf#page=14)

**Original:** Correlated decoding

**中文:** 关联解码

**解读（非原文）:** 关联解码利用跨逻辑码块的已知错误传播关系。


---


<a id="S061"></a>

**Source:** p.14 S061 · [核对 PDF](original.pdf#page=14)

**Original:** During transversal CNOT operations, physical CNOT gates are applied between the corresponding data qubits of two logical qubits. These physical CNOT gates propagate errors between the data qubits in a deterministic way: X errors on the control qubit are copied to the target qubit, and Z errors on the target qubit are copied to the control qubit (see ED Fig. 4b). As a result, the syndrome of a particular logical qubit can contain information about the errors that have occured on another logical qubit, at the point in time in which the pair underwent a transversal CNOT operation. We can leverage the information about these correlations and improve the circuit fidelity by jointly decoding the logical qubits involved in the algorithm. We note that this is closely related to other recent developments in decoding entire circuits, or so-called space-time decoding [72–75]. It is also related to Steane error correction [76], where errors are intentionally propagated from a data logical qubit onto an ancilla logical qubit, which is then projectively measured to extract the syndrome of the data logical qubit.

**中文:** 执行横向CNOT操作时，在两个逻辑量子比特对应的数据量子比特之间施加物理CNOT门。这些物理CNOT门以确定方式在数据量子比特间传播错误：控制比特上的X错误复制到目标比特，目标比特上的Z错误复制到控制比特（见扩展数据图4b）。因此，一个逻辑量子比特的综合征，可能包含另一个逻辑量子比特在两者执行横向CNOT时所发生错误的信息。通过联合解码算法涉及的逻辑量子比特，可以利用这些关联信息改善电路保真度。这与近期关于整条电路解码、即所谓时空解码的发展密切相关[72–75]。它也与Steane纠错[76]相关：后者有意将错误从数据逻辑量子比特传播至辅助逻辑量子比特，再通过投影测量辅助量子比特提取数据逻辑量子比特的综合征。

**解读（非原文）:** 传播关系可让多个码块的综合征共同指向同一个物理错误；关联解码仍是依据综合征推断错误，并不等同于反复执行纠错循环。


---


<a id="S062"></a>

**Source:** p.14,15 S062 · [核对 PDF](original.pdf#page=14)

**Original:** To perform correlated decoding, we solve the problem of finding the most likely error given the measured syndrome. We start by constructing a decoding hypergraph based on a description of the logical algorithm, which describes how each physical error mechanism (e.g. a Pauli-error channel after a two-qubit gate) propagates onto the measured stabilizers [72, 77]. The hypergraph vertices correspond to the stabilizer measurement results. Each edge or hyperedge corresponds to a physical error mechanism that affects the stabilizers it connects, with an edge weight related to the probability of that error. Each hyperedge can connect stabilizers both within and between logical qubit blocks (see Fig. 2b). We then run a decoding algorithm which uses this hypergraph, along with each experimental snapshot, to find the most likely physical error consistent with the measurements. This correction is then applied in software (with the exception of Fig. 4e, which is decoded real-time).

**中文:** 为进行关联解码，我们求解给定测量综合征时最可能错误的问题。首先，根据逻辑算法描述构建解码超图，该超图描述每种物理错误机制（例如双量子比特门后的泡利错误通道）如何传播到被测稳定子[72, 77]。超图顶点对应稳定子测量结果。每条边或超边对应一种物理错误机制，它影响其连接的稳定子，边权重则与该错误的概率相关。每条超边可以连接同一逻辑量子比特码块内部以及不同码块之间的稳定子（见图2b）。随后运行解码算法，结合该超图与每次实验快照，寻找与测量结果一致的最可能物理错误。接着在软件中应用相应校正（图4e例外，该实验实时解码）。

**解读（非原文）:** 普通图的边连接两个顶点；超边可连接多个检测器，适合描述一次物理错误在多个码块中的共同后果。


---


<a id="S063"></a>

**Source:** p.15 S063 · [核对 PDF](original.pdf#page=15)

**Original:** Concretely, to construct the hypergraph for a given logical circuit, we perform the following procedure. For each logical algorithm (in this section considering only Clifford gates), we identify a set of N detectors (vertices of the hypergraph) D_i ∈ {0, 1} for i = 1, . . . , N, which are sensitive to physical errors occuring during the logical circuit. A detector is either on (1) or off (0) to indicate the presence of an error. For the general case, we let D_i = 0 if the i th stabilizer measurement matches the measurement of its backwards-propagated Pauli operator at a previous time, and 1 otherwise (the latter indicates that an error has occured). In particular, for our surface code experiments, detectors in the final projective measurement are computed by comparing the final projective measurement of the stabilizers with the value of the ancilla-based stabilizer measurement that occured before the CNOT (note that due to our state-preparation procedure, the initial stabilizer measurement is randomly ±1, but the detector is deterministically zero in the absence of noise). For our two-dimensional color code experiments, the initial stabilizers are deterministically +1, so each detector is equal to zero if the corresponding stabilizer in the final projective measurement is +1. To construct the concrete hypergraph and hyperedge weights, we then use Stim [72] to identify the probability p_j (j = 1, . . . , M) of each error mechanism E_j in the circuit using a Pauli-channel noise model with approximate experimental error rates, along with the detectors that are affected by E_j .

**中文:** 具体而言，对给定逻辑电路，我们按以下流程构建超图。对于每个逻辑算法（本节只考虑Clifford门），先确定N个检测器（超图顶点）D_i∈{0,1}，i=1,…,N，它们对逻辑电路执行期间的物理错误敏感。检测器取开启值1或关闭值0，以表示是否存在错误。在一般情况下，若第i个稳定子测量结果与其泡利算符反向传播至较早时刻时的测量结果相符，则令D_i=0，否则为1（后者表示发生了错误）。特别地，在表面码实验中，最终投影测量的检测器，是将稳定子的最终投影测量结果与CNOT之前基于辅助量子比特的稳定子测量值比较而计算的（由于态制备流程，初始稳定子测量随机为±1，但无噪声时检测器确定为0）。对于二维颜色码实验，初始稳定子确定为+1，因此最终投影测量中相应稳定子若为+1，检测器就等于0。接着，为构建具体超图及其超边权重，我们采用近似实验错误率的泡利通道噪声模型，利用Stim[72]确定电路中每种错误机制E_j的概率p_j（j=1,…,M），以及E_j影响的检测器。

**解读（非原文）:** 检测器表示相对于应有演化的稳定子变化，而非稳定子是否单纯等于−1；表面码制备的初始随机符号必须被正确追踪。


---


<a id="S064"></a>

**Source:** p.15 S064 · [核对 PDF](original.pdf#page=15)

**Original:** To find the most likely physical error, we encode it as the optimal solution of a mixed-integer program, a canonical problem in optimization with commercial solvers readily available [78], similar to prior work in Ref. [79]. We associate each error mechanism E_j with a binary variable that is equal to one if that error occured, and zero otherwise. Our goal is then to find the error assignment {0,1}^M with maximum total error probability (alternatively, the error with the minimum total weight, where the weight of error i is w_i = log[(1 − p_i)/p_i]), subject to the constraint that the error is consistent with the measured detectors. To be consistent with the measured detectors, the parity of the error variables for all the hyperedges connected to a given detector should match the parity of that detector. Concretely, let f be a map from each detector D_i to the subset of error mechanisms that flip its parity. The most likely error is then the optimal solution to the following mixed-integer program: 
maximize ∑_{j=1}^{M} [log(p_j) E_j + log(1−p_j)(1−E_j)]
subject to ∑_{E_j∈f(D_i)} E_j − 2K_i = D_i, ∀i=1,…,N
E_j ∈ {0,1}, ∀j=1,…,M
K_i ∈ ℤ_{≥0}, ∀i=1,…,N

**中文:** 为找到最可能的物理错误，我们将其编码为混合整数规划的最优解；混合整数规划是优化领域的标准问题，已有现成商业求解器[78]，该方法与文献[79]相似。为每种错误机制E_j关联一个二元变量：该错误发生时取1，否则取0。我们的目标是在与测得检测器一致的约束下，找到总错误概率最大的错误赋值{0,1}^M（等价地，找到总权重最小的错误，其中第i种错误的权重为w_i=log[(1−p_i)/p_i]）。为与测得的检测器一致，连接某个检测器的所有超边所对应错误变量的奇偶性，应与该检测器的奇偶性相符。具体地，令f将每个检测器D_i映射到会翻转其奇偶性的错误机制子集。最可能错误就是下列混合整数规划的最优解：

最大化 ∑_{j=1}^{M}[log(p_j)E_j+log(1−p_j)(1−E_j)]；
约束 ∑_{E_j∈f(D_i)}E_j−2K_i=D_i，∀i=1,…,N；
E_j∈{0,1}，∀j=1,…,M；
K_i∈ℤ_{≥0}，∀i=1,…,N。

**解读（非原文）:** 目标函数对应独立错误机制赋值概率的对数；整数K_i将“模2等于检测器值”的奇偶约束改写成线性约束。


---


<a id="S065"></a>

**Source:** p.15 S065 · [核对 PDF](original.pdf#page=15)

**Original:** The objective function evaluates to the logarithm of the probability of the assigned error configuration, and each variable K_i ensures that the sum of the error variables in f(D_i) matches D_i, modulo 2. Finally, we solve the mixed-integer program to optimality using Gurobi, a state-of-the-art solver [78], and apply the correction string associated with the error indices j for which E_j = 1 in the optimal assignment. We explore this correlated decoding in more detail, including its consequences on error-corrected circuits and the asymptotic runtimes of different decoders, in Ref. [80]. See Methods sections Surface code and its implementation and Correlated decoding in the surface code for additional discussion on the surface code in particular.

**中文:** 目标函数的值等于所赋错误配置概率的对数，每个变量K_i确保f(D_i)中错误变量的和在模2意义下与D_i相同。最后，使用先进求解器Gurobi[78]将混合整数规划求解至最优，并对最优赋值中E_j=1的错误索引j，应用相应的校正算符串。文献[80]将更详细地研究关联解码，包括它对纠错电路的影响以及不同解码器的渐近运行时间。有关表面码的进一步讨论，见方法中的“表面码及其实现”和“表面码中的关联解码”两节。

**解读（非原文）:** 求解的是最可能错误配置，并非显式求和所有具有相同逻辑后果的错误配置；二者概念上应区分。


---


<a id="sec-17"></a>

## 直接保真度估计与层析 / Direct fidelity estimation and tomography


<a id="S066"></a>

**Source:** p.15 S066 · [核对 PDF](original.pdf#page=15)

**Original:** Direct fidelity estimation and tomography

**中文:** 直接保真度估计与层析

**解读（非原文）:** 逻辑门集合限制测量方式，因此用稳定子群期望值重构目标态保真度。


---


<a id="S067"></a>

**Source:** p.15 S067 · [核对 PDF](original.pdf#page=15)

**Original:** One challenge with logical qubit circuits is that convenient probes that are accessible with physical qubits may no longer be accessible. The GHZ state studied here provides such an example, since conventional parity oscillation measurements cannot be performed [81]. Instead, we use a technique known as direct fidelity estimation [39], which can be understood as follows. The target state ψ is the simultaneous eigenstate of the N stabilizer generators {S_i}, and so the projector onto the target state is |ψ⟩⟨ψ| = ∏_{i=1}^{N}(S_i + 1)/2 (which is 1 if S_i = 1 ∀i, and 0 otherwise). One can thereby directly measure fidelity by measuring the expectation values of all terms in this product, which in other words refers to measuring the expectation values of all elements of the stabilizer group given by the exponentially many products of all the S_i. The logical GHZ fidelity is defined as the average expectation value of all measured elements of the stabilizer group. With our 4-qubit GHZ state, with 4 stabilizer generators {XXXX, ZZII, IZZI, IIZZ}, the 16-element stabilizer group is given by all possible products: {IIII, ZZII, IZZI, IIZZ, ZIIZ, IZIZ, ZIZI, ZZZZ, XXXX, XYYX, YXXY, XXYY, YYXX, YXYX, XYXY, YYYY }. We measure the expectation values of all 16 of these operators; for each element, we simply rotate each logical qubit into the appropriate logical basis and then calculate the average parity of the four logical qubits in this measurement configuration. We then directly average all 16 elements equally (with appropriate signs, as as some of the stabilizer products should have -1 values), and in this way compute the logical GHZ state fidelity. This is an exact measurement of the logical state fidelity [39]. Scaling to larger states can be achieved by measuring elements of the stabilizer group at random [39]. To perform full tomography in Fig. 3e, we measure in all 3⁴ = 81 bases, thereby measuring the expectation values of all 256 logical Pauli strings, and reconstruct the density matrix by solving the system of equations with optimization methods.

**中文:** 逻辑量子比特电路的一个挑战是，物理量子比特可方便使用的探测方法，在逻辑层面可能不再可用。这里研究的GHZ态就是一个例子，因为无法执行常规奇偶振荡测量[81]。我们改用称为直接保真度估计的技术[39]，其原理如下：目标态ψ是N个稳定子生成元{S_i}的共同本征态，因此目标态上的投影算符为|ψ⟩⟨ψ|=∏_{i=1}^{N}(S_i+1)/2（若所有S_i均为1，该式为1，否则为0）。因此，测量该乘积展开后所有项的期望值，即可直接测量保真度；换言之，就是测量由所有S_i的指数多个乘积构成的稳定子群中全部元素的期望值。逻辑GHZ保真度定义为所有已测稳定子群元素期望值的平均。对于我们的4量子比特GHZ态，四个稳定子生成元为{XXXX, ZZII, IZZI, IIZZ}，其16元素稳定子群由全部可能乘积给出：{IIII, ZZII, IZZI, IIZZ, ZIIZ, IZIZ, ZIZI, ZZZZ, XXXX, XYYX, YXXY, XXYY, YYXX, YXYX, XYXY, YYYY}。我们测量上述全部16个算符的期望值；对每个元素，只需将各逻辑量子比特旋转到相应逻辑基，再计算该测量配置下四个逻辑量子比特的平均奇偶性。随后对全部16个元素直接等权平均（赋予恰当符号，因为某些稳定子乘积应带−1值），据此计算逻辑GHZ态保真度。这是逻辑态保真度的精确测量[39]。通过随机测量稳定子群元素，可将方法扩展到更大规模的态[39]。为实现图3e中的完整层析，我们在全部3⁴=81个基中测量，从而获得全部256个逻辑泡利串的期望值，并使用优化方法求解方程组以重构密度矩阵。

**解读（非原文）:** 群元素列表省略了部分泡利串的负号，作者明确要求平均时补上相应符号；保真度估计不需要完整层析，后者测量集合更大。


---


<a id="sec-18"></a>

## 可调阈值错误检测 / Sliding-scale error detection


<a id="S068"></a>

**Source:** p.15 S068 · [核对 PDF](original.pdf#page=15)

**Original:** Sliding-scale error detection

**中文:** 可调阈值错误检测

**解读（非原文）:** 后选择阈值控制接收率和结果质量之间的折中；可与纠错同时使用。


---


<a id="S069"></a>

**Source:** p.15,16 S069 · [核对 PDF](original.pdf#page=15)

**Original:** Here we provide additional information about the sliding-scale error detection protocol applied for Figs. 3,5,6. Typically, error detection refers to discarding (or postselecting) measurements where any stabilizer errors occured. In the context of an algorithm, however, discarding the result of an entire algorithm if just one physical qubit error occurred may be too wasteful, and one may want to only discard measurements where many physical qubits fail and the probability of algorithm success is greatly reduced. For this reason, for the algorithms here we explore error detection on a sliding-scale, where one can set a desired “confidence threshold”, where based on the syndrome outcomes one determines whether to accept a given measurement. Sliding this confidence threshold enables a continuous trade-off (in data analysis) between the fidelity of the algorithm and the acceptance probability. When sliding-scale error detection is applied, in all applicable cases we also apply error correction to return to the codespace.

**中文:** 这里补充说明图3、5、6使用的可调阈值错误检测协议。通常，错误检测指丢弃出现任意稳定子错误的测量结果（即进行后选择）。但在算法情境下，只因发生一个物理量子比特错误就丢弃整个算法的结果，可能过于浪费；人们或许只想丢弃许多物理量子比特失效、算法成功概率显著降低的测量。因此，对于这里的算法，我们探索了可调阈值的错误检测：设置所需的“置信度阈值”，依据综合征结果判断是否接收某次测量。调节该置信度阈值，即可在数据分析中连续权衡算法保真度与接收概率。采用这种可调阈值错误检测时，在所有适用情况下，我们也执行纠错，使状态回到码空间。

**解读（非原文）:** 此处不是只做检测而不纠错：作者明确说明适用时同时纠错；后选择只是决定哪些实验结果被纳入统计。


---


<a id="S070"></a>

**Source:** p.16 S070 · [核对 PDF](original.pdf#page=16)

**Original:** We apply such a sliding-scale error detection for the color-code logical GHZ fidelity measurements in Fig. 3d. One possible method would be to discard measurements based on the number of detected stabilizer errors. However, this is suboptimal, both because on the color code a single physical qubit error can result from anywhere between 1 and 3 stabilizer errors, and also because errors deterministically propagate between codes during the transversal CNOT gates, such that a single physical error on one code can lead to detected errors on all codes, but which are still all correctable errors. As such, we perform the sliding-scale error detection utilizing the correlated decoding technique, and set the confidence threshold as a threshold weight of the overall correction weight on the decoding hypergraph. For example, in the color code GHZ experiment, a stabilizer error on all 4 logical qubits which is just consistent with a single physical qubit error that propagated to all 4 logical qubits, is in fact a low-weight (or, high-probability) error as it corresponds to just a single physical qubit error. If the weight of hypergraph correction (inversely related to log of the probability that a given error mechanism would have occurred leading to the observed syndrome outcome) is below the cut-off threshold weight, then the measurement is accepted; otherwise, it is rejected. For each threshold we then calculate the average algorithm result (y-axis of Fig. 3d), as well as the fraction of accepted data (x-axis of Fig. 3d).

**中文:** 我们将这种可调阈值错误检测用于图3d的颜色码逻辑GHZ保真度测量。一种可行方法是依据检测到的稳定子错误数丢弃测量结果，但这并非最优：一方面，颜色码中一个物理量子比特错误可以造成1至3个稳定子错误；另一方面，横向CNOT门会在码块之间确定地传播错误，使一个码块中的单个物理错误导致所有码块都出现被检测到的错误，但这些错误仍全部可以校正。因此，我们利用关联解码技术执行可调阈值错误检测，并将置信度阈值设为解码超图上总校正权重的阈值。例如，在颜色码GHZ实验中，全部4个逻辑量子比特上的稳定子错误，如果恰好与一个传播到全部4个逻辑量子比特的单一物理量子比特错误一致，那么它实际上是低权重（即高概率）错误，因为其根源只是一个物理量子比特错误。如果超图校正权重（与导致观测综合征结果的某种错误机制发生概率的对数呈反向关系）低于截断权重阈值，则接收该测量，否则拒绝。对于每个阈值，我们计算算法结果的平均值（图3d纵轴）及被接收数据的比例（图3d横轴）。

**解读（非原文）:** 四个码块同时报告错误未必代表四次独立错误；超图校正权重利用传播关系把它识别为一次较可能的错误。


---


<a id="S071"></a>

**Source:** p.16 S071 · [核对 PDF](original.pdf#page=16)

**Original:** In Fig. 5 with [[8,3,2]] codes, for 3, 6, 24, and 48 logical qubits we apply our sliding-scale detection simply as given by the total number of stabilizer errors detected, although as illustrated above this can likely be improved by considering which stabilizer error patterns are more likely to cause an algorithmic failure. For the 12 logical qubits, in order to have a more fine-grained sliding-scale, for each of the 2⁴ = 16 possible stabilizer outcomes we calculate the XEB to rank the likelihood that each of the observed stabilizer outcomes leads to an algorithmic failure, and then use this ranking when deciding whether a given measurement is above/below the cut-off threshold. In Fig. 6b we set the threshold by the number of stabilizer errors, and in Fig. 6d, to have more fine-grained sliding-scale information we take different subsets of stabilizer outcome events that are all below the threshold of allowed number of stabilizer errors, and calculate the y-axis (Pauli expectation value) and x-axis (purity) for all of them. Broadly, there are many ways to perform this sliding-scale error detection, and this can be useful both as continuous trade-offs between fidelity and acceptance probability, as well as for use in techniques such as zero-noise extrapolation in data analysis (Fig. 6d).

**中文:** 图5中使用[[8,3,2]]码时，对于3、6、24和48个逻辑量子比特，我们简单地以检测到的稳定子错误总数实现可调阈值检测；不过，正如上文所示，考虑哪些稳定子错误图案更容易导致算法失败，很可能还能改善这一方法。对于12个逻辑量子比特，为获得更精细的阈值调节，我们对2⁴=16种可能的稳定子结果分别计算XEB，以排序每一种观测稳定子结果导致算法失败的可能性，再按这一排序判断测量结果位于截断阈值之上还是之下。图6b按稳定子错误数量设置阈值；图6d中，为得到更精细的可调阈值信息，我们取稳定子结果事件的不同子集，这些事件均低于允许稳定子错误数的阈值，并分别计算所有子集对应的纵轴（泡利期望值）和横轴（纯度）。一般而言，可调阈值错误检测有多种实施方法，既可用于在保真度和接收概率之间连续权衡，也可用于数据分析中的零噪声外推等技术（图6d）。

**解读（非原文）:** 不同图采用的阈值评分并不完全相同：包括错误计数、超图权重及基于XEB的结果排序，读图时应逐一对应。


---


<a id="sec-19"></a>

## 量子纠错方法概述 / Overview of QEC methods


<a id="S072"></a>

**Source:** p.16 S072 · [核对 PDF](original.pdf#page=16)

**Original:** Overview of QEC methods

**中文:** 量子纠错方法概述

**解读（非原文）:** 下面解释码距、容错及不同编码在本实验中的适用范围。


---


<a id="S073"></a>

**Source:** p.16 S073 · [核对 PDF](original.pdf#page=16)

**Original:** Here we provide a brief overview of key QEC methods used in our work.

**中文:** 这里简要介绍本研究使用的关键量子纠错（QEC）方法。

**解读（非原文）:** 本节兼有概念说明与实验条件限定，应结合具体电路理解阈值和容错结论。


---


<a id="S074"></a>

**Source:** p.16 S074 · [核对 PDF](original.pdf#page=16)

**Original:** Code distance, decoding, and thresholds. [[n, k, d]] notation describes a code with a number of physical qubits n, a number of logical qubits k, and a code distance d. The code distance d sets how many errors a code can detect or correct. The code distance is the minimum Hamming distance between valid codewords (logical states), i.e. the weight of the smallest logical operator [82]. In the case of the two-dimensional surface and color codes studied here, d is equivalent to the linear dimension of the system [24].

**中文:** 码距、解码与阈值。[[n,k,d]]记号描述一种含n个物理量子比特、k个逻辑量子比特、码距为d的编码。码距d决定编码能检测或校正多少错误。码距是有效码字（逻辑态）之间的最小汉明距离，即最小逻辑算符的权重[82]。对于这里研究的二维表面码和颜色码，d等同于系统的线性尺度[24]。

**解读（非原文）:** 量子编码中的最小逻辑算符权重给出码距；物理量子比特数与线性尺度的关系取决于编码几何。


---


<a id="S075"></a>

**Source:** p.16 S075 · [核对 PDF](original.pdf#page=16)

**Original:** Following this definition, quantum codes of distance d can detect any arbitrary error of weight up to d − 1. Such errors cause stabilizer violations, indicating that errors occurred. Postselecting on the results with no such stabilizer violations corresponds to performing error detection, which protects the quantum information up to d − 1 errors at the cost of postselection overhead. Conversely, codes can correct fewer errors than they detect (but without any postselection overhead). The correction procedure brings the system back to the closest logical state (codeword); thus, if more than d/2 errors occur, the resulting state may be closer to a codeword different from the initial one, resulting in a logical error [82]. For this reason, codes of distance d can correct any arbitrary error of weight up to (d−1)/2 (rounded down if d is even [24]). The process of decoding refers to analyzing the observed pattern of errors and determining what correction to apply to return back to the original code state and undo the physical errors created. In many cases, such as with the 2D surface and color codes, one does not need to apply the correction in hardware (physically flipping the qubits); instead it is sufficient to undo an unintended X_L/Z_L operator that was applied by hardware errors by simply applying a “software” X_L/Z_L operator [24], also described as Pauli frame tracking [83].

**中文:** 按照这一定义，码距为d的量子编码可检测任意权重不超过d−1的错误。这些错误引起稳定子违背，表明出现了错误。仅后选择没有此类稳定子违背的结果，就对应执行错误检测；它以增加后选择开销为代价，保护量子信息免受最多d−1个错误的影响。相反，编码能够校正的错误数少于其能够检测的错误数，但不需要任何后选择开销。校正过程将系统带回最近的逻辑态（码字）；因此，若出现超过d/2个错误，所得状态可能更接近另一个不同于初始码字的码字，从而发生逻辑错误[82]。因此，码距为d的编码可校正任意权重不超过(d−1)/2的错误（若d为偶数则向下取整[24]）。解码指分析观测到的错误图案，确定应施加何种校正，以回到原有码态并撤销已产生的物理错误。在许多情况下，例如二维表面码和颜色码，不需要在硬件中施加校正（实际翻转量子比特）；只需在软件中施加X_L/Z_L算符，撤销硬件错误无意中施加的X_L/Z_L算符即可[24]，这也称为泡利标架追踪[83]。

**解读（非原文）:** 检测能力d−1与任意纠错能力⌊(d−1)/2⌋不同；软件泡利标架改变结果解释，不要求每次都实际施加物理门。


---


<a id="S076"></a>

**Source:** p.16 S076 · [核对 PDF](original.pdf#page=16)

**Original:** As the size of an error correcting code and the corresponding code distance is increased, so are the opportunities for errors to occur as the number of physical qubits increases. This leads to a threshold behavior in quantum error correction: if the density of errors p is above a (possibly circuit-dependent) characteristic error rate p_th, then increasing code distance will worsen performance. However, if p < p_th, then increasing code distance will improve performance [24]. Theoretically, since one requires (d + 1)/2 errors to create a logical error, the logical error rate will be exponentially suppressed as ∝ (p/p_th)^((d+1)/2) at sufficiently low error rates [24]. The performance improvement with increasing code distance, observed for the preparation and entangling operation in Fig. 2, implies that we surpass the threshold of this circuit. We note that in this regime, improving fidelities by e.g. a factor of 2x can then lead to an error reduction of 2⁴ = 16x for the distance-7 code studied, and further exponential suppression with increasing code distance. This rapid suppression of errors with reduced error rate and increased code distance is the theoretical basis for realizing large-scale computation. We emphasize that thresholds can be circuit-dependent, as discussed in detail in the surface code section below.

**中文:** 随着纠错码规模及相应码距增加，物理量子比特数增加，错误发生的机会也随之增多。这导致量子纠错中的阈值行为：若错误密度p高于某个特征错误率p_th（该值可能取决于电路），增大码距反而会降低性能；但若p<p_th，增大码距就会改善性能[24]。理论上，由于至少需要(d+1)/2个错误才会形成逻辑错误，在足够低的错误率下，逻辑错误率将按∝(p/p_th)^((d+1)/2)受到指数抑制[24]。图2中制备与纠缠操作的性能随码距增加而改善，意味着我们跨过了该电路的阈值。需注意，在这一工作区间，例如将保真度改善2倍，可使所研究码距7编码的错误减少2⁴=16倍；继续增大码距则可获得进一步的指数抑制。降低错误率并增加码距所带来的这种快速错误抑制，是实现大规模计算的理论基础。我们强调，阈值可能取决于具体电路，下文的表面码一节将详细讨论。

**解读（非原文）:** 原文“保真度改善2倍”结合标度式应理解为物理错误率约减半，而非保真度数值直接翻倍；这里展示的是特定制备加纠缠电路的阈值趋势。


---


<a id="S077"></a>

**Source:** p.16 S077 · [核对 PDF](original.pdf#page=16)

**Original:** Fault-tolerance and transversal gates. A common definition of fault-tolerance in quantum circuits [82] (which we use in this work) is that a weight-1 error (i.e. an error affecting one physical qubit), cannot propagate into a weight-2 error (now affecting two physical qubits) within a logical block. This property implies that errors cannot spread within a logical block, and thereby prevents a single error from growing uncontrollably and causing a logical error.

**中文:** 容错与横向门。量子电路中一种常用的容错定义[82]（也是本研究采用的定义）是：权重1错误（即只影响一个物理量子比特的错误）不能在同一个逻辑码块内传播为权重2错误（即影响两个物理量子比特）。这一性质意味着错误不能在逻辑码块内部扩散，从而避免一个错误失控增长并导致逻辑错误。

**解读（非原文）:** 作者采用以码块内部错误传播为核心的容错定义；跨码块传播本身并不自动违反这一定义。


---


<a id="S078"></a>

**Source:** p.16,17 S078 · [核对 PDF](original.pdf#page=16)

**Original:** Distance-3 codes, which are of significant historical importance [3, 84], can correct any weight-1 error. Fault-tolerance is particularly important for these codes, since otherwise a weight-1 error can lead to a weight-2 error and thereby cause a logical fault. An important characteristic of a fault-tolerant circuit that uses distance-3 codes [82] is that (in the low error rate regime), physical errors of probability p lead to logical errors with probability ∝ p² . We emphasize that the notion of fault-tolerance refers to circuit structuring to control propagation of errors, but a circuit can be fault-tolerant with low fidelity, or non-fault-tolerant with high fidelity. For example, even if a weight-1 error can lead to a weight-2 error, but the code has high distance, or if this error propagation sequence is possible but highly unlikely, then this property may not be of practical importance (for this reason definitions of fault-tolerance may vary). In practice, the goal of QEC is to execute specific algorithms with high fidelity, and fault-tolerant structuring of a circuit is one of many tools in the design and execution of high-fidelity logical algorithms.

**中文:** 具有重要历史意义的码距3编码[3, 84]能够校正任意权重1错误。容错对这些编码尤其重要，否则一个权重1错误就可能变成权重2错误，从而导致逻辑故障。使用码距3编码的容错电路具有一个重要特征[82]：在低错误率区间，概率为p的物理错误会导致概率∝p²的逻辑错误。我们强调，容错概念指通过电路结构控制错误传播，但电路可能容错而保真度低，也可能不容错而保真度高。例如，即使一个权重1错误可导致权重2错误，但若编码码距很大，或该错误传播序列虽有可能却极不容易发生，这一性质可能并不具有实际重要性（因此容错定义可能有所差异）。实践中，QEC的目标是高保真地执行特定算法，而电路的容错结构只是设计和执行高保真逻辑算法的多种工具之一。

**解读（非原文）:** p²标度是低物理错误率下的性质，不能单由“容错”二字推断当前实验保真度很高。


---


<a id="S079"></a>

**Source:** p.17 S079 · [核对 PDF](original.pdf#page=17)

**Original:** Transversal gates, defined here as being composed of independent gates on the qubits within the code block (i.e., entangling gates are not performed between qubits within the same code block) [42], constitute a direct approach to ensure fault-tolerant structuring of a logical algorithm. Since transversal gates imply performing independent operations on the physical constituents of a code block, errors cannot spread within the block, and fault-tolerance is guaranteed. In the present work, all logical circuits we realize (following the logical state preparation) are fault-tolerant, as all logical operations we perform are transversal. Note, in particular, that even though the transversal CNOT allows errors to propagate between code blocks, this is still fault-tolerant as it does not lead to a higher weight error within the block, and thereby a single physical error can neither lead to a logical failure nor an algorithmic failure. Importantly, the large family of codes referred to as Calderbank-Shor-Steane (CSS) codes all have a transversal CNOT [2], all of which can be implemented with the single-step, parallel-transport approach here.

**中文:** 这里将横向门定义为由码块内各量子比特上的独立门构成的操作，即不在同一码块内的量子比特之间执行纠缠门[42]；它为确保逻辑算法具有容错结构提供了直接方法。由于横向门对码块的各物理组成部分执行独立操作，错误无法在码块内部扩散，因此保证了容错性。本研究实现的全部逻辑电路（逻辑态制备之后的部分）都是容错的，因为执行的全部逻辑操作均为横向操作。特别需注意，尽管横向CNOT允许错误在码块之间传播，它仍然是容错的，因为不会在码块内部产生更高权重的错误，因此单个物理错误既不能导致逻辑失败，也不能导致算法失败。重要的是，称为Calderbank–Shor–Steane（CSS）码的一大类编码都具有横向CNOT[2]，均可用本文的单步并行输运方法实现。

**解读（非原文）:** 容错声明明确从逻辑态制备之后算起；横向门中的独立性是对同一码块内不同物理比特而言。


---


<a id="S080"></a>

**Source:** p.17 S080 · [核对 PDF](original.pdf#page=17)

**Original:** Although all the logical circuits we implement are fault-tolerant, the logical qubit state preparation is fault-tolerant for our d = 3 color code (Figs. 3,4) and d = 3 surface code (part of Fig. 2), but is non-fault-tolerant for the state preparation of our d = 5, 7 surface codes and [[8,3,2]] codes. Thus, all of our experiments with the d = 3 color codes are fault-tolerant from beginning to end, and so the entire algorithm is fault-tolerant and theoretically has a failure probability that scales as p² . However, we note that having a fault-tolerant algorithm also does not imply that errors do not build up during execution of the circuit. For this reason deep circuits require repetitive error correction [6, 85] to constantly remove errors and continuously benefit from the, e.g., p² suppression.

**中文:** 虽然实现的全部逻辑电路都是容错的，但在逻辑量子比特态制备方面，d=3颜色码（图3、4）和d=3表面码（图2的一部分）采用容错制备，而d=5、7表面码和[[8,3,2]]码的态制备并不容错。因此，d=3颜色码的全部实验从头至尾均为容错，整个算法也是容错的，理论失效概率按p²标度。但拥有容错算法并不意味着执行电路时错误不会累积。因此，深电路需要反复纠错[6, 85]，持续移除错误，才能持续享有例如p²抑制带来的好处。

**解读（非原文）:** 这是全文的重要边界：d=3颜色码实验可称全程容错；更大码距表面码及[[8,3,2]]码不能把态制备也一并称为容错。


---


<a id="S081"></a>

**Source:** p.17 S081 · [核对 PDF](original.pdf#page=17)

**Original:** Our logical GHZ state theoretically has a failure probability scaling as p² . Nevertheless, the error build-up (increasing p) during the operations of the circuit and the spreading of errors through transversal gates, limits our logical GHZ fidelity to 72%. This is consistent with numerical modeling. Similar to the surface code modeling (ED Fig. 4) we use empirical error rates consistent with 99.4% two-qubit gate fidelity as well as roughly 4% data qubit decoherence error (including SPAM) over the entire circuit. We simulate the experimental circuit (including the FT state preparation with the ancilla logical flag) and measurements of all 16 elements of the stabilizer group (see direct fidelity estimation section), and extract a simulated logical GHZ fidelity of 79%. This is slightly higher than our measured 72% logical GHZ fidelity, possibly originating from imperfect experimental calibration. This modeling indicates that our logical GHZ fidelity is limited by residual physical errors, which will be reduced quadratically as p² with reduction in physical error rate p, in particular by reducing residual single-qubit errors which were larger during this measurement and are dominating the error budget here.

**中文:** 我们的逻辑GHZ态理论上具有按p²标度的失效概率。然而，电路操作中的错误累积（p增大）及错误通过横向门的传播，将逻辑GHZ保真度限制在72%。这与数值建模一致。类似表面码建模（扩展数据图4），我们采用的经验错误率对应99.4%的双量子比特门保真度，以及整个电路中约4%的数据量子比特退相干错误（包含SPAM）。我们模拟实验电路（包括使用辅助逻辑旗标的容错态制备），以及稳定子群全部16个元素的测量（见直接保真度估计一节），得到模拟逻辑GHZ保真度79%。这一结果略高于测得的72%，可能源于实验校准不完美。建模表明，逻辑GHZ保真度受剩余物理错误限制；降低物理错误率p可使这些错误按p²二次下降，尤其应降低残余单量子比特错误，它们在这次测量中较大，主导了此处的误差预算。

**解读（非原文）:** 79%是采用经验噪声模型所得模拟值，72%是实验测量值；容错抑制不等于错误不会随深度累积。


---


<a id="S082"></a>

**Source:** p.17 S082 · [核对 PDF](original.pdf#page=17)

**Original:** Surface code and its implementation. In 2D planar architectures, such as those associated with superconducting qubits [6, 85], stabilizer measurement is the most important building block of error-corrected circuits [24]. In such systems, stabilizers need to be constantly measured in order to correct qubit dephasing and increase coherence time, as demonstrated recently [6]. Logic operations are implemented by changing stabilizer measurement patterns, enabling realization of techniques such as braiding [24] and lattice surgery [86]. Similar techniques can be used to move logical degrees of freedom in order to implement nonlocal logical gates [23]. Due to this gate execution strategy, d rounds of stabilizer measurement are required for each entangling gate for ensuring fault-tolerance [24].

**中文:** 表面码及其实现。在二维平面架构中，例如超导量子比特所采用的架构[6, 85]，稳定子测量是纠错电路最重要的构建单元[24]。这类系统需要不断测量稳定子，以校正量子比特退相位并延长相干时间，近期已有演示[6]。通过改变稳定子测量图案来实现逻辑操作，可以实现编织[24]、晶格手术[86]等技术。类似技术也可移动逻辑自由度，以实现非局域逻辑门[23]。由于采用这种门执行策略，为保证容错，每个纠缠门需要进行d轮稳定子测量[24]。

**解读（非原文）:** d轮测量的论述针对这里描述的二维局域门执行策略，不能直接当作所有编码门的统一要求。


---


<a id="F010"></a>

**Source:** p.27 F010 · [核对 PDF](original.pdf#page=27)

<a id="C010"></a>

**Placed near:** [S082](#S082)

![ed4](assets/ed4.png)

**Original:** Extended Data Fig. 4. Additional surface code data. a, Depiction of Bell state circuit and d = 7 surface codes. b, Diagram showing the transversal CNOT and physical error propagation rules. c, Covariance of the 48 measured stabilizers in both bases. The correlations near the diagonal corresponds to adjacent stabilizers within each block. Strong correlations are also observed with the stabilizers of the other block due to the error propagation in the transversal CNOT. d, Bell pair infidelity upper bound (as opposed to estimated Bell pair error in Fig. 2d of Main Text, see Methods text), showing improvement with increasing code distance. e, Probability of no detected error for each of the 96 measured stabilizers, showing agreement when compared to the theoretical values from empirically chosen error rates (experiment average = 77%, theory average = 82%). Note that X basis logical 1 and Z basis logical 2 have higher stabilizer error probability due to the error propagation in the transversal CNOT (reducing expectation values relative to if the transversal CNOT is not performed). f, Using the empirical error rates that correspond to data-theory agreement for the measured stabilizers in e, our simulations for improvement in Bell pair error, as a function of code distance, are in good agreement with experiments. The empirical error rates used are consistent with the 99.3% two-qubit gate fidelity, measured for this larger array, as well as the roughly 4% data qubit decoherence error (integrated over the entire circuit and measured by Ramsey method). These dephasing error rates are dominated by a complex moving sequence as we prepare the two surface codes in a serial fashion (see Supplementary Movie), and would be significantly smaller for a repetitive error correction experiment.

**中文:** 扩展数据图4｜补充表面码数据。a，Bell 态电路及 d = 7 表面码的示意图。b，横向 CNOT 与物理错误传播规则示意图。c，在两种基下测得的48个稳定子的协方差。对角线附近的关联对应于每个码块内相邻的稳定子。由于横向 CNOT 中的错误传播，也可观察到与另一码块稳定子之间的强关联。d，Bell 对不保真度的上界（区别于正文图2d估计的 Bell 对错误，见方法部分），显示其随码距增大而改善。e，96个实测稳定子中每个稳定子未检出错误的概率，与采用经验选择错误率计算的理论值比较时表现一致（实验平均值 = 77%，理论平均值 = 82%）。注意，由于横向 CNOT 中的错误传播，X 基下逻辑量子比特1和 Z 基下逻辑量子比特2的稳定子错误概率更高（相对于不执行横向 CNOT 的情况，其期望值降低）。f，使用与e中实测稳定子理论—实验一致性相对应的经验错误率，我们模拟得到的 Bell 对错误随码距改善的趋势与实验吻合良好。这些经验错误率与在这一较大阵列上测得的99.3%双量子比特门保真度，以及约4%的数据量子比特退相干错误（对整个电路积分，并用 Ramsey 方法测量）一致。这些退相位错误率主要由串行制备两个表面码时复杂的移动序列所决定（见补充视频）；在重复纠错实验中，这些错误率会小得多。

**解读（非原文）:** 区分Bell对错误估计和不保真度上界；非对角的跨块稳定子协方差支持利用CNOT传播关系进行关联解码。


---


<a id="S083"></a>

**Source:** p.17 S083 · [核对 PDF](original.pdf#page=17)

**Original:** Neutral atom quantum computers feature different challenges and opportunities. Specifically, they feature long qubit coherence times (T_2 > 1s), which can be further increased to the scale of 10 - 100s with well-established techniques [68]. By using the storage zone, qubits can be idly, safely stored for long periods without repeated stabilizer measurements. Hence, from a practical perspective increasing qubit coherence by using a logical encoding does not provide immediate gains in improving quantum algorithms, and the gains will be from improving the fidelity of entangling operations. Moreover, logic gates and qubit movement do not have to be performed with stabilizer measurements. Instead, they can be executed with nonlocal atom transport and transversal gates. Since such transveral gates are intrinsically fault-tolerant, they do not necessarily require d rounds of correction after each operation. Even syndrome measurement may be better executed in certain cases by techniques such as Steane error correction [76] (similar to our ancilla logical flag with color codes as used in Fig. 3) as opposed to repeated stabilizer measurement. For these reasons, the transversal CNOT is among the most important building blocks in error-corrected circuits. Hence, we here focus on improving the transversal CNOT by scaling code distance.

**中文:** 中性原子量子计算机面临不同的挑战，也具有不同机遇。具体而言，其量子比特相干时间很长（T₂>1 s），并可通过成熟技术进一步延长至10–100 s量级[68]。借助存储区，量子比特无需反复测量稳定子，就能长期、安全地空闲存储。因此，从实际角度看，通过逻辑编码增加量子比特相干性，并不会立即改善量子算法；收益将来自纠缠操作保真度的提高。此外，逻辑门和量子比特移动不一定要通过稳定子测量完成，也可利用非局域原子输运和横向门执行。由于这类横向门本征容错，不一定需要在每次操作后进行d轮校正。甚至综合征测量在某些情况下也可能更适合采用Steane纠错等技术[76]（类似图3中颜色码所用的辅助逻辑旗标），而不是反复进行稳定子测量。因此，横向CNOT是纠错电路中最重要的构建单元之一。我们在此着重通过扩大码距改善横向CNOT。

**解读（非原文）:** 本段给出该平台选择门保真度作为重点指标的理由；它不否认深电路最终需要反复纠错。10–100 s是可借助已有技术达到的尺度，并非本文实测值。


---


<a id="S084"></a>

**Source:** p.17,18 S084 · [核对 PDF](original.pdf#page=17)

**Original:** Specifically, we use the so-called rotated surface code [6], which has code parameters [[d², 1, d]]. Our distance-7 surface codes (as drawn in Fig. 2d) are composed of 49 physical data qubits, with 24 X stabilizers (light blue squares) and 24 Z stabilizers (dark blue squares), and 1 encoded logical qubit described by anticommuting weight-7 operators, the horizontally oriented X_L and the vertically oriented Z_L. The X and Z stabilizers commute with the X_L and Z_L logical operators, allowing one to measure the stabilizers without disturbing the underlying logical degrees of freedom. In our experiments, we prepare one surface code in |+L⟩ and one surface code in |0L⟩. In the first code, this is realized by preparing all physical data qubits in |+⟩, thereby preparing an eigenstate of X_L and the 24 X stabilizers, and then projectively measuring the 24 Z stabilizers with 24 ancilla qubits (Fig. 2d red dots) using four entangling gate pulses [24]. The second code is prepared similarly, but with all physical qubits initialized in |0⟩, thus preparing an eigenstate of Z_L and the 24 Z stabilizers, and then projectively measuring the 24 X stabilizers with 24 ancillas. The CNOT is directly transversal because these two surface code blocks have the same orientation, and does not require rotation of the lattice to implement a H. The projective measurement of the ancillas defines the values of the stabilizers. During the transversal CNOT, the values of the stabilizers are copied onto the other code as well, and is tracked in software.

**中文:** 具体而言，我们采用所谓旋转表面码[6]，其编码参数为[[d²,1,d]]。码距7表面码（如图2d所绘）包含49个物理数据量子比特、24个X稳定子（浅蓝方块）、24个Z稳定子（深蓝方块），以及1个编码逻辑量子比特；后者由相互反对易、权重为7的水平方向X_L和竖直方向Z_L算符描述。X和Z稳定子与X_L、Z_L逻辑算符均对易，因此测量稳定子不会扰动底层逻辑自由度。实验中，我们将一个表面码制备在|+_L⟩，另一个制备在|0_L⟩。第一个码的制备方法是将全部物理数据量子比特置于|+⟩，由此制备X_L及24个X稳定子的共同本征态，再利用24个辅助量子比特（图2d红点）通过四个纠缠门脉冲，对24个Z稳定子进行投影测量[24]。第二个码采用类似方法，但所有物理量子比特初始化在|0⟩，从而制备Z_L及24个Z稳定子的共同本征态，然后用24个辅助量子比特投影测量24个X稳定子。由于两个表面码块方向相同，CNOT可直接横向执行，无需为了实现H而旋转晶格。辅助量子比特的投影测量确定了稳定子的取值。执行横向CNOT时，稳定子取值也复制到另一个码块，并在软件中追踪。

**解读（非原文）:** 49仅指一个码块的数据量子比特，制备还使用24个辅助量子比特；初始测量所得稳定子符号需要贯穿CNOT在软件中更新。


---


<a id="S085"></a>

**Source:** p.18 S085 · [核对 PDF](original.pdf#page=18)

**Original:** Since we only perform a single round of stabilizer measurement, our state preparation scheme is non-fault-tolerant (nFT) for the d = 5, 7 codes. Consider, for instance, the case when all stabilizers are defined as +1, and no errors are present in the system, but an ancilla measurement error in the middle of the surface code lattice yields a stabilizer measurement = -1. Correction then causes a large-weight pairing of this apparent stabilizer violation to the boundary [4]. Hence this single ancilla measurement error can lead to several data qubit errors, resulting in nFT operation. The d = 3 code initialization is a special case which does not suffer from this issue [38]. Higher-order considerations about fault-tolerance given by gate ordering during stabilizer measurement can also be considered [6].

**中文:** 由于只执行一轮稳定子测量，我们对d=5、7编码的态制备方案是非容错的（nFT）。例如，设所有稳定子都定义为+1，系统中没有错误，但表面码晶格中部的一个辅助量子比特测量错误给出稳定子测量值−1。此时校正会把这一表观稳定子违背以高权重路径配对到边界[4]。因此，单个辅助量子比特测量错误可能引起多个数据量子比特错误，形成非容错操作。d=3编码初始化是特例，不受这一问题影响[38]。还可进一步考虑稳定子测量中的门次序所导致的高阶容错问题[6]。

**解读（非原文）:** 问题在于单次错误综合征会诱使解码器施加一条长校正链，并非原本必须已有多个数据错误。


---


<a id="S086"></a>

**Source:** p.18 S086 · [核对 PDF](original.pdf#page=18)

**Original:** The effect of these nFT errors from noisy syndrome extraction is to cause X physical errors on the |+L⟩ state, and Z physical errors on the |0L⟩ state. Thus in performing just state preparation and measurement, the presence of these errors would not be directly apparent, as these errors commute with measuring the |+L⟩ in the X-basis and |0L⟩ in the Z basis. As such this circuit would not be a good benchmark of surface code state preparation. Conversely, the transversal CNOT experiment is sensitive to the various aspects of the circuit and a good probe of performance. Since we measure the Bell state in both the X_L¹X_L² and Z_L¹Z_L² bases, the nFT errors in both bases will propagate through the logical CNOT and cause errors on both logical qubits in both the X and Z bases. For these reasons, unlike a surface code SPAM measurement, this experiment is a good probe of logical performance. In fact, the effect of these nFT errors is such that if we just apply conventional decoding within each logical block, then we find that the Bell state degrades substantially with increased code distance (Fig. 2d).

**中文:** 噪声综合征提取造成的这些非容错错误，会在|+_L⟩态上引入物理X错误，并在|0_L⟩态上引入物理Z错误。因此，如果只进行态制备和测量，这些错误不会直接显现，因为它们分别与|+_L⟩的X基测量及|0_L⟩的Z基测量对易。所以，这样的电路不是检验表面码态制备的良好基准。相比之下，横向CNOT实验对电路的各方面敏感，是良好的性能探针。由于我们在X_L¹X_L²和Z_L¹Z_L²两个基中测量贝尔态，两种基中的非容错错误都会通过逻辑CNOT传播，并在X基和Z基中给两个逻辑量子比特都造成错误。因此，与表面码SPAM测量不同，这一实验能有效检验逻辑性能。事实上，这些非容错错误的影响使得：若仅在每个逻辑码块内部采用常规解码，贝尔态性能会随码距增加而显著下降（图2d）。

**解读（非原文）:** 单一基的SPAM测试可能对某类错误失明；CNOT传播和两个关联测量基共同使隐藏错误暴露出来。


---


<a id="S087"></a>

**Source:** p.18 S087 · [核对 PDF](original.pdf#page=18)

**Original:** The effects of this nFT preparation are suppressed (but are not entirely removed) by using the correlated decoding technique. For example, consider a nFT-induced apparent stabilizer violation to the left of the middle line in the lattice of the d = 7 |+L⟩ state, corresponding to a chain of 3 physical X errors to the boundary. These errors will propagate through the logical CNOT onto the second logical qubit, and affect the independent measurement of both logical qubits in the Z basis when probing the Z_L¹Z_L² stabilizer. When decoded independently, if another single X error occurs on the first block after the CNOT moving the stabilizer violation to the right of the middle line, becoming a chain of 4 X physical errors, this will cause an incorrect pairing and lead to an independent X_L¹ error on this code only and thereby corrupt the Z_L¹Z_L² stabilizer, and would correspond to a total weight-6 correction between the two codes. However, when decoded jointly with correlated decoding, these errors can be effectively decoded since they will appear on the stabilizers of both logical qubits. In this example, the lowest weight pairing would remove this chain of 3 X errors from both codes, and leave only the 1 remaining X error on the first block, which can also successfully be decoded (total pairing weight here is only 2). Our correlated decoding technique is thus essential to our observation of improved Bell performance with code distance.

**中文:** 关联解码技术抑制了这种非容错制备的影响，但没有完全消除它。例如，考虑d=7的|+_L⟩态晶格中线左侧一个由非容错过程引起的表观稳定子违背，它对应通向边界的一条包含3个物理X错误的链。这些错误会通过逻辑CNOT传播到第二个逻辑量子比特，并在探测Z_L¹Z_L²稳定子时，影响两个逻辑量子比特各自的Z基测量。独立解码时，如果CNOT之后第一个码块又发生一个X错误，将稳定子违背移至中线右侧，成为包含4个物理X错误的链，就会造成错误配对，仅在该码块产生独立的X_L¹错误，从而破坏Z_L¹Z_L²稳定子；两个编码合计的校正权重将为6。然而，使用关联解码进行联合解码时，由于这些错误会同时出现在两个逻辑量子比特的稳定子上，因此可以有效解码。在这个例子中，最低权重配对将从两个编码中去除那条3个X错误的链，只在第一个码块留下1个X错误；这个错误也能成功解码（这里的总配对权重仅为2）。因此，关联解码技术对观察到贝尔态性能随码距提高而改善至关重要。

**解读（非原文）:** 联合解码的权重按底层错误机制及共同传播解释计算，不能简单等同于两个码块上被翻转的数据比特总数。


---


<a id="S088"></a>

**Source:** p.18 S088 · [核对 PDF](original.pdf#page=18)

**Original:** Finally, we elaborate on our evaluation of Bell pair error. Bell state fidelity is given by the average of the populations and the coherences, which for physical qubits can be measured as the ZZ populations and the amplitude of parity oscillations. In the language of stabilizers, the parity oscillation amplitude is given by the average of ⟨XX⟩ and −⟨Y Y ⟩ [87]. With the surface code we cannot conveniently measure the Y_L operators fault-tolerantly (and is why we use color codes for programmable Clifford algorithms and full tomography, see next section). For this reason, we estimate the logical coherences as ⟨XLXL⟩, which we then average with the populations for calculating the Bell pair error. To support the validity of this analysis, we can instead calculate a lower bound on the Bell state fidelity [87], which also shows the same improvement in performance as we increase code distance (ED Fig. 4d).

**中文:** 最后，进一步说明如何评估贝尔对错误。贝尔态保真度由布居与相干项的平均给出；对于物理量子比特，可测量ZZ布居和奇偶振荡振幅来获得。用稳定子的语言表述，奇偶振荡振幅是⟨XX⟩和−⟨YY⟩的平均[87]。对于表面码，无法方便地容错测量Y_L算符（这也是我们使用颜色码实现可编程Clifford算法和完整层析的原因，见下一节）。因此，我们将逻辑相干项估计为⟨X_LX_L⟩，再与布居平均以计算贝尔对错误。为支持这一分析的有效性，还可计算贝尔态保真度的一个下界[87]；该下界同样表明性能随码距增加而改善（扩展数据图4d）。

**解读（非原文）:** 本文表面码贝尔保真度使用⟨X_LX_L⟩估计相干项，并辅以下界验证趋势；不应把它描述成已直接测量所有贝尔稳定子。


---


<a id="S089"></a>

**Source:** p.18 S089 · [核对 PDF](original.pdf#page=18)

**Original:** Correlated decoding in the surface code. Following the above discussion, we provide additional insights related to the correlated decoding in the case of the surface code transversal CNOT. Consider a circuit where perfect (noiseless) surface codes are initialized, a transversal CNOT is executed, and then projective readout is performed. If errors occur before the transversal CNOT, then these errors can propagate; e.g., an X physical error on the control logical qubit will propagate onto the target logical qubit, and thereby double the density of errors on the target logical qubit. By multiplying the projectively measured Z stabilizers of the target logical qubit with those of the control logical qubit, the propagation is undone. Now the target logical qubit only has to decode its original density of X errors. The same considerations can be made for Z errors originating on the target logical qubit that propagate onto the control logical qubit. However, if there are errors after the transversal CNOT, then multiplying the stabilizers instead doubles the density of such errors. Thus, the optimal decoding strategy if errors are only after the transversal CNOT is to perform independent matching within both codes. The general case where errors are present both before and after the transversal CNOT corresponds to neither case, and is modeled by our decoding hypergraph that has edges and hyperedges connecting the two logical qubits, with edgeweights informed by our experimental error model. Fig. 5 explores decoding performance with different values of the scaled weights of the edges and hyperedges that connect the stabilizers of the two logical qubits. These results illustrate that the correlated decoding is robust (but not completely insensitive) to the nFT errors associated with ancilla measurement errors. This feature would also be recovered by the simpler multiplication decoder, which would be entirely insensitive to errors from ancilla measurement, but however is more sensitive to errors after the CNOT. Specifically, ED Fig. 5c shows that our optimized decoder is not simply a “multiplication decoder” as the ancilla measurement values indeed contribute to the correction procedure and make the correlated decoding more robust to decoder parameters. For a given logical circuit, our correlated decoding procedure generates a decoding hypergraph which we then solve using most likely error methods, which is done here for both surface code and color code experiments, and can generically be applied to any stabilizer codes and Clifford circuits [75]. More theoretical details and discussion of correlated decoding will be presented in Ref. [80].

**中文:** 表面码中的关联解码。在上述讨论基础上，我们进一步说明表面码横向CNOT的关联解码。考虑如下电路：初始化完美无噪声的表面码，执行一个横向CNOT，随后进行投影读出。若错误发生于横向CNOT之前，则它们可能传播；例如，控制逻辑量子比特上的物理X错误会传播至目标逻辑量子比特，使目标上的错误密度加倍。将目标逻辑量子比特投影测得的Z稳定子与控制逻辑量子比特的对应稳定子相乘，可以撤销这种传播。此时，目标逻辑量子比特只需解码原有密度的X错误。对于起源于目标逻辑量子比特、传播至控制逻辑量子比特的Z错误，也可作同样分析。然而，若错误发生于横向CNOT之后，稳定子相乘反而会使这类错误的密度加倍。因此，如果错误只在横向CNOT之后发生，最佳解码策略是在两个编码内部各自独立匹配。错误同时存在于横向CNOT前后的通常情形不属于上述任一极端，我们通过连接两个逻辑量子比特的边和超边构成解码超图，其边权由实验错误模型确定。图5探索了连接两个逻辑量子比特稳定子的边和超边在不同缩放权重下的解码性能。这些结果表明，关联解码对辅助量子比特测量错误所伴随的非容错错误具有稳健性，但并非完全不敏感。更简单的相乘解码器也可获得这种特性：它完全不受辅助量子比特测量错误影响，但对CNOT之后的错误更加敏感。具体而言，扩展数据图5c表明，我们优化的解码器并非简单的“相乘解码器”，因为辅助量子比特测量值确实参与校正过程，使关联解码对解码器参数更加稳健。对于给定逻辑电路，关联解码流程生成一个解码超图，再用最可能错误方法求解；这里的表面码和颜色码实验均采用此法，一般也可用于任意稳定子编码及Clifford电路[75]。更多理论细节和讨论将见文献[80]。

**解读（非原文）:** 前门错误和后门错误偏好的解码策略不同，超图将二者统一；原文此处写“Fig. 5”，上下文另明确引用扩展数据图5c，保留其标记不自行改写。


---


<a id="F011"></a>

**Source:** p.28 F011 · [核对 PDF](original.pdf#page=28)

<a id="C011"></a>

**Placed near:** [S089](#S089)

![ed5](assets/ed5.png)

**Original:** Extended Data Fig. 5. Surface code preparation and decoding data. a, Surface code stabilizers for the two independent d = 7 codes following state preparation. The entire movement circuit corresponding to the transversal CNOT is implemented, and the transversal entangling gate pulse is simply turned off. The mean stabilizer probability of success across the 96 total stabilizers is 83%. The high probability of stabilizer success of the two independent codes in both the X and Z bases shows that topological surface codes were prepared (and ED Fig. 4 shows that they were preserved during the transversal CNOT). We note that physical fidelities were slightly lower during this measurement due to calibration drift and so these results slightly underestimate performance relative to the data in Fig. 2 and ED Fig. 4. b, Logical Bell pair error while optimizing the decoder by (inversely) scaling the weights of the inter-logical edges and hyperedges that connect the stabilizers of the two logical qubits (higher values correspond to lower pairing weights). More concretely, the probability p of the error mechanism corresponding to the inter-logical edges / hyperedges is scaled and the weights are calculated as log((1 − p)/p). Qualitatively, optimizing this scaling value optimizes with respect to the probability that errors are before or after the transversal CNOT, as errors before the CNOT will lead to correlations between the two logical qubits, corresponding to the inter-logical edges. As the decoder is optimized by tuning the inter-logical scaling factor, the performance for all three code distances improves, and the larger code distances improve faster when approaching the optimal decoding configuration, as expected. This data is consistent with the decoder being properly optimized for all three code distances, consistent with the fact that our improvement with code size does not originate from suboptimal decoder performance for low distance. Note the y-axis is log-scale. c, Logical Bell pair error when using (black) and not using (gray) the ancilla stabilizer measurement values, as a function of the scaling of the inter-logical edges and hyperedges that connect the stabilizers of the two logical qubits. The ancilla measurements contribute to the correction procedure, and contribute more for smaller values of the inter-logical scaling as they correspond to errors that happen before the transversal CNOT. 0x inter-logical scaling corresponds to conventional decoding within the two independent surface codes. For the 1x inter-logical scaling plotted here, the d = 7 inter-logical scaling parameter is chosen slightly different than in Fig. 2d in order to have consistency across the three code distances (which produces measured values within errorbars).

**中文:** 扩展数据图5｜表面码制备及解码数据。a，态制备后两个独立 d = 7 表面码的稳定子。实验执行了对应横向 CNOT 的完整移动电路，只是关闭了横向纠缠门脉冲。在总共96个稳定子上，稳定子成功概率的平均值为83%。两个独立码在 X 和 Z 基下均有较高的稳定子成功概率，说明拓扑表面码已被制备（扩展数据图4则表明，横向 CNOT 期间这些码得到保留）。我们指出，由于校准漂移，这次测量时的物理保真度略低，因此相对图2和扩展数据图4的数据，这些结果略微低估了性能。b，通过对连接两个逻辑量子比特稳定子的跨逻辑边与超边权重进行（反向）缩放来优化解码器时的逻辑 Bell 对错误（较高数值对应较低的配对权重）。更具体而言，我们缩放跨逻辑边／超边所对应错误机制的概率 p，并按 log((1−p)/p) 计算权重。定性而言，优化这个缩放值相当于针对错误发生在横向 CNOT 之前或之后的概率进行优化，因为 CNOT 之前的错误会导致两个逻辑量子比特间的关联，对应于这些跨逻辑边。通过调节跨逻辑缩放因子优化解码器时，三个码距的性能均提高；接近最优解码配置时，更大码距的改善更快，符合预期。这些数据与三个码距的解码器均已得到适当优化相一致，也与我们所见的随码尺寸改善并非源于低码距解码器性能次优这一事实一致。注意，y轴为对数刻度。c，使用（黑色）和不使用（灰色）辅助量子比特稳定子测量值时的逻辑 Bell 对错误，绘为连接两个逻辑量子比特稳定子的跨逻辑边与超边缩放因子的函数。辅助测量对纠错流程有贡献，且跨逻辑缩放值较小时贡献更大，因为这些值对应于发生在横向 CNOT 之前的错误。0倍跨逻辑缩放对应于在两个独立表面码内进行常规解码。对于这里绘出的1倍跨逻辑缩放，d = 7的跨逻辑缩放参数选择得与图2d略有不同，以保持三个码距之间的一致性（产生的测量值在误差条范围内一致）。

**解读（非原文）:** 边权为对数似然形式，调节跨逻辑边测试解码器优化是否公平；0倍设置恢复独立码块解码。


---


<a id="S090"></a>

**Source:** p.18,19 S090 · [核对 PDF](original.pdf#page=18)

**Original:** 2D color codes. Two-dimensional color codes are topological codes, which are similar to surface codes [88]. Often portrayed in a triangular geometry, the color codes used here are a tiling of three colors of weight-4 and weight-6 stabilizers, with X_L and Z_L operator strings running along the boundary of the code [88]. In this work we study two-dimensional d = 3 color codes, as portrayed in Fig. 3a, which only contain weight-4 stabilizers given by the products of X and Z on the qubits of each colored plaquette. This d = 3 color code is identical to the 7-qubit Steane code. However, we emphasize that the techniques used here directly apply to larger-distance color codes [89].

**中文:** 二维颜色码。二维颜色码是与表面码相似的拓扑编码[88]。这些颜色码通常呈三角形几何，由三种颜色的权重4和权重6稳定子铺砌，X_L和Z_L算符串沿编码的边界延伸。在本工作中，我们研究图3a所示的二维 d = 3 颜色码；其中仅包含权重为4的稳定子，分别由每个彩色面片上量子比特的 X 算符乘积和 Z 算符乘积给出。这种 d = 3 颜色码与7量子比特 Steane 码相同。不过，我们强调，这里使用的技术可直接应用于更大码距的颜色码[89]。

**解读（非原文）:** 颜色码的二维三角几何支持对称的 X/Z 校验；本文的 d=3 实例与七比特 Steane 码等价。上下文中权重 4/6 是较大颜色码的一般结构，本文 d=3 仅含权重 4 校验。


---


<a id="S091"></a>

**Source:** p.19 S091 · [核对 PDF](original.pdf#page=19)

**Original:** Although the color codes are similar to surface codes, an important difference is that in the color code, the X and Z stabilizers lie directly on top of the same qubits (as opposed to being on dual lattices with respect to each other), and similarly the X_L and Z_L operators lie on top of each other (as opposed to propagating in the orthogonal directions on the surface code). In other words, the operators here are symmetric and related by a global basis transformation. This has important consequences for the allowed transversal gate set [41, 90]. In particular, although the surface code technically has a transversal H which transforms X_L ↔ Z_L, it requires a physical 90-degree rotation of the code block. While such lattice rotations are possible using atom motion techniques, for many circuits it is inconvenient. Conversely, in the color code H is transversal: it directly exchanges X_L ↔ Z_L as well as the X and Z stabilizers. This difference is even more important for the transversal S gate which is possible for the color code. Here, transversal S exchanges X_L ↔ Y_L (where Y_L is given by the product of X_L and Z_L which lie on top of each other) as intended, and the X stabilizer of a given plaquette returns back to itself by multiplying the Z stabilizer of that same plaquette. (This is in contrast to the surface code, which does not have a transversal S, where the Y_L operator is a product of horizontally propagating X_L and vertically propagating Z_L [24].) Since the color code has the entire transversal gate set of {H, S, CNOT} and also does not require tracking any lattice rotations, it is well-suited to exploration of programmable logical Clifford algorithms.

**中文:** 虽然颜色码与表面码相似，但一个重要区别在于：颜色码的 X 和 Z 稳定子直接作用于同一组量子比特上（而不是分别位于互为对偶的晶格上），同样，X_L 和 Z_L 算符也彼此重叠（而不是像表面码那样沿相互正交的方向延伸）。换言之，这里的算符具有对称性，并通过全局基变换相互关联。这对所允许的横向门集合有重要影响[41, 90]。具体而言，虽然表面码在技术上存在使 X_L ↔ Z_L 的横向 H 门，但它要求将码块在物理上旋转90度。尽管可以用原子移动技术实现这种晶格旋转，但对许多电路而言并不方便。相应地，在颜色码中 H 是横向门：它直接交换 X_L ↔ Z_L，同时交换 X 和 Z 稳定子。这一区别对于颜色码可实现的横向 S 门更为重要。在这里，横向 S 按预期交换 X_L ↔ Y_L（其中 Y_L 由相互重叠的 X_L 和 Z_L 的乘积给出），而某个面片的 X 稳定子通过乘上同一面片的 Z 稳定子，返回其自身。（与此相比，表面码没有横向 S 门；其 Y_L 算符是水平方向延伸的 X_L 和竖直方向延伸的 Z_L 的乘积[24]。）由于颜色码拥有完整的横向门集合 {H, S, CNOT}，并且无需跟踪任何晶格旋转，因此很适合探索可编程逻辑 Clifford 算法。

**解读（非原文）:** 横向 H、S 的便利性来自 X/Z 稳定子与逻辑算符的几何重叠；“无需跟踪旋转”是与表面码实现的具体比较。


---


<a id="S092"></a>

**Source:** p.19 S092 · [核对 PDF](original.pdf#page=19)

**Original:** For fault-tolerant preparation of the d = 3 color code we use a modified version of the scheme summarized in Ref. [38], where instead of the 8-gate encoding circuit, we use a 9-gate encoding circuit that is more conveniently mapped to specific atom movements in our system (corresponding to graph state preparation similar to Ref. [7]), followed by a transversal CNOT with an ancilla logical flag. The logical SPAM fidelity is then calculated as the probability of observing |0L⟩ after decoding. We note that in Fig. 3 we could also have made a 5-qubit GHZ state but made a 4-qubit GHZ state for simplicity of performing full tomography. In Fig. 4, when Bell state fidelities with feedforward are reported we estimate the logical coherences as the average of ⟨XLX_L⟩ and −⟨YLY_L⟩, which we then average with the ZLZ_L populations (not plotted) for calculating the Bell pair fidelity. Finally, we note that the feedforward Bell state in Fig. 4e could also be performed with a software Z_L rotation on either one of the two qubits allowing one to correct to the appropriate Bell state, but here we do the feedforward S on both qubits to test our feedforward capabilities; this technique is directly compatible with performing magic state teleportation [24].

**中文:** 为容错制备 d = 3 颜色码，我们采用参考文献[38]所概述方案的一个修改版本：我们没有使用8门编码电路，而是使用更便于映射到本系统中特定原子移动的9门编码电路（对应于类似参考文献[7]的图态制备），随后与一个辅助逻辑标志量子比特实施横向 CNOT。逻辑 SPAM 保真度随后按解码后观测到 |0_L⟩ 的概率计算。我们指出，图3中也可以制备5量子比特 GHZ 态，但为了简化完整层析测量，我们选择了4量子比特 GHZ 态。在图4中，报告带前馈的 Bell 态保真度时，我们将 ⟨X_L X_L⟩ 和 −⟨Y_L Y_L⟩ 的平均值作为逻辑相干性的估计，再将其与 Z_L Z_L 布居项（未绘出）取平均，以计算 Bell 对保真度。最后，我们指出，图4e的前馈 Bell 态也可通过对两个量子比特中的任一个施加软件 Z_L 旋转来实现，从而校正到适当的 Bell 态；但这里我们在两个量子比特上都执行前馈 S 门，以检验前馈能力。这项技术可直接兼容魔态隐形传态[24]。

**解读（非原文）:** 保真度由逻辑解码结果与关联测量构成；对两端施加前馈 S 是为了展示实时控制能力。


---


<a id="S093"></a>

**Source:** p.19 S093 · [核对 PDF](original.pdf#page=19)

**Original:** Clifford and non-Clifford gates, and universality. 2D topological codes such as the surface and color codes have transversal implementation of Clifford gates (e.g., {H, S, CNOT}). This gate set is not universal, i.e. it cannot alone be used to realize an arbitrary quantum computation, and requires a non-Clifford gate such as {T, CCZ} for achieving universal computation. Moreover, circuits composed solely of stabilizer states and Clifford gates can be simulated in polynomial time due to the Gottesman-Knill theorem [44]. This can be understood as stabilizer tracking: for example, consider a 3-qubit system where a stabilizer of the state is X ⊗ I ⊗ I, where X stabilizes the |+⟩ state and I is the identity. Applying two CZ entangling gates CZ1,2 ⊗ CZ1,3 transforms this stabilizer to X ⊗ Z ⊗ Z, since an X flip before the CZ simply changes whether a Z flip will be applied to the other qubits. Even though Clifford circuits create superposition and entanglement between qubits, the N initial stabilizers of the state can simply be tracked as they propagate through the circuit (so-called operator spreading [91]), and thereby simulation of the circuit can be easily accomplished.

**中文:** Clifford 门、非 Clifford 门及通用性。表面码和颜色码等二维拓扑码能够横向实现 Clifford 门（例如 {H, S, CNOT}）。这一门集合并不通用，即仅靠它无法实现任意量子计算；要获得通用计算，还需要 {T, CCZ} 等非 Clifford 门。此外，根据 Gottesman–Knill 定理，仅由稳定子态和 Clifford 门组成的电路可在多项式时间内模拟[44]。这可以从稳定子跟踪的角度理解：例如，考虑一个3量子比特系统，其中态的一个稳定子为 X ⊗ I ⊗ I，X 稳定 |+⟩ 态，I 为恒等算符。施加两个 CZ 纠缠门 CZ₁,₂ ⊗ CZ₁,₃ 后，这个稳定子变为 X ⊗ Z ⊗ Z，因为 CZ 之前的一次 X 翻转只会改变是否对其他量子比特施加 Z 翻转。尽管 Clifford 电路会在量子比特之间产生叠加与纠缠，但只需跟踪该态最初的 N 个稳定子在电路中的传播（即所谓算符扩展[91]），因此可以轻易完成电路模拟。

**解读（非原文）:** Clifford 电路虽能产生纠缠，仍可用稳定子表高效跟踪；通用性还需要非 Clifford 资源。


---


<a id="S094"></a>

**Source:** p.19 S094 · [核对 PDF](original.pdf#page=19)

**Original:** The effect of non-Clifford gates, however, is significantly more complex. For example, passing the stabilizer X ⊗ I ⊗ I through a CCZ maps into a superposition of Pauli strings, i.e. X ⊗I⊗I → 1/4(X ⊗I⊗I+X ⊗Z⊗I+X ⊗I⊗Z−X ⊗Z⊗Z), as an X flip now changes whether a CZ operator will be applied on the other qubits, resulting in 4x more operators to track after the single CCZ. (The CZ operator matrix is simply equal to 1/4 [I⊗I+Z⊗I+I⊗Z−Z⊗Z]). This causes not only operator spreading, but also so-called operator entanglement [91]. As we apply additional non-Clifford gates, the number of operators to track will grow exponentially, and eventually will become computationally intractable. E.g. state-of-the-art Clifford + T simulators can handle roughly 16 CCZ gates [49]. This is the basis behind our complex sampling circuits, where the 48 CCZs on the 48 logical qubits create a high degree of scrambling and magic (defined below), rendering Clifford + T simulation impractical.

**中文:** 然而，非 Clifford 门的影响要复杂得多。例如，使稳定子 X ⊗ I ⊗ I 通过 CCZ 后，它被映射为 Pauli 串的叠加，即 X ⊗ I ⊗ I → 1/4(X ⊗ I ⊗ I + X ⊗ Z ⊗ I + X ⊗ I ⊗ Z − X ⊗ Z ⊗ Z)，因为此时一次 X 翻转会改变是否在另外两个量子比特上施加 CZ 算符，因而仅经过一个 CCZ 后，需跟踪的算符数量就增至4倍。（CZ 算符矩阵恰等于 1/4[I ⊗ I + Z ⊗ I + I ⊗ Z − Z ⊗ Z]。）这不仅导致算符扩展，也会产生所谓的算符纠缠[91]。随着继续施加非 Clifford 门，需跟踪的算符数量将指数增长，最终在计算上变得不可处理。例如，先进的 Clifford + T 模拟器大约可处理16个 CCZ 门[49]。这正是我们复杂采样电路的基础：作用于48个逻辑量子比特上的48个 CCZ 产生高度扰乱和魔性（定义见下文），使 Clifford + T 模拟难以实际进行。

**解读（非原文）:** 原PDF在 Pauli 展开及 CZ 展开中均印为系数1/4，已按原文保留；按标准 CZ 定义系数通常应为1/2，疑为原文笔误，不能将此式直接用于数值实现。


---


<a id="sec-20"></a>

## [[8,3,2]] 电路实现 / [[8,3,2]] circuit implementation


<a id="S095"></a>

**Source:** p.19 S095 · [核对 PDF](original.pdf#page=19)

**Original:** [[8,3,2]] circuit implementation

**中文:** [[8,3,2]] 电路实现

**解读（非原文）:** 以下转入三逻辑量子比特/八物理量子比特的检错码及其电路。


---


<a id="S096"></a>

**Source:** p.19 S096 · [核对 PDF](original.pdf#page=19)

**Original:** Here we provide additional detail about our [[8,3,2]] circuit implementations. The [[8,3,2]] code blocks are initialized in the |−L, +L, −L⟩ state with the circuit in ED Fig. 6, which can be understood as preparing two 4-qubit GHZ states (corresponding to [[4,2,2]] codes [92]), i.e. GHZ_Z^{1,3,5,7} ⊗ GHZ_X^{2,4,6,8} , and subsequently entangling them as illustrated in ED Fig. 6a (as well as applying Z gates). In our circuit implementations, for system sizes of 3 to 24 logical qubits both for sampling and two-copy measurements, we prepare 8 blocks encoded over 64 physical qubits. For the 48 logical qubit circuit (128 physical qubits total) we encode 8 blocks and entangle them, and then drop them into storage; then, we pick up 64 new physical qubits from storage, encode them into 8 blocks in the entangling zone and entangle them. Finally, we bring the original 8 blocks from storage and entangle them with the second group of 8 blocks in the entangling zone (ED Fig. 6) (see Supplementary Movie).

**中文:** 这里进一步介绍 [[8,3,2]] 电路的实现细节。[[8,3,2]] 码块通过扩展数据图6中的电路初始化为 |−_L, +_L, −_L⟩ 态；这可以理解为先制备两个4量子比特 GHZ 态（对应于 [[4,2,2]] 码[92]），即 GHZ_Z^{1,3,5,7} ⊗ GHZ_X^{2,4,6,8}，随后按扩展数据图6a所示将它们纠缠（同时施加 Z 门）。在我们的电路实现中，对于3至24个逻辑量子比特的系统，无论进行采样还是双副本测量，都制备编码于64个物理量子比特上的8个码块。对于48逻辑量子比特电路（共128个物理量子比特），我们先编码8个码块并将其纠缠，然后将它们放入存储区；接着，从存储区拾取64个新的物理量子比特，在纠缠区将其编码为8个码块并使之纠缠。最后，将原先的8个码块从存储区移回，在纠缠区将它们与第二组8个码块纠缠（扩展数据图6；另见补充视频）。

**解读（非原文）:** 64物理量子比特对应8个码块、24个逻辑量子比特；48逻辑量子比特分两批利用存储区制备。


---


<a id="F012"></a>

**Source:** p.29 F012 · [核对 PDF](original.pdf#page=29)

<a id="C012"></a>

**Placed near:** [S096](#S096)

![ed6](assets/ed6.png)

**Original:** Extended Data Fig. 6. [[8,3,2]] and hypercube encoding. a, State preparation circuit for the [[8,3,2]] code, in which two 4-qubit GHZ states are simultaneously prepared and subsequently entangled. This initializes an [[8,3,2]] code with logical states |−_{L1}, +_{L2}, −_{L3}⟩. b, 4D hypercube circuit performed on 48 logical qubits (128 physical qubits). The circuit is drawn on the block-level, where each block consists of 3 logical qubits and 8 physical qubits. The first in-block gate layer is performed with a global T† . The local gate patterns, and the corresponding logical gates they execute within each code block, are illustrated in the inset. c, Diagram illustrating the code block movements and use of the processor’s zoned architecture throughout the circuit. Initially, eight [[8,3,2]] code blocks are prepared in the entangling zone and atoms for later state preparation of eight additional code blocks are loaded in the storage zone. The code blocks in the entangling zone are then picked up and interlaced with adjacent blocks to perform three transversal CNOT layers. The two groups of eight code blocks are then swapped and the same procedure is repeated with the second group of code blocks. The first group of code blocks are then moved back into the entangling zone and interleaved with the atoms of the first group to perform a final parallel transversal CNOT. The layers of CNOT gates connect the code blocks such that a 4D hypercube on 16 blocks of [[8,3,2]] codes is constructed. See also Supplementary Movie.

**中文:** 扩展数据图6｜[[8,3,2]] 与超立方体编码。a，[[8,3,2]] 码的态制备电路，同时制备两个4量子比特 GHZ 态，随后将其纠缠。这将 [[8,3,2]] 码初始化为逻辑态 |−_{L1}, +_{L2}, −_{L3}⟩。b，在48个逻辑量子比特（128个物理量子比特）上执行的四维超立方体电路。电路按码块层级绘制，每个码块包含3个逻辑量子比特及8个物理量子比特。第一层块内门通过全局 T† 实现。插图展示了局域门图样，以及它们在每个码块内执行的相应逻辑门。c，展示整个电路中码块移动及处理器分区架构使用方式的示意图。起初，在纠缠区制备8个 [[8,3,2]] 码块，同时将用于随后制备另外8个码块的原子装入存储区。接着，拾取纠缠区的码块，将其与相邻码块交错排列，以执行三层横向 CNOT。然后，交换两组各8个码块，对第二组码块重复同样的流程。随后将第一组码块移回纠缠区，并与第一组的原子交错排列，以执行最后一轮并行横向 CNOT。各 CNOT 门层将码块连接起来，从而在16个 [[8,3,2]] 码块上构成四维超立方体。另见补充视频。

**解读（非原文）:** c原文将“第一组”移回后，写成与“第一组”的原子交错；根据电路上下文疑应为与第二组交错，译文保留原文并在此提示。


---


<a id="S097"></a>

**Source:** p.19,20 S097 · [核对 PDF](original.pdf#page=19)

**Original:** The transversal gate set of the [[8,3,2]] code is enabled as follows (see also Refs. [16, 17, 26, 27]). The transversal CNOT between blocks immediately follows from the fact that the [[8,3,2]] code is a CSS code. In-block CZ gates between two logical qubits Li and Lj (CZLi,Lj ) can be realized by S, S† gates on the face corresponding to logical qubit Lk. For example, consider applying the pattern of S, S† gates to the top face in Fig. 5, i.e., S1S_3†S_5†S7, which transforms X_{L1} = X1X2X3X4 to X′_{L1} = −Y1X2Y3X4, which is equal to X′_{L1} = X_{L1}Z_{L2}, and the same applies to give X′_{L2} = X_{L2}Z_{L1}; i.e., a CZ is realized between logical qubits 1 and 2. This procedure can also be used to understand why the pattern of T, T† realizes a CCZ between the three encoded qubits. CCZ gates should map X_{L3} to X_{L3} ⊗ CZ_{L1},L2. By applying the pattern of T, T† in Fig. 5a, each X face maps to itself multiplied by a pattern of S, S† , e.g. X_{L3} = X1X3X5X7 maps to X′_{L3} = X_{L3}S1S_3†S_5†S7, or then X′_{L3} = X_{L3} ⊗ CZ_{L2},L3. This happens for all three X_L faces, thereby realizing a CCZ gate. Finally we detail the permutation CNOT, which was also developed in Ref. [27]. Physically permuting atoms to swap qubits 4 ↔ 8 and 3 ↔ 7 takes X_{L1} = X1X2X3X4 to X′_{L1} = X1X2X7X8 or instead X′_{L1} = X_{L1}X_{L2} (also by multiplying the global X stabilizer), and similarly it can be seen by tracking the qubit permutations that Z′_{L2} = Z_{L2}Z_{L1}, i.e. realizing a CNOT. Finally, although these 3D codes do not have a transversal H, as they are CSS codes they can be initialized and measured in either the X or Z basis, effectively allowing H gates at the beginning or end of the circuit.

**中文:** [[8,3,2]] 码的横向门集合按以下方式实现（另见参考文献[16, 17, 26, 27]）。码块之间的横向 CNOT 直接来自 [[8,3,2]] 码是 CSS 码这一事实。两个逻辑量子比特 L_i 与 L_j 之间的块内 CZ 门（CZ_{L_i,L_j}）可通过在对应于逻辑量子比特 L_k 的面上施加 S、S† 门来实现。例如，考虑对图5中的顶面施加 S、S† 门图样，即 S₁S₃†S₅†S₇，它将 X_{L1} = X₁X₂X₃X₄ 变换为 X′_{L1} = −Y₁X₂Y₃X₄，后者等于 X′_{L1} = X_{L1}Z_{L2}；同理可得 X′_{L2} = X_{L2}Z_{L1}，即在逻辑量子比特1和2之间实现了 CZ。也可用这一过程理解为什么 T、T† 图样能够在三个被编码量子比特之间实现 CCZ。CCZ 门应将 X_{L3} 映射为 X_{L3} ⊗ CZ_{L1,L2}。通过施加图5a中的 T、T† 图样，每个 X 面都映射为其自身乘上一个 S、S† 图样；例如，X_{L3} = X₁X₃X₅X₇ 映射为 X′_{L3} = X_{L3}S₁S₃†S₅†S₇，进而为 X′_{L3} = X_{L3} ⊗ CZ_{L2,L3}。三个 X_L 面都发生这一变化，因而实现 CCZ 门。最后介绍置换 CNOT，这一方案也曾在参考文献[27]中提出。通过物理置换原子，交换量子比特4 ↔ 8及3 ↔ 7，会将 X_{L1} = X₁X₂X₃X₄ 变为 X′_{L1} = X₁X₂X₇X₈，或等价地变为 X′_{L1} = X_{L1}X_{L2}（还需乘上全局 X 稳定子）；同样，通过跟踪量子比特置换可知 Z′_{L2} = Z_{L2}Z_{L1}，即实现 CNOT。最后，虽然这些三维码没有横向 H 门，但因为它们是 CSS 码，所以可以在 X 或 Z 基下初始化和测量，等效于允许在电路开头或结尾施加 H 门。

**解读（非原文）:** 本段跨第19–20页。原文先写 CCZ 将 X_L3 映射到 X_L3⊗CZ_L1,L2，后却写成 CZ_L2,L3；后者下标疑为笔误，译文保留。原子置换实现块内逻辑 CNOT。


---


<a id="S098"></a>

**Source:** p.20 S098 · [核对 PDF](original.pdf#page=20)

**Original:** In-block logical entangling gates are applied block-by-block, and any in-block gate combination can be realized. For conceptual simplicity we apply only two particular local Raman patterns in layers. The first is the gate combination CCZ_{L1},L2,L3 · CZ_{L1},L2 · CZ_{L1},L3 · CZ_{L2},L3 · Z_{L1} · Z_{L2} · Z_{L3} , given by applying T† on the entire physical qubit block, and the second gate combination we apply is CCZ_{L1},L2,L3 · CZ_{L2},L3 · CZ_{L1},L3 · Z_{L3}, given by applying T on the top row and T† on the bottom row. In our circuits we alternate layers of in-block transversal entangling gates and out-block transversal CNOTs, entangling logical blocks on up to 4D hypercubes (see ED Fig. 6) [19, 93, 94]. We keep the control and target qubits the same throughout the circuit for conceptual simplicity, allowing the local physical H gates on the target qubits to be compiled with the in-block gate layers, but the control-target direction can also be chosen arbitrarily. We ensure that in-block logical entangling gates are applied such that they do not trivially commute through and cancel with earlier entangling gate applications. As an experimental note, we note that for the Clifford states realized in the other parts of this work, stabilizers take on values of either +1 or -1 (due to, e.g., use of physical π/2 rotations instead of H), which is then simply re-defined in software. Since for our [[8,3,2]] circuits we implement non-Cliffords on the physical level, it is important to ensure all stabilizers are initialized and maintained as +1; e.g., if a Z stabilizer is -1, then the logical CCZ implementation sends the X stabilizer expectation value to 0. This can be understood as a physical X on a single site transforming to a superposition (X + Y)/√2 by physical T’s, going into an equal superposition of X stabilizer being +1 and -1.

**中文:** 块内逻辑纠缠门逐块施加，可以实现任意块内门组合。为使概念简明，我们仅按层施加两种特定的局域 Raman 图样。第一种门组合为 CCZ_{L1,L2,L3} · CZ_{L1,L2} · CZ_{L1,L3} · CZ_{L2,L3} · Z_{L1} · Z_{L2} · Z_{L3}，通过对整个物理量子比特码块施加 T† 来实现；第二种门组合为 CCZ_{L1,L2,L3} · CZ_{L2,L3} · CZ_{L1,L3} · Z_{L3}，通过对上排施加 T、对下排施加 T† 来实现。在电路中，我们交替施加块内横向纠缠门层和块间横向 CNOT 层，在最高四维超立方体上将逻辑码块纠缠（见扩展数据图6）[19, 93, 94]。为使概念简明，我们在整个电路中保持控制与目标量子比特不变，这使目标量子比特上的局域物理 H 门可以与块内门层一起编译；不过，控制—目标方向也可任意选择。我们确保块内逻辑纠缠门的施加方式不会使其平凡地对易穿过并抵消先前施加的纠缠门。关于实验细节，我们指出，对于本工作其他部分实现的 Clifford 态，稳定子可取 +1 或 −1（例如由于使用物理 π/2 旋转而不是 H 门），随后只需在软件中重新定义即可。但在 [[8,3,2]] 电路中，我们在物理层面实现非 Clifford 门，因此必须确保所有稳定子都初始化并保持为 +1；例如，如果一个 Z 稳定子为 −1，那么逻辑 CCZ 的实现会将 X 稳定子的期望值变为0。这可理解为单个位点上的物理 X 经物理 T 门变换成叠加 (X + Y)/√2，从而进入 X 稳定子取 +1 与 −1 的等权叠加。

**解读（非原文）:** 非 Clifford 操作对稳定子符号敏感，不能只在软件中把 −1 当作 +1；这与纯 Clifford 情况不同。


---


<a id="sec-21"></a>

## 采用 [[8,3,2]] 码的经典困难电路 / Classically hard circuits with [[8,3,2]] codes


<a id="S099"></a>

**Source:** p.20 S099 · [核对 PDF](original.pdf#page=20)

**Original:** Classically hard circuits with [[8,3,2]] codes

**中文:** 采用 [[8,3,2]] 码的经典困难电路

**解读（非原文）:** 这里讨论的是电路族的经典计算复杂度，不等于声称本实验已经完成量子优势验证。


---


<a id="S100"></a>

**Source:** p.20 S100 · [核对 PDF](original.pdf#page=20)

**Original:** Our implemented circuits are equivalent to Instantaneous Quantum Polynomial (IQP) circuits [95], which gives a theoretical basis for understanding why our circuits could in principle be classically hard to simulate, for which we also provide numerical evidence of so-called anticoncentration [96, 97]. IQP circuits are defined as initializing |+⟩^{⊗n} on n qubits, applying a diagonal entangling unitary such as those composed by {CCZ, CZ, Z}, and then measuring in the X-basis [20, 95]. A uniform superposition of 2^n bitstrings is created, the diagonal gates apply -1 signs in a complicated fashion to the exponentially many bit strings, and then “undoing the superposition” with the final H before measurement now results in an intricate “speckle” interference pattern [18]. Sampling from the output distribution of this speckle pattern can be done efficiently on a quantum device that implements the circuit, but is exponentially costly on a classical device for certain choices of IQP circuits [20]. The transversal gate-set of the [[8, 3, 2]] code, as described above, contains diagonal gates {CCZ, CZ, Z} that apply -1 signs to the bitstrings, but is made nondiagonal by the application of CNOTs, which permute bitstrings. Since this bitstring permutation does not break the IQP framework, these circuits are equivalent to an effective IQP circuit, but which is significantly more complex: e.g., circuits with 48 CCZs and 96 CNOTs map to effective IQP circuits with roughly 1000 CCZ gates. Nevertheless, since IQP circuits are a well-understood framework we can discuss our circuit properties with this toolset.

**中文:** 我们实现的电路等价于瞬时量子多项式（IQP）电路[95]，这为理解其原则上为何可能难以在经典计算机上模拟提供了理论基础；我们还给出所谓反集中性（anticoncentration）的数值证据[96, 97]。IQP 电路定义为：将 n 个量子比特初始化为 |+⟩^{⊗n}，施加一个对角纠缠幺正变换，例如由 {CCZ, CZ, Z} 构成的变换，然后在 X 基下测量[20, 95]。这一过程先产生2^n个比特串的均匀叠加，对角门以复杂方式给指数多个比特串附加 −1 符号，最后在测量前通过 H 门“撤销叠加”，此时得到精细复杂的“散斑”干涉图样[18]。在实现该电路的量子器件上，可以高效地从这一散斑图样的输出分布采样；但对于某些 IQP 电路选择，在经典设备上这样做的代价呈指数增长[20]。如上所述，[[8,3,2]] 码的横向门集合包含给比特串附加 −1 符号的对角门 {CCZ, CZ, Z}，但施加会置换比特串的 CNOT 后，电路变为非对角。由于这种比特串置换并不破坏 IQP 框架，这些电路等价于一个有效 IQP 电路，但后者复杂得多：例如，包含48个 CCZ 和96个 CNOT 的电路可映射为约含1000个 CCZ 门的有效 IQP 电路。尽管如此，由于 IQP 电路是一个已获充分理解的框架，我们仍可使用这套工具讨论所实现电路的性质。

**解读（非原文）:** CNOT 的比特串置换可吸收入有效对角 IQP 电路，导致有效 CCZ 数远大于实际施加数。


---


<a id="S101"></a>

**Source:** p.20 S101 · [核对 PDF](original.pdf#page=20)

**Original:** We experimentally probe these circuits with the XEB [18], defined as XEB = 2^{N_L} ∑ᵢ p(x_L^i)q(x_L^i) − 1, where N_L is the number of logical qubits, q(x_L^i) is the measured probability distribution for our logical qubits and p(x_L^i) is the calculated probability distribution; here, we normalize the XEB by its ideal value such that the XEB for the noiseless circuit is 1. In typical cases, if noise overwhelms the circuit, the measured distribution will be uniform [18], and the measured XEB will be 0.

**中文:** 我们在实验上通过交叉熵基准测试（XEB）[18]探测这些电路，其定义为 XEB = 2^{N_L}∑ᵢp(x_L^i)q(x_L^i) − 1，其中 N_L 是逻辑量子比特数，q(x_L^i) 是所测逻辑量子比特的概率分布，p(x_L^i) 是计算得到的概率分布；这里，我们以理想值归一化 XEB，使无噪声电路的 XEB 为1。在典型情况下，如果噪声淹没电路，测量分布将是均匀分布[18]，测得的 XEB 将为0。

**解读（非原文）:** 定义式是线性 XEB；文中随后以各电路的理想值归一化，因此无噪声值为1。后文反集中分析的理想原始 XEB 趋于2，二者应区分。


---


<a id="S102"></a>

**Source:** p.20 S102 · [核对 PDF](original.pdf#page=20)

**Original:** The IQP circuits are a good setting for quantum-advantage-type experiments, as the bitstring distribution of IQP circuits with randomly applied {CCZ, CZ, Z} gates (random degree-3 polynomials) is known to be classically hard to simulate [20, 98]. In Ref. [99], we show that the ensemble of random hypercube IQP circuits (hIQP), whose instances are experimentally explored here, converges to the uniform IQP ensemble as the depth and size of the hypercube is increased. In ED Fig. 8a, we show that hIQP circuits with random in-block operations and randomized control-targets on the out-block CNOT layers (realizing the hypercube) anti-concentrate quickly as the dimension of the hypercube is increased, with XEB eventually reaching the uniform-IQP value of 2. We also find that the presence of non-Clifford CCZ gates, which are critical for the computational hardness here, further improves anti-concentration properties, as we observe the ideal XEB of experimental circuits approach 2 as well, even without much randomization.

**中文:** IQP 电路很适合用于量子优势类实验，因为已知随机施加 {CCZ, CZ, Z} 门的 IQP 电路（随机三次多项式）的比特串分布难以在经典计算机上模拟[20, 98]。在参考文献[99]中，我们证明，当超立方体的深度和尺寸增加时，随机超立方体 IQP 电路（hIQP）的系综收敛于均匀 IQP 系综；这里实验探索的正是其中的实例。在扩展数据图8a中，我们展示了：随着超立方体维数增加，具有随机块内操作、以及块间 CNOT 层中随机化控制—目标方向（这些层构成超立方体）的 hIQP 电路迅速达到反集中，XEB 最终趋于均匀 IQP 的数值2。我们还发现，对这里计算困难性至关重要的非 Clifford CCZ 门的存在，会进一步改善反集中性质；因为即便没有大量随机化，我们也观察到实验电路的理想 XEB 接近2。

**解读（非原文）:** 反集中描述概率质量不会只聚集在少量输出上，是若干经典困难性论证的重要条件；它本身并非量子优势的完整证明。


---


<a id="S103"></a>

**Source:** p.20 S103 · [核对 PDF](original.pdf#page=20)

**Original:** Moreover, XEB turns out to be a better benchmark for IQP circuits than for generic random circuit sampling settings (such as Haar-random circuits) [100–102]. For IQP, XEB is close to the many-body fidelity and the difference can be theoretically bounded under reasonable noise assumptions [99]. Intuitively, this fact is related to the diagonal structure of the IQP circuits, which allows XEB to capture errors in a manner closer to fidelity, despite being defined only in the computational basis. In other words, a Z error will always corrupt the X basis measurement, and an X error (except one immediately before measurement) will create new Z errors that also corrupt the X basis measurement. Thus, in the fully postselected regime, where errors at the end of the circuit are well-described by logical errors, we expect the XEB to be a good measure of fidelity. We further note that, in addition to the efficient generation of complex IQP circuits here, the [[8,3,2]] gate set presented here can realize arbitrary IQP circuits composed of {CCZ, CZ, Z} gates [103]. The in-block {CCZ, CZ, Z} operations can be applied to any groupings of qubits by noting that combining the in-block and out-block CNOTs allow us to compose arbitrary transversal SWAP operations of targeted individual logical qubits between different blocks.

**中文:** 此外，对于 IQP 电路，XEB 是比对一般随机电路采样场景（例如 Haar 随机电路）更好的基准指标[100–102]。对于 IQP，XEB 接近多体保真度，而且在合理噪声假设下，两者差值可以得到理论界限[99]。直观而言，这与 IQP 电路的对角结构有关：尽管 XEB 仅在计算基中定义，这种结构仍使它能以更接近保真度的方式捕捉错误。换言之，Z 错误总会破坏 X 基测量，而 X 错误（紧邻测量之前发生者除外）会产生新的 Z 错误，也破坏 X 基测量。因此，在完全后选择的情形下，电路末端的错误可以很好地描述为逻辑错误，我们预期 XEB 能较好地衡量保真度。我们还指出，除了高效生成这里的复杂 IQP 电路之外，本文给出的 [[8,3,2]] 门集合还可实现由 {CCZ, CZ, Z} 门组成的任意 IQP 电路[103]。块内 {CCZ, CZ, Z} 操作可以作用于任意量子比特分组，因为组合块内与块间 CNOT 后，可以在不同码块之间对指定的单个逻辑量子比特构造任意横向 SWAP 操作。

**解读（非原文）:** XEB 与保真度接近的论证依赖 IQP 结构和噪声假设，并且作者特别限定完全后选择下的逻辑错误情形。


---


<a id="sec-22"></a>

## 比特串概率的模拟 / Simulation of bitstring probabilities


<a id="S104"></a>

**Source:** p.20 S104 · [核对 PDF](original.pdf#page=20)

**Original:** Simulation of bitstring probabilities

**中文:** 比特串概率的模拟

**解读（非原文）:** 以下给出计算理想比特串概率及评估经典模拟成本的方法。


---


<a id="S105"></a>

**Source:** p.20,21 S105 · [核对 PDF](original.pdf#page=20)

**Original:** To calculate the logical bitstring probabilities necessary for evaluating XEB and benchmarking our circuits, we employ a hybrid simulation approach combining wavefunction and tensor-network [104] methods. It works best only when performing all of the entangling gates of the hypercube a single time, and relies on the fact that the final round of CNOTs is immediately followed by a measurement, simplifying network contraction. Concretely, for a D-dimensional logical hypercube, the two subsystems consisting of 2^{D−1} blocks are simulated independently and then the final layer of CNOTs and in-block operations is combined with the measurement outcomes (the bitstring of interest), which results in a contraction of two 8^{2^{D−1}} tensors (see ED Fig. 8b). This is a square-root reduction in the memory requirement compared to the full wavefunction simulation which uses O(8^{2^D}) space. The ideal XEB value is calculated by sampling bitstrings from the ideal output distribution and then averaging the corresponding probabilities. The bitstrings are sampled using a marginal sampling algorithm, which utilizes the same contraction scheme described above.

**中文:** 为计算评估 XEB 及基准测试电路所需的逻辑比特串概率，我们采用结合波函数与张量网络方法[104]的混合模拟方案。它仅在超立方体的全部纠缠门只执行一次时表现最佳，并利用最后一轮 CNOT 之后立即测量这一事实来简化网络收缩。具体而言，对于 D 维逻辑超立方体，我们分别模拟两个各含2^{D−1}个码块的子系统，然后将最后一层 CNOT 和块内操作与测量结果（所关心的比特串）结合，得到两个大小为8^{2^{D−1}}的张量的收缩（见扩展数据图8b）。相比需要 O(8^{2^D}) 空间的完整波函数模拟，这将内存需求降至原来的平方根量级。理想 XEB 的计算方式是：从理想输出分布采样比特串，然后对相应概率取平均。比特串通过边缘采样算法获得，该算法利用的正是上述收缩方案。

**解读（非原文）:** 本段跨第20–21页。8来自每个[[8,3,2]]码块的三个逻辑量子比特的希尔伯特空间维数；内存指数由全系统减至半系统。


---


<a id="F013"></a>

**Source:** p.31 F013 · [核对 PDF](original.pdf#page=31)

<a id="C013"></a>

**Placed near:** [S105](#S105)

![ed8](assets/ed8.png)

**Original:** Extended Data Fig. 8. Theoretical exploration of hypercube IQP circuits. a, Anti-concentration property of our circuits. The circuit is said to be anti-concentrated if its output distribution is spread almost uniformly amongst all outcomes, without the probability being concentrated on a subset of bitstrings. This property is crucial for many proofs of classical hardness [20, 97] and, thus, it is desired for our sampling circuits to anti-conconcentrate. The plot shows that the output distribution of random hypercube circuits (randomized in-block operations and randomized control/target in out-block CNOT layers) anti-concentrates as the dimension of the hypercube is increased and the XEB (which captures the output collision probability) converges to the uniform-IQP value of 2 (here using Clifford circuits; i.e., circuits comprised of random CZ and Z only) [20]. This suggests that sampling from the ideal output distribution can be classically hard. In general, the hypercube IQP circuit ensemble converges to the uniform IQP ensemble in total variation distance as the depth and hypercube dimension are increased [99]. The specific circuit instances implemented in experiment also anticoncentrate quickly with increasing hypercube dimension. b, A single layer of the hypercube circuit admits an efficient tensor-network contraction scheme, which allows us to evaluate the ideal and experimental XEB values. The final out-block CNOT layer is immediately followed by the measurement, which can be incorporated into a non-unitary tensor that is contracted between the two halves of the system (controls and targets of the final CNOT layer). This contraction scheme reduces the memory requirements to half the system size, which enables bitstring amplitude evaluation for the 48-qubit experiment. This simulation approach can be made significantly more expensive by applying additional out-block operations within the two subsystems, forcing the blocking of the intra-partition tensors, which increases the memory and runtime requirements (Fig. 5d). c, To understand the effects of finite XEB on required classical simulation time, we explore if our circuit families can be “spoofed” with cheaper, approximate simulation that achieves moderately high XEB scores [100], studied here for a 24-qubit system with full state-vector simulation. The spoofing algorithm works by independently sampling from the two halves of the system (two groups of 12 qubits), effectively removing the final layer of CNOTs. This further reduces the simulation complexity, as each of the halves can, in principle, be independently simulated with the efficient approach from b. The plot shows that the spoofed XEB for the 24-qubit non-Clifford circuit can be exponentially reduced by extending the circuit with additional gate layers (similarly to the approach used to decrease the performance of the efficient hypercube contraction), for a particular extension of our circuit. This result shows that future work can consider adding additional CNOT layers into these circuits to demonstrate quantum advantage (in the presence of finite experimental noise).

**中文:** 扩展数据图8｜超立方体 IQP 电路的理论探索。a，电路的反集中性质。若电路的输出分布近乎均匀地分散于所有结果，而不是将概率集中在某个比特串子集上，则称其具有反集中性。这一性质对于许多经典困难性的证明至关重要[20, 97]，因此我们希望采样电路具有反集中性。图中显示：随着超立方体维数增加，随机超立方体电路（块内操作随机化，且块间 CNOT 层的控制／目标方向随机化）的输出分布达到反集中，XEB（反映输出碰撞概率）收敛到均匀 IQP 的数值2（这里采用 Clifford 电路，即仅含随机 CZ 与 Z 门的电路）[20]。这表明，从理想输出分布进行采样可能在经典计算上困难。一般而言，随着深度和超立方体维数增加，超立方体 IQP 电路系综在总变差距离意义下收敛于均匀 IQP 系综[99]。实验中实现的具体电路实例也会随超立方体维数增加而迅速达到反集中。b，单层超立方体电路允许一种高效的张量网络收缩方案，使我们能够评估理想和实验 XEB 值。最后一层块间 CNOT 后立即进行测量，测量可并入一个非幺正张量，并在系统的两个半部分（最后 CNOT 层的控制部分与目标部分）之间收缩。该收缩方案把内存需求降低到模拟半个系统规模所需的程度，从而能够评估48量子比特实验的比特串振幅。在两个子系统内施加额外块间操作，会迫使分区内部张量进行合并，增加内存与运行时间需求，从而显著提高这一模拟方法的代价（图5d）。c，为理解有限 XEB 对所需经典模拟时间的影响，我们研究能否用开销更低的近似模拟来“伪造”这些电路族，并获得中等偏高的 XEB 分数[100]；这里利用完整态矢量模拟研究一个24量子比特系统。伪造算法分别从系统的两个半部分（两组各12量子比特）独立采样，等效于移除最后一层 CNOT。这进一步降低模拟复杂度，因为原则上每个半系统都可通过b中的高效方法独立模拟。图中表明，对于我们电路的一种特定扩展，通过增加额外门层来扩展电路，可以使24量子比特非 Clifford 电路的伪造 XEB 指数下降（类似于削弱高效超立方体收缩方法表现的做法）。这一结果表明，未来可考虑向这些电路加入额外 CNOT 层，以在有限实验噪声存在的条件下展示量子优势。

**解读（非原文）:** 反集中指标趋于2使用未归一化的理想XEB；b的“半系统”指内存指数所对应的量子比特规模减半。新增门层同时削弱精确收缩捷径与简单伪造攻击。


---


<a id="S106"></a>

**Source:** p.21 S106 · [核对 PDF](original.pdf#page=21)

**Original:** We next consider if the finite XEB scores in this problem can be easily “spoofed” by foregoing exact simulation of the implemented circuit and using a classical algorithm with fewer resources, similar in spirit to the algorithm introduced in Ref. [100]. For the circuits studied in Fig. 5 of the main text, containing only a single layer of gates on the hypercube, there is only a single round of CNOTs connecting the two 2^{D−1}-block partitions; thus, removing them from the circuit and sampling from the two independent halves might not decrease the XEB substantially while reducing the memory requirement to 8^{2^{D−2}}. In ED Fig. 8c, we study the performance of this spoofing attack and find that the obtained XEB rapidly decreases, once additional gate layers are introduced, for a particular extension of our circuit.

**中文:** 接着，我们考虑：是否可放弃对所实现电路的精确模拟，转而采用资源更少的经典算法，轻易“伪造”这一问题中的有限 XEB 分数，其思路类似参考文献[100]提出的算法。对于正文图5研究的电路，超立方体上仅有一层门，因此只有一轮 CNOT 连接两个各含2^{D−1}个码块的分区；于是，从电路中移除这些门，并从独立的两个半系统采样，可能不会显著降低 XEB，却能将内存需求降至8^{2^{D−2}}。在扩展数据图8c中，我们研究了这种伪造攻击的表现，发现对于所用电路的一种特定扩展，一旦引入额外门层，得到的 XEB 就会迅速下降。

**解读（非原文）:** 伪造只要求获得一定 XEB 分数，并不要求精确再现真实输出分布；该近似删除了最后的跨分区门。


---


<a id="S107"></a>

**Source:** p.21 S107 · [核对 PDF](original.pdf#page=21)

**Original:** The contraction scheme above, utilized both for the ideal simulation and the XEB spoofing, scales exponentially with the number of qubits. However, the exponent is significantly reduced, by utilizing the fact that the hypercube circuits can be naturally partitioned into smaller blocks, with only a single inter-partition layer of CNOT’s at the end of the circuit. This simulation method therefore becomes less efficient if we introduce additional CNOT layers (within a single partition) after the inter-partition layer, as we estimate in Fig. 5d. Applying l = {0, ..., D−1} additional intra-partition CNOT layers forces the CNOT tensors in ED Fig. 8b to be blocked into groups of 2^l, which results in the execution time to scale roughly as O(8^{2^l}/2^l), where the numerator comes from the tensor contraction complexity and the denominator accounts for the reduced number of contractions due to blocking. The explicit times quoted in Fig. 5d as a function of additional CNOT layers are based on the above matrix-multiplication estimate and fitted such that the depth-1 hypercube time matches 1.44 s, which corresponds to our implementation. In practice, the actual run-times might differ due to hardware and software optimization, and additional factors such as the cost of tensor permutations; however, we expect the general trend to hold. Finally, if the 2^l blocked tensors were to be stored directly, the memory requirement of this approach would grow as 8^{2^{l+1}}, recovering the full 8^{2^D} memory complexity for l = D − 1.

**中文:** 上述用于理想模拟及 XEB 伪造的收缩方案，其开销随量子比特数呈指数增长。不过，利用超立方体电路可自然划分为较小码块、且电路末端仅有一层跨分区 CNOT 这一事实，可以显著降低指数。因此，如果在跨分区层之后再加入额外的分区内部 CNOT 层（位于单个分区内），这种模拟方法的效率会降低，图5d给出了我们的估计。施加 l = {0, …, D−1} 个额外分区内 CNOT 层，迫使扩展数据图8b中的 CNOT 张量按每组2^l个进行合并，使运行时间大致按 O(8^{2^l}/2^l) 标度增长；分子来自张量收缩复杂度，分母计入张量合并后收缩次数的减少。图5d给出的随额外 CNOT 层数变化的具体运行时间，基于上述矩阵乘法估计，并经拟合使深度为1的超立方体耗时与我们实现中的1.44秒相符。实际运行时间可能因硬件和软件优化，以及张量置换开销等额外因素而异；但我们预期总体趋势仍然成立。最后，如果直接存储这2^l个合并后的张量，该方法的内存需求将按8^{2^{l+1}}增长，并在 l = D−1 时恢复完整的8^{2^D}内存复杂度。

**解读（非原文）:** 式中 l 为新增分区内门层数，不是量子比特数；嵌套指数已据PDF页面图像恢复。1.44秒是拟合基准而非所有硬件上的普遍耗时。


---


<a id="S108"></a>

**Source:** p.21 S108 · [核对 PDF](original.pdf#page=21)

**Original:** In this work, we use these circuits and XEB results for benchmarking our logical encoding, which requires the ability to simulate these circuits. Future logical algorithm experimentation can explore quantum-advantage [18, 47, 105– 107] tests with encoded qubits, as will be detailed in Ref. [99].

**中文:** 本工作利用这些电路和 XEB 结果对逻辑编码进行基准测试，这要求我们能够模拟这些电路。未来的逻辑算法实验可探索使用编码量子比特的量子优势检验[18, 47, 105–107]，详见将发表于参考文献[99]的讨论。

**解读（非原文）:** 作者把本工作定位为逻辑编码基准测试，真正量子优势仍属于未来方向。


---


<a id="sec-23"></a>

## 物理量子比特电路实现 / Physical qubit circuit implementations


<a id="S109"></a>

**Source:** p.21 S109 · [核对 PDF](original.pdf#page=21)

**Original:** Physical qubit circuit implementations

**中文:** 物理量子比特电路实现

**解读（非原文）:** 这里明确构造同门集下的物理电路以比较逻辑编码的收益。


---


<a id="S110"></a>

**Source:** p.21 S110 · [核对 PDF](original.pdf#page=21)

**Original:** To compare our logical qubit algorithms with analogous circuits on physical qubits, we work out a concrete implementation of our sampling / scrambling circuits on physical qubits using the same physical gate set, Clifford + T, as used in the logical circuit, which we also then attempt to realize experimentally. We replace each [[8,3,2]] block with a 3-physicalqubit block, decomposing the “in-block” CCZ gates into 6 CNOTs and 7 {T,T† } gates, and implement “transversal” CNOTs directly between the 3-qubit blocks. We note that the CZ can be compiled into the CCZ implementation, but this has minor effect on our analysis and estimates. These physical circuits are complex: 48 qubits with 48 CCZs and 228 two-qubit gates (as realized with our logical qubits) decomposes into an effective 516 two-qubit gates (384 if the CZ gates are compiled into the CCZs). In trying to implement these circuits in practice, the build-up of coherent errors resulted in a vanishing XEB for our physical circuits. These experiments made it clear the logical circuit equivalent was greatly outperforming the physical circuit, thereby providing direct evidence that our logical algorithm outperforms our physical algorithm for this specific sampling circuit.

**中文:** 为比较逻辑量子比特算法与物理量子比特上的类似电路，我们为采样／扰乱电路设计了一种具体的物理量子比特实现，采用与逻辑电路相同的物理门集合 Clifford + T，并尝试在实验中实现它。我们以一个3物理量子比特码块替换每个 [[8,3,2]] 码块，将“块内”CCZ 门分解为6个 CNOT 和7个 {T, T†} 门，并直接在这些3量子比特码块之间实现“横向”CNOT。我们指出，CZ 可以编译进 CCZ 实现，但这对分析和估计的影响很小。这些物理电路很复杂：对48个量子比特施加48个 CCZ 和228个双量子比特门（与逻辑量子比特实现相同）会分解为有效的516个双量子比特门（若将 CZ 门编译进 CCZ，则为384个）。尝试实际实现这些电路时，相干误差的累积使物理电路的 XEB 趋近于零。这些实验清楚表明，等效逻辑电路的表现远好于物理电路，从而直接证明：对于这一特定采样电路，我们的逻辑算法优于物理算法。

**解读（非原文）:** 优势结论限于本文特定采样电路及所述硬件实现；CCZ 的分解增加了物理双量子比特门数量。


---


<a id="F014"></a>

**Source:** p.30 F014 · [核对 PDF](original.pdf#page=30)

<a id="C014"></a>

**Placed near:** [S110](#S110)

![ed7](assets/ed7.png)

**Original:** Extended Data Fig. 7. Additional [[8,3,2]] circuit sampling data. a, Overlap of error-detected 12-qubit sampling data with the theoretical distribution (same data as fully error-detected case in Fig. 5b). Progressive zoom-in’s show the agreement between theory and experiment, down to the level of 10⁻⁴ probability per bit string. This error-detected data set is composed of 23,545 shots (raw data set is 138,626 shots). Note that we simultaneously measure on two groups of 12 logical qubits; plotted here is only one of the two 12-logical groups with an XEB of 0.69(1), while in plots Figs. 5e,f and ED Fig. 7b we average the two logical groups, which gives a measured XEB of 0.616(7). b, Same data as Fig. 5f of Main Text but with purity (orange), as measured by two-copy measurement, additionally plotted. The measured XEB is slightly below the measured purity, providing evidence that XEB is a faithful fidelity proxy. We further note that under error detection, the logical XEB for these IQP circuits should be a good fidelity proxy. Interestingly, the behavior can be different for the raw, uncorrected data, as the circuit we apply on the physical level is not IQP. Without applying error detection, not all errors are logical errors and therefore the circuit differs from IQP behavior and can lend itself to a different scaling. For systems of 3, 6, and 12 logical qubits, multiple systems are measured in parallel and their results are averaged together. We note that although our preparation of [[8,3,2]] code states makes these states on a cube, it does not have CNOTs between two pairs of qubits in the first step and, therefore, does not have the full gate connectivity of a cube. Instead, one can interpret these CNOTs as having been included but then compiled away as they commute with the state. We neglect this in plotting our physical qubit connectivity, which is derived from entangling 3D cubes on a 4D hypercube connectivity, realizing a 7D hypercube. c, 48-qubit XEB sliding-scale error-detection data. The point with full postselection on all stabilizers being perfect returned only 8 samples, so we omit this point from the Main Text plot for clarity.

**中文:** 扩展数据图7｜补充 [[8,3,2]] 电路采样数据。a，检错后12量子比特采样数据与理论分布的重叠（与图5b完全检错情形相同的数据）。逐级放大显示理论与实验相符，直至每个比特串概率为10⁻⁴的水平。这一检错后数据集包含23,545次实验（原始数据集为138,626次）。注意，我们同时测量两组各12个逻辑量子比特；这里仅绘出其中一组，其 XEB 为0.69(1)，而图5e、f及扩展数据图7b对两个逻辑组取平均，得到实测 XEB 为0.616(7)。b，与正文图5f相同的数据，但额外绘出双副本测量得到的纯度（橙色）。实测 XEB 略低于实测纯度，为 XEB 可忠实作为保真度代理指标提供证据。我们还指出，在检错条件下，这些 IQP 电路的逻辑 XEB 应是良好的保真度代理指标。有趣的是，对于原始的、未校正的数据，其行为可能不同，因为我们在物理层面施加的电路并不是 IQP。不进行检错时，并非所有错误都是逻辑错误，因此电路会偏离 IQP 行为，并可能呈现不同的标度。对于3、6及12个逻辑量子比特的系统，我们并行测量多个系统，并对结果取平均。我们指出，虽然 [[8,3,2]] 码态的制备使这些态位于立方体上，但第一步缺少两对量子比特之间的 CNOT，因此不具有完整的立方体门连通性。也可以理解为这些 CNOT 原本已包含在内，但由于与态对易，在编译时被消去了。绘制物理量子比特连通性时我们忽略这一点；其连通性由在四维超立方体连接结构上纠缠三维立方体得到，从而实现七维超立方体。c，48量子比特 XEB 随连续调节检错程度变化的数据。完全后选择、要求所有稳定子均完美的那个数据点仅保留8个样本，因此为清晰起见，我们在正文图中省略该点。

**解读（非原文）:** 注意a仅显示两个12逻辑量子比特组中的一组，不能将0.69(1)直接与两组平均的0.616(7)混为一谈。48量子比特完全后选择只有8个样本，揭示检错带来的统计开销。


---


<a id="S111"></a>

**Source:** p.21 S111 · [核对 PDF](original.pdf#page=21)

**Original:** More quantitatively, with a concrete physical implementation, we calculate an upper-bound by assuming optimistic performance. We assume our best-measured fidelities: SPAM of 99.4% [8], local single-qubit gate fidelity of 99.91% (ED Fig. 2), two-qubit gate fidelity of 99.55% [8], and T₂ = 2 s. We then count the total number of entangling gate pulses for the CZ gates, the total number of compiled local single-qubit gates, and the estimated circuit duration, and use this to calculate the estimate presented in Fig. 5f. We further confirm this analysis for small-scale circuit implementations. For a short 3-qubit circuit, we benchmark the XEB for the physical circuit as ≈ 0.87, below the estimated 3-qubit upper-bound of ≈ 0.92. We note that in Fig. 5f we plot estimates of physical qubit fidelity and not XEB, but we expect XEB and fidelity to be closely related as discussed previously.

**中文:** 更定量地，在给出具体物理实现后，我们假设乐观性能来计算上界。我们采用实测的最佳保真度：SPAM 为99.4%[8]，局域单量子比特门保真度为99.91%（扩展数据图2），双量子比特门保真度为99.55%[8]，并取 T₂ = 2秒。随后，我们统计 CZ 门的纠缠门脉冲总数、编译后的局域单量子比特门总数，以及估计的电路持续时间，据此计算图5f中的估计值。我们还利用小规模电路实现验证了这一分析。对于一个短的3量子比特电路，测得物理电路的 XEB ≈ 0.87，低于估计的3量子比特上界 ≈ 0.92。我们指出，图5f绘制的是物理量子比特保真度的估计，而不是 XEB，但如前所述，我们预期 XEB 与保真度密切相关。

**解读（非原文）:** 99.4%、99.91%、99.55%是用于乐观上界的最佳实测值；图5f的物理基准是估计保真度，并非直接测得的XEB。


---


<a id="S112"></a>

**Source:** p.21 S112 · [核对 PDF](original.pdf#page=21)

**Original:** We note several observations made in comparing physical and logical implementations of these complex circuits. First, empirically it appears that the logical circuit is significantly more tolerant to coherent errors [48, 108, 109], and understanding the manifestations of this is a subject of ongoing investigation. Specifically, it appears that the logical circuit realizes inherently digital operation, where the small coherent errors do not significantly shift / distort the bitstring distribution, but just reduce the overall fidelity [48, 108] (see e.g. the agreement in ED Fig. 7a). This is in contrast to the physical implementation, where coherent errors are seen to dramatically alter the shape of the bitstring distribution, e.g. changing relative amplitudes. Second, we note that we optimize our [[8,3,2]] circuits only by optimizing the stabilizer expectation values and not by optimizing the XEB or two-copy result directly. When running complex circuits, the stabilizers serve as useful intermediate fidelity benchmarks, both for optimizing circuit design and ensuring proper execution, especially in regimes where output distributions or other observables cannot be calculated. Overall, we find that these complex circuits appear to perform significantly better with logical qubits than physical qubits.

**中文:** 在比较这些复杂电路的物理与逻辑实现时，我们有以下几点观察。首先，经验上看，逻辑电路对相干误差的容忍能力明显更强[48, 108, 109]；对这一现象具体表现的理解仍在研究中。具体而言，逻辑电路似乎实现了一种内在的数字化操作：小的相干误差不会显著移动或扭曲比特串分布，而只会降低总体保真度[48, 108]（例如见扩展数据图7a中理论与实验的一致性）。相比之下，在物理实现中，相干误差会显著改变比特串分布的形状，例如改变相对振幅。其次，我们仅通过优化稳定子期望值来优化 [[8,3,2]] 电路，并不直接优化 XEB 或双副本结果。运行复杂电路时，稳定子是有用的中间保真度基准，既可用于优化电路设计，也可确保正确执行，尤其适用于无法计算输出分布或其他可观测量的情形。总体而言，我们发现这些复杂电路使用逻辑量子比特时的表现似乎明显优于使用物理量子比特。

**解读（非原文）:** 作者对相干误差“数字化”的解释使用似乎、经验上等限定语；稳定子提供无需已知理想输出分布的中间诊断。


---


<a id="sec-24"></a>

## 双副本测量 / Two-copy measurements


<a id="S113"></a>

**Source:** p.21 S113 · [核对 PDF](original.pdf#page=21)

**Original:** Two-copy measurements

**中文:** 双副本测量

**解读（非原文）:** 双副本 Bell 测量可同时提供纯度、纠缠与魔性等信息。


---


<a id="S114"></a>

**Source:** p.21,22 S114 · [核对 PDF](original.pdf#page=21)

**Original:** A powerful method to extract various quantities of interest are Bell basis measurements between two copies of the same state [21, 22, 51]. First, we use these measurements to calculate the purity or entanglement entropy of the resulting state [7, 21, 51, 110, 111]. Measuring the occurrences of the singlet state (|01⟩−|10⟩)/√2 (|11⟩ outcome for our measurements after applying the final pair-wise entangling operations) probes the eigenvalue of the SWAP operator ŝᵢ at a given pair of sites i. This is in turn related to the purity of the state by observing that Tr[ρ_A²] = Tr[(∏_{i∈A}ŝᵢ)(ρ_A ⊗ ρ_A)] for any subsystem A. Thus, the average purity can be estimated by the average parity Tr[ρ_A²] = ⟨(−1)^{#observed singlets}⟩ within A, and thus also the second-order Renyi entanglement entropy S₂(A) = −log₂ Tr[ρ_A²].

**中文:** 从同一个态的两个副本之间进行 Bell 基测量，是提取各种感兴趣物理量的强大方法[21, 22, 51]。首先，我们用这些测量计算所得态的纯度或纠缠熵[7, 21, 51, 110, 111]。测量单重态 (|01⟩ − |10⟩)/√2 出现的情况（在我们的测量中，施加最后的逐对纠缠操作后对应 |11⟩ 结果），可以探测给定位点对 i 上 SWAP 算符 ŝᵢ 的本征值。对于任意子系统 A，由于 Tr[ρ_A²] = Tr[(∏_{i∈A}ŝᵢ)(ρ_A ⊗ ρ_A)]，这一结果又与态的纯度关联。因此，可通过 A 内的平均奇偶性 Tr[ρ_A²] = ⟨(−1)^{观测到的单重态数}⟩ 估计平均纯度，进而得到二阶 Rényi 纠缠熵 S₂(A) = −log₂Tr[ρ_A²]。

**解读（非原文）:** 本段跨第21–22页。单重态是SWAP的负本征态，故单重态计数奇偶性给出子系统纯度。


---


<a id="F015"></a>

**Source:** p.32 F015 · [核对 PDF](original.pdf#page=32)

<a id="C015"></a>

**Placed near:** [S114](#S114)

![ed9](assets/ed9.png)

**Original:** Extended Data Fig. 9. Additional Bell basis measurement results. a, Histogram of |tr(Pρ)|² for all 4⁶ Pauli strings P in the 6 logical qubit circuit, as a function of stabilizer postselection threshold (i.e. number of correct stabilizers across the 6x2 logical qubits). Blue (red) indicate Pauli strings that are expected to have |tr(Pρ)|² = 0.0625 (0). The separation between the histograms improves as more postselection is applied. b, Signal-to-noise (purity divided by statistical uncertainty of purity) as a function of sliding-scale error detection (converted into accepted fraction), for the 12 logical qubit two-copy measurements, where subsystem size 1 indicates a single logical qubit in one copy, and subsystem size 12 indicates all logical qubits. For subsystem size 1, the signal-to-noise ratio gets worse as data is discarded, since the signal does not change (maximally mixed) but the number of repetitions decreases. In contrast, for the global purity, the signal-to-noise increases as near-unity purities are faster to measure [111]. c,d, Entanglement entropy when analyzing the circuit as a physical Bell basis measurement as opposed to a logical Bell basis measurement. For logical entanglement entropy calculations we average over all possible subsystems of that given subsystem size, which we find behaves very similarly to e.g. contiguous subsystems due to the highdimensional hypercube connectivity. In the physical qubit entanglement entropy calculations, we randomly choose from the possible subsystems as there are many. c, 6 logical (16 physical) qubits per copy; d, 12 logical (32 physical) qubits per copy. The finite sampling imposes a noise floor for very high entanglement entropy values. e, Entanglement entropy measurements, as in Fig. 6b of main text, but as a function of logical subsystem size. f, Logical circuits used for benchmarking magic. For 1 CCZ, we include U1 and omit U0; for 2 CCZ, we include U0 and omit U1; for the 3 CCZ, we include both U0 and U1.

**中文:** 扩展数据图9｜补充 Bell 基测量结果。a，6逻辑量子比特电路全部4⁶个 Pauli 串 P 的 |tr(Pρ)|² 直方图，随稳定子后选择阈值变化（即6×2个逻辑量子比特中正确稳定子的数目）。蓝色（红色）表示预期 |tr(Pρ)|² = 0.0625（0）的 Pauli 串。随着施加更多后选择，两组直方图的分离改善。b，12逻辑量子比特双副本测量的信噪比（纯度除以纯度的统计不确定度），作为连续调节检错程度（换算为接受比例）的函数；子系统尺寸1表示一个副本中的单个逻辑量子比特，子系统尺寸12表示其中全部逻辑量子比特。对于尺寸1的子系统，舍弃数据会使信噪比变差，因为信号不变（为最大混合态），而重复次数减少。相比之下，对于全局纯度，信噪比会提高，因为接近1的纯度可以更快测得[111]。c、d，将电路按物理 Bell 基测量而非逻辑 Bell 基测量分析时的纠缠熵。计算逻辑纠缠熵时，我们对给定子系统尺寸的所有可能子系统取平均；我们发现，由于高维超立方体连通性，其行为与例如连续子系统非常相似。计算物理量子比特纠缠熵时，由于可能的子系统数目很多，我们从中随机选择。c，每副本6个逻辑量子比特（16个物理量子比特）；d，每副本12个逻辑量子比特（32个物理量子比特）。有限采样对非常高的纠缠熵值施加了噪声底限。e，与正文图6b相同的纠缠熵测量，但绘为逻辑子系统尺寸的函数。f，用于魔性基准测试的逻辑电路。对于1个 CCZ，我们包含 U₁ 而省略 U₀；对于2个 CCZ，包含 U₀ 而省略 U₁；对于3个 CCZ，同时包含 U₀ 和 U₁。

**解读（非原文）:** 局部与全局纯度的信噪比对后选择可呈相反趋势；物理子系统纠缠熵与逻辑子系统纠缠熵不是同一划分。有限采样限制可测的高纠缠熵。


---


<a id="S115"></a>

**Source:** p.22 S115 · [核对 PDF](original.pdf#page=22)

**Original:** The entanglement entropy calculation only involves the singlet outcomes. By making use of the full outcome distribution, we can also evaluate the absolute value of all 4^N Pauli strings, from a single data set, where N is the number of qubits involved in each copy of the state [22]. More concretely, consider a given Pauli string O = ∏ᵢPᵢ, where Pi ∈ {Xi, Yi, Zi, Ii} are individual Pauli operators on site i (and the identity), and a given observed bit string {⃗a,⃗b}, where ⃗a, ⃗b label the outcomes in the control and target copy. The rules of reconstructing the Pauli strings through these Bell basis bit strings can be worked out through considering the computational states that the Bell states are mapped to and considering which operators of XX, Y Y, ZZ have +1 or -1 eigenvalue for the various Bell states. We explicitly list the analysis procedure: for Pauli term Xi, we assign parity +1 if ai = 0 and −1 otherwise; for Pauli term Yi, we assign parity +1 if aᵢ ≠ bᵢ and −1 otherwise; for Pauli term Zi, we assign parity +1 if bi = 0 and −1 otherwise; for Ii we assign parity +1 always. The contribution of the bit string {⃗a,⃗b} to |tr(Oρ)|² is then given by the product of the individual parities.

**中文:** 纠缠熵的计算只涉及单重态结果。利用完整的结果分布，我们还可以从同一个数据集估计全部4^N个 Pauli 串的绝对值，其中 N 是每个态副本所含的量子比特数[22]。更具体地，考虑某个 Pauli 串 O = ∏ᵢPᵢ，其中 Pᵢ ∈ {Xᵢ, Yᵢ, Zᵢ, Iᵢ} 是位点 i 上的单个 Pauli 算符（以及恒等算符）；再考虑观测到的某个比特串 {a⃗, b⃗}，其中 a⃗、b⃗ 分别标记控制副本与目标副本的测量结果。通过考察 Bell 态被映射到哪些计算基态，以及各种 Bell 态对 XX、YY、ZZ 中哪些算符具有 +1 或 −1 本征值，可以推导出从这些 Bell 基比特串重构 Pauli 串的规则。我们明确列出分析流程：对于 Pauli 项 Xᵢ，若 aᵢ = 0，则赋予奇偶值 +1，否则为 −1；对于 Yᵢ，若 aᵢ ≠ bᵢ，则赋予 +1，否则为 −1；对于 Zᵢ，若 bᵢ = 0，则赋予 +1，否则为 −1；对于 Iᵢ，始终赋予 +1。随后，比特串 {a⃗, b⃗} 对 |tr(Oρ)|² 的贡献就是各位点奇偶值的乘积。

**解读（非原文）:** 单次Bell结果提供各位点±1值，其乘积无偏估计Pauli期望值平方；测得的是绝对值信息，无法直接恢复符号。


---


<a id="S116"></a>

**Source:** p.22 S116 · [核对 PDF](original.pdf#page=22)

**Original:** We can perform the same analysis as a function of the amount of error detection applied. As shown in ED Fig. 9a, as more error detection is applied, the distribution of Pauli expectation values that are expected to be zero and nonzero separate apart further. This also provides a natural method to perform error mitigation via zero noise extrapolation: by performing sliding-scale error detection, we can extract the Pauli expectation value squared for groups of Pauli strings with the same expected value, as a function of the logical purity. We perform a linear fit of the Pauli expectation value squared vs. the logical purity, and extrapolate to purity tr(ρ²) = 1, corresponding to the case of zero noise, to estimate the error-mitigated values. The choice of a linear fit is motivated by the fact that both |tr(Oρ)|² and |tr(ρ²)| scale with power 2 of the density matrix. We expect that more detailed considerations of the noise model, using knowledge about the weight of each operator, as well as whether detected errors in each shot overlap with a given Pauli operator, can further improve the error mitigation results.

**中文:** 我们还可以将同样的分析作为所施加检错程度的函数来进行。如扩展数据图9a所示，施加更多检错后，预期为零和非零的 Pauli 期望值分布进一步分离。这也自然提供了一种通过零噪声外推进行错误缓解的方法：通过连续调节检错程度，我们可以针对具有相同预期值的各组 Pauli 串，提取其期望值平方随逻辑纯度的变化。我们对 Pauli 期望值平方与逻辑纯度进行线性拟合，并外推至纯度 tr(ρ²) = 1（对应零噪声），以估计错误缓解后的数值。选择线性拟合，是因为 |tr(Oρ)|² 与 |tr(ρ²)| 都按密度矩阵的二次方标度变化。我们预期，更细致地考虑噪声模型，利用各算符权重的信息，以及每次实验中检出的错误是否与给定 Pauli 算符重叠等信息，可以进一步改善错误缓解结果。

**解读（非原文）:** 错误缓解通过检错强度改变有效噪声，再向纯度1外推；线性拟合是作者采用的模型选择。


---


<a id="S117"></a>

**Source:** p.22 S117 · [核对 PDF](original.pdf#page=22)

**Original:** We can also compute measures of distance from stabilizer states, also known as “magic”, using the additive Bell magic measure in Ref. [52], which only requires O(1) number of samples and O(N) classical post-processing time. To do so, we randomly sample subsets of 4 measured Bell basis bit strings r, r ′ , q, q ′ and calculate their contribution to the Bell magic using the check-commute method of Ref. [52]: B = ∑_{r,r′,q,q′∈{0,1}^{2N}} P(r)P(r′)P(q)P(q′) ∥[σ_{r⊕r′}, σ_{q⊕q′}]∥∞, with ∥[σ_{r⊕r′}, σ_{q⊕q′}]∥∞ being 0 when the two Pauli strings commute and 2 otherwise. r ⊕ r′ denotes bitwise XOR between the two bitstrings. P(r) is the probability of observing bitstring r. The Pauli string σr is of length N, and the ith element is I, X, Z, Y when the target and control qubit at site i read 00, 01, 10, 11, respectively. We convert this result to additive Bell magic via the formula B_a = −log₂(1−B). We use approximately 10^7 samples to estimate the additive Bell magic for each dataset. The results for the estimated additive Bell magic as a function of the number of non-Clifford gates applied (circuits shown in ED Fig. 9f) are shown in Fig. 6c. These results additionally leverage the purity estimates in the same dataset, which is used for error mitigation as described in Eq. (13-15) of Ref. [52]. All additive Bell magic data shown is with full error detection applied.

**中文:** 我们也可以计算态到稳定子态的距离度量，即所谓“魔性”，采用参考文献[52]中的可加 Bell 魔性度量；它只需要 O(1) 个样本及 O(N) 的经典后处理时间。为此，我们从测得的 Bell 基比特串中随机抽取4个组成子集 r、r′、q、q′，并使用参考文献[52]的对易性检查方法计算其对 Bell 魔性的贡献：B = ∑_{r,r′,q,q′∈{0,1}^{2N}} P(r)P(r′)P(q)P(q′) ‖[σ_{r⊕r′}, σ_{q⊕q′}]‖∞；其中，两条 Pauli 串对易时 ‖[σ_{r⊕r′}, σ_{q⊕q′}]‖∞ 为0，否则为2。r ⊕ r′ 表示两个比特串的逐位异或，P(r) 是观测到比特串 r 的概率。Pauli 串 σ_r 的长度为 N；当位点 i 的目标与控制量子比特读数依次为00、01、10、11时，其第 i 个元素分别为 I、X、Z、Y。我们通过公式 B_a = −log₂(1−B) 将这一结果转换为可加 Bell 魔性。对于每个数据集，我们使用约10^7个样本估计可加 Bell 魔性。可加 Bell 魔性的估计值随非 Clifford 门施加数目的变化结果如图6c所示（电路见扩展数据图9f）。这些结果还利用同一数据集中的纯度估计，并按参考文献[52]的公式(13–15)进行错误缓解。展示的所有可加 Bell 魔性数据都采用完全检错。

**解读（非原文）:** 公式中的样本复杂度针对所引魔性估计方案；实验后处理实际抽样约10^7次。注意Pauli映射按目标、控制的顺序列出，与上一段 a、b 的控制、目标标记顺序相反。


---


<a id="S118"></a>

**Source:** p.22 S118 · [核对 PDF](original.pdf#page=22)

**Original:** The same experiments we perform here can also be interpreted as a physical Bell basis measurement. Using this insight, in ED Fig. 9c,d, we show the entanglement entropy for different subsystem sizes, when analyzing the data as physical Bell pair measurements, and applying different levels of stabilizer-based postselection. Interestingly, the full-system parity when postselecting on all stabilizers being correct is identical when analyzing the outcomes as either a physical or logical circuit. This is because in this limit, the results of the physical circuit analysis can be viewed as taking the (imperfect) logical state and running a perfect encoding circuit, hence giving identical results.

**中文:** 这里实施的同样实验也可以解释为物理 Bell 基测量。利用这一认识，我们在扩展数据图9c、d中展示：将数据按物理 Bell 对测量进行分析、并施加不同程度的基于稳定子的后选择时，不同子系统尺寸的纠缠熵。有趣的是，当后选择要求全部稳定子均正确时，无论将结果按物理电路还是逻辑电路分析，全系统奇偶性都相同。这是因为，在此极限下，物理电路分析的结果可以视为：先取一个不完美的逻辑态，再施加完美的编码电路，因此给出相同结果。

**解读（非原文）:** 完全稳定子后选择时，编码等距映射保持全系统纯度，故物理与逻辑分析的全系统结果一致；一般子系统并不要求相同。


---


<a id="sec-25"></a>

## 数据可用性 / Data Availability


<a id="S119"></a>

**Source:** p.22 S119 · [核对 PDF](original.pdf#page=22)

**Original:** Data Availability

**中文:** 数据可用性

**解读（非原文）:** 以下为作者提供的数据获取声明。


---


<a id="sec-26"></a>

## Data Availability


<a id="S120"></a>

**Source:** p.22 S120 · [核对 PDF](original.pdf#page=22)

**Original:** The data that supports the findings of this study are available from the corresponding author on request.

**中文:** 支持本研究结果的数据可向通讯作者索取。

**解读（非原文）:** 原文仅提供向通讯作者索取的数据可用性声明，没有单独的代码可用性章节。


---


<a id="sec-27"></a>

## Acknowledgements


<a id="S121"></a>

**Source:** p.22,23 S121 · [核对 PDF](original.pdf#page=22)

**Original:** Acknowledgements We thank A. Kubica for pointing us to the connection between our transversal gate set and IQP circuits, J. Campo, S. Haney, T. Wong, T. T. Wang, P. Stroganov, and especially J. Amato-Grill for contributions in the development of the FPGA technology and fast CMOS readout. We gratefully acknowledge useful discussions with B. Braverman, H. Briegel, S. Cantu, S. Choi, J. Cong, M. Devoret, H.-Y. Huang, A. Keesling, H. Levine, A. Lukin, K. V. Kirk, N. Meister, H. Pichler, H. Poulsen, J. Ramette, J. Sinclair, D. Tan and all members of the Lukin group. We acknowledge financial support from the DARPA ONISQ program (grant number W911NF2010021), the US Department of Energy (DOE Quantum Systems Accelerator Center, contract number 7568717 and DE-SC0021013), the Center for Ultracold Atoms (an NSF Physics Frontier Center), the National Science Foundation, the Army Research Office MURI (grant number W911NF-20-1-0082), the Army Research Office (award number W911NF2320219), and QuEra Computing. D.B. acknowledges support from the NSF Graduate Research Fellowship Program (grant DGE1745303) and The Fannie and John Hertz Foundation. S.J.E. acknowledges support from the National Defense Science and Engineering Graduate (NDSEG) fellowship. T.M. acknowledges support from the Harvard Quantum Initiative Postdoctoral Fellowship in Science and Engineering. M.C. acknowledges support from Department of Energy Computational Science Graduate Fellowship under Award Number DE-SC0020347. D.H. acknowledges support from the US Department of Defense through a QuICS Hartree fellowship. J.P.B.A. acknowledges support from the Generation Q G2 fellowship and the Ramsay Centre for Western Civilisation. N.M. acknowledges support by the Department of Energy Computational Science Graduate Fellowship under award number DE-SC0021110. I.C. acknowledges support from the Alfred Spector and Rhonda Kost Fellowship of the Hertz Foundation, the Paul and Daisy Soros Fellowship, and NDSEG. M.J.G. and D.H. acknowledge support from NSF QLCI (award No. OMA-2120757). The commercial equipment used in this work does not reflect endorsement by NIST.

**中文:** 致谢。感谢 A. Kubica 指出我们的横向门集合与 IQP 电路之间的联系；感谢 J. Campo、S. Haney、T. Wong、T. T. Wang、P. Stroganov，尤其是 J. Amato-Grill 对 FPGA 技术和快速 CMOS 读出的开发所作的贡献。衷心感谢 B. Braverman、H. Briegel、S. Cantu、S. Choi、J. Cong、M. Devoret、H.-Y. Huang、A. Keesling、H. Levine、A. Lukin、K. V. Kirk、N. Meister、H. Pichler、H. Poulsen、J. Ramette、J. Sinclair、D. Tan 以及 Lukin 小组全体成员所进行的有益讨论。我们感谢以下经费支持：DARPA ONISQ 项目（资助编号 W911NF2010021）、美国能源部（DOE Quantum Systems Accelerator Center，合同编号7568717及 DE-SC0021013）、超冷原子中心（NSF 物理学前沿中心）、美国国家科学基金会、美国陆军研究办公室 MURI（资助编号 W911NF-20-1-0082）、美国陆军研究办公室（奖励编号 W911NF2320219），以及 QuEra Computing。D.B. 感谢 NSF 研究生研究奖学金项目（资助编号 DGE1745303）及 Fannie and John Hertz 基金会的支持。S.J.E. 感谢美国国防科学与工程研究生（NDSEG）奖学金的支持。T.M. 感谢 Harvard Quantum Initiative 科学与工程博士后奖学金的支持。M.C. 感谢能源部计算科学研究生奖学金（奖励编号 DE-SC0020347）的支持。D.H. 感谢美国国防部通过 QuICS Hartree 奖学金提供的支持。J.P.B.A. 感谢 Generation Q G2 奖学金及 Ramsay Centre for Western Civilisation 的支持。N.M. 感谢能源部计算科学研究生奖学金（奖励编号 DE-SC0021110）的支持。I.C. 感谢 Hertz 基金会 Alfred Spector and Rhonda Kost 奖学金、Paul and Daisy Soros 奖学金及 NDSEG 的支持。M.J.G. 与 D.H. 感谢 NSF QLCI（奖励编号 OMA-2120757）的支持。本工作使用的商业设备不代表 NIST 对其认可。

**解读（非原文）:** 致谢跨第22–23页；人员缩写、资助机构和项目编号均保留。


---


<a id="sec-28"></a>

## Author contributions


<a id="S122"></a>

**Source:** p.23 S122 · [核对 PDF](original.pdf#page=23)

**Original:** Author contributions D.B., S.J.E, A.A.G., S.H.L., H.Z., T.M., S.E., and G.S. contributed to the building of the experimental setup, performed the measurements, and analyzed the data. M.C., M.K., D.H., J.P.B.A., N.M., I.C., and X.G. performed theoretical analysis. P.S.R. and T.K. developed the FPGA electronics. All work was supervised by M.J.G., M.G., V.V., and M.D.L. All authors contributed to the logical processor vision, discussed the results, and contributed to the manuscript.

**中文:** 作者贡献。D.B.、S.J.E.、A.A.G.、S.H.L.、H.Z.、T.M.、S.E. 和 G.S. 参与搭建实验装置、实施测量并分析数据。M.C.、M.K.、D.H.、J.P.B.A.、N.M.、I.C. 和 X.G. 进行了理论分析。P.S.R. 和 T.K. 开发了 FPGA 电子设备。所有工作由 M.J.G.、M.G.、V.V. 和 M.D.L. 指导。全体作者都参与了逻辑处理器愿景的构思，讨论了结果，并参与撰写论文。

**解读（非原文）:** 保留各作者的实验、理论、电子学及指导职责。


---


<a id="sec-29"></a>

## Competing interests


<a id="S123"></a>

**Source:** p.23 S123 · [核对 PDF](original.pdf#page=23)

**Original:** Competing interests: M.G., V.V., M.D.L. are co-founders and shareholders and H.Z., P.S.R., T.K. are employees of QuEra Computing.

**中文:** 利益冲突：M.G.、V.V.、M.D.L. 是 QuEra Computing 的联合创始人和股东，H.Z.、P.S.R.、T.K. 是该公司的员工。

**解读（非原文）:** 作者声明与QuEra Computing的创始人、股东及雇佣关系。


---


<a id="sec-30"></a>

## Correspondence


<a id="S124"></a>

**Source:** p.23 S124 · [核对 PDF](original.pdf#page=23)

**Original:** Correspondence and requests for materials should be addressed to M.D.L.

**中文:** 通信及材料索取请联系 M.D.L.。

**解读（非原文）:** 通讯对象为作者缩写M.D.L.；原文此处没有另列邮箱。


---


<a id="terminology"></a>

## 术语表

| English | 中文 | 阅读提示 |
|---|---|---|
| logical / physical qubit | 逻辑 / 物理量子比特 | 编码自由度 / 实际原子两能级 |
| transversal gate | 横向门 | 对应物理比特分开作用，控制块内故障传播 |
| syndrome / detector | 综合征 / 探测器 | 校验信息 / 对已知或先前校验的异常判定 |
| correlated decoding | 关联解码 | 利用跨块门产生的错误传播相关性 |
| error detection / correction | 错误检测 / 纠错 | 判出并可丢弃 / 推断并校正或更新纠正帧 |
| postselection / accepted fraction | 后选择 / 保留率 | 条件质量必须与样本成本合看 |
| fault-tolerant / non-fault-tolerant | 容错 / 非容错 | 取决于故障传播与整个制备、测量协议 |
| surface code / color code | 表面码 / 颜色码 | 本文用于不同逻辑任务 |
| code distance | 码距 | 最小非平凡逻辑算符的权重 |
| feedforward | 前馈 | 根据测量结果控制后续操作 |
| cross-entropy benchmarking (XEB) | 交叉熵基准测试 | 本文采用按理想值归一化的线性分数 |
| IQP | 瞬时量子多项式时间电路 | 此处指特定对易采样电路类 |
| scrambling | 信息扰乱 | 信息扩展到非局域多体关联 |
| two-copy / Bell measurement | 双副本 / Bell 测量 | 共同测量相同态的两份副本 |
| second Rényi entropy | 二阶 Rényi 熵 | −log₂ Tr(ρ_A²) |
| additive Bell magic | 加性 Bell 魔性 | 非 Clifford 资源度量 |
| AOD / SLM / FPGA | 声光偏转器 / 空间光调制器 / 现场可编程门阵列 | 搬运与控制 / 静态光镊 / 实时处理 |
| SPAM | 态制备与测量 | 与门保真度分开评价 |
| erasure / atom loss | 擦除 / 原子丢失 | 已知错误位置 / 原子缺失 |
| break-even | 达到物理基准的收支平衡 | 本文需说明具体态和筛选口径 |

<a id="critical-notes"></a>

# 详细分析与相关工作

本文是阅读者的独立解读，不属于论文原文。页码均指用户提供的 32 页 arXiv:2312.03982v1 PDF。正文和 Methods 以这份 v1 为准；后续研究另行标明。相关工作在线核验日期为 2026-10-23，这是一份有选择的阅读路线，不是截至该日的穷尽综述。

## 1. 先抓住论文真正解决的问题

这篇论文的核心贡献，是把可移动中性原子平台组织成可编程的逻辑处理器，并利用编码、横向门、分区控制和解码共同改善具体逻辑任务。最有价值的不是某一个最大的量子比特数，而是作者把“编码后的信息如何制备、存储、纠缠、读出以及评价算法表现”连成了实验链条。[正文 p.1–8，Fig.1–6]

建议将证据分成三个层次阅读。第一层是硬件：保相干搬运、并行光学控制、里德伯纠缠门和局域读出。第二层是逻辑操作：表面码 CNOT 的码距扩展、颜色码的带标志态制备和逻辑前馈。第三层是算法：用 [[8,3,2]] 码的原生非 Clifford 门运行采样、扰乱和双副本测量。三个层次互相支撑，但各自采用的编码、资源数和质量指标不同，不能混用。[p.2–8]

这项研究没有在 48 个逻辑比特算法内实现长时间反复的完整综合征提取、实时纠正和熵移除。作者在 Outlook 中把“逻辑算法期间的重复纠错”和连续补充原子列为下一步任务。因此，应把它定位为早期编码逻辑处理器及任务级错误抑制的关键实验。[p.4、8；Methods p.16–18、21]

## 2. 全文的论证路线

| 论文环节 | 核心问题 | 实验或方法 | 能支持的结论 |
|---|---|---|---|
| Fig.1 | 如何有效控制一个由许多原子组成的逻辑块？ | 存储、纠缠、读出三区；AOD 网格；并行 Raman 与全局里德伯脉冲 | 控制指令可以按逻辑块复用；读出与计算可在空间上分开 |
| Fig.2 | 增加编码资源能否改善纠缠操作？ | d=3、5、7 表面码；横向 CNOT；联合解码 | 在该制备—CNOT—终端测量电路中，关联解码后随码距改善 |
| Fig.3 | 能否制备并验证多逻辑比特纠缠？ | [[7,1,3]] 颜色码、辅助逻辑块验证、4 比特 GHZ 层析 | 容错制备、关联纠错及后选择可显著提高逻辑态质量 |
| Fig.4 | 能否扩展到许多逻辑块，并在线用测量结果控制后续操作？ | 40 个颜色码；存储区调度；3 逻辑比特纠缠传态 | 展示逻辑块规模化和真实中途测量—前馈链条 |
| Fig.5 | 非 Clifford 逻辑电路是否从编码获益？ | [[8,3,2]] 码；CCZ、CZ、CNOT；超立方体采样 | 特定任务下，错误检测改善输出分布和 XEB |
| Fig.6 | 如何从逻辑态提取更丰富的物理信息？ | 双副本 Bell 测量；纯度、Rényi 熵、Bell 魔性 | 展示编码逻辑态上的量子模拟与误差缓解工具 |

## 3. 物理实现：为什么中性原子适合这条路线

量子比特由 87Rb 基态超精细钟态编码，平时存放在光镊中；只有执行纠缠门时，才通过激光激发里德伯态并利用阻塞作用。信息存储与强相互作用使用不同能级，这使原子能够在低相互作用的存储状态与短时间强相互作用门之间切换。[p.2；Methods p.12]

AOD 是声光偏转器。其关键不只是能移动单个原子，而是用多频波形生成行列光束，对整个网格进行并行搬运和照明。逻辑块内许多物理比特经常要接受同一种指令，因此自然适合广播式控制。两块逻辑比特网格交错后，一次全局里德伯脉冲同时作用于一一对应的原子对，构成逻辑横向 CNOT。[p.2–3，Fig.1–2]

“任意连接”需要理解为通过调度和搬运选择相互作用对象，并非所有原子同时直接全连接。搬运时间、光功率、AOD 行列约束、交叉串扰和累计存储误差仍然会进入系统资源预算。正文展示的控制复用也不意味着经典控制与校准成本对规模严格为常数。[Methods p.12–14；ED Fig.1–3]

读出区把被测原子移动到距数据区约 100 μm 的位置，再用聚焦光成像。相机结果交给 FPGA，实时判定状态、解码并发出条件控制。单次成像约 500 μs，读出保真度约 99.8%；这两个数不等于完整前馈回路只花 500 μs，完整时序还包括相机读出和处理。[Fig.1c；ED Fig.3；Methods p.14]

## 4. 三类编码各自承担什么任务

[[n,k,d]] 表示使用 n 个物理比特编码 k 个逻辑比特，最小逻辑算符权重为 d。通常可检测至多 d−1 个任意物理错误，纠正至多 floor((d−1)/2) 个。这里的“任意”指理想综合征及合适纠错条件下的码能力；真实带噪电路还必须考虑制备、测量和门中的故障传播。[Methods p.16]

| 编码 | 本文的用途 | 主要优势 | 必须记住的代价或限制 |
|---|---|---|---|
| 表面码 d=3、5、7 | 横向 CNOT 与 Bell 对质量的码距扩展 | 可调码距；适合检验增加冗余是否有效 | 本实验只做单轮制备；d>3 的制备非容错；终端投影测量有利于结果 |
| 二维颜色码 [[7,1,3]] | GHZ、40 逻辑块和中途前馈 | H、S、CNOT 的横向 Clifford 集合 | 完整通用计算仍需非 Clifford 资源；验证辅助块带来开销 |
| 三维 [[8,3,2]] 码 | 非 Clifford 采样和双副本测量 | 每 8 个物理比特编码 3 个逻辑比特；物理 T/S 图案实现逻辑 CCZ/CZ | 错误保护不对称；无横向 H；大量结果依赖错误检测和后选择 |

[[8,3,2]] 码的“3D”指码的立方体几何与算符结构，实验原子可以被排成平面阵列。其最小 Z 型逻辑算符权重为 2（d_Z=2），最小 X 型逻辑算符权重为 4（d_X=4），因此对 Z 型错误提供检测能力，对 X 型错误可提供纠正能力。原文所说的 Z/X basis distance 容易与最终读出基混淆：Z 错误由 X 型校验发现，X 错误由 Z 型校验发现，不能把两种距离倒过来。[p.5；Methods p.19，Fig.5a]

“48 个逻辑量子比特”对应 16 个 [[8,3,2]] 码块，共 128 个编码物理比特。全平台最多 280 个原子以及 40 个颜色码是另一组实验配置。不能用 280/48 来评价 [[8,3,2]] 的编码率，也不能把 48 比特结果自动赋予 d=7 表面码的保护能力。[p.5–7；Fig.4–5；ED Fig.6]

## 5. 横向门的容错性，以及关联解码为什么不可少

横向门让不同码块中的对应物理比特相互作用，避免单个故障在同一码块内部扩散成许多个错误。它仍允许错误跨码块传播。CNOT 的传播规则可写成：X_c → X_c X_t，Z_t → Z_c Z_t，X_t → X_t，Z_c → Z_c。下标 c 和 t 分别为控制与目标。[p.2–3；Methods p.16–18]

因此，如果两个块各自独立解码，就会把同一个物理故障造成的跨块综合征看成两个无关事件，失去重要证据。关联解码把整个逻辑电路中的检测事件放进一个超图：顶点是探测器，边或超边代表一个物理故障能翻转哪些探测器。这里的相关性可以由门的确定性传播产生，不要求硬件本身发生关联噪声。[Fig.2b；Methods p.14–15]

作者采用混合整数优化。若 E_j∈{0,1} 表示第 j 种故障是否出现，p_j 是该故障先验概率，则求解的目标是最大化 Σ_j[E_j log p_j+(1−E_j)log(1−p_j)]，并满足每个探测器的模 2 奇偶约束。等价地，最小化 Σ_j w_j E_j，w_j=log[(1−p_j)/p_j]。随后在软件中更新纠正帧。[Methods p.15]

这里求得的是先验模型下最可能的单个故障配置，并不自动等于对所有等价故障路径求和后的最优逻辑类解码。实验使用近似 Pauli 噪声权重，且主要是离线处理；求解器能求到最优，也不意味着该方法可以直接实时扩展到任意大的深逻辑电路。这些是方法边界，不削弱图 2 中“解码必须匹配实际逻辑门传播”的实验证据。[Methods p.14–15]

## 6. 逐项判断关键结果的力度

| 结果 | 报告值或趋势 | 正确的解释 | 来源 |
|---|---|---|---|
| 表面码 Bell 对 | d=3→5→7 时关联解码的错误指标下降；d=7 的 XX、ZZ 正确关联约 0.95 | 该电路有效阈值下的操作改善；不能将两种基测量直接当作完整过程层析 | p.3–4，Fig.2 |
| 逻辑零态初始化 | 99.91%（+0.04/−0.09 个百分点） | 带辅助逻辑标志验证、保留合格事件后的初始化质量 | p.4，Fig.3b |
| 4 逻辑比特 GHZ | 72(2)%；严格错误检测后 99.85%（+0.10/−1.0 个百分点） | 两个数对应不同筛选条件；最高值有后选择成本 | p.4，Fig.3c–e |
| 部分后选择 GHZ | 保留约一半事件时保真度约 90% | 质量与有效样本率可连续调节 | p.4–5，Fig.3d |
| 规模化颜色码 | 40 个码块、280 个物理比特；其中 20 块经辅助块验证 | 展示扩展与调度；不能解释为 40 个计算逻辑比特都跑了同一大算法 | p.5，Fig.4a–c |
| 中途前馈 Bell 态 | 77(2)%；最终错误检测后 92(2)% | 在线条件控制有效；保真度主要受原 GHZ 质量限制 | p.5，Fig.4d–e |
| 12 逻辑比特采样 | XEB 由 0.156(2) 增至 0.616(7) | 同一类电路的输出质量因检测后选择而提高 | p.7，Fig.5e |
| 48 逻辑比特电路 | 228 个逻辑双比特门、48 个 CCZ；XEB 约 0.1 | 含非 Clifford 门的复杂编码采样；并非确定性的无损通用算法 | p.7，Fig.5c–f |
| 双副本测量 | 12 比特态纯度 0.74(3)；逻辑子系统呈 Page 曲线 | 显示整体纯度与子系统纠缠，并支持该任务中 XEB 的解释 | p.7–8，Fig.6 |

图 2 图注明确说明其 Bell error 是由 ZZ 概率和 XX 奇偶关联估计的指标；Methods 给出保真度下界的验证，ED Fig.4 同时讨论其错误上界。跨论文比较时，应对齐指标定义、制备方式、是否后选择、解码方式与测量轮数，而不能只比较图中某个错误率。[Fig.2d；Methods p.18；ED Fig.4–5]

## 7. 为什么这个 [[8,3,2]] 电路能高效实现非 Clifford 操作

物理 T=diag(1,e^{iπ/4}) 是非 Clifford 门，但在一个量子纠错码上随意给每个物理比特做 T，通常会离开码空间。[[8,3,2]] 码的特别之处，是特定 T/T† 图案保留码结构，同时在同一码块的三个编码自由度上实现 CCZ；其他 S/S† 图案实现逻辑 CZ。通过交换物理原子位置，还能实现块内逻辑 CNOT。[Methods p.19–20；Fig.5a]

从逻辑算符检验 CCZ 最直观：CCZ·X_1·CCZ†=X_1 CZ_23，而 Z 算符保持不变。对三个逻辑 X 算符都验证对应关系，就可以确认逻辑门作用。这也解释了局域物理旋转如何转化为对编码自由度的逻辑纠缠。[Methods p.19–20]

它没有违背 Eastin–Knill 限制。这里没有一个在固定码上全由横向门构成的通用门集；三维码缺少横向 H。作者选择在开始制备 |+_L⟩、在结束做 X 基测量，再在中间交替执行所擅长的相位门和 CNOT，从而把任务对齐到码的自然门集。[p.5–6；Methods p.19–20]

所谓“硬件—编码—算法协同设计”，在这里有很具体的含义：搬运降低块间连接成本；码结构降低逻辑 CCZ 成本；算法选取适配这些门的采样电路。直接以“这套门不通用”否定其采样意义并不恰当，但从采样表现推断任意实用算法都会同样受益，也超出了证据。[p.5–8]

## 8. IQP、XEB 与量子优势：哪些是实际测到的

IQP 电路可写成 |+⟩^⊗N → 对角相位演化 → X 基测量。相位门在计算基中给大量比特串写入复杂符号，最后通过干涉把这些相位变成非平凡采样概率。块间 CNOT 虽非对角，却是计算基上的置换；把置换移到电路边界可把它吸收到更复杂的有效对角门中，因此保持 IQP 框架。[Methods p.20]

令 p(x) 是理想概率、q(x) 是测量概率、N 是逻辑比特数。论文先定义线性分数 L=2^N Σ_x p(x)q(x)−1，再除以该电路的理想值 L_ideal=2^N Σ_x p(x)^2−1。因此图中使用的归一化 XEB 为 L/L_ideal。理想复现为 1，均匀分布为 0。这里的分母不可省略，因为 IQP 电路的理想线性 XEB 不必等于 1；ED Fig.8 展示它随电路集合变化。[p.6–7；Methods p.20；ED Fig.8]

XEB 测的是输出样本与理想分布的加权相关性，并非普适等价于态保真度、总变差距离或计算优势的证书。作者认为在其 IQP 电路和合理噪声条件下 XEB 与保真度接近，并用双副本纯度作为额外一致性证据；这个论证有条件，不能一般化为“XEB=0.1 就是任意定义下的 10% 成功率”。[Methods p.20–22]

图 5f 的蓝线也是一个限定明确的基准：对相同平台门集的一种优化物理实现，用最佳测得的门、SPAM 和相干时间估算。它不是对所有可能物理算法或所有硬件的数学上界。Methods 还说明蓝线画的是估计物理态保真度，而红黑数据是 XEB，作者基于该任务中二者接近来比较。[Methods p.21]

本文为验证实验，刻意使用还能经典模拟的结构。48 比特电路每个目标比特串概率约需 2 秒的计算是作者当时特定硬件、软件和张量收缩方案的结果；新增层的耗时曲线包含复杂度外推。论文还分析通过切断电路并独立模拟分区来伪造一定 XEB 的可能性。不能把这些图当作已经完成排除所有经典近似方法的量子优势实验。[p.7–8；Methods p.21；ED Fig.8]

## 9. 后选择究竟付出了什么

如果每次实验保留的概率是 a，要得到 M 个合格样本，平均需要 M/a 次实验。接受分布实际是 q(x|accept)，应和接受率一起报告。这是统计预算的变化，不能只报最高保真度或最高 XEB。[Methods p.15–16]

最值得注意的细节在 ED Fig.7c：48 逻辑比特时，要求所有稳定子全部正确的最严格点只有 8 个样本，作者因此没有把该点放进正文图。正文约 0.1 的 48 比特 XEB 不能被随意称作“全部稳定子都正确后的高统计结果”。应连同滑动筛选阈值、保留率和误差条一起读。[p.30，ED Fig.7c]

滑动筛选也有不同实现。GHZ 部分基于关联解码的纠正权重；[[8,3,2]] 的多个规模直接按稳定子错误数筛选。12 逻辑比特为更细致排序，还利用各稳定子结果对应的 XEB。这个步骤使用了理想输出相关信息：在讨论不可经典验证的新任务时，不能默认同样的排序已经可用。后续更严格的评测可以固定筛选规则，或把标定集和最终评估集分开；这是阅读者建议，不是原文已完成的验证。[Methods p.16]

后选择并非总会使测量更低效。若抛弃低质量事件后，目标信号的幅度大幅提高，总体估计误差反而可能下降。但收益依赖具体可观测量；ED Fig.9b 显示小子系统与整体纯度可有不同趋势。比较资源时，要报告总实验次数、接受率、估计方差及实现同等精度所需时间。[p.8；ED Fig.9]

## 10. 双副本测量、Page 曲线与魔性

对两个相同态 ρ⊗ρ 测量子系统交换算符 SWAP_A，有 Tr[SWAP_A(ρ⊗ρ)]=Tr(ρ_A²)。实验通过成对 Bell 测量统计单态结果的奇偶性，估计这个期望值，再计算二阶 Rényi 熵 S_2(A)=−log₂ Tr(ρ_A²)。它测得的是二阶 Rényi 熵，不应直接当作 von Neumann 熵。[Methods p.21–22]

对整体近纯、充分扰乱的 N 比特态，小子系统通常近似最大混合，所以熵随子系统大小增长；子系统超过一半后，由整体纯态的两边纠缠相等，曲线回落。这就是文中的 Page 曲线。整体存在噪声时，右端不会回到零；编码检测把整体纯度提高，使曲线更接近目标形状。[Fig.6b]

与黑洞的联系是信息扰乱与 Page 曲线等概念层面的相似性。本文没有模拟完整黑洞动力学或建立量子引力实验，不能把“与黑洞相关的复杂系统”翻译成已经构造黑洞模型。[p.7]

魔性刻画超出稳定子态/Clifford 框架的资源。作者用 Bell difference sampling 测量 additive Bell magic，并观察它随逻辑 CCZ 数增加而增加。这是非 Clifford 资源的实验证据，但魔性、纠缠和实用计算优势是不同概念：Clifford 电路可以高度纠缠而仍易经典模拟，具有非 Clifford 资源也不自动保证每个有限实例难模拟。[Fig.6c；Methods p.22]

最后，作者把不同错误检测阈值下的逻辑 Pauli 观测量和纯度配对，并外推至纯度 1。这是一种基于噪声模型和拟合假设的误差缓解。拟合统计不确定度不包含所有模型偏差；它不能替代真正长时间运行中的纠错。对 Pauli 字符串的“全部 4^12 项”也应区别于为每一项独立安排一次测量，双副本数据允许共同估计大量量。[p.8；Methods p.22；Fig.6d]

## 11. 这篇 v1 中需要谨慎核对的原文细节

Methods p.19 在解释 CCZ 共轭作用时写出 X⊗I⊗I → (1/4)(X⊗I⊗I+X⊗Z⊗I+X⊗I⊗Z−X⊗Z⊗Z)，并把 CZ 写为 (1/4)(I⊗I+Z⊗I+I⊗Z−Z⊗Z)。按标准 Pauli 约定，这两个系数均应为 1/2；例如 CZ=diag(1,1,1,−1)，代入可直接核验。阅读版保留作者写法，并把更正判断单独列为注释，不把推断混入译文。

Methods p.20 有 X′_L3 = X_L3 ⊗ CZ_L2,L3；按前页 CCZ 的共轭规则应为 X_L3 CZ_L1,L2。ED Fig.6 的调度图注也有“第一组与第一组”交错的疑似笔误，按上下文应涉及另一组。涉及这些细节时请同时核对原 PDF 图和公式，勿把此译注当作作者勘误。

正文 p.7→8 将 0.616(7) 指向 Fig.5f，而 ED Fig.7 又说明 12 比特曲线和不同组的统计平均关系。阅读时应优先用数值、规模和 ED 图注对应其数据口径。参考文献 [80]、[99] 在该 v1 中仍标为准备中；本阅读版不把后来发表的结论倒灌到 2023 年原文。

## 12. 相关与类似工作：按问题而非单纯按年代比较

下表中的“与本文的关系”是阅读者基于原始论文的比较。只列每篇的直接相关点；跨平台精度和阈值没有按统一误差预算归一化。

| 类别 | 工作与原始链接 | 为什么值得配合阅读 | 与本文的关系 |
|---|---|---|---|
| 硬件前史 | Bluvstein et al., *A quantum processor based on coherent transport of entangled atom arrays*, Nature 604 (2022) [论文](https://www.nature.com/articles/s41586-022-04592-6) | 并行保相干搬运、动态非局域连接 | 解释本文把原子移动变成逻辑调度手段的硬件基础；本文 ref.[7] |
| 门保真度前提 | Evered et al., *High-fidelity parallel entangling gates on a neutral-atom quantum computer*, Nature 622 (2023) [预印本](https://arxiv.org/abs/2304.05420) | 并行里德伯 CZ 门达到约 99.5% 保真度 | 冗余编码要有效，新增门误差必须足够低；本文 ref.[8] |
| 同期表面码基准 | Google Quantum AI, *Suppressing quantum errors by scaling a surface code logical qubit*, Nature 614 (2023) [论文](https://www.nature.com/articles/s41586-022-05434-1) | d=5 与 d=3 的多轮表面码存储比较 | 重点是重复存储纠错；本文 Fig.2 重点是制备加纠缠门后的码距趋势；ref.[6] |
| 同码跨平台实验 | Honciuc Menendez, Ray & Vasmer, *Implementing fault-tolerant non-Clifford gates using the [[8,3,2]] color code*, PRA 109, 062438 (2024)，2023 预印本 [论文](https://arxiv.org/abs/2309.08663) | 使用离子与超导硬件测试该码的非 Clifford 门 | 可以把编码结构的价值与中性原子的并行、搬运能力分开比较；ref.[26] |
| 同码算法对照 | Wang et al., *Fault-Tolerant One-Bit Addition with the Smallest Interesting Colour Code*, Science Advances 10 (2024)，2023 预印本 [论文](https://arxiv.org/abs/2309.09893) | Quantinuum H1-1 上的编码一位加法，编码与非编码算术错误比较 | 是更小、语义明确的任务；本文侧重多块规模、采样和扰乱；ref.[27] |
| 解码后续 | Cain et al., *Correlated decoding of logical algorithms with transversal gates*，2024 预印本，2025 修订 [论文](https://arxiv.org/abs/2403.03272) | 将跨块门传播纳入联合解码，并研究不同解码器 | 系统发展本文尚未独立发表的关联解码方向；特定 Clifford 条件下减少门间综合征轮数的理论/数值研究 |
| 低开销架构 | Xu et al., *Constant-Overhead Fault-Tolerant Quantum Computation with Reconfigurable Atom Arrays*，2023 预印本 [论文](https://arxiv.org/abs/2308.08648) | 用可重构连接实现高编码率 qLDPC 的非局域校验 | 提供从小块编码走向较大码距、较低空间开销的设计路线；理论与模拟，不是本文已做实验；ref.[55] |
| 后续存储阈值基准 | Google Quantum AI and Collaborators, *Quantum error correction below the surface code threshold*, Nature 638 (2025)，2024 在线发表 [论文](https://www.nature.com/articles/s41586-024-08449-y) | 重复表面码存储下的明确低阈值缩放 | 便于界定“多轮存储阈值”和本文“终端测量电路有效阈值”的不同。该文页面列有 2026 更正，数字应以当前版本核对 |
| 同平台后续进展 | Bluvstein et al., *A fault-tolerant neutral-atom architecture for universal quantum computation*, Nature 649 (2026)，2025 在线发表 [论文](https://www.nature.com/articles/s41586-025-09848-5) | 研究重复纠错、通用逻辑、传态和电路中途物理复位 | 是追踪本文 Outlook 的直接后续：关注如何从编码采样推进到深电路和通用操作 |

推荐阅读顺序是：先读 2022 搬运论文和 2023 高保真门论文，理解硬件；再读 Google 2023 与本论文 Fig.2，理解阈值口径；然后用两篇 [[8,3,2]] 实验理解 CCZ；最后读关联解码与 2025/2026 的架构论文，辨认本文留下的任务如何被推进。

## 13. 用于组会或继续研究的讨论问题

1. 图 2 的增益有多少来自横向门本身，有多少来自联合解码补救非容错初始化？若换成多轮带噪制备和多轮 QEC，还能保持怎样的增益？
2. 在相同总实验时间、总原子数和目标估计精度下，最佳后选择阈值在哪里？应优化的目标是最高条件保真度，还是每秒获得的有效信息？
3. 如果理想采样概率已经无法算出，能否仅靠综合征、独立标定和双副本测量选择筛选阈值并验证结果？
4. 关联解码采用的是最可能配置，能否用更快近似解码和更准确噪声模型兼顾实时性与逻辑类准确率？
5. 将 [[8,3,2]] 小码升级为更大距离码，或切换到 qLDPC 后，原生非 Clifford 门、连接成本、测量和损失恢复之间的最优组合会如何改变？

## 14. 建议的精读方式

第一遍用 Fig.1–6 和本分析的结果表建立全貌。第二遍逐段读正文，特别标记 fault-tolerant、error detection、postselection 和 threshold 的具体使用条件。第三遍集中读 Methods 的 correlated decoding、sliding-scale error detection、surface code、classically hard circuits、physical implementations 和 two-copy measurements。最后核对 ED Fig.4–5、7–9；这些图给出了理解主结果所需的误差、接受率和模拟边界。

出版信息核对：本地来源是 2023-12-07 提交的 arXiv v1；[Nature 页面](https://www.nature.com/articles/s41586-023-06927-3) 记载在线发表于 2023-12-06，正式卷期为 Nature 626, 58–65 (2024)。日期差异来自提交、在线发表和卷期归档口径，不是阅读版混用了不同正文。
