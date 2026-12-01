---
title: "表面码：迈向实用的大规模量子计算"
source: "arXiv:1208.0928v2"
pages: 54
prepared: 2026-10-27
---

# 表面码：迈向实用的大规模量子计算

*Surface codes: Towards practical large-scale quantum computation*

Fowler · Mariantoni · Martinis · Cleland，2012。全文逐段英中对照，配套解读均为阅读者补充。

[三栏阅读版](reader.html) · [原PDF](original.pdf) · [详细分析](analysis.md) · [13项相关工作](related_work.md) · [校核说明](translation_notes.md)

## 页码索引

[p.1](#P01) · [p.2](#P02) · [p.3](#P03) · [p.4](#P04) · [p.5](#P05) · [p.6](#P06) · [p.7](#P07) · [p.8](#P08) · [p.9](#P09) · [p.10](#P10) · [p.11](#P11) · [p.12](#P12) · [p.13](#P13) · [p.14](#P14) · [p.15](#P15) · [p.16](#P16) · [p.17](#P17) · [p.18](#P18) · [p.19](#P19) · [p.20](#P20) · [p.21](#P21) · [p.22](#P22) · [p.23](#P23) · [p.24](#P24) · [p.25](#P25) · [p.26](#P26) · [p.27](#P27) · [p.28](#P28) · [p.29](#P29) · [p.30](#P30) · [p.31](#P31) · [p.32](#P32) · [p.33](#P33) · [p.34](#P34) · [p.35](#P35) · [p.36](#P36) · [p.37](#P37) · [p.38](#P38) · [p.39](#P39) · [p.40](#P40) · [p.41](#P41) · [p.42](#P42) · [p.43](#P43) · [p.44](#P44) · [p.45](#P45) · [p.46](#P46) · [p.47](#P47) · [p.48](#P48) · [p.49](#P49) · [p.50](#P50) · [p.51](#P51) · [p.52](#P52) · [p.53](#P53) · [p.54](#P54)

<a id="P01"></a>
## 原PDF第1页


<a id="S0001"></a>

**Source:** p.1 S0001 · [原页](original.pdf#page=1)

**Original:** Surface codes: Towards practical large-scale quantum computation

**中文:** 表面码：迈向实用的大规模量子计算

**解读（阅读者补充）:** 题名强调表面码作为大规模、容错量子计算的实现途径。

<a id="S0002"></a>

**Source:** p.1 S0002 · [原页](original.pdf#page=1)

**Original:** Austin G. Fowler Centre for Quantum Computation and Communication Technology, School of Physics, The University of Melbourne, Victoria 3010, Australia

**中文:** Austin G. Fowler；澳大利亚墨尔本大学物理学院，量子计算与通信技术中心，维多利亚州3010。

**解读（阅读者补充）:** 第一作者及其工作单位。

<a id="S0003"></a>

**Source:** p.1 S0003 · [原页](original.pdf#page=1)

**Original:** Matteo Mariantoni Department of Physics, University of California, Santa Barbara, CA 93106-9530, USA and California Nanosystems Institute, University of California, Santa Barbara, CA 93106-9530, USA

**中文:** Matteo Mariantoni；美国加利福尼亚大学圣巴巴拉分校物理系，加利福尼亚州圣巴巴拉93106-9530；以及该校加利福尼亚纳米系统研究所，同址。

**解读（阅读者补充）:** 第二作者列出两个所属单位。

<a id="S0004"></a>

**Source:** p.1 S0004 · [原页](original.pdf#page=1)

**Original:** John M. Martinis and Andrew N. Cleland California Nanosystems Institute, University of California, Santa Barbara, CA 93106-9530, USA (Dated: October 26, 2012)

**中文:** John M. Martinis和Andrew N. Cleland；美国加利福尼亚大学圣巴巴拉分校加利福尼亚纳米系统研究所，加利福尼亚州圣巴巴拉93106-9530。（日期：2012年10月26日）

**解读（阅读者补充）:** 作者署名及本版本所标日期。

<a id="S0005"></a>

<a id="S0006"></a>

**Source:** p.1 S0005, S0006 · [原页](original.pdf#page=1)

**Original:** This article provides an introduction to surface code quantum computing. We first estimate the size and speed of a surface code quantum computer. We then introduce the concept of the stabilizer, using two qubits, and extend this concept to stabilizers acting on a two-dimensional array of physical qubits, on which we implement the surface code. We next describe how logical qubits are formed in the surface code array and give numerical estimates of their fault-tolerance. We outline how logical qubits are physically moved on the array, how qubit braid transformations are constructed, and how a braid between two logical qubits is equivalent to a controlled-NOT. We then describe the single-qubit Hadamard, Sˆ and Tˆ operators, completing the set of required gates for a universal quantum computer. We conclude by briefly discussing physical implementations of the surface code. We include a number of appendices in which we provide supplementary information to the main text.

**中文:** 本文介绍表面码量子计算。我们首先估算表面码量子计算机的规模和速度；随后以两个量子比特为例引入稳定子的概念，并将这一概念推广到作用于物理量子比特二维阵列的稳定子，在该阵列上实现表面码。接着，我们说明如何在表面码阵列中构造逻辑量子比特，并以数值估算其容错能力。我们概述如何在阵列上实际移动逻辑量子比特、如何构造量子比特的编织变换，以及两个逻辑量子比特之间的编织为何等价于受控非门。然后介绍单量子比特Hadamard、Ŝ和T̂算符，从而补齐通用量子计算机所需的门集合。最后简要讨论表面码的物理实现。文末若干附录为正文提供补充资料。

**解读（阅读者补充）:** 摘要给出完整路线：物理稳定子测量→逻辑编码与纠错→孔洞移动和编织CNOT→通用门集。开头的资源估算包含魔态制备开销，不能仅按存储逻辑比特数理解机器规模。

<a id="S0007"></a>

**Source:** p.1 S0007 · [原页](original.pdf#page=1)

**Original:** PACS numbers: 03.67.Lx

**中文:** PACS分类号：03.67.Lx。

**解读（阅读者补充）:** 原文的物理学分类标识。

<a id="S0008"></a>

<a id="S0009"></a>

<a id="S0010"></a>

**Source:** p.1 S0008, S0009, S0010 · [原页](original.pdf#page=1)

**Original:** In this article we describe the surface code approach to quantum computing. We have attempted to maximize clarity and simplicity, while perhaps sacrificing some rigor. The article is targeted at an audience with a good grounding in basic quantum mechanics, but assumes no additional knowledge regarding surface codes, error correction, or topological information processing. We do however assume some prior knowledge of the basics of qubits and quantum computing, including familiarity with single qubit operations such as Xˆ bit-flips and Zˆ phase-flips, the Hadamard gate, and the two-qubit controlled-NOT (CNOT) gate as well as the multi-qubit Toffoli gate. We also assume a working understanding of quantum circuits and their terminology. We refer the uninitiated reader to one of the excellent texts on this topic, e.g. Ref. [1] or [2].

**中文:** 本文描述量子计算的表面码方案。我们力求表述清晰、简单，因而可能牺牲一些严谨性。目标读者应具备扎实的基础量子力学知识，但无需预先了解表面码、纠错或拓扑信息处理。不过，我们假定读者已了解量子比特和量子计算的基本知识，包括单量子比特操作，例如X̂比特翻转、Ẑ相位翻转、Hadamard门，双量子比特受控非门（CNOT），以及多量子比特Toffoli门；也假定读者能够理解量子线路及其术语。对尚不熟悉这些内容的读者，我们推荐该领域的优秀教材，例如文献[1]或[2]。

**解读（阅读者补充）:** 这是阅读前提而非摘要续文。作者明确采用教学性简化，因此后文自由度计数和“静止态”等表述宜结合稳定子子空间的严格定义理解。

<details><summary>原版段落与公式截图</summary>

![S0008 原文](assets/source_S0008_1.png)

</details>

<a id="S0011"></a>

**Source:** p.1 S0011 · [原页](original.pdf#page=1)

**Original:** I. BACKGROUND

**中文:** I. 背景

**解读（阅读者补充）:** 本节先介绍来源、阈值优势与资源成本。

<a id="S0012"></a>

<a id="S0013"></a>

**Source:** p.1 S0012, S0013 · [原页](original.pdf#page=1)

**Original:** Quantum computers provide a means to solve certain problems that cannot be solved in a reasonable period of time using a conventional, classical computer. These problems include factoring very large numbers into their primes, which on a quantum computer can be accomplished relatively quickly using Shor’s algorithm [3], and searching large, unstructured data sets, which can be done on a quantum computer using Grover’s search algorithm [4, 5]. A number of physical systems are being explored for their use in quantum computing, including ions, spins in semiconductors, and superconducting circuits [6, 7]. However, none of these systems perform sufficiently well to serve directly as computational qubits. It is however possible to construct a logical qubit from a collection of physical qubits, such that the logical qubit performs much better than the individual physical qubits.

**中文:** 量子计算机提供了一种途径，可求解某些传统经典计算机无法在合理时间内解决的问题。这些问题包括将非常大的整数分解为素因数——量子计算机可用Shor算法[3]较快完成——以及搜索庞大的无结构数据集——可使用Grover搜索算法[4,5]完成。人们正在探索多种可用于量子计算的物理系统，包括离子、半导体中的自旋以及超导电路[6,7]。但是，这些系统的性能都还不足以直接充当计算量子比特。不过，可以把若干物理量子比特组合成一个逻辑量子比特，使其性能远好于单个物理量子比特。

**解读（阅读者补充）:** “逻辑量子比特”把信息编码进多体子空间，再通过冗余测量辨识错误；其改善并非由简单复制未知量子态获得。此处关于硬件性能的判断对应论文2012年的语境。

<details><summary>原版段落与公式截图</summary>

![S0012 原文](assets/source_S0012_1.png)
![S0012 原文](assets/source_S0012_2.png)

</details>

<a id="S0014"></a>

**Source:** p.1 S0014 · [原页](original.pdf#page=1)

**Original:** One approach to building a quantum computer is based on surface codes [8, 9], operated as stabilizer codes [10]. The surface codes evolved from an invention of Alexei Kitaev known as toric codes [11–14], which arose from his efforts to develop simple models for topological order, using qubits distributed on the surface of a toroid. The toroidal geometry employed by Kitaev turned out to be unnecessary, and planar versions (thus “surface codes”) were developed by Bravyi and Kitaev as well as Freedman and Meyer [8, 15].

**中文:** 一种构建量子计算机的方案以表面码[8,9]为基础，并将其作为稳定子码[10]运行。表面码源于Alexei Kitaev提出的环面码[11–14]；后者来自他为拓扑序建立简单模型的研究，其中量子比特分布在环面表面上。后来发现，Kitaev采用的环面几何并非必需；Bravyi和Kitaev，以及Freedman和Meyer发展出了平面版本[8,15]，因而称为“表面码”。

**解读（阅读者补充）:** 拓扑保护依赖局部校验及不可收缩的逻辑算符结构；平面上的边界和缺陷可提供类似于环面非平凡回路的编码自由度。

<details><summary>原版段落与公式截图</summary>

![S0014 原文](assets/source_S0014_1.png)

</details>

<a id="S0015"></a>

<a id="S0016"></a>

**Source:** p.1 S0015, S0016 · [原页](original.pdf#page=1)

**Original:** One of the significant advantages of surface codes is their relative tolerance to local errors, as was first described by Preskill and co-workers [16]. In this publication, the critical logical CNOT operation was implemented using stacked layers of surfaces, a threedimensional structure that significantly complicates potential physical implementations, but the ability of the surface codes to withstand large error rates was apparent: These authors showed that the surface codes could handle error rates of almost 3% per surface code clock cycle, assuming the ability to measure a four-qubit operator.

**中文:** 表面码的显著优点之一，是对局部错误具有较高容忍度，Preskill及其合作者最早对此作了描述[16]。在那项工作中，关键的逻辑CNOT操作通过堆叠的表面层实现，形成三维结构，使潜在的物理实现显著复杂化；不过，表面码承受高错误率的能力已十分明显：这些作者表明，假定能够测量四量子比特算符，表面码可处理每个表面码时钟周期接近3%的错误率。

**解读（阅读者补充）:** 这里3%的条件是假设直接进行四体算符测量。把四体测量拆成有噪声的单比特与双比特门后，错误位置与传播路径改变，不能直接沿用这一阈值。

<details><summary>原版段落与公式截图</summary>

![S0015 原文](assets/source_S0015_1.png)

</details>

<a id="S0017"></a>

**Source:** p.1 S0017 · [原页](original.pdf#page=1)

**Original:** Raussendorf and co-workers then discovered that the logical CNOT operation could be implemented by braid transformations on a single surface, a highly significant simplification [17–19]. These authors also evaluated error tolerances for a fully planar implementation using only one- and two-qubit nearest-neighbor gates, arriving at an

**中文:** 随后，Raussendorf及其合作者发现，逻辑CNOT操作可以通过单个表面上的编织变换实现，这是一项极其重要的简化[17–19]。他们还评估了仅使用最近邻单量子比特门和双量子比特门的全平面实现的错误容限，得到的错误阈值为——

**解读（阅读者补充）:** 本句跨页；下一页续给出0.75%每操作。编织改变逻辑算符的拓扑关联，避免依赖堆叠三维硬件。

<details><summary>原版段落与公式截图</summary>

![S0017 原文](assets/source_S0017_1.png)

</details>

<a id="P02"></a>
## 原PDF第2页


<a id="S0018"></a>

**Source:** p.2 S0018 · [原页](original.pdf#page=2)

**Original:** error threshold of 0.75% per operation.

**中文:** （接上页）每次操作0.75%。

**解读（阅读者补充）:** 这是前页最近邻全平面实现的错误阈值，分母是每次操作，而非前段的整个测量周期。

<details><summary>原版段落与公式截图</summary>

![S0018 原文](assets/source_S0018_1.png)

</details>

<a id="S0019"></a>

**Source:** p.2 S0019 · [原页](original.pdf#page=2)

**Original:** The literature on surface codes is somewhat opaque. Increasingly accessible descriptions have appeared in more recent publications [20, 21], including thorough analyses of errors and their propagation [21, 22] and the ongoing development of efficient classical control software [23]. A number of authors are working on improving the classical processing associated with the surface code [24– 28], as well as other two-dimensional topological codes [29–32].

**中文:** 关于表面码的文献有些晦涩。较近的研究已给出越来越易于理解的描述[20,21]，包括对错误及其传播的全面分析[21,22]，以及高效经典控制软件的持续开发[23]。许多作者正在改进表面码所需的经典处理[24–28]，也在研究其他二维拓扑码[29–32]。

**解读（阅读者补充）:** 容错同时需要量子硬件和经典译码：稳定子测量产生综合征，经典算法根据时空综合征推断恢复操作。

<details><summary>原版段落与公式截图</summary>

![S0019 原文](assets/source_S0019_1.png)

</details>

<a id="S0020"></a>

**Source:** p.2 S0020 · [原页](original.pdf#page=2)

**Original:** The tolerance of surface codes to errors, with a peroperation error rate as high as about 1% [22, 23], is far less stringent than that of other quantum computational approaches. For example, calculations of error tolerances of the Steane and Bacon-Shor codes, implemented on two-dimensional lattices with nearest-neighbor coupling, find per-step thresholds of about 2 × 10−5 [33, 34], thus requiring three orders of magnitude lower error rate than the surface code. The error tolerance of the surface code, along with a simple two-dimensional physical layout with only nearest-neighbor coupling, makes a surface code architecture one of the most realistic approaches to building a solid-state quantum computer.

**中文:** 表面码可容忍高达约1%的每操作错误率[22,23]，对错误率的要求比其他量子计算方案宽松得多。例如，对二维最近邻耦合晶格上实现的Steane码和Bacon–Shor码的错误容限计算，得到的每步阈值约为2×10⁻⁵[33,34]，因而要求比表面码低三个数量级的错误率。表面码的错误容忍度，加上仅需最近邻耦合的简单二维物理布局，使表面码架构成为构建固态量子计算机最现实的方案之一。

**解读（阅读者补充）:** 阈值比较依赖所选几何、门集合和噪声模型；这里比较的是原文给定的二维最近邻实现。高阈值允许在实验可及的门保真度下用增大码距来压低逻辑错误。

<details><summary>原版段落与公式截图</summary>

![S0020 原文](assets/source_S0020_1.png)

</details>

<a id="S0021"></a>

**Source:** p.2 S0021 · [原页](original.pdf#page=2)

**Original:** As the reader will discover, the price paid for the high error tolerance is that implementations of the surface code involve large numbers of physical qubits — as do most other approaches to quantum computing [33, 34]. It takes a minimum of thirteen physical qubits to implement a single logical qubit. A reasonably fault-tolerant logical qubit that can be used effectively in a surface code takes of order 103 to 104 physical qubits.1 The number of physical qubits needed to find a number’s prime factors, using Shor’s algorithm [3], depends on a tradeoff between physical size and time of computation. These trade-offs are apparent in Table I, where we display the approximate number of computational logical qubits, the number of sequential Toffoli gates, and the number of total Toffoli gates needed to factor an N-bit number, for different types of factoring circuits.2 In general, while the computational time gets smaller as one moves down the table, the spatial extent of the circuit becomes larger, as the number of logical qubits (the circuit “footprint”) scales with the ratio of the total number of Toffoli gates to the number of sequential Toffoli gates.

**中文:** 读者将看到，高错误容忍度的代价是：表面码实现需要大量物理量子比特——大多数其他量子计算方案也如此[33,34]。实现一个逻辑量子比特至少需要十三个物理量子比特。要得到容错能力足够、能在表面码中有效使用的逻辑量子比特，通常需要10³至10⁴个物理量子比特。¹ 使用Shor算法[3]寻找一个数的素因数所需的物理量子比特数，取决于物理规模与计算时间之间的权衡。表I展示了这些权衡：对于不同类型的分解线路，表中列出了分解N位二进制整数所需的计算逻辑量子比特近似数目、串行Toffoli门数及Toffoli门总数。² 一般而言，沿表格向下，计算时间缩短，但线路的空间规模增加，因为逻辑量子比特数（线路的“占地面积”）随Toffoli门总数与串行Toffoli门数之比而缩放。

**解读（阅读者补充）:** 串行门数反映关键路径深度，总门数/深度反映平均并行度；提高并行度通常需要更多逻辑比特和辅助资源。“至少十三个”是最小演示规模，不能等同于可运行长算法的容错规模。

<details><summary>原版段落与公式截图</summary>

![S0021 原文](assets/source_S0021_1.png)

</details>

<a id="S0024"></a>
<a id="C001"></a>

**Source:** p.2 S0024 · [原页](original.pdf#page=2)

<a id="T001"></a>

![T001](assets/T001.png)

**Placed near:** S0021; source p.2

**Original:** TABLE I. Trade-off between number of computational logical qubits and number of sequential and total Toffoli gate operations for factoring an N-bit number into its primes using Shor’s algorithm. Each line in the table corresponds to a different quantum circuit implementing the algorithm. The physical size of a circuit scales with the ratio of the total number of Toffoli gates to the number of sequential Toffoli gates.

**中文:** 表I. 用Shor算法把N位二进制整数分解为素因数时，计算逻辑量子比特数、串行Toffoli门数与Toffoli门总数之间的权衡。表中每一行对应实现该算法的不同量子线路。线路的物理规模随Toffoli门总数与串行Toffoli门数之比而缩放。

**解读（阅读者补充）:** 看表时应同时比较存储宽度、关键路径和总工作量；仅比较门总数不足以判断运行时间。表内原始数值保留于原表图像。

<details><summary>原版段落与公式截图</summary>

![S0024 原文](assets/source_S0024_1.png)

</details>

<a id="S0022"></a>

<a id="S0025"></a>

<a id="S0026"></a>

<a id="S0027"></a>

**Source:** p.2 S0022, S0025, S0026, S0027 · [原页](original.pdf#page=2)

**Original:** We can make a rough estimate of the time and circuit size needed to factor a number with N = 2, 000 bits (600 decimal digits), using a circuit size scaling as in the first line of Table I, and making assumptions about the physical qubit error rates and gate times; more details on this estimate are provided in Appendix M.3 This Shor’s algorithm implementation is constructed from ideas in Ref. [35–37], and involves a resource-intensive modular exponentiation that requires approximately 40N3 ≈ 3 × 1011 sequential Toffoli gates. The modular exponentiation thus determines the total execution time for the factoring algorithm. A highly optimized version of this circuit [41] can complete each Toffoli gate in approximately three physical qubit measurement cycles. If we assume a physical qubit measurement time of 100 ns, it will take about 26.7 hours to complete the exponentiation.

**中文:** 我们可以粗略估算分解一个N=2,000位二进制整数（约600位十进制数）所需的时间和线路规模：采用表I第一行的线路规模标度，并对物理量子比特错误率和门时间作一些假设；附录M给出更详细的估算。³ 这一Shor算法实现结合了文献[35–37]中的思想，包含资源消耗很大的模幂运算，约需40N³≈3×10¹¹个串行Toffoli门。因此，模幂运算决定了分解算法的总执行时间。高度优化的线路版本[41]可在约三个物理量子比特测量周期内完成一个Toffoli门。如果假定物理量子比特的测量时间为100 ns，完成模幂运算大约需要26.7小时。

**解读（阅读者补充）:** 估算使用40×2000³=3.2×10¹¹和每门300 ns，得到9.6×10⁴秒≈26.7小时。这里的时间瓶颈来自需要顺序执行的门，增添并行魔态工厂不能直接缩短这条关键路径。

<details><summary>原版段落与公式截图</summary>

![S0022 原文](assets/source_S0022_1.png)
![S0022 原文](assets/source_S0022_2.png)

</details>

<a id="S0023"></a>

**Source:** p.2 S0023 · [原页](original.pdf#page=2)

**Original:** 1 This number depends strongly on the rate that errors occur on the physical qubits. 2 A Toffoli gate is a three-qubit gate, with two controls determining the result on one target. The Toffoli can be described as a “controlled-controlled NOT”: If both controls are “true”, the target is flipped, “false”→“true” or “true”→“false”, while otherwise the target is unchanged. This reversible gate can be implemented in quantum logic using a combination of two-qubit controlled-NOTs and single qubit gates, and can be used to construct any arithmetical operation. The Toffoli is needed to implement Shor’s algorithm; see Ref. [1, 2].

**中文:** ¹ 这个数目强烈依赖于物理量子比特发生错误的速率。² Toffoli门是三量子比特门，两个控制比特决定一个目标比特的结果。它可描述为“受控受控非门”：若两个控制均为“真”，则目标翻转，由“假”变“真”或由“真”变“假”；否则目标不变。这个可逆门可用双量子比特受控非门与单量子比特门的组合在量子逻辑中实现，并可用来构造任意算术运算。实现Shor算法需要Toffoli门，见文献[1,2]。

**解读（阅读者补充）:** 脚注1说明编码开销取决于物理错误率与目标逻辑错误率。脚注2介绍Toffoli的经典可逆真值规则，其量子实现还必须保持叠加态相干性。

<details><summary>原版段落与公式截图</summary>

![S0023 原文](assets/source_S0023_1.png)

</details>

图表说明 T001 已放在首次实质讨论处：[跳到图表](#T001)。

<a id="S0028"></a>

**Source:** p.2 S0028 · [原页](original.pdf#page=2)

**Original:** The spatial extent of the circuit is determined in part by the number of computational logical qubits, which for this circuit is about 2N = 4,000. A much larger part of the surface code is however needed to generate and purify the special ancilla |ALi states that are used in the Toffoli gates. Each Toffoli gate consumes seven |ALi states [37]. In total, the exponentiation circuit therefore requires approximately 280N3 ≈ 2.2 × 1012 |ALi states. The surface code must be able to generate these states at a rate sufficient to keep pace with the exponentiation circuit.

**中文:** 线路的空间规模部分取决于计算逻辑量子比特数；对此线路，约为2N=4,000。然而，表面码中大得多的一部分区域要用于产生和纯化Toffoli门使用的特殊辅助态|A_L⟩。每个Toffoli门消耗七个|A_L⟩态[37]。因此，整个模幂线路总共需要约280N³≈2.2×10¹²个|A_L⟩态。表面码必须以足够快的速率产生这些态，以跟上模幂线路的消耗。

**解读（阅读者补充）:** 通用容错计算中的非Clifford资源通过魔态提供。这里每Toffoli七个辅助态，使总魔态吞吐量远大于计算寄存器的存储需求，工厂因而主导面积。

<details><summary>原版段落与公式截图</summary>

![S0028 原文](assets/source_S0028_1.png)

</details>

<a id="S0029"></a>

<a id="S0030"></a>

**Source:** p.2 S0029, S0030 · [原页](original.pdf#page=2)

**Original:** The number of physical qubits needed to define a logical qubit is strongly dependent on the error rate in the physical qubits. Error rates just below the threshold require larger numbers of physical qubits per logical qubit, while error rates substantially smaller than the threshold allow smaller numbers of physical qubits. Here we assume an error rate approximately one-tenth the threshold rate, which implies that we need about 14,500 physical qubits per logical qubit to give a sufficiently low logical error rate to successfully execute the algorithm.

**中文:** 定义一个逻辑量子比特所需的物理量子比特数，强烈依赖于物理量子比特的错误率。若错误率仅略低于阈值，每个逻辑量子比特就需要更多物理量子比特；若错误率显著低于阈值，则可使用更少的物理量子比特。这里假设错误率约为阈值的十分之一；为使逻辑错误率足够低、能够成功执行算法，每个逻辑量子比特约需14,500个物理量子比特。

**解读（阅读者补充）:** 阈值以下的逻辑错误随码距近似指数下降；当p/p_th接近1时，同样的目标失败率要求大得多的码距。14,500是此处整算法成功概率约束下的资源参数。

<details><summary>原版段落与公式截图</summary>

![S0029 原文](assets/source_S0029_1.png)

</details>

<a id="S0031"></a>

**Source:** p.2 S0031 · [原页](original.pdf#page=2)

**Original:** We can now estimate the number of physical qubits

**中文:** 现在可以估算我们的整数分解问题需要多少物理量子比特。

**解读（阅读者补充）:** 下页继续分别计算计算寄存器与魔态工厂的面积。

<details><summary>原版段落与公式截图</summary>

![S0031 原文](assets/source_S0031_1.png)

</details>

<a id="S0032"></a>

**Source:** p.2 S0032 · [原页](original.pdf#page=2)

**Original:** 3 We look at this circuit in detail, as it has the smallest footprint, albeit with the longest factoring time.

**中文:** ³ 我们详细考察此线路，因为它占地最小，尽管其分解时间最长。

**解读（阅读者补充）:** 选择表I第一行是面积优先的权衡，并不意味着它在运行时间上最优。

<details><summary>原版段落与公式截图</summary>

![S0032 原文](assets/source_S0032_1.png)

</details>

<a id="P03"></a>
## 原PDF第3页


<a id="S0033"></a>

<a id="S0034"></a>

**Source:** p.3 S0033, S0034 · [原页](original.pdf#page=3)

**Original:** needed for our factoring problem. The 4,000 computational logical qubits require a total of about 4000 × 14, 500 = 58 million physical qubits. As discussed in Appendix M, generating and purifying one |ALi state takes a surface code area of about 800,000 physical qubits, and takes about 100 µs. Generating the full set of 2.2 × 1012 |ALi states over the 26.7 hours of execution takes about a billion physical qubits. The computational qubits, which are separate from those used to generate the |ALi states, therefore comprise less than 6% of the quantum computer footprint, so in total we see that with the assumed error rate, the full quantum computer needs about a billion physical qubits, operating for about one day.

**中文:** （接上页）4,000个计算逻辑量子比特总共需要约4,000×14,500=5,800万个物理量子比特。正如附录M所述，产生并纯化一个|A_L⟩态，需要约800,000个物理量子比特的表面码面积，耗时约100 μs。若要在26.7小时执行期间产生全部2.2×10¹²个|A_L⟩态，则约需十亿个物理量子比特。计算量子比特与产生|A_L⟩态使用的比特分开，因此前者占量子计算机总面积不足6%。于是，在所假定的错误率下，整台量子计算机约需十亿个物理量子比特，运行约一天。

**解读（阅读者补充）:** 魔态工厂数量由所需吞吐量除以单工厂产率决定：总态数/运行时间×单态生产时间×工厂面积，给出约10⁹量级。计算寄存器仅约5.8×10⁷，解释了不足6%的比例。

<details><summary>原版段落与公式截图</summary>

![S0033 原文](assets/source_S0033_1.png)

</details>

<a id="S0035"></a>

<a id="S0036"></a>

**Source:** p.3 S0035, S0036 · [原页](original.pdf#page=3)

**Original:** The size of the quantum computer is quite sensitive to the error rate in the physical qubits. For example, improving the overall error rate by about a factor of ten, as detailed in Appendix M, can reduce the number of physical qubits by about an order of magnitude, to about 130 million, although leaving the execution time unchanged.

**中文:** 量子计算机的规模对物理量子比特错误率十分敏感。例如，按附录M所详述的方法，将总体错误率改善约十倍，可以使物理量子比特数量降低约一个数量级，降至约1.3亿个，而执行时间保持不变。

**解读（阅读者补充）:** 物理错误降低后，可缩小码距和蒸馏工厂的编码开销；串行模幂步骤与测量时间没有改变，因此算法时间仍相同。

<details><summary>原版段落与公式截图</summary>

![S0035 原文](assets/source_S0035_1.png)

</details>

<a id="S0037"></a>

<a id="S0038"></a>

**Source:** p.3 S0037, S0038 · [原页](original.pdf#page=3)

**Original:** Further reduction of the qubit overhead can in principle be achieved by speeding up the surface code operation. Faster operation means fewer qubits are needed to generate |ALi states at the necessary rate. Note however that the algorithm execution time is set by the modular exponentiation, and can only be reduced by reducing the measurement time. However, as will be clear later, operating a surface-code-based quantum computer requires intimate classical monitoring and control of the physical qubits, with the control circuitry driven by classical logic. Reducing the logical gate time will then put severe demands on this classical control hardware. Given the current speed of digital logic, logical gate times for the quantum computer in the range of 0.1-10 microseconds are probably realistic. Longer logical gate times can be used, however this requires more qubits one keeps the overall execution time constant. The number of qubits can be reduced by slowing down the modular exponentiation, as then the rate of |ALi consumption is reduced, resulting in a smaller footprint for the |ALi production. This may, however, lead to unacceptably long factoring times. We return to this question, and the issue of physical implementations, in a brief discussion at the end of this article.

**中文:** 原则上，加快表面码运行还能进一步减少量子比特开销。运行更快意味着，以所需速率产生|A_L⟩态所需的量子比特更少。不过，算法执行时间由模幂运算决定，只有缩短测量时间才能降低。后文将说明，运行基于表面码的量子计算机，需要对物理量子比特进行紧密的经典监测和控制，控制电路由经典逻辑驱动。因此，缩短逻辑门时间会对经典控制硬件提出严苛要求。考虑到目前数字逻辑的速度，量子计算机的逻辑门时间处于0.1–10微秒范围可能较为现实。也可采用更长的逻辑门时间，但若要保持总体执行时间不变，就需要更多量子比特。若减慢模幂运算，也可以减少量子比特数，因为这会降低|A_L⟩态的消耗速率，从而缩小|A_L⟩态生产区域的面积；然而，这可能导致无法接受的分解时间。本文末尾的简短讨论将再次涉及这一问题和物理实现。

**解读（阅读者补充）:** 两种时间尺度要分清：工厂产态的速率决定工厂并行数量，算法关键路径则受测量延迟约束。此处数字逻辑速度及现实时间范围均是2012年的估计；原句“requires more qubits one keeps”按“若保持总执行时间”理解。

<details><summary>原版段落与公式截图</summary>

![S0037 原文](assets/source_S0037_1.png)

</details>

<a id="S0039"></a>

**Source:** p.3 S0039 · [原页](original.pdf#page=3)

**Original:** II. INTRODUCTION

**中文:** II. 引言

**解读（阅读者补充）:** 本节建立算符约定与稳定子测量的基础。

<a id="S0040"></a>

<a id="S0041"></a>

<a id="S0042"></a>

<a id="S0043"></a>

**Source:** p.3 S0040, S0041, S0042, S0043 · [原页](original.pdf#page=3)

**Original:** Quantum computation relies on the use of qubits, which are two-level quantum systems. The prototypical two-level system is an electron spin in a magnetic field, from which much of the terminology originates; all of the quantum properties of an electron spin are captured by the algebra of the Pauli operators ˆσx, ˆσy, ˆσz and the identity ˆI. In keeping with the literature on quantum computation, we will be using the qubit operators Xˆ, Yˆ and Zˆ, defined in terms of the Pauli operators by Xˆ = ˆσx, Yˆ = −iσˆy, and Zˆ = ˆσz (see Appendix A). The algebra of the qubit operators is almost identical to that of the Pauli operators: Xˆ 2 = −Yˆ 2 = Zˆ2 = ˆI, XˆZˆ = −ZˆX, ˆ h X, ˆ Yˆ i ≡ XˆYˆ − Yˆ Xˆ = −2Z, ˆ (1) where the last relation holds for cyclic permutations of Xˆ, Yˆ and Zˆ, except for [Z, ˆ Xˆ] = +2Yˆ .

**中文:** 量子计算依赖量子比特，即两能级量子系统。典型的两能级系统是磁场中的电子自旋，许多术语由此而来；电子自旋的全部量子性质可用Pauli算符σ̂_x、σ̂_y、σ̂_z与单位算符Î的代数表示。按照量子计算文献的用法，本文采用量子比特算符X̂、Ŷ和Ẑ，其定义为X̂=σ̂_x、Ŷ=−iσ̂_y、Ẑ=σ̂_z（见附录A）。量子比特算符的代数与Pauli算符几乎相同：X̂²=−Ŷ²=Ẑ²=Î，X̂Ẑ=−ẐX̂，[X̂,Ŷ]≡X̂Ŷ−ŶX̂=−2Ẑ。（1）最后一个关系也适用于X̂、Ŷ、Ẑ的循环置换，但[Ẑ,X̂]=+2Ŷ除外。

**解读（阅读者补充）:** 须保留原文的特殊Y写法，但原文此处存在符号不一致：按标准σ_y=[[0,−i],[i,0]]，ZX=+iσ_y，故本段的Y=−iσ_y与后文Y=ZX相差负号。式（1）的[X,Y]=−2Z、[Y,Z]=−2X、[Z,X]=+2Y及附录矩阵对应Y=ZX；后续运算依正文的ZX定义核对。两种Y均有Y²=−I，均不同于通常Hermitian Pauli σ_y。

<details><summary>原版段落与公式截图</summary>

![S0040 原文](assets/source_S0040_1.png)
![S0040 原文](assets/source_S0040_2.png)

</details>

<a id="S0044"></a>

<a id="S0045"></a>

**Source:** p.3 S0044, S0045 · [原页](original.pdf#page=3)

**Original:** Any two-level quantum system that satisfies the relations (1) can in principle be used as a qubit. In fact, any system in which one can define Xˆ and Zˆ operators that satisfy the relations (1) can be used as a qubit, even if the system has more than two degrees of freedom.4 Just having Xˆ and Zˆ operators on a qubit is not sufficient, as a quantum computer needs a few more single-qubit gates as well as an entangling two-qubit gate. The Solovay-Kitaev theorem [2, 12] implies that one set of operators sufficient to implement an arbitrary quantum algorithm comprises the single-qubit operators Xˆ, Zˆ, the Hadamard Hˆ , the Sˆ and Sˆ† phase gates, and the Tˆ and Tˆ† gates, as well as a two-qubit controlled-NOT (CNOT) gate (any twoqubit gate from which a CNOT can be constructed is of course acceptable).5 The matrix representations of these operators are given in Appendix A.

**中文:** 原则上，任何满足关系式（1）的两能级量子系统都可用作量子比特。事实上，只要能在一个系统中定义满足式（1）的X̂和Ẑ算符，即使系统具有两个以上自由度，它也可用作量子比特。⁴ 仅具备量子比特的X̂与Ẑ算符还不够，因为量子计算机还需要其他一些单量子比特门，以及一个能够产生纠缠的双量子比特门。Solovay–Kitaev定理[2,12]意味着，一组足以实现任意量子算法的算符包括单量子比特算符X̂、Ẑ、Hadamard Ĥ、相位门Ŝ与Ŝ†、T̂与T̂†，以及双量子比特受控非门（CNOT）；当然，任何可由其构造出CNOT的双量子比特门也可接受。⁵ 附录A给出了这些算符的矩阵表示。

**解读（阅读者补充）:** 编码量子比特可以是高维物理系统中的二维子空间。通用性指用离散门集以任意精度逼近目标酉变换，而非用固定有限门数精确表示所有连续旋转。

<details><summary>原版段落与公式截图</summary>

![S0044 原文](assets/source_S0044_1.png)

</details>

<a id="S0046"></a>

<a id="S0047"></a>

**Source:** p.3 S0046, S0047 · [原页](original.pdf#page=3)

**Original:** In the surface code, physical qubits are entangled together using a sequence of physical qubit CNOT operations, with subsequent measurements of the entangled states providing a means for error correction and error detection. A set of physical qubits entangled in this way is used to define a logical qubit, which due to the entanglement and measurement has far better performance than the underlying physical qubits. We will describe how logical qubits are constructed in the surface code, and also show how the complete set of single logical qubit gates and the two-qubit logical CNOT are constructed, allowing us to implement quantum algorithms based on these logical qubits.

**中文:** 在表面码中，物理量子比特通过一系列物理CNOT操作相互纠缠；随后对纠缠态的测量提供了纠错和错误检测的手段。这样纠缠起来的一组物理量子比特可用来定义一个逻辑量子比特；由于纠缠与测量，它的性能远优于底层物理量子比特。我们将描述如何在表面码中构造逻辑量子比特，并说明如何构造完整的一组单逻辑量子比特门以及双逻辑量子比特CNOT，从而实现基于这些逻辑量子比特的量子算法。

**解读（阅读者补充）:** 测量的是多体校验量，提取错误信息时不直接读出编码振幅；这正是纠缠与冗余测量能够保护未知逻辑态的原因。

<details><summary>原版段落与公式截图</summary>

![S0046 原文](assets/source_S0046_1.png)

</details>

<a id="S0048"></a>

**Source:** p.3 S0048 · [原页](original.pdf#page=3)

**Original:** The qubit Zˆ eigenstates are called the ground state |gi and the excited state |ei. The ground state is the +1 eigenstate of Zˆ, with Zˆ|gi = + |gi, and the excited state is the −1 eigenstate, with Zˆ|ei = − |ei. 6 It is tempting to think of the qubit as a kind of quantum transistor, with the ground state corresponding to “off” and the excited state to “on”. However, in distinct contrast to a classical logic element, a qubit can exist in a superposition of its eigenstates, |ψi = α|gi + β|ei, so a qubit can

**中文:** 量子比特的Ẑ本征态称为基态|g⟩与激发态|e⟩。基态是Ẑ的+1本征态，即Ẑ|g⟩=+|g⟩；激发态是−1本征态，即Ẑ|e⟩=−|e⟩。⁶ 人们很容易把量子比特看作一种量子晶体管：基态对应“关”，激发态对应“开”。然而，与经典逻辑元件截然不同，量子比特可处于本征态的叠加态|ψ⟩=α|g⟩+β|e⟩，因此它能够——

**解读（阅读者补充）:** 这里|g⟩、|e⟩分别对应常见计算基|0⟩、|1⟩。叠加态包含相对振幅与相位，不能仅用经典开关的未知状态描述。句子续至下页。

<details><summary>原版段落与公式截图</summary>

![S0048 原文](assets/source_S0048_1.png)

</details>

<a id="S0049"></a>

<a id="S0050"></a>

<a id="S0051"></a>

**Source:** p.3 S0049, S0050, S0051 · [原页](original.pdf#page=3)

**Original:** 4 Note that we are defining a qubit to have two real degrees of freedom. 5 Note this is not a minimal set, which would be Tˆ, the Hadamard Hˆ and the CNOT, as we have the identities Tˆ2 = Sˆ, Tˆ4 = Zˆ, Hˆ ZˆHˆ = Xˆ, ZˆSˆ = Sˆ† , and Tˆ7 = Tˆ† . 6 Typically Zˆ serves as the energy quantization axis, from which the names originate; the larger eigenvalue for the ground with respect to the excited state is because the Hamiltonian is proportional to −Zˆ.

**中文:** ⁴ 注意，我们把一个量子比特定义为具有两个实自由度。⁵ 这并不是最小门集合；最小集合可取T̂、Hadamard Ĥ和CNOT，因为T̂²=Ŝ、T̂⁴=Ẑ、ĤẐĤ=X̂、ẐŜ=Ŝ†、T̂⁷=T̂†。⁶ 通常Ẑ作为能量量子化轴，基态和激发态的名称也由此而来；基态的Ẑ本征值大于激发态，是因为Hamilton量与−Ẑ成正比。

**解读（阅读者补充）:** 纯单比特态除归一化和整体相位后有两个实参数。脚注5各恒等式给出其他门如何由H、T生成；脚注6说明Z本征值大小与能量高低不能直接等同。

<details><summary>原版段落与公式截图</summary>

![S0049 原文](assets/source_S0049_1.png)

</details>

<a id="P04"></a>
## 原PDF第4页


<a id="S0052"></a>

<a id="S0053"></a>

**Source:** p.4 S0052, S0053 · [原页](original.pdf#page=4)

**Original:** be both “off” and “on” at the same time. A measurement MZ of the qubit will however return only one of two possible measurement outcomes, +1 with the qubit state projected to |gi, or −1 with the qubit state projected to |ei. A quantum state is furthermore relatively delicate, easily perturbed by interactions with the outside world. These interactions can be intentional, or can arise from errors, energy decay from |ei to |gi, or from fluctuations in the energy difference between the qubit eigenstates, i.e. fluctuations in the qubit transition frequency. When unintended, these changes to the qubit state comprise quantum errors, and present one of the largest challenges in quantum computing.

**中文:** （接上页）同时既“关”又“开”。不过，对量子比特作M_Z测量，只会得到两个可能结果之一：+1，同时量子比特态投影到|g⟩；或−1，同时投影到|e⟩。此外，量子态相当脆弱，容易被与外界的相互作用扰动。这些相互作用可以是有意施加的，也可能来自错误、从|e⟩到|g⟩的能量衰减，或量子比特本征态能量差的涨落，即量子比特跃迁频率的涨落。当这些态变化并非有意造成时，就构成量子错误，也是量子计算的最大挑战之一。

**解读（阅读者补充）:** 弛豫改变能级占据，频率涨落积累随机相位。测量给出本征值及相应投影，不能一次测量直接读出α、β两个复振幅。

<details><summary>原版段落与公式截图</summary>

![S0052 原文](assets/source_S0052_1.png)

</details>

<a id="S0054"></a>

<a id="S0055"></a>

**Source:** p.4 S0054, S0055 · [原页](original.pdf#page=4)

**Original:** Qubit errors can be modeled by introducing random Xˆ bit-flip and Zˆ phase-flip operators in the evolution of the qubit state (we note that the Yˆ operator is the combination Yˆ = ZˆXˆ, and is thus a combined bit- and phaseflip). If these errors are rare, the amplitudes for these operators will be correspondingly small. This modeling of errors can describe a quite wide range of single-qubit errors; see e.g. Ref. [42].

**中文:** 可以在量子比特态的演化中引入随机X̂比特翻转和Ẑ相位翻转算符来建立错误模型；注意Ŷ算符是二者的组合Ŷ=ẐX̂，因此代表同时发生比特翻转和相位翻转。若这些错误很少发生，这些算符的振幅也相应很小。这种错误建模能够描述相当广泛的一类单量子比特错误，例如参见文献[42]。

**解读（阅读者补充）:** 任意单比特算符可在I、X、Y、Z基下展开；稳定子测量可将相干的小误差分量投影为离散综合征。此处明确采用Y=ZX，与前文Y=−iσ_y按标准Pauli矩阵相差负号；整体相位不影响错误综合征，但代数符号须一致。这里的幅度不是概率，后文用|ε|²给出对应概率。

<details><summary>原版段落与公式截图</summary>

![S0054 原文](assets/source_S0054_1.png)

</details>

<a id="S0056"></a>

<a id="S0057"></a>

<a id="S0058"></a>

**Source:** p.4 S0056, S0057, S0058 · [原页](original.pdf#page=4)

**Original:** The operator model for single-qubit errors implies that these errors can, in principle, be undone by quantum correction gates: An erroneous Zˆ can be canceled by subsequently applying an intentional Zˆ, since Zˆ2 = ˆI. If we detect all the errors, we can correct them by repeatedly applying quantum correction gates. However, one feature of the surface code is that errors only need to be corrected when they affect measurement outcomes, and thus one merely needs to identify errors, and then correct any measurements that are affected by these errors. This can be done entirely in the classical system used to control the surface code, as we describe in Section IX. For example, a Zˆ phase-flip error that is detected immediately can be corrected by changing the sign of any subsequent Xˆ measurements, whereas an Xˆ error will have no effect on the same Xˆ measurement; any subsequent Zˆ measurements would similarly have to be corrected for an Xˆ error but not for a Zˆ error. This means that as long as errors can be detected promptly, they can be undone in classical software. One of the important aspects of the surface code is therefore a focus on error detection rather than error correction.

**中文:** 单量子比特错误的算符模型表明，原则上可用量子校正门撤销这些错误：一次错误的Ẑ可通过随后有意施加Ẑ抵消，因为Ẑ²=Î。如果检测到所有错误，就能反复施加量子校正门来纠正它们。不过，表面码的一个特点是，只有当错误影响测量结果时才需要校正；因此，只需识别错误，然后修正受其影响的测量结果。正如第IX节将说明的，这完全可以在控制表面码的经典系统中完成。例如，若一个Ẑ相位翻转错误被立即检测到，可以通过翻转之后所有X̂测量结果的符号来校正；而一个X̂错误对同一个X̂测量没有影响。类似地，随后Ẑ测量需针对X̂错误校正，但无需针对Ẑ错误校正。也就是说，只要能及时检测错误，就可以在经典软件中撤销其影响。因此，表面码的一个重要方面是着重进行错误检测，而不是实际施加错误校正。

**解读（阅读者补充）:** 这就是Pauli标架追踪：记录待补偿的Pauli算符，根据其与后续操作的对易关系更新记录，并在测量时改号。这样避免额外的有噪声物理恢复门；“撤销”指恢复正确逻辑解释，不要求物理态立即回到原态。

<details><summary>原版段落与公式截图</summary>

![S0056 原文](assets/source_S0056_1.png)

</details>

<a id="S0059"></a>

<a id="S0060"></a>

**Source:** p.4 S0059, S0060 · [原页](original.pdf#page=4)

**Original:** As errors occur from the random and unpredictable appearance of Xˆ and Zˆ operations, they must be detected by repeatedly measuring each qubit, which can be done with combined Xˆ and Zˆ measurements. However, because [X, ˆ Zˆ] 6= 0, sequential measurements of Xˆ and Zˆ on the same qubit conflict with one another, causing random projections of the qubit state onto these operators’ respective eigenstates, completely destroying the quantum state. Specifically, a Zˆ measurement MZ probabilistically projects the qubit state onto |gi or |ei, yielding the corresponding +1 or −1 eigenvalues respectively, with complete loss of the initial state’s amplitude and phase (unless it was originally in a Zˆ eigenstate). A subsequent measurement MX of Xˆ will project the qubit state onto the Xˆ eigenstates |+i = (|gi + |ei) / √ 2 or |−i = (|gi − |ei) / √ 2, with +1 and −1 measurement outcomes, respectively, again destroying the state amplitude and phase. This again is in contrast with classical logic, in which a logic element has only bit-flip errors between “off” and “on”, and measurement of the logic state does not perturb that state.

**中文:** 错误来自随机、不可预测的X̂和Ẑ操作，因此必须反复测量量子比特，用结合X̂和Ẑ的测量来检测。然而，[X̂,Ẑ]≠0，因此对同一量子比特依次测量X̂和Ẑ会相互冲突，使态随机投影到各自的本征态，完全破坏原来的量子态。具体说，Ẑ测量M_Z会按概率把量子比特投影到|g⟩或|e⟩，分别给出+1或−1本征值，并完全丢失初态的振幅和相位信息，除非初态本来就是Ẑ本征态。随后测量X̂的M_X又会把态投影到X̂本征态|+⟩=(|g⟩+|e⟩)/√2或|−⟩=(|g⟩−|e⟩)/√2，分别得到+1与−1，再次破坏原态的振幅和相位。这与经典逻辑不同：经典元件只有“关”“开”之间的比特翻转错误，而测量其逻辑状态不会扰动该状态。

**解读（阅读者补充）:** 要同时监控比特与相位错误，不能直接轮流读取单比特的两个不对易观测量；需要把可兼容的多体奇偶校验作为测量对象。

<details><summary>原版段落与公式截图</summary>

![S0059 原文](assets/source_S0059_1.png)
![S0059 原文](assets/source_S0059_2.png)

</details>

<a id="S0061"></a>

<a id="S0062"></a>

<a id="S0063"></a>

<a id="S0064"></a>

<a id="S0065"></a>

<a id="S0066"></a>

<a id="S0067"></a>

<a id="S0068"></a>

<a id="S0069"></a>

<a id="S0070"></a>

**Source:** p.4 S0061, S0062, S0063, S0064, S0065, S0066, S0067, S0068, S0069, S0070 · [原页](original.pdf#page=4)

**Original:** The projective measurement problem can however be avoided by measuring more than one qubit at a time, making non-destructive quantum error detection possible. Consider a two-qubit system, with qubits a and b, which we measure using the two-qubit operators Xˆ aXˆ b and Zˆ aZˆ b. These operators, even though they represent separate Xˆ and Zˆ measurements, actually commute: h Xˆ aXˆ b,Zˆ aZˆ b i = Xˆ aXˆ b Zˆ aZˆ b − Zˆ aZˆ b Xˆ aXˆ b = Xˆ aZˆ aXˆ bZˆ b − Zˆ aXˆ aZˆ bXˆ b = −Zˆ aXˆ a −Zˆ bXˆ b − Zˆ aXˆ aZˆ bXˆ b = 0. (2) We have used the fact that operators on different qubits always commute, so e.g. [Xˆ a,Zˆ b] = 0. Measurements of these two-qubit operators are thus compatible, so a twoqubit state can actually be a simultaneous eigenstate of both Xˆ aXˆ b and Zˆ aZˆ b. 7

**中文:** 不过，同时测量多个量子比特可以避免上述投影测量问题，从而实现非破坏性的量子错误检测。考虑由a、b两个量子比特组成的系统，使用双量子比特算符X̂_aX̂_b与Ẑ_aẐ_b测量。尽管它们分别代表X̂类与Ẑ类测量，这两个算符实际上对易：[X̂_aX̂_b,Ẑ_aẐ_b]=X̂_aX̂_bẐ_aẐ_b−Ẑ_aẐ_bX̂_aX̂_b=X̂_aẐ_aX̂_bẐ_b−Ẑ_aX̂_aẐ_bX̂_b=(−Ẑ_aX̂_a)(−Ẑ_bX̂_b)−Ẑ_aX̂_aẐ_bX̂_b=0。（2）这里使用了作用于不同量子比特的算符始终对易，例如[X̂_a,Ẑ_b]=0。因此，这两个双量子比特算符的测量相容，双量子比特态确实可以同时是X̂_aX̂_b与Ẑ_aẐ_b的本征态。⁷

**解读（阅读者补充）:** 每个共同支撑比特贡献一次反对易负号，共有两个重叠比特，负号相乘为正。因此可测联合奇偶而不分别测出每个比特，这个偶数重叠规则将直接推广到表面码。

<details><summary>原版段落与公式截图</summary>

![S0061 原文](assets/source_S0061_1.png)

</details>

<a id="S0071"></a>

**Source:** p.4 S0071 · [原页](original.pdf#page=4)

**Original:** In Table II we display the four simultaneous eigenstates of Xˆ aXˆ b and Zˆ aZˆ b, with their corresponding eigenvalues. We see that these states are actually the four Bell states. We note that each qubit has two degrees of freedom (ignoring the overall phase), so the pair has four degrees of freedom. Specifying the two-operator eigenvalues, which are by definition real and thus impose two constraints on the qubits, restricts the system to only one quantum state. The operators Xˆ aXˆ b and Zˆ aZˆ b therefore form a complete set for this two-qubit system.

**中文:** 表II列出了X̂_aX̂_b与Ẑ_aẐ_b的四个共同本征态及相应本征值。可以看到，这些态就是四个Bell态。注意，每个量子比特有两个自由度（忽略整体相位），所以一对量子比特有四个自由度。指定两个算符的本征值——这些值按定义为实数，因而对量子比特施加两个约束——会把系统限制为唯一的量子态。因此，X̂_aX̂_b与Ẑ_aẐ_b构成该双量子比特系统的一个完备集合。

**解读（阅读者补充）:** 应把自由度说法视为原文的直观计数：一般纠缠两比特纯态有6个实参数，不能把单比特参数直接相加。严格结论是两个独立对易Pauli校验在4维Hilbert空间中选出维数4/2²=1的联合本征空间。

<details><summary>原版段落与公式截图</summary>

![S0071 原文](assets/source_S0071_1.png)

</details>

<a id="S0077"></a>
<a id="C002"></a>

**Source:** p.5 S0077 · [原页](original.pdf#page=5)

<a id="T002"></a>

![T002](assets/T002.png)

**Placed near:** S0071; source p.5

**Original:** TABLE II. Eigenstates of the two-qubit operators ZˆaZˆb and XˆaXˆb. The four eigenstates are the Bell states for this system.

**中文:** 表II. 双量子比特算符Ẑ_aẐ_b和X̂_aX̂_b的本征态。这四个本征态就是该系统的Bell态。

**解读（阅读者补充）:** 表中联合本征值按Z奇偶、X奇偶标记；四种符号组合区分四个Bell态。原始表格内容保留于表图。

<details><summary>原版段落与公式截图</summary>

![S0077 原文](assets/source_S0077_1.png)

</details>

<a id="S0072"></a>

<a id="S0073"></a>

**Source:** p.4 S0072, S0073 · [原页](original.pdf#page=4)

**Original:** Any of the eigenstates in Table II can be repeatedly measured by Xˆ aXˆ b and Zˆ aZˆ b, and these measurements will not change the state. If there is an externallyinduced Xˆ or Zˆ error on one of the qubits, then the twoqubit measurements will project the qubit state onto one of the other two-qubit eigenstates, and the measurement eigenvalues will change, signaling that an error has occurred. For example, consider the state (|ggi+|eei)/ √ 2, with eigenvalues (+1, +1), in the first line of Table II. An

**中文:** 对表II中的任一本征态，都可反复测量X̂_aX̂_b与Ẑ_aẐ_b，而不改变态。如果外界在其中一个量子比特上引入X̂或Ẑ错误，那么双量子比特测量会把量子比特态投影到另一个双量子比特本征态，测得的本征值随之改变，表明错误发生。例如，考虑表II第一行的态(|gg⟩+|ee⟩)/√2，其本征值为(+1,+1)。若发生——

**解读（阅读者补充）:** 本段例子续至下页。稳定子综合征记录的是本征值是否改变，而非直接测量逻辑振幅；在此二比特例子中尚无受保护的额外逻辑自由度。

<details><summary>原版段落与公式截图</summary>

![S0072 原文](assets/source_S0072_1.png)

</details>

<a id="S0074"></a>

<a id="S0075"></a>

<a id="S0076"></a>

**Source:** p.4 S0074, S0075, S0076 · [原页](original.pdf#page=4)

**Original:** 7 The careful reader may be confused by our notation: When we use a qubit operator product such as XˆZˆ without subscripts on the operators, the two operators act on the same qubit; the 2 × 2 matrix representations of each operator are multiplied together to give a 2 × 2 matrix representation for the product. When we instead have subscripts, such as XˆaXˆ b, the operators act on different qubits, so formally we should write this as an outer product Xˆa ⊗ Xˆ b; this outer product operator acts on a 4- dimensional Hilbert space, so its matrix representation is a 4 × 4 matrix formed by the outer product of the two 2 × 2 representations of Xˆa and Xˆ b.

**中文:** ⁷ 细心的读者可能对我们的记号感到困惑：没有下标的算符乘积，如X̂Ẑ，表示两个算符作用于同一个量子比特；其2×2矩阵表示相乘，得到乘积算符的2×2矩阵。若带有下标，如X̂_aX̂_b，两个算符则作用于不同量子比特，形式上应写为张量积X̂_a⊗X̂_b；该张量积算符作用于四维Hilbert空间，其矩阵是由两个2×2矩阵的张量积构成的4×4矩阵。

**解读（阅读者补充）:** 原文称outer product，数学上这里是两个算符的tensor/Kronecker product，宜译为张量积，避免与向量外积混淆。

<details><summary>原版段落与公式截图</summary>

![S0074 原文](assets/source_S0074_1.png)

</details>

<a id="P05"></a>
## 原PDF第5页


图表说明 T002 已放在首次实质讨论处：[跳到图表](#T002)。

<a id="S0078"></a>

**Source:** p.5 S0078 · [原页](original.pdf#page=5)

**Original:** Xˆ b error on the second qubit will transform this state to (|gei + |egi)/ √ 2, which is also an eigenstate but with eigenvalues (−1, +1); the change in the first eigenvalue will signal this error. Note however that this error cannot be distinguished from an Xˆ a error, which yields the same final state and final eigenvalues. By contrast, a Zˆ a error on the first qubit will transform (|ggi+|eei)/ √ 2 to (|ggi − |eei)/ √ 2, which is an eigenstate with eigenvalues (+1, −1), changing the second eigenvalue (a Zˆ b error will give the same outcome as Zˆ a). Hence, while errors can always be detected, they cannot be uniquely identified: A more complex system is needed to achieve that, the surface code being one example.

**中文:** （接上页）第二个量子比特上的X̂_b错误会把该态变为(|ge⟩+|eg⟩)/√2；它仍是本征态，但本征值变为(−1,+1)，第一个本征值的改变报告了错误。不过，它无法与X̂_a错误区分，因为后者产生同一末态和同一组本征值。相反，第一个量子比特上的Ẑ_a错误会把(|gg⟩+|ee⟩)/√2变为(|gg⟩−|ee⟩)/√2，后者的本征值是(+1,−1)，改变的是第二个本征值；Ẑ_b错误的结果与Ẑ_a相同。因此，虽然总能检测到错误，却无法唯一识别它：要做到这一点，需要更复杂的系统，表面码就是一个例子。

**解读（阅读者补充）:** 本征值顺序在此为(Z_aZ_b,X_aX_b)。X翻转Z奇偶，Z翻转X奇偶。这里“总能检测”针对所讨论的单比特Pauli错误；某些双比特错误等于稳定子，不改变综合征。

<details><summary>原版段落与公式截图</summary>

![S0078 原文](assets/source_S0078_1.png)

</details>

<a id="S0079"></a>

<a id="S0080"></a>

**Source:** p.5 S0079, S0080 · [原页](original.pdf#page=5)

**Original:** The operator products Xˆ aXˆ b and Zˆ aZˆ b are called stabilizers. Stabilizers are very important in preserving quantum states: By repeatedly measuring a quantum system using a complete set of commuting stabilizers, the system is forced into a simultaneous and unique eigenstate of all the stabilizers. One can measure the stabilizers without perturbing the system; when the measurement outcomes change, this corresponds to one or more qubit errors, and the quantum state is projected by the measurements onto a different stabilizer eigenstate.

**中文:** 算符乘积X̂_aX̂_b与Ẑ_aẐ_b称为稳定子。稳定子对保存量子态十分重要：用一组完备的、相互对易的稳定子反复测量量子系统，会迫使系统处于所有稳定子的一个唯一共同本征态。可以在不扰动系统的情况下测量稳定子；当测量结果改变时，意味着发生了一个或多个量子比特错误，而测量把量子态投影到了另一个稳定子本征态。

**解读（阅读者补充）:** 本文把本征值可为±1的校验算符均称稳定子。编码时故意使用不完备校验集，固定综合征后仍保留维数大于1的子空间来存储逻辑信息。

<details><summary>原版段落与公式截图</summary>

![S0079 原文](assets/source_S0079_1.png)

</details>

<a id="S0081"></a>

**Source:** p.5 S0081 · [原页](original.pdf#page=5)

**Original:** III. THE SURFACE CODE

**中文:** III. 表面码

**解读（阅读者补充）:** 从二比特的共同奇偶测量推广到二维局部四体校验。

<a id="S0082"></a>

**Source:** p.5 S0082 · [原页](original.pdf#page=5)

**Original:** The two-qubit stabilizer example demonstrates a simple form of error detection. More complex circuits can detect and precisely identify errors in much larger assemblies of qubits; the surface code is such an example. We implement the surface code on a two-dimensional array of physical qubits, as shown in Fig. 1. The qubits are either data qubits, represented by open circles in Fig. 1a, in which the computational quantum states are stored, or measurement qubits, represented by filled circles. All of the data and measurement qubits must meet the basic requirements for quantum computation: Initialization, single-qubit rotations, and a two-qubit controlled-NOT (CNOT) between nearest neighbors. In addition, in order to perform a topological version of the Hadamard transformation, the data qubits and measurement qubits must be able to exchange their quantum states (a SWAP operation). A method to measure Zˆ for each qubit is also required.

**中文:** 双量子比特稳定子的例子展示了一种简单的错误检测方式。更复杂的线路可以在规模大得多的量子比特集合中检测并精确识别错误，表面码便是如此。我们在物理量子比特二维阵列上实现表面码，如图1所示。量子比特分为两类：存储计算量子态的数据量子比特，在图1a中用空心圆表示；以及用实心圆表示的测量量子比特。所有数据和测量量子比特均须满足量子计算的基本要求：初始化、单量子比特旋转，以及最近邻间的双量子比特受控非门（CNOT）。此外，为完成Hadamard变换的拓扑版本，数据与测量量子比特必须能够交换量子态，即执行SWAP操作。还需要对每个量子比特测量Ẑ的方法。

**解读（阅读者补充）:** 数据比特承载编码态，测量比特是反复初始化和读出的辅助比特。局部CNOT把四体奇偶映射到辅助比特，再读出辅助比特，避免直接读取每个数据比特。

<details><summary>原版段落与公式截图</summary>

![S0082 原文](assets/source_S0082_1.png)

</details>

<a id="S0092"></a>

<a id="S0093"></a>

<a id="S0094"></a>

<a id="S0095"></a>
<a id="C003"></a>

**Source:** p.6 S0092, S0093, S0094, S0095 · [原页](original.pdf#page=6)

<a id="F001"></a>

![F001](assets/F001.png)

**Placed near:** S0082; source p.6

**Original:** FIG. 1. (Color online)(a) A two-dimensional array implementation of the surface code. Data qubits are open circles (◦), measurement qubits are filled circles (•), with measure-Z qubits colored green (dark) and measure-X qubits colored orange (light). Away from the boundaries, each data qubit contacts four measure qubits, and each measure qubit contacts four data qubits; the measure qubits perform four-terminal measurements. On the boundaries, the measure qubits contact only three data qubits and perform three-terminal measurements, and the data qubits contact either two or three measure qubits. The solid line surrounding the array indicates the array boundary. (b) Geometric sequence of operations (left), and quantum circuit (right) for one surface code cycle for a measure-Z qubit, which stabilizes ZˆaZˆbZˆcZˆd. (c) Geometry and quantum circuit for a measure-X qubit, which stabilizes XˆaXˆbXˆcXˆd. The two identity Iˆ operators for the measure-Z process, which are performed by simply waiting, ensure that the timing on the measure-X qubit matches that of the measure-Z qubit, the former undergoing two Hadamard Hˆ operations. The identity operators come at the beginning and end of the sequence, reducing the impact of any errors during these steps.

**中文:** 图1.（网络版彩图）（a）表面码的一种二维阵列实现。数据量子比特为空心圆（○），测量量子比特为实心圆（●）；Z测量比特为绿色（深色），X测量比特为橙色（浅色）。远离边界时，每个数据比特连接四个测量比特，每个测量比特连接四个数据比特，进行四端测量。在边界上，测量比特仅连接三个数据比特，进行三端测量；数据比特连接两个或三个测量比特。环绕阵列的实线标出边界。（b）一个Z测量比特的单个表面码周期的几何操作顺序（左）与量子线路（右），用于稳定Ẑ_aẐ_bẐ_cẐ_d。（c）X测量比特的几何图和量子线路，用于稳定X̂_aX̂_bX̂_cX̂_d。Z测量过程中的两个单位算符Î只需等待即可完成，用来与X测量比特的时序匹配，因为后者需经历两次Hadamard Ĥ。单位算符位于序列开头和末尾，以降低这些步骤发生错误的影响。

**解读（阅读者补充）:** 看图时区分空心数据比特和两色辅助比特；b、c中的控制/目标方向相反。等待步骤仍计入时钟和噪声机会，辅助比特的等待错误是否传播与其后初始化、测量的位置有关。

<details><summary>原版段落与公式截图</summary>

![S0092 原文](assets/source_S0092_1.png)

</details>

<a id="S0083"></a>

<a id="S0084"></a>

<a id="S0085"></a>

**Source:** p.5 S0083, S0084, S0085 · [原页](original.pdf#page=5)

**Original:** The measurement qubits are used to stabilize and manipulate the quantum state of the data qubits. There are two types of measurement qubits, “measure-Z” qubits, colored green (dark) in Fig. 1a, and “measure-X” qubits, colored orange (light); these are called Z syndrome and X syndrome qubits in the surface code literature; see e.g. Ref. [20]. Each data qubit is coupled to two measure-Z and to two measure-X qubits, and each measurement qubit is coupled to four data qubits. A measure-Z qubit is used to force its neighboring data qubits a, b, c and d into an eigenstate of the operator product Zˆ aZˆ bZˆ cZˆ d: Each measure-Z qubit therefore measures a Zˆ stabilizer. A measure-X qubit likewise forces its neighboring data qubits into an eigenstate of Xˆ aXˆ bXˆ cXˆ d, and therefore measures an Xˆ stabilizer.

**中文:** 测量量子比特用于稳定和操纵数据量子比特的量子态。测量量子比特有两类：“Z测量”比特，在图1a中为绿色（深色）；以及“X测量”比特，为橙色（浅色）。表面码文献把它们称为Z综合征和X综合征量子比特，例如见文献[20]。每个数据量子比特耦合两个Z测量比特与两个X测量比特；每个测量比特耦合四个数据比特。Z测量比特将相邻数据比特a、b、c、d投影到算符乘积Ẑ_aẐ_bẐ_cẐ_d的本征态，因此每个Z测量比特测量一个Ẑ稳定子。类似地，X测量比特将其相邻数据比特投影到X̂_aX̂_bX̂_cX̂_d本征态，因此测量一个X̂稳定子。

**解读（阅读者补充）:** 四邻接关系适用于体内；边界校验支撑数会减小。Z校验检测反对易的X错误，X校验检测Z错误，命名按所测算符而非所检错误。

<details><summary>原版段落与公式截图</summary>

![S0083 原文](assets/source_S0083_1.png)
![S0083 原文](assets/source_S0083_2.png)

</details>

<a id="S0086"></a>

**Source:** p.5 S0086 · [原页](original.pdf#page=5)

**Original:** IV. QUIESCENT STATE OF THE SURFACE CODE

**中文:** IV. 表面码的静止态

**解读（阅读者补充）:** quiescent state译为“静止态”，表示无新错误时稳定子结果保持的状态，不指能量基态。

<a id="S0087"></a>

<a id="S0088"></a>

<a id="S0089"></a>

**Source:** p.5 S0087, S0088, S0089 · [原页](original.pdf#page=5)

**Original:** The measure-Z and measure-X qubits that stabilize the surface code are operated in a very particular sequence, with one complete cycle shown in Fig. 1b and c, for a single measure-Z and measure-X qubit, respectively. After initializing each measure qubit in its ground state |gi, the heart of the sequence comprises four CNOT operations followed by a projective measurement. For the measure-Z qubit, the CNOTs target the measure qubit with the four nearest-neighbor data qubits as the controls, with the projective measurement yielding an eigenstate of Zˆ aZˆ bZˆ cZˆ d (see Appendix B, as well as [2]; eigenstates are listed in Table III). For the measure-X qubit, the four CNOTs target the nearest-neighbor data qubits using the measure qubit as the control, and the sequence also includes a Hadamard applied to the measure qubit before and after the CNOTs; the projective measurement yields an eigenstate of Xˆ aXˆ bXˆ cXˆ d. Hence, after the projective measurement of all the measure qubits in the array, the state |ψi of all the data qubits simultaneously satisfies Zˆ aZˆ bZˆ cZˆ d|ψi = Zabcd|ψi, with eigenvalues Zabcd = ±1, and Xˆ aXˆ bXˆ cXˆ d|ψi = Xabcd|ψi with eigenvalues Xabcd = ±1. Following measurement, the cycle is repeated.8 The measure qubits in Fig. 1b and c all operate in lock-step, so that every step in the cycle shown in the figure is completed over the entire 2D array before the next step begins. We note that the zig-zag sequence

**中文:** 用于稳定表面码的Z测量和X测量比特，要按非常特定的顺序运行。图1b、c分别展示单个Z测量比特与X测量比特的一个完整周期。把每个测量比特初始化为基态|g⟩后，序列的核心是四次CNOT，接着进行投影测量。对Z测量比特，四个最近邻数据比特作为控制，测量比特作为CNOT目标；投影测量给出Ẑ_aẐ_bẐ_cẐ_d的本征态（见附录B及文献[2]，本征态列于表III）。对X测量比特，测量比特作为控制，四个最近邻数据比特作为CNOT目标；并在四次CNOT之前和之后各对测量比特施加一个Hadamard。投影测量给出X̂_aX̂_bX̂_cX̂_d的本征态。因此，对阵列中全部测量比特投影测量后，所有数据比特的态|ψ⟩同时满足Ẑ_aẐ_bẐ_cẐ_d|ψ⟩=Z_abcd|ψ⟩，其中Z_abcd=±1；也满足X̂_aX̂_bX̂_cX̂_d|ψ⟩=X_abcd|ψ⟩，其中X_abcd=±1。测量之后，重复这一周期。⁸ 图1b、c中的所有测量比特同步运行：图中每一步都在整个二维阵列上完成后，才开始下一步。我们注意到，各测量比特所遵循的之字形序列——

**解读（阅读者补充）:** CNOT方向和辅助比特H门把不同基的奇偶量写到可读出的Z基。同步调度不只为并行，还要防止相邻X/Z测量线路引入不期望的辅助比特间有效耦合；具体的abcd顺序在下页继续。

<details><summary>原版段落与公式截图</summary>

![S0087 原文](assets/source_S0087_1.png)

</details>

<a id="S0099"></a>
<a id="C004"></a>

**Source:** p.6 S0099 · [原页](original.pdf#page=6)

<a id="T003"></a>

![T003](assets/T003.png)

**Placed near:** S0087; source p.6

**Original:** TABLE III. Eigenstates for the four-qubit stabilizers ZˆaZˆbZˆcZˆd and XˆaXˆbXˆcXˆd.

**中文:** 表III. 四量子比特稳定子Ẑ_aẐ_bẐ_cẐ_d和X̂_aX̂_bX̂_cX̂_d的本征态。

**解读（阅读者补充）:** 原表以本征值以及Z型、X型算符的本征态分类；两个四体校验不能唯一确定整个16维空间中的态，须区分本征值与简并本征空间。

<details><summary>原版段落与公式截图</summary>

![S0099 原文](assets/source_S0099_1.png)

</details>

<a id="S0090"></a>

<a id="S0091"></a>

**Source:** p.5 S0090, S0091 · [原页](original.pdf#page=5)

**Original:** 8 A capital roman letter with a “hat”, e.g. Xˆ, designates an operator, while a capital roman letter by itself, X, represents the outcome of a measurement of that operator, which must be an eigenvalue of the operator. A stabilizer XˆaXˆ bXˆcXˆ d is the outer product of four physical qubit Xˆ j operators, so would be represented by a 24 × 2 4 = 16 × 16 matrix; its measurement outcome Xabcd is an eigenvalue of this matrix. Note measuring the product XˆaXˆ bXˆcXˆ d does not yield the same result as measuring each individual Xˆa, Xˆ b, Xˆc and Xˆ d, as the qubits are in general not in a product eigenstate of the individual Xˆ j operators, so measuring the individual Xˆ j would cause undesirable projections.

**中文:** ⁸ 带“帽”的大写罗马字母，例如X̂，表示算符；不带帽的大写罗马字母X表示该算符的一次测量结果，必为算符本征值。稳定子X̂_aX̂_bX̂_cX̂_d是四个物理量子比特X̂_j算符的张量积，因此用2⁴×2⁴=16×16矩阵表示；测量结果X_abcd就是该矩阵的一个本征值。注意，测量乘积X̂_aX̂_bX̂_cX̂_d与分别测量X̂_a、X̂_b、X̂_c、X̂_d并不等价，因为这些比特通常不处于各单比特X̂_j的乘积本征态；分别测量X̂_j会导致不希望的投影。

**解读（阅读者补充）:** 联合奇偶测量只暴露一个二元信息，保留同一奇偶子空间内的相干性；四次单体测量暴露四个信息，通常会破坏编码纠缠。

<details><summary>原版段落与公式截图</summary>

![S0090 原文](assets/source_S0090_1.png)

</details>

<a id="P06"></a>
## 原PDF第6页


图表说明 F001 已放在首次实质讨论处：[跳到图表](#F001)。

<a id="S0096"></a>

**Source:** p.6 S0096 · [原页](original.pdf#page=6)

**Original:** abcd followed by each of the measure qubits is quite particular, and cannot be easily modified while preserving the stabilizer property (see Appendix B).

**中文:** （接上页）abcd的顺序是特定的；若要保持稳定子性质，就不能轻易修改这一顺序，见附录B。

**解读（阅读者补充）:** 这是图1调度段的续句。各局部校验虽代数对易，实现它们的CNOT线路仍必须正确交错，不能任意重排共享数据比特上的门。

<details><summary>原版段落与公式截图</summary>

![S0096 原文](assets/source_S0096_1.png)

</details>

<a id="S0097"></a>

<a id="S0098"></a>

<a id="S0100"></a>

**Source:** p.6 S0097, S0098, S0100 · [原页](original.pdf#page=6)

**Original:** Stabilizer codes have the remarkable property that they do not operate from the system ground state, but instead from the state |ψi that results from the concurrent measurement of all the stabilizers; we call this the quiescent state. The quiescent state |ψi is randomly selected by completing one full surface code cycle, which is the sequence shown in Fig. 1b and c, starting for exam-Eigenvalue ZˆaZˆbZˆcZˆd XˆaXˆbXˆcXˆd ple with all data and measurement qubits in their ground states |gi.

**中文:** 稳定子码具有一个引人注目的性质：它不在系统基态上运行，而是在同时测量所有稳定子后得到的态|ψ⟩上运行；我们称之为静止态。例如，从全部数据和测量量子比特都处于基态|g⟩开始，完成一个完整表面码周期——即图1b、c所示的序列——就会随机选出一个静止态|ψ⟩。

**解读（阅读者补充）:** 随机性来自首次测量尚未固定的校验本征值；得到的±1综合征可记录并作为基准。S0098末尾混入“Eigenvalue Z…X…”属于表III栏标题，表内容已保留原表图，不是本段正文。

<details><summary>原版段落与公式截图</summary>

![S0097 原文](assets/source_S0097_1.png)
![S0097 原文](assets/source_S0097_2.png)

</details>

图表说明 T003 已放在首次实质讨论处：[跳到图表](#T003)。

<a id="S0101"></a>

<a id="S0102"></a>

<a id="S0103"></a>

<a id="S0104"></a>

**Source:** p.6 S0101, S0102, S0103, S0104 · [原页](original.pdf#page=6)

**Original:** Once selected, in the absence of errors, the same state |ψi will be maintained by each subsequent cycle of the sequence, with each measure qubit yielding a measurement outcome Xabcd or Zabcd equal to that of the previous cycle. This occurs because all Xˆ and Zˆ stabilizers commute with one another. This is trivial for stabilizers that do not have any qubits in common, as Xˆ and Zˆ operators on different qubits always commute. Stabilizers that have qubits in common will always share two such qubits, so every Xˆ stabilizer shares two data qubits with each neighboring Zˆ stabilizer and vice versa.9 Hence we have, for an Xˆ and Zˆ stabilizer that measure data qubits a and b in common, [Xˆ aXˆ bXˆ cXˆ d , Zˆ aZˆ bZˆ eZˆ f ] = (Xˆ aZˆ a)(Xˆ bZˆ b)Xˆ cXˆ dZˆ eZˆ f − (Zˆ aXˆ a)(Zˆ bXˆ b)Xˆ cXˆ dZˆ eZˆ f = 0, (3) as we get a minus sign from commuting Xˆ a through Zˆ a as well as one from commuting Xˆ b through Zˆ b. Note the similarity of this four-qubit stabilizer commutator with the two-qubit stabilizer example in Eq. (2).

**中文:** 静止态一旦选定，在没有错误时，每个后续周期都会保持同一个态|ψ⟩；每个测量比特给出的X_abcd或Z_abcd与上一周期相同。这是因为全部X̂与Ẑ稳定子两两对易。对没有共同量子比特的稳定子，这一点显然成立，因为不同量子比特上的X̂与Ẑ始终对易。若稳定子有共同量子比特，则总是共同拥有两个：每个X̂稳定子与各相邻Ẑ稳定子共享两个数据比特，反之亦然。⁹ 因此，若一个X̂稳定子与一个Ẑ稳定子共同测量数据比特a、b，则[X̂_aX̂_bX̂_cX̂_d,Ẑ_aẐ_bẐ_eẐ_f]=(X̂_aẐ_a)(X̂_bẐ_b)X̂_cX̂_dẐ_eẐ_f−(Ẑ_aX̂_a)(Ẑ_bX̂_b)X̂_cX̂_dẐ_eẐ_f=0。（3）因为把X̂_a交换到Ẑ_a另一侧产生一个负号，把X̂_b交换到Ẑ_b另一侧又产生一个负号。注意，这个四量子比特稳定子对易子的结构与式（2）的双量子比特例子相似。

**解读（阅读者补充）:** 严格地说，异类相邻校验共同支撑两个比特，同类校验即使有重叠也因同种Pauli而对易。两次反对易抵消，是兼容测量和不扰动已固定综合征的核心。

<details><summary>原版段落与公式截图</summary>

![S0101 原文](assets/source_S0101_1.png)

</details>

<a id="S0105"></a>

**Source:** p.6 S0105 · [原页](original.pdf#page=6)

**Original:** There are an enormous number of quiescent states that can be selected by the stabilizer measurements: If there are N measure qubits in the array, there are 2N measurement outcomes. The measurements at the end of each surface code cycle randomly project the data qubits onto one of these quiescent states. For the array in Fig. 1, with

**中文:** 稳定子测量可选出的静止态数目极其庞大：若阵列有N个测量量子比特，就有2ᴺ种测量结果。每个表面码周期末的测量，都把数据量子比特随机投影到这些静止态之一。对图1所示阵列，——

**解读（阅读者补充）:** 计数依赖校验独立性；有全局乘积约束时结果数会减少。后续无错误周期并非重新任意抽样，而是保持已选本征值；本段应结合上段理解。

<details><summary>原版段落与公式截图</summary>

![S0105 原文](assets/source_S0105_1.png)

</details>

<a id="S0106"></a>

**Source:** p.6 S0106 · [原页](original.pdf#page=6)

**Original:** 9 Note this is true both for qubits in the interior of the array as well as for qubits on the array boundaries.

**中文:** ⁹ 这一点对阵列内部以及边界上的量子比特都成立。

**解读（阅读者补充）:** 指X/Z相邻稳定子的偶数共同支撑性质，在该图边界截断后仍保持。

<details><summary>原版段落与公式截图</summary>

![S0106 原文](assets/source_S0106_1.png)

</details>

<a id="P07"></a>
## 原PDF第7页


<a id="S0107"></a>

**Source:** p.7 S0107 · [原页](original.pdf#page=7)

**Original:** N = 38 measure qubits, there are 238 ≈ 3×1011 possible quiescent states. We also note that the rapid, single-cycle projection onto a quiescent state implies that the quiescent state is not a fully entangled state of the entire array, but instead comprises local collections of highly entangled data qubits, with a smaller degree of entanglement between more distant groups of qubits. This is in some way analogous to the ground state of a superconductor, with Cooper-paired electrons strongly correlated over size scales small compared to the superconducting correlation length, less strongly correlated over larger length scales, yet still described by a single macroscopic order parameter.

**中文:** （接上页）测量量子比特数N=38，因此有2³⁸≈3×10¹¹种可能的静止态。我们还注意到，一个周期内便可快速投影到静止态，这意味着该静止态并不是整个阵列的完全纠缠态，而是由局部高度纠缠的数据比特群组成，距离较远的比特群之间纠缠程度较小。这在某种意义上类似于超导体基态：Cooper对电子在远小于超导关联长度的尺度上强关联，在更大尺度上的关联较弱，但仍由单一宏观序参量描述。

**解读（阅读者补充）:** 38个独立二元校验给出2³⁸种综合征。作者的纠缠类比用于直观说明，不能仅凭测量周期短就严格断言不存在长程纠缠；局部投影测量与经典记录也能制备拓扑有序态。

<details><summary>原版段落与公式截图</summary>

![S0107 原文](assets/source_S0107_1.png)

</details>

<a id="S0108"></a>

**Source:** p.7 S0108 · [原页](original.pdf#page=7)

**Original:** V. SINGLE QUBIT ERRORS

**中文:** V. 单量子比特错误

**解读（阅读者补充）:** 本节展示连续小误差如何在校验测量下转为离散综合征，以及数据错误和测量错误的时空差别。

<a id="S0109"></a>

<a id="S0110"></a>

<a id="S0111"></a>

<a id="S0112"></a>

<a id="S0113"></a>

<a id="S0114"></a>

<a id="S0115"></a>

<a id="S0116"></a>

**Source:** p.7 S0109, S0110, S0111, S0112, S0113, S0114, S0115, S0116 · [原页](original.pdf#page=7)

**Original:** Once selected, a quiescent state remains unchanged except when disturbed by errors, for example erroneous single-qubit Xˆ bit-flip or Zˆ phase-flip operations. These errors will be indicated by changes in the measurement outcomes. Consider for example a single data qubit error, represented by the erroneous ˆIa + ǫZˆ a operating on data qubit a; |ǫ| ≪ 1 is a small number equal to the probability amplitude for the Zˆ phase-flip, and we neglect normalization. This error transforms the wavefunction |ψi → |ψ ′ i = (ˆIa + ǫZˆ a)|ψi. Following this error, when the next surface code measurement cycle is completed, the state |ψ ′ i will be projected to an eigenstate of all the Xˆ aXˆ bXˆ cXˆ d and Zˆ aZˆ bZˆ cZˆ d operator products. This projects |ψ ′ i either back to the original state |ψi, which occurs with near unit probability and erases the error, or projects it to Zˆ a|ψi, with probability |ǫ| 2 ; the latter state is an eigenstate of all the stabilizers, as we will see in a moment. In the first case the measurement outcomes are the same as before the error, while in the second case the signs of the two measure-X qubits adjacent to data qubit a will change. This is apparent from the following: Xˆ aXˆ bXˆ cXˆ d Zˆ a|ψi = −Zˆ a Xˆ aXˆ bXˆ cXˆ d|ψi = −Xabcd Zˆ a|ψi (4) (recall that Xabcd is the measurement outcome of the measure-X qubit). This shows that Zˆ a|ψi is an eigenstate of this Xˆ stabilizer, but with the opposite sign from |ψi. The same result applies to the other measure-X qubit adjacent to a: Zˆ a|ψi is an eigenstate of that stabilizer, with opposite sign compared to |ψi. The data qubit error will not change the outcomes of the two neighboring measure-Z qubits, as the Zˆ operators all commute:

**中文:** 静止态一旦选定，除非受到错误扰动，否则保持不变；例如错误的单量子比特X̂比特翻转或Ẑ相位翻转操作，会使测量结果改变。考虑数据比特a上的单比特错误，用错误操作Î_a+εẐ_a表示；|ε|≪1，ε是Ẑ相位翻转的小概率振幅，此处忽略归一化。这个错误把波函数变为|ψ⟩→|ψ′⟩=(Î_a+εẐ_a)|ψ⟩。之后，下一个表面码测量周期结束时，|ψ′⟩会投影到所有X̂_aX̂_bX̂_cX̂_d与Ẑ_aẐ_bẐ_cẐ_d算符乘积的共同本征态。它或者以接近1的概率投影回原态|ψ⟩，从而消除错误；或者以概率|ε|²投影到Ẑ_a|ψ⟩，后者同样是全部稳定子的本征态，马上就能看到。第一种情况下，测量结果与出错前相同；第二种情况下，数据比特a相邻的两个X测量比特的结果均改变符号。原因是X̂_aX̂_bX̂_cX̂_d(Ẑ_a|ψ⟩)=−Ẑ_a(X̂_aX̂_bX̂_cX̂_d|ψ⟩)=−X_abcd(Ẑ_a|ψ⟩)。（4）回忆X_abcd是X测量比特的测量结果；该式说明Ẑ_a|ψ⟩仍是这个X̂稳定子的本征态，但本征值符号与|ψ⟩相反。a相邻的另一个X测量比特同样如此：Ẑ_a|ψ⟩是它的稳定子本征态，符号也相反。这个数据比特错误不会改变两个相邻Z测量比特的结果，因为所有Ẑ算符彼此对易。

**解读（阅读者补充）:** ε是振幅，投影后概率为|ε|²（忽略归一化的高阶修正）。Z_a与包含a的X校验反对易，所以其综合征翻转；与Z校验对易，所以不翻转。错误“被消除”指测量选中无误差分量，并非主动检测到该分量再恢复。

<details><summary>原版段落与公式截图</summary>

![S0109 原文](assets/source_S0109_1.png)

</details>

<a id="S0117"></a>

<a id="S0118"></a>

<a id="S0119"></a>

<a id="S0120"></a>

<a id="S0121"></a>

<a id="S0122"></a>

<a id="S0123"></a>

<a id="S0124"></a>

**Source:** p.7 S0117, S0118, S0119, S0120, S0121, S0122, S0123, S0124 · [原页](original.pdf#page=7)

**Original:** [Zˆ aZˆ bZˆ cZˆ d,Zˆ a] = 0. In terms of the quiescent state, Zˆ aZˆ bZˆ cZˆ d Zˆ a|ψi = Zˆ a Zˆ aZˆ bZˆ cZˆ d|ψi = Zabcd Zˆ a|ψi , (5) clearly again an eigenstate but with unchanged sign. Hence, in this second case, the state |ψ ′ i = (ˆIa +ǫZˆ a)|ψi is projected to Zˆ a|ψi, which is a different eigenstate of all the stabilizers in the array.

**中文:** [Ẑ_aẐ_bẐ_cẐ_d,Ẑ_a]=0。用静止态表示，Ẑ_aẐ_bẐ_cẐ_d(Ẑ_a|ψ⟩)=Ẑ_a(Ẑ_aẐ_bẐ_cẐ_d|ψ⟩)=Z_abcd(Ẑ_a|ψ⟩)。（5）显然，它仍是本征态，但符号不变。因此，在第二种情况下，态|ψ′⟩=(Î_a+εẐ_a)|ψ⟩投影为Ẑ_a|ψ⟩，成为阵列全部稳定子的另一共同本征态。

**解读（阅读者补充）:** 一个局域Z错误把状态从原综合征扇区移到只差两个X校验符号的扇区；其他校验不变。它尚不等于逻辑Z门，因为逻辑门必须与所有校验对易。

<details><summary>原版段落与公式截图</summary>

![S0117 原文](assets/source_S0117_1.png)
![S0117 原文](assets/source_S0117_2.png)

</details>

<a id="S0125"></a>

**Source:** p.7 S0125 · [原页](original.pdf#page=7)

**Original:** The erroneous phase-flip Zˆ a causes sign changes in the measurement outcomes of the two measure-X qubits adjacent to qubit a, allowing us to detect and localize the phase-flip error. We could then apply a second Zˆ a operator to this qubit, correcting the error (using the fact that Zˆ2 a = ˆIa); however this phase-flip cannot be applied with 100% fidelity, so this could introduce more errors into the surface code state. It is safer to instead handle this phase-flip error in software, by recording on which qubit the phase-flip error occurred. The classical control software simply changes the sign of every subsequent measurement of that data qubit’s two adjacent measure-X qubits, thus correcting for the effects of the error. The two neighboring measure-Z qubits are not affected by the error, so their measurement outcomes do not need to be corrected. Both bit- and phase-flip errors are handled in this way, with bit-flip errors corrected by changing the sign of the affected qubit’s neighboring measure-Z qubits, leaving the measure-X outcomes unchanged. A second bit-flip error would cancel the first bit-flip error, and a second phase-flip error would cancel the first phase-flip, and any measurement corrections would then end.

**中文:** 错误相位翻转Ẑ_a使a相邻的两个X测量比特的结果改变符号，从而能检测并定位该相位翻转错误。随后可对该比特再施加Ẑ_a，利用Ẑ_a²=Î_a校正错误；然而，第二次相位翻转不可能100%保真，可能引入更多表面码错误。更稳妥的做法是在软件中处理，记录发生相位翻转的比特。经典控制软件只需把此后该数据比特两个相邻X测量比特的所有结果改号，即可补偿错误影响。相邻两个Z测量比特不受影响，无需修正。比特翻转和相位翻转都这样处理；比特翻转通过改号受影响比特相邻的Z测量结果补偿，X测量结果保持不变。若再发生一次比特翻转，两次相互抵消；若再发生一次相位翻转，也会相互抵消，测量修正随即结束。

**解读（阅读者补充）:** Pauli标架按模2累积：每次同类错误翻转一次记录，两次归零。对错误位置的推断有译码不确定性；此段讨论单个、已正确识别的错误。

<details><summary>原版段落与公式截图</summary>

![S0125 原文](assets/source_S0125_1.png)

</details>

<a id="S0126"></a>

**Source:** p.7 S0126 · [原页](original.pdf#page=7)

**Original:** Error detection requires that we locate and identify errors. A single data qubit Zˆ a error is signaled by changes in the measurement outcomes of the two measure-X qubits adjacent to the affected data qubit, with the changes occurring in one surface code cycle. Single qubit Xˆ a errors, projecting to the state Xˆ a|ψi, will generate sign changes in the two measure-Z outcomes neighboring the data qubit, while the two neighboring measure-X outcomes will be unchanged. A Yˆ a = Zˆ aXˆ a error, projecting to the eigenstate Zˆ aXˆ a|ψi, will be signalled by sign changes in both of the neighboring measure-X and measure-Z qubits. These types of errors with their correlated signals are shown in Fig. 2. Once such an error has occurred, the state resulting from the projective measurements is again a quiescent state, with the difference from the original |ψi reported by the measurement outcomes.

**中文:** 错误检测要求定位并识别错误。数据比特a上的单个Ẑ_a错误，通过相邻两个X测量比特在一个表面码周期内同时改变结果来报告。单个X̂_a错误把态投影到X̂_a|ψ⟩，使相邻两个Z测量结果改号，而相邻两个X测量结果不变。Ŷ_a=Ẑ_aX̂_a错误把态投影到Ẑ_aX̂_a|ψ⟩，会使相邻X测量和Z测量比特的结果都改变符号。图2展示了这些错误类型及其相关信号。错误发生后，经投影测量得到的态又是静止态；它与原|ψ⟩的差异由测量结果报告。

**解读（阅读者补充）:** Y在这里保持ZX约定，同时产生两类综合征。编码信息保护依赖推断错误等价类；新静止态可有不同综合征而仍代表同一逻辑态（在正确恢复解释下）。

<details><summary>原版段落与公式截图</summary>

![S0126 原文](assets/source_S0126_1.png)

</details>

<a id="S0129"></a>
<a id="C005"></a>

**Source:** p.8 S0129 · [原页](original.pdf#page=8)

<a id="F002"></a>

![F002](assets/F002.png)

**Placed near:** S0126; source p.8

**Original:** FIG. 2. (Color online) Schematic evolution of measurement outcomes (filled circles with ± signs), over a segment of the 2D array. Time progresses moving up from the array at the bottom of the figure, with measurement steps occurring in each horizontal plane. Vertical heavy red (gray) lines connect time steps in which a measurement outcome has changed, with the spatial correlation indicating an Xˆ bit-flip error, a Zˆ phase-flip error, a Yˆ = ZˆXˆ error, and temporal correlation a measurement (M) error, which is sequential in time.

**中文:** 图2.（网络版彩图）二维阵列一部分的测量结果演化示意图，带±符号的实心圆代表测量结果。时间从图底部的阵列向上推进，各水平面上发生一次测量步骤。竖直的粗红线（灰线）连接测量结果发生变化的时间步；空间上的相关性分别指示X̂比特翻转、Ẑ相位翻转、Ŷ=ẐX̂错误，时间上的相关性指示沿时间先后发生的测量（M）错误。

**解读（阅读者补充）:** 看图要比较检测事件的配对方向：数据错误在同一时刻连接空间邻居；测量错误在同一辅助比特位置连接相邻时刻。X/Z两套检测图可分别处理，Y会在两套图都有信号。

<details><summary>原版段落与公式截图</summary>

![S0129 原文](assets/source_S0129_1.png)

</details>

<a id="S0127"></a>

**Source:** p.7 S0127 · [原页](original.pdf#page=7)

**Original:** Errors occurring in the measurement process itself must also be considered; one such error will yield a sign change for that measure qubit only. On the next cycle, this measurement error will likely vanish, so this error will typically be signaled by a pair of sequential measurement changes occurring on a single measure qubit. Note that a measurement error could of course recur on the subsequent measurement, with a lower probability, and on the measurement following that, with an even lower probability, and so on. Establishing the value of a particular measurement therefore requires several surface code cycles, in order to catch single as well as sequential measurement errors.

**中文:** 还必须考虑测量过程本身的错误：一次此类错误只会使那个测量比特的结果改号。下一周期，这个测量错误很可能消失，因此通常表现为同一测量比特上先后发生的一对测量结果变化。当然，测量错误也可能在下一次测量中重现，但概率更低；再下一次重现的概率更低，如此类推。因此，要确定某个测量结果，需要多个表面码周期，以捕获单次及连续的测量错误。

**解读（阅读者补充）:** 对相邻轮次作差得到检测事件：一次错误读出在时间线上产生前后两个端点。仅观察一轮的异常，无法可靠区分持久的数据错误与短暂读出错误。

<details><summary>原版段落与公式截图</summary>

![S0127 原文](assets/source_S0127_1.png)

</details>

<a id="S0128"></a>

**Source:** p.7 S0128 · [原页](original.pdf#page=7)

**Original:** The signal from a measurement error, as it is typically isolated on a single measure qubit, is distinct from that of a data qubit error, which is reported by two or more

**中文:** 测量错误的信号通常孤立在一个测量比特上，因此不同于数据比特错误；后者由两个或更多在空间上分离的测量——

**解读（阅读者补充）:** 本句下一页续完。区分线索是检测事件在空间与时间上的相关结构，而非某个绝对±1读数本身。

<details><summary>原版段落与公式截图</summary>

![S0128 原文](assets/source_S0128_1.png)

</details>

<a id="P08"></a>
## 原PDF第8页


图表说明 F002 已放在首次实质讨论处：[跳到图表](#F002)。

<a id="S0130"></a>

**Source:** p.8 S0130 · [原页](original.pdf#page=8)

**Original:** measurements separated in space. Other types of errors, such as CNOT errors, are discussed in [22], and also generate distinct patterns of sign changes in the measure-X and measure-Z qubits.

**中文:** （接上页）结果来报告。文献[22]讨论了CNOT错误等其他错误类型；它们也会在X测量和Z测量比特上产生有特征的改号模式。

**解读（阅读者补充）:** CNOT可能把单比特错误传播到关联的多比特错误，因此实际译码图需包含门时序决定的时空边，而不只最简单的空间和时间轴邻接。

<details><summary>原版段落与公式截图</summary>

![S0130 原文](assets/source_S0130_1.png)

</details>

<a id="S0131"></a>

<a id="S0132"></a>

**Source:** p.8 S0131, S0132 · [原页](original.pdf#page=8)

**Original:** If the errors are sufficiently rare, the error signals will be well-isolated on the 2D array, i.e. in space as well as in time. The error signals can then be matched up to deduce which specific qubit error occurred, with very high probability of correctly identifying the error. Given the linearity of a quantum computer, if all the qubit errors that occur are correctly identified, it is possible to correct for all these errors in the classical control software, by applying corrective phase- and bit-flips to the qubit measurements, as discussed above. However, if the errors in the array are not so sparse, error identification becomes less straightforward. The inverse problem, determining which qubit errors actually occurred to generate a given set of error signals, does not have a unique solution, and alternative sets of qubit errors become likely as the error density increases. If mistakes are made in backing out the qubit errors, these mistakes will result in erroneous conclusions about the computational result. Ultimately this limits the surface code’s ability to handle errors.

**中文:** 如果错误足够稀少，错误信号在二维阵列的空间和时间上都会彼此清楚分离。此时可把错误信号配对，推断具体发生了哪个量子比特错误，并以很高概率正确识别。由于量子计算的线性性质，如果能正确识别发生的全部错误，就可如上所述，在经典控制软件中通过对量子比特测量施加校正的相位翻转和比特翻转来补偿所有错误。然而，若错误不够稀疏，识别就不那么直接。给定一组错误信号，反推实际产生它们的量子比特错误，是一个没有唯一解的逆问题；错误密度增加时，其他错误集合也变得可能。如果反推错误时作出错误判断，就会对计算结果得出错误结论。这最终限制了表面码处理错误的能力。

**解读（阅读者补充）:** 不同错误链可以有相同端点，故综合征不能唯一决定物理历史。关键是所选恢复链与真实错误链的乘积是否为稳定子；若差为非平凡逻辑算符，才造成逻辑失败。

<details><summary>原版段落与公式截图</summary>

![S0131 原文](assets/source_S0131_1.png)

</details>

<a id="S0133"></a>

**Source:** p.8 S0133 · [原页](original.pdf#page=8)

**Original:** We will return to this discussion after introducing the surface code logical operators.

**中文:** 引入表面码逻辑算符后，我们将回到这一讨论。

**解读（阅读者补充）:** 先定义何为逻辑操作，才能区分无害的恢复歧义与真正的逻辑错误。

<details><summary>原版段落与公式截图</summary>

![S0133 原文](assets/source_S0133_1.png)

</details>

<a id="S0134"></a>

**Source:** p.8 S0134 · [原页](original.pdf#page=8)

**Original:** VI. LOGICAL OPERATORS

**中文:** VI. 逻辑算符

**解读（阅读者补充）:** 本节用两类边界间的算符链定义一个平面编码量子比特。

<a id="S0135"></a>

<a id="S0136"></a>

**Source:** p.8 S0135, S0136 · [原页](original.pdf#page=8)

**Original:** How does one perform quantum logic in the surface code? It may appear that the surface code completely stabilizes the 2D array, and that it therefore locks the quantum system in a particular state, as in our earlier two-qubit example. However, the set of surface code stabilizers is actually not always complete, so the array can have additional degrees of freedom. These additional degrees of freedom can be used to define logical operators, the first step in defining a logical qubit. We can see this by considering the small 2D array shown in Fig. 3. This array has been drawn with two types of boundaries, terminating with measure-X qubits on the right and left, which we call X boundaries, and terminating with measure-Z qubits on the top and bottom, which we call Z boundaries. The X boundaries are called smooth boundaries in the surface code literature, while Z boundaries are called rough boundaries [20].

**中文:** 如何在表面码中执行量子逻辑？表面码似乎完全稳定了二维阵列，把量子系统锁定在特定态，正如前面的双量子比特例子。不过，表面码稳定子集合实际上并非总是完备，因此阵列可以保有额外自由度。这些自由度可用来定义逻辑算符，迈出定义逻辑量子比特的第一步。图3的小二维阵列可以说明这一点。该阵列画出了两类边界：左右两侧以X测量比特终止，称为X边界；上下两侧以Z测量比特终止，称为Z边界。在表面码文献中，X边界称为光滑边界，Z边界称为粗糙边界[20]。

**解读（阅读者补充）:** 边界命名依本文的校验终止约定：X算符链可在X边界终止而不产生端点综合征；Z链类似。不同文献的粗糙/光滑与晶格对偶画法须结合定义核对。

<details><summary>原版段落与公式截图</summary>

![S0135 原文](assets/source_S0135_1.png)

</details>

<a id="S0154"></a>
<a id="C006"></a>

**Source:** p.9 S0154 · [原页](original.pdf#page=9)

<a id="F003"></a>

![F003](assets/F003.png)

**Placed near:** S0135; source p.9

**Original:** FIG. 3. (Color online) A square 2D array of data qubits, with X boundaries on the left and right, and Z boundaries on the top and bottom. The array has 41 data qubits, but only 40 Xˆ and Zˆ stabilizers. A product chain XˆL = Xˆ1Xˆ2Xˆ3Xˆ4Xˆ5 of Xˆ operators connects the two X boundaries, commutes with all the array stabilizers and changes the array state from the quiescent state |ψi to |ψXi = XˆL|ψi with the same measurement outcomes as |ψi. A second product chain ZˆL = Zˆ6Zˆ7Zˆ3Zˆ8Zˆ9 connects the two Z boundaries and commutes with the array stabilizers; it changes the array state from |ψi to |ψZ i = ZˆL|ψi. The operator chains XˆL and ZˆL anti-commute. A modification of the XˆL chain to the chain Xˆ′ L = Xˆ1Xˆ10Xˆ11Xˆ12Xˆ3Xˆ4Xˆ5 generates a quiescent state |ψX′ i = X2,10,11,12|ψXi, related to |ψXi by the result of the measurement X2,10,11,12 = ±1 of the encircled measure-X qubit (outlined in black).

**中文:** 图3.（网络版彩图）一个方形二维数据比特阵列，左右为X边界，上下为Z边界。有41个数据比特，但仅40个X̂、Ẑ稳定子。乘积链X̂_L=X̂₁X̂₂X̂₃X̂₄X̂₅连接两个X边界，与全部阵列稳定子对易，把静止态|ψ⟩变为具有相同测量结果的|ψ_X⟩=X̂_L|ψ⟩。第二条乘积链Ẑ_L=Ẑ₆Ẑ₇Ẑ₃Ẑ₈Ẑ₉连接两个Z边界，也与阵列稳定子对易，把|ψ⟩变为|ψ_Z⟩=Ẑ_L|ψ⟩。两条链X̂_L与Ẑ_L反对易。将X̂_L改为X̂′_L=X̂₁X̂₁₀X̂₁₁X̂₁₂X̂₃X̂₄X̂₅，得到静止态|ψ_X′⟩=X₂,₁₀,₁₁,₁₂|ψ_X⟩，与|ψ_X⟩的关系由黑框所圈X测量比特的测量结果X₂,₁₀,₁₁,₁₂=±1决定。

**解读（阅读者补充）:** 看图的三点：跨同类边界的两条链定义逻辑Pauli；两链唯一交点3保证反对易；蓝色绕路和直路之差为黑框稳定子，只改变已知符号。

<details><summary>原版段落与公式截图</summary>

![S0154 原文](assets/source_S0154_1.png)

</details>

<a id="S0137"></a>

**Source:** p.8 S0137 · [原页](original.pdf#page=8)

**Original:** If we count the number of data and measure qubits in the array, we find there are 41 data qubits and 40 measure qubits, so there are 2×41 degrees of freedom in the data qubits with 2×40 constraints from the stabilizer measurements (each measurement is real-valued, thus the factor of two). The stabilizers in this array are all linearly independent, and no stabilizer can be written as a product of the other stabilizers, so these 2×40 constraints are all linearly independent.10 The two unconstrained degrees of freedom indicate that this small array might serve as a (single) logical qubit; we still need to define the logical operators that manipulate these degrees of freedom.

**中文:** 数一数阵列中的数据和测量比特，可以发现有41个数据比特、40个测量比特。因此数据比特有2×41个自由度，稳定子测量施加2×40个约束；每次测量为实值，所以有因子2。此阵列的稳定子全部线性独立，没有一个可写成其余稳定子的乘积，因此这2×40个约束彼此独立。¹⁰ 两个未受约束的自由度表明，这个小阵列可能充当一个逻辑量子比特；我们仍需定义操纵这些自由度的逻辑算符。

**解读（阅读者补充）:** 严格的稳定子计数更可靠：n=41个数据比特、r=40个独立校验，编码k=n−r=1，码空间维数2^(41−40)=2。原文把每比特实参数直接相加仅是启发式解释，不适用于一般纠缠态参数计数。

<details><summary>原版段落与公式截图</summary>

![S0137 原文](assets/source_S0137_1.png)

</details>

<a id="S0138"></a>

<a id="S0139"></a>

**Source:** p.8 S0138, S0139 · [原页](original.pdf#page=8)

**Original:** How do we find the operators that will allow us to manipulate the additional degrees of freedom in the array, without affecting the stabilizers? A clue is provided by the fact that the stabilizer measurements commute because the stabilizers share pairs of data qubits. If we pair up operations on pairs of data qubits, we can create multi-qubit operator products that commute with the stabilizers; this is how we will build the logical operators, which we will term XˆL and ZˆL.

**中文:** 怎样寻找既能操纵阵列额外自由度、又不影响稳定子的算符？一个线索是：稳定子共享成对的数据比特，因而测量彼此对易。若把数据比特上的操作成对安排，就能构造与稳定子对易的多量子比特算符乘积；这便是我们构造逻辑算符的方法，将其记为X̂_L与Ẑ_L。

**解读（阅读者补充）:** 逻辑Pauli位于稳定子群的中心化子中，但不能本身只是稳定子乘积。偶数次X/Z重叠使对易成立，非平凡跨边界链则提供独立逻辑作用。

<details><summary>原版段落与公式截图</summary>

![S0138 原文](assets/source_S0138_1.png)

</details>

<a id="S0140"></a>

<a id="S0141"></a>

**Source:** p.8 S0140, S0141 · [原页](original.pdf#page=8)

**Original:** We remind the reader that a single data qubit Xˆ operation changes the measure-Z outcomes on either side of the data qubit. Consider however two simultaneous Xˆ operations on two data qubits a and b that both neighbor

**中文:** 提醒读者，一个数据比特上的X̂操作会改变该比特两侧的Z测量结果。但现在考虑同时对两个数据比特a、b施加X̂；二者都与同一个Z测量比特相邻——

**解读（阅读者补充）:** 两个X错误在共同Z校验处的符号变化抵消，只留下更外侧的端点。这是把局部错误接成长链、最终把端点推到可吸收边界的基本步骤。

<details><summary>原版段落与公式截图</summary>

![S0140 原文](assets/source_S0140_1.png)

</details>

<a id="S0142"></a>

<a id="S0143"></a>

**Source:** p.8 S0142, S0143 · [原页](original.pdf#page=8)

**Original:** 10 This is true for almost all arrays: With N measure qubits, there are 2N linearly independent constraints on the array wavefunction |ψi. The two exceptions to this are arrays with uniquely X or uniquely Z boundaries. In these cases one of the Xˆ(Zˆ) stabilizers can be written as a product of all the other Xˆ(Zˆ) stabilizers. As the stabilizers all commute, this in turn means that this one stabilizer does not impose an additional constraint, so with N measure qubits you only have 2N − 2 constraints. However, in these arrays there are only N −1 data qubits, so in this situation the quiescent state is completely determined by the stabilizers, with no additional degrees of freedom.

**中文:** ¹⁰ 这对几乎所有阵列成立：若有N个测量比特，就对阵列波函数|ψ⟩施加2N个线性独立约束。例外是外边界全为X或全为Z的阵列。在这些情况下，有一个X̂（或Ẑ）稳定子可写成其余全部X̂（或Ẑ）稳定子的乘积。由于稳定子都对易，这意味着该稳定子不增加约束，因此N个测量比特仅提供2N−2个约束。不过，这类阵列仅有N−1个数据比特，所以静止态被稳定子完全确定，没有额外自由度。

**解读（阅读者补充）:** 原文用实自由度语言描述一个冗余校验。严格说是独立生成元数r=N−1与数据比特数n=N−1相等，所以k=0。需注意全同类边界才有这里所述的全局乘积依赖。

<details><summary>原版段落与公式截图</summary>

![S0142 原文](assets/source_S0142_1.png)

</details>

<a id="P09"></a>
## 原PDF第9页


<a id="S0144"></a>

<a id="S0145"></a>

<a id="S0146"></a>

<a id="S0147"></a>

<a id="S0148"></a>

<a id="S0149"></a>

**Source:** p.9 S0144, S0145, S0146, S0147, S0148, S0149 · [原页](original.pdf#page=9)

**Original:** one measure-Z qubit. Then we have Zˆ aZˆ bZˆ cZˆ d Xˆ aXˆ b|ψi = (−1)2Xˆ aXˆ b Zˆ aZˆ bZˆ cZˆ d|ψi = Zabcd Xˆ aXˆ b|ψi . (6) In other words, the product of two Xˆ operations commutes with a single Zˆ stabilizer: [Zˆ aZˆ bZˆ cZˆ d, Xˆ aXˆ b] = 0.

**中文:** （接上页）则有Ẑ_aẐ_bẐ_cẐ_d(X̂_aX̂_b|ψ⟩)=(−1)²X̂_aX̂_b(Ẑ_aẐ_bẐ_cẐ_d|ψ⟩)=Z_abcd(X̂_aX̂_b|ψ⟩)。（6）换言之，两次X̂操作的乘积与该Ẑ稳定子对易：[Ẑ_aẐ_bẐ_cẐ_d,X̂_aX̂_b]=0。

**解读（阅读者补充）:** 每个重叠处产生负号，两个负号相抵。单个X操作可检测，成对X在共同校验处不可检测；仍需检查链其他端点相邻的校验。

<details><summary>原版段落与公式截图</summary>

![S0144 原文](assets/source_S0144_1.png)

</details>

<a id="S0150"></a>

**Source:** p.9 S0150 · [原页](original.pdf#page=9)

**Original:** Consider now Fig. 3, in particular the operation Xˆ 1 on the left boundary. This operation is detected by the measure-Z qubit just to the right of the flipped data qubit, but we can at the same time perform an Xˆ 2 operation on the data qubit on the other side of that measure-Z. The first Zˆ stabilizer now commutes with the product of these two operations, but the measure-Z qubit to the right of Xˆ 2 still reports a change; hence we add a third operation Xˆ 3 to the set, and so on, until we have created a product of concurrent Xˆ operations XˆL = Xˆ 1Xˆ 2Xˆ 3Xˆ 4Xˆ 5, which connects the two X boundaries on the left and right sides of the array. Every measure-Z qubit now interacts with pairs of data qubits appearing in the XˆL operator, so by construction the product chain XˆL commutes with all the Zˆ stabilizers in the array (note XˆL trivially commutes with the Xˆ stabilizers). Hence, if the XˆL operator is applied to a quiescent state |ψi, generating the state |ψXi = XˆL|ψi, the new state |ψXi will be a quiescent state with identical measurement outcomes to |ψi. Note that |ψXi is not equal to |ψi, as we have bit-flipped five data qubits in going from |ψi to |ψXi, and as XˆL cannot be written as a product of stabilizers, |ψXi is not trivially related to |ψi (unless |ψi is an eigenstate of XL, namely |+Li or |−Li). The XˆL operator thus manipulates one of the two degrees of freedom of the array in Fig. 3.

**中文:** 现在考虑图3，尤其是左边界上的X̂₁操作。它会被翻转数据比特右侧的Z测量比特检测到；但可同时在这个Z测量比特另一侧的数据比特上执行X̂₂。第一个Ẑ稳定子此时与两个操作的乘积对易，不过X̂₂右侧的Z测量比特仍报告变化，因此再加X̂₃，依此类推，直到形成同时施加的X̂乘积X̂_L=X̂₁X̂₂X̂₃X̂₄X̂₅，连接阵列左右两侧的X边界。现在每个Z测量比特都与X̂_L中的成对数据比特相互作用，因此这条乘积链按构造与阵列全部Ẑ稳定子对易；显然，它也与全部X̂稳定子对易。所以，若把X̂_L作用于静止态|ψ⟩，得到|ψ_X⟩=X̂_L|ψ⟩，新态仍是静止态，测量结果与|ψ⟩完全相同。注意，|ψ_X⟩不等于|ψ⟩，因为转换中翻转了五个数据比特，而且X̂_L不能写成稳定子乘积，因此二者不是平凡相关；例外是|ψ⟩本来为X_L本征态，即|+_L⟩或|−_L⟩。因此，X̂_L操纵图3阵列两个自由度中的一个。

**解读（阅读者补充）:** 无综合征的跨边界链作用于编码信息，因此能作为逻辑X。是否改变特定态不能单凭翻转了几个物理比特判断，关键是它不属于稳定子群；对于逻辑X本征态，它只给出±整体相位。

<details><summary>原版段落与公式截图</summary>

![S0150 原文](assets/source_S0150_1.png)

</details>

<a id="S0151"></a>

<a id="S0152"></a>

**Source:** p.9 S0151, S0152 · [原页](original.pdf#page=9)

**Original:** The other degree of freedom in the array can be manipulated by constructing a ZˆL operator using a completely analogous product of Zˆ data qubit operations: We again build a chain of operations using Zˆ operators that are paired across each measure-X qubit that would otherwise report a measurement change. The chain of paired Zˆ operators must cross the entire array, and further must start and end on a Z-boundary (rather than the X-boundaries on either end of the XˆL chain). An example of such a chain is ZˆL = Zˆ 6Zˆ 7Zˆ 3Zˆ 8Zˆ 9 in Fig. 3. This ZˆL operator chain commutes with all the stabilizers in the array, and thus when operating on a quiescent state, generates a new quiescent state |ψZi = ZˆL|ψi with the same measurement outcomes as |ψi. The state |ψZi clearly differs from |ψi, as we have phase-flipped five data qubits, and as ZˆL cannot be written as a product of stabilizers, |ψZi is not trivially related to |ψi; ZˆL thus manipulates a second degree of freedom in the array. We show below that XˆL and ZˆL do not commute, so they manipulate two independent degrees of freedom just as for a physical qubit.

**中文:** 阵列另一自由度可通过完全类似的Ẑ数据比特操作乘积构造Ẑ_L来操纵。再次构造Ẑ链，使每个原本会报告测量变化的X测量比特两侧都有成对Ẑ操作。成对Ẑ链必须穿过整个阵列，且必须起止于Z边界，而非X̂_L链两端的X边界。图3给出的一个例子是Ẑ_L=Ẑ₆Ẑ₇Ẑ₃Ẑ₈Ẑ₉。该Ẑ_L链与阵列全部稳定子对易，因此作用于静止态时得到新静止态|ψ_Z⟩=Ẑ_L|ψ⟩，测量结果与|ψ⟩相同。显然二者不同，因为五个数据比特被相位翻转；而Ẑ_L不能写成稳定子乘积，故二者并非平凡相关。Ẑ_L由此操纵阵列第二个自由度。下面将证明X̂_L与Ẑ_L不对易，因此如同物理量子比特一样，它们操纵两个独立自由度。

**解读（阅读者补充）:** Z链从一种Z边界到另一种Z边界，与X链交于一个数据比特。这里“两个自由度”指一个纯逻辑比特的两个实参数，并非两个独立逻辑比特；后面反对易关系确认其Pauli代数。

<details><summary>原版段落与公式截图</summary>

![S0151 原文](assets/source_S0151_1.png)

</details>

<a id="S0153"></a>

<a id="S0155"></a>

<a id="S0156"></a>

<a id="S0157"></a>

<a id="S0158"></a>

<a id="S0159"></a>

**Source:** p.9 S0153, S0155, S0156, S0157, S0158, S0159 · [原页](original.pdf#page=9)

**Original:** It may seem that we could choose other chains of single qubit operator products to define different XˆL or ZˆL operators. Consider for example the chain Xˆ′ L = Xˆ 1Xˆ 10Xˆ 11Xˆ 12Xˆ 3Xˆ 4Xˆ 5, also shown in Fig. 3. This chain of Xˆ operators satisfies the same conditions as XˆL, as the Xˆ data qubit operators are paired so as to bracket each measure-Z qubit. Hence Xˆ′ L commutes with all the stabilizers, and will generate a quiescent state |ψX′ i = Xˆ′ L |ψi with the same measurement outcomes as |ψi and |ψXi. However the state |ψX′ i is actually linearly related to |ψXi: First, note that we can manipulate the set of operators appearing in Xˆ′ L , as Xˆ′ L = Xˆ 1Xˆ 10Xˆ 11Xˆ 12Xˆ 3Xˆ 4Xˆ 5 = Xˆ 2Xˆ 10Xˆ 11Xˆ 12 Xˆ 1Xˆ 2Xˆ 3Xˆ 4Xˆ 5 = Xˆ 2Xˆ 10Xˆ 11Xˆ 12 XˆL, (7) where we have used Xˆ 2 2 = ˆI in going from the first to the second line in Eq. (7). Now, the operator product in parentheses in the third line of Eq. (7) is just the stabilizer outlined in black in Fig. 3: In other words, we have simply multiplied XˆL by an operator product that is stabilized to a ±1 eigenvalue by the surface code. If we operate on a quiescent state |ψi with Xˆ′ L , we can simply

**中文:** 看起来，我们似乎可以选取其他单量子比特算符乘积链来定义不同的X̂_L或Ẑ_L。例如，图3还画出X̂′_L=X̂₁X̂₁₀X̂₁₁X̂₁₂X̂₃X̂₄X̂₅。这条X̂链满足与X̂_L相同的条件：数据比特X̂算符成对夹住每个Z测量比特。因此X̂′_L与全部稳定子对易，产生静止态|ψ_X′⟩=X̂′_L|ψ⟩，其测量结果与|ψ⟩、|ψ_X⟩相同。但是|ψ_X′⟩实际上与|ψ_X⟩线性相关。首先可以重新组合X̂′_L中的算符：X̂′_L=X̂₁X̂₁₀X̂₁₁X̂₁₂X̂₃X̂₄X̂₅=(X̂₂X̂₁₀X̂₁₁X̂₁₂)(X̂₁X̂₂X̂₃X̂₄X̂₅)=(X̂₂X̂₁₀X̂₁₁X̂₁₂)X̂_L。（7）从第一行到第二行使用了X̂₂²=Î。第三行括号内的算符乘积，正是图3黑框标出的稳定子。也就是说，只是给X̂_L乘上一个表面码将其本征值固定为±1的算符乘积。若以X̂′_L作用于静止态|ψ⟩，便可以——

**解读（阅读者补充）:** 在链中插入X₂²=I，把局部绕路与一个稳定子回路分离。逻辑算符按“相差一个稳定子乘积”取等价类；具体代表链的变形通常只引入由已知综合征决定的符号。最后一句续至下页。

<details><summary>原版段落与公式截图</summary>

![S0153 原文](assets/source_S0153_1.png)
![S0153 原文](assets/source_S0153_2.png)

</details>

图表说明 F003 已放在首次实质讨论处：[跳到图表](#F003)。

<a id="P10"></a>
## 原PDF第10页


<a id="S0160"></a>

<a id="S0161"></a>

**Source:** p.10 S0160, S0161 · [原页](original.pdf#page=10)

**Original:** replace this operator product by its eigenvalue: Xˆ′ L |ψi = X2,10,11,12XˆL|ψi = ±XˆL|ψi = ±|ψXi, (8) where X2,10,11,12 = ±1 is the measurement outcome of the stabilizer Xˆ 2Xˆ 10Xˆ 11Xˆ 12. This holds for any operator Xˆ′ L that can be written as a stabilized operator product times XˆL, that is Xˆ′ L |ψi = ±XˆL|ψi, where the sign is determined by the measurement outcomes of the corresponding stabilizers. In fact, any Xˆ′ L chain that crosses the array in Fig. 3 can be written as XˆL multiplied by a product of Xˆ stabilizers, as can easily be verified. Hence there is only one linearly independent XˆL operator for this array.

**中文:** （接上页）以该算符乘积的本征值替代它：X̂′_L|ψ⟩=X₂,₁₀,₁₁,₁₂X̂_L|ψ⟩=±X̂_L|ψ⟩=±|ψ_X⟩。（8）其中X₂,₁₀,₁₁,₁₂=±1，是稳定子X̂₂X̂₁₀X̂₁₁X̂₁₂的测量结果。任何能写成稳定算符乘积乘以X̂_L的X̂′_L，都满足X̂′_L|ψ⟩=±X̂_L|ψ⟩，符号由对应稳定子的测量结果决定。事实上，图3中任意横跨阵列的X̂′_L链，都可写成X̂_L乘以若干X̂稳定子的乘积，这一点容易验证。所以这个阵列只有一个线性独立的X̂_L算符。

**解读（阅读者补充）:** “只有一个”指在给定综合征子空间中模掉稳定子群后只有一个X型逻辑生成元；物理支撑不同的链作为全空间算符仍可不同。已知±号需保留在逻辑标架记录中。

<details><summary>原版段落与公式截图</summary>

![S0160 原文](assets/source_S0160_1.png)

</details>

<a id="S0162"></a>

<a id="S0163"></a>

**Source:** p.10 S0162, S0163 · [原页](original.pdf#page=10)

**Original:** This result may seem mysterious; after all, if we operate on the array with a loop of Xˆ operators corresponding to a stabilizer, e.g. the loop Xˆ loop = Xˆ 2Xˆ 10Xˆ 11Xˆ 12, we are bit-flipping four data qubits, so the state |ψ ′ i = Xˆ loop|ψi should be different from |ψi. However, the fact that Xˆ loop is equal to a stabilizer means that |ψi already includes superposition states of the un-bit-flipped and the bit-flipped states of the data qubits involved in Xˆ loop; this holds for any operator that is equal to the product of one or more stabilizers.11

**中文:** 这个结果可能显得神秘：若在阵列上施加对应一个稳定子的X̂回路，例如X̂_loop=X̂₂X̂₁₀X̂₁₁X̂₁₂，就会翻转四个数据比特，因而|ψ′⟩=X̂_loop|ψ⟩似乎应不同于|ψ⟩。然而，X̂_loop等于稳定子，意味着|ψ⟩本来就包含X̂_loop涉及的数据比特未翻转态与已翻转态的叠加；对等于一个或多个稳定子乘积的任意算符，都有此性质。¹¹

**解读（阅读者补充）:** 稳定子本征态在该翻转操作下至多获得本征值±1；因此从计算基分量看，翻转只是交换本来已存在的叠加分量，不能以“物理比特翻了”断言逻辑态改变。

<details><summary>原版段落与公式截图</summary>

![S0162 原文](assets/source_S0162_1.png)

</details>

<a id="S0164"></a>

<a id="S0165"></a>

**Source:** p.10 S0164, S0165 · [原页](original.pdf#page=10)

**Original:** The same argument applies to alternative Zˆ′ L operators: Any such operator is equal to the original ZˆL multiplied by a product of Zˆ stabilizers, and thus any Zˆ′ L |ψi differs from ZˆL|ψi by ±1. Hence there is also only one linearly independent ZˆL operator for this array.

**中文:** 同样的论证适用于其他Ẑ′_L算符：任一此类算符都等于原Ẑ_L乘以若干Ẑ稳定子的乘积，所以Ẑ′_L|ψ⟩与Ẑ_L|ψ⟩之间只差±1。因此，该阵列也只有一个线性独立的Ẑ_L算符。

**解读（阅读者补充）:** X型与Z型代表链都能用局部稳定子进行形变，逻辑作用由相对边界的拓扑类别决定。

<details><summary>原版段落与公式截图</summary>

![S0164 原文](assets/source_S0164_1.png)

</details>

<a id="S0166"></a>

<a id="S0167"></a>

<a id="S0168"></a>

<a id="S0169"></a>

<a id="S0170"></a>

<a id="S0171"></a>

<a id="S0172"></a>

<a id="S0173"></a>

<a id="S0174"></a>

<a id="S0175"></a>

<a id="S0178"></a>

**Source:** p.10 S0166, S0167, S0168, S0169, S0170, S0171, S0172, S0173, S0174, S0175, S0178 · [原页](original.pdf#page=10)

**Original:** We now show that the two operators XˆL and ZˆL satisfy the critical anti-commutation relation in Eq. (1). We have XˆLZˆL = Xˆ 1Xˆ 2Xˆ 3Xˆ 4Xˆ 5 Zˆ 9Zˆ 10Zˆ 3Zˆ 11Zˆ 12 = Xˆ 3Zˆ 3 Xˆ 1Xˆ 2Xˆ 4Xˆ 5 Zˆ 9Zˆ 10Zˆ 11Zˆ 12 = −Zˆ 3Xˆ 3 Zˆ 9Zˆ 10Zˆ 11Zˆ 12 Xˆ 1Xˆ 2Xˆ 4Xˆ 5 = −ZˆLXˆL, (9) where all the single qubit operations are on different qubits, and thus commute, except for Xˆ 3 and Zˆ 3, which anti-commute, Xˆ 3Zˆ 3 = −Zˆ 3Xˆ 3. This makes XˆL and ZˆL anti-commute. The logical operators XˆL and ZˆL therefore have exactly the same commutation relation as the physical qubit operators Xˆ and Zˆ. You can show that Xˆ 2 L = Zˆ2 L = ˆI. We can also construct the logical operator YˆL = ZˆLXˆL, comprising two chains of Zˆ and Xˆ operators that each cross the array. The set of logical operators XˆL, YˆL and ZˆL satisfy all the commutation relations in Eq. (1), thus making this 2D array a logical qubit.

**中文:** 现在证明X̂_L与Ẑ_L满足式（1）的关键反对易关系。有X̂_LẐ_L=(X̂₁X̂₂X̂₃X̂₄X̂₅)(Ẑ₉Ẑ₁₀Ẑ₃Ẑ₁₁Ẑ₁₂)=(X̂₃Ẑ₃)(X̂₁X̂₂X̂₄X̂₅)(Ẑ₉Ẑ₁₀Ẑ₁₁Ẑ₁₂)=−(Ẑ₃X̂₃)(Ẑ₉Ẑ₁₀Ẑ₁₁Ẑ₁₂)(X̂₁X̂₂X̂₄X̂₅)=−Ẑ_LX̂_L。（9）除了X̂₃和Ẑ₃作用于同一比特并反对易，即X̂₃Ẑ₃=−Ẑ₃X̂₃，其余单量子比特操作都作用于不同的比特，因而对易。这使X̂_L与Ẑ_L反对易。因此，逻辑算符X̂_L、Ẑ_L与物理量子比特X̂、Ẑ具有完全相同的对易关系。还可证明X̂_L²=Ẑ_L²=Î。我们也可构造逻辑算符Ŷ_L=Ẑ_LX̂_L，由各自穿过阵列的一条Ẑ链和一条X̂链组成。X̂_L、Ŷ_L、Ẑ_L满足式（1）的全部对易关系，从而使这个二维阵列成为一个逻辑量子比特。

**解读（阅读者补充）:** 反对易仅由两链交叉奇偶性决定，一次交叉产生负号。原式（9）的Z链下标9、10、3、11、12与前文及图3的6、7、3、8、9不一致；这里按原式保留，并提示是编号不一致，论证所需的唯一共有比特3不变。Ŷ_L²同样为−I。

<details><summary>原版段落与公式截图</summary>

![S0166 原文](assets/source_S0166_1.png)
![S0166 原文](assets/source_S0166_2.png)

</details>

<a id="S0176"></a>

<a id="S0177"></a>

**Source:** p.10 S0176, S0177 · [原页](original.pdf#page=10)

**Original:** 11 In other words, if |ψi includes qubits 2, 10, 11 and 12 in the state | . . .+−++ . . .i, then |ψi must also include the state where these qubits are in | . . . − + − − . . .i, i.e. |ψi = ±| . . . + − + + . . .i ± | . . . − + − − . . .i + . . .. Then operating with Xˆ loop on |ψi flips the first state to the second and vice versa without changing |ψi, Xˆ loop|ψi = ∓| . . . − + − − . . .i ∓ | . . . + − + + . . .i + . . . = ∓|ψi.

**中文:** ¹¹ 换言之，若|ψ⟩包含比特2、10、11、12处于|…+−++…⟩的分量，那么也必须包含这些比特处于|…−+−−…⟩的分量，即|ψ⟩=±|…+−++…⟩±|…−+−−…⟩+…。对|ψ⟩施加X̂_loop会把第一态翻成第二态，反之亦然，不改变|ψ⟩：X̂_loop|ψ⟩=∓|…−+−−…⟩∓|…+−++…⟩+…=∓|ψ⟩。

**解读（阅读者补充）:** 该脚注用交换叠加分量解释稳定性；原文±/∓及基态记号写法较松，可靠的精确陈述是X_loop|ψ⟩=s|ψ⟩，s=±1，成对基分量系数由s决定。

<details><summary>原版段落与公式截图</summary>

![S0176 原文](assets/source_S0176_1.png)

</details>

<a id="S0179"></a>

<a id="S0180"></a>

<a id="S0181"></a>

**Source:** p.10 S0179, S0180, S0181 · [原页](original.pdf#page=10)

**Original:** We will be using the logical operators XˆL and ZˆL to manipulate the degrees of freedom in the 2D array that are not constrained by the stabilizers. The state |ψi describes the quantum state of all the data qubits; the surface code measurements ensure that |ψi is an eigenstate of all the stabilizers, but in the case where we have more data qubits than stabilizers, |ψi is not completely constrained. We can therefore write |ψi as an outer product, |ψi = |Qi|qLi, where |Qi is a vector in the 2N - dimensional Hilbert subspace on which the N stabilizers operate, with |Qi constrained to a unique state in this Hilbert space, as determined by the N stabilizer measurement outcomes. The remaining degrees of freedom in |ψi are captured by |qLi. For the array in Fig. 3, with two unconstrained degrees of freedom, |qLi is in a two-dimensional Hilbert space, i.e. represents a single qubit state. The stabilizers have no effect on |qLi, and the logical operators XˆL and ZˆL have no effect on |Qi. The eigenstates of ZˆL are |qLi = |gLi and |qLi = |eLi, such that ZˆL|gLi = +|gLi and ZˆL|eLi = −|eLi, while the corresponding eigenstates of XˆL are |qLi = |±Li = (|gLi ± |eLi)/ √ 2, with eigenvalues ±1. Either pair, |gLi and |eLi or |+Li and |−Li, can be used as a basis for the states |qLi. We can to some extent ignore the presence of |Qi when discussing manipulations of the logical state |qLi.

**中文:** 我们将用逻辑算符X̂_L与Ẑ_L操纵二维阵列中不受稳定子约束的自由度。态|ψ⟩描述全部数据量子比特的量子态；表面码测量确保它是全部稳定子的本征态，但若数据比特数多于稳定子数，|ψ⟩就不完全受约束。因此，可把它写成张量积|ψ⟩=|Q⟩|q_L⟩，其中|Q⟩是N个稳定子作用的2ᴺ维Hilbert子空间中的向量，由N个稳定子测量结果唯一确定；其余自由度由|q_L⟩描述。对图3阵列，有两个未约束自由度，因此|q_L⟩位于二维Hilbert空间，表示单个量子比特态。稳定子不作用于|q_L⟩，逻辑算符X̂_L与Ẑ_L不作用于|Q⟩。Ẑ_L本征态为|q_L⟩=|g_L⟩、|e_L⟩，满足Ẑ_L|g_L⟩=+|g_L⟩、Ẑ_L|e_L⟩=−|e_L⟩；X̂_L对应本征态是|q_L⟩=|±_L⟩=(|g_L⟩±|e_L⟩)/√2，本征值为±1。|g_L⟩、|e_L⟩或|+_L⟩、|−_L⟩任一对都可作为|q_L⟩的基。讨论逻辑态|q_L⟩的操作时，在一定程度上可以忽略|Q⟩。

**解读（阅读者补充）:** 这是在合适编码基下对“综合征标签”和“逻辑信息”的抽象分解，并非简单把某一组实际数据比特与其余比特物理分开。固定N个独立校验后仍有一维逻辑因子（一个比特、二维空间）。

<details><summary>原版段落与公式截图</summary>

![S0179 原文](assets/source_S0179_1.png)

</details>

<a id="S0182"></a>

**Source:** p.10 S0182 · [原页](original.pdf#page=10)

**Original:** So far we have only shown how to define a single logical qubit in our array; later we will show how to make larger numbers of logical qubits within an array, which is done by creating more degrees of freedom within the array. Each logical qubit we create will increase the size of the logical Hilbert space of |qLi by two and concomitantly reduce the size of the stabilizer Hilbert space of |Qi by two. With n logical qubits, the Hilbert space for |qLi has dimension 2n.

**中文:** 到目前为止，我们只展示了在阵列中定义一个逻辑量子比特的方法。之后会通过在阵列中创造更多自由度，展示怎样定义更多逻辑量子比特。每创建一个逻辑比特，|q_L⟩的逻辑Hilbert空间维数增加一倍，同时|Q⟩的稳定子Hilbert空间维数减少一半。若有n个逻辑量子比特，|q_L⟩的Hilbert空间维数为2ⁿ。

**解读（阅读者补充）:** 关闭独立校验释放一个二元本征值约束，使码空间维数乘2。原文“increase…by two”结合最后的2ⁿ应理解为乘2而非加2。

<details><summary>原版段落与公式截图</summary>

![S0182 原文](assets/source_S0182_1.png)

</details>

<a id="S0183"></a>

**Source:** p.10 S0183 · [原页](original.pdf#page=10)

**Original:** VII. ERROR DETECTION

**中文:** VII. 错误检测

**解读（阅读者补充）:** 本节用完整线路噪声模型量化物理错误率、码距与逻辑错误率的关系。

<a id="S0184"></a>

<a id="S0185"></a>

<a id="S0186"></a>

<a id="S0187"></a>

**Source:** p.10 S0184, S0185, S0186, S0187 · [原页](original.pdf#page=10)

**Original:** Now that we can construct surface code logical operators, we turn again to the consideration of errors in the surface code. The errors we consider here are on the physical qubits, either the data or the measure qubits. Errors occur due to single qubit errors (erroneous Xˆ, Yˆ or Zˆ operations), measurement errors (reporting the incorrect outcome and projecting to the wrong state), initialization errors (setting a qubit to the wrong state), Hadamard errors (performing a Hadamard but in addition performing an erroneous Xˆ, Yˆ or Zˆ), and CNOT errors. Individual errors of these types are of course the most likely, but concatenated errors can also occur, for example two, three, or more adjacent data qubits suffering Xˆ errors in one surface code cycle, creating what are

**中文:** 现在已经能够构造表面码逻辑算符，我们再来考虑表面码中的错误。这里的错误发生在物理比特上，包括数据比特与测量比特。来源包括单比特错误，即错误的X̂、Ŷ或Ẑ操作；测量错误，即报告错误结果并投影到错误态；初始化错误，即将比特设置为错误态；Hadamard错误，即执行Hadamard时额外执行错误的X̂、Ŷ或Ẑ；以及CNOT错误。这些类型的单次错误当然最有可能，但也可能出现串接错误，例如同一表面码周期内，两个、三个或更多相邻数据比特发生X̂错误，形成所谓——

**解读（阅读者补充）:** 错误链是多个局部错误的联合支撑，不要求它们真由一次物理传播引发；在独立噪声下也会以更高阶概率出现。此处测量错误模型同时规定错误经典输出和错误投影，需按后文模拟定义理解。

<details><summary>原版段落与公式截图</summary>

![S0184 原文](assets/source_S0184_1.png)

</details>

<a id="P11"></a>
## 原PDF第11页


<a id="S0188"></a>

**Source:** p.11 S0188 · [原页](original.pdf#page=11)

**Original:** called error chains.

**中文:** （接上页）错误链。

**解读（阅读者补充）:** 错误链内部校验的符号变化两两抵消，综合征主要标记链的端点，因此链长度增加会增加译码歧义。

<details><summary>原版段落与公式截图</summary>

![S0188 原文](assets/source_S0188_1.png)

</details>

<a id="S0189"></a>

**Source:** p.11 S0189 · [原页](original.pdf#page=11)

**Original:** The surface code can deal with all these errors as long as the errors that occur during each surface code cycle can be identified (i.e. decoding which specific error(s) occurred on which particular qubit(s)).12 Once identified, these errors can be tracked and the information used to correct any subsequent measurement outcomes using the classical control software. Edmonds’ minimumweight perfect-matching algorithm [43, 44] provides an automated method for doing this, and works perfectly for sufficiently sparse errors, but begins to fail as the error density increases, and as the length of the error chains increases. Numerical simulations using this type of algorithm can therefore provide estimates of the tolerance of the surface code to different types of errors. An example of a set of simulations of this kind is shown in Fig. 4.

**中文:** 只要能识别每个表面码周期发生的错误，即译码出哪些具体比特上发生了哪些错误，表面码就能处理这些错误。¹² 一经识别，就可追踪，并由经典控制软件用这些信息修正之后的测量结果。Edmonds最小权完美匹配算法[43,44]提供了自动完成这项工作的方法；错误足够稀疏时表现完美，但随着错误密度和错误链长度增加，开始出现失败。因此，用这类算法数值模拟可估计表面码对各类错误的容限。图4给出一组这样的模拟。

**解读（阅读者补充）:** 匹配算法把检测事件配对，边权近似对应错误链的负对数概率。有限p下通常仍有非零失败概率，“完美”是稀疏极限的直观说法；脚注12强调不必还原精确物理历史，只需拓扑等价。

<details><summary>原版段落与公式截图</summary>

![S0189 原文](assets/source_S0189_1.png)

</details>

<a id="S0203"></a>
<a id="C007"></a>

**Source:** p.12 S0203 · [原页](original.pdf#page=12)

<a id="F004"></a>

![F004](assets/F004.png)

**Placed near:** S0189; source p.12

**Original:** FIG. 4. (Color online) (a) Numerical simulations of surface code error rates, and how these error rates scale with the distance d of the array. Per-step error rates p less than the per-step threshold error rate of pth = 0.57% (dashed line) yield surface code logical error rates PL that vanish rapidly with increasing d. This threshold corresponds to roughly a 4% error rate for the entire surface code measurement cycle. (b) Estimated error rates, using statistical arguments given in main text, for array distances d = 3, 7, 11, 25 and 55. Note the estimate gives a logical error rate PL and a per-step threshold that are qualitatively similar to those from the more precise simulations.

**中文:** 图4.（网络版彩图）（a）表面码错误率的数值模拟，以及这些错误率随阵列码距d的标度。若每步错误率p低于每步阈值p_th=0.57%（虚线），表面码逻辑错误率P_L随d增加而迅速趋于零。该阈值大致对应整个表面码测量周期约4%的错误率。（b）依据正文统计论证，对码距d=3、7、11、25、55估计的错误率。注意，这一估算给出的P_L与每步阈值，在定性上类似于更精确模拟所得结果。

**解读（阅读者补充）:** 看不同d曲线在阈值附近的交叉：左侧大d更好，右侧相反。b只保留简化数据错误统计，能解释趋势，不保证重现a的绝对数值或阈值。

<details><summary>原版段落与公式截图</summary>

![S0203 原文](assets/source_S0203_1.png)

</details>

<a id="S0190"></a>

<a id="S0191"></a>

<a id="S0192"></a>

**Source:** p.11 S0190, S0191, S0192 · [原页](original.pdf#page=11)

**Original:** The simulations used to generate Fig. 4 include the following types of errors, occurring during the surface code cycle shown in Fig. 1: 1. Attempting to perform a data qubit identity ˆI, but instead performing a single qubit operation Xˆ, Yˆ , or Zˆ, each occurring with probability p/3. 2. Attempting to initialize a qubit to |gi, but instead preparing |ei with probability p. 3. Attempting to perform a measure qubit Hadamard operation Hˆ , but performing in addition one of the single qubit operations Xˆ, Yˆ , or Zˆ, each with probability p/3. 4. Performing a measure qubit Zˆ measurement, but reporting the wrong value and projecting to the wrong state with probability p. 5. Attempting to perform a measure qubit-data qubit CNOT, but instead performing one of the two-qubit operations ˆI⊗Xˆ, ˆI⊗Yˆ , ˆI⊗Zˆ, Xˆ ⊗ ˆI, Xˆ ⊗Xˆ, Xˆ ⊗Yˆ , Xˆ ⊗Zˆ, Yˆ ⊗ ˆI, Yˆ ⊗ Xˆ, Yˆ ⊗Yˆ , Yˆ ⊗Zˆ, Zˆ ⊗ ˆI, Zˆ ⊗ Xˆ, Zˆ ⊗ Yˆ or Zˆ ⊗ Zˆ, each with probability p/15.13 The errors occur randomly during the simulation, with no correlation between errors. The probability p is per step in the surface code cycle (there are eight steps in the cycle used for the simulation (Fig. 1), so the overall rate per cycle of the surface code is approximately 8p, as discussed in more detail in Sect. VII B). Edmonds’ matching algorithm maps changes detected in the stabilizer outcomes to physical qubit errors; the rate at which

**中文:** 用于图4的模拟包含图1表面码周期中发生的下列错误：1. 本想对数据比特执行单位操作Î，却执行了单比特X̂、Ŷ或Ẑ，各自概率p/3。2. 本想把量子比特初始化为|g⟩，却以概率p制备为|e⟩。3. 本想对测量比特执行Hadamard Ĥ，却额外执行X̂、Ŷ或Ẑ，各自概率p/3。4. 对测量比特进行Ẑ测量时，以概率p报告错误值并投影到错误态。5. 本想执行测量比特—数据比特CNOT，却发生下列双比特操作之一：Î⊗X̂、Î⊗Ŷ、Î⊗Ẑ、X̂⊗Î、X̂⊗X̂、X̂⊗Ŷ、X̂⊗Ẑ、Ŷ⊗Î、Ŷ⊗X̂、Ŷ⊗Ŷ、Ŷ⊗Ẑ、Ẑ⊗Î、Ẑ⊗X̂、Ẑ⊗Ŷ或Ẑ⊗Ẑ，各自概率p/15。¹³ 错误在模拟中随机发生，彼此无关联。p是表面码周期每一步的错误概率；模拟周期共有八步（图1），因此每个表面码周期的总错误率近似8p，第VII B节会详细讨论。Edmonds匹配算法把检测到的稳定子结果变化映射为物理比特错误；算法出错的速率——

**解读（阅读者补充）:** 这是均匀、无关联的线路级Pauli噪声模型：单比特非平凡Pauli共3种，双比特共4²−1=15种，因此分配p/3、p/15。它没有涵盖所有实际噪声，例如泄漏与长程相关错误；阈值只对所设模型和译码成立。

<details><summary>原版段落与公式截图</summary>

![S0190 原文](assets/source_S0190_1.png)

</details>

<a id="S0193"></a>

<a id="S0194"></a>

**Source:** p.11 S0193, S0194 · [原页](original.pdf#page=11)

**Original:** 12 Actually the surface code does not need to completely identify errors; it is sufficient that it identifies errors or chains of errors that are topologically equivalent to the actual errors, meaning any differences can be written as products of stabilizers. 13 Here we use the two-qubit outer product notation Aˆ ⊗ Bˆ. When Aˆ ⊗ Bˆ operates on the two-qubit state |abi, the Aˆ operator acts on qubit a’s part of the state, and Bˆ acts on qubit b’s part of the state.

**中文:** ¹² 实际上表面码不必完全识别错误；只需识别与真实错误拓扑等价的错误或错误链，即两者的差异可写成稳定子乘积。¹³ 这里使用双比特张量积记号Â⊗B̂。Â⊗B̂作用于双比特态|ab⟩时，Â作用于比特a的那部分状态，B̂作用于比特b的那部分。

**解读（阅读者补充）:** 脚注12是退化量子纠错的关键：恢复链与真实链相乘为稳定子就成功，尽管定位历史不同。脚注13区分两比特张量积与同一比特上的矩阵乘积。

<details><summary>原版段落与公式截图</summary>

![S0193 原文](assets/source_S0193_1.png)

</details>

<a id="S0195"></a>

**Source:** p.11 S0195 · [原页](original.pdf#page=11)

**Original:** the algorithm makes mistakes, meaning it misidentifies the source of a particular error report, is displayed as PL, the number of XˆL errors appearing anywhere in the array, per surface code cycle.14 This error rate is plotted as a function of the per-step error rate p.

**中文:** （接前文）也就是错误识别了某个错误报告的来源的速率，以P_L表示：它是在每个表面码周期中，阵列任意位置发生的X̂_L逻辑错误数。¹⁴ 图中把这一错误率画成每步错误率p的函数。

**解读（阅读者补充）:** P_L是整块编码阵列每轮的逻辑X失败指标；不能与某个物理门位置上的p混为一谈。解码歧义若只相差稳定子不算失败，若相差逻辑X则计入P_L。

<details><summary>原版段落与公式截图</summary>

![S0195 原文](assets/source_S0195_1.png)

</details>

<a id="S0196"></a>

**Source:** p.11 S0196 · [原页](original.pdf#page=11)

**Original:** The relation between PL and p depends very strongly on a very important number, the array size d, which we will also call the distance of the array: d is the minimum number of physical qubit bit-flips or phase-flips needed to define an XˆL or ZˆL operator. In Fig. 3, for example, we need a minimum of five physical operators to define a logical operator, so that array has a distance d = 5. At distance d = 55, the largest appearing in the simulations in Fig. 4, the equivalent array would have 55 data qubits along the horizontal and 55 data qubits along the vertical.

**中文:** P_L与p之间的关系非常强烈地依赖一个重要数字：阵列大小d，也称阵列的距离（码距）。d是定义X̂_L或Ẑ_L算符所需的物理比特翻转或相位翻转的最小数目。例如图3至少需要五个物理算符定义逻辑算符，所以码距d=5。图4模拟中最大的码距为d=55；对应阵列的横向和纵向各有55个数据比特。

**解读（阅读者补充）:** 码距取所有非平凡逻辑Pauli的最小权重。它决定最少多少错误可能与另一个更短的恢复链合成为逻辑算符；此处d是单逻辑块线性尺度。

<details><summary>原版段落与公式截图</summary>

![S0196 原文](assets/source_S0196_1.png)

</details>

<a id="S0197"></a>

**Source:** p.11 S0197 · [原页](original.pdf#page=11)

**Original:** For small p, PL is small, and gets smaller as d increases. For large p, PL is larger, and gets larger as d increases. The cross-over between these two regimes occurs when p crosses a threshold error rate pth: For p < pth, the logical error rate falls exponentially with d, while for p > pth, PL increases with d. In Fig. 4, which applies to the stabilizer circuits in Fig. 1 simulated with the error sources listed above, the threshold rate is pth = 0.57%. We note this threshold is smaller than some of those mentioned earlier; this is in part because the threshold depends on the particular surface-code implementation, but mostly because we include more types of errors than were considered in earlier publications. As we discuss in more detail in Sect. VII B, the logical error rate PL responds in a strikingly different way to different types of errors.

**中文:** p较小时，P_L较小，而且随d增加进一步减小；p较大时，P_L较大，而且随d增加进一步增大。当p越过阈值错误率p_th时，两种区域发生交叉：p<p_th时，逻辑错误率随d指数下降；p>p_th时，P_L随d上升。图4对应图1稳定子线路及上述全部错误来源，其阈值是p_th=0.57%。该值小于前面提到的一些阈值；部分原因是阈值依赖具体表面码实现，但主要是这里计入了早期研究未考虑的更多错误类型。第VII B节将更详细讨论，逻辑错误率P_L对不同错误类型的响应有显著差异。

**解读（阅读者补充）:** 阈值以下增大编码有益，阈值以上额外位置引入的噪声压过纠错收益。0.57%是每步骤而非每轮的模型参数；不同论文的阈值必须按错误位置、调度、译码和周期定义对齐。

<details><summary>原版段落与公式截图</summary>

![S0197 原文](assets/source_S0197_1.png)

</details>

<a id="S0198"></a>

**Source:** p.11 S0198 · [原页](original.pdf#page=11)

**Original:** For error rates p < pth, the simulations show that the logical error rate scales with p according to the power law PL ∼ p de , where we define the error dimension for odd d as de = (d + 1)/2. (10) For even d, we round down, so de = d/2. Using this, the error rate PL shown in Fig. 4 can be approximated more specifically by the empirical formula PL ∼= 0.03 (p/pth) de . (11)

**中文:** 对于p<p_th，模拟表明逻辑错误率按幂律P_L∼p^(d_e)随p变化；对奇数d，定义错误维数d_e=(d+1)/2。（10）对偶数d则向下取整，即d_e=d/2。于是，图4中的P_L可由经验公式更具体地近似为P_L≈0.03(p/p_th)^(d_e)。（11）

**解读（阅读者补充）:** d_e是导致最小权译码失败所需的最小错误阶数；奇数码距可纠正至(d−1)/2个错误，下一阶(d+1)/2开始可能失败。系数0.03与阈值是经验拟合，不能普遍套用于其他线路或噪声模型。

<details><summary>原版段落与公式截图</summary>

![S0198 原文](assets/source_S0198_1.png)

</details>

<a id="S0199"></a>

**Source:** p.11 S0199 · [原页](original.pdf#page=11)

**Original:** A. Statistical model for the logical error rate

**中文:** A. 逻辑错误率的统计模型

**解读（阅读者补充）:** 用互补错误链解释半码距阶幂律及其组合因子。

<a id="S0200"></a>

**Source:** p.11 S0200 · [原页](original.pdf#page=11)

**Original:** We can qualitatively understand the scaling in Eq. (11) by looking at the types of errors for which the matching algorithm fails. Consider Fig. 5a, in which two measure-Z qubits are reporting errors, marked by “E”s in the figure. Two examples of sets of data qubit errors that would

**中文:** 观察匹配算法会失败的错误类型，可以定性理解式（11）的标度。考虑图5a：两个Z测量比特报告错误，在图中标为“E”。能够产生这一错误报告的两组数据比特错误例子——

**解读（阅读者补充）:** 同一综合征的两种恢复候选若相差一条跨阵列逻辑链，会造成不可由综合征消除的逻辑歧义；图5以d=5展示这一点。

<details><summary>原版段落与公式截图</summary>

![S0200 原文](assets/source_S0200_1.png)

</details>

<a id="S0206"></a>
<a id="C008"></a>

**Source:** p.12 S0206 · [原页](original.pdf#page=12)

<a id="F005"></a>

![F005](assets/F005.png)

**Placed near:** S0200; source p.12

**Original:** FIG. 5. (Color online) (a) An example where two measure-Z qubits report errors in a single row of a 2D array, marked by “E”s. This error report could be generated by (b) two Xˆ errors appearing in the same surface code cycle on the 2nd and 3rd data qubit from the left, or (c) three Xˆ errors appearing in the other three data qubits in the row.

**中文:** 图5.（网络版彩图）（a）二维阵列的一行中，两个Z测量比特报告错误，以“E”标出。此报告既可能来自（b）同一表面码周期内，从左数第二和第三个数据比特上的两个X̂错误，也可能来自（c）该行另外三个数据比特上的三个X̂错误。

**解读（阅读者补充）:** b、c两条互补错误集合端点相同，综合征不可区分。译码通常选择更短、更可能的b；若真实情况是c，选择b就引入一条完整逻辑X链。

<details><summary>原版段落与公式截图</summary>

![S0206 原文](assets/source_S0206_1.png)

</details>

<a id="S0201"></a>

<a id="S0202"></a>

**Source:** p.11 S0201, S0202 · [原页](original.pdf#page=11)

**Original:** 14 There are of course also ZˆL errors, occurring at about the same rate as XˆL errors; here we are interested in identifying the scaling relation between physical qubit error rate and the resulting logical error rate, a scaling that is very similar for XˆL errors and ZˆL errors, so we only look at the scaling for XˆL errors.

**中文:** ¹⁴ 当然，还存在Ẑ_L逻辑错误，其发生率约与X̂_L相同。这里关注的是物理比特错误率与所得逻辑错误率之间的标度关系，而X̂_L和Ẑ_L错误具有十分相似的标度，因此只研究X̂_L错误的标度。

**解读（阅读者补充）:** 这不是声称总逻辑错误率只有X项；若估计算法整体失败概率，还需包含Z及相关逻辑错误。

<details><summary>原版段落与公式截图</summary>

![S0201 原文](assets/source_S0201_1.png)

</details>

<a id="P12"></a>
## 原PDF第12页


图表说明 F004 已放在首次实质讨论处：[跳到图表](#F004)。

<a id="S0204"></a>

**Source:** p.12 S0204 · [原页](original.pdf#page=12)

**Original:** generate this error report are shown in Fig. 5b and c: In b, two of the five data qubits had Xˆ errors, while in c, the other three data qubits had Xˆ errors. These two events look identical in terms of measurement outcomes. A natural conclusion would be to assume that just two data qubit errors have occurred; this is of course more likely, as this will occur with probability proportional to p 2 , while the triple error shown in Fig. 5c will occur at a rate scaling as p 3 . More generally, for arrays with distance d, the most misidentifications will occur when (d + 1)/2-fold qubit errors are misidentified as (d − 1)/2- fold errors, where the rate these misidentifications occur scales as p de . This explains the general scaling seen in Fig. 4 and in Eq. (11), and underlines the primary result that misidentification of qubit errors causes logical errors, and that large arrays are less error-prone than small arrays.

**中文:** （接上页）如图5b、c所示：b中五个数据比特有两个发生X̂错误，c中则是另外三个发生X̂错误。这两种事件的测量结果完全相同。自然会假定只发生了两个数据比特错误；这当然更有可能，因为其概率正比于p²，而图5c三重错误的速率按p³变化。更一般地，对码距d的阵列，最主要的误识别是把(d+1)/2重比特错误误认为(d−1)/2重错误；误识别速率按p^(d_e)变化。这解释了图4和式（11）的总体标度，也强调了主要结论：对比特错误的误识别会造成逻辑错误，大阵列比小阵列更不容易出错。

**解读（阅读者补充）:** 当实际发生三个错误而译码器选择互补的两个错误，真实链×恢复链恰为五比特逻辑X。最后“大阵列更好”的结论须附带p低于阈值的条件。

<details><summary>原版段落与公式截图</summary>

![S0204 原文](assets/source_S0204_1.png)

</details>

<a id="S0205"></a>

<a id="S0207"></a>

**Source:** p.12 S0205, S0207 · [原页](original.pdf#page=12)

**Original:** The magnitude of the logical error rate can be es-Z timated using simple statistical arguments, considering only errors on the data qubits (and ignoring e.g. errors in the CNOTs between measure qubits and data qubits [22]). Chains of errors will give the same measurement outcomes if they are complementary in the way shown in Fig. 5; more formally, two chains of errors are complementary if their product is an array-crossing chain that commutes with all the stabilizers. Since the shortest error chains are the most likely, we need only consider minimum-length array-crossing chains, which have d operators and can cross the array in any one of the d data qubit rows. The most likely misidentifications occur between error chains with length de−1 = (d−1)/2 that are complementary to error chains of length de = (d + 1)/2. For a chain of errors in a given row, the number of possible de-fold errors is d(d − 1). . . de/de!, where the denominator appears because error order does not matter.

**中文:** 可以用简单统计论证估计逻辑错误率的大小：只考虑数据比特错误，忽略测量比特与数据比特间的CNOT等错误[22]。若两条错误链如图5般互补，它们会产生相同测量结果；更正式地，两条链的乘积若是与全部稳定子对易的横跨阵列的链，就称二者互补。最短错误链最有可能，所以只需考虑最短横跨阵列链：含d个算符，可沿d行数据比特中的任一行横穿阵列。最可能的误识别，发生于长度d_e−1=(d−1)/2的链与其长度d_e=(d+1)/2的互补链之间。在给定一行中，d_e重错误的可能组合数是d(d−1)…d_e/d_e!；分母出现是因为错误顺序无关。

**解读（阅读者补充）:** 该段假设奇数d=2d_e−1，组合数等于C(d,d_e)=d!/[(d_e−1)!d_e!]。S0205末尾孤立的“Z”是图中文字混入，非正文；只考虑直线最短链和独立数据错误是统计模型的近似。

<details><summary>原版段落与公式截图</summary>

![S0205 原文](assets/source_S0205_1.png)
![S0205 原文](assets/source_S0205_2.png)

</details>

图表说明 F005 已放在首次实质讨论处：[跳到图表](#F005)。

<a id="S0208"></a>

<a id="S0209"></a>

**Source:** p.12 S0208, S0209 · [原页](original.pdf#page=12)

**Original:** Given a per-step error rate p, the per-cycle individual error rate is pe ∼= 8p, as there are eight steps per cycle. The total XˆL error rate P s L from these statistical arguments is then P s L = d d! (de − 1)!de! p de e , (12) where the factor of d accounts for the d independent rows in the array. A plot of this prediction is shown in Fig. 4b, and is seen to scale in a way similar to the simulations in Fig. 4a.

**中文:** 给定每步错误率p，由于每周期有八步，单个比特每周期错误率近似p_e≈8p。上述统计论证于是给出总X̂_L错误率P_L^s=d·d!/[(d_e−1)!d_e!]·p_e^(d_e)。（12）其中因子d计入阵列中d个独立数据比特行。图4b绘出了这一预测，可以看出其标度与图4a的模拟相似。

**解读（阅读者补充）:** 概率近似只保留最小失败阶p_e^d_e，忽略(1−p_e)等高阶因子及较长弯曲链。8p也仅是小p时“任一步出错”的线性近似，而非精确每周期错误概率。

<details><summary>原版段落与公式截图</summary>

![S0208 原文](assets/source_S0208_1.png)

</details>

<a id="S0210"></a>

**Source:** p.12 S0210 · [原页](original.pdf#page=12)

**Original:** We can use these scaling relations to estimate the number of qubits needed to obtain a desired logical error rate. Using Eq. (11) for the error probability, we plot in Fig. 6 the total number nq of data and measurement qubits, nq = (2d−1)2 , versus error rate normalized to the threshold p/pth < 1, for three values of the logical error rate PL. We find that nq increases rapidly as p approaches the threshold pth, so that a good target for the gate fidelity is above about 99.9% (p . 10−3 ). In this case, a logical qubit will need to contain 103 − 104 physical qubits in order to achieve logical error rates below 10−14 − 10−15 ,

**中文:** 我们可以用这些标度关系估计达到期望逻辑错误率所需的量子比特数。使用式（11）的错误概率，在图6中，对三个P_L值绘出数据与测量比特总数n_q=(2d−1)²与归一化错误率p/p_th<1的关系。p接近阈值p_th时，n_q急剧增加，因此门保真度的一个良好目标是高于约99.9%（p≲10⁻³）。此时，为达到低于10⁻¹⁴–10⁻¹⁵的逻辑错误率，一个逻辑比特需包含10³–10⁴个物理比特，——

**解读（阅读者补充）:** 从P_L≈0.03(p/p_th)^[(d+1)/2]解出码距，再用面积∼4d²换算比特数。接近阈值时ln(p/p_th)趋零，所需d快速发散；这说明“勉强低于阈值”与实用资源开销差距很大。

<details><summary>原版段落与公式截图</summary>

![S0210 原文](assets/source_S0210_1.png)

</details>

<a id="S0211"></a>
<a id="C009"></a>

**Source:** p.13 S0211 · [原页](original.pdf#page=13)

<a id="F006"></a>

![F006](assets/F006.png)

**Placed near:** S0210; source p.13

**Original:** FIG. 6. (Color online) Estimated number of physical qubits nq per logical qubit, versus the single-step error rate p, the latter normalized to the threshold error rate pth, plotted for different target logical error rates PL. Notation on the right axis corresponds to the array distance d for a single logical qubit.

**中文:** 图6.（网络版彩图）每个逻辑比特所需的物理比特数n_q估计值，与单步错误率p的关系；p以阈值p_th归一化，曲线对应不同目标逻辑错误率P_L。右侧纵轴标出了单逻辑比特的阵列码距d。

**解读（阅读者补充）:** 横轴越接近1，所需物理比特数越大；在固定p/p_th下，更严格的逻辑错误目标要求更大码距。右轴用于把面积开销直观换算为线性距离。

<details><summary>原版段落与公式截图</summary>

![S0211 原文](assets/source_S0211_1.png)

</details>

<a id="P13"></a>
## 原PDF第13页


图表说明 F006 已放在首次实质讨论处：[跳到图表](#F006)。

<a id="S0212"></a>

**Source:** p.13 S0212 · [原页](original.pdf#page=13)

**Original:** sufficient to perform Shor’s algorithm with a reasonable chance of success.15

**中文:** （接上页）从而足以使Shor算法以合理概率成功运行。¹⁵

**解读（阅读者补充）:** 10⁻¹⁴–10⁻¹⁵对应论文所选大规模分解任务；目标取决于总运算次数和允许失败概率，并不是表面码普遍固定的要求。

<details><summary>原版段落与公式截图</summary>

![S0212 原文](assets/source_S0212_1.png)

</details>

<a id="S0213"></a>

<a id="S0214"></a>

**Source:** p.13 S0213, S0214 · [原页](original.pdf#page=13)

**Original:** Similar considerations apply when detecting and identifying errors in time as opposed to the spatiallycorrelated errors discussed above. If the measurement process gives errors at the rate pM per surface code cycle, the probability of double errors (the same error twice in a row) is p 2 M, and so on. A particular pattern of errors in time will suffer misidentifications following the same scaling as in Eq. (12), so we find that we need roughly the same distance d in time (measured in complete surface code cycles) as we do in space to maintain the minimum logical error rate, assuming the measurement error rate pM is comparable to the physical qubit error rate p.

**中文:** 类似考虑也适用于检测和识别时间上的错误，而不只是上文讨论的空间相关错误。若测量过程每表面码周期以p_M速率出错，则双重错误，即同样错误连续出现两次，概率为p_M²，依此类推。时间上的特定错误模式也会按式（12）同样的标度发生误识别。因此，在测量错误率p_M与物理比特错误率p可比的假设下，为保持最低逻辑错误率，时间方向上也需要与空间方向大致相同的距离d；时间距离用完整表面码周期数计量。

**解读（阅读者补充）:** 测量噪声使译码问题升为二维空间加一维时间。积累约d轮使时间方向的有效码距与空间相称；只增加阵列面积却只测一轮，会留下时间方向的薄弱路径。

<details><summary>原版段落与公式截图</summary>

![S0213 原文](assets/source_S0213_1.png)

</details>

<a id="S0215"></a>

**Source:** p.13 S0215 · [原页](original.pdf#page=13)

**Original:** More complete calculations of this type can be found in Ref. [45].

**中文:** 文献[45]中给出了这类问题更完整的计算。

**解读（阅读者补充）:** 这里把读者引向更完整的概率和链统计，而正文只保留主导阶的直观模型。

<details><summary>原版段落与公式截图</summary>

![S0215 原文](assets/source_S0215_1.png)

</details>

<a id="S0216"></a>

**Source:** p.13 S0216 · [原页](original.pdf#page=13)

**Original:** B. Logical error rate for different error classes

**中文:** B. 不同错误类别的逻辑错误率

**解读（阅读者补充）:** 区分闲置数据错误、辅助比特操作错误及CNOT错误，说明它们容限不同。

<a id="S0217"></a>

<a id="S0218"></a>

<a id="S0220"></a>

<a id="S0221"></a>

**Source:** p.13 S0217, S0218, S0220, S0221 · [原页](original.pdf#page=13)

**Original:** The logical error rates calculated from simulations such as in Fig. 4 depend on which types of errors are simulated, as well as the number of opportunities there are for each type of error. Errors that occur on the data qubits, primarily data qubit identity (“idle”) operations that are replaced by erroneous Xˆ, Yˆ or Zˆ operations, we term “class-0” errors. There are four opportunities per sur15 The target logical error rate of 10−14 − 10−15 is explained in face code cycle for such errors on each data qubit (there are a total of eight surface code cycle steps in Fig. 1, during four of which each data qubit is undergoing a CNOT, leaving four steps in which the data qubit is idle). Errors that occur on the measure qubits, namely initialization, measurement, and Hadamard operations, we term “class-1” errors; note that errors occurring during the two measure-Z identity ˆI (idle) steps have no impact, as they are followed by a ground-state initialization of the measure-Z qubit, so these errors cannot propagate. Each measure-X qubit has four opportunities for class-1 errors per surface code cycle, and each measure-Z two opportunities. There is thus an average of three opportunities per surface code cycle for a class-1 error. Finally, errors in the measure qubit-data qubit CNOT operations we term “class-2” errors. There are four steps per cycle during which class-2 errors can occur, corresponding to the four CNOTs for each measure qubit.

**中文:** 由图4这类模拟得到的逻辑错误率，取决于模拟包含哪些错误，以及每类错误有多少发生机会。发生在数据比特上的错误，主要是数据比特单位操作（“闲置”）被错误X̂、Ŷ或Ẑ取代，称为“第0类”错误。每个表面码周期，每个数据比特有四次发生机会：图1周期共八步，其中四步在执行CNOT，剩余四步处于闲置。发生在测量比特上的初始化、测量和Hadamard错误称为“第1类”错误。注意，Z测量比特两个单位操作Î（闲置）步骤中的错误没有影响，因为它们随后会经历基态初始化，所以错误不能传播。每个X测量比特每周期有四次第1类错误机会，每个Z测量比特有两次，平均为每周期三次。最后，测量比特—数据比特CNOT中的错误称为“第2类”错误；每个测量比特每周期有四次CNOT，因此有四步可能发生第2类错误。

**解读（阅读者补充）:** 分类按错误发生的线路位置，不按最终Pauli种类。0类直接扰动存储数据；1类多表现为短暂读出异常；2类可同时作用两比特并传播，所以对逻辑失败影响通常最强。S0218夹入脚注15，脚注续行S0219单列翻译。

<details><summary>原版段落与公式截图</summary>

![S0217 原文](assets/source_S0217_1.png)
![S0217 原文](assets/source_S0217_2.png)
![S0217 原文](assets/source_S0217_3.png)

</details>

<a id="S0219"></a>

**Source:** p.13 S0219 · [原页](original.pdf#page=13)

**Original:** Appendix M, and is mostly due to the need to distill a large number of highly purified |ALi states to complete the modular exponentiation in Shor’s algorithm.

**中文:** ¹⁵ 目标逻辑错误率10⁻¹⁴–10⁻¹⁵在附录M中解释，主要来自完成Shor算法模幂运算所需的大量高度纯化|A_L⟩态的蒸馏。

**解读（阅读者补充）:** 脚注标号及开头原在S0218末尾，续文为S0219。目标由大量魔态资源的总失败预算决定。

<details><summary>原版段落与公式截图</summary>

![S0219 原文](assets/source_S0219_1.png)

</details>

<a id="S0222"></a>

<a id="S0223"></a>

**Source:** p.13 S0222, S0223 · [原页](original.pdf#page=13)

**Original:** The logical error rate is least sensitive to class-1 errors, is more sensitive to class-0 errors, and is the most sensitive to class-2 errors. This is demonstrated by simulations in which we examine the dependence of the logical error rate PL on the error rate from each error class separately, with the error rate from the other error classes set to zero, shown in Fig. 7. It is readily apparent that the different error classes have very different thresholds, with the class-0 errors in Fig. 7a having a per-step threshold of 4.3% and a per-cycle threshold of 15.5% (the per-cycle value is not quite four times the per-step value, as multiple errors can cancel). The class-1 measure-Z qubit errors shown in Fig. 7b have a per-step threshold of 25%, translating to a per-cycle threshold of 50% as there are two opportunities for class-1 measure-Z errors per surface code cycle; the equivalent plot for measure-X qubits has a per-step threshold of 12.5%, and as there are four opportunities for class-1 errors per cycle in the measure-X qubits, the per-cycle threshold is again 50%. The class-2 errors shown in Fig. 7c have a per-step threshold of 1.25% (per-cycle threshold of ∼ 5%). Clearly the sensitivity to class-2 errors is greatest and to class-1 errors the smallest.

**中文:** 逻辑错误率对第1类错误最不敏感，对第0类更敏感，对第2类最敏感。图7展示了只改变某一类错误率、把其他类错误率设为零的模拟。各类阈值显然差别很大：图7a的第0类错误，每步阈值4.3%，每周期阈值15.5%；后者不完全是前者的四倍，因为多次错误可相互抵消。图7b的Z测量比特第1类错误，每步阈值25%，对应每周期阈值50%，因为每周期有两次机会；对应X测量比特的图中，每步阈值12.5%，每周期四次机会，因此每周期阈值仍为50%。图7c第2类错误的每步阈值1.25%，每周期约5%。显然，对第2类最敏感，对第1类最不敏感。

**解读（阅读者补充）:** 这些是隔离单类噪声的阈值，不能在真实同时有三类噪声时分别顶格使用。0类周期概率需考虑重复Pauli抵消；原文对1类的50%采用机会次数的阈值换算，勿当成一般独立事件并集概率公式。

<details><summary>原版段落与公式截图</summary>

![S0222 原文](assets/source_S0222_1.png)

</details>

<a id="S0231"></a>
<a id="C010"></a>

**Source:** p.14 S0231 · [原页](original.pdf#page=14)

<a id="F007"></a>

![F007](assets/F007.png)

**Placed near:** S0222; source p.14

**Original:** FIG. 7. (Color online) XˆL error rate PL per surface code cycle as a function of the per-step physical error rate p, considering only (a) class-0 (data qubit) errors, (b) class-1 (measure qubit) errors and (c) class-2 (CNOT) errors (see text for full definition). For the class-1 errors in (b), results are for initialization and measurement errors in measure-Z qubits, with two opportunities per surface code cycle, while the equivalent for measure-X qubits includes Hadamard errors, with four opportunities per cycle.

**中文:** 图7.（网络版彩图）每个表面码周期的X̂_L错误率P_L，作为每步物理错误率p的函数，分别只考虑（a）第0类（数据比特）错误，（b）第1类（测量比特）错误，（c）第2类（CNOT）错误；完整定义见正文。（b）第1类结果针对Z测量比特的初始化和测量错误，每个表面码周期有两次机会；对应X测量比特还包括Hadamard错误，每周期有四次机会。

**解读（阅读者补充）:** 三个面板的横轴阈值量级差异体现错误位置的重要性。b中的高容限不能解释为数据比特允许25%错误；它只针对其他错误全部关闭时的辅助比特初始化/读出。

<details><summary>原版段落与公式截图</summary>

![S0231 原文](assets/source_S0231_1.png)

</details>

<a id="S0224"></a>

<a id="S0225"></a>

<a id="S0226"></a>

<a id="S0227"></a>

<a id="S0228"></a>

<a id="S0229"></a>

<a id="S0230"></a>

**Source:** p.13 S0224, S0225, S0226, S0227, S0228, S0229, S0230 · [原页](original.pdf#page=13)

**Original:** We can find empirical expressions for the scaling of the logical error rates due to each error class: Class-0 : PL0 ∼ p0 pth,0 de with pth,0 ∼= 0.043, Class-1 : PL1 ∼ p1 pth,1 de with pth,1 ∼= 0.12, Class-2 : PL2 ∼ p2 pth,2 de with pth,2 ∼= 0.0125. (13) Here the rates p0, p1 and p2 and their thresholds are per step in the surface code cycle, while the logical error rates are per surface code cycle. The logical error rates display the same dependence on the error dimension de = (d + 1)/2 (in terms of the array distance d) as the expression for the total logical error rate PL given in Eq. (11), but

**中文:** 可以为各类错误引起的逻辑错误率找到经验标度表达式：第0类：P_L0∼(p₀/p_th,0)^(d_e)，p_th,0≈0.043；第1类：P_L1∼(p₁/p_th,1)^(d_e)，p_th,1≈0.12；第2类：P_L2∼(p₂/p_th,2)^(d_e)，p_th,2≈0.0125。（13）这里p₀、p₁、p₂及相应阈值都是表面码周期每一步的错误率，而逻辑错误率按每个表面码周期计。逻辑错误率对错误维数d_e=(d+1)/2（d为阵列码距）的依赖，与式（11）总体逻辑错误率P_L相同，但是——

**解读（阅读者补充）:** 式（13）是比例标度，未给统一前因子；三种不同阈值量化了每步错误位置的危害差异。d_e表达式在此承接奇数d约定，偶数d按前文取d/2。

<details><summary>原版段落与公式截图</summary>

![S0224 原文](assets/source_S0224_1.png)

</details>

<a id="P14"></a>
## 原PDF第14页


图表说明 F007 已放在首次实质讨论处：[跳到图表](#F007)。

<a id="S0232"></a>

**Source:** p.14 S0232 · [原页](original.pdf#page=14)

**Original:** with different thresholds for each class of error.

**中文:** （接上页）各类错误的阈值不同。

**解读（阅读者补充）:** 这是式（13）段末续句，阈值分别对应三类独立噪声的模拟。

<details><summary>原版段落与公式截图</summary>

![S0232 原文](assets/source_S0232_1.png)

</details>

<a id="S0233"></a>

**Source:** p.14 S0233 · [原页](original.pdf#page=14)

**Original:** The dependence of the overall logical error rate on the three classes of errors occurring concurrently is shown in Fig. 8, where we display the contours of error rates (p0, p1, p2) that give a total logical error rate PL = 0.02, approximately the value of PL at threshold. This figure shows that class 0 and 2 errors have roughly equal impact on PL, while PL is roughly five times less sensitive to class 1 errors.

**中文:** 图8展示三类错误同时出现时，总体逻辑错误率如何依赖它们；我们绘出了使总逻辑错误率P_L=0.02（约等于阈值处P_L）的(p₀,p₁,p₂)错误率等高线。该图说明，第0类与第2类错误对P_L的影响大致相当，而P_L对第1类错误的敏感性约低五倍。

**解读（阅读者补充）:** 这段讨论的是混合噪声的固定P_L截面，与上一段单类阈值比较的条件不同，因此“0和2影响相当”不能直接替换为各类阈值相等。有限码距的0.02等高线是阈值附近的实用指标。

<details><summary>原版段落与公式截图</summary>

![S0233 原文](assets/source_S0233_1.png)

</details>

<a id="S0234"></a>
<a id="C011"></a>

**Source:** p.14 S0234 · [原页](original.pdf#page=14)

<a id="F008"></a>

![F008](assets/F008.png)

**Placed near:** S0233; source p.14

**Original:** FIG. 8. (Color online) Contours of the three error class error rates p0, p1 and p2 that combine to give the error threshold, corresponding to the total logical error rate PL = 0.02. Data are from a distance d = 9 numerical simulation, and lines are guides to the eye. The green dot (upper vertical axis) is the class-2 error rate giving PL = 0.02 with no class-0 or class-1 errors.

**中文:** 图8.（网络版彩图）三类错误率p₀、p₁、p₂组合达到错误阈值的等高线，对应总逻辑错误率P_L=0.02。数据来自码距d=9的数值模拟，线条仅用于引导视线。绿色点（上方竖轴）是没有第0类和第1类错误时，使P_L=0.02的第2类错误率。

**解读（阅读者补充）:** 绿色轴截距表示纯CNOT噪声情形，其余点表示多类噪声共同占用容错预算。读图时先确认各轴是每步错误率，再比较等高线位置。

<details><summary>原版段落与公式截图</summary>

![S0234 原文](assets/source_S0234_1.png)

</details>

图表说明 F008 已放在首次实质讨论处：[跳到图表](#F008)。

<a id="S0235"></a>

**Source:** p.14 S0235 · [原页](original.pdf#page=14)

**Original:** Returning to the general error rate discussion, we see that the surface code is able to handle a per-step physical qubit error rate up to the threshold pth = 0.57%, while still preserving the integrity of logical states in the array. This is achieved by identifying the sources of these errors and accounting for them. The error tolerance improves as the array distance d increases; larger values of d give lower logical error rates than do smaller d, as long as the error rate p is smaller than the threshold pth. We see that the array distance d is an important parameter in the implementation. In fact, as we will see, the critical parameter is not the size of the entire 2D array, but instead the size of the logical qubits that are created within the array. We return to this topic in Section XII.

**中文:** 回到一般错误率讨论：表面码能够处理高至阈值p_th=0.57%的每步物理比特错误率，同时保存阵列逻辑态的完整性；方法是识别这些错误的来源并计入其影响。只要p<p_th，阵列码距d越大，逻辑错误率越低，错误容忍能力越好。因此d是实现中的重要参数。事实上，后面会看到，关键参数不是整个二维阵列的大小，而是在阵列中创建的各逻辑量子比特的大小。第XII节将再讨论这一点。

**解读（阅读者补充）:** 对于多孔洞编码，最短非平凡链由孔间距、孔周长和到边界距离共同限制；把芯片扩大但保持这些局部距离不变，并不会改善每个逻辑比特的码距。严格阈值点本身不保证任意压低失败率。

<details><summary>原版段落与公式截图</summary>

![S0235 原文](assets/source_S0235_1.png)

</details>

<a id="S0236"></a>

**Source:** p.14 S0236 · [原页](original.pdf#page=14)

**Original:** At the fundamental level, we have physical qubits which are being projectively measured on every surface code cycle, with errors being continuously detected and accounted for in software. Errors that are not erased through the surface code measurement cycle cause changes in the quiescent state |ψi, as indicated by changes in the stabilizer measurements. These errors do not affect the logical state |qLi, as they are restricted to the directly-stabilized part |Qi of |ψi = |Qi|qLi. When however the matching algorithm makes a mistake, a logical error occurs, in which case typically both |Qi and |qLi are affected; however, for sufficiently small p, these errors are very rare, with the directly-stabilized |Qi and the matching algorithm protecting the logical subspace of |qLi from the vast majority of errors.

**中文:** 在基础层面，物理比特每个表面码周期接受投影测量，错误不断被检测，并在软件中计入。那些未被表面码测量周期消除的错误，会使静止态|ψ⟩改变，稳定子测量结果的变化便反映了这一点。这些错误不影响逻辑态|q_L⟩，因为它们局限于|ψ⟩=|Q⟩|q_L⟩中直接受稳定的|Q⟩部分。然而，当匹配算法出错时，就会发生逻辑错误，此时通常|Q⟩和|q_L⟩都受影响。不过，当p足够小时，这种错误极其罕见；直接受稳定的|Q⟩与匹配算法一起，使逻辑子空间|q_L⟩免于绝大多数错误。

**解读（阅读者补充）:** “不影响逻辑态”应理解为结合正确的恢复/Pauli标架来解释物理态；任意物理Pauli并非在固定物理张量分解下只作用Q。译码失败对应真实错误与所选恢复之差含非平凡逻辑作用。

<details><summary>原版段落与公式截图</summary>

![S0236 原文](assets/source_S0236_1.png)

</details>

<a id="S0237"></a>

**Source:** p.14 S0237 · [原页](original.pdf#page=14)

**Original:** When we build on this platform, we can often ignore the details of this error-accounting apparatus, and instead discuss manipulating the physical qubits without worrying about errors. At this level of abstraction, we are

**中文:** 在这一平台上继续构建时，我们常常可以忽略错误记账装置的细节，转而讨论物理比特的操纵，而不再担心错误。在这一抽象层面，我们——

**解读（阅读者补充）:** 作者将在后文使用已经过译码解释的有效物理操作，避免每次推导逻辑门都重复列出恢复账本。句子续至下页。

<details><summary>原版段落与公式截图</summary>

![S0237 原文](assets/source_S0237_1.png)

</details>

<a id="P15"></a>
## 原PDF第15页


<a id="S0238"></a>

**Source:** p.15 S0238 · [原页](original.pdf#page=15)

**Original:** thus dealing with “software-corrected” physical qubits. In the next few sections, we will be discussing the creation and operation of logical qubits; we will mostly ignore the error accounting for this discussion, to keep things simple, but we will return to this important issue when necessary.

**中文:** （接上页）所处理的是“经软件校正”的物理量子比特。接下来几节将讨论逻辑量子比特的创建与操作；为保持简单，大多暂时忽略错误记账，但必要时会再讨论这一重要问题。

**解读（阅读者补充）:** 抽象掉纠错并不意味着物理噪声消失，而是把它封装为已追踪的Pauli标架与极低的残余逻辑失败率。

<details><summary>原版段落与公式截图</summary>

![S0238 原文](assets/source_S0238_1.png)

</details>

<a id="S0239"></a>

**Source:** p.15 S0239 · [原页](original.pdf#page=15)

**Original:** VIII. CREATING LOGICAL QUBITS

**中文:** VIII. 创建逻辑量子比特

**解读（阅读者补充）:** 引入阵列内部孔洞，从单个跨整片的逻辑比特推广为可局部操纵的多逻辑比特。

<a id="S0240"></a>

<a id="S0241"></a>

<a id="S0242"></a>

<a id="S0243"></a>

<a id="S0244"></a>

**Source:** p.15 S0240, S0241, S0242, S0243, S0244 · [原页](original.pdf#page=15)

**Original:** We have described one way to create the logical operators XˆL and ZˆL, by building array-crossing chains of Xˆ and Zˆ operators. These logical operators commute with all the stabilizers. However, as the chains of operators must cross the entire array, this becomes cumbersome for large arrays, and for arrays with only two X and two Z boundaries, only gives us a single logical qubit no matter how large the array. We can increase the number of logical qubits by creating more varied boundaries in the array; for example, using short alternating X and Z boundaries would allow the creation of multiple logical qubits, increasing the amount of information that can be stored. However, since you cannot deform in any nontrivial manner operators connecting sections of boundary of the same type in different locations as you cannot move sections of boundary of different types past one another, performing logical CNOTs between these boundary qubits is not possible, so this approach has limited utility. A much more powerful approach is to create holes (known as defects in the published literature) inside the boundaries of the array, which can be done by simply turning off one or more of the internal measure-X and measure-Z qubits (“turning off” means that the measure qubit no longer performs the surface code cycle of CNOTs followed by measurement).

**中文:** 前文通过横跨阵列的X̂、Ẑ算符链，介绍了构造逻辑算符X̂_L与Ẑ_L的一种方法。它们与全部稳定子对易。但由于链必须穿过整个阵列，对大阵列会很笨重；若只有两个X边界和两个Z边界，无论阵列多大，都只得到一个逻辑比特。通过创造更多样的边界可以增加逻辑比特数：例如交替使用短X边界和短Z边界，可创建多个逻辑比特，增加可存储的信息。然而，不能让不同类型的边界段相互穿过，因此无法以非平凡方式变形连接不同位置同类边界段的算符；也就无法在这些边界比特间执行逻辑CNOT，所以这种途径用途有限。更有力的方法是在阵列边界内部创造孔洞，文献中称为缺陷；只需关闭一个或多个内部X测量或Z测量比特即可。“关闭”是指这个测量比特不再执行CNOT后接测量的表面码周期。

**解读（阅读者补充）:** 本段的“不可能”针对本文依赖移动/编织边界的实现路径，不宜扩大成所有平面边界编码都无法实现CNOT。孔洞提供可移动的内部边界，使算符局部化并允许编织。

<details><summary>原版段落与公式截图</summary>

![S0240 原文](assets/source_S0240_1.png)

</details>

<a id="S0245"></a>

**Source:** p.15 S0245 · [原页](original.pdf#page=15)

**Original:** In Fig. 9 we show how this can be done, by turning off a single measure-Z qubit and creating a hole, which we call a “Z-cut hole”. Turning off the measure-Z qubit means that we no longer measure its stabilizer, which creates two additional degrees of freedom in the surface code array. We can manipulate these degrees of freedom in a similar fashion to the way we manipulate the array qubit, by defining logical operators XˆL and ZˆL that anticommute. We will call this logical qubit a “single Z-cut qubit”.

**中文:** 图9展示这一做法：关闭一个Z测量比特，形成一个称为“Z切割孔”的孔洞。关闭Z测量比特意味着不再测量它的稳定子，从而在表面码阵列中释放两个额外自由度。可以像操纵阵列比特那样，定义反对易逻辑算符X̂_L、Ẑ_L来操纵它们；我们把这个逻辑比特称为“单Z切割量子比特”。

**解读（阅读者补充）:** 关闭一个独立校验把码空间维数乘2，因而释放一个逻辑比特（纯态两个实参数）。删除Z校验后，原来的Z回路不再被固定为±1，可成为逻辑Z。

<details><summary>原版段落与公式截图</summary>

![S0245 原文](assets/source_S0245_1.png)

</details>

<a id="S0248"></a>
<a id="C012"></a>

**Source:** p.15 S0248 · [原页](original.pdf#page=15)

<a id="F009"></a>

![F009](assets/F009.png)

**Placed near:** S0245; source p.15

**Original:** FIG. 9. (Color online) A single Z-cut qubit. The array boundary is indicated by a solid black line (top), while the other three sides of the array continue outwards indefinitely. Two logical operators, XˆL = Xˆ1Xˆ2Xˆ3 from the array’s outer X boundary to the internal X boundary of the Z-cut hole, and ZˆL = Zˆ3Zˆ4Zˆ5Zˆ6 surrounding the Z-cut hole, are shown. Note that the operator chains for XˆL and ZˆL have one physical data qubit in common (data qubit 3).

**中文:** 图9.（网络版彩图）一个单Z切割量子比特。顶部黑实线表示阵列边界，其他三侧假定无限向外延伸。图中显示两个逻辑算符：X̂_L=X̂₁X̂₂X̂₃，从阵列外部X边界延伸至Z切割孔的内部X边界；Ẑ_L=Ẑ₃Ẑ₄Ẑ₅Ẑ₆，环绕Z切割孔。注意，X̂_L与Ẑ_L算符链有一个共同物理数据比特，即比特3。

**解读（阅读者补充）:** 孔把原本受固定校验约束的回路释放为逻辑算符。链与环交一次，故反对易；到外边界的短链长为3，因此码距仅3。

<details><summary>原版段落与公式截图</summary>

![S0248 原文](assets/source_S0248_1.png)

</details>

<a id="S0246"></a>

<a id="S0247"></a>

<a id="S0249"></a>

**Source:** p.15 S0246, S0247, S0249 · [原页](original.pdf#page=15)

**Original:** We have positioned the Z-cut hole near an X boundary of the array. Turning off the Zˆ stabilizer leaves a small hole surrounded by measure-X qubits, i.e. this creates an internal X boundary. We define the operator XˆL = Xˆ 1Xˆ 2Xˆ 3, which connects the array’s outer X boundary with the internal X boundary of the hole. As can be seen, this logical operator comprises a chain of operators that are paired across each Zˆ stabilizer, so it commutes with all the Zˆ stabilizers in the array, and trivially commutes with the Xˆ stabilizers as well. We also define ZˆL = Zˆ 3Zˆ 4Zˆ 5Zˆ 6, a set of data qubit Zˆ operators that form a loop around the Z-cut hole; the Zˆ operators are paired across each Xˆ stabilizer, commuting with each of these, and trivially with all the Zˆ stabilizers as well. This operator loop is not constrained by a Zˆ stabilizer as it would be without the Z-cut hole, so it can change the quiescent state |ψi in a non-trivial way.

**中文:** 我们把Z切割孔放在阵列一个X边界附近。关闭Ẑ稳定子，留下由X测量比特围绕的小孔，也就是创建一个内部X边界。定义X̂_L=X̂₁X̂₂X̂₃，连接阵列外部X边界与孔洞内部X边界。这一逻辑算符是跨每个Ẑ稳定子成对排列的算符链，因此与阵列全部Ẑ稳定子对易，显然也与X̂稳定子对易。再定义Ẑ_L=Ẑ₃Ẑ₄Ẑ₅Ẑ₆，由绕Z切割孔的一圈数据比特Ẑ构成；这些Ẑ跨每个X̂稳定子成对排列，故与每一个X̂稳定子对易，也显然与所有Ẑ稳定子对易。若没有Z切割孔，这一算符回路会受一个Ẑ稳定子约束；现在约束取消，所以它可以非平凡地改变静止态|ψ⟩。

**解读（阅读者补充）:** Z-cut是按移除的Z校验命名，但产生的是内部X边界。逻辑X为边界到孔的开放链，逻辑Z为绕孔闭环；两者都不改变其余校验综合征。

<details><summary>原版段落与公式截图</summary>

![S0246 原文](assets/source_S0246_1.png)
![S0246 原文](assets/source_S0246_2.png)

</details>

图表说明 F009 已放在首次实质讨论处：[跳到图表](#F009)。

<a id="S0250"></a>

<a id="S0251"></a>

<a id="S0252"></a>

**Source:** p.15 S0250, S0251, S0252 · [原页](original.pdf#page=15)

**Original:** The XˆL chain and the ZˆL loop share one data qubit, number 3 in Fig. 9. These two operators therefore anticommute: XˆLZˆL = (Xˆ 1Xˆ 2Xˆ 3)(Zˆ 3Zˆ 4Zˆ 5Zˆ 6) = Zˆ 4Zˆ 5Zˆ 6(Xˆ 3Zˆ 3)Xˆ 1Xˆ 2 = −Zˆ 4Zˆ 5Zˆ 6(Zˆ 3Xˆ 3)Xˆ 1Xˆ 2 = −ZˆLXˆL. (14)

**中文:** X̂_L链与Ẑ_L环共享一个数据比特，即图9中的3号比特，因此二者反对易：X̂_LẐ_L=(X̂₁X̂₂X̂₃)(Ẑ₃Ẑ₄Ẑ₅Ẑ₆)=Ẑ₄Ẑ₅Ẑ₆(X̂₃Ẑ₃)X̂₁X̂₂=−Ẑ₄Ẑ₅Ẑ₆(Ẑ₃X̂₃)X̂₁X̂₂=−Ẑ_LX̂_L。（14）

**解读（阅读者补充）:** 将所有不同支撑的算符对易交换后，仅余共享比特3处的一次反对易，给出逻辑Pauli的负号。拓扑上的一次交叉对应代数上的一个负号。

<details><summary>原版段落与公式截图</summary>

![S0250 原文](assets/source_S0250_1.png)

</details>

<a id="S0253"></a>

**Source:** p.15 S0253 · [原页](original.pdf#page=15)

**Original:** You can show that Xˆ 2 L = Zˆ2 L = ˆI, and we can define YˆL = ZˆLXˆL. Just as with the 2D array, we have created a set of anti-commuting operators associated with the Z-cut hole that satisfy all the requirements for a logical qubit, so the Z-cut hole is indeed a logical qubit. We note that if the outer perimeter of the array were a single Z boundary, there would be no way to build an appropriate XˆL chain between the Z-cut hole and the array boundary; furthermore, the product of all the Zˆ stabilizers in the array would fix the value of ZˆL, so creating a Z-cut hole in a Z-boundary array would not create any additional degrees of freedom: At least one X boundary is necessary to create a single Z-cut qubit. Note the distance d of this qubit is d = 3, limited by the length of the XˆL chain; it could be increased to d = 4 by moving the hole one stabilizer cell further away from the array boundary, but d cannot be increased above 4 without creating a larger qubit hole (see Section XII). A single Z-cut qubit is called a smooth defect or a dual defect in the published literature.

**中文:** 可以证明X̂_L²=Ẑ_L²=Î，并定义Ŷ_L=Ẑ_LX̂_L。正如二维阵列例子，我们得到一组与Z切割孔相关、满足逻辑比特全部要求的反对易算符，因此这个Z切割孔确实是逻辑比特。注意，若阵列外周全为Z边界，就无法在Z切割孔与外边界之间构造适当的X̂_L链；而且全部Ẑ稳定子的乘积会固定Ẑ_L的值。因此，在全Z边界阵列中创建一个Z切割孔不会增加自由度；至少需要一个X边界，才能形成单Z切割比特。这个比特的码距d=3，受X̂_L链长限制；将孔移离边界一个稳定子单元，可把d增至4，但若不扩大孔，就无法超过4，见第XII节。文献把单Z切割比特称为光滑缺陷或对偶缺陷。

**解读（阅读者补充）:** 最小逻辑权重取min(到可吸收边界的链长,孔周环长)。单单元孔周长4，即使远离边界，码距也受4限制。全同类外边界的全局校验依赖使“删一个校验就增一个逻辑比特”需额外检查独立性。

<details><summary>原版段落与公式截图</summary>

![S0253 原文](assets/source_S0253_1.png)

</details>

<a id="P16"></a>
## 原PDF第16页


<a id="S0254"></a>

**Source:** p.16 S0254 · [原页](original.pdf#page=16)

**Original:** An analogous single X-cut qubit can be formed by turning off a measure-X qubit in an array that has at least one Z boundary; a ZˆL operator is then a chain of Zˆ operators from the array Z boundary to the internal Z boundary created by turning off the measure-X qubit, and an XˆL operator is a loop of Xˆ bit-flips surrounding the X-cut hole. You can show that these logical operators satisfy the requisite anti-commutation relations. A single X-cut qubit is called a rough defect or a primal defect in the published literature.

**中文:** 类似地，在至少具有一个Z边界的阵列中，关闭一个X测量比特可形成单X切割量子比特。Ẑ_L是从阵列Z边界到因关闭X测量比特而产生的内部Z边界的一条Ẑ链；X̂_L则是环绕X切割孔的X̂比特翻转回路。可以证明这些算符满足所需反对易关系。文献把单X切割比特称为粗糙缺陷或原始缺陷。

**解读（阅读者补充）:** 将X与Z完全互换可得到对偶构造：删除X校验，释放X环，并用Z链连接外部Z边界。术语primal/dual对应这两种缺陷类型。

<details><summary>原版段落与公式截图</summary>

![S0254 原文](assets/source_S0254_1.png)

</details>

<a id="S0255"></a>

<a id="S0256"></a>

**Source:** p.16 S0255, S0256 · [原页](original.pdf#page=16)

**Original:** This concept can be made even more useful by making qubits that do not rely on operator chains that reach one of the array boundaries, simplifying their logical manipulation and greatly increasing the number of qubits that can be stored and manipulated simultaneously. An example of a “double Z-cut qubit,” achieved by turning off two measure-Z qubits in the array, is shown in Fig. 10. Making these two Z-cut holes adds four additional degrees of freedom to the array. We can manipulate each Z-cut hole separately by defining XˆL1 and ZˆL1 for the upper Z-cut hole, and XˆL2 and ZˆL2 for the lower Z-cut hole, in a way completely analogous to the single Z-cut qubit. These four linearly independent operators manipulate all four degrees of freedom, with each logical operator pair (XˆLj ,ZˆLj ) commuting with the other pair but anti-commuting with each other.

**中文:** 如果构造不依赖延伸至阵列边界算符链的量子比特，这一思想会更有用：逻辑操纵更简单，也大幅增加可同时存储和操纵的比特数。图10展示一个“双Z切割量子比特”，通过关闭阵列中两个Z测量比特得到。两个Z切割孔为阵列增加四个自由度。可分别操纵各孔：如同单孔情形，为上孔定义X̂_L1、Ẑ_L1，为下孔定义X̂_L2、Ẑ_L2。这四个线性独立算符操纵全部四个自由度；每对逻辑算符(X̂_Lj,Ẑ_Lj)与另一对对易，而同一对内部反对易。

**解读（阅读者补充）:** 两个独立孔最初释放两个逻辑比特。本文为避免非局域边界链，将选择其中一个局部可访问的逻辑子系统，把另一自由度固定或不作运算使用。

<details><summary>原版段落与公式截图</summary>

![S0255 原文](assets/source_S0255_1.png)

</details>

<a id="S0260"></a>
<a id="C013"></a>

**Source:** p.16 S0260 · [原页](original.pdf#page=16)

<a id="F010"></a>

![F010](assets/F010.png)

**Placed near:** S0255; source p.16

**Original:** FIG. 10. (Color online) A double Z-cut qubit, formed by turning off two measure-Z qubits. For each Z-cut hole we can define the logical operators XˆL1 and ZˆL1, XˆL2 and ZˆL2, where XˆL1 and XˆL2 reach from the array X boundary on the right to the internal X boundary of each Z-cut hole, and ZˆL1 and ZˆL2 are loops surrounding each Z-cut hole. We can replace XˆL1 (dashed blue line) by the product XˆL1XˆL2, which performs an XˆL bit flip of both qubit holes, and along with XˆL2 provides equivalent functionality to the two separate Xˆ operators. However, the product XˆL1XˆL2 can be multiplied by all the outlined Xˆ stabilizers, which at most give a sign change to the operator, to yield the equivalent operator XˆL (solid blue line) that links the two qubit holes.

**中文:** 图10.（网络版彩图）通过关闭两个Z测量比特形成的双Z切割量子比特。对每个孔可定义X̂_L1、Ẑ_L1及X̂_L2、Ẑ_L2：X̂_L1、X̂_L2从右侧阵列X边界伸向各孔的内部X边界；Ẑ_L1、Ẑ_L2是绕各孔的回路。可把X̂_L1（蓝虚线）替换为乘积X̂_L1X̂_L2，同时对两孔执行X̂_L比特翻转，并与X̂_L2一起提供与两个独立X̂相同的功能。然而，可将X̂_L1X̂_L2乘以全部黑框X̂稳定子；这些稳定子至多使算符变号，得到连接两孔的等价X̂_L（蓝实线）。

**解读（阅读者补充）:** 比较蓝虚线的边界链与蓝实线的孔间链；黑框区域提供实现变形的稳定子乘积。孔间链取代长边界链，是逻辑比特可扩展布局的关键。

<details><summary>原版段落与公式截图</summary>

![S0260 原文](assets/source_S0260_1.png)

</details>

<a id="S0257"></a>

**Source:** p.16 S0257 · [原页](original.pdf#page=16)

**Original:** We can manipulate the two qubit holes in a correlated fashion by replacing XˆL1 by the product XˆL1XˆL2; this operator product anti-commutes with both ZˆL1 and ZˆL2, and together with XˆL2 provides the same functionality as XˆL1 and XˆL2 (note that we can recover XˆL1 by multiplying the operator product by XˆL2, using Xˆ 2 L2 = ˆIL). Now, we can define a new XˆL operator linking the two qubit holes, shown in Fig. 10; this operator is the product of three data qubit Xˆ operators, and links the internal Xˆ boundary of the upper qubit to the internal Xˆ boundary of the lower qubit. If you examine the figure, you will see that the product XˆLXˆL1XˆL2 is equal to the product of all the stabilizers enclosed by these operators (these stabilizers have black outlines in Fig. 10). Hence, if we multiply XˆL1XˆL2 by all these stabilizers, we generate XˆL, so in fact XˆL is equivalent to XˆL1XˆL2 to within ±1 (the sign is equal to the product of all the enclosed stabilizers). Hence we can replace XˆL1XˆL2 by XˆL.

**中文:** 可将X̂_L1替换为乘积X̂_L1X̂_L2，以相关方式操纵两个孔。该乘积与Ẑ_L1、Ẑ_L2都反对易，并与X̂_L2一起提供与X̂_L1、X̂_L2相同的功能；因为再乘X̂_L2，利用X̂_L2²=Î_L即可恢复X̂_L1。现在定义图10所示、连接两个孔的新X̂_L：它是三个数据比特X̂的乘积，连接上孔和下孔的内部X边界。仔细看图可见，X̂_LX̂_L1X̂_L2等于这些算符围住的全部稳定子的乘积；这些稳定子在图10中用黑框标出。因此，把X̂_L1X̂_L2乘以全部这些稳定子就得到X̂_L。换言之，X̂_L与X̂_L1X̂_L2等价，只差±1，符号是所有被围稳定子本征值的乘积。因此，可以用X̂_L取代X̂_L1X̂_L2。

**解读（阅读者补充）:** 这是用稳定子把两条伸向外边界的长链合并变形为孔间短链。共同的长程部分因X²=I抵消；局部绕路的差异由围住区域的校验乘积消去，符号可经典追踪。

<details><summary>原版段落与公式截图</summary>

![S0257 原文](assets/source_S0257_1.png)

</details>

<a id="S0258"></a>

**Source:** p.16 S0258 · [原页](original.pdf#page=16)

**Original:** We now have the operator set {XˆL, XˆL2,ZˆL1,ZˆL2}, where the logical Xˆ operators commute with one another, as do the logical Zˆ operators, but XˆL anti-commutes with both ZˆL1 and ZˆL2, as these each have one data qubit in common; XˆL2 only anti-commutes with ZˆL2.

**中文:** 于是得到算符集合{X̂_L,X̂_L2,Ẑ_L1,Ẑ_L2}。两个逻辑X̂彼此对易，两个逻辑Ẑ也彼此对易；但X̂_L与Ẑ_L1及Ẑ_L2均反对易，因为分别共享一个数据比特，而X̂_L2只与Ẑ_L2反对易。

**解读（阅读者补充）:** 新生成元集合保留原两比特算符代数，但X_L并非只翻上孔，而是翻两孔。若选Z_L2作为工作逻辑Z，需要另选合适的互补生成元描述剩余的闲置自由度。

<details><summary>原版段落与公式截图</summary>

![S0258 原文](assets/source_S0258_1.png)

</details>

<a id="S0259"></a>

<a id="S0261"></a>

**Source:** p.16 S0259, S0261 · [原页](original.pdf#page=16)

**Original:** We are only interested in manipulating two of the four degrees of freedom in this double qubit, as using all four degrees of freedom necessitates using operators that connect to potentially distant boundaries. This is not consistent with a 2-D layout of logical qubits as all of those long-range operators will tangle around one another when attempting to perform gates. It is necessary to make each logical qubit local, which means its opera-Z tors must be local, to be able to perform logical gates in parallel. Consequently, we choose to use XˆL along with either ZˆL1 or ZˆL2. If we choose to use ZˆL2 ≡ ZˆL, and use this pair to define YˆL = ZˆLXˆL, we have a complete set {XˆL,ZˆL, YˆL} of logical qubit operators for this double Z-cut qubit. By restricting ourselves to this set of logical operators, we are changing the two qubit holes in a correlated fashion, so that effectively we are manipulating a single two-level logical qubit; we will write the state of this composite logical qubit in the usual way, as e.g. α|gLi + β|eLi. Note that in more advanced work [46], more general defect and logical operator configurations are permitted.

**中文:** 我们只关心操纵这个双孔量子比特四个自由度中的两个；若使用全部四个，就必须使用连接到可能很远的边界的算符。那与逻辑比特的二维布局不相容，因为尝试执行门时，这些长程算符会相互缠绕。为了并行执行逻辑门，每个逻辑比特及其算符必须局域化。因此，选择X̂_L，并搭配Ẑ_L1或Ẑ_L2中的一个。若取Ẑ_L2≡Ẑ_L，用此对定义Ŷ_L=Ẑ_LX̂_L，就得到双Z切割比特的完整逻辑算符集{X̂_L,Ẑ_L,Ŷ_L}。限制使用这组算符，就是以相关方式改变两个孔，等效于操纵单个两能级逻辑比特；其复合逻辑态仍按通常方式写成，例如α|g_L⟩+β|e_L⟩。更深入的研究[46]允许更一般的缺陷和逻辑算符配置。

**解读（阅读者补充）:** “局域”指相对于整个芯片，算符支撑位于这一对孔邻域。限制操作代数不等于凭空消除另一逻辑自由度，需在初始化/编码选择中妥善固定或作为不参与计算的子系统；工作逻辑比特由孔对共同承载。S0259末尾孤立Z属于图中文字。

<details><summary>原版段落与公式截图</summary>

![S0259 原文](assets/source_S0259_1.png)
![S0259 原文](assets/source_S0259_2.png)

</details>

图表说明 F010 已放在首次实质讨论处：[跳到图表](#F010)。

<a id="S0262"></a>

**Source:** p.16 S0262 · [原页](original.pdf#page=16)

**Original:** We can create a double X-cut qubit in a similar way to the double Z-cut qubit, by turning off two measure-X qubits. Both the double Z-cut and double X-cut qubit types are shown in Fig. 11. The logical operators for the double X-cut qubit are defined in an analogous fashion to the double Z-cut qubit: The ZˆL operator is a chain linking the two X-cut holes, and we choose either XˆL = XˆL1 or XˆL = XˆL2, the operator loops that surround one or the other of the X-cut holes. It is easy to show that these logical operators satisfy the necessary anticommutation relations.

**中文:** 类似双Z切割比特，关闭两个X测量比特可创建双X切割比特。两类双孔比特都见图11。双X切割比特的逻辑算符按对偶方式定义：Ẑ_L是一条连接两个X切割孔的链；X̂_L则从环绕其中一个孔的回路中任选一个，即X̂_L=X̂_L1或X̂_L2。容易证明，它们满足必需的反对易关系。

**解读（阅读者补充）:** Z-cut的“X链、Z环”与X-cut的“Z链、X环”互换。任选一个孔的环需与相应编码子系统约定一致，两个环并非在未指定剩余自由度时作为全空间算符恒等。

<details><summary>原版段落与公式截图</summary>

![S0262 原文](assets/source_S0262_1.png)

</details>

<a id="S0264"></a>
<a id="C014"></a>

**Source:** p.17 S0264 · [原页](original.pdf#page=17)

<a id="F011"></a>

![F011](assets/F011.png)

**Placed near:** S0262; source p.17

**Original:** FIG. 11. (Color online) (a) A double Z-cut and (b) a double X-cut qubit, formed in a large array by turning off two measure-Z and two measure-X qubits, respectively; the array is assumed to extend outwards indefinitely. For the double Z-cut qubit the logical operators comprise an XˆL = Xˆ1Xˆ2Xˆ3 chain that links one Z-cut hole’s internal X boundary to the other, and a ZˆL = Zˆ3Zˆ4Zˆ5Zˆ6 loop that encloses the lower Zcut hole. For the X-cut qubit we have the ZˆL = Zˆ1Zˆ2Zˆ3 chain that links the two internal X-cut holes’ Z boundaries and the XˆL = Xˆ3Xˆ4Xˆ5Xˆ6 loop that encloses the lower X-cut hole. The XˆL and ZˆL operator chains share one data qubit, data qubit 3 for both examples, so the operators anti-commute. Note that the loop operators (ZˆL for the Z-cut qubit and XˆL for the X-cut qubit) can surround either of the two holes in the qubit, as discussed in the text.

**中文:** 图11.（网络版彩图）（a）双Z切割和（b）双X切割量子比特，分别通过在大阵列中关闭两个Z测量比特、两个X测量比特形成；假定阵列向外无限延伸。双Z切割比特的逻辑算符为连接两个Z切割孔内部X边界的链X̂_L=X̂₁X̂₂X̂₃，以及环绕下孔的回路Ẑ_L=Ẑ₃Ẑ₄Ẑ₅Ẑ₆。X切割比特则有连接两孔内部Z边界的链Ẑ_L=Ẑ₁Ẑ₂Ẑ₃，以及环绕下孔的回路X̂_L=X̂₃X̂₄X̂₅X̂₆。两个例子中，X̂_L与Ẑ_L链均共享一个数据比特，即3号比特，故反对易。注意，环算符——Z切割比特的Ẑ_L、X切割比特的X̂_L——都可环绕该逻辑比特两个孔中的任一个，如正文所述。

**解读（阅读者补充）:** 把a、b并排比较能看出X/Z对偶关系。当前孔间链权重3、孔环权重4，故两类示例的码距都是min(3,4)=3。

<details><summary>原版段落与公式截图</summary>

![S0264 原文](assets/source_S0264_1.png)

</details>

<a id="S0263"></a>

**Source:** p.16 S0263 · [原页](original.pdf#page=16)

**Original:** Double Z-cut (double X-cut) qubits are called smooth (rough) qubits or dual (primal) qubits in the literature. As we will almost exclusively discuss double-cut qubits

**中文:** 双Z切割（双X切割）量子比特，在文献中称为光滑（粗糙）量子比特，或对偶（原始）量子比特。从现在起，我们几乎只讨论双孔量子比特，——

**解读（阅读者补充）:** 下一页续明简写规则。阅读后文的“Z-cut qubit”应默认指一对孔共同构成的工作逻辑比特。

<details><summary>原版段落与公式截图</summary>

![S0263 原文](assets/source_S0263_1.png)

</details>

<a id="P17"></a>
## 原PDF第17页


图表说明 F011 已放在首次实质讨论处：[跳到图表](#F011)。

<a id="S0265"></a>

**Source:** p.17 S0265 · [原页](original.pdf#page=17)

**Original:** from this point forward, we will simply call these Z-cut and X-cut qubits.

**中文:** （接上页）所以简称它们为Z切割和X切割量子比特。

**解读（阅读者补充）:** 此后省去“双”字，不能误以为每个逻辑比特只由一个孔编码。

<details><summary>原版段落与公式截图</summary>

![S0265 原文](assets/source_S0265_1.png)

</details>

<a id="S0266"></a>

<a id="S0267"></a>

**Source:** p.17 S0266, S0267 · [原页](original.pdf#page=17)

**Original:** The two different types of logical qubits, Z-cut and Xcut, are needed to perform the topological braid transformation that provides the logical CNOT operation in the surface code: Only braids between mixed qubit types give the needed functionality. However, as we discuss below, a topological CNOT can be performed between two Z-cut qubits, by using an X-cut qubit as an intermediary; similarly, a CNOT between two X-cut qubits can be performed using a Z-cut as an intermediary. An arbitrary quantum computation can therefore be completed using mostly one flavor of logical qubit, with the other qubit type only making appearances in a supporting role.

**中文:** 表面码中，实现逻辑CNOT的拓扑编织变换需要Z切割、X切割两种不同逻辑比特：只有不同类型之间的编织才产生所需功能。不过，后文将讨论，可用一个X切割比特作中介，在两个Z切割比特间实现拓扑CNOT；类似地，可用一个Z切割比特作中介，在两个X切割比特间执行CNOT。因此，任意量子计算都可主要使用一种逻辑比特类型，另一类只起辅助作用。

**解读（阅读者补充）:** 同类孔洞直接编织不产生本文所需的受控Pauli传播；异类编织的链与环相互穿绕实现CNOT。辅助异类比特使同类数据寄存器之间仍可通用互连。

<details><summary>原版段落与公式截图</summary>

![S0266 原文](assets/source_S0266_1.png)

</details>

<a id="S0268"></a>

<a id="S0269"></a>

<a id="S0270"></a>

**Source:** p.17 S0268, S0269, S0270 · [原页](original.pdf#page=17)

**Original:** The logical qubits we have introduced are “small” in that we only turn off a single measure qubit (removing a single stabilizer) in each of the two holes. For the Z-cut qubit shown in Fig. 11, the ZˆL loop consists of four data qubit Zˆ operators, and the XˆL operator chain linking the two qubit holes has three data qubit Xˆ operators. Hence the distance for this qubit is only d = 3, meaning these logical qubits are relatively fault-intolerant. Moving the two holes further apart would increase the distance to d = 4, limited by the length of the ZˆL loop. In Section XII we describe how to create and initialize larger distance d logical qubits, which as discussed in Sect. VII are significantly more fault-tolerant.

**中文:** 这里引入的是“小”逻辑量子比特：两个孔各只关闭一个测量比特，移除一个稳定子。图11的Z切割比特，其Ẑ_L环含四个数据比特Ẑ，连接两孔的X̂_L链含三个数据比特X̂。因此码距仅d=3，容错性较低。把两孔分开更远可把码距增至4，但随后受Ẑ_L环长限制。第XII节将说明如何创建和初始化更大码距d的逻辑比特；如第VII节所述，它们的容错性显著更高。

**解读（阅读者补充）:** 增加孔间距只加长链，不加长环；要把d提升到4以上必须同时扩大孔周长并保持足够间距。孔洞尺寸与间距都是资源估算的必要参数。

<details><summary>原版段落与公式截图</summary>

![S0268 原文](assets/source_S0268_1.png)
![S0268 原文](assets/source_S0268_2.png)

</details>

<a id="S0271"></a>

**Source:** p.17 S0271 · [原页](original.pdf#page=17)

**Original:** IX. SOFTWARE-IMPLEMENTED ZˆL AND XˆL

**中文:** IX. 用软件实现Ẑ_L与X̂_L

**解读（阅读者补充）:** 逻辑Pauli不必以物理门执行，而可在经典标架中追踪至测量。

<a id="S0272"></a>

<a id="S0273"></a>

<a id="S0274"></a>

**Source:** p.17 S0272, S0273, S0274 · [原页](original.pdf#page=17)

**Original:** We now must inform the reader of a curious aspect of the surface code: The logical operators XˆL and ZˆL that we have spent so much time discussing are not actually implemented in the surface code hardware! These operations are handled entirely by the classical control software, as we shall describe in a moment. These logical gates could be implemented by performing physical bit-flip and phase-flip operations on the data qubits, as the surface code is fairly tolerant to errors in these types of single-qubit gates; however, a hardware-based solution will always have a higher error rate than one implemented in the control software. Instead, whenever a particular quantum algorithm calls for an XˆL or ZˆL operator, the operator is commuted through each subsequent logical operation in the algorithm until a second identical operation is called for, in which case the two cancel (since Xˆ 2 L = Zˆ2 L = ˆIL), or until a measurement of the logical qubit is performed, in which case the operator is applied to the measurement outcome (hence an XˆL would be applied by reversing the sign of a ZˆL measurement, while it would have no effect on an XˆL measurement, and similarly for a ZˆL operator combined with an XˆL or a ZˆL measurement, respectively).

**中文:** 现在必须告诉读者表面码一个颇特别的方面：花了这么多篇幅讨论的逻辑算符X̂_L和Ẑ_L，实际上并不在表面码硬件中执行！这些操作完全由经典控制软件处理，下面就会说明。也可通过实际对数据比特进行比特翻转、相位翻转来执行这些逻辑门，因为表面码对这类单比特门错误相当宽容；但硬件方案的错误率总会高于控制软件方案。因此，当量子算法要求X̂_L或Ẑ_L时，就把该算符依次交换通过后续每一个逻辑操作，直到再次要求相同操作，此时因X̂_L²=Ẑ_L²=Î_L而相互抵消；或直到测量逻辑比特，此时将算符的作用施加于测量结果。例如，X̂_L通过反转Ẑ_L测量的结果符号来实现，而不影响X̂_L测量；类似地，Ẑ_L会反转X̂_L测量结果，而不影响Ẑ_L测量。

**解读（阅读者补充）:** 在Clifford门下共轭传播，Pauli仍是Pauli（或多比特Pauli乘积），因此可用少量经典比特记录。非Clifford门的传播需要额外处理，不能简单假定始终只改末尾符号；第XVI节会讨论。

<details><summary>原版段落与公式截图</summary>

![S0272 原文](assets/source_S0272_1.png)

</details>

<a id="S0275"></a>

<a id="S0276"></a>

**Source:** p.17 S0275, S0276 · [原页](original.pdf#page=17)

**Original:** We demonstrate the concept with an example, accompanied by the warning that this example uses a number of results that we have not introduced; the reader may want to return to this example after reading the discussion of the Heisenberg representation of the CNOT in Sect. XIV C. We represent the two-qubit CNOT operation with the two-qubit operator CˆL, which transforms two-qubit operators such as ˆIL⊗ZˆL according to the rules described there (so e.g. CˆL( ˆIL ⊗ ZˆL) = (ZˆL ⊗ ZˆL)CˆL).

**中文:** 我们用一个例子说明这一概念，但要提醒读者：例子用到若干尚未介绍的结果；读完第XIV C节关于CNOT的Heisenberg表象后，可以再回来看。用双比特算符Ĉ_L表示CNOT，它按该节规则变换Î_L⊗Ẑ_L等双比特算符，例如Ĉ_L(Î_L⊗Ẑ_L)=(Ẑ_L⊗Ẑ_L)Ĉ_L。

**解读（阅读者补充）:** 这里ĈP=P′Ĉ等价于P′=ĈPĈ†。张量积第一因子为控制、第二因子为目标；目标Z在CNOT下向控制传播，控制X向目标传播。

<details><summary>原版段落与公式截图</summary>

![S0275 原文](assets/source_S0275_1.png)

</details>

<a id="S0277"></a>

**Source:** p.17 S0277 · [原页](original.pdf#page=17)

**Original:** Consider the circuit fragment shown in Fig. 12a, in which a ZˆL operator on logical qubit 1 and the identity ˆIL operator on qubit 2 is followed by a logical Hadamard on qubit 1, a logical CNOT in which qubit 1 is the control and qubit 2 the target, and a second logical Hadamard on qubit 1, with the circuit terminated by XˆL measurements of both logical qubits.

**中文:** 考虑图12a的线路片段：先对逻辑比特1施加Ẑ_L，对比特2施加单位算符Î_L；然后对比特1作逻辑Hadamard，接着作以1为控制、2为目标的逻辑CNOT，再对1作第二个逻辑Hadamard，最后对两个逻辑比特都作X̂_L测量。

**解读（阅读者补充）:** 待追踪的初始Pauli是Z₁I₂；中间H₁、CNOT₁→₂、H₁构成传播序列。为了核对末端改号，必须同时跟踪两个比特上的Pauli。

<details><summary>原版段落与公式截图</summary>

![S0277 原文](assets/source_S0277_1.png)

</details>

<a id="S0279"></a>
<a id="C015"></a>

**Source:** p.18 S0279 · [原页](original.pdf#page=18)

<a id="F012"></a>

![F012](assets/F012.png)

**Placed near:** S0277; source p.18

**Original:** FIG. 12. (Color online) Example of how ZˆL and XˆL operators are handled in the control software. Here we commute a ZˆL logical operator (colored blue (light)) on one qubit with an identity IˆL (colored blue (light)) on a second qubit through a sequence of logical operations (colored black), here including two Hadamards and a CNOT, ending with a measurement of each qubit. (a) We start with ZˆL operating on qubit 1 with the IˆL identity on qubit 2. (b) The two operations are commuted one step to the right, with ZˆL transformed by the Hadamard to an XˆL. (c) The two operations are commuted through the CNOT, with XˆL on qubit 1 remaining unchanged while IˆL on the second qubit transforms to XˆL. (d) XˆL on qubit 1 is transformed by the second Hadamard to ZˆL, and finally (e) the ZˆL on qubit 1 changes the sign of the Xˆ measurement from MX = ±1 to −MX = ∓1, while the XˆL on qubit 2 does nothing to that qubit’s Xˆ measurement.

**中文:** 图12.（网络版彩图）控制软件处理Ẑ_L、X̂_L算符的例子。把一个比特上的Ẑ_L及另一比特上的单位算符Î_L（均为蓝色、浅色），交换通过一系列黑色逻辑操作：两个Hadamard和一个CNOT，最后分别测量两比特。（a）起始为比特1上的Ẑ_L及比特2上的Î_L。（b）将两操作向右移一步，Hadamard把Ẑ_L变为X̂_L。（c）再通过CNOT，比特1上的X̂_L不变，比特2上的Î_L变为X̂_L。（d）第二个Hadamard把比特1的X̂_L变为Ẑ_L；最后（e），比特1的Ẑ_L把X̂测量结果从M_X=±1改为−M_X=∓1，而比特2上的X̂_L不影响其X̂测量。

**解读（阅读者补充）:** 图中的蓝色门是软件记录在代数上向右传播，并非逐个真的施加。按a到e检查ZI→XI→XX→ZX，最终只翻转第一比特的X读数。

<details><summary>原版段落与公式截图</summary>

![S0279 原文](assets/source_S0279_1.png)

</details>

<a id="S0278"></a>

**Source:** p.17 S0278 · [原页](original.pdf#page=17)

**Original:** Rather than actually applying the ZˆL operator to qubit 1, the ZˆL operator is instead commuted through the Hadamard, which transforms ZˆL to XˆL (using HˆLZˆL = XˆLHˆL; see e.g. [2]). This is shown in Fig. 12b. The XˆL on qubit 1 and ˆIL on qubit 2 are then commuted through the CNOT, using CˆL(XˆL ⊗ ˆIL) = (XˆL ⊗ XˆL)CˆL, leaving XˆL on qubit 1 and XˆL on qubit 2 after the CNOT, as shown in Fig. 12c. Commuting the first qubit XˆL through the second Hadamard, this becomes ZˆL on qubit 1 with XˆL on qubit 2 (Fig. 12d). We have now reached the terminal measurements at the end of the circuit. At this

**中文:** 我们不实际对比特1施加Ẑ_L，而把它交换通过Hadamard；利用Ĥ_LẐ_L=X̂_LĤ_L（例如见文献[2]），Ẑ_L变为X̂_L，如图12b。随后把比特1上的X̂_L和比特2上的Î_L交换通过CNOT，使用Ĉ_L(X̂_L⊗Î_L)=(X̂_L⊗X̂_L)Ĉ_L，得到CNOT之后两个比特各有X̂_L，如图12c。再把第一比特的X̂_L交换通过第二个Hadamard，便成为比特1上的Ẑ_L与比特2上的X̂_L，如图12d。至此到达线路末端的测量，此时——

**解读（阅读者补充）:** 标架演化为ZI→XI→XX→ZX。最后Z₁与X₁测量反对易，所以第一结果改号；X₂与X₂测量对易，第二结果不变。这些推算只涉及算符代数，无需额外量子门。

<details><summary>原版段落与公式截图</summary>

![S0278 原文](assets/source_S0278_1.png)

</details>

<a id="P18"></a>
## 原PDF第18页


图表说明 F012 已放在首次实质讨论处：[跳到图表](#F012)。

<a id="S0280"></a>

**Source:** p.18 S0280 · [原页](original.pdf#page=18)

**Original:** point the measurements are carried out, and the classical control software, which has calculated the commutations we have stepped through, corrects the measurements as needed using the pending operations: The XˆL measurement of qubit 1, MX = ±1, has its sign reversed by the pending ZˆL on that qubit to −MX = ∓1, while the XˆL measurement of qubit 2 is unaffected by its pending XˆL. The roles of the ZˆL and XˆL operators are ended by these logical measurements.

**中文:** （接上页）进行测量。经典控制软件已算出上述交换关系，随后根据待执行算符按需校正测量：比特1的X̂_L测量M_X=±1，因为其待处理Ẑ_L而改号为−M_X=∓1；比特2的X̂_L测量不受待处理X̂_L影响。这些逻辑测量结束了Ẑ_L与X̂_L算符的作用。

**解读（阅读者补充）:** 测量把相关量子信息转成经典结果，标架可在这一输出处结算。比特2仍带X标架但在X基读出不可见，因此不必施加物理纠正。

<details><summary>原版段落与公式截图</summary>

![S0280 原文](assets/source_S0280_1.png)

</details>

<a id="S0281"></a>

<a id="S0282"></a>

<a id="S0283"></a>

**Source:** p.18 S0281, S0282, S0283 · [原页](original.pdf#page=18)

**Original:** In general, single qubit XˆL and ZˆL operators can be commuted through the various one- and two-qubit operations in any topological quantum circuit, without actually performing these logical operations, until they either cancel with another identical single-qubit operator or are used to correct a measurement as described above.16 We have shown how this works for a simple circuit involving Hadamards and a logical CNOT. We discuss how this is done for the SˆL phase gate and the TˆL gate in Sect. XVI.

**中文:** 一般而言，在任何拓扑量子线路中，单比特X̂_L、Ẑ_L都可以交换通过各类单比特和双比特操作，而无需实际执行这些逻辑操作，直到与另一个相同单比特算符相互抵消，或如上用于修正测量。¹⁶ 我们已用含Hadamard和逻辑CNOT的简单线路示范这一过程；第XVI节会讨论如何对Ŝ_L相位门和T̂_L门这样处理。

**解读（阅读者补充）:** 一般传播应包含非Clifford条件下的额外校正或基选择，不能把本例的纯Pauli闭包无条件推广到T门。脚注16明确区分Clifford与非Clifford门。

<details><summary>原版段落与公式截图</summary>

![S0281 原文](assets/source_S0281_1.png)
![S0281 原文](assets/source_S0281_2.png)

</details>

<a id="S0284"></a>

**Source:** p.18 S0284 · [原页](original.pdf#page=18)

**Original:** X. LOGICAL QUBIT INITIALIZATION AND MEASUREMENT

**中文:** X. 逻辑量子比特的初始化与测量

**解读（阅读者补充）:** 仅追踪Pauli门仍不足以运行算法，必须准备已知逻辑态并提取逻辑测量结果。

<a id="S0285"></a>

**Source:** p.18 S0285 · [原页](original.pdf#page=18)

**Original:** While we do not actually perform XˆL or ZˆL operations on the logical qubits, we do have to initialize and measure the qubits. In this section we described two methods to initialize logical qubits and two methods to measure the logical state.

**中文:** 虽然并不实际对逻辑比特执行X̂_L或Ẑ_L操作，但确实需要初始化和测量它们。本节介绍两种初始化方法，以及两种测量逻辑态的方法。

**解读（阅读者补充）:** 初始化是选择码空间中的逻辑态；测量是读出逻辑算符，而不只是读取单个稳定子综合征。两者需与缺陷类型匹配。

<details><summary>原版段落与公式截图</summary>

![S0285 原文](assets/source_S0285_1.png)

</details>

<a id="S0286"></a>

**Source:** p.18 S0286 · [原页](original.pdf#page=18)

**Original:** A. Initialization.

**中文:** A. 初始化

**解读（阅读者补充）:** 区分“容易”的孔环本征基初始化与“困难”的孔间链本征基初始化。

<a id="S0287"></a>

<a id="S0288"></a>

**Source:** p.18 S0287, S0288 · [原页](original.pdf#page=18)

**Original:** There are two ways to initialize a logical qubit state, which we will call “easy” and “difficult”. The easy way is to initialize the qubit in an eigenstate of the qubit cut; for an X-cut qubit, easy initialization is in the |+Li or |−Li eigenstates of XˆL, while for a Z-cut qubit, easy initialization is in the |gLi or |eLi eigenstates. The process is illustrated for an X-cut qubit in Fig. 13, starting with a 2D array with no cuts, and stepping immediately to one with a double-X cut qubit, achieved by turning off two measure-X qubits to create two X-cut holes. We know the measurement outcomes of these two measure-X qubits just prior turning them off; if we define XˆL as the loop surrounding the upper qubit hole, the initial state of the qubit corresponds to the measurement outcome of the upper measure-X qubit just before it is turned off, i.e. |+Li if Xabcd = +1 and |−Li if Xabcd = −1. If the initial state is not the desired one, we can apply a ZˆL phase-flip to that logical qubit; as discussed above, this phase-flip would be applied “in software”, meaning it would not actually be applied, but would instead be commuted through the quantum circuit until it is canceled by a second operator or the logical qubit is measured.

**中文:** 初始化逻辑量子比特有两种方法，称为“容易”和“困难”。容易的方法是把比特初始化到其切割类型对应的本征态：X切割比特容易初始化为X̂_L本征态|+_L⟩或|−_L⟩；Z切割比特容易初始化为|g_L⟩或|e_L⟩。图13以X切割比特说明：从无切割的二维阵列开始，立即转为双X切割比特，只需关闭两个X测量比特形成两个孔。我们知道关闭前这两个X测量比特的测量结果；若将环绕上孔的回路定义为X̂_L，则逻辑比特初态由上方X测量比特关闭前的结果决定：X_abcd=+1对应|+_L⟩，X_abcd=−1对应|−_L⟩。若不是所需初态，可对逻辑比特施加Ẑ_L相位翻转；如上所述，这在软件中完成，不实际施加，而是把该操作交换通过量子线路，直到被第二个算符抵消或逻辑比特被测量。

**解读（阅读者补充）:** 关闭校验前，未来的逻辑环恰是一个已测稳定子，因此本征值已知；关闭后同一个算符释放为逻辑Pauli，已知符号自然成为逻辑初始化结果。若符号不合要求，以反对易逻辑Pauli更新标架即可。

<details><summary>原版段落与公式截图</summary>

![S0287 原文](assets/source_S0287_1.png)

</details>

<a id="S0291"></a>
<a id="C016"></a>

**Source:** p.19 S0291 · [原页](original.pdf#page=19)

<a id="F013"></a>

![F013](assets/F013.png)

**Placed near:** S0287; source p.19

**Original:** FIG. 13. (Color online) Easy initialization of an X-cut logical qubit. Using the logical qubit’s upper hole, the stable measure-X outcome just prior to creating the qubit hole by turning off the measure-X qubit is equal to the initial logical eigenvalue of the qubit.

**中文:** 图13（网络版彩色）。X-cut逻辑量子比特的简易初始化。以上方的孔洞为例：关闭测量X的量子比特、形成孔洞之前，稳定的测量X结果就等于该逻辑量子比特的初始逻辑本征值。

**解读（阅读者补充）:** 孔洞建立前，该处的X稳定子有已知本征值；停止测量后，这一约束转化为逻辑X_L的初值。简易是指初始化在与孔洞边界环算符对应的基中。

<details><summary>原版段落与公式截图</summary>

![S0291 原文](assets/source_S0291_1.png)

</details>

<a id="S0289"></a>

**Source:** p.18 S0289 · [原页](original.pdf#page=18)

**Original:** The alternative to initializing the X-cut logical qubit in the XˆL basis is to perform a “difficult” initialization in the ZˆL basis, i.e. in either |gLi or |eLi. This can be done using a logical Hadamard after initializing in the XˆL basis. Logical Hadamards are however somewhat complicated (see Section XV), so it is simpler to initialize in the ZˆL basis directly. This is illustrated for an X-cut qubit in Fig. 14. Briefly, starting with a fully stabilized array, a strip of Xˆ stabilizers is turned off, where each end of

**中文:** 对于X切割逻辑比特，除了在X̂_L基初始化，还可以在Ẑ_L基进行“困难”初始化，即制备|g_L⟩或|e_L⟩。一种办法是先在X̂_L基初始化，再施加逻辑Hadamard；但逻辑Hadamard较复杂，见第XV节，因此直接在Ẑ_L基初始化更简单。图14给出X切割比特的做法。简言之，从完全受稳定的阵列出发，关闭一条X̂稳定子带，其每一端——

**解读（阅读者补充）:** 本页只给出困难初始化的开头，具体切割带、数据比特测量与重新稳定步骤在下页继续。目标是固定孔间Z链本征值，而不是沿用关闭前的X环本征值。

<details><summary>原版段落与公式截图</summary>

![S0289 原文](assets/source_S0289_1.png)

</details>

<a id="S0306"></a>

<a id="S0307"></a>
<a id="C017"></a>

**Source:** p.20 S0306, S0307 · [原页](original.pdf#page=20)

<a id="F014"></a>

![F014](assets/F014.png)

**Placed near:** S0289; source p.20

**Original:** FIG. 14. (Color online) Zˆ eigenstate (“difficult”) initialization of an X-cut logical qubit. The process steps are as follows: (a) Starting with a fully stabilized array, we (b) turn off a column of four measure-X qubits, switch the adjacent measure-Z qubits from 4- to 3-terminal measurements, and perform Zˆ measurements of the data qubits numbered 1, 2 and 3, to maintain error tracking. (c) We reset (re-initialize) the data qubits 1, 2 and 3 to |gi, and (d) turn two of the measure-X qubits back on, switch the adjacent measure-Z qubits back to 4-terminal measurements, leaving us with a logical qubit initialized in |gLi due to step (c).

**中文:** 图14（网络版彩色）。X-cut逻辑量子比特在Ẑ本征态中的“困难”初始化。步骤如下：(a) 从完全稳定化的阵列出发；(b) 关闭一列四个测量X量子比特，使相邻测量Z量子比特从四端变为三端测量，并沿Ẑ测量编号1、2、3的数据量子比特，以保持错误追踪；(c) 将数据比特1、2、3复位（重新初始化）到|g⟩；(d) 重新开启其中两个测量X量子比特，使相邻测量Z量子比特恢复四端测量。由于步骤(c)，留下的逻辑量子比特已初始化为|g_L⟩。

**解读（阅读者补充）:** 图中要区分第一次单比特测量与之后的复位：前者延续综合征历史，后者确定逻辑初值。最后只恢复中间两个X稳定子，端点两个空缺保留为逻辑孔洞。

<details><summary>原版段落与公式截图</summary>

![S0306 原文](assets/source_S0306_1.png)

</details>

<a id="S0290"></a>

**Source:** p.18 S0290 · [原页](original.pdf#page=18)

**Original:** 16 There is an important distinction between what are called “Clifford gates” and “non-Clifford gates”; the set of logical gates we are developing here, XˆL, ZˆL, HˆL, SˆL and Sˆ† L , TˆL and Tˆ† L , and the two-qubit logical CNOT, are all Clifford gates except TˆL and Tˆ† L (see Ref. [47]). We discuss how to commute XˆL and ZˆL through the SˆL and TˆL gates in Sect. XVI.

**中文:** ¹⁶ “Clifford门”和“非Clifford门”之间有重要区别。这里发展的逻辑门集合——X̂_L、Ẑ_L、Ĥ_L、Ŝ_L、Ŝ†_L、T̂_L、T̂†_L以及双比特逻辑CNOT——除T̂_L、T̂†_L外，全部是Clifford门，见文献[47]。第XVI节讨论如何把X̂_L、Ẑ_L交换通过Ŝ_L和T̂_L门。

**解读（阅读者补充）:** Clifford门共轭把Pauli群映为自身，因此标架传播简单；T门不具有这一性质，是魔态注入与条件校正产生额外处理需求的根源。

<details><summary>原版段落与公式截图</summary>

![S0290 原文](assets/source_S0290_1.png)

</details>

<a id="P19"></a>
## 原PDF第19页


图表说明 F013 已放在首次实质讨论处：[跳到图表](#F013)。

<a id="S0292"></a>

<a id="S0293"></a>

**Source:** p.19 S0292, S0293 · [原页](original.pdf#page=19)

**Original:** the strip will serve as one of the qubit holes. In addition, the Zˆ stabilizers that border the strip are switched from measuring four adjacent data qubits to measuring just three (by simply excluding one data qubit from the surface code CNOT cycle in Fig. 1). There are six Zˆ stabilizers that are switched from four- to three-terminal operation in Fig. 14b.17 The three isolated data qubits (numbered 1, 2 and 3 in Fig. 14) are measured once along Zˆ to maintain error correction, and then set to the ground |gi state as in Fig. 14c.18 Setting these three qubits to their ground state ensures that the quiescent state |ψi will be in the logical ground state of the ZˆL = Zˆ 1Zˆ 2Zˆ 3 operator. Finally the two Xˆ stabilizers internal to the strip are turned back on, and the three-terminal Zˆ stabilizers switched back to four-terminal measurements, completing the process.19 Details are given in Appendix C.

**中文:** （接上页）该条带将作为量子比特的一个孔洞。此外，条带边缘的Ẑ稳定子由测量四个相邻数据量子比特改成只测量三个；只需在图1的表面码CNOT循环中排除一个数据量子比特即可。图14b共有六个Ẑ稳定子从四端改为三端工作。[17] 对三个孤立的数据量子比特（图14中编号1、2、3）各沿Ẑ测量一次，以维持纠错，然后如图14c所示将其置为基态|g⟩。[18] 将这三个量子比特置为基态，可保证静止态|ψ⟩处于Ẑ_L=Ẑ_1Ẑ_2Ẑ_3的逻辑基态。最后重新开启条带内部的两个X̂稳定子，并使三端Ẑ稳定子恢复四端测量，完成过程。[19] 详情见附录C。

**解读（阅读者补充）:** 这里以单比特复位固定开放逻辑Z链的乘积为+1；减少相邻稳定子的支撑，才能直接测量和复位条带中的数据比特。孔洞恢复到最终形状时，编码逻辑初值仍然保留。

<details><summary>原版段落与公式截图</summary>

![S0292 原文](assets/source_S0292_1.png)

</details>

<a id="S0294"></a>

**Source:** p.19 S0294 · [原页](original.pdf#page=19)

**Original:** Note that the projective measurements of the two Xˆ stabilizers that were turned back on at the end of the initialization will leave the three data qubits in a +1 eigenstate of ZˆL, in other words a |gLi eigenstate, even

**中文:** 注意：初始化结束时重新开启的两个X̂稳定子的投影测量，会使三个数据量子比特处于Ẑ_L的+1本征态，即|g_L⟩本征态，尽管……（下文续）

**解读（阅读者补充）:** 接下来区分逻辑乘积本征态与每个物理比特分别处于基态；重新测量X稳定子一般会让物理比特重新纠缠。

<details><summary>原版段落与公式截图</summary>

![S0294 原文](assets/source_S0294_1.png)

</details>

<a id="S0295"></a>

<a id="S0296"></a>

<a id="S0297"></a>

**Source:** p.19 S0295, S0296, S0297 · [原页](original.pdf#page=19)

**Original:** 17 Note that even though these stabilizers only measure three data qubits, the geometry of the array ensures that two pairs of the three data qubits are also measured by Xˆ stabilizers, so the stabilizer measurements still all commute: If e.g. the Zˆ stabilizer measures data qubits a, b and c, one adjacent measure-X qubit will measure a and b, and the other will measure b and c. 18 It might seem that the isolated data qubits need to be measured d times along Zˆ to maintain error detection in time, but the single measurements in this step are combined with the concurrent three-terminal measurements of the adjacent Zˆ stabilizers, and compared to the prior four-terminal Zˆ stabilizer measurements, to provide sufficient distance (continuity) in time. 19 It turns out that easy initialization is never used in practice, as X-cut (Z-cut) logical qubits always need to be initialized in the ZˆL (XˆL) basis; see for example the discussion of logical CNOTs between logical qubits of the same type in Sect. XIV D.

**中文:** [17] 尽管这些稳定子只测量三个数据量子比特，阵列几何结构仍保证：三者中有两对分别受到X̂稳定子测量，因此稳定子测量依然全部对易。例如，若Ẑ稳定子测量a、b、c三个数据量子比特，则一个相邻的测量X量子比特测量a和b，另一个测量b和c。[18] 为维持时间方向的错误探测，似乎需要沿Ẑ对这些孤立比特测量d次；但本步骤的单次测量会与同时进行的相邻三端Ẑ稳定子测量结合，再同此前的四端Ẑ稳定子测量比较，因而能在时间上提供足够的距离（连续性）。[19] 实际上，实践中从不使用简易初始化，因为X-cut（Z-cut）逻辑量子比特总是需要在Ẑ_L（X̂_L）基中初始化；例如见XIV D节关于同类型逻辑量子比特间CNOT的讨论。

**解读（阅读者补充）:** 脚注17用偶数个共享比特说明对易性：每个XZ反对易贡献一个负号，两个相消。脚注18强调无需每个孤立比特自身重复d次，完整的时空综合征提供保护。脚注19是本文电路安排下的实践结论。

<details><summary>原版段落与公式截图</summary>

![S0295 原文](assets/source_S0295_1.png)

</details>

<a id="S0298"></a>

**Source:** p.19 S0298 · [原页](original.pdf#page=19)

**Original:** though the data qubits themselves will no longer be in their individual ground states |gi. We can see this as follows: After the ground state re-set, the quiescent state |ψi is transformed to |ψ ′ i = |gggi|φi, where |gggi is the state of the three data qubits, and |φi the state of all the other data qubits in the array. The state |ψ ′ i is a +1 eigenstate of ZˆL, but is not an eigenstate of all the Xˆ stabilizers, as you can easily verify. However, we know that ZˆL commutes with all the Xˆ stabilizers, so there are common eigenstates of both ZˆL and these stabilizers. The state |ψ ′ i can be written as a superposition of Xˆ stabilizer eigenstates, where all these eigenstates are still +1 eigenstates of ZˆL, so the logical qubit remains in |gLi. The Xˆ stabilizer measurements will project |ψ ′ i onto one of these eigenstates, leaving us with a state |ψ ′′i that is still a +1 eigenstate of ZˆL but is also an eigenstate of all the Xˆ (and Zˆ) stabilizers in the array.

**中文:** ……数据量子比特本身将不再分别处于各自的基态|g⟩。理由如下：基态复位后，静止态|ψ⟩变为|ψ′⟩=|ggg⟩|φ⟩，其中|ggg⟩是这三个数据量子比特的状态，|φ⟩是阵列中所有其他数据量子比特的状态。|ψ′⟩是Ẑ_L的+1本征态，却并非所有X̂稳定子的本征态，这很容易验证。但是Ẑ_L与所有X̂稳定子对易，因此它们存在共同本征态。|ψ′⟩可写成X̂稳定子本征态的叠加，而且其中所有本征态仍是Ẑ_L的+1本征态，所以逻辑量子比特仍在|g_L⟩。X̂稳定子测量将|ψ′⟩投影到这些本征态之一，得到|ψ″⟩；它既仍是Ẑ_L的+1本征态，也是阵列中所有X̂及Ẑ稳定子的本征态。

**解读（阅读者补充）:** 关键是投影算符与Z_L对易，因而无法把+1逻辑扇区变成−1扇区。测量结果随机只会选择稳定子扇区，并不随机化已经设定的逻辑Z本征值。

<details><summary>原版段落与公式截图</summary>

![S0298 原文](assets/source_S0298_1.png)

</details>

<a id="S0299"></a>

**Source:** p.19 S0299 · [原页](original.pdf#page=19)

**Original:** Initializing a Z-cut qubit is completely analogous to the X-cut qubit initialization. Initializing in a ZˆL eigenstate is easy, because the Zˆ stabilizers that are turned off to create the qubit holes ensure the logical qubit is in a ZˆL eigenstate. Initializing in an XˆL eigenstate is “difficult:” A strip of Zˆ stabilizers is turned off, and the isolated data qubits then initialized to the Xˆ eigenstates |+i or |−i, so that the state |ψi is then in an eigenstate of XˆL = Xˆ 1Xˆ 2Xˆ 3. The stabilizers are then turned back on, projecting the data qubits to an eigenstate of all the stabilizers, while maintaining it in an eigenstate of XˆL.

**中文:** Z-cut量子比特的初始化与X-cut完全类似。在Ẑ_L本征态中的初始化很容易，因为为形成孔洞而关闭的Ẑ稳定子保证逻辑量子比特已在Ẑ_L本征态。在X̂_L本征态中的初始化则是“困难”的：关闭一条Ẑ稳定子条带，把孤立数据量子比特初始化为X̂本征态|+⟩或|−⟩，使|ψ⟩成为X̂_L=X̂_1X̂_2X̂_3的本征态。再开启稳定子，将数据量子比特投影到所有稳定子的本征态，同时保持其X̂_L本征态性质。

**解读（阅读者补充）:** 交换X与Z即可得到对偶程序。若希望逻辑X为−1，只需使单比特X本征值的乘积为−1；不必把每个物理比特都置为同一个负本征态。

<details><summary>原版段落与公式截图</summary>

![S0299 原文](assets/source_S0299_1.png)

</details>

<a id="S0300"></a>

**Source:** p.19 S0300 · [原页](original.pdf#page=19)

**Original:** B. Measurement

**中文:** B. 测量

**解读（阅读者补充）:** 本节按简易与困难两类说明逻辑读出；逻辑测量通常会消耗孔洞编码。

<a id="S0301"></a>

<a id="S0302"></a>

<a id="S0303"></a>

**Source:** p.19 S0301, S0302, S0303 · [原页](original.pdf#page=19)

**Original:** Measuring a logical qubit uses a procedure nearly the reverse of that used for initialization. As with initialization, measurement can be classified as “easy” or “difficult”. For an easy measurement, the measure qubits in the qubit holes are simply turned on, with the stabilizer measurement projecting the logical qubit onto a stabilizer eigenstate, with the stabilizer eigenvalue equal to the logical qubit measurement outcome (determined in a fault-tolerant manner by completing d surface code cycles). If this is done for the X-cut qubit shown in Fig. 15a, we turn on the two measure-X qubits in the holes, whose measurement projects the data qubits adjacent to them into an Xˆ aXˆ bXˆ cXˆ d product eigenstate. This constitutes an XˆL measurement of the logical qubit, with the XˆL eigenvalue equal to the stable value of Xabcd. If there is a pending XˆL operator on that qubit, nothing happens, while if there is a pending ZˆL operator, the sign of the measurement outcome is reversed. Note that this process destroys the logical qubit, which must be re-initialized to be used again.

**中文:** 测量逻辑量子比特所用的过程几乎就是初始化的逆过程。同初始化一样，测量可分为“简易”和“困难”两类。简易测量只需重新开启孔洞中的测量量子比特；稳定子测量会将逻辑量子比特投影到稳定子本征态，稳定子本征值就是逻辑测量结果。通过完成d个表面码周期，可容错地确定该结果。对图15a中的X-cut量子比特，重新开启两个孔洞中的测量X量子比特，它们的测量将相邻数据比特投影到X̂_aX̂_bX̂_cX̂_d乘积的本征态。这就完成逻辑X̂_L测量，其本征值等于X_abcd的稳定值。若该比特上有尚待处理的X̂_L算符，则无影响；若有尚待处理的Ẑ_L算符，则应将测量结果反号。注意，这个过程会销毁逻辑量子比特，必须重新初始化才能再次使用。

**解读（阅读者补充）:** X-cut的逻辑X是孔边界的X环，重新测量孔内稳定子即可读出它。待处理的Pauli算符通过反对易关系改变读数符号，实际修正由软件完成。d轮用于抵御测量错误。

<details><summary>原版段落与公式截图</summary>

![S0301 原文](assets/source_S0301_1.png)

</details>

<a id="S0312"></a>
<a id="C018"></a>

**Source:** p.20 S0312 · [原页](original.pdf#page=20)

<a id="F015"></a>

![F015](assets/F015.png)

**Placed near:** S0301; source p.20

**Original:** FIG. 15. (Color online) Z-axis (“difficult”) measurement process for an X-cut logical qubit. We start (a) with an X-cut qubit, for which we display the logical operators XˆL and ZˆL, and begin the measurement (b) by turning off the measure-X qubits between the two qubit cuts while also switching the neighboring measure-Z qubits from four- to three-terminal measurements. We measure the un-stabilized data qubits along Zˆ. The product of the measurement outcomes is the measurement of ZˆL. A pending ZˆL operator would have no effect, while a pending XˆL would be used to reverse the sign of this measurement outcome. We then (c) reset the qubits to their ground states |gi and (d) destroy the logical qubit by turning on all the stabilizers.

**中文:** 图15（网络版彩色）。X-cut逻辑量子比特沿Z轴的“困难”测量。(a) 从X-cut量子比特开始，图中标出逻辑算符X̂_L与Ẑ_L；(b) 关闭两切口之间的测量X量子比特，同时使相邻测量Z量子比特从四端变为三端测量，开始读出。沿Ẑ测量失去稳定子约束的数据量子比特，其测量结果的乘积就是Ẑ_L的测量结果。尚待处理的Ẑ_L无影响，而尚待处理的X̂_L会用于将该结果反号。然后(c) 将这些量子比特复位到基态|g⟩，(d) 开启全部稳定子，销毁逻辑量子比特。

**解读（阅读者补充）:** 观察开放链上被单独读出的数据比特，乘积提供逻辑信息；不要把每个单比特测量结果单独视为逻辑值。复位和重新稳定化发生在读出之后，不改变已经获得的逻辑结果。

<details><summary>原版段落与公式截图</summary>

![S0312 原文](assets/source_S0312_1.png)

</details>

<a id="S0304"></a>

**Source:** p.19 S0304 · [原页](original.pdf#page=19)

**Original:** For a difficult measurement, which would be used to e.g. measure the X-cut qubit in the ZˆL basis, we use the measurement process illustrated in Fig. 15. Details are given in Appendix D.

**中文:** 若要进行困难测量，例如在Ẑ_L基中测量X-cut量子比特，则采用图15所示过程，详情见附录D。

**解读（阅读者补充）:** 开放Z链无法靠重新开启一个X稳定子直接读出，需要打开两孔之间的条带并测量链上的数据比特。

<details><summary>原版段落与公式截图</summary>

![S0304 原文](assets/source_S0304_1.png)

</details>

<a id="S0305"></a>

**Source:** p.19 S0305 · [原页](original.pdf#page=19)

**Original:** A completely analogous process is used to perform an

**中文:** 对Z-cut量子比特，可用完全类似的过程进行……（接下页）

**解读（阅读者补充）:** 下一页续述对偶的简易Z_L测量与困难X_L测量。

<details><summary>原版段落与公式截图</summary>

![S0305 原文](assets/source_S0305_1.png)

</details>

<a id="P20"></a>
## 原PDF第20页


图表说明 F014 已放在首次实质讨论处：[跳到图表](#F014)。

<a id="S0308"></a>

**Source:** p.20 S0308 · [原页](original.pdf#page=20)

**Original:** “easy” measurement of ZˆL or a “difficult” measurement of XˆL for a Z-cut qubit.

**中文:** （接上页）……Ẑ_L的“简易”测量，或X̂_L的“困难”测量。

**解读（阅读者补充）:** X-cut与Z-cut互为X/Z对偶，简易读出对应环算符，困难读出对应连接两孔的链算符。

<details><summary>原版段落与公式截图</summary>

![S0308 原文](assets/source_S0308_1.png)

</details>

<a id="S0309"></a>

**Source:** p.20 S0309 · [原页](original.pdf#page=20)

**Original:** XI. ERRORS DURING STABILIZER MANIPULATIONS

**中文:** XI. 操纵稳定子时的错误

**解读（阅读者补充）:** 本节说明打开孔洞或改变校验支撑时，如何维持空间与时间方向的错误探测。

<a id="S0310"></a>

<a id="S0311"></a>

**Source:** p.20 S0310, S0311 · [原页](original.pdf#page=20)

**Original:** Our initialization and measurement procedures, especially the “difficult” ones, involve turning stabilizers on and off, switching stabilizers from four- to threeterminal measurements and back, measuring individual data qubits, and re-setting (re-initializing) data qubits to eigenstates of Xˆ or Zˆ. These processes are not used just for initialization and measurement, but also form the heart of the topologically-implemented CNOT operation as well as the logical Hadamard. These manipulations would seem to allow errors to occur in some undetectable

**中文:** 我们的初始化和测量过程，尤其是“困难”的那些过程，涉及稳定子的开启和关闭、稳定子在四端与三端测量间切换、单个数据量子比特的测量，以及将数据量子比特复位（重新初始化）到X̂或Ẑ本征态。这些过程不仅用于初始化和测量，也是拓扑实现CNOT与逻辑Hadamard的核心。由于我们正在操纵稳定静止态的结构本身，这些操作似乎会让某些错误以无法探测的……（下文续）

**解读（阅读者补充）:** 问题不在于稳定子数量暂时减少本身，而在于是否存在无法由前后测量连接起来的错误路径；下一段开始解释仍受保护的原因。

<details><summary>原版段落与公式截图</summary>

![S0310 原文](assets/source_S0310_1.png)

</details>

图表说明 F015 已放在首次实质讨论处：[跳到图表](#F015)。

<a id="S0313"></a>

**Source:** p.20 S0313 · [原页](original.pdf#page=20)

**Original:** fashion, as we are manipulating the very structure that stabilizes the quiescent states. However, as long as this kind of manipulation is done in the appropriate way, it turns out the quiescent state is still protected.

**中文:** ……方式发生。然而，只要此类操纵采用恰当方式，静止态实际上仍受保护。

**解读（阅读者补充）:** 容错要求综合考虑操作前后的测量历史，并非每个瞬间都必须维持原来的全部稳定子。

<details><summary>原版段落与公式截图</summary>

![S0313 原文](assets/source_S0313_1.png)

</details>

<a id="S0314"></a>

<a id="S0315"></a>

**Source:** p.20 S0314, S0315 · [原页](original.pdf#page=20)

**Original:** Consider for example the Zˆ eigenstate “difficult” initialization of an X-cut qubit that appears in Fig. 14. Passing from panel a to panel b, we turn off a number of Xˆ stabilizers and convert some of the Zˆ stabilizers from four- to three-terminal measurements, isolating data qubits 1, 2 and 3 from the array. Passing from panel b to c, we perform data qubit ground state re-sets, and passing from panel c to d we turn the stabilizers back on. It would seem that errors could occur on the isolated data qubits 1, 2 or 3, or on the data qubits bordering the long cut in panels b and c.

**中文:** 例如，考虑图14所示的X-cut量子比特在Ẑ本征态中的“困难”初始化。从(a)到(b)，关闭若干X̂稳定子，并使一些Ẑ稳定子从四端改为三端测量，将数据量子比特1、2、3从阵列中隔离出来。从(b)到(c)，将数据量子比特复位到基态；从(c)到(d)，重新开启稳定子。看起来，孤立的数据比特1、2、3，或者(b)、(c)中长切口边缘的数据比特，都可能发生错误。

**解读（阅读者补充）:** 作者将风险分成孤立比特与切口边界比特两类；两类的可观测综合征不同，因此需要分别分析X、Z错误。

<details><summary>原版段落与公式截图</summary>

![S0314 原文](assets/source_S0314_1.png)

</details>

<a id="P21"></a>
## 原PDF第21页


<a id="S0316"></a>

<a id="S0317"></a>

**Source:** p.21 S0316, S0317 · [原页](original.pdf#page=21)

**Original:** Consider first the isolated data qubits: Zˆ errors on these data qubits will have no effect, as these data qubits are measured along Zˆ in panel b of Fig. 15, a measurement that is not affected by Zˆ errors, and are then re-set to |gi in panel c, a process that is also immune to Zˆ errors. These data qubits are then re-joined with the array and fully stabilized in panel d, with Zˆ errors taken care of in the usual way. An Xˆ error on one of these data qubits will however have an effect: If this occurs between panel a and b, the Xˆ error will reverse the measurement MZ of the affected data qubit, but by computing the product of this Zˆ measurement with the two three-terminal Zˆ measurements adjacent to that data qubit, and comparing these products with the corresponding four-terminal measurements that occurred prior to panel b, this error can be detected and localized, and we can correct the data qubit Zˆ measurement outcome. An Xˆ error between panel b and c will be erased by the ground-state re-set of the data qubit, and an Xˆ error between panels c and d will be detected by the usual stabilizer cycle, given that we know the data qubit state prior to the stabilizers being turned on.

**中文:** 先看孤立的数据量子比特。它们上的Ẑ错误没有影响，因为在图15b中这些比特沿Ẑ测量，而Ẑ错误不影响这种测量；随后在(c)中复位为|g⟩，该过程也不受Ẑ错误影响。在(d)中它们重新加入阵列并受到完全稳定化，此后的Ẑ错误按通常方式处理。但其中一个比特上的X̂错误会产生影响：若发生在(a)与(b)之间，X̂错误会使该比特的测量M_Z反号。不过，将这次Ẑ测量与相邻两个三端Ẑ测量相乘，并把这些乘积同(b)之前相应的四端测量比较，就能探测、定位错误，并修正该数据比特的Ẑ测量结果。发生在(b)与(c)之间的X̂错误会被基态复位擦除；发生在(c)与(d)之间的X̂错误，则由于重新开启稳定子前的比特状态已知，会由通常的稳定子循环探测出来。

**解读（阅读者补充）:** Z错误在Z本征基测量与复位中不可见且无害；X错误翻转Z读数。三端校验乘被排除比特的Z读数可重建原四端校验，实现时间上的连接。原文这里写图15b，而本例开头引用图14，保留原引用并提醒对照相同测量结构。

<details><summary>原版段落与公式截图</summary>

![S0316 原文](assets/source_S0316_1.png)

</details>

<a id="S0318"></a>

**Source:** p.21 S0318 · [原页](original.pdf#page=21)

**Original:** Now consider the data qubits bordering the cut: Xˆ errors will be detected in the usual way, as each of these data qubits is stabilized by two Zˆ stabilizers, which is sufficient to detect and locate these kinds of errors. A Zˆ error on one of these qubits will generate a change of sign in the one Xˆ stabilizer that monitors that data qubit; this could then be interpreted either as a measurement error on that stabilizer (as it is an isolated error), or as a data qubit error. A measurement error would however disappear as the surface code cycle continues, so by comparing results in time, the error can be identified as a data qubit error, and any measurements then corrected.

**中文:** 再看切口边缘的数据量子比特。X̂错误仍按通常方式探测，因为每个此类比特都受两个Ẑ稳定子约束，足以探测并定位这类错误。若其中一个比特发生Ẑ错误，则监测它的唯一一个X̂稳定子会改变符号；由于这是一个孤立的综合征变化，它既可能被解释成该稳定子的测量错误，也可能是数据比特错误。但随着表面码循环继续，测量错误会消失，因此沿时间比较结果即可认出数据比特错误，并据此修正相关测量。

**解读（阅读者补充）:** 边界上可能只剩单个同类校验，空间信息不足以区分错误来源；持续的综合征翻转与单轮读数错误在时间方向的模式不同。

<details><summary>原版段落与公式截图</summary>

![S0318 原文](assets/source_S0318_1.png)

</details>

<a id="S0319"></a>

<a id="S0320"></a>

**Source:** p.21 S0319, S0320 · [原页](original.pdf#page=21)

**Original:** In summary, maintaining the surface code error detection is done by careful combinations of measurements before and after a stabilizer manipulation, sometimes involving measurements of individual isolated qubits that are combined with three-terminal stabilizers, sometimes by slightly modifying the error locating algorithms when errors occur on only partly-stabilized data qubits (such as those on the edge of a cut). This can however be done with the same fault tolerance as in the rest of the surface code array, and this means that these manipulations, as long as they respect the distances needed for fault tolerance, both in space and in time, do not affect the stabilization required for proper operation.

**中文:** 总之，维持表面码错误探测，需要精心组合稳定子操纵前后的测量。有时要把单个孤立量子比特的测量同三端稳定子结果结合；有时则要针对仅部分稳定化的数据比特（如切口边缘比特）上的错误，稍作修改错误定位算法。不过，这仍能达到阵列其余部分同样的容错能力。这意味着，只要操作尊重容错所需的空间距离和时间距离，这些操纵就不会破坏正常运行所需的稳定化。

**解读（阅读者补充）:** “距离”是时空解码图中最短有害错误链的尺度；保护并非由孔的示意图自动保证，还需要正确的测量调度与解码规则。

<details><summary>原版段落与公式截图</summary>

![S0319 原文](assets/source_S0319_1.png)

</details>

<a id="S0321"></a>

**Source:** p.21 S0321 · [原页](original.pdf#page=21)

**Original:** XII. LARGER LOGICAL QUBITS

**中文:** XII. 更大的逻辑量子比特

**解读（阅读者补充）:** 扩大孔周长并增加孔间距，可同时提高两个共轭逻辑算符的最小权重。

<a id="S0322"></a>

**Source:** p.21 S0322 · [原页](original.pdf#page=21)

**Original:** We can create logical qubits by turning off e.g. two Zˆ stabilizers some distance apart, creating two small holes with X boundaries. As shown in Fig. 11a, ZˆL is a chain of Zˆ operators surrounding one of the holes, involving only four physical qubit Zˆ operators, equal to the number of data qubits on the boundary of the hole. Similarly the XˆL operator is a chain of three Xˆ operators linking the two Z-cut holes. We could put the holes further

**中文:** 例如，关闭相隔一定距离的两个Ẑ稳定子，就能生成两个具有X边界的小孔，从而建立逻辑量子比特。如图11a，Ẑ_L是围绕一个孔的Ẑ算符链，仅含四个物理量子比特的Ẑ算符，其数目等于孔边界上的数据比特数。同样，X̂_L是连接两个Z-cut孔的三个X̂算符组成的链。我们可以把两孔分得更……（下文续）

**解读（阅读者补充）:** 两类逻辑算符的最小权重分别由孔周长与孔间距决定；小孔形成的短逻辑Z环不能靠增加间距解决。

<details><summary>原版段落与公式截图</summary>

![S0322 原文](assets/source_S0322_1.png)
![S0322 原文](assets/source_S0322_2.png)

</details>

<a id="S0323"></a>

<a id="S0324"></a>

**Source:** p.21 S0323, S0324 · [原页](original.pdf#page=21)

**Original:** apart, increasing the distance for XˆL, but this would of course not increase the length of the ZˆL loop. An error chain with the same length as ZˆL or XˆL can emulate these logical operators, corrupting the logical qubit in an undetectable manner; this therefore sets the distance d that determines the relation between the physical qubit error rate p and the resulting logical error rate PL emerging from the matching algorithm, as discussed in Section VII. For the logical qubits in Fig. 11 we have d = 3, and if we separate the holes further, d = 4 is the limit, determined by number of data qubits bordering a qubit hole.

**中文:** ……远，以增大X̂_L的距离，但这当然不会增加Ẑ_L环的长度。与Ẑ_L或X̂_L一样长的错误链可以模拟这些逻辑算符，以不可探测的方式破坏逻辑量子比特；因此它限定了码距d。正如第VII节所述，d决定物理错误率p与匹配算法所得逻辑错误率P_L之间的关系。图11中的逻辑量子比特码距为d=3；即使进一步分开两孔，d也至多为4，受孔周围数据比特数限制。

**解读（阅读者补充）:** S0324虽被自动识别为标题，实际是跨行句子的续文。码距取两类非平凡链的最小值；仅增加孔间距不能弥补小孔周长。

<details><summary>原版段落与公式截图</summary>

![S0323 原文](assets/source_S0323_1.png)

</details>

<a id="S0325"></a>

**Source:** p.21 S0325 · [原页](original.pdf#page=21)

**Original:** The error-handling ability is significantly improved if we increase the size and spacing of the two holes, as this will increase the number of physical qubits involved in ZˆL and XˆL. Here we describe how to create a five-stabilizer Z-cut hole, increasing the number of physical qubit operators in the ZˆL loop from four to eight, significantly improving the error tolerance. The two larger holes that now make up the logical qubit can also be moved further apart, lengthening the operator chain for XˆL, and improving its stability as well; if the XˆL chain is increased to eight physical qubit operators, then we have a distance d = 8 logical qubit. This distance must be preserved in all logical qubit operations, and operations that involve turning stabilizers on or off must also be spaced in time by at least d = 8 surface code cycles, in order to preserve the temporal spacing needed for error matching of e.g. measurement errors. Even larger qubits can of course be created; turning off sixteen Zˆ stabilizers and nine Xˆ stabilizers in a square pattern would create a d = 16 Z-cut logical qubit (the identity of the qubit is determined by whether it is a loop of Zˆ operators that encloses the qubit holes or a loop of XˆL operators, the former corresponding to a Z-cut qubit and the latter an X-cut).

**中文:** 若同时增大两个孔的尺寸和间距，Ẑ_L与X̂_L所含物理量子比特的数量都会增加，处理错误的能力便显著改善。这里说明如何形成一个包含五个稳定子位置的Z-cut孔，将Ẑ_L环中物理算符数从四增加到八，从而显著提高容错性。构成逻辑量子比特的两个大孔还可进一步分开，延长X̂_L链，也提高其稳定性；若X̂_L链增加到八个物理算符，就得到码距d=8的逻辑量子比特。所有逻辑操作都必须保持该距离；涉及稳定子开关的操作在时间上也必须至少间隔d=8个表面码周期，以保留匹配测量错误等所需的时间间距。当然还可以建立更大的量子比特：按方形排列关闭16个Ẑ稳定子和9个X̂稳定子，便可建立d=16的Z-cut逻辑量子比特。其类型取决于包围孔洞的是Ẑ算符环还是X̂_L算符环；前者对应Z-cut，后者对应X-cut。

**解读（阅读者补充）:** 五稳定子孔是四个Z校验与中央一个X校验共同关闭的区域，并非五个Z校验。d=8同时要求周长、孔间距及与其他边界的距离足够；门操作不能临时把最短有害路径缩短。

<details><summary>原版段落与公式截图</summary>

![S0325 原文](assets/source_S0325_1.png)

</details>

<a id="S0326"></a>

**Source:** p.21 S0326 · [原页](original.pdf#page=21)

**Original:** The process to make a larger Z-cut qubit is outlined in Fig. 16; a completely analogous process is used to make larger X-cut qubits. Details are given in the figure caption and in Appendix E.

**中文:** 图16概述了建立较大Z-cut量子比特的过程；建立较大X-cut量子比特可使用完全类似的过程。详情见图注与附录E。

**解读（阅读者补充）:** 后续图注给出关闭哪些校验及如何追踪内部被隔离的比特。

<details><summary>原版段落与公式截图</summary>

![S0326 原文](assets/source_S0326_1.png)

</details>

<a id="S0329"></a>
<a id="C019"></a>

**Source:** p.22 S0329 · [原页](original.pdf#page=22)

<a id="F016"></a>

![F016](assets/F016.png)

**Placed near:** S0326; source p.22

**Original:** FIG. 16. (Color online) Z-cut qubit with a five-stabilizer hole, showing only the upper qubit multi-cell hole. The logical operator ZˆL is the chain ZˆL = Zˆ1Zˆ2Zˆ3Zˆ4Zˆ5Zˆ6Zˆ7Zˆ8, shown in red (gray). The four Zˆ stabilizers Zˆs1, Zˆs2, Zˆs3 and Zˆs4 are turned off along with the Xˆ stabilizer Xˆs1, and the four internal data qubits measured along X for error tracking. The initial value of ZˆL is equal to the product of the four Zˆ stabilizer measurements just prior to turning the stabilizers off (note this stabilizer product commutes with each of the individual data qubit measurements MX).

**中文:** 图16（网络版彩色）。具有五稳定子孔的Z-cut量子比特，图中只显示上方的多单元孔。逻辑算符Ẑ_L=Ẑ_1Ẑ_2Ẑ_3Ẑ_4Ẑ_5Ẑ_6Ẑ_7Ẑ_8，以红色（灰色）标示。关闭四个Ẑ稳定子Ẑ_s1、Ẑ_s2、Ẑ_s3、Ẑ_s4，以及X̂稳定子X̂_s1，并沿X方向测量内部四个数据比特以追踪错误。Ẑ_L初值等于关闭这些稳定子之前四个Ẑ稳定子测量的乘积；注意该稳定子乘积与各个单数据比特的M_X测量都对易。

**解读（阅读者补充）:** 观察外围八比特Z环与内部四个Z校验的关系；内部X测量可扰动单个Z校验，但与它们的总乘积对易，因而保留逻辑Z值。

<details><summary>原版段落与公式截图</summary>

![S0329 原文](assets/source_S0329_1.png)

</details>

<a id="S0327"></a>

**Source:** p.21 S0327 · [原页](original.pdf#page=21)

**Original:** The process shown in Fig. 16 initializes the qubit in an eigenstate of ZˆL, with an eigenvalue equal to the product of the stable measurement outcomes of the four Zˆ stabilizers in the cut. Initializing the qubit instead in an XˆL eigenstate can be done using a procedure analogous to that described in Section X.

**中文:** 图16的过程将量子比特初始化为Ẑ_L本征态，本征值等于切口内四个Ẑ稳定子稳定测量结果的乘积。若要改为初始化到X̂_L本征态，可采用类似第X节所述的程序。

**解读（阅读者补充）:** 外边界Z环等于内部四个Z稳定子的乘积，因为内部边上的Z成对消去。停测前的乘积因此给出逻辑Z初值。

<details><summary>原版段落与公式截图</summary>

![S0327 原文](assets/source_S0327_1.png)

</details>

<a id="S0328"></a>

**Source:** p.21 S0328 · [原页](original.pdf#page=21)

**Original:** Measuring a larger qubit is also similar to the procedure for measuring small qubits. If we want to measure the logical qubit in Fig. 16 along ZˆL, an “easy” measurement, we turn on the four Zˆ and the one Xˆ stabilizer in the hole; the ZˆL eigenvalue is equal to the stable product of the four Zˆ stabilizers, Zs1Zs2Zs3Zs4 = ±1 (where e.g. Zs1 = Z1,abcd is the measurement outcome of the stabilizer Zˆ s1). If we want instead to measure the logical qubit along XˆL, a “difficult” measurement, we follow a procedure analogous to that for the difficult measurement of a small qubit, shown in Fig. 15: We open the strip of Zˆ stabilizers through which the XˆL chain passes, turn the

**中文:** 较大量子比特的测量也与小量子比特类似。若要沿Ẑ_L测量图16的逻辑量子比特，即进行“简易”测量，只需重新开启孔内四个Ẑ稳定子和一个X̂稳定子；Ẑ_L本征值等于四个Ẑ稳定子的稳定乘积Z_s1Z_s2Z_s3Z_s4=±1，其中例如Z_s1=Z_1,abcd是稳定子Ẑ_s1的测量结果。若改为沿X̂_L进行“困难”测量，则仿照图15中小量子比特的困难测量：打开X̂_L链所经过的Ẑ稳定子条带，并将……（接下页）

**解读（阅读者补充）:** 大孔的环算符需由多个校验结果相乘来读出；困难测量则仍读开放链。这里说的是校验结果的乘积，不是对单个测量辅助比特实行多比特量子门。

<details><summary>原版段落与公式截图</summary>

![S0328 原文](assets/source_S0328_1.png)

</details>

<a id="P22"></a>
## 原PDF第22页


图表说明 F016 已放在首次实质讨论处：[跳到图表](#F016)。

<a id="S0330"></a>

**Source:** p.22 S0330 · [原页](original.pdf#page=22)

**Original:** adjacent Xˆ stabilizers from four- to three-terminal measurements, and measure each of the isolated data qubits along Xˆ. 20 The resulting Xˆ eigenvalues of each data qubit are multiplied together, and their product is the value of XL. Finally, we reset these data qubits to their ground states |gi, and turn all the stabilizers back on, destroying the logical qubit.

**中文:** （接上页）……相邻X̂稳定子由四端改为三端测量，沿X̂逐一测量孤立的数据量子比特。[20] 将各数据比特所得X̂本征值相乘，其乘积就是X_L。最后，把这些数据比特复位到基态|g⟩，重新开启所有稳定子，销毁逻辑量子比特。

**解读（阅读者补充）:** 乘积对应连接两孔的逻辑X链；单比特X测量需要与相邻缩减校验的历史一起解码。读出结束后不再保留该逻辑量子比特。

<details><summary>原版段落与公式截图</summary>

![S0330 原文](assets/source_S0330_1.png)

</details>

<a id="S0331"></a>

**Source:** p.22 S0331 · [原页](original.pdf#page=22)

**Original:** XIII. MOVING QUBITS

**中文:** XIII. 移动量子比特

**解读（阅读者补充）:** 孔洞位置通过改变校验测量来移动；编码信息随逻辑算符的变形一起传递。

<a id="S0332"></a>

<a id="S0333"></a>

**Source:** p.22 S0332, S0333 · [原页](original.pdf#page=22)

**Original:** We have shown how to create and initialize logical qubits in the surface code array. We will discuss later how the single logical qubit gates SˆL, TˆL and the Hadamard HˆL, all required to perform quantum algorithms, can be performed on these logical qubits. We turn now to the very interesting method used to entangle logical qubits. This can be done in a very elegant way by moving the logical qubit holes around on the 2D array, providing a central functionality of the surface code. By moving one logical qubit hole between the two holes of a second logical qubit, thus “braiding” the logical qubits together, we can perform a logical CNOT. We first however need to learn how to move a logical qubit hole.

**中文:** 我们已经说明如何在表面码阵列中建立和初始化逻辑量子比特。稍后将讨论如何在其上实现量子算法所需的单逻辑量子比特门Ŝ_L、T̂_L和Hadamard Ĥ_L。现在转向一种非常有趣的纠缠逻辑量子比特的方法：在二维阵列上移动逻辑孔洞，即可以很优雅的方式实现纠缠，这是表面码的一项核心功能。让一个逻辑量子比特的一个孔穿过第二个逻辑量子比特的两个孔之间，亦即将逻辑量子比特“编织”在一起，就可实现逻辑CNOT。不过首先要学习如何移动逻辑孔洞。

**解读（阅读者补充）:** 这里移动的是缺失稳定子区域，不是把一组物理比特机械搬运；不同类型孔洞的编织会改变逻辑Pauli算符的支撑，产生CNOT。

<details><summary>原版段落与公式截图</summary>

![S0332 原文](assets/source_S0332_1.png)

</details>

<a id="S0334"></a>

**Source:** p.22 S0334 · [原页](original.pdf#page=22)

**Original:** Moving a logical qubit is best described in two stages, first outlining what we physically do to the surface code

**中文:** 描述逻辑量子比特的移动最好分成两个阶段：首先概述对表面码……（下文续）

**解读（阅读者补充）:** 作者区分物理测量调度与逻辑算符的等价代表，两者必须同步。

<details><summary>原版段落与公式截图</summary>

![S0334 原文](assets/source_S0334_1.png)

</details>

<a id="S0335"></a>

<a id="S0336"></a>

**Source:** p.22 S0335, S0336 · [原页](original.pdf#page=22)

**Original:** 20 In our initial description, we only required the ability to measure qubits along Zˆ; an Xˆ measurement in addition would be useful here, but the equivalent can be performed by first performing a Hadamard operation on the qubit, followed by a Zˆ measurement.

**中文:** [20] 在最初的说明中，我们只要求能沿Ẑ测量量子比特；这里若还能沿X̂测量会很有用，但也可先对量子比特施加Hadamard操作，再沿Ẑ测量，以实现等效的X̂测量。

**解读（阅读者补充）:** H†ZH=X，因此先H后Z读出等价于原状态的X读出；这会真正施加物理Hadamard，与仅在软件更新Pauli帧不同。

<details><summary>原版段落与公式截图</summary>

![S0335 原文](assets/source_S0335_1.png)

</details>

<a id="S0337"></a>

**Source:** p.22 S0337 · [原页](original.pdf#page=22)

**Original:** array, and second describing how we transform the logical operators XˆL and ZˆL, in a way that preserves their identity while matching what is happening to the data qubits in the array. The transformations of the logical operators are described in the context of the Heisenberg representation, so we start by briefly reviewing the Heisenberg representation of quantum mechanics (see e.g. [48] for a more complete introduction, and [47] in relation to quantum computing).

**中文:** ……阵列实际进行的操作，再说明如何变换逻辑算符X̂_L和Ẑ_L，使其既保持自身作用，又与阵列中数据比特上发生的事情一致。逻辑算符的变换用Heisenberg表象描述，所以先简要回顾量子力学的Heisenberg表象；更完整的介绍见例如[48]，量子计算相关介绍见[47]。

**解读（阅读者补充）:** 逻辑算符可乘稳定子而改变几何形状，同时只多出已知本征值符号；这使孔洞运动能在算符层面被跟踪。

<details><summary>原版段落与公式截图</summary>

![S0337 原文](assets/source_S0337_1.png)

</details>

<a id="S0338"></a>

<a id="S0339"></a>

**Source:** p.22 S0338, S0339 · [原页](original.pdf#page=22)

**Original:** In quantum mechanics, many processes can be described by unitary transformations Uˆ, with UˆUˆ † = Uˆ †Uˆ = ˆI. These include for example changes of basis, changes of representation, and the temporal evolution of the system. In the Schr¨odinger representation, these unitary transformations are applied to the wavefunction, so that |ψi → Uˆ|ψi, with the operators kept static. Hence for example wavefunctions are time-dependent, arising from the application of the evolution operator Uˆ(t), while operators are not. Inner products are invariant under a unitary transformation, since hφ|ψi → hφ|Uˆ †Uˆ|ψi = hφ|ψi. (15)

**中文:** 在量子力学中，许多过程可由幺正变换Û描述，满足ÛÛ†=Û†Û=Î，例如基的变换、表象变换，以及系统的时间演化。在Schrödinger表象中，幺正变换施加到波函数上，即|ψ⟩→Û|ψ⟩，算符保持不变。例如波函数因演化算符Û(t)的作用而随时间变化，算符则不随时间变化。内积在幺正变换下不变，因为⟨φ|ψ⟩→⟨φ|Û†Û|ψ⟩=⟨φ|ψ⟩。（15）

**解读（阅读者补充）:** 幺正性保持态之间的内积；这里将时间依赖放在态上，为随后把同样变化转移到算符上作准备。

<details><summary>原版段落与公式截图</summary>

![S0338 原文](assets/source_S0338_1.png)

</details>

<a id="S0340"></a>

<a id="S0341"></a>

<a id="S0342"></a>

**Source:** p.22 S0340, S0341, S0342 · [原页](original.pdf#page=22)

**Original:** However for the matrix elements of an operator Aˆ we have hφ|Aˆ|ψi → hφ|Uˆ † Aˆ Uˆ|ψi = hφ| Uˆ †AˆUˆ |ψi. (16)

**中文:** 然而，对算符Â的矩阵元有：⟨φ|Â|ψ⟩→⟨φ|Û†ÂÛ|ψ⟩=⟨φ|(Û†ÂÛ)|ψ⟩。（16）

**解读（阅读者补充）:** 两侧态都变换后，矩阵元等价于原态之间新算符U†AU的矩阵元；括号突出变化可以全部归到可观测量。

<details><summary>原版段落与公式截图</summary>

![S0340 原文](assets/source_S0340_1.png)

</details>

<a id="S0343"></a>

**Source:** p.22 S0343 · [原页](original.pdf#page=22)

**Original:** As in general Aˆ 6= Uˆ †AˆUˆ, the matrix elements can change under a unitary transformation. The second line in Eq. (16) provides the basis for the Heisenberg representation: We can equivalently assume the wavefunction |ψi does not change under the unitary transformation Uˆ, and instead modify the operator Aˆ → Aˆ′ = Uˆ †AˆUˆ. Hence for example in the Heisenberg picture, operators rather than wavefunctions are modified under a change of basis, and operators are time-dependent. The evolution of any measurable quantity will be the same in the Heisenberg representation as in the Schr¨odinger representation, so there is no detectable difference between the two pictures.

**中文:** 通常Â≠Û†ÂÛ，所以矩阵元可能在幺正变换下改变。式（16）第二行给出了Heisenberg表象的基础：也可等效地假定波函数|ψ⟩在Û下不变，转而令算符Â→Â′=Û†ÂÛ。例如在Heisenberg图景中，基变换修改的是算符而非波函数，算符随时间变化。任何可测物理量的演化，在Heisenberg表象与Schrödinger表象中完全相同，两种图景之间没有可探测差异。

**解读（阅读者补充）:** 两种表象只是计算归属不同，不是两套物理规律。门的共轭作用特别适合用来判断逻辑变形是否实现目标门。

<details><summary>原版段落与公式截图</summary>

![S0343 原文](assets/source_S0343_1.png)

</details>

<a id="S0344"></a>

<a id="S0345"></a>

**Source:** p.22 S0344, S0345 · [原页](original.pdf#page=22)

**Original:** In the surface code, moving and braiding qubits are transformations that affect both the physical array of qubits as well as the logical operators. The physical transformations are not unitary, as these involve projective measurements of the data qubits, but the transformations of the logical operators are unitary, and are best described using the Heisenberg representation. We will assume for this discussion that no errors occur on the physical qubits or during measurements; we discuss error handling after we have worked through the error-free description.

**中文:** 在表面码中，移动和编织量子比特既改变物理量子比特阵列，也改变逻辑算符。物理变换包含数据比特的投影测量，因而不是幺正的；但逻辑算符的变换是幺正的，最适合用Heisenberg表象描述。讨论时先假定物理比特及测量均不发生错误；完成无错过程的说明后，再讨论错误处理。

**解读（阅读者补充）:** 测量改变稳定子综合征扇区，逻辑子空间的演化在记录并处理随机符号后仍可表示为幺正门；不能把整个物理测量流程等同于幺正操作。

<details><summary>原版段落与公式截图</summary>

![S0344 原文](assets/source_S0344_1.png)

</details>

<a id="P23"></a>
## 原PDF第23页


<a id="S0346"></a>

**Source:** p.23 S0346 · [原页](original.pdf#page=23)

**Original:** A. One-cell logical qubit move

**中文:** A. 逻辑量子比特移动一个单元

**解读（阅读者补充）:** 本小节以Z-cut下孔向下移动一格为例，同时跟踪物理调度与逻辑算符。

<a id="S0347"></a>

<a id="S0348"></a>

**Source:** p.23 S0347, S0348 · [原页](original.pdf#page=23)

**Original:** In Fig. 17 we illustrate how to move a logical Z-cut qubit hole downwards by one cell in the 2D array. We remind the reader that a logical Z-cut qubit is created by turning off a pair of Zˆ stabilizers, creating two Zcut holes. The logical qubit has the logical operators XˆL = Xˆ 1Xˆ 2Xˆ 3 and ZˆL = Zˆ 3Zˆ 4Zˆ 5Zˆ 6, where we define ZˆL as the loop of Zˆ operators surrounding the lower Zcut hole. A detailed step-by-step description of the move process is given in Appendix F.

**中文:** 图17展示如何在二维阵列中将一个逻辑Z-cut孔向下移动一个单元。提醒读者，关闭一对Ẑ稳定子、形成两个Z-cut孔，就建立了一个逻辑Z-cut量子比特。其逻辑算符为X̂_L=X̂_1X̂_2X̂_3和Ẑ_L=Ẑ_3Ẑ_4Ẑ_5Ẑ_6；这里把Ẑ_L定义为包围下方孔洞的Ẑ算符环。逐步的详细移动过程见附录F。

**解读（阅读者补充）:** X_L是两孔间开放链，Z_L是一个孔的边界环；两者只共享数据比特3，因而反对易。

<details><summary>原版段落与公式截图</summary>

![S0347 原文](assets/source_S0347_1.png)

</details>

<a id="S0356"></a>

<a id="S0357"></a>

<a id="S0358"></a>

<a id="S0359"></a>
<a id="C020"></a>

**Source:** p.23 S0356, S0357, S0358, S0359 · [原页](original.pdf#page=23)

<a id="F017"></a>

![F017](assets/F017.png)

**Placed near:** S0347; source p.23

**Original:** FIG. 17. (Color online) Process for moving a Z-cut logical qubit hole vertically down by one cell in the 2D array. (a) Logical qubit with XˆL = Xˆ1Xˆ2Xˆ3 and ZˆL = Zˆ3Zˆ4Zˆ5Zˆ6. (b) We extend the ZˆL operator by multiplying it by the Zˆ stabilizer just below the lower qubit hole: Zˆe L = (Zˆ6Zˆ7Zˆ8Zˆ9)ZˆL = Zˆ3Zˆ4Zˆ5Zˆ7Zˆ8Zˆ9. We next turn off this Zˆ stabilizer, and also turn the surrounding four-terminal Xˆ stabilizers into threeterminal stabilizers, leaving data qubit 6 without any stabilizer measurements. We perform an Xˆ measurement of data qubit 6 (using either an idle measure-Z qubit, or directly measuring the data qubit, as shown). (c) We define the extended operator Xˆ′ L by multiplying XˆL by Xˆ6: Xˆ′ L = Xˆ6XˆL = Xˆ1Xˆ2Xˆ3Xˆ6. We now turn on the Zˆ stabilizer just above qubit 6; we wait d surface code cycles in order to properly establish the value of this stabilizer. We define Zˆ′ L as the product of this Zˆ stabilizer and Zˆe L: Zˆ′ L = Zˆ6Zˆ7Zˆ8Zˆ9.

**中文:** 图17（网络版彩色）。在二维阵列中把Z-cut逻辑孔竖直向下移动一个单元的过程。(a) 逻辑量子比特具有X̂_L=X̂_1X̂_2X̂_3与Ẑ_L=Ẑ_3Ẑ_4Ẑ_5Ẑ_6。(b) 将Ẑ_L乘以下孔正下方的Ẑ稳定子来扩展它：Ẑ_L^e=(Ẑ_6Ẑ_7Ẑ_8Ẑ_9)Ẑ_L=Ẑ_3Ẑ_4Ẑ_5Ẑ_7Ẑ_8Ẑ_9。随后关闭该Ẑ稳定子，并将周围四端X̂稳定子改为三端，使数据比特6不再受任何稳定子测量。对数据比特6进行X̂测量，可利用空闲的测量Z量子比特，也可如图直接测量数据比特。(c) 把X̂_L乘以X̂_6，定义扩展算符X̂′_L=X̂_6X̂_L=X̂_1X̂_2X̂_3X̂_6。然后开启比特6正上方的Ẑ稳定子，等待d个表面码周期，以妥善确定该稳定子的值。将此Ẑ稳定子与Ẑ_L^e的乘积定义为Ẑ′_L，得到Ẑ′_L=Ẑ_6Ẑ_7Ẑ_8Ẑ_9。

**解读（阅读者补充）:** 看图时按扩Z环、延X链、缩Z环的顺序理解。使用空闲测量比特读出X并不会改变测量基的定义；重要的是所得经典X_6以及重新开启校验后的稳定值。

<details><summary>原版段落与公式截图</summary>

![S0356 原文](assets/source_S0356_1.png)

</details>

<a id="S0349"></a>

<a id="S0350"></a>

<a id="S0351"></a>

<a id="S0352"></a>

**Source:** p.23 S0349, S0350, S0351, S0352 · [原页](original.pdf#page=23)

**Original:** We first describe the physical operations involved in the move, which take two complete surface code cycles. To begin, we wait for the current surface code cycle to finish over the entire array. Before starting the next cycle, we instruct the control software not to measure the Zˆ stabilizer just below the qubit hole that we are moving, that is, the control circuitry will turn off that measure-Z qubit in the next surface code cycle. This means that data qubit 6 will not be measured by a Zˆ stabilizer (see Fig. 17). We also convert the two measure-X qubits adjacent to data qubit 6 from four-terminal to three-terminal measurements, that is, these measure-X qubits will not include data qubit 6 in their CNOTs in the next surface code cycle. We then perform the next surface code cycle, during which we measure data qubit 6 along Xˆ and obtain its eigenvalue X6; this measurement is used for tracking errors, as discussed below, and for monitoring the sign of the redefined XˆL operator, also discussed below. After completing this cycle, we turn on the measure-Z qubit in the original lower Z-cut hole, so it begins to perform a normal CNOT cycle. We also convert the two measure-X qubits that monitor data qubit 6 back to fourterminal measurements, so they again include data qubit 6 in their CNOT cycles. We perform the next surface code cycle, which completes the physical operations for the move. To establish all stabilizer values in time, we then wait an additional d − 1 surface code cycles. Altogether this one-cell move takes 1 + d surface code cycles.

**中文:** 先说明移动所涉及的物理操作，它们需要两个完整表面码周期。首先等待整个阵列的当前周期结束。在下一周期开始前，指示控制软件不再测量待移动孔正下方的Ẑ稳定子，也就是控制电路在下个周期关闭该测量Z量子比特。这样数据比特6就不再受Ẑ稳定子测量（见图17）。同时，把比特6相邻的两个测量X量子比特由四端改成三端测量，即在下个周期的CNOT中不再纳入比特6。然后执行下个表面码周期，在该周期内沿X̂测量数据比特6，得到本征值X_6；这个测量既用于下文所述的错误追踪，也用于监测重新定义的X̂_L的符号。该周期结束后，重新开启原下方Z-cut孔中的测量Z量子比特，使其开始正常CNOT循环。同时将监测比特6的两个测量X量子比特恢复四端测量，使其CNOT循环再次纳入比特6。再执行一个表面码周期，完成移动的物理操作。为在时间上确定所有稳定子值，还需再等待d−1个表面码周期。因此这次单单元移动总共需要1+d个表面码周期。

**解读（阅读者补充）:** 先扩孔并测量新隔离的比特，再关闭原孔，等效把孔平移。物理几何操作占两轮，而最后新增校验必须累计d轮信息，所以总耗时为1+d，不是两轮。

<details><summary>原版段落与公式截图</summary>

![S0349 原文](assets/source_S0349_1.png)

</details>

<a id="S0353"></a>

<a id="S0354"></a>

**Source:** p.23 S0353, S0354 · [原页](original.pdf#page=23)

**Original:** While performing the physical operations, we also need to manipulate the definitions of the two logical operators ZˆL and XˆL to preserve their functionality. Before we perform any physical operations, we redefine ZˆL so that it encloses two stabilizer cells, its original cell plus the one below it, by multiplying ZˆL by the four Zˆ operators, Zˆ 6Zˆ 7Zˆ 8Zˆ 9, that make up the Zˆ stabilizer below the qubit hole. We term the new extended operator Zˆe L , which is given by Zˆe L = (Zˆ 3Zˆ 4Zˆ 5Zˆ 6) × (Zˆ 6Zˆ 7Zˆ 8Zˆ 9) = Zˆ 3Zˆ 4Zˆ 5Zˆ 7Zˆ 8Zˆ 9, (17)

**中文:** 进行物理操作时，还要操纵Ẑ_L和X̂_L的定义，以保留它们的作用。在任何物理操作之前，先将Ẑ_L乘以下方Ẑ稳定子所含的四个算符Ẑ_6Ẑ_7Ẑ_8Ẑ_9，把Ẑ_L重新定义为包围原单元及其下方单元的双单元环。将新扩展算符记为Ẑ_L^e，则Ẑ_L^e=(Ẑ_3Ẑ_4Ẑ_5Ẑ_6)(Ẑ_6Ẑ_7Ẑ_8Ẑ_9)=Ẑ_3Ẑ_4Ẑ_5Ẑ_7Ẑ_8Ẑ_9。（17）

**解读（阅读者补充）:** 共享边上的Z_6出现两次，因Z_6²=I而消去。乘稳定子改变代表路径，其已知±1本征值可能改变逻辑坐标的符号，稍后用副产算符记录。

<details><summary>原版段落与公式截图</summary>

![S0353 原文](assets/source_S0353_1.png)

</details>

<a id="S0355"></a>

**Source:** p.23 S0355 · [原页](original.pdf#page=23)

**Original:** as shown in Fig. 17a. We complete the first surface code cycle of the move, turning off the lower Zˆ stabilizer and measuring data qubit 6. We redefine the XˆL operator by multiplying it by Xˆ 6, giving Xˆ′ L = Xˆ 1Xˆ 2Xˆ 3Xˆ 6; (18)

**中文:** 如图17a所示，完成移动的第一个表面码周期，关闭下方Ẑ稳定子并测量数据比特6。把X̂_L乘以X̂_6，重新定义为X̂′_L=X̂_1X̂_2X̂_3X̂_6。（18）

**解读（阅读者补充）:** 扩展后的X链随孔向下延长一个数据比特；其符号需乘本轮读出的X_6。

<details><summary>原版段落与公式截图</summary>

![S0355 原文](assets/source_S0355_1.png)

</details>

图表说明 F017 已放在首次实质讨论处：[跳到图表](#F017)。

<a id="S0360"></a>

**Source:** p.23 S0360 · [原页](original.pdf#page=23)

**Original:** see Fig. 17b.

**中文:** 见图17b。

**解读（阅读者补充）:** 这一短句是式（18）后被图注隔开的正文引用，指延长后的X_L链。

<details><summary>原版段落与公式截图</summary>

![S0360 原文](assets/source_S0360_1.png)

</details>

<a id="S0361"></a>

<a id="S0362"></a>

**Source:** p.23 S0361, S0362 · [原页](original.pdf#page=23)

**Original:** We next complete the second surface code cycle of the move, turning the original qubit hole stabilizer back on. We redefine Zˆe L by multiplying it by the four Zˆ operators that make up the stabilizer that was just turned on, Zˆ 3Zˆ 4Zˆ 5Zˆ 6, giving Zˆ′ L = (Zˆ 3Zˆ 4Zˆ 5Zˆ 6) × Zˆe L = (Zˆ 3Zˆ 4Zˆ 5Zˆ 6) × (Zˆ 3Zˆ 4Zˆ 5Zˆ 7Zˆ 8Zˆ 9) = Zˆ 6Zˆ 7Zˆ 8Zˆ 9. (19)

**中文:** 接着完成移动的第二个表面码周期，重新开启原孔内的稳定子。把Ẑ_L^e乘以刚开启稳定子所含的四个Ẑ算符Ẑ_3Ẑ_4Ẑ_5Ẑ_6，再次重新定义它，得到Ẑ′_L=(Ẑ_3Ẑ_4Ẑ_5Ẑ_6)Ẑ_L^e=(Ẑ_3Ẑ_4Ẑ_5Ẑ_6)(Ẑ_3Ẑ_4Ẑ_5Ẑ_7Ẑ_8Ẑ_9)=Ẑ_6Ẑ_7Ẑ_8Ẑ_9。（19）

**解读（阅读者补充）:** 原孔边界的三个共有Z算符成对消去，留下新孔的四比特Z环；这一步将扩大的孔收回到移动后的一格孔。

<details><summary>原版段落与公式截图</summary>

![S0361 原文](assets/source_S0361_1.png)

</details>

<a id="S0363"></a>

**Source:** p.23 S0363 · [原页](original.pdf#page=23)

**Original:** The two new logical operators Zˆ′ L and Xˆ′ L are now as drawn in Fig. 17c. Note the new logical operators still share a single data qubit and commute with all the stabilizers, so these continue to define a logical qubit. The process of moving the qubit hole involves operations similar to those used for the “easy” and “difficult” initializations, so error processes are as discussed in Sect. XI.

**中文:** 两个新逻辑算符Ẑ′_L和X̂′_L现在如图17c所示。注意，它们仍然只共享一个数据量子比特，并且与所有稳定子对易，因此仍然定义一个逻辑量子比特。移动孔洞所用的操作类似“简易”和“困难”初始化，所以其错误过程按第XI节处理。

**解读（阅读者补充）:** 与所有校验对易保证算符不把态带离给定综合征子空间；两逻辑算符反对易则保证仍形成一个逻辑Pauli对。

<details><summary>原版段落与公式截图</summary>

![S0363 原文](assets/source_S0363_1.png)

</details>

<a id="P24"></a>
## 原PDF第24页


<a id="S0364"></a>

**Source:** p.24 S0364 · [原页](original.pdf#page=24)

**Original:** B. Byproduct operators

**中文:** B. 副产算符

**解读（阅读者补充）:** 副产算符记录测量随机性导致的已知逻辑符号变化，通常进入软件Pauli帧。

<a id="S0365"></a>

<a id="S0366"></a>

<a id="S0367"></a>

**Source:** p.24 S0365, S0366, S0367 · [原页](original.pdf#page=24)

**Original:** One problem that is created in the move transformation is that the extension of XˆL through multiplication by Xˆ 6 can yield an extended Xˆ′ L that differs in sign from XˆL; this will occur if the measurement outcome X6 = −1. Similarly the final Zˆ′ L can differ in sign from ZˆL, depending on the product of the two Zˆ stabilizer measurement outcomes involved in the move. Given the initial state |ψi prior to the transformation, the transformation coupled with these sign changes results in |ψi → Xˆ′pZ L Zˆ′pX L |ψ ′ i, (20) where |ψ ′ i is the desired state, which would result if there were no sign changes in the logical operators. Hence we must operate on the resulting state with the operator product Zˆ′pX L Xˆ′pZ L to regain the desired state |ψ ′ i.

**中文:** 移动变换带来的一个问题是：以X̂_6扩展X̂_L后，所得X̂′_L可能与X̂_L符号不同；测量结果X_6=−1时就会如此。同样，最终Ẑ′_L也可能与Ẑ_L符号不同，具体取决于移动中涉及的两个Ẑ稳定子测量结果之积。若变换前的初态为|ψ⟩，则变换连同这些符号改变给出：|ψ⟩→(X̂′_L)^{p_Z}(Ẑ′_L)^{p_X}|ψ′⟩。（20）这里|ψ′⟩是逻辑算符没有符号改变时本应得到的目标态。因此，须对所得态施加算符乘积(Ẑ′_L)^{p_X}(X̂′_L)^{p_Z}，才能恢复目标态|ψ′⟩。

**解读（阅读者补充）:** 纠正的算符次序与所产生副产次序相反；若忽略整体相位，Pauli帧可仅记录两个二进制指数。逻辑X的符号变化需由反对易的Z来纠正，不能把p_X误放在X副产上。

<details><summary>原版段落与公式截图</summary>

![S0365 原文](assets/source_S0365_1.png)

</details>

<a id="S0368"></a>

<a id="S0369"></a>

**Source:** p.24 S0368, S0369 · [原页](original.pdf#page=24)

**Original:** The additional bit- and phase-flip operators appearing in Eq. (20) are called “byproduct operators”. The power pX appearing in Eq. (20) is determined by whether a sign change occurred in XˆL during the move, with pX = 0(1) if a sign change did not (did) occur; the power pZ is determined similarly for sign changes in ZˆL. The byproduct operator Zˆ′ L corrects the sign of the transformed Xˆ′ L through their anti-commutation relation, and the byproduct operator Xˆ′ L similarly corrects Zˆ′ L .

**中文:** 式（20）中额外出现的比特翻转和相位翻转算符，称为“副产算符”。其中p_X由移动时X̂_L是否变号决定：不变号时p_X=0，变号时p_X=1；p_Z则由Ẑ_L是否变号同样确定。副产算符Ẑ′_L利用反对易关系修正变换后X̂′_L的符号，X̂′_L也以同样方式修正Ẑ′_L。

**解读（阅读者补充）:** 这些符号不是未知错误，而是测量记录完全确定的随机量；它们的逻辑影响可准确追踪。

<details><summary>原版段落与公式截图</summary>

![S0368 原文](assets/source_S0368_1.png)

</details>

<a id="S0370"></a>

<a id="S0371"></a>

<a id="S0372"></a>

**Source:** p.24 S0370, S0371, S0372 · [原页](original.pdf#page=24)

**Original:** We do not actually apply the byproduct operators as explicit gates; instead, we simply track these additional XˆL and ZˆL operators in the control software, as discussed in Sect. IX. These corrective operators are thus only applied when the logical qubit is measured, reversing the sign of a ZˆL measurement if that qubit has an XˆL byproduct operator, and reversing the sign of an XˆL measurement if that qubit has a ZˆL byproduct operator. Two corrective XˆLs or two corrective ZˆLs cancel, as Xˆ 2 L = Zˆ2 L = ˆIL.

**中文:** 我们不会把副产算符作为显式量子门真正施加，而是如第IX节所述，只在控制软件中追踪这些额外的X̂_L和Ẑ_L。因此，这些纠正算符只在逻辑测量时体现：若比特带有X̂_L副产，就将Ẑ_L读数反号；若带有Ẑ_L副产，就将X̂_L读数反号。两个纠正X̂_L或两个纠正Ẑ_L相互抵消，因为X̂_L²=Ẑ_L²=Î_L。

**解读（阅读者补充）:** 这是软件Pauli帧，不额外消耗物理Pauli门。经过后续非对易逻辑门时帧也需传播更新，不能只在最终读出时机械套用最初记录。

<details><summary>原版段落与公式截图</summary>

![S0370 原文](assets/source_S0370_1.png)

</details>

<a id="S0373"></a>

<a id="S0374"></a>

<a id="S0375"></a>

**Source:** p.24 S0373, S0374, S0375 · [原页](original.pdf#page=24)

**Original:** We can also look at what happens to our description of the 2D array wavefunction |ψi in terms of the stabilizer and logical qubit subspaces. Prior to the move, we have |ψi = |Qi|qLi; after the move, we have Xˆ′pZ L Zˆ′pX L |ψ ′ i = Xˆ′pZ L Zˆ′pX L |Q′ i|q ′ L i, where |Q′ i|q ′ L i is the desired state. The byproduct operators only affect the logical state, so we can write the equivalent to Eq. (20) as |qLi → Xˆ′pZ L Zˆ′pX L |q ′ Li, (21) where |q ′ L i is the desired logical state.

**中文:** 也可从稳定子子空间与逻辑量子比特子空间的角度，考察二维阵列波函数|ψ⟩的描述如何改变。移动前，|ψ⟩=|Q⟩|q_L⟩；移动后，(X̂′_L)^{p_Z}(Ẑ′_L)^{p_X}|ψ′⟩=(X̂′_L)^{p_Z}(Ẑ′_L)^{p_X}|Q′⟩|q′_L⟩，其中|Q′⟩|q′_L⟩是目标态。副产算符只作用于逻辑态，所以式（20）等价于|q_L⟩→(X̂′_L)^{p_Z}(Ẑ′_L)^{p_X}|q′_L⟩。（21）其中|q′_L⟩是所需逻辑态。

**解读（阅读者补充）:** |Q⟩与|q_L⟩表示稳定子自由度和逻辑自由度的分解，并非阵列中两组互不关联的物理比特；副产不改变稳定子综合征。

<details><summary>原版段落与公式截图</summary>

![S0373 原文](assets/source_S0373_1.png)

</details>

<a id="S0376"></a>

**Source:** p.24 S0376 · [原页](original.pdf#page=24)

**Original:** C. Multi-cell logical qubit move

**中文:** C. 逻辑量子比特移动多个单元

**解读（阅读者补充）:** 并行打开长条带可让逻辑孔在相同轮数内跨越很多单元。

<a id="S0377"></a>

<a id="S0378"></a>

**Source:** p.24 S0377, S0378 · [原页](original.pdf#page=24)

**Original:** We can easily generalize the one-cell move to a multicell move. A multi-cell move can be done in the same number of surface code clock cycles as a one-cell move, and we can translate the logical qubit hole over an unlimited number of cells. Multi-cell moves are performed

**中文:** 单单元移动很容易推广为多单元移动。多单元移动可在与单单元移动相同数量的表面码时钟周期内完成，而且可将逻辑孔平移任意数量的单元。多单元移动的实现方式……（下文续）

**解读（阅读者补充）:** 耗时由稳定子重复测量所需的码距决定，而不是简单与移动长度成正比；需要长条带各处可并行操作。

<details><summary>原版段落与公式截图</summary>

![S0377 原文](assets/source_S0377_1.png)

</details>

<a id="S0379"></a>

<a id="S0380"></a>
<a id="C021"></a>

**Source:** p.24 S0379, S0380 · [原页](original.pdf#page=24)

<a id="F018"></a>

![F018](assets/F018.png)

**Placed near:** S0379; source p.24

**Original:** FIG. 18. (Color online) Process for moving a Z-cut logical qubit hole through multiple cells, using a simplified representation where the XˆL chain is a blue (light) line linking the logical qubit holes and passing through the data qubits (open circles), and the ZˆL loop is in red (gray). The upper (gray) and lower (white) Z-cut holes enclose idle Zˆ stabilizers; the outlines of these holes have measure-X qubits on the vertices with data qubits on the edges. (a) Initial state, showing the logical operators XˆL and ZˆL, with the initial (pre-move) software-corrected Zˆ stabilizer measurement outcomes Z i s2, Zi s3 . . . Zi s,n. The Zˆ stabilizers involved in the next step are shown with thin black outlines; the jth stabilizer Zˆs,j is the stabilizer cell marked by that stabilizer’s initial measurement outcome Z i s,j . (b) Extension of ZˆL to Zˆe L, with Xˆ measurements of the isolated data qubits yielding the measurement eigenvalues X e 1 , Xe 2 , . . . Xe n−1 (data qubits filled in blue (light)). (c) Final state, with Zˆ′ L the shifted ZˆL logical operator and Xˆ′ L the extended chain for XˆL, with the Zˆ stabilizers (thin black outlines) turned back on; after waiting d surface code cycles, we establish the software-corrected final (post-move) measurement outcomes Z f s1 , Zf s2 , . . . Zf s,n−1 .

**中文:** 图18（网络版彩色）。使Z-cut逻辑孔移动多个单元的过程。采用简化表示：X̂_L链是连接两孔并穿过数据比特（空心圆）的蓝色（浅色）线，Ẑ_L环是红色（灰色）。上方灰孔和下方白孔包围空闲Ẑ稳定子；孔轮廓的顶点是测量X量子比特，边上是数据量子比特。(a) 初态，标出逻辑算符X̂_L、Ẑ_L，以及移动前经软件纠正的Ẑ稳定子测量结果Z_s2^i、Z_s3^i、…、Z_s,n^i。下一步涉及的Ẑ稳定子用黑色细轮廓表示；第j个稳定子Ẑ_s,j对应标有其初始结果Z_s,j^i的单元。(b) 把Ẑ_L扩展为Ẑ_L^e，沿X̂测量孤立数据比特，得到本征值X_1^e、X_2^e、…、X_{n−1}^e；这些数据比特填充为蓝色（浅色）。(c) 末态，Ẑ′_L是平移后的逻辑Ẑ_L，X̂′_L是延长的X̂_L链，黑色细轮廓的Ẑ稳定子已重新开启；等待d个表面码周期后，确定移动后经软件纠正的最终结果Z_s1^f、Z_s2^f、…、Z_s,n−1^f。

**解读（阅读者补充）:** 上标i、e、f标记移动前、扩展中与移动后的不同时间，不能把它们当成同一时刻的校验值。新孔位置没有开启稳定子，其余路径单元重新稳定化。

<details><summary>原版段落与公式截图</summary>

![S0379 原文](assets/source_S0379_1.png)

</details>

<a id="S0381"></a>

**Source:** p.24 S0381 · [原页](original.pdf#page=24)

**Original:** by extending the one-cell move to a contiguous strip of cells. A multi-cell move is shown in Fig. 18 for a Z-cut qubit hole, using a somewhat more abstract representation than we used in Fig. 17; we have mostly dropped identification of the individual physical qubits, but the analogy with Fig. 17 should be clear. Details for the multi-cell move are given in the figure caption and in Appendix G.

**中文:** ……就是将单单元移动扩展成一条连续的单元条带。图18以Z-cut孔展示多单元移动，其表示比图17更加抽象：大多省去了各物理量子比特的具体标识，但与图17的对应关系应当很清楚。多单元移动详情见图注和附录G。

**解读（阅读者补充）:** 抽象图中的每个单元仍代表具体四体校验；绘图简化不意味着增加非局域物理门。

<details><summary>原版段落与公式截图</summary>

![S0381 原文](assets/source_S0381_1.png)

</details>

<a id="S0382"></a>

<a id="S0383"></a>

**Source:** p.24 S0382, S0383 · [原页](original.pdf#page=24)

**Original:** Briefly, ZˆL is extended by multiplying it by all the stabilizers through which the logical qubit is to be moved, giving the extended Zˆe L : Zˆe L = (Zˆ s2Zˆ s3 . . .Zˆ s,n)ZˆL. (22) Here each stabilizer operator Zˆ sj represents the product of the four Zˆ operators on the four data qubits surrounding the jth stabilizer cell. These stabilizers are then turned off, and the four-terminal Xˆ stabilizers adjacent

**中文:** 简言之，将Ẑ_L乘以逻辑孔即将经过的所有稳定子，扩展为Ẑ_L^e=(Ẑ_s2Ẑ_s3⋯Ẑ_s,n)Ẑ_L。（22）这里每个Ẑ_sj代表包围第j个稳定子单元的四个数据比特上Ẑ算符的乘积。随后关闭这些稳定子，并将相邻的四端X̂稳定子……（接下页）

**解读（阅读者补充）:** 稳定子乘积把Z环向整条路径外边界推开；路径内部重复出现的边算符平方为I，因此消去。

<details><summary>原版段落与公式截图</summary>

![S0382 原文](assets/source_S0382_1.png)

</details>

<a id="P25"></a>
## 原PDF第25页


<a id="S0384"></a>

<a id="S0385"></a>

<a id="S0386"></a>

<a id="S0387"></a>

**Source:** p.25 S0384, S0385, S0386, S0387 · [原页](original.pdf#page=25)

**Original:** to the strip switched to three-terminal measurements. The un-stabilized data qubits in the strip are all measured along Xˆ, and XˆL is extended by multiplying it by all the Xˆ operators on these data qubits, Xˆ′ L = (Xˆ 1 . . . Xˆ n−1)XˆL. (23) We complete the move for ZˆL by then multiplying Zˆe L by all the stabilizers except the one that is in the new shifted qubit hole, Zˆ′ L = (Zˆ s1Zˆ s2 . . .Zˆ s,n−1)Zˆe L = (Zˆ s1 . . .Zˆ s,n−1)(Zˆ s2 . . .Zˆ s,n)ZˆL = Zˆ s1Zˆ s,nZˆL = Zˆ s,n (24) where we use the fact that Zˆ2 sj = ˆI and that ZˆL = Zˆ s1, i.e. the original ZˆL is just the set of four Zˆ data qubit operators that define Zˆ s1. After the move, we wait an additional d−1 surface code cycles to establish all stabilizer values in time.

**中文:** （接上页）……改为三端测量。沿X̂测量条带内所有未受稳定子约束的数据比特，再将它们的全部X̂算符乘入X̂_L，把它扩展为X̂′_L=(X̂_1⋯X̂_{n−1})X̂_L。（23）随后把Ẑ_L^e乘以除新孔所在单元以外的所有稳定子，完成Ẑ_L的移动：Ẑ′_L=(Ẑ_s1Ẑ_s2⋯Ẑ_s,n−1)Ẑ_L^e=(Ẑ_s1⋯Ẑ_s,n−1)(Ẑ_s2⋯Ẑ_s,n)Ẑ_L=Ẑ_s1Ẑ_s,nẐ_L=Ẑ_s,n。（24）这里用了Ẑ_sj²=Î，以及Ẑ_L=Ẑ_s1，即原Ẑ_L就是定义Ẑ_s1的四个数据比特Ẑ算符。移动后，再等待d−1个表面码周期，在时间上确定所有稳定子值。

**解读（阅读者补充）:** 两串稳定子中的内部项成对消去，只剩初末单元；初单元又与旧Z_L相消，留下新孔边界。与单格移动一样，测量结果的±1符号还必须计入帧。

<details><summary>原版段落与公式截图</summary>

![S0384 原文](assets/source_S0384_1.png)

</details>

<a id="S0388"></a>

**Source:** p.25 S0388 · [原页](original.pdf#page=25)

**Original:** Byproduct operators may be appear due to any sign changes that occur to the logical operators Xˆ′ L and Zˆ′ L during this move; see Appendix G for details.

**中文:** 移动期间，逻辑算符X̂′_L和Ẑ′_L的任何符号变化都可能导致副产算符出现，详情见附录G。

**解读（阅读者补充）:** X链符号来自孤立比特的X读数，Z环符号来自移动前后相关Z校验读数。已知符号不能误判为需要物理恢复的未知逻辑错误。

<details><summary>原版段落与公式截图</summary>

![S0388 原文](assets/source_S0388_1.png)

</details>

<a id="S0389"></a>

**Source:** p.25 S0389 · [原页](original.pdf#page=25)

**Original:** A completely analogous process is used to move X-cut logical qubit holes, exchanging the roles of the Xˆ and Zˆ stabilizers and measurements.

**中文:** 移动X-cut逻辑孔可用完全类似的过程，只需交换X̂和Ẑ稳定子及测量的角色。

**解读（阅读者补充）:** 对偶移动中单数据比特改在Z基测量，开放逻辑Z链延长，而环状逻辑X算符随孔移动。

<details><summary>原版段落与公式截图</summary>

![S0389 原文](assets/source_S0389_1.png)

</details>

<a id="S0390"></a>

**Source:** p.25 S0390 · [原页](original.pdf#page=25)

**Original:** We note that multi-cell moves can be done very quickly, as a very long cut can be made in just one step of the surface code cycle, and the qubit holes moved in 1 + d surface code cycles, the same as for a one-cell move. This therefore enables long-distance interaction and communication between logical qubits, a very powerful capability.

**中文:** 多单元移动可以非常快：只需表面码循环中的一个步骤就可打开很长的切口，孔洞可在1+d个表面码周期内移动，与单单元移动相同。这使逻辑量子比特间的远距离相互作用与通信成为可能，是一项非常强大的能力。

**解读（阅读者补充）:** 这种常数轮数依赖局域操作在整个路径上并行调度，以及足够的二维布线空间；并非把远距离物理CNOT直接变成一条门。

<details><summary>原版段落与公式截图</summary>

![S0390 原文](assets/source_S0390_1.png)

</details>

<a id="S0391"></a>

**Source:** p.25 S0391 · [原页](original.pdf#page=25)

**Original:** D. Errors during move transformations

**中文:** D. 移动变换期间的错误

**解读（阅读者补充）:** 本节把稳定子操纵时的时空错误追踪应用到孔洞移动。

<a id="S0392"></a>

<a id="S0393"></a>

**Source:** p.25 S0392, S0393 · [原页](original.pdf#page=25)

**Original:** In Sect. XI we discussed the handling of errors when the surface code stabilizers are being manipulated, where we focussed on errors occurring when an X-cut logical qubit is initialized in a ZˆL eigenstate. A very similar discussion applies to errors that occur during the move transformations, with some differences in the details. The data qubits that are left isolated during the move can suffer from both Zˆ and Xˆ errors; Xˆ errors have no impact, as they are erased by the single data qubit Xˆ measurements during the move. Zˆ errors will be detected by computing the product of each data qubit Xˆ measurement with its corresponding three-terminal Xˆ stabilizer measurement, and comparing this product with that stabilizer’s prior four-terminal Xˆ measurement (this is how Xˆ errors were handled in Sect. XI). Zˆ errors on the data qubits bordering the cut are detected and localized by the two Xˆ stabilizers that monitor each of these data qubits. An Xˆ error on one of these data qubits changes the sign of the solitary Zˆ stabilizer that monitors that data qubit,

**中文:** 第XI节讨论稳定子操纵中的错误处理，重点是X-cut逻辑量子比特在Ẑ_L本征态中初始化时的错误。移动变换的错误分析非常类似，细节略有不同。移动时被孤立的数据比特既可能发生Ẑ错误，也可能发生X̂错误；X̂错误没有影响，因为移动过程中的单数据比特X̂测量会将其擦除。探测Ẑ错误时，把每个数据比特的X̂测量结果与相应三端X̂稳定子测量相乘，再与该稳定子之前的四端X̂测量比较；这正是第XI节处理X̂错误的方法。切口边缘数据比特上的Ẑ错误，由各比特受到的两个X̂稳定子探测并定位。这些比特上的X̂错误会使唯一监测该比特的Ẑ稳定子反号，……（下文续）

**解读（阅读者补充）:** 本例在X基读出，故孤立比特上无害与有害错误的角色相对XI节交换；三端校验与单比特X测量重建旧四端校验。

<details><summary>原版段落与公式截图</summary>

![S0392 原文](assets/source_S0392_1.png)

</details>

<a id="S0394"></a>

**Source:** p.25 S0394 · [原页](original.pdf#page=25)

**Original:** but this error will persist in time, and can thus be distinguished from a stabilizer measurement error by waiting d surface code cycles.

**中文:** ……但这种错误会在时间上持续，因此等待d个表面码周期即可将其与稳定子测量错误区分。

**解读（阅读者补充）:** 边界上只剩一个Z校验时，空间综合征不足；持续翻转与单轮测量错误的时间结构不同。

<details><summary>原版段落与公式截图</summary>

![S0394 原文](assets/source_S0394_1.png)

</details>

<a id="S0395"></a>

**Source:** p.25 S0395 · [原页](original.pdf#page=25)

**Original:** XIV. THE BRAIDING TRANSFORMATION AND THE LOGICAL CNOT

**中文:** XIV. 编织变换与逻辑CNOT

**解读（阅读者补充）:** 本节通过逻辑Pauli算符的变换识别编织实现的纠缠门及其控制方向。

<a id="S0396"></a>

**Source:** p.25 S0396 · [原页](original.pdf#page=25)

**Original:** A braiding transformation is a particularly important type of move. A braid comprises a pair of multi-cell moves involving one of the two holes in a double-cut logical qubit. The shifted hole travels over a path that forms a closed loop in the 2D array, starting and ending in the same location, with the first move taking the hole partway around the loop, and the second move completing the loop. As with the move transformations, braids are described in terms of their effect on the logical qubit operators.

**中文:** 编织是一类特别重要的移动变换。一次编织由一对多单元移动构成，移动对象是双切口逻辑量子比特两个孔中的一个。被移动的孔沿二维阵列中一条闭合路径行进，从同一位置出发并返回：第一次移动走完闭环的一部分，第二次完成剩余部分。同移动变换一样，我们用编织对逻辑算符的作用来描述它。

**解读（阅读者补充）:** 两步移动中间要先重新稳定化，防止一次打开闭环使内部区域完全隔离；闭合孔轨迹不意味着逻辑算符一定保持不变。

<details><summary>原版段落与公式截图</summary>

![S0396 原文](assets/source_S0396_1.png)

</details>

<a id="S0397"></a>

<a id="S0398"></a>

**Source:** p.25 S0397, S0398 · [原页](original.pdf#page=25)

**Original:** Most importantly, as we shall see, the braid transformation can entangle two logical qubits, in a way that makes the braid transformation equivalent to a logical CNOT.

**中文:** 最重要的是，下面将看到编织可使两个逻辑量子比特纠缠，并使该编织变换等价于逻辑CNOT。

**解读（阅读者补充）:** 若闭环内含异类逻辑孔，原本可以收缩掉的算符环会被孔阻挡，留下作用于第二个逻辑比特的非平凡算符。

<details><summary>原版段落与公式截图</summary>

![S0397 原文](assets/source_S0397_1.png)

</details>

<a id="S0399"></a>

**Source:** p.25 S0399 · [原页](original.pdf#page=25)

**Original:** A. Braid transformation of one logical qubit

**中文:** A. 单个逻辑量子比特的编织变换

**解读（阅读者补充）:** 先在闭环内没有额外逻辑孔的情况下跟踪算符，以建立基准。

<a id="S0400"></a>

<a id="S0401"></a>

<a id="S0402"></a>

**Source:** p.25 S0400, S0401, S0402 · [原页](original.pdf#page=25)

**Original:** We begin by describing the braid transformation of a single logical qubit, using as an example the Z-cut logical qubit. In Fig. 19 we show the transformation of the XˆL operator and in Fig. 20 that of the ZˆL operator. The braid shifts the qubit hole along a path that, in this example, encloses an area containing only fully stabilized cells; we will discuss below what happens when the braid path encloses another logical qubit hole. The braid’s first move shifts the qubit hole eight cells along the path (for a general braid transformation, this can be any number of cells between one and the array distance d less than the total number of cells in the braid path).21 This move is completed before the second move is started, meaning that all the stabilizers that were switched off during the move have been turned back on (except for the last cell). After waiting d surface code cycles, to catch measurement errors during the first move, the second multi-cell move is then performed, shifting the qubit hole the remaining four cells in the path, and returning the hole to where it started. The braid cannot be completed in a single multi-cell move, as this would isolate the part of the surface code array enclosed by the braid.

**中文:** 先以Z-cut逻辑量子比特为例说明单比特编织。图19展示X̂_L的变换，图20展示Ẑ_L的变换。本例中，孔沿一条路径移动，该路径围成的区域只含完全稳定化的单元；稍后讨论路径包围另一个逻辑孔的情形。第一次移动让孔沿路径移动八个单元；对一般编织，该数可以是1到“路径单元总数减去阵列码距d”之间的任意数。[21] 第一次移动必须完成后才能开始第二次，即第一次移动中关闭的稳定子除了最后一个单元外，都已重新开启。等待d个表面码周期、捕捉第一次移动中的测量错误之后，再做第二次多单元移动，走完余下四个单元，把孔送回出发点。编织不能用一次多单元移动完成，因为那会把闭环内的表面码区域孤立出来。

**解读（阅读者补充）:** 两次移动的分割受码距约束，而非任意分割。完整闭环一次切开会产生额外边界与未保护自由度，破坏本来的逻辑描述。

<details><summary>原版段落与公式截图</summary>

![S0400 原文](assets/source_S0400_1.png)

</details>

<a id="S0427"></a>

<a id="S0428"></a>

<a id="S0429"></a>

<a id="S0430"></a>

<a id="S0431"></a>

<a id="S0432"></a>

<a id="S0433"></a>

<a id="S0434"></a>

<a id="S0435"></a>

<a id="S0436"></a>

<a id="S0437"></a>
<a id="C022"></a>

**Source:** p.27 S0427, S0428, S0429, S0430, S0431, S0432, S0433, S0434, S0435, S0436, S0437 · [原页](original.pdf#page=27)

<a id="F019"></a>

![F019](assets/F019.png)

**Placed near:** S0400; source p.27

**Original:** FIG. 19. (Color online) Braid transformation of a single Z-cut qubit in a fully-stabilized array, showing steps affecting the XˆL operator (delineated in blue (dark)). (a) Double Z-cut qubit with the logical operator XˆL, showing the three data qubits (open circles) that define the logical operator. (b) Extended opening (heavy grey) for first move in the braid. Data qubits isolated by the extension are measured in Xˆ with outcomes X e 1 , . . . , Xe 8 . (c) The XˆL operator (blue, dark) is extended to Xˆ′ L = Xˆ1 . . . Xˆ8XˆL. (d) Second move in the braid, which again involves measuring isolated data qubits in Xˆ. (e) The Xˆ′ L operator is extended to Xˆ′′ L and now includes the original chain linking the two qubit holes, and in addition a closed loop of operators. (f) The closed loop is completely stabilized by the nine Xˆ stabilizers Xˆs1 . . . Xˆs9 (blue (dark) squares). We can thus reduce the operator chain Xˆ′′ L to a chain Xˆ′′′ L that is identical to the original XˆL, other than possible sign changes. The sign changes are captured as in the multi-cell move by defining the power pX through (−1)pX ≡ X f s1X f s2 . . . Xf s9 = ±1, given by the product of all the Xˆ stabilizer measurement outcomes enclosed by the Xˆ′′ L loop. The power pX = 0(1) determines whether a ZˆL byproduct operator does not (does) appear, multiplying the final wavefunction.

**中文:** 图19（网络版彩色）。完全稳定化阵列中单个Z-cut量子比特的编织变换，展示影响X̂_L算符的步骤，X̂_L以蓝色（深色）标出。(a) 双Z-cut量子比特及其逻辑算符X̂_L，标明定义它的三个数据比特（空心圆）。(b) 第一次移动时的扩展开口，画成粗灰线；扩展后被孤立的数据比特沿X̂测量，结果为X_1^e、…、X_8^e。(c) X̂_L扩展为X̂′_L=X̂_1⋯X̂_8X̂_L。(d) 第二次移动，同样要沿X̂测量孤立数据比特。(e) X̂′_L扩展为X̂″_L，现在既含原先连接两孔的链，又含一个闭合算符环。(f) 该闭环由九个X̂稳定子X̂_s1⋯X̂_s9〔蓝色（深色）方格〕完全稳定化，因此可把X̂″_L化为与原X̂_L相同的链X̂‴_L，至多存在符号差异。与多单元移动一样，用(−1)^{p_X}≡X_s1^fX_s2^f⋯X_s9^f=±1记录符号变化，右边是X̂″_L环所包围全部X̂稳定子的测量结果之积。p_X=0（1）分别决定最终波函数前不出现（出现）Ẑ_L副产算符。

**解读（阅读者补充）:** 空环可以用内部九个X校验填满，从而收缩成原来的开放链；稳定子值不必全为+1，所以即使几何形状复原也可能有Z副产。上标f指编织后取用的校验值。

<details><summary>原版段落与公式截图</summary>

![S0427 原文](assets/source_S0427_1.png)

</details>

<a id="S0438"></a>

<a id="S0439"></a>

<a id="S0440"></a>

<a id="S0441"></a>

<a id="S0442"></a>

<a id="S0443"></a>

<a id="S0444"></a>

<a id="S0445"></a>

<a id="S0446"></a>

<a id="S0447"></a>
<a id="C023"></a>

**Source:** p.27 S0438, S0439, S0440, S0441, S0442, S0443, S0444, S0445, S0446, S0447 · [原页](original.pdf#page=27)

<a id="F020"></a>

![F020](assets/F020.png)

**Placed near:** S0400; source p.27

**Original:** (a) (b) (c) (d) (e) FIG. 20. (Color online) Braid transformation of a ZˆL operator on a single Z-cut qubit in a fully-stabilized array. (a) Double Z-cut qubit with ZˆL in red (gray); data qubits are open circles; dashed line linking the two qubit holes does not represent an operator. (b) Extended opening (solid red (gray) loop) for first move in the braid. The pre-move Zˆ stabilizer outcomes Z i s2, . . . , Zi s9 are all equal to ±1. The Zˆe L operator (solid red (gray) loop) is extended from ZˆL, Zˆe L ≡ Zˆs2 . . .Zˆs9ZˆL. (c) The extended opening is closed up by turning on the stabilizers Zˆs1, . . . , Zˆs8, and waiting d surface code cycles to obtain the error-corrected outcomes Z e s1, . . . , Ze s8. The new Zˆ′ L operator is the red (gray) loop formed by four data qubit Zˆ operators, equal to Zˆ′ L = (Zˆs1 . . .Zˆs8)(Zˆs2 . . .Zˆs9)ZˆL. (d) Second move in the braid, which involves extending Zˆ′ L to Zˆe ′ L , using the associated Zˆ stabilizer outcomes. (e) The final Zˆ′′ L is a closed loop of four data qubit operators identical to the original ZˆL. Zˆ′′ L may differ in sign with respect to ZˆL, captured by defining (−1)pZ ≡ (Z f s9 . . . Zf s12)(Z i s10 . . . Zi s13)(Z f s1 . . . Zf s8 )(Z i s2 . . . Zi s9) = ±1. The power pZ determines whether an XˆL byproduct operator appears, multiplying the final wavefunction.

**中文:** 图20（网络版彩色）。完全稳定化阵列中单个Z-cut比特的Ẑ_L算符编织变换。(a) 双Z-cut比特，Ẑ_L为红色（灰色），数据比特为空心圆；连接两孔的虚线不表示算符。(b) 第一次移动的扩展开口用红色（灰色）实线环表示；移动前Ẑ稳定子结果Z_s2^i、…、Z_s9^i均为±1。由Ẑ_L扩展得到红色实线环Ẑ_L^e≡Ẑ_s2⋯Ẑ_s9Ẑ_L。(c) 开启稳定子Ẑ_s1、…、Ẑ_s8以关闭扩展开口，并等待d个表面码周期，取得纠错后的结果Z_s1^e、…、Z_s8^e。新算符Ẑ′_L为四个数据比特Ẑ算符组成的红色环，等于(Ẑ_s1⋯Ẑ_s8)(Ẑ_s2⋯Ẑ_s9)Ẑ_L。(d) 第二次移动，利用相关Ẑ稳定子结果，把Ẑ′_L扩展为Ẑ_L^{e′}。(e) 最终Ẑ″_L是由四个数据比特算符构成的闭环，与原Ẑ_L相同，但符号可能不同。定义(−1)^{p_Z}≡(Z_s9^f⋯Z_s12^f)(Z_s10^i⋯Z_s13^i)(Z_s1^f⋯Z_s8^f)(Z_s2^i⋯Z_s9^i)=±1来记录差异；p_Z决定最终波函数前是否出现X̂_L副产算符。

**解读（阅读者补充）:** S0438中的(a)–(e)是本图面板标记。两段移动都涉及扩环与缩环，几何闭合不消除由不同时刻校验结果带来的随机符号；Z符号由X副产补偿。原图中间步骤的e与最终f指取值阶段不同。

<details><summary>原版段落与公式截图</summary>

![S0438 原文](assets/source_S0438_1.png)
![S0438 原文](assets/source_S0438_2.png)

</details>

<a id="S0403"></a>

**Source:** p.25 S0403 · [原页](original.pdf#page=25)

**Original:** As can be seen in Figs. 19 and 20, the braid transforms the two logical operators XˆL and ZˆL in somewhat different ways. The XˆL operator for this qubit is a chain

**中文:** 如图19、20所示，编织对两个逻辑算符X̂_L与Ẑ_L的变换方式有些不同。该量子比特的X̂_L是由……（接下页）

**解读（阅读者补充）:** 下一页说明开放X链随轨迹延长，而Z环只随孔运输；两种拓扑形状的区别是CNOT的基础。

<details><summary>原版段落与公式截图</summary>

![S0403 原文](assets/source_S0403_1.png)

</details>

<a id="S0404"></a>

**Source:** p.25 S0404 · [原页](original.pdf#page=25)

**Original:** 21 Moving the hole so that after this move it ends up less than d cells from the start point would effectively reduce the array distance, and thus reduce the fault tolerance during the braid transformation.

**中文:** [21] 若第一次移动后，孔距出发点不足d个单元，就会有效降低阵列码距，从而降低编织过程的容错性。

**解读（阅读者补充）:** 孔与其路径起点过近会形成短的有害逻辑路径；即使门的形式正确，也可能失去预期的错误抑制。

<details><summary>原版段落与公式截图</summary>

![S0404 原文](assets/source_S0404_1.png)

</details>

<a id="P26"></a>
## 原PDF第26页


<a id="S0405"></a>

<a id="S0406"></a>

**Source:** p.26 S0405, S0406 · [原页](original.pdf#page=26)

**Original:** of three data qubit Xˆ operators linking the two holes (Fig. 19a). As shown in Fig. 19b-e, this operator is extended in each of the moves, such that after the second move, the Xˆ′′ L operator in Fig. 19e includes the original chain of three data qubit operators in addition to a closed loop of Xˆ operators, Xˆ loop = Xˆ 1 . . . Xˆ 12. This closed loop encloses only fully stabilized cells, with stabilizers Xˆ s1, Xˆ s2 . . . Xˆ s9, so Xˆ loop = Xˆ s1 . . . Xˆ s9. The quiescent state |ψi is necessarily an eigenstate of Xˆ loop, with eigenvalue given by the measurement outcomes of the enclosed stabilizers, Xloop = Xs1 . . . Xs9. Another way to understand this is that the closed loop of operators Xˆ loop can be deformed through all the enclosed Xˆ stabilizers, leaving only a product of measurement outcomes.

**中文:** （接上页）……连接两孔的三个数据比特X̂算符组成的链（图19a）。图19b–e展示每次移动如何将其延长：第二次移动后，图19e中的X̂″_L除了原有的三个算符链，还包含一个闭合X̂环，X̂_loop=X̂_1⋯X̂_12。该闭环只包围完全稳定化的单元，内部稳定子为X̂_s1、X̂_s2、…、X̂_s9，因此X̂_loop=X̂_s1⋯X̂_s9。静止态|ψ⟩必为X̂_loop本征态，其本征值由所包围稳定子的测量结果给出：X_loop=X_s1⋯X_s9。另一种理解是：可将X̂_loop闭环穿过其内部所有X̂稳定子来变形，最后仅剩测量结果的乘积。

**解读（阅读者补充）:** 闭环是稳定子乘积时，在给定综合征子空间内只相当于已知±1，因而不构成额外逻辑门。收缩环时需保留这个符号。

<details><summary>原版段落与公式截图</summary>

![S0405 原文](assets/source_S0405_1.png)

</details>

<a id="S0407"></a>

**Source:** p.26 S0407 · [原页](original.pdf#page=26)

**Original:** The ZˆL operator is the loop of physical qubit Zˆ operators that encloses the lower qubit hole. As shown in Fig. 20, the braid transformation alternately extends and then collapses the operator loop that surrounds the Z-cut hole, once for each of the two moves; other than sign changes from Zˆ stabilizers that the loop passes over, the final ZˆL loop is the same as the initial loop. The difference between the transformation of XˆL and ZˆL is the key to how the braid acts as a CNOT.

**中文:** Ẑ_L则是包围下方孔的物理比特Ẑ算符环。如图20，编织的两次移动各将包围Z-cut孔的算符环先扩展、再收缩；除了环跨过的Ẑ稳定子带来的符号变化，最终Ẑ_L环与初始环相同。X̂_L与Ẑ_L变换的差异，是编织能够充当CNOT的关键。

**解读（阅读者补充）:** 闭合Z环不会拖出绕另一孔的开放尾部，开放X链则可能留下额外闭环。是否留下非平凡逻辑作用取决于环内有无未稳定化的孔。

<details><summary>原版段落与公式截图</summary>

![S0407 原文](assets/source_S0407_1.png)

</details>

<a id="S0408"></a>

<a id="S0409"></a>

**Source:** p.26 S0408, S0409 · [原页](original.pdf#page=26)

**Original:** Details of the braid transformation involving just one logical qubit are given in the captions for Figs. 19 and 20, with a discussion of the sign changes and byproduct operators given in Appendix H. Note that in Figs. 19 and 20, while we separate the actions that affect the XˆL operator from those that affect ZˆL, all Xˆ measurements of the isolated data qubits and measurements of the Zˆ stabilizers are performed as part of the braid, independent of what logical operators are involved in the transformation, just as they are for the one-cell and multi-cell moves.

**中文:** 仅涉及单个逻辑量子比特的编织详情见图19、20图注，符号变化和副产算符的讨论见附录H。注意，虽然图19、20把影响X̂_L与影响Ẑ_L的动作分开绘出，但所有孤立数据比特的X̂测量及Ẑ稳定子测量都是编织过程的一部分，与变换中涉及哪些逻辑算符无关；单单元和多单元移动也一样。

**解读（阅读者补充）:** 算符图是同一物理过程的不同分析视角，不能因只分析X_L就省略Z校验及其错误追踪。

<details><summary>原版段落与公式截图</summary>

![S0408 原文](assets/source_S0408_1.png)

</details>

<a id="S0410"></a>

**Source:** p.26 S0410 · [原页](original.pdf#page=26)

**Original:** B. Braiding two qubits

**中文:** B. 编织两个量子比特

**解读（阅读者补充）:** 闭合路径中若含异类逻辑孔，新增算符环不能完全收缩为稳定子。

<a id="S0411"></a>

<a id="S0412"></a>

**Source:** p.26 S0411, S0412 · [原页](original.pdf#page=26)

**Original:** We now turn to the less trivial situation where the braid path encloses another logical qubit hole. The easiest way to understand this is to examine how operators on the two logical qubits are transformed by the braid. The two-qubit operators will be outer products of the single-qubit operators XˆL, ZˆL and ˆIL. The YˆL operator is the product of ZˆL and XˆL, and its transformation can be understood in terms of the XˆL and ZˆL transformations.

**中文:** 现在转向更不平凡的情形：编织路径包围另一个逻辑孔。最容易的理解方法是考察两个逻辑量子比特上的算符如何被编织变换。双量子比特算符是单比特算符X̂_L、Ẑ_L与Î_L的张量积。Ŷ_L是Ẑ_L和X̂_L的乘积，因此其变换可由X̂_L和Ẑ_L的变换理解。

**解读（阅读者补充）:** 原文称outer products，这里按其实际运算译为张量积。本文写Ŷ=−iσ_y=ZX，但按通常σ_y矩阵该等式存在符号疑点；本节推导应跟随文中ZX的实际代数，不自行替换为σ_y。

<details><summary>原版段落与公式截图</summary>

![S0411 原文](assets/source_S0411_1.png)

</details>

<a id="S0413"></a>

**Source:** p.26 S0413 · [原页](original.pdf#page=26)

**Original:** We quickly review two-qubit operators, using as an example XˆL⊗ZˆL. We write the two-qubit logical state as |aLbLi, where |aLi represents the state of the first logical qubit and |bLi that of the second qubit. The notation XˆL ⊗ ZˆL means that XˆL acts on the first qubit state |aLi, and ZˆL acts on the second qubit state |bLi. Using the eigenstates |gLi and |eLi as basis states, the outer product XˆL ⊗ZˆL can be represented in the standard twoqubit basis |gLgLi, |gLeLi, |eLgLi, |eLeLi by the 4 × 4

**中文:** 以X̂_L⊗Ẑ_L为例，快速回顾双量子比特算符。将逻辑态写为|a_Lb_L⟩，其中|a_L⟩为第一个逻辑比特的态，|b_L⟩为第二个。X̂_L⊗Ẑ_L表示X̂_L作用于|a_L⟩，Ẑ_L作用于|b_L⟩。以|g_L⟩、|e_L⟩为基，在标准双比特基|g_Lg_L⟩、|g_Le_L⟩、|e_Lg_L⟩、|e_Le_L⟩下，该张量积可由下列4×4矩阵表示：

**解读（阅读者补充）:** 前一个张量因子对应第一个比特，后一个因子对应第二个。固定这一顺序，是后面确定CNOT方向的前提。

<details><summary>原版段落与公式截图</summary>

![S0413 原文](assets/source_S0413_1.png)

</details>

<a id="S0414"></a>

<a id="S0415"></a>

<a id="S0416"></a>

<a id="S0417"></a>

<a id="S0418"></a>

<a id="S0419"></a>

<a id="S0420"></a>

**Source:** p.26 S0414, S0415, S0416, S0417, S0418, S0419, S0420 · [原页](original.pdf#page=26)

**Original:** matrix XˆL ⊗ ZˆL = 0 1 1 0 ⊗ 1 0 0 −1 =   0 0 1 0 0 0 0 −1 1 0 0 0 0 −1 0 0   . (25)

**中文:** X̂_L⊗Ẑ_L=[[0,1],[1,0]]⊗[[1,0],[0,−1]]=[[0,0,1,0],[0,0,0,−1],[1,0,0,0],[0,−1,0,0]]。（25）

**解读（阅读者补充）:** X交换第一个比特的g/e；第二个比特为e时Z给负号，所以矩阵的第二、第四列带有负元素。

<details><summary>原版段落与公式截图</summary>

![S0414 原文](assets/source_S0414_1.png)

</details>

<a id="S0421"></a>

**Source:** p.26 S0421 · [原页](original.pdf#page=26)

**Original:** We will see that the braid transforms each two-qubit operator into some other two-qubit operator, with the outcome depending on the particular pair of operators, and on the order in which their product is formed (so that e.g. XˆL ⊗ ZˆL does not transform the same way as ZˆL ⊗ XˆL). The outcome of a braid also depends on what types of qubits we are braiding together; we focus here on braiding a Z-cut qubit through an X-cut qubit, as shown in Fig. 21. As we will see, only a braid between a Z-cut and an X-cut qubit yields an operator transformation that is equivalent to a logical CNOT. It is not possible to obtain the desired CNOT transformations when braiding two Z-cut qubits together, or two X-cut qubits; we discuss these situations in Sect. XIV D.

**中文:** 下面将看到，编织把每个双量子比特算符变为另一个双量子比特算符，结果取决于具体的算符对，以及形成其乘积时的排列次序；例如X̂_L⊗Ẑ_L与Ẑ_L⊗X̂_L的变换不同。结果也取决于被编织量子比特的类型。这里重点讨论图21所示：把Z-cut量子比特编织穿过X-cut量子比特。只有Z-cut与X-cut之间的编织，才产生等价于逻辑CNOT的算符变换。将两个Z-cut或两个X-cut直接编织在一起，不能得到所需的CNOT变换；XIV D节将讨论这些情形。

**解读（阅读者补充）:** 这里的次序主要指张量因子对应的比特顺序，并非说不同物理比特的Pauli算符不对易。直接异类编织的Z-cut是控制、X-cut是目标。

<details><summary>原版段落与公式截图</summary>

![S0421 原文](assets/source_S0421_1.png)

</details>

<a id="S0453"></a>

<a id="S0454"></a>

<a id="S0455"></a>

<a id="S0456"></a>

<a id="S0457"></a>

<a id="S0458"></a>
<a id="C024"></a>

**Source:** p.28 S0453, S0454, S0455, S0456, S0457, S0458 · [原页](original.pdf#page=28)

<a id="F021"></a>

![F021](assets/F021.png)

**Placed near:** S0421; source p.28

**Original:** FIG. 21. (Color online) A braid on a Z-cut qubit, where the lower Z-cut hole of the qubit is braided around the upper X-cut hole of an X-cut qubit. The braid’s effect on the XˆL1 operator on Z-cut qubit 1 is displayed. (a) Z-cut qubit (above) and X-cut qubit (below) with corresponding logical operators; data qubits are shown as open circles. (b) Extension for first move in braid, where data qubits are measured along Xˆ, with measurement outcomes X e 1 , Xe 2 , . . . Xe 8 . (c) XˆL1 operator is extended in length to Xˆ′ L1. (d) Extension for second move in braid, where data qubits are measured along Xˆ with measurement outcomes X e 9 , . . . Xe 12. (e) Xˆ′′ L1 operator is extended in length, comprising the original chain plus a closed loop of data qubit operators, the loop enclosing the upper hole of the X-cut qubit. (f) The loop part of the Xˆ′′ L1 operator is moved through the enclosed stabilized cells, leaving a loop of Xˆ data qubit operators that is equal to XˆL2 on the second qubit, with XˆL1 unchanged from before the braid (other than possible sign changes). (a) (b) (c)

**中文:** 图21（网络版彩色）。Z-cut量子比特的编织：其下方Z-cut孔绕X-cut量子比特的上方X-cut孔运动。图中展示编织对Z-cut比特1的X̂_L1算符的作用。(a) 上方Z-cut比特与下方X-cut比特及其相应逻辑算符；数据比特为空心圆。(b) 第一次移动的扩展，数据比特沿X̂测量，结果为X_1^e、X_2^e、…、X_8^e。(c) X̂_L1延长为X̂′_L1。(d) 第二次移动的扩展，数据比特沿X̂测量，结果为X_9^e、…、X_12^e。(e) X̂″_L1继续延长，由原链及一个数据比特算符闭环组成，该环包围X-cut比特的上孔。(f) 将X̂″_L1的环部分穿过内部稳定化单元，留下一个等于第二比特X̂_L2的数据比特X̂环；X̂_L1则保持编织前的形式，至多符号改变。

**解读（阅读者补充）:** 重点观察(f)中不能再收缩穿过X-cut孔的X环，它就是被诱导的目标逻辑X。源片段末尾混入下一图(a)、(b)、(c)面板标记，属于排版标签，不是图21正文。

<details><summary>原版段落与公式截图</summary>

![S0453 原文](assets/source_S0453_1.png)

</details>

<a id="S0422"></a>

<a id="S0423"></a>

<a id="S0424"></a>

**Source:** p.26 S0422, S0423, S0424 · [原页](original.pdf#page=26)

**Original:** In Fig. 21, the Z-cut qubit is in the upper part of the figure, with the braid moving the lower Z-cut hole of this qubit around a closed loop. The X-cut qubit is in the lower part of the figure, with the braid taking the Z-cut hole between the two X-cut holes, enclosing the upper X-cut hole in the braid loop. As we will work out later, proving that a braid is equivalent to a CNOT only involves showing that four of the sixteen possible twoqubit operator combinations transform correctly; these are XˆL ⊗ ˆIL, ˆIL ⊗XˆL, ZˆL ⊗ ˆIL and ˆIL ⊗ZˆL. The transformations for all the other two-qubit combinations of XˆL, ZˆL and ˆIL can be constructed from these four. Here we give a brief outline of these transformations, with details given in Appendix I.

**中文:** 图21上方是Z-cut量子比特，编织使其下孔沿闭合回路运动；下方是X-cut量子比特，运动的Z-cut孔从它的两个X-cut孔之间穿过，让编织回路包围上方X-cut孔。稍后将证明：要证明编织等价于CNOT，只需验证16种可能的双量子比特算符组合中的四种正确变换，即X̂_L⊗Î_L、Î_L⊗X̂_L、Ẑ_L⊗Î_L和Î_L⊗Ẑ_L。其他所有X̂_L、Ẑ_L、Î_L的双比特组合变换，都可由这四种构造。这里简述这些变换，详情见附录I。

**解读（阅读者补充）:** 这四项生成整个双比特Pauli代数。保留算符乘法关系及符号，就能由生成元的共轭作用确定门的全部作用。

<details><summary>原版段落与公式截图</summary>

![S0422 原文](assets/source_S0422_1.png)

</details>

<a id="S0425"></a>

<a id="S0426"></a>

**Source:** p.26 S0425, S0426 · [原页](original.pdf#page=26)

**Original:** XˆL1 ⊗ ˆIL2 → XˆL1 ⊗ XˆL2: Figure 21 shows the transformation of XˆL1 on the first, Z-cut qubit, with no operation (ˆIL2) on the second qubit. As with the empty loop braid, the extension of XˆL1 operator chain in the two moves creates an operator Xˆ′′ L1 that comprises a closed loop of Xˆ operators in addition to the original operator chain XˆL1. The loop encloses the X-cut qubit’s upper hole. For the empty loop braid, we could move the loop through all the enclosed cells, as these were all stabilized, so the loop operator resolved to a simple product of measurement outcomes. Here, we cannot do this, as the X-cut hole is inside the loop and is not stabilized; instead, we can transform the loop through each stabilized cell, until it wraps tightly around the X-cut hole. This loop of Xˆ operators is then equivalent to XˆL2, a logical Xˆ operation on the second qubit. The remaining chain of operators in Xˆ′′′ L1 is the same as the original XˆL1 chain prior to the braid. We see therefore that the braid takes XˆL1 on the first qubit and ˆIL2 on the second qubit to XˆL1 on the first qubit and XˆL2 on the second qubit, i.e. XˆL1 ⊗ ˆIL2 → XˆL1 ⊗ XˆL2, (26)

**中文:** X̂_L1⊗Î_L2→X̂_L1⊗X̂_L2：图21展示第一个Z-cut比特上的X̂_L1如何变换，第二个比特起初不施加操作（Î_L2）。同内部为空的编织一样，两次移动延长X̂_L1链，得到X̂″_L1，它由原链X̂_L1与额外的X̂闭环组成。该环包围X-cut比特的上孔。对于空回路，内部单元都已稳定化，因而可以把环穿过全部单元，化为测量结果的乘积；现在不能这样做，因为环内含一个未稳定化的X-cut孔。我们只能把环穿过各稳定化单元，直到紧贴X-cut孔。这个X̂环正好等价于第二个比特上的X̂_L2，即逻辑X̂操作。X̂‴_L1中余下的链与编织前的原链X̂_L1相同。因此，编织将第一比特上的X̂_L1与第二比特上的Î_L2，变成第一比特上的X̂_L1与第二比特上的X̂_L2，即X̂_L1⊗Î_L2→X̂_L1⊗X̂_L2。（26）

**解读（阅读者补充）:** 这是CNOT中控制X向目标传播的规则。被包围的孔使新增闭环成为逻辑X_L2而非稳定子乘积；所有可变形步骤只额外贡献已知符号。

<details><summary>原版段落与公式截图</summary>

![S0425 原文](assets/source_S0425_1.png)

</details>

<a id="P27"></a>
## 原PDF第27页


图表说明 F019 已放在首次实质讨论处：[跳到图表](#F019)。

图表说明 F020 已放在首次实质讨论处：[跳到图表](#F020)。

<a id="S0448"></a>

<a id="S0449"></a>

**Source:** p.27 S0448, S0449 · [原页](original.pdf#page=27)

**Original:** with details provided in Appendix I. ˆIL1 ⊗ XˆL2 → ˆIL1 ⊗ XˆL2: Figure 22 shows the braid transformation of ˆIL1 on the first Z-cut qubit with XˆL2 on the second X-cut qubit. Braiding the Z-cut qubit hole through the X-cut qubit does not generate any chains of operators from either qubit that wrap around or otherwise interact with the other qubit, so the braid transformation in this case does nothing (other than sign changes). Hence we find ˆIL1 ⊗ XˆL2 → ˆIL1 ⊗ XˆL2 (27) (details and sign changes in Appendix I).

**中文:** 式（26）的详情见附录I。Î_L1⊗X̂_L2→Î_L1⊗X̂_L2：图22展示第一个Z-cut比特上的Î_L1与第二个X-cut比特上的X̂_L2如何被编织变换。把Z-cut孔编织穿过X-cut比特，不会在任一比特上产生绕住另一比特或与之发生其他相互作用的算符链，因此除了符号变化，该编织无任何作用。于是Î_L1⊗X̂_L2→Î_L1⊗X̂_L2。（27）详情和符号变化见附录I。

**解读（阅读者补充）:** 这是目标X不反向传播到控制的规则。X-cut的X_L本来就是环；该环不会因另一孔通过而留下作用于它的额外链。

<details><summary>原版段落与公式截图</summary>

![S0448 原文](assets/source_S0448_1.png)

</details>

<a id="S0450"></a>

<a id="S0451"></a>

<a id="S0452"></a>

**Source:** p.27 S0450, S0451, S0452 · [原页](original.pdf#page=27)

**Original:** ˆIL1 ⊗ ZˆL2 → ZˆL1 ⊗ ZˆL2: Figure 23 shows the transformation of ˆIL1 on the first Z-cut qubit and ZˆL2 on the second X-cut qubit. In Fig. 23b, ZˆL2 is extended as shown in the figure, by multiplying it by the Zˆ stabilizers outlined by the dashed boxes. The first qubit’s hole is then moved through the path left open by the extension of ZˆL2 (Fig. 23c). ZˆL2 is then multiplied by all the stabilizers shown in the dashed boxes (Fig. 23d), leaving behind a loop of Zˆ operators surrounding the first qubit’s hole, a loop that is exactly a ZˆL1 operation on the first Z-cut qubit, as well as the original ZˆL2 on qubit 2, unchanged from prior to the braid (other than possible sign

**中文:** Î_L1⊗Ẑ_L2→Ẑ_L1⊗Ẑ_L2：图23展示第一个Z-cut比特上的Î_L1与第二个X-cut比特上的Ẑ_L2的变换。图23b中，将Ẑ_L2乘以虚线框出的Ẑ稳定子，如图将其延伸。然后将第一个比特的孔移过延伸Ẑ_L2所留下的通道（图23c）。随后把Ẑ_L2乘以图23d虚线框内全部稳定子，便留下一圈包围第一个比特孔洞的Ẑ算符；这恰好是第一Z-cut比特上的Ẑ_L1操作，同时第二比特上的原Ẑ_L2恢复编织前的形式，至多……（接下页）

**解读（阅读者补充）:** 第二比特的开放Z链为移动孔让路后再收回，必然在该孔旁留下Z环；这正是目标Z向控制传播的CNOT规则。

<details><summary>原版段落与公式截图</summary>

![S0450 原文](assets/source_S0450_1.png)

</details>

<a id="S0469"></a>
<a id="C026"></a>

**Source:** p.29 S0469 · [原页](original.pdf#page=29)

<a id="F023"></a>

![F023](assets/F023.png)

**Placed near:** S0450; source p.29

**Original:** FIG. 23. (Color online) Braid transformation of IˆL1 ⊗ ZˆL2. (a) Prior to the move, displaying IˆL1 on qubit 1 and ZˆL2 on qubit 2. Data qubits are shown as open circles where relevant. (b) The ZˆL2 operator is extended by multiplying it by a set of stabilizers (dotted boxes), resulting in the heavy red (gray) line that is equivalent to the original ZˆL2, with the exception of possible sign changes. (c) Qubit 1’s hole is moved through the path opened up by extending ZˆL2. (d) ZˆL2 is moved back to its original form, leaving behind a loop of Zˆ physical qubit operators that comprise a ZˆL1 operator on qubit 1.

**中文:** 图23（网络版彩色）。Î_L1⊗Ẑ_L2的编织变换。(a) 移动之前，显示比特1上的Î_L1与比特2上的Ẑ_L2，相关数据比特为空心圆。(b) 将Ẑ_L2乘以一组稳定子（点线框），得到粗红色（灰色）线表示的扩展算符，除可能变号外与原Ẑ_L2等价。(c) 将比特1的孔移过扩展Ẑ_L2所打开的通道。(d) 使Ẑ_L2恢复原形，留下一个物理比特Ẑ算符环，构成比特1上的Ẑ_L1算符。

**解读（阅读者补充）:** 看(b)与(d)的差异：开放Z链为了不穿过移动孔而绕开，复原后多出的包孔Z环不能消去，因此产生控制上的Z_L1。

<details><summary>原版段落与公式截图</summary>

![S0469 原文](assets/source_S0469_1.png)

</details>

<a id="P28"></a>
## 原PDF第28页


图表说明 F021 已放在首次实质讨论处：[跳到图表](#F021)。

<a id="S0459"></a>

<a id="S0460"></a>
<a id="C025"></a>

**Source:** p.28 S0459, S0460 · [原页](original.pdf#page=28)

<a id="F022"></a>

![F022](assets/F022.png)

**Placed near:** S0459; source p.28

**Original:** (d) ˆ FIG. 22. (Color online) (a)-(d) Illustration of the braid transformation of the IˆL1 ⊗ XˆL2 operator product. After the move, there is no net change of either operator.

**中文:** 图22（网络版彩色）。(a)–(d)展示算符乘积Î_L1⊗X̂_L2的编织变换。移动结束后，两算符都没有净变化。

**解读（阅读者补充）:** 源片段S0459是(d)及帽号等图内排版残片。目标的闭合X_L2环在整个过程保持其逻辑类型，没有新增作用在第一个比特上的算符。

<details><summary>原版段落与公式截图</summary>

![S0459 原文](assets/source_S0459_1.png)
![S0459 原文](assets/source_S0459_2.png)

</details>

<a id="S0461"></a>

<a id="S0462"></a>

**Source:** p.28 S0461, S0462 · [原页](original.pdf#page=28)

**Original:** changes). The braid therefore performs the transformation ˆIL1 ⊗ ZˆL2 → ZˆL1 ⊗ ZˆL2. (28)

**中文:** （接上页）……存在符号变化。因此编织执行变换Î_L1⊗Ẑ_L2→Ẑ_L1⊗Ẑ_L2。（28）

**解读（阅读者补充）:** 这是上页图23正文的结尾；额外Z_L1来自Z_L2开放链绕过移动孔后留下的闭环。

<details><summary>原版段落与公式截图</summary>

![S0461 原文](assets/source_S0461_1.png)

</details>

<a id="S0463"></a>

**Source:** p.28 S0463 · [原页](original.pdf#page=28)

**Original:** ZˆL1 ⊗ ˆIL2 → ZˆL1 ⊗ ˆIL2: Finally we consider the braid transformation of ZˆL1 on the first qubit with ˆIL2 on the second qubit. Braiding the first qubit hole through the second qubit drags the loop of Zˆ operators along as it did for the empty loop braid, but as the loop preserves its closed form during the two moves, it does not generate a chain or loop of operators that can act on the second qubit, so the braid transformation does nothing (other than sign changes). Hence we find ZˆL1 ⊗ ˆIL2 → ZˆL1 ⊗ ˆIL2. (29)

**中文:** Ẑ_L1⊗Î_L2→Ẑ_L1⊗Î_L2：最后考察第一比特上的Ẑ_L1与第二比特上的Î_L2。把第一比特的孔编织穿过第二比特时，Ẑ算符环会像空回路编织时一样被拖动，但该环在两次移动中始终保持闭合，因此不会产生能作用于第二比特的算符链或环。所以除了符号变化，编织无任何作用，得到Ẑ_L1⊗Î_L2→Ẑ_L1⊗Î_L2。（29）

**解读（阅读者补充）:** 这是控制Z保持不变的规则，与控制X会传播到目标形成对照；原因是控制的Z_L为随孔运输的闭环。

<details><summary>原版段落与公式截图</summary>

![S0463 原文](assets/source_S0463_1.png)

</details>

<a id="S0464"></a>

<a id="S0465"></a>

**Source:** p.28 S0464, S0465 · [原页](original.pdf#page=28)

**Original:** In general, a braid transformation leaves logical operators that are built from closed loops of data qubit operators unchanged, and there is no braid-induced interaction with the other qubit hole. By contrast, logical operators that are built from open chains of data qubit

**中文:** 一般来说，由闭合数据比特算符环构成的逻辑算符，在编织后保持不变，不会因编织而与另一比特的孔发生相互作用。相反，由连接两孔的开放数据比特算符……（下文续）

**解读（阅读者补充）:** 这里不变允许已知的符号变化；几何上闭环只随孔运输，开放链则可能拖出围绕另一孔的新环。

<details><summary>原版段落与公式截图</summary>

![S0464 原文](assets/source_S0464_1.png)

</details>

<a id="S0466"></a>

**Source:** p.28 S0466 · [原页](original.pdf#page=28)

**Original:** operators linking the two qubit holes end up leaving a loop of operators surrounding the other qubit hole. The different braid outcomes arise because the first logical qubit is a Z-cut qubit, for which the XˆL operator is an open chain that interacts with the second qubit, while the second logical qubit is an X-cut qubit, for which the ZˆL operator is an open chain that interacts with the first qubit.

**中文:** ……链构成的逻辑算符，最终会留下一个包围另一孔的算符环。出现不同编织结果，是因为第一逻辑比特为Z-cut，其X̂_L是与第二比特相互作用的开放链；第二逻辑比特为X-cut，其Ẑ_L则是与第一比特相互作用的开放链。

**解读（阅读者补充）:** 控制X向目标传播、目标Z向控制传播，两者来自不同类型比特的开放链，因此给出具有确定方向的CNOT。

<details><summary>原版段落与公式截图</summary>

![S0466 原文](assets/source_S0466_1.png)

</details>

<a id="S0467"></a>

**Source:** p.28 S0467 · [原页](original.pdf#page=28)

**Original:** The braid is made of two move transformations that induce sign changes in the first qubit’s logical operators, which appear as qubit 1 byproduct logical operators XˆL1 and ZˆL1 acting on the surface code wavefunction, as was discussed for the one-cell and multi-cell moves. The braid transformation also generates sign changes in the second qubit’s logical operators, even though that qubit is not displaced during the braid. These sign changes generate qubit 2 byproduct logical operators XˆL2 and ZˆL2 acting on the wavefunction. Details regarding the byproduct operators are given in Appendix I.

**中文:** 编织由两次移动组成，它们使第一比特的逻辑算符产生符号变化；如单单元和多单元移动所述，这表现为作用于表面码波函数的第一比特副产逻辑算符X̂_L1与Ẑ_L1。尽管第二比特在编织中没有移动，它的逻辑算符也会产生符号变化，进而产生作用于波函数的第二比特副产逻辑算符X̂_L2与Ẑ_L2。详情见附录I。

**解读（阅读者补充）:** 是否移动孔不是是否需要帧更新的判据；第二比特的逻辑链同样经稳定子变形，所以两比特的Pauli帧都应更新。

<details><summary>原版段落与公式截图</summary>

![S0467 原文](assets/source_S0467_1.png)

</details>

<a id="S0468"></a>

**Source:** p.28 S0468 · [原页](original.pdf#page=28)

**Original:** We now turn to a discussion of the CNOT gate, and make clear why the transformations we have detailed ac-

**中文:** 接下来讨论CNOT门，并说明我们详细给出的这些变换为何确实……（接下页）

**解读（阅读者补充）:** 下一页把编织的四条生成元规则与标准CNOT共轭规则逐一对照。

<details><summary>原版段落与公式截图</summary>

![S0468 原文](assets/source_S0468_1.png)

</details>

<a id="P29"></a>
## 原PDF第29页


图表说明 F023 已放在首次实质讨论处：[跳到图表](#F023)。

<a id="S0470"></a>

**Source:** p.29 S0470 · [原页](original.pdf#page=29)

**Original:** tually identify the braid as a CNOT between two logical qubits.

**中文:** （接上页）……表明编织就是两个逻辑量子比特间的CNOT。

**解读（阅读者补充）:** 结论依赖完整的四条Pauli生成元变换，并需处理所有已知测量符号。

<details><summary>原版段落与公式截图</summary>

![S0470 原文](assets/source_S0470_1.png)

</details>

<a id="S0471"></a>

**Source:** p.29 S0471 · [原页](original.pdf#page=29)

**Original:** C. The CNOT gate

**中文:** C. CNOT门

**解读（阅读者补充）:** 本节用矩阵和Heisenberg算符传播两种方式描述受控非门。

<a id="S0472"></a>

<a id="S0473"></a>

<a id="S0474"></a>

<a id="S0475"></a>

<a id="S0476"></a>

**Source:** p.29 S0472, S0473, S0474, S0475, S0476 · [原页](original.pdf#page=29)

**Original:** The two-qubit CNOT gate is a fundamental gate for quantum computation. One of the two qubits in the CNOT serves as the control, and the other as the target. In the standard two-qubit basis |ggi, |gei, |egi, |eei, the CNOT is represented by the 4 × 4 real matrix Cˆ =   1 0 0 0 0 1 0 0 0 0 0 1 0 0 1 0   . (30)

**中文:** 双量子比特CNOT是量子计算的基本门。其中一个比特作控制，另一个作目标。在标准双比特基|gg⟩、|ge⟩、|eg⟩、|ee⟩下，CNOT由4×4实矩阵表示：Ĉ=[[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]]。（30）

**解读（阅读者补充）:** 第一个比特是控制；矩阵前两基态保持，后两基态互换。固定基序能避免误把控制与目标反过来。

<details><summary>原版段落与公式截图</summary>

![S0472 原文](assets/source_S0472_1.png)

</details>

<a id="S0477"></a>

**Source:** p.29 S0477 · [原页](original.pdf#page=29)

**Original:** If the control qubit is in |gi, the target qubit state is unchanged, while if the control qubit is in |ei, the target qubit undergoes an Xˆ bit-flip, exchanging |gi and |ei. Note that Cˆ is Hermitian, Cˆ† = Cˆ, and unitary, CˆCˆ† = Cˆ†Cˆ = CˆCˆ = ˆI.

**中文:** 若控制比特处于|g⟩，目标态不变；若控制处于|e⟩，目标经历X̂比特翻转，交换|g⟩与|e⟩。注意Ĉ是厄米的，Ĉ†=Ĉ；也是幺正的，ĈĈ†=Ĉ†Ĉ=ĈĈ=Î。

**解读（阅读者补充）:** CNOT自逆，因此在本节共轭公式中C和C†相同，向前传播与反向共轭得到同样的生成元规则。

<details><summary>原版段落与公式截图</summary>

![S0477 原文](assets/source_S0477_1.png)

</details>

<a id="S0478"></a>

**Source:** p.29 S0478 · [原页](original.pdf#page=29)

**Original:** One way to test an experimental CNOT gate is to perform the CNOT on each of the four two-qubit basis states, and then do projective measurements of the result onto each of the four basis states. These sixteen experiments can be compared to the matrix in Eq. (30) to verify that the CNOT has been implemented correctly. This is essentially a Schr¨odinger picture test of the CNOT.

**中文:** 检验实验CNOT的一种方法，是分别对四个双比特基态施加CNOT，再分别投影测量到四个基态。可将这16个实验与式（30）的矩阵比较，验证CNOT是否正确实现。这本质上是在Schrödinger图景下检验CNOT。

**解读（阅读者补充）:** 这些实验检验计算基真值表；严格验证一般量子门还需相干性信息，仅有基态转移概率不能排除额外相位。原文此处作直观介绍，下一段转向完整算符规则。

<details><summary>原版段落与公式截图</summary>

![S0478 原文](assets/source_S0478_1.png)

</details>

<a id="S0479"></a>

**Source:** p.29 S0479 · [原页](original.pdf#page=29)

**Original:** An equivalent method is to use the Heisenberg picture, by examining the transformation of the various two-qubit operators due to the action of the CNOT. This would seem to involve showing that the CNOT performs the correct transformation for all sixteen outer products of pairs of the four single qubit operators, ˆI, Xˆ, Yˆ and Zˆ. It turns out you only need to show that the CNOT transforms four of these outer products correctly: Cˆ† ˆI ⊗ Xˆ Cˆ = ˆI ⊗ X, ˆ (31) Cˆ† Xˆ ⊗ ˆI Cˆ = Xˆ ⊗ X, ˆ (32) Cˆ† ˆI ⊗ Zˆ Cˆ = Zˆ ⊗ Z, ˆ and (33) Cˆ† Zˆ ⊗ ˆI Cˆ = Zˆ ⊗ ˆI. (34)

**中文:** 等效的方法是用Heisenberg图景，考察CNOT使各种双比特算符发生的变换。乍看似乎必须验证四个单比特算符Î、X̂、Ŷ、Ẑ两两形成的16个张量积全部正确变换。其实只需验证其中四个：Ĉ†(Î⊗X̂)Ĉ=Î⊗X̂（31）；Ĉ†(X̂⊗Î)Ĉ=X̂⊗X̂（32）；Ĉ†(Î⊗Ẑ)Ĉ=Ẑ⊗Ẑ（33）；Ĉ†(Ẑ⊗Î)Ĉ=Ẑ⊗Î（34）。

**解读（阅读者补充）:** 四项为两个比特各自的X、Z生成元；保持乘法的幺正共轭由生成元作用决定。规则同时确定Z-cut控制与X-cut目标的方向。

<details><summary>原版段落与公式截图</summary>

![S0479 原文](assets/source_S0479_1.png)

</details>

<a id="S0480"></a>

**Source:** p.29 S0480 · [原页](original.pdf#page=29)

**Original:** The other twelve relations are either trivial (ˆI ⊗ ˆI transforms to itself), or can be written in terms of these four transformations. Hence Cˆ† (Xˆ ⊗Xˆ)Cˆ = Xˆ ⊗ ˆI is the same as Eq. (32), as can be seen by multiplying both sides of Eq. (32) by Cˆ† on the left and by Cˆ on the right, and using the fact that Cˆ is unitary. Combinations such as Xˆ ⊗ Zˆ transform according to

**中文:** 其余12个关系要么平凡，如Î⊗Î映射回自身，要么可由这四个变换表示。例如Ĉ†(X̂⊗X̂)Ĉ=X̂⊗Î与式（32）相同：只需在式（32）两边左乘Ĉ†、右乘Ĉ，并使用Ĉ的幺正性即可看出。X̂⊗Ẑ之类的组合按以下方式变换：

**解读（阅读者补充）:** 插入CC†=I可把复合算符的共轭拆成各因子的共轭；必须保留同一比特上Pauli乘积的次序与符号。

<details><summary>原版段落与公式截图</summary>

![S0480 原文](assets/source_S0480_1.png)

</details>

<a id="S0481"></a>

<a id="S0482"></a>

<a id="S0483"></a>

<a id="S0484"></a>

<a id="S0485"></a>

**Source:** p.29 S0481, S0482, S0483, S0484, S0485 · [原页](original.pdf#page=29)

**Original:** Cˆ† Xˆ ⊗ Zˆ Cˆ = Cˆ† Xˆ ⊗ ˆI ˆI ⊗ Zˆ Cˆ = Cˆ† Xˆ ⊗ ˆI CˆCˆ† ˆI ⊗ Zˆ Cˆ = Xˆ ⊗ Xˆ Zˆ ⊗ Zˆ = XˆZˆ ⊗ XˆZˆ = Yˆ ⊗ Y . ˆ (35)

**中文:** Ĉ†(X̂⊗Ẑ)Ĉ=Ĉ†(X̂⊗Î)(Î⊗Ẑ)Ĉ=Ĉ†(X̂⊗Î)ĈĈ†(Î⊗Ẑ)Ĉ=(X̂⊗X̂)(Ẑ⊗Ẑ)=X̂Ẑ⊗X̂Ẑ=Ŷ⊗Ŷ。（35）

**解读（阅读者补充）:** 按本文Ŷ=ZX约定，XZ=−Ŷ，两因子各有一个负号，故张量积结果仍为+Ŷ⊗Ŷ；若误套Ŷ=σ_y，容易把相位搞错。

<details><summary>原版段落与公式截图</summary>

![S0481 原文](assets/source_S0481_1.png)

</details>

<a id="S0486"></a>

<a id="S0487"></a>

<a id="S0488"></a>

<a id="S0489"></a>

<a id="S0490"></a>

<a id="S0491"></a>

**Source:** p.29 S0486, S0487, S0488, S0489, S0490, S0491 · [原页](original.pdf#page=29)

**Original:** Other combinations involving Yˆ can be worked out using the identity Yˆ = ZˆXˆ; hence Cˆ† Yˆ ⊗ ˆI Cˆ = Cˆ† ZˆXˆ ⊗ ˆI Cˆ = Cˆ† Zˆ ⊗ ˆI Xˆ ⊗ ˆI Cˆ = Cˆ† Zˆ ⊗ ˆI CˆCˆ† Xˆ ⊗ ˆI Cˆ = Zˆ ⊗ ˆI Xˆ ⊗ Xˆ = ZˆXˆ ⊗ ˆIXˆ = Yˆ ⊗ X. ˆ (36)

**中文:** 含Ŷ的其他组合可用恒等式Ŷ=ẐX̂求出。因此Ĉ†(Ŷ⊗Î)Ĉ=Ĉ†(ẐX̂⊗Î)Ĉ=Ĉ†(Ẑ⊗Î)(X̂⊗Î)Ĉ=Ĉ†(Ẑ⊗Î)ĈĈ†(X̂⊗Î)Ĉ=(Ẑ⊗Î)(X̂⊗X̂)=ẐX̂⊗ÎX̂=Ŷ⊗X̂。（36）

**解读（阅读者补充）:** 控制上的Ŷ由Z和X组合，Z留在控制、X传播到目标，所以结果为Ŷ⊗X。这里始终按ZX次序计算。

<details><summary>原版段落与公式截图</summary>

![S0486 原文](assets/source_S0486_1.png)

</details>

<a id="S0492"></a>

**Source:** p.29 S0492 · [原页](original.pdf#page=29)

**Original:** We can therefore validate a CNOT implementation by verifying that it satisfies the four relations given by

**中文:** 因此，要确认某个实现是CNOT，只需验证它满足……（接下页）

**解读（阅读者补充）:** 该代数验证适用于已知为幺正的逻辑作用；物理过程可含测量，只要逻辑信息被保留且副产得到正确处理。

<details><summary>原版段落与公式截图</summary>

![S0492 原文](assets/source_S0492_1.png)

</details>

<a id="P30"></a>
## 原PDF第30页


<a id="S0493"></a>

**Source:** p.30 S0493 · [原页](original.pdf#page=30)

**Original:** Eqs. (31-34). However, these are precisely the four transformations that we worked out for the braid, so indeed a braid is a CNOT.

**中文:** （接上页）……式（31）至（34）的四个关系。而这恰好就是我们已经为编织推导出的四个变换，所以编织确实是CNOT。

**解读（阅读者补充）:** 这一定向CNOT以Z-cut为控制、X-cut为目标；交换两种孔的角色要重新分析相应算符，而不是仅看哪个孔移动。

<details><summary>原版段落与公式截图</summary>

![S0493 原文](assets/source_S0493_1.png)

</details>

<a id="S0494"></a>

**Source:** p.30 S0494 · [原页](original.pdf#page=30)

**Original:** Note that the full braid transformation, including all the operations on the physical data qubits, involves a number of projective measurements and is therefore not unitary. However, if we consider the effect of the braid on the product |Qi|qLi, while the transformation of the stabilized state |Qi is not unitary, the transformation of the logical state |qLi is indeed a unitary one.

**中文:** 注意，包含物理数据比特上全部操作的完整编织过程涉及若干投影测量，因此不是幺正的。然而，若考察编织对|Q⟩|q_L⟩的作用，稳定化状态|Q⟩的变换虽然非幺正，逻辑态|q_L⟩的变换却确实是幺正的。

**解读（阅读者补充）:** 测量暴露并改变稳定子自由度，不读出逻辑信息；经经典记录校正帧后，逻辑演化为CNOT。不能据此说投影测量本身幺正。

<details><summary>原版段落与公式截图</summary>

![S0494 原文](assets/source_S0494_1.png)

</details>

<a id="S0495"></a>

**Source:** p.30 S0495 · [原页](original.pdf#page=30)

**Original:** D. CNOT between two Z-cut qubits

**中文:** D. 两个Z-cut量子比特间的CNOT

**解读（阅读者补充）:** 同类比特间利用异类辅助比特与态转移实现所需门。

<a id="S0496"></a>

**Source:** p.30 S0496 · [原页](original.pdf#page=30)

**Original:** We have only shown how to perform CNOTs using a braid with a Z-cut qubit as the control and an X-cut qubit as the target. We can extend this to a CNOT between two Z-cut qubits using the circuit shown in Fig. 24a-c. The circuit performs a CNOT of the logical Z-cut “targetin” qubit using the logical Z-cut control qubit, with the Z-cut “target-out” qubit carrying the result. An ancillary X-cut qubit is the target for the three logical CNOTs in the circuit, so all the CNOTs are braid transformations between a Z-cut and an X-cut qubit. The circuit includes two logical measurements, with outcomes MZ and MX. If the target-in qubit is measured to be in |+Li (|−Li), with MX = +1(−1), then the target-out qubit does not (does) have a ZˆL applied to it prior to the CNOT. If the X-cut qubit is measured to be in |gLi (|eLi), with MZ = +1(−1), then the target does not (does) have an XˆL applied to it after the CNOT.

**中文:** 到目前为止，只说明了以Z-cut比特为控制、X-cut比特为目标的编织CNOT。图24a–c的电路可将其推广为两个Z-cut比特间的CNOT：它用逻辑Z-cut控制比特控制Z-cut“目标输入”比特，而结果由Z-cut“目标输出”比特承载。一个辅助X-cut比特充当电路中三个逻辑CNOT的共同目标，所以每个CNOT都是Z-cut与X-cut之间的编织。电路包括两次逻辑测量，结果为M_Z与M_X。若目标输入比特测为|+_L⟩（|−_L⟩），即M_X=+1（−1），则目标输出在CNOT前不施加（施加）Ẑ_L；若X-cut比特测为|g_L⟩（|e_L⟩），即M_Z=+1（−1），则在CNOT后不施加（施加）X̂_L。

**解读（阅读者补充）:** 两个测量结果控制输入侧Z与输出侧X的Pauli解释。态转移使最终目标换到另一Z-cut比特上，而非原目标比特仍保有结果。所有底层纠缠门依旧满足Z-cut控制、X-cut目标。

<details><summary>原版段落与公式截图</summary>

![S0496 原文](assets/source_S0496_1.png)

</details>

<a id="S0511"></a>
<a id="C027"></a>

**Source:** p.31 S0511 · [原页](original.pdf#page=31)

<a id="F024"></a>

![F024](assets/F024.png)

**Placed near:** S0496; source p.31

**Original:** FIG. 24. (Color online) (a) Logical CNOT between two Z-cut qubits. The control, target in, and the second ancilla (in |+Li) are all Z-cut qubits, while the first ancilla is an X-cut qubit. The logical CNOTs are all between Z- and X-cut qubits, generated by braiding transformations. The measure outcomes MZ and MX signal how the output state should be interpreted, as described in the main text. (b) Simplified representation using braids, with black lines for Z-cut qubits and blue (light) lines for the X-cut qubit. There are a pair of lines for each logical qubit, one line for each qubit hole. The two lines join when a logical qubit is created or measured. (c) Even more condensed representation. (d) Logical CNOT between two X-cut qubits. The control, target in, and the first ancilla are all X-cut qubits, while the second ancilla is a Z-cut qubit. The logical CNOTs are all between X- and Z-cut qubits, generated by braiding transformations with the Z-cut as the control. The measure outcomes MZ and MX signal how the output state should be interpreted. (e) Simplified representation, with black lines for the Z-cut qubits and blue (light) for the X-cut qubit. (f) Even more simplified representation.

**中文:** 图24（网络版彩色）。(a) 两个Z-cut比特之间的逻辑CNOT。控制、目标输入以及置于|+_L⟩的第二辅助比特都是Z-cut，第一辅助比特为X-cut。所有逻辑CNOT都发生在Z-cut与X-cut之间，由编织产生。测量结果M_Z、M_X指示应如何解释输出态，详见正文。(b) 用编织作简化表示，黑线代表Z-cut，蓝色（浅色）线代表X-cut。每个逻辑比特有两条线，一孔一条；建立或测量逻辑比特时，两条线相接。(c) 更凝练的表示。(d) 两个X-cut比特之间的逻辑CNOT。控制、目标输入及第一辅助比特为X-cut，第二辅助为Z-cut。全部逻辑CNOT均通过X-cut与Z-cut的编织生成，Z-cut充当控制。M_Z、M_X决定输出的解释。(e) 简化表示，Z-cut为黑色，X-cut为蓝色（浅色）。(f) 更简化的表示。

**解读（阅读者补充）:** 图中成对曲线是两个孔的时空轨迹，不是两根表示两个独立逻辑比特的电路线。两类电路分别转移目标或控制状态；测量分支只改变应追踪的Pauli帧。

<details><summary>原版段落与公式截图</summary>

![S0511 原文](assets/source_S0511_1.png)

</details>

<a id="S0497"></a>

**Source:** p.30 S0497 · [原页](original.pdf#page=30)

**Original:** You can verify that this circuit works properly by using operator transformations, or alternatively by testing it with the four input basis states |ggi, |gei, |egi and |eei for the control and target-in Z-cut qubits (dropping the logical subscript L for now). For example, consider |egi, where the control is in |ei and the target-in is in |gi. We write the four-qubit state |abcdi where a is the top, Z-cut control qubit, b the X-cut qubit, c the target-out and d the target-in qubit. The state is initially |eg+gi. This state is unchanged after the first CNOT in the circuit, while the second CNOT yields |ee+gi. The third CNOT generates the entangled state |eeggi + |egegi. We now measure the second (X-cut) qubit in Zˆ, which can yield two outcomes: 1. If the Zˆ measurement of the second (X-cut) qubit yields MZ = +1 (meaning the second qubit was measured in |gi), the state is projected to |egegi with the target-out qubit in |ei; with MZ = +1 we do not apply XˆL to this qubit. The outcome of the target-in qubit measurement has no effect (a ZˆL applied to the target doesn’t affect it), so we see that the target-out ends up in |ei, and we have the circuit performing the transformation |eLgLi → |eLeLi as desired. 2. If instead the Zˆ measurement of the second qubit

**中文:** 可用算符变换验证电路，也可将控制与目标输入的四种基态|gg⟩、|ge⟩、|eg⟩、|ee⟩逐一代入；这里暂去掉逻辑下标L。例如取|eg⟩，控制在|e⟩、目标输入在|g⟩。将四比特状态写为|abcd⟩，其中a是最上方Z-cut控制，b是X-cut比特，c是目标输出，d是目标输入。初态为|eg+g⟩。第一个CNOT不改变此态，第二个给出|ee+g⟩，第三个产生纠缠态|eegg⟩+|egeg⟩。接着沿Ẑ测量第二个（X-cut）比特，有两个可能结果：1. 若M_Z=+1，即第二比特测到|g⟩，态投影为|egeg⟩，目标输出在|e⟩；M_Z=+1意味着不对它施加X̂_L。目标输入的测量结果没有影响，因为对该目标施加Ẑ_L不改变其物理状态。因此目标输出最终为|e⟩，实现所需的|e_Lg_L⟩→|e_Le_L⟩。2. 若第二比特的Ẑ测量……（下文续）

**解读（阅读者补充）:** 这里对|e⟩施加Z仅改变整体相位，所以本基态示例中M_X不改变物理输出；一般叠加态仍需追踪Z帧。态转移后目标位于c线上。

<details><summary>原版段落与公式截图</summary>

![S0497 原文](assets/source_S0497_1.png)

</details>

<a id="S0498"></a>

**Source:** p.30 S0498 · [原页](original.pdf#page=30)

**Original:** yields MZ = −1 (meaning projection of the second qubit to |ei), after the measurement the state is |eeggi with the target-out in |gi. As we have MZ = +1, we need to apply an XˆL to the targetout qubit, which transforms it to |ei. Hence the circuit performs the same transformation, |egi → |eei.

**中文:** ……结果为M_Z=−1，即投影到|e⟩，测量后为|eegg⟩，目标输出在|g⟩。由于M_Z=+1〔原文如此；按本分支应为−1〕，需对目标输出施加X̂_L，将它变为|e⟩。因而电路仍实现|eg⟩→|ee⟩。

**解读（阅读者补充）:** 原文在同一分支先写M_Z=−1，再误写M_Z=+1，与上一段规则矛盾；实际施X或记入X帧的触发条件为−1。

<details><summary>原版段落与公式截图</summary>

![S0498 原文](assets/source_S0498_1.png)

</details>

<a id="S0499"></a>

**Source:** p.30 S0499 · [原页](original.pdf#page=30)

**Original:** We encourage the reader to test the other possible input states, to show that |ggi → |ggi, |gei → |gei, and |eei → |egi.

**中文:** 鼓励读者检验其他可能输入，证明|gg⟩→|gg⟩、|ge⟩→|ge⟩及|ee⟩→|eg⟩。

**解读（阅读者补充）:** 这些是同一定向CNOT的其余真值表条目；对叠加态的正确相位仍由前述算符传播保证。

<details><summary>原版段落与公式截图</summary>

![S0499 原文](assets/source_S0499_1.png)

</details>

<a id="S0500"></a>

**Source:** p.30 S0500 · [原页](original.pdf#page=30)

**Original:** There is an analogous circuit for performing a CNOT between two X-cut qubits, using a Z-cut qubit as an intermediate ancillary to perform the braid. This is shown in Fig. 24d-f, with a state transfer between the control-in and control-out qubits.

**中文:** 两个X-cut比特间的CNOT也有类似电路，用一个Z-cut比特作中间辅助来实施编织。图24d–f展示该电路，其中发生控制输入与控制输出之间的态转移。

**解读（阅读者补充）:** X/Z对偶后，态转移发生在控制端。该辅助Z-cut仍是每个编织CNOT的控制，不能把底层CNOT的方向反转。

<details><summary>原版段落与公式截图</summary>

![S0500 原文](assets/source_S0500_1.png)

</details>

<a id="S0501"></a>

**Source:** p.30 S0501 · [原页](original.pdf#page=30)

**Original:** E. Single-control, multi-target CNOTs

**中文:** E. 单控制、多目标CNOT

**解读（阅读者补充）:** 同一辅助孔的编织可在常数轮数内耦合多个目标，适合蒸馏电路。

<a id="S0502"></a>

<a id="S0503"></a>

**Source:** p.30 S0502, S0503 · [原页](original.pdf#page=30)

**Original:** It is frequently necessary to implement single-control, multi-target CNOTs; these appear for example in the distillation circuits used to purify imperfect states, as we shall see when we discuss the Sˆ and Tˆ gates. It turns out that these kinds of CNOTs are actually no more complicated than a single-control, single-target CNOT, and in fact can be implemented in the same number of surface code cycles as a CNOT between two Z-cut or between two X-cut qubits. We display such a circuit in Fig. 25, implementing a single-control, triple-target logical CNOT between X-cut qubits. This circuit uses a single Z-cut qubit as an intermediary to perform the braid transformation, and an X-cut control-out ancillary to which the control-in state is transferred during the circuit operation. The Zcut intermediary is braided through the control and the three target qubit holes, a process that can be performed in just 2d surface code cycles, followed by measurements that are used to interpret the result. This can of course be extended to any number of target qubits, without any additional surface code cycles needed to complete the operation.

**中文:** 实现单控制、多目标CNOT往往很有必要，例如在下面讨论Ŝ与T̂门时会遇到用于纯化不完美状态的蒸馏电路。事实证明，这类CNOT并不比单控制、单目标更复杂，甚至可在与两个Z-cut或两个X-cut比特间CNOT相同的表面码周期数内完成。图25展示X-cut比特间单控制、三目标逻辑CNOT的电路：用一个Z-cut比特作中介来实施编织，再用一个X-cut控制输出辅助比特承接电路中转移过来的控制输入状态。该Z-cut中介依次编织穿过控制孔与三个目标孔；整个过程只需2d个表面码周期，之后进行测量以解释结果。当然，这可推广到任意数量的目标，而不增加完成操作所需的表面码周期数。

**解读（阅读者补充）:** 所有目标沿共同编织路径被纳入同一次两段式变形；轮数可不增加，但目标数量会增加所需空间及实际操作量。2d是此处编织结构的时序估计，不代表零延迟的经典处理。

<details><summary>原版段落与公式截图</summary>

![S0502 原文](assets/source_S0502_1.png)

</details>

<a id="S0512"></a>

<a id="S0513"></a>
<a id="C028"></a>

**Source:** p.31 S0512, S0513 · [原页](original.pdf#page=31)

<a id="F025"></a>

![F025](assets/F025.png)

**Placed near:** S0502; source p.31

**Original:** FIG. 25. (Color online) Schematic of circuit used to implement a single-qubit control, triple target logical CNOT (circuit equivalent on right), using the same notation as was used in Fig. 24. The blue (light) lines are the logical X-cut qubits used for the control and targets, and the black line is an ancillary logical Z-cut qubit that serves as an intermediary between the X-cut qubits. The sequence involves a total of six logical qubits, analogous to Fig. 24.

**中文:** 图25（网络版彩色）。实现单比特控制、三目标逻辑CNOT的电路示意，右侧给出等效电路，记号同图24。蓝色（浅色）线为作为控制和目标的X-cut逻辑比特；黑线是作为X-cut之间中介的辅助Z-cut逻辑比特。整个序列共涉及六个逻辑量子比特，类似图24。

**解读（阅读者补充）:** 六个比特包含控制输入、控制输出、三个目标与一个Z-cut中介。长路径可同时纳入多个目标，保持两段编织的轮数。

<details><summary>原版段落与公式截图</summary>

![S0512 原文](assets/source_S0512_1.png)

</details>

<a id="S0504"></a>

**Source:** p.30 S0504 · [原页](original.pdf#page=30)

**Original:** XV. THE HADAMARD TRANSFORMATION

**中文:** XV. Hadamard变换

**解读（阅读者补充）:** 逻辑Hadamard需交换X与Z角色，再通过隔离、SWAP与恢复孔洞重接阵列。

<a id="S0505"></a>

<a id="S0506"></a>

<a id="S0507"></a>

<a id="S0508"></a>

**Source:** p.30 S0505, S0506, S0507, S0508 · [原页](original.pdf#page=30)

**Original:** The Hadamard transformation is a single-qubit gate that in the standard qubit |gi, |ei basis is represented by the 2 × 2 matrix Hˆ = 1 √ 2 1 1 1 −1 . (37) In the Schr¨odinger picture, this unitary Hermitian operator22 takes the Zˆ eigenstates |gi and |ei and transforms

**中文:** Hadamard变换是单量子比特门，在标准|g⟩、|e⟩基中由2×2矩阵Ĥ=(1/√2)[[1,1],[1,−1]]表示。（37）在Schrödinger图景中，这个幺正且厄米的算符[22]将Ẑ本征态|g⟩、|e⟩变换……（接下页）

**解读（阅读者补充）:** H²=I，且把计算基与X基互换；逻辑实现不能仅靠更新Pauli帧，因为它交换了码中两类校验的几何角色。

<details><summary>原版段落与公式截图</summary>

![S0505 原文](assets/source_S0505_1.png)

</details>

<a id="S0509"></a>

<a id="S0510"></a>

**Source:** p.30 S0509, S0510 · [原页](original.pdf#page=30)

**Original:** 22 There is an unfortunate collision between the notation for the Hadamard and the Hamiltonian operators, which both use Hˆ ; however, we have managed to avoid invoking the Hamiltonian at any point in this article, so this should not cause confusion.

**中文:** [22] Hadamard算符与Hamiltonian算符的记号不巧重合，两者都用Ĥ。不过本文从未引入Hamiltonian，因此不应造成混淆。

**解读（阅读者补充）:** 这里H始终表示门，不是生成连续时间演化的哈密顿量。

<details><summary>原版段落与公式截图</summary>

![S0509 原文](assets/source_S0509_1.png)

</details>

<a id="P31"></a>
## 原PDF第31页


图表说明 F024 已放在首次实质讨论处：[跳到图表](#F024)。

图表说明 F025 已放在首次实质讨论处：[跳到图表](#F025)。

<a id="S0514"></a>

**Source:** p.31 S0514 · [原页](original.pdf#page=31)

**Original:** them to the Xˆ eigenstates |+i and |−i, respectively. It similarly takes the |+i and |−i eigenstates to |gi and |ei. In terms of the Bloch sphere, the Hadamard is represented by a 180◦ rotation about an axis in the x − z plane, at 45◦ to the z axis. In the surface code, such arbitrary rotations cannot be performed, so an equivalent logical rotation is not possible.

**中文:** （接上页）……分别为X̂本征态|+⟩与|−⟩。它也将|+⟩、|−⟩变回|g⟩、|e⟩。在Bloch球上，Hadamard对应绕x−z平面内、与z轴成45°的轴旋转180°。在表面码中，无法施行这种任意旋转，因此不能直接用相应的逻辑旋转实现它。

**解读（阅读者补充）:** Bloch球描述说明门的理想单比特作用，不能据此假设对编码态施加同一任意旋转即可容错实现。后续将通过码变形与物理H实现。

<details><summary>原版段落与公式截图</summary>

![S0514 原文](assets/source_S0514_1.png)

</details>

<a id="S0515"></a>

**Source:** p.31 S0515 · [原页](original.pdf#page=31)

**Original:** In the Heisenberg representation, the Hadamard takes

**中文:** 在Heisenberg表象中，Hadamard将……（下文续）

**解读（阅读者补充）:** 下一算符等式给出H对逻辑Pauli生成元的交换作用。

<details><summary>原版段落与公式截图</summary>

![S0515 原文](assets/source_S0515_1.png)

</details>

<a id="S0516"></a>

**Source:** p.31 S0516 · [原页](original.pdf#page=31)

**Original:** Xˆ to Zˆ and vice versa, so it satisfies Hˆ †XˆHˆ = Z, ˆ Hˆ †ZˆHˆ = X. ˆ (38)

**中文:** ……X̂变为Ẑ，反之亦然，因此满足Ĥ†X̂Ĥ=Ẑ，Ĥ†ẐĤ=X̂。（38）

**解读（阅读者补充）:** 两条生成元变换完全刻画逻辑Hadamard，整体相位不影响可测结果；它也交换X与Z错误类型。

<details><summary>原版段落与公式截图</summary>

![S0516 原文](assets/source_S0516_1.png)

</details>

<a id="S0517"></a>

**Source:** p.31 S0517 · [原页](original.pdf#page=31)

**Original:** A logical Hadamard is implemented in the surface code as shown in Figs. 26, 27 and 28, with details of the process given in Appendix J and in Ref. [49]. We start in Fig. 26 with an array of d = 7 logical qubits. The first step in the process is to isolate the logical qubit to be transformed from the larger 2D array, by turning off a ring of stabilizers, isolating the logical qubit in a separate patch of the 2D array, as shown in Fig. 27a. The ZˆL operator loop is transformed to a patch-crossing chain by multiplying it by a number of stabilizers in the patch. By widening the ring that isolates the logical qubit into a “moat”, so that the moat engulfs the two qubit holes, the logical qubit is transformed to a simple “patch” qubit as shown in Fig. 27b-d, similar to the d = 5 array qubit we discussed in Section VI.

**中文:** 图26、27、28展示表面码逻辑Hadamard的实现，详情见附录J及文献[49]。图26从一组码距d=7的逻辑量子比特阵列开始。首先关闭围绕目标比特的一圈稳定子，把要变换的逻辑比特从大二维阵列中隔离为独立片区，如图27a。将Ẑ_L环乘以片区中若干稳定子，使其变成横穿片区的链。再把隔离环拓宽成“护城河”，让它吞并两个孔，便把该逻辑比特变成图27b–d中的简单“片区”量子比特，类似第VI节讨论的d=5阵列比特。

**解读（阅读者补充）:** 隔离后编码从双孔形式变为具有合适边界的平面片区；逻辑自由度并未被测掉。Z环被拉到外边界成为穿片区链，为整体X/Z交换做好几何准备。

<details><summary>原版段落与公式截图</summary>

![S0517 原文](assets/source_S0517_1.png)

</details>

<a id="S0519"></a>
<a id="C029"></a>

**Source:** p.32 S0519 · [原页](original.pdf#page=32)

<a id="F026"></a>

![F026](assets/F026.png)

**Placed near:** S0517; source p.32

**Original:** FIG. 26. (Color online) Initial 2D array for the logical Hadamard example. The spacing and size of the Z-cut qubit holes corresponds to a distance d = 7. The two holes in the center of the array form the logical qubit that is the target for the logical Hadamard, and for which we display the XˆL and ZˆL logical operators. The dashed box outlines the limits for what is shown in Figs. 27 and 28.

**中文:** 图26（网络版彩色）。逻辑Hadamard示例的初始二维阵列。Z-cut孔洞的尺寸与间距对应码距d=7。阵列中央两个孔组成此次逻辑Hadamard的目标逻辑比特，图中标出其逻辑算符X̂_L与Ẑ_L。虚线框标示图27、28展示的范围。

**解读（阅读者补充）:** 先确认中央两孔属于同一个逻辑比特，周围仍有其他编码区域。虚线是后续放大图范围，并非在此步骤已经关闭的稳定子边界。

<details><summary>原版段落与公式截图</summary>

![S0519 原文](assets/source_S0519_1.png)

</details>

<a id="S0533"></a>
<a id="C030"></a>

**Source:** p.33 S0533 · [原页](original.pdf#page=33)

<a id="F027"></a>

![F027](assets/F027.png)

**Placed near:** S0517; source p.33

**Original:** FIG. 27. (Color online) (a) In the first surface code cycle for the Hadamard, a ring of Xˆ stabilizers surrounding the target logical qubit is turned off, and the four-terminal Zˆ stabilizers on the ring’s borders are reduced to three- and two-terminal measurements. The data qubits isolated within the ring itself are measured in the Zˆ basis to maintain error tracking with the reduced-size Zˆ stabilizers. This stabilizer measurement pattern is applied three times (three is specific to the distance-7 qubits used here; see Ref. [49]). (b) The ZˆL operator (dashed red line) is multiplied by all the black outline Zˆ stabilizers, transforming ZˆL to a chain of operators (solid red line) going from left to right. (c) In the next surface code cycle, all Xˆ and Zˆ stabilizers in 2D patch outside the dashed box are turned off, widening the ring into a “moat” as in (d), eliminating the two qubit holes. In the same cycle, all isolated data qubits are measured in the Zˆ basis, except those colored blue (light), which are measured in the Xˆ basis to preserve error tracking with the adjacent three-terminal Xˆ stabilizers. Note that the other un-stabilized data qubits do not need to be measured, as changes in their quantum states will be accounted for once their respective stabilizers are turned back on. (e) Before the next surface code cycle starts, a physical Hadamard is performed on all data qubits, swapping XˆL and ZˆL and the stabilizer identities. (f) Following the Hadamard, a pair of swap operations is performed between each patch data qubit and its neighboring measure qubits, first between each data qubit and the measure qubit above it, then between each measure qubit and the data qubit to its left. This shifts the patch by one stabilizer cell in the array, aligning the measure qubits in the patch with those in the larger array. The dashed box shows the location of the patch prior to these swaps. This sequence continues in Fig. 28.

**中文:** 图27（网络版彩色）。(a) Hadamard的第一个表面码周期中，关闭包围目标逻辑比特的一圈X̂稳定子，并将环边界上的四端Ẑ稳定子缩减为三端和两端测量。沿Ẑ测量环内被隔离的数据比特，与缩小后的Ẑ稳定子一起维持错误追踪。该稳定子测量模式执行三次；三次是这里码距7的特定取值，见[49]。(b) 将Ẑ_L（红色虚线）乘以全部黑色轮廓所示的Ẑ稳定子，变为横贯片区左右的算符链（红色实线）。(c) 下一个表面码周期，关闭二维片区中虚线框外所有X̂、Ẑ稳定子，把隔离环拓宽成(d)所示“护城河”，消去原两个孔。同一周期内，除蓝色（浅色）数据比特外，沿Ẑ测量所有孤立数据比特；蓝色比特则沿X̂测量，以便与邻近三端X̂稳定子一起保留错误追踪。注意其他未稳定化的数据比特不必测量，因为其量子态的改变将在相应稳定子重新开启后被计入。(e) 下一表面码周期开始前，对所有数据比特施加物理Hadamard，交换X̂_L、Ẑ_L及稳定子类型。(f) Hadamard后，对片区中每个数据比特与相邻测量比特做一对SWAP：先交换每个数据比特及其上方的测量比特，再交换每个测量比特及其左侧的数据比特。这样将片区在阵列中平移一个稳定子单元，使片区测量比特与大阵列中的测量比特对齐。虚线框表示这些SWAP之前的片区位置。过程续见图28。

**解读（阅读者补充）:** 按原页文本补全自动段落末尾漏掉的两行。看图应分别跟踪逻辑算符、校验类型、量子态载体位置；SWAP是两次相邻交换，不是把所有量子比特坐标旋转。局部X/Z读出基的选择由需要连接的缩减校验决定；三次重复只适用于本例几何。

<details><summary>原版段落与公式截图</summary>

![S0533 原文](assets/source_S0533_1.png)

</details>

<a id="S0518"></a>

**Source:** p.31 S0518 · [原页](original.pdf#page=31)

**Original:** The key to the logical Hadamard is now implemented, by performing physical Hadamards on all the data qubits in the patch; this exchanges the XˆL operator for ZˆL and vice versa, as well as swapping the identities of the X and Z stabilizers (Fig. 27e). This however results in a misalignment of the stabilizers in the patch with those in the larger 2D array, so we then perform two swaps, from

**中文:** 接着执行逻辑Hadamard的关键步骤：对片区内所有数据量子比特施加物理Hadamard，将X̂_L与Ẑ_L交换，同时交换X稳定子与Z稳定子的类型（图27e）。但这会使片区内的稳定子与大二维阵列中的稳定子错位，因此接着执行两次SWAP，从……（接下页）

**解读（阅读者补充）:** 每个物理H把X校验变Z校验，反之亦然；片区不能立即原样接回。这里的H与随后SWAP均为真实物理门，不是软件重命名。

<details><summary>原版段落与公式截图</summary>

![S0518 原文](assets/source_S0518_1.png)

</details>

<a id="P32"></a>
## 原PDF第32页


图表说明 F026 已放在首次实质讨论处：[跳到图表](#F026)。

<a id="S0520"></a>

**Source:** p.32 S0520 · [原页](original.pdf#page=32)

**Original:** data qubit to measure qubit, then from measure qubit to data qubit, shifting the patch by one stabilizer cell and realigning the stabilizers (Fig. 27f). The two Z-cut holes are then recreated (Fig. 28g), positioned so that the Hadamard-transformed XˆL chain ends on the internal boundary of each hole, and the ZˆL chain is multiplied by a set of stabilizers that returns it to a loop around one of the qubit holes. The qubit holes are then moved to realign them with their original positions (Fig. 28h-j), a move that is split into two steps to preserve the array distance d. In the final step, the qubits are rejoined with the main array (as in Fig. 26).

**中文:** （接上页）……数据量子比特交换到测量量子比特，再由测量量子比特交换到数据量子比特，使片区平移一个稳定子单元并重新对齐稳定子（图27f）。然后重新建立两个Z-cut孔（图28g），位置要使Hadamard变换后的X̂_L链终止于各孔内边界；再将Ẑ_L链乘以一组稳定子，使其变回围绕一个孔的环。接着移动孔洞使其回到原先对齐的位置（图28h–j）；为保持码距d，该移动分成两步。最后将该逻辑比特重新接回主阵列，如图26。

**解读（阅读者补充）:** 两次SWAP让量子态经历数据位→测量位→另一数据位，纠正校验格点偏移。恢复的是Z-cut编码形式，但其逻辑X、Z相对输入已交换，故总作用仍为H。

<details><summary>原版段落与公式截图</summary>

![S0520 原文](assets/source_S0520_1.png)

</details>

<a id="S0534"></a>
<a id="C031"></a>

**Source:** p.34 S0534 · [原页](original.pdf#page=34)

<a id="F028"></a>

![F028](assets/F028.png)

**Placed near:** S0520; source p.34

**Original:** FIG. 28. (Color online) (continued from Fig. 27) (g) In the next surface code cycle, most of the Xˆ and Zˆ stabilizers are turned back on, leaving two Z-cut enlarged holes and a ring, one stabilizer cell wide, isolating the 2D patch from the array, as in (a). The Z-cut holes are positioned so that the XˆL chain ends on the internal boundary of each hole. The ZˆL chain (dashed red line) is multiplied by all the black outline Zˆ stabilizers, leaving a ZˆL loop (solid red line) that encloses the right Z-cut hole. (h) In the subsequent surface code cycle, and the first step of returning the Z-cut holes to original locations, the Z-cut holes are expanded and ZˆL and XˆL modified accordingly. This move is split in two steps to preserve the distance d during this process; the process pauses here for d surface code cycles to establish all values in time. (i) In the second step of returning the Z-cut holes to their original locations, the Z-cuts are expanded to encompass the original positions. The stabilizer measurements are performed twice. (j) In the final step, the cuts are reduced to their original size, as in Fig. 26. This stabilizer measurement pattern is applied three times (see Ref. [49]). Following this, the isolated patch is reconnected by turning on the appropriate stabilizers.

**中文:** 图28（网络版彩色，续图27）。(g) 下一表面码周期重新开启大部分X̂、Ẑ稳定子，留下两个扩大的Z-cut孔，以及如(a)所示、将二维片区与阵列隔离的一单元宽环。两孔位置要使X̂_L链止于各孔的内边界。将Ẑ_L链（红色虚线）乘以全部黑轮廓Ẑ稳定子，得到包围右侧Z-cut孔的Ẑ_L环（红色实线）。(h) 再下一周期，开始把Z-cut孔移回原位置的第一步：扩大Z-cut孔，并相应修改Ẑ_L、X̂_L。为保持码距d，该移动分成两步；在这里暂停d个表面码周期，以在时间上确定全部取值。(i) 移回原位的第二步，将Z-cut孔扩展至覆盖原位置；该稳定子测量执行两次。(j) 最后将切口缩小到图26中的原尺寸，执行这一稳定子测量模式三次，见[49]。随后开启相应稳定子，把孤立片区重新接回阵列。

**解读（阅读者补充）:** (h)的等待确保移动第一步的综合征可靠后再进入第二步，避免时空距离降低。结束时孔的形状和位置恢复原状，但所承载逻辑态已经经历Hadamard。

<details><summary>原版段落与公式截图</summary>

![S0534 原文](assets/source_S0534_1.png)

</details>

<a id="S0521"></a>

**Source:** p.32 S0521 · [原页](original.pdf#page=32)

**Original:** The surface code is used to correct and stabilize any errors that occur in this process, including potential errors from the physical Hadamards. This will maintain error correction as long as the distance d of the “patch qubit” that undergoes the Hadamard is sufficiently large, and errors in the physical Hadamards sufficiently rare. The distance d determines the number of times some of the stabilizer measurements need to be repeated in the Hadamard process, as noted in the figure captions.

**中文:** 表面码用于纠正并稳定该过程中出现的任何错误，包括物理Hadamard可能带来的错误。只要接受Hadamard的“片区量子比特”码距d足够大，且物理Hadamard错误足够罕见，纠错就可维持。d也决定Hadamard过程中某些稳定子测量需要重复的次数，见图注。

**解读（阅读者补充）:** 横向物理H本身不把单比特错误扩散到多比特，但片区切分、重新连接与SWAP仍需在正确时空距离下解码。

<details><summary>原版段落与公式截图</summary>

![S0521 原文](assets/source_S0521_1.png)

</details>

<a id="S0522"></a>

<a id="S0523"></a>

**Source:** p.32 S0522, S0523 · [原页](original.pdf#page=32)

**Original:** These repeat numbers are therefore specific to this distance d = 7 geometry [49], and larger distance codes will require more repetitions.

**中文:** 因此，图中的重复次数专门针对这里码距d=7的几何结构[49]；更大码距需要更多重复。

**解读（阅读者补充）:** 不能把图注中的重复三次、两次等数字直接当成任意码距下的固定参数，必须按具体边界变形与时序分析。

<details><summary>原版段落与公式截图</summary>

![S0522 原文](assets/source_S0522_1.png)

</details>

<a id="S0524"></a>

**Source:** p.32 S0524 · [原页](original.pdf#page=32)

**Original:** In this process, we performed physical Hadamards on the data qubits, and then did two swaps to realign the stabilizers. A completely equivalent process is to first perform a data qubit-measure qubit swap, then perform a physical Hadamard on all the measure qubits, which now store the data qubit states. The process is completed by swapping the Hadamard-transformed measure qubit states to the appropriate data qubits, after which the measure qubits regain their original Xˆ or Zˆ stabilizer roles.

**中文:** 上述过程先对数据比特施加物理Hadamard，再做两次SWAP重新对齐稳定子。完全等效的做法是先交换数据比特与测量比特，然后对所有此时存储着数据态的测量比特施加物理Hadamard，最后将经过Hadamard的测量比特状态交换到恰当的数据比特上。之后，测量比特恢复原来的X̂或Ẑ稳定子测量职责。

**解读（阅读者补充）:** Hadamard作用于量子信息所在的载体，而非取决于器件原来的数据/测量标签；两种调度在搬运路径相同且门实现正确时等效。

<details><summary>原版段落与公式截图</summary>

![S0524 原文](assets/source_S0524_1.png)

</details>

<a id="S0525"></a>

**Source:** p.32 S0525 · [原页](original.pdf#page=32)

**Original:** XVI. SINGLE QUBIT SˆL AND TˆL OPERATORS

**中文:** XVI. 单量子比特Ŝ_L与T̂_L算符

**解读（阅读者补充）:** 通过特殊辅助态与门传态实现余下逻辑相位门，随后需处理测量分支与帧传播。

<a id="S0526"></a>

<a id="S0527"></a>

<a id="S0528"></a>

<a id="S0529"></a>

**Source:** p.32 S0526, S0527, S0528, S0529 · [原页](original.pdf#page=32)

**Original:** To complete our set of logical gates, we need surfacecode implementations of the SˆL and TˆL operators and their adjoints. These operators are represented in the standard |gLi, |eLi basis by the 2 × 2 matrices SˆL = 1 0 0 i , (39) and TˆL = 1 0 0 e iπ/4 . (40) The SˆL gate is also sometimes called the P or phase gate, and TˆL is also called the π/8 gate.23

**中文:** 为补全逻辑门集合，还需在表面码中实现Ŝ_L、T̂_L及其厄米伴随。在标准|g_L⟩、|e_L⟩基中，它们的2×2矩阵为Ŝ_L=[[1,0],[0,i]]（39），T̂_L=[[1,0],[0,e^{iπ/4}]]（40）。Ŝ_L有时也叫P门或相位门，T̂_L又称π/8门。[23]

**解读（阅读者补充）:** S使|e⟩相对|g⟩多出π/2相位，T给出π/4相对相位；π/8名称对应去掉整体相位后的旋转矩阵参数，不是此矩阵的相对相位。

<details><summary>原版段落与公式截图</summary>

![S0526 原文](assets/source_S0526_1.png)

</details>

<a id="S0530"></a>

**Source:** p.32 S0530 · [原页](original.pdf#page=32)

**Original:** We note the important identities TˆLTˆL = SˆL (41) and SˆLSˆL = ZˆL. (42) We also have the identities TˆL = SˆLTˆ† L , (43) and correspondingly Tˆ† L = Sˆ† L TˆL = ZˆLSˆLTˆL. (44) As we will see, the circuit used to implement TˆL is probabilistic, and half the time generates Tˆ† L . From Eq. (43), when this occurs Tˆ† L can be converted to TˆL by application of an SˆL gate. TˆL can be similarly converted to Tˆ† L

**中文:** 有两个重要恒等式：T̂_LT̂_L=Ŝ_L（41），Ŝ_LŜ_L=Ẑ_L（42）。还有T̂_L=Ŝ_LT̂_L†（43），以及相应的T̂_L†=Ŝ_L†T̂_L=Ẑ_LŜ_LT̂_L（44）。下面将看到，实现T̂_L的电路是概率性的，一半情况下生成T̂_L†。根据式（43），这时施加一个Ŝ_L门便可将T̂_L†转换为T̂_L。同样，施加Ŝ_L也可将T̂_L转换为T̂_L†……（接下页）

**解读（阅读者补充）:** S和T都是对角相位门，关系可直接相乘验证。错误分支需要一个真实逻辑S修正；额外Pauli副产则可进软件帧，两者不能混同。

<details><summary>原版段落与公式截图</summary>

![S0530 原文](assets/source_S0530_1.png)

</details>

<a id="S0531"></a>

<a id="S0532"></a>

**Source:** p.32 S0531, S0532 · [原页](original.pdf#page=32)

**Original:** 23 The π/8 name originates from defining TˆL by the matrix in Eq. (40) multiplied by an overall (and unimportant) phase factor of e−iπ/8 .

**中文:** [23] “π/8门”这一名称，源于将式（40）的T̂_L矩阵再乘一个整体的、并不重要的相位因子e^{−iπ/8}。

**解读（阅读者补充）:** 乘该因子后对角元素为e^{−iπ/8}、e^{iπ/8}；可观测的相对相位仍是π/4。

<details><summary>原版段落与公式截图</summary>

![S0531 原文](assets/source_S0531_1.png)

</details>

<a id="P33"></a>
## 原PDF第33页


图表说明 F027 已放在首次实质讨论处：[跳到图表](#F027)。

<a id="P34"></a>
## 原PDF第34页


图表说明 F028 已放在首次实质讨论处：[跳到图表](#F028)。

<a id="S0535"></a>

**Source:** p.34 S0535 · [原页](original.pdf#page=34)

**Original:** by application of SˆL, with the result having a byproduct ZˆL operator; in other words, SˆLTˆL|ψLi = ZˆLTˆ† L |ψLi, and the ZˆL byproduct operator is handled in software.

**中文:** （接上页）……但结果带有Ẑ_L副产算符；换言之，Ŝ_LT̂_L|ψ_L⟩=Ẑ_LT̂_L†|ψ_L⟩，该Ẑ_L副产由软件处理。

**解读（阅读者补充）:** S把T变成ZT†，因此实现伴随门不必另造新电路；需将额外Z记入Pauli帧。

<details><summary>原版段落与公式截图</summary>

![S0535 原文](assets/source_S0535_1.png)

</details>

<a id="S0536"></a>

<a id="S0537"></a>

<a id="S0538"></a>

<a id="S0539"></a>

<a id="S0540"></a>

**Source:** p.34 S0536, S0537, S0538, S0539, S0540 · [原页](original.pdf#page=34)

**Original:** A high-fidelity logical implementation of SˆL and TˆL involves special ancilla states. Implementing SˆL relies on the |YLi ancilla state |YLi = 1 √ 2 (|gLi + i|eLi), (45) while implementing TˆL relies on the |ALi ancilla state |ALi = 1 √ 2 |gLi + e iπ/4 |eLi . (46)

**中文:** 高保真逻辑Ŝ_L与T̂_L的实现涉及特殊辅助态。Ŝ_L依赖|Y_L⟩辅助态：|Y_L⟩=(|g_L⟩+i|e_L⟩)/√2。（45）T̂_L则依赖|A_L⟩辅助态：|A_L⟩=(|g_L⟩+e^{iπ/4}|e_L⟩)/√2。（46）

**解读（阅读者补充）:** 两种辅助态分别储存S和T需要的相对相位。|Y_L⟩的名称在本文Ŷ=ZX约定下对应Ŷ本征值i，不能直接把它的本征值写成通常Pauli σ_y约定而不说明。

<details><summary>原版段落与公式截图</summary>

![S0536 原文](assets/source_S0536_1.png)

</details>

<a id="S0541"></a>

<a id="S0542"></a>

**Source:** p.34 S0541, S0542 · [原页](original.pdf#page=34)

**Original:** The |YLi and |ALi ancilla states are created in a special “short qubit,” which can be put in an arbitrary but concomitantly imperfect state, a process known as “state injection.” Once the state has been injected, the “short qubit” is increased to the standard distance d to make it less error-prone, and the imperfect logical state of the standard-distance qubit is then purified by a high-fidelity process known as “distillation”; we discuss these steps below. The SˆL and TˆL gates are then implemented with circuits using logical CNOTs and Hadamards involving these ancilla states, as shown in Fig. 29 and Fig. 30, respectively.

**中文:** |Y_L⟩与|A_L⟩首先在一个特殊的“短量子比特”中建立。它可被置于任意状态，但相应地该状态并不完美；这个过程称为“态注入”。注入后，把“短量子比特”增大至标准码距d，以降低其发生错误的可能性；再用称为“蒸馏”的高保真过程，纯化这个标准码距比特中不完美的逻辑态。下文将讨论这些步骤。随后，通过包含逻辑CNOT、Hadamard以及这些辅助态的电路，分别实现图29与图30所示的Ŝ_L和T̂_L门。

**解读（阅读者补充）:** 扩大码距抑制后续逻辑错误，却不会自动消除注入时已有的逻辑态误差；蒸馏才负责提升辅助态本身的质量。短码距允许直接注入任意相位，同时暂时牺牲保护。

<details><summary>原版段落与公式截图</summary>

![S0541 原文](assets/source_S0541_1.png)

</details>

<a id="S0544"></a>
<a id="C032"></a>

**Source:** p.35 S0544 · [原页](original.pdf#page=35)

<a id="F029"></a>

![F029](assets/F029.png)

**Placed near:** S0541; source p.35

**Original:** FIG. 29. Logic circuit that implements the SˆL gate. The circuit uses the ancilla state |YLi = (|gLi + i|eLi)/ √ 2, on which two controlled logical CNOTs and two logical Hadamards are performed, resulting in the input state |ψLi being transformed to SˆL|ψLi. Note that as Sˆ† L = ZˆLSˆL, the same circuit transforms |ψLi to ZˆLSˆ† L|ψLi where ZˆL is a byproduct operator.

**中文:** 图29。实现Ŝ_L门的逻辑电路。电路使用辅助态|Y_L⟩=(|g_L⟩+i|e_L⟩)/√2，对它执行两次受控逻辑CNOT与两次逻辑Hadamard，使输入态|ψ_L⟩变为Ŝ_L|ψ_L⟩。由于Ŝ_L†=Ẑ_LŜ_L，同一电路也可将|ψ_L⟩变为Ẑ_LŜ_L†|ψ_L⟩，其中Ẑ_L为副产算符。

**解读（阅读者补充）:** 两个CNOT均由输入比特控制辅助比特，H作用在辅助线上。确定性S输出也可按S†输出加Z帧来解释；这只是门分解关系，不表示S=S†。

<details><summary>原版段落与公式截图</summary>

![S0544 原文](assets/source_S0544_1.png)

</details>

<a id="S0566"></a>

<a id="S0567"></a>
<a id="C033"></a>

**Source:** p.36 S0566, S0567 · [原页](original.pdf#page=36)

<a id="F030"></a>

![F030](assets/F030.png)

**Placed near:** S0541; source p.36

**Original:** FIG. 30. Logic circuit for the TˆL gate. The circuit uses the ancilla state |ALi = (|gLi + e iπ/4 |eLi)/ √ 2, which is used to control a CNOT on the target state |ψLi, transforming the ancilla to the output state |φLi. The CNOT target state is measured along ZˆL, resulting in a projective, probabilistic outcome. Following this, the CNOT control qubit is processed by a conditional SˆL gate: If the ZˆL measurement MZ yields a +1 outcome, the output state is the desired one, |φLi = TˆL|ψLi, and the SˆL gate is not applied. If however the measurement yields a −1 outcome, the output is |φLi = XˆLTˆ† L and the SˆL gate is applied, resulting in the output XˆLZˆLTˆL|ψLi. Note the double lines represent the classical measurement data with a probabilistic outcome, with these data controlling the SˆL gate. The bracketed operators in the output correspond to MZ = +1 (IˆL) and MZ = −1 (XˆLZˆL).

**中文:** 图30。T̂_L门的逻辑电路。辅助态|A_L⟩=(|g_L⟩+e^{iπ/4}|e_L⟩)/√2控制以|ψ_L⟩为目标的CNOT，使辅助比特变成输出态|φ_L⟩。沿Ẑ_L测量CNOT目标，得到概率性的投影结果。随后，对CNOT控制比特施加条件Ŝ_L门：若M_Z=+1，输出已是所需的|φ_L⟩=T̂_L|ψ_L⟩，不施加Ŝ_L；若结果为−1，输出为|φ_L⟩=X̂_LT̂_L†|ψ_L⟩，则施加Ŝ_L，得到X̂_LẐ_LT̂_L|ψ_L⟩。双线表示带概率结果的经典测量数据，这些数据控制Ŝ_L。输出中的方括号算符分别对应M_Z=+1时的Î_L，以及M_Z=−1时的X̂_LẐ_L。

**解读（阅读者补充）:** 两条量子线的职责在门传态后互换：原数据线被测量，原辅助线承载逻辑输出。双线仅是经典前馈，不能解读为第二个量子控制。图注原文在X_LT†后的态矢有省略，此译按上下文补全。

<details><summary>原版段落与公式截图</summary>

![S0566 原文](assets/source_S0566_1.png)

</details>

<a id="S0543"></a>

**Source:** p.34 S0543 · [原页](original.pdf#page=34)

**Original:** The SˆL gate implementation shown in Fig. 29 involves two logical CNOTs and two logical Hadamard opera-

**中文:** 图29所示的Ŝ_L实现包含两个逻辑CNOT与两个逻辑Hadamard操……（接下页）

**解读（阅读者补充）:** 下一页展示特殊Y辅助态通过条件运算获得的相位被转移到输入逻辑比特，辅助态则恢复原状。

<details><summary>原版段落与公式截图</summary>

![S0543 原文](assets/source_S0543_1.png)

</details>

<a id="P35"></a>
## 原PDF第35页


图表说明 F029 已放在首次实质讨论处：[跳到图表](#F029)。

<a id="S0545"></a>

<a id="S0546"></a>

**Source:** p.35 S0545, S0546 · [原页](original.pdf#page=35)

**Original:** tions. An input state |ψLi in one logical qubit is deterministically transformed into SˆL|ψLi by interacting with the ancilla qubit in the |YLi state. This can be most easily seen by testing the circuit with the input state |ψLi = α|gi + β|ei, where we drop the L subscript for simplicity. We consider the states |gi and |ei of |ψLi separately. For |gi, the CNOT does nothing, so the |YLi ancilla state transforms according to

**中文:** （接上页）……作。通过同处于|Y_L⟩态的辅助比特相互作用，某个逻辑比特的输入态|ψ_L⟩被确定性地变为Ŝ_L|ψ_L⟩。最容易看出这一点的方法，是把|ψ_L⟩=α|g⟩+β|e⟩代入电路，为简便省去L下标。分别考察其中的|g⟩与|e⟩分量：对于|g⟩，CNOT不起作用，所以|Y_L⟩辅助态按如下方式变换……

**解读（阅读者补充）:** 由于CNOT由输入控制，可以分别对控制的两基态求辅助线路的作用，再利用线性性重组一般叠加态。

<details><summary>原版段落与公式截图</summary>

![S0545 原文](assets/source_S0545_1.png)

</details>

<a id="S0547"></a>

**Source:** p.35 S0547 · [原页](original.pdf#page=35)

**Original:** Hˆ Hˆ |YLi = |YLi. For |ei, the CNOT performs an XˆL on the ancilla state, which then transforms according to Hˆ XˆHˆ Xˆ|YLi = ZˆXˆ|YLi = −|ei + i|gi, where we have dropped normalization. Writing the circuit state as |abi where a represents the input state and b the ancilla, the circuit produces the output α|gi(|gi + i|ei) + β|ei(−|ei + i|gi) (47) = α|ggi + iα|gei + iβ|egi − β|eei (48) = (α|gi + iβ|ei)(|gi + i|ei) (49) = (SˆL|ψLi)|YLi, (50) as desired.

**中文:** ……ĤĤ|Y_L⟩=|Y_L⟩。对于|e⟩，CNOT在辅助态上施加X̂_L，后者按ĤX̂ĤX̂|Y_L⟩=ẐX̂|Y_L⟩=−|e⟩+i|g⟩变换，这里省去归一化。将电路态写为|ab⟩，a表示输入，b表示辅助，则输出为α|g⟩(|g⟩+i|e⟩)+β|e⟩(−|e⟩+i|g⟩)（47）=α|gg⟩+iα|ge⟩+iβ|eg⟩−β|ee⟩（48）=(α|g⟩+iβ|e⟩)(|g⟩+i|e⟩)（49）=(Ŝ_L|ψ_L⟩)|Y_L⟩（50），正是所需结果。

**解读（阅读者补充）:** 辅助态是ZX的i本征态：控制为e时辅助线净作用ZX只带来因子i；这相位转移到输入的e分量，辅助本身恢复，因而输出可因子化。这里Ŷ=ZX实际代数与本文写出的−iσ_y等式存在符号约定疑点，但此式可直接按ZX计算验证。

<details><summary>原版段落与公式截图</summary>

![S0547 原文](assets/source_S0547_1.png)

</details>

<a id="S0548"></a>

**Source:** p.35 S0548 · [原页](original.pdf#page=35)

**Original:** To instead apply Sˆ† L , we use the identity Sˆ† L = ZˆLSˆL, which means we use the circuit shown in Fig. 29 and have a byproduct ZˆL appear on the output, in other words |ψLi transforms to ZˆL(Sˆ† L |ψLi).

**中文:** 若改为施加Ŝ_L†，使用恒等式Ŝ_L†=Ẑ_LŜ_L，即仍用图29电路，只让输出带有Ẑ_L副产算符；换言之，|ψ_L⟩变为Ẑ_L(Ŝ_L†|ψ_L⟩)。

**解读（阅读者补充）:** 实际电路产生S|ψ⟩，把它解释为目标S†|ψ⟩上有Z副产即可，随后在控制软件中追踪Z。

<details><summary>原版段落与公式截图</summary>

![S0548 原文](assets/source_S0548_1.png)

</details>

<a id="S0549"></a>

<a id="S0550"></a>

<a id="S0551"></a>

<a id="S0552"></a>

**Source:** p.35 S0549, S0550, S0551, S0552 · [原页](original.pdf#page=35)

**Original:** The TˆL gate is implemented with the non-deterministic circuit shown in Fig. 30. Given the input ancilla state |θLi = |gLi + e iθ|eLi, the output |φLi of this circuit is |φLi = Xˆ pZ L RˆZ ((−1)pZ θ)|ψLi. (51) The first operator is a byproduct operator, whose power pZ is equal to 0(1) if the ZˆL measurement MZ of the logical qubit state is +1(−1). The second operator is a rotation by the angle θ, RˆZ(θ) = " 1 0 0 e iθ # . (52) For the TˆL gate, the rotation angle is θ = +π/4(−π/4) depending on the sign +1(−1) of the ZˆL measurement.

**中文:** T̂_L用图30的非确定性电路实现。若输入辅助态为|θ_L⟩=|g_L⟩+e^{iθ}|e_L⟩，电路输出为|φ_L⟩=X̂_L^{p_Z}R̂_Z((−1)^{p_Z}θ)|ψ_L⟩。（51）第一个因子是副产算符：逻辑态的Ẑ_L测量M_Z为+1（−1）时，p_Z分别为0（1）。第二个因子是角度θ的旋转，R̂_Z(θ)=[[1,0],[0,e^{iθ}]]。（52）对于T̂_L门，Ẑ_L测量符号为+1（−1）时，旋转角为+π/4（−π/4）。

**解读（阅读者补充）:** 原文辅助态表达式省去1/√2。两分支分别产生R_Z(θ)与XR_Z(−θ)，后者除了X帧还把角度反向；因此T电路的坏分支不能仅用Pauli帧消除，必须补S。

<details><summary>原版段落与公式截图</summary>

![S0549 原文](assets/source_S0549_1.png)

</details>

<a id="S0553"></a>

<a id="S0554"></a>

<a id="S0555"></a>

**Source:** p.35 S0553, S0554, S0555 · [原页](original.pdf#page=35)

**Original:** We can test this circuit with the input state |ψi = α|gi + β|ei (dropping the L subscript) and the ancilla state with θ = π/4 (this is the state |ALi). Hence the initial state is (|gi + e iπ/4 |ei)|ψi = α|ggi + β|gei + e iπ/4α|egi + e iπ/4β|eei. (53)

**中文:** 可把输入态|ψ⟩=α|g⟩+β|e⟩以及θ=π/4的辅助态（即|A_L⟩）代入检验；暂省L下标。初态因此为(|g⟩+e^{iπ/4}|e⟩)|ψ⟩=α|gg⟩+β|ge⟩+e^{iπ/4}α|eg⟩+e^{iπ/4}β|ee⟩。（53）

**解读（阅读者补充）:** 这里第一根线是A辅助态并作CNOT控制，第二根线是输入数据态并作目标；输出最后留在原辅助线上，属于门传态。归一化因子在推导中省去。

<details><summary>原版段落与公式截图</summary>

![S0553 原文](assets/source_S0553_1.png)

</details>

<a id="S0556"></a>

**Source:** p.35 S0556 · [原页](original.pdf#page=35)

**Original:** The CNOT transforms this to α|ggi + β|gei + e iπ/4α|eei + e iπ/4β|egi = = (α|gi + e iπ/4β|ei)|gi + (β|gi + e iπ/4α|ei)|ei. (54) If we measure the second qubit in |gi, i.e. we have the outcome MZ = 1, the first qubit state is α|gi+e iπ/4β|ei, which is precisely TˆL|ψLi, so we have succeeded. If instead we measure the second qubit in |ei, i.e. the measurement outcome is MZ = −1, the first qubit state is

**中文:** CNOT将其变为α|gg⟩+β|ge⟩+e^{iπ/4}α|ee⟩+e^{iπ/4}β|eg⟩=(α|g⟩+e^{iπ/4}β|e⟩)|g⟩+(β|g⟩+e^{iπ/4}α|e⟩)|e⟩。（54）若测得第二比特为|g⟩，即M_Z=+1，第一比特态就是α|g⟩+e^{iπ/4}β|e⟩，恰为T̂_L|ψ_L⟩，因而成功。若第二比特测为|e⟩，即M_Z=−1，第一比特态为……

**解读（阅读者补充）:** 把展开式按第二比特的测量结果分组，即可直接读出两种条件输出；测量破坏第二比特，而量子信息已转移到第一比特。

<details><summary>原版段落与公式截图</summary>

![S0556 原文](assets/source_S0556_1.png)

</details>

<a id="S0557"></a>

<a id="S0558"></a>

<a id="S0559"></a>

<a id="S0560"></a>

<a id="S0561"></a>

**Source:** p.35 S0557, S0558, S0559, S0560, S0561 · [原页](original.pdf#page=35)

**Original:** β|gi + e iπ/4α|ei = Xˆ e iπ/4α|gi + β|ei = e iπ/4Xˆ α|gi + βe−iπ/4 |ei , (55)

**中文:** ……β|g⟩+e^{iπ/4}α|e⟩=X̂(e^{iπ/4}α|g⟩+β|e⟩)=e^{iπ/4}X̂(α|g⟩+βe^{−iπ/4}|e⟩)。（55）

**解读（阅读者补充）:** 提出e^{iπ/4}后，剩余正是XT†作用于原输入态；共同相位不影响任何后续测量。

<details><summary>原版段落与公式截图</summary>

![S0557 原文](assets/source_S0557_1.png)

</details>

<a id="S0562"></a>

<a id="S0563"></a>

**Source:** p.35 S0562, S0563 · [原页](original.pdf#page=35)

**Original:** which is XˆLTˆ† L |ψLi multiplied by an overall phase, which can be neglected. Hence approximately half of the times we run the circuit we will succeed in generating TˆL|ψLi, signaled by the measurement MZ = +1. However, the other times we run the circuit the measurement MZ = −1 will signal the output state |φLi = XˆLRˆZ(−π/4)|ψLi = XˆLTˆ† L |ψLi. (56) In this case, to achieve the desired result, we must fix the output using SˆLTˆ† L = TˆL. There is a slight complication if there are byproduct XˆL or ZˆL operators, which we discuss in the next section; here we assume there are no byproduct operators. The correction to the output is achieved by applying SˆL to |φLi: SˆL|φLi = SˆL(XˆLTˆ† L |ψLi) = XˆLSˆ† L Tˆ† L |ψLi = XˆL(ZˆLSˆL)Tˆ† L |ψLi = (XˆLZˆL)TˆL|ψLi, (57)

**中文:** 这就是X̂_LT̂_L†|ψ_L⟩乘以一个可忽略的整体相位。因此，运行电路时大约一半会成功生成T̂_L|ψ_L⟩，由M_Z=+1标示；其余时候M_Z=−1标示输出为|φ_L⟩=X̂_LR̂_Z(−π/4)|ψ_L⟩=X̂_LT̂_L†|ψ_L⟩。（56）这时必须利用Ŝ_LT̂_L†=T̂_L修正输出，以获得目标结果。若已有X̂_L或Ẑ_L副产，情况稍复杂，将在下节讨论；这里先假定没有此类副产。对|φ_L⟩施加Ŝ_L便可纠正：Ŝ_L|φ_L⟩=Ŝ_L(X̂_LT̂_L†|ψ_L⟩)=X̂_LŜ_L†T̂_L†|ψ_L⟩=X̂_L(Ẑ_LŜ_L)T̂_L†|ψ_L⟩=(X̂_LẐ_L)T̂_L|ψ_L⟩。（57）

**解读（阅读者补充）:** 跨过X时S变为S†（另有整体i），所以修正后的帧是XZ而非仅X。所有非Pauli角度已纠正成目标T，剩余XZ才能完全由软件追踪。

<details><summary>原版段落与公式截图</summary>

![S0562 原文](assets/source_S0562_1.png)

</details>

<a id="S0564"></a>

<a id="S0565"></a>

**Source:** p.35 S0564, S0565 · [原页](original.pdf#page=35)

**Original:** where we use the identity SˆLXˆL = i XˆLSˆ† L and drop the unimportant phase factor of i. Hence passing the output state |φLi through the SˆL circuit gives the result (XˆLZˆL)TˆL|ψLi, where XˆLZˆL are byproduct operators that are handled by the control software. If we need to perform Tˆ† L , we use the circuit in Fig. 30, and about half the time we will get the measurement outcome MZ = −1, which indicates the circuit produced XˆLTˆ† L , which is the desired output (with a byproduct operator XˆL). The other half of the time we get the measurement outcome MZ = +1, and we can correct

**中文:** 这里用了Ŝ_LX̂_L=iX̂_LŜ_L†，并略去无关紧要的整体相位i。因此，将输出|φ_L⟩送入Ŝ_L电路，得到(X̂_LẐ_L)T̂_L|ψ_L⟩，其中X̂_LẐ_L副产由控制软件处理。若需实现T̂_L†，仍使用图30电路：大约一半时候M_Z=−1，表示电路产生X̂_LT̂_L†，即带有X̂_L副产的目标输出；另一半M_Z=+1，则可把电路输出……（接下页）

**解读（阅读者补充）:** 为实现T†，需要补S的是原本产生T的分支，触发规则与实现T相反。相位i被忽略的前提是整体相位，不是可影响相对相位的局部条件项。

<details><summary>原版段落与公式截图</summary>

![S0564 原文](assets/source_S0564_1.png)
![S0564 原文](assets/source_S0564_2.png)

</details>

<a id="P36"></a>
## 原PDF第36页


图表说明 F030 已放在首次实质讨论处：[跳到图表](#F030)。

<a id="S0568"></a>

**Source:** p.36 S0568 · [原页](original.pdf#page=36)

**Original:** the circuit output TˆL|ψLi by applying SˆL, as SˆLTˆL = ZˆLTˆ† L ; this is done using the SˆL circuit, with the output including the byproduct operator ZˆL that is handled by the control software.

**中文:** （接上页）……T̂_L|ψ_L⟩通过施加Ŝ_L来纠正，因为Ŝ_LT̂_L=Ẑ_LT̂_L†。这通过Ŝ_L电路实现，输出包含由控制软件处理的Ẑ_L副产。

**解读（阅读者补充）:** 目标是T†时，原本T分支经S得到ZT†，Z作为帧记录即可；原本XT†分支则无需S，只记录X。

<details><summary>原版段落与公式截图</summary>

![S0568 原文](assets/source_S0568_1.png)

</details>

<a id="S0569"></a>

**Source:** p.36 S0569 · [原页](original.pdf#page=36)

**Original:** A. Commuting XˆL and ZˆL through SˆL and TˆL

**中文:** A. 将X̂_L与Ẑ_L穿过Ŝ_L和T̂_L

**解读（阅读者补充）:** 本节讨论带有未落实Pauli帧的输入如何通过相位门及条件测量电路传播。

<a id="S0570"></a>

**Source:** p.36 S0570 · [原页](original.pdf#page=36)

**Original:** We turn briefly to the issue of commuting the XˆL and ZˆL operators through the SˆL and TˆL gates, which is necessary if the classical control hardware is to handle all XˆL and ZˆL operations, as discussed in Sect. IX. The commutation relations are most easily worked out using the circuits that implement SˆL and TˆL, Figs. 29 and 30.

**中文:** 简要讨论将X̂_L与Ẑ_L算符交换通过Ŝ_L和T̂_L门的问题。如第IX节所述，若要由经典控制硬件处理全部X̂_L、Ẑ_L操作，就必须知道这些关系。利用实现Ŝ_L、T̂_L的图29、30电路，最容易推导出这些交换关系。

**解读（阅读者补充）:** Pauli帧允许省略物理X、Z门，但逻辑S、T会影响帧的传播；T尤其需要将帧信息用于测量解释与条件S的选择。

<details><summary>原版段落与公式截图</summary>

![S0570 原文](assets/source_S0570_1.png)

</details>

<a id="S0571"></a>

**Source:** p.36 S0571 · [原页](original.pdf#page=36)

**Original:** First we show that ZˆL and SˆL commute, which can be seen by applying the SˆL circuit to the input state ZˆL|ψLi. We have an implicit ˆIL operation on the CNOT target state |YLi, and we can commute the operator pair ZˆL⊗ˆIL through the first CNOT, as ZˆL ⊗ ˆIL → ZˆL ⊗ ˆIL. The Hadamard and the identity operator commute, and ZˆL ⊗ ˆIL can then be commuted through the second CNOT. The second Hadamard likewise commutes with ˆIL, so the operator pair ZˆL ⊗ ˆIL can be commuted through the entire circuit. Hence ZˆL and SˆL commute. This result should not be surprising, as the SˆL gate represents a form of logical rotation about the Zˆ axis, and therefore should commute with ZˆL.

**中文:** 先说明Ẑ_L与Ŝ_L对易，可将Ŝ_L电路施加于输入Ẑ_L|ψ_L⟩来观察。CNOT目标辅助态|Y_L⟩上隐含一个Î_L，于是算符对Ẑ_L⊗Î_L通过第一个CNOT时仍为Ẑ_L⊗Î_L。Hadamard与恒等算符对易，随后Ẑ_L⊗Î_L又可交换通过第二个CNOT；第二个Hadamard同样与Î_L对易，因此该算符对可通过整个电路。故Ẑ_L与Ŝ_L对易。这不令人意外：Ŝ_L代表绕Ẑ轴的一种逻辑旋转，当然应与Ẑ_L对易。

**解读（阅读者补充）:** S与Z均为计算基对角算符，矩阵上即可直接验证；电路推导同时说明没有在辅助态上留下额外非平凡帧。

<details><summary>原版段落与公式截图</summary>

![S0571 原文](assets/source_S0571_1.png)

</details>

<a id="S0572"></a>

<a id="S0573"></a>

**Source:** p.36 S0572, S0573 · [原页](original.pdf#page=36)

**Original:** When passing the XˆL operator through the SˆL circuit, we have for the first CNOT transformation XˆL ⊗ ˆIL → XˆL ⊗XˆL, and commuting through the Hadamard, which acts on the second operator, we have XˆL ⊗ XˆL → XˆL ⊗ ZˆL. The second CNOT performs the transformation XˆL ⊗ZˆL → YˆL ⊗YˆL, and the second Hadamard does not affect the second YˆL (other than an unimportant sign change). Hence XˆL ⊗ ˆIL is transformed to YˆL ⊗ YˆL, and

**中文:** 将X̂_L穿过Ŝ_L电路时，第一个CNOT给出X̂_L⊗Î_L→X̂_L⊗X̂_L。再通过作用在第二因子上的Hadamard，得到X̂_L⊗Ẑ_L。第二个CNOT将X̂_L⊗Ẑ_L变为Ŷ_L⊗Ŷ_L，第二个Hadamard除无关紧要的符号变化外不改变第二个Ŷ_L。因此X̂_L⊗Î_L变为Ŷ_L⊗Ŷ_L，并且……（下文续）

**解读（阅读者补充）:** 两次CNOT与H共同把控制输入的X帧变为控制与辅助上的Ŷ=ZX；同一比特乘积的次序决定符号。

<details><summary>原版段落与公式截图</summary>

![S0572 原文](assets/source_S0572_1.png)

</details>

<a id="S0574"></a>

**Source:** p.36 S0574 · [原页](original.pdf#page=36)

**Original:** the control software must note the byproduct operator transformation XˆL → YˆL = ZˆLXˆL on the output state, with the two byproduct operators handled in software. An additional YˆL also appears on the ancilla |YLi, but as YˆL|YLi = i|YLi, this does nothing other than the unimportant phase factor i, which can be ignored.

**中文:** ……控制软件必须记录输出上的副产变换X̂_L→Ŷ_L=Ẑ_LX̂_L，并在软件中处理这两个副产。辅助态|Y_L⟩上也出现额外Ŷ_L，但Ŷ_L|Y_L⟩=i|Y_L⟩，只带来可忽略的整体相位i。

**解读（阅读者补充）:** S把X帧变为ZX帧；辅助态是本文ZX的i本征态，额外作用不改变其物理态。这里必须遵循ZX实际代数，不能把本征值i擅改成通常σ_y的+1。

<details><summary>原版段落与公式截图</summary>

![S0574 原文](assets/source_S0574_1.png)

</details>

<a id="S0575"></a>

<a id="S0576"></a>

**Source:** p.36 S0575, S0576 · [原页](original.pdf#page=36)

**Original:** In summary then, the SˆL gate commutes with ZˆL and XˆL as follows: ( SˆLZˆL → ZˆLSˆL, SˆLXˆL → ZˆLXˆLSˆL. (58)

**中文:** 总之，Ŝ_L与Ẑ_L、X̂_L的交换关系为：Ŝ_LẐ_L→Ẑ_LŜ_L；Ŝ_LX̂_L→Ẑ_LX̂_LŜ_L。（58）

**解读（阅读者补充）:** 第二条省略整体相位，只表示Pauli帧传播规则，而非包含全部相位的严格矩阵等式。Z帧保持，X帧增加Z。

<details><summary>原版段落与公式截图</summary>

![S0575 原文](assets/source_S0575_1.png)

</details>

<a id="S0577"></a>

<a id="S0578"></a>

<a id="S0579"></a>

**Source:** p.36 S0577, S0578, S0579 · [原页](original.pdf#page=36)

**Original:** To show that ZˆL and TˆL commute, we use similar reasoning using the circuit in Fig. 30. As TˆL also represents a form of rotation about Zˆ, this makes sense. There is a slight wrinkle when we get the measurement outcome MZ = −1, which means that a SˆL gate will be applied, in this case to the state |φLi = XˆLTˆ† L (ZˆL|ψLi). Then we have SˆL|φLi = SˆLXˆLTˆ† L (ZˆL|ψLi) = XˆLSˆ† LZˆLTˆ† L |ψLi = XˆLZˆLSˆ† L Tˆ† L |ψLi = XˆLZˆLZˆLSˆLTˆ† L |ψLi = XˆLTˆL|ψLi, (59)

**中文:** 要说明Ẑ_L与T̂_L对易，可对图30电路作类似推理。T̂_L也是绕Ẑ轴的某种旋转，这样的结果合理。稍微复杂的是M_Z=−1的情形：此时会对|φ_L⟩=X̂_LT̂_L†(Ẑ_L|ψ_L⟩)施加Ŝ_L。于是Ŝ_L|φ_L⟩=Ŝ_LX̂_LT̂_L†(Ẑ_L|ψ_L⟩)=X̂_LŜ_L†Ẑ_LT̂_L†|ψ_L⟩=X̂_LẐ_LŜ_L†T̂_L†|ψ_L⟩=X̂_LẐ_LẐ_LŜ_LT̂_L†|ψ_L⟩=X̂_LT̂_L|ψ_L⟩。（59）

**解读（阅读者补充）:** 输入Z与坏分支原本的Z副产相消，因此这一分支最终只剩X帧。推导按上下文忽略整体i；T与Z的严格对易性本身可从对角矩阵直接验证。

<details><summary>原版段落与公式截图</summary>

![S0577 原文](assets/source_S0577_1.png)

</details>

<a id="S0580"></a>

**Source:** p.36 S0580 · [原页](original.pdf#page=36)

**Original:** which is the desired result, with a byproduct operator XˆL that is handled by the control software.

**中文:** 这就是所需结果，附带由控制软件处理的X̂_L副产。

**解读（阅读者补充）:** 与无输入帧的坏分支XZ相比，输入的Z改变最终帧为X，目标逻辑T仍正确。

<details><summary>原版段落与公式截图</summary>

![S0580 原文](assets/source_S0580_1.png)

</details>

<a id="S0581"></a>

**Source:** p.36 S0581 · [原页](original.pdf#page=36)

**Original:** The commutation of XˆL through the TˆL gate is similar. We take the input state XˆL|ψLi, and commute XˆL through the CNOT with an implicit ˆIL operating on the CNOT control qubit. The CNOT takes ˆIL ⊗ XˆL → ˆIL ⊗ XˆL. Hence we have an additional XˆL that reverses the sign of the terminal MZ measurement. If after applying this XˆL, the measurement outcome is MZ = −1, we have the correct output, TˆL|ψLi.

**中文:** 将X̂_L穿过T̂_L门的处理也类似。取输入X̂_L|ψ_L⟩，令CNOT控制比特上隐含Î_L，把X̂_L穿过CNOT。由于Î_L⊗X̂_L→Î_L⊗X̂_L，额外X̂_L仍在末端，并使最终M_Z测量反号。若计入这个X̂_L后测量结果为M_Z=−1，就得到正确输出T̂_L|ψ_L⟩。

**解读（阅读者补充）:** T不是Clifford门，X帧不能仅通过一个固定Pauli共轭规则越过它。这里利用X翻转被测Z读数，改变经典分支解释；原始物理读数与包含帧修正的有效读数必须区分。

<details><summary>原版段落与公式截图</summary>

![S0581 原文](assets/source_S0581_1.png)

</details>

<a id="S0582"></a>

<a id="S0583"></a>

**Source:** p.36 S0582, S0583 · [原页](original.pdf#page=36)

**Original:** However, if after applying XˆL, the measurement gives MZ = +1, the circuit will apply SˆL to |φLi = XˆLTˆ† L |ψLi. Using SˆLTˆ† L = TˆL, and dropping global phase factors, we have SˆL|φLi = SˆL(XˆLTˆ† L |ψLi) = XˆLSˆ† L Tˆ† L |ψLi = XˆLZˆLSˆLTˆ† L |ψLi = XˆLZˆLTˆL|ψLi, (60)

**中文:** 但若计入X̂_L后，测量给出M_Z=+1，电路会对|φ_L⟩=X̂_LT̂_L†|ψ_L⟩施加Ŝ_L。用Ŝ_LT̂_L†=T̂_L并忽略整体相位，有Ŝ_L|φ_L⟩=Ŝ_L(X̂_LT̂_L†|ψ_L⟩)=X̂_LŜ_L†T̂_L†|ψ_L⟩=X̂_LẐ_LŜ_LT̂_L†|ψ_L⟩=X̂_LẐ_LT̂_L|ψ_L⟩。（60）

**解读（阅读者补充）:** 本文此处的条件以额外X帧作用后的测量标签表述，与无帧图30的触发标签相反。必须在控制软件中统一原始读数、帧修正读数与是否施S的定义；不能把T与X说成普通对易关系。

<details><summary>原版段落与公式截图</summary>

![S0582 原文](assets/source_S0582_1.png)

</details>

<a id="S0584"></a>

**Source:** p.36 S0584 · [原页](original.pdf#page=36)

**Original:** which is as desired, with the appearance of two byproduct operators XˆLZˆL.

**中文:** 结果正如所需，但出现两个副产算符X̂_LẐ_L。

**解读（阅读者补充）:** 通过条件S把非Clifford分支纠正后，剩余XZ为纯Pauli帧，可以推迟到后续门传播或最终测量解释。

<details><summary>原版段落与公式截图</summary>

![S0584 原文](assets/source_S0584_1.png)

</details>

<a id="S0585"></a>

**Source:** p.36 S0585 · [原页](original.pdf#page=36)

**Original:** We summarize the TˆL logic circuit outcomes, as well as the commutation of TˆL with ZˆL and XˆL in Table IV.

**中文:** 表IV汇总了T̂_L逻辑电路的输出，以及T̂_L与Ẑ_L、X̂_L交换通过时的结果。

**解读（阅读者补充）:** 表格在下一页；本页正文已经推导无输入帧、输入Z帧和输入X帧三种情况的分支处理。

<details><summary>原版段落与公式截图</summary>

![S0585 原文](assets/source_S0585_1.png)

</details>

<a id="S0586"></a>
<a id="C034"></a>

**Source:** p.37 S0586 · [原页](original.pdf#page=37)

<a id="T004"></a>

![T004](assets/T004.png)

**Placed near:** S0585; source p.37

**Original:** TABLE IV. TˆL logic circuit outcomes and commutation relations for TˆL with ZˆL and XˆL. The measurement MZ indicates which state is output from the circuit. .

**中文:** 表IV．T̂_L逻辑电路的输出结果，以及T̂_L与Ẑ_L、X̂_L之间的对易关系。测量M_Z指明电路输出的是哪一种状态。

**解读（阅读者补充）:** 阅读该表时，应按M_Z分支判断输出门及其副产物算符；表内各行的完整结果由原表图像保留。

<details><summary>原版段落与公式截图</summary>

![S0586 原文](assets/source_S0586_1.png)

</details>

<a id="P37"></a>
## 原PDF第37页


图表说明 T004 已放在首次实质讨论处：[跳到图表](#T004)。

<a id="S0587"></a>

**Source:** p.37 S0587 · [原页](original.pdf#page=37)

**Original:** B. Short qubits and state distillation

**中文:** B．短量子比特与态蒸馏

**解读（阅读者补充）:** 本小节先用短码距缺陷注入任意相位态，再通过编码电路把粗糙的辅助态纯化为逻辑门所需的资源态。

<a id="S0588"></a>

<a id="S0589"></a>

<a id="S0590"></a>

**Source:** p.37 S0588, S0589, S0590 · [原页](original.pdf#page=37)

**Original:** The ancilla |YLi and |ALi states used in the SˆL and TˆL gates are XˆL rotations of |gLi by 90◦ and 45◦ , respectively, which are not easy to perform in the surface code. Consider a distance d = 3 Z-cut qubit, with XˆL = Xˆ 1Xˆ 2Xˆ 3 the operator chain connecting the two Z-cut holes. There is no obvious way to perform an arbitrary rotation of this logical qubit. For example, how would we perform a differential rotation of the state |ψLi using ǫXˆL, with the desired final state (ˆIL + ǫXˆL)|ψLi? You cannot perform this rotation by operating with ˆI + ǫXˆ j on each of the j = 1, 2, 3 data qubits, as this will give the result (ˆI + ǫXˆ 1 + ǫXˆ 2 + ǫXˆ 3))|ψLi, to first order in ǫ, which is not what we want. To get around this problem, we need to create a qubit in which the XˆL chain is just one qubit in length; such a “short qubit” would of course be error-prone, but if we minimize the number of surface code cycles in which the qubit remains small, these errors will not accumulate significantly.

**中文:** Ŝ_L和T̂_L门所用的辅助态|Y_L⟩和|A_L⟩，分别相当于把|g_L⟩绕X̂_L旋转90°和45°；在表面码中，这种旋转并不容易实施。考虑码距d=3的Z切割量子比特，其中X̂_L=X̂_1X̂_2X̂_3是连接两个Z切割孔洞的算符链。对这个逻辑量子比特做任意旋转，并没有显而易见的方法。例如，怎样利用εX̂_L对|ψ_L⟩作无穷小旋转，使末态成为(Î_L+εX̂_L)|ψ_L⟩？不能分别对j=1、2、3三个数据量子比特施加Î+εX̂_j，因为保留ε的一阶项时，这会给出(Î+εX̂_1+εX̂_2+εX̂_3)|ψ_L⟩，并非所需结果。为绕过这一问题，我们需要创建一个X̂_L链长度仅为一个量子比特的逻辑量子比特。这样的“短量子比特”当然容易出错，但只要尽量缩短它保持小尺寸的表面码周期数，错误就不会显著累积。

**解读（阅读者补充）:** 局域旋转的一阶生成元是各单体X之和；逻辑旋转的生成元却是多体X乘积，二者不同。把逻辑算符缩成单体即可用物理旋转注入态，随后必须迅速扩大码距。原文开头关于旋转轴的表述应结合后面的具体Z轴态注入定义理解。

<details><summary>原版段落与公式截图</summary>

![S0588 原文](assets/source_S0588_1.png)

</details>

<a id="S0591"></a>

**Source:** p.37 S0591 · [原页](original.pdf#page=37)

**Original:** We can create and initialize a short X-cut qubit using the procedure shown in Fig. 31, which is known as “state injection”; details are in Appendix K.

**中文:** 我们可以用图31所示的方法创建并初始化一个短X切割量子比特，这个过程称为“态注入”；细节见附录K。

**解读（阅读者补充）:** 态注入把可直接控制的单物理量子比特态提升为编码逻辑态；其初始精度主要受物理控制精度限制。

<details><summary>原版段落与公式截图</summary>

![S0591 原文](assets/source_S0591_1.png)

</details>

<a id="S0596"></a>
<a id="C035"></a>

**Source:** p.37 S0596 · [原页](original.pdf#page=37)

<a id="F031"></a>

![F031](assets/F031.png)

**Placed near:** S0591; source p.37

**Original:** FIG. 31. (Color online) Sequence to generate a short X-cut qubit. (a) Surface code array, with the array extending indefinitely outside the region shown here. (b) Two Xˆ stabilizers are turned off, creating a short X-cut qubit, with a single data qubit separating the two holes. (c) In the next surface code cycle, the central data qubit (qubit 5) is measured along Xˆ simultaneously with the measurement of the four-terminal Zˆ stabilizers adjacent to it; the remainder of the array has the standard surface code cycle for all stabilizers. This creates a logical qubit initialized in either |+Li (X5 = +1) or |−Li (X5 = −1). Prior to starting the next surface code cycle, the central data qubit is rotated using RˆZ (θ) to the desired final state |gLi + e iθ|eLi. (d) The surface code stabilization is restarted. After this the short qubit is enlarged to protect against errors.

**中文:** 图31．（在线版为彩色）生成短X切割量子比特的步骤。(a) 表面码阵列，在图示区域之外无限延伸。(b) 关闭两个X̂稳定子，创建短X切割量子比特，两个孔洞之间仅隔一个数据量子比特。(c) 在下一个表面码周期中，沿X̂测量中央数据量子比特（第5号），同时测量其相邻的四端Ẑ稳定子；阵列其他部分的所有稳定子仍执行标准表面码周期。这会创建一个初始化为|+_L⟩（X₅=+1）或|−_L⟩（X₅=−1）的逻辑量子比特。在下一个表面码周期开始前，用R̂_Z(θ)旋转中央数据量子比特，得到所需末态|g_L⟩+e^{iθ}|e_L⟩。(d) 重新启动表面码稳定过程，随后扩大短量子比特以保护其免受错误。

**解读（阅读者补充）:** 看图时抓住“停测两个X稳定子—测中央X—施加物理Z旋转—恢复稳定并扩大”的顺序。图中态表达式省略归一化；中央X与邻近Z稳定子不逐一对易，附录K以它们的乘积解释为何仍可跟踪信息。

<details><summary>原版段落与公式截图</summary>

![S0596 原文](assets/source_S0596_1.png)

</details>

<a id="S0592"></a>

<a id="S0593"></a>

<a id="S0594"></a>

<a id="S0595"></a>

**Source:** p.37 S0592, S0593, S0594, S0595 · [原页](original.pdf#page=37)

**Original:** The state injected in the short qubit is necessarily imprecise; even the best possible classically-controlled state preparation will have insufficient precision to achieve error rates below 10−14, needed for our example Shor’s algorithm problem. The two target states we are interested in, |YLi and |ALi, can however be made significantly more precise through distillation. This is a probabilistic process in which an imperfect input state can be purified by multiple executions of a particular logic circuit, with the output state from each execution rapidly approaching the perfect desired result. Circuits for distilling the |YLi and |ALi ancilla states are shown in Figs. 32 and 33, which implement the 7-qubit Steane [50] and the 15-qubit Reed-Muller encodings [17], respectively. These circuits may look very complicated, but the reader should note that these circuits only involve single-control, multitarget logical CNOTs, and as discussed in Sect. XIV E, these CNOTs take the same number of surface code cycles as a single-target logical CNOT. Hence, to complete the |YLi distillation, only six logical CNOT cycles are

**中文:** 注入短量子比特的态必然不够精确；即便使用尽可能好的经典控制态制备，也不足以达到我们所举Shor算法问题要求的低于10⁻¹⁴的错误率。不过，我们关心的两个目标态|Y_L⟩和|A_L⟩，可以通过蒸馏显著提高精度。蒸馏是一个概率过程：反复执行特定逻辑电路，可以纯化不完美的输入态，使各次执行所得输出态迅速逼近理想目标态。用于蒸馏|Y_L⟩和|A_L⟩辅助态的电路分别见图32和图33，实现的是7量子比特Steane编码[50]和15量子比特Reed–Muller编码[17]。这些电路看起来或许很复杂，但应注意，它们只涉及单控制、多目标逻辑CNOT；如第XIV E节所述，这些CNOT所需的表面码周期数，与单目标逻辑CNOT相同。因此，完成|Y_L⟩蒸馏只需要六个逻辑CNOT周期，

**解读（阅读者补充）:** 蒸馏的资源代价主要是多份输入态和并行逻辑量子比特，而不是图中每个CNOT图标都串行占用时间。这里的10⁻¹⁴是算法总体规模倒推出的单资源态精度要求。末句接本页图注之后的正文。

<details><summary>原版段落与公式截图</summary>

![S0592 原文](assets/source_S0592_1.png)

</details>

<a id="S0602"></a>
<a id="C036"></a>

**Source:** p.38 S0602 · [原页](original.pdf#page=38)

<a id="F032"></a>

![F032](assets/F032.png)

**Placed near:** S0592; source p.38

**Original:** FIG. 32. (Color online) Distillation circuit for the |YLi ancilla state. A logical Bell pair is created (dashed box, bottom left), and one qubit from the pair is encoded with 6 ancilla logical qubits using the Steane code [17, 51]. The seven encoded qubits are then each rotated with an SˆL gate (dotted blue); the ancilla states used by the SˆL gates are precisely the |YLi states that are being purified, produced in the first round of distillation by state injection in a short qubit, or are from a prior round of distillation. The output from each SˆL gate is then measured along XˆL, and the results indicate whether the output state |ψLi in the other qubit of the Bell pair should be discarded, or is a purified version of |YLi, possibly involving a ZˆL phase-flip (in software) as discussed in the main text.

**中文:** 图32．（在线版为彩色）|Y_L⟩辅助态的蒸馏电路。创建一个逻辑Bell对（左下虚线框），再用Steane码[17,51]将其中一个量子比特与6个辅助逻辑量子比特编码。随后，对七个编码量子比特各施加一次Ŝ_L门（蓝色点线）；这些Ŝ_L门所用的辅助态，正是待纯化的|Y_L⟩态：第一轮由短量子比特态注入产生，或者来自上一轮蒸馏。对每个Ŝ_L门的输出沿X̂_L测量，结果指明Bell对另一量子比特中的输出态|ψ_L⟩应当丢弃，还是已经成为纯化的|Y_L⟩；后者可能还带有正文所述的Ẑ_L相位翻转，需要在软件中处理。

**解读（阅读者补充）:** 虚线框提供输出端口，编码区提供冗余，末端七次X测量决定“接受/拒绝”和Pauli帧。输出态的物理位置是Bell对中没有进入编码块的另一半。

<details><summary>原版段落与公式截图</summary>

![S0602 原文](assets/source_S0602_1.png)

</details>

图表说明 F031 已放在首次实质讨论处：[跳到图表](#F031)。

<a id="S0597"></a>

**Source:** p.37 S0597 · [原页](original.pdf#page=37)

**Original:** needed, and for the |ALi distillation, at most eight such cycles are needed. Hence the temporal overhead to complete a distillation is actually relatively small; the surface code can implement these circuits very efficiently.

**中文:** 而|A_L⟩蒸馏最多需要八个这样的周期。因此，完成蒸馏的时间开销实际上相对较小；表面码可以非常高效地实现这些电路。

**解读（阅读者补充）:** 接本页前面的六周期比较：多目标CNOT的并行性质让蒸馏深度较浅，但这些“逻辑周期”仍须乘上与码距有关的物理稳定周期。

<details><summary>原版段落与公式截图</summary>

![S0597 原文](assets/source_S0597_1.png)

</details>

<a id="S0598"></a>

<a id="S0599"></a>

<a id="S0600"></a>

<a id="S0601"></a>

**Source:** p.37 S0598, S0599, S0600, S0601 · [原页](original.pdf#page=37)

**Original:** In the circuit shown in Fig. 32, a logical Bell pair is created, and one logical qubit from the pair is entangled with six other logical qubits using the Steane code. Each of the seven encoded qubits is then rotated with an approximate SˆL gate, each of these gates using an approximate |YˆLi states as an ancilla. In the first stage of distillation, each of these ancilla states is directly produced by state injection in a short qubit, while in later distillation stages the ancillae will be purified versions of these states. The distillation circuit generates one output state |ψLi in the other logical qubit of the Bell pair, and performs seven XˆL measurements of the other qubits. The measurement outcomes are used to interpret the output state |ψLi, by evaluating the three Steane code Xˆ stabilizers Xˆ S1 = XˆL3XˆL4XˆL5XˆL6, Xˆ S2 = XˆL2XˆL5XˆL6XˆL7 and Xˆ S3 = XˆL1XˆL4XˆL6XˆL7 (numbering as in Fig. 32). These products are evaluated by taking the appropriate

**中文:** 在图32的电路中，首先创建一个逻辑Bell对，再用Steane码把其中一个逻辑量子比特与另外六个逻辑量子比特纠缠起来。随后，对七个编码量子比特分别施加近似Ŝ_L门；每个门都使用一个近似|Y_L⟩态作为辅助态。在第一层蒸馏中，这些辅助态直接由短量子比特中的态注入产生；在后续蒸馏层中，则使用已纯化过的此类态。蒸馏电路在Bell对的另一个逻辑量子比特中生成输出态|ψ_L⟩，并对其余七个量子比特实施七次X̂_L测量。测量结果通过求出Steane码的三个X̂稳定子来解释输出态|ψ_L⟩：X̂_S1=X̂_L3X̂_L4X̂_L5X̂_L6，X̂_S2=X̂_L2X̂_L5X̂_L6X̂_L7，X̂_S3=X̂_L1X̂_L4X̂_L6X̂_L7（编号见图32）。这些乘积由相应的

**解读（阅读者补充）:** 资源态通过近似S门进入Steane编码块；七次破坏性X测量同时提供错误检查奇偶性与输出Pauli帧信息。三个稳定子各由四个逻辑测量结果相乘求得，不是底层物理稳定子的直接读数。句末接下页。

<details><summary>原版段落与公式截图</summary>

![S0598 原文](assets/source_S0598_1.png)

</details>

<a id="P38"></a>
## 原PDF第38页


图表说明 F032 已放在首次实质讨论处：[跳到图表](#F032)。

<a id="S0603"></a>

**Source:** p.38 S0603 · [原页](original.pdf#page=38)

**Original:** products of the individual XˆLj measurements.24 If each of the stabilizer measurement outcomes {XS1, XS2, XS3} is equal to {+1, +1, +1}, then the output state |ψLi is a purified version of |YLi and will be kept (otherwise the state is discarded). If the product of all the individual logical measurements is XL1XL2 . . . XL7 = −1, nothing additional is needed, but if this product is +1, then the output will include a ZˆL byproduct operator.

**中文:** （接上页）单个X̂_Lj测量结果相乘来求出。²⁴ 如果三个稳定子测量结果{X_S1,X_S2,X_S3}都等于{+1,+1,+1}，输出态|ψ_L⟩就是纯化的|Y_L⟩，予以保留；否则丢弃。如果所有单个逻辑测量结果的乘积X_L1X_L2⋯X_L7=−1，则无需其他操作；如果该乘积为+1，输出态便包含一个Ẑ_L副产物算符。

**解读（阅读者补充）:** 接受条件检查三个编码奇偶性；全体七个结果的总奇偶性承担另一项任务，即确定输出是否带逻辑Z。通过条件后仍须记录该副产物，不能把接受等同于零修正。

<details><summary>原版段落与公式截图</summary>

![S0603 原文](assets/source_S0603_1.png)

</details>

<a id="S0604"></a>

**Source:** p.38 S0604 · [原页](original.pdf#page=38)

**Original:** If the ancilla |YLi states used in the SˆL gates in Fig. 32 are perfect, and the circuit is operated flawlessly, the output state |ψLi will always be a perfect |YLi. The ancilla |YLi states can however suffer from errors; a YˆL error does nothing, as YˆL|YLi = i|YLi, while ZˆL|YLi = |Y ⋆ L i and XˆL|YLi = −i|Y ⋆ L i. If there is a probability p of having an XˆL or ZˆL error, and the circuit is operated flawlessly, then the output state will have a probability 7p 3 ≪ p of having an error. The output will be successfully distilled with a probability 1 − 7p.

**中文:** 如果图32中Ŝ_L门所用的|Y_L⟩辅助态完全理想，而且电路运行无误，那么输出态|ψ_L⟩总会是完美的|Y_L⟩。不过，|Y_L⟩辅助态可能出错；Ŷ_L错误没有作用，因为Ŷ_L|Y_L⟩=i|Y_L⟩，而Ẑ_L|Y_L⟩=|Y_L*⟩，X̂_L|Y_L⟩=−i|Y_L*⟩。若出现X̂_L或Ẑ_L错误的概率为p，且电路运行无误，那么输出态出错概率为7p³≪p，成功蒸馏的概率为1−7p。

**解读（阅读者补充）:** 这是小p下的主导阶近似：能通过检查而残留的最小危险组合需要三个输入错误，故输出按p³缩放；单错通常触发拒绝，故接受率损失是一阶7p。本段与附录L对全局±i相位的写法不同；全局相位不改变物理态，原文各处表达在译文中保留。

<details><summary>原版段落与公式截图</summary>

![S0604 原文](assets/source_S0604_1.png)

</details>

<a id="S0605"></a>

**Source:** p.38 S0605 · [原页](original.pdf#page=38)

**Original:** Clearly the distillation converges rapidly to a nearly perfect output state. If one cycle of distillation does not result in a sufficiently accurate output, more cycles can be added. To run the circuit twice, one needs to prepare

**中文:** 显然，蒸馏会迅速收敛到近乎理想的输出态。如果一轮蒸馏所得输出精度仍不足，可以增加轮数。若要运行两轮电路，就需要制备

**解读（阅读者补充）:** 每一层用上一层的多个成功输出做输入，构成蒸馏树；所需原始资源态数按每层的输入份数幂次增长。此句接下页。

<details><summary>原版段落与公式截图</summary>

![S0605 原文](assets/source_S0605_1.png)

</details>

<a id="S0606"></a>

**Source:** p.38 S0606 · [原页](original.pdf#page=38)

**Original:** 24 Note that the Steane code stabilizers XˆSj are formed from products of logical operators, and are not to be confused with the surface code stabilizers!

**中文:** 24．注意，Steane码稳定子X̂_Sj是由逻辑算符的乘积构成的，不要与表面码稳定子混淆！

**解读（阅读者补充）:** 这里有两层编码：表面码保护每个逻辑量子比特，Steane码再把七个这样的逻辑量子比特组成蒸馏检查块。

<details><summary>原版段落与公式截图</summary>

![S0606 原文](assets/source_S0606_1.png)

</details>

<a id="S0607"></a>
<a id="C037"></a>

**Source:** p.38 S0607 · [原页](original.pdf#page=38)

<a id="F033"></a>

![F033](assets/F033.png)

**Placed near:** S0607; source p.38

**Original:** FIG. 33. (Color online) Distillation circuit for the |ALi ancilla state [19, 51]. (a) A logical Bell pair is created (dashed box, bottom left), and one qubit from the pair encoded with 14 ancilla logical qubits using the Reed-Muller code [17, 51]. The fifteen encoded logical qubits are then each rotated with a Tˆ† L gate (dotted blue). The ancillae for the Tˆ† L gates are the |ALi states that are being purified, prepared either by state injection in a short qubit or are produced in a previous distillation round. Following the Tˆ† L gates, fifteen XˆL measurements MX are made, with the measurement pattern indicating whether to discard the output state |ψLi of the other qubit of the Bell pair, or indicating that |ψLi is a purified |ALi state, possibly with an additional ZˆL byproduct operator. (b) Diagram for the Tˆ† L gate, which is similar to the TˆL gate in Fig. 30, with a CNOT using the imperfect |ALi (blue, light) as the control on the input state |χLi. When the measurement MZ = −1, the output is XˆLTˆ† L|χLi; the XˆL has no effect when the MX measurement is made in panel (a). When the measurement MZ = +1, the output is TˆL|χLi, and must be corrected (up to byproduct operators) using the SˆL circuit in Fig. 29, giving SˆLTˆL|χLi = ZˆLTˆ† L|χLi. The byproduct operator ZˆL will reverse the sign of the measurement MX that occurs after this gate in panel (a).

**中文:** 图33．（在线版为彩色）|A_L⟩辅助态的蒸馏电路[19,51]。(a) 创建逻辑Bell对（左下虚线框），再用Reed–Muller码[17,51]把其中一个量子比特与14个辅助逻辑量子比特编码。随后，对十五个编码逻辑量子比特各施加一次T̂_L†门（蓝色点线）。这些T̂_L†门的辅助态就是待纯化的|A_L⟩：由短量子比特态注入制备，或由前一轮蒸馏产生。T̂_L†门之后实施十五次X̂_L测量M_X，测量模式决定是丢弃Bell对另一量子比特的输出态|ψ_L⟩，还是将其视为纯化的|A_L⟩，后者可能附带Ẑ_L副产物算符。(b) T̂_L†门示意图，与图30中的T̂_L门类似：不完美的|A_L⟩（浅蓝色）作CNOT控制端，输入态|χ_L⟩作目标端。当M_Z=−1时，输出为X̂_LT̂_L†|χ_L⟩；(a)中实施M_X测量时，X̂_L不产生影响。当M_Z=+1时，输出为T̂_L|χ_L⟩，必须借助图29中的Ŝ_L电路修正（允许副产物算符），得到Ŝ_LT̂_L|χ_L⟩=Ẑ_LT̂_L†|χ_L⟩。Ẑ_L副产物会反转(a)中该门之后M_X测量的符号。

**解读（阅读者补充）:** 必须先修正各T†分支对应的X测量符号，再计算Reed–Muller稳定子；否则正常的门注入随机性会被误当成输入错误。M_Z=−1分支的X副产物与随后X测量对易。

<details><summary>原版段落与公式截图</summary>

![S0607 原文](assets/source_S0607_1.png)

</details>

<a id="P39"></a>
## 原PDF第39页


<a id="S0608"></a>

<a id="S0609"></a>

**Source:** p.39 S0608, S0609 · [原页](original.pdf#page=39)

**Original:** at least 72 = 49 approximate |YLi input states, with the outputs |ψLi of each distillation circuit providing the seven input states for the second distillation circuit.25 If the original states have a probability p of Xˆ or Zˆ errors, the first set of output states will have an error rate 7p 3 , and the output from the second distillation an error rate 7(7p 3 ) 3 = 74p 9 , with exponential improvement. To run the circuit three times, 73 = 343 input states are required, with an output error rate 713p 27, and so on. Note that if the error rate p is of order 1%, running the distillation circuit twice generates states with an error rate of about 10−15, below the target of 10−14 set by the size of the Shor’s algorithm problem we consider here.

**中文:** （接上页）至少7²=49个近似|Y_L⟩输入态，由各个第一轮蒸馏电路的输出|ψ_L⟩提供第二轮电路需要的七个输入态。²⁵ 如果原始态发生X̂或Ẑ错误的概率为p，第一批输出态的错误率是7p³，第二轮蒸馏输出的错误率就是7(7p³)³=7⁴p⁹，呈指数改善。运行三轮需要7³=343个输入态，输出错误率为7¹³p²⁷，依此类推。注意，若p约为1%，运行两轮蒸馏电路就能得到错误率约为10⁻¹⁵的态，低于本文所考虑Shor算法问题规模设定的10⁻¹⁴目标。

**解读（阅读者补充）:** 递推关系p_{k+1}=7p_k³使误差的p指数每轮乘3，而资源份数每轮乘7。p=0.01时7⁴p⁹=2.401×10⁻¹⁵，与原文数量级估计一致。49与343未计入拒绝后的补做开销。

<details><summary>原版段落与公式截图</summary>

![S0608 原文](assets/source_S0608_1.png)

</details>

<a id="S0610"></a>

**Source:** p.39 S0610 · [原页](original.pdf#page=39)

**Original:** A similar discussion applies to the |ALi distillation circuit shown in Fig. 33. In this circuit, a logical Bell pair is created, and one qubit from the pair encoded with fourteen other logical qubits using the Reed-Muller code. The fifteen qubits are then rotated with Tˆ† L gates, where each Tˆ† L gate uses an approximation of the |ALi state as an ancilla, either from a short qubit injection in the first round of distillation, or a previously purified |ALi in later rounds.

**中文:** 类似讨论也适用于图33中的|A_L⟩蒸馏电路。该电路创建逻辑Bell对，再用Reed–Muller码把其中一个量子比特与另外十四个逻辑量子比特编码。然后对十五个量子比特施加T̂_L†门；每个T̂_L†门使用一个近似|A_L⟩作为辅助态：第一轮来自短量子比特注入，后续轮则使用先前纯化的|A_L⟩。

**解读（阅读者补充）:** 15输入、1输出的结构以更多输入换取非Clifford资源态的立方误差抑制。编码与测量门本身必须足够可靠，后文附录M会把它们的逻辑错误单独计入。

<details><summary>原版段落与公式截图</summary>

![S0610 原文](assets/source_S0610_1.png)

</details>

<a id="S0611"></a>

<a id="S0612"></a>

**Source:** p.39 S0611, S0612 · [原页](original.pdf#page=39)

**Original:** The Tˆ† L circuit is shown in Fig. 33b. The Tˆ† L gate is probabilistic, where given the input |χLi, about half the time it generates TˆL|χLi, signalled by the measurement MZ = +1, and SˆL is then applied using the circuit in Fig. 29, giving SˆLTˆL|χLi = ZˆLTˆ† L |χLi, with a ZˆL byproduct operator appearing in the output state. The rest of the time the circuit generates XˆLTˆ† L |χLi, signalled by MZ = −1, with a byproduct XˆL.

**中文:** T̂_L†电路见图33b。T̂_L†门具有概率性：给定输入|χ_L⟩，大约一半情况下生成T̂_L|χ_L⟩，由M_Z=+1指示；这时利用图29电路施加Ŝ_L，得到Ŝ_LT̂_L|χ_L⟩=Ẑ_LT̂_L†|χ_L⟩，输出态中出现Ẑ_L副产物。其余情况下，电路生成X̂_LT̂_L†|χ_L⟩，由M_Z=−1指示，并伴随副产物X̂_L。

**解读（阅读者补充）:** 门注入的随机分支并非蒸馏失败：每个分支都能归结为所需T†加已知Pauli副产物。只有后面的编码检查不通过时，才拒绝资源态。

<details><summary>原版段落与公式截图</summary>

![S0611 原文](assets/source_S0611_1.png)

</details>

<a id="S0613"></a>

**Source:** p.39 S0613 · [原页](original.pdf#page=39)

**Original:** The outputs of the Tˆ† L gates are all measured along XˆL, where the sign of the measurement result MX is reversed due to the byproduct ZˆL if the SˆL circuit had to be used. The pattern of measurement outcomes is used to evaluate the four Xˆ stabilizers for the Reed-Muller code, XˆR1 = XˆL4XˆL5 . . . XˆL11, XˆR2 = XˆL1XˆL2 . . . XˆL7XˆL15, XˆR3 = XˆL2 . . . XˆL5XˆL10 . . . XˆL13 and XˆR4 = XˆL1XˆL2XˆL5XˆL6XˆL9XˆL10XˆL13XˆL14 (using the qubit numbering in Fig. 33).26 If each of the measurement outcomes {XR1, XR2, XR3, XR4} is {+1, +1, +1, +1}, the state |ψLi of the other qubit of the Bell pair is a purified |ALi state. If the product of all the measurements XL1XL2 . . . XL15 = +1, no postprocessing is needed, while if this product is −1, then a ZˆL byproduct operator will appear.

**中文:** 所有T̂_L†门的输出均沿X̂_L测量；如果曾使用Ŝ_L电路，就因Ẑ_L副产物而把M_X测量结果反号。利用所得测量模式计算Reed–Muller码的四个X̂稳定子：X̂_R1=X̂_L4X̂_L5⋯X̂_L11，X̂_R2=X̂_L1X̂_L2⋯X̂_L7X̂_L15，X̂_R3=X̂_L2⋯X̂_L5X̂_L10⋯X̂_L13，X̂_R4=X̂_L1X̂_L2X̂_L5X̂_L6X̂_L9X̂_L10X̂_L13X̂_L14（编号见图33）。²⁶ 若四个测量结果{X_R1,X_R2,X_R3,X_R4}等于{+1,+1,+1,+1}，Bell对另一量子比特的态|ψ_L⟩就是纯化的|A_L⟩。如果全部测量结果的乘积X_L1X_L2⋯X_L15=+1，则无需后处理；若乘积为−1，则会出现Ẑ_L副产物算符。

**解读（阅读者补充）:** 四个八体逻辑X检查给出接受条件；十五个结果的总乘积决定输出Pauli帧。与Y态蒸馏相比，这里总奇偶性的修正规则相反，应按各自电路分别记录。

<details><summary>原版段落与公式截图</summary>

![S0613 原文](assets/source_S0613_1.png)

</details>

<a id="S0614"></a>

**Source:** p.39 S0614 · [原页](original.pdf#page=39)

**Original:** If the probability of an error containing a ZˆL component in the approximate |ALi states is p, the output state |ψLi will have an error rate 35p 3 . The distillation will succeed with a probability 1 − 15p, so if p is of order 1%,

**中文:** 若近似|A_L⟩态中含有Ẑ_L分量的错误概率为p，输出态|ψ_L⟩的错误率为35p³。蒸馏成功的概率为1−15p，因此若p约为1%，

**解读（阅读者补充）:** 35是最低阶未被检测的危险三错组合计数。成功率公式同样是小p近似；输入错误数增多或电路本身出错时，应使用更完整模型。句末接本页脚注后的正文。

<details><summary>原版段落与公式截图</summary>

![S0614 原文](assets/source_S0614_1.png)

</details>

<a id="S0615"></a>

**Source:** p.39 S0615 · [原页](original.pdf#page=39)

**Original:** 25 Note that this may take more than 49 attempts, as a fraction of the circuits, of order p, will fail to successfully distill their input states. 26 Again, the Reed-Muller stabilizers here are defined in terms of logical qubits, and should not be confused with the surface code stabilizers.

**中文:** 25．实际可能需要超过49次尝试，因为有一部分电路不能成功蒸馏输入态，失败比例为p量级。26．再次强调，此处Reed–Muller稳定子由逻辑量子比特定义，不应与表面码稳定子混淆。

**解读（阅读者补充）:** 前一条指出接受率会扩大平均资源消耗；后一条区分蒸馏编码层与底层表面码纠错层。

<details><summary>原版段落与公式截图</summary>

![S0615 原文](assets/source_S0615_1.png)

</details>

<a id="S0616"></a>

**Source:** p.39 S0616 · [原页](original.pdf#page=39)

**Original:** the distillation will have to be re-run about one-sixth of the attempts. Additional distillation cycles, built in the same way as for the |YLi distillation, will improve the output exponentially.

**中文:** 那么大约每六次尝试就需要重做一次蒸馏。像|Y_L⟩蒸馏那样构造额外蒸馏轮次，可以指数改善输出。

**解读（阅读者补充）:** 接前文p≈1%时的估计：15p≈0.15，约六分之一被拒绝。多轮误差递推近似为p_{k+1}=35p_k³。

<details><summary>原版段落与公式截图</summary>

![S0616 原文](assets/source_S0616_1.png)

</details>

<a id="S0617"></a>

**Source:** p.39 S0617 · [原页](original.pdf#page=39)

**Original:** XVII. PHYSICAL IMPLEMENTATIONS

**中文:** XVII．物理实现

**解读（阅读者补充）:** 本节把前面的编码与逻辑门方案换算成硬件速度、相干性、布局和经典控制要求。

<a id="S0618"></a>

<a id="S0619"></a>

<a id="S0620"></a>

<a id="S0621"></a>

**Source:** p.39 S0618, S0619, S0620, S0621 · [原页](original.pdf#page=39)

**Original:** We have now covered all the basic aspects of the surface code approach to quantum computing. We have described all the gates that are required to implement e.g. Shor’s algorithm or Grover’s search algorithm. The discussion has been mostly theoretical, while the motivation for developing the surface code is of course to find a realistic and practical physical implementation for a quantum computer. There are a number of physical systems in which this scheme could in principle be implemented, ranging from cold atoms [52, 53] and ions [54–56], to semiconductor-based approaches [57], to superconducting integrated circuits [58–63]. Each of these systems has certain advantages and certain disadvantages. For any system to be a candidate for a surface code implementation, it must of course meet the requirements for single-qubit and two-qubit gate and measurement fidelities, which is not true for any system to date, although a number of systems are close to these requirements. The surface code clearly also requires a very large number of physical qubits (of order 108 is probably the smallest number needed for a practical factoring computer), so a separate requirement is the ability to assemble and integrate a large number of nominally identical qubits. Furthermore, the operation and error detection of the surface code assumes classical logic support, with the classical logic operating significantly faster than the qubits, in order that state preparation, qubit interactions, and error tracking can be maintained with a high level of fidelity.

**中文:** 至此，我们已涵盖表面码量子计算方法的全部基本方面，并描述了实现例如Shor算法或Grover搜索算法所需的全部门。讨论大多是理论性的，而发展表面码的动机当然是为量子计算机找到现实、可行的物理实现。原则上可以实现这一方案的物理系统有很多，从冷原子[52,53]、离子[54–56]，到半导体方案[57]，再到超导集成电路[58–63]。各系统都有自身优缺点。任何系统要成为表面码实现的候选，都必须满足单量子比特门、双量子比特门以及测量保真度的要求；迄今尚无系统完全达到这些要求，尽管若干系统已接近。表面码显然还需要极大量物理量子比特（实用因数分解计算机所需的最小数量很可能为10⁸量级），所以另一项要求是能够组装、集成大量名义上相同的量子比特。此外，表面码的运行和错误检测还假定有经典逻辑支持，而且经典逻辑速度要显著快于量子比特，以便高保真地维持态制备、量子比特相互作用以及错误跟踪。

**解读（阅读者补充）:** 本段反映论文发表时的硬件状态，不是对当前技术水平的判断。系统可扩展性同时受门质量、器件数量、布线和实时译码约束，不能仅凭单个器件的最佳保真度推断整机可行性。

<details><summary>原版段落与公式截图</summary>

![S0618 原文](assets/source_S0618_1.png)

</details>

<a id="S0622"></a>

<a id="S0623"></a>

**Source:** p.39 S0622, S0623 · [原页](original.pdf#page=39)

**Original:** Given classical processor clock rates of order 3 GHz, it is difficult to imagine performing the surface code classical processing if the rounds of error detection are applied much faster than 106 to 107 Hz. This implies physical quantum gates of duration 10-100 ns, and hence physical qubit coherence times of at least 1-10 µs, if the minimum physical gate fidelities of 99% are to be achieved. Gates operating at these speeds, and physical qubits with these coherence times, have already been achieved experimentally in superconducting systems [64, 65]. We believe that a surface-code cycle time of 200 nanoseconds is thus a reasonable target. Slower surface code operation implies higher qubit overhead or longer factoring times (a surface code cycle time of 2 ms would take 30 years to factor a 600 digit number, as per the scaling in Table I, if no additional qubits were devoted to the task).

**中文:** 考虑到经典处理器的时钟频率约为3 GHz，很难想象在错误检测轮次远快于10⁶至10⁷ Hz时，如何完成表面码的经典处理。这意味着物理量子门持续时间应为10—100 ns；若要达到最低99%的物理门保真度，物理量子比特的相干时间至少应为1—10 μs。具有这种速度的门以及这种相干时间的物理量子比特，已在超导系统中实验实现[64,65]。因此，我们认为200 ns的表面码周期时间是合理目标。更慢的表面码运行意味着更高的量子比特开销或更长的因数分解时间；例如按表I的缩放关系，如果不为任务增加量子比特，2 ms的表面码周期将使600位十进制数的分解耗时30年。

**解读（阅读者补充）:** 这里把经典控制吞吐量转换成纠错周期，再以门持续时间/相干时间的比值估计退相干预算。200 ns是资源估算的设计假设；把它误认为已验证的整机纠错速度会高估本文证据。

<details><summary>原版段落与公式截图</summary>

![S0622 原文](assets/source_S0622_1.png)

</details>

<a id="S0624"></a>

**Source:** p.39 S0624 · [原页](original.pdf#page=39)

**Original:** The intimate intermingling of classical and quantum logic requires high-speed interconnects to each qubit, which makes very dense qubit geometries harder to implement. It will be challenging to integrate qubits with spacings of order of or less than 1 µm with classical electronics, while spacings of tens to hundreds of µm should

**中文:** 经典与量子逻辑如此紧密地交织，需要连到每个量子比特的高速互连，使极高密度的量子比特几何布局更难实现。间距约为或小于1 μm的量子比特很难与经典电子学集成，而几十到几百μm的间距应当

**解读（阅读者补充）:** 布局越紧凑未必越利于扩展，因为每个单元都要被控制和读出。原文以较大间距换取经典互连可实现性；句末接下页。

<details><summary>原版段落与公式截图</summary>

![S0624 原文](assets/source_S0624_1.png)

</details>

<a id="P40"></a>
## 原PDF第40页


<a id="S0625"></a>

**Source:** p.40 S0625 · [原页](original.pdf#page=40)

**Original:** be more straightforward. Note that a 104 × 104 array of physical qubits with inter-qubit spacing of 100 µm implies a physical size for the 2D array of about 1 × 1 m2 , which is perhaps manageable, so “large” qubits are not unrealistic.

**中文:** （接上页）更容易实现。注意，若10⁴×10⁴的物理量子比特阵列采用100 μm的比特间距，其二维阵列的物理尺寸约为1×1 m²；这也许是可以处理的，因此“大”量子比特并非不现实。

**解读（阅读者补充）:** 单边10⁴×100 μm=1 m，总器件数10⁸。此处只是二维几何量级估计，未把低温封装、控制电子学或互连层的总体体积计入。

<details><summary>原版段落与公式截图</summary>

![S0625 原文](assets/source_S0625_1.png)

</details>

<a id="S0626"></a>

<a id="S0627"></a>

**Source:** p.40 S0626, S0627 · [原页](original.pdf#page=40)

**Original:** These considerations appear to point to superconducting circuits as one of the best candidates for implementing the surface code: All of the physical and operating parameters for superconducting circuits fall into the ranges discussed here. There are clearly significant challenges in achieving sufficient gate and measurement fidelities. This is compounded by the need for tight integration of superconducting quantum circuitry with classical logic, all operating in tandem. However, we believe that with a continued, and significant, investment in superconducting quantum circuits, and in developing the necessary accompanying high-speed and closely-integrated classical logic, a quantum computer could be built.

**中文:** 这些考虑似乎表明，超导电路是实现表面码最有希望的候选之一：超导电路的所有物理与运行参数都落在上述范围内。达到足够高的门和测量保真度，显然仍是重大挑战；超导量子电路还必须与经典逻辑紧密集成并协同运行，使挑战更加严峻。不过，我们相信，只要继续对超导量子电路以及所需的高速、紧密集成的配套经典逻辑进行重大投入，就能够建成量子计算机。

**解读（阅读者补充）:** 这是作者依据当时参数范围作出的工程判断，而非对其他平台的排除。关键条件包括在大规模并行工作下保持门保真度和测量保真度，并使经典处理及时完成。

<details><summary>原版段落与公式截图</summary>

![S0626 原文](assets/source_S0626_1.png)

</details>

<a id="S0628"></a>

**Source:** p.40 S0628 · [原页](original.pdf#page=40)

**Original:** XVIII. ACKNOWLEDGEMENTS

**中文:** XVIII．致谢

**解读（阅读者补充）:** 本节记载学术协助与资助来源。

<a id="S0629"></a>

<a id="S0630"></a>

<a id="S0631"></a>

<a id="S0632"></a>

**Source:** p.40 S0629, S0630, S0631, S0632 · [原页](original.pdf#page=40)

**Original:** We thank John Preskill for providing us with a brief history of surface code theory development, and James Wenner for assistance with numerical simulations. We also thank Frank K. Wilhelm, Michael R. Geller, Daniel Sank and James Wenner for their critical readings of a draft of this article. M.M. acknowledges support from an Elings Postdoctoral Fellowship. Support for this work was provided by IARPA under ARO award W911NF08-1-0336 and under ARO award W911NF-09-1-0375. A.G.F. acknowledges support from the Australian Research Council Centre of Excellence for Quantum Computation and Communication Technology (project number CE110001027), with support from the US National Security Agency and the US Army Research Office under contract number W911NF-08-1-0527, and by the Intelligence Advanced Research Projects Activity (IARPA) via Department of Interior National Business Center contract number D11PC20166. The U.S. Government is authorized to reproduce and distribute reprints for Governmental purposes notwithstanding any copyright annotation thereon. Disclaimer: The views and conclusions contained herein are those of the authors and should not be interpreted as necessarily representing the official policies or endorsements, either expressed or implied, of IARPA, DoI/NBC, or the U.S. Government.

**中文:** 我们感谢John Preskill提供表面码理论发展的简史，感谢James Wenner协助数值模拟。也感谢Frank K. Wilhelm、Michael R. Geller、Daniel Sank和James Wenner审阅本文初稿并提出批评意见。M.M.感谢Elings博士后奖学金的支持。本研究得到IARPA支持，资助经由ARO项目W911NF-08-1-0336和W911NF-09-1-0375提供。A.G.F.感谢澳大利亚研究理事会量子计算与通信技术卓越研究中心（项目编号CE110001027）的支持，并得到美国国家安全局、美国陆军研究办公室合同W911NF-08-1-0527，以及情报高级研究计划局（IARPA）经内政部国家商务中心合同D11PC20166提供的支持。无论本文上是否附有版权标记，美国政府均有权为政府用途复制和分发本文重印本。免责声明：本文中的观点和结论属于作者，不应理解为必然代表IARPA、DoI/NBC或美国政府明示或暗示的官方政策或认可。

**解读（阅读者补充）:** 本段属于资助与权利声明，不是技术论证的一部分。合同号按原文保留。

<a id="S0633"></a>

**Source:** p.40 S0633 · [原页](original.pdf#page=40)

**Original:** Appendix A: Notation

**中文:** 附录A：记号

**解读（阅读者补充）:** 列出全文的基态、门、稳定子和术语约定，尤其须保留本文Y算符的特殊定义。

<a id="S0634"></a>

<a id="S0635"></a>

<a id="S0636"></a>

<a id="S0637"></a>

**Source:** p.40 S0634, S0635, S0636, S0637 · [原页](original.pdf#page=40)

**Original:** The notation in this article is mostly standard. We use the following conventions: 1. Ground state for Zˆ quantization axis: |gi = 1 0 . 2. Excited state |ei = 0 1 .

**中文:** 本文记号大体沿用标准做法，并采用以下约定。1．Ẑ量子化轴的基态为|g⟩=(1,0)ᵀ。2．激发态为|e⟩=(0,1)ᵀ。

**解读（阅读者补充）:** 列向量的上、下分量分别对应g和e。归一化与基底次序决定后面所有矩阵的解释。

<details><summary>原版段落与公式截图</summary>

![S0634 原文](assets/source_S0634_1.png)

</details>

<a id="S0638"></a>

<a id="S0639"></a>

<a id="S0640"></a>

**Source:** p.40 S0638, S0639, S0640 · [原页](original.pdf#page=40)

**Original:** 3. In the same Zˆ axis basis, the operator Zˆ = ˆσz = 1 0 0 −1 , with eigenvalues +1, −1 for |gi, |ei. The measurement MZ returns these eigenvalues and projects to these respective eigenstates. Note the Zˆ eigenvalue for |ei is smaller than that for |gi; the Hamiltonian is positively proportional to −Zˆ. 4. Operator Xˆ = ˆσx = 0 1 1 0 with eigenvalues +1 and −1 for eigenstates |+i = √ 1 2

**中文:** 3．在同一个Ẑ轴基底中，Ẑ=σ̂_z=diag(1,−1)，对应|g⟩、|e⟩的本征值分别为+1、−1。测量M_Z返回这些本征值，并将系统投影到相应本征态。注意，|e⟩的Ẑ本征值小于|g⟩；哈密顿量与−Ẑ成正比，比例系数为正。4．X̂=σ̂_x=[[0,1],[1,0]]，其+1、−1本征态分别为

**解读（阅读者补充）:** 基态能量较低与Z本征值较大并不冲突，因为能量算符正比于−Z。M_Z指经典读数；Ẑ则是作用于态的算符。第4项在后续碎片中续完。

<details><summary>原版段落与公式截图</summary>

![S0638 原文](assets/source_S0638_1.png)

</details>

<a id="S0641"></a>

<a id="S0642"></a>

<a id="S0643"></a>

<a id="S0644"></a>

<a id="S0645"></a>

**Source:** p.40 S0641, S0642, S0643, S0644, S0645 · [原页](original.pdf#page=40)

**Original:** 1 1 = √ 1 2 (|gi+|ei) and |−i = √ 1 2 1 −1 = √ 1 2 (|gi−|ei), respectively. The measurement MX returns these eigenvalues and projects to these respective eigenstates.

**中文:** |+⟩=(1/√2)(1,1)ᵀ=(|g⟩+|e⟩)/√2，以及|−⟩=(1/√2)(1,−1)ᵀ=(|g⟩−|e⟩)/√2。测量M_X返回这些本征值，并将系统投影到相应本征态。

**解读（阅读者补充）:** X基测量可以通过基底变换后做Z读出来实现；±态之间的区别是相对相位，不能用各计算基概率区分。

<details><summary>原版段落与公式截图</summary>

![S0641 原文](assets/source_S0641_1.png)

</details>

<a id="S0646"></a>

<a id="S0647"></a>

**Source:** p.40 S0646, S0647 · [原页](original.pdf#page=40)

**Original:** 5. Operator Yˆ is real, unlike the Pauli σy, with Yˆ = −iσˆy = ZˆXˆ = 0 1 −1 0 . 6. We have the commutation relations [X, ˆ Yˆ ] = −2Zˆ, [Y , ˆ Zˆ] = −2Xˆ, and [Z, ˆ Xˆ] = +2Yˆ (not having an i in the definition for Yˆ interrupts the cyclic permutation of the Pauli operators).

**中文:** 5．Ŷ不同于Pauli矩阵σ_y，它是实矩阵，本文定义Ŷ=−iσ̂_y=ẐX̂=[[0,1],[−1,0]]。6．对易关系为[X̂,Ŷ]=−2Ẑ、[Ŷ,Ẑ]=−2X̂、[Ẑ,X̂]=+2Ŷ（Ŷ定义中没有i，打破了Pauli算符的循环置换形式）。

**解读（阅读者补充）:** 严格按本文保留Ŷ=ZX及所印矩阵。若采用通常σ_y=[[0,−i],[i,0]]，则ZX=iσ_y，因此原文“−iσ_y”与该通常约定存在符号不一致；后续计算应以ZX矩阵及文中对易关系为准。此Ŷ满足Ŷ²=−I而非标准Pauli Y的平方为I。

<details><summary>原版段落与公式截图</summary>

![S0646 原文](assets/source_S0646_1.png)

</details>

<a id="S0648"></a>

<a id="S0649"></a>

<a id="S0650"></a>

<a id="S0651"></a>

**Source:** p.40 S0648, S0649, S0650, S0651 · [原页](original.pdf#page=40)

**Original:** 7. Hadamard operator Hˆ = √ 1 2 Xˆ + Zˆ = √ 1 2 1 1 1 −1 . Note that Hˆ |gi = |+i, Hˆ |ei = |−i, Hˆ |+i = |gi, Hˆ |−i = |ei, Hˆ 2 = ˆI. 8. The Sˆ gate is another Zˆ-axis rotation, represented in the Zˆ basis by the matrix Sˆ = 1 0 0 i

**中文:** 7．Hadamard算符为Ĥ=(X̂+Ẑ)/√2=(1/√2)[[1,1],[1,−1]]。注意，Ĥ|g⟩=|+⟩、Ĥ|e⟩=|−⟩、Ĥ|+⟩=|g⟩、Ĥ|−⟩=|e⟩，且Ĥ²=Î。8．Ŝ门也是绕Ẑ轴的旋转，在Ẑ基底中由矩阵Ŝ=diag(1,i)表示。

**解读（阅读者补充）:** H交换X与Z的角色；S为e分量增加π/2相位。它们都是Clifford门，能把Pauli算符共轭成Pauli算符。

<details><summary>原版段落与公式截图</summary>

![S0648 原文](assets/source_S0648_1.png)

</details>

<a id="S0652"></a>

<a id="S0653"></a>

<a id="S0654"></a>

**Source:** p.40 S0652, S0653, S0654 · [原页](original.pdf#page=40)

**Original:** . 9. The Tˆ gate is a Zˆ-axis rotation, represented in the Zˆ basis by the matrix Tˆ = 1 0 0 e iπ/4 . This gate is also called the π/8 gate, as one can also write it in the form Tˆ = e iπ/8 e −iπ/8 0 0 e iπ/8 . Note that Tˆ2 = Sˆ, Sˆ2 = Zˆ, Sˆ4 = ˆI.

**中文:** 9．T̂门是绕Ẑ轴的旋转，在Ẑ基底中由矩阵T̂=diag(1,e^{iπ/4})表示。它也称为π/8门，因为还可以写成T̂=e^{iπ/8}diag(e^{−iπ/8},e^{iπ/8})。注意T̂²=Ŝ、Ŝ²=Ẑ、Ŝ⁴=Î。

**解读（阅读者补充）:** 两种T表示仅把共同的全局相位显式提出；两本征分量之间的相对相位始终是π/4。π/8名称来自指数中的半角，而不是相对相位变成π/8。

<details><summary>原版段落与公式截图</summary>

![S0652 原文](assets/source_S0652_1.png)

</details>

<a id="S0655"></a>

<a id="S0656"></a>

<a id="S0657"></a>

<a id="S0658"></a>

<a id="S0659"></a>

<a id="S0660"></a>

**Source:** p.40 S0655, S0656, S0657, S0658, S0659, S0660 · [原页](original.pdf#page=40)

**Original:** 10. A controlled-NOT Cˆ in the basis |ggi, |gei, |egi, |eei, where the first state is the control and the second the target, is given by Cˆ =   1 0 0 0 0 1 0 0 0 0 0 1 0 0 1 0   . (A1) Hence if the control is in |gi the CNOT is equivalent to ˆI operating on the target, while if the control is in |ei the CNOT is equivalent to Xˆ operating on the target.

**中文:** 10．在基底|gg⟩、|ge⟩、|eg⟩、|ee⟩中，第一个态为控制端、第二个为目标端，受控非门Ĉ由以下矩阵给出：Ĉ=[[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]]。（A1）因此，控制端处于|g⟩时，CNOT等同于对目标端施加Î；控制端处于|e⟩时，等同于对目标端施加X̂。

**解读（阅读者补充）:** 矩阵只交换|eg⟩和|ee⟩两个基矢。控制端若处于叠加态，此规则必须线性作用于全部分量，通常会形成纠缠，不能理解为先测量控制端。

<details><summary>原版段落与公式截图</summary>

![S0655 原文](assets/source_S0655_1.png)

</details>

<a id="P41"></a>
## 原PDF第41页


<a id="S0661"></a>

<a id="S0662"></a>

<a id="S0663"></a>

<a id="S0664"></a>

<a id="S0665"></a>

<a id="S0666"></a>

**Source:** p.41 S0661, S0662, S0663, S0664, S0665, S0666 · [原页](original.pdf#page=41)

**Original:** 11. A Toffoli gate is a three-qubit, controlled-controlled NOT gate. In the basis |gggi, |ggei, |gegi, |geei, |eggi, |egei, |eegi, |eeei, where the first and second states are the two controls and the third state is the target, the Toffoli is represented by   1 0 0 0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 0 1 0 0 0 0 0 0 1 0   . (A2) Hence if both controls are in |ei the Toffoli is equivalent to Xˆ operating on the target, while otherwise the Toffoli is equivalent to ˆI operating on the target.

**中文:** 11．Toffoli门是一个三量子比特的受控受控非门。在基底|ggg⟩、|gge⟩、|geg⟩、|gee⟩、|egg⟩、|ege⟩、|eeg⟩、|eee⟩中，第一、第二个态是两个控制端，第三个态是目标端，其矩阵为diag(I₆,X̂)，即8×8单位矩阵的右下2×2块替换为[[0,1],[1,0]]。（A2）因此，仅当两个控制端都处于|e⟩时，Toffoli等同于对目标端施加X̂；其他情况下，均等同于对目标端施加Î。

**解读（阅读者补充）:** 矩阵前六个基矢不动，只交换|eeg⟩与|eee⟩。这是可逆经典与量子算术的基本构件，附录M以其分解出的T门数量估算资源。

<details><summary>原版段落与公式截图</summary>

![S0661 原文](assets/source_S0661_1.png)

</details>

<a id="S0667"></a>

**Source:** p.41 S0667 · [原页](original.pdf#page=41)

**Original:** 12. The jth Z (X) stabilizer operator Zˆ sj (Xˆ sj ) is a product Zˆ sj = Zˆ j,aZˆ j,bZˆ j,cZˆ j,d of its four neighboring a, b, c and d physical qubit Zˆ operators (analogously for Xˆ). Each cycle of the surface code yields a measurement of these operators, yielding the measurement outcome Zsj (Xsj ).

**中文:** 12．第j个Z（X）稳定子算符Ẑ_sj（X̂_sj），是其四个相邻物理量子比特a、b、c、d的Ẑ算符之积：Ẑ_sj=Ẑ_{j,a}Ẑ_{j,b}Ẑ_{j,c}Ẑ_{j,d}（X̂同理）。每个表面码周期都测量这些算符，得到测量结果Z_sj（X_sj）。

**解读（阅读者补充）:** 带帽符号是多体算符，不带帽的是±1测量值。边界处可能使用三端或两端稳定子，四端定义是体内标准形式。

<details><summary>原版段落与公式截图</summary>

![S0667 原文](assets/source_S0667_1.png)

</details>

<a id="S0668"></a>

**Source:** p.41 S0668 · [原页](original.pdf#page=41)

**Original:** We have chosen to modify the names we apply to many of the functional elements in the surface code, using terms we believe are more suggestive of each element’s function. We have compiled these names changes as shown in Table V.

**中文:** 我们修改了表面码中许多功能单元的名称，采用我们认为更能体现各单元作用的术语。表V汇总了这些名称变化。

**解读（阅读者补充）:** 阅读早期文献时需要对照术语；不同名称并不意味着纠错码或拓扑对象不同。

<details><summary>原版段落与公式截图</summary>

![S0668 原文](assets/source_S0668_1.png)

</details>

<a id="S0669"></a>
<a id="C038"></a>

**Source:** p.41 S0669 · [原页](original.pdf#page=41)

<a id="T005"></a>

![T005](assets/T005.png)

**Placed near:** S0668; source p.41

**Original:** TABLE V. Translation between the “traditional” language used in the published literature (e.g. from [20]) and the terminology used here.

**中文:** 表V．已发表文献（例如[20]）所用“传统”说法与本文术语之间的对照。

**解读（阅读者补充）:** 表格原图保留逐项术语映射；理解切割、孔洞、测量量子比特等概念时，可用本表衔接其他文献。

<details><summary>原版段落与公式截图</summary>

![S0669 原文](assets/source_S0669_1.png)

</details>

图表说明 T005 已放在首次实质讨论处：[跳到图表](#T005)。

<a id="S0670"></a>

**Source:** p.41 S0670 · [原页](original.pdf#page=41)

**Original:** Appendix B: Zˆ and Xˆ stabilizer circuits

**中文:** 附录B：Ẑ和X̂稳定子电路

**解读（阅读者补充）:** 通过双数据量子比特实例逐门验证奇偶测量，再用Heisenberg稳定子传播解释CNOT顺序为何重要。

<a id="S0671"></a>

**Source:** p.41 S0671 · [原页](original.pdf#page=41)

**Original:** In this Appendix, we explicitly work through the operation of the surface code Zˆ and Xˆ stabilizer circuits

**中文:** 在本附录中，我们将明确推演正文图1b、c分别所示的表面码Ẑ与X̂稳定子电路的运行过程，

**解读（阅读者补充）:** 这句话的宾语和简化模型说明在同页图注后的正文中续完；不是在这里额外定义新的稳定子。

<details><summary>原版段落与公式截图</summary>

![S0671 原文](assets/source_S0671_1.png)

</details>

<a id="S0672"></a>
<a id="C039"></a>

**Source:** p.41 S0672 · [原页](original.pdf#page=41)

<a id="F034"></a>

![F034](assets/F034.png)

**Placed near:** S0672; source p.41

**Original:** FIG. 34. (Color online) (a) Two data qubits a and b are stabilized by one measure-Z and one measure-X qubit, connected as shown. (b) Quantum circuit for the two measure qubits operating on the two data qubits. The CNOT order is critical: First, the measure-X qubit acts as the control of the CNOT on data qubits a followed by that on b; the two CNOTs are preceded and followed by a Hadamard Hˆ . The measure-Z qubit is then the target of a CNOT with a as the control, followed by that with b as a control. The two identity Iˆ operators for the measure-Z process, which are performed by simply waiting, ensure that the timing on the measure-Z qubit matches that of the measure-X qubit. The measurement operators that correspond to steps 3 through 6 of the control sequence, followed by the projective measurement at the end of the circuit, are indicated below the relevant CNOTs, with the measure-X qubit stabilizing the product XˆaXˆb and the measure-Z qubit stabilizing ZˆaZˆb.

**中文:** 图34．（在线版为彩色）(a) 数据量子比特a、b由一个Z测量量子比特和一个X测量量子比特稳定，连接关系如图。(b) 两个测量量子比特作用于两个数据量子比特的量子电路。CNOT顺序至关重要：先由X测量量子比特作控制端，依次对a、b施加CNOT；这两个CNOT前后各有一次Hadamard Ĥ。接着以a为控制、Z测量量子比特为目标施加CNOT，再以b为控制施加CNOT。Z测量过程中两个Î仅由等待实现，用于使其时序与X测量量子比特匹配。控制序列第3至6步以及电路末端投影测量所对应的测量算符，标在相关CNOT下方；X测量量子比特稳定乘积X̂_aX̂_b，Z测量量子比特稳定Ẑ_aẐ_b。

**解读（阅读者补充）:** 沿电路从左到右读门序；X测量辅助比特作控制、Z测量辅助比特作目标的角色不同。两个H把最终物理Z读出转换成X辅助比特的X读出。

<details><summary>原版段落与公式截图</summary>

![S0672 原文](assets/source_S0672_1.png)

</details>

<a id="S0673"></a>

**Source:** p.41 S0673 · [原页](original.pdf#page=41)

**Original:** shown in Fig. 1b and c of the main text, respectively. For simplicity, we will look at a system with just two data qubits, a and b, stabilized by one measure-Z and one measure-X qubit; the extension to the full four-qubit stabilization is straightforward. The simplified layout and corresponding stabilizer circuits are shown in Fig. 34, which now involve two CNOTs per measure qubit instead of the four CNOTs in the full circuit.

**中文:** （续本页上文）为简便，我们只考察由一个Z测量量子比特和一个X测量量子比特稳定的两个数据量子比特a、b；推广到完整四量子比特稳定过程很直接。图34给出简化布局及相应稳定子电路，每个测量量子比特现在涉及两个CNOT，而完整电路是四个。

**解读（阅读者补充）:** 两个数据比特已足以展示XX与ZZ共同本征态以及辅助比特间寄生耦合的消除。四数据比特情形在同样的对易和时序原则下推广。

<details><summary>原版段落与公式截图</summary>

![S0673 原文](assets/source_S0673_1.png)

</details>

<a id="S0674"></a>

**Source:** p.41 S0674 · [原页](original.pdf#page=41)

**Original:** The claim is that this circuit will stabilize the two data qubits a and b in a simultaneous eigenstate of Xˆ aXˆ b and Zˆ aZˆ b, i.e. precisely the Bell states listed in Table II in the main text, with the measurement outcomes corresponding to the eigenvalues listed in that table. We show how this occurs, using an arbitrary entangled state of the two data qubits as an input to the circuits in Fig. 34. Note the circuit will entangle all the qubits together during the CNOT operations; we write the quantum states in the form |ψXψaψbψZi, i.e. the first element is the state of the measure-X qubit, the second and third those of data qubits a and b, respectively, and the fourth element that of the measure-Z qubit (this order makes the CNOTs easier to compute, with the measure-X controlling data qubits a and b, and the data qubits controlling the measure-Z qubit).

**中文:** 我们要证明，该电路能把a、b两个数据量子比特稳定到X̂_aX̂_b与Ẑ_aẐ_b的共同本征态，也就是正文表II列出的Bell态，测量结果对应表中本征值。下面以任意纠缠的双数据比特态作为图34电路输入来说明。CNOT操作期间，电路会把所有量子比特纠缠在一起；我们以|ψ_Xψ_aψ_bψ_Z⟩书写量子态，即第一项是X测量量子比特，第二、第三项分别是数据量子比特a、b，第四项是Z测量量子比特。这种顺序便于计算CNOT：X测量量子比特控制a、b，而数据量子比特控制Z测量量子比特。

**解读（阅读者补充）:** 明确张量因子次序能防止把CNOT控制方向算反。目标是无损读取两种联合奇偶性，不是同时精确知道每个数据比特的单体X和Z。

<details><summary>原版段落与公式截图</summary>

![S0674 原文](assets/source_S0674_1.png)

</details>

<a id="S0675"></a>

**Source:** p.41 S0675 · [原页](original.pdf#page=41)

**Original:** The state after executing the Nth step of the circuit is |ψN i. We work through each numbered step in Fig. 34.

**中文:** 执行电路第N步之后的状态记为|ψ_N⟩。我们将依次推演图34中每个编号步骤。

**解读（阅读者补充）:** 下面ψ的下标表示时间步骤；它与数据量子比特a、b或测量辅助比特的标签不同。

<details><summary>原版段落与公式截图</summary>

![S0675 原文](assets/source_S0675_1.png)

</details>

<a id="S0676"></a>

**Source:** p.41 S0676 · [原页](original.pdf#page=41)

**Original:** Step 1: The measure-X and measure-Z qubits are reset to their ground states. The data qubits can be entangled

**中文:** 第1步：把X测量量子比特和Z测量量子比特重置到基态。数据量子比特可以纠缠

**解读（阅读者补充）:** 初始辅助比特是确定的|g⟩，数据态保持完全一般，因而后面的证明不依赖特定预先准备的Bell态。句子接下页。

<details><summary>原版段落与公式截图</summary>

![S0676 原文](assets/source_S0676_1.png)

</details>

<a id="P42"></a>
## 原PDF第42页


<a id="S0677"></a>

<a id="S0678"></a>

**Source:** p.42 S0677, S0678 · [原页](original.pdf#page=42)

**Original:** in a general two-qubit state; using the notation |ψaψbi where ψa represents the state of qubit a and ψb that of qubit b, we can write the data qubit state in the form |ψabi = A|ggi + B|gei + C|egi + D|eei, (B1) where the coefficients A, B, C and D are complex, and we ignore normalization throughout. The state of the full circuit is now |ψ1i = |gi ⊗ (A|ggi + B|gei + C|egi + D|eei) ⊗ |gi = A|ggggi + B|ggegi + C|geggi + D|geegi. (B2)

**中文:** （接上页）于一般的双量子比特态。采用|ψ_aψ_b⟩记号，其中ψ_a表示a的态、ψ_b表示b的态，数据比特态可写为|ψ_ab⟩=A|gg⟩+B|ge⟩+C|eg⟩+D|ee⟩。（B1）A、B、C、D是复系数，全程略去归一化。整个电路的状态为|ψ₁⟩=|g⟩⊗(A|gg⟩+B|ge⟩+C|eg⟩+D|ee⟩)⊗|g⟩=A|gggg⟩+B|ggeg⟩+C|gegg⟩+D|geeg⟩。（B2）

**解读（阅读者补充）:** 四比特顺序始终是X辅助、a、b、Z辅助。四个复振幅涵盖任意纯态输入；混态可由线性性推广。

<details><summary>原版段落与公式截图</summary>

![S0677 原文](assets/source_S0677_1.png)

</details>

<a id="S0679"></a>

<a id="S0680"></a>

**Source:** p.42 S0679, S0680 · [原页](original.pdf#page=42)

**Original:** Step 2: The identity ˆI leaves the state of the measure-Z qubit unchanged. The measure-X qubit undergoes a Hadamard, which takes |gi → |+i = |gi + |ei and |ei → |−i = |gi−|ei (again, ignoring normalization). The state of the full circuit is now |ψ2i = A|ggggi + A|egggi + B|ggegi + B|egegi + C|geggi + C|eeggi + D|geegi + D|eeegi. (B3)

**中文:** 第2步：Î使Z测量量子比特状态不变。X测量量子比特经历Hadamard变换，使|g⟩→|+⟩=|g⟩+|e⟩，|e⟩→|−⟩=|g⟩−|e⟩（仍略去归一化）。全电路变为|ψ₂⟩=A|gggg⟩+A|eggg⟩+B|ggeg⟩+B|egeg⟩+C|gegg⟩+C|eegg⟩+D|geeg⟩+D|eeeg⟩。（B3）

**解读（阅读者补充）:** 辅助X比特的叠加让下一步同时保留“不翻转”和“翻转”的相干分支，最后再由H把联合X奇偶性转成读出概率。

<details><summary>原版段落与公式截图</summary>

![S0679 原文](assets/source_S0679_1.png)

</details>

<a id="S0681"></a>

<a id="S0682"></a>

**Source:** p.42 S0681, S0682 · [原页](original.pdf#page=42)

**Original:** Step 3: The first CNOT transforms the states of a control and target qubit |c ti according to |ggi → |ggi, |gei → |gei, |egi → |eei, and |eei → |egi. By applying the CNOT between the control measure-X qubit and the target data qubit a, the 1st to 2nd element, we obtain |ψ3i = A|ggggi + A|eeggi + B|ggegi + B|eeegi + C|geggi + C|egggi + D|geegi + D|egegi. (B4)

**中文:** 第3步：第一个CNOT按|gg⟩→|gg⟩、|ge⟩→|ge⟩、|eg⟩→|ee⟩、|ee⟩→|eg⟩变换控制端与目标端|ct⟩。以X测量量子比特为控制、数据比特a为目标，即从第1项作用到第2项，得到|ψ₃⟩=A|gggg⟩+A|eegg⟩+B|ggeg⟩+B|eeeg⟩+C|gegg⟩+C|eggg⟩+D|geeg⟩+D|egeg⟩。（B4）

**解读（阅读者补充）:** 只在第一位为e的四项中翻转第二位，其他项不动。这一逐项规则有助于核对后续更长表达式。

<details><summary>原版段落与公式截图</summary>

![S0681 原文](assets/source_S0681_1.png)

</details>

<a id="S0683"></a>

<a id="S0684"></a>

**Source:** p.42 S0683, S0684 · [原页](original.pdf#page=42)

**Original:** Step 4: The second CNOT applies the control (the measure-X qubit) to the target (data qubit b), the 1st to 3rd element, yielding |ψ4i = A|ggggi + A|eeegi + B|ggegi + B|eeggi + C|geggi + C|egegi + D|geegi + D|egggi. (B5)

**中文:** 第4步：第二个CNOT仍以X测量量子比特为控制，数据比特b为目标，即从第1项作用到第3项，给出|ψ₄⟩=A|gggg⟩+A|eeeg⟩+B|ggeg⟩+B|eegg⟩+C|gegg⟩+C|egeg⟩+D|geeg⟩+D|eggg⟩。（B5）

**解读（阅读者补充）:** 两个由同一辅助比特控制的翻转，使其相位记录数据XX信息；此时尚未做最终投影测量。

<details><summary>原版段落与公式截图</summary>

![S0683 原文](assets/source_S0683_1.png)

</details>

<a id="S0685"></a>

<a id="S0686"></a>

**Source:** p.42 S0685, S0686 · [原页](original.pdf#page=42)

**Original:** Step 5: The third CNOT applies the control (data qubit a) to the target (the measure-Z qubit), the 2nd to 4th elements, |ψ5i = A|ggggi + A|eeeei + B|ggegi + B|eegei + C|gegei + C|egegi + D|geeei + D|egggi. (B6)

**中文:** 第5步：第三个CNOT以数据比特a为控制、Z测量量子比特为目标，即从第2项作用到第4项，得到|ψ₅⟩=A|gggg⟩+A|eeee⟩+B|ggeg⟩+B|eege⟩+C|gege⟩+C|egeg⟩+D|geee⟩+D|eggg⟩。（B6）

**解读（阅读者补充）:** 现在数据比特开始把Z奇偶性写到Z辅助端。应严格保持门序，不能把所有CNOT任意交换。

<details><summary>原版段落与公式截图</summary>

![S0685 原文](assets/source_S0685_1.png)

</details>

<a id="S0687"></a>

<a id="S0688"></a>

**Source:** p.42 S0687, S0688 · [原页](original.pdf#page=42)

**Original:** Step 6: The fourth and last CNOT applies the control (data qubit b) to the target (the measure-Z qubit), the 3rd to 4th elements, |ψ6i = A|ggggi + A|eeegi + B|ggeei + B|eegei + C|gegei + C|egeei + D|geegi + D|egggi. (B7)

**中文:** 第6步：第四个、也是最后一个CNOT以数据比特b为控制、Z测量量子比特为目标，即从第3项作用到第4项，得到|ψ₆⟩=A|gggg⟩+A|eeeg⟩+B|ggee⟩+B|eege⟩+C|gege⟩+C|egee⟩+D|geeg⟩+D|eggg⟩。（B7）

**解读（阅读者补充）:** 第四位为e恰好对应数据两位奇Z奇偶性；前面的X辅助操作没有破坏这种可兼容的联合测量。

<details><summary>原版段落与公式截图</summary>

![S0687 原文](assets/source_S0687_1.png)

</details>

<a id="S0689"></a>

<a id="S0690"></a>

**Source:** p.42 S0689, S0690 · [原页](original.pdf#page=42)

**Original:** Step 7: The measure-X qubit undergoes its second Hadamard, giving |ψ7i = A|+gggi + A|-eegi + B|+geei + B|-egei + C|+egei + C|-geei + D|+eegi + D|-gggi = (A + D)|gi ⊗ (|ggi + |eei) ⊗ |gi + (A − D)|ei ⊗ (|ggi − |eei) ⊗ |gi + (B + C)|gi ⊗ (|gei + |egi) ⊗ |ei + (B − C)|ei ⊗ (|gei − |egi) ⊗ |ei. (B8)

**中文:** 第7步：X测量量子比特经历第二次Hadamard，得到|ψ₇⟩=A|+ggg⟩+A|−eeg⟩+B|+gee⟩+B|−ege⟩+C|+ege⟩+C|−gee⟩+D|+eeg⟩+D|−ggg⟩=(A+D)|g⟩⊗(|gg⟩+|ee⟩)⊗|g⟩+(A−D)|e⟩⊗(|gg⟩−|ee⟩)⊗|g⟩+(B+C)|g⟩⊗(|ge⟩+|eg⟩)⊗|e⟩+(B−C)|e⟩⊗(|ge⟩−|eg⟩)⊗|e⟩。（B8）

**解读（阅读者补充）:** 按两个辅助端的计算基值重新收集项，直接显出四个Bell分量。A±D与B±C决定各联合结果的权重，数据相干叠加保留在对应Bell态内。

<details><summary>原版段落与公式截图</summary>

![S0689 原文](assets/source_S0689_1.png)

</details>

<a id="S0691"></a>

<a id="S0692"></a>

**Source:** p.42 S0691, S0692 · [原页](original.pdf#page=42)

**Original:** Step 8: The terminal Zˆ measurements are performed on both the measure-Z and measure-X qubits. Each qubit has two possible outcomes, +1 for the |gi state and −1 for the |ei state. The four possible outcomes and the corresponding projection to the final state of the data qubits are {MX, MZ} = {+1, +1}; |ψabi = |ggi + |eei, {−1, +1}; |ggi − |eei, {+1, −1}; |gei + |egi, {−1, −1}; |gei − |egi. (B9)

**中文:** 第8步：对Z测量和X测量量子比特都实施末端Ẑ测量。每个量子比特有两种结果：|g⟩对应+1，|e⟩对应−1。四种可能结果及数据比特投影末态为：{M_X,M_Z}={+1,+1}时，|ψ_ab⟩=|gg⟩+|ee⟩；{−1,+1}时，|gg⟩−|ee⟩；{+1,−1}时，|ge⟩+|eg⟩；{−1,−1}时，|ge⟩−|eg⟩。（B9）

**解读（阅读者补充）:** X辅助端实际做Z读出，但此前的末端H使其逻辑含义为M_X。四个结果可同时标记XX和ZZ本征值，因为这两个双体算符对易。

<details><summary>原版段落与公式截图</summary>

![S0691 原文](assets/source_S0691_1.png)

</details>

<a id="S0693"></a>

**Source:** p.42 S0693 · [原页](original.pdf#page=42)

**Original:** The probabilities to project to each of these states is given by the modulus-squared of each corresponding amplitude in Eq. (B8).

**中文:** 投影到每个态的概率，由式（B8）中相应振幅的模平方给出。

**解读（阅读者补充）:** 此前略去归一化，因此严格概率还须带上统一归一化因子。若输入已归一化，四个Bell结果概率分别为|A+D|²/2、|A−D|²/2、|B+C|²/2、|B−C|²/2。

<details><summary>原版段落与公式截图</summary>

![S0693 原文](assets/source_S0693_1.png)

</details>

<a id="S0694"></a>

<a id="S0695"></a>

**Source:** p.42 S0694, S0695 · [原页](original.pdf#page=42)

**Original:** Note that the measurement outcomes, and the corresponding states of the two data qubits, are precisely those appearing in Table II for the Bell states. Hence, given an arbitrary input state, at the end of the circuit we project the two data qubits onto one of the four eigenstates of Zˆ aZˆ b and Xˆ aXˆ b.

**中文:** 注意，这些测量结果以及相应的双数据量子比特态，恰好就是表II中列出的Bell态。因此，对于任意输入态，电路最终会把两个数据量子比特投影到Ẑ_aẐ_b和X̂_aX̂_b的四个共同本征态之一。

**解读（阅读者补充）:** 一次稳定子测量既读取联合本征值，也完成态投影；它不需要事先知道任意输入振幅。重复同一电路则应保持测得的本征态。

<details><summary>原版段落与公式截图</summary>

![S0694 原文](assets/source_S0694_1.png)

</details>

<a id="S0696"></a>

**Source:** p.42 S0696 · [原页](original.pdf#page=42)

**Original:** If we take one of the output states in Eq. (B9), and use it as an input to the stabilizer circuit, you can easily check that the output will precisely reproduce the input, with the same measurement outcomes. For example, if we have the measurement outcome {MX, MZ} = {−1, −1}, the data qubits end up in the state |gei−|egi. This is the input state in Eq. (B1) with the coefficients A = D = 0 and B = −C = 1. Looking at Eq. (B8), the amplitude coefficients for A + D, A − D, and B + C will all be zero, implying the output state will always project to the

**中文:** 如果取式（B9）的一个输出态作为稳定子电路输入，很容易验证，输出会准确重现该输入，并给出相同测量结果。例如，若结果为{M_X,M_Z}={−1,−1}，数据比特最终处于|ge⟩−|eg⟩。在式（B1）中这对应A=D=0、B=−C=1。观察式（B8），A+D、A−D和B+C三项振幅都为零，意味着输出总会投影到

**解读（阅读者补充）:** 这是稳定作用的可重复性检查：一旦进入共同本征空间，理想测量就不再随机改变其结果。句子在下页续完。

<details><summary>原版段落与公式截图</summary>

![S0696 原文](assets/source_S0696_1.png)

</details>

<a id="P43"></a>
## 原PDF第43页


<a id="S0697"></a>

**Source:** p.43 S0697 · [原页](original.pdf#page=43)

**Original:** input state |gei−|egi. Hence, as promised, the stabilizer circuit returns the same measurement outcomes and the same data qubit state.

**中文:** （接上页）输入态|ge⟩−|eg⟩。因此，正如承诺的那样，稳定子电路返回相同的测量结果和相同的数据量子比特态。

**解读（阅读者补充）:** 理想情况下连续周期给出固定综合征；实验中发生的变化才构成错误检测事件。

<details><summary>原版段落与公式截图</summary>

![S0697 原文](assets/source_S0697_1.png)

</details>

<a id="S0698"></a>

<a id="S0699"></a>

**Source:** p.43 S0698, S0699 · [原页](original.pdf#page=43)

**Original:** An alternative, and much more compact, way to see this result is to realize that we can perform the same calculation using stabilizers to identify the qubit states rather than using state notation itself (this assumes you have read the discussion of the Heisenberg representation of the CNOT transformation in Sect. XIV C.) We write the stabilizers in the form QˆX ⊗ Qˆ a ⊗ Qˆ b ⊗ QˆZ = QˆXQˆ aQˆ bQˆZ with subscripts corresponding to the qubit labeling in Fig. 34, and Qˆ j represents either Xˆ j or Zˆ j on the jth qubit. The initial state of the system, after initialization of the X and Z qubits, is given by the two stabilizers XˆX ˆIa ˆIb ˆIZ and ˆIX ˆIa ˆIbZˆZ; this means that the system is in an eigenstate of these two operator products, and we actually know what the eigenvalue is for each stabilizer (+1 for each, as the X qubit is initialized in |+i and the Z qubit is initialized in |gi). Now, the first CNOT, between X and a, transforms the first stabilizer to XˆXXˆ a ˆIb ˆIZ, using the Heisenberg transformation rule for the CNOT (XˆX ⊗ ˆIa → XˆX ⊗ Xˆ a). It does nothing to the second stabilizer, as ˆIX ⊗ ˆIa is trivially unchanged. The second CNOT, between X and b, takes the first stabilizer to XˆXXˆ aXˆ b ˆIZ, using the same rule, and again does nothing to the second stabilizer. The third CNOT, between a and Z, takes the first stabilizer to XˆXXˆ aXˆ bXˆZ and the second stabilizer to ˆIXZˆ a ˆIbZˆZ, using the CNOT transformation ˆIa ⊗ZˆZ → Zˆ a ⊗ZˆZ. Finally, the fourth CNOT between b and Z, takes the first stabilizer to XˆXXˆ aXˆ b ˆIZ, using Xˆ b ⊗XˆZ → Xˆ b ⊗ ˆIZ, and the second stabilizer to ˆIXZˆ aZˆ bZˆZ. Note that the stabilizers commute as they each have operators on the two qubits a and b. Now, the Xˆ measurement of the X qubit at the end gives us the product Xˆ aXˆ b, and does not interfere with the second stabilizer, as XˆX commutes with that stabilizer. The Zˆ measurement of Z likewise commutes with the first stabilizer, and gives us the product Zˆ aZˆ b. These two measurements thus completely identify the states of these two qubits.

**中文:** 另一种更紧凑的推导方法，是不用态矢记号，而用稳定子来标识量子比特状态并完成同一计算（这里假定读者已读过第XIV C节关于CNOT变换Heisenberg表象的讨论）。把稳定子写成Q̂_X⊗Q̂_a⊗Q̂_b⊗Q̂_Z=Q̂_XQ̂_aQ̂_bQ̂_Z，下标对应图34的比特标签，Q̂_j表示第j比特上的X̂_j或Ẑ_j。初始化X、Z辅助比特后，系统由两个稳定子X̂_XÎ_aÎ_bÎ_Z和Î_XÎ_aÎ_bẐ_Z描述；这意味着系统是两个算符乘积的本征态，且两个本征值都已知为+1，因为X比特初始化于|+⟩，Z比特初始化于|g⟩。第一个X到a的CNOT利用X̂_X⊗Î_a→X̂_X⊗X̂_a，把第一个稳定子变成X̂_XX̂_aÎ_bÎ_Z；第二个稳定子不变，因为Î_X⊗Î_a不变。第二个X到b的CNOT以相同规则把第一个稳定子变成X̂_XX̂_aX̂_bÎ_Z，第二个仍不变。第三个a到Z的CNOT把第一个稳定子变成X̂_XX̂_aX̂_bX̂_Z，利用Î_a⊗Ẑ_Z→Ẑ_a⊗Ẑ_Z，把第二个变成Î_XẐ_aÎ_bẐ_Z。最后，第四个b到Z的CNOT利用X̂_b⊗X̂_Z→X̂_b⊗Î_Z，把第一个变回X̂_XX̂_aX̂_bÎ_Z，并把第二个变成Î_XẐ_aẐ_bẐ_Z。两个稳定子对易，因为它们各在a、b两个比特上都有算符。末端测量X比特的X̂，便得到X̂_aX̂_b的值；X̂_X与第二个稳定子对易，所以不会干扰它。同样，Z比特的Ẑ测量与第一个稳定子对易，并给出Ẑ_aẐ_b。这两个测量因此完全确定了两个数据比特的状态。

**解读（阅读者补充）:** 这里从第一个H之后的辅助初始化状态开始跟踪。CNOT把控制X向目标传播、把目标Z向控制传播；两次传播产生的辅助端寄生算符恰好抵消。XX和ZZ各在a、b上反对易一次，两次负号相乘为正，故联合测量可兼容。

<details><summary>原版段落与公式截图</summary>

![S0698 原文](assets/source_S0698_1.png)

</details>

<a id="S0700"></a>

<a id="S0701"></a>

**Source:** p.43 S0700, S0701 · [原页](original.pdf#page=43)

**Original:** We note that the sequence of CNOT operations in Fig. 34 is critical for properly producing the measurement stabilizers Xˆ aXˆ b and Zˆ aZˆ b. If instead of using the sequence as given in Fig. 1b and c (top, left, right, bottom) the clockwise sequence is used (top, right, bottom, left), then you can work out the sequence of stabilizer transformations as was done in the preceding paragraph. The result is the pair of stabilizers XˆXXˆ aXˆ bXˆZ and ZˆXZˆ aZˆ bZˆZ. These two stabilizers no longer commute with the single qubit measurements of XˆX and ZˆZ, so the final measurements will just give random results. Likewise, the sequence of CNOTs given in Fig. 1b and c produces the correct stabilizers for data-qubit pairs on both the up and down diagonals.

**中文:** 必须强调，图34中的CNOT序列，是正确生成测量稳定子X̂_aX̂_b与Ẑ_aẐ_b的关键。如果不用图1b、c给出的“上、左、右、下”顺序，而改用顺时针“上、右、下、左”顺序，就可以仿照上一段推演稳定子变换，结果得到X̂_XX̂_aX̂_bX̂_Z和Ẑ_XẐ_aẐ_bẐ_Z。这两个稳定子不再与单比特测量X̂_X及Ẑ_Z对易，所以最终测量只会给出随机结果。相应地，图1b、c中的CNOT顺序，对处于向上和向下两种对角线的数据比特对，都能产生正确稳定子。

**解读（阅读者补充）:** 错误时序留下跨两个辅助端的X或Z支撑，使最终读出互相扰动。检查时序必须对阵列中两种对角邻接都成立，不能只验证一个局部方向。

<details><summary>原版段落与公式截图</summary>

![S0700 原文](assets/source_S0700_1.png)

</details>

<a id="S0702"></a>

**Source:** p.43 S0702 · [原页](original.pdf#page=43)

**Original:** Appendix C: X-cut qubit initialization in a Zˆ eigenstate

**中文:** 附录C：把X切割量子比特初始化到Ẑ本征态

**解读（阅读者补充）:** X切割逻辑Z由连接孔洞的数据Z链组成；初始化该链需要临时打开连接区。

<a id="S0703"></a>

<a id="S0704"></a>

**Source:** p.43 S0703, S0704 · [原页](original.pdf#page=43)

**Original:** In this appendix we give the detailed steps for the “difficult” initialization of an X-cut qubit in the |gLi state, as illustrated in Fig. 14. 1. We start with a nominally infinite lattice with no qubit cuts (Fig. 14a). 2. A column of four measure-X qubits is turned off, opening a rectangular cut, and the six measure-Z qubits adjacent to the cut are switched to threeterminal stabilizer measurements. In order to maintain error tracking, we perform a Zˆ measurement on the three data qubits 1, 2 and 3 inside the cut (Fig. 14b); this could be done by direct measurement of the data qubits, if the hardware implementation allows this, or by measuring with the idle measure-X qubits in the cut. The combination of the three-terminal measure-Z stabilizers and these three single-qubit Zˆ measurements maintains error detection, as each three-terminal measure-Z result can be multiplied with the corresponding single data qubit Zˆ measurement to compare to the prior four-terminal Zˆ stabilizer measurements. 3. The data qubits inside the cut are reset to |gi (Fig. 14c). This operation will result in the logical qubit being initialized to |gLi.

**中文:** 本附录给出图14所示，将X切割量子比特初始化到|g_L⟩的“困难”初始化的详细步骤。1．从名义上无限、尚未切出量子比特的晶格开始（图14a）。2．关闭一列中的四个X测量量子比特，打开矩形切口，把紧邻切口的六个Z测量量子比特改为三端稳定子测量。为维持错误跟踪，沿Ẑ测量切口内部的三个数据量子比特1、2、3（图14b）；若硬件允许，可直接测数据比特，也可用切口内闲置的X测量量子比特测量。三端Z稳定子与三个单数据比特Z测量的组合维持了错误检测：把每个三端Z测量结果与相应单比特Z读数相乘，就能与此前四端Z稳定子读数比较。3．把切口内数据比特重置为|g⟩（图14c），从而把逻辑比特初始化为|g_L⟩。

**解读（阅读者补充）:** 开口时没有放弃综合征历史，而是用“三端读数×断开比特读数”重建原四端检查。三个数据比特都置g使Z_L=Z₁Z₂Z₃的本征值为+1。

<details><summary>原版段落与公式截图</summary>

![S0703 原文](assets/source_S0703_1.png)

</details>

<a id="S0705"></a>

**Source:** p.43 S0705 · [原页](original.pdf#page=43)

**Original:** 4. The two measure-X qubits in the middle of the cut are turned back on, and all the measure-Z qubits are switched back to four-terminal measurements. The measure-Z outcomes can be compared with the previous cycle three-terminal measure-Z outcomes to maintain error detection, accounting of course for the fact that the internal data qubits were set to |gi. As the internal data qubits were in |gi prior to the measure-X qubits being turned on, the two measure-X qubits will return random outcomes; however, the projective measurement of the measure-X qubits keeps the data qubits in an eigenstate of ZˆL = Zˆ 1Zˆ 2Zˆ 3, as ZˆL commutes with all the stabilizers in the array. The ground-state initialization of the three data qubits thus ensures that the X-cut qubit is left in the |gLi eigenstate of ZˆL. The third step can be omitted if the measurements in step 2 are nondestructive and leave the data qubits in the measured eigenstates. In this case, the eigenvalue and corresponding eigenstate of ZˆL will equal the product of the Zˆ measurements for these qubits; if a different initial state is desired, an XˆL bit-flip can be performed in software.

**中文:** 4．重新打开切口中间两个X测量量子比特，并将所有Z测量量子比特恢复为四端测量。把Z读数与上一周期三端Z读数比较即可维持错误检测，当然要计入内部数据比特已被设为|g⟩这一事实。由于内部数据比特在重新打开X测量比特前处于|g⟩，两个X测量比特将给出随机结果；但其投影测量仍使数据比特保持在Ẑ_L=Ẑ₁Ẑ₂Ẑ₃的本征态，因为Ẑ_L与阵列所有稳定子对易。因此，三个数据比特的基态初始化确保X切割量子比特留在Ẑ_L的|g_L⟩本征态。如果第2步测量是非破坏性的，并将数据比特留在测得本征态，第3步可省略；此时Ẑ_L的本征值及其对应本征态由三个Z读数的乘积决定。如需另一初态，可在软件中实施X̂_L比特翻转。

**解读（阅读者补充）:** 恢复的X稳定子随机，不等于逻辑Z初始化被破坏：逻辑Z与它们对易。若省略重置，只需用已知总奇偶性选择Pauli帧；逻辑X会翻转逻辑Z本征值。

<details><summary>原版段落与公式截图</summary>

![S0705 原文](assets/source_S0705_1.png)

</details>

<a id="P44"></a>
## 原PDF第44页


<a id="S0706"></a>

**Source:** p.44 S0706 · [原页](original.pdf#page=44)

**Original:** Appendix D: Measuring an X-cut qubit in the ZˆL basis

**中文:** 附录D：在Ẑ_L基底中测量X切割量子比特

**解读（阅读者补充）:** 测量连接链的单体Z，再相乘取得逻辑Z；之后可重新填平孔洞。

<a id="S0707"></a>

<a id="S0708"></a>

**Source:** p.44 S0707, S0708 · [原页](original.pdf#page=44)

**Original:** Here we give the procedure for the “difficult” measurement of an X-cut qubit in the ZˆL basis, using Fig. 15 in the main text. 1. We start with the logical X-cut qubit in some state (Fig. 15a). 2. We turn off the two measure-X qubits between the two cuts, and also switch the neighboring measure-Z qubits from four-terminal to three-terminal measurements. We measure the three data qubits inside the rectangular cut in the Zˆ basis (Fig. 15b); the product of these measurements is the value of ZˆL. By combining the three-terminal measure-Z outcomes with the single data qubit Zˆ measurements, we can maintain the surface code error tracking. 3. We reset the three data qubits to their ground states |gi. This step is not strictly necessary if the Zˆ measurement in the prior step has a high fidelity for projecting to the Zˆ eigenstates. 4. We “destroy” the logical qubit by resuming full four-terminal Zˆ stabilization and turning all the measure-X qubits back on, leaving us with the original 2D array (Fig. 15d). Because the data qubits were set to |gi, the measure-X qubits will report random outcomes on this step. Note that the measurement MZ of the individual qubits in step 2 projects the data qubits onto a product eigenstate of Zˆ a, Zˆ b and Zˆ c of the three individual qubits, which was not the state prior to this measurement; however, as ZˆL commutes with the individual Zˆ j data qubit operators, this projection commutes with ZˆL, so the product of the individual measurement outcomes ZaZbZc is equal to the eigenvalue ZL of ZˆL.

**中文:** 这里结合正文图15给出X切割量子比特在Ẑ_L基底中的“困难”测量过程。1．从处于某一状态的逻辑X切割量子比特开始（图15a）。2．关闭两个切口之间的两个X测量量子比特，并把相邻Z测量比特从四端改为三端测量。沿Ẑ基底测量矩形切口内三个数据比特（图15b）；其读数乘积就是Ẑ_L的值。把三端Z读数与单数据比特Z读数结合，仍可维持表面码错误跟踪。3．将三个数据比特重置到|g⟩；如果上一步Z测量能高保真投影到Z本征态，这一步不是严格必需。4．恢复完整四端Z稳定过程并重新打开所有X测量比特，从而“销毁”逻辑比特，回到原来的二维阵列（图15d）。由于数据比特已置为|g⟩，这一步X测量比特会报告随机结果。注意，第2步对单比特实施M_Z，将数据比特投影到三个单体Ẑ_a、Ẑ_b、Ẑ_c的乘积本征态，这不是测量前的原状态；但Ẑ_L与各单体Ẑ_j对易，所以该投影与Ẑ_L对易，单个读数的乘积Z_aZ_bZ_c等于Ẑ_L的本征值Z_L。

**解读（阅读者补充）:** 这是破坏性逻辑读出：单体测量改变了内部纠缠，却保留了所要读取的逻辑Z奇偶性。恢复阵列后的随机初始综合征需要建立新基线，不应一概判为错误。

<details><summary>原版段落与公式截图</summary>

![S0707 原文](assets/source_S0707_1.png)

</details>

<a id="S0709"></a>

**Source:** p.44 S0709 · [原页](original.pdf#page=44)

**Original:** Appendix E: Making a larger qubit

**中文:** 附录E：制作更大的量子比特

**解读（阅读者补充）:** 通过扩大孔洞周长增加最短环形逻辑错误链长度，同时保持测量历史衔接。

<a id="S0710"></a>

**Source:** p.44 S0710 · [原页](original.pdf#page=44)

**Original:** Here we describe how to make a distance d = 8 logical qubit, twice the distance of the logical qubits we have been discussing, in which only one stabilizer was turned off per qubit hole. Figure 16, which accompanies this description, can be found in the main text.

**中文:** 这里说明如何制作码距d=8的逻辑量子比特，其码距是此前讨论的每孔仅关闭一个稳定子的逻辑量子比特的两倍。相关图16见正文。

**解读（阅读者补充）:** 孔洞周长与孔间距离必须共同足够大；单独加大其中一个尺寸不保证总体码距提高。

<details><summary>原版段落与公式截图</summary>

![S0710 原文](assets/source_S0710_1.png)

</details>

<a id="S0711"></a>

<a id="S0712"></a>

<a id="S0713"></a>

**Source:** p.44 S0711, S0712, S0713 · [原页](original.pdf#page=44)

**Original:** We first define the the logical operator ZˆL as the chain ZˆL = Zˆ 1Zˆ 2Zˆ 3Zˆ 4Zˆ 5Zˆ 6Zˆ 7Zˆ 8. (E1) This is shown outlined in red (gray) in Fig. 16; the analogous XˆL chain, that links the two larger-distance qubits, is not shown. 1. In one surface code cycle, we stop measuring the four Zˆ stabilizers Zˆ s1, Zˆ s2, Zˆ s3 and Zˆ s4 inside the ZˆL loop. Note we are using a shorthand notation for the stabilizers, where Zˆ s1 represents the fourelement stabilizer Zˆ s1 = Zˆ 1aZˆ 1bZˆ 1cZˆ 1d; Zˆ 1a is the first Zˆ physical qubit operator in the Zˆ stabilizer loop, etc. The ZˆL operator is the product of these four Zˆ stabilizers, ZˆL = Zˆ s1Zˆ s2Zˆ s3Zˆ s4, so the initial qubit logical state will be either |gLi or |eLi, as determined by the product of the stable outcomes Zs1Zs2Zs3Zs4 = ±1. 2. In the same surface code cycle, we turn off the one Xˆ stabilizer Xˆ s1 inside the ZˆL loop, and we also turn the Xˆ stabilizers bordering the qubit hole from four-terminal to three-terminal measurements. We perform Xˆ measurements of the four internal data qubits, projecting them onto a product of Xˆ eigenstates. This can be done either by direct measurements of these data qubits, if the hardware allows this, or by using the now-idle measure-Z qubits to perform the measurement. This measurement allows us to continue to track errors, by combining these measurements with the three-terminal Xˆ stabilizer measurements bordering the hole.

**中文:** 首先把逻辑算符定义为链Ẑ_L=Ẑ₁Ẑ₂Ẑ₃Ẑ₄Ẑ₅Ẑ₆Ẑ₇Ẑ₈。（E1）图16用红色（灰色）轮廓标出它；连接两个更大码距量子比特的相应X̂_L链未画出。1．在一个表面码周期内，停止测量Ẑ_L环内四个Z稳定子Ẑ_s1、Ẑ_s2、Ẑ_s3、Ẑ_s4。这里采用稳定子简写，例如Ẑ_s1表示四因子稳定子Ẑ_s1=Ẑ_1aẐ_1bẐ_1cẐ_1d，Ẑ_1a是该稳定子环上第一个物理Z算符，依此类推。Ẑ_L是这四个稳定子的乘积，Ẑ_L=Ẑ_s1Ẑ_s2Ẑ_s3Ẑ_s4，因此初始逻辑态为|g_L⟩或|e_L⟩，由稳定读数乘积Z_s1Z_s2Z_s3Z_s4=±1决定。2．在同一周期，关闭Ẑ_L环内一个X稳定子X̂_s1，同时把孔洞边界上的X稳定子从四端改为三端。对四个内部数据比特实施X̂测量，将它们投影到X本征态的乘积态。若硬件允许，可直接测数据比特；也可使用现在闲置的Z测量比特。将这些读数与孔洞边界三端X稳定子读数结合，就能继续跟踪错误。

**解读（阅读者补充）:** 相乘时内部共享数据算符出现两次并因Z²=I抵消，只留下外周长8的逻辑Z环。新逻辑态不是任意态，而由开孔前已知的稳定子总奇偶性确定。

<details><summary>原版段落与公式截图</summary>

![S0711 原文](assets/source_S0711_1.png)
![S0711 原文](assets/source_S0711_2.png)

</details>

<a id="S0714"></a>

**Source:** p.44 S0714 · [原页](original.pdf#page=44)

**Original:** Appendix F: One-cell qubit move

**中文:** 附录F：移动一个晶格单元

**解读（阅读者补充）:** 把一个孔洞先扩张后收缩，连同逻辑算符一起连续变形，并记录随机测量造成的符号。

<a id="S0715"></a>

<a id="S0716"></a>

**Source:** p.44 S0715, S0716 · [原页](original.pdf#page=44)

**Original:** This appendix describes the details in moving a Z-cut logical qubit by one cell in the surface code array. The figure that relates to this process, Fig. 17, is in the main text. The move involves the following four steps: 1. We extend the logical operator ZˆL by multiplying it by the set of single-qubit Zˆ operators Zˆ 6Zˆ 7Zˆ 8Zˆ 9 that comprise the Zˆ stabilizer just below the lower Z-cut hole, as shown in Fig. 17a: Zˆe L ≡ (Zˆ 6Zˆ 7Zˆ 8Zˆ 9)ZˆL = Zˆ 3Zˆ 4Zˆ 5Zˆ 7Zˆ 8Zˆ 9. (F1)

**中文:** 本附录给出在表面码阵列中将一个Z切割逻辑量子比特移动一格的细节，相关图17见正文。移动包含以下四步。1．用下方Z切割孔洞正下方稳定子的四个单体Z算符之积Ẑ₆Ẑ₇Ẑ₈Ẑ₉乘上Ẑ_L，扩展逻辑算符：Ẑ_Lᵉ≡(Ẑ₆Ẑ₇Ẑ₈Ẑ₉)Ẑ_L=Ẑ₃Ẑ₄Ẑ₅Ẑ₇Ẑ₈Ẑ₉。（F1）

**解读（阅读者补充）:** 原环与相邻稳定子共享的数据比特6出现两次并抵消，形成绕两个单元的大环。乘稳定子不改变编码信息，但会引入其已知±1本征值。

<details><summary>原版段落与公式截图</summary>

![S0715 原文](assets/source_S0715_1.png)

</details>

<a id="S0717"></a>

<a id="S0718"></a>

**Source:** p.44 S0717, S0718 · [原页](original.pdf#page=44)

**Original:** Zˆe L now encircles two cells, as illustrated in Fig. 17b. The result of operating with Zˆe L on a quiescent state |ψi is the same as ZˆL, other than a possible sign change from the stabilizer outcome Z6789 = ±1. 2. We turn off the Zˆ stabilizer Zˆ 6Zˆ 7Zˆ 8Zˆ 9. We also switch the two Xˆ stabilizers that neighbor data qubit 6 from four-terminal to three-terminal measurements, so that they no longer measure data qubit 6. This data qubit is now not stabilized by any measurements; we therefore perform an Xˆ measurement of data qubit 6, projecting it to |+i or |−i with the eigenvalue outcome X6 = ±1. This measurement is either performed directly on the data qubit, if allowed by the physical implementation, or by the idle measure-Z qubit just below data qubit 6 (see Fig. 17a). The product of this measurement outcome with the adjacent three-terminal Xˆ

**中文:** Ẑ_Lᵉ现在包围两个单元，如图17b。它作用于静止态|ψ⟩的结果，与Ẑ_L相同，仅可能因稳定子读数Z₆₇₈₉=±1而差一个符号。2．关闭稳定子Ẑ₆Ẑ₇Ẑ₈Ẑ₉。把数据比特6相邻的两个X稳定子从四端改为三端，使它们不再测量6。此时6不受任何稳定测量，因此沿X̂测量它，将其投影到|+⟩或|−⟩，本征值X₆=±1。若物理实现允许，可直接测量；也可用6正下方闲置的Z测量比特测量（见图17a）。将此读数与相邻三端X

**解读（阅读者补充）:** 闭合Z环先扩大，保证随后断开数据比特时逻辑Z仍有代表元。单体X测量的随机符号会影响扩展后的逻辑X，需要Pauli帧记账。末句接下页。

<details><summary>原版段落与公式截图</summary>

![S0717 原文](assets/source_S0717_1.png)

</details>

<a id="P45"></a>
## 原PDF第45页


<a id="S0719"></a>

**Source:** p.45 S0719 · [原页](original.pdf#page=45)

**Original:** stabilizer measurements is compared with the prior four-terminal Xˆ stabilizer measurements to maintain error detection.

**中文:** （接上页）稳定子读数相乘，再与此前四端X稳定子读数比较，以维持错误检测。

**解读（阅读者补充）:** 重建旧四体奇偶性连接移动前后的综合征历史，使临时停测区域仍能监测相关错误。

<details><summary>原版段落与公式截图</summary>

![S0719 原文](assets/source_S0719_1.png)

</details>

<a id="S0720"></a>

<a id="S0721"></a>

**Source:** p.45 S0720, S0721 · [原页](original.pdf#page=45)

**Original:** We extend XˆL to Xˆ′ L by multiplying it by Xˆ 6: Xˆ′ L = Xˆ 6XˆL = Xˆ 1Xˆ 2Xˆ 3Xˆ 6. (F2) 3. As the distance d here is only three, we do not need to wait to stabilize the result. If we perform this process with a larger distance logical qubit, we would at this point have to wait d/4 (rounded up) surface code cycles to ensure no chain can wrap around a qubit hole. 4. We turn on the Zˆ stabilizer Zˆ 3Zˆ 4Zˆ 5Zˆ 6. We also switch the two Xˆ stabilizers that neighbor data qubit 6 back to four-terminal measurements, so data qubit 6 is now fully stabilized. A single measurement of each of these stabilizers is not sufficient to protect against errors, so we wait a minimum of d cycles to properly establish their values. We define the new logical operator Zˆ′ L as the product of Zˆe L and the Zˆ stabilizer we just turned on, Zˆ 3Zˆ 4Zˆ 5Zˆ 6: Zˆ′ L = (Zˆ 3Zˆ 4Zˆ 5Zˆ 6)Zˆe L = Zˆ 6Zˆ 7Zˆ 8Zˆ 9. (F3)

**中文:** 用X̂₆乘上X̂_L，把它扩展为X̂_L′：X̂_L′=X̂₆X̂_L=X̂₁X̂₂X̂₃X̂₆。（F2）3．这里码距仅为3，无需等待结果稳定。若对更大码距逻辑比特进行此过程，此时必须等待⌈d/4⌉个表面码周期，确保没有错误链能绕孔洞闭合。4．打开稳定子Ẑ₃Ẑ₄Ẑ₅Ẑ₆，并将6相邻的两个X稳定子恢复为四端测量，使6重新受到完整稳定。单次测量不足以抵御错误，因此至少等待d个周期，可靠建立这些稳定子的值。把新逻辑Z算符定义为Ẑ_Lᵉ与刚打开稳定子的乘积：Ẑ_L′=(Ẑ₃Ẑ₄Ẑ₅Ẑ₆)Ẑ_Lᵉ=Ẑ₆Ẑ₇Ẑ₈Ẑ₉。（F3）

**解读（阅读者补充）:** 延伸X链保持其端点落在移动孔洞边界；随后收缩Z环到新位置。等待d周期保护时间方向的测量冗余，不能把几何上的一格位移当成一个物理时钟周期。

<details><summary>原版段落与公式截图</summary>

![S0720 原文](assets/source_S0720_1.png)

</details>

<a id="S0722"></a>

**Source:** p.45 S0722 · [原页](original.pdf#page=45)

**Original:** Clearly Zˆ′ L is the loop shown in Fig. 17c, and Xˆ′ L is the extended chain shown in the same figure.

**中文:** 显然，Ẑ_L′就是图17c中的环，X̂_L′就是同图中的延长链。

**解读（阅读者补充）:** 最终代表元保持一次交叉，故仍满足逻辑X与Z反对易；量子比特编码结构随孔洞平移。

<details><summary>原版段落与公式截图</summary>

![S0722 原文](assets/source_S0722_1.png)

</details>

<a id="S0723"></a>

**Source:** p.45 S0723 · [原页](original.pdf#page=45)

**Original:** Byproduct operators

**中文:** 副产物算符

**解读（阅读者补充）:** 下面把移动引入的已知符号写成逻辑Pauli帧更新。

<a id="S0724"></a>

<a id="S0725"></a>

<a id="S0726"></a>

<a id="S0727"></a>

**Source:** p.45 S0724, S0725, S0726, S0727 · [原页](original.pdf#page=45)

**Original:** One problem that is created in the move transformation is that the extension of XˆL through multiplication by Xˆ 6 can yield an extended Xˆ′ L that differs in sign from XˆL; this will occur if the measurement outcome X6 = −1. Similarly the final Zˆ′ L can differ in sign from ZˆL, by the product of the two Zˆ stabilizer measurement outcomes involved in the move, Z6789 and Z3456. In order to prevent these unwanted sign changes from occurring, we could multiply Xˆ′ L by X6 and Zˆ′ L by Z6789Z3456, which would correct for any sign changes (note these multipliers would be stable measurement outcomes, not the operators). However, a more efficient way to account for this is to instead modify the quiescent state |ψi by using logical bit- and phase-flips. It is convenient to define two parameters pX and pZ, using (−1)pX ≡ X6, (F4) and (−1)pZ ≡ Z3456Z6789. (F5) With these definitions, pX = 0(1) if the stable X6 measurement is +1(−1), that is, if Xˆ′ L does (does not) have the same sign as XˆL. Similarly, pZ = 0(1) if the product Z3456Z6789 = +1(−1), that is, if Zˆ′ L does (does not) have the same sign as ZˆL.

**中文:** 移动变换带来的一个问题是：用X̂₆延长X̂_L后，X̂_L′可能与X̂_L差一个符号；当X₆=−1时即如此。同样，最终Ẑ_L′可能与Ẑ_L差一个符号，该符号由移动涉及的两个Z稳定子读数Z₆₇₈₉与Z₃₄₅₆的乘积决定。要避免这些不希望的符号变化，可以把X̂_L′乘以X₆，把Ẑ_L′乘以Z₆₇₈₉Z₃₄₅₆（这些乘子是稳定测量读数，不是算符）。更高效的方法是用逻辑比特翻转与相位翻转来修改静止态|ψ⟩。为此定义两个参数p_X、p_Z：(−1)^{p_X}≡X₆，（F4）；(−1)^{p_Z}≡Z₃₄₅₆Z₆₇₈₉。（F5）因此，若稳定X₆读数为+1（−1），则p_X=0（1），即X̂_L′与X̂_L同号（异号）。同理，若Z₃₄₅₆Z₆₇₈₉=+1（−1），则p_Z=0（1），即Ẑ_L′与Ẑ_L同号（异号）。

**解读（阅读者补充）:** p_X记录逻辑X代表元的符号，而修正它需用与X反对易的逻辑Z；p_Z同理需逻辑X。它们是0/1经典变量，不是未知的量子错误。

<details><summary>原版段落与公式截图</summary>

![S0724 原文](assets/source_S0724_1.png)
![S0724 原文](assets/source_S0724_2.png)

</details>

<a id="S0728"></a>

<a id="S0729"></a>

<a id="S0730"></a>

**Source:** p.45 S0728, S0729, S0730 · [原页](original.pdf#page=45)

**Original:** Prior to performing any of the steps in the logical qubit move, the quiescent state is |ψi, which we will write as |ψ prei. The various operations and measurements in the move transform this to the post-move state, which in the ideal case would be |ψ ′ i. Due to sign changes in the XˆL and ZˆL operators during the move, the transformation instead gives |ψi → Xˆ′pZ L Zˆ′pX L |ψ ′ i. (F6) These additional operators are called “byproduct” operators. The expression Eq. (F6) looks complicated but is in fact quite simple: If pX = 0(1), then Xˆ′ L has the same (opposite) sign as XˆL, so Zˆ′ L does not (does) appear in Eq. (F6). Similarly, if pZ = 0(1), then Zˆ′ L has the same (opposite) sign as ZˆL, and Xˆ′ L does not (does) appear. The way the byproduct operators account for the sign change is through the anti-commutation of XˆL and ZˆL, as can be seen by operating with XˆL on the byproduct adjusted |ψ ′ i: Xˆ′ L Xˆ′pZ L Zˆ′pX L |ψ ′ i = (−1)pX Xˆ′pZ L Zˆ′pX L Xˆ′ L |ψ ′ i (F7) If Xˆ′ L has the same (opposite) sign as XˆL, then pX = 0(1) and the sign change is canceled by the factor +1(−1). Similarly, the presence of the byproduct operator Xˆ′pZ L will guarantee that Zˆ′ L has the same sign when operating on Xˆ′pZ L Zˆ′pX L |ψ ′ i, through their anti-commutation.

**中文:** 移动前的静止态|ψ⟩记为|ψ_pre⟩。移动中的各操作和测量将其变为移动后的状态，理想情况下应为|ψ′⟩。由于X̂_L、Ẑ_L在移动中可能变号，实际变换为|ψ⟩→(X̂_L′)^{p_Z}(Ẑ_L′)^{p_X}|ψ′⟩。（F6）额外出现的算符称为“副产物”算符。式（F6）看似复杂，实则很简单：p_X=0（1）表示X̂_L′与X̂_L同号（反号），于是式中不出现（出现）Ẑ_L′；p_Z=0（1）时，Ẑ_L′与Ẑ_L同号（反号），于是式中不出现（出现）X̂_L′。副产物利用X̂_L与Ẑ_L的反对易关系补偿符号变化。对经副产物调整的|ψ′⟩施加X̂_L′可得：X̂_L′[(X̂_L′)^{p_Z}(Ẑ_L′)^{p_X}|ψ′⟩]=(−1)^{p_X}(X̂_L′)^{p_Z}(Ẑ_L′)^{p_X}X̂_L′|ψ′⟩。（F7）若X̂_L′与X̂_L同号（反号），p_X=0（1），其符号变化就被+1（−1）因子抵消。同样，由于反对易关系，副产物(X̂_L′)^{p_Z}保证Ẑ_L′作用于经修正状态时也恢复原来符号。

**解读（阅读者补充）:** 把X移过Z^{p_X}时恰好获得(−1)^{p_X}，这是Pauli帧有效的代数原因。若X、Z副产物顺序交换，最多多出不可观测的全局相位，不改变逻辑读出。

<details><summary>原版段落与公式截图</summary>

![S0728 原文](assets/source_S0728_1.png)

</details>

<a id="S0731"></a>

<a id="S0732"></a>

**Source:** p.45 S0731, S0732 · [原页](original.pdf#page=45)

**Original:** The byproduct operators are just XˆL and ZˆL, the bitand phase-flip logical operators, and are handled by the software control system, by changing the signs of any logical measurements of that qubit in the appropriate fashion: If pX = 0(1), then a ZˆL measurement will not have (will have) its sign reversed, and similarly for pZ. The byproduct operators are never actually applied to the logical qubits directly.

**中文:** 这些副产物不过是逻辑比特翻转X̂_L和相位翻转Ẑ_L，由软件控制系统通过适当改变该量子比特逻辑测量的符号来处理：若p_X=0（1），Ẑ_L测量结果不反号（反号）；p_Z同理。副产物算符从来不直接物理施加到逻辑量子比特上。

**解读（阅读者补充）:** 此处原文最后的p_X与Z测量搭配同前面定义存在疑似笔误：按式（F6），p_X对应Z副产物，应翻转X测量；p_Z对应X副产物，应翻转Z测量。译文忠实保留原句，实际实现应据式（F6）及反对易关系确定更新。

<details><summary>原版段落与公式截图</summary>

![S0731 原文](assets/source_S0731_1.png)

</details>

<a id="S0733"></a>

**Source:** p.45 S0733 · [原页](original.pdf#page=45)

**Original:** A more complete description and formal theory for the byproduct (byproduct) operators can be found in Ref. [66].

**中文:** 关于副产物算符更完整的描述及形式理论，见文献[66]。

**解读（阅读者补充）:** 原文此处重复写了“byproduct”，不影响含义；相关理论把测量驱动计算中的随机分支统一为经典可跟踪的Pauli帧。

<details><summary>原版段落与公式截图</summary>

![S0733 原文](assets/source_S0733_1.png)

</details>

<a id="S0734"></a>

**Source:** p.45 S0734 · [原页](original.pdf#page=45)

**Original:** Appendix G: Multi-cell moves

**中文:** 附录G：跨多个单元的移动

**解读（阅读者补充）:** 并行打开一条通道，可使远距离移动的时间主要由码距而非空间步数决定。

<a id="S0735"></a>

**Source:** p.45 S0735 · [原页](original.pdf#page=45)

**Original:** A multi-cell qubit shift is performed using the following steps (Fig. 18 is in the main text): 1. We extend ZˆL to Zˆe L by defining Zˆe L as Zˆe L = (Zˆ s2Zˆ s3 . . .Zˆ sn)ZˆL. (G1) Here Zˆ sj is the jth Zˆ stabilizer, i.e. Zˆ sj = Zˆ jaZˆ jbZˆ jcZˆ jd, the product of the four neighboring data qubit Zˆ operators. By writing out each

**中文:** 多单元量子比特平移按以下步骤执行（图18见正文）。1．把Ẑ_L扩展为Ẑ_Lᵉ，定义Ẑ_Lᵉ=(Ẑ_s2Ẑ_s3⋯Ẑ_sn)Ẑ_L。（G1）这里Ẑ_sj是第j个Z稳定子，即Ẑ_sj=Ẑ_jaẐ_jbẐ_jcẐ_jd，是相邻四个数据比特Z算符的乘积。将每个

**解读（阅读者补充）:** 扩展环是沿移动路线的一串稳定子与原环的乘积。内部共享边会成对抵消，几何边界沿整条通道外延；句子接下页。

<details><summary>原版段落与公式截图</summary>

![S0735 原文](assets/source_S0735_1.png)

</details>

<a id="P46"></a>
## 原PDF第46页


<a id="S0736"></a>

<a id="S0737"></a>

**Source:** p.46 S0736, S0737 · [原页](original.pdf#page=46)

**Original:** Zˆ sj in terms of its Zˆ operators, you can easily convince yourself that Zˆe L is the chain of Zˆ operators that forms the extended loop in Fig. 18b. Note that Zˆe L can differ in sign from ZˆL, depending on the value of the product of the pre-move stabilizer values Z i s2Z i s3 . . . Zi s,n = ±1; the byproduct operators will be corrected as described above. 2. We turn off the Zˆ stabilizers Zˆ sj now enclosed by Zˆe L , and also turn all the four-terminal Xˆ stabilizers that border Zˆe L to three-terminal stabilizers, leaving all the internal data qubits disconnected from the surface. In the same surface code cycle, we measure all the disconnected data qubits along Xˆ, either directly or using the now-idle neighboring measure-Z qubits to perform this measurement. This yields the measurement outcomes X1, X2 . . . Xn−1, each equal to ±1, which when multiplied by the appropriate three-terminal Xˆ stabilizers can be compared to the prior values of the corresponding four-terminal Xˆ stabilizers. We define the new Xˆ′ L operator as Xˆ′ L = (Xˆ 1 . . . Xˆ n−1)XˆL. (G2) You can easily see that Xˆ′ L is the chain of Xˆ operators shown in Fig. 18c. Any sign change from the product of measurement outcomes X1 . . . Xn−1 = ±1 will be accounted for with a byproduct operator, and corrected for in any subsequent measurement.

**中文:** （接上页）Ẑ_sj展开成单体Ẑ后，容易看出Ẑ_Lᵉ就是图18b中扩展环上的Z算符链。它与Ẑ_L可能差一个符号，取决于移动前稳定子读数乘积Z_s2ⁱZ_s3ⁱ⋯Z_snⁱ=±1；副产物按上述方法修正。2．关闭Ẑ_Lᵉ包围的Z稳定子Ẑ_sj，同时将边界上所有四端X稳定子改为三端，使内部数据比特都与码面断开。在同一表面码周期中，沿X̂测量所有断开的数据比特；可直接测量，也可用现在闲置的相邻Z测量比特。得到X₁、X₂、…、X_{n−1}，各为±1；把它们与相应三端X稳定子相乘，就可与此前对应四端稳定子值比较。定义新算符X̂_L′=(X̂₁⋯X̂_{n−1})X̂_L。（G2）显然它就是图18c所示X链。测量乘积X₁⋯X_{n−1}=±1造成的任何符号变化，均用副产物记账，并在后续测量中修正。

**解读（阅读者补充）:** 所有断开数据比特可并行测量，所以通道长度不必直接变成串行门深度。上标i、f分别表示移动前后已建立的稳定读数。

<details><summary>原版段落与公式截图</summary>

![S0736 原文](assets/source_S0736_1.png)

</details>

<a id="S0738"></a>

<a id="S0739"></a>

**Source:** p.46 S0738, S0739 · [原页](original.pdf#page=46)

**Original:** 3. We define the new logical operator Zˆ′ L by Zˆ′ L = (Zˆ s1Zˆ s2 . . .Zˆ s,n−1)Zˆe L = (Zˆ s1 . . .Zˆ s,n−1)(Zˆ s2 . . .Zˆ s,n)ZˆL = Zˆ s1Zˆ s,nZˆL = Zˆ s,n. (G3)

**中文:** 3．定义新逻辑算符Ẑ_L′=(Ẑ_s1Ẑ_s2⋯Ẑ_{s,n−1})Ẑ_Lᵉ=(Ẑ_s1⋯Ẑ_{s,n−1})(Ẑ_s2⋯Ẑ_sn)Ẑ_L=Ẑ_s1Ẑ_snẐ_L=Ẑ_sn。（G3）

**解读（阅读者补充）:** 中间s2至s,n−1各出现两次而抵消；原Z_L与起点s1的几何环对应，最后只留下终点孔洞周围的Z环。

<details><summary>原版段落与公式截图</summary>

![S0738 原文](assets/source_S0738_1.png)

</details>

<a id="S0740"></a>

<a id="S0741"></a>

<a id="S0742"></a>

<a id="S0743"></a>

<a id="S0744"></a>

**Source:** p.46 S0740, S0741, S0742, S0743, S0744 · [原页](original.pdf#page=46)

**Original:** You can easily convince yourself that Zˆ′ L is just the loop of physical Zˆ operators surrounding the lower Z-cut hole shown in Fig. 18c, which is algebraically the same as the nth stabilizer Zˆ s,n. We turn on the Zˆ stabilizers Zˆ s1, . . ., Zˆ s,n−1, and wait at least d surface code cycles to establish the values of these stabilizers. The product of the stable post-move values, Z f s1Z f s2 . . . Zf s,n−1 = ±1, will be used to determine the byproduct operators. 4. We correct the logical wavefunction for any byproduct operators. We define the byproduct powers in the same way as for the one-cell move, (−1)pX = X1X2 . . . Xn, (G4) and (−1)pZ = (Z f s1Z f s2 . . . Zf s,n−1 ) × (Z i s2Z i s3 . . . Zi s,n). (G5)

**中文:** 容易看出，Ẑ_L′就是图18c中围住下方Z切割孔洞的物理Z算符环，代数上与第n个稳定子Ẑ_sn相同。重新打开Ẑ_s1、…、Ẑ_{s,n−1}，并至少等待d个表面码周期来确定这些稳定子的值。移动后稳定读数的乘积Z_s1ᶠZ_s2ᶠ⋯Z_{s,n−1}ᶠ=±1，用于确定副产物。4．对任何副产物修正逻辑波函数。与单格移动一样，定义副产物指数：(−1)^{p_X}=X₁X₂⋯X_n，（G4）；以及(−1)^{p_Z}=(Z_s1ᶠZ_s2ᶠ⋯Z_{s,n−1}ᶠ)(Z_s2ⁱZ_s3ⁱ⋯Z_snⁱ)。（G5）

**解读（阅读者补充）:** p_Z比较关闭前与恢复后的整串Z检查总奇偶性。原文式（G4）写至X_n，而式（G2）及前文断开数据比特写至X_{n−1}，指标存在疑似笔误；应按实际被测通道数据比特集合确定乘积，译文不擅自更改。

<details><summary>原版段落与公式截图</summary>

![S0740 原文](assets/source_S0740_1.png)
![S0740 原文](assets/source_S0740_2.png)

</details>

<a id="S0745"></a>

**Source:** p.46 S0745 · [原页](original.pdf#page=46)

**Original:** Using these, we multiply the (ideal) post-move state |ψ ′ i by byproduct operators to obtain the sign-corrected post-move logical state: Zˆ′pX L Xˆ′pZ L |ψ ′ i. (G6)

**中文:** 利用上述定义，把副产物算符乘到理想移动后状态|ψ′⟩上，得到符号已修正的移动后逻辑态：(Ẑ_L′)^{p_X}(X̂_L′)^{p_Z}|ψ′⟩。（G6）

**解读（阅读者补充）:** 这与单格移动同一Pauli帧结构，只是指数由整条通道的测量乘积给出。表达式中|ψ′⟩代表无副产物的理想结果。

<details><summary>原版段落与公式截图</summary>

![S0745 原文](assets/source_S0745_1.png)

</details>

<a id="S0746"></a>

**Source:** p.46 S0746 · [原页](original.pdf#page=46)

**Original:** Appendix H: Single qubit braid transformation

**中文:** 附录H：单量子比特编织变换

**解读（阅读者补充）:** 先证明孔洞绕空区域一周只产生可知符号，用来区分真正双比特编织产生的逻辑作用。

<a id="S0747"></a>

<a id="S0748"></a>

<a id="S0749"></a>

**Source:** p.46 S0747, S0748, S0749 · [原页](original.pdf#page=46)

**Original:** This appendix gives a more detailed explanation of the sign changes involved in the braid transformation of a single qubit. In Fig. 19a through f (Fig. 20a through e), shown in the main text, we show how the XˆL (ZˆL) operator is transformed by the two moves in the braid. After the extension for the first move is closed up in Fig. 19c, XˆL is extended to Xˆ′ L by multiplying XˆL by all the data qubits isolated in the first move: XˆL → Xˆ′ L = Xˆ 1 . . . Xˆ 8 XˆL. (H1)

**中文:** 本附录更详细地解释单量子比特编织变换中的符号变化。正文图19a—f（图20a—e）展示编织的两次移动如何变换X̂_L（Ẑ_L）。当图19c中第一次移动的扩展区域重新闭合后，将X̂_L乘以第一次移动中全部隔离数据比特的算符，就扩展为X̂_L′：X̂_L→X̂_L′=(X̂₁⋯X̂₈)X̂_L。（H1）

**解读（阅读者补充）:** 编织被拆成两段孔洞移动；连接孔洞的逻辑X链随每段移动延长。这里乘的是测量过的单体X算符，相关本征值决定符号。

<details><summary>原版段落与公式截图</summary>

![S0747 原文](assets/source_S0747_1.png)

</details>

<a id="S0750"></a>

<a id="S0751"></a>

<a id="S0752"></a>

<a id="S0753"></a>

<a id="S0754"></a>

**Source:** p.46 S0750, S0751, S0752, S0753, S0754 · [原页](original.pdf#page=46)

**Original:** The second move extends Xˆ′ L to Xˆ′′ L (Fig. 19e), again by multiplying Xˆ′ L by all the data qubits isolated in the second move: Xˆ′ L → Xˆ′′ L = Xˆ 9 . . . Xˆ 12 Xˆ′ L. (H2) These transformations may involve a sign change from XˆL to Xˆ′′ L , as with the one-cell and multi-cell moves, depending on the stable measurement outcomes of the data qubits used in the extension of XˆL, which were all measured along Xˆ. The sign change is captured by the power pX, (−1)pX = (Xe 1 . . . Xe 8 )(Xe 9 . . . Xe 12), with each parenthetical set the product of measurement outcomes from one of the two moves. The power pX is equal to 0(1) if Xˆ′′ L has the same (different) sign from XˆL. Now, the loop of physical qubit operators encloses only fully-stabilized cells, as shown in Fig. 19e, and the surface code ensures that the wavefunction |ψi is an eigenstate of this loop of operators. Hence the measurement product giving pX has to be equal to the product of all the Xˆ stabilizers enclosed by the loop: (−1)pX = (Xe 1 . . . Xe 8 )(Xe 9 . . . Xe 12) = X f s1X f s2 . . . Xf s9 , (H3)

**中文:** 第二次移动再次将X̂_L′乘以这次隔离的所有数据比特算符，扩展为X̂_L″（图19e）：X̂_L′→X̂_L″=(X̂₉⋯X̂₁₂)X̂_L′。（H2）与单格和多格移动一样，这些变换可能让X̂_L″与X̂_L差一个符号，取决于扩展链中沿X测量的数据比特的稳定读数。用p_X记录此符号：(−1)^{p_X}=(X₁ᵉ⋯X₈ᵉ)(X₉ᵉ⋯X₁₂ᵉ)，每个括号是一次移动的读数乘积。若X̂_L″与X̂_L同号（异号），则p_X=0（1）。现在物理算符环只包围完全稳定的单元（图19e），表面码保证波函数|ψ⟩是此算符环的本征态。因此，给出p_X的测量乘积必须等于环内所有X稳定子的乘积：(−1)^{p_X}=(X₁ᵉ⋯X₈ᵉ)(X₉ᵉ⋯X₁₂ᵉ)=X_s1ᶠX_s2ᶠ⋯X_s9ᶠ。（H3）

**解读（阅读者补充）:** 同一路径的边界X乘积可由内部面稳定子相乘构造。因为包围区域没有另一逻辑缺陷，这个闭环并不产生新的逻辑算符，只给出已知稳定子符号。

<details><summary>原版段落与公式截图</summary>

![S0750 原文](assets/source_S0750_1.png)

</details>

<a id="S0755"></a>

**Source:** p.46 S0755 · [原页](original.pdf#page=46)

**Original:** the product of the stable measure-X stabilizers X f s,j = ±1 enclosed by the loop. A way to see this is to write out each of the stabilizers Xˆ s1 through Xˆ s9 in terms of their four data qubit Xˆ j operators, and then multiply these all together to get the product Xˆ s1Xˆ s2 . . . Xˆ s9. All the data qubits shared by any two stabilizers appear twice in this product, and thus cancel as Xˆ 2 j = ˆI, leaving only

**中文:** 右端是环内稳定的X测量稳定子X_sjᶠ=±1之积。理解这一点的方法是，把X̂_s1至X̂_s9各自展开为四个数据比特X̂_j，再相乘。任意两个稳定子共享的数据比特在乘积中出现两次，由于X̂_j²=Î而抵消，最终仅留下

**解读（阅读者补充）:** 这是晶格上“内部面之和只留下外边界”的算符版本。平方为I使共享边消去，证明不依赖图中具体区域的大小。句子接下页。

<details><summary>原版段落与公式截图</summary>

![S0755 原文](assets/source_S0755_1.png)

</details>

<a id="P47"></a>
## 原PDF第47页


<a id="S0756"></a>

**Source:** p.47 S0756 · [原页](original.pdf#page=47)

**Original:** the data qubits on the periphery of this set of stabilizers. The product (Xe 1 . . . Xe 8 )(Xe 9 . . . Xe 12) that determines pX is precisely the measurement outcome of these peripheral data qubits.

**中文:** （接上页）这组稳定子外围的数据比特。决定p_X的乘积(X₁ᵉ⋯X₈ᵉ)(X₉ᵉ⋯X₁₂ᵉ)，正是这些外围数据比特的测量结果。

**解读（阅读者补充）:** 因此p_X可从单体测量历史或从最终内部稳定子总奇偶性理解；两种描述在无错情形应相容。

<details><summary>原版段落与公式截图</summary>

![S0756 原文](assets/source_S0756_1.png)

</details>

<a id="S0757"></a>

<a id="S0758"></a>

**Source:** p.47 S0757, S0758 · [原页](original.pdf#page=47)

**Original:** The ZˆL loop operator is similarly transformed by the braid to Zˆ′′ L , using two sets of expansions followed by contractions, and any sign change is determined by the Zˆ stabilizers that are enclosed in the two expansions. The sign change is equal to (−1)pZ , where pZ is equal to 0(1) if Zˆ′′ L has the same (opposite) sign as ZˆL. In terms of all the stabilizer values in the move, we have (−1)pZ = (Z f s9 . . . Zf s12)(Z i s10 . . . Zi s13) × (Z f s1 . . . Zf s8 )(Z i s2 . . . Zi s9 ). (H4)

**中文:** Ẑ_L环同样经两次扩张再收缩而变成Ẑ_L″，任何符号变化都由两次扩张所包围的Z稳定子决定。符号为(−1)^{p_Z}；若Ẑ_L″与Ẑ_L同号（反号），p_Z=0（1）。用移动涉及的全部稳定子值表示，有(−1)^{p_Z}=(Z_s9ᶠ⋯Z_s12ᶠ)(Z_s10ⁱ⋯Z_s13ⁱ)(Z_s1ᶠ⋯Z_s8ᶠ)(Z_s2ⁱ⋯Z_s9ⁱ)。（H4）

**解读（阅读者补充）:** 每段扩张引入移动前稳定子符号，每段收缩引入移动后符号；把两段全部乘起来得到总Pauli帧。上标i和f分别为初始与最终值。

<details><summary>原版段落与公式截图</summary>

![S0757 原文](assets/source_S0757_1.png)

</details>

<a id="S0759"></a>

**Source:** p.47 S0759 · [原页](original.pdf#page=47)

**Original:** The braid transforms the 2D array wavefunction |ψi in the two move operations, ending up after the second move with the wavefunction |ψ ′′i. Any sign changes indicated by the powers pX and pZ are accounted for by modifying the post-braid state |ψ ′′i using byproduct operators that are tracked, and corrected for, in the control software: Zˆ′′pX L Xˆ′′pZ L |ψ ′′i. (H5) The notation reminds us that |ψ ′′i is the ideal result, with no sign changes, but that because of move-induced sign changes, we need to keep track of these sign changes with the additional byproduct operators appearing in Eq. (H5). Hence we see that other than sign changes and byproduct operators, determined by projective measurements during the move and thus accountable in software, the braid transformation around a fully stabilized part of the array leaves the two logical operators of the Z-cut qubit unchanged.

**中文:** 两次移动中的编织把二维阵列波函数|ψ⟩变换为第二次移动结束后的|ψ″⟩。p_X、p_Z指出的符号变化，由控制软件跟踪并修正的副产物处理，即用(Ẑ_L″)^{p_X}(X̂_L″)^{p_Z}|ψ″⟩。（H5）这个记号提醒我们，|ψ″⟩是没有符号变化的理想结果；移动所致的符号变化，需要由式（H5）的附加副产物记录。因此，除了移动投影测量决定、可由软件处理的符号及副产物之外，绕阵列一块完全稳定区域的编织，不改变Z切割量子比特的两个逻辑算符。

**解读（阅读者补充）:** 空环编织在编码信息上是恒等变换；随机测量结果不消失，而是进入可追踪的Pauli帧。这一结论是后面比较“环内有另一缺陷”情形的基准。

<details><summary>原版段落与公式截图</summary>

![S0759 原文](assets/source_S0759_1.png)

</details>

<a id="S0760"></a>

**Source:** p.47 S0760 · [原页](original.pdf#page=47)

**Original:** Appendix I: Two-qubit braid transformation

**中文:** 附录I：双量子比特编织变换

**解读（阅读者补充）:** 通过传播四个生成算符，证明异类缺陷编织实现逻辑CNOT。

<a id="S0761"></a>

**Source:** p.47 S0761 · [原页](original.pdf#page=47)

**Original:** Here we work through braiding a Z-cut qubit hole through an X-cut qubit, as shown in Figs. 21, 22 and 23 (main text). We want to show that the braid between these two qubit types is equivalent to a logical CNOT, with the Z-cut qubit as the control and the X-cut qubit the target. The same result holds when braiding an Xcut qubit through a Z-cut, with the X-cut qubit still the target of the CNOT with the Z-cut as the control, but braiding two Z-cut qubits or two X-cut qubits requires other logic circuitry, as discussed in Sect. XIV D.

**中文:** 这里推演图21、22、23（正文）中把一个Z切割量子比特孔洞穿绕X切割量子比特的过程。我们要证明，两种量子比特之间的编织等价于逻辑CNOT，其中Z切割为控制、X切割为目标。若反过来移动X切割孔洞穿绕Z切割量子比特，结论仍相同：CNOT控制仍为Z切割、目标仍为X切割。但两个Z切割之间或两个X切割之间的编织，需要第XIV D节讨论的其他逻辑电路。

**解读（阅读者补充）:** 控制/目标由缺陷类型决定，不由哪个孔洞在运动决定。这避免了把几何运动方向误当成CNOT逻辑方向。

<details><summary>原版段落与公式截图</summary>

![S0761 原文](assets/source_S0761_1.png)

</details>

<a id="S0762"></a>

**Source:** p.47 S0762 · [原页](original.pdf#page=47)

**Original:** As we discuss in the main text, it turns out we only need to show that the braid transforms a total of four of the sixteen two-qubit operator combinations correctly in order to prove a braid is a CNOT: XˆL ⊗ ˆIL, ˆIL ⊗ XˆL, ZˆL⊗ ˆIL and ˆIL⊗ZˆL. We consider each of these in turn, in addition to working out the transformation of XˆL ⊗ XˆL, providing an example of how two sequential braids are equivalent to an identity operation.

**中文:** 如正文所述，只需证明编织正确变换十六种双量子比特算符组合中的四种，就足以证明它是CNOT：X̂_L⊗Î_L、Î_L⊗X̂_L、Ẑ_L⊗Î_L、Î_L⊗Ẑ_L。我们逐一考察，另外也推导X̂_L⊗X̂_L的变换，用以说明连续两次编织等价于恒等操作。

**解读（阅读者补充）:** 四个单比特Pauli生成元张成两比特算符代数；共轭变换保持乘法关系，所以确认生成元便确定全部Pauli乘积的变换。

<details><summary>原版段落与公式截图</summary>

![S0762 原文](assets/source_S0762_1.png)

</details>

<a id="S0763"></a>

<a id="S0764"></a>

<a id="S0765"></a>

<a id="S0766"></a>

<a id="S0767"></a>

**Source:** p.47 S0763, S0764, S0765, S0766, S0767 · [原页](original.pdf#page=47)

**Original:** XˆL ⊗ ˆIL → XˆL ⊗ XˆL: We first consider the effect of the braid on the two-qubit operator XˆL ⊗ ˆIL = XˆL1 ˆIL2, as shown in Fig. 21. The XˆL1 bit-flip is directed at the first, Z-cut qubit, and ˆIL2 is directed at the second, X-cut qubit (the subscripts 1 and 2 indicate on which logical qubit the operator acts). In the first move for the braid, we have XˆL1 ˆIL2 → Xˆ 1 . . . Xˆ 8XˆL1 ˆIL2 = Xˆ′ L1 ˆIL2. (I1)

**中文:** X̂_L⊗Î_L→X̂_L⊗X̂_L：首先考察编织对双量子比特算符X̂_L⊗Î_L=X̂_L1Î_L2的作用（图21）。X̂_L1比特翻转作用于第一个、即Z切割量子比特，Î_L2作用于第二个、即X切割量子比特；下标1、2标明所作用的逻辑比特。编织的第一次移动中，X̂_L1Î_L2→(X̂₁⋯X̂₈X̂_L1)Î_L2=X̂_L1′Î_L2。（I1）

**解读（阅读者补充）:** 控制端X链随移动延长，开始把运动轨迹写入算符支撑。另一个逻辑比特此时先以恒等算符作为输入生成元。

<details><summary>原版段落与公式截图</summary>

![S0763 原文](assets/source_S0763_1.png)
![S0763 原文](assets/source_S0763_2.png)

</details>

<a id="S0768"></a>

**Source:** p.47 S0768 · [原页](original.pdf#page=47)

**Original:** Note we are mixing logical and physical qubit operators, but as the logical operators are constructed from products of physical qubit operators, this is formally acceptable.

**中文:** 注意，这里混用了逻辑与物理量子比特算符；但逻辑算符本来就由物理算符乘积构成，所以形式上完全合法。

**解读（阅读者补充）:** 下标L标识编码子空间中的作用，而不表示一种独立于底层物理比特的新算符实体。

<details><summary>原版段落与公式截图</summary>

![S0768 原文](assets/source_S0768_1.png)

</details>

<a id="S0769"></a>

<a id="S0770"></a>

<a id="S0771"></a>

<a id="S0772"></a>

**Source:** p.47 S0769, S0770, S0771, S0772 · [原页](original.pdf#page=47)

**Original:** In the second move, we have Xˆ′ L1 ˆIL2 → Xˆ 9 . . . Xˆ 12Xˆ′ L1 ˆIL2 = Xˆ′′ L1 ˆIL2. (I2)

**中文:** 第二次移动中，X̂_L1′Î_L2→(X̂₉⋯X̂₁₂X̂_L1′)Î_L2=X̂_L1″Î_L2。（I2）

**解读（阅读者补充）:** 两段移动合起来形成一条附加闭环；是否能用普通稳定子完全消去它，取决于环中有无另一量子比特孔洞。

<details><summary>原版段落与公式截图</summary>

![S0769 原文](assets/source_S0769_1.png)

</details>

<a id="S0773"></a>

<a id="S0774"></a>

<a id="S0775"></a>

<a id="S0776"></a>

**Source:** p.47 S0773, S0774, S0775, S0776 · [原页](original.pdf#page=47)

**Original:** As shown in Fig. 21e, the combination of the two moves of XˆL1 generates an operator Xˆ′′ L2 that comprises the original XˆL1 chain along with a closed loop of data qubit operators, with the loop enclosing the upper hole of the X-cut qubit 2, as well as a number of fully stabilized cells. We can re-write this as Xˆ′′ L1 ˆIL2 = Xˆ loopXˆ′′′ L1 ˆIL2 = Xˆ s1 . . . Xˆ s4XˆL2Xˆ s6 . . . Xˆ s9 Xˆ′′′ L1 → Xˆ′′′ L1XˆL2. (I3)

**中文:** 如图21e，X̂_L1的两次移动生成一个变换后的算符：它包含原来的X̂_L1链以及一个数据比特算符闭环，该环包围X切割量子比特2的上方孔洞和若干完全稳定的单元。可重写为X̂_L1″Î_L2=X̂_loopX̂_L1‴Î_L2=(X̂_s1⋯X̂_s4X̂_L2X̂_s6⋯X̂_s9)X̂_L1‴→X̂_L1‴X̂_L2。（I3）

**解读（阅读者补充）:** 内部普通面可以用已知稳定子消去，但孔洞周围仍留下无法缩掉的X_L2环。这就是控制X传播到目标X的拓扑来源。原文首句把变换后算符下标写为L2，前后公式使用L1；译文按几何含义表述以避免延续该明显指标混用。

<details><summary>原版段落与公式截图</summary>

![S0773 原文](assets/source_S0773_1.png)

</details>

<a id="S0777"></a>

**Source:** p.47 S0777 · [原页](original.pdf#page=47)

**Original:** To obtain this result, we have deformed the closed loop Xˆ loop from the transformed Xˆ′ L1 through each of the enclosed Xˆ stabilizers Xˆ sj , including a loop of physical Xˆ bit-flips that wrap tightly around the upper hole of X-cut qubit 2, which is precisely an XˆL2 bit-flip. The Xˆ stabilizers resolve to measurement eigenvalues ±1, leaving the outer product of logical operators XˆL2Xˆ′′′ L1 = Xˆ′′′ L1XˆL2, as in the last line of Eq. (I3).

**中文:** 为得到此结果，我们把变换后X̂_L1′中的闭环X̂_loop穿过所包围的各个X稳定子X̂_sj进行变形；剩下的物理X比特翻转环紧紧包住X切割量子比特2的上方孔洞，恰好就是X̂_L2。各X稳定子化为测量本征值±1，留下逻辑算符的外积X̂_L2X̂_L1‴=X̂_L1‴X̂_L2，如式（I3）最后一行。

**解读（阅读者补充）:** 两个逻辑比特上的算符对易，因此次序可交换。箭头中省略的±1并未被物理抹去，而须由下一段的副产物指数记录。

<details><summary>原版段落与公式截图</summary>

![S0777 原文](assets/source_S0777_1.png)

</details>

<a id="S0778"></a>

**Source:** p.47 S0778 · [原页](original.pdf#page=47)

**Original:** There are a number of sign changes that can occur, depending on the stabilizer outcomes. We again use powers pX and pZ to capture these sign changes. The braid of the first logical qubit generates a sign change (−1)pX1 ≡ (Xe 1 . . . Xe 8 )(Xe 9 . . . Xe 12) = ±1, equal to the product of the stable single data qubit measurements in the two moves. This is the same sign change as for an empty-loop braid.

**中文:** 根据稳定子结果，可能出现若干符号变化。我们仍用p_X、p_Z记录。第一个逻辑比特的编织产生符号(−1)^{p_X1}≡(X₁ᵉ⋯X₈ᵉ)(X₉ᵉ⋯X₁₂ᵉ)=±1，等于两次移动中稳定的单数据比特测量读数的乘积。这与空环编织的符号变化相同。

**解读（阅读者补充）:** p_X1记录移动链本身的随机测量奇偶性；它与环内是否有另一缺陷造成的逻辑X_L2作用须分开理解。

<details><summary>原版段落与公式截图</summary>

![S0778 原文](assets/source_S0778_1.png)

</details>

<a id="S0779"></a>

<a id="S0780"></a>

<a id="S0781"></a>

**Source:** p.47 S0779, S0780, S0781 · [原页](original.pdf#page=47)

**Original:** The braid also generates sign changes on the second qubit, as in the braid we have transformed the identity operator on that qubit to an XˆL2 logical operator. The sign change is very similar to that for the first qubit, where we define a power pX2 given by (−1)pX2 ≡ X f s1 . . . Xf s4X f s6 . . . Xf s9 = ±1, the product of the Xˆ stabilizers involved in deforming the loop Xˆ loop surrounding the second qubit’s upper hole to the loop that is the XˆL2 operator.

**中文:** 编织也在第二个量子比特上产生符号变化，因为它把该比特上的恒等算符变成X̂_L2。其形式与第一个比特很相似，定义(−1)^{p_X2}≡X_s1ᶠ⋯X_s4ᶠX_s6ᶠ⋯X_s9ᶠ=±1，即把包围第二比特上方孔洞的X̂_loop变形成X̂_L2环时，所涉及X稳定子的乘积。

**解读（阅读者补充）:** 此处不包括孔洞本身的稳定子，因为该稳定子已被停测；正是不能把孔洞当成普通面消去，才留下逻辑作用。

<details><summary>原版段落与公式截图</summary>

![S0779 原文](assets/source_S0779_1.png)

</details>

<a id="S0782"></a>

**Source:** p.47 S0782 · [原页](original.pdf#page=47)

**Original:** To account for the sign changes from the two logical qubits, we modify the post-braid wavefunction |ψ ′′i with

**中文:** 为处理两个逻辑比特的符号变化，我们用副产物修改编织后波函数|ψ″⟩，

**解读（阅读者补充）:** 末句接下页；需要对两个比特分别记逻辑Z副产物，而不是只校正发生位移的控制比特。

<details><summary>原版段落与公式截图</summary>

![S0782 原文](assets/source_S0782_1.png)

</details>

<a id="P48"></a>
## 原PDF第48页


<a id="S0783"></a>

<a id="S0784"></a>

**Source:** p.48 S0783, S0784 · [原页](original.pdf#page=48)

**Original:** two byproduct operators ZˆpX1 L1 and ZˆpX2 L2 , such that we end up with ZˆpX1 L1 ZˆpX2 L2 |ψ ′′i. (I4) This is not yet the whole story, as we still need to determine the byproduct operators associated with any braidinduced sign changes of the ZˆL1 and ZˆL2 operators; see Eq. (I8) for the complete expression.

**中文:** （接上页）施加两个副产物(Ẑ_L1)^{p_X1}和(Ẑ_L2)^{p_X2}，得到(Ẑ_L1)^{p_X1}(Ẑ_L2)^{p_X2}|ψ″⟩。（I4）这还不是全部，因为还须确定Ẑ_L1与Ẑ_L2因编织变号而对应的副产物；完整表达式见式（I8）。

**解读（阅读者补充）:** 逻辑Z与对应逻辑X反对易，因此补偿X类符号。完整Pauli帧还要再加入由Z类符号决定的逻辑X副产物。

<details><summary>原版段落与公式截图</summary>

![S0783 原文](assets/source_S0783_1.png)

</details>

<a id="S0785"></a>

**Source:** p.48 S0785 · [原页](original.pdf#page=48)

**Original:** Ignoring any byproduct operators, the braid therefore generates the transformation XˆL ⊗ ˆIL → XˆL ⊗ XˆL. (I5)

**中文:** 忽略副产物，编织因此生成变换X̂_L⊗Î_L→X̂_L⊗X̂_L。（I5）

**解读（阅读者补充）:** 这与CNOT共轭控制端X算符的传播规律一致，是四个必要生成元关系中的第一个。

<details><summary>原版段落与公式截图</summary>

![S0785 原文](assets/source_S0785_1.png)

</details>

<a id="S0786"></a>

<a id="S0787"></a>

<a id="S0788"></a>

**Source:** p.48 S0786, S0787, S0788 · [原页](original.pdf#page=48)

**Original:** XˆL ⊗ XˆL → XˆL ⊗ ˆIL: Here we apply the braid transformation to the outer product of two XˆL operators on the two logical qubits. This is thus a braid transformation of the result of the braid we just discussed, XˆL ⊗ ˆIL → XˆL ⊗ XˆL. A braid is not a reversible process, as there are projective measurements involved during the moves, but as we will see, the braid transformation of XˆL ⊗ XˆL reverses the braid transformation of XˆL ⊗ ˆIL. The simple argument is the following: When we start with XˆL ⊗ XˆL, the braid process “wraps” the XˆL chain from the Z-cut qubit 1 around the loop representing XˆL for the X-cut qubit 2, just as with XˆL ⊗ ˆIL. We can again deform the loop in Z-cut qubit 1’s transformed XˆL through the enclosed Xˆ stabilizers, so that it wraps tightly around the X-cut qubit 2, giving us the equivalent of two XˆL bit-flips on the X-cut qubit 2; these however cancel out (Xˆ 2 L = ˆIL), leaving us with ˆIL as the resulting operation on qubit 2. Note there is no net modification of the Z-cut qubit 1 XˆL operator during this process, other than byproduct operations on the wavefunction. Hence we find XˆL ⊗ XˆL → XˆL ⊗ ˆIL under the braid transformation.

**中文:** X̂_L⊗X̂_L→X̂_L⊗Î_L：现在把编织施加到两个逻辑比特上X̂_L算符的外积。这等于把编织再次施加到刚才X̂_L⊗Î_L→X̂_L⊗X̂_L的结果上。编织本身并非可逆过程，因为移动中涉及投影测量；但如下可见，X̂_L⊗X̂_L的编织变换会撤销X̂_L⊗Î_L的编织变换。直观理由是：从X̂_L⊗X̂_L出发时，编织仍会像先前那样，把Z切割量子比特1的X̂_L链“绕”到X切割量子比特2的X̂_L环周围。把变换后链中的闭环穿过内部X稳定子，缩紧到X切割量子比特2周围，就等于对量子比特2施加两次X̂_L比特翻转；它们因X̂_L²=Î_L相消，留下Î_L。除波函数副产物外，Z切割量子比特1的X̂_L算符没有净变化。因此，编织下X̂_L⊗X̂_L→X̂_L⊗Î_L。

**解读（阅读者补充）:** 包含测量的物理流程可以不可逆，但在记录分支的编码逻辑子空间中实现可逆CNOT。两次相同CNOT为I，故这两个生成元变换互为逆向。

<details><summary>原版段落与公式截图</summary>

![S0786 原文](assets/source_S0786_1.png)

</details>

<a id="S0789"></a>

<a id="S0790"></a>

<a id="S0791"></a>

<a id="S0792"></a>

**Source:** p.48 S0789, S0790, S0791, S0792 · [原页](original.pdf#page=48)

**Original:** We write out the detailed process. For the first move, just as with XˆL1 ⊗ ˆIL2, we have XˆL1XˆL2 → Xˆ 1 . . . Xˆ 8XˆL1 XˆL2 = Xˆ′ L1XˆL2. (I6)

**中文:** 详细过程如下。第一次移动与X̂_L1⊗Î_L2情形相同：X̂_L1X̂_L2→(X̂₁⋯X̂₈X̂_L1)X̂_L2=X̂_L1′X̂_L2。（I6）

**解读（阅读者补充）:** 目标原已有一个X_L2，第一次移动只是延长控制链，不立刻消掉目标操作。

<details><summary>原版段落与公式截图</summary>

![S0789 原文](assets/source_S0789_1.png)

</details>

<a id="S0793"></a>

<a id="S0794"></a>

<a id="S0795"></a>

<a id="S0796"></a>

<a id="S0797"></a>

<a id="S0798"></a>

**Source:** p.48 S0793, S0794, S0795, S0796, S0797, S0798 · [原页](original.pdf#page=48)

**Original:** In the second move, we have Xˆ′ L1XˆL2 → Xˆ 9 . . . Xˆ 12Xˆ′ L1 XˆL2 → Xˆ s1 . . . Xˆ s4XˆL2Xˆ s6 . . . Xˆ s9 Xˆ′′ L1XˆL2 → Xˆ′′ L1Xˆ′′ L2XˆL2 → Xˆ′′ L1 ˆIL2, (I7) where we use the double primes on Xˆ′′ L2 to distinguish the second XˆL2 logical operator on qubit 2 from the original XˆL2. However the product of these XˆL2 operators is the identity, as in the last line of this equation.

**中文:** 第二次移动中，X̂_L1′X̂_L2→(X̂₉⋯X̂₁₂X̂_L1′)X̂_L2→(X̂_s1⋯X̂_s4X̂_L2X̂_s6⋯X̂_s9)X̂_L1″X̂_L2→X̂_L1″X̂_L2″X̂_L2→X̂_L1″Î_L2。（I7）这里给第二个X̂_L2加双撇，以区别于量子比特2上原有的X̂_L2；但二者乘积是恒等算符，如最后一行。

**解读（阅读者补充）:** 各稳定子符号仍隐含在副产物里；在忽略它们时，新增的目标X与原目标X平方成I。撇号主要标记几何代表元或来源，不能把它们视作不同的逻辑Pauli类型。

<details><summary>原版段落与公式截图</summary>

![S0793 原文](assets/source_S0793_1.png)

</details>

<a id="S0799"></a>

**Source:** p.48 S0799 · [原页](original.pdf#page=48)

**Original:** In general, performing the same braid operation twice is equivalent to an identity, other than the appearance of byproduct operators.

**中文:** 一般来说，连续实施两次相同编织，除出现副产物算符外，等价于恒等操作。

**解读（阅读者补充）:** 该陈述针对这里实现CNOT的同类编织流程和所跟踪的编码作用，并非声称任意拓扑编织都平方为恒等。

<details><summary>原版段落与公式截图</summary>

![S0799 原文](assets/source_S0799_1.png)

</details>

<a id="S0800"></a>

**Source:** p.48 S0800 · [原页](original.pdf#page=48)

**Original:** ˆIL ⊗ XˆL → ˆIL ⊗ XˆL: Consider now a braid involving ˆIL1 directed at the Z-cut qubit 1, and XˆL2 directed at the X-cut qubit 2; this is shown in Fig. 22a through d. The XˆL2 operator is a loop of Xˆ bit-flips on the data qubits surrounding the X-cut qubit’s upper hole. The braid has no effect on the identity ˆIL1, as the identity involves no operations, so dragging the upper qubit hole around a closed loop does not leave a trail of operators from the moving qubit that can interact with the X-cut qubit 2, and vice versa. Hence the braid leaves these two operators unchanged, as in Fig. 22d, and ˆIL ⊗XˆL → ˆIL ⊗ XˆL (other than byproduct operators not shown here). ˆIL ⊗ZˆL → ZˆL ⊗ZˆL: Consider now the braid involving ˆIL1 directed at the Z-cut qubit 1, and ZˆL2 directed at the X-cut qubit 2; this is shown in Fig. 23a. This is completely analogous to XˆL ⊗ ˆIL but with the roles of the Zand X-cut qubits exchanged. We deform the X-cut qubit

**中文:** Î_L⊗X̂_L→Î_L⊗X̂_L：考察对Z切割量子比特1作用Î_L1、对X切割量子比特2作用X̂_L2的编织（图22a—d）。X̂_L2是围住X切割量子比特上方孔洞的数据比特X翻转环。恒等算符不含任何操作，编织对Î_L1没有影响；移动上方孔洞绕闭环一周，不会从移动比特留下能与X切割量子比特2相互作用的算符轨迹，反之亦然。因此这两个算符不变，如图22d：Î_L⊗X̂_L→Î_L⊗X̂_L（略去副产物）。Î_L⊗Ẑ_L→Ẑ_L⊗Ẑ_L：再考察Z切割量子比特1上的Î_L1和X切割量子比特2上的Ẑ_L2（图23a）。这与X̂_L⊗Î_L完全类似，只是交换Z、X切割量子比特的角色。我们先变形X切割量子比特

**解读（阅读者补充）:** 这一源段同时开始两种生成元变换：目标X不传播，目标Z则传播到控制端。第二种的细节在后段续完。

<details><summary>原版段落与公式截图</summary>

![S0800 原文](assets/source_S0800_1.png)

</details>

<a id="S0801"></a>

<a id="S0802"></a>

**Source:** p.48 S0801, S0802 · [原页](original.pdf#page=48)

**Original:** 2 ZˆL2 operator so that it has the form shown in Fig. 23b. The qubit 1 hole is moved through this path until it returns to its original location, shown in Fig. 23c. We can then multiply the ZˆL2 operator by all the Zˆ stabilizers shown in the dashed boxes in Fig. 23d, Zˆ s1,Zˆ s2 . . .Zˆ s7, whose stable measurement outcomes are all known, using the identity ZˆL2 = ZˆL1Zˆ s1 . . .Zˆ s7Zˆ′ L2 , where ZˆL1 is the loop of Zˆ data qubit operators surrounding the lower qubit 1 hole, thus corresponding to ZˆL on that qubit, and Zˆ′ L2 is the original ZˆL2 chain, as shown in Fig. 23d. We have thus generated a ZˆL1 phase-flip operation on Z-cut qubit 1. Other than possible byproduct operators, the ZˆL2 operation on the X-cut qubit 2 is not modified by the braid. Hence we see that ˆIL ⊗ZˆL transforms to ZˆL ⊗ZˆL. Performing this braid a second time, i.e. starting now with ZˆL ⊗ ZˆL, will generate a second ZˆL1 operation on the Z-cut qubit 1, so this will transform back to the original pair of operators, i.e. to (ZˆL ·ZˆL)⊗ZˆL = ˆIL ⊗ZˆL, in a manner completely analogous to XˆL ⊗ XˆL → XˆL ⊗ ˆIL.

**中文:** 2的Ẑ_L2，使其呈图23b的形状。让量子比特1的孔洞穿过这条路径移动，直到回到原位（图23c）。随后用图23d虚线框内全部Z稳定子Ẑ_s1、Ẑ_s2、…、Ẑ_s7乘到Ẑ_L2上；其稳定读数均已知。所用恒等式是Ẑ_L2=Ẑ_L1Ẑ_s1⋯Ẑ_s7Ẑ_L2′，其中Ẑ_L1是围住量子比特1下方孔洞的数据Z算符环，正是该比特的逻辑Z；Ẑ_L2′是原来的Ẑ_L2链（图23d）。于是，在Z切割量子比特1上生成Ẑ_L1相位翻转。除可能的副产物外，X切割量子比特2的Ẑ_L2操作不变。因此Î_L⊗Ẑ_L变成Ẑ_L⊗Ẑ_L。再编织一次，也就是从Ẑ_L⊗Ẑ_L出发，会在量子比特1上再产生一次Ẑ_L1，使其变回(Ẑ_L·Ẑ_L)⊗Ẑ_L=Î_L⊗Ẑ_L；这与X̂_L⊗X̂_L→X̂_L⊗Î_L完全类似。

**解读（阅读者补充）:** 目标Z链被运动孔洞带出一个围住控制孔洞的Z环，这个不可收缩的环就是新增控制Z。共轭传播方向与X类相反，符合CNOT的Heisenberg规则。

<details><summary>原版段落与公式截图</summary>

![S0801 原文](assets/source_S0801_1.png)

</details>

<a id="S0803"></a>

**Source:** p.48 S0803 · [原页](original.pdf#page=48)

**Original:** ZˆL ⊗ ˆIL → ZˆL ⊗ ˆIL: Finally, consider the braid transformation involving a ZˆL1 operation on the Z-cut qubit 1, and ˆIL2 directed at the X-cut qubit 2. This situation is completely analogous to ˆIL ⊗ XˆL: ZˆL1 is a loop of Zˆ phase-flips of the data qubits surrounding the Z-cut hole, and during the braid the wavefunction acquires byproduct operators. The loop however does not enclose the X-cut qubit 2 in a way that interacts with that qubit, so the braid does nothing to X-cut qubit 2. Hence we see that other than byproduct operators, ZˆL ⊗ ˆIL transforms to ZˆL ⊗ ˆIL.

**中文:** Ẑ_L⊗Î_L→Ẑ_L⊗Î_L：最后考察Z切割量子比特1上的Ẑ_L1与X切割量子比特2上的Î_L2。该情形与Î_L⊗X̂_L完全类似：Ẑ_L1是围住Z切割孔洞的数据Z相位翻转环；编织期间波函数会获得副产物，但这个环并不以能与量子比特2相互作用的方式包围它，所以编织对量子比特2没有作用。因此，除副产物外，Ẑ_L⊗Î_L仍变成Ẑ_L⊗Î_L。

**解读（阅读者补充）:** 控制Z不传播，至此四个生成元全与CNOT一致。结合算符代数的完备性，证明不仅适用于计算基态，也适用于任意叠加与纠缠输入。

<details><summary>原版段落与公式截图</summary>

![S0803 原文](assets/source_S0803_1.png)

</details>

<a id="S0804"></a>

**Source:** p.48 S0804 · [原页](original.pdf#page=48)

**Original:** Byproduct operators for two-qubit transformations

**中文:** 双量子比特变换的副产物算符

**解读（阅读者补充）:** 将两类生成元的符号统一成每个逻辑比特各一个X和Z帧位。

<a id="S0805"></a>

**Source:** p.48 S0805 · [原页](original.pdf#page=48)

**Original:** When discussing the XˆL ⊗ ˆIL → XˆL ⊗ XˆL transformation, we gave expressions for the powers pX1 and pX2 that determine whether there is a sign change associated with the final XˆL1XˆL2 operators that must be corrected with phase-flips ZˆL1 and ZˆL2. Braid transformations that result in ZˆL1 or ZˆL2 operators must similarly be corrected

**中文:** 讨论X̂_L⊗Î_L→X̂_L⊗X̂_L时，我们已给出p_X1、p_X2的表达式；它们决定末端X̂_L1X̂_L2是否变号，从而是否需要Ẑ_L1、Ẑ_L2相位翻转。得到Ẑ_L1或Ẑ_L2的编织变换，同样必须修正

**解读（阅读者补充）:** 最终逻辑门可以正确，但若忽略某一测量分支的符号，后续计算仍会出错。此处开始补全Z类符号，接下页。

<details><summary>原版段落与公式截图</summary>

![S0805 原文](assets/source_S0805_1.png)

</details>

<a id="P49"></a>
## 原PDF第49页


<a id="S0806"></a>

<a id="S0807"></a>

**Source:** p.49 S0806, S0807 · [原页](original.pdf#page=49)

**Original:** for any unwanted sign changes in these operators, as determined in the usual way by the outcomes of the various stabilizer and single data qubit measurements involved in the braid transformation: If there is (is not) a sign change due to the braid transformation of the ZˆL1 operator, the power pZ1 = 1(0), while if there is (is not) a sign change due to the transformation of the ZˆL2 operator, the power pZ2 = 1(0). In either case, the transformed state wavefunction is modified by the byproduct operators Xˆ pZ1 L1 and Xˆ pZ2 L2 to indicate these sign changes.

**中文:** （接上页）这些算符中任何不需要的符号变化。仍按通常方法，由编织涉及的稳定子和单数据比特测量结果确定：若Ẑ_L1经编织变号（不变号），则p_Z1=1（0）；若Ẑ_L2变号（不变号），则p_Z2=1（0）。相应地，以副产物(X̂_L1)^{p_Z1}、(X̂_L2)^{p_Z2}修改变换后波函数，表示这些符号变化。

**解读（阅读者补充）:** Z类符号用X副产物补偿；每个比特的两个帧位足以记录任意Pauli误差，但不代表所有逻辑门都无需更新这些帧位。

<details><summary>原版段落与公式截图</summary>

![S0806 原文](assets/source_S0806_1.png)

</details>

<a id="S0808"></a>

**Source:** p.49 S0808 · [原页](original.pdf#page=49)

**Original:** Combined with the byproduct operators ZˆL1 and ZˆL2, the final wavefunction |ψ ′′i following a braid is given by (ZˆL1) pX1 (XˆL1) pZ1 (ZˆL2) pX2 (XˆL2) pZ2 |ψ ′′i. (I8)

**中文:** 再与Ẑ_L1、Ẑ_L2副产物合并，编织后最终波函数为(Ẑ_L1)^{p_X1}(X̂_L1)^{p_Z1}(Ẑ_L2)^{p_X2}(X̂_L2)^{p_Z2}|ψ″⟩。（I8）

**解读（阅读者补充）:** 这是理想CNOT结果外附的两比特Pauli帧。每个指数都由已知经典测量记录决定，可通过后续测量解释处理。

<details><summary>原版段落与公式截图</summary>

![S0808 原文](assets/source_S0808_1.png)

</details>

<a id="S0809"></a>

**Source:** p.49 S0809 · [原页](original.pdf#page=49)

**Original:** Appendix J: Logical Hadamard process

**中文:** 附录J：逻辑Hadamard过程

**解读（阅读者补充）:** 先隔离逻辑比特为平面码片，做横向物理H，再重新对齐晶格并恢复双孔编码。

<a id="S0810"></a>

<a id="S0811"></a>

<a id="S0812"></a>

<a id="S0813"></a>

**Source:** p.49 S0810, S0811, S0812, S0813 · [原页](original.pdf#page=49)

**Original:** The process for performing a logical Hadamard on a single logical qubit is detailed in Figs. 26, 27 and 28. The detailed sequence is as follows: 1. We turn off a ring of Xˆ stabilizers surrounding both Z-cut holes of the logical qubit to be Hadamardtransformed, and also reduce the Zˆ stabilizers on either side of the ring from four- to three- and twoterminal measurements, effectively isolating the target qubit in a patch of the 2D array. The unstabilized data qubits in the gap between the two Z boundaries are measured along Zˆ, maintaining the surface code error tracking. This is shown in Fig. 27a. By comparing this figure to Fig. 26, it is apparent that the ring boundary comes very close to the logical qubits outside the ring, and it may seem that the proximity of these logical qubits reduces the array distance d to a small value; however, the internal Z boundary of the moat does not allow short undetectable error chains to reach the internal X boundaries of the Z-cut logical qubits outside the ring, so actually the distance d = 7 is preserved. If any qubits exterior to the ring were X-cut qubits, however, these would have to be kept a distance d from the ring. The same applies to the Z-cut qubit inside the ring; it is also protected by the internal Z boundary of the ring. 2. We deform the ZˆL loop by multiplying it by all the Zˆs L stabilizers shown outline in Fig. 27b; this leaves us with the ZˆL chain of operators going from the left to the right boundary of the isolated 2D patch, shown as the horizontal solid line in Fig. 27b. 3. We turn off, or reduce in terminal number, all the Xˆ and Zˆ stabilizers inside the ring, creating a “moat”, leaving those within the dashed box in Fig. 27c; this leaves us with the smaller 2D patch shown in Fig. 27d, eliminating both qubit holes, with ZˆL still crossing from left to right, and XˆL now crossing from top to bottom. Note this 2D patch is now just a larger (d = 7) version of the d = 5 array qubit we discussed earlier (Fig. 3); the two X boundaries on top and bottom, and Z boundaries on left and right, make this a logical qubit with two degrees of freedom. The data qubits just beyond the two internal X boundaries of the moat are measured in Xˆ to preserve error tracking with the adjacent three-terminal Xˆ stabilizers still active on the inside boundary of the moat.

**中文:** 图26、27、28详细展示对单逻辑量子比特执行Hadamard的过程，步骤如下。1．关闭环绕待变换逻辑比特两个Z切割孔洞的一圈X稳定子，并把环两侧Z稳定子从四端减为三端或两端测量，等效地把目标比特隔离在二维阵列的一块码片内。对两个Z边界间隙内未被稳定的数据比特沿Ẑ测量，维持错误跟踪（图27a）。与图26比较可见，环边界非常接近环外逻辑比特，似乎会把阵列码距d降得很小；但护城河的内部Z边界不允许短而不可检测的错误链到达环外Z切割量子比特的内部X边界，因此实际上仍保持d=7。若环外存在X切割量子比特，则必须与环保持距离d。环内Z切割比特同样受内部Z边界保护。2．用图27b轮廓标出的全部Z稳定子乘到Ẑ_L环上，将其变形成横贯独立码片左右边界的Ẑ_L链（水平实线）。3．关闭或减少环内相应X、Z稳定子的端数，形成“护城河”，仅留下图27c虚线框内的码片；得到图27d较小的二维码片，两个孔洞被消除，Ẑ_L仍从左到右，X̂_L则从上到下。该码片就是此前图3中d=5阵列比特的较大版本（d=7）；上下两个X边界、左右两个Z边界构成具有两个自由度的逻辑量子比特。对护城河两个内部X边界外侧的数据比特沿X̂测量，与仍在内边界工作的相邻三端X稳定子一起保持错误跟踪。

**解读（阅读者补充）:** 相同类型边界间才可能形成相应的不可检测短链，所以不能仅凭欧氏距离接近判断码距降低。这里所谓“两个自由度”按原文保留；一个逻辑比特的编码空间维数为2，不是编码两个逻辑比特。

<details><summary>原版段落与公式截图</summary>

![S0810 原文](assets/source_S0810_1.png)
![S0810 原文](assets/source_S0810_2.png)

</details>

<a id="S0814"></a>

<a id="S0815"></a>

**Source:** p.49 S0814, S0815 · [原页](original.pdf#page=49)

**Original:** 4. We perform the key to this process, executing physical Hadamards on all the data qubits in the patch. As this changes the eigenbases from Zˆ to Xˆ and vice versa, we change the identity of the measure qubits from Xˆ to Zˆ stabilization and vice versa, as shown in Fig. 27e. Also, the XˆL and ZˆL logical operators swap their identities. This step, and the two that follow, are done in between two cycles of the surface code (so the measure-X and measure-Z qubits do not perform any stabilization on the isolated patch during these three steps). 5. The Xˆ and Zˆ stabilizers in the patch are now misaligned with those in the larger 2D array. To correct this, we perform a data qubit-measure qubit swap, between each patch data qubit and the measure qubit directly above it.

**中文:** 4．执行整个过程的关键操作：对码片内所有数据比特施加物理Hadamard。它把Z本征基换成X本征基，反之亦然，因此把X测量与Z测量量子比特的稳定职责互换（图27e），逻辑X̂_L和Ẑ_L也交换身份。本步及以下两步都在两个表面码周期之间完成；这三步中，孤立码片内测量比特不做稳定测量。5．码片内X、Z稳定子现在与外部大阵列错位。为修正，对每个码片数据比特与其正上方测量比特实施SWAP。

**解读（阅读者补充）:** 横向H自动实现逻辑X↔Z，但也交换了棋盘稳定子类型。后续两轮SWAP调整承载态的位置，使恢复的测量布局与外部阵列兼容。

<details><summary>原版段落与公式截图</summary>

![S0814 原文](assets/source_S0814_1.png)

</details>

<a id="S0816"></a>

<a id="S0817"></a>

**Source:** p.49 S0816, S0817 · [原页](original.pdf#page=49)

**Original:** 6. We perform a second swap, between each measure qubit and the patch data qubit to its left, as shown in Fig. 27f. The data qubits now hold the Hadamard-transformed logical state of the patch. The surface code cycle is re-started, with the measure qubits continuing to measure in X and Z as before the physical Hadamard, in alignment with the larger 2D array; the two swaps ensure that the Hadamard-transformed state in the 2D patch is consistent with this stabilization. 7. Most of the Xˆ and Zˆ stabilizers isolating the 2D patch from the 2D array are turned back on, reducing the width of the moat to a ring one data qubit wide, separating the patch from the 2D array, as we had in Fig. 27a. This is done in a way that creates two logical qubit holes in the patch as shown in Fig. 28g, with the two qubit holes positioned so that the XˆL operator chain terminates on the internal X boundaries of the two qubit holes. 8. The ZˆL chain is deformed so it wraps tightly around the right qubit Z-cut hole, as shown in Fig. 28g. This is done by multiplying ZˆL by all the outlined Zˆ stabilizers. 9. The left and right qubit holes are moved in the usual way around the patch, as shown in Fig. 28h partway through the move transformation, and in Fig. 28i, after the open cells have been re-stabilized, closing the move cut. The holes move must be split

**中文:** 6．再把每个测量比特与其左边的码片数据比特交换，如图27f。此时数据比特承载已做Hadamard的逻辑态。重新启动表面码周期，测量比特仍按物理H之前的X、Z职责测量，与外部阵列对齐；两次SWAP确保码片内变换后的态与这种稳定过程相容。7．重新打开隔离码片的大部分X、Z稳定子，把护城河缩成一圈仅一数据比特宽的环，重新成为图27a的隔离形式。同时在码片内创建两个逻辑孔洞（图28g），使X̂_L链的端点落在这两个孔洞的内部X边界上。8．将Ẑ_L链乘以所有轮廓标出的Z稳定子，使其紧绕右侧Z切割孔洞（图28g）。9．按常规方法让左右两个孔洞在码片内移动；图28h展示中间过程，图28i展示重新稳定开放单元、关闭移动切口后的结果。孔洞移动必须拆成

**解读（阅读者补充）:** 两次交换共同实现位置重排，而最终硬件测量类型保持原来的棋盘模式。重新开孔和变形逻辑环把平面码片的逻辑信息重新映回双孔编码。末句接下页。

<details><summary>原版段落与公式截图</summary>

![S0816 原文](assets/source_S0816_1.png)

</details>

<a id="P50"></a>
## 原PDF第50页


<a id="S0818"></a>

**Source:** p.50 S0818 · [原页](original.pdf#page=50)

**Original:** into two steps to avoid reducing the distance d of logical qubit. We wait d surface code cycles to establish all stabilizer values in time.

**中文:** （接上页）两个步骤，以免降低逻辑量子比特的码距d。等待d个表面码周期，在时间方向建立所有稳定子的值。

**解读（阅读者补充）:** 分段移动避免孔洞暂时接近造成短逻辑链；等待则防止仅靠一次有噪测量就误认新稳定子本征值。

<details><summary>原版段落与公式截图</summary>

![S0818 原文](assets/source_S0818_1.png)

</details>

<a id="S0819"></a>

**Source:** p.50 S0819 · [原页](original.pdf#page=50)

**Original:** 10. Each of the two Z-cut holes is moved one cell to return each to its original start point, as shown in Fig. 28j.

**中文:** 10．将两个Z切割孔洞各移动一格，使其各自回到原始位置，如图28j。

**解读（阅读者补充）:** 此步骤恢复原几何布局，便于把Hadamard后的逻辑比特继续接回既有计算与布线。

<details><summary>原版段落与公式截图</summary>

![S0819 原文](assets/source_S0819_1.png)

</details>

<a id="S0820"></a>

<a id="S0821"></a>

**Source:** p.50 S0820, S0821 · [原页](original.pdf#page=50)

**Original:** 11. The stabilizers isolating the patch from the 2D array are all turned back on, reunifying the patch with the array and completing the Hadamard transformation, after waiting d surface code cycles to establish the stabilizer values in time.

**中文:** 11．重新打开隔离码片与二维阵列的全部稳定子，使码片与阵列重新合并。等待d个表面码周期，在时间上建立稳定子值后，Hadamard变换完成。

**解读（阅读者补充）:** 全流程除全体物理H外，还包括隔离、交换和孔洞移动，其容错时间开销不能仅按一次H脉冲计算。

<details><summary>原版段落与公式截图</summary>

![S0820 原文](assets/source_S0820_1.png)

</details>

<a id="S0822"></a>

**Source:** p.50 S0822 · [原页](original.pdf#page=50)

**Original:** Appendix K: Short qubits

**中文:** 附录K：短量子比特

**解读（阅读者补充）:** 详细说明如何在只隔一个数据比特的双孔编码中注入Y或A资源态。

<a id="S0823"></a>

**Source:** p.50 S0823 · [原页](original.pdf#page=50)

**Original:** Here we outline how to create and inject a state into a short X-cut qubit (the process for a short Z-cut qubit is completely analogous, simply exchanging the roles of X and Z). Figure 31 is in the main text. 1. We start with a completely stabilized section of the 2D array, as in Fig. 31(a). 2. We turn off the two Xˆ stabilizers Xˆ 1Xˆ 2Xˆ 3Xˆ 5 and Xˆ 5Xˆ 7Xˆ 8Xˆ 9, creating a pair of X-cut holes. These holes are separated by just one data qubit, qubit 5; this is the “short qubit”. During the same surface code cycle, we perform measurements of the two Zˆ stabilizers Zˆ s1 = Zˆ 2Zˆ 4Zˆ 5Zˆ 7 and Zˆ s2 = Zˆ 3Zˆ 5Zˆ 6Zˆ 7, and at the same time measure data qubit 5 along Xˆ, yielding the eigenvalue X5. Note that Xˆ 5 anti-commutes with the two Zˆ stabilizers Zˆ s1 and Zˆ s2, so these three measurements cannot result in a simultaneous eigenstate of all three stabilizers. However, the operator formed by the product Zˆ s1Zˆ s2 = Zˆ 2Zˆ 3Zˆ 4Zˆ 6Zˆ 7Zˆ 8 commutes with Zˆ s1, Zˆ s2 and with Xˆ 5, so the simultaneous measurements will select states that are eigenstates of Zˆ s1Zˆ s2 and Xˆ 5. The measurement outcome Zs1Zs2 will be equal to the product of Zs1 and Zs2 from the previous surface code cycle, with X5 = ±1. 3. We have now created a short qubit that we can manipulate. We prepare the qubit, presently in a known eigenstate of Xˆ 5, by applying the appropriate rotation about the Z axis, using RˆZ(θ) (see Eq. 52)) to put the qubit in |gLi + e iθ|eLi; the specific rotation will depend on whether the logical

**中文:** 这里概述如何创建短X切割量子比特并注入状态；短Z切割情形完全类似，只需交换X与Z的角色。图31见正文。1．从二维阵列完全稳定的一块区域开始（图31a）。2．关闭X̂₁X̂₂X̂₃X̂₅和X̂₅X̂₇X̂₈X̂₉两个X稳定子，创建一对X切割孔洞，两孔仅隔第5号数据比特，即“短量子比特”。在同一个表面码周期内，测量Ẑ_s1=Ẑ₂Ẑ₄Ẑ₅Ẑ₇和Ẑ_s2=Ẑ₃Ẑ₅Ẑ₆Ẑ₇两个Z稳定子，同时沿X̂测量数据比特5，得到本征值X₅。X̂₅与Ẑ_s1、Ẑ_s2均反对易，所以三个测量不能使状态同时成为三个算符的本征态。但乘积算符Ẑ_s1Ẑ_s2=Ẑ₂Ẑ₃Ẑ₄Ẑ₆Ẑ₇Ẑ₈与Ẑ_s1、Ẑ_s2及X̂₅都对易，因此同时测量会选择Ẑ_s1Ẑ_s2和X̂₅的共同本征态。测量结果Z_s1Z_s2等于上一表面码周期Z_s1和Z_s2读数的乘积，而X₅=±1。3．现在创建了可操控的短量子比特。它当前处于已知X̂₅本征态；对它施加适当Z轴旋转R̂_Z(θ)（见式52），制成|g_L⟩+e^{iθ}|e_L⟩；具体旋转取决于逻辑

**解读（阅读者补充）:** 单体X与两个相邻Z检查分别不对易，但与二者乘积对易，故可保留联合奇偶性信息。原文此处指标有疑点：印出的两个Z稳定子都含7，二者相乘应消掉7而不出现8；后印六体乘积却含7和8。按图31几何，第二个稳定子末项很可能应为8，译文忠实保留。末句接同页后段。

<details><summary>原版段落与公式截图</summary>

![S0823 原文](assets/source_S0823_1.png)

</details>

<a id="S0824"></a>

<a id="S0825"></a>

**Source:** p.50 S0824, S0825 · [原页](original.pdf#page=50)

**Original:** qubit was initialized in |+Li (X5 = +1) or |−Li (X5 = −1). If we are interested in injecting the |YLi state, the angle θ = π/2, while for the |ALi state we would use θ = π/4. 4. The surface code stabilization sequence is now restarted, with the two Xˆ stabilizers left idle. The two holes of the qubit can now be separated and enlarged to better protect against errors. The state in the qubit can now be purified in a distillation process, prior to its use in an SˆL or TˆL gate.

**中文:** 量子比特起初是|+_L⟩（X₅=+1）还是|−_L⟩（X₅=−1）。如果要注入|Y_L⟩，角度θ=π/2；要注入|A_L⟩，则取θ=π/4。4．重新启动表面码稳定序列，但两个X稳定子继续闲置。此后可拉开两孔间距并扩大孔洞，以更好地保护状态。量子比特内的态随后可先经蒸馏纯化，再用于Ŝ_L或T̂_L门。

**解读（阅读者补充）:** 初始±分支必须通过已知相位偏移补偿，使输出指向同一个目标资源态。扩大码距保护之后的操作，但不能消除注入时已发生的未知错误，故仍需要蒸馏。

<details><summary>原版段落与公式截图</summary>

![S0824 原文](assets/source_S0824_1.png)
![S0824 原文](assets/source_S0824_2.png)

</details>

<a id="S0826"></a>

**Source:** p.50 S0826 · [原页](original.pdf#page=50)

**Original:** Appendix L: SˆL and TˆL distillation sub-circuits

**中文:** 附录L：Ŝ_L与T̂_L蒸馏子电路

**解读（阅读者补充）:** 分析资源态错误怎样表现为末端X测量符号错误，从而被蒸馏编码检查发现。

<a id="S0827"></a>

**Source:** p.50 S0827 · [原页](original.pdf#page=50)

**Original:** In this Appendix, we look explicitly at some of the operations used in the |YLi and |ALi distillation circuits, focussing on the terminal SˆL and Tˆ† L gates respectively, followed the measurement MX, i.e. the last two steps for each ancilla qubit’s distillation in Figs. 32 and 33. The SˆL gate as shown in Fig. 29 is deterministic, but to provide a parallel discussion to the analysis of the |ALi distillation, we instead use the circuit in Fig. 30, replacing the |ALi ancilla state in that circuit with |YLi. Using |YLi, this circuit will execute SˆL, although only about half the time, as using this non-deterministic circuit the output states need to be corrected the other half of the time, just as for the TˆL gate.

**中文:** 本附录明确分析|Y_L⟩和|A_L⟩蒸馏电路中的若干操作，重点是分别位于末端的Ŝ_L、T̂_L†门及其后的M_X测量，也就是图32、33中每个辅助量子比特蒸馏的最后两步。图29的Ŝ_L门是确定性的；为了与|A_L⟩蒸馏作平行分析，我们改用图30电路，并把其中|A_L⟩辅助态换为|Y_L⟩。这时电路执行Ŝ_L，但仅约一半情况直接成功；其余一半输出需像T̂_L门一样进行修正。

**解读（阅读者补充）:** 这里为了统一代数分析而选概率式S注入，并不是把正文原本确定性的S电路改成概率门。后续末端测量允许许多Pauli副产物只表现为可修正的读数符号。

<details><summary>原版段落与公式截图</summary>

![S0827 原文](assets/source_S0827_1.png)

</details>

<a id="S0828"></a>

**Source:** p.50 S0828 · [原页](original.pdf#page=50)

**Original:** Figure 35 shows the corresponding sub-circuits, along with equivalent circuits that include the conditional measurements. As all states and operations will be logical in this appendix, we will drop the L subscript for compactness.

**中文:** 图35给出相应子电路，以及把条件测量展开后的等价电路。本附录所有态与操作均为逻辑层，为使记号简洁，下文省略L下标。

**解读（阅读者补充）:** 省略L不意味着改在物理单比特上操作；所讨论的CNOT、S、T和测量仍属于已编码的容错电路。

<details><summary>原版段落与公式截图</summary>

![S0828 原文](assets/source_S0828_1.png)

</details>

<a id="S0829"></a>

<a id="S0830"></a>

<a id="S0831"></a>

**Source:** p.50 S0829, S0830, S0831 · [原页](original.pdf#page=50)

**Original:** We first consider Fig. 35a, which implements the Sˆ gate. For the state going into the M′ X measurement, the CNOT followed by the M′ Z measurement gives |ψ ′ i = Sˆ|ψi for M′ Z = +1, and |ψ ′ i = XˆZˆSˆ|ψi for M′ Z = −1. The result of the subsequent M′ X measurement is then given by M′ X = MX[Sˆ|ψi] (for M′ Z = +1), and M′ X = MX[XˆZˆSˆ|ψi] (for M′ Z = −1) = MX[ZˆSˆ|ψi] = −MX[Sˆ|ψi], (L1)

**中文:** 先看实现Ŝ门的图35a。对进入M_X′测量的态，CNOT接M_Z′测量产生：M_Z′=+1时，|ψ′⟩=Ŝ|ψ⟩；M_Z′=−1时，|ψ′⟩=X̂ẐŜ|ψ⟩。因此随后M_X′的结果为：M_Z′=+1时，M_X′=M_X[Ŝ|ψ⟩]；M_Z′=−1时，M_X′=M_X[X̂ẐŜ|ψ⟩]=M_X[ẐŜ|ψ⟩]=−M_X[Ŝ|ψ⟩]。（L1）

**解读（阅读者补充）:** X副产物与X测量对易，不影响读出；Z副产物与X反对易，使结果反号。因而门注入分支的随机性可以完全由两个经典测量结果的乘积吸收。

<details><summary>原版段落与公式截图</summary>

![S0829 原文](assets/source_S0829_1.png)

</details>

<a id="S0837"></a>
<a id="C040"></a>

**Source:** p.50 S0837 · [原页](original.pdf#page=50)

<a id="F035"></a>

![F035](assets/F035.png)

**Placed near:** S0829; source p.50

**Original:** FIG. 35. (Color online) (a) Left panel shows original portion of the |Yˆ i distillation circuit, involving the Sˆ gate followed by measurement MX, whereas right panel shows the expanded Sˆ circuit displaying the logical CNOT and measurements M′ Z and M′ X. (b) Same as (a) but for a portion of the |Ai distillation circuit, involving the Tˆ† gate. A conditional Sˆ gate is applied to the upper qubit if M′ Z = +1.

**中文:** 图35．（在线版为彩色）(a) 左图是|Y⟩蒸馏电路的原始片段，即Ŝ门之后接M_X测量；右图展开Ŝ电路，显示逻辑CNOT与M_Z′、M_X′测量。(b) 与(a)相同，但对应|A⟩蒸馏电路中含T̂†门的片段。当M_Z′=+1时，对上方量子比特施加条件Ŝ门。

**解读（阅读者补充）:** 左图的有效M_X不是右图某个读数的简单重命名，而须按式L2或L4合并两个读数。条件S位于保留下来的上方线。

<details><summary>原版段落与公式截图</summary>

![S0837 原文](assets/source_S0837_1.png)

</details>

<a id="S0832"></a>

<a id="S0833"></a>

<a id="S0834"></a>

<a id="S0835"></a>

<a id="S0836"></a>

**Source:** p.50 S0832, S0833, S0834, S0835, S0836 · [原页](original.pdf#page=50)

**Original:** ’ S (a) MX MX ’ MZ ’ Y

**中文:** 图35内部标签：S、M_X、M_X′、M_Z′、|Y⟩及撇号标记；这些标记由原图完整保留。

**解读（阅读者补充）:** 这些自动提取片段属于图35a的电路标注，不是独立正文段。原图包含两种资源态注入及末端测量的对应关系。

图表说明 F035 已放在首次实质讨论处：[跳到图表](#F035)。

<a id="P51"></a>
## 原PDF第51页


<a id="S0838"></a>
<a id="C041"></a>

**Source:** p.51 S0838 · [原页](original.pdf#page=51)

<a id="T006"></a>

![T006](assets/T006.png)

**Placed near:** S0838; source p.51

**Original:** TABLE VI. Table of measurement outcomes for the Sˆ operation and M′ Z and M′ X measurement. For compactness, the state |ψi has been dropped from inside the M′ X measurement brackets. The second row shows the angle θ for the input state |gi+ exp(iθ)|ei after application of Zˆ, Xˆ, or Yˆ errors to the state |Y i.

**中文:** 表VI．Ŝ操作及M_Z′、M_X′测量的结果表。为简洁，M_X′测量方括号内省略了|ψ⟩。第二行列出|Y⟩态在发生Ẑ、X̂或Ŷ错误后，输入态|g⟩+exp(iθ)|e⟩所对应的角度θ。

**解读（阅读者补充）:** 按列比较无错和三种Pauli错误，再按M_Z′分支读M_X′。X、Z错误都把Y态变为共轭态；Y错误只贡献全局相位。表格各项由原图保留。

<details><summary>原版段落与公式截图</summary>

![S0838 原文](assets/source_S0838_1.png)

</details>

<a id="S0839"></a>

**Source:** p.51 S0839 · [原页](original.pdf#page=51)

**Original:** using MX[Xˆ|ψi] = MX[|ψi] and MX[Zˆ|ψi] = −MX[|ψi]. Hence when the circuit fails to generate Sˆ and instead generates XˆZˆSˆ, the final measurement acquires a minus sign. This result is summarized in the |Y i column of Table VI. From these equations, it is easy to see that the net result for the desired MX measurement is equal to the product of the two sub-measurements MX[Sˆ|ψi] = M′ XM′ Z . (L2)

**中文:** 由于M_X[X̂|ψ⟩]=M_X[|ψ⟩]，M_X[Ẑ|ψ⟩]=−M_X[|ψ⟩]，当电路没有生成Ŝ、而生成X̂ẐŜ时，最终测量便多一个负号。表VI的|Y⟩列汇总了此结果。从上述等式容易看出，所需M_X的净结果等于两个子测量读数的乘积：M_X[Ŝ|ψ⟩]=M_X′M_Z′。（L2）

**解读（阅读者补充）:** 两个±1相乘就完成经典分支修正，无需再对即将被测量的量子态实施实际Pauli门。此等式指经正确分支解释后的测量结果。

<details><summary>原版段落与公式截图</summary>

![S0839 原文](assets/source_S0839_1.png)

</details>

<a id="S0840"></a>

**Source:** p.51 S0840 · [原页](original.pdf#page=51)

**Original:** As the goal of distillation is to reduce errors in |Y i, we next consider the effect of errors on the input |Y i ancilla state, and how these affect the output measurement. These errors can be modeled as probabilistic applications of Xˆ, Yˆ , or Zˆ to the |Y i state, which give Zˆ|Y i = |Y ⋆ i = |gi − i|ei, Xˆ|Y i = i|Y ⋆ i and Yˆ |Y i = −i|Y i, where ±i represents an overall phase factor that can be dropped. With a general input state given by |gi + exp(iθ)|ei, the |Y i (|Y ⋆ i) state corresponds to θ = π/2 (θ = −π/2). When we have the erroneous input |Y ⋆ i state, i.e. θ = −π/2, the M′ Z = +1 measurement outcome feeds the state Sˆ† |ψi = ZˆSˆ|ψi to the measurement M′ X, while M′ Z = −1 feeds the state XˆSˆ|ψi to the measurement. Table VI lists the M′ X measurement results for both M′ Z outcomes and all error types, and shows that the measurement result MX is reversed in sign for Zˆ and Xˆ errors, signalling the error in the distillation process. Although Yˆ errors are undetectable (the overall phase factor cannot be measured), the distillation is not affected since this error produces no significant change to the input state Yˆ |Y i = −i|Y i. All errors are thus described by Xˆ or Zˆ operations and are successfully and directly detected by the circuit.

**中文:** 蒸馏的目标是减少|Y⟩中的错误，因此接下来考察输入|Y⟩辅助态出错对输出测量的影响。错误可以模拟为以一定概率对|Y⟩施加X̂、Ŷ、Ẑ：Ẑ|Y⟩=|Y*⟩=|g⟩−i|e⟩，X̂|Y⟩=i|Y*⟩，Ŷ|Y⟩=−i|Y⟩；±i仅为整体相位，可以略去。一般输入态写为|g⟩+exp(iθ)|e⟩，|Y⟩对应θ=π/2，|Y*⟩对应θ=−π/2。若错误输入为|Y*⟩，则M_Z′=+1时送入M_X′的是Ŝ†|ψ⟩=ẐŜ|ψ⟩；M_Z′=−1时，送入的是X̂Ŝ|ψ⟩。表VI列出两个M_Z′分支及全部错误类型的M_X′结果，显示Z、X错误都会使有效M_X变号，从而在蒸馏中示警。虽然Y错误不可检测，因为整体相位不可观测，但它不影响蒸馏：Ŷ|Y⟩=−i|Y⟩未产生有意义的态变化。因此，所有有影响的错误都可由X或Z操作描述，并被电路成功、直接地检测。

**解读（阅读者补充）:** 输入资源态的“正交共轭分支”映射为末端X读数翻转，再由Steane奇偶检查检测。这里的Y作用相位按原文保留；若采用附录A所印ZX矩阵，它会给+i而非−i，但二者仅差不可观测全局相位。单个子电路读数变化需结合编码冗余才能判为错误。

<details><summary>原版段落与公式截图</summary>

![S0840 原文](assets/source_S0840_1.png)

</details>

<a id="S0841"></a>

<a id="S0842"></a>

<a id="S0843"></a>

**Source:** p.51 S0841, S0842, S0843 · [原页](original.pdf#page=51)

**Original:** For the Tˆ† circuit in Fig. 35b, the measurement outcome M′ Z = +1 indicates the circuit produced Tˆ|ψi, which is corrected by applying Sˆ, using the identity SˆTˆ = ZˆTˆ† , the desired result accompanied by a byproduct ZˆL operator. For M′ Z = −1, the circuit produces XˆTˆ† |ψi. The result of the M′ X measurement is thus M′ X = MX[SˆTˆ|ψi] (for M′ Z = +1) = MX[ZˆTˆ† |ψi] = −MX[Tˆ† |ψi], and M′ X = MX[XˆTˆ† |ψi] (for M′ Z = −1) = MX[Tˆ† |ψi]. (L3)

**中文:** 对图35b的T̂†电路，M_Z′=+1表示电路生成T̂|ψ⟩；施加Ŝ并利用ŜT̂=ẐT̂†修正，得到所需结果并附一个Ẑ_L副产物。M_Z′=−1时，电路生成X̂T̂†|ψ⟩。因此，M_Z′=+1时，M_X′=M_X[ŜT̂|ψ⟩]=M_X[ẐT̂†|ψ⟩]=−M_X[T̂†|ψ⟩]；M_Z′=−1时，M_X′=M_X[X̂T̂†|ψ⟩]=M_X[T̂†|ψ⟩]。（L3）

**解读（阅读者补充）:** 与S子电路相似，但哪个M_Z分支携带Z副产物相反，因此下一个合并公式多一个整体负号。此处下标L偶尔保留是原文记号沿用，均指逻辑操作。

<details><summary>原版段落与公式截图</summary>

![S0841 原文](assets/source_S0841_1.png)
![S0841 原文](assets/source_S0841_2.png)

</details>

<a id="S0844"></a>

**Source:** p.51 S0844 · [原页](original.pdf#page=51)

**Original:** Hence we find for the Tˆ† circuit MX[Tˆ† |ψi] = −M′ XM′ Z. (L4)

**中文:** 由此，T̂†电路满足M_X[T̂†|ψ⟩]=−M_X′M_Z′。（L4）

**解读（阅读者补充）:** 读取15个末端X结果前应逐个使用此规则；否则Reed–Muller检查会把门注入的正常分支当成异常。

<details><summary>原版段落与公式截图</summary>

![S0844 原文](assets/source_S0844_1.png)

</details>

<a id="S0845"></a>

<a id="S0846"></a>

<a id="S0847"></a>

**Source:** p.51 S0845, S0846, S0847 · [原页](original.pdf#page=51)

**Original:** For a general ancilla state |gi + e iθ|ei, passing the input state |ψi = α|gi + β|ei to the Tˆ† circuit generates two outcomes depending on the M′ Z measurement. For M′ Z = +1, Sˆ is applied and the result α|gi+βei(θ−π/2)|ei is passed to the M′ X measurement. For the M′ Z = −1 outcome, the conditional Sˆ is not applied, and instead the result β|gi + αeiθ|ei = e iθXˆ(α|gi + βe−iθ|ei) is passed to the M′ X measurement. In the latter case the phase factor and the Xˆ do not affect the measurement, so the M′ X measurement is performed on α|gi + βe−iθ|ei. For the |Ai ancilla with θ = π/4, the two states sent to the measurement are identical, as per (L3). Errors on the |Ai ancilla however change the angle. For a Zˆ error the ancilla angle changes to θ = −3π/4, for Xˆ it becomes e iπ/4 |A⋆ i, equivalent to θ = −π/4, and for Yˆ the angle is θ = 3π/4.

**中文:** 若辅助态一般为|g⟩+e^{iθ}|e⟩，把|ψ⟩=α|g⟩+β|e⟩送入T̂†电路，会随M_Z′产生两个输出。M_Z′=+1时施加Ŝ，再把α|g⟩+βe^{i(θ−π/2)}|e⟩送入M_X′。M_Z′=−1时不施加条件Ŝ，而把β|g⟩+αe^{iθ}|e⟩=e^{iθ}X̂(α|g⟩+βe^{−iθ}|e⟩)送入M_X′。后一情形中，整体相位和X̂都不影响测量，所以等效测量α|g⟩+βe^{−iθ}|e⟩。对θ=π/4的|A⟩辅助态，送往测量的两个态相同，与式（L3）一致。不过，|A⟩错误会改变角度：Z错误使θ变成−3π/4；X错误产生e^{iπ/4}|A*⟩，等效θ=−π/4；Y错误则对应θ=3π/4。

**解读（阅读者补充）:** 用相对相位θ统一描述Pauli错误，能看清某些分支为何只有概率性地表现为读数翻转。原文一般态的+分支写θ−π/2，但按其S=diag(1,i)，实际应为θ+π/2，两者差一个Z；式L3已明确该分支的Z副产物。原文“两个态相同”须理解为完成相应测量符号修正之后，译文保留并在此指出代数口径。

<details><summary>原版段落与公式截图</summary>

![S0845 原文](assets/source_S0845_1.png)

</details>

<a id="S0848"></a>

<a id="S0849"></a>

<a id="S0850"></a>

<a id="S0851"></a>

<a id="S0852"></a>

<a id="S0853"></a>

<a id="S0854"></a>

**Source:** p.51 S0848, S0849, S0850, S0851, S0852, S0853, S0854 · [原页](original.pdf#page=51)

**Original:** The results for the correct |Ai, as well as for Zˆ, Xˆ, and Yˆ errors to the ancilla, are listed in Table VII. To calculate some of these entries, we used the identity Tˆ = SˆTˆ† = 1 + i √ 2 ˆI + 1 − i √ 2 Zˆ Tˆ† = e iπ/4Tˆ† + e −iπ/4ZˆTˆ† . (L5)

**中文:** 表VII列出正确|A⟩以及辅助态发生Ẑ、X̂、Ŷ错误时的结果。为计算其中部分项目，我们使用恒等式：T̂=ŜT̂†=[((1+i)/√2)Î+((1−i)/√2)Ẑ]T̂†=e^{iπ/4}T̂†+e^{−iπ/4}ẐT̂†。（L5）

**解读（阅读者补充）:** 原图核对确认，式L5所印系数为(1±i)/√2，因此此式按标准归一化矩阵并不严格成立：正确的S展开系数是(1±i)/2，末行应带1/√2，即T=(e^{iπ/4}T†+e^{−iπ/4}ZT†)/√2。这不改变两支等权的结论，但不能把未归一化原式直接当概率幅使用。

<details><summary>原版段落与公式截图</summary>

![S0848 原文](assets/source_S0848_1.png)

</details>

<a id="S0863"></a>
<a id="C042"></a>

**Source:** p.52 S0863 · [原页](original.pdf#page=52)

<a id="T007"></a>

![T007](assets/T007.png)

**Placed near:** S0848; source p.52

**Original:** TABLE VII. Table of measurement outcomes for the Tˆ operation and M′ Z and M′ X measurements. Columns show ideal input state |Ai and after application of Zˆ, Xˆ, or Yˆ errors. Entries with ∨ (“or”) yield one entry or the other, so approximately half the time succeed and the other half fail.

**中文:** 表VII．T̂操作及M_Z′、M_X′测量的结果表。各列分别对应理想输入|A⟩以及施加Ẑ、X̂、Ŷ错误后的输入。含∨（“或”）的项目会产生两种结果之一，因此大约一半时候成功，另一半时候失败。

**解读（阅读者补充）:** 表中随机分支是输入错误经门注入后可能留下正确或反号有效X结果；最终接受仍要检查全体15个逻辑测量的编码奇偶性。完整表格由原图保留。

<details><summary>原版段落与公式截图</summary>

![S0863 原文](assets/source_S0863_1.png)

</details>

<a id="S0855"></a>

**Source:** p.51 S0855 · [原页](original.pdf#page=51)

**Original:** A measurement M′ X of Tˆ|ψi thus yields the same as M′ X on Tˆ† |ψi about half the time (meaning things worked out), while it yields −M′ X the other half of the time (meaning we throw the result away). We see from Table VII that whenever an error in the |Ai state generates the incorrect output, it is signalled by a sign change in the measurement M′ X, so that state would be thrown away.

**中文:** 因此，对T̂|ψ⟩作M_X′测量，约一半时候得到与对T̂†|ψ⟩测量相同的结果，意味着运行成功；另一半时候得到相反结果−M_X′，意味着我们丢弃结果。从表VII可见，只要|A⟩错误生成了不正确的输出，就会由M_X′变号示警，因此该态会被丢弃。

**解读（阅读者补充）:** 作者用等权展开解释X/Y类资源错误的有效随机化。严格说，单次M_X′不能孤立判定资源态出错；丢弃决定来自整组Reed–Muller稳定子奇偶性，且三错等组合可能逃逸检查。

<details><summary>原版段落与公式截图</summary>

![S0855 原文](assets/source_S0855_1.png)

</details>

<a id="S0856"></a>

**Source:** p.51 S0856 · [原页](original.pdf#page=51)

**Original:** When computing the effect of errors on the input state |Ai, simulations of the (error-free) logic circuit show that the Tˆ† circuit with the expected Reed code stabilizer outcomes produces a perfect output when zero, one or two ancilla states have Xˆ, Zˆ or Yˆ errors, but when three or more ancilla states have errors, the output is purified with a probability scaling as the error rate p 3 ; statistical arguments indicate that the error rate should be 35p 3 as above. The rate at which the distillation circuit fails is 1 − 15p.

**中文:** 计算|A⟩输入错误的影响时，对无错逻辑电路的模拟表明：如果Reed码稳定子得到预期结果，当零个、一个或两个辅助态发生X̂、Ẑ或Ŷ错误时，T̂†电路都会产生理想输出；而三个或更多辅助态出错时，输出纯化的错误概率按p³缩放，统计论证给出的错误率为上述35p³。蒸馏电路失败的比例是1−15p。

**解读（阅读者补充）:** 最后一句原文写“失败比例1−15p”，与正文成功概率1−15p相矛盾，应是“成功比例”或把失败比例改为15p的笔误，译文保留原句。关于零至两错“完美输出”须带上先通过检查的条件，不能理解为所有单错、双错输入都会被接受。

<details><summary>原版段落与公式截图</summary>

![S0856 原文](assets/source_S0856_1.png)

</details>

<a id="P52"></a>
## 原PDF第52页


<a id="S0857"></a>

**Source:** p.52 S0857 · [原页](original.pdf#page=52)

**Original:** Appendix M: Estimating the time and size of a factoring circuit

**中文:** 附录M：估算因数分解电路的时间与规模

**解读（阅读者补充）:** 把算法门数、测量速度、资源态精度、蒸馏工厂吞吐量连接成一套整机资源估算。

<a id="S0858"></a>

**Source:** p.52 S0858 · [原页](original.pdf#page=52)

**Original:** We provide here a few more details on the surface code quantum computer size and execution time that are needed to factor a N = 2000 bit number into its primes.

**中文:** 这里进一步给出将N=2000位二进制数分解为素因数时，所需表面码量子计算机规模及运行时间的细节。

**解读（阅读者补充）:** 2000位二进制约为602位十进制；这是本文固定算法实现与硬件参数下的估算场景。

<details><summary>原版段落与公式截图</summary>

![S0858 原文](assets/source_S0858_1.png)

</details>

<a id="S0859"></a>

**Source:** p.52 S0859 · [原页](original.pdf#page=52)

**Original:** We use the general Shor circuit as described in Ref. [35], using the addition circuit described in Ref. [37]. The most resource-intensive part of Shor’s algorithm is the modular exponentiation circuit, which is the backbone of the factoring algorithm; in this implementation, modular exponentiation involves 40N3 sequential Toffoli gates, where each Toffoli gate uses a total of seven TˆL non-Clifford gates, using three in parallel, then one, then three in parallel again. The TˆL gate sequence is essentially incompressible, and is the most resource-intensive part of the modular exponentiation circuit, because each TˆL gate uses up one highly-distilled |ALi ancilla state.

**中文:** 采用文献[35]描述的一般Shor电路，并使用文献[37]的加法电路。Shor算法中资源消耗最大的是作为骨干的模幂电路；在本实现中，模幂需要40N³个串行Toffoli门。每个Toffoli总共使用七个非Clifford T̂_L门，顺序是先三个并行，再一个，最后又三个并行。T̂_L序列基本无法进一步压缩，也是模幂电路最耗资源的部分，因为每个T̂_L都会消耗一个高度蒸馏的|A_L⟩辅助态。

**解读（阅读者补充）:** 资源态总数按每Toffoli七个计算，关键路径时间则按三层T计算。混淆门总数与串行层数，会把时间估算额外放大7/3倍。

<details><summary>原版段落与公式截图</summary>

![S0859 原文](assets/source_S0859_1.png)

</details>

<a id="S0860"></a>

**Source:** p.52 S0860 · [原页](original.pdf#page=52)

**Original:** A highly time-optimized version of the TˆL circuit from Ref. [41] indicates that each TˆL gate can be completed in one measurement time tM, a fraction of the surface code cycle time, so each Toffoli gate requires a time 3tM to complete. The total time for the exponentiation circuit is thus 120N3 tM. With a target measurement time of tM = 100 ns (see Sect. XVII), this implies 26.7 hours to factor a N = 2000 bit number. The remainder of the surface code must be designed to supply this circuit with sufficient resources to allow execution in this time.

**中文:** 文献[41]给出的高度时间优化T̂_L电路表明，每个T̂_L门可在一个测量时间t_M内完成；t_M只是表面码周期的一部分，因此每个Toffoli用时3t_M。模幂总时间为120N³t_M。若目标测量时间t_M=100 ns（见第XVII节），则分解N=2000位整数需26.7小时。表面码其他部分必须提供足够资源，使电路能按这个时间运行。

**解读（阅读者补充）:** 代入120×2000³×100 ns=96000 s≈26.67 h。这里预设足量并行工厂持续供应资源态且经典反馈满足所需速度；文献41在本文列为未发表。

<details><summary>原版段落与公式截图</summary>

![S0860 原文](assets/source_S0860_1.png)

</details>

<a id="S0861"></a>

**Source:** p.52 S0861 · [原页](original.pdf#page=52)

**Original:** Each of the TˆL gates consumes one ancilla |ALi state, so in total the exponentiation circuit consumes 7 × 40N3 = 280N3 ≈ 2 × 1012 |ALi states. These states must be generated at a rate sufficient to keep pace with the exponentiation circuit, and generated with a logical error rate sufficiently small that the exponentiation circuit makes a negligible number of errors; we would like the rate of errors in the final |ALi states to be much less than PA = (280N3 ) −1 ≈ 4 × 10−13 to ensure good fidelity.

**中文:** 每个T̂_L消耗一个|A_L⟩，因此模幂总计消耗7×40N³=280N³≈2×10¹²个|A_L⟩态。生成速率必须跟上模幂电路；逻辑错误率也必须足够低，使模幂中的错误次数可忽略。为保证良好保真度，希望最终|A_L⟩错误率远小于P_A=(280N³)⁻¹≈4×10⁻¹³。

**解读（阅读者补充）:** 精确资源数为2.24×10¹²，倒数为4.46×10⁻¹³。单态误差远小于倒数总用量时，用联合界估计的至少一次资源态失败概率才较小。

<details><summary>原版段落与公式截图</summary>

![S0861 原文](assets/source_S0861_1.png)

</details>

<a id="S0862"></a>

**Source:** p.52 S0862 · [原页](original.pdf#page=52)

**Original:** With a state injection error rate pI = 0.005 (meaning

**中文:** 如果态注入错误率p_I=0.005（意味着

**解读（阅读者补充）:** 此处句子被表VII图注及换栏打断，后文继续说明0.5%的注入态错误如何经两轮立方抑制。

<details><summary>原版段落与公式截图</summary>

![S0862 原文](assets/source_S0862_1.png)

</details>

图表说明 T007 已放在首次实质讨论处：[跳到图表](#T007)。

<a id="S0864"></a>

**Source:** p.52 S0864 · [原页](original.pdf#page=52)

**Original:** a 0.5% error rate in the |ALi states injected in short qubits), the first stage of distillation will yield |ALi states with an error rate p1 = 35p 3 I ≈ 4 × 10−6 , assuming the distillation circuit is error-free; the second stage will yield states with an error rate p2 = 35p 3 1 ≈ 3 × 10−15. As this error rate is below the target rate PA for errors in the |ALi state, two stages of distillation are sufficient with this injection error rate.

**中文:** 短量子比特中注入的|A_L⟩态有0.5%的错误率），并假设蒸馏电路无错，第一阶段产生的|A_L⟩错误率为p₁=35p_I³≈4×10⁻⁶，第二阶段为p₂=35p₁³≈3×10⁻¹⁵。它低于目标P_A，因此在这一注入错误率下，两阶段蒸馏就足够。

**解读（阅读者补充）:** 精确递推为p₁=4.375×10⁻⁶、p₂≈2.93×10⁻¹⁵。该计算暂未纳入表面码逻辑门错误，后文另用码距控制这一部分。

<details><summary>原版段落与公式截图</summary>

![S0864 原文](assets/source_S0864_1.png)

</details>

<a id="S0865"></a>

**Source:** p.52 S0865 · [原页](original.pdf#page=52)

**Original:** The distillation circuits are of course not flawless; given a per-surface code step physical qubit error rate of p = 10−3 , we must find the surface code distance d that yields a sufficiently low logical error rate. The second and last stage of distillation for an |ALi state takes 16 logical qubits (15 ancillae plus one logical qubit for the Bell pair) and is executed in 8 × 1.25 × d2 surface code cycles, including the various CNOTs in a compressed format and sufficient distance d2 in time, as we perform this distillation with a surface code distance d2. The prior (first) stage of distillation requires more logical qubits, using 15×16 logical qubits (15 sets of distillation circuits, each with 16 logical qubits), operated with a surface code distance d1 in 10d1 surface code cycles. We want to reduce the distance d in the first stage of distillation over that in the second stage, as this reduces the required surface code footprint; the distance reduction will concomitantly increase the logical error rate over that of the following stage, but these errors will be distilled out.

**中文:** 蒸馏电路当然并不完美。给定每个表面码步骤物理量子比特错误率p=10⁻³，必须选择能给出足够低逻辑错误率的码距d。|A_L⟩第二个、也是最终蒸馏阶段使用16个逻辑量子比特（15个辅助态，加上Bell对所需的1个逻辑比特），执行时间为8×1.25×d₂个表面码周期：其中包括压缩布局中的各个CNOT，并提供足够的时间方向码距d₂；本阶段采用空间码距d₂。此前第一阶段用更多逻辑比特，需要15×16个，即15组各16个比特的蒸馏电路，以码距d₁运行10d₁个周期。希望第一阶段码距小于第二阶段，以缩小表面码占地；码距减小会提高逻辑错误率，但这些错误可在后续蒸馏中去除。

**解读（阅读者补充）:** 8×1.25d₂=10d₂；文本提取的“d2”是下标d₂，不是d平方。低精度早期阶段可用较小码距，因为下一层还会立方抑制其资源态错误；末层无后续纯化，要求更严。

<details><summary>原版段落与公式截图</summary>

![S0865 原文](assets/source_S0865_1.png)

</details>

<a id="S0866"></a>

**Source:** p.52 S0866 · [原页](original.pdf#page=52)

**Original:** For the second and final stage of distillation, an error rate PL2 per surface code cycle with a distance d2 surface code will yield an |ALi error rate of about 16 × 2 × 3 × 1.25d2 × PL2 = 120d2PL2 (16 logical qubits, 2 types of logical qubits, multiplier of 3 kinds of error chains, and 5d2/4 surface code cycles). We need d2 sufficient to keep this error rate below PA. With an error rate p = 10−3 , a distance d2 = 34 code yields PL2 ≈ 3 × 10−19, with 120d2PL ≈ 1 × 10−15 < PA, just below the target error rate. For the first stage of distillation, a logical error rate PL1 with a distance d1 surface code will generate states with an error rate 15×16×2×3×1.25d1 ×PL1 = 1800d1PL1. This rate can be higher than PA as we distill the output, so we actually only need 35(1800d1PL1) 3 < PA. A distance d1 = 17 code will give PL1 ≈ 1 × 10−10 , so |ALi states will be output with an error rate of about 3×10−6 . The following distillation stage will reduce this to 1 × 10−15, again just below the target rate.

**中文:** 对第二阶段，码距d₂的每周期逻辑错误率P_L2，造成的|A_L⟩错误率约为16×2×3×1.25d₂×P_L2=120d₂P_L2：因子分别来自16个逻辑比特、2种逻辑比特、3类错误链和5d₂/4个表面码周期。必须取足够大的d₂，使此值低于P_A。p=10⁻³时，d₂=34给出P_L2≈3×10⁻¹⁹，120d₂P_L≈1×10⁻¹⁵<P_A，低于目标。第一阶段以码距d₁、逻辑错误率P_L1运行，生成态的错误率为15×16×2×3×1.25d₁P_L1=1800d₁P_L1。这可以高于P_A，因为输出还要再蒸馏；实际只需35(1800d₁P_L1)³<P_A。d₁=17给出P_L1≈1×10⁻¹⁰，故输出|A_L⟩错误率约3×10⁻⁶；后续阶段把它降为约1×10⁻¹⁵，同样低于目标。

**解读（阅读者补充）:** 代入文中错误位置计数，d₂=34给120d₂P_L2≈1.224×10⁻¹⁵；d₁=17给1800d₁P_L1≈3.06×10⁻⁶，后者立方乘35约10⁻¹⁵。但正文式(11)的全噪声拟合在p=10⁻³、d=34时给P_L≈4.24×10⁻¹⁵，不能复现附录所引3×10⁻¹⁹；原文未充分交代这些估算间的模型口径。这里不能把更小的数值当成已由全文统一模型验证。注入误差、蒸馏逻辑故障和总失败率必须联合预算。

<details><summary>原版段落与公式截图</summary>

![S0866 原文](assets/source_S0866_1.png)

</details>

<a id="S0867"></a>

<a id="S0868"></a>

**Source:** p.52 S0867, S0868 · [原页](original.pdf#page=52)

**Original:** The first stage of distillation occupies the largest footprint in the surface code, since to generate one final purified |ALi state we need 16×15 = 240 logical qubits. In a distance d1 = 17 code, a logical qubit takes 2.5×1.25× (2d1) 2 ≈ 3600 physical qubits. Hence the first stage of distillation will take 240×3600 ≈ 8×105 physical qubits, with the distillation taking 10d1 = 170 surface code cycles. The second and final stage uses a d2 = 34 code, so one logical qubit takes 2.5×1.25×(2d2) 2 ≈ 14500 physical qubits. The distillation then takes 16×14500 ≈ 2.4×105 physical qubits and about 340 surface code cycles. The surface code footprint occupied by the first stage can be re-used in the second stages, so in total about 800,000

**中文:** 第一阶段占据最大的表面码面积，因为生成一个最终纯化|A_L⟩需16×15=240个逻辑量子比特。码距d₁=17时，每个逻辑比特占2.5×1.25×(2d₁)²≈3600个物理比特，第一阶段共240×3600≈8×10⁵个物理比特，运行10d₁=170个表面码周期。最终第二阶段采用d₂=34，每个逻辑比特占2.5×1.25×(2d₂)²≈14500个物理比特，因此共16×14500≈2.4×10⁵个物理比特，约340周期。第二阶段可以复用第一阶段占地，因此总计大约800000个

**解读（阅读者补充）:** 面积按d²缩放，时间按d缩放。第一阶段需要15路并行，虽码距减半仍是面积峰值；第二阶段码距加倍但只需16个比特，可复用释放的空间。原文以数量级取整，240×3600=864000并非恰好800000。句子接下页。

<details><summary>原版段落与公式截图</summary>

![S0867 原文](assets/source_S0867_1.png)

</details>

<a id="P53"></a>
## 原PDF第53页


<a id="S0869"></a>

<a id="S0870"></a>

<a id="S0871"></a>

**Source:** p.53 S0869, S0870, S0871 · [原页](original.pdf#page=53)

**Original:** physical qubits are required to generate a sufficiently purified |ALi state, which takes about 500 surface code cycles. The surface code footprint used to generate this one state is active in a volume comprising a square pyramid in space-time, with a large base for the first stage of distillation, reduced by a factor of about three in the subsequent stage. The total space-time volume of the two stages is 170 × 8 × 105 + 340 × 2.4 × 105 ∼ 2.2 × 108 . The space-time volume available when using the full footprint for the full duration is 500 × 8 × 105 ∼ 4 × 108 . The full footprint can thus be used to generate approximately two |ALi states in the same number of surface code cycles, forming what we call the “AA factory”.

**中文:** （接上页）物理量子比特即可生成一个足够纯化的|A_L⟩，耗时约500个表面码周期。生成该态所用的空间占地在时空中形成方锥形体积：第一阶段底面大，下一阶段缩小约三倍。两阶段总时空体积为170×8×10⁵+340×2.4×10⁵≈2.2×10⁸；若全程使用完整占地，可用体积为500×8×10⁵≈4×10⁸。因此，同样表面码周期数内可用全部占地生成约两个|A_L⟩态，我们把它称为“AA工厂”。

**解读（阅读者补充）:** 时空体积以“物理比特×表面码周期”计。第二阶段腾出的空间可穿插其他蒸馏任务，提高利用率；体积比约1.8，被近似为每500周期产出两态，而非声称单个蒸馏电路本来输出两态。

<details><summary>原版段落与公式截图</summary>

![S0869 原文](assets/source_S0869_1.png)

</details>

<a id="S0872"></a>

<a id="S0873"></a>

**Source:** p.53 S0872, S0873 · [原页](original.pdf#page=53)

**Original:** Each surface code cycle involves single physical qubit resets and gates, physical qubit CNOTs, and readout of the measure qubits; as discussed in Sect. XVII, we believe a 200 ns time for this cycle is not unreasonable, limited mostly by the measurement time tM, which we take as 100 ns, but also in part by microwave technology as well as by classical processing speeds. Hence an AA factory can produce two |ALi states every 500 × 200 ns ≈ 100 µs, and can generate 2×109 states in the 26.7 hour factoring time. The 280N3 ≈ 2.2 × 1012 required |ALi states translates to then needing about 1200 AA factories working in parallel, and thus 1200 × 8 × 105 ≈ 109 physical qubits. The remainder of Shor’s algorithm requires about 2N = 4000 logical qubits, which in a d2 = 34 distance surface code takes about 4000 × 14500 ≈ 5.6 × 107 additional physical qubits, adding a fairly negligible 6% to the AA factory footprint, for a total of about a billion physical qubits.

**中文:** 每个表面码周期包括物理单比特重置与门、物理CNOT及测量比特读出。如第XVII节，我们认为200 ns的周期并非不合理，主要受取为100 ns的测量时间t_M限制，也部分受微波技术和经典处理速度限制。因此，AA工厂每500×200 ns≈100 μs可产两个|A_L⟩，在26.7小时分解时间内约产2×10⁹个态。所需280N³≈2.2×10¹²个态意味着约1200座AA工厂并行工作，共1200×8×10⁵≈10⁹个物理比特。Shor算法其余部分需约2N=4000个逻辑比特，在d₂=34的表面码中再需4000×14500≈5.6×10⁷个物理比特，相比工厂占地仅额外增加约6%，总计约十亿个物理比特。

**解读（阅读者补充）:** 单工厂速率为2×10⁴态/秒，26.7小时约1.92×10⁹态；用2.24×10¹²相除约1167，取整为1200。主要硬件消耗来自资源态生产，而非4000个算法寄存器本身。4000×14500精确为5.8×10⁷，原文5.6×10⁷属近似。

<details><summary>原版段落与公式截图</summary>

![S0872 原文](assets/source_S0872_1.png)
![S0872 原文](assets/source_S0872_2.png)

</details>

<a id="S0874"></a>

**Source:** p.53 S0874 · [原页](original.pdf#page=53)

**Original:** Improving the performance of the surface code can reduce these numbers somewhat. Eliminating the first stage of |ALi distillation (so we only did one round of distillation) would require a state injection error rate pI . (PA/35)1/3 ≈ 2 × 10−5 , which is probably not realizable. Improving the physical qubit error rate by a factor of ten, to p = 10−4 , would reduce the distance d at the top level, allowing a d2 = 16 top-level surface code, with PL2 ≈ 3 × 10−19. The first stage of distillation with 240 logical qubits could be run using a d1 = 8 code with PL1 ≈ 3 × 10−15, with an output error rate of ≈ 4 × 10−11. The total footprint for a AA factory would then be 240 × 2.5 × 1.25 × (2d1) 2 ≈ 2 × 105 physical qubits, and would produce |ALi states at twice the rate due to the reduction in the code distance, so only half the number of factories would be needed, for a total of about 120 million physical qubits. The 2N = 4000 computational qubits in a d2 = 16 surface code would take 4000×3200 ≈ 12 million qubits. The overall surface code could thus be implemented with about 130 million physical qubits, albeit with no change in the overall execution time.

**中文:** 改善表面码性能可在一定程度上减少这些数量。若取消|A_L⟩第一阶段，只做一轮蒸馏，就需p_I≲(P_A/35)^{1/3}≈2×10⁻⁵，可能难以实现。若物理比特错误率降低十倍至p=10⁻⁴，最高层码距可减至d₂=16，P_L2≈3×10⁻¹⁹。含240个逻辑比特的第一阶段可用d₁=8，P_L1≈3×10⁻¹⁵，输出错误率≈4×10⁻¹¹。AA工厂总占地便为240×2.5×1.25×(2d₁)²≈2×10⁵个物理比特；码距降低还使产态速度翻倍，故工厂数只需一半，总计约1.2亿物理比特。2N=4000个计算逻辑比特采用d₂=16，再需4000×3200≈1200万物理比特。整个表面码因此约需1.3亿个物理比特，不过总体执行时间不变。

**解读（阅读者补充）:** 改进物理错误率同时缩小单工厂面积并提高吞吐，产生叠加收益；算法关键路径仍由t_M决定，所以不自动缩短26.7小时。第一阶段4×10⁻¹¹来自约1800×8×3×10⁻¹⁵的电路误差估计；若仍保留p_I=0.005，注入蒸馏残余约4×10⁻⁶仍存在，不能把4×10⁻¹¹当成含所有来源的完整第一层误差。原文p_I阈值的2×10⁻⁵为粗略量级，直接代入4×10⁻¹³约得2.25×10⁻⁵。 另：正文式(11)在p=10⁻⁴、d=8时给P_L≈2.84×10⁻⁹，而本段引用约3×10⁻¹⁵，属于原文不能直接复现的数值口径差异。

<details><summary>原版段落与公式截图</summary>

![S0874 原文](assets/source_S0874_1.png)

</details>

<a id="S0875"></a>

**Source:** p.53 S0875 · [原页](original.pdf#page=53)

**Original:** [1] N. D. Mermin, Quantum Computer Science: An Introduction (Cambridge University Press, 2007).

**中文:** 原文著录信息：[1] N. D. Mermin, Quantum Computer Science: An Introduction（《量子计算机科学导论》） (Cambridge University Press, 2007).

**解读（阅读者补充）:** 量子计算基础教材；此处保留作者、出版机构和年份，题名附中文释义。

<a id="S0876"></a>

**Source:** p.53 S0876 · [原页](original.pdf#page=53)

**Original:** [2] M. A. Nielsen and I. L. Chuang, Quantum Computation and Quantum Information (Cambridge University Press, 2000).

**中文:** 原文著录信息：[2] M. A. Nielsen and I. L. Chuang, Quantum Computation and Quantum Information（《量子计算与量子信息》） (Cambridge University Press, 2000).

**解读（阅读者补充）:** 量子计算基础教材；此处保留作者、出版机构和年份，题名附中文释义。

<a id="S0877"></a>

**Source:** p.53 S0877 · [原页](original.pdf#page=53)

**Original:** [3] P. W. Shor, in Algorithmic Number Theory: First International Symposium ANTS-I (1994) p. 289.

**中文:** 原文著录信息：[3] P. W. Shor, in Algorithmic Number Theory: First International Symposium ANTS-I（《算法数论：第一届国际研讨会ANTS-I》） (1994) p. 289.

**解读（阅读者补充）:** Shor或Grover算法的原始文献；未在原文著录中给出的文章题名不另行补造。

<a id="S0878"></a>

**Source:** p.53 S0878 · [原页](original.pdf#page=53)

**Original:** [4] L. K. Grover, Phys. Rev. Lett. 79, 325 (1997).

**中文:** 原文著录信息：[4] L. K. Grover, Phys. Rev. Lett. 79, 325 (1997).

**解读（阅读者补充）:** Shor或Grover算法的原始文献；未在原文著录中给出的文章题名不另行补造。

<a id="S0879"></a>

**Source:** p.53 S0879 · [原页](original.pdf#page=53)

**Original:** [5] L. K. Grover, in Proc. 28th Annual ACM Symposium on the Theory of Computing (STOC) (1996) pp. 212–219.

**中文:** 原文著录信息：[5] L. K. Grover, in Proc. 28th Annual ACM Symposium on the Theory of Computing (STOC) (1996) pp. 212–219.

**解读（阅读者补充）:** Shor或Grover算法的原始文献；未在原文著录中给出的文章题名不另行补造。

<a id="S0880"></a>

<a id="S0881"></a>

**Source:** p.53 S0880, S0881 · [原页](original.pdf#page=53)

**Original:** [6] T. D. Ladd, F. Jelezko, R. Laflamme, Y. Nakamura, C. Monroe, and J. L. O’Brien, Nature 464, 45 (2010), arXiv:1009.2267.

**中文:** 原文著录信息：[6] T. D. Ladd, F. Jelezko, R. Laflamme, Y. Nakamura, C. Monroe, and J. L. O’Brien, Nature 464, 45 (2010), arXiv:1009.2267.

**解读（阅读者补充）:** 量子计算物理实现的综述文献；书目信息按原文保留。

<a id="S0882"></a>

**Source:** p.53 S0882 · [原页](original.pdf#page=53)

**Original:** [7] I. Buluta, S. Ashhab, and F. Nori, Rep. Prog. Phys. 74, 104401 (2011), arXiv:1002.1871.

**中文:** 原文著录信息：[7] I. Buluta, S. Ashhab, and F. Nori, Rep. Prog. Phys. 74, 104401 (2011), arXiv:1002.1871.

**解读（阅读者补充）:** 量子计算物理实现的综述文献；书目信息按原文保留。

<a id="S0883"></a>

**Source:** p.53 S0883 · [原页](original.pdf#page=53)

**Original:** [8] S. B. Bravyi and A. Y. Kitaev, “Quantum codes on a lattice with boundary,” (1998), arXiv:quant-ph/9811052, http://arxiv.org/abs/quant-ph/9811052.

**中文:** 原文著录信息：[8] S. B. Bravyi and A. Y. Kitaev, “Quantum codes on a lattice with boundary（有边界晶格上的量子码）,” (1998), arXiv:quant-ph/9811052, http://arxiv.org/abs/quant-ph/9811052.

**解读（阅读者补充）:** 表面码、拓扑量子计算及容错阈值的基础文献；卷、页、年份与标识符按原文著录保留。

<a id="S0884"></a>

**Source:** p.53 S0884 · [原页](original.pdf#page=53)

**Original:** [9] E. Dennis, A. Y. Kitaev, A. Landahl, and J. Preskill, J. Math. Phys. 43, 4452 (2002), http://arxiv.org/abs/ quant-ph/0110143.

**中文:** 原文著录信息：[9] E. Dennis, A. Y. Kitaev, A. Landahl, and J. Preskill, J. Math. Phys. 43, 4452 (2002), http://arxiv.org/abs/ quant-ph/0110143.

**解读（阅读者补充）:** 表面码、拓扑量子计算及容错阈值的基础文献；卷、页、年份与标识符按原文著录保留。

<a id="S0885"></a>

**Source:** p.53 S0885 · [原页](original.pdf#page=53)

**Original:** [10] D. Gottesman, Stabilizer Codes and Quantum Error Correction, Ph.D. thesis, Caltech (May 1997), arXiv:quantph/9705052.

**中文:** 原文著录信息：[10] D. Gottesman, Stabilizer Codes and Quantum Error Correction（《稳定子码与量子纠错》）, 博士学位论文, Caltech (1997年5月), arXiv:quantph/9705052.

**解读（阅读者补充）:** 表面码、拓扑量子计算及容错阈值的基础文献；卷、页、年份与标识符按原文著录保留。

<a id="S0886"></a>

**Source:** p.53 S0886 · [原页](original.pdf#page=53)

**Original:** [11] A. Y. Kitaev, “Quantum communication, computing and measurement,” (Plenum Publishing Corporation, 1997) Chap. Quantum error correction with imperfect gates.

**中文:** 原文著录信息：[11] A. Y. Kitaev, “Quantum communication, computing and measurement（《量子通信、计算与测量》）,” (Plenum Publishing Corporation, 1997) 章节：Quantum error correction with imperfect gates（不完美门条件下的量子纠错）。

**解读（阅读者补充）:** 表面码、拓扑量子计算及容错阈值的基础文献；卷、页、年份与标识符按原文著录保留。

<a id="S0887"></a>

**Source:** p.53 S0887 · [原页](original.pdf#page=53)

**Original:** [12] A. Y. Kitaev, Russian Math Surveys 52, 1191 (1997).

**中文:** 原文著录信息：[12] A. Y. Kitaev, Russian Math Surveys 52, 1191 (1997).

**解读（阅读者补充）:** 表面码、拓扑量子计算及容错阈值的基础文献；卷、页、年份与标识符按原文著录保留。

<a id="S0888"></a>

**Source:** p.53 S0888 · [原页](original.pdf#page=53)

**Original:** [13] A. Y. Kitaev, “Fault-tolerant quantum computation by anyons,” (1997), arXiv:quant-ph/9707021.

**中文:** 原文著录信息：[13] A. Y. Kitaev, “Fault-tolerant quantum computation by anyons（利用任意子进行容错量子计算）,” (1997), arXiv:quant-ph/9707021.

**解读（阅读者补充）:** 表面码、拓扑量子计算及容错阈值的基础文献；卷、页、年份与标识符按原文著录保留。

<a id="S0889"></a>

**Source:** p.53 S0889 · [原页](original.pdf#page=53)

**Original:** [14] A. Y. Kitaev, Annals of Physics 303, 2 (2003), http: //arxiv.org/abs/quant-ph/9707021.

**中文:** 原文著录信息：[14] A. Y. Kitaev, Annals of Physics 303, 2 (2003), http: //arxiv.org/abs/quant-ph/9707021.

**解读（阅读者补充）:** 表面码、拓扑量子计算及容错阈值的基础文献；卷、页、年份与标识符按原文著录保留。

<a id="S0890"></a>

**Source:** p.53 S0890 · [原页](original.pdf#page=53)

**Original:** [15] M. H. Freedman and D. A. Meyer, Foundations of Computational Mathematics 1, 325 (2001), http://arxiv. org/abs/quant-ph/9810055.

**中文:** 原文著录信息：[15] M. H. Freedman and D. A. Meyer, Foundations of Computational Mathematics 1, 325 (2001), http://arxiv. org/abs/quant-ph/9810055.

**解读（阅读者补充）:** 表面码、拓扑量子计算及容错阈值的基础文献；卷、页、年份与标识符按原文著录保留。

<a id="S0891"></a>

**Source:** p.53 S0891 · [原页](original.pdf#page=53)

**Original:** [16] C. Wang, J. Harrington, and J. Preskill, Annals of Physics 303, 31 (2003), http://arxiv.org/abs/ quant-ph/0207088.

**中文:** 原文著录信息：[16] C. Wang, J. Harrington, and J. Preskill, Annals of Physics 303, 31 (2003), http://arxiv.org/abs/ quant-ph/0207088.

**解读（阅读者补充）:** 表面码、拓扑量子计算及容错阈值的基础文献；卷、页、年份与标识符按原文著录保留。

<a id="S0892"></a>

**Source:** p.53 S0892 · [原页](original.pdf#page=53)

**Original:** [17] R. Raussendorf, J. Harrington, and K. Goyal, Annals of Physics 321, 2242 (2006), http://arxiv.org/abs/ quant-ph/0510135.

**中文:** 原文著录信息：[17] R. Raussendorf, J. Harrington, and K. Goyal, Annals of Physics 321, 2242 (2006), http://arxiv.org/abs/ quant-ph/0510135.

**解读（阅读者补充）:** 表面码、拓扑量子计算及容错阈值的基础文献；卷、页、年份与标识符按原文著录保留。

<a id="S0893"></a>

**Source:** p.53 S0893 · [原页](original.pdf#page=53)

**Original:** [18] R. Raussendorf and J. Harrington, Phys. Rev. Lett. 98, 190504 (2007), http://arxiv.org/abs/quant-ph/ 0610082.

**中文:** 原文著录信息：[18] R. Raussendorf and J. Harrington, Phys. Rev. Lett. 98, 190504 (2007), http://arxiv.org/abs/quant-ph/ 0610082.

**解读（阅读者补充）:** 表面码、拓扑量子计算及容错阈值的基础文献；卷、页、年份与标识符按原文著录保留。

<a id="S0894"></a>

**Source:** p.53 S0894 · [原页](original.pdf#page=53)

**Original:** [19] R. Raussendorf, J. Harrington, and K. Goyal, New Journal of Physics 9, 199 (2007), http://arxiv.org/abs/ quant-ph/0703143.

**中文:** 原文著录信息：[19] R. Raussendorf, J. Harrington, and K. Goyal, New Journal of Physics 9, 199 (2007), http://arxiv.org/abs/ quant-ph/0703143.

**解读（阅读者补充）:** 表面码、拓扑量子计算及容错阈值的基础文献；卷、页、年份与标识符按原文著录保留。

<a id="S0895"></a>

**Source:** p.53 S0895 · [原页](original.pdf#page=53)

**Original:** [20] A. G. Fowler, A. M. Stephens, and P. Groszkowski, Phys. Rev. A 80, 052312 (2009), http://arxiv.org/ abs/0803.0272.

**中文:** 原文著录信息：[20] A. G. Fowler, A. M. Stephens, and P. Groszkowski, Phys. Rev. A 80, 052312 (2009), http://arxiv.org/ abs/0803.0272.

**解读（阅读者补充）:** 表面码、拓扑量子计算及容错阈值的基础文献；卷、页、年份与标识符按原文著录保留。

<a id="S0896"></a>

**Source:** p.53 S0896 · [原页](original.pdf#page=53)

**Original:** [21] A. G. Fowler, D. S. Wang, and L. C. L. Hollenberg, Quant. Info. Comput. 11, 8 (2011), arXiv:quantph/1004.0255.

**中文:** 原文著录信息：[21] A. G. Fowler, D. S. Wang, and L. C. L. Hollenberg, Quant. Info. Comput. 11, 8 (2011), arXiv:quantph/1004.0255.

**解读（阅读者补充）:** 表面码、拓扑量子计算及容错阈值的基础文献；卷、页、年份与标识符按原文著录保留。

<a id="S0897"></a>

**Source:** p.53 S0897 · [原页](original.pdf#page=53)

**Original:** [22] D. S. Wang, A. G. Fowler, and L. C. L. Hollenberg, Phys. Rev. A 83, 020302(R) (2011), arXiv:quant-ph/1009.3686.

**中文:** 原文著录信息：[22] D. S. Wang, A. G. Fowler, and L. C. L. Hollenberg, Phys. Rev. A 83, 020302(R) (2011), arXiv:quant-ph/1009.3686.

**解读（阅读者补充）:** 表面码、拓扑量子计算及容错阈值的基础文献；卷、页、年份与标识符按原文著录保留。

<a id="S0898"></a>

**Source:** p.53 S0898 · [原页](original.pdf#page=53)

**Original:** [23] A. G. Fowler, A. C. Whiteside, and L. C. L. Hollenberg, Phys. Rev. Lett. 108, 180501 (2012), arXiv:1110.5133.

**中文:** 原文著录信息：[23] A. G. Fowler, A. C. Whiteside, and L. C. L. Hollenberg, Phys. Rev. Lett. 108, 180501 (2012), arXiv:1110.5133.

**解读（阅读者补充）:** 表面码、拓扑量子计算及容错阈值的基础文献；卷、页、年份与标识符按原文著录保留。

<a id="S0899"></a>

**Source:** p.53 S0899 · [原页](original.pdf#page=53)

**Original:** [24] G. Duclos-Cianci and D. Poulin, Physical Review Letters 104, 050504 (Feb. 2010), arXiv:quant-ph/0911.0581.

**中文:** 原文著录信息：[24] G. Duclos-Cianci and D. Poulin, Physical Review Letters 104, 050504 (Feb. 2010), arXiv:quant-ph/0911.0581.

**解读（阅读者补充）:** 拓扑码译码、阈值或自动化错误模型研究；题名仅在原文已有时翻译。

<a id="S0900"></a>

**Source:** p.53 S0900 · [原页](original.pdf#page=53)

**Original:** [25] G. Duclos-Cianci and D. Poulin, “A renormalization

**中文:** 原文著录信息：[25] G. Duclos-Cianci and D. Poulin, “A renormalization〔题名跨页，接下页〕

**解读（阅读者补充）:** 拓扑码译码、阈值或自动化错误模型研究；题名仅在原文已有时翻译。

<a id="P54"></a>
## 原PDF第54页


<a id="S0901"></a>

**Source:** p.54 S0901 · [原页](original.pdf#page=54)

**Original:** group decoding algorithm for topological quantum codes,” (Jun. 2010), arXiv:quant-ph/1006.1362.

**中文:** 原文著录信息：〔接上页参考文献25〕group decoding algorithm for topological quantum codes,” (Jun. 2010), arXiv:quant-ph/1006.1362.〔完整题名意为“拓扑量子码的重整化群译码算法”。〕

**解读（阅读者补充）:** 拓扑码译码、阈值或自动化错误模型研究；题名仅在原文已有时翻译。

<a id="S0902"></a>

**Source:** p.54 S0902 · [原页](original.pdf#page=54)

**Original:** [26] H. Bombin, R. S. Andrist, M. Ohzeki, H. G. Katzgraber, and M. A. Martin-Delgado, “Strong resilience of topological codes to depolarization,” (Feb. 2012), arXiv:quantph/1202.1852.

**中文:** 原文著录信息：[26] H. Bombin, R. S. Andrist, M. Ohzeki, H. G. Katzgraber, and M. A. Martin-Delgado, “Strong resilience of topological codes to depolarization（拓扑码对退极化噪声的强鲁棒性）,” (Feb. 2012), arXiv:quantph/1202.1852.

**解读（阅读者补充）:** 拓扑码译码、阈值或自动化错误模型研究；题名仅在原文已有时翻译。

<a id="S0903"></a>

**Source:** p.54 S0903 · [原页](original.pdf#page=54)

**Original:** [27] J. R. Wootton and D. Loss, “High threshold error correction for the surface code,” (Feb. 2012), arXiv:quantph/1202.4316.

**中文:** 原文著录信息：[27] J. R. Wootton and D. Loss, “High threshold error correction for the surface code（表面码的高阈值纠错）,” (Feb. 2012), arXiv:quantph/1202.4316.

**解读（阅读者补充）:** 拓扑码译码、阈值或自动化错误模型研究；题名仅在原文已有时翻译。

<a id="S0904"></a>

<a id="S0905"></a>

**Source:** p.54 S0904, S0905 · [原页](original.pdf#page=54)

**Original:** [28] A. G. Fowler, A. C. Whiteside, A. L. McInnes, and A. Rabbani, “Topological code Autotune,” (Feb. 2012), arXiv:quant-ph/1202.6111.

**中文:** 原文著录信息：[28] A. G. Fowler, A. C. Whiteside, A. L. McInnes, and A. Rabbani, “Topological code Autotune（拓扑码Autotune）,” (Feb. 2012), arXiv:quant-ph/1202.6111.

**解读（阅读者补充）:** 拓扑码译码、阈值或自动化错误模型研究；题名仅在原文已有时翻译。

<a id="S0906"></a>

**Source:** p.54 S0906 · [原页](original.pdf#page=54)

**Original:** [29] D. S. Wang, A. G. Fowler, C. D. Hill, and L. C. L. Hollenberg, Quant. Info. Comp. 10, 780 (2010), arXiv:0907.1708.

**中文:** 原文著录信息：[29] D. S. Wang, A. G. Fowler, C. D. Hill, and L. C. L. Hollenberg, Quant. Info. Comp. 10, 780 (2010), arXiv:0907.1708.

**解读（阅读者补充）:** 容错编码及相关体系结构文献；作者、刊名、卷页和年份均保留原始著录。

<a id="S0907"></a>

**Source:** p.54 S0907 · [原页](original.pdf#page=54)

**Original:** [30] H. Bombin, G. Duclos-Cianci, and D. Poulin, “Universal topological phase of 2D stabilizer codes,” (Mar. 2011), arXiv:quant-ph/1103.4606.

**中文:** 原文著录信息：[30] H. Bombin, G. Duclos-Cianci, and D. Poulin, “Universal topological phase of 2D stabilizer codes（二维稳定子码的普适拓扑相）,” (Mar. 2011), arXiv:quant-ph/1103.4606.

**解读（阅读者补充）:** 容错编码及相关体系结构文献；作者、刊名、卷页和年份均保留原始著录。

<a id="S0908"></a>

**Source:** p.54 S0908 · [原页](original.pdf#page=54)

**Original:** [31] A. J. Landahl, J. T. Anderson, and P. R. Rice, “Faulttolerant quantum computing with color codes,” (Aug. 2011), arXiv:quant-ph/1108.5738.

**中文:** 原文著录信息：[31] A. J. Landahl, J. T. Anderson, and P. R. Rice, “Faulttolerant quantum computing with color codes（用颜色码进行容错量子计算）,” (Aug. 2011), arXiv:quant-ph/1108.5738.

**解读（阅读者补充）:** 容错编码及相关体系结构文献；作者、刊名、卷页和年份均保留原始著录。

<a id="S0909"></a>

**Source:** p.54 S0909 · [原页](original.pdf#page=54)

**Original:** [32] P. Sarvepalli and R. Raussendorf, “Efficient Decoding of Topological Color Codes,” (Nov. 2011), arXiv:quantph/1111.0831.

**中文:** 原文著录信息：[32] P. Sarvepalli and R. Raussendorf, “Efficient Decoding of Topological Color Codes（拓扑颜色码的高效译码）,” (Nov. 2011), arXiv:quantph/1111.0831.

**解读（阅读者补充）:** 容错编码及相关体系结构文献；作者、刊名、卷页和年份均保留原始著录。

<a id="S0910"></a>

**Source:** p.54 S0910 · [原页](original.pdf#page=54)

**Original:** [33] K. M. Svore, D. P. DiVincenzo, and B. M. Terhal, Quantum Inf. Comput. 7, 297 (2007).

**中文:** 原文著录信息：[33] K. M. Svore, D. P. DiVincenzo, and B. M. Terhal, Quantum Inf. Comput. 7, 297 (2007).

**解读（阅读者补充）:** 容错编码及相关体系结构文献；作者、刊名、卷页和年份均保留原始著录。

<a id="S0911"></a>

**Source:** p.54 S0911 · [原页](original.pdf#page=54)

**Original:** [34] F. M. Spedalieri and V. P. Roychowdhury, Quantum Information & Computation 9, 666 (2009).

**中文:** 原文著录信息：[34] F. M. Spedalieri and V. P. Roychowdhury, Quantum Information & Computation 9, 666 (2009).

**解读（阅读者补充）:** 容错编码及相关体系结构文献；作者、刊名、卷页和年份均保留原始著录。

<a id="S0912"></a>

**Source:** p.54 S0912 · [原页](original.pdf#page=54)

**Original:** [35] V. Vedral, A. Barenco, and A. Ekert, Phys. Rev. A 54, 147 (Jul 1996), http://link.aps.org/doi/10.1103/ PhysRevA.54.147.

**中文:** 原文著录信息：[35] V. Vedral, A. Barenco, and A. Ekert, Phys. Rev. A 54, 147 (Jul 1996), http://link.aps.org/doi/10.1103/ PhysRevA.54.147.

**解读（阅读者补充）:** 用于量子算术、Shor算法电路和执行时间估算的参考资料。

<a id="S0913"></a>

**Source:** p.54 S0913 · [原页](original.pdf#page=54)

**Original:** [36] S. Beauregard, “Circuit for Shor’s algorithm using 2n+3 qubits,” (May 2002), arXiv:quant-ph/0205095.

**中文:** 原文著录信息：[36] S. Beauregard, “Circuit for Shor’s algorithm using 2n+3 qubits（使用2n+3个量子比特的Shor算法电路）,” (May 2002), arXiv:quant-ph/0205095.

**解读（阅读者补充）:** 用于量子算术、Shor算法电路和执行时间估算的参考资料。

<a id="S0914"></a>

**Source:** p.54 S0914 · [原页](original.pdf#page=54)

**Original:** [37] S. A. Cuccaro, T. G. Draper, S. A. Kutin, and D. P. Moulton, “A new quantum ripply-carry addition circuit,” (2004), arXiv:quant-ph/0410184.

**中文:** 原文著录信息：[37] S. A. Cuccaro, T. G. Draper, S. A. Kutin, and D. P. Moulton, “A new quantum ripply-carry addition circuit（一种新的量子行波进位加法电路）,” (2004), arXiv:quant-ph/0410184.

**解读（阅读者补充）:** 用于量子算术、Shor算法电路和执行时间估算的参考资料。

<a id="S0915"></a>

**Source:** p.54 S0915 · [原页](original.pdf#page=54)

**Original:** [38] C. Zalka, “Fast versions of Shor’s quantum factoring algorithm,” (Jun. 1998), arXiv:quant-ph/9806084.

**中文:** 原文著录信息：[38] C. Zalka, “Fast versions of Shor’s quantum factoring algorithm（Shor量子因数分解算法的快速版本）,” (Jun. 1998), arXiv:quant-ph/9806084.

**解读（阅读者补充）:** 用于量子算术、Shor算法电路和执行时间估算的参考资料。

<a id="S0916"></a>

**Source:** p.54 S0916 · [原页](original.pdf#page=54)

**Original:** [39] R. Van Meter, K. M. Itoh, and T. D. Ladd, “Architecture-Dependent Execution Time of Shor’s Algorithm,” (Jul. 2005), arXiv:quant-ph/0507023.

**中文:** 原文著录信息：[39] R. Van Meter, K. M. Itoh, and T. D. Ladd, “Architecture-Dependent Execution Time of Shor’s Algorithm（Shor算法中依赖体系结构的执行时间）,” (Jul. 2005), arXiv:quant-ph/0507023.

**解读（阅读者补充）:** 用于量子算术、Shor算法电路和执行时间估算的参考资料。

<a id="S0917"></a>

**Source:** p.54 S0917 · [原页](original.pdf#page=54)

**Original:** [40] A. Y. Kitaev, A. H. Shen, and M. N. Vyalyi, Classical and Quantum Computation (American Mathematical Society, Providence, RI, 2002).

**中文:** 原文著录信息：[40] A. Y. Kitaev, A. H. Shen, and M. N. Vyalyi, Classical and Quantum Computation（《经典与量子计算》） (American Mathematical Society, Providence, RI, 2002).

**解读（阅读者补充）:** 用于量子算术、Shor算法电路和执行时间估算的参考资料。

<a id="S0918"></a>

**Source:** p.54 S0918 · [原页](original.pdf#page=54)

**Original:** [41] A. G. Fowler(2012), unpublished.

**中文:** 原文著录信息：[41] A. G. Fowler(2012), 未发表。

**解读（阅读者补充）:** 未发表资料；正文及附录M的快速T门时间估算引用此条，原文没有提供可核验的论文题名或公开链接。

<a id="S0919"></a>

**Source:** p.54 S0919 · [原页](original.pdf#page=54)

**Original:** [42] P. W. Shor, Phys. Rev. A 52, 2493 (1995).

**中文:** 原文著录信息：[42] P. W. Shor, Phys. Rev. A 52, 2493 (1995).

**解读（阅读者补充）:** 量子纠错、经典匹配算法或表面码性能方面的参考文献；未增补原文缺失题名。

<a id="S0920"></a>

**Source:** p.54 S0920 · [原页](original.pdf#page=54)

**Original:** [43] J. Edmonds, Canad. J. Math. 17, 449 (1965).

**中文:** 原文著录信息：[43] J. Edmonds, Canad. J. Math. 17, 449 (1965).

**解读（阅读者补充）:** 量子纠错、经典匹配算法或表面码性能方面的参考文献；未增补原文缺失题名。

<a id="S0921"></a>

**Source:** p.54 S0921 · [原页](original.pdf#page=54)

**Original:** [44] J. Edmonds, J. Res. Nat. Bur. Standards 69B, 125 (1965).

**中文:** 原文著录信息：[44] J. Edmonds, J. Res. Nat. Bur. Standards 69B, 125 (1965).

**解读（阅读者补充）:** 量子纠错、经典匹配算法或表面码性能方面的参考文献；未增补原文缺失题名。

<a id="S0922"></a>

**Source:** p.54 S0922 · [原页](original.pdf#page=54)

**Original:** [45] A. G. Fowler, “Analytic asymptotic performance of topological codes,” (2012), arXiv:quant-ph/1208.1334.

**中文:** 原文著录信息：[45] A. G. Fowler, “Analytic asymptotic performance of topological codes（拓扑码渐近性能的解析研究）,” (2012), arXiv:quant-ph/1208.1334.

**解读（阅读者补充）:** 量子纠错、经典匹配算法或表面码性能方面的参考文献；未增补原文缺失题名。

<a id="S0923"></a>

**Source:** p.54 S0923 · [原页](original.pdf#page=54)

**Original:** [46] A. G. Fowler and S. J. Devitt, arXiv:1209.0510(2012).

**中文:** 原文著录信息：[46] A. G. Fowler and S. J. Devitt, arXiv:1209.0510(2012).

**解读（阅读者补充）:** 量子纠错、经典匹配算法或表面码性能方面的参考文献；未增补原文缺失题名。

<a id="S0924"></a>

**Source:** p.54 S0924 · [原页](original.pdf#page=54)

**Original:** [47] D. Gottesman, “The Heisenberg representation of quantum computers,” (2008), arXiv:quant-ph/9807006.

**中文:** 原文著录信息：[47] D. Gottesman, “The Heisenberg representation of quantum computers（量子计算机的Heisenberg表象）,” (2008), arXiv:quant-ph/9807006.

**解读（阅读者补充）:** 算符传播、量子力学基础或逻辑Hadamard方案的资料；用于理解正文的逻辑门推导。

<a id="S0925"></a>

**Source:** p.54 S0925 · [原页](original.pdf#page=54)

**Original:** [48] J. J. Sakurai, Modern Quantum Mechanics (Addison Wesley, 1994).

**中文:** 原文著录信息：[48] J. J. Sakurai, Modern Quantum Mechanics（《现代量子力学》） (Addison Wesley, 1994).

**解读（阅读者补充）:** 算符传播、量子力学基础或逻辑Hadamard方案的资料；用于理解正文的逻辑门推导。

<a id="S0926"></a>

**Source:** p.54 S0926 · [原页](original.pdf#page=54)

**Original:** [49] A. G. Fowler, “Low-overhead surface code logical H,” (2012), arXiv:quant-ph/1202.2369.

**中文:** 原文著录信息：[49] A. G. Fowler, “Low-overhead surface code logical H（低开销的表面码逻辑H门）,” (2012), arXiv:quant-ph/1202.2369.

**解读（阅读者补充）:** 算符传播、量子力学基础或逻辑Hadamard方案的资料；用于理解正文的逻辑门推导。

<a id="S0927"></a>

**Source:** p.54 S0927 · [原页](original.pdf#page=54)

**Original:** [50] A. M. Steane, Proc. R. Soc. Lond. A 452, 2551 (1996), quant-ph/9601029.

**中文:** 原文著录信息：[50] A. M. Steane, Proc. R. Soc. Lond. A 452, 2551 (1996), quant-ph/9601029.

**解读（阅读者补充）:** Steane编码和魔法态蒸馏的重要参考文献，与图32、33及附录L相关。

<a id="S0928"></a>

**Source:** p.54 S0928 · [原页](original.pdf#page=54)

**Original:** [51] S. Bravyi and A. Kitaev, Phys. Rev. A 71, 022316 (Feb 2005), http://link.aps.org/doi/10.1103/PhysRevA. 71.022316.

**中文:** 原文著录信息：[51] S. Bravyi and A. Kitaev, Phys. Rev. A 71, 022316 (Feb 2005), http://link.aps.org/doi/10.1103/PhysRevA. 71.022316.

**解读（阅读者补充）:** Steane编码和魔法态蒸馏的重要参考文献，与图32、33及附录L相关。

<a id="S0929"></a>

**Source:** p.54 S0929 · [原页](original.pdf#page=54)

**Original:** [52] I. Bloch, J. Dalibard, and W. Zwerger, Rev. Mod. Phys. 80, 885 (2008).

**中文:** 原文著录信息：[52] I. Bloch, J. Dalibard, and W. Zwerger, Rev. Mod. Phys. 80, 885 (2008).

**解读（阅读者补充）:** 冷原子、离子、半导体或超导量子计算物理实现的参考文献；对应第XVII节的平台讨论。

<a id="S0930"></a>

**Source:** p.54 S0930 · [原页](original.pdf#page=54)

**Original:** [53] I. Bloch, J. Dalibard, and S. Nascimbene, Nature Physics 8, 267 (2012).

**中文:** 原文著录信息：[53] I. Bloch, J. Dalibard, and S. Nascimbene, Nature Physics 8, 267 (2012).

**解读（阅读者补充）:** 冷原子、离子、半导体或超导量子计算物理实现的参考文献；对应第XVII节的平台讨论。

<a id="S0931"></a>

**Source:** p.54 S0931 · [原页](original.pdf#page=54)

**Original:** [54] D. Leibfried, R. Blatt, C. Monroe, and D. J. Wineland, Rev. Mod. Phys. 75, 281 (2003).

**中文:** 原文著录信息：[54] D. Leibfried, R. Blatt, C. Monroe, and D. J. Wineland, Rev. Mod. Phys. 75, 281 (2003).

**解读（阅读者补充）:** 冷原子、离子、半导体或超导量子计算物理实现的参考文献；对应第XVII节的平台讨论。

<a id="S0932"></a>

**Source:** p.54 S0932 · [原页](original.pdf#page=54)

**Original:** [55] R. Blatt and D. Wineland, Nature 453, 1008 (2008).

**中文:** 原文著录信息：[55] R. Blatt and D. Wineland, Nature 453, 1008 (2008).

**解读（阅读者补充）:** 冷原子、离子、半导体或超导量子计算物理实现的参考文献；对应第XVII节的平台讨论。

<a id="S0933"></a>

**Source:** p.54 S0933 · [原页](original.pdf#page=54)

**Original:** [56] D. Kielpinski, C. R. Monroe, and D. J. Wineland, Nature 417, 709 (2002).

**中文:** 原文著录信息：[56] D. Kielpinski, C. R. Monroe, and D. J. Wineland, Nature 417, 709 (2002).

**解读（阅读者补充）:** 冷原子、离子、半导体或超导量子计算物理实现的参考文献；对应第XVII节的平台讨论。

<a id="S0934"></a>

**Source:** p.54 S0934 · [原页](original.pdf#page=54)

**Original:** [57] M. A. Eriksson, M. Friesen, S. N. Coppersmith, R. Joynt, L. J. Klein, K. Slinker, C. Tahan, P. M. Mooney, J. O. Chu, and S. J. Koester, Quantum Information Processing 3, 133 (2004).

**中文:** 原文著录信息：[57] M. A. Eriksson, M. Friesen, S. N. Coppersmith, R. Joynt, L. J. Klein, K. Slinker, C. Tahan, P. M. Mooney, J. O. Chu, and S. J. Koester, Quantum Information Processing 3, 133 (2004).

**解读（阅读者补充）:** 冷原子、离子、半导体或超导量子计算物理实现的参考文献；对应第XVII节的平台讨论。

<a id="S0935"></a>

**Source:** p.54 S0935 · [原页](original.pdf#page=54)

**Original:** [58] Y. Makhlin, G. Sch¨on, and A. Shnirman, Rev. Mod. Phys. 73, 357 (2001).

**中文:** 原文著录信息：[58] Y. Makhlin, G. Sch¨on, and A. Shnirman, Rev. Mod. Phys. 73, 357 (2001).

**解读（阅读者补充）:** 冷原子、离子、半导体或超导量子计算物理实现的参考文献；对应第XVII节的平台讨论。

<a id="S0936"></a>

**Source:** p.54 S0936 · [原页](original.pdf#page=54)

**Original:** [59] M. H. Devoret and J. M. Martinis, Quantum Inf. Process. 3, 163 (2004).

**中文:** 原文著录信息：[59] M. H. Devoret and J. M. Martinis, Quantum Inf. Process. 3, 163 (2004).

**解读（阅读者补充）:** 冷原子、离子、半导体或超导量子计算物理实现的参考文献；对应第XVII节的平台讨论。

<a id="S0937"></a>

**Source:** p.54 S0937 · [原页](original.pdf#page=54)

**Original:** [60] J. Q. You and F. Nori, Physics Today 58, 42 (2005).

**中文:** 原文著录信息：[60] J. Q. You and F. Nori, Physics Today 58, 42 (2005).

**解读（阅读者补充）:** 冷原子、离子、半导体或超导量子计算物理实现的参考文献；对应第XVII节的平台讨论。

<a id="S0938"></a>

**Source:** p.54 S0938 · [原页](original.pdf#page=54)

**Original:** [61] J. Clarke and F. K. Wilhelm, Nature 453, 1031 (2008).

**中文:** 原文著录信息：[61] J. Clarke and F. K. Wilhelm, Nature 453, 1031 (2008).

**解读（阅读者补充）:** 冷原子、离子、半导体或超导量子计算物理实现的参考文献；对应第XVII节的平台讨论。

<a id="S0939"></a>

**Source:** p.54 S0939 · [原页](original.pdf#page=54)

**Original:** [62] R. J. Schoelkopf and S. M. Girvin, Nature 451, 664 (2008).

**中文:** 原文著录信息：[62] R. J. Schoelkopf and S. M. Girvin, Nature 451, 664 (2008).

**解读（阅读者补充）:** 冷原子、离子、半导体或超导量子计算物理实现的参考文献；对应第XVII节的平台讨论。

<a id="S0940"></a>

**Source:** p.54 S0940 · [原页](original.pdf#page=54)

**Original:** [63] D. P. DiVincenzo, Phys. Scr. T137, 014020 (2009).

**中文:** 原文著录信息：[63] D. P. DiVincenzo, Phys. Scr. T137, 014020 (2009).

**解读（阅读者补充）:** 冷原子、离子、半导体或超导量子计算物理实现的参考文献；对应第XVII节的平台讨论。

<a id="S0941"></a>

**Source:** p.54 S0941 · [原页](original.pdf#page=54)

**Original:** [64] H. Paik, D. I. Schuster, L. S. Bishop, G. Kirchmair, G. Catelani, A. P. Sears, B. R. Johnson, M. J. Reagor, L. Frunzio, L. I. Glazman, S. M. Girvin, M. H. Devoret, and R. J. Schoelkopf, Phys. Rev. Lett. 107, 240501 (Dec 2011), http://link.aps.org/doi/10. 1103/PhysRevLett.107.240501.

**中文:** 原文著录信息：[64] H. Paik, D. I. Schuster, L. S. Bishop, G. Kirchmair, G. Catelani, A. P. Sears, B. R. Johnson, M. J. Reagor, L. Frunzio, L. I. Glazman, S. M. Girvin, M. H. Devoret, and R. J. Schoelkopf, Phys. Rev. Lett. 107, 240501 (Dec 2011), http://link.aps.org/doi/10. 1103/PhysRevLett.107.240501.

**解读（阅读者补充）:** 超导系统实验文献；正文据此讨论当时的物理门速度及相干时间。

<a id="S0942"></a>

**Source:** p.54 S0942 · [原页](original.pdf#page=54)

**Original:** [65] M. Mariantoni, H. Wang, T. Yamamoto, M. Neeley, R. C. Bialczak, Y. Chen, M. Lenander, E. Lucero, A. D. O’Connell, D. Sank, M. Weides, J. Wenner, Y. Yin, J. Zhao, A. N. Korotkov, A. N. Cleland, and J. M. Martinis, Science 334, 61 (2011).

**中文:** 原文著录信息：[65] M. Mariantoni, H. Wang, T. Yamamoto, M. Neeley, R. C. Bialczak, Y. Chen, M. Lenander, E. Lucero, A. D. O’Connell, D. Sank, M. Weides, J. Wenner, Y. Yin, J. Zhao, A. N. Korotkov, A. N. Cleland, and J. M. Martinis, Science 334, 61 (2011).

**解读（阅读者补充）:** 超导系统实验文献；正文据此讨论当时的物理门速度及相干时间。

<a id="S0943"></a>

**Source:** p.54 S0943 · [原页](original.pdf#page=54)

**Original:** [66] R. Raussendorf, D. E. Browne, and H. J. Briegel, Phys. Rev. A 68, 022312 (Aug 2003), http://link.aps.org/ doi/10.1103/PhysRevA.68.022312.

**中文:** 原文著录信息：[66] R. Raussendorf, D. E. Browne, and H. J. Briegel, Phys. Rev. A 68, 022312 (Aug 2003), http://link.aps.org/ doi/10.1103/PhysRevA.68.022312.

**解读（阅读者补充）:** 测量驱动量子计算及副产物算符理论的参考文献，与附录F—I的软件Pauli帧处理相关。

## 中英文术语

| English / symbol | 中文 | 本文中的含义 |
|---|---|---|
| physical / logical qubit | 物理／逻辑量子比特 | 真实两能级系统／编码自由度 |
| data / measure qubit | 数据／测量量子比特 | 保存编码信息／辅助提取奇偶征兆 |
| stabilizer | 稳定子 | 彼此对易的Pauli乘积校验 |
| syndrome / detection event | 征兆／检测事件 | 校验结果／相邻轮结果的非预期变化 |
| quiescent state | 静止态 | 本文指稳定子测量确定的共同本征态，非硬件能量基态 |
| code distance d | 码距 | 最小非平凡逻辑Pauli串的权重 |
| threshold p_th | 错误门限 | 固定模型与译码下，增大码距开始改善逻辑性能的临界点 |
| p / P_L | 物理／逻辑错误概率 | 本文常按每电路步骤／每表面码周期计 |
| MWPM | 最小权完美匹配 | 为时空检测事件寻找较可能的错误链 |
| Pauli frame | Pauli帧 | 用经典记录追踪已知纠正，而不立即施加物理脉冲 |
| byproduct operator | 副产物算符 | 随机测量结果对应的已知逻辑纠正标签 |
| X-cut / Z-cut | X切割／Z切割逻辑比特 | 通过停用对应类型稳定子形成的孔洞编码 |
| braid / code deformation | 编织／码形变 | 改变孔洞路径或校验区域以实现逻辑变换 |
| lattice surgery | 晶格手术 | 后续比较工作中的码片合并与分裂操作 |
| Clifford / non-Clifford | Clifford／非Clifford | 将Pauli群映回自身的门／超出该门群的资源 |
| state injection / distillation | 态注入／态蒸馏 | 把目标态引入编码／消耗多份低纯度态生成高纯度态 |
| Y辅助态 / A辅助态 | Y辅助态／A辅助态 | 相位π/2的稳定子态／相位π/4的非Clifford资源态 |
| g,e / 0,1 | 基态、激发态／计算基 | 原文采用g,e；解读常以0,1说明对应关系 |
| Y=ZX | 本文的实矩阵Y | 原文与−iσ_y的等式有符号疑点，详见解读 |


## 阅读提示

正文之后的[详细解读](analysis.md)系统讨论稳定子秩、时空译码、码距标度、Pauli帧、孔洞移动、编织CNOT、辅助态蒸馏与资源预算。[相关工作](related_work.md)给出13项可核验来源。原文疑点见[校核说明](translation_notes.md)。