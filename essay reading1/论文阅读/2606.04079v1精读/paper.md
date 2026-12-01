# 基于环面码的量子纠错：全文中英对照与逐段解读

**Quantum error correction with the toric code** · Atom Computing and Collaborators · arXiv:2606.04079v1 · 2026 年 6 月

本版依据用户提供的 19 页 PDF，包含完整正文、作者机构、62 条参考文献及补充材料。英文和中文逐块对应；“解读”是独立注释，不属于作者原文。公式采用便于离线阅读的线性数学记法，精确排版可核对 [源 PDF](original.pdf)。

建议使用 [三栏阅读版](reader.html)，或另读 [深度解读与相关工作](analysis.md)。原文不一致之处和翻译范围见 [翻译说明](translation_notes.md)。

## 目录

- [论文信息](#sec-meta)
- [摘要](#sec-abstract)
- [I 引言](#sec-intro)
- [II 架构](#sec-architecture)
- [III 具有损失容忍性的扭曲环面码存储](#sec-code)
- [IV 可反复执行的综合征提取](#sec-continuous)
- [V 随码距增大的逻辑抑错](#sec-logical)
- [VI 超过物理原子寿命的重复码存储](#sec-repetition)
- [VII 展望](#sec-outlook)
- [作者与机构](#sec-authors)
- [补充材料](#sec-suppmeta)
- [SI 存储区再装载时序](#sec-reload)
- [SII 单量子比特门](#sec-gates)
- [SIII 扭曲环面码](#sec-geometry)
- [SIII.A 交换式综合征提取时序](#sec-schedule)
- [SIV 损失感知解码](#sec-decoding)
- [SV 错误参数](#sec-parameters)
- [SVI 模拟](#sec-simulation)
- [SVII 补充数据](#sec-suppdata)
- [参考文献（原 PDF p.9–10）](#sec-references)
- [深度解读与相关工作](#critical-notes)


<a id="sec-meta"></a>

## 论文信息


<a id="M001"></a>

### 论文信息

**Source:** p.1 M001 · [PDF 第 1 页](original.pdf#page=1)

**Original:** Quantum error correction with the toric code Atom Computing and Collaborators (Dated: June 2026)

**中文:** 基于环面码的量子纠错。Atom Computing 及合作者。日期：2026 年 6 月。

**解读（非原文）:** 本阅读版以用户提供的 19 页 PDF 为准；网页仅用于核对元信息和相关工作。正文“首次”等表述保留为作者在该版本中的主张。


---


<a id="sec-abstract"></a>

## 摘要


<a id="S001"></a>

**Source:** p.1 S001 · [PDF 第 1 页](original.pdf#page=1)

**Original:** Quantum computing platforms based on arrays of tweezer-confined neutral atoms have recently emerged as a competitive modality thanks to a direct path toward high qubit count, rapidly advancing operation fidelities, and their ability to execute circuits with arbitrary qubit connectivity. These features will enable the use of efficient error correction schemes with high encoding-rates, time-efficient decoding, and resource-efficient architectures based on transversal gates. With these goals in mind, recent state of the art neutral atom demonstrations focus on the transition from the use of physical qubits to error-corrected logical qubits, but to date there has been no demonstration of repeated error correction scalable to arbitrary depth. Here, we demonstrate many cycles of syndrome extraction in a toric quantum error correcting code, using mid-circuit measurement and replacement of lost qubits, including reloading of a qubit reservoir for indefinite coherent operation. We characterize the logical error rate after up to 90 cycles, showing that logical information can be preserved through multiple rounds of qubit reloading. Comparing two distances of the code up to 8 rounds of syndrome extraction shows a lower absolute logical error rate for the larger distance code.

**中文:** 基于光镊俘获中性原子阵列的量子计算平台，凭借直接扩展到高量子比特数目的路径、迅速提升的操作保真度，以及执行任意量子比特连接电路的能力，近来已成为具有竞争力的实现路线。这些特点有望支持编码率高、解码时间效率高，以及基于横向门且资源效率高的纠错方案。围绕这些目标，近期最先进的中性原子实验着重于从物理量子比特向经过纠错的逻辑量子比特过渡，但迄今尚未演示可扩展至任意深度的重复纠错。这里，我们在环面量子纠错码中演示了多轮综合征提取，使用电路中途测量和丢失量子比特替换，并重新装载量子比特储备库，以支持不限时长的相干运行。我们表征了最多 90 轮后的逻辑错误率，表明逻辑信息能够跨越多次量子比特再装载得到保留。比较两种码距在最多 8 轮综合征提取下的表现，发现较大码距具有较低的绝对逻辑错误率。

**解读（非原文）:** 抓住两个独立实验维度：运行深度与码距缩放。90 轮对应较小的 det 8；较大的 det 16 最多 70 轮。摘要中的“任意深度”是可重复运行机制的可扩展性主张，实验深度仍有限。


---


<a id="sec-intro"></a>

## I 引言


<a id="S002"></a>

**Source:** p.1 S002 · [PDF 第 1 页](original.pdf#page=1)

**Original:** Quantum computing platforms based on arrays of tweezer-confined neutral atoms have recently emerged as a competitive modality thanks to a direct path toward high qubit count [1–5], rapidly advancing operation fidelities [6–10], and their ability to execute circuits with arbitrary qubit connectivity [11–13]. These features will enable the use of efficient error correction schemes with high encoding-rates [14–18], time-efficient decoding [19, 20], and resource-efficient architectures based on transversal gates [21, 22]. With these goals in mind, recent state of the art neutral atom demonstrations focus on the transition from the use of physical qubits to error-corrected logical qubits [12, 23–26], but to date there has been no demonstration of repeated error correction scalable to arbitrary depth. Here, we demonstrate many cycles of syndrome extraction in a toric quantum error correcting code, using mid-circuit measurement and replacement of lost qubits, including reloading of a qubit reservoir for indefinite coherent operation. We characterize the logical error rate after up to 90 cycles, showing that logical information can be preserved through multiple rounds of qubit reloading. Comparing two distances of the code up to 8 rounds of syndrome extraction shows a lower absolute logical error rate for the larger distance code.

**中文:** 基于光镊俘获中性原子阵列的量子计算平台，凭借直接扩展至高量子比特数目的路径 [1–5]、迅速提升的操作保真度 [6–10]，以及执行任意量子比特连接电路的能力 [11–13]，近来已成为具有竞争力的实现路线。这些特点有望实现高编码率纠错方案 [14–18]、时间效率高的解码 [19,20]，以及基于横向门的资源高效架构 [21,22]。围绕这些目标，近期最先进的中性原子实验关注从物理量子比特向经过纠错的逻辑量子比特过渡 [12,23–26]，但迄今还没有可扩展到任意深度的重复纠错演示。这里，我们在环面量子纠错码中演示了多轮综合征提取，采用中途测量和丢失量子比特替换，包括重新装载量子比特储备库以支持不限时长的相干运行。我们表征了最多 90 轮后的逻辑错误率，表明逻辑信息能够跨越多次再装载得到保留。对两种码距在最多 8 轮综合征提取下进行比较，发现较大码距具有较低的绝对逻辑错误率。

**解读（非原文）:** “任意连接”依靠原子搬运实现，仍需付出搬运时间、加热和激光控制成本。本文的重要性在于把此前分散的组件接成完整纠错循环。


---


<a id="S003"></a>

**Source:** p.1 S003 · [PDF 第 1 页](original.pdf#page=1)

**Original:** Syndrome extraction—performing measurements of a subset of qubits that reveal the presence of errors—is a key requirement for fault-tolerant quantum computation [27]. In order to be used in universal quantum computation, and to avoid a qubit number overhead that grows with circuit depth, syndrome extraction measurements must be performed in a true mid-circuit manner—the state of some qubits must be read out while coherence is preserved in others. Recently, the error rate associated with repeated rounds of syndrome extraction using mid-circuit measurement has been characterized in superconducting [28–32] and trapped ion [33] platforms, and correlations in logical observables under repeated syndrome extraction have been explored in neutral-atom [25] systems.

**中文:** 综合征提取，即测量一部分量子比特以揭示错误的存在，是容错量子计算的关键要求 [27]。为了用于通用量子计算，并避免量子比特数目开销随电路深度增加，综合征测量必须真正发生在电路中途：读出部分量子比特状态时，其他量子比特仍应保持相干。近期，超导 [28–32] 和囚禁离子 [33] 平台已经表征了使用中途测量的重复综合征提取轮次所对应的错误率；中性原子系统 [25] 也研究了重复综合征提取下逻辑可观测量的关联。

**解读（非原文）:** 仅使用新辅助比特记录综合征、最后统一读出，会让辅助比特资源随深度增长。测量—复位—复用才能在固定工作空间内持续提取综合征。


---


<a id="S004"></a>

**Source:** p.1 S004 · [PDF 第 1 页](original.pdf#page=1)

**Original:** Performing many rounds of syndrome extraction requires maintaining qubits available in a usable state, which is a challenge for atomic platforms. Atoms are easily heated during computation, degrading the performance of future gates, and can also be lost from their traps, especially during readout. This leads to a hierarchy of error mechanisms that become relevant at different depths, as illustrated in Fig. 1(a). Overcoming these challenges requires some combination of qubit reuse and replacement after measurement. Nondestructive measurement techniques can reduce the rate at which atoms need to be replaced, but true continuous operation required to execute arbitrarily deep computations requires a way to draw new atoms from an inexhaustible source such as a magneto-optical trap (MOT) without causing excessive errors in existing atomic qubits.

**中文:** 执行多轮综合征提取要求量子比特始终处于可用状态，这对原子平台构成挑战。原子在计算中容易被加热，从而降低后续门的性能；原子还可能从阱中丢失，尤其是在读出期间。这形成了图 1(a) 所示、在不同电路深度上开始重要的一系列误差机制。克服这些困难需要结合测量后的量子比特复用与替换。非破坏性测量技术可以降低原子需要替换的频率，但要实现执行任意深计算所需的真正持续运行，必须能从磁光阱（MOT）等持续原子源获得新原子，同时不在已有原子量子比特上引入过大错误。

**解读（非原文）:** 三层问题依次出现：原子变热、工作阵列缺原子、备用原子耗尽。非破坏读出仅减少原子流失，不能无限提供新原子。“非破坏”也不意味着测量不会投影被测量的量子态。


---


<a id="F001"></a>

<a id="C001"></a>

### 图 1：持续运行的硬件闭环

**Source:** p.2 F001 · [PDF 第 2 页](original.pdf#page=2)

**Placed near:** p.1 [S004](#S004)

![图 1：持续运行的硬件闭环](assets/fig1.png)

**Original:** FIG. 1. Architecture for continuous operation of arbitrary logical computations. (a) Achieving continuous operation requires overcoming a series of mechanisms that limit the depth of computation that may be performed with neutral atoms. Swapping the role of data and ancilla qubits allows all atoms to be cooled during mid-circuit measurement, mitigating the effects of heating on gate performance. Low-loss imaging and refilling of the computational array from a local reservoir of atoms (the storage zone) extends loss-limited circuit execution, but the storage zone must be reloaded from an inexhaustible source to achieve true continuous operation. All operations indicated must be performed without causing decoherence of existing atoms. (b) Our zone-based neutral-atom architecture enables arbitrary quantum computations to be performed through the use of separate static register, measurement and interaction zones. Atoms are moved between sites using movable tweezers, enabling arbitrary connectivity. A storage zone provides a nearby source of atoms to replace those lost in computation. The storage zone is periodically refilled mid-circuit from a loading zone, which is in turn filled from a MOT. (c) Continuous operation is achieved by repeating blocks consisting of several rounds of syndrome extraction, followed by reloading of the SZ. The roles of data and ancilla qubits are swapped and missing atoms are replaced during each syndrome extraction round. (d) A depiction of a twisted toric code across multiple cycles of syndrome extraction.X-type ancillas are shown on vertices,Z-type ancillas are shown on the faces, and data qubits are on the edges. The four colors show how the qubits swap from one cycle to the next. The star indicates a lost data qubit, that becomes a lost ancilla, which gets replaced after measurement. After completing a round of syndrome extraction, the erased qubit collapses into the wrong frame, triggering stabilizer violations shown with shaded plaquettes.

**中文:** 图 1：支持任意逻辑计算持续运行的架构。(a) 持续运行需要克服一系列限制中性原子计算深度的机制。交换数据与辅助比特角色，使所有原子都能在 MCM 时冷却，减轻加热对门性能的影响。低损失成像和从局部原子储备库（存储区）补充工作阵列，可延长受损失限制的电路运行；但要真正持续运行，必须从持续原子源重新装载存储区。所有这些操作都必须避免使已有原子退相干。(b) 分区架构使用分离的静态寄存区、测量区及相互作用区，支持任意量子计算。移动光镊在位点间搬运原子，实现任意连接。存储区提供附近备用原子，替换计算中丢失的原子；存储区周期性从装载区补给，装载区再从 MOT 装载。(c) 重复执行由若干轮综合征提取和一次 SZ 再装载组成的块，即可持续运行。每轮都交换数据与辅助比特角色并替换缺失原子。(d) 多轮综合征提取中的扭曲环面码示意：X 型辅助比特在顶点，Z 型辅助比特在面上，数据比特在边上。四种颜色表示跨轮交换方式。星号表示丢失的数据比特；它随后变为丢失辅助比特，并在测量后被替换。一轮提取结束后，擦除比特会坍缩到错误参考帧，触发阴影面元所示稳定子违例。

**解读（非原文）:** 先读 (a) 的三重瓶颈，再沿 (b) 的 MOT→LZ→SZ→MZ 箭头追踪原子流，最后用 (d) 理解编码信息与具体原子的身份解耦。


---


<a id="S005"></a>

**Source:** p.1 S005 · [PDF 第 1 页](original.pdf#page=1)

**Original:** The ability to form a magneto-optical (MOT) trap while maintaining coherence in computational qubits has been demonstrated using transport between spatially separated zones [5, 34, 35], or dual species systems [36]. Separated zones or shelving techniques also enable iterative loading of large arrays, where new atoms can be repeatedly loaded without loss of those already present [1, 37]. The ability to refill tweezers either stochastically [35] or in ordered arrays [5] from a spatially-separated MOT while maintaining coherence in existing qubits has recently been demonstrated using simple characterization circuits involving only single-qubit operations. In this work, we integrate continuous loading, mid-circuit measurement, and qubit reuse into a fault-tolerant quantum memory circuit, showing that syndrome extraction can be performed indefinitely at constant error rate.

**中文:** 在保持计算量子比特相干的同时形成磁光阱（MOT），已通过空间分离区域间的输运 [5,34,35] 或双原子种类系统 [36] 得到演示。分区或搁置态技术也支持大阵列的迭代装载，可以反复装入新原子而不丢失已有原子 [1,37]。近期，使用仅含单量子比特操作的简单表征电路，已经演示了从空间分离的 MOT 向光镊中随机补入原子 [35]，或向有序阵列补入原子 [5]，并保持已有量子比特相干。在本工作中，我们把持续装载、中途测量与量子比特复用整合到容错量子存储电路中，表明综合征提取可以以恒定错误率持续进行。

**解读（非原文）:** 与只做 Ramsey/单比特相干测试相比，真实纠错电路还包含纠缠、测量串扰和复杂原子搬运；集成验证因此是实质进展。恒定每轮误差并不等于累计逻辑错误不增长。


---


<a id="S006"></a>

**Source:** p.1,2 S006 · [PDF 第 1 页](original.pdf#page=1)

**Original:** Repeated syndrome extraction forms the core of fault-tolerant schemes for quantum computation. A quantum memory experiment characterizes the performance of the logical identity operation, and is the standard test of a platform’s ability to suppress the logical error rate via error correction. While no platforms currently achieve logical error rates compatible with utility-scale computations, an observed decrease in the logical error rate as the code distance is increased is an encouraging indication that a platform may reach useful error rates upon scaling. Strictly, the threshold of a code family is an asymptotic property: the physical error rate below which the logical error rate of an infinite family of codes can be driven arbitrarily low by increasing the code distance. Recent experiments instead probe a finite-size analogue, colloquially referred to as sub-threshold behavior—a decrease in the logical error rate between two or more code sizes. Such behavior requires that the total error rate associated with gate, idle, state preparation and measurement are sufficiently low that the added complexity of higher distance codes is offset by the increased redundancy. Subthreshold behavior has been demonstrated in platforms using superconducting qubits [29, 32], and improvements in post-selection fraction with code distance have been shown in a trapped ion system [33]. These demonstrations benefit from the low error rate for physical operations currently available in those modalities, though face certain limitations: superconducting platforms are currently constrained to nearest-neighbor connectivity which restricts them to “local” error-correcting codes, while trapped ion platforms have yet to demonstrate syndrome extraction beyond 8 cycles.

**中文:** 重复综合征提取构成了容错量子计算方案的核心。量子存储实验表征逻辑恒等操作的性能，是检验平台能否通过纠错抑制逻辑错误率的标准测试。目前尚无平台达到实用规模计算所需的逻辑错误率，但观察到逻辑错误率随码距增大而降低，是平台扩展后可能达到有用错误率的积极迹象。严格地说，码族阈值是一种渐近性质：当物理错误率低于这一值时，通过增大码距，可以将无限码族的逻辑错误率压得任意低。近期实验研究的是其有限尺寸对应物，通常称为阈值下行为，即两个或更多码尺寸之间的逻辑错误率下降。这要求门、空闲、态制备和测量的总错误足够低，使增大码距带来的冗余收益能够抵消额外复杂性。超导量子比特平台已演示阈值下行为 [29,32]；囚禁离子系统显示，随码距增大，后选择保留比例得到改善 [33]。这些演示得益于相应平台当前较低的物理操作错误率，但也面临限制：超导平台目前受限于最近邻连接，只能使用“局域”纠错码；囚禁离子平台尚未演示超过 8 轮的综合征提取。

**解读（非原文）:** 本段给出作者自己的审慎定义，应沿用到结果解读：两个尺寸的改善是有限尺寸证据，不能据此测出严格阈值。“目前”及跨平台限制是论文写作时的陈述，并非对 2026 年 10 月所有装置的全面调查。


---


<a id="S007"></a>

**Source:** p.2 S007 · [PDF 第 2 页](original.pdf#page=2)

**Original:** Indications of sub-threshold behavior—evidenced by lower logical error rate for a distance-5 surface code relative to distance-3 at a fixed number of syndrome extraction cycles—have recently been reported in a neutralatom system, though without the use of mid-circuit measurements (blocks of ancilla qubits used for syndrome extraction were retained and measured after all gate operations were performed) [25]. In this work, we characterize the logical error rates for two distances of toric codes— one using 16 data qubits and 16 ancilla qubits and the other using 32 data qubits and 32 ancilla qubits—and find lower error rates for the larger distance variant when performing 4, 6, or 8 syndrome extraction cycles. Furthermore, by implementing mid-circuit reloading, we extend syndrome extraction up to 90 cycles, and observe that the logical error rates do not increase with code distance.

**中文:** 近期中性原子系统报道了阈值下行为的迹象：在固定综合征提取轮数下，码距 5 的表面码比码距 3 的表面码具有更低逻辑错误率；但该实验没有使用中途测量，而是将用于综合征提取的辅助比特块保留到所有门操作结束后统一测量 [25]。本工作表征了两种码距的环面码逻辑错误率：一种使用 16 个数据比特和 16 个辅助比特，另一种使用 32 个数据比特和 32 个辅助比特。在 4、6、8 轮综合征提取时，较大码的错误率更低。此外，通过中途再装载，我们把综合征提取延长到 90 轮，并观察到逻辑错误率没有随码距增大而增加。

**解读（非原文）:** 此处有意用了两个不同说法：短程“更低”，长程“未增加”。不能把前者直接推广到 90 轮；对 [25] 的限定针对其码距比较实验，而非否认那篇论文其他部分有中途复用。


---


<a id="S008"></a>

**Source:** p.2 S008 · [PDF 第 2 页](original.pdf#page=2)

**Original:** Finally, we demonstrate that logical information can be maintained in our system far longer than the lifetime of any physical qubit. Using a repetition code of distance 3 or 7 to periodically correct for errors occurring in interleaved wait-times, we show that logical information decays on a timescale of over 3 minutes for the larger distance, even when underlying qubits have lifetimes in the system on the order of 10 seconds.

**中文:** 最后，我们演示了逻辑信息在本系统中的保持时间远长于任何单个物理量子比特的寿命。采用码距 3 或 7 的重复码，在交错加入的等待时段之间周期性纠错，发现较大码距下逻辑信息的衰减时间尺度超过 3 分钟，而底层量子比特在系统中的寿命只有约 10 秒。

**解读（非原文）:** 225(33) 秒是拟合得到的特征寿命；实际记录电路约持续一分钟。重复码只保护一个错误方向，不能据此宣称任意未知量子态已被保护三分钟。


---


<a id="sec-architecture"></a>

## II 架构


<a id="S009"></a>

**Source:** p.3 S009 · [PDF 第 3 页](original.pdf#page=3)

**Original:** We use a zone-based quantum processor [11], with qubits defined by the ground nuclear-spin states of 171Yb atoms confined within arrays of optical tweezers. The functional zones are shown in Fig. 1(b), and a detailed description of the system can be found in [12, 38] and references therein. This platform enables execution of arbitrary universal quantum computation, with singlequbit gates performed in a register zone that is currently configured to support 128 qubits, two-qubit controlled-Z (CZ) gates performed in an interaction zone (IZ), and arbitrary connectivity provided by reconfigurable parallel movement of atoms from the register to IZ.

**中文:** 我们使用分区量子处理器 [11]，将光镊阵列俘获的 ¹⁷¹Yb 原子的基态核自旋态定义为量子比特。功能区域如图 1(b) 所示，详细系统描述见 [12,38] 及其中参考文献。平台支持执行任意通用量子计算：单比特门在当前配置可容纳 128 个量子比特的寄存区执行，双比特受控 Z（CZ）门在相互作用区（IZ）执行；通过将原子从寄存区可重构地并行搬运至 IZ，实现任意连接。

**解读（非原文）:** 硬件支持通用门集，与本文已演示通用容错逻辑计算是不同层面的事实。128 是当前寄存区配置容量；实际环面码实验使用 32 或 64 个数据及辅助比特。


---


<a id="S010"></a>

**Source:** p.3 S010 · [PDF 第 3 页](original.pdf#page=3)

**Original:** Beyond gates, this platform enables measurement with qubit reset, reuse, and replacement (MCM, described in [6]), alongside mid-circuit qubit reloading. MCM is performed by transferring atoms in a measurement zone (MZ) into a co-located cavity-enhanced 3D optical lattice [1] and performing non-destructive, state-selective imaging (using techniques described in [34]), as well as state reset and cooling. Atoms identified as missing are replaced from a near-by storage zone (SZ).

**中文:** 除量子门外，平台还支持带量子比特复位、复用和替换的测量（MCM，见 [6]），以及电路中途量子比特再装载。MCM 先将测量区（MZ）的原子转移至同一位置的腔增强三维光晶格 [1]，再进行非破坏、态选择成像（技术见 [34]），同时完成态复位与冷却。被识别为缺失的原子由附近存储区（SZ）的原子替换。

**解读（非原文）:** 区分两种补给：SZ→MZ 是从现有库存补位；MOT→LZ→SZ 是补充库存。数据态的保护依赖测量区与寄存区隔离，而不是让被测原子免于态坍缩。


---


<a id="S011"></a>

**Source:** p.3 S011 · [PDF 第 3 页](original.pdf#page=3)

**Original:** In this work, we add the ability to reload the SZ mid-circuit from a MOT located 30 cm below the tweezer array. At pre-defined points in a computation, atoms are transported from the MOT using a moving optical lattice, and extracted into a loading zone (LZ) where light-assisted collisions (LACs) are performed. As in our previous work [1], extraction is performed without the application of cooling light. During a subsequent MCM, the locations of atoms are identified in the LZ, MZ and SZ, and atoms from the LZ are used to refill both the MZ and SZ before circuit execution resumes see Fig. 1(c). MOT loading and lattice transport are performed in parallel with other operations, so the only time overhead to reload comes from the LACs and the time required to move atoms from the LZ to SZ. Details of the reloading sequence can be found in the Supplementary Material.

**中文:** 本工作增加了在电路中途从位于光镊阵列下方 30 cm 的 MOT 重新装载 SZ 的能力。在预定计算时点，通过移动光晶格从 MOT 输运原子，再提取到装载区（LZ），在那里执行光辅助碰撞（LAC）。与此前工作 [1] 相同，提取过程不施加冷却光。在随后一次 MCM 中，确定 LZ、MZ 和 SZ 的原子位置，并用 LZ 原子补满 MZ 与 SZ，然后恢复电路执行，见图 1(c)。MOT 装载和晶格输运与其他操作并行，因此再装载的额外时间仅来自 LAC 和 LZ→SZ 原子搬运。具体时序见补充材料。

**解读（非原文）:** 这是持续运行闭环的最后一级原子供给。补图 S1 把并行部分与必须暂停的部分分开；“任意连接”与“持续补给”都不是零时间开销。


---


<a id="sec-code"></a>

## III 具有损失容忍性的扭曲环面码存储


<a id="S012"></a>

**Source:** p.3 S012 · [PDF 第 3 页](original.pdf#page=3)

**Original:** The toric code is a foundational topological quantum error-correcting code that stores information on a twodimensional periodic lattice (represented in Fig. 1(d)), making its encoded information intrinsically robust against local perturbations [39, 40]. The toric code and the related surface code are among the most well-studied quantum error correcting codes and exhibit many favorable properties for practical fault-tolerant quantum computation [41–43].

**中文:** 环面码是一种基础的拓扑量子纠错码，它把信息存储在二维周期晶格上，如图 1(d) 所示，使编码信息对局部扰动具有内在鲁棒性 [39,40]。环面码及其相关的表面码是研究最充分的量子纠错码之一，具有许多适用于实际容错量子计算的良好性质 [41–43]。

**解读（非原文）:** 数据比特放在边上，顶点与面分别对应 X、Z 稳定子。逻辑信息在绕环面的非收缩回路上；并不是要求原子在真实空间摆成甜甜圈。


---


<a id="S013"></a>

**Source:** p.3 S013 · [PDF 第 3 页](original.pdf#page=3)

**Original:** It has been theoretically shown that twisting the torus on which the toric code is defined modifies its geometry while preserving the local stabilizer structure, giving access to a family of code variants with reduced qubit overhead and tunable asymmetric distances [18, 44]. As in the standard construction, the code is defined on the twodimensional square lattice associating qubits with edges, X-checks with vertices, and Z-checks with faces. Following Ref. [18], we specify a twisted torus via a 2×2 integer matrix Min Hermite normal form. A non-zero upper right entry of Mdescribes a shear to the square lattice, introducing the twist. See Supplementary Material for a more detailed description.

**中文:** 理论表明，对环面码定义所在的环面施加扭曲，可以在保持局域稳定子结构的同时改变其几何，从而获得量子比特开销更低、非对称码距可调的码变体 [18,44]。与标准构造相同，该码定义在二维方格上：边上放置量子比特，顶点对应 X 校验，面对应 Z 校验。按照 [18]，我们用一个 Hermite 标准形的 2×2 整数矩阵 M 指定扭曲环面。M 的右上角非零元素描述方格的剪切，从而引入扭曲。详见补充材料。

**解读（非原文）:** twist 在此是周期边界的剪切识别，不应混同于表面码中的 twist defect。校验仍为四体，但周期边界在平面硬件映射中需要非局域连接。


---


<a id="S014"></a>

**Source:** p.3 S014 · [PDF 第 3 页](original.pdf#page=3)

**Original:** We performed a search over twisted toric codes for small instances compatible with our array geometry and movement constraints that support favorable circuit-level logical error rates. We focus on two codes specified by: M_det8 = [[1, 2], [0, 8]], M_det16 = [[1, 3], [0, 16]].

**中文:** 我们搜索了扭曲环面码，寻找兼容阵列几何与搬运约束、且电路级逻辑错误率有利的小尺寸实例。重点研究以下两个矩阵定义的码：M_det8 = [[1,2],[0,8]]；M_det16 = [[1,3],[0,16]]。

**解读（非原文）:** det 8、det 16 指矩阵行列式，不是码距。数据比特数 n = 2 det M，因此分别为 16 和 32。加上同数目的辅助比特，总工作比特数是 32 和 64。


---


<a id="S015"></a>

**Source:** p.3 S015 · [PDF 第 3 页](original.pdf#page=3)

**Original:** These codes support two logical qubits, but by treating one of the logical qubits as a gauge qubit we obtain subsystem codes with parameters det 8 : [[16,1,(4,3)]] det 16 : [[32,1,(6,4)]] where we indicate the asymmetric distances (d X , d Z). Note that the gauge qubit interchanges the X- and Zdistances. We refer to the logical qubit operators as ¯X1 and ¯Z1 and the gauge qubit operators as ¯Xgauge and ¯Zgauge. The lattice has a spatial self-duality which maps ¯Z1 ↔ ¯Xgauge and ¯Zgauge ↔ ¯X1. In a single Z-type memory experiment, we measure both ¯Z1 and ¯Zgauge. By the lattice self-duality, the latter is equivalent to an X-type memory experiment for the logical qubit. Thus the same experimental sequence gives access to both the Z- and X-type memory performance of the logical qubit.

**中文:** 这两个码都支持两个逻辑量子比特；将其中一个作为规范量子比特后，得到子系统码参数：det 8：[[16,1,(4,3)]]；det 16：[[32,1,(6,4)]]，这里标出非对称码距 (d_X,d_Z)。注意，规范比特的 X 与 Z 码距对调。逻辑比特算符记为 X̄₁、Z̄₁，规范比特算符记为 X̄_gauge、Z̄_gauge。晶格具有空间自对偶性，将 Z̄₁↔X̄_gauge、Z̄_gauge↔X̄₁ 映射。在一次 Z 型存储实验中，我们同时测量 Z̄₁ 和 Z̄_gauge。由晶格自对偶性，后者等价于针对逻辑比特的一次 X 型存储实验。因此，同一实验序列可以获得逻辑比特的 Z 型和 X 型存储性能。

**解读（非原文）:** 这里没有同时测量同一逻辑比特的两个不对易算符。实验实际测的是两个不同编码自由度上的 Z 型算符，再利用自对偶性解释 X 型性能。规范比特不承担需要保护的计算信息。


---


<a id="S016"></a>

**Source:** p.3 S016 · [PDF 第 3 页](original.pdf#page=3)

**Original:** The syndrome-extraction circuit (see Supplementary Material for a diagram) interleaves X- and Z-type stabilizers to avoid hook errors so that our circuits preserve code distance [40]. A distance d_X/Z guarantees the ability to correct X/Zerrors of weight t_X/Z =⌊(d X/Z−1)/2⌋. We have t_X = 1 for the det 8 code andt X = 2 for the det 16 code. Both codes have t_Z = 1 and therefore offer similar protection to the X-type observable against Pauli noise, while det 16 offers stronger protection to the Z-type observable. On the other hand, since heralded erasures are correctable up to weight d−1, the larger dZ andd X of the det 16 code affords both observables strictly better protection against atom loss.

**中文:** 综合征提取电路将 X 型与 Z 型稳定子交错安排，避免钩形错误，因而保持电路码距 [40]；示意图见补充材料。码距 d_X/Z 保证可纠正权重 t_X/Z = floor[(d_X/Z−1)/2] 的 X/Z 错误。det 8 的 t_X=1，det 16 的 t_X=2。两个码的 t_Z 均为 1，因此对 X 型可观测量的 Pauli 噪声保护相似，而 det 16 对 Z 型可观测量提供更强保护。另一方面，已标记擦除可纠正到权重 d−1；det 16 的 d_Z 和 d_X 都更大，因此两个可观测量对原子丢失都获得严格更强的保护。

**解读（非原文）:** Z 型存储读出更容易被 X 错误翻转，所以重点看 d_X：4→6，使保证可纠正的 X 错误数从 1→2。X 型读出则由 d_Z：3→4 控制，保证可纠正的普通 Z 错误仍为 1。擦除界限是理想已知位置错误的码级保证；本文丢失时间未知，不能直接照搬到电路级。


---


<a id="S017"></a>

**Source:** p.3 S017 · [PDF 第 3 页](original.pdf#page=3)

**Original:** In order to mitigate the effects of atom heating and loss during repeated cycles of syndrome extraction, we incorporate role-swapping of data and ancilla qubits, as well as reset and replenishment of ancillas after measurement. By compiling periodic swap operations into the syndrome extraction procedure [38, 45, 46], as depicted in Fig. 2(a), encoded information is preserved while allowing each atom to be reset after a limited number of operations—a typical atom participates in two syndrome extraction cycles before being measured, reset, and if necessary, replaced.

**中文:** 为减轻重复综合征提取中原子加热和丢失的影响，我们加入数据比特与辅助比特的角色交换，并在测量后对辅助比特复位和补充。将周期性 SWAP 操作编译进综合征提取流程 [38,45,46]，如图 2(a)，可以在保留编码信息的同时，使每个原子在有限次数操作后复位：典型原子参与两轮综合征提取后就被测量、复位，并在必要时替换。

**解读（非原文）:** 量子信息通过电路转移，承载它的具体原子轮流接受测量、冷却和更新。这正是与 SWAP LDU [45] 的联系：更新物理载体，同时延续编码信息。不能把测量旧载体解释为克隆量子态。


---


<a id="F002"></a>

<a id="C002"></a>

### 图 2：交换、补位与再装载的必要性

**Source:** p.4 F002 · [PDF 第 4 页](original.pdf#page=4)

**Placed near:** p.3 [S017](#S017)

![图 2：交换、补位与再装载的必要性](assets/fig2.png)

**Original:** FIG. 2. Toric code memory using qubit reset, reuse, role-swap, and replenishment. (a) A single Z-type syndrome extraction, with a compiled swap operation. An incoming data qubit interacts with a fresh qubit via a CZ gate, after which their roles have been exchanged. After mid-circuit measurement, the circuit branches conditionally; a detected atom loss event triggers the replacement of the vacant ancilla site with a fresh qubit from the storage zone (SZ). (b) Stabilizer detection probability under ancilla-data swaps. Performances of a det 8 Toric code over 10 consecutive syndrome extraction cycles with and without role swapping are shown in green and purple respectively. Error bars represent the standard error of the mean (SEM) and are smaller than the marker size. Shaded regions show the corresponding missing atom fractions per cycle. The final loss value of near 50% without swaps indicates loss of nearly all data qubits. (c) Long-term toric code memory with and without SZ refilling. A det 16 toric code detection probability over 70 consecutive syndrome extraction cycles with SZ reloading every 10 cycles (olive) is compared to the no reloading baseline (red). Shaded regions track the missing atom fraction. Left inset shows the normalized MCM contrast over consecutive refilling cycles; right inset shows the cycle-averaged detection probability and missing atom fraction relative to the 10-cycle refill interval.

**中文:** 图 2：使用量子比特复位、复用、角色交换与补充的环面码存储。(a) 编译了交换操作的一次 Z 型综合征提取。输入数据比特经 CZ 与新比特相互作用，随后两者角色已交换。MCM 后电路条件分支：若检测到丢失，就从 SZ 取新比特补上空缺辅助位点。(b) 数据—辅助交换下的稳定子探测概率。绿色与紫色分别显示 det 8 环面码在有、无角色交换时连续 10 轮的性能。误差条为均值标准误（SEM），小于标记尺寸；阴影是各轮对应原子缺失比例。无交换时最终缺失率接近 50%，意味着几乎所有数据比特丢失。(c) 有、无 SZ 再填充的长期环面码存储。橄榄色为 det 16 每 10 轮重新装载 SZ、连续 70 轮的探测概率；红色为无再装载基线。阴影跟踪缺失比例。左插图显示连续再填充次数下归一化 MCM 对比度；右插图按 10 轮再填充周期对齐，给出跨周期平均探测概率及缺失比例。

**解读（非原文）:** (b) 验证交换有必要，(c) 验证补库存有必要。50% 是整个数据+辅助集合的比例，因而可意味着其中数据原子几乎全丢；不是只丢了一半数据。图中 Pd 不是 LER。


---


<a id="S018"></a>

**Source:** p.3,4 S018 · [PDF 第 3 页](original.pdf#page=3)

**Original:** Detectors represent inconsistent correlations between syndromes of consecutive cycles [47], and the detection probability P d can be used to characterize the temporal stability of physical error rates throughout the execution of the circuit [29, 48]. Our imaging method used for qubit measurement independently identifies qubit state and loss, enabling us to perform delayed erasure conversion [24, 49]. We handle loss events by randomly assigning a state prior to computing detection probabilities.

**中文:** 探测器表示相邻轮次综合征之间不一致的关联 [47]，探测概率 P_d 可以表征电路执行期间物理错误率的时间稳定性 [29,48]。用于量子比特测量的成像方法能够独立识别量子态和丢失，从而实现延迟擦除转换 [24,49]。在计算探测概率前，我们为丢失事件随机指派一个状态。

**解读（非原文）:** 通常可直观写 D_t=s_t XOR s_(t−1)。P_d≈0.2 是探测器触发概率，不是逻辑错误率，也不是单门错误率。丢失读出随机填位是统计处理；解码器仍另外使用丢失标签。


---


<a id="sec-continuous"></a>

## IV 可反复执行的综合征提取


<a id="S019"></a>

**Source:** p.4 S019 · [PDF 第 4 页](original.pdf#page=4)

**Original:** The combination of role-swapping, ancilla reuse and replacement, and reloading of atoms from the MOT combine to enable continuous syndrome extraction for arbitrary numbers of rounds. In Fig. 2(b), we compareP d with or without role-swapping when operating the det 8 toric code over 10 cycles of syndrome extractions. In the static configuration with fixed data and ancilla roles, Pd rises steeply due to heating and loss of data qubits. In contrast, with the swap protocol,P d remains near a constant baseline of≈0.2 (the cycles indexed 0 and 1, as well as the final cycle are expected to show lowerP d due to edge-effects). The elevated ancilla qubit loss observed in the role-swapping configuration (see green and purple shades inFig. 2(b)) results from the fact that a measured atom experiences 8 two-qubit gates between measurements with role-swapping, compared to 4 twoqubit gates without. This demonstration shows the effectiveness of resetting and periodically replacing atoms as enabled by the role-swapping protocol.

**中文:** 角色交换、辅助比特复用与替换，以及从 MOT 再装载原子相结合，使综合征提取可以连续进行任意轮数。图 2(b) 比较 det 8 环面码执行 10 轮综合征提取时，有无角色交换的 P_d。固定数据与辅助角色的静态配置中，P_d 因数据比特加热和丢失而迅速升高。使用交换协议时，P_d 保持在约 0.2 的恒定基线附近；由于边界效应，编号 0、1 和最后一轮预期具有较低 P_d。角色交换配置中辅助比特丢失率较高（见图 2(b) 的绿色与紫色阴影），是因为被测原子在两次测量之间经历 8 个双比特门，而无交换时只经历 4 个。该演示体现了角色交换所支持的复位和周期性替换原子的有效性。

**解读（非原文）:** 不要只比较“辅助比特丢失率”就判定协议变差：交换后被测原子累积了更多门，也把原本一直隐藏在数据区的丢失暴露出来。应同时看缺失比例与探测概率是否持续漂移。


---


<a id="S020"></a>

**Source:** p.4 S020 · [PDF 第 4 页](original.pdf#page=4)

**Original:** While role-swapping and and ancilla replacement prevents the buildup of heating and loss errors on specific atoms, this process will eventually deplete the occupancy of the SZ. To mitigate this, we employ mid-circuit reloading of the SZ once every 10 cycles of syndrome extraction. In Fig. 2(c), we trackP d for a det 16 toric code over 70 cycles of syndrome extraction (the total number of cycles is currently limited by compilation overhead). Without any atom replenishment to SZ (red points, shaded region), we observe a rapid increase inP d as accumulated atom losses can no longer be addressed upon depletion of SZ, occurring here around cycle 15. In contrast, the ‘with-refill’ case (gray points, shaded region) maintains a steady-stateP d indefinitely, albeit with periodic increase of a few % during the refill cycles (indicated by vertical dashed lines in Fig. 2(c)).

**中文:** 尽管角色交换和辅助比特替换能防止加热与丢失错误在特定原子上不断积累，但最终会耗尽 SZ 的原子库存。为此，我们每 10 轮综合征提取在电路中途重新装载一次 SZ。图 2(c) 跟踪 det 16 环面码 70 轮中的 P_d；当前总轮数受编译开销限制。不向 SZ 补充原子时（红点与阴影），大约第 15 轮 SZ 耗尽后，累积丢失无法再得到补偿，P_d 迅速上升。相比之下，“有再补给”条件（灰点与阴影）可保持稳态 P_d，不过在再补给轮次会周期性升高几个百分点，竖虚线标明这些轮次。

**解读（非原文）:** 这组消融实验把“备用库存足够用一阵”与“能持续补充库存”区分开。作者的 indefinitely 指循环结构可反复执行，已直接验证的是有限 70 轮。正文对曲线颜色的称呼与图注略有差异，阅读以曲线标签为准。


---


<a id="S021"></a>

**Source:** p.4,5 S021 · [PDF 第 4 页](original.pdf#page=4)

**Original:** The elevated detector frequency can be caused by decoherence induced by the reloading process. We estimate the magnitude of the decoherence by comparing the contrast of two Ramsey sequences: a baseline condition with MCM and a hold-time equal to the det 16 syndrome extraction cycle time containing a single echo pulse, and the same sequence with a full reloading procedure included in parallel with the hold time. The relative contrast versus the number of blocks included is shown in the inset of Fig. 2(c), and indicates an added 1.6(1)% contrast loss per refilling cycle. While this is a coherent error that will accumulate differently depending on what operations are performed in parallel with reloading, it is on the right scale to explain the bumps in detection probability.

**中文:** 探测器触发频率升高可能由再装载过程引起的退相干造成。我们比较两种 Ramsey 序列的对比度以估算退相干大小：基线包含 MCM，以及长度等于 det 16 综合征提取轮时间、含一个回波脉冲的保持时间；另一序列相同，但在保持时段并行加入完整再装载过程。图 2(c) 插图显示相对对比度随重复块数的变化，表明每个再补给轮次额外损失 1.6(1)% 对比度。虽然这是相干误差，累积方式取决于再装载期间并行执行的操作，但量级足以解释探测概率的隆起。

**解读（非原文）:** 1.6(1)% 表示 1.6±0.1%，是 Ramsey 对比度损失，不能直接写成 1.6% 的逻辑错误概率。相干旋转与随机 Pauli 噪声在多轮电路中的累积方式不同。


---


<a id="S022"></a>

**Source:** p.5 S022 · [PDF 第 5 页](original.pdf#page=5)

**Original:** The elevated detection probability typically persists for 3 cycles, with no significant increase (<1%) in the missing atom fraction (see first inset of Fig. 2(c)). The first two cycles of elevatedP d are a direct consequence of the differential nature of the detector (indicated by vertical shades in Fig. 2(c)), which compares parity outcomes between successive cycles. The observation of two additional elevated cycles indicates a brief entropy dissipation period, during which repeated mid-circuit measurement (MCM) and reset operations remove the injected noise.

**中文:** 探测概率的升高通常持续 3 轮，而原子缺失比例没有显著增加（<1%；见图 2(c) 第一幅插图）。前两轮 P_d 升高直接来自探测器的差分性质，它比较相邻轮次的奇偶结果，对应图中竖向阴影。观察到另外两个升高轮次，说明存在一个短暂的熵耗散阶段，重复的中途测量与复位操作在此期间移除注入的噪声。

**解读（非原文）:** 原文先说“通常 3 轮”，随后又写“前两轮”及“另外两个轮次”，轮数表述不完全一致，译文保留并标注。可靠结论是扰动跨越若干轮，而非瞬间消失；不能据这一段精确断言恢复需要几轮。


---


<a id="sec-logical"></a>

## V 随码距增大的逻辑抑错


<a id="S023"></a>

**Source:** p.5 S023 · [PDF 第 5 页](original.pdf#page=5)

**Original:** We next characterize the logical error rate for the two code variants after different numbers of syndrome extraction cycles. As described above, lattice self-duality allows a single Z-type memory experiment to access logical error rates for both the Z- and X-type logical observables of one logical qubit: the Zlogical observable is measured directly, while the complementaryXlogical observable is obtained through the dualZ-type observable of the gauge qubit. The final cycle uses a transversal measurement of the ancilla and data qubits to obtain the two final rounds of detectors as well as measurements of the logical observables.

**中文:** 接下来，我们表征两种码在不同综合征提取轮数后的逻辑错误率。如前所述，晶格自对偶性允许一次 Z 型存储实验同时获得一个逻辑比特的 Z 型和 X 型可观测量的逻辑错误率：直接测量 Z 逻辑可观测量，互补 X 逻辑可观测量则通过规范比特的对偶 Z 型可观测量获得。最后一轮对数据和辅助比特执行横向测量，获取最后两轮探测器以及逻辑可观测量的测量结果。

**解读（非原文）:** 末端的数据破坏性读出使最后两轮探测器与中间轮不同，也是短程拟合容易受到边界影响的原因。横向测量是在各物理比特分别测量后组合结果。


---


<a id="S024"></a>

**Source:** p.5 S024 · [PDF 第 5 页](original.pdf#page=5)

**Original:** The recorded bitstrings were decoded using PyMatching, a minimum-weight perfect matching decoder [50, 51]. We use Stim to construct an initial detector error model [52, 53]. On a per-shot basis, we use a heuristic method to re-weight the prior in the detector-error model around atom loss events (further details are provided in the Supplementary Material). Notably, this procedure requires a significantly reduced computational overhead compared to supercheck decoders [54, 55].

**中文:** 记录的比特串由最小权完美匹配解码器 PyMatching 解码 [50,51]。我们使用 Stim 构造初始探测器错误模型 [52,53]，再针对每次实验，采用启发式方法在原子丢失事件附近重新调整模型先验权重；详见补充材料。值得注意的是，与超校验解码器相比，该流程的计算开销显著降低 [54,55]。

**解读（非原文）:** 解码使用综合征记录与丢失标签，逐 shot 修改错误图。这里报告了解码后的存储性能，没有给出完整实时解码延迟或在线纠错反馈闭环的测量。


---


<a id="S025"></a>

**Source:** p.5 S025 · [PDF 第 5 页](original.pdf#page=5)

**Original:** In Fig. 3, we present the logical error rate for both codes in regimes that do and do not include mid-circuit reloading from a MOT. All conditions involve roleswapping, MCM with reset, and replacing lost ancilla qubits from the SZ.

**中文:** 图 3 展示两种码在有无从 MOT 中途再装载的条件下的逻辑错误率。所有条件都包括角色交换、带复位的 MCM，以及从 SZ 替换丢失的辅助比特。

**解读（非原文）:** “无 reload”并非完全不补原子：仍从 SZ 补位，只是不从 MOT 更新 SZ。比较时必须保持这一区分。


---


<a id="F003"></a>

<a id="C003"></a>

### 图 3：逻辑错误率与码距比较

**Source:** p.6 F003 · [PDF 第 6 页](original.pdf#page=6)

**Placed near:** p.5 [S025](#S025)

![图 3：逻辑错误率与码距比较](assets/fig3.png)

**Original:** FIG. 3. (a)Z-type logical error rates without SZ reloads averaged over 6 datasets. The det 16 code shows logical error rates at or below those of the det 8 code, even through fluctuations over time within this dataset (see Supplementary Material). Lines are fits to a fixed logical error per cycle model to guide the eye, LER(c) = (1/2)[1−(1−2ε_cycle)^c] [25, 29] with parameters ϵZ cycle,det8 = 0.74±.01% andϵ Z cycle,det16 = 0.56±.01%. The det 16 data shows significant deviations from this model likely due to boundary detector effects and slow atom heating (see Supplementary Material). (b) Logical error rate per cycle for both the Z- and X-type extended to deep cycles by reloading atoms to the SZ every 10th cycle. TheX-type observable is measured through the Z-type observable of the gauge qubit. Dotted purple (det8) and dashed green (det16) lines are fits including only data with reloads to the fixed logical error per cycle model with parametersϵ Z cycle,det8 = 0.63±.03%,ϵ X cycle,det8 = 3.4±.3%, ϵZ cycle,det16 = 0.64±.04% andϵ X cycle,det16 = 3.0±.2%. Atom reloading does not appear to have a significant effect on logical error rate per cycle. (c)Z-type error gradients for the det 8 (d X = 4, purple) and det 16 (d X = 6, green) codes at six cycles simulated from an independently calibrated error model (see Supplementary Material).

**中文:** 图 3：(a) 对六组数据平均的、无 SZ 再装载的 Z 型逻辑错误率。det 16 的逻辑错误率不高于 det 8，即使单组数据随时间波动仍如此，见补充材料。曲线仅用于辅助观察，拟合恒定每轮逻辑错误模型 LER(c)=½[1−(1−2ε_cycle)^c] [25,29]，参数为 ε^Z_cycle,det8=0.74±0.01%，ε^Z_cycle,det16=0.56±0.01%。det 16 明显偏离该模型，可能来自边界探测器效应与缓慢原子加热。(b) 通过每第 10 轮重新装载 SZ，把两种码的 Z 型、X 型逻辑错误率扩展到深轮次。X 型可观测量经规范比特的 Z 型可观测量测得。紫色点线（det 8）及绿色虚线（det 16）只拟合有再装载的数据；参数为 det 8：ε^Z=0.63±0.03%、ε^X=3.4±0.3%；det 16：ε^Z=0.64±0.04%、ε^X=3.0±0.2%。原子再装载似乎没有显著影响每轮逻辑错误率。(c) 从独立校准噪声模型模拟的六轮后 Z 型误差梯度：det 8（d_X=4，紫色）、det 16（d_X=6，绿色）。

**解读（非原文）:** (b) 英文图注写“per cycle”，但纵轴绘制的是给定轮数后的累计 Logical Error Rate；每轮率来自所列模型拟合。这一措辞差异已明确标注。X 型约 3%/轮，明显高于 Z 型约 0.6%/轮。


---


<a id="S026"></a>

**Source:** p.5 S026 · [PDF 第 5 页](original.pdf#page=5)

**Original:** Memory experiments out to 8 cycles do not require reloading the storage zone (SZ). To ensure consistent machine performance for the two codes, 35 shots of the det 8 codes were interleaved with 20 shots of the det 16 codes across 6 separate datasets totaling approximately 180 hours of data collection (≈39,000 shots per det 8 point and≈23,500 shots per det 16 point). Fig. 3(a) shows the decoded logical error rates as a function of cycles with overlaid fits to a fixed logical error per cycle,ϵ cycle model [25, 29] with parametersϵ Z cycle,det8 = 0.74±.01% and ϵZ cycle,det16 = 0.56±.01%. The det 16 data do not appear to follow a fixed logical error rate per cycle in this range, likely due to extended boundary effects from the high initial state preparation fidelity and increased loss with cycles due to slow atom heating (see additional data and simulations in the Supplementary Material). We note that directly converting the 4-cycle point to a logical error rate per cycle as in [25] yieldsϵZ cycle,det16 = 0.38±.02% and an error suppression factor ΛZ no reload = 1.9±.1. Similar behavior is observed in the X-observable at low cycles (Fig. 3, right), but with significantly higher logical error rates and a smaller error suppression factor (again at 4 cycles) Λ X no reload = 1.20±.03. Averaging over the two observables, we observe ΛAvg no reload = 1.30±.03.

**中文:** 最多 8 轮的存储实验不需要重新装载 SZ。为保证两种码面对一致的机器性能，在 6 组独立数据中交错执行 35 次 det 8 和 20 次 det 16 实验，总采集时间约 180 小时；det 8 每点约 39,000 次、det 16 每点约 23,500 次。图 3(a) 给出解码后的逻辑错误率随轮数变化，并叠加恒定每轮逻辑错误模型 [25,29] 的拟合：ε^Z_cycle,det8=0.74±0.01%，ε^Z_cycle,det16=0.56±0.01%。在这一区间 det 16 数据似乎并不服从恒定每轮逻辑错误率，可能源于高初始制备保真度引起的延伸边界效应，以及缓慢原子加热使丢失随轮数增加；补充材料提供更多数据与模拟。注意，按照 [25] 将 4 轮数据点直接换算为每轮逻辑错误率，可得 ε^Z_cycle,det16=0.38±0.02%，以及抑错因子 Λ^Z_no reload=1.9±0.1。X 可观测量在低轮数时也显示类似行为（图 3 右侧），但逻辑错误率显著更高，4 轮时抑错因子较小，为 Λ^X_no reload=1.20±0.03。两种可观测量平均后，得到 Λ^Avg_no reload=1.30±0.03。

**解读（非原文）:** 至少分清两种估计：全短程数据的固定率拟合给 det 16 的 0.56%；仅 4 轮点换算给 0.38%。Λ=1.9 属于后一口径；不能用 0.74/0.56 算出它。作者交错采集降低了慢漂移对码距比较的混淆。


---


<a id="S027"></a>

**Source:** p.5 S027 · [PDF 第 5 页](original.pdf#page=5)

**Original:** While the observed decrease in logical error rate for the higher-distance code is consistent with sub-threshold behavior in this regime, several aspects of the result suggest care in extrapolating these results. First, our error probability exhibits trends versus numbers of cycles that are not well-captured by an error model that neglects a careful treatment of coherent errors and atom heating. This observation merits caution in extrapolating per-cycle error rates from measurements performed at a limited sampling of cycle numbers, even if backed by a stochastic error model. Second, we cannot rule out the possibility of per-operation error rates that grow with system size. While this is a somewhat generic statement about hardware, it may be more relevant for systems that take advantage of arbitrary connectivity.

**中文:** 虽然这一条件下较大码距的逻辑错误率下降与阈值下行为一致，但若干结果提示外推时应谨慎。首先，错误概率随轮数的趋势无法由忽略相干误差和原子加热的简单模型很好描述。因此，即使有随机错误模型支持，也应谨慎从少量采样轮数推算每轮错误率。其次，我们不能排除每个操作的错误率随系统尺寸增长的可能。尽管这在硬件上是普遍问题，但对利用任意连接的系统或许尤其相关。

**解读（非原文）:** 这是全文最重要的限制段落之一。小码比较、少量轮数与非平稳噪声同时存在，使“可无限指数抑错”的推论远超当前数据。


---


<a id="S028"></a>

**Source:** p.5 S028 · [PDF 第 5 页](original.pdf#page=5)

**Original:** Reloading the SZ every 10th cycle extends the memory experiment out as far as 70 cycles for the det 16 code and 90 cycles for the det 8 code (Fig. 3 (b); again, depth is currently limited by compilation overhead). The two codes were interleaved at 10 shots each within a single dataset spanning 67 hours (≈660 shots per det 8 point and≈710 shots per det 16 point). We find reasonable agreement between data with reloading and the fixed logical error rate per cycle model. The resulting fits yield ϵZ cycle,det8 = 0.63±.03% andϵ Z cycle,det16 = 0.64±.04%. This demonstrates that over an arbitrary number of cycles, the logical error rates do not increase with larger code distance. Importantly, atom reloading does not appear to cause a significant increase in logical error rates per cycle.

**中文:** 每第 10 轮重新装载 SZ，可将 det 16 存储实验延长到 70 轮、det 8 延长到 90 轮（图 3(b)；深度仍受编译开销限制）。两种码以各 10 次实验交错执行，单组数据采集持续 67 小时；det 8 每点约 660 次，det 16 每点约 710 次。有再装载的数据与恒定每轮逻辑错误模型较为一致，拟合得 ε^Z_cycle,det8=0.63±0.03%，ε^Z_cycle,det16=0.64±0.04%。这表明在任意多轮条件下，增大码距不会增加逻辑错误率。尤其是，原子再装载似乎没有显著增加每轮逻辑错误率。

**解读（非原文）:** 数据实际支持的是已测长期区间中，两种 Z 型每轮率在误差条内相容。统计量比短程实验少很多；0.63% 与 0.64% 不支持长期随码距改善，也不足以证明再装载绝无损伤。


---


<a id="S029"></a>

**Source:** p.5,6 S029 · [PDF 第 5 页](original.pdf#page=5)

**Original:** We simulate errors in our system using a model that accounts for independently calibrated stochastic errors as well as loss (see Supplementary Material for a description of the simulation and input parameters). As a reference case, we consider the Z-type logical error rates after six cycles here—a broader comparison between the model and observed logical error rates, detector frequencies, and loss is explored in the Supplementary Material. Our model predictsZ-type error rates of 1.1% for det 16 and 1.9% for det 8, somewhat lower than the average observed values of Fig. 3, but similar to the best-performing time block of the data (see Supplementary Material). This difference may be attributed to potential coherent errors which are not captured in our model (for example, uncalibrated qubit frequency differences or drifts that are imperfectly canceled by spin-echo techniques), or to difficulties in accurately calibrating the in-situ performance of operations, where effects like atom heating may be relevant. Incorporating additional data qubit loss in the model partially resolves this discrepancy and better captures certain features of detector frequencies and loss (see Supplementary Material).

**中文:** 我们用包含独立校准随机错误与丢失的模型模拟系统；模型和输入参数见补充材料。这里以六轮后的 Z 型逻辑错误率为参照，更广泛的逻辑错误率、探测器触发频率和丢失比较见补充材料。模型预测 det 16 的 Z 型错误率为 1.1%，det 8 为 1.9%，低于图 3 中观测平均值，但接近表现最佳时段。这种差异可能源于模型未包含的相干误差，例如未校准的量子比特频率差或漂移不能被自旋回波完全抵消；也可能源于难以准确校准原位操作性能，此时原子加热等效应可能重要。在模型中加入额外数据比特丢失，可部分弥合差异，并更好地再现探测器触发频率和丢失的某些特征。

**解读（非原文）:** 独立标定模型能再现部分现象，但并未完整解释实验。补充材料的 Sim B 增加 1 个百分点的 MCM 数据原子丢失，属于现象学修正，不能称为独立验证的误差来源。


---


<a id="S030"></a>

**Source:** p.6 S030 · [PDF 第 6 页](original.pdf#page=6)

**Original:** In Fig. 3(c) we represent the simulated sensitivity of Z-type logical error rates after six cycles to the calibrated physical error sources by plotting the simulated reduction in the logical error rate when that error source is removed entirely. Because logical error rates are not linear versus physical error rates, we do not expect the component sensitivities to add up to the observed logical error rate, but do expect the relative values to be representative of the marginal contribution of the associated error source. Two features are apparent from this analysis: the 2Q gates contribute the largest single source of error, and the various channels for loss, taken together, exceed the contribution from stochastic errors.

**中文:** 图 3(c) 用模拟中完全去除某一物理错误源后逻辑错误率的下降，表示六轮后 Z 型逻辑错误率对已校准错误源的敏感性。逻辑错误率与物理错误率之间并非线性关系，因此不预期各分量敏感性之和等于观测逻辑错误率，但相对大小应能体现各错误源的边际贡献。分析显示两点：双比特门是最大的单类错误源；而各丢失通道合计的影响超过随机错误的贡献。

**解读（非原文）:** 这些条形是“关掉该项噪声，LER 改变多少”的反事实差值，不是可直接相加的误差预算。优先改进 CZ 损失与整体丢失管理有依据，但不能给条形归一化后当作责任百分比。


---


<a id="sec-repetition"></a>

## VI 超过物理原子寿命的重复码存储


<a id="S031"></a>

**Source:** p.6,7 S031 · [PDF 第 6 页](original.pdf#page=6)

**Original:** One of the defining milestones of fault-tolerant quantum computing is the creation of a logical qubit with an operational lifetime that surpasses the decay of its physical components, which is essential for preserving quantum information indefinitely. In neutral-atom platforms, the operational upper bound is fundamentally governed by physical atom loss from the optical traps. To establish a rigorous operational milestone, we benchmark our encoded logical memory directly against this physical atom survival baseline. We characterize idle atom survival independently within both the science zones (IZ, MZ and SZ) and register using a gaussian decay fit, extracting baseline atom 1/elifetimes to be 10.5(4) s and 15.6(5) s, respectively (Fig. 4(a) top). We measure the logical memory of distance 3 (d= 3) and distance 7 (d= 7) phase-sensitive repetition codes [38] up to 95 QEC cycles with MCM and atom replacement every cycle, complemented by an SZ refill routine every 20 cycles (Fig. 4(a) bottom). We intentionally introduce extra wall-clock idling time (τ= 0.5s) into each individual cycle (see Fig. 4(b)), artificially stretching the total circuit duration to expose the encoded logical states to maximum environmental error. The valueτ= 0.5 s was chosen as a practical operating point, balancing increased idle error against logical error suppression per unit time; it is not intended to be an optimized delay time. Remarkably, the logical error rates for bothd= 3 andd= 7 repetition codes remain strictly below the completely random 0.5 limit well beyond the physical lifetime of atoms held in tweezers. To quantify this behavior, we plot 1−LER and characterize the characteristic logical lifetime by fitting the decay profile to 0.5 + 0.5 exp(−t/τL), from which we extract logical lifetimes ofτ L = 44(1) s for thed= 3 andτ L = 225(33) s ford= 7 repetition codes respectively, for the specific idle times chosen. This persistent error suppression over macroscopic operational duration demonstrates a sustained logical memory that outlasts the physical presence of individual atoms.

**中文:** 容错量子计算的标志性里程碑之一，是产生运行寿命超过其物理组成部分衰减时间的逻辑比特，这对无限期保留量子信息至关重要。在中性原子平台，原子从光阱丢失从根本上限制运行上界。为确立严格的运行里程碑，我们直接将编码逻辑存储与物理原子存活基线比较。我们分别测量科学区（IZ、MZ、SZ）和寄存区的空闲原子存活，使用高斯衰减拟合得到 1/e 寿命分别为 10.5(4) 秒和 15.6(5) 秒，见图 4(a) 上图。我们测量码距 3 与 7 的相位敏感重复码 [38] 的逻辑存储，最多 95 轮 QEC，每轮进行 MCM 和原子替换，每 20 轮重新补给 SZ，见图 4(a) 下图。我们有意在每轮加入额外实际等待时间 τ=0.5 秒，见图 4(b)，人为延长总电路时间，使编码逻辑态充分暴露于环境误差。τ=0.5 秒是平衡空闲错误与单位时间逻辑抑错的实用工作点，并非优化后的等待时间。值得注意的是，d=3 和 d=7 的逻辑错误率在远超过单原子光镊寿命后，仍严格低于完全随机的 0.5 极限。为定量表征，我们绘制 1−LER，并用 0.5+0.5 exp(−t/τ_L) 拟合衰减，得到在所选等待时间下，d=3 的逻辑寿命 τ_L=44(1) 秒、d=7 为 τ_L=225(33) 秒。这种宏观运行时间上的持续抑错，演示了超过单个原子实际驻留时间的持续逻辑存储。

**解读（非原文）:** 需要同时记住三个限定：使用的是相位敏感重复码，非双通道环面码；物理基线是原子存活寿命，非最优物理量子态存储保真度；225±33 秒是由约一分钟窗口拟合出的特征寿命。其物理意义仍很强：编码信息可以跨越载体更新延续。


---


<a id="F004"></a>

<a id="C004"></a>

### 图 4：重复码存储与原子寿命

**Source:** p.7 F004 · [PDF 第 7 页](original.pdf#page=7)

**Placed near:** p.6 [S031](#S031)

![图 4：重复码存储与原子寿命](assets/fig4.png)

**Original:** FIG. 4. Sustained Quantum Memory beyond physical qubit lifetime. (a) Repetition code performance over extended operational times. The top panel shows physical atom survival fractions over time in the register (purple) and science zones (IZ, MZ, and SZ; green). The bottom panel displays logical error rates for thed= 3 (red) andd= 7 (blue) repetition codes, plotted against dual axes mapping both the total number of QEC cycles and cumulative circuit durations. (b) Timing diagram of a QEC cycle extended by wall-clock idling time. Following the stabilizer parity checks, qubits idle in the register for a durationτ /2, after which an echoπ-pulse is applied. Following a secondτ /2 idling window, a finalπ-pulse restores the qubits to their original states, immediately followed by MCM and atom replacement, and SZ reloading every 20th cycle.

**中文:** 图 4：超过物理量子比特寿命的持续量子存储。(a) 重复码在长运行时间下的性能。上图为寄存区（紫色）及科学区 IZ、MZ、SZ（绿色）的物理原子存活比例；下图为 d=3（红色）与 d=7（蓝色）重复码逻辑错误率，双横轴分别表示 QEC 总轮数与累计电路时长。(b) 通过实际等待时间延长的 QEC 轮时序。稳定子奇偶校验后，量子比特在寄存区空闲 τ/2，再施加回波 π 脉冲；第二段 τ/2 后施加最终 π 脉冲，使比特恢复原态，紧接 MCM 和原子替换，并每第 20 轮再装载 SZ。

**解读（非原文）:** 原图下纵轴实际为 1−LER，随时间下降；图注称 logical error rates。下图必须结合纵轴标签阅读。蓝色拟合寿命 225 秒不等于横轴实际跑到 225 秒。


---


<a id="sec-outlook"></a>

## VII 展望


<a id="S032"></a>

**Source:** p.7 S032 · [PDF 第 7 页](original.pdf#page=7)

**Original:** In this work we have demonstrated error suppression in a toric code quantum memory that integrates all of the physical components necessary for continuous operation of an error-corrected neutral atom quantum processor for the first time. Critically, we have demonstrated a syndrome extraction scheme that frequently swaps the identity of data and ancilla qubits such that lost qubits are quickly identified as an erasure errors and replaced by freshly initialized qubits. This scheme is generalizable to other QEC codes that will be used in utility-scale quantum computers. To further demonstrate the viability of this platform, we operated a repetition code logical memory maintaining encoded information up to one minute, well beyond the lifetime of the atomic qubits. The reduction in logical error rate with increased code distance is consistent with sub-threshold performance of the quantum processor. Making use of the flexible connectivity of neutral atom qubits, this is the first demonstration of continuous syndrome extraction in a code that requires non-local connectivity inaccessible in a 2D planar geometry and enables practical utility-scale codes.

**中文:** 本工作首次在环面码量子存储中整合了经过纠错的中性原子处理器持续运行所需的全部物理组件，并演示了错误抑制。关键在于，我们演示了频繁交换数据和辅助比特身份的综合征提取方案，使丢失比特快速作为擦除错误被识别，并由新初始化比特替换。这一方案可推广至实用规模量子计算机将采用的其他 QEC 码。为进一步说明平台可行性，我们运行重复码逻辑存储，使编码信息保持至一分钟，远超原子量子比特寿命。逻辑错误率随码距增大而下降，与处理器的阈值下性能一致。利用中性原子灵活连接，这是首次在需要二维平面几何无法直接提供的非局域连接的码中演示持续综合征提取，为实际实用规模纠错码提供支持。

**解读（非原文）:** “首次”是作者对其完整组合的定位；本文仍是存储实验。短程码距改善、可持续补原子、重复码长寿命三条证据互补，尚不等于通用容错算法已运行。


---


<a id="S033"></a>

**Source:** p.7 S033 · [PDF 第 7 页](original.pdf#page=7)

**Original:** Moving from these demonstrations to useful, utility-scale quantum computing requires advancement on multiple fronts. We anticipate that improved two-qubit gate performance (particularly loss) can be achieved through the use of faster gate schemes that are less sensitive to atomic temperature, which in turn will enable faster atomic movement at acceptable heating levels and lower associated idle errors as well as cycle times. The system size may be increased to utilize more advanced error correction codes with larger distance and logical operations (Clifford and non-Clifford) with efficient space-time cost. This will require both increased laser power and the ability to maintain flexible parallelization of atom movement—for example with multiple independent sets of mobile tweezers. Further, while the moderate system size and low-loss operations demonstrated in this work mean that steady-state operation can be achieved with a modest flux of atoms, increased system size and decreased logical cycle times may benefit from performing either multiple extractions of atoms from the transport lattice per loading cycle [5, 35].

**中文:** 从这些演示走向有用的实用规模量子计算，需要多方面进展。我们预期，通过更快且对原子温度不敏感的门方案，可提升双比特门性能，尤其降低丢失；这又能在可接受加热水平下加快原子搬运，降低相关空闲误差与轮周期。增加系统尺寸，可采用更先进、更大码距的纠错码，以及具有高效时空成本的 Clifford 与非 Clifford 逻辑操作。这要求更大激光功率，并保持灵活的原子搬运并行能力，例如使用多组独立移动光镊。此外，本文适中的系统尺寸和低损失操作意味着只需适度原子流量便可达到稳态；当系统更大、逻辑轮周期更短时，每次装载周期从输运晶格中多次提取原子可能有所帮助 [5,35]。

**解读（非原文）:** 扩展瓶颈是连锁的：更快门降低加热容忍要求，进而允许更快搬运、缩短空闲；但规模更大还需要更高补原子吞吐量。正文末句英文有“either multiple...”的语法残缺，译为清楚可确认的多次提取含义。


---


<a id="sec-authors"></a>

## 作者与机构


<a id="M002"></a>

### 作者与机构

**Source:** p.8 M002 · [PDF 第 8 页](original.pdf#page=8)

**Original:** Atom Computing and Collaborators David Aasen2, Alexander Aeppli1, Stephen Armstrong1, Sambit Banerjee1, Katrina Barnes1, Ethan Becker1, Juan M. Bello-Rivas2, Trent Bjorkman1, Benjamin J. Bloom 1, Ian Bloomfield1, Thomas Bohdanowicz1, *, Graham Booth 1, Mahdi Bornadel1, Andrew Brown1, Mark Brown1, Jonathan Bruce1, William Cairncross1, Samuel Carman1, Cheng An Chen 1, Jonathan Chen1, Grace Cowan1, Daniel Crow1, Markus DeMartini1, Jeffrey Epstein1, Benjamin Familetto1, Wentao Fan1, Max Feldkamp1, Adam Friss1, Christopher Griger1, Evan Hanson1, Youssef Hassan1, Ben Heberlein 1, Andre Heinz1, Elayne Heynen1, Theodore Hoff1, Thomas Hofler1, Samuel Hotaling1, Frederic Hummel1, Andrei Iskra1, Matthew Jaffe1, 4 , Yunpeng Ji1, *, Gwendolyn Johnson1, Antonia Jones1, Eliot Kapit1, Robert Keus 1, Hyosub Kim1, Jonathan Kindem1, Jonathan King1, Samuel Korn1, Zachary Lane1, Shaoheng Li1, Justin Lim1, De Luo1, Jan Marjanovic1, Julia McMaster1, Eli Megidish1, *, Matthew Meredith1, Tanya Mittal1, Ryan Morshead1, Ciro Nishiguchi1, Eyal Niv1, Matthew Norcia1, Botond Oreg1, Adway Patra1, *, David Rodriguez Perez 1, Matthew Peters1, Fischer Pettner1, Sebastian Pucher1, Kristen Pudenz1, Brenden Roberts1, *, Nicholas Rogers1, Melody Rouault 1, Albert Ryou1, Parth Sabharwal1, Sven Schmidt1, Calvin Schwadron1, Ian Scott1, Juan Andres Muniz Silva 1, Elaine Silverman1, Jon Simon1, 3 , Michael Sorensen1, Daniel Stack1, Mark Stone1, Peter Stromberger1, Ioan Sturzu1, Lavanya Taneja1, Raanan Tobey1, Adam Turflinger1, *, Miroslav Urbanek1, Gerard Valenti-Rojas1, Eric Victorson1, Laura Wadleigh1, Yiping Wang1, Jonathan Ward1, Robert Weverka1, Kennard White1, Anthony Wiese1, Ayesha Wilson1, Tsung-Yao Wu1, *, Evan Zalys-Geller1, Xiaogang Zhang1, * These authors contributed to data taking, analysis and simulation for this work. 1 Atom Computing, Inc. 2 Microsoft Quantum 3 Department of Physics and Department of Applied Physics, Stanford University 4 Department of Physics, Montana State University

**中文:** Atom Computing 及合作者。作者姓名与上标机构编号保留原文。星号作者对本工作的数据采集、分析和模拟作出贡献。机构：1，Atom Computing 公司；2，微软量子；3，斯坦福大学物理系与应用物理系；4，蒙大拿州立大学物理系。

**解读（非原文）:** 姓名采用原文，避免中文音译造成身份歧义。本 PDF 未提供单独的致谢、数据/代码可用性、利益冲突声明或更详细作者贡献段落；不补造这些内容。


---


<a id="sec-suppmeta"></a>

## 补充材料


<a id="M003"></a>

### 补充材料信息

**Source:** p.11 M003 · [PDF 第 11 页](original.pdf#page=11)

**Original:** Supplemental Material Atom Computing and Collaborators Dated: June 4, 2026

**中文:** 补充材料。Atom Computing 及合作者。日期：2026 年 6 月 4 日。

**解读（非原文）:** 补充材料的页码沿用整份本地 PDF 的第 11–19 页，不另从 1 编号。补充文献 [S数字] 与正文相同数字的参考文献对应。


---


<a id="sec-reload"></a>

## SI 存储区再装载时序


<a id="S034"></a>

**Source:** p.11 S034 · [PDF 第 11 页](original.pdf#page=11)

**Original:** Extended Data Fig. S1 illustrates the sequence for atom reload operations. Detailed physical implementations of each operation were described in previous work [S38]. The order of operations is adapted for parallel circuit execution, while their effects on the circuits are discussed in the main text.

**中文:** 补图 S1 展示原子再装载的操作序列。各操作的具体物理实现已在此前工作 [S38] 中描述。这里调整操作次序，使其适合与电路并行执行，其对电路的影响在正文中讨论。

**解读（非原文）:** 补图 S1 是估计真正运行时间成本的依据；需要分清 SE 门电路本身与包括测量、搬运、补位的完整周期。


---


<a id="S035"></a>

**Source:** p.11 S035 · [PDF 第 11 页](original.pdf#page=11)

**Original:** The MOT and transport stage happens in parallel with the syndrome extraction (SE) circuit. Background loading of the MOT contributes an additional 0.014(6) 1/s to the overall decoherence rate. Before rearrangement moves atoms to the MZ for MCM, but after the ancilla atoms are brought to the measurement basis, a lightassisted collision (LAC) block prepares the LZ with a 50% average filling. The LAC beams are local to the LZ, IZ, MZ, and SZ. To echo out the residual light shift from the LAC beams to finite extinction in the RZ, a composite globalπpulse is added between the two LAC blocks.

**中文:** MOT 与输运阶段同综合征提取（SE）电路并行进行。后台 MOT 装载给总退相干率额外增加 0.014(6) s⁻¹。在重排将原子搬至 MZ 进行 MCM 之前、但辅助原子已经转到测量基之后，一个光辅助碰撞（LAC）块使 LZ 达到平均 50% 的填充率。LAC 光束局域作用于 LZ、IZ、MZ 和 SZ。为用回波抵消 LAC 光束在寄存区（RZ）消光不完全造成的残余光移，在两个 LAC 块之间加入一个全局复合 π 脉冲。

**解读（非原文）:** LZ 的 50% 填充率是随机单原子装载的中间状态，之后还要检测与排序。空间隔离不能令杂散光严格为零，故仍需回波消除相位扰动。


---


<a id="S036"></a>

**Source:** p.11 S036 · [PDF 第 11 页](original.pdf#page=11)

**Original:** Inside the MCM block, a similar echo strategy is deployed between two MCM images. The first image is state-selective and the second is state-insensitive (optical pumping is applied) for atom-loss detection. Following the MCM block, all atoms in the LZ, MZ, and SZ are cooled and reinitialized. Subsequently, our software service uses the MCM images to determine occupancy and calculate the rearrangement moves required to refill both the SZ and MZ from the LZ, prioritizing the MZ. The overall duration of the refilling process depends on the number of sites to fill and their specific locations; on average, it takes approximately 90 ms, which includes the software processing time and a sequence buffer time of ∼20 ms.

**中文:** MCM 块内也在两次 MCM 成像之间使用类似回波策略。第一次成像具有态选择性；第二次成像通过光泵浦变为态不敏感，用于原子丢失检测。MCM 块结束后，对 LZ、MZ、SZ 的全部原子进行冷却和重新初始化。随后，软件服务根据 MCM 图像确定占据情况，计算从 LZ 补充 SZ 和 MZ 所需的重排路径，并优先补充 MZ。整个再补给过程的时间取决于待补位置的数量及位置，平均约 90 ms，其中包括软件处理时间以及约 20 ms 的序列缓冲时间。

**解读（非原文）:** 双图像使“测得 0/1”与“原子不在”可以区分。优先 MZ 保证本轮计算资源先恢复；90 ms 是所述再填充环节平均时间，不是一个 CZ 门或整个 QEC 周期时间。


---


<a id="F005"></a>

<a id="C005"></a>

### 补图 S1：再装载时序

**Source:** p.12 F005 · [PDF 第 12 页](original.pdf#page=12)

**Placed near:** p.11 [S036](#S036)

![补图 S1：再装载时序](assets/figS1.png)

**Original:** Extended Data Fig. S1. Timing for a SE cycle with SZ reloading. The duration for MOT and transport,≈60 ms, is adjusted to be shorter than the length of the SE circuit, which is roughly 80 ms for det 8 and 150 ms for det 16. The illustrated timing diagram applies to a full SZ reloading cycle (occurring, e.g., every 10th cycle). For standard cycles involving only a replace from SZ, the reload operation column under the blue block consists solely of the black dashed box, and the “LZ to SZ & MZ” operation is replaced by “SZ to MZ”, reducing the overall duration to∼30 ms. The rearrangement duration to shuttle atoms from the MZ to the RZ (or vice versa) is 2.9 ms when running the det 8 code which uses half of the MZ sites, and 5.8 ms when running the det 16 code which uses the entire MZ.

**中文:** 补图 S1：带 SZ 再装载的一个 SE 轮的时序。MOT 与输运耗时约 60 ms，被调到短于 SE 电路；det 8 的 SE 电路约 80 ms，det 16 约 150 ms。所示完整 SZ 再装载轮例如每第 10 轮出现一次。对仅从 SZ 替换原子的常规轮，蓝块下方的再装载操作列只保留黑色虚线框，并把“LZ→SZ 与 MZ”改成“SZ→MZ”，使相应环节总耗时降低到约 30 ms。det 8 仅用一半 MZ 位点，MZ 与 RZ 间搬运耗时 2.9 ms；det 16 使用全部 MZ 位点，耗时 5.8 ms。

**解读（非原文）:** 图内参数：LZ 装载 10 ms，LAC 块 22.6 ms，MCM 块 33.7 ms，再填充约 90 ms。LAC 由 11 ms LAC、0.3 ms π、11 ms LAC、0.3 ms π 组成。MCM 含 3 ms 晶格转移、12.6 ms 成像、4.2 ms 缓冲/π、12.6 ms 成像、0.3 ms π、1.0 ms 返回光镊；单图像含 5 ms 成像、1.3 ms 缓冲、6 ms 冷却、0.3 ms 光泵浦。80/150 ms 是 SE 电路部分，不是完整含读出的轮周期。


---


<a id="S037"></a>

**Source:** p.11 S037 · [PDF 第 11 页](original.pdf#page=11)

**Original:** To mitigate the effects of static qubit frequency differences or drifts, we deploy a dynamical decoupling echo at the midpoint of each SE circuit, when all active data and ancilla qubits occupy the static register sites.

**中文:** 为减轻静态量子比特频率差异或漂移的影响，我们在每个 SE 电路的中点实施动力学解耦回波；此时，所有活跃数据与辅助比特都位于静态寄存区位点。

**解读（非原文）:** 回波擅长抵消慢频率漂移，但不会自动消除所有快噪声、非对易误差或有时间结构的相干误差。


---


<a id="sec-gates"></a>

## SII 单量子比特门


<a id="S038"></a>

**Source:** p.11 S038 · [PDF 第 11 页](original.pdf#page=11)

**Original:** Our system uses two forms of single-qubit gates: global and local. The local gates have been described in previous work [S12, S56], and use two pairs of crossed-acoustooptic deflectors to apply fully arbitrary gates to atoms in the register in a row-parallel manner. For this work, we have added the ability to perform global 1Q gates, where the same gate is applied to all atoms in parallel. This reduces the time overhead associated with parallelizing over rows, and is less sensitive to alignment-induced gate quality fluctuations associated with the tightly focused local addressing beams. We use the global 1Q gates for spin-echo pulses associated with MCM, and the local 1Q gates for computational operations.

**中文:** 系统采用全局和局域两种单比特门。局域门已在 [S12,S56] 中描述，通过两对交叉声光偏转器，以逐行并行方式对寄存区原子施加完全任意的门。本工作新增全局单比特门能力，可以同时向所有原子施加同一个门。这减少逐行并行带来的时间开销，也降低紧聚焦局域寻址光束对准变化引起的门质量波动。全局门用于与 MCM 有关的自旋回波脉冲，局域单比特门用于计算操作。

**解读（非原文）:** 全局门适合所有比特都要做同一回波的时刻；局域门保持编程自由度。二者混用的相位参考问题在 S040 有额外约束。


---


<a id="S039"></a>

**Source:** p.11 S039 · [PDF 第 11 页](original.pdf#page=11)

**Original:** The global gates are driven with a single beam with two RF tones separated in frequency by the qubit transition frequency, with the polarization carefully tuned to both provide the two components needed to drive the Raman transition between qubit states and to balance the light shifts on both qubit states. Each component pulse features a rounded, flat-top profile with a singleπ- pulse duration of∼65µs. For spin echo pulses, we use a five-pulse Knill-type configuration to mitigate amplitude and second-order off-resonance errors. For the specific phase sequence, see Table I (corresponding to Fig. 5b) of Ref. [S57]. We bound the error associated with the full five-pulse compositeπpulse to 6×10 −4 by fitting the decay in return-probability when we perform many rounds of interleaved composite and random operations, followed by a pre-computed return operation. The bound includes the contribution from the two non-compositeπ/2 pulses used to achieve randomization in each round.

**中文:** 全局门由一束含两个射频频率分量的光驱动，两分量频差等于量子比特跃迁频率。精细调整偏振，一方面提供驱动两量子态间 Raman 跃迁所需的两个分量，另一方面平衡两态光移。每个分量脉冲具有边缘圆滑的平顶轮廓，单个 π 脉冲时间约 65 μs。自旋回波使用五脉冲 Knill 型组合，以减轻幅度误差和二阶离共振误差；具体相位序列见 [S57] 表 I，对应其图 5b。通过反复交错复合操作和随机操作，再加预计算的返回操作，并拟合返回概率衰减，我们将完整五脉冲复合 π 脉冲的错误界定在 6×10⁻⁴。该界限还包含每轮随机化所需的两个非复合 π/2 脉冲的贡献。

**解读（非原文）:** 65 μs 是单个组成脉冲；五脉冲整体约 0.3 ms，与补图 S1 相符。6×10⁻⁴ 是包含随机化脉冲贡献的上界，不能直接当成局域任意单比特门的错误率。


---


<a id="S040"></a>

**Source:** p.11 S040 · [PDF 第 11 页](original.pdf#page=11)

**Original:** Because we do not perform a site-by-site reference-frame calibration between the global and local gates, mixing the two kinds of operation in a circuit requires that even numbers of global echo pulses are applied between any pair of local gates.

**中文:** 由于没有在全局门与局域门之间逐位点校准参考坐标系，电路混用两类操作时，任意两个局域门之间必须施加偶数个全局回波脉冲。

**解读（非原文）:** 这是相位参考与编译约束：不能任意在两个局域门中间插入单个全局回波。补图中的成对脉冲安排也服务于这一要求。


---


<a id="sec-geometry"></a>

## SIII 扭曲环面码


<a id="S041"></a>

**Source:** p.11 S041 · [PDF 第 11 页](original.pdf#page=11)

**Original:** In this section we describe the codes used in our experiment, relating their structure to the standard toric code. The construction is summarized here for convenience; the general framework and higher-dimensional generalizations are in Ref. [S18].

**中文:** 本节描述实验使用的码，并将其结构与标准环面码联系起来。这里为方便读者总结构造；一般框架及高维推广见 [S18]。

**解读（非原文）:** 此节给出从几何矩阵到稳定子和逻辑算符的实际映射，是理解“扭曲”而非只记码参数的关键。


---


<a id="S042"></a>

**Source:** p.11 S042 · [PDF 第 11 页](original.pdf#page=11)

**Original:** The codes used in this work are two-dimensional toric codes on twisted tori, with the twist specified by a 2 × 2 integer matrix M in Hermite normal form (HNF): M = [[a, b], [0, c]], a, c > 0, 0 ≤ b < c. (S1)

**中文:** 本工作使用定义在扭曲环面上的二维环面码，扭曲由一个 Hermite 标准形（HNF）的 2×2 整数矩阵 M 指定：M=[[a,b],[0,c]]，a,c>0，0≤b<c。（S1）

**解读（非原文）:** 在本文行向量约定下，周期生成元是 (a,b) 与 (0,c)。b 控制跨横向边界后在纵向的错位。


---


<a id="S043"></a>

**Source:** p.11 S043 · [PDF 第 11 页](original.pdf#page=11)

**Original:** The lattice Γ⊂Z 2, defined as the points in the integer span of the rows of M, uniquely specifies the torus: two points ofR 2 represent the same point on the torus if and only if their difference is a lattice vector (see Extended Data Fig. S2).

**中文:** 格子 Γ⊂ℤ² 由矩阵 M 的行向量的所有整数线性组合构成，并唯一指定环面：ℝ² 中两点表示环面上同一点，当且仅当它们之差是一个格向量，见补图 S2。

**解读（非原文）:** 例如 det 8 中 (1,2) 与 (0,8) 是周期；所以相差 (1,2) 的点被识别。这里的 Γ 是周期识别格，而非简单指所有物理比特坐标。


---


<a id="S044"></a>

**Source:** p.11,12 S044 · [PDF 第 11 页](original.pdf#page=11)

**Original:** Each integer-coordinate vertex in the fundamental domain contributes two outgoing edges—horizontal and vertical—carrying physical qubits, along with one plaquette. The domain containsac= detMsuch vertices, givingn= 2acphysical qubits. The standard local toric code prescription applies: an X ⊗4 stabilizer at each vertex and aZ ⊗4 stabilizer at each plaquette.

**中文:** 基本域中的每个整数坐标顶点贡献两条出边，分别为水平和竖直方向，边上承载物理比特，同时贡献一个面元。基本域包含 ac=det M 个这样的顶点，因此共有 n=2ac 个物理量子比特。采用标准局域环面码规则：每个顶点放一个 X⊗⁴ 稳定子，每个面元放一个 Z⊗⁴ 稳定子。

**解读（非原文）:** det 8 有 8 个 X 校验和 8 个 Z 校验、16 个数据比特；det 16 相应加倍。校验数存在全局依赖，不能简单用 n 减去列出的校验总数来算逻辑比特数。


---


<a id="S045"></a>

**Source:** p.12 S045 · [PDF 第 12 页](original.pdf#page=12)

**Original:** For the standard toric code (b = 0, diagonal M), the minimum-weight logical operators are coordinate-aligned strings of weights a and c, giving code parameters [[2ac, 2, min(a, c)]]. Twisting distorts these minimum-weight representatives and the diagonal entries of M no longer correspond to code distances. In general the code distance is the ℓ₁ systole of Γ, d = min_{v ∈ Γ \ {0}} ||v||₁. (S2) We use Gurobi to find minimum-weight representatives of logical operators of these codes.

**中文:** 标准环面码中 b=0，M 为对角矩阵，最小权重逻辑算符是沿坐标方向的字符串，权重为 a 和 c，因此码参数为 [[2ac,2,min(a,c)]]。扭曲改变这些最小权重代表，M 的对角元不再直接对应码距。一般而言，码距是 Γ 的 ℓ₁ 最短非收缩回路长度：d=min_{v∈Γ且v≠0}||v||₁。（S2）我们使用 Gurobi 搜索这些码的逻辑算符最小权重代表。

**解读（非原文）:** 这给出完整二逻辑比特码的最小距离；子系统约定中被选逻辑比特还可以具有不同 d_X、d_Z。例如行向量 (1,2) 的 ℓ₁ 长度为 3，但不意味着两个方向的逻辑算符都只有权重 3。


---


<a id="F006"></a>

<a id="C006"></a>

### 补图 S2：扭曲环面及稳定子

**Source:** p.13 F006 · [PDF 第 13 页](original.pdf#page=13)

**Placed near:** p.12 [S045](#S045)

![补图 S2：扭曲环面及稳定子](assets/figS2.png)

**Original:** Extended Data Fig. S2.(a)Obtaining the twisted torus of the det 8 code from the HNF. Starting with the square cellulation ofR 2 at integer coordinates, the rows of Mspan a parallelogram: the fundamental domain of the torus, tilingR 2 under translation by lattice vectors. Opposing edges of the fundamental domain are identified to yield the cellulated twisted torus. We can understand the geometry of the twisted stabilizer generators by drawing those of the standard toric code on the plane and translating any qubit outside of the fundamental domain into a qubit inside the fundamental domain via a unique lattice vector.(b)The stabilizer generators of the det 8 code.(c)The stabilizer generators of the det 16 code.

**中文:** 补图 S2：(a) 从 HNF 得到 det 8 码的扭曲环面。从 ℝ² 整数坐标上的方格剖分开始，M 的行向量张成一个平行四边形，它是环面的基本域，沿格向量平移可以铺满 ℝ²。将基本域相对边识别后，得到剖分的扭曲环面。可先在平面画标准环面码的稳定子，再用唯一格向量把基本域外的比特平移回域内，从而理解扭曲稳定子的几何。(b) det 8 的稳定子生成元。(c) det 16 的稳定子生成元。

**解读（非原文）:** 蓝/黄矩阵给出 X/Z 稳定子各自支持哪些物理比特，每行权重为 4。图中生成矩阵写法与正文采用等价的几何表示，读取边界时仍以 S047 的明确约定为准。


---


<a id="S046"></a>

**Source:** p.12 S046 · [PDF 第 12 页](original.pdf#page=12)

**Original:** Using the qubit numberings shown in Extended Data Fig. S2 (b) and (c), one can verify the following minimum weight representatives of the X and Z logical operators of the logical qubits probed by our experiments: det 8 code, (d_X, d_Z) = (4, 3): X̄₁ = X₀X₂X₄X₆ (S3), Z̄₁ = Z₆Z₇Z₁₅ (S4); det 16 code, (d_X, d_Z) = (6, 4): X̄₁ = X₂X₅X₈X₁₁X₁₄X₁₆ (S5), Z̄₁ = Z₁₀Z₁₁Z₁₂Z₂₇ (S6).

**中文:** 按照补图 S2(b)、(c) 的比特编号，可以验证实验所探测逻辑比特的 X、Z 逻辑算符有以下最小权重代表。det 8，(d_X,d_Z)=(4,3)：X̄₁=X₀X₂X₄X₆（S3）；Z̄₁=Z₆Z₇Z₁₅（S4）。det 16，(d_X,d_Z)=(6,4)：X̄₁=X₂X₅X₈X₁₁X₁₄X₁₆（S5）；Z̄₁=Z₁₀Z₁₁Z₁₂Z₂₇（S6）。

**解读（非原文）:** 可直接数支持集大小验证两个码距。X̄ 与 Z̄ 的支持集在相应实例中各重叠一个比特，因而反对易，符合一个逻辑比特的算符关系。


---


<a id="S047"></a>

**Source:** p.12 S047 · [PDF 第 12 页](original.pdf#page=12)

**Original:** For explicit calculations yielding the convention chosen for Extended Data Fig. S2, we enumerate theac vertices of the fundamental domain on a rectangular integer grid asv i,j = (i, j) fori= 0,1, . . . , a−1 and j= 0,1, . . . , c−1. Each vertex carries two qubits, on its outgoing horizontal and vertical edges:q h(i, j) is the horizontal edge from (i, j) to (i+ 1, j), andq v(i, j) is the vertical edge from (i, j) to (i, j+ 1). The boundary identifications follow from the lattice generators: (a, j)≡(0, j−bmodc) via the first generator (a, b), and (i, c)≡(i,0) via the second.

**中文:** 为明确补图 S2 使用的约定，我们在矩形整数网格上枚举基本域的 ac 个顶点 v_(i,j)=(i,j)，其中 i=0,1,…,a−1，j=0,1,…,c−1。每个顶点带两个比特，分别位于其水平和竖直出边上：q_h(i,j) 是从 (i,j) 到 (i+1,j) 的水平边；q_v(i,j) 是从 (i,j) 到 (i,j+1) 的竖直边。边界识别由格子生成元给出：经第一个生成元 (a,b)，(a,j)≡(0,j−b mod c)；经第二个生成元，(i,c)≡(i,0)。

**解读（非原文）:** 这里明确使用行向量生成周期，避免误把 M 的列向量当生成元。实际实现可按模 c 的偏移构造 H_X、H_Z，再检验 H_X H_Zᵀ=0。


---


<a id="sec-schedule"></a>

## SIII.A 交换式综合征提取时序


<a id="S048"></a>

**Source:** p.12 S048 · [PDF 第 12 页](original.pdf#page=12)

**Original:** For bothX- and Z-type stabilizers, data qubits were scheduled in a E-S-N-W pattern as shown in Fig. S3.

**中文:** 对 X 型和 Z 型稳定子，数据比特都按东—南—北—西（E–S–N–W）的模式安排操作，如图 S3。

**解读（非原文）:** 门次序决定辅助故障传播成钩形错误的方向。码的几何距离足够大仍不够，提取电路也必须保持相应故障距离。


---


<a id="F007"></a>

<a id="C007"></a>

### 补图 S3：两轮交替综合征提取

**Source:** p.14 F007 · [PDF 第 14 页](original.pdf#page=14)

**Placed near:** p.12 [S048](#S048)

![补图 S3：两轮交替综合征提取](assets/figS3.png)

**Original:** Extended Data Fig. S3. Two rounds of loss-tolerant syndrome extraction. In each syndrome cycle, fresh qubits are initialized, four layers of gates perform syndrome extraction, and the former data qubits are measured. As a result, data and ancilla qubits exchange roles once per syndrome cycle so that every physical qubit is measured once every two syndrome cycles. These measurements enable qubit loss to be detected and corrected while simultaneously performing the usual stabilizer measurements.

**中文:** 补图 S3：两轮具有丢失容忍性的综合征提取。每轮初始化新比特，通过四层门提取综合征，再测量原来的数据比特。因此数据和辅助比特每轮交换一次角色，使每个物理比特每两轮被测量一次。这些测量在执行常规稳定子测量的同时，也使量子比特丢失能够被检测和纠正。

**解读（非原文）:** 按图中箭头逐层追踪同一颜色：旧数据变成可测辅助，新辅助接续数据角色。每两轮刷新一次物理载体，避免丢失一直潜伏。


---


<a id="sec-decoding"></a>

## SIV 损失感知解码


<a id="S049"></a>

**Source:** p.12,15 S049 · [PDF 第 12 页](original.pdf#page=12)

**Original:** Although our circuits are constructed to identify and correct for atom loss, dealing with such losses during decoding presents a separate challenge. Although atom loss resembles an ideal erasure channel, we do not identify the exact temporal location of atom loss. Furthermore, we must deal with this delayed erasure in the presence of other errors that leave atoms within the qubit subspace [S46, S58].

**中文:** 尽管电路设计用于识别和纠正原子丢失，解码时处理这些丢失仍是另一个挑战。原子丢失类似理想擦除信道，但我们不能确定其精确发生时间。此外，必须在其他使原子仍留在量子比特子空间内的错误同时存在时，处理这种延迟擦除 [S46,S58]。

**解读（非原文）:** 空间位置已知，时间位置却只限定在上次初始化和本次测量之间。缺失期间它本应参与的多个 CZ 门都会影响其他比特，因此不能只在末端把一个测量位删除。


---


<a id="S050"></a>

**Source:** p.15 S050 · [PDF 第 15 页](original.pdf#page=15)

**Original:** We follow the terminology of Stim, and formulate the decoding problem in terms of detector error models [S52, S53]. For each possible error channel, a detector error model stores the prior likelihood that an error occurs, which detectors are flipped, and which logical observables are flipped. Using Stim it is straightforward to compute the set of detectors flipped by a given Pauli error at a specific circuit location. Our heuristic approach to decoding with atom loss is based on a simple model for RydbergCZ gates. If a qubit is lost prior to a CZ gate, there is no Rydberg interaction between the lost qubit and itsCZpartner and we treat this absent interaction as a possible phase error on the partner qubit.

**中文:** 我们采用 Stim 的术语，用探测器错误模型 [S52,S53] 表述解码问题。对每个可能的错误通道，模型存储其发生先验概率、会翻转哪些探测器、以及哪些逻辑可观测量。用 Stim 很容易计算特定电路位置上给定 Pauli 错误会翻转的探测器集合。原子丢失解码的启发式方法基于简单 Rydberg CZ 门模型：若比特在 CZ 门前已丢失，它与门的搭档之间就没有 Rydberg 相互作用；我们把这次缺失相互作用视为搭档比特上可能的相位错误。

**解读（非原文）:** 探测器模型把物理事件映射到“哪些综合征差分位、哪些逻辑位翻转”。漏掉的 CZ 不是一般意义上恰好等于一个独立 Z 错误；这是基于所述状态结构的有效解码近似。


---


<a id="S051"></a>

**Source:** p.15 S051 · [PDF 第 15 页](original.pdf#page=15)

**Original:** We observe that for individual atoms participating in a CZ gate we expect⟨Z⟩= 0. Ancilla qubits are initialized in|+⟩states (or other states in the X−Yplane of the Bloch sphere) so that they are sensitive to the conditional phase of a CZ gate. Similarly, single-qubit Pauli operators acting on data qubits have no expectation value. If we imagine such a qubit being lost before a CZ gate and then reinserted after theCZ gate, there is a relative phase “missing” between the|0⟩and|1⟩components of the lost-and-reinserted qubit’s wavefunction.

**中文:** 对于参与 CZ 门的单个原子，我们预期 ⟨Z⟩=0。辅助比特初始化为 |+⟩ 或 Bloch 球 X–Y 平面中的其他状态，以对 CZ 的条件相位敏感。类似地，作用在数据比特上的单比特 Pauli 算符期望值也为零。若设想该比特在 CZ 前丢失、CZ 后又被插回，则这个丢失后重插比特波函数的 |0⟩ 和 |1⟩ 分量之间“缺少”一个相对相位。

**解读（非原文）:** 这是假想重插的建模论证，不是说实验能恢复一个丢失原子的未知量子态。恢复依靠编码冗余与后续纠错。


---


<a id="S052"></a>

**Source:** p.15 S052 · [PDF 第 15 页](original.pdf#page=15)

**Original:** We now outline the procedure for updating a detector error model in response to a lost qubit. For each lost qubit, we compute the likelihoodL t that the qubit was lost when participating in a gate at timestept. For each CZ gate between the qubit’s initialization and measurement, we introduce a new PauliZerror mechanism on the partner qubit at the circuit location immediately following theCZ gate. We give this error mechanism a likelihood ofϵ=L t/2. The factor of 1/2 reflects that the lost qubit had no expectation value for its single-qubitZ operator prior to loss. Note that although an atom lost at timesteptis also lost at timestept+1, we ignore possible correlations between induced error mechanisms. In addition to the error mechanisms introduced on the partner qubits, we introduce a readout error with a likelihood of 50% on the lost qubit immediately before readout while assigning the lost measurement a random bit-value.

**中文:** 下面概述发现比特丢失后更新探测器错误模型的流程。对每个丢失比特，计算它参与时间步 t 的门时已经丢失的概率 L_t。对该比特从初始化到测量之间的每个 CZ，在紧接 CZ 的电路位置为搭档加入一个新的 Pauli Z 错误机制，赋予概率 ε=L_t/2。1/2 因子反映丢失前该比特单比特 Z 算符期望值为零。注意，尽管 t 时刻丢失意味着 t+1 时仍丢失，我们忽略这些诱导错误机制之间可能的关联。除了搭档上的错误机制，还在丢失比特读出之前加入 50% 的读出错误，并为丢失测量随机分配一个比特值。

**解读（非原文）:** 这里 L_t 是参与该门时“已丢失”的概率，而非仅在那一步刚发生丢失的概率。近似的主要薄弱处是把同一次丢失诱导的跨时间相关错误独立化。


---


<a id="S053"></a>

**Source:** p.15 S053 · [PDF 第 15 页](original.pdf#page=15)

**Original:** In practice, we use Stim to pre-compute the set of updates associated with each possible observed loss. Thus, obtaining an updated detector error model can be efficiently computed for each bitstring. We note that this approach is compatible with any algorithmic decoder that accepts a detector error model (or some equivalent representation) as input. Examples of such decoders are Relay-BP and PyMatching [S51, S59].

**中文:** 实际中，我们用 Stim 预计算每种可能观测到的丢失对应的更新集合。因此，可为每条比特串高效获得更新后的探测器错误模型。该方法兼容任何接受探测器错误模型或等价表示的算法解码器，例如 Relay-BP 和 PyMatching [S51,S59]。

**解读（非原文）:** 重用预计算模板减少每个 shot 的模型构造开销；本文并未以此测出随码距扩展的实际解码吞吐量，效率主张仍需与实时性能实测区分。


---


<a id="S054"></a>

**Source:** p.15 S054 · [PDF 第 15 页](original.pdf#page=15)

**Original:** Priors for the detector-error model are generated from the independently calibrated noise model detailed in Section SV for data with atom reloads. For data without atom reloads, we use a noise model which reduces CZ loss and increases loss during ancilla reset after MCM.

**中文:** 有原子再装载的数据使用 SV 节独立校准的噪声模型生成探测器错误模型先验。无再装载数据则使用降低 CZ 丢失、增加 MCM 后辅助比特复位丢失的噪声模型。

**解读（非原文）:** 不同数据条件使用了不同先验分配。复现或横向比较时应记录这一点，避免把所有性能差别全归于硬件再装载本身。


---


<a id="sec-parameters"></a>

## SV 错误参数


<a id="S055"></a>

**Source:** p.15 S055 · [PDF 第 15 页](original.pdf#page=15)

**Original:** The simulated error sensitivity presented in Fig. 3(c) of the main text adopts a parameter set derived from independent measurements outlined below and summarized in Table S1. The uncertainties quoted below represent the statistical fluctuations over time for most physical measurements; for parameters specifically derived from Gaussian decay channels, the error bars reflect the uncertainty in the fitting procedure.

**中文:** 正文图 3(c) 的误差敏感性模拟采用以下独立测量得到、并汇总于表 S1 的参数。下述大多数物理测量的不确定度表示随时间的统计波动；专门由高斯衰减信道提取的参数，其误差条表示拟合过程的不确定度。

**解读（非原文）:** 这些误差条不完全同义；不能把校准表中所有括号误差都理解为同一实验的一次标准误。


---


<a id="S056"></a>

**Source:** p.15 S056 · [PDF 第 15 页](original.pdf#page=15)

**Original:** The single-site single-qubit (1Q) gate performance is benchmarked via standard Clifford randomized benchmarking (CRB) [S60], yielding an average error per- Clifford decay of 4.6(1.6)×10 −4. This error is converted to a depolarizing Pauli stochastic error per nativeSX gate ofp X,Y,Z = 1.15×10 −4 [S61] (note we assume our virtualZrotations to be of unit fidelity).

**中文:** 单站点单比特门使用标准 Clifford 随机基准测试（CRB）[S60] 表征，平均每 Clifford 衰减错误为 4.6(1.6)×10⁻⁴。将其转换为每个原生 SX 门的去极化 Pauli 随机错误，得到 p_X=p_Y=p_Z=1.15×10⁻⁴ [S61]；这里假定虚拟 Z 旋转具有单位保真度。

**解读（非原文）:** 每个分量 1.15×10⁻⁴，相加总 Pauli 概率为 3.45×10⁻⁴，与表 S1 对应。每 Clifford 错误、门平均不保真度和 Pauli 概率并非完全相同指标。


---


<a id="S057"></a>

**Source:** p.15 S057 · [PDF 第 15 页](original.pdf#page=15)

**Original:** The two-qubit (2Q) errors are determined via interleavingCZ gates within a reference sequence of two different random 1Q Cliffords applied to pairs of qubits (interleaved randomized benchmarking henceforth IRB) [S60]. The reference sequence is generated such that the inverting 2Q Clifford for the interleaved sequence gives the total sequencedepthCZ gates. The reference sequence includes the atom movement necessary to switch between 1Q (register) and 2Q gates (interaction zone), even though no 2Q gates are performed. The 2Q loss (here referring to at least one lost atom) is extracted from the additional loss in the interleaved sequence relative to the reference sequence, yielding 9.6(2.0)×10 −3 per gate. This is mapped to a model where each atom is treated independently and equally likely to be lost. The error per CZ gate post-selected on the survival of both atoms is extracted to be 4.3(1.9)×10 −3. According to a theoretical model of our CZ gates, this error is mapped to a 2Q Pauli stochastic error channel with probabilities pIZ =p ZI = 10pZZ , wherep ZZ = 1.9×10 −4.

**中文:** 双比特错误通过在两比特各自随机单比特 Clifford 的参考序列中交错 CZ 门来测量，即交错随机基准测试（IRB）[S60]。参考序列的构造使交错序列中的逆双比特 Clifford 后，总序列含 depth 个 CZ。即使不施加双比特门，参考序列仍包含在寄存区单比特门与相互作用区双比特门之间切换所需的原子搬运。从交错序列相对参考序列的额外丢失中，提取每门至少一个原子丢失的概率为 9.6(2.0)×10⁻³，再映射到每个原子独立且同等可能丢失的模型。后选择两个原子均存活时，提取的每 CZ 错误为 4.3(1.9)×10⁻³。根据 CZ 理论模型，将其映射为双比特 Pauli 随机通道：p_IZ=p_ZI=10p_ZZ，其中 p_ZZ=1.9×10⁻⁴。

**解读（非原文）:** 9.6×10⁻³ 指每门“至少一原子丢失”，不是每原子的丢失率。后选择存活的 4.3×10⁻³ 不包含损失代价；模型分量总和约 4.0×10⁻³，对应表中的 4.03×10⁻³，存在四舍五入差异。


---


<a id="S058"></a>

**Source:** p.15 S058 · [PDF 第 15 页](original.pdf#page=15)

**Original:** We benchmark errors during movement and idling on a per-unit-time basis. Many of these are Gaussian processes, but our simulation pipeline is not currently able to use time-varying error probabilities to reproduce this behavior. Instead, we approximate Gaussian decay by matching the zeroth moment of a Gaussian function with time constantτ decay over a maximum experiment timescalet total to an exponential decay with an inverse time constant 2t_total/(3τ_decay²) . Here,t total ∼400 ms is set corresponding to the duration of two full cycles of our det 16 code, after which the qubits are reset via MCM. Note that this acts as an upper bound on errors in experiments with timescales shorter thant total due to the higher initial slope of the exponential function. These errors are marked with inverse time units.

**中文:** 我们按单位时间表征搬运与空闲错误。许多过程具有高斯形式，但当前模拟流程不能使用随时间变化的错误概率再现这种行为。因此，在最大实验时间尺度 t_total 内，将时间常数 τ_decay 的高斯函数零阶矩匹配到一个指数衰减，以逆时间常数 2t_total/(3τ_decay²) 近似高斯衰减。这里 t_total≈400 ms，对应 det 16 的两个完整轮次，之后量子比特经 MCM 复位。由于指数函数初始斜率更大，该近似对短于 t_total 的实验给出错误上界。这些错误用逆时间单位标注。

**解读（非原文）:** 用固定指数率代替具有记忆的高斯过程，是模拟的结构性近似，不只是调参数。后面的 Sim A/B 偏差需要连同此近似一起理解。


---


<a id="S059"></a>

**Source:** p.15,16 S059 · [PDF 第 15 页](original.pdf#page=15)

**Original:** With the grouping “Idle stochastic”, we account for three categories of single-qubit stochastic Pauli errors: qubits idling at RZ sites during circuits (idle Pauli), qubits undergoing physical rearrangement (move Pauli), and data qubits idling at RZ sites during mid-circuit measurement (MCM data qubit Pauli). Theidle Paulicontribution is benchmarked using a Hahn echo sequence designed to mimic the circuit’s built-in echo configuration. A Gaussian decay fit yields a coherence time of T2 = 7.2(0.6) s from which we extract an exponential time constant of 5.1(0.9)×10 −3 s−1. Themove Paulierror rate is assumed to be identical, as independent measurements reveal no discernible performance degradation during rearrangement. TheMCM data qubit Paulierror is parametrized per MCM cycle. Its PauliXcomponent is characterized by averaging the spin-flip probabilities of the two qubit states over repeated MCM, yielding a stochastic PauliXerror of 1.9(0.5)×10 −3 per MCM cycle. The PauliZcomponent is benchmarked via a Ramsey sequence spanning an increasing number of MCM cycles; the resulting Ramsey contrast decay of 1.08(0.24)×10 −2 is converted to a stochastic PauliZ error of 5.4(1.2)×10 −3 per MCM cycle.

**中文:** “空闲随机错误”包括三类单比特随机 Pauli 错误：电路中在 RZ 位点空闲的比特（idle Pauli）、物理重排中的比特（move Pauli），以及 MCM 时在 RZ 空闲的数据比特（MCM data qubit Pauli）。idle Pauli 用模拟电路内置回波结构的 Hahn 回波序列表征，高斯拟合得到相干时间 T₂=7.2(0.6) 秒，提取的指数逆时间常数为 5.1(0.9)×10⁻³ s⁻¹。move Pauli 假定相同，因为独立测量没有发现重排导致可辨识性能下降。MCM 数据比特 Pauli 错误按每次 MCM 参数化：对两态重复 MCM 的自旋翻转概率取平均，得到 X 随机错误 1.9(0.5)×10⁻³/MCM；Z 分量通过跨越越来越多 MCM 次数的 Ramsey 序列表征，将每次 MCM 的 Ramsey 对比度衰减 1.08(0.24)×10⁻² 转换为 Z 随机错误 5.4(1.2)×10⁻³/MCM。

**解读（非原文）:** 对随机 Z 翻转，横向对比度乘以 1−2p，所以对比度衰减参数对应约两倍的相位翻转概率。搬运与空闲同率是基于“未分辨出差异”的建模假设，不是它们物理上必然相同。


---


<a id="S060"></a>

**Source:** p.16 S060 · [PDF 第 16 页](original.pdf#page=16)

**Original:** “Idle loss” mechanisms include qubit loss during rearrangement (move loss), loss accrued while idling within static tweezers traps (idle loss), and loss accrued for qubits within the static RZ traps during MCM (MCM data qubit loss). Themove lossis measured by tracking atom survival probability with moves of increasing duration. This follows a a non-exponential Gaussian decay with time constant 0.9(.2)s yielding an exponential decay rate 2.7(1.1)×10 −2 s−1 over the time of an average number of physical rearrangement moves per atom over two complete cycles. For theidle loss, we apply our Gaussian approximation directly to the data from Fig. 4, yielding a loss rate of 2.3(0.2)×10 −3 s−1. TheMCM data qubit loss is benchmarked with repeated MCM cycles and averaged over both qubit states to be 3.5(0.7)×10 −3 per MCM cycle. Note that the data qubits incur an extra two-photon loss channel compared to the imaged ancilla qubits from the trapping light and residual MCM imaging light.

**中文:** “空闲丢失”包括重排过程丢失（move loss）、静态光镊中空闲累积丢失（idle loss），以及 MCM 期间静态 RZ 数据比特丢失。move loss 通过增加搬运时间、跟踪存活概率测量，表现为时间常数 0.9(0.2) 秒的非指数高斯衰减；按两个完整轮次每原子平均搬运时间折算为指数衰减率 2.7(1.1)×10⁻² s⁻¹。idle loss 将高斯近似直接用于图 4 数据，得到 2.3(0.2)×10⁻³ s⁻¹。MCM 数据比特丢失通过重复 MCM 测量并对两态平均，为每次 3.5(0.7)×10⁻³。注意，与被成像的辅助比特相比，数据比特还承受来自俘获光和残余 MCM 成像光的额外双光子丢失通道。

**解读（非原文）:** 未被读出的数据原子仍可能受测量杂散光影响。这解释了测量隔离与冷却并不能保证数据原子零丢失。s⁻¹ 与每 MCM 的概率不能未经时序换算直接相加。


---


<a id="S061"></a>

**Source:** p.16 S061 · [PDF 第 16 页](original.pdf#page=16)

**Original:** Finally, state preparation and measurement errors (SPAM) include contributions from readout errors and loss. The readout error profiles differ slightly between regular and MCM images; however, they remain consistently<2.0(0.4)×10 −3 per image and constitute only a minor fraction of the overall error budget. SPAM loss is divided into two distinct factors: initial array filling imperfections (initial load loss, evaluated at 6.8(6.8)×10 −3) and atom loss during reset after MCM (MCM reset loss, evaluated at 9.5(4.6)×10 −3 per MCM cycle.

**中文:** 最后，态制备与测量（SPAM）错误包含读出错误和丢失。常规图像与 MCM 图像的读出错误轮廓略有差别，但始终小于每图像 2.0(0.4)×10⁻³，仅占整体误差预算的小部分。SPAM 丢失分为两个因素：初始阵列填充缺陷（initial load loss，6.8(6.8)×10⁻³），以及 MCM 后复位原子丢失（MCM reset loss，每 MCM 为 9.5(4.6)×10⁻³）。

**解读（非原文）:** 初始填充丢失只在初始制备计入，复位丢失则周期性发生，二者对首轮和中间探测器影响不同。


---


<a id="T001"></a>

<a id="C008"></a>

### 补表 S1：校准的物理噪声参数

**Source:** p.17 T001 · [PDF 第 17 页](original.pdf#page=17)

**Placed near:** p.16 [S061](#S061)

![补表 S1：校准的物理噪声参数](assets/tableS1.png)

**Original:** TABLE S1.Summary of error parameters.Summary of the benchmarked physical error model parameters - see text for more details on benchmarking experiments and mapping to simulation parameters. These parameters are used in ”Sim A”. Category Parameter Units Benchmarked Calibration Experiment 1Q stochastic SX total Pauli per gate 3.45(1.)×10 −4 1Q CRB 2Q stochastic CZ total Pauli per gate 4.03(1.8)×10 −3 IRB 2Q loss CZ loss per gate 9.6(2.0)×10 −3 IRB Idle stochastic idle PauliZ s−1 5.1(0.9)×10 −3 Hahn echo (Gaussian) move PauliZ s−1 5.1(0.9)×10 −3 Hahn echo (Gaussian) MCM data qubit PauliX per MCM 1.9(0.5)×10 −3 MCM state decay MCM data qubit PauliZ per MCM 5.4(1.2)×10 −3 MCM Ramsey contrast decay Idle loss move loss s−1 2.7(1.1)×10 −2 Repeated moves (Gaussian) idle loss s−1 2.3(0.2)×10 −3 Trap lifetimes (Gaussian) MCM data qubit loss per MCM 3.5(0.7)×10 −3 MCM survival decay SPAM (non-loss) readout per image <2.0(0.4)×10 −3 Prepare and measure SPAM (loss) initial load loss per load 6.8(6.8)×10 −3 Prepare and measure MCM reset loss per MCM 9.5(4.6)×10 −3 MCM survival decay

**中文:** 补表 S1：错误参数汇总。以下为已通过基准实验表征的物理误差模型参数；标定实验及到模拟参数的映射详见正文，这些参数用于 Sim A。
单比特随机：SX 总 Pauli 概率，每门 3.45(1.0)×10⁻⁴，1Q CRB。
双比特随机：CZ 总 Pauli 概率，每门 4.03(1.8)×10⁻³，IRB。
双比特丢失：CZ 丢失，每门 9.6(2.0)×10⁻³，IRB。
空闲随机：idle Pauli Z，5.1(0.9)×10⁻³ s⁻¹，Hahn 回波（高斯）；move Pauli Z，同为 5.1(0.9)×10⁻³ s⁻¹，Hahn 回波（高斯）；MCM 数据比特 Pauli X，每 MCM 1.9(0.5)×10⁻³，MCM 态衰减；MCM 数据比特 Pauli Z，每 MCM 5.4(1.2)×10⁻³，MCM Ramsey 对比度衰减。
空闲丢失：move loss，2.7(1.1)×10⁻² s⁻¹，重复搬运（高斯）；idle loss，2.3(0.2)×10⁻³ s⁻¹，阱寿命（高斯）；MCM 数据比特丢失，每 MCM 3.5(0.7)×10⁻³，MCM 存活衰减。
SPAM 非丢失：读出，每图像 <2.0(0.4)×10⁻³，制备与测量。
SPAM 丢失：初始装载丢失，每次装载 6.8(6.8)×10⁻³，制备与测量；MCM 复位丢失，每 MCM 9.5(4.6)×10⁻³，MCM 存活衰减。

**解读（非原文）:** 逐项保留单位，避免把每门、每图像、每 MCM 和每秒混在一起。表中原文“3.45(1.)”按常用括号格式写为 3.45(1.0)；原始截图保留以便核查。


---


<a id="S062"></a>

**Source:** p.16 S062 · [PDF 第 16 页](original.pdf#page=16)

**Original:** Note that while some errors like Pauli errors and readout infidelities are universal to all detectors, the manifestations of different loss mechanisms on detector probability are dependent on the chronological order and our qubit role-swap schedule (see Extended Data Fig. S4). This role-swapping of data and ancilla qubits effectively symmetrizes the error channels in the bulk sequence; however, this symmetry is broken at the boundaries. Specifically, the 0th, 1st, and final detectors capture additional or incomplete errors.

**中文:** Pauli 错误和读出不保真度等错误会普遍影响各探测器，而不同丢失机制在探测概率上的表现依赖其发生顺序和角色交换时序，见补图 S4。数据与辅助比特的角色交换使序列中间的错误通道有效对称化；但边界破坏这一对称性。具体来说，第 0、第 1 及末端探测器记录额外或不完整的错误。

**解读（非原文）:** 边界轮的低探测概率不一定表示硬件突然更好。短程实验中边界占比很高，因此把固定轮数的累计错误直接换算成平稳每轮率可能有偏。


---


<a id="F008"></a>

<a id="C009"></a>

### 补图 S4：不同丢失通道如何触发探测器

**Source:** p.17 F008 · [PDF 第 17 页](original.pdf#page=17)

**Placed near:** p.16 [S062](#S062)

![补图 S4：不同丢失通道如何触发探测器](assets/figS4.png)

**Original:** Extended Data Fig. S4. Impact of loss mechanisms on detector statistics. Data (solid line) and ancilla qubits (dashed line) are susceptible to distinct loss mechanisms throughout the circuit (see legend). Apart from the first and final cycles, each detector is sensitive to the losses within intervals over two consecutive MCMs.

**中文:** 补图 S4：丢失机制对探测器统计的影响。数据比特（实线）和辅助比特（虚线）在电路不同阶段受到不同丢失机制影响，见图例。除首末轮外，每个探测器都对连续两次 MCM 之间的区间内丢失敏感。

**解读（非原文）:** 图例依次为初始装载丢失、CZ 丢失、搬运丢失、MCM 数据比特丢失、MCM 复位丢失。一个丢失跨两个探测窗口投影，不同机制在首尾会有不同表现。


---


<a id="sec-simulation"></a>

## SVI 模拟


<a id="S063"></a>

**Source:** p.16 S063 · [PDF 第 16 页](original.pdf#page=16)

**Original:** Simulations were performed using a Clifford simulator including loss. Coherent errors and atom heating were not included due to the additional computational overhead required. Additionally, errors introduced by atom reloading were not considered in this simulation (we note that atom reloading causes an observable spike in detector frequencies around the reloading rounds, but it does not appear to have a substantial effect on logical error rate in our data).

**中文:** 模拟采用包含丢失的 Clifford 模拟器。考虑到额外计算开销，没有纳入相干错误与原子加热，也未考虑再装载引入的错误；我们注意到，再装载附近探测器频率有可见尖峰，但在数据中似乎没有显著影响逻辑错误率。

**解读（非原文）:** 模型主动排除了恰好可能造成时间相关性的三个机制。因此模型与实验不符时，应先审视假设，而非仅根据模拟推断长期阈值。


---


<a id="S064"></a>

**Source:** p.16 S064 · [PDF 第 16 页](original.pdf#page=16)

**Original:** We first compare simulations using a set of independently benchmarked parameters (Table S1, ”Sim A”) to several aspects of the experimental data. This model captures many features of the detector frequencies (Extended data Fig. S5(a)) including the slight elevation of X detectors over Z detectors as well as the firing frequency of early rounds; however, it underestimates ”bulk cycle” detector frequencies. Turning to atom loss resolved by cycle (Extended Data Fig. S5(b)), we see a similar trend. Looking at the distribution of the number of detectors fired in a bulk cycle (Extended Data Fig. S5 (c)), we see that the model captures the mean of the distribution reasonably, but underestimates the long tail which could be indicative of unaccounted for correlated errors [S62]. This model underestimates logical error rates (Extended Data Fig. S5 (e)), and further predicts an error suppression factor Λ Z >1 at arbitrary cycles whereas our data appears to plateau to Λ Z ≈1 at and above 8 cycles.

**中文:** 首先，将独立基准测试参数集（表 S1，“Sim A”）的模拟与实验多个方面比较。模型再现了探测器频率的许多特征（补图 S5(a)），包括 X 探测器略高于 Z 探测器，以及早期轮的触发频率；但低估中间轮的频率。按轮统计原子丢失（补图 S5(b)）也有类似趋势。考察中间轮触发探测器数的分布（补图 S5(c)），模型对均值描述尚可，却低估长尾，可能意味着遗漏了相关错误 [S62]。模型还低估逻辑错误率（补图 S5(e)），并预测任意轮数下 Λ^Z>1，而实验在 8 轮及以上似乎趋于 Λ^Z≈1。

**解读（非原文）:** 均值相近不能证明模型正确，少见但相关的大故障更容易造成逻辑失败。长尾与长期 Λ 接近 1 是对“只需独立随机噪声”假设的共同挑战。


---


<a id="S065"></a>

**Source:** p.16 S065 · [PDF 第 16 页](original.pdf#page=16)

**Original:** By phenomenologically adding an additional 1% data qubit loss during MCM (”Sim B”), we better capture the detector frequencies and loss during bulk cycles (Extended Data Fig. S5 (a) and (b)); however, we now overestimate these quantities in early cycles. This could be explained by slow atom heating during the circuit leading to increased loss with rounds. This model better predicts logical error rates in addition to the observed decrease in ΛZ with cycles. It still underestimates the tail of the bulk detector firing distribution (Extended Data Fig. S5 (c)) as well as detector firing frequencies at low loss (Extended Data Fig. S5 (d)), indicating that unaccounted for coherent errors likely also play a role in the observed logical error rates.

**中文:** 通过在 MCM 期间现象学地额外增加 1% 数据比特丢失（“Sim B”），可以更好地描述中间轮探测器频率与丢失，见补图 S5(a)、(b)，但会高估早期轮的对应量。这可能由电路中原子缓慢加热、导致丢失随轮数增加来解释。该模型能更好预测逻辑错误率及 Λ^Z 随轮数下降的现象，但仍低估中间探测器触发数分布长尾（S5(c)）和低丢失条件的触发频率（S5(d)），说明未计入的相干错误可能也影响观测逻辑错误率。

**解读（非原文）:** “额外 1%”应读作模型概率增加约 0.01，而不是原丢失率仅乘 1.01。这一调节证明增加损失能解释部分趋势，却不能唯一确定加热是根因。


---


<a id="F009"></a>

<a id="C010"></a>

### 补图 S5：模拟与实验的差距

**Source:** p.18 F009 · [PDF 第 18 页](original.pdf#page=18)

**Placed near:** p.16 [S065](#S065)

![补图 S5：模拟与实验的差距](assets/figS5.png)

**Original:** Extended Data Fig. S5. Comparison of experiment data to simulations. “Sim A” is using an independently benchmarked error model while “Sim B” phenomenologically adds 1% to MCM data qubit loss. Semi-transparent lines are individual datasets, and solid lines are averaged over all of these datasets. (a) Average detector frequency by index for all data without reloads. Note det 8 (det 16) contains 16 (32) detectors per cycle, and the first and last cycles only contain Z detectors. For all other cycles, all X detectors are listed before all Z detectors. Note Sim A appears to underestimate late cycles, while SimB overestimates early cycles - we attribute this to slow atom heating during the circuit. (b) Atom loss by syndrome extraction cycle - a slow increase in loss across bulk rounds again appears which is not captured well by simulation, and we attribute this to slow atom heating. There is significant variation across datasets in both loss and detector frequency indicating slow drifts with time. (c) Bulk detector (detectors in rounds 2 toc−1 indexing from 0) firing distributions. The experimental data has a slightly longer tail than either simulation, indicating correlated errors which we are not currently accounting for (atom heating, coherent errors). (d) Bulk detector firing frequency as a function of measured ancilla loss fraction in that cycle. (e) Comparison of experimental and simulated logical error rates. Sim A underestimates the experimental logical error rates and predicts error suppression with distance with increasing cycles. The addition of extra MCM data qubit loss in Sim B recovers decreased error suppression with increasing cycles, although it still seems to underestimate errors at increased cycles, particularly for the det 16 code.

**中文:** 补图 S5：实验与模拟比较。Sim A 使用独立基准测试误差模型；Sim B 现象学地增加 1% 的 MCM 数据比特丢失。半透明线是独立数据集，实线为其平均。(a) 无再装载数据按索引排列的平均探测频率。det 8、det 16 每轮分别有 16、32 个探测器，首末轮只有 Z 探测器，其他轮先列全部 X、后列全部 Z。Sim A 似乎低估后期轮，Sim B 高估早期轮；作者将其归因于电路中缓慢加热。(b) 按综合征提取轮数统计丢失：中间轮仍出现模拟未能很好描述的缓慢上升，作者归因于加热。不同数据集丢失及探测频率显著变化，表明存在慢漂移。(c) 中间轮探测器触发分布；以 0 起算的第 2 至 c−1 轮为中间轮。实验比两种模拟都有略长尾部，提示未纳入的相关错误，如加热、相干错误。(d) 中间轮探测频率与该轮测得的辅助原子丢失比例关系。(e) 实验和模拟逻辑错误率比较。Sim A 低估实验逻辑错误率，并预测轮数增加后仍有随码距抑错。Sim B 额外 MCM 数据比特丢失使码距抑错随轮数减弱的现象得到恢复，但似乎仍低估较多轮时的错误，尤其是 det 16。

**解读（非原文）:** 同时检查均值、长尾、随轮趋势与 LER，才是完整模型检验。图 S5(e) 图内 d_X/d_Z 标注与正文参数次序相反；本阅读版统一按正文和式 S3–S6 的 d_X=(4,6)、d_Z=(3,4) 解释，并保留原图。


---


<a id="S066"></a>

**Source:** p.16 S066 · [PDF 第 16 页](original.pdf#page=16)

**Original:** We note that the individual datasets shown in Extended Data Fig. S5(a) and (b) show significant variation in detector frequency and loss. The origins are currently unclear; however, possible explanations include drifting commensurability between the imaging cavity and tweezer arrays causing atom heating and loss as well as calibration timing.

**中文:** 补图 S5(a)、(b) 中各独立数据集的探测器频率与丢失差异显著。目前原因尚不清楚；可能解释包括成像腔与光镊阵列的匹配关系漂移引起加热和丢失，以及校准时机的影响。

**解读（非原文）:** 作者明确说根因不清楚。解读应保留这种不确定性；交错运行可减轻慢漂移对两种码比较的影响，但无法修复漂移本身。


---


<a id="S067"></a>

**Source:** p.16,17 S067 · [PDF 第 16 页](original.pdf#page=16)

**Original:** We explore the contributions to our observed LERs by simulating these codes using the parameters in Table S1, and scaling each parameter individually to get partial gradients to the full LER. To do this, we simulated the LER for the full noise model, except one of the parameters is scaled down to zero (LER 0), and then we simulate the LER again with that parameter scaled by a factor f (LER f). Then, to first order, we can approximate the gradient to the LER for each parameter with ∆LER = (LER f −LER 0)/f. The results of the partial gradients are categorized as in Table S1, and are depicted in Fig. 3(c) of the main text for the gradient range (0, 1) (i.e.f= 1), with simulations using 100,000 shots.

**中文:** 我们使用表 S1 参数模拟这些码，并逐个缩放参数以获得完整逻辑错误率的偏梯度，从而研究各项对观测 LER 的贡献。具体地，先把某参数降至零，模拟完整噪声模型的逻辑错误率 LER₀；再把该参数缩放到原值的 f 倍，得到 LER_f。于是可在一阶近似下用 ΔLER=(LER_f−LER₀)/f 估计该参数的梯度。结果按表 S1 分类，正文图 3(c) 展示区间 (0,1)，即 f=1 的结果，使用 100,000 次模拟采样。

**解读（非原文）:** f=1 时是从零到标称参数的有限差分，而非严格局部微分。逻辑失败对多种噪声共同作用，图条形不满足线性可加性。


---


<a id="sec-suppdata"></a>

## SVII 补充数据


<a id="S068"></a>

**Source:** p.17 S068 · [PDF 第 17 页](original.pdf#page=17)

**Original:** For completeness, we include here the data for the detector probability of the det 8 toric code up to 90 cycles with SZ reloading (Extended Data Fig. S6).

**中文:** 为完整起见，这里提供 det 8 环面码在带 SZ 再装载条件下最多 90 轮的探测器概率数据，见补图 S6。

**解读（非原文）:** 这是 90 轮硬件稳态的直接佐证；仍应和图 3 的解码逻辑性能一起看，不能仅凭探测器平稳证明信息被无误保护。


---


<a id="F010"></a>

<a id="C011"></a>

### 补图 S6：det 8 的 90 轮探测概率

**Source:** p.19 F010 · [PDF 第 19 页](original.pdf#page=19)

**Placed near:** p.17 [S068](#S068)

![补图 S6：det 8 的 90 轮探测概率](assets/figS6.png)

**Original:** Extended Data Fig. S6. A det 8 toric code detection probability over 90 consecutive syndrome extraction cycles with SZ reloading every 10th cycle. The missing atom fraction is shown in shades.

**中文:** 补图 S6：det 8 环面码在每第 10 轮重新装载 SZ 的条件下，连续 90 轮综合征提取的探测概率。原子缺失比例用阴影表示。

**解读（非原文）:** 竖带处可见周期性扰动，但总体基线未持续漂移，支持原子供给与复位机制可保持工作状态。


---


<a id="S069"></a>

**Source:** p.17 S069 · [PDF 第 17 页](original.pdf#page=17)

**Original:** In Extended Data Fig. S7, we break down the Zlogical error rates for the six individual datasets comprising Fig. 3 of the main text up to 8 cycles without reload. These itemized runs confirm that the observed logical error suppression of the det 16 code over the det 8 code remains persistent against experimental drift.

**中文:** 补图 S7 将正文图 3 中无再装载、最多 8 轮的 Z 型逻辑错误率，按六组独立数据分别展示。这些分项运行确认：尽管存在实验漂移，det 16 相对 det 8 的逻辑抑错仍然持续存在。

**解读（非原文）:** 原图各点存在误差条与慢漂移；“持续”是指短程数据集的总体比较，而非长期 90 轮仍持续获得抑错因子大于 1。


---


<a id="F011"></a>

<a id="C012"></a>

### 补图 S7：六组独立数据

**Source:** p.19 F011 · [PDF 第 19 页](original.pdf#page=19)

**Placed near:** p.17 [S069](#S069)

![补图 S7：六组独立数据](assets/figS7.png)

**Original:** Extended Data Fig. S7.ZLogical error rates for the six individual datasets used in the demonstration of logical error suppression without atom reload. The number of shots per point and duration of each dataset is indicated in the sub-figures. While slow fluctuations of the experiment affect the logical error rates, we consistently see logical error rates for the det 16 code (d X = 6) at or below that of the det 8 code (d X = 4).

**中文:** 补图 S7：用于无原子再装载逻辑抑错演示的六组独立数据的 Z 型逻辑错误率。各子图注明每点实验次数与该数据集持续时间。尽管慢波动影响逻辑错误率，det 16（d_X=6）的逻辑错误率始终不高于 det 8（d_X=4）。

**解读（非原文）:** 读图应结合各点误差条；个别点可能有中心值交叉。总趋势支持短程码距改善，但不能排除统计不确定度和时间漂移。


---


<a id="sec-references"></a>

## 参考文献（原 PDF p.9–10）


<a id="R001"></a>

**Source:** p.9 R001 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [1] M. Norcia, H. Kim, W. Cairncross, M. Stone, A. Ryou, M. Jaffe, M. Brown,et al., Iterative assembly of 171 yb atom arrays with cavity-enhanced optical lattices, PRX Quantum5, 030316 (2024).

**中文:** [1] 题名译文：用腔增强光晶格迭代组装 ¹⁷¹Yb 原子阵列。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R002"></a>

**Source:** p.9 R002 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [2] R. Tao, M. Ammenwerth, F. Gyger, I. Bloch, and J. Zeiher, High-fidelity detection of large-scale atom arrays in an optical lattice, Physical Review Letters133, 013401 (2024).

**中文:** [2] 题名译文：光晶格中大规模原子阵列的高保真探测。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R003"></a>

**Source:** p.9 R003 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [3] H. J. Manetsch, G. Nomura, E. Bataille, X. Lv, K. H. Leung, and M. Endres, A tweezer array with 6,100 highly coherent atomic qubits, Nature647, 60 (2025).

**中文:** [3] 题名译文：具有 6,100 个高相干原子量子比特的光镊阵列。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R004"></a>

**Source:** p.9 R004 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [4] R. Lin, H.-S. Zhong, Y. Li, Z.-R. Zhao, L.-T. Zheng, T.-R. Hu, H.-M. Wu, Z. Wu, W.-J. Ma, Y. Gao,et al., Ai-enabled parallel assembly of thousands of defect-free neutral atom arrays, Physical Review Letters135, 060602 (2025).

**中文:** [4] 题名译文：人工智能辅助并行组装数千个无缺陷中性原子阵列。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R005"></a>

**Source:** p.9 R005 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [5] N.-C. Chiu, E. C. Trapp, J. Guo, M. H. Abobeih, L. M. Stewart, S. Hollerith, P. L. Stroganov, M. Kalinowski, A. A. Geim, S. J. Evered,et al., Continuous operation of a coherent 3,000-qubit system, Nature646, 1075 (2025).

**中文:** [5] 题名译文：相干 3,000 量子比特系统的持续运行。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R006"></a>

**Source:** p.9 R006 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [6] J. A. Muniz, M. Stone, D. T. Stack, M. Jaffe, J. M. Kindem,et al., High-fidelity universal gates in the 171Yb ground-state nuclear-spin qubit, PRX Quantum6, 020334 (2025).

**中文:** [6] 题名译文：¹⁷¹Yb 基态核自旋量子比特上的高保真通用门。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R007"></a>

**Source:** p.9 R007 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [7] R. B.-S. Tsai, X. Sun, A. L. Shaw, R. Finkelstein, and M. Endres, Benchmarking and linear response modeling of highfidelity Rydberg gates (2024), arXiv:2407.20184.

**中文:** [7] 题名译文：高保真 Rydberg 门的基准测试与线性响应建模。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R008"></a>

**Source:** p.9 R008 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [8] M. Peper, Y. Li, D. Y. Knapp, M. Bileska, S. Ma, G. Liu, P. Peng, B. Zhang, S. P. Horvath, A. P. Burgers, and J. D. Thompson, Spectroscopy and modeling of 171Yb rydberg states for high-fidelity two-qubit gates, Phys. Rev. X15, 011009 (2025).

**中文:** [8] 题名译文：面向高保真双比特门的 ¹⁷¹Yb Rydberg 态光谱与建模。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R009"></a>

**Source:** p.9 R009 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [9] A. Senoo, A. Baumgartner, J. W. Lis, G. M. Vaidya, Z. Zeng, G. Giudici, H. Pichler, and A. M. Kaufman, High-fidelity entanglement and coherent multi-qubit mapping in an atom array, arXiv preprint arXiv:2506.13632 (2025).

**中文:** [9] 题名译文：原子阵列中的高保真纠缠与相干多比特映射。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R010"></a>

**Source:** p.9 R010 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [10] S. J. Evered, M. Xu, S. H. Li, A. A. Geim, J. Ataides, M. Kalinowski, D. Bluvstein, N. Maskara, C. Kokail, M. Greiner, et al., High-fidelity entangling gates and nonlocal circuits with neutral atoms, arXiv preprint arXiv:2604.25987 (2026).

**中文:** [10] 题名译文：中性原子的高保真纠缠门与非局域电路。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R011"></a>

**Source:** p.9 R011 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [11] D. Bluvstein, H. Levine, G. Semeghini, T. T. Wang, S. Ebadi, M. Kalinowski, A. Keesling, N. Maskara, H. Pichler, M. Greiner,et al., A quantum processor based on coherent transport of entangled atom arrays, Nature604, 451 (2022).

**中文:** [11] 题名译文：基于纠缠原子阵列相干输运的量子处理器。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R012"></a>

**Source:** p.9 R012 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [12] B. W. Reichardt, A. Paetznick, D. Aasen, I. Basov, J. M. Bello-Rivas,et al., Logical computation demonstrated with a neutral atom quantum processor, arXiv preprint arXiv:2411.11822 (2024).

**中文:** [12] 题名译文：用中性原子量子处理器演示逻辑计算。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R013"></a>

**Source:** p.9 R013 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [13] R. Chinnarasu, C. Poole, L. Phuttitarn, A. Noori, T. Graham, S. Coppersmith, A. Balantekin, and M. Saffman, Variational simulation of the lipkin-meshkov-glick model on a neutral atom quantum computer, PRX Quantum6, 020350 (2025).

**中文:** [13] 题名译文：中性原子量子计算机上 Lipkin–Meshkov–Glick 模型的变分模拟。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R014"></a>

**Source:** p.9 R014 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [14] C. Zhao, C. Duckering, A. Gu, N. Maskara, and H. Zhou, Towards ultra-high-rate quantum error correction with reconfigurable atom arrays, arXiv preprint arXiv:2604.16209 (2026).

**中文:** [14] 题名译文：走向基于可重构原子阵列的超高编码率量子纠错。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R015"></a>

**Source:** p.9 R015 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [15] Q. Xu, H. Zhou, G. Zheng, D. Bluvstein, J. P. B. Ataides, M. D. Lukin, and L. Jiang, Fast and parallelizable logical computation with homological product codes, Physical Review X15, 021065 (2025).

**中文:** [15] 题名译文：基于同调积码的快速且可并行逻辑计算。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R016"></a>

**Source:** p.9 R016 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [16] W. Yang, J. Chadwick, M. H. Teo, J. Viszlai, and F. Chong, Spacetime-efficient and hardware-compatible complex quantum logic units in qldpc codes, arXiv preprint arXiv:2602.14273 (2026).

**中文:** [16] 题名译文：qLDPC 码中具有时空效率且兼容硬件的复杂量子逻辑单元。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R017"></a>

**Source:** p.9 R017 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [17] P. Webster, L. Berent, O. Chandra, E. T. Hockings, N. Baspin, F. Thomsen, S. C. Smith, and L. Z. Cohen, The pinnacle architecture: Reducing the cost of breaking rsa-2048 to 100 000 physical qubits using quantum ldpc codes, arXiv preprint arXiv:2602.11457 (2026).

**中文:** [17] 题名译文：Pinnacle 架构：使用量子 LDPC 码将破解 RSA-2048 的成本降至 100,000 个物理比特。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R018"></a>

**Source:** p.9 R018 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [18] D. Aasen, J. Haah, M. B. Hastings, and Z. Wang, Geometrically enhanced topological quantum codes (2025), arXiv:2505.10403 [quant-ph].

**中文:** [18] 题名译文：几何增强的拓扑量子码。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R019"></a>

**Source:** p.9 R019 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [19] H. Bomb´ ın, Single-shot fault-tolerant quantum error correction, Physical Review X5, 031043 (2015).

**中文:** [19] 题名译文：单次测量式容错量子纠错。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R020"></a>

**Source:** p.9 R020 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [20] M. Cain, D. Bluvstein, C. Zhao, S. Gu, N. Maskara, M. Kalinowski, A. A. Geim, A. Kubica, M. D. Lukin, and H. Zhou, Fast correlated decoding of transversal logical algorithms, arXiv preprint arXiv:2505.13587 (2025).

**中文:** [20] 题名译文：横向逻辑算法的快速相关解码。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R021"></a>

**Source:** p.9 R021 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [21] S. Sunami, A. Goban, and H. Yamasaki, Transversal surface-code game powered by neutral atoms, arXiv preprint arXiv:2506.18979 (2025).

**中文:** [21] 题名译文：中性原子驱动的横向表面码游戏。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R022"></a>

**Source:** p.9 R022 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [22] H. Zhou, C. Zhao, M. Cain, D. Bluvstein, N. Maskara, C. Duckering, H.-Y. Hu, S.-T. Wang, A. Kubica, and M. D. Lukin, Low-overhead transversal fault tolerance for universal quantum computation, Nature646, 303 (2025).

**中文:** [22] 题名译文：用于通用量子计算的低开销横向容错。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R023"></a>

**Source:** p.9 R023 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [23] D. Bluvstein, S. J. Evered, A. A. Geim, S. H. Li, H. Zhou, T. Manovitz,et al., Logical quantum processor based on reconfigurable atom arrays, Nature626, 58 (2024).

**中文:** [23] 题名译文：基于可重构原子阵列的逻辑量子处理器。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R024"></a>

**Source:** p.9 R024 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [24] B. Zhang, G. Liu, G. Bornet, S. P. Horvath, P. Peng, S. Ma, S. Huang, S. Puri, and J. D. Thompson, Leveraging erasure errors in logical qubits with metastable 171yb atoms, arXiv preprint arXiv:2506.13724 (2025).

**中文:** [24] 题名译文：利用亚稳态 ¹⁷¹Yb 原子逻辑比特中的擦除错误。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R025"></a>

**Source:** p.9 R025 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [25] D. Bluvstein, A. A. Geim, S. H. Li, S. J. Evered, J. P. Bonilla Ataides, G. Baranes, A. Gu, T. Manovitz, M. Xu, M. Kalinowski,et al., A fault-tolerant neutral-atom architecture for universal quantum computation, Nature649, 39 (2026).

**中文:** [25] 题名译文：用于通用量子计算的容错中性原子架构。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R026"></a>

**Source:** p.9 R026 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [26] O. Lib, H. Timme, M. Ammenwerth, F. Gyger, R. Tao, S. Sun, I. Bloch, and J. Zeiher, Velocity-enabled quantum computing with neutral atoms, arXiv preprint arXiv:2603.15561 (2026).

**中文:** [26] 题名译文：速度赋能的中性原子量子计算。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R027"></a>

**Source:** p.9 R027 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [27] D. Gottesman, Stabilizer codes and quantum error correction (1997), arXiv:quant-ph/9705052 [quant-ph].

**中文:** [27] 题名译文：稳定子码与量子纠错。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R028"></a>

**Source:** p.9 R028 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [28] G. Q. AI and collaborators, Suppressing quantum errors by scaling a surface code logical qubit, Nature614, 676 (2023).

**中文:** [28] 题名译文：通过扩展表面码逻辑比特抑制量子错误。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R029"></a>

**Source:** p.9 R029 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [29] G. Q. AI and collaborators, Quantum error correction below the surface code threshold, Nature638, 920 (2025).

**中文:** [29] 题名译文：低于表面码阈值的量子纠错。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R030"></a>

**Source:** p.9 R030 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [30] A. Eickbusch, M. McEwen, V. Sivak, A. Bourassa, J. Atalaya, J. Claes, D. Kafri, C. Gidney, C. W. Warren, J. Gross, et al., Demonstration of dynamic surface codes, Nature Physics , 1 (2025).

**中文:** [30] 题名译文：动态表面码的演示。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R031"></a>

**Source:** p.9 R031 · [PDF 第 9 页](original.pdf#page=9)

**Original:** [31] N. Lacroix, A. Bourassa, F. J. Heras, L. M. Zhang, J. Bausch, A. W. Senior, T. Edlich, N. Shutty, V. Sivak, A. Bengtsson, et al., Scaling and logic in the colour code on a superconducting quantum processor, Nature645, 614 (2025).

**中文:** [31] 题名译文：超导量子处理器上颜色码的扩展与逻辑操作。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R032"></a>

**Source:** p.10 R032 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [32] A. Vezvaee, C. Benito, M. Morford-Oberst, A. Bermudez, and D. A. Lidar, Surface code scaling on heavy-hex superconducting quantum processors, arXiv preprint arXiv:2510.18847 (2025).

**中文:** [32] 题名译文：重六边形超导量子处理器上的表面码扩展。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R033"></a>

**Source:** p.10 R033 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [33] S. Dasu, M. DeCross, A. Y. Guo, A. Lavasani, J. Behrends, A. Benhemou, Y.-H. Chen, K. Mayer, C. N. Self, S. Simsek, et al., Computing with many encoded logical qubits beyond break-even, arXiv preprint arXiv:2602.22211 (2026).

**中文:** [33] 题名译文：使用多个编码逻辑量子比特、超越盈亏平衡点的计算。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R034"></a>

**Source:** p.10 R034 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [34] M. A. Norcia, W. B. Cairncross, H. Kim,et al., Mid-circuit qubit measurement and rearrangement in a 171Yb atomic array, Phys. Rev. X13, 041034 (2023).

**中文:** [34] 题名译文：¹⁷¹Yb 原子阵列中的电路中途量子比特测量与重排。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R035"></a>

**Source:** p.10 R035 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [35] Y. Li, Y. Bao, M. Peper, C. Li, and J. Thompson, Fast, continuous and coherent atom replacement in a neutral atom qubit array (2025), arXiv preprint arXiv:2506.15633.

**中文:** [35] 题名译文：中性原子量子比特阵列中的快速、连续、相干原子替换。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R036"></a>

**Source:** p.10 R036 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [36] K. Singh, C. Bradley, S. Anand, V. Ramesh, R. White, and H. Bernien, Mid-circuit correction of correlated phase errors using an array of spectator qubits, Science380, 1265 (2023).

**中文:** [36] 题名译文：用旁观者量子比特阵列在电路中途纠正相关相位错误。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R037"></a>

**Source:** p.10 R037 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [37] F. Gyger, M. Ammenwerth, R. Tao, H. Timme, S. Snigirev, I. Bloch, and J. Zeiher, Continuous operation of large-scale atom arrays in optical lattices, Physical Review Research6, 033104 (2024).

**中文:** [37] 题名译文：光晶格中大规模原子阵列的持续运行。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R038"></a>

**Source:** p.10 R038 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [38] J. Muniz, D. Crow, H. Kim, J. Kindem, W. Cairncross, A. Ryou, T. Bohdanowicz, C.-A. Chen, Y. Ji, A. Jones,et al., Repeated ancilla reuse for logical computation on a neutral atom quantum computer, Physical Review X15, 041040 (2025).

**中文:** [38] 题名译文：中性原子量子计算机中用于逻辑计算的反复辅助比特复用。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R039"></a>

**Source:** p.10 R039 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [39] A. Kitaev, Fault-tolerant quantum computation by anyons, Annals of Physics303, 2 (2003).

**中文:** [39] 题名译文：利用任意子实现容错量子计算。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R040"></a>

**Source:** p.10 R040 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [40] E. Dennis, A. Kitaev, A. Landahl, and J. Preskill, Topological quantum memory, Journal of Mathematical Physics43, 4452 (2002), https://pubs.aip.org/aip/jmp/article-pdf/43/9/4452/19183135/4452 1 online.pdf.

**中文:** [40] 题名译文：拓扑量子存储。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R041"></a>

**Source:** p.10 R041 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [41] G. Duclos-Cianci and D. Poulin, Fast decoders for topological quantum codes, Phys. Rev. Lett.104, 050504 (2010).

**中文:** [41] 题名译文：拓扑量子码的快速解码器。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R042"></a>

**Source:** p.10 R042 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [42] D. Horsman, A. G. Fowler, S. Devitt, and R. V. Meter, Surface code quantum computing by lattice surgery, New Journal of Physics14, 123011 (2012).

**中文:** [42] 题名译文：通过晶格手术进行表面码量子计算。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R043"></a>

**Source:** p.10 R043 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [43] A. G. Fowler, M. Mariantoni, J. M. Martinis, and A. N. Cleland, Surface codes: Towards practical large-scale quantum computation, Phys. Rev. A86, 032324 (2012).

**中文:** [43] 题名译文：表面码：迈向实用的大规模量子计算。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R044"></a>

**Source:** p.10 R044 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [44] M. B. Hastings, J. Haah, and R. O’Donnell, Fiber bundle codes: breaking the n1/2 polylog(n) barrier for quantum ldpc codes, inProceedings of the 53rd Annual ACM SIGACT Symposium on Theory of Computing, STOC 2021 (Association for Computing Machinery, New York, NY, USA, 2021) p. 1276–1288.

**中文:** [44] 题名译文：纤维丛码：突破量子 LDPC 码的 n^(1/2) polylog(n) 障碍。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R045"></a>

**Source:** p.10 R045 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [45] M. N. H. Chow, V. Buchemmavari, S. Omanakuttan, B. J. Little, S. Pandey, I. H. Deutsch, and Y.-Y. Jau, Circuit-based leakage-to-erasure conversion in a neutral-atom quantum processor, PRX Quantum5, 040343 (2024).

**中文:** [45] 题名译文：中性原子量子处理器中基于电路的泄漏到擦除转换。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R046"></a>

**Source:** p.10 R046 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [46] P. Liu, S. J. S. Tan, E. Huang, U. A. Acar, H. Zhou, and C. Zhao, Achieving optimal-distance atom-loss correction via pauli envelope (2026), arXiv:2603.04156 [quant-ph].

**中文:** [46] 题名译文：通过 Pauli 包络实现最优距离的原子丢失纠错（保留本 PDF 所引版本题名）。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R047"></a>

**Source:** p.10 R047 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [47] A. G. Fowler, D. Sank, J. Kelly, R. Barends, and J. M. Martinis, Scalable extraction of error models from the output of error detection circuits, arXiv preprint arXiv:1405.1454 (2014).

**中文:** [47] 题名译文：从错误探测电路输出中可扩展地提取错误模型。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R048"></a>

**Source:** p.10 R048 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [48] I. Hesner, B. Het´ enyi, and J. R. Wootton, Using detector likelihood for benchmarking quantum error correction (2024), arXiv:2408.02082 [quant-ph].

**中文:** [48] 题名译文：使用探测器似然对量子纠错进行基准测试。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R049"></a>

**Source:** p.10 R049 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [49] Y. Wu, S. Kolkowitz, S. Puri, and J. D. Thompson, Erasure conversion for fault-tolerant quantum computing in alkaline earth rydberg atom arrays, Nature Communications13, 4657 (2022).

**中文:** [49] 题名译文：碱土 Rydberg 原子阵列容错量子计算中的擦除转换。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R050"></a>

**Source:** p.10 R050 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [50] A. G. Fowler, Optimal complexity correction of correlated errors in the surface code (2013), arXiv:1310.0863 [quant-ph].

**中文:** [50] 题名译文：表面码中相关错误的最优复杂度纠正。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R051"></a>

**Source:** p.10 R051 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [51] O. Higgott and C. Gidney, Sparse Blossom: correcting a million errors per core second with minimum-weight matching, Quantum9, 1600 (2025).

**中文:** [51] 题名译文：Sparse Blossom：用最小权匹配实现每核每秒纠正百万错误。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R052"></a>

**Source:** p.10 R052 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [52] C. Gidney, Stim: a fast stabilizer circuit simulator, Quantum5, 497 (2021).

**中文:** [52] 题名译文：Stim：快速稳定子电路模拟器。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R053"></a>

**Source:** p.10 R053 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [53] P.-J. H. Derks, A. Townsend-Teague, A. G. Burchards, and J. Eisert, Designing fault-tolerant circuits using detector error models, Quantum9, 1905 (2025).

**中文:** [53] 题名译文：使用探测器错误模型设计容错电路。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R054"></a>

**Source:** p.10 R054 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [54] T. M. Stace, S. D. Barrett, and A. C. Doherty, Thresholds for topological codes in the presence of loss, Physical review letters102, 200501 (2009).

**中文:** [54] 题名译文：存在丢失时拓扑码的阈值。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R055"></a>

**Source:** p.10 R055 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [55] S. D. Barrett and T. M. Stace, Fault tolerant quantum computation with very high threshold for loss errors, Phys. Rev. Lett.105, 200502 (2010).

**中文:** [55] 题名译文：对丢失错误具有很高阈值的容错量子计算。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R056"></a>

**Source:** p.10 R056 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [56] K. Barnes, P. Battaglino, B. J. Bloom, K. Cassella, R. Coxe, N. Crisosto, J. P. King, S. S. Kondov, K. Kotru, S. C. Larsen, et al., Assembly and coherent control of a register of nuclear spin qubits, Nature Communications13, 2779 (2022).

**中文:** [56] 题名译文：核自旋量子比特寄存器的组装与相干控制。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R057"></a>

**Source:** p.10 R057 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [57] J. A. Jones, Designing short robust not gates for quantum computation, Phys. Rev. A87, 052317 (2013).

**中文:** [57] 题名译文：为量子计算设计短且鲁棒的 NOT 门。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R058"></a>

**Source:** p.10 R058 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [58] G. Baranes, M. Cain, J. Ataides, D. Bluvstein, J. Sinclair, V. Vuletic, H. Zhou, and M. D. Lukin, Leveraging atom loss errors in fault tolerant quantum algorithms, arXiv preprint arXiv:2502.20558 (2025).

**中文:** [58] 题名译文：在容错量子算法中利用原子丢失错误。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R059"></a>

**Source:** p.10 R059 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [59] T. M¨ uller, T. Alexander, M. E. Beverland, M. B¨ uhler, B. R. Johnson, T. Maurer, and D. Vandeth, Improved belief propagation is sufficient for real-time decoding of quantum memory (2025), arXiv:2506.01779 [quant-ph].

**中文:** [59] 题名译文：改进的置信传播足以实现量子存储实时解码。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R060"></a>

**Source:** p.10 R060 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [60] A. Hashim, L. B. Nguyen, N. Goss, B. Marinelli, R. K. Naik, H. Mitchell, D. I. Santiago, T. Tomesh, M. Ippoliti, M. Kliesch, I. Roth, R. Harper, S. T. Flammia, J. J. Wallman, J. Emerson, I. Hincks, C. Granade, J. Combes, and I. Siddiqi, A practical introduction to benchmarking and characterization of quantum computers, PRX Quantum6, 030202 (2025).

**中文:** [60] 题名译文：量子计算机基准测试与表征实用导论。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R061"></a>

**Source:** p.10 R061 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [61] M. A. Nielsen, A simple formula for the average gate fidelity of a quantum dynamical operation, Phys. Lett. A303, 249 (2002).

**中文:** [61] 题名译文：量子动力学操作平均门保真度的简单公式。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


<a id="R062"></a>

**Source:** p.10 R062 · [PDF 第 10 页](original.pdf#page=10)

**Original:** [62] B. Clader, C. J. Trout, J. P. Barnes, K. Schultz, G. Quiroz, and P. Titum, Impact of correlations and heavy tails on quantum error correction, Physical Review A103, 052428 (2021).

**中文:** [62] 题名译文：关联与重尾对量子纠错的影响。作者、期刊、卷页、年份及标识符见同条英文书目信息，按原文保留。


---


## 术语表

| English | 中文 | 注释 |
|---|---|---|
| syndrome extraction | 综合征提取 | 稳定子错误信息 |
| detector | 探测器 | 通常为跨轮综合征差分 |
| toric / twisted toric code | 环面码 / 扭曲环面码 | 周期几何与剪切边界 |
| erasure / leakage / loss | 擦除 / 泄漏 / 丢失 | 已知错误位置、离开计算子空间、原子缺失 |
| gauge qubit | 规范量子比特 | 子系统编码自由度 |
| mid-circuit measurement | 电路中途测量 | MCM |
| reload / replace | 再装载 / 替换补位 | 更新 SZ 库存 / 用库存补 MZ |
| MOT / LZ / SZ / MZ / RZ / IZ | 磁光阱 / 装载区 / 存储区 / 测量区 / 寄存区 / 相互作用区 | 物理功能分区 |
| detector error model | 探测器错误模型 | DEM |
| minimum-weight perfect matching | 最小权完美匹配 | MWPM |
| LER / error per cycle | 逻辑错误率 / 每轮错误率 | 累计指标 / 模型参数 |
| transversal gate | 横向门 | 各物理比特对应执行 |

<a id="critical-notes"></a>

## 阅读提示与相关工作

下文是独立解读；所有观点与推论均不属于论文原文。


# 深度解读与相关工作

本解读依据用户提供的《Quantum error correction with the toric code》v1 的正文及补充材料。正文锚点 S001–S069、图 F001–F011、表 T001 均可在中英对照正文中定位。外部比较以原论文、作者预印本及出版方页面为依据，核验日期为 2026-10-22。下文标注“解读”“推论”或“建议”的内容不属于作者原文。

## 1. 这篇论文最值得记住的贡献

**它把可持续补原子的硬件链路真正嵌入了重复量子纠错存储电路。** 原子不是可以无限重复使用的完美容器：计算会加热，测量与纠缠门会丢失原子，备用库存也会耗尽。本文在编码信息继续存在时，轮流测量、冷却、复位和替换承载它的原子，并不断从 MOT 补充新原子。因此，逻辑信息的寿命可以与具体物理原子的寿命分离。[正文 p.1–4，S004–S005、S009–S020，图 1–2]

但它的三个实验结论应分开陈述。

| 实验 | 直接结果 | 证据边界 |
|---|---|---|
| 短程扭曲环面码存储 | 4、6、8 轮时较大码整体更好；4 轮 Z 型抑错因子 1.9±0.1 | 只比较两个尺寸；噪声有边界与时间依赖 |
| 长程扭曲环面码存储 | det 8 最多 90 轮，det 16 最多 70 轮；每 10 轮补 SZ | Z 型每轮率 0.63±0.03% 与 0.64±0.04%，未显示长期码距收益 |
| 长时间重复码 | d=7 拟合特征寿命 225±33 秒，底层原子 1/e 存活 10.5/15.6 秒 | 实际电路约一分钟；重复码只保护一个方向；物理基线是原子存活 |

这使本文成为“持续运行能力得到系统集成验证”的重要工作；称其已全面证明可扩展通用容错计算，则超出了数据。[p.5–7，S026–S033，图 3–4]

## 2. 从基础概念理解实验闭环

### 为什么测量一些原子，不会把存储信息全部读出来？

量子纠错不测量未知逻辑态本身，而测量与逻辑信息兼容的稳定子。例如一片 Z 校验对应若干数据比特 Z 的乘积，读出其奇偶性。辅助比特把这个奇偶性带到测量区；单独的数据振幅无需暴露。若读出相邻轮综合征 s_t 与 s_(t−1)，通常通过差分 D_t=s_t XOR s_(t−1) 检测新故障。稳定子读出仍可能出错，因此解码要利用完整时空记录。[p.1、3–5，S003、S016–S018、S023–S024]

### 为什么要交换数据和辅助原子的角色？

如果某个数据原子从头到尾只做数据，它会一直承受门操作与搬运加热；它丢失后也可能连续多轮不被直接检查。把交换编译进提取电路后，旧数据载体变成下一批可测辅助，新载体接续数据角色。每个物理原子大致两轮就被测量、冷却、复位，必要时替换。量子信息继续以编码形式存在；这既不是克隆，也不是凭空找回丢失原子的态。[p.3、14，S017、F007]

### 原子补给如何持续？

原子供应链是 **MOT → LZ → SZ → 工作阵列**。MOT 是持续原子源，LZ 完成单原子装载准备，SZ 是近场库存，MZ 中缺失的已测原子从库存补位。MOT 装载与部分输运可以和计算并行；成像、光辅助碰撞、重排仍有实际耗时，也会引入额外相位扰动。因此“持续”表示不用因物理载体耗尽而终止，不表示每一步无噪声。[p.3–5、11–12，S011、S020–S022、S034–S037]

## 3. 扭曲环面码到底是什么

普通环面码把方格对边周期相接。本文把一方向边界的识别加上纵向偏移，用行向量生成矩阵 M=[[a,b],[0,c]] 表示。周期向量是 (a,b) 与 (0,c)，并非要求在真实空间制作弯曲表面。局部每个稳定子仍是四体，但平面硬件映射中的跨边界连接需要灵活搬运。[p.3、11–13，S012–S016、S041–S047]

| 参数 | det 8 | det 16 |
|---|---|---|
| M | [[1,2],[0,8]] | [[1,3],[0,16]] |
| det M | 8 | 16 |
| 数据比特 n=2 det M | 16 | 32 |
| 辅助比特 | 16 | 32 |
| 总工作比特 | 32 | 64 |
| 被探测逻辑比特的 (d_X,d_Z) | (4,3) | (6,4) |
| 保证可纠正普通 X 错误权重 | 1 | 2 |
| 保证可纠正普通 Z 错误权重 | 1 | 1 |

为什么 Z 型存储获益更多？Z 读出被 X 错误翻转，因此其保护看 d_X：4→6，使保证可纠错数由 1→2。X 读出看 d_Z：3→4，保证可纠错数仍为 1。这解释了本文短程 Z 型抑错比 X 型明显的结构性原因，但实际数值还取决于噪声偏置与提取电路。[p.3，S016；此因果解释为根据码参数的解读]

两种原始环面码编码两个逻辑比特；作者只把其中一个当受保护的信息，把另一个当规范自由度。一次 Z 型存储实验测量两个不同自由度的 Z 型算符，利用晶格自对偶性得到互补 X 型存储表现。**这里没有同时测量同一量子比特的 X 与 Z。** [p.3、5，S015、S023]

### 普通错误与擦除有什么区别？

普通 Pauli 错误既不知道位置，也不知道类型；距离 d 的码通常保证纠正 floor[(d−1)/2] 个。理想擦除已知错误位置，最多保证纠正 d−1 个。在同一理想码级模型中，混合错误常用的充分条件可写成 2t+e<d，其中 t 为未知 Pauli 错误数、e 为已知位置擦除数；这是背景解释，不能直接作为本文电路级保证。

本文的丢失不是完全理想擦除：测量时知道哪个原子不在，却不知道它在此前哪个 CZ 前丢失。缺失的相互作用能在搭档上留下错误，并跨多个时刻关联。因此“可检测丢失”非常有价值，但不足以自动得到理想擦除全部优势。[p.12、15，S049–S054]

## 4. 怎样正确读图 3 与每轮错误率

作者使用的模型是：

`LER(c) = [1 − (1 − 2ε)^c] / 2`。

若每轮以概率 ε 独立翻转一个逻辑读出位，c 轮后最终错误等于发生奇数次翻转的概率；偶数次翻转会抵消，因此不是简单的 cε，也不是“一次都不出错”的生存概率。定义读出偏置 B_c=1−2LER(c)，则 B_c=(1−2ε)^c，反解得到：

`ε = [1 − (1 − 2LER(c))^(1/c)] / 2`。

这正是从 4 轮点换算等效每轮率的方法。它是基于独立平稳翻转模型的换算，不是对所有瞬时过程的直接测量。[p.5–6，S026–S028、F003；公式推导为解读]

| 情形 | det 8 的 Z 型每轮率 | det 16 的 Z 型每轮率 | 应如何解释 |
|---|---|---|---|
| 无再装载，短程全点拟合 | 0.74±0.01% | 0.56±0.01% | 模型不完全吻合，尤其 det 16 |
| 无再装载，只换算 4 轮点 | 原文未在该段单列其数值 | 0.38±0.02% | 对应 Λ_Z=1.9±0.1，不是上行拟合数值比 |
| 有再装载，长期拟合 | 0.63±0.03% | 0.64±0.04% | 在不确定度内相容，没有长期 Z 型改善证据 |

X 型长期拟合为 3.4±0.3%（det 8）和 3.0±0.2%（det 16），明显高于 Z 型；本文没有给出足够证据宣称这构成与 Z 型同样强的长期码距缩放。

**解读：恒定每轮错误率仍会造成累计信息衰减。** 例如把 ε=0.0063 代入 90 轮模型，得到 LER≈0.34；这是用模型参数计算的示意值，不是另外从图读出的数据点。它解释了为什么“跑了 90 轮”不等于“90 轮后几乎无误”。本文控制的是错误率的稳定性与物理资源更新，仍需更强抑错才能用于深算法。

统计上也要区分：短程每点约 2.35 万或 3.9 万次，长期每点约 660–710 次。两组采集条件与先验模型有所差异，不能仅因长期拟合的 det 8 数值比短程低，就宣布再装载改善了存储质量。[p.5、15，S026、S028、S054]

## 5. 解码方法的亮点与近似

原子丢失时，解码器不是直接丢弃整次实验，而是利用丢失位置更新每次实验的先验错误图。基本流程为：记录丢失标签；估计原子参与各 CZ 时已丢失的概率 L_t；给各搭档紧接门后增加概率 L_t/2 的 Z 错误；给丢失读出增加 50% 错误；再交给 PyMatching。[p.5、15，S024、S049–S054]

优点是可以预计算丢失事件对应的模型更新模板，复用成熟探测器模型与匹配解码器，不必每次重新构造复杂超校验。它连接了特殊物理噪声与通用算法工具。

代价是忽略同一次丢失在连续门之间诱导的相关性；其权重也依赖校准先验。本文没有报告完整在线解码延迟、吞吐量或随码距扩展的端到端反馈测试，因此“解码流程较便宜”不能替代“已验证大规模实时解码”。这不是否定存储实验：离线解码同样可正确评估逻辑错误，但证据层级不同。

一个值得后续研究的方向，是用保持互斥性和时间关联的损失模型，对同一批 bitstring 比较解码性能，并同时测量实际运行耗时。Pauli Envelope 工作正好提供相关理论参照，见下节。

## 6. 模拟与实验为什么对不上

Sim A 完全来自独立校准的随机错误与损失参数，但没有相干错误、原子加热和再装载噪声；对高斯时间过程还采用固定指数率近似。它低估中间轮触发、逻辑错误率和触发分布长尾，并预测长期仍有 Λ_Z>1。实验却在更多轮数下接近 Λ_Z≈1。[p.15–18，S058、S063–S066、F009]

Sim B 增加约 0.01 的 MCM 数据比特丢失概率，改善了中间轮与逻辑错误率预测，却高估早期轮，仍未再现长尾。**解读：这些数据支持“缺失噪声具有时间/相关结构”，但不能唯一确定其根因为原子加热。** 作者也列出腔与光镊匹配漂移、频率漂移、校准时机等可能性。

图 3(c) 的条形定义为“关闭一个噪声项后 LER 的下降”。因为多种故障共同触发逻辑错误，条形通常不可相加；因此它能提示改进顺序，却不是归一化责任分摊。CZ 门的丢失约 0.96%/门，存活后随机错误约 0.4%/门，和各类复位/搬运丢失一起，构成下一步很有针对性的改进对象。[p.6、15–17，S030、S057、S067、T001]

## 7. 与相关工作的关系

下面选择 8 项在概念、硬件、解码或实验标尺上直接相关的工作；这是有针对性的阅读路线，不是完整文献计量综述，也不表示已逐页分析这些文献。

| 工作与已核验来源 | 主要关注点 | 与本文的关系及差别 |
|---|---|---|
| Chow 等，2024，[Circuit-based leakage-to-erasure conversion](https://arxiv.org/abs/2405.10434v3)，PRX Quantum 5,040343；本文 [45] | 在 Cs 平台演示 LDU，将泄漏标记为擦除；SWAP LDU 交换旧数据与辅助载体 | 最直接的电路概念前身：局部载体更新。本文进一步将交换编入多轮拓扑纠错，并接上持续原子供给 |
| Muniz 等，2025，[Repeated ancilla reuse](https://arxiv.org/abs/2506.09936)，PRX 15,041040；本文 [38] | 中途测量、复位和替换；重复码最多 41 轮；逻辑 Bell 态条件制备 | 同平台关键前序。本文推进到扭曲环面码、长期补 SZ 与两种尺寸的逻辑性能比较 |
| Li 等，2025，[Fast, continuous and coherent atom replacement](https://arxiv.org/abs/2506.15633)；本文 [35] | 用亚稳态 ¹⁷¹Yb 隔离装载光，快速持续替换原子 | 解决原子供应与相干兼容；本文把供给过程嵌入真实多比特纠错存储。两者一个用亚稳态，一个用基态核自旋，不能直接移植噪声参数 |
| Chiu 等，2025，[Continuous operation of a coherent 3,000-qubit system](https://www.nature.com/articles/s41586-025-09596-6)；本文 [5] | 大规模原子阵列的持续补给和相干保护 | 大阵列与持续补原子本身已有先例；本文的增量是与重复拓扑纠错综合征及解码性能整合，而非单纯创造“持续运行”概念 |
| Aasen 等，2025，[Geometrically Enhanced Topological Quantum Codes](https://arxiv.org/abs/2505.10403v2)；本文 [18] | 通过旋转/几何识别改进拓扑码资源，讨论逻辑操作 | 是扭曲几何与降低开销的理论背景。本文选择适合具体搬运约束的小码进行硬件验证，未实验证明所有高维推广 |
| Bluvstein 等，Nature 649,39–46 (2026)，[A fault-tolerant neutral-atom architecture](https://www.nature.com/articles/s41586-025-09848-5)；本文 [25] | 表面码短程阈值下性能、擦除感知解码、通用逻辑构件及中途复用 | 重要同路线比较。该文码距比较的四轮表面码实验保留辅助块后读出；不能据此说整篇工作都没有中途复用。本文更集中证明固定工作空间里的连续存储与原子供给 |
| Google Quantum AI，Nature 638,920–926 (2025)，[Quantum error correction below the surface code threshold](https://www.nature.com/articles/s41586-024-08449-y)；本文 [29] | 超导表面码 d=7，0.143±0.003%/轮，码距增 2 的抑错因子 2.14±0.02；另有实时解码实验 | 是更强码距缩放与实时性标尺。平台、连接、循环时间和噪声均不同；不能只比较百分数判胜负，更不能用本文的重复码寿命直接对比其量子存储 break-even |
| Liu 等，2026，[Pauli Envelope v1](https://arxiv.org/abs/2603.04156v1)；本文 [46] | 延迟原子丢失的 Pauli 包络、Mid-SWAP 提取与损失感知解码 | 对本文忽略损失诱导相关性的启发式解码构成直接理论参照。v3 于 2026-10-05 改题为 [Low-Overhead Surface Code with Delayed Atom-Loss Detection via Pauli Envelope](https://arxiv.org/abs/2603.04156v3)；阅读时别当成两篇不同论文 |

推荐阅读顺序为 **Chow → Muniz → 本文 → Pauli Envelope**：从一个比特的载体更新走向持续纠错和更严格解码。若主要关注码距证据，则先读本文 S006、S026–S028，再对照 Google 和 Bluvstein；若主要关注硬件供应链，则读 Li、Chiu，再回到本文补图 S1。

补充支线：Zhang 等的 [Leveraging erasure errors in logical qubits with metastable ¹⁷¹Yb atoms](https://arxiv.org/abs/2506.13724)（本文 [24]）展示了利用擦除偏置与中途擦除检查的编码/逻辑传态，可帮助理解“已知错误位置本身就是纠错资源”。它与本文基态量子比特及延迟丢失检测的噪声条件不同。

## 8. 我对论文的判断与下一步实验建议

**最强证据**是硬件消融：不交换则数据原子失效，不补 SZ 则库存耗尽；加入对应机制后探测器统计保持稳态。其次是短程交错采集的大样本码距比较，以及信息跨物理载体更新的长时间重复码实验。[图 2–4，S019–S031]

**最需要保留的判断**是规模扩展：只有两种不对称小码；较大码的长期优势没有显现；独立标定模型尚不能解释实验；许多误差具有漂移、加热或相干结构。因此，短程 Λ>1 是鼓舞性证据，不能替代更多码距、更多轮数与更完整噪声模型的共同验证。[S027、S063–S066]

以下为读者建议，未在本文中完成：

1. 增加第三种及更大码距，并在相同长期稳态窗口比较，分别报告两个逻辑方向，避免首尾边界主导结论。
2. 对同一电路随机交错是否执行一次再装载，单独估计其对相位、触发长尾及逻辑错误的因果影响。
3. 在相同数据上比较现有启发式与保持损失时间相关性的解码器，报告错误率、吞吐量及最坏延迟。
4. 独立测量数据原子温度、门内损失与循环数的关系，将加热模型作为预测项纳入，而非仅用固定额外损失拟合。
5. 以能同时保护 X 与 Z 的码，比较逻辑存储与可比物理量子态基线；在更长实测窗口检验寿命外推。
6. 在长期纠错中执行逻辑门，并测试解码/反馈时序与实际原子供应吞吐量的联合瓶颈。

## 9. 术语速查

| 英文 | 本文采用译法 | 阅读要点 |
|---|---|---|
| syndrome extraction / SE | 综合征提取 | 从稳定子测量得到错误信息 |
| detector / detection probability | 探测器 / 触发概率 | 跨轮综合征关联，非逻辑错误率 |
| mid-circuit measurement / MCM | 电路中途测量 | 部分原子读出，其他原子维持相干 |
| role swap | 角色交换 | 数据/辅助身份交换，物理载体轮流刷新 |
| erasure / leakage / loss | 擦除 / 泄漏 / 丢失 | 三者不同：擦除强调位置已标记 |
| delayed erasure conversion | 延迟擦除转换 | 丢失位置事后得知，发生时间仍不确定 |
| twisted toric code | 扭曲环面码 | 剪切周期边界，不是 twist defect |
| gauge qubit | 规范量子比特 | 不用于承载被保护计算信息的编码自由度 |
| hook error | 钩形错误 | 辅助故障经提取门传播为多数据错误 |
| DEM / MWPM | 探测器错误模型 / 最小权完美匹配 | 物理故障到检测事件的模型及解码算法 |
| sub-threshold behavior | 阈值下行为 | 本文指有限尺寸码距比较，区别严格渐近阈值 |
| transverse / transversal | 横向 | 各物理位置分别执行对应操作 |
| LER / ε_cycle | 逻辑错误率 / 每轮逻辑错误率 | 累计观测量与模型拟合参数不可混同 |

本 PDF 在第 8 页给出作者与机构，第 9–10 页是 62 条参考文献，第 11–19 页是完整补充材料。它没有独立数据/代码可用性段落；这只描述所提供文件，不推断外部是否另有数据仓库。
