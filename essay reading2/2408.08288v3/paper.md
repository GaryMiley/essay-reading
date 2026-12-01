# 采用单独光学寻址和非破坏性读出的通用中性原子量子计算机

A universal neutral-atom quantum computer with individual optical addressing and non-destructive readout

A. G. Radnaev∗¹, W. C. Chung∗¹, D. C. Cole∗¹, D. Mason∗¹, T. G. Ballance⁴, M. J. Bedalov², D. A. Belknap², M. R. Berman¹, M. Blakely², I. L. Bloomfield¹, P. D. Buttler¹, C. Campbell³, A. Chopinaud⁴, E. Copenhaver¹, M. K. Dawes¹, S. Y. Eubanks¹, A. J. Friss¹, D. M. Garcia¹, J. Gilbert¹, M. Gillette², P. Goiporia³, P. Gokhale³, J. Goldwin², D. Goodwin², T. M. Graham⁵, CJ Guttormsson¹, G. T. Hickman¹, L. Hurtley², M. Iliev¹, E. B. Jones¹, R. A. Jones¹, K. W. Kuper¹, T. B. Lewis¹, M. T. Lichtman², F. Majdeteimouri¹, J. J. Mason², J. K. McMaster¹, J. A. Miles², P. T. Mitchell¹, J. D. Murphree², N. A. Neff-Mallon², T. Oh¹, V. Omole³, C. Parlo Simon¹, N. Pederson², M. A. Perlin³, A. Reiter¹, R. Rines³, P. Romlow², A. M. Scott¹, D. Stiefvater¹, J. R. Tanner¹, A. K. Tucker¹, I. V. Vinogradov¹, M. L. Warter¹, M. Yeo¹, M. Saffman²,⁵, and T. W. Noel†¹

原稿标注 August 2024 ｜ [arXiv:2408.08288v3](https://arxiv.org/abs/2408.08288v3)，2025-01-19 修订 ｜ 正式发表 [PRX Quantum 6, 030334 (2025)](https://doi.org/10.1103/66s8-jj18)

## 章节目录

- [摘要](#H001)
- [1 引言](#H002)
- [2 单独光学寻址的中性原子架构](#H003)
- [3 量子处理器的实现与表征](#H004)
- [4 非破坏性态选择读出](#H005)
- [5 展望](#H006)
- [参考文献](#H007)
- [6 方法](#H008)
- [6.1 量子处理单元](#H009)
- [6.2 冷却与态制备](#H010)
- [6.3 $R_Z(\phi)$ 门的基准测试](#H011)
- [6.4 CZ 门校准](#H012)
- [6.5 CZ 门基准测试](#H013)
- [6.6 CZ 基准测试模拟](#H014)
- [6.7 扫描光束寻址中的光学串扰及其缓解](#H015)
- [6.7.1 光学串扰对纠缠门误差的影响](#H016)
- [6.7.2 光学串扰对旁观比特的影响](#H017)
- [6.8 NDSSR 的实现](#H018)
- [6.8.1 NDSSR 序列与优化](#H019)
- [6.8.2 判别保真度建模](#H020)
- [6.8.3 重复测量对采样速率的提升](#H021)
- [6.9 致谢](#H022)
- [6.10 作者贡献](#H023)
- [6.11 数据可用性](#H024)
- [6.12 利益冲突](#H025)

## PDF 页码目录

印刷页码与 PDF 文件页序一致。跨页段落共用锚点，无正文的图版页指向该页图版。

[1](#pdf-page-1) · [2](#pdf-page-2) · [3](#pdf-page-3) · [4](#pdf-page-4) · [5](#pdf-page-5) · [6](#pdf-page-6) · [7](#pdf-page-7) · [8](#pdf-page-8) · [9](#pdf-page-9) · [10](#pdf-page-10) · [11](#pdf-page-11) · [12](#pdf-page-12) · [13](#pdf-page-13) · [14](#pdf-page-14) · [15](#pdf-page-15) · [16](#pdf-page-16) · [17](#pdf-page-17) · [18](#pdf-page-18) · [19](#pdf-page-19) · [20](#pdf-page-20) · [21](#pdf-page-21) · [22](#pdf-page-22) · [23](#pdf-page-23) · [24](#pdf-page-24)

## 公式索引

[1](#E001) · [2](#E002) · [3](#E003) · [4](#E004) · [5](#E005) · [6](#E006) · [7](#E007)

## 作者与机构

- 1 · Infleqtion, Boulder, CO, USA ｜ Infleqtion，美国科罗拉多州博尔德
- 2 · Infleqtion, Madison, WI, USA ｜ Infleqtion，美国威斯康星州麦迪逊
- 3 · Infleqtion, Chicago, IL, USA ｜ Infleqtion，美国伊利诺伊州芝加哥
- 4 · Infleqtion UK, Oxford, UK ｜ Infleqtion UK，英国牛津
- 5 · Department of Physics, University of Wisconsin-Madison, Madison, WI, USA. ｜ 威斯康星大学麦迪逊分校物理系，美国威斯康星州麦迪逊

<a id="H001"></a>
## 摘要 ｜ Abstract

**Source:** PDF p.1 · H001

<a id="pdf-page-1"></a>
<a id="S001"></a>

**Source:** PDF p.1 · S001

**Original:** Quantum computers must achieve large-scale, fault-tolerant operation to deliver on their promise of transformational processing power [[1](#R001)–[4](#R004)]. This will require thousands or millions of high-fidelity quantum gates and similar numbers of qubits [[5](#R005)]. Demonstrations using neutral-atom qubits trapped and manipulated by lasers have shown that this modality can provide high two-qubit gate (CZ) fidelities and scalable operation [[6](#R006)–[13](#R013)]. However, the gates in these demonstrations are driven by lasers that do not resolve individual qubits, with universal computation enabled by physical mid-circuit shuttling of the qubits. This relatively slow operation may greatly extend runtimes for useful, large-scale computation. Here we demonstrate a universal neutral-atom quantum computer with gate rates limited by optical switching times, rather than shuttling, by individually addressing tightly focused laser beams at an array of single atoms. We achieve CZ fidelity of 99.35(4)% and local single-qubit $R_{Z}$ gate fidelity of 99.902(8)%. Moreover, we demonstrate non-destructive readout of alkali-atom qubits with 0.9(3)% loss, which boosts operational speed. This technique also enables us to measure a state-of-the-art CZ fidelity of 99.73(3)% when excluding atom-loss events, which may be mitigated through erasure conversion. Our results represent a critical step towards large-scale, fault-tolerant neutral-atom quantum computers that can execute computations on practical timescales.

**中文:** 量子计算机要兑现带来变革性算力的承诺，就必须实现大规模容错运行 [[1](#R001)–[4](#R004)]。这需要数千乃至数百万次高保真量子门操作，以及数量相近的量子比特 [[5](#R005)]。以激光俘获并操控中性原子量子比特的实验已表明，这一技术路线可以实现高保真的双量子比特门（CZ）和可扩展运行 [[6](#R006)–[13](#R013)]。不过，这些实验用来驱动量子门的激光无法分辨单个量子比特，通用计算依靠在线路运行期间实际搬运量子比特。搬运相对缓慢，可能显著延长实用的大规模计算所需的时间。在这里，我们将紧聚焦的激光束逐个对准单原子阵列，展示了一台通用中性原子量子计算机，其门速率由光学切换时间决定，摆脱了搬运速度的限制。CZ 门保真度达到 99.35(4)%，局域单比特 $R_Z$ 门保真度达到 99.902(8)%。我们还展示了碱金属原子量子比特的非破坏性读出，原子丢失率为 0.9(3)%，从而提高了运行速度。借助这项技术，排除原子丢失事件后测得的 CZ 保真度达到当时领先的 99.73(3)%。原子丢失造成的误差有望通过擦除转换缓解。这些成果向能够在实用时间内执行计算的大规模容错中性原子量子计算机迈出了重要一步。

<a id="H002"></a>
## 1 引言 ｜ 1 Introduction

**Source:** PDF p.1 · H002

<a id="pdf-page-2"></a>
<a id="S002"></a>

**Source:** PDF p.1–2 · S002

**Original:** Quantum computers promise to reduce computational energy consumption and solve classically expensive or intractable problems in a range of fields including material science, machine learning, security, chemistry, energy, finance, medicine, and pharmaceutical development [[1](#R001)–[4](#R004), [14](#R014)–[18](#R018)]. Recent analyses suggest that realization of practical utility will require fault-tolerant operation [[5](#R005)]. This in turn requires quantum error correction (QEC), which comes with large overhead in the number of qubits and requires high one- and two-qubit quantum gate fidelities. The field’s progress along this path has entered a phase of experimental demonstrations [[7](#R007), [12](#R012), [13](#R013), [19](#R019)–[21](#R021)]. Among the diverse modalities proposed for large-scale fault-tolerant quantum computation [[22](#R022)], the neutral-atom approach is one of the most promising candidates and has become a leader in the combination of qubit count, universal gate-based circuit operation, connectivity, and quantum error correction [[7](#R007), [12](#R012), [13](#R013), [23](#R023), [24](#R024)]. The rapid progress of neutral atoms for quantum computing can be attributed to the combination of naturally identical qubits; long coherence times due to decoupling from the environment [[25](#R025)]; switchable qubit interaction strengths across 12 orders of magnitude [[26](#R026)]; sub-microsecond, high-fidelity, scalable gates [[6](#R006), [11](#R011), [27](#R027)]; and the ability to trap and manipulate large, dense, multi-dimensional qubit arrays [[23](#R023), [28](#R028), [29](#R029)], as was recently highlighted in demonstrations of error-corrected logical qubits [[7](#R007), [12](#R012), [13](#R013)].

**中文:** 量子计算机有望降低计算能耗，并求解材料科学、机器学习、安全、化学、能源、金融、医学和药物开发等领域中经典计算代价高昂或难以处理的问题 [[1](#R001)–[4](#R004), [14](#R014)–[18](#R018)]。近期分析认为，要获得实际效用，就需要实现容错运行 [[5](#R005)]。这又要求使用量子纠错（QEC），代价是大量额外的量子比特，并对单比特门和双比特门的保真度提出较高要求。这一研究方向已进入实验演示阶段 [[7](#R007), [12](#R012), [13](#R013), [19](#R019)–[21](#R021)]。在为大规模容错量子计算提出的不同技术路线中 [[22](#R022)]，中性原子是最有潜力的候选之一，在量子比特数量、通用门线路运行、连接性和量子纠错的综合表现上居于领先地位 [[7](#R007), [12](#R012), [13](#R013), [23](#R023), [24](#R024)]。这一技术进展迅速，得益于几个因素：原子量子比特天然全同，与环境隔离因而相干时间长 [[25](#R025)]，比特间的相互作用强度可在 12 个数量级内切换 [[26](#R026)]，可实现亚微秒、高保真且可扩展的量子门 [[6](#R006), [11](#R011), [27](#R027)]，还可俘获和操控大型、密集、多维的比特阵列 [[23](#R023), [28](#R028), [29](#R029)]。近期对经纠错的逻辑量子比特的演示也体现了这些优势 [[7](#R007), [12](#R012), [13](#R013)]。

<a id="N001"></a>

**Source:** PDF p.1 · N001

**Original:** * These authors contributed equally to preparation of the manuscript.

**中文:** * 这些作者为稿件准备作出了同等贡献。

<a id="N002"></a>

**Source:** PDF p.1 · N002

**Original:** † Corresponding author tom.noel@infleqtion.com

**中文:** † 通讯作者：tom.noel@infleqtion.com

<a id="S003"></a>

**Source:** PDF p.2 · S003

**Original:** Two architectural approaches have emerged for neutral-atom quantum processors. One [[7](#R007), [12](#R012), [13](#R013)] relies on simultaneously shuttling multiple qubits to and from a single, dedicated zone for implementing gates. This allows flexible qubit connectivity and avoids the need for near-diffraction-limited addressing beams but increases compilation complexity [[30](#R030)] and limits gate rates (number of gates per unit of time within a circuit) due to constraints on the speed of atom movement[[31](#R031)]. High gate rates are important for maintaining practical computation times, particularly in light of the physical qubit count and gate depth overheads required for fault-tolerant operation. An alternative approach [[24](#R024)] keeps the qubits stationary and addresses them individually with steerable laser beams, enabling gate rates limited only by optical switching, which is inherently faster than atom movement. This stationary qubit approach poses challenges for achieving high gate fidelities and does not natively support all-to-all connectivity, but it offers the promise of faster circuits, in direct support of long-term fault-tolerant operations [[32](#R032)]. Here, we present a full-stack neutral-atom quantum computer using gates based on individual optical addressing instead of atom motion. Overcoming the challenges specific to this architecture, we achieve entangling gate fidelity of 99.35(4)%, already exceeding QEC thresholds for certain codes [[33](#R033)–[36](#R036)]. Our results open the door to faster approaches for fault-tolerant operation that exclusively use individual optical addressing of stationary qubits, or that combine this with some atom shuttling to optimize execution of error-corrected circuits. We further advance the state-of-the-art by incorporating non-destructive qubit readout, enabling faster computations through qubit re-use.

**中文:** 中性原子量子处理器出现了两条架构路线。一种 [[7](#R007), [12](#R012), [13](#R013)] 将多个量子比特同时搬入或搬出同一专用门操作区。这样既可灵活连接量子比特，也省去了近衍射极限的寻址光束，但增加了编译复杂度 [[30](#R030)]。原子的移动速度也限制了门速率，即线路中单位时间可执行的门数 [[31](#R031)]。要让计算用时保持在实用范围内，较高的门速率很重要，尤其是考虑到容错运行对物理比特数量和门深度的额外需求。另一种方法 [[24](#R024)] 使量子比特保持不动，用可转向的激光束逐一寻址，因此门速率只受光学切换限制，切换本身就比原子搬运快。这种固定比特方案在实现高保真门方面面临挑战，原生也无法提供全连接，但有望缩短线路运行时间，直接为长程的容错运行提供支持 [[32](#R032)]。我们在这里展示一台全栈中性原子量子计算机，以逐原子光学寻址来实现门操作。克服这一架构特有的困难后，纠缠门保真度达到 99.35(4)%，已超过某些纠错码的 QEC 阈值 [[33](#R033)–[36](#R036)]。这些结果为更快的容错运行提供了路径，可以完全依赖固定比特的单独光学寻址，也可以配合一定的原子搬运来优化纠错线路。我们还引入了非破坏性量子比特读出，使量子比特得以复用，从而进一步加快计算。

<a id="H003"></a>
## 2 单独光学寻址的中性原子架构 ｜ 2 A neutral-atom architecture with individual optical addressing

**Source:** PDF p.3 · H003

<a id="pdf-page-3"></a>
<a id="S004"></a>

**Source:** PDF p.3 · S004

**Original:** Building on prior work [[24](#R024)], we present a full-stack neutral-atom quantum computer using an individual optical addressing architecture. Arbitrary quantum circuits can be submitted via the cloud, where they are compiled[¹](#N003) into a universal native gate set consisting of global microwave $R(\theta,\phi)$ rotations, arbitrary local $R_{Z}(\phi)$ rotations, and nearest-neighbor controlled-Z (CZ) gates. The qubits are optically trapped Cs atoms, with $\ket{0}$ and $\ket{1}$ encoded in the $\ket{F=3,m_{F}=0}$ and $\ket{F=4,m_{F}=0}$ clock states of the ground state hyperfine manifold, respectively. The atoms are trapped out of a cold atomic beam[²](#N004), cooled, and rearranged by an optical tweezer to form a defect-free array. [Fig. 1](#F001) illustrates a 24-qubit computational array alongside 12 reservoir atoms, formed in a 1064 nm tweezer array (see Methods [Sec. 6.1](#H009)). After state preparation via optical pumping, arbitrary circuits are implemented with microwave and laser pulses, followed by non-destructive state-selective readout (NDSSR) of the qubit state. During this readout the qubits remain trapped in the optical tweezers with high probability, allowing re-initialization and re-use of the same atomic array for the next shot (see [Sec. 4](#H005)). After the requested number of measurements is collected, circuit results are returned to the user. Throughout this process feed-forward stabilization is applied to background electric and magnetic fields, and lasers are stabilized on various timescales using both optical power measurements and atom-based signals.

**中文:** 在先前工作 [[24](#R024)] 的基础上，我们展示了一台采用单独光学寻址架构的全栈中性原子量子计算机。用户可以通过云端提交任意量子线路，编译[¹](#N003)为通用原生门集，包括全局微波 $R(\theta,\phi)$ 旋转、任意局域 $R_{Z}(\phi)$ 旋转和最近邻受控 Z（CZ）门。量子比特由光学俘获的铯原子组成，$\ket{0}$ 和 $\ket{1}$ 分别编码在基态超精细多重态的钟态 $\ket{F=3,m_{F}=0}$ 和 $\ket{F=4,m_{F}=0}$ 中。原子从冷原子束[²](#N004)中俘获，经冷却后由光镊重排为无缺陷阵列。[图 1](#F001) 展示了 1064 nm 光镊阵列中的 24 个计算比特和 12 个储备原子（见方法[第 6.1 节](#H009)）。光抽运完成态制备后，用微波和激光脉冲执行任意线路，再对比特态作非破坏性态选择读出（NDSSR）。读出期间，比特以高概率留在光镊中，因此可以重新初始化，并在下一次测量中复用同一原子阵列（见第 4 节）。采集完用户要求的测量次数后，即返回线路结果。整个过程中采用前馈控制稳定背景电场和磁场，并用光功率测量及原子信号在不同时间尺度上稳定激光。

> **解读 · 原生门集如何实现局域通用性**
>
> 全局 $X$、$Y$ 型旋转与逐点 $Z$ 旋转可以合成单比特控制。以理想瞬时脉冲为例，先作全局 $R_x(\pi/2)$，选择一个比特施加局域 $R_Z(\phi)$，最后作反号全局旋转。这一共轭把选中位置的 $Z$ 轴转到赤道面，未寻址位置上的两次全局旋转相消。结合局域 $Z$ 可作单比特欧拉分解，再配合连通邻接图上的 CZ 得到通用性。编译中实现远端逻辑作用仍需路由或额外硬件连接。

<a id="F001"></a>

**Source:** PDF p.2 · F001 · C001 · [正文位置](#S004)

<a id="C001"></a>

![图 1](assets/figures/F001.webp)

**Original caption:** [Figure 1](#F001): **System overview.** **a,** Image of array of Cs atoms, trapped in a glass cell. **b,** Locally addressed $R_{Z}(\phi)$ (beam shown in blue) and CZ (beams show in purple) gates are applied via beams propagating perpendicular to the atom plane. Microwave-based global $R(\theta,\phi)$ gates (labeled GR) address the entire array. **c,** Layout of key lasers implementing trapping and gates. Rydberg excitation is implemented by counter-propagating 459 nm (blue) and 1040 nm (red) lasers. Rydberg illumination for control and target qubits are sourced from separate pulse shaping systems (labeled A and B). An optical tweezer array (1064 nm) is generated via AODs and combined with the 1040 nm light. Readout fluorescence is collected and imaged on an electron-multiplying CCD (EMCCD). **d,** Atomic levels and addressing fields, including lasers for two-photon Rydberg excitation, readout, and optical pumping (OP). Rydberg beams are circularly polarized ($\sigma^{+}$ and $\sigma^{-}$ for 459 nm and 1040 nm, respectively). Rydberg blockade shift denoted by $V$.

**中文图注:** [图 1](#F001)：**系统概览。a，**玻璃真空腔内俘获的铯原子阵列图像。**b，**局域寻址的 $R_{Z}(\phi)$ 门（蓝色光束）和 CZ 门（紫色光束）由垂直于原子平面传播的光束施加。基于微波的全局 $R(\theta,\phi)$ 门（标记为 GR）作用于整个阵列。**c，**用于俘获和施加量子门的主要激光布局。里德堡激发采用反向传播的 459 nm（蓝色）和 1040 nm（红色）激光。控制比特和目标比特的里德堡照明分别来自独立的脉冲整形系统（标记为 A 和 B）。用声光偏转器（AOD）产生 1064 nm 光镊阵列并与 1040 nm 光合束。读出荧光由电子倍增 CCD（EMCCD）收集成像。**d，**原子能级与寻址场，包括用于双光子里德堡激发、读出和光抽运（OP）的激光。里德堡光束采用圆偏振（459 nm 为 $\sigma^{+}$，1040 nm 为 $\sigma^{-}$）。里德堡阻塞引起的能移记为 $V$。

<a id="N003"></a>

**Source:** PDF p.3 · N003

**Original:** ¹ via Infleqtion Superstaq [[37](#R037)]

**中文:** ¹ 通过 Infleqtion Superstaq [[37](#R037)]

<a id="N004"></a>

**Source:** PDF p.3 · N004

**Original:** ² Infleqtion PICAS

**中文:** ² Infleqtion PICAS

<a id="S005"></a>

**Source:** PDF p.3 · S005

**Original:** Unique to this system is the dual-beamline optical design supporting laser-based local $R_{Z}(\phi)$ rotations and CZ gates. The former requires application of 459 nm light to a single atom, and the latter requires simultaneous application of 459 nm and 1040 nm light to a pair of atoms to drive two-photon Rydberg excitation. To implement these gates, we send each laser through a sequence of three acousto-optic devices: one for pulse shaping and two for beam steering. The pulsed and steered beams are then focused to nearly diffraction-limited spots on the atom array (see [Fig. 1](#F001)). Using both direct optical measurements and atom-based beam profiling, we confirm that our 459 and 1040 beams are focused to spot sizes of 2.8 $\mu\rm m$ and 3.0 $\mu\rm m$ ($1/e^{2}$ intensity radii) in the atom plane. Critically, these spots are smaller than the atom spacing of 6 $\mu\rm m$, allowing us to address all qubits individually. With this approach, we can alternate between CZ and local $R_{Z}(\phi)$ gates (on select target qubits) with a timescale limited only by the beam-steering devices. Our current acousto-optic deflectors (AODs) used as beam-steering devices can be re-aimed with a timescale of 2 $\mu\rm s$. In future devices, driving AODs with multi-tone RF signals and/or combining AODs with spatial light modulators (SLMs) can enable fast, individually addressed gates on multiple qubits simultaneously [[38](#R038)]. With this approach our individual-addressing architecture supports parallel gate operations while maintaining high gate rates.

**中文:** 这套系统的特点是采用双光路设计来实现激光驱动的局域 $R_{Z}(\phi)$ 旋转和 CZ 门。前者用 459 nm 光照射单个原子，后者则同时以 459 nm 和 1040 nm 光照射一对原子，驱动双光子里德堡激发。每束激光依次通过三个声光器件，其中一个用于脉冲整形，另外两个用于光束转向。经过脉冲整形和转向的光束在原子阵列上聚焦到近衍射极限的光斑（见[图 1](#F001)）。直接光学测量和基于原子的光束测量都表明，459 nm 和 1040 nm 光束在原子平面上的光斑半径分别为 2.8 和 3.0 $\mu\mathrm{m}$，按强度降至峰值的 $1/e^{2}$ 定义。两者均小于 6 $\mu\mathrm{m}$ 的原子间距，因而可以单独寻址所有比特。这种方法可以在选定比特上交替实施 CZ 和局域 $R_Z(\phi)$ 门，速度仅受光束转向器件限制。目前用于转向的声光偏转器（AOD）改瞄的时间尺度为 2 $\mu\mathrm{s}$。未来可用多频射频信号驱动 AOD，或将 AOD 与空间光调制器（SLM）结合，也可同时采用两者，以实现对多个比特的快速并行寻址 [[38](#R038)]。这样，单独寻址架构就能在保持高门速率的同时支持并行门操作。

<a id="S006"></a>

**Source:** PDF p.3 · S006

**Original:** A practical consideration for this individual addressing design is the crosstalk that can occur from residual beam intensity reaching a neighboring atom. For instance, given our beam waists, one predicts 0.03% intensity reaching neighboring qubits. In practice, we find crosstalk intensities up to ${\sim}10$x higher, likely due to optical aberrations. We provide a thorough discussion of the implications of this crosstalk in Methods [Sec. 6.7](#H015), and summarize the results here. One effect of this crosstalk is residual light reaching spectator atoms not participating in the gate. For our current parameters, we estimate that this produces an error contribution smaller than $10^{-4}$ per gate. Moreover, it is a predictable unitary error that can be compiled away [[37](#R037)]. The other important impact of crosstalk is on the entangling gate itself, where interference between the control and target illumination can significantly perturb the gate dynamics. However, we find that this error contribution can be made negligible by ensuring that the fields interfere at a frequency much higher than the Rabi frequency of the Rydberg excitation. We design our addressing system to satisfy this requirement. For each wavelength, we branch the single source laser into two fully independent beam-shaping and beam-steering paths (labeled A and B in [Fig. 1](#F001)). Thus, in a CZ gate, the Rydberg laser light reaching the control and target qubits have disparate acousto-optic frequency shifts, resulting in controllable crosstalk beatnote frequencies in the range $0-30$ MHz (see Methods [Sec. 6.7](#H015)). This dual-beamline system enables our processor to tolerate greater crosstalk intensity at higher array density, achieving higher blockade strength, while still addressing qubits individually and minimizing the impact of crosstalk on neighboring atoms.

**中文:** 单独寻址设计中的一个实际问题是残余光照到邻近原子时会产生串扰。按光束腰计算，预计邻近比特处的相对光强为 0.03%。实际串扰强度最高约为这一数值的 10 倍，原因可能是光学像差。方法[第 6.7 节](#H015)详细讨论了这种串扰的影响，这里概述其结果。一方面，残余光会到达未参与门操作的旁观原子。在当前参数下，估计这一影响给每个门引入的误差小于 $10^{-4}$，且属于可预测的幺正误差，可在编译时消除 [[37](#R037)]。另一方面，串扰也影响纠缠门本身。控制比特和目标比特的照明相互干涉，可能显著扰动门动力学。不过，只要干涉频率远高于里德堡激发的拉比频率，这一误差贡献就可以忽略。我们的寻址系统为满足这一条件而设计。对每个波长，将同一光源分成两条完全独立的光束整形和转向路径（[图 1](#F001) 中的 A 和 B）。因此在 CZ 门中，到达控制与目标比特的里德堡激光具有不同的声光频移，使串扰拍频可以在 $0–30$ MHz 范围内调节（见方法[第 6.7 节](#H015)）。双光路系统使处理器在阵列更密集、阻塞更强时仍可容忍更高的串扰光强，同时保持逐比特寻址，并减小串扰对邻原子的影响。

> **解读 · 两个串扰机制的量纲**
>
> 高斯光束按 $I(r)/I(0)=\exp[-2(r/w)^2]$ 衰减。当 $r=6\,\mu\mathrm m$、$w=3\,\mu\mathrm m$，得到 $\exp(-8)\approx0.034\%$。旁观比特的静态光移与这一强度比例成正比。两个相干场在目标原子处干涉时，光强交叉项则按场幅而非单独的串扰功率计，并随两场频率差振荡。较高拍频可以平均掉快速振荡项，静态光移和其他噪声仍需分别估算。

<a id="H004"></a>
## 3 量子处理器的实现与表征 ｜ 3 Quantum processor implementation and characterization

**Source:** PDF p.3 · H004

<a id="pdf-page-4"></a>
<a id="S007"></a>

**Source:** PDF p.3–4 · S007

**Original:** Optically trapped Cesium atoms offer a ground-state hyperfine clock qubit with excellent coherence properties. We find a trap vacuum lifetime of 26(2) s, limited by background gas collisions. Raman sideband cooling is used to produce an atom temperature of 2.6(3) $\mu$K, as indicated by both release-recapture measurements[[39](#R039)] and a Doppler-limited $T_{2}^{*}=15(1)$ $\mu s$ for the ground-Rydberg qubit. This temperature alone would permit a clock-qubit coherence time of about 42 ms[[40](#R040)]. In practice we measure $T_{2}^{*}=12.7(5)$ ms, and we attribute this additional decoherence to magnetic field shot-to-shot fluctuation of ${\sim}1$ mG at our bias of 11.15 G, as supported by measurements of $T_{2}^{*}<1\,\text{ms}$ on magnetically sensitive hyperfine transitions. By concatenating repeated XY8 dynamical decoupling sequences, we can extend $T_{2}$ beyond the capability of our hardware to accurately measure it—our best estimate is 2.8 s, with a 97% confidence interval lower bound of 128 ms.

**中文:** 光学俘获的铯原子可用基态超精细钟跃迁编码量子比特，相干性优异。测得的真空俘获寿命为 26(2) s，主要受背景气体碰撞限制。通过拉曼边带冷却，原子温度降至 2.6(3) $\mu$K。这一温度由释放再俘获测量 [[39](#R039)] 和基态–里德堡量子比特受多普勒效应限制的相干时间 $T_{2}^{*}=15(1)$ $\mu\mathrm{s}$ 共同指示。仅就温度而言，钟态量子比特的相干时间可达约 42 ms [[40](#R040)]。实测 $T_2^*=12.7(5)$ ms。作者认为额外的退相干来自 11.15 G 偏置场下、不同实验轮次间约 1 mG 的磁场波动，磁敏感超精细跃迁上测得的 $T_{2}^{*}<1\,\text{ms}$ 也支持这一解释。串接重复的 XY8 动力学解耦序列后，$T_2$ 长到超出硬件的准确测量能力。最佳估计为 2.8 s，97% 置信区间的下限为 128 ms。

<a id="S008"></a>

**Source:** PDF p.4 · S008

**Original:** Our single-qubit gate set consists of global $R(\theta,\phi)$ (GR) and local $R_{Z}(\phi)$ rotations. The former are implemented via a uniform pulsed microwave field resonant with the magnetically insensitive qubit $\ket{0}\rightarrow\ket{1}$ transition. The duration and phase of the pulse determines $\theta$ and $\phi$, respectively. [Fig. 2a](#F002) illustrates Rabi oscillations driven by this microwave field. With this system, we have reached Rabi rates as high as $\Omega_{\mathrm{GR}}=2\pi\times 120$ kHz, enabling an $R(\pi,\phi)$ gate time of 4.1 $\mu$s. We characterize the full set of GR Cliffords across a 24-qubit system using randomized benchmarking ([Fig. 2c](#F002), e), and find an average fidelity of 99.980%, with an ensemble standard deviation of 0.003% and a typical fit uncertainty of 0.004%.

**中文:** 单比特门集由全局 $R(\theta,\phi)$（GR）旋转和局域 $R_Z(\phi)$ 旋转组成。全局门通过均匀的脉冲微波场实现，微波与对磁场不敏感的 $\ket{0}\rightarrow\ket{1}$ 跃迁共振。脉冲持续时间和相位分别决定 $\theta$ 和 $\phi$。[图 2a](#F002) 给出微波场驱动的拉比振荡。该系统的拉比频率最高达到 $\Omega_{\mathrm{GR}}=2\pi\times120$ kHz，可在 4.1 $\mu$s 内施加 $R(\pi,\phi)$ 门。用随机基准测试对 24 比特系统中的整套 GR Clifford 门作了表征（[图 2c](#F002)、e）。平均保真度为 99.980%，系综标准差为 0.003%，典型拟合不确定度为 0.004%。

<a id="F002"></a>

**Source:** PDF p.4 · F002 · C002 · [正文位置](#S008)

<a id="C002"></a>

![图 2](assets/figures/F002.webp)

**Original caption:** [Figure 2](#F002): **Single-qubit gates.** **a,** Rabi oscillations driven by a global microwave field. **b,** Ramsey oscillations from local qubit $R_{Z}(\phi)$ control. Error bars in (a, b) represent projection noise. **c, d,** Randomized benchmarking results for global $R(\theta,\phi)$ and local $R_{Z}(\phi)$ gates, respectively. Each point is an average over multiple random circuits (10 per depth for $R(\theta,\phi)$ and 5 per depth for $R_{Z}(\phi)$ ), with error bar given by standard error of the mean. **e,** Randomized benchmarking results, plotted as cumulative distribution function (CDF) of 24-qubit (or 1-qubit) results. For 24-qubit results, gates are applied to each of the 24 qubits in each circuit. For the single qubit results, the reported uncertainty is the benchmarking fit uncertainty. For the 24-qubit results, the reported uncertainty is the ensemble standard deviation.

**中文图注:** [图 2](#F002)：**单比特门。a，**全局微波场驱动的拉比振荡。**b，**局域 $R_Z(\phi)$ 控制得到的拉姆齐振荡。图 (a, b) 的误差棒表示投影噪声。**c、d，**分别为全局 $R(\theta,\phi)$ 门和局域 $R_Z(\phi)$ 门的随机基准测试结果。每个点取多个随机线路的平均值，全局门每个深度 10 条线路，局域门每个深度 5 条，误差棒为均值标准误。**e，**随机基准测试结果，以 24 比特（或单比特）结果的累积分布函数（CDF）表示。对 24 比特的结果，每条线路都对所有 24 个量子比特施加门。单比特结果的报告不确定度来自基准拟合，24 比特结果的不确定度为系综标准差。

<a id="pdf-page-5"></a>
<a id="S009"></a>

**Source:** PDF p.4–5 · S009

**Original:** Local $R_{Z}(\phi)$ rotations are implemented via the differential light shift arising from a locally addressed, 459 nm laser beam that off-resonantly addresses the transition from $\ket{1}$ to the $7P_{1/2}$ excited state with a detuning $\Delta$ from the $7P_{1/2}$ center of mass. [Fig. 2b](#F002) presents Ramsey measurements of a differential light shift of $2\pi\times 2$ MHz, enabling an $R_{Z}(\pi)$ gate time of 250 ns. We characterize $R_{Z}(\phi)$ fidelity for two values of $\Delta$ using interleaved randomized benchmarking (IRB), with rotation angles sampled uniformly over $[0,2\pi)$ (see Methods [Sec. 6.3](#H011)). We first characterize the full 24-qubit array with $\Delta/2\pi=885$ MHz (and, incidentally, a reduced $R_{Z}(\phi)$ rate of $2\pi\times 720$ kHz). This characterization uses a maximum IRB depth of $200$ $R_{Z}(\phi)$ gates per qubit, which entails redirecting the beam-steering AODs $4800$ times in a 15 ms circuit. We find an average $R_{Z}(\phi)$ fidelity of 99.76%, with an ensemble standard deviation of 0.03% ([Fig. 2e](#F002)). To properly account for the difference between leakage and true depolarization, the fidelity calculation includes an estimate of the scattering error due to non-zero population of the $7P_{1/2}$ intermediate state (Methods [Sec. 6.3](#H011)). Our observed $R_{Z}(\phi)$ error is dominated by this scattering, which can be suppressed by using larger detuning. Indeed, changing $\Delta/2\pi$ to $-2.1$ GHz (and operating with an $R_{Z}(\phi)$ rate of $2\pi\times 2$ MHz), we measure, for a single qubit, a higher $R_{Z}(\phi)$ fidelity of 99.902(8)% (see [Fig. 2d](#F002)). The residual error of 0.098(1)% is largely explained by the remaining leakage probability of 0.066% and laser pulse energy fluctuation.

**中文:** 局域 $R_Z(\phi)$ 旋转利用局域寻址的 459 nm 激光束产生的差分光移。该激光以失谐方式驱动 $\ket{1}$ 到 $7P_{1/2}$ 激发态的跃迁，失谐量 $\Delta$ 相对于 $7P_{1/2}$ 能级重心定义。[图 2b](#F002) 的拉姆齐测量表明差分光移为 $2\pi\times2$ MHz，对应的 $R_Z(\pi)$ 门时间为 250 ns。我们在两个 $\Delta$ 值下用交插随机基准测试（IRB）表征 $R_Z(\phi)$ 的保真度，旋转角从 $[0,2\pi)$ 均匀抽样（见方法[第 6.3 节](#H011)）。先以 $\Delta/2\pi=885$ MHz 测量整个 24 比特阵列，此时 $R_Z(\phi)$ 旋转速率也降至 $2\pi\times720$ kHz。IRB 最大深度是每个比特施加 200 个 $R_Z(\phi)$ 门，需要在一条 15 ms 线路内让光束转向 AOD 改瞄 4800 次。测得平均保真度为 99.76%，系综标准差为 0.03%（[图 2e](#F002)）。为了区分泄漏与真正的去极化，保真度计算纳入了由 $7P_{1/2}$ 中间态非零布居导致的散射误差估计（方法[第 6.3 节](#H011)）。观测到的 $R_Z(\phi)$ 门误差主要来自这种散射，增大失谐可抑制它。将 $\Delta/2\pi$ 调至 $-2.1$ GHz 并以 $2\pi\times2$ MHz 的速率运行时，单个比特的 $R_Z(\phi)$ 门保真度提高到 99.902(8)%（[图 2d](#F002)）。剩余的 0.098(1)% 误差主要可用 0.066% 的残余泄漏概率和激光脉冲能量波动解释。

> **解读 · 局域 $Z$ 旋转的计时**
>
> 失谐光主要改变 $\ket1$ 相对 $\ket0$ 的能量。若差分光移在方脉冲内恒定，则旋转角的大小为 $|\phi|=|\delta_{\mathrm{LS}}|t$。取 $|\delta_{\mathrm{LS}}|=2\pi\times2\,\mathrm{MHz}$，$\pi$ 相位用时 250 ns。正文的 99.902(8)% 是较大红失谐下单比特结果，原先 24 比特阵列的 99.76% 来自另一失谐和较慢旋转。

<a id="S010"></a>

**Source:** PDF p.5 · S010

**Original:** Our quantum processor implements the two-qubit controlled-Z (CZ) gate, which, combined with arbitrary single-qubit rotations, is sufficient for universal quantum computation. The gate is based on simultaneous excitation of the control and target qubits to a Rydberg state, where blockade interactions provide inter-qubit coupling. In particular, we use two-photon excitation (459 nm + 1040 nm) to couple the $\ket{1}$ state to the $\ket{69S_{1/2},m_{j}=-1/2}$ Rydberg level. The single-photon intensities are defined by the $\Delta/2\pi=-2.1$ GHz detuning from the $7P_{1/2}$ intermediate state, the $2\pi\times 2$ MHz light shift applied to the qubit by the 459 nm laser and the $\Omega=2\pi\times 3$ MHz Rabi frequency of Rydberg excitation ([Fig. 3a](#F003)). We measure a blockade interaction energy of $2\pi\hbar\times 10.3(1)$ MHz ([Fig. 3b](#F003)). We implement an approximation of the time-optimal Rydberg CZ gate [[27](#R027)] using a pulse of duration 7.85/$\Omega$ = 416 ns with a sinusoidal phase profile (implemented via electro-optic modulation of the 1040 nm beam; see measured phase profile in [Fig. 3c](#F003)). The full CZ gate consists of this phase-modulated Rydberg pulse followed by single-qubit phase corrections to produce the canonical gate. We first calibrate the uncorrected gate, using a cost function that is insensitive to the single-qubit phases [[6](#R006)] ([Fig. 3d](#F003)), then calibrate the phase corrections (see Methods [Sec. 6.4](#H012)). Note that this gate modulation is implemented upstream of the beam-steering AODs, so our individual-addressing architecture does not impose any extra calibration overhead for this protocol.

**中文:** 处理器实现了双量子比特受控 Z（CZ）门，与任意单比特旋转结合即可实现通用量子计算。CZ 门同时把控制和目标比特耦合到里德堡态，由阻塞相互作用提供比特间耦合。具体用 459 nm 和 1040 nm 的双光子激发把 $\ket{1}$ 耦合到 $\ket{69S_{1/2},m_j=-1/2}$ 里德堡能级。对于单光子光强，相关工作参数是相对于 $7P_{1/2}$ 中间态的失谐 $\Delta/2\pi=-2.1$ GHz、459 nm 激光造成的比特光移 $2\pi\times2$ MHz，以及里德堡激发的拉比频率 $\Omega=2\pi\times3$ MHz（[图 3a](#F003)）。测得阻塞相互作用能为 $2\pi\hbar\times10.3(1)$ MHz（[图 3b](#F003)）。我们以一个时长为 $7.85/\Omega=416$ ns、相位呈正弦变化的脉冲，近似实现时间最优里德堡 CZ 门 [[27](#R027)]。相位由 1040 nm 光束上的电光调制实现，实测曲线见[图 3c](#F003)。完整 CZ 门先施加经相位调制的里德堡脉冲，再作单比特相位校正以获得标准门。校准时先通过对单比特相位不敏感的代价函数 [[6](#R006)] 优化未校正的门（[图 3d](#F003)），再校准相位校正（方法[第 6.4 节](#H012)）。这种调制在光束转向 AOD 上游完成，因此单独寻址架构不会给该方案增加额外的校准开销。

> **解读 · 阻塞作用如何变成条件相位**
>
> 双原子输入为 $\ket{11}$ 时，两个原子都可受激，双激发 $\ket{RR}$ 的能量则因里德堡相互作用偏移。相位调制要使各分支尽量回到计算子空间，同时产生相位组合 $\phi_{11}-\phi_{10}-\phi_{01}+\phi_{00}=\pi$（模 $2\pi$）。这一组合在单比特相位校正下不变。脉冲时长用角频率计算，$7.85/(2\pi\times3\,\mathrm{MHz})\approx416\,\mathrm{ns}$，这是相位调制脉冲本身的时长。

<a id="F003"></a>

**Source:** PDF p.6 · F003 · C003 · [正文位置](#S010)

<a id="C003"></a>

![图 3](assets/figures/F003.webp)

**Original caption:** [Figure 3](#F003): **Characterization of CZ gates.** **a,** Rabi oscillations between $\ket{1}$ and $\ket{R}$, at a rate of $2\pi\times 3$ MHz. **b,** Rydberg spectroscopy, measured while a neighboring atom is already in the Rydberg state. Decreased qubit $\ket{1}$ population indicates simultaneous excitation to the Rydberg state, which is only possible when the excitation is detuned (x-axis) by the Rydberg blockade. Error bars in (a, b) represent projection noise. **c,** Phase profile of 1040 nm optical pulse used in the CZ gate, measured using optical heterodyne interferometry. **d,** Circuit used as cost function for CZ gate optimization. Global $R(\theta,\phi=0)$ gates denoted as $X_{\theta}$. **e,** Circuits used for characterization of CZ gates include a main block of $(N-3)$ pairs of alternating Haar-random global SU(2) gates and CZ gates, as well as an inversion operation (consisting of three CZ gates and four global rotation gates $R_{i}$) and a padding circuit that reduces the spurious impact of $R(\theta,\phi)$ errors on extracted CZ fidelity. For circuits with $N=0$ the “Main” and “Inversion” blocks are omitted entirely. **f,** Observed probability to retain both atoms as a function of the number of CZ gates ($N$) in the circuit, along with the fit used to extract the retention probability. Decay is fit to an asymptote of zero. **g,** Observed probability to obtain the expected state-selective measurement outcome, given that both atoms were retained, as a function of the number of CZ gates in the circuit, along with the extracted cycle polarization. Decay is fit to an asymptote of 25%. Data in **f, g** are obtained from sequential NDSSR (**g**) and occupancy readout (**f**) measurements on the same quantum state. Each point is obtained as an average over between 18 and 48 circuits (183 total circuits in dataset), with an error bar corresponding to standard error of the mean.

**中文图注:** [图 3](#F003)：**CZ 门表征。a，**$\ket{1}$ 与 $\ket{R}$ 之间的拉比振荡，频率为 $2\pi\times3$ MHz。**b，**在邻近原子已处于里德堡态时测得的里德堡光谱。量子比特 $\ket{1}$ 布居降低表示两个原子同时被激发为里德堡态，只有当激发失谐（横轴）补偿了里德堡阻塞能移时才可能发生。图 (a, b) 的误差棒表示投影噪声。**c，**用于 CZ 门的 1040 nm 光脉冲相位曲线，通过光学外差干涉测得。**d，**用作 CZ 门优化代价函数的线路。全局 $R(\theta,\phi=0)$ 门记为 $X_\theta$。**e，**CZ 门的表征线路包含主模块、逆转操作和填充线路。主模块由 $(N-3)$ 对交替施加的 Haar 随机全局 SU(2) 门和 CZ 门组成。逆转操作含三个 CZ 门和四个全局旋转门 $R_i$。填充线路用于减小 $R(\theta,\phi)$ 误差对所提取 CZ 保真度的干扰。$N=0$ 的线路完全省去主模块和逆转模块。**f，**双原子留存概率随线路中 CZ 门数 $N$ 的变化，以及用于提取留存概率的拟合。衰减的渐近值设为零。**g，**在两个原子均留存的条件下，获得预期态选择测量结果的概率随 CZ 门数的变化，以及提取的循环极化。衰减的渐近值设为 25%。**f、g** 的数据来自在同一量子态上依次进行的 NDSSR（**g**）和占据读出（**f**）。每个数据点取 18 至 48 条线路的平均值，数据集共 183 条线路，误差棒表示均值标准误。

<a id="S011"></a>

**Source:** PDF p.5 · S011

**Original:** We characterize our CZ gates using randomized benchmarking circuits in which CZ gates alternate with global single-qubit gates (see [Fig. 3e](#F003)). Symmetric benchmarking is discussed in detail in Ref. [[41](#R041)], and approaches similar to ours were used in Refs. [[6](#R006), [8](#R008), [42](#R042)]. This approach has limitations; for example, swap errors go completely undetected, and it strictly only characterizes the performance of the gate on a subset of two-qubit input states. Nevertheless, it is known to perform well given the error profile of neutral-atom platforms. To validate application of the approach to our gate, we perform density matrix simulations of our benchmarking procedure using a realistic microscopic error model for the gate (see Methods [Sec. 6.6](#H014)) and find agreement between the fidelity extracted from benchmarking and the true underlying gate fidelity, reproducing findings from prior applications of the technique [[6](#R006), [42](#R042)].

**中文:** 用 CZ 门和全局单比特门交替排列的随机基准测试线路表征 CZ 门（[图 3e](#F003)）。文献 [[41](#R041)] 详述了对称基准测试，文献 [[6](#R006), [8](#R008), [42](#R042)] 采用了类似方法。它有一定局限。例如，交换误差完全无法被检测到，且严格来说只表征门在一部分双比特输入态上的表现。不过，对于中性原子平台的典型误差，这种方法已知表现良好。为验证它适用于我们的门，我们用一套符合实际的微观门误差模型，对基准测试过程进行了密度矩阵模拟（见方法[第 6.6 节](#H014)）。基准测试提取的保真度与模型给出的真实门保真度相符，复现了先前运用这一技术所得的结论 [[6](#R006), [42](#R042)]。

> **解读 · [图 3e](#F003) 的对称基准覆盖哪些态**
>
> 同一单比特旋转作用于两条量子线时，算符为 $U\otimes U$，它与交换算符对易。从 $\ket{00}$ 出发，理想线路留在对称子空间，交换在该子空间上等同恒等。填充门数用于控制随深度变化的单比特误差。用该结果代表一般两比特输入时，要依赖[第 6.6 节](#H014)针对实际误差结构的验证。

<a id="S012"></a>

**Source:** PDF p.5 · S012

**Original:** [Figure 3](#F003) presents CZ benchmarking results for a single pair of atoms. In these circuits single-qubit phase corrections are implemented via a combination of local $R_{Z}(\phi)$ and virtual phase shifts to the local oscillator, as in Ref. [[43](#R043)]. Because we characterize a single qubit pair, the beam-steering AODs are statically driven throughout the control sequence. By following each NDSSR measurement immediately with an occupancy measurement, we are able to separately characterize the two-atom survival probability ($R=99.62(3)$% per gate) and cycle polarization ($P=99.67(4)$%). Combining these with a model-based estimate of the leakage probability (see Methods [Sec. 6.5](#H013)), we extract a CZ fidelity of $99.35(4)$%. The leading physical mechanisms contributing to the observed $0.65$% CZ gate error are leakage due to the finite lifetime of the $7P_{1/2}$ intermediate state, leakage and loss due to the finite lifetime of the Rydberg level, and shot-to-shot intensity fluctuations of the Rydberg laser beams. We estimate the contribution from optical crosstalk to CZ error to be $\lesssim 0.1$% in our current configuration, with a straightforward path to further reduction (see Methods [Sec. 6.7](#H015)).

**中文:** [图 3](#F003) 给出单对原子的 CZ 门基准测试结果。在线路中，参照文献 [[43](#R043)]，用局域 $R_Z(\phi)$ 和对本地振荡器的虚拟相移相结合来实现单比特相位校正。由于只表征一对比特，光束转向 AOD 在整个控制序列中保持固定驱动。每次 NDSSR 后立即测量占据情况，就可以分别表征双原子存活概率 $R=99.62(3)\%$（每门）和循环极化 $P=99.67(4)\%$。结合由模型估计的泄漏概率（方法[第 6.5 节](#H013)），提取的 CZ 门保真度为 99.35(4)%。观测到 0.65% 的 CZ 门误差，主要物理来源是 $7P_{1/2}$ 中间态的有限寿命造成的泄漏、里德堡能级的有限寿命造成的泄漏和丢失，以及里德堡激光强度在不同实验轮次间的波动。估计当前配置下光学串扰给 CZ 门带来的误差为 $\lesssim0.1\%$，并有直接可行的途径进一步降低（方法[第 6.7 节](#H015)）。

<a id="S013"></a>

**Source:** PDF p.5 · S013

**Original:** NDSSR allows us to filter the data based on atom retention and calculate a post-selected CZ fidelity of 99.73(3)% (see Methods [Sec. 6.5](#H013)). This ${\sim}0.38$% atom loss error arises from population that remains in a Rydberg state at the end of the gate, as indicated by separate measurements that show that loss from the temporary extinction of the tweezers during the gate is negligible. Atom loss error may be converted to erasure through a leakage-detection measurement in which an ancilla becomes entangled with the presence/absence of an atom in a qubit state (rather than its logical state) [[44](#R044), [45](#R045)], enabling the use of erasure-specific techniques to achieve improved correction performance [[46](#R046)].

**中文:** 借助 NDSSR，可按原子是否留存来筛选数据，计算得到的后选择 CZ 门保真度为 99.73(3)%（见方法[第 6.5 节](#H013)）。约 0.38% 的原子丢失误差来自门结束时仍在里德堡态的布居。另一项独立测量表明，门操作中暂时关闭光镊导致的丢失可忽略。原子丢失误差有望通过泄漏检测转换成擦除。具体来说，让辅助比特与原子是否处在量子比特态空间这一信息纠缠，同时保留其逻辑态不被区分 [[44](#R044), [45](#R045)]，这样就可用专门处理擦除的技术改善纠错性能 [[46](#R046)]。

> **解读 · 三项百分比来自不同的测量**
>
> [图 3](#F003) 的 99.35(4)% 含 CZ 门引起的丢失。99.73(3)% 来自同一基准数据按留存筛选并用模型估计泄漏。0.9(3)% 是第 4 节单次读出的态平均丢失率。后选择保真度衡量保留子集，擦除转换还要求在纠错线路中识别出故障位置，并让解码器利用该标记。

<a id="H005"></a>
## 4 非破坏性态选择读出 ｜ 4 Non-destructive State Selective Readout

**Source:** PDF p.6 · H005

<a id="pdf-page-6"></a>
<a id="pdf-page-7"></a>
<a id="S014"></a>

**Source:** PDF p.6–7 · S014

**Original:** While neutral-atom platforms have demonstrated significant improvements in gate fidelity and qubit count scaling that make neutral atoms a leading modality for quantum computing, there has been relatively less emphasis on their shot rate. Non-circuit operations such as atom loading and arrangement are expected to be a non-negligible part of the total operation time for measurement schemes based on destructive readout; a non-destructive readout scheme with repetitive measurements can significantly increase shot rate by amortizing the cost of these non-circuit operations and can enable mid-circuit measurements for fault-tolerant operation.

**中文:** 中性原子平台的门保真度和可扩展比特数已显著改善，成为领先的量子计算路线之一，但实验采样速率受到的关注相对较少。采用破坏性读出时，原子加载和排列等线路以外的操作预计将占用不可忽略的总时长。能重复测量的非破坏性读出方案可把这些开销分摊到多次测量中，从而显著提高采样速率，也可以为容错运行提供线路中途测量。

<a id="S015"></a>

**Source:** PDF p.7 · S015

**Original:** We implement the non-destructive state detection method demonstrated in Ref. [[47](#R047)] with a few critical improvements (see Methods 6.8). During the state detection sequence, qubit state $|1\rangle$ is optically pumped to the stretched state $\ket{F=4,m_{F}=4}$, where we can detect fluorescence from the closed $\ket{F=4,m_{F}=4}\rightarrow\ket{F^{\prime}=5,m_{F}^{\prime}=5}$ transition, while $\ket{0}$ remains dark. By strategically alternating between illumination with trap light and readout light, we mitigate the deleterious effects of excited state light shift and dipole force fluctuations, and we reach a state-averaged loss rate of $0.9(3)\%$ (1.0(4)% for the bright state and 0.8(3)% for the dark state) while achieving bright-dark discrimination fidelity of 99.6(2)% with 6 ms of camera exposure time. The imaging performance and the state-discrimination fidelity of the readout scheme is analyzed from a large dataset of images of the diagnostic site pair used for CZ benchmarking analysis collected during state preparation and measurement (SPAM) characterization experiments, each of which prepares all qubits to be in $|1\rangle$ (bright) or $|0\rangle$ (dark) ([Fig. 4](#F004)). The raw state-discrimination fidelity without state preparation or atom loss correction is 97.7(5)%, limited by bright state detection error of 3.1(7)% and dark state detection error of 1.6(5)%. Note that state preparation error, which includes failure to optically pump into $|F=4,m_{F}=4\rangle$ during Raman sideband cooling and failure to coherently transfer $|F=4,m_{F}=4\rangle$ to $|F=4,m_{F}=0\rangle$ using microwave pulses (see [Sec. 6.2](#H010)), is distributed across both types of state detection errors. The shot rate enhancement from repetitive non-destructive measurements depends on the quantum circuit being run, especially on the number of CZ gates as they can induce small atom loss. For an example circuit, we chose the preparation of a 15-qubit Greenberger–Horne–Zeilinger (GHZ) within a 24-qubit array, which contains 14 CZ gates. We recorded an average of 8.2(2) Hz shot rate for the example circuit compared to an estimated single-measurement shot rate of ${\sim}3$ Hz (see [Sec. 6.8.3](#H021)). These experiments were performed before the integration of Raman sideband cooling, which adds additional time to each measurement that cannot be amortized (see Methods [Fig. 10](#F010)).

**中文:** 我们在文献 [[47](#R047)] 演示的非破坏性态探测方法上做了几项关键改进（方法[第 6.8 节](#H018)）。探测期间，量子比特态 $|1\rangle$ 被光抽运至伸展态 $\ket{F=4,m_{F}=4}$，利用闭合跃迁 $\ket{F=4,m_{F}=4}\rightarrow\ket{F^{\prime}=5,m_{F}^{\prime}=5}$ 探测荧光，$\ket{0}$ 则保持为暗态。交替施加俘获光和读出光，能够缓解激发态光移和偶极力波动的不利影响。在 6 ms 相机曝光时间下，态平均丢失率为 0.9(3)%（亮态 1.0(4)%，暗态 0.8(3)%），亮暗态判别保真度为 99.6(2)%。读出成像性能和态判别保真度用一组大规模图像数据分析，数据来自 CZ 基准分析所用诊断位点对的 SPAM 表征实验，每次将所有比特制备在 $|1\rangle$（亮）或 $|0\rangle$（暗）（[图 4](#F004)）。未经态制备或原子丢失校正的原始态判别保真度为 97.7(5)%，受 3.1(7)% 的亮态检测误差与 1.6(5)% 的暗态检测误差限制。这里的态制备误差分布在两种检测误差中，包括拉曼边带冷却时未能光抽运到 $|F=4,m_{F}=4\rangle$，以及微波脉冲未能将 $|F=4,m_{F}=4\rangle$ 相干转移到 $|F=4,m_{F}=0\rangle$（见[第 6.2 节](#H010)）。重复非破坏性测量能把采样速率提高多少，取决于所运行的量子线路，尤其取决于可能造成少量原子丢失的 CZ 门个数。示例线路在 24 比特阵列中用 14 个 CZ 门制备 15 比特 Greenberger–Horne–Zeilinger（GHZ）态，平均采样速率为 8.2(2) Hz，估计的单次测量方案速率约为 3 Hz（见[第 6.8.3 节](#H021)）。这些实验是在加入拉曼边带冷却之前进行的。边带冷却会增加每次测量无法分摊的时间开销（方法[图 10](#F010)）。

> **解读 · 读出保真度与吞吐量**
>
> 99.6(2)% 来自对光电子计数分布重叠的模型估计，97.7(5)% 是包含制备和丢失的原始判别值。采样速率的提升来自一个加载周期内多次复用原子。8.2(2) Hz 是特定 GHZ 线路的实测值，约 3 Hz 是根据单测量方案估计的对照。实验发生在加入拉曼边带冷却前，且门与读出条件见[第 6.8.3 节](#H021)。

<a id="pdf-page-8"></a>
<a id="F004"></a>

**Source:** PDF p.8 · F004 · C004 · [正文位置](#S015)

<a id="C004"></a>

![图 4](assets/figures/F004.webp)

**Original caption:** [Figure 4](#F004): **Non-destructive state-selective readout.** NDSSR signal distribution from 43 repetitions of SPAM characterization experiment. Each experiment executes two circuits - empty circuit and circuit with single $R(\pi,0)$ gate - with approximately 600 shots each, resulting in approximately 25800 camera frames for each circuit. The turquoise-colored distribution describes the signals where atoms are expected to be in a bright state ($|F=4\rangle$) and the purple-colored distribution describes the signals for a dark state ($|F=3\rangle$). The samples for each distribution come from the deterministically loaded diagnostic site pair used for CZ gate fidelity benchmarking. Photo-electron counts for each site were calculated from the raw EMCCD camera analog-digital units using nominal EM gain and pre-amplifier gain. Each quadrant of the plane defined by NDSSR and post-NDSSR photo-electron counts contains two text labels showing total counts from $|F=4\rangle$ preparation and measurement experiment (turquoise) and counts from $|F=3\rangle$ preparation and measurement experiment (purple). **a,** Sampled probability distribution of photo-electron counts for bright and dark states. The dashed black line denotes the discrimination threshold that yields discrimination fidelity of 99.6(2)%. The shaded areas under the distributions on both sides of the discrimination threshold denote signals associated with state detection error. Depumping and atom loss during the NDSSR process and microwave pulse infidelity during state transfer from the stretched state to the bright qubit state give rise to bright state detection error of 3.1(7)%, which is reduced to 2.6(7)% when atom loss is post-selected out. The dark state detection error of 1.6(5)% is believed to be a combination of (partial) state preparation error and $F=3\rightarrow F=4$ repumping during imaging from residual leakage of repump laser intensity. The middle inset shows a single NDSSR measurement of a four-qubit GHZ state realized in the 24-qubit array. **b,** NDSSR and post-NDSSR occupancy readout photo-electron counts. The bright state atom loss rate is 1.0(4)% and the dark state atom loss rate is 0.8(3)%. The atom loss rates and state detection errors and their uncertainties provided are the means and standard deviation of their measured values for the 43 SPAM characterization experiments that comprise the dataset.

**中文图注:** [图 4](#F004)：**非破坏性态选择读出。**NDSSR 信号分布来自 43 次重复的态制备与测量（SPAM）表征实验。每次实验执行一条空线路和一条只有一个 $R(\pi,0)$ 门的线路，每条线路约采样 600 次，因此每条线路约有 25,800 帧图像。青绿色分布表示原子预期处于亮态 $|F=4\rangle$ 时的信号，紫色分布表示预期处于暗态 $|F=3\rangle$ 时的信号。每个分布的样本均来自确定性加载的诊断位点对，该位点对也用于 CZ 门保真度基准测试。各位点的光电子计数由 EMCCD 相机的原始模数单位换算，采用标称的电子倍增增益和前置放大增益。由 NDSSR 和后续读出的光电子计数构成的平面上，每个象限都标有两组总计数，青绿色对应 $|F=4\rangle$ 的制备和测量，紫色对应 $|F=3\rangle$。**a，**亮态和暗态的光电子计数抽样概率分布。黑色虚线为判别阈值，对应 99.6(2)% 的判别保真度。阈值两侧分布下方的阴影区域对应误判信号。NDSSR 中的退抽运和原子丢失，以及从伸展态转到亮比特态时的微波脉冲误差，共同造成 3.1(7)% 的亮态检测误差。后选择排除丢失事件后，该误差降为 2.6(7)%。1.6(5)% 的暗态检测误差被认为来自部分态制备误差，以及成像时再抽运激光的残余光强造成的 $F=3\rightarrow F=4$ 再抽运。中间的插图给出对 24 比特阵列中制备的四比特 GHZ 态作一次 NDSSR 的结果。**b，**NDSSR 和其后占据读出的光电子计数。亮态原子丢失率为 1.0(4)%，暗态为 0.8(3)%。所给丢失率、态检测误差及其不确定度分别对应数据集中 43 次 SPAM 表征实验测量值的均值和标准差。

<a id="S016"></a>

**Source:** PDF p.7 · S016

**Original:** The non-destructive readout method for alkali atomic species demonstrated in this work provides the starting point for repetitive mid-circuit readout of ancilla qubits in dual-alkali-species-based logical qubit architectures. The atom loss rate can be further reduced by using shorter exposure times and advanced camera image binarization algorithms that work at low photon counts [[48](#R048)]. The depumping error during imaging can be improved with technical improvements in polarization purity and with microwave-assisted state-selective repumping during imaging [[49](#R049)].

**中文:** 本文展示的碱金属原子非破坏性读出，为双碱金属原子种类的逻辑比特架构中辅助比特的重复线路中途读出提供了起点。缩短曝光时间并采用在低光子计数下也能工作的相机图像二值化算法，可进一步降低原子丢失率 [[48](#R048)]。提高偏振纯度，并在成像期间使用微波辅助的态选择再抽运，可以减少成像时的退抽运误差 [[49](#R049)]。

<a id="H006"></a>
## 5 展望 ｜ 5 Outlook

**Source:** PDF p.7 · H006

<a id="S017"></a>

**Source:** PDF p.7 · S017

**Original:** This work advances the state-of-the-art for individually addressed entangling gates in a neutral-atom platform, and we foresee a clear path towards the error levels required for fault tolerance. Control errors may be reduced by reaching lower atom temperatures, better stabilizing laser power and frequency, and using robust gate protocols[[50](#R050), [51](#R051)]. Straightforward changes such as increasing the intermediate-state detuning will immediately reduce scattering error. Moving forward, scattering error can be eliminated by transitioning to single-photon Rydberg excitation [[42](#R042), [43](#R043)], which also reduces the complexity of light shifts on atomic resonances. For larger systems, parallel gate operations using multiple beams is possible through multi-tone AOD drives and/or SLMs. The path for scaling our qubit array is also well-established, with demonstrations[[52](#R052)] suggesting the feasibility of trapping $>10^{4}$ qubits in a single array, with the option to improve trapping lifetimes by operating at cryogenic temperatures[[53](#R053)]. The non-destructive readout we present here already enables state-of-the-art shot rate, and paths towards even faster readout are being developed[[54](#R054), [55](#R055)]. Finally, we note that our ability to achieve high ground-Rydberg coherence ($T_{2}^{*}=15~\mu\text{s}$) at $n=69$ is a unique advantage in the field, enabled by our electric field control. Since the Rydberg interaction scales with $n^{11}$, operating at higher $n$ unlocks greater connectivity, which is valuable for QEC protocols and applications[[32](#R032)].

**中文:** 本工作提升了中性原子平台上单独寻址纠缠门的性能，作者也看到了将误差降至容错运行所需水平的明确途径。降低原子温度、更好地稳定激光功率和频率，以及采用稳健的门协议，都可能减少控制误差 [[50](#R050), [51](#R051)]。增大中间态失谐之类的直接调整可以立即降低散射误差。进一步换用单光子里德堡激发可消除这类散射误差 [[42](#R042), [43](#R043)]，也可简化原子共振上的光移效应。在更大的系统中，用多频信号驱动 AOD 和／或使用 SLM，可以借助多束光并行操作量子门。比特阵列也有明确的扩展路线。已有演示 [[52](#R052)] 表明，单阵列俘获 $>10^4$ 个比特是可行的，还可在低温环境运行以提高俘获寿命 [[53](#R053)]。本文的非破坏性读出已经实现了当时领先的采样速率，更快的读出方案也在开发中 [[54](#R054), [55](#R055)]。最后，电场控制使系统在 $n=69$ 时取得了较长的基态–里德堡相干时间（$T_2^*=15~\mu\text{s}$），这是该方案的一项独特优势。由于里德堡相互作用按 $n^{11}$ 缩放，在更高的 $n$ 下运行可以获得更广的连接性，这对 QEC 协议及其应用有价值 [[32](#R032)]。

<a id="pdf-page-9"></a>
<a id="S018"></a>

**Source:** PDF p.7、9 · S018

**Original:** For quantum computers to provide meaningful scientific and commercial value, they will likely need to support fault-tolerant operation on at least $\sim$100 logical qubits[[5](#R005), [56](#R056), [57](#R057)], and neutral-atom architectures are evolving rapidly towards that goal. This work demonstrates important new capabilities on that path, namely the ability to implement individually addressed high fidelity entangling gates and non-destructive state-selective readout, which collectively enable faster qubit operations and a broader set of QEC protocols. Ultimately, a compelling architecture for fast, fault-tolerant quantum computing is likely to integrate these techniques alongside other demonstrated neutral-atom capabilities, including dual-species platforms[[58](#R058), [59](#R059)], mid-circuit measurement[[7](#R007), [49](#R049), [58](#R058)–[61](#R061)], and alternate addressing architectures[[7](#R007), [24](#R024), [62](#R062), [63](#R063)]. In particular, future work should investigate the optimal combination of individual addressing, global beams, and mid-circuit rearrangement techniques to minimize circuit runtimes. For example, individual addressing can enable fast, parallel, short-range CZ gates, while motion unlocks long-range connectivity. And while a shared global beam can support parallel, identical CZ gates, individual addressing is preferable in the case of $R_{Z}(\phi)$ , to support parallel gates with distinct rotation angles. Additionally, individual addressing with tighter beams provides greater flexibility in achieving the desired laser intensity at significantly lower laser power, which is an important consideration for scaling and achieving higher-fidelity gates. The advanced optical control techniques we demonstrate here also extend directly to alternative atomic species[[7](#R007), [12](#R012), [13](#R013), [24](#R024), [42](#R042), [64](#R064)], as well as multi-qubit ($N>2$) gates[[65](#R065)], which can further optimize logical operations[[66](#R066)].

**中文:** 量子计算机要产生有意义的科学和商业价值，很可能需要在至少约 100 个逻辑量子比特上实现容错运行 [[5](#R005), [56](#R056), [57](#R057)]。中性原子架构正快速接近这一目标。本文展示了两项沿途所需的能力：单独寻址的高保真纠缠门和非破坏性态选择读出。二者结合能加快比特操作，并支持更多量子纠错协议。适合快速容错量子计算的架构，最终很可能需要把这些技术与中性原子平台已展示的其他能力结合，包括双原子种类平台 [[58](#R058), [59](#R059)]、线路中途测量 [[7](#R007), [49](#R049), [58](#R058)–[61](#R061)] 和其他寻址架构 [[7](#R007), [24](#R024), [62](#R062), [63](#R063)]。后续工作尤其值得研究如何最优组合单独寻址、全局光束和线路中途重排，以缩短运行时间。例如，单独寻址可快速并行实施短程 CZ 门，原子搬运则能建立长程连接。共用的全局光束可并行实现相同的 CZ 门，而对于 $R_Z(\phi)$，单独寻址更适合并行施加旋转角各异的门。此外，更紧聚焦的单独寻址光束能以明显更低的激光功率达到所需强度，为扩展规模和提高门保真度留出更大余地。这里展示的光学控制技术也可直接用于其他原子种类 [[7](#R007), [12](#R012), [13](#R013), [24](#R024), [42](#R042), [64](#R064)] 和多比特门（$N>2$）[[65](#R065)]，从而进一步优化逻辑操作 [[66](#R066)]。

<a id="H007"></a>
## 参考文献 ｜ References

**Source:** PDF p.9 · H007

<a id="R001"></a>

**Source:** PDF p.9 · R001

**Original:** [1] Shor, P. W. Algorithms for quantum computation: Discrete logarithms and factoring. Proceedings - Annual IEEE Symposium on Foundations of Computer Science, FOCS 124–134 (1994).

**中文:** [1] Shor, P. W. 量子计算算法：离散对数与因数分解。 Proceedings - Annual IEEE Symposium on Foundations of Computer Science, FOCS 124–134 (1994).

<a id="R002"></a>

**Source:** PDF p.9 · R002

**Original:** [2] McArdle, S., Endo, S., Aspuru-Guzik, A., Benjamin, S. C. & Yuan, X. Quantum computational chemistry. Rev. Mod. Phys. **92**, 015003 (2020).

**中文:** [2] McArdle, S., Endo, S., Aspuru-Guzik, A., Benjamin, S. C. & Yuan, X. 量子计算化学。 Rev. Mod. Phys. **92**, 015003 (2020).

<a id="R003"></a>

**Source:** PDF p.9 · R003

**Original:** [3] Gao, X., Anschuetz, E. R., Wang, S. T., Cirac, J. I. & Lukin, M. D. Enhancing generative models via quantum correlations. Physical Review X **12**, 021037 (2022).

**中文:** [3] Gao, X., Anschuetz, E. R., Wang, S. T., Cirac, J. I. & Lukin, M. D. 利用量子关联增强生成模型。 Physical Review X **12**, 021037 (2022).

<a id="R004"></a>

**Source:** PDF p.9 · R004

**Original:** [4] Santagati, R. et al. Drug design on quantum computers. Nature Physics **20**, 549–557 (2024).

**中文:** [4] Santagati, R. et al. 在量子计算机上进行药物设计。 Nature Physics **20**, 549–557 (2024).

<a id="R005"></a>

**Source:** PDF p.9 · R005

**Original:** [5] Hoefler, T., Häner, T. & Troyer, M. Disentangling hype from practicality: On realistically achieving quantum advantage. Communications of the ACM **66**, 82–87 (2023).

**中文:** [5] Hoefler, T., Häner, T. & Troyer, M. 厘清炒作与实用性：如何切实实现量子优势。 Communications of the ACM **66**, 82–87 (2023).

<a id="R006"></a>

**Source:** PDF p.9 · R006

**Original:** [6] Evered, S. J. et al. High-fidelity parallel entangling gates on a neutral-atom quantum computer. Nature **622**, 268–272 (2023).

**中文:** [6] Evered, S. J. et al. 中性原子量子计算机上的高保真并行纠缠门。 Nature **622**, 268–272 (2023).

<a id="R007"></a>

**Source:** PDF p.9 · R007

**Original:** [7] Bluvstein, D. et al. Logical quantum processor based on reconfigurable atom arrays. Nature **626**, 58–65 (2024).

**中文:** [7] Bluvstein, D. et al. 基于可重构原子阵列的逻辑量子处理器。 Nature **626**, 58–65 (2024).

<a id="R008"></a>

**Source:** PDF p.9 · R008

**Original:** [8] Peper, M. et al. Spectroscopy and modeling of ${}^{171}\mathrm{Yb}$ rydberg states for high-fidelity two-qubit gates. Physical Review X **15**, 011009 (2025). URL https://link.aps.org/doi/10.1103/PhysRevX.15.011009.

**中文:** [8] Peper, M. et al. 面向高保真双比特门的 ${}^{171}\mathrm{Yb}$ 里德堡态光谱与建模。 Physical Review X **15**, 011009 (2025). URL https://link.aps.org/doi/10.1103/PhysRevX.15.011009.

<a id="R009"></a>

**Source:** PDF p.9 · R009

**Original:** [9] Finkelstein, R. et al. Universal quantum operations and ancilla-based read-out for tweezer clocks. Nature 2024 634:8033 **634**, 321–327 (2024). URL https://www.nature.com/articles/s41586-024-08005-8.

**中文:** [9] Finkelstein, R. et al. 用于光镊钟的通用量子操作和辅助比特读出。 Nature 2024 634:8033 **634**, 321–327 (2024). URL https://www.nature.com/articles/s41586-024-08005-8.

<a id="R010"></a>

**Source:** PDF p.9 · R010

**Original:** [10] Wu, T. Y. Neutral-atom quantum computer with 87Sr nuclear-spin qubits (2024). URL https://meetings.aps.org/Meeting/DAMOP24/Session/J06.3.

**中文:** [10] Wu, T. Y. 采用 ${}^{87}\mathrm{Sr}$ 核自旋比特的中性原子量子计算机。 URL https://meetings.aps.org/Meeting/DAMOP24/Session/J06.3.

<a id="R011"></a>

**Source:** PDF p.9 · R011

**Original:** [11] Muniz, J. et al. High-fidelity universal gates in the ${}^{171}\mathrm{Yb}$ ground state nuclear spin qubit. arXiv preprint arXiv:2411.11708 (2024). URL https://arxiv.org/abs/2411.11708.

**中文:** [11] Muniz, J. et al. ${}^{171}\mathrm{Yb}$ 基态核自旋比特中的高保真通用量子门。 arXiv preprint arXiv:2411.11708 (2024). URL https://arxiv.org/abs/2411.11708.

<a id="R012"></a>

**Source:** PDF p.9 · R012

**Original:** [12] Rodriguez, P. S. et al. Experimental demonstration of logical magic state distillation. arXiv preprint arXiv:2412.15165 (2024). URL https://arxiv.org/abs/2412.15165.

**中文:** [12] Rodriguez, P. S. et al. 逻辑魔态蒸馏的实验演示。 arXiv preprint arXiv:2412.15165 (2024). URL https://arxiv.org/abs/2412.15165.

<a id="R013"></a>

**Source:** PDF p.9 · R013

**Original:** [13] Reichardt, B. W. et al. Logical computation demonstrated with a neutral atom quantum processor. arXiv preprint arXiv:2411.11822 (2024). URL https://arxiv.org/abs/2411.11822.

**中文:** [13] Reichardt, B. W. et al. 用中性原子量子处理器演示逻辑计算。 arXiv preprint arXiv:2411.11822 (2024). URL https://arxiv.org/abs/2411.11822.

<a id="R014"></a>

**Source:** PDF p.9 · R014

**Original:** [14] Date, P., Arthur, D. & Pusey-Nazzaro, L. Qubo formulations for training machine learning models. Scientific Reports **11**, 1–10 (2021).

**中文:** [14] Date, P., Arthur, D. & Pusey-Nazzaro, L. 用于训练机器学习模型的 QUBO 形式。 Scientific Reports **11**, 1–10 (2021).

<a id="R015"></a>

**Source:** PDF p.9 · R015

**Original:** [15] Ma, H., Govoni, M. & Galli, G. Quantum simulations of materials on near-term quantum computers. npj Computational Materials **6**, 1–8 (2020).

**中文:** [15] Ma, H., Govoni, M. & Galli, G. 近期量子计算机上的材料量子模拟。 npj Computational Materials **6**, 1–8 (2020).

<a id="R016"></a>

**Source:** PDF p.9 · R016

**Original:** [16] Koretsky, S. et al. Adapting quantum approximation optimization algorithm (qaoa) for unit commitment. Proceedings - 2021 IEEE International Conference on Quantum Computing and Engineering, QCE 2021 181–187 (2021).

**中文:** [16] Koretsky, S. et al. 将量子近似优化算法（QAOA）用于机组组合问题。 Proceedings - 2021 IEEE International Conference on Quantum Computing and Engineering, QCE 2021 181–187 (2021).

<a id="pdf-page-10"></a>
<a id="R017"></a>

**Source:** PDF p.10 · R017

**Original:** [17] Perlin, M. A. et al. Q-chop: Quantum constrained hamiltonian optimization (2024). URL https://arxiv.org/abs/2403.05653v1.

**中文:** [17] Perlin, M. A. et al. Q-CHOP：量子约束哈密顿量优化。 URL https://arxiv.org/abs/2403.05653v1.

<a id="R018"></a>

**Source:** PDF p.10 · R018

**Original:** [18] Ramesh, S., Tomesh, T., Riesenfeld, S. J., Chong, F. T. & Pearson, A. T. Quantum computing for oncology. Nature Cancer **5**, 811–816 (2024).

**中文:** [18] Ramesh, S., Tomesh, T., Riesenfeld, S. J., Chong, F. T. & Pearson, A. T. 面向肿瘤学的量子计算。 Nature Cancer **5**, 811–816 (2024).

<a id="R019"></a>

**Source:** PDF p.10 · R019

**Original:** [19] AI, G. Q. Suppressing quantum errors by scaling a surface code logical qubit. Nature **614**, 676–681 (2023).

**中文:** [19] AI, G. Q. 通过扩展表面码逻辑比特来抑制量子误差。 Nature **614**, 676–681 (2023).

<a id="R020"></a>

**Source:** PDF p.10 · R020

**Original:** [20] da Silva, M. P. et al. Demonstration of logical qubits and repeated error correction with better-than-physical error rates (2024). URL https://arxiv.org/abs/2404.02280v2.

**中文:** [20] da Silva, M. P. et al. 逻辑比特与重复纠错的演示，误差率低于物理层。 URL https://arxiv.org/abs/2404.02280v2.

<a id="R021"></a>

**Source:** PDF p.10 · R021

**Original:** [21] Bedalov, M. et al. Fault-tolerant operation and materials science with neutral atom logical qubits. arXiv preprint arXiv:2412.07670 (2024). URL https://arxiv.org/abs/2412.07670.

**中文:** [21] Bedalov, M. et al. 中性原子逻辑比特的容错运行与材料科学应用。 arXiv preprint arXiv:2412.07670 (2024). URL https://arxiv.org/abs/2412.07670.

<a id="R022"></a>

**Source:** PDF p.10 · R022

**Original:** [22] Bergou, J., Hillery, M. & Saffman, M. Quantum Information Processing: Theory and Implementation, 2nd edition (Springer, 2021).

**中文:** [22] Bergou, J., Hillery, M. & Saffman, M. 量子信息处理：理论与实现，第 2 版。

<a id="R023"></a>

**Source:** PDF p.10 · R023

**Original:** [23] Manetsch, H. J. et al. A tweezer array with 6100 highly coherent atomic qubits (2024). URL https://arxiv.org/abs/2403.12021v2.

**中文:** [23] Manetsch, H. J. et al. 含 6100 个高相干原子比特的光镊阵列。 URL https://arxiv.org/abs/2403.12021v2.

<a id="R024"></a>

**Source:** PDF p.10 · R024

**Original:** [24] Graham, T. M. et al. Multi-qubit entanglement and algorithms on a neutral-atom quantum computer. Nature **604**, 457–462 (2022).

**中文:** [24] Graham, T. M. et al. 中性原子量子计算机上的多比特纠缠和算法。 Nature **604**, 457–462 (2022).

<a id="R025"></a>

**Source:** PDF p.10 · R025

**Original:** [25] Barnes, K. et al. Assembly and coherent control of a register of nuclear spin qubits. Nature Communications **13**, 1–10 (2022).

**中文:** [25] Barnes, K. et al. 核自旋量子比特寄存器的组装与相干控制。 Nature Communications **13**, 1–10 (2022).

<a id="R026"></a>

**Source:** PDF p.10 · R026

**Original:** [26] Saffman, M., Walker, T. G. & Mølmer, K. Quantum information with rydberg atoms. Reviews of Modern Physics **82**, 2313–2363 (2010).

**中文:** [26] Saffman, M., Walker, T. G. & Mølmer, K. 用里德堡原子处理量子信息。 Reviews of Modern Physics **82**, 2313–2363 (2010).

<a id="R027"></a>

**Source:** PDF p.10 · R027

**Original:** [27] Jandura, S. & Pupillo, G. Time-optimal two- and three-qubit gates for rydberg atoms. Quantum **6**, 712 (2022). URL https://quantum-journal.org/papers/q-2022-05-13-712/.

**中文:** [27] Jandura, S. & Pupillo, G. 里德堡原子的时间最优双比特和三比特门。 Quantum **6**, 712 (2022). URL https://quantum-journal.org/papers/q-2022-05-13-712/.

<a id="R028"></a>

**Source:** PDF p.10 · R028

**Original:** [28] Norcia, M. A. et al. Iterative assembly of 171-yb atom arrays with cavity-enhanced optical lattices. PRX Quantum **5**, 030316 (2024).

**中文:** [28] Norcia, M. A. et al. 使用腔增强光晶格迭代组装 ${}^{171}\mathrm{Yb}$ 原子阵列。 PRX Quantum **5**, 030316 (2024).

<a id="R029"></a>

**Source:** PDF p.10 · R029

**Original:** [29] Huft, P. et al. Simple, passive design for large optical trap arrays for single atoms. Physical Review A **105**, 063111 (2022).

**中文:** [29] Huft, P. et al. 用于单原子的大型光阱阵列的简易无源设计。 Physical Review A **105**, 063111 (2022).

<a id="R030"></a>

**Source:** PDF p.10 · R030

**Original:** [30] Tan, D. B., Bluvstein, D., Lukin, M. D. & Cong, J. Compiling quantum circuits for dynamically field-programmable neutral atoms array processors. Quantum **8**, 1281 (2024).

**中文:** [30] Tan, D. B., Bluvstein, D., Lukin, M. D. & Cong, J. 面向动态现场可编程中性原子阵列处理器的量子线路编译。 Quantum **8**, 1281 (2024).

<a id="R031"></a>

**Source:** PDF p.10 · R031

**Original:** [31] Lam, M. R. et al. Demonstration of quantum brachistochrones between distant states of an atom. Physical Review X **11**, 011035 (2021).

**中文:** [31] Lam, M. R. et al. 原子相距较远的状态之间的量子最速演化演示。 Physical Review X **11**, 011035 (2021).

<a id="R032"></a>

**Source:** PDF p.10 · R032

**Original:** [32] Poole, C., Graham, T. M., Perlin, M. A., Otten, M. & Saffman, M. Architecture for fast implementation of qldpc codes with optimized rydberg gates (2024). URL https://arxiv.org/abs/2404.18809v1.

**中文:** [32] Poole, C., Graham, T. M., Perlin, M. A., Otten, M. & Saffman, M. 利用优化的里德堡门快速实现 QLDPC 码的架构。 URL https://arxiv.org/abs/2404.18809v1.

<a id="R033"></a>

**Source:** PDF p.10 · R033

**Original:** [33] Knill, E. Quantum computing with realistically noisy devices. Nature **434**, 39–44 (2005).

**中文:** [33] Knill, E. 采用真实含噪器件的量子计算。 Nature **434**, 39–44 (2005).

<a id="R034"></a>

**Source:** PDF p.10 · R034

**Original:** [34] Sahay, K., Jin, J., Claes, J., Thompson, J. D. & Puri, S. High-threshold codes for neutral-atom qubits with biased erasure errors. Physical Review X **13**, 041013 (2023).

**中文:** [34] Sahay, K., Jin, J., Claes, J., Thompson, J. D. & Puri, S. 适用于有偏擦除中性原子量子比特的高阈值纠错码。 Physical Review X **13**, 041013 (2023).

<a id="R035"></a>

**Source:** PDF p.10 · R035

**Original:** [35] Bravyi, S. et al. High-threshold and low-overhead fault-tolerant quantum memory. Nature **627**, 778–782 (2024).

**中文:** [35] Bravyi, S. et al. 高阈值、低开销的容错量子存储器。 Nature **627**, 778–782 (2024).

<a id="R036"></a>

**Source:** PDF p.10 · R036

**Original:** [36] Hong, Y., Marinelli, M., Kaufman, A. M. & Lucas, A. Long-range-enhanced surface codes. Physical Review A **110**, 022607 (2024).

**中文:** [36] Hong, Y., Marinelli, M., Kaufman, A. M. & Lucas, A. 长程增强的表面码。 Physical Review A **110**, 022607 (2024).

<a id="R037"></a>

**Source:** PDF p.10 · R037

**Original:** [37] Campbell, C. et al. Superstaq: Deep optimization of quantum programs. In 2023 IEEE International Conference on Quantum Computing and Engineering (QCE), 1020–1032 (IEEE, 2023).

**中文:** [37] Campbell, C. et al. Superstaq：量子程序的深度优化。 In 2023 IEEE International Conference on Quantum Computing and Engineering (QCE), 1020–1032 (IEEE, 2023).

<a id="R038"></a>

**Source:** PDF p.10 · R038

**Original:** [38] Graham, T. M., Oh, E. & Saffman, M. Multiscale architecture for fast optical addressing and control of large-scale qubit arrays. Applied Optics **62**, 3242–3251 (2023).

**中文:** [38] Graham, T. M., Oh, E. & Saffman, M. 大规模量子比特阵列快速光学寻址与控制的多尺度架构。 Applied Optics **62**, 3242–3251 (2023).

<a id="pdf-page-11"></a>
<a id="R039"></a>

**Source:** PDF p.11 · R039

**Original:** [39] Tuchendler, C., Lance, A. M., Browaeys, A., Sortais, Y. R. P. & Grangier, P. Energy distribution and cooling of a single atom in an optical tweezer. Phys. Rev. A **78**, 033425 (2008).

**中文:** [39] Tuchendler, C., Lance, A. M., Browaeys, A., Sortais, Y. R. P. & Grangier, P. 光镊中单原子的能量分布与冷却。 Phys. Rev. A **78**, 033425 (2008).

<a id="R040"></a>

**Source:** PDF p.11 · R040

**Original:** [40] Kuhr, S. et al. Analysis of dephasing mechanisms in a standing-wave dipole trap. Physical Review A **72**, 023406 (2005).

**中文:** [40] Kuhr, S. et al. 驻波偶极阱中退相位机制的分析。 Physical Review A **72**, 023406 (2005).

<a id="R041"></a>

**Source:** PDF p.11 · R041

**Original:** [41] Baldwin, C. H., Bjork, B. J., Gaebler, J. P., Hayes, D. & Stack, D. Subspace benchmarking high-fidelity entangling operations with trapped ions. Physical Review Research **2**, 013317 (2020).

**中文:** [41] Baldwin, C. H., Bjork, B. J., Gaebler, J. P., Hayes, D. & Stack, D. 囚禁离子高保真纠缠操作的子空间基准测试。 Physical Review Research **2**, 013317 (2020).

<a id="R042"></a>

**Source:** PDF p.11 · R042

**Original:** [42] Ma, S. et al. High-fidelity gates and mid-circuit erasure conversion in an atomic qubit. Nature **622**, 279–284 (2023).

**中文:** [42] Ma, S. et al. 原子量子比特中的高保真门与线路中途擦除转换。 Nature **622**, 279–284 (2023).

<a id="R043"></a>

**Source:** PDF p.11 · R043

**Original:** [43] Tsai, R. B.-S., Sun, X., Shaw, A. L., Finkelstein, R. & Endres, M. Benchmarking and linear response modeling of high-fidelity rydberg gates (2024). URL https://arxiv.org/abs/2407.20184v1.

**中文:** [43] Tsai, R. B.-S., Sun, X., Shaw, A. L., Finkelstein, R. & Endres, M. 高保真里德堡门的基准测试与线性响应建模。 URL https://arxiv.org/abs/2407.20184v1.

<a id="R044"></a>

**Source:** PDF p.11 · R044

**Original:** [44] Preskill, J. Reliable quantum computers. Proceedings: Mathematical, Physical, and Engineering Sciences **454**, 385–410 (1998).

**中文:** [44] Preskill, J. 可靠的量子计算机。 Proceedings: Mathematical, Physical, and Engineering Sciences **454**, 385–410 (1998).

<a id="R045"></a>

**Source:** PDF p.11 · R045

**Original:** [45] Chow, M. N. H. et al. Circuit-based leakage-to-erasure conversion in a neutral-atom quantum processor. PRX Quantum **5**, 040343 (2024).

**中文:** [45] Chow, M. N. H. et al. 中性原子量子处理器中基于线路的泄漏到擦除转换。 PRX Quantum **5**, 040343 (2024).

<a id="R046"></a>

**Source:** PDF p.11 · R046

**Original:** [46] Wu, Y., Kolkowitz, S., Puri, S. & Thompson, J. D. Erasure conversion for fault-tolerant quantum computing in alkaline earth rydberg atom arrays. Nature Communications **13**, 4657 (2022).

**中文:** [46] Wu, Y., Kolkowitz, S., Puri, S. & Thompson, J. D. 利用碱土里德堡原子阵列中的擦除转换实现容错量子计算。 Nature Communications **13**, 4657 (2022).

<a id="R047"></a>

**Source:** PDF p.11 · R047

**Original:** [47] Kwon, M., Ebert, M. F., Walker, T. G. & Saffman, M. Parallel low-loss measurement of multiple atomic qubits. Physical Review Letters **119**, 180504 (2017).

**中文:** [47] Kwon, M., Ebert, M. F., Walker, T. G. & Saffman, M. 多个原子量子比特的并行低损耗测量。 Physical Review Letters **119**, 180504 (2017).

<a id="R048"></a>

**Source:** PDF p.11 · R048

**Original:** [48] Su, L. et al. Fast single atom imaging in optical lattice arrays (2024). URL https://arxiv.org/abs/2404.09978v1.

**中文:** [48] Su, L. et al. 光晶格阵列中的快速单原子成像。 URL https://arxiv.org/abs/2404.09978v1.

<a id="R049"></a>

**Source:** PDF p.11 · R049

**Original:** [49] Graham, T. M. et al. Midcircuit measurements on a single-species neutral alkali atom quantum processor. Physical Review X **13**, 041051 (2023).

**中文:** [49] Graham, T. M. et al. 单原子种类中性碱金属原子量子处理器的线路中途测量。 Physical Review X **13**, 041051 (2023).

<a id="R050"></a>

**Source:** PDF p.11 · R050

**Original:** [50] Jandura, S., Thompson, J. D. & Pupillo, G. Optimizing rydberg gates for logical-qubit performance. PRX Quantum **4**, 020336 (2023).

**中文:** [50] Jandura, S., Thompson, J. D. & Pupillo, G. 针对逻辑量子比特表现优化里德堡门。 PRX Quantum **4**, 020336 (2023).

<a id="R051"></a>

**Source:** PDF p.11 · R051

**Original:** [51] Mohan, M., de Keijzer, R. & Kokkelmans, S. Robust control and optimal rydberg states for neutral atom two-qubit gates. Phys. Rev. Res. **5**, 033052 (2023).

**中文:** [51] Mohan, M., de Keijzer, R. & Kokkelmans, S. 中性原子双比特门的稳健控制和最优里德堡态。 Phys. Rev. Res. **5**, 033052 (2023).

<a id="R052"></a>

**Source:** PDF p.11 · R052

**Original:** [52] Manetsch, H. J. et al. A tweezer array with 6100 highly coherent atomic qubits (2024). URL https://arxiv.org/abs/2403.12021. 2403.12021.

**中文:** [52] Manetsch, H. J. et al. 含 6100 个高相干原子比特的光镊阵列。 URL https://arxiv.org/abs/2403.12021. 2403.12021.

<a id="R053"></a>

**Source:** PDF p.11 · R053

**Original:** [53] Schymik, K.-N. et al. In situ equalization of single-atom loading in large-scale optical tweezer arrays. Phys. Rev. A **106**, 022611 (2022).

**中文:** [53] Schymik, K.-N. et al. 大规模光镊阵列中单原子加载率的原位均衡。 Phys. Rev. A **106**, 022611 (2022).

<a id="R054"></a>

**Source:** PDF p.11 · R054

**Original:** [54] Shea, M. E., Baker, P. M., Joseph, J. A., Kim, J. & Gauthier, D. J. Submillisecond, nondestructive, time-resolved quantum-state readout of a single, trapped neutral atom. Phys. Rev. A **102**, 053101 (2020).

**中文:** [54] Shea, M. E., Baker, P. M., Joseph, J. A., Kim, J. & Gauthier, D. J. 单个俘获中性原子的亚毫秒非破坏性时间分辨量子态读出。 Phys. Rev. A **102**, 053101 (2020).

<a id="R055"></a>

**Source:** PDF p.11 · R055

**Original:** [55] Chow, M. N., Little, B. J. & Jau, Y. Y. High-fidelity low-loss state detection of alkali-metal atoms in optical tweezer traps. Physical Review A **108**, 032407 (2023).

**中文:** [55] Chow, M. N., Little, B. J. & Jau, Y. Y. 光镊阱中碱金属原子的高保真、低损耗态探测。 Physical Review A **108**, 032407 (2023).

<a id="R056"></a>

**Source:** PDF p.11 · R056

**Original:** [56] Kivlichan, I. D. et al. Improved fault-tolerant quantum simulation of condensed-phase correlated electrons via trotterization. Quantum **4**, 296 (2020).

**中文:** [56] Kivlichan, I. D. et al. 经 Trotter 分解改进的凝聚相关联电子容错量子模拟。 Quantum **4**, 296 (2020).

<a id="R057"></a>

**Source:** PDF p.11 · R057

**Original:** [57] Campbell, E. T. Early fault-tolerant simulations of the hubbard model. Quantum Science and Technology **7**, 015007 (2021).

**中文:** [57] Campbell, E. T. Hubbard 模型的早期容错模拟。 Quantum Science and Technology **7**, 015007 (2021).

<a id="R058"></a>

**Source:** PDF p.11 · R058

**Original:** [58] Anand, S. et al. A dual-species rydberg array. Nature Physics 2024 20:11 **20**, 1744–1750 (2024). URL https://www.nature.com/articles/s41567-024-02638-2.

**中文:** [58] Anand, S. et al. 双原子种类里德堡阵列。 Nature Physics 2024 20:11 **20**, 1744–1750 (2024). URL https://www.nature.com/articles/s41567-024-02638-2.

<a id="R059"></a>

**Source:** PDF p.11 · R059

**Original:** [59] Singh, K. et al. Mid-circuit correction of correlated phase errors using an array of spectator qubits. Science **380**, 1265–1269 (2023).

**中文:** [59] Singh, K. et al. 用旁观量子比特阵列在线路中途纠正相关相位误差。 Science **380**, 1265–1269 (2023).

<a id="pdf-page-12"></a>
<a id="R060"></a>

**Source:** PDF p.12 · R060

**Original:** [60] Chen, N. et al. Analyzing the rydberg-based optical-metastable-ground architecture for ${}^{171}\mathrm{Yb}$ nuclear spins. Phys. Rev. A **105**, 052438 (2022).

**中文:** [60] Chen, N. et al. 面向 ${}^{171}\mathrm{Yb}$ 核自旋的里德堡光学态–亚稳态–基态架构分析。 Phys. Rev. A **105**, 052438 (2022).

<a id="R061"></a>

**Source:** PDF p.12 · R061

**Original:** [61] Lis, J. W. et al. Midcircuit operations using the omg architecture in neutral atom arrays. Physical Review X **13**, 041035 (2023).

**中文:** [61] Lis, J. W. et al. 在中性原子阵列中利用 OMG 架构进行线路中途操作。 Physical Review X **13**, 041035 (2023).

<a id="R062"></a>

**Source:** PDF p.12 · R062

**Original:** [62] Zhang, B., Peng, P., Paul, A. & Thompson, J. D. Scaled local gate controller for optically addressed qubits. Optica **11**, 227–233 (2024).

**中文:** [62] Zhang, B., Peng, P., Paul, A. & Thompson, J. D. 面向光学寻址量子比特的可扩展局域门控制器。 Optica **11**, 227–233 (2024).

<a id="R063"></a>

**Source:** PDF p.12 · R063

**Original:** [63] Ma, S. et al. Universal gate operations on nuclear spin qubits in an optical tweezer array of ${}^{171}\mathrm{Yb}$ atoms. Phys. Rev. X **12**, 021028 (2022).

**中文:** [63] Ma, S. et al. 在 ${}^{171}\mathrm{Yb}$ 原子光镊阵列的核自旋量子比特上实现通用门操作。 Phys. Rev. X **12**, 021028 (2022).

<a id="R064"></a>

**Source:** PDF p.12 · R064

**Original:** [64] Scholl, P. et al. Erasure conversion in a high-fidelity rydberg quantum simulator. Nature **622**, 273–278 (2023).

**中文:** [64] Scholl, P. et al. 高保真里德堡量子模拟器中的擦除转换。 Nature **622**, 273–278 (2023).

<a id="R065"></a>

**Source:** PDF p.12 · R065

**Original:** [65] Levine, H. et al. Parallel implementation of high-fidelity multiqubit gates with neutral atoms. Phys. Rev. Lett. **123**, 170503 (2019).

**中文:** [65] Levine, H. et al. 使用中性原子并行实现高保真多比特量子门。 Phys. Rev. Lett. **123**, 170503 (2019).

<a id="R066"></a>

**Source:** PDF p.12 · R066

**Original:** [66] Perlin, M. A., Premakumar, V. N., Wang, J., Saffman, M. & Joynt, R. Fault-tolerant measurement-free quantum error correction with multiqubit gates. Phys. Rev. A **108**, 062426 (2023).

**中文:** [66] Perlin, M. A., Premakumar, V. N., Wang, J., Saffman, M. & Joynt, R. 用多比特门实现无需测量的容错量子纠错。 Phys. Rev. A **108**, 062426 (2023).

<a id="R067"></a>

**Source:** PDF p.12 · R067

**Original:** [67] Tian, Z. et al. Resolved raman sideband cooling of a single optically trapped cesium atom. Opt. Lett. **49**, 542–545 (2024).

**中文:** [67] Tian, Z. et al. 单个光学俘获铯原子的分辨拉曼边带冷却。 Opt. Lett. **49**, 542–545 (2024).

<a id="R068"></a>

**Source:** PDF p.12 · R068

**Original:** [68] Nikolov, B., Diamond-Hitchcock, E., Bass, J., Spong, N. L. & Pritchard, J. D. Randomized benchmarking using nondestructive readout in a two-dimensional atom array. Physical Review Letters **131**, 030602 (2023).

**中文:** [68] Nikolov, B., Diamond-Hitchcock, E., Bass, J., Spong, N. L. & Pritchard, J. D. 利用非破坏性读出在二维原子阵列中进行随机基准测试。 Physical Review Letters **131**, 030602 (2023).

<a id="R069"></a>

**Source:** PDF p.12 · R069

**Original:** [69] Bergschneider, A. et al. Spin-resolved single-atom imaging of li 6 in free space. Physical Review A **97**, 063613 (2018).

**中文:** [69] Bergschneider, A. et al. 自由空间中锂-6 原子的自旋分辨单原子成像。 Physical Review A **97**, 063613 (2018).

<a id="H008"></a>
## 6 方法 ｜ 6 Methods

**Source:** PDF p.12 · H008

<a id="H009"></a>
### 6.1 量子处理单元 ｜ 6.1 QPU details

**Source:** PDF p.12 · H009

<a id="S019"></a>

**Source:** PDF p.12 · S019

**Original:** At the core of our platform, the qubit array is housed in a custom Infleqtion-manufactured dual-chamber ultra-high-vacuum glass cell, which lives at the center of the Quantum Processing Unit (QPU, [Fig. 5](#F005)). From the lower chamber, a cold atomic beam is generated with a 2D magneto-optical-trap (MOT), which loads a 3D MOT in the upper chamber. Surrounding the upper chamber are components to stabilize the electric and magnetic field environment, as well as a 405 nm light source for inducing atom desorption from the cell walls, and a microwave horn for implementing GR gates ([Sec 3](#H004)). Large beams address the whole atom array for implementing the 3D MOT, polarization gradient cooling, Raman sideband cooling[[67](#R067)], readout, and optical pumping. A 2D array of 1064 nm traps is generated by a pair of acousto-optic deflectors (AODs). Rydberg excitation light is provided by 1040 nm and 459 nm lasers, both locked to a stable, high finesse reference cavity. The two-photon detuning from the atomic transition is actively stabilized using a ground-Rydberg Ramsey signal. For each Rydberg wavelength (1040 nm and 459 nm), separate pulse shapers (one each for control/target qubit) feed separate beam-steering modules. The pulse shapers consist of double-pass acousto-optic modulators (AOMs), optimized for fast rise times. The 1040 nm beamline additionally contains an electro-optic modulator (EOM) for implementing the phase modulation used for CZ gates. The beam steering modules each consist of a pair of AODs with orthogonal axes, for rastering to any location within the array. For each Rydberg wavelength, the control and target beams are combined on a non-polarizing beamsplitter. The 1040 nm light is combined with 1064 nm light and focused onto the atoms from one side of the cell, via high numerical aperture ($\mathrm{NA}=0.7$) objective lenses, while the 459 nm light is focused from the opposing side, using a matching high-NA lens. These lenses also collect atom fluorescence during readout and direct it to an electron-multiplying CCD camera (EMCCD). Atom-based beam profiling of the 1064 nm tweezer measured a Gaussian beam waist radius at $1/e^{2}$ of peak intensity of 1.4(2) $\mu\text{m}$; beam waist estimates of 2.8 and 3 $\mu$m for 459 nm and 1040 nm beams, respectively, are discussed in [Sec. 2](#H003). The trap depth is calibrated by measuring the intensity dependence of the qubit microwave transition; for the benchmarking data presented in this work, the estimated trap depth is 1 mK. The QPU is enclosed for electromagnetic, thermal, and vibrational isolation and stabilization.

**中文:** 平台的核心是 Infleqtion 定制的双腔超高真空玻璃腔，量子比特阵列位于其中，玻璃腔处在量子处理单元（QPU，[图 5](#F005)）的中心。下腔利用二维磁光阱（MOT）产生冷原子束，为上腔的三维 MOT 加载原子。上腔周围布置了稳定电磁场环境的部件、用来使原子从腔壁脱附的 405 nm 光源，以及实施 GR 门的微波喇叭天线（第 3 节）。大光束照明整个原子阵列，用于三维 MOT、偏振梯度冷却、拉曼边带冷却 [[67](#R067)]、读出和光抽运。用一对声光偏转器（AOD）产生 1064 nm 二维光阱阵列。1040 nm 和 459 nm 里德堡激发激光均锁定到稳定的高精细度参考腔。利用基态–里德堡拉姆齐信号主动稳定相对于原子跃迁的双光子失谐。对两个里德堡波长，分别给控制和目标比特配备独立的脉冲整形器，接入独立的光束转向模块。脉冲整形器采用为快速上升沿优化的双程声光调制器（AOM）。1040 nm 光路另设电光调制器（EOM），以实现 CZ 门所需的相位调制。每个转向模块由一对轴向正交的 AOD 组成，可扫描到阵列中的任意位置。每个波长的控制光与目标光通过非偏振分束器合束。1040 nm 光与 1064 nm 光合束后，经高数值孔径（$\mathrm{NA}=0.7$）物镜从腔体一侧聚焦至原子。459 nm 光则由匹配的高 NA 物镜从另一侧聚焦。这些物镜还在读出时收集原子荧光并传至电子倍增 CCD 相机（EMCCD）。基于原子的光束测量显示，1064 nm 光镊在峰值强度的 $1/e^{2}$ 处的高斯束腰半径为 1.4(2) $\mu\mathrm{m}$。第 2 节讨论了 459 nm 和 1040 nm 光束的束腰估计，分别为 2.8 和 3 $\mu$m。通过测量量子比特微波跃迁对光强的依赖来校准光阱深度，本文所示基准数据的阱深估计为 1 mK。QPU 由外壳封闭，以隔离并稳定电磁、热和振动环境。

<a id="pdf-page-14"></a>
<a id="F005"></a>

**Source:** PDF p.14 · F005 · C005 · [正文位置](#S019)

<a id="C005"></a>

![图 5](assets/figures/F005.webp)

**Original caption:** [Figure 5](#F005): 3D Model of the Quantum Processing Unit (QPU), highlighting the dual-source beam steering modules for both Rydberg wavelengths, a microwave horn for global $R(\theta,\phi)$ gates, AODs for generating a 2D array of 1064 nm optical tweezers, the electron-multiplying CCD (EMCCD) for imaging, the optics supporting non-destructive state-selective readout (NDSSR), the ultra-high-vacuum glass cell, and the high-NA lenses for focusing addressing beams and collecting readout light.

**中文图注:** [图 5](#F005)：量子处理单元（QPU）的三维模型。图中标出两个里德堡波长各自的双光源转向模块、用于全局 $R(\theta,\phi)$ 门的微波喇叭天线、生成 1064 nm 二维光镊阵列的 AOD、用于成像的电子倍增 CCD（EMCCD）、支持非破坏性态选择读出（NDSSR）的光学元件、超高真空玻璃腔，以及聚焦寻址光束和收集读出光的高 NA 透镜。

<a id="H010"></a>
### 6.2 冷却与态制备 ｜ 6.2 Cooling and state preparation

**Source:** PDF p.13 · H010

<a id="pdf-page-13"></a>
<a id="S020"></a>

**Source:** PDF p.13 · S020

**Original:** Here we give a brief description of how we cool atoms inside the optical trap and initialize them in the $|0\rangle=|F=3,m_{F}=0\rangle$ state. Once the atoms are loaded into the optical trap, we turn on a pair of counter-propagating beams on all three axes to provide polarization gradient cooling (PGC). The same beams are used for occupancy readout but at smaller detuning and different intensity balance. After PGC, the magnetic bias field is stepped from zero to approximately 6 G along the x-axis and a circularly polarized 895 nm laser optically pumps atoms to the stretched state $|F=4,m_{F}=4\rangle$. After 10 ms of optical pumping, we typically measure a temperature of $\sim 4-5\,\mu\text{K}$ using the release-and-recapture method. This is followed by a Raman sideband cooling (RSC) step[[67](#R067)], where optical pumping pulses and Raman pulses alternate. Using sideband thermometry, we measure mean trap phonon numbers of $\bar{n}_{\text{ax}}=6.1(65)$ for an axial trap frequency of 11.5 kHz and $\bar{n}_{\text{rad}}=0.49(22)$ for a radial trap frequency of 60.9 kHz. We believe these mean phonon numbers are currently limited by nonlinear tone modulation in the AODs producing our trap light, as changing the tone separation significantly changes the achievable temperature. Future devices that use spatial light modulators (SLMs) should be able to obtain lower temperatures. At the end of RSC, a sequence of composite microwave pulses transfers atoms from the stretched state to qubit state $|1\rangle$. After the microwave pulse sequence is complete, the magnetic bias field is rotated from 6 G along the x-axis to the final bias field of 11.15 G along the z-axis. Once the rotation is complete, a microwave pi pulse transfer the atoms from $|1\rangle$ to $|0\rangle$, and this marks the beginning of a quantum circuit.

**中文:** 这里简要说明如何在光阱里冷却原子，并将其初始化为 $|0\rangle=|F=3,m_F=0\rangle$。原子进入光阱后，在三个轴向各打开一对反向传播的光束，进行偏振梯度冷却（PGC）。占据读出也用同一组光束，但失谐更小，光强配比不同。PGC 完成后，将偏置磁场从零沿 x 轴升至约 6 G，用圆偏振的 895 nm 激光将原子光抽运到伸展态 $|F=4,m_F=4\rangle$。抽运 10 ms 后，以释放再俘获法测得典型温度约为 $4–5\,\mu\mathrm{K}$。随后进行拉曼边带冷却（RSC）[[67](#R067)]，交替施加光抽运脉冲和拉曼脉冲。边带测温给出的平均阱声子数为：轴向阱频率 11.5 kHz 时 $\bar n_{\mathrm{ax}}=6.1(65)$，径向阱频率 60.9 kHz 时 $\bar n_{\mathrm{rad}}=0.49(22)$。我们认为，目前的平均声子数受产生俘获光的 AOD 中多频调制的非线性限制，因为改变频率间隔会显著改变可达到的温度。未来采用空间光调制器（SLM）的装置应能达到更低温度。RSC 结束时，一组复合微波脉冲将原子从伸展态转移到 $|1\rangle$。脉冲序列结束后，偏置场从沿 x 轴的 6 G 转为最终沿 z 轴的 11.15 G。转场完成后，用一个微波 $\pi$ 脉冲把原子从 $|1\rangle$ 转移到 $|0\rangle$，量子线路由此开始。

<a id="S021"></a>

**Source:** PDF p.13 · S021

**Original:** The quantum circuit shot rate data discussed in [Sec. 6.8.3](#H021) used a different optical pumping method in which a linearly polarized 895 nm beam pumps atoms towards $|1\rangle=|F=4,m_{F}=0\rangle$ at 11 G.

**中文:** [第 6.8.3 节](#H021)的量子线路采样速率数据采用另一种光抽运方法，在 11 G 磁场下用线偏振的 895 nm 光把原子抽运至 $|1\rangle=|F=4,m_F=0\rangle$。

<a id="H011"></a>
### 6.3 $R_Z(\phi)$ 门的基准测试 ｜ 6.3 Benchmarking of $R_{Z}(\phi)$ gates

**Source:** PDF p.13 · H011

<a id="S022"></a>

**Source:** PDF p.13 · S022

**Original:** We characterize our $R_{Z}(\phi)$ gates using interleaved randomized benchmarking (IRB), randomly sampling each gate over $\phi\in[0,2\pi)$. Given the implementation of our $R_{Z}(\phi)$ gate, we expect a significant scattering error contribution due to off-resonant excitation to the $7P_{1/2}$ state. This can produce leakage error that populates ground-state Zeeman sublevels outside the qubit manifold. In these states the fidelity with the target state is $F_{\rm leak}=0$, in contrast with true depolarizing error with $F_{\sigma}=1/2$. Denoting this leakage probability as $P_{\rm leak}$, and the depolarizing probability (conditioned on not experiencing a leakage error) as $\sigma$, we can express the probability per gate to implement the desired unitary as $C=(1-P_{\rm leak})(1-\sigma)$. With this definition, the data is then fit to $\frac{1}{2}+\frac{\mathrm{SPAM}}{2}C^{N}$, where $\mathrm{SPAM}$ is a fit parameter that accounts for reduced contrast arising from state preparation and measurement error.

**中文:** 我们用交插随机基准测试（IRB）表征 $R_Z(\phi)$ 门，每个门的角度从 $\phi\in[0,2\pi)$ 随机抽样。根据 $R_Z(\phi)$ 门的实现方式，预计失谐激发至 $7P_{1/2}$ 态所致的散射会明显贡献误差。它可能使布居泄漏至量子比特多重态以外的基态塞曼子能级。这些态相对于目标态的保真度为 $F_{\rm leak}=0$，真正的去极化误差相应给出 $F_\sigma=1/2$。将泄漏概率记为 $P_{\rm leak}$，并将以未发生泄漏误差为条件的去极化概率记为 $\sigma$，则每门实现所需幺正操作的概率为 $C=(1-P_{\rm leak})(1-\sigma)$。按此定义，数据拟合为 $\frac12+\frac{\mathrm{SPAM}}2 C^N$，其中拟合参数 $\mathrm{SPAM}$ 吸收态制备与测量误差导致的对比度降低。

<a id="S023"></a>

**Source:** PDF p.13 · S023

**Original:** We can express the fidelity $F_{\mathrm{RZ}}$:

**中文:** 保真度 $F_{\mathrm{RZ}}$ 可以写成

<a id="E001"></a>

**Source:** PDF p.13 · E001 · Eq. (1) · [核对原图](assets/equations/E001.webp)

$$
F_{\mathrm{RZ}}=P_{\rm leak}F_{\rm leak}+(1-P_{\rm leak})\sigma F_{\sigma}+(1-P_{\rm leak})(1-\sigma)
$$

<a id="S024"></a>

**Source:** PDF p.13 · S024

**Original:** Using $F_{\rm leak}=0$ and $F_{\sigma}=1/2$, this yields

**中文:** 代入 $F_{\rm leak}=0$ 和 $F_\sigma=1/2$，得到

<a id="E002"></a>

**Source:** PDF p.13 · E002 · Eq. (2) · [核对原图](assets/equations/E002.webp)

$$
F_{\mathrm{RZ}}=(1-P_{\rm leak})(1-\sigma/2)
$$

> **解读 · 从循环极化分出泄漏和去极化**
>
> 把一次门分成三种互斥情形：泄漏、存活且去极化、存活且理想。对应目标重叠为 $0$、$1/2$、$1$，分别乘以各自概率就是[式 (1)](#E001)。代入便得到[式 (2)](#E002)。由 $C$ 单独只能得到 $\sigma=1-C/(1-P_{\rm leak})$，因此表中散射模型的 $P_{\rm leak}$ 是一个独立输入。

<a id="S025"></a>

**Source:** PDF p.13 · S025

**Original:** The fidelity extracted from a given cycle polarization $C$ will thus depend on the ratio of depolarization to leakage. Since scattering error is well understood, we choose to model its contribution, and use this assumption in calculating the fidelity. We can predict the scattering error based only on the intermediate-state lifetime and detuning ($\Delta$). For the datasets presented in [Fig. 2](#F002), we find:

**中文:** 因此，从给定循环极化 $C$ 提取的保真度取决于去极化与泄漏的比例。散射误差的机理已得到较充分的理解，因此我们选择用模型估计其贡献，并在保真度计算中采用这一假设。只需中间态寿命和失谐 $\Delta$ 即可预测散射误差。对[图 2](#F002) 的数据集，结果如下。

<a id="T001"></a>

**Source:** PDF p.13 · T001

**原文数据表（无编号及独立表注）** · [核对原表](assets/tables/T001.webp)

| $\Delta/2\pi$ | 拟合 $C$ / Fitted $C$ | 建模 $P_{\rm leak}$ / Modeled $P_{\rm leak}$ | 提取 $\sigma/2$ / Extracted $\sigma/2$ | $1-F_{\mathrm{RZ}}$ |
| --- | --- | --- | --- | --- |
| +885 MHz | 99.65(5)% | 0.125% | 0.11(3)% | 0.24(3)% |
| −2.1 GHz | 99.87(2)% | 0.066% | 0.03(1)% | 0.098(8)% |

<a id="S026"></a>

**Source:** PDF p.13 · S026

**Original:** We attribute the improved depolarizing error at $\Delta/2\pi=-2.1$ GHz to improved laser intensity stability.

**中文:** 我们认为，$\Delta/2\pi=-2.1$ GHz 时去极化误差下降，是激光强度稳定性改善所致。

<a id="pdf-page-15"></a>
<a id="S027"></a>

**Source:** PDF p.13、15 · S027

**Original:** We expect to improve the fidelity of $R_{Z}(\phi)$ operations with larger intermediate-state detuning. For detunings significantly greater than the ground-state hyperfine splitting, the differential light shift and photon scattering rate both scale as $1/\Delta^{2}$, resulting in a fundamental upper bound on the figure-of-merit — the $R_{Z}(\phi)$ rotation angle achieved per scattered photon — of approximately $2\pi\times 700$ radians. By comparison, at $\Delta/2\pi=-2.1$ GHz, this figure-of-merit is approximately $2\pi\times 250$ radians. It is worth noting that this upper bound can also be approached at $\Delta/2\pi=+4.6$ GHz, which is approximately half the ground-state hyperfine splitting. However, at this detuning, both the differential light shift and scattering rate are relatively large. This increased differential light shift is undesirable if the same laser is used for $R_{Z}(\phi)$ and CZ operations, as it can exacerbate qubit-pair decoherence after a CZ gate. Therefore, to minimize such coherence loss, we aim to operate at a larger red detuning to improve $R_{Z}(\phi)$ fidelity.

**中文:** 预计增大中间态失谐可提高 $R_Z(\phi)$ 操作的保真度。当失谐远大于基态超精细分裂时，差分光移和光子散射率均按 $1/\Delta^2$ 缩放，因此性能指标，即每散射一个光子实现的 $R_Z(\phi)$ 旋转角，存在约 $2\pi\times700$ 弧度的基本上限。相比之下，$\Delta/2\pi=-2.1$ GHz 时该指标约为 $2\pi\times250$ 弧度。值得注意的是，$\Delta/2\pi=+4.6$ GHz、约为基态超精细分裂一半时，也可以接近这个上限。但这一失谐下，差分光移和散射率均较大。若同一激光兼做 $R_Z(\phi)$ 和 CZ 操作，较大的差分光移会加剧 CZ 门后的比特对退相干。因此，为尽量减少相干损失，我们计划在更大的红失谐下运行，提高 $R_Z(\phi)$ 保真度。

<a id="H012"></a>
### 6.4 CZ 门校准 ｜ 6.4 Calibration of CZ gates

**Source:** PDF p.15 · H012

<a id="S028"></a>

**Source:** PDF p.15 · S028

**Original:** CZ gate calibration proceeds in two phases. The first phase establishes AOM pulse parameters for resonant Rydberg excitation with the desired two-photon Rabi rate $\Omega$ and component single-photon Rabi rates $\Omega_{459}$ and $\Omega_{1040}$. Operationally, these single-photon rates are established by first setting the 459 nm laser power to give the desired differential light shift on the qubit, then varying the 1040 nm laser power to achieve the desired two-photon Rabi frequency. This is accomplished by iterated time/frequency-domain characterizations of Rydberg Rabi excitation. This calibration is executed sequentially on all qubits in the array in a single circuit, allowing parallelized calibration of all qubits.

**中文:** CZ 门校准分为两步。第一步确定共振里德堡激发所需的 AOM 脉冲参数，以达到目标双光子拉比频率 $\Omega$ 及各分量的单光子拉比频率 $\Omega_{459}$、$\Omega_{1040}$。实际操作中，先把 459 nm 激光功率调到能给比特带来所需差分光移，再调整 1040 nm 激光功率达到所需双光子拉比频率。通过在时域和频域反复表征里德堡拉比激发来完成这一过程。在同一个线路中依次对阵列的每个比特执行校准，从而可以对全部比特并行开展校准。

<a id="S029"></a>

**Source:** PDF p.15 · S029

**Original:** The second phase calibrates the CZ gate pulse sequence, which consists of two components: a Rydberg pulse with sinusoidally modulated phase, followed by single-qubit phase corrections required to produce the canonical CZ gate. The uncorrected gate is calibrated first, by maximizing a cost function ([Fig. 3d](#F003)) that is insensitive to the single-qubit phases. The circuit begins and ends with $R(\theta=\pi/2,\phi=0)\equiv R_{X}(\theta=\pi/2)$ gates, surrounding N pairs of CZ gates, with an $R_{X}(\pi)$ gate interleaved within each pair. These interleaved gates provide the desired insensitivity to the single-qubit phases. A properly tuned gate results in all population returning to $\ket{11}$ and detecting as bright-bright, while any dark signal indicates either a state $\neq\ket{11}$ or atom loss, both of which correspond to a gate imperfection.

**中文:** 第二步校准 CZ 门脉冲序列。它先施加相位呈正弦调制的里德堡脉冲，再施加单比特相位校正以得到标准 CZ 门。首先最大化对单比特相位不敏感的代价函数（[图 3d](#F003)），校准未经相位校正的门。线路以 $R(\theta=\pi/2,\phi=0)\equiv R_X(\theta=\pi/2)$ 门开始和结束，中间是 $N$ 对 CZ 门，每对门之间插入 $R_X(\pi)$ 门。插入门使线路对单比特相位具备所需的不敏感性。正确调校后，全部布居回到 $\ket{11}$，探测结果为双亮。任何暗信号都表示状态偏离 $\ket{11}$ 或发生原子丢失，两者都对应门的不完美。

> **解读 · [图 3d](#F003) 的回波与代价函数**
>
> 若未校正的门可近似分解为 CZ 和局域 $Z$ 相位，相邻两次门之间施加全局 $X$，利用 $XZX=-Z$ 使相同的单体相位在成对门中抵消。把计算基的固定比特翻转跟踪到最后一个分析门，便可用双亮信号作为调参目标。此抵消依赖两次门的单体误差近似相等，泄漏、原子丢失和非重复漂移仍会反映在代价函数中。

<a id="S030"></a>

**Source:** PDF p.15 · S030

**Original:** Using this cost function, we optimize a representation of the gate using six parameters: the amplitude ($A_{0}$), frequency ($\Omega_{\mathrm{mod}}$), and phase offset ($\phi_{0}$) of the 1040 nm phase modulation, as well as the overall pulse duration and two-photon detuning. To compensate for calibration errors, we include separate two-photon detuning corrections for each qubit, though the protocol itself should be symmetric. To optimize these 6 parameters, we utilize a Bayesian optimizer (built on the BoTorch library) with a Gaussian process (GP) surrogate model. This allows us to optimize without making any assumptions about the underlying parameter landscape. Indeed, simulations suggest that our phase modulation waveform is somewhat over-parameterized, leading to the possibility of multiple local optima with similar performance. The optimizer run that preceded the benchmarking data from [Fig. 3](#F003) in the main text is shown in Methods [Fig. 6](#F006). In Methods [Fig. 6b](#F006), we see the overall trajectory of the optimizer, over the course of 85 cost function evaluations, divided into an initial random sampling phase, a main exploration phase, and a final polish phase. [Fig. 6a](#F006) shows the final GP model, evaluated at the sampled parameter values, projected onto each parameter axis. The same data is shown in [Fig. 6c](#F006), projected onto 2D slices of the space. This latter view can be useful for identifying correlations between parameters and finding improved parameterizations. Once an optimized waveform is identified ([Fig. 3c](#F003)), the single-qubit phases are measured via a qubit Ramsey sequence and appropriate corrections are determined.

**中文:** 用这一代价函数优化门的六个参数，包括 1040 nm 光的相位调制幅度 $A_0$、频率 $\Omega_{\mathrm{mod}}$、相位偏移 $\phi_0$，以及总脉冲时长和双光子失谐。虽然协议本身应当对称，我们仍对两个比特分别引入双光子失谐校正，以补偿校准误差。对这六个参数使用基于 BoTorch 的贝叶斯优化器，并以高斯过程（GP）为代理模型，因此无需预设参数空间中的目标函数形貌。模拟表明，所用相位调制波形的参数可能略多于实际所需，因此可能存在多个性能相近的局部最优点。得到正文[图 3](#F003) 的基准测试数据前进行的优化见方法[图 6](#F006)。[图 6b](#F006) 展示了 85 次代价函数评估的整体轨迹，分为初始随机取样、主体探索和最后微调三阶段。[图 6a](#F006) 给出最终 GP 模型在各采样参数处的估计，并投影到各参数轴。[图 6c](#F006) 将同一数据投影到参数空间的二维切片，有助于识别参数相关性和改进参数化方式。一旦确定最优波形（[图 3c](#F003)），就用比特拉姆齐序列测量单比特相位，并确定相应的校正。

<a id="pdf-page-16"></a>
<a id="F006"></a>

**Source:** PDF p.16 · F006 · C006 · [正文位置](#S030)

<a id="C006"></a>

![图 6](assets/figures/F006.webp)

**Original caption:** [Figure 6](#F006): **Calibration of CZ gates.** **a,** 1D projections of the final Gaussian Process model evaluated at the parameter values sampled by the optimizer. **b,** The trajectory of the measured cost function, across three different phases of the optimizer. **c,** 2D projections of the final model, evaluated at the parameter values sampled by the optimizer.

**中文图注:** [图 6](#F006)：**CZ 门校准。a，**最终高斯过程模型在优化器采样参数处计算得到的一维投影。**b，**实测代价函数在优化器三个阶段中的变化轨迹。**c，**最终模型在优化器采样参数处计算得到的二维投影。

<a id="H013"></a>
### 6.5 CZ 门基准测试 ｜ 6.5 Benchmarking of CZ gates

**Source:** PDF p.15 · H013

<a id="S031"></a>

**Source:** PDF p.15 · S031

**Original:** We compute the CZ fidelity from the results of our benchmarking circuits by measuring the probability of the circuits to produce the expected outcomes, which in this case are uniformly $\ket{00}$. In order to account for the possibility for each CZ gate to produce atom loss, leakage, or errors within the qubit subspace, we make use of the information afforded by our non-destructive state-selective readout capability (NDSSR, see [Sec. 4](#H005)). By sequentially performing NDSSR and occupancy measurements, we can determine whether a given atom was retained, and if retained, whether it was in the $F=4$ (bright signal) or $F=3$ (dark signal) ground-state manifold. We therefore separately analyze, to a gate depth of 20, the probability to retain both atoms ($P_{\mathrm{ret}}$) and the probability to observe a dark-dark measurement outcome in the state-selective measurement, given that both atoms were retained ($P_{00|\mathrm{ret}}$) (see [Fig. 3](#F003)). We fit these data to decaying exponentials with asymptotes of zero and one-quarter, respectively, and find a two-atom survival probability of $R=99.62(3)$% per gate and a cycle polarization of $P=99.67(4)$%. The observed cycle depolarization has contributions from true depolarizing error and from leakage to states $\ket{6S_{1/2},m_{F}\neq 0}$. The former asymptotically produces the fully mixed state (with 25% fidelity with the target state), and the latter produces a state that has zero overlap with the desired state. A detailed model for the dynamics of the intermediate-state and Rydberg populations during the gate provides an estimated leakage probability of $P_{\rm leak}=0.10$% per gate. We use this to calculate the CZ fidelity as $F=R\times(1-P_{\rm leak})\times(1-\frac{3}{4}\sigma)$, with $\sigma=(1-P_{\rm leak}-P)/(1-P_{\rm leak})$ the calculated probability of depolarizing error; we find a CZ fidelity of $99.35(4)$%. Using the same leakage rate, we can calculate a CZ fidelity post-selected for atom loss of $F=(1-P_{\rm leak})\times(1-\frac{3}{4}\sigma)=99.73(3)\%$.

**中文:** 我们测量基准测试线路产生预期结果的概率来计算 CZ 保真度，此处预期结果均为 $\ket{00}$。每个 CZ 门都可能造成原子丢失、泄漏或量子比特子空间内的误差。为了区分这些情况，我们利用非破坏性态选择读出（NDSSR，见第 4 节）提供的信息。先做 NDSSR 再测量占据状态，可以判断某个原子是否留存，并在留存时判断它处于 $F=4$（亮）还是 $F=3$（暗）的基态多重态。因此，到门深度 20 为止，我们分别分析两个原子都留存的概率 $P_{\mathrm{ret}}$，以及在两原子都留存的条件下态选择测量呈双暗的概率 $P_{00|\mathrm{ret}}$（[图 3](#F003)）。分别用渐近值为零和四分之一的指数衰减函数拟合两组数据，得到每门双原子存活概率 $R=99.62(3)\%$ 和循环极化 $P=99.67(4)\%$。观测到的循环退极化来自真正的去极化误差和泄漏至 $\ket{6S_{1/2},m_F\neq0}$ 态两部分。前者最终产生完全混合态，与目标态的保真度为 25%，后者则产生与目标态没有重叠的状态。对门操作中中间态和里德堡布居动力学的详细建模，给出每门泄漏概率估计 $P_{\rm leak}=0.10\%$。用 $F=R\times(1-P_{\rm leak})\times(1-\frac34\sigma)$ 计算 CZ 保真度，其中 $\sigma=(1-P_{\rm leak}-P)/(1-P_{\rm leak})$ 是算得的去极化误差概率。结果为 99.35(4)%。用同一泄漏率，排除原子丢失后得到的 CZ 保真度为 $F=(1-P_{\rm leak})\times(1-\frac34\sigma)=99.73(3)\%$。

> **解读 · 从两条衰减曲线计算 CZ 保真度**
>
> 给定 $P=0.9967$ 和 $P_{\rm leak}=0.0010$，有 $\sigma\simeq0.00230$。两比特完全混合态同目标纯态的重叠为 $1/4$，所以条件保真度是 $(1-P_{\rm leak})(1-3\sigma/4)\simeq99.73\%$，再乘以留存率 $R=0.9962$ 得约 99.35%。这里使用原文的渐近值及泄漏模型。[图 7](#F007) 的模拟用于检验由这些选择引入的偏差。

<a id="pdf-page-17"></a>
<a id="S032"></a>

**Source:** PDF p.17 · S032

**Original:** The circuits we use to benchmark CZ gates consist of four steps: (a) preparation of the $\ket{00}$ qubit state; (b) application of a variable number of gate pairs consisting of the same Haar-random SU(2) gate applied to both qubits, followed by a CZ gate; (c) an inversion operation consisting of alternated application of four global $R(\theta,\phi)$ rotations and three CZ gates; and (d) another layer of $N_{\mathrm{pad}}$ Haar-random global SU(2) gates followed by a final inversion operation. Steps b-d in each circuit are constructed so that, in the absence of error, the circuit performs the identity operation on the input $\ket{00}$ state. The final layer of random SU(2) gates is included to hold the total number of single-qubit gates constant at a value $N_{\mathrm{max}}$ as the depth of layer (b) is varied. The data in [Fig. 3](#F003) is a composite of two datasets, acquired concurrently, with $N_{\mathrm{max}}=$ 20 and 24; we verify that this composition does not introduce significant systematic error in the extracted fidelity by simulating the full benchmarking procedure (see [Sec. 6.6](#H014)). We calculate the inversion operation in step (c) as an alternating sequence of four CZ gates and four SU(2) gates, and then we omit the final CZ gate from the circuit because it does not change measurement outcomes. The structure of benchmarking circuits is depicted in [Fig. 3e](#F003). The global SU(2) operations are implemented using a single global $R(\theta,\phi)$ gate and an update to the qubit phase frame, which allows us to use only the global microwave field for the single-qubit gates in the CZ benchmarking circuits.

**中文:** CZ 门基准测试线路含四步。(a) 制备 $\ket{00}$。(b) 施加可变数量的门对，每对先在两个比特上施加同一个 Haar 随机 SU(2) 门，再施加一个 CZ 门。(c) 执行逆转操作，交替施加四个全局 $R(\theta,\phi)$ 旋转和三个 CZ 门。(d) 另加一层 $N_{\mathrm{pad}}$ 个 Haar 随机全局 SU(2) 门，再作最终逆转。每条线路的 (b) 至 (d) 都经过构造，使无误差时输入 $\ket{00}$ 经线路后保持不变。(d) 中的随机 SU(2) 门用于在改变 (b) 的深度时把单比特门总数固定为 $N_{\mathrm{max}}$。[图 3](#F003) 合并了同时采集的两组数据，分别取 $N_{\mathrm{max}}=20$ 和 24。我们模拟完整基准测试过程，验证合并不会给提取的保真度引入显著的系统误差（[第 6.6 节](#H014)）。计算 (c) 的逆转时先采用四个 CZ 和四个 SU(2) 门交替的序列，随后删去最后一个 CZ，因为它不改变测量结果。基准测试线路的结构见[图 3e](#F003)。全局 SU(2) 操作用一个全局 $R(\theta,\phi)$ 门和一次比特相位参考系更新实现，因此 CZ 基准测试的单比特门只需全局微波场。

<a id="H014"></a>
### 6.6 CZ 基准测试模拟 ｜ 6.6 Simulation of CZ benchmarking

**Source:** PDF p.17 · H014

<a id="S033"></a>

**Source:** PDF p.17 · S033

**Original:** We conduct circuit-level simulations of our benchmarking procedure using a model for the CZ gate process. The error model includes transitions from the $\ket{1}$ state to a loss state $\ket{L}$ (no analogous term for the $\ket{0}$ state is included, because only $\ket{1}$ is near-resonantly coupled to the Rydberg state), as well as transitions between $\ket{0}$, $\ket{1}$, $\ket{0_{L}}$ and $\ket{1_{L}}$; the latter two states are leakage states that represent the $\ket{F=3,m_{F}\neq 0}$ and $\ket{F=4,m_{F}\neq 0}$ ground-state Zeeman sublevels and that are detected as $\ket{0}$ and $\ket{1}$ respectively. This model approximates spontaneous transition dynamics between the ground-state Zeeman sublevels, where a more complete model would separately treat all 16 ground states.

**中文:** 我们用 CZ 门过程模型对基准测试进行线路级模拟。误差模型包括从 $\ket{1}$ 跃迁到丢失态 $\ket{L}$，只对 $\ket{1}$ 有这一项，因为它与里德堡态近共振耦合。模型也包含 $\ket{0}$、$\ket{1}$、$\ket{0_L}$ 和 $\ket{1_L}$ 之间的跃迁。后两者是泄漏态，分别代表 $\ket{F=3,m_F\neq0}$ 和 $\ket{F=4,m_F\neq0}$ 的基态塞曼子能级，探测时分别被判作 $\ket{0}$ 和 $\ket{1}$。该模型近似描述了基态塞曼子能级间的自发跃迁动力学。更完整的模型需要分别处理全部 16 个基态。

<a id="S034"></a>

**Source:** PDF p.17 · S034

**Original:** We calculate spontaneous transition probabilities, accounting for (a) interference between coupling of population from $\ket{1}$ and from the Rydberg level $\ket{R}$ to the intermediate state that produces “dark-intermediate-state” ground-Rydberg coupling [[6](#R006)], (b) interference in coupling paths through $\ket{7P_{1/2},F=4,m_{F}=1}$ and $\ket{7P_{1/2},F=3,m_{F}=1}$, (c) the full decay chain from higher-lying $7P_{1/2}$ decay products $5D_{3/2}$ and $7S_{1/2}$, and (d) Rydberg decay-to-ground events. The result is a matrix describing the probability of a spontaneous transition per gate, expressed in the $\{\ket{0},\ket{1},\ket{0_{L}},\ket{1_{L}}\}$ ordered basis:

**中文:** 计算自发跃迁概率时，我们考虑了四种效应。(a) $\ket{1}$ 与里德堡能级 $\ket{R}$ 的布居通向中间态的耦合产生干涉，形成“中间态为暗”的基态–里德堡耦合 [[6](#R006)]。(b) 经 $\ket{7P_{1/2},F=4,m_F=1}$ 和 $\ket{7P_{1/2},F=3,m_F=1}$ 两条耦合路径的干涉。(c) $7P_{1/2}$ 衰变产生的较高能级 $5D_{3/2}$ 和 $7S_{1/2}$ 的完整衰变链。(d) 里德堡态衰变到基态的事件。结果是描述每门自发跃迁概率的矩阵，以 $\{\ket{0},\ket{1},\ket{0_L},\ket{1_L}\}$ 为有序基。

<a id="E003"></a>

**Source:** PDF p.17 · E003 · Eq. (3) · [核对原图](assets/equations/E003.webp)

$$
\begin{pmatrix}17.4&185.0&4.9&165.4\\
18.5&197.5&4.6&177.7\\
31.1&420.3&45.8&1210.0\\
42.1&590.2&52.9&1901.0\end{pmatrix}\times 10^{-6}.
$$

> **解读 · 散射矩阵的读法**
>
> [式 (3)](#E003) 的元素按给定有序基标记，单位因子为 $10^{-6}$，只描述一次门内自发跃迁贡献。完整误差模型还包含单列的原子丢失和 $Z$ 误差概率。把泄漏态按超精细流形归类可简化模拟，也意味着成像可能把某些泄漏态判到亮或暗的计算读出类别。

<a id="S035"></a>

**Source:** PDF p.17 · S035

**Original:** Our error model includes these transition probabilities, as well as a probability per gate to transition from $\ket{1}$ to $\ket{L}$ of 0.39% and an additional single-qubit $Z$ error probability of 0.065%. These latter two probabilities are chosen such that a simulation of the circuits used to obtain the benchmarking data shown in [Fig. 3](#F003) exactly reproduces the observed retention and polarization probabilities per gate. The results of this simulation are shown in [Fig. 7](#F007). The choice of $Z$ as the only Pauli error is well-motivated by the underlying physics, as the dominant source of bit-flip errors is already embodied in the scattering matrix of [Eq. 3](#E003).

**中文:** 除了这些跃迁概率，误差模型还加入每门从 $\ket{1}$ 到 $\ket{L}$ 的 0.39% 跃迁概率，以及 0.065% 的额外单比特 $Z$ 误差概率。后两个概率经过选择，使模拟[图 3](#F003) 基准数据所用线路时，恰好复现测得的每门留存概率和极化概率。模拟结果见[图 7](#F007)。仅选取 $Z$ 作为泡利误差有物理依据，因为比特翻转的主要来源已经由[式 (3)](#E003) 的散射矩阵表示。

<a id="F007"></a>

**Source:** PDF p.18 · F007 · C007 · [正文位置](#S035)

<a id="C007"></a>

![图 7](assets/figures/F007.webp)

**Original caption:** [Figure 7](#F007): **Simulated CZ benchmarking.** **a,** Predicted probability to retain both atoms in a simulated benchmarking run using the error model described in [Sec. 6.6](#H014) and the circuits used to collect the data presented in [Fig. 3](#F003); compare to [Fig. 3f](#F003). **b,** Predicted probability to obtain the expected state-selective measurement outcome, given that both atoms were retained, in the same simulated benchmarking run; compare to [Fig. 3g](#F003). This simulation neglects projection noise. **c,** Results of a simulation of 64 complete benchmarking runs, as described in [Sec. 6.6](#H014). This simulation includes projection noise. The figure depicts the extracted gate error and confidence interval versus the calculated gate error, obtained by averaging over Haar-random two-qubit input states. The inset histogram shows the observed distribution of the difference between these two quantities, normalized to the uncertainty in the extracted gate error in each case. The depicted Gaussian fit to this data has a mean of 0.99 and a standard deviation of 0.74, indicating that (a) our benchmarking procedure systematically underreports fidelity (by roughly 0.04%) and (b) the extracted uncertainty somewhat overstates the statistical uncertainty.

**中文图注:** [图 7](#F007)：**CZ 基准测试的模拟。a，**用[第 6.6 节](#H014)的误差模型和[图 3](#F003) 采集数据所用线路，预测模拟基准测试中两个原子都留存的概率，可与[图 3f](#F003) 比较。**b，**在同一场模拟中，以两原子都留存为条件，预测得到预期态选择测量结果的概率，可与[图 3g](#F003) 比较。这一模拟忽略投影噪声。**c，**按[第 6.6 节](#H014)所述模拟 64 次完整基准测试，纳入投影噪声。图中比较提取的门误差及其置信区间与对 Haar 随机双比特输入态取平均计算的门误差。插图的直方图给出两种误差之差的分布，每次以该次提取的门误差不确定度归一化。高斯拟合的均值为 0.99，标准差为 0.74，说明该基准测试流程系统性低估保真度（约 0.04%），且提取的不确定度略高于统计不确定度。

<a id="S036"></a>

**Source:** PDF p.17 · S036

**Original:** By employing both first-principles and phenomenological inputs, this model provides valuable validation of the benchmarking routine and its analysis. For example, the true asymptote of the probability to observe the dark-dark outcome in the state-selective measurement is certainly different from the 25% that is used for the fit to the data. This difference arises from the depumping from the $F=4$ hyperfine level driven by the 459 nm laser. Nevertheless, we calculate gate fidelities averaged over Haar-random input states and over twelve symmetric stabilizer states that form a 2-design on the two-qubit symmetric subspace [[43](#R043)] to be 99.38% and 99.37%, respectively, for the error model described above that reproduces the experimental observations. These fidelities are greater than and consistent with the 99.35(4)% fidelity extracted from the benchmarking data for both the experimental and simulated datasets. These comparisons suggest that our benchmarking routine adequately characterizes the gate for our gate physics.

**中文:** 这个模型同时采用第一性原理和唯象输入，可以验证基准测试流程及其分析。例如，态选择测量得到双暗结果的实际渐近值肯定有别于拟合所用的 25%，原因是 459 nm 激光引起 $F=4$ 超精细能级退抽运。不过，对上述能复现实验观测的误差模型，分别对 Haar 随机输入态和在双比特对称子空间形成 2-design 的十二个对称稳定子态 [[43](#R043)] 取平均，得到门保真度 99.38% 和 99.37%。两者均比从实验和模拟基准数据提取的 99.35(4)% 略高，且彼此相容。这些比较表明，对于这里的门物理，所用基准流程能够充分表征量子门。

<a id="pdf-page-18"></a>
<a id="S037"></a>

**Source:** PDF p.17–18 · S037

**Original:** To further validate our benchmarking approach, we compare the gate fidelity averaged over Haar-random input states to the fidelity extracted from simulated benchmarking for a variety of error models. These models are obtained from the one thus far described by independently scaling the leakage matrix in [Eq. 3](#E003), the $\ket{1}\rightarrow\ket{L}$ probability, and the single-qubit dephasing probability. Benchmarking runs are simulated with the same number of circuits at each depth, and with the same $N_{\mathrm{max}}$, as used to obtain the data shown in [Fig. 3](#F003), and the simulated analysis routine includes projection noise. Across these runs, the extracted error $\varepsilon_{\mathrm{E}}$ is larger than the true error $\varepsilon_{\mathrm{T}}$ in 86% of runs, with an average difference $\varepsilon_{\mathrm{E}}-\varepsilon_{\mathrm{T}}=0.04$%. We present further quantitative details in [Fig. 7c](#F007).

**中文:** 为进一步验证基准测试方法，我们在不同误差模型下比较对 Haar 随机输入态平均得到的门保真度与模拟基准测试提取值。各模型由前述模型分别缩放[式 (3)](#E003) 的泄漏矩阵、$\ket{1}\rightarrow\ket{L}$ 的概率和单比特退相位概率而来。模拟测试所用的每个深度的线路数量及 $N_{\mathrm{max}}$ 均与[图 3](#F003) 的数据相同，分析也纳入了投影噪声。这些运行中，提取的误差 $\varepsilon_{\mathrm E}$ 在 86% 的情况下大于真实误差 $\varepsilon_{\mathrm T}$，平均差为 $\varepsilon_{\mathrm E}-\varepsilon_{\mathrm T}=0.04\%$。更多定量细节见[图 7c](#F007)。

<a id="H015"></a>
### 6.7 扫描光束寻址中的光学串扰及其缓解 ｜ 6.7 Impact and mitigation of optical crosstalk in the scanned-beam addressing architecture

**Source:** PDF p.18 · H015

<a id="S038"></a>

**Source:** PDF p.18 · S038

**Original:** In our addressing geometry, the lasers that drive Rydberg excitation propagate perpendicular to and are focused in the plane of the atomic qubit array, across which their foci are scanned using acousto-optic deflectors. System level performance considerations (e.g. increasing qubit count and connectivity) exert pressure to reduce spacing in atom arrays. While in principle addressing beams’ spatial profiles can be shaped to effectively eliminate intensity on non-target atoms (which we refer to as “crosstalk”), in practice crosstalk elimination is challenging over large optical field of view, for optical systems consisting of many optical surfaces, and for atom separations that approach the optical wavelength. For example, given 6 $\mu$m qubit spacing and 3 $\mu$m spot radii for Gaussian Rydberg beams, one predicts an intensity crosstalk $\eta$, the ratio of intensity on a neighboring spectator site to peak intensity, of $0.03$%. In practice atomic measurements suggest $\eta$ up to 10 times larger in the worst case, likely due to the impact of wavefront distortions introduced by optical surface imperfections. The practical inevitability of crosstalk motivates a discussion of two of its primary effects and their relevance to high-fidelity and fault-tolerant operation of our neutral-atom quantum processor.

**中文:** 在此寻址几何中，驱动里德堡激发的激光垂直于原子比特阵列平面传播并聚焦在该平面，通过声光偏转器在平面内扫描焦点。提高比特数和连接性之类的系统性能目标要求缩小原子间距。原则上可通过整形寻址光束的空间分布，使非目标原子处几乎没有光强，这部分残余光强称为“串扰”。实际中，当光学视场宽、系统含多个光学表面，或原子间距接近光学波长时，很难消除串扰。例如，比特间距为 6 $\mu$m，高斯里德堡光束的光斑半径为 3 $\mu$m 时，预计光强串扰 $\eta$，即相邻旁观位点的光强与峰值光强之比，为 0.03%。原子实测表明，最坏情况下 $\eta$ 可达到预计值的 10 倍，可能是因为光学表面不完善造成波前畸变。串扰在实际中难以避免，下面讨论它的两个主要效应及其对这台处理中性原子量子计算机实现高保真与容错运行的影响。

<a id="H016"></a>
#### 6.7.1 光学串扰对纠缠门误差的影响 ｜ 6.7.1 Effect of optical crosstalk on entangling gate error

**Source:** PDF p.19 · H016

<a id="pdf-page-19"></a>
<a id="S039"></a>

**Source:** PDF p.19 · S039

**Original:** In an entangling gate multiple atoms are addressed by different fields, and crosstalk error contributions fundamentally arise due to the interference between the direct addressing field and the crosstalk field on each atom. If this interference can be compensated, for example by appropriately modulating the intensities of the fields, then the error contribution vanishes. However, such compensation presents a challenging control problem, suggesting that a different solution is more promising: we take an approach where the frequency of this interference $\omega_{X}$ can be made much larger than the Rabi frequency $\Omega$ describing the gate dynamics. Simulations confirm that as the ratio $\omega_{X}/\Omega$ increases, the Rabi dynamics average over this increasingly fast perturbation, allowing the desired gate dynamics to be realized. They also reveal that achieving a ratio of $\omega_{X}/\Omega$ of about 50 is sufficient, for the particular crosstalk intensities we investigate, to make the CZ error contribution from optical crosstalk negligible compared to error correction thresholds. Our system currently operates at $\omega_{X}/\Omega\approx 5$, but with modifications to the frequency/diffraction-order of the pulse shaping AOMs, it is straightforward to reach $\omega_{X}/\Omega>50$. This modeling suggests that maintaining a sufficiently large beatnote between neighboring addressing beams is a straightforward and effective way to mitigate crosstalk in an individual-addressing architecture. Future work could explore alternative mitigation strategies such as operation at zero beatnote frequency with active or passive stabilization of the relative phase between the two beams.

**中文:** 纠缠门用不同的场寻址多个原子，每个原子处的直接寻址场与串扰场相互干涉，是该类串扰误差的根源。如果能够补偿这种干涉，例如适当调制各场的光强，它的误差贡献就会消失。但这样的补偿在控制上相当困难。一条更有希望的途径是使干涉频率 $\omega_X$ 远高于描述门动力学的拉比频率 $\Omega$。模拟证实，随着 $\omega_X/\Omega$ 增大，拉比动力学会平均掉愈发迅速的扰动，从而实现所需的门动力学。模拟也表明，对于我们考察的串扰强度，$\omega_X/\Omega$ 约为 50 时，光学串扰给 CZ 带来的误差相比纠错阈值可忽略。现有系统运行于 $\omega_X/\Omega\approx5$，调整脉冲整形 AOM 的频率或衍射级次即可达到 $\omega_X/\Omega>50$。建模结果表明，维持相邻寻址光束之间足够大的拍频，是减弱单独寻址架构中串扰的直接有效方法。后续也可研究其他缓解策略，例如在零拍频下运行并主动或被动稳定两束光的相对相位。

<a id="S040"></a>

**Source:** PDF p.19 · S040

**Original:** We depict simulations of the impact of optical crosstalk on single-atom Rabi oscillations to the Rydberg state and on CZ error in [Fig. 8](#F008).

**中文:** [图 8](#F008) 给出模拟结果，展示光学串扰对单原子到里德堡态的拉比振荡和 CZ 门误差的影响。

<a id="pdf-page-20"></a>
<a id="F008"></a>

**Source:** PDF p.20 · F008 · C008 · [正文位置](#S040)

<a id="C008"></a>

![图 8](assets/figures/F008.webp)

**Original caption:** [Figure 8](#F008): **Optical crosstalk effect on CZ gates. a,** Representative simulated trajectories for Rabi oscillations between the $6S_{1/2}$ ground state and the $69S_{1/2}$ Rydberg level, including the effect of optical crosstalk from Rydberg-excitation light addressing a neighboring site. The crosstalk intensity used in the simulation is 5 $\times$ higher than the intensity 6 $\mu\rm m$ from the center of a Gaussian beam with 3 $\mu\rm m$ waist radius at $1/e^{2}$ of peak intensity (see main text). An important parameter is the crosstalk frequency $\omega_{X}$ relative to the frequency $\Omega=2\pi\times 3$ MHz of Rabi oscillations, and three values for this parameter are shown: $\omega_{X}/\Omega=1$ (dotted trajectories), 5 (dashed trajectories), and 20 (solid trajectories). For each crosstalk frequency we display two trajectories (distinguishable by color), with different phase relationships between the crosstalk fields for each trajectory, highlighting the sensitivity to this phase relationship for $\omega_{X}/\Omega=1$. Simulations include both Rabi frequency and light-shift oscillations that arise due to optical crosstalk, and include no other error sources. **b,** Calculated CZ error as a function of the ratio $\omega_{X}/\Omega$. The error can be made smaller by increasing this ratio. At ratios greater than about 6 regular structure appears, with error minima when the gate duration is an integer multiple of the crosstalk period. The inset shows this structure over a smaller range, with vertical lines indicating the frequencies at which this integral relationship is satisfied; it also emphasizes our discrete sampling of the ratio $\omega_{X}/\Omega$ in the simulation. We find that the gate error is approximately proportional to the crosstalk intensity, for which we depict two values here.

**中文图注:** [图 8](#F008)：**光学串扰对 CZ 门的影响。a，**从 $6S_{1/2}$ 基态到 $69S_{1/2}$ 里德堡能级的拉比振荡模拟轨迹，计入寻址相邻位点的里德堡激发光所引起的串扰。模拟用的串扰光强为从高斯光束中心偏移 6 $\mu$m 处光强的 5 倍，光束在峰值强度 $1/e^2$ 处的束腰半径为 3 $\mu$m（见正文）。关键参数是串扰频率 $\omega_X$ 与拉比振荡频率 $\Omega=2\pi\times3$ MHz 的比值。图示 $\omega_X/\Omega=1$（点线）、5（虚线）和 20（实线）。每个串扰频率下用不同颜色给出两条轨迹，对应串扰场之间不同的相位关系，表明 $\omega_X/\Omega=1$ 时对相位关系敏感。模拟纳入光学串扰产生的拉比频率和光移振荡，其余误差源均忽略。**b，**计算的 CZ 门误差随 $\omega_X/\Omega$ 的变化。增大该比值可降低误差。比值大于约 6 时出现规则结构，门时长为串扰周期整数倍时误差最小。插图放大较小的区间，竖线标出满足整数倍关系的频率，也显示了模拟对 $\omega_X/\Omega$ 的离散取样。门误差与串扰光强近似成正比，图中绘出两种串扰光强的结果。

<a id="H017"></a>
#### 6.7.2 光学串扰对旁观比特的影响 ｜ 6.7.2 Effect of optical crosstalk on spectator qubits

**Source:** PDF p.19 · H017

<a id="S041"></a>

**Source:** PDF p.19 · S041

**Original:** During implementation of an $R_{Z}(\phi)$ or CZ gate, the addressing lasers irradiate spectator qubits with some small crosstalk intensity. In the case of an $R_{Z}(\phi)$ gate, crosstalk from the 459 nm laser produces an unintended $R_{Z}(\phi_{X})$ gate on spectator qubits, where $\phi_{X}=\eta\phi$ for relative crosstalk intensity $\eta$. The realized $R_{Z}(\phi_{X})$ rotation implements the desired identity operation on the spectator qubit with an expected error $\epsilon_{X}=\frac{2}{3}\sin^{2}{\left(\phi_{X}/2\right)}$ for a Haar-random input spectator state. This error is quadratic in the crosstalk intensity $\eta$. As an example, if we take $\eta=0.003$ as an approximate description of our current system, for $\phi=\pi$ we have $\epsilon_{X}=1.5\times 10^{-5}$.

**中文:** 实施 $R_Z(\phi)$ 或 CZ 门时，寻址激光也会以较小的串扰光强照射旁观比特。对 $R_Z(\phi)$ 门，459 nm 光束的串扰使旁观比特受到非预期的 $R_Z(\phi_X)$ 旋转，其中 $\phi_X=\eta\phi$，$\eta$ 为相对串扰光强。对 Haar 随机的旁观比特输入态，该旋转相对于预期恒等操作的误差为 $\epsilon_X=\frac23\sin^2(\phi_X/2)$。在小串扰条件下，这一误差随 $\eta$ 的平方变化。例如，以 $\eta=0.003$ 近似描述当前系统，当 $\phi=\pi$ 时，$\epsilon_X=1.5\times10^{-5}$。

> **解读 · 旁观比特 $Z$ 误差为何从二次项起算**
>
> 单比特相对恒等门的平均保真度是 $(|\operatorname{Tr}R_Z(\phi_X)|^2+2)/6$。代入迹 $2\cos(\phi_X/2)$，有 $1-F=(2/3)\sin^2(\phi_X/2)\simeq\phi_X^2/6$。因为 $\phi_X=\eta\phi$，小串扰下是 $\eta^2$。同一旁观比特在具体线路中的相干累积取决于门序，平方律本身不提供线路误差上界。

<a id="S042"></a>

**Source:** PDF p.19 · S042

**Original:** In the case of a CZ gate, the 459 nm laser applies a similar undesired $R_{Z}(\phi_{X})$ rotation to spectator qubits. For our current parameters, the rotation applied to a spectator qubit by a CZ gate is equivalent to that from an $R_{Z}(\phi=1.7\pi)$ gate on the target qubit, for which we calculate $\epsilon_{X}=4.3\times 10^{-5}$ for $\eta=0.003$.

**中文:** 实施 CZ 门时，459 nm 激光也会对旁观比特施加类似的非预期 $R_Z(\phi_X)$ 旋转。在当前参数下，CZ 门给旁观比特施加的旋转等效于目标比特上 $R_Z(\phi=1.7\pi)$ 门产生的串扰。据此计算，$\eta=0.003$ 时 $\epsilon_X=4.3\times10^{-5}$。

<a id="S043"></a>

**Source:** PDF p.19 · S043

**Original:** The impact of these spectator-qubit rotations on overall circuit fidelity is circuit dependent. We estimate the impact using simple assumptions: that every qubit is targeted by the same number of $R_{Z}(\phi)$ gates, and that every nearest-neighbor pair is targeted by the same number of CZ gates. We calculate an effective adjustment to the fidelities of the $R_{Z}(\phi)$ and CZ gates on a given atom by including error accumulated during other $R_{Z}(\phi)$ and CZ gates in which that atom is a nearest-neighbor spectator. In a square lattice under this assumption, the ratio of nearest-neighbor-spectator/target $R_{Z}(\phi)$ rotations a given qubit experiences is 4, while for CZ gates this ratio is 3. We can therefore add an effective, heuristic error contribution to the $R_{Z}(\phi)$ gate error budget of $4\times 1.5\times 10^{-5}=6\times 10^{-5}$. To the CZ gate error budget we add an analogous $2\times 3\times 4.3\times 10^{-5}=2.6\times 10^{-4}$, where the first factor of 2 arises from the number of qubits participating in the gate. This suggests that reducing the crosstalk intensity may be important for future fault-tolerant operation, but a more complete analysis should calculate the circuit-specific impact. Another possibility that should be explored is crosstalk-aware compilation [[37](#R037)], in which the native gate set contains gates not of the form $R_{Z}(\phi)\otimes I\otimes...\otimes I$, but instead $R_{Z}(\phi)\otimes R_{Z}(\eta_{1}\phi)\otimes...\otimes R_{Z}(\eta_{n}\phi)$ and similar for the CZ gate.

**中文:** 旁观比特旋转对整体线路保真度的影响因线路而异。我们用一组简单假设作估计：每个比特经历相同数量的目标 $R_Z(\phi)$ 门，每对最近邻比特经历相同数量的目标 CZ 门。把某个原子作为最近邻旁观者时在其他 $R_Z(\phi)$ 和 CZ 门操作中累积的误差计入，即可求出对该原子上的两种门保真度的有效修正。在上述假设下，方形晶格中一个比特作为最近邻旁观者与作为目标接受 $R_Z(\phi)$ 旋转的次数比为 4，CZ 门的相应比例为 3。因此可在 $R_Z(\phi)$ 误差预算中加入有效的启发式贡献 $4\times1.5\times10^{-5}=6\times10^{-5}$。同理，CZ 门预算中加入 $2\times3\times4.3\times10^{-5}=2.6\times10^{-4}$，其中第一个 2 来自参与门的比特数。结果表明，降低串扰光强可能对未来的容错运行很重要，但更完整的分析应计算具体线路的影响。另一种值得研究的方法是串扰感知编译 [[37](#R037)]，把原生 $R_Z$ 门建模为 $R_Z(\phi)\otimes R_Z(\eta_1\phi)\otimes\dots\otimes R_Z(\eta_n\phi)$，以取代 $R_Z(\phi)\otimes I\otimes\dots\otimes I$，CZ 门也可作类似处理。

<a id="S044"></a>

**Source:** PDF p.19 · S044

**Original:** There are two more effects arising from the CZ gate that we consider: compared to the 459 nm beam, the differential qubit shift from the 1040 nm Rydberg-excitation beam is smaller by a factor larger than $10^{3}$, so we neglect the very small rotation applied by the 1040 nm crosstalk. Finally, coupling to the Rydberg level may arise from illumination by 1040 nm crosstalk and 459 nm crosstalk. If we assume the same relative crosstalk intensity $\eta$ for both colors, the Rabi frequency of this coupling is $\eta\Omega$, where $\Omega$ is the Rabi frequency for the target qubit. Additionally, the spectator atom’s ground-to-Rydberg transition frequency differs from the target atom’s by (approximately) the value of the light shifts applied to that transition by the Rydberg excitation beams. This produces a ground-to-Rydberg coupling on the spectator atom that is (a) weaker by a factor of $\eta$ and (b) very far detuned. Concretely, for our current system parameters and $\eta=0.003$, we estimate that this coupling is relatively detuned by an amount $\Delta_{X}/\Omega_{X}=10^{3}$. The time-averaged spectator-qubit population in the Rydberg state arising from this coupling is $5\times 10^{-7}$; we therefore fully neglect this effect as well.

**中文:** 我们还考虑 CZ 门引起的另外两种效应。1040 nm 里德堡激发光束造成的差分比特光移比 459 nm 光束小三个数量级以上，因此忽略 1040 nm 串扰所施加的极小旋转。其次，1040 nm 和 459 nm 的串扰照明可能导致到里德堡能级的耦合。若两种波长的相对串扰光强均为 $\eta$，耦合对应的拉比频率为 $\eta\Omega$，其中 $\Omega$ 是目标比特的拉比频率。此外，旁观原子的基态–里德堡跃迁频率与目标原子不同，差值约等于里德堡激发光束对该跃迁施加的光移。于是旁观原子的基态–里德堡耦合强度只有目标原子的 $\eta$ 倍，且远离共振。对当前系统参数和 $\eta=0.003$，我们估计这一相对失谐为 $\Delta_X/\Omega_X=10^3$。它导致的旁观比特在里德堡态上的时间平均布居为 $5\times10^{-7}$，因此也完全忽略该效应。

<a id="H018"></a>
### 6.8 NDSSR 的实现 ｜ 6.8 NDSSR implementation

**Source:** PDF p.21 · H018

<a id="H019"></a>
#### 6.8.1 NDSSR 序列与优化 ｜ 6.8.1 NDSSR sequence and optimization

**Source:** PDF p.21 · H019

<a id="pdf-page-21"></a>
<a id="S045"></a>

**Source:** PDF p.21 · S045

**Original:** Our implementation of non-destructive state-selective readout improves upon the setup demonstrated in [[47](#R047)]. At the end of circuit execution, the bias field is rotated from the z-axis to the x-axis (see [Fig. 1c](#F001) for orientation) along which two counter-propagating, circularly-polarized, near-resonant 852 nm beams optically pump atoms in the upper hyperfine manifold $F=4$ to the stretched state $|F=4,m_{F}=4\rangle$ and scatter photons primarily along the closed transition $|F=4,m_{F}=4\rangle\rightarrow|F=5^{\prime},m_{F}=5^{\prime}\rangle$. The beams are red-detuned from zero-field resonance by $2\pi\times 1.6$ MHz, with one beam further detuned by $2\pi\times 3$ kHz to wash out the standing-wave intensity pattern; the peak beam intensity per beam is estimated to be ${\sim}1$ $\text{mW}/\text{cm}^{2}$, which is close to the saturation intensity of the transition (1.1 $\text{mW}/\text{cm}^{2}$). Atoms that are in the lower hyperfine manifold $F=3$ stay dark during this process. The intensities of the near-resonant beam-pair and the trap laser are modulated out-of-phase, so that the trap laser intensity is minimized while the atoms have a high probability of being excited by the imaging beams. The trap intensity modulation has a nominal duty cycle of 75% and the imaging beam pair has a nominal duty cycle of 15%. The duty cycle and the phase offset of the intensity modulation waveforms are controlled by the DDS cards driving the acousto-optic modulators for the lasers. Because there is no three-dimensional cooling, with only Doppler cooling expected on the imaging beam axis, atom temperature quickly rises during this readout and hence exposure time has to be limited such that atom loss from the trap is minimized while achieving good discrimination between bright and dark distributions of the camera signal. Exposure time of 6 ms was found to be sufficient to provide high bright-dark discrimination fidelity (99.6(2)%). By carefully optimizing the laser power modulation parameters, power balance between counter-propagating beams, and the bias field, we were able to achieve state-average atom-loss probability of ${<}1$% ( [Fig. 4b](#F004)) in a time-averaged trap depth of 1.97 mK (peak trap depth 2.6 mK), which is significantly lower than ${>}10$ mK used in [[47](#R047)] and [[68](#R068)] while achieving better atom loss rate. Preliminary results of further optimization and technical improvements not discussed in this work suggest that the peak trap depth can be lowered to 2 mK while maintaining the state discrimination fidelity and atom loss rate mentioned in [Sec. 4](#H005). In particular, we observed an interesting correlation between the optimal intensity modulation frequency for minimal atom loss and the Zeeman energy difference between $m_{F}$ levels of the upper-hyperfine manifold, which warrants further investigation; for the readout sequence used in this work, we chose a x-bias field of 3.59 G and intensity modulation frequency of 1.32 MHz. Leakage of off-resonant repump laser light due to the finite extinction ratio of acousto-optic switches can result in increased dark-to-bright state leakage at deep trap depths, which accounts for some of the 1.6(5)% dark state discrimination error mentioned in [Sec. 4](#H005).

**中文:** 我们在文献 [[47](#R047)] 的装置上改进了非破坏性态选择读出。线路执行结束时，把偏置场从 z 轴转到 x 轴（坐标见[图 1c](#F001)）。沿 x 轴有两束反向传播、圆偏振、近共振的 852 nm 光，将处在较高超精细多重态 $F=4$ 的原子光抽运到伸展态 $|F=4,m_F=4\rangle$，主要在闭合跃迁 $|F=4,m_F=4\rangle\rightarrow|F=5^{\prime},m_F=5^{\prime}\rangle$ 上散射光子。两束光相对于零场共振红失谐 $2\pi\times1.6$ MHz，其中一束再失谐 $2\pi\times3$ kHz，以抹平驻波光强图样。每束光的峰值光强估计约为 1 $\mathrm{mW/cm^2}$，接近该跃迁 1.1 $\mathrm{mW/cm^2}$ 的饱和光强。处于较低超精细多重态 $F=3$ 的原子在此过程中保持为暗态。近共振光束对和俘获激光的强度采用错相调制，使成像光束激发原子的概率较高时，俘获激光的光强最小。俘获强度调制的标称占空比为 75%，成像光束对为 15%。调制波形的占空比和相位偏移由驱动激光声光调制器的 DDS 卡控制。由于没有三维冷却，预计只有沿成像光束轴的多普勒冷却，原子温度在读出过程中快速上升。所以必须限制曝光时间，兼顾降低光阱原子丢失和有效区分相机信号的亮暗分布。发现 6 ms 曝光足以达到较高的亮暗判别保真度 99.6(2)%。细致优化激光功率调制参数、反向光束的功率平衡和偏置场后，时间平均阱深 1.97 mK（峰值 2.6 mK）时的态平均丢失概率低于 1%（[图 4b](#F004)）。阱深显著小于文献 [[47](#R047)]、[[68](#R068)] 所用的 $>10$ mK，而原子丢失率更低。本文未展开的进一步优化和技术改进初步表明，峰值阱深可降至 2 mK，同时维持第 4 节的态判别保真度与丢失率。具体而言，使原子丢失最少的最佳强度调制频率与较高超精细多重态中 $m_F$ 能级的塞曼能差存在相关性，值得进一步研究。本文读出序列采用 3.59 G 的 x 轴偏置场和 1.32 MHz 的强度调制频率。由于声光开关的消光比有限，失谐再抽运激光的漏光可能在较深光阱中增加暗态到亮态的泄漏，这解释了第 4 节 1.6(5)% 的暗态判别误差的一部分。

<a id="H020"></a>
#### 6.8.2 判别保真度建模 ｜ 6.8.2 Discrimination fidelity modeling

**Source:** PDF p.21 · H020

<a id="S046"></a>

**Source:** PDF p.21 · S046

**Original:** We define discrimination fidelity as the probability of correctly classifying the photo-electron counts as coming from atomic fluorescence. For each qubit trapping site, we define a mask for selecting relevant camera pixels and then compute a weighted sum of raw camera analog-digital units (ADU) for those pixels (note each pixel has a fixed offset, which must be subtracted); the sum is then converted into photo-electron counts by dividing the sum by the EM gain (300) and then multiplying by the pre-amplifier gain (5.16 electrons per ADU count) provided by the EMCCD vendor datasheet. We model the distribution of photo-electron counts $P(x)$ as a mixture of two distributions: exponentially modified Gaussian for the dark distribution $P_{D}(x)$ weighted by the dark counts fraction $A_{D}$, and skew-normal for the bright distribution $P_{B}(x)$ weighted by the bright counts fraction $1-A_{D}$:

**中文:** 我们将判别保真度定义为正确判断光电子计数是否来自原子荧光的概率。对每个比特俘获位点，先以掩模选出相关相机像素，再对这些像素的相机原始模数单位（ADU）加权求和，每个像素的固定偏置都要扣除。将总和除以电子倍增增益 300，再乘以 EMCCD 厂商数据表给出的前置放大增益，即每 ADU 计数 5.16 个电子，换算为光电子计数。光电子计数分布 $P(x)$ 建模为两个分布的混合：暗态分布 $P_D(x)$ 采用指数修正高斯分布，权重为暗态计数比例 $A_D$，亮态分布 $P_B(x)$ 采用偏态正态分布，权重为 $1-A_D$。

<a id="E004"></a>

**Source:** PDF p.21 · E004 · Eq. (4) · [核对原图](assets/equations/E004.webp)

$$
P(x) =A_{D}P_{D}(x)+(1-A_{D})P_{B}(x)
$$

<a id="E005"></a>

**Source:** PDF p.21 · E005 · Eq. (5) · [核对原图](assets/equations/E005.webp)

$$
P_{D}(x) =\frac{1}{2K\sigma_{D}}\exp\left(\frac{1}{2K^{2}}-\left(\frac{x-\mu_{D}}{K\sigma_{D}}\right)\right)\mathrm{erfc}\left(-\frac{(x-\mu_{D})/\sigma_{D}-1/K}{\sqrt{2}}\right)
$$

<a id="E006"></a>

**Source:** PDF p.21 · E006 · Eq. (6) · [核对原图](assets/equations/E006.webp)

$$
P_{B}(x) =\frac{1}{\sqrt{2\pi}\sigma_{B}}\exp\left(-\frac{(x-\mu_{B})^{2}}{2\sigma_{B}^{2}}\right)\left(1+\mathrm{erf}\left(a\frac{x-\mu_{B}}{\sqrt{2}\sigma_{B}}\right)\right)
$$

<a id="pdf-page-22"></a>
<a id="S047"></a>

**Source:** PDF p.21–22 · S047

**Original:** The dark distribution is parametrized by $\mu_{D}$, $\sigma_{D}$, and $K$, which describe the location, scale, and shape of the dark distribution, respectively. The bright distribution is parametrized by $\mu_{B}$, $\sigma_{B}$, and $a$, which describe the location, scale, and shape of the bright distribution, respectively; $\mathrm{erf}(x)$ and $\mathrm{erfc}(x)$ are the error function and the complementary error function. We obtained the following parameter values after fitting the proposed mixture distribution to the SPAM image dataset used in [Fig. 4](#F004): $A_{D}=0.508,\mu_{D}=-0.007,\sigma_{D}=0.600,K=2.363,\mu_{B}=16.897,\sigma_{B}=8.894,a=1.802$ (see [Fig. 9a](#F009) for the fit plot). Regarding the choice of using exponentially modified Gaussian distribution for the dark distribution, we believe that a convolution of normal and Gamma distributions is more appropriate, based on the observation that the EMCCD ADU count per pixel distribution in the dark can be modeled as a mixture of normal (from readout noise) and Erlang distributions (from parallel clock-induced charge noise) [[69](#R069)], but we found that exponentially modified Gaussian distribution fits the data just as well and is easier to compute; skew-normal distribution is chosen for the the bright distribution for a similar reason of convenience.

**中文:** 暗态分布的参数 $\mu_D$、$\sigma_D$ 和 $K$ 分别描述其位置、尺度和形状。亮态分布的参数 $\mu_B$、$\sigma_B$ 和 $a$ 也分别描述其位置、尺度和形状。$\mathrm{erf}(x)$ 和 $\mathrm{erfc}(x)$ 分别为误差函数和互补误差函数。将所提混合分布拟合到[图 4](#F004) 所用 SPAM 成像数据集，得到 $A_D=0.508,\mu_D=-0.007,\sigma_D=0.600,K=2.363,\mu_B=16.897,\sigma_B=8.894,a=1.802$（拟合图见[图 9a](#F009)）。对于暗态分布的选择，我们认为正态分布与 Gamma 分布的卷积更合适，因为观察表明，暗条件下每像素的 EMCCD ADU 计数分布可以建模为正态分布（源于读出噪声）与 Erlang 分布（源于并行时钟诱导电荷噪声）的混合 [[69](#R069)]。不过，指数修正高斯分布同样能拟合好数据，且更易计算。亮态选用偏态正态分布，也是出于类似的计算便利。

<a id="F009"></a>

**Source:** PDF p.22 · F009 · C009 · [正文位置](#S047)

<a id="C009"></a>

![图 9](assets/figures/F009.webp)

**Original caption:** [Figure 9](#F009): **NDSSR discrimination fidelity modeling.** The black-dashed line denotes the optimal discrimination threshold of 8.29 photo-electron counts. **a**, Photo-electron count distribution from the dataset used in [Figure 4](#F004). The red line is a fit to a model that is a mixture of an exponentially modified Gaussian distribution (purple) and a skew-normal distribution (turquoise). The zoomed inset shows the sum of the two component distributions (red) around the optimal discrimination threshold, where there is a small overlap. **b**, Discrimination fidelity estimate as a function of the chosen threshold $\theta$ (dark line) with 1$\sigma$ confidence interval (blue band) obtained from bootstrapping. The zoomed inset shows the discrimination fidelity estimate around the optimal discrimination threshold.

**中文图注:** [图 9](#F009)：**NDSSR 判别保真度建模。**黑色虚线表示最优判别阈值，即 8.29 个光电子计数。**a，**[图 4](#F004) 所用数据集的光电子计数分布。红线是混合模型的拟合结果，包含指数修正高斯分布（紫色）和偏态正态分布（青绿色）。放大插图展示最优阈值附近两个分量分布之和（红线），此处两个分布有小范围重叠。**b，**估计的判别保真度随所选阈值 $\theta$ 的变化（深色线），蓝色带是自助重采样得到的 $1\sigma$ 置信区间。放大插图显示最优阈值附近的判别保真度估计。

<a id="S048"></a>

**Source:** PDF p.22 · S048

**Original:** Once a mixture distribution is fitted to the data, the optimal discrimination threshold $\theta^{*}$ is then determined as the photo-electron count minimizes the sum of classification errors $E_{C}(\theta)$, which is

**中文:** 混合分布拟合后，使分类误差之和 $E_C(\theta)$ 最小的光电子计数就是最优判别阈值 $\theta^*$，误差之和为

<a id="E007"></a>

**Source:** PDF p.22 · E007 · Eq. (7) · [核对原图](assets/equations/E007.webp)

$$
E_{C}(\theta)=A_{D}\int_{\theta}^{\infty}P_{D}(x)\,dx+(1-A_{D})\int_{-\infty}^{\theta}P_{B}(x)\,dx
$$

> **解读 · 判别阈值为何靠近两分布交点**
>
> [式 (7)](#E007) 将暗态落在阈值右侧和亮态落在阈值左侧的概率分别乘以先验。若最优阈值在内部且密度可微，求导给出 $A_D P_D(\theta^*)=(1-A_D)P_B(\theta^*)$。有多个交点时还要比较误差值。8.29 是该数据与模型下估计所得的阈值，分布或类别权重改变时需要重新估计。

<a id="S049"></a>

**Source:** PDF p.22 · S049

**Original:** To estimate the discrimination fidelity $1-E_{C}(\theta^{*})$ using this model, we applied bootstrapping to the SPAM image dataset used in [Fig. 4](#F004): we created 1000 SPAM image subsets, with each subset containing 2000 images randomly sampled from the main dataset with replacement, fit the mixture distribution for the photo-electron counts in each subset and then computed $E_{C}(\theta)$. The bootstrapping result ([Fig. 9b](#F009)) shows that the discrimination fidelity saturates at 99.6% around the discrimination threshold of 8.29 photo-electron counts.

**中文:** 为用这一模型估计判别保真度 $1-E_C(\theta^*)$，我们对[图 4](#F004) 所用的 SPAM 图像数据集进行自助重采样。创建 1000 个 SPAM 图像子集，每个子集从主数据集中有放回地随机抽取 2000 张图像。对每个子集的光电子计数拟合混合分布，再计算 $E_C(\theta)$。重采样结果（[图 9b](#F009)）表明，判别保真度在阈值约为 8.29 个光电子计数处趋于 99.6%。

<a id="H021"></a>
#### 6.8.3 重复测量对采样速率的提升 ｜ 6.8.3 Shot rate enhancement from repetitive measurements

**Source:** PDF p.23 · H021

<a id="pdf-page-23"></a>
<a id="pdf-page-24"></a>
<a id="S050"></a>

**Source:** PDF p.23–24 · S050

**Original:** In our architecture, a measurement cycle is defined by a sequence of repetitive measurements that continues until the maximum measurements allowed per cycle is reached or the atom reservoir is depleted. The shot rate enhancement effect of repetitive measurement was measured by averaging the total execution times of a quantum circuit that prepares a 15-qubit GHZ state with CZ gates for entangling, local $R_{Z}(\phi)$ gate for qubit phase correction and global $R(\theta,\phi)$ gates for applying Hadamard and dynamical decoupling gates. The test circuit consisted of 14 CZ gates, 14 $R_{Z}(\phi)$ gates and 29 $R(\theta,\phi)$ gates. The circuit was repeated three times with each instance requiring at least 400 valid measurements and maximum measurements per measurement cycle limited to seven, and recorded total execution times of 47.7 s, 50.3 s, and 48.1 s which results in an average shot rate of 8.2(2) Hz. In this context, a raw measurement is invalidated if the post-NDSSR occupancy measurement detected an atom loss in the qubit array, and multiple measurements in a measurement cycle are invalidated if analog (laser intensity) and digital (laser lock status) validators detected samples out of validation bounds at the end of a cycle; the total execution time is defined by the time interval between the beginning of pulse sequence compilation and control device initialization and the end of the job data (camera image set) upload to the database. It should be noted that this data was taken when the CZ gate fidelity was significantly lower (average SPAM-corrected Bell state preparation fidelity was 93.1%) than the best CZ gate fidelity demonstrated in this work and the NDSSR bright state atom loss rate was slightly higher ($\sim 1.5$% instead of 1%), resulting in higher atom loss and incurring more measurement invalidation and atom loading and arrangement iterations. We did not repeat the circuit execution for maximum one measurements per measurement cycle, but null circuit (empty circuit) measurements on the same day suggests the shot rate would have been limited to 3.2 Hz even in the absence of gate-induced atom loss.

**中文:** 在我们的架构中，一个测量周期由一系列重复测量组成，达到每周期允许的测量次数上限或耗尽储备原子时结束。为表征重复测量对采样速率的提升，我们对一条制备 15 比特 GHZ 态的线路的总执行时间取平均。线路用 CZ 门建立纠缠，用局域 $R_Z(\phi)$ 门校正比特相位，并借助全局 $R(\theta,\phi)$ 门施加 Hadamard 门和动力学解耦门。测试线路由 14 个 CZ 门、14 个 $R_Z(\phi)$ 门和 29 个 $R(\theta,\phi)$ 门组成。线路重复运行三次，每次至少需要 400 次有效测量，每周期的测量次数上限设为 7。记录的总执行时间分别为 47.7 s、50.3 s 和 48.1 s，平均采样速率为 8.2(2) Hz。若 NDSSR 后的占据测量发现比特阵列有原子丢失，则将该次原始测量判为无效。若周期末的模拟量（激光强度）或数字量（激光锁定状态）校验检测到采样超出允许范围，则该周期内多次测量无效。总执行时间从脉冲序列编译和控制设备初始化开始，至作业数据（相机图像集）上传数据库结束。应注意，采集这组数据时，CZ 门保真度明显低于本文展示的最佳值（经 SPAM 校正的平均贝尔态制备保真度为 93.1%），NDSSR 亮态原子丢失率也略高（约 1.5%，而非 1%）。这增加了原子丢失，无效测量和重新加载、排列原子的次数也更多。我们没有用每周期最多一次测量的配置重复运行这条线路。但同日的空线路测量表明，即使没有量子门引起的原子丢失，采样速率也会受限于 3.2 Hz。

> **解读 · [图 10](#F010) 的循环与有效采样**
>
> 一次执行先作态选择读出，再用占据测量检查阵列。前者读出逻辑态，后者检查原子是否仍在，决定测量是否有效和是否进入补位环节。若一个周期可得到 $m$ 次有效测量，固定加载与监测用时 $T_0$ 的每次摊销为 $T_0/m$，逐次发生的态制备、成像和新增的拉曼边带冷却用时仍要单独计入。

<a id="F010"></a>

**Source:** PDF p.23 · F010 · C010 · [正文位置](#S050)

<a id="C010"></a>

![图 10](assets/figures/F010.webp)

**Original caption:** [Figure 10](#F010): **NDSSR control flow.** Control flow of an NDSSR experiment cycle, with approximate duration for each step. At the step with green solid arrow and dotted black arrow, if an atom loss is detected from the qubit array or if the atom reservoir does not have enough resources for rearrangement, the control sequence follows the dotted black arrow. Otherwise, the green arrow is followed. When the required number of measurements has been collected or the atom reservoir runs out of atoms, the control sequence segues into the monitor block (not shown, duration $\sim 10\,\text{ms}$) to check laser intensity and lock status. Once the monitoring data is gathered and processed over the network ($\sim 20\,\text{ms}$), feedback corrections are applied to actuators and another cycle is launched. If the Raman sideband cooling step is enabled, an extra step is inserted between the state initialization and the circuit execution step, which effectively adds an extra 52 ms duration with our existing parameters.

**中文图注:** [图 10](#F010)：**NDSSR 控制流程。**图中给出一个 NDSSR 实验周期的控制流程和各步骤的大致时长。在有绿色实线箭头和黑色点线箭头的步骤，如果发现比特阵列有原子丢失，或储备原子不足以重排，就沿黑色点线箭头执行，否则沿绿色箭头执行。达到所需测量次数或储备原子用尽后，控制序列转入监测模块（图中未画出，时长约 10 ms），检查激光强度和锁定状态。通过网络采集并处理监测数据（约 20 ms）后，对执行器施加反馈校正，启动下一周期。启用拉曼边带冷却时，会在态初始化与线路执行之间插入一个步骤，现有参数下额外耗时约 52 ms。

<a id="H022"></a>
### 6.9 致谢 ｜ 6.9 Acknowledgements

**Source:** PDF p.24 · H022

<a id="S051"></a>

**Source:** PDF p.24 · S051

**Original:** We gratefully acknowledge contributions from Alan Doak, Alex Olivas, Brenden Villars, Bryna Guriel, Cody Mart, Chris Wood, David Owusu-Antwi, Denny Dahl, Emma Brann, Evan Salim, Jan Preusser, Jean-Philippe Feve, John Sivak, Jonathan Cohen, Jorge Gomez, Josh Behne, Josh Cherek, Karen Rosenthall, Marie Grubb, Marissa McMaster, Matt Ebert, Rob Williamson, Robin Keus, Ryan Prior, Salahedeen Issa, Stephanie Lee, Steven Kitchen, and Steven Sedig.

**中文:** 谨向以下人员致谢，感谢他们的贡献：Alan Doak、Alex Olivas、Brenden Villars、Bryna Guriel、Cody Mart、Chris Wood、David Owusu-Antwi、Denny Dahl、Emma Brann、Evan Salim、Jan Preusser、Jean-Philippe Feve、John Sivak、Jonathan Cohen、Jorge Gomez、Josh Behne、Josh Cherek、Karen Rosenthall、Marie Grubb、Marissa McMaster、Matt Ebert、Rob Williamson、Robin Keus、Ryan Prior、Salahedeen Issa、Stephanie Lee、Steven Kitchen 和 Steven Sedig。

<a id="H023"></a>
### 6.10 作者贡献 ｜ 6.10 Author contributions

**Source:** PDF p.24 · H023

<a id="S052"></a>

**Source:** PDF p.24 · S052

**Original:** AGR, DM, TWN, WCC, DMG, AMS, DCC, MCG, MTL, GTH, ILB, TO, EC, MS, MY, SDS, AJF, RAJ, KWK, FM, IVV, MLW, MI, PTM, JRT, MKD, JRG, MRB, JKM, AR, and TMG contributed to the design and construction of the apparatus hardware, AGR, DM, TWN, WCC, AMS, NGP, DCC, TGB, MTL, GTH, DG, ILB, TBL, CC, PG, VO, PG, EC, MJB, MEB, AKT, EBJ, RAJ, KWK, SYE, DAB, CPS, IVV, JJM, PTM, JRT, MKD, JRG, NANM, CJGJ, PJR, LLH, PDB, RR, and MAP contributed to the control system and software stack. AGR, DM, TWN, WCC, DCC, MTL, GTH, CC, PG, VO, EC, EBJ, RAJ, KWK, IVV, PTM, JRT, MKD, and JRG contributed to operating the apparatus and collecting the data. AGR, DM, TWN, WCC, DMG, DCC, MTL, GTH, ILB, CC, PG, VO, TO, PG, JMG, EC, MS, EBJ, JDM, RAJ, KWK, IVV, JAM, PTM, JRT, MKD, JRG, NANM, AC, TMG contributed to analysing data, AGR, DM, TWN, WCC, DCC, MTL, GTH, CC, EC, MS, MY, EBJ, JDM, KWK, IVV, JRT, JRG, RR, TMG, and MAP contributed to theoretical analysis and simulation. The manuscript was written by AGR, DM, TWN, WCC, DCC, and MS. The project was supervised by AGR, TWN, WCC, DCC, DG, PG, TO, MEB, MS, JJM, and MI.

**中文:** AGR、DM、TWN、WCC、DMG、AMS、DCC、MCG、MTL、GTH、ILB、TO、EC、MS、MY、SDS、AJF、RAJ、KWK、FM、IVV、MLW、MI、PTM、JRT、MKD、JRG、MRB、JKM、AR 和 TMG 参与设备硬件的设计与搭建。AGR、DM、TWN、WCC、AMS、NGP、DCC、TGB、MTL、GTH、DG、ILB、TBL、CC、PG、VO、PG、EC、MJB、MEB、AKT、EBJ、RAJ、KWK、SYE、DAB、CPS、IVV、JJM、PTM、JRT、MKD、JRG、NANM、CJGJ、PJR、LLH、PDB、RR 和 MAP 参与控制系统及软件栈的开发。AGR、DM、TWN、WCC、DCC、MTL、GTH、CC、PG、VO、EC、EBJ、RAJ、KWK、IVV、PTM、JRT、MKD 和 JRG 参与运行设备和采集数据。AGR、DM、TWN、WCC、DMG、DCC、MTL、GTH、ILB、CC、PG、VO、TO、PG、JMG、EC、MS、EBJ、JDM、RAJ、KWK、IVV、JAM、PTM、JRT、MKD、JRG、NANM、AC、TMG 参与数据分析。AGR、DM、TWN、WCC、DCC、MTL、GTH、CC、EC、MS、MY、EBJ、JDM、KWK、IVV、JRT、JRG、RR、TMG 和 MAP 参与理论分析和模拟。AGR、DM、TWN、WCC、DCC 和 MS 撰写手稿。AGR、TWN、WCC、DCC、DG、PG、TO、MEB、MS、JJM 和 MI 负责项目监督。

<a id="H024"></a>
### 6.11 数据可用性 ｜ 6.11 Data availability

**Source:** PDF p.24 · H024

<a id="S053"></a>

**Source:** PDF p.24 · S053

**Original:** The data presented here are available from the corresponding author on reasonable request.

**中文:** 在提出合理请求后，可向通讯作者获取本文所报告的数据。

<a id="H025"></a>
### 6.12 利益冲突 ｜ 6.12 Competing interests

**Source:** PDF p.24 · H025

<a id="S054"></a>

**Source:** PDF p.24 · S054

**Original:** AGR, DM, TWN, WCC, DMG, AMS, NGP, DCC, MCG, TGB, MTL, GTH, DG, ILB, TBL, CC, PG, VO, TO, PG, JMG, EC, MJB, MEB, MS, AKT, MY, SDS, EBJ, AJF, JDM, RAJ, KWK, SYE, DAB, FM, CPS, IVV, JJM, MLW, JAM, MI, PTM, JRT, MKD, JRG, NANM, MRB, CJGJ, PJR, JKM, AR, LLH, PDB, RR, AC, MAP are employees and/or shareholders of ColdQuanta, Inc d.b.a. Infleqtion.

**中文:** AGR、DM、TWN、WCC、DMG、AMS、NGP、DCC、MCG、TGB、MTL、GTH、DG、ILB、TBL、CC、PG、VO、TO、PG、JMG、EC、MJB、MEB、MS、AKT、MY、SDS、EBJ、AJF、JDM、RAJ、KWK、SYE、DAB、FM、CPS、IVV、JJM、MLW、JAM、MI、PTM、JRT、MKD、JRG、NANM、MRB、CJGJ、PJR、JKM、AR、LLH、PDB、RR、AC、MAP 是 ColdQuanta, Inc（以 Infleqtion 名义经营）的雇员和／或股东。

## 术语对照

| English | 中文 | 在本文中的含义 |
| --- | --- | --- |
| individual optical addressing | 单独光学寻址 | 单独选择阵列中的原子施加控制 |
| mid-circuit shuttling | 线路中途搬运 | 在线路内改变原子位置 |
| Rydberg blockade | 里德堡阻塞 | 相互作用移动双激发的共振频率 |
| acousto-optic deflector (AOD) | 声光偏转器 | 以频率控制光束偏转 |
| differential light shift | 差分光移 | 两个比特能级的光移之差 |
| beatnote | 拍频 | 相干光场干涉的频差 |
| spectator qubit | 旁观比特 | 当前门操作未选中的比特 |
| randomized benchmarking (RB) | 随机基准测试 | 用随机线路及返回概率随深度的衰减估计误差 |
| interleaved randomized benchmarking (IRB) | 交插随机基准测试 | 在参考随机序列中交插目标门 |
| cycle polarization | 循环极化 | 拟合得到的单位循环衰减因子 |
| leakage | 泄漏 | 原子仍在而布居离开计算子空间 |
| atom loss | 原子丢失 | 原子离开俘获位点 |
| erasure conversion | 擦除转换 | 使部分故障带有位置标记 |
| non-destructive state-selective readout (NDSSR) | 非破坏性态选择读出 | 区分逻辑态且以高概率保留原子 |
| occupancy readout | 占据读出 | 检测位点是否有原子 |
| state preparation and measurement (SPAM) | 态制备与测量 | 基准测试和读出分析中的相关误差项 |
| stretched state | 伸展态 | 具有最大磁量子数绝对值的态 |
| shot rate | 采样速率 | 单位时间完成的有效测量次数，具体口径见第 6.8.3 节 |

## 阅读提示

结合图 3 和第 6.4–6.7 节看 CZ 门的脉冲、基准和误差模型。图 4、图 9 和图 10 分别给出读出计数数据、判别模型与复用时序。原文数值差异记录在 [translation_notes.md](translation_notes.md)。
