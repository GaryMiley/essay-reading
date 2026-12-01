# 中性原子上的高保真纠缠门与非局域线路

High-fidelity entangling gates and nonlocal circuits with neutral atoms

Simon J. Evered¹,∗, Muqing Xu¹,∗, Sophie H. Li¹,∗, Alexandra A. Geim¹, J. Pablo Bonilla Ataides¹, Marcin Kalinowski¹, Dolev Bluvstein¹, Nishad Maskara², Christian Kokail³,¹,⁴, Markus Greiner¹, Vladan Vuletić⁵, Mikhail D. Lukin¹

[arXiv:2604.25987v1](https://arxiv.org/abs/2604.25987v1) · 2026-04-28 · 20 页。正文以用户提供的 v1 PDF 为准。[离线阅读版](reader.html) · [翻译与校勘说明](translation_notes.md)

## 章节目录

[摘要](#H001) · [中性原子纠缠门](#H002) · [低误差 CZ 门的基准测试](#H003) · [涉及原子移动的高保真线路](#H004) · [混沌非局域线路](#H005) · [讨论与展望](#H006) · [参考文献](#H007) · [补充材料](#H008) · [1. 实验系统](#H009) · [1.1. 里德堡激发](#H010) · [1.2. CZ 门波形与校准](#H011) · [2. 基准测试协议](#H012) · [3. CZ 门的误差来源](#H013) · [3.1. 理解丢失与泄漏误差](#H014) · [3.2. 理解对实验漂移的灵敏度](#H015) · [3.3. 主量子数 $n$ 的选择](#H016) · [3.4. 进一步提高 CZ 保真度的路径](#H017) · [4. 高保真量子线路](#H018) · [5. 非局域线路的理论分析](#H019)

## PDF 页码目录

[1](#page-1) · [2](#page-2) · [3](#page-3) · [4](#page-4) · [5](#page-5) · [6](#page-6) · [7](#page-7) · [8](#page-8) · [9](#page-9) · [10](#page-10) · [11](#page-11) · [12](#page-12) · [13](#page-13) · [14](#page-14) · [15](#page-15) · [16](#page-16) · [17](#page-17) · [18](#page-18) · [19](#page-19) · [20](#page-20)

## 公式索引

[E001](#E001) · [E002](#E002) · [E003](#E003) · [E004](#E004) · [E005](#E005) · [E006](#E006) · [E007](#E007) · [E008](#E008)。均见 PDF 第 11 页，原文各行无印刷公式号。

<a id="S001"></a>

**Source:** PDF p.1 · 印刷页 未标页码 · S001

**Original:** Simon J. Evered¹,∗, Muqing Xu¹,∗, Sophie H. Li¹,∗, Alexandra A. Geim¹, J. Pablo Bonilla Ataides¹, Marcin Kalinowski¹, Dolev Bluvstein¹, Nishad Maskara², Christian Kokail³,¹,⁴, Markus Greiner¹, Vladan Vuletić⁵, Mikhail D. Lukin¹

**中文:** Simon J. Evered¹,∗, Muqing Xu¹,∗, Sophie H. Li¹,∗, Alexandra A. Geim¹, J. Pablo Bonilla Ataides¹, Marcin Kalinowski¹, Dolev Bluvstein¹, Nishad Maskara², Christian Kokail³,¹,⁴, Markus Greiner¹, Vladan Vuletić⁵, Mikhail D. Lukin¹

<a id="S002"></a>

**Source:** PDF p.1 · 印刷页 未标页码 · S002

**Original:** ¹ Department of Physics, Harvard University, Cambridge, MA 02138, USA

**中文:** ¹ 哈佛大学物理系，美国马萨诸塞州剑桥 02138

<a id="S003"></a>

**Source:** PDF p.1 · 印刷页 未标页码 · S003

**Original:** ² Massachusetts Institute of Technology, Center for Theoretical Physics, Cambridge, MA 02138, USA

**中文:** ² 麻省理工学院理论物理中心，美国马萨诸塞州剑桥 02138

<a id="S004"></a>

**Source:** PDF p.1 · 印刷页 未标页码 · S004

**Original:** ³ QuEra Computing Inc., Boston, MA 02135, USA

**中文:** ³ QuEra Computing Inc.，美国马萨诸塞州波士顿 02135

<a id="S005"></a>

**Source:** PDF p.1 · 印刷页 未标页码 · S005

**Original:** ⁴ ITAMP, Harvard-Smithsonian Center for Astrophysics, Cambridge, MA, 02138, USA

**中文:** ⁴ 哈佛–史密森天体物理中心理论原子、分子与光学物理研究所（ITAMP），美国马萨诸塞州剑桥 02138

<a id="S006"></a>

**Source:** PDF p.1 · 印刷页 未标页码 · S006

**Original:** ⁵ Department of Physics and Research Laboratory of Electronics, Massachusetts Institute of Technology, Cambridge, MA 02139, USA

**中文:** ⁵ 麻省理工学院物理系及电子学研究实验室，美国马萨诸塞州剑桥 02139

<a id="S007"></a>

**Source:** PDF p.1 · 印刷页 未标页码 · S007

**Original:** ∗ These authors contributed equally to this work.

**中文:** ∗ 这些作者对本工作贡献相同。

<a id="H001"></a>

**Source:** PDF p.1 · 印刷页 未标页码 · H001

## 摘要

**Original heading:** Abstract

<a id="page-1"></a>

<a id="S008"></a>

**Source:** PDF p.1 · 印刷页 未标页码 · S008

**Original:** Creation and manipulation of entanglement with low error is essential in quantum information systems. In practice, two-qubit entangling gates constitute a dominant error source, limiting circuit depths and performance in fault-tolerant architectures. Using a neutral-atom quantum processor, we realize entangling CZ gates with a high Rabi frequency smooth-amplitude pulse, employing state-selective readout and qubit reuse for fast calibration, and achieve state-of-the-art fidelities of 99.854(4)% which improve to 99.941(3)% upon loss postselection, with stable performance for 10 hours. We then use these low-error gates in quantum circuits with coherent atom rearrangement. We first benchmark performance by creating and disentangling cluster states, and subsequently implement scrambling circuits featuring longer-range connectivity to study non-locally entangled states generated through chaotic dynamics. These results pave the way towards deep-circuit, efficient fault-tolerant quantum computation.

**中文:** 低误差地制备和操控纠缠，是量子信息系统的一项基本要求。实际运行中，双量子比特纠缠门是主要误差来源之一，会限制容错架构的线路深度和性能。我们在中性原子量子处理器上使用高拉比频率、振幅平滑的脉冲实现 CZ 纠缠门，并通过态选择性读出和量子比特复用进行快速校准。测得的原始保真度达到当时领先的 99.854(4)%，对无原子丢失的事件作后选择后为 99.941(3)%，且性能稳定保持 10 小时。随后，我们将这些低误差门用于涉及原子相干重排的量子线路。我们先通过制备与解纠缠簇态来表征性能，再实现具有更远程连接的扰乱线路，研究混沌动力学产生的非局域纠缠态。这些结果为深线路、高效率的容错量子计算奠定了基础。

<a id="S009"></a>

**Source:** PDF p.1 · 印刷页 未标页码 · S009

**Original:** High-fidelity entanglement is at the heart of quantum science and technology, enabling wide-ranging applications in computing, simulation, metrology, and sensing [[1](#R001)]. For instance, error rates around $0.1\%$ are generally believed to be necessary to enable efficient performance of quantum error correction (QEC), central to realizing utility-scale fault-tolerant quantum computation [[2](#R002)–[5](#R005)]. In particular, achieving such high-fidelity performance for nonlocal quantum circuits over large numbers of qubits could enable the implementation of efficient high-rate QEC codes [[6](#R006), [7](#R007)] as well as significant algorithmic speedups with transversal gate architectures [[8](#R008), [9](#R009)].

**中文:** 高保真纠缠是量子科学技术的核心，可广泛用于计算、模拟、计量和传感 [[1](#R001)]。例如，人们普遍认为，误差率需降至约 $0.1\%$，量子纠错（QEC）才能高效运转，而量子纠错又是实现实用规模容错量子计算的关键 [[2](#R002)–[5](#R005)]。特别是，如果能在大量量子比特组成的非局域线路中达到这样的保真度，就有望采用高效的高码率量子纠错码 [[6](#R006), [7](#R007)]，并借助横向门架构获得显著的算法加速 [[8](#R008), [9](#R009)]。

<a id="S010"></a>

**Source:** PDF p.1 · 印刷页 未标页码 · S010

**Original:** Neutral atom processors have recently emerged as a leading quantum computing approach, combining nonlocal qubit connectivity [[10](#R010)], scalable control of large qubit numbers [[11](#R011), [12](#R012)], continuous operation [[13](#R013)–[15](#R015)], and the ability to efficiently implement quantum error correction [[16](#R016)–[19](#R019)]. In this approach, atomic qubits are entangled using controlled-phase gates based on Rydberg blockade [[20](#R020), [21](#R021)]. The fidelity of these entangling operations has rapidly advanced [[22](#R022)–[28](#R028)], with recent benchmarking demonstrations reaching $\sim 99.7\%$ fidelity [[29](#R029)]. Moreover, methods for loss detection and erasure conversion have been shown in a range of settings, including loss-postselected fidelities reaching $\sim 99.8-99.85\%$ [[30](#R030)–[32](#R032)] and improved quantum error correction with erasure information [[33](#R033), [34](#R034)] including below-threshold performance [[35](#R035)].

**中文:** 中性原子处理器近年来已成为主流的量子计算方案之一。它兼有非局域量子比特连接 [[10](#R010)]、可扩展的大规模量子比特控制 [[11](#R011), [12](#R012)]、连续运行 [[13](#R013)–[15](#R015)]，以及高效实现量子纠错的能力 [[16](#R016)–[19](#R019)]。这种方案通过基于里德堡阻塞的受控相位门来纠缠原子量子比特 [[20](#R020), [21](#R021)]。此类操作的保真度提升很快 [[22](#R022)–[28](#R028)]，近期基准测试已达到约 $99.7\%$ [[29](#R029)]。多种实验设置也已展示原子丢失探测和擦除转换，包括后选择后的保真度达到约 $99.8–99.85\%$ [[30](#R030)–[32](#R032)]，以及利用擦除信息改善量子纠错 [[33](#R033), [34](#R034)]、实现阈值以下运行 [[35](#R035)]。

<a id="S011"></a>

**Source:** PDF p.1 · 印刷页 未标页码 · S011

**Original:** In this article, we demonstrate a new state-of-the-art in entangling CZ gate fidelity for neutral atom qubits, with a raw fidelity of 99.854(4)% that improves to 99.941(3)% upon postselection on neither atom being lost. Our approach combines high Rabi frequency gates with a smooth-amplitude pulse profile based on optimal control [[24](#R024), [36](#R036), [37](#R037)] with fast calibration based on loss-resolved qubit readout [[35](#R035)], and we demonstrate how this fidelity can be maintained for over 10 hours without recalibration. We utilize these gates to realize quantum circuits based on coherent atom motion, first benchmarking similarly high-fidelity CZ gate performance in the making and unmaking of cluster states. Then, we design and implement nonlocal circuits featuring longer-range atom transport, which exhibit super-ballistic scrambling of quantum information. We study the nature of these nonlocal circuits by sampling from the output distribution, and show consistency with numerical simulations of the chaotic dynamics. These advances open the door for efficient realization of quantum algorithms with nonlocal connectivity as well as deep-circuit fault tolerant quantum computation with high-rate QEC codes.

**中文:** 本文展示了中性原子量子比特 CZ 纠缠门的新保真度纪录。原始保真度为 99.854(4)%，仅保留两个原子均未丢失的事件后为 99.941(3)%。我们将高拉比频率、由最优控制设计的平滑振幅脉冲 [[24](#R024), [36](#R036), [37](#R037)] 与基于可识别丢失的量子比特读出的快速校准 [[35](#R035)] 相结合，并展示了在不重校准的情况下保持该保真度超过 10 小时的方法。我们用这些门实现依靠原子相干移动的量子线路，先在制备与逆转簇态的过程中测得近似同样高的 CZ 门保真度。随后设计并实现涉及较远距离原子输运的非局域线路，它们表现出量子信息的超弹道扰乱。我们通过采样输出分布研究这些线路，发现结果与混沌动力学的数值模拟一致。这些进展使高效实现具有非局域连接的量子算法，以及用高码率量子纠错码执行深线路容错量子计算成为可能。

<a id="H002"></a>

**Source:** PDF p.1 · 印刷页 未标页码 · H002

## 中性原子纠缠门

**Original heading:** Neutral atom entangling gates

<a id="page-2"></a>

<a id="S012"></a>

**Source:** PDF p.1–2 · 印刷页 首张无页码、其后见原页码 · S012

**Original:** Our approach makes use of a reconfigurable neutral atom processor architecture [[16](#R016), [35](#R035)], with several key upgrades to achieve and explore low error regimes. Quantum information is encoded in long-lived hyperfine clock states of 87Rb atoms, and entangling gates are performed by exciting the pair of atomic qubits to $n=53$ Rydberg states [[24](#R024)]. We use a gate profile based on optimal control [[36](#R036), [37](#R037)] with a smooth amplitude and phase profile, as shown in [Fig. 1A](#F001) [[24](#R024)], and additional amplitude corrections to compensate for pulse imperfections [[25](#R025), [38](#R038)]. This gate is optimized to suppress scattering from the intermediate excited state $\ket{e}$ by maximizing population in the dark state not containing $\ket{e}$ [[24](#R024)]. To suppress errors from Rydberg state lifetime, we utilize high Rabi frequencies reaching a peak of roughly $2\pi\times 17$ MHz. The required high laser intensities induce substantial lightshifts on the Rydberg transition and necessitate careful stabilization of Rydberg laser positions and powers to minimize the detrimental effect on ground-Rydberg coherence $T_{2}^{*}$ [[38](#R038)]. Additionally, the coupling to the other Rydberg level $\ket{r^{\prime}}$ with $m_{J}=+1/2$ grows as Rabi frequency is increased, which we address by applying a stronger magnetic field (larger Zeeman splitting) to suppress off-resonant excitations ([fig. S1B](#F006)).

**中文:** 我们采用可重构的中性原子处理器架构 [[16](#R016), [35](#R035)]，并作出几项关键升级，以达到并研究低误差运行。量子信息编码在铷-87 原子寿命较长的超精细钟态中。纠缠门通过将这一对原子量子比特激发到 $n=53$ 的里德堡态来实现 [[24](#R024)]。门波形由最优控制设计 [[36](#R036), [37](#R037)]，其振幅和相位平滑变化，如[图 1A](#F001) 所示 [[24](#R024)]。我们还作了振幅修正，以补偿脉冲缺陷 [[25](#R025), [38](#R038)]。为了抑制中间激发态 $\ket{e}$ 的散射，门波形的优化目标是尽量增加不含 $\ket{e}$ 成分的暗态布居 [[24](#R024)]。为减少里德堡态有限寿命造成的误差，我们采用高拉比频率，峰值约为 $2\pi\times17$ MHz。所需的高激光强度会对里德堡跃迁产生显著光移，因此必须仔细稳定里德堡激光的位置与功率，以减轻其对基态与里德堡态间相干时间 $T_2^*$ 的不利影响 [[38](#R038)]。此外，随拉比频率升高，系统与另一里德堡能级 $\ket{r^{\prime}}$（$m_J=+1/2$）的耦合也增强。我们施加更强的磁场来增大塞曼劈裂，抑制非共振激发（[图 S1B](#F006)）。

#### 解读 · 暗态、阻塞和门时间

> 在单原子的三能级近似中，若双光子共振，在旋转框架下令 $\Omega_{420}c_1+\Omega_{1015}c_r=0$，则耦合到中间态的两个振幅相消。双原子同时被驱动时，里德堡阻塞使 $\ket{rr}$ 偏离共振，$\ket{11}$ 的演化与单激发分支因此不同。脉冲结束时要让各输入返回计算子空间，并使条件相位 $\varphi_{11}-\varphi_{10}-\varphi_{01}+\varphi_{00}=\pi$（模 $2\pi$）。提高拉比频率缩短暴露时间，但光移和对 $\ket{r^{\prime}}$ 的非共振耦合也会增强。暗态关系是理想近似，实际门依赖平滑脉冲和完整能级模型。

<a id="F001"></a>

**Source:** PDF p.2 · 印刷页 2 · F001

### Fig. 1

**Placed near:** [S012](#S012) · PDF p.1–2 · 印刷页 首张无页码、其后见原页码

![Fig. 1](assets/figures/F001.webp)

<a id="C001"></a>

**Original caption:** [FIG. 1](#F001). **CZ entangling gates in a neutral atom processor with fast cycle rates.** (**A**) Rydberg gate realized through a smooth-amplitude gate pulse at roughly $\Omega=2\pi\times 17$ MHz peak Rabi frequency, with a detuning profile $\delta(t)$. Two-photon excitation scheme consists of transitions at 420 nm and 1015 nm, exciting from qubit state $\ket{1}$ to the Rydberg state $\ket{r}=53S_{1/2},m_{J}=-1/2$ through the intermediate state manifold $\ket{e}=6P_{3/2}$ with intermediate state detuning $\Delta=2\pi\times 7.8$ GHz (see [fig. S1B](#F006) for more detailed excitation diagram). (**B**) Images of the atoms separated into processor zones, with gate sites used for benchmarking and high-fidelity quantum circuits, and state-selective readout to perform loss detection. Fast calibration of CZ gates is enabled by qubit reuse and refilling lost atoms from a large atom reservoir. (**C**) Randomized benchmarking is performed over 40-80 repetitions, with a 20-30 Hz cycle rate. Example calibration of the CZ gate from starting parameters near the theoretical prediction, showing both raw and loss-postselected CZ error. Each point corresponds to the fitted maximum of a parabola scan over one of the gate parameters, with error bars given by the shaded region.

**中文图注:** [图 1](#F001)．**具有快速循环能力的中性原子处理器中的 CZ 纠缠门。**（A）里德堡门由平滑振幅脉冲实现，峰值拉比频率约为 $\Omega=2\pi\times17$ MHz，失谐波形为 $\delta(t)$。双光子激发由 420 nm 和 1015 nm 跃迁组成，经中间态流形 $\ket{e}=6P_{3/2}$，将量子比特从 $\ket{1}$ 激发至里德堡态 $\ket{r}=53S_{1/2},m_J=-1/2$。中间态失谐为 $\Delta=2\pi\times7.8$ GHz，更详细的激发示意见[图 S1B](#F006)。（B）处理器各分区中的原子图像，包括用于基准测试和高保真量子线路的门位，以及通过态选择性读出探测丢失的区域。量子比特复用以及从大型原子储库补充丢失的原子，使 CZ 门得以快速校准。（C）随机基准测试每次运行 40–80 个重复周期，循环频率为 20–30 Hz。图中展示一例从接近理论预测的参数出发进行 CZ 校准的过程，同时给出原始与丢失后选择后的 CZ 误差。每个点对应扫描一个门参数后作抛物线拟合得到的最大值，阴影区表示误差棒。

<a id="F006"></a>

**Source:** PDF p.10 · 印刷页 10 · F006

### Fig. S1

**Placed near:** [S012](#S012) · PDF p.1–2 · 印刷页 首张无页码、其后见原页码

![Fig. S1](assets/figures/F006.webp)

<a id="C006"></a>

**Original caption:** [FIG. S1](#F006). **Architecture for high-fidelity gates and circuits.** (**A**) Atom array layout utilized in this work, with a large reservoir zone for fast cycle rates, an entangling zone with gate sites demarcated (dark sites are the subset used for randomized benchmarking), and additional sites in the entangling zone used for state-selective readout [[35](#R035)]. The top five rows of sites are used for initial loading and rearrangement of atoms into the reservoir. (**B**) Level diagram for Rydberg excitation to $n=53$ Rydberg state $\ket{r}$. The lasers used for other aspects of the architecture, including for Raman single-qubit gates and state-selective readout, are described in our previous work [[35](#R035)].

**中文图注:** [图 S1](#F006)．**用于高保真门和量子线路的架构。**（A）本文使用的原子阵列布局。大型储库支持快速循环，纠缠区标有门位（深色门位是用于随机基准测试的子集），纠缠区内另有用于态选择性读出的位置 [[35](#R035)]。最上方五排用于初始装载与重排，将原子移入储库。（B）激发到 $n=53$ 里德堡态 $\ket{r}$ 的能级图。拉曼单量子比特门与态选择性读出等其他部分所用激光见我们此前的工作 [[35](#R035)]。

<a id="S013"></a>

**Source:** PDF p.2 · 印刷页 2 · S013

**Original:** Our quantum processor utilizes up to 442 atomic qubits arranged into separated zones ([Fig. 1B](#F001)), with 17 gate sites used for high-fidelity benchmarking and quantum circuits, and a large reservoir for refilling lost atoms. We employ state-selective readout using spin-to-position conversion [[35](#R035)], which enables us to directly detect atom loss errors at the end of the circuit. By reusing qubits and refilling lost atoms from the reservoir, we are able to perform fast calibration of the CZ gate, for up to 80 repetition cycles within a single round of atom loading, at a cycle rate of 20-30 Hz ([Fig. 1C](#F001)). We find that calibrating the gate from scratch, which consists of scanning each gate parameter in series, typically takes $<40$ minutes, with calibrated gate parameters remaining stable such that subsequent recalibration is faster.

**中文:** 我们的量子处理器使用多达 442 个原子量子比特，分别布置在多个区域（[图 1B](#F001)）。其中 17 个门位用于高保真基准测试和量子线路，并设有大型原子储库用于补充丢失的原子。我们用自旋到位置转换实现态选择性读出 [[35](#R035)]，从而在线路结束时直接探测原子丢失误差。通过复用量子比特并用储库补充原子，我们可以快速校准 CZ 门。每轮原子装载可连续运行多达 80 个周期，频率为 20–30 Hz（[图 1C](#F001)）。逐项扫描各门参数、从头校准通常不到 40 分钟。校准参数保持稳定，因此后续重校准更快。

<a id="H003"></a>

**Source:** PDF p.2 · 印刷页 2 · H003

## 低误差 CZ 门的基准测试

**Original heading:** Benchmarking low-error CZ gates

<a id="S014"></a>

**Source:** PDF p.2 · 印刷页 2 · S014

**Original:** To characterize the resulting CZ gate performance, we utilize randomized benchmarking (RB) based on repeated application of CZ gates interspersed with single-qubit rotations ([Fig. 2A](#F002)). First, we use a global echo RB sequence using a single-qubit $\pi$ pulse in between pairs of CZ gates [[24](#R024)], and measure a raw fidelity of 99.854(4)% fidelity and a fidelity of 99.941(3)% when postselecting on neither atom being lost at the end of the sequence ([Fig. 2B](#F002)). Our detection of these loss errors can be used to improve QEC thresholds [[35](#R035), [39](#R039)] and quantum simulation results [[40](#R040)]. In particular, we find that the CZ error due to atom loss is 0.087(5)%, comprising $\sim 60\%$ of the total error. We measure a loss probability of 0.054(2)% per atom per CZ gate, which exceeds half of this total loss error and indicates correlated loss of both atoms during the gates; this information can be used in QEC decoding [[41](#R041)]. Additionally, we explore the effects of leakage to other $m_{F}$ levels [[29](#R029)] in the ground state $5S_{1/2},$ $F=1,2$ manifolds (from Rydberg $T_{1}$ and intermediate state scattering) through measurements of $F=1$ populations at the end of the RB sequence, which increase as 0.008(1)% per atom per CZ gate ([fig. S4](#F009)) [[38](#R038)].

**中文:** 为表征得到的 CZ 门性能，我们在反复施加的 CZ 门之间插入单量子比特旋转，进行随机基准测试（RB，[图 2A](#F002)）。首先在成对的 CZ 门之间加入一个单量子比特 $\pi$ 脉冲，实施全局 echo RB [[24](#R024)]。测得原始保真度为 99.854(4)%。只保留序列结束时两个原子均未丢失的事件，保真度为 99.941(3)%（[图 2B](#F002)）。探测这类丢失误差可用来提高量子纠错阈值 [[35](#R035), [39](#R039)]，也可改善量子模拟结果 [[40](#R040)]。我们测得原子丢失带来的 CZ 误差为 0.087(5)%，约占总误差的 $60\%$。每个 CZ 门中、每个原子的丢失概率为 0.054(2)%，高于上述总丢失误差的一半，表明门操作期间存在两个原子同时丢失的相关事件。量子纠错解码可以利用这种信息 [[41](#R041)]。我们还研究基态 $5S_{1/2}$ 的 $F=1,2$ 流形中泄漏至其他 $m_F$ 能级的影响 [[29](#R029)]。这类泄漏源自里德堡态的 $T_1$ 衰减和中间态散射。测量 RB 序列末端的 $F=1$ 布居发现，每个 CZ 门中、每个原子的布居增长为 0.008(1)%（[图 S4](#F009)）[[38](#R038)]。

#### 解读 · Echo RB 如何消去相位

> 取一次门的残余单比特相位为 $Z_i(\phi)$。因 $XZX=-Z$，两次门之间给两个原子同时施加 $X$，在回到同一参考框架后，重复且相等的 $Z_i$ 相位符号相反。条件两体相位对应的 $Z_1Z_2$ 在 $X_1X_2$ 共轭下符号不变。取消的是匹配的相位项，非重复漂移、泄漏、丢失和额外单比特门误差仍可进入测量。[图 2](#F002) 的返回曲线用于拟合平均性能，[图 S3](#F008) 的 SSB 则检验结果在无需相邻回波脉冲的方案中是否一致。

<a id="F002"></a>

**Source:** PDF p.3 · 印刷页 3 · F002

### Fig. 2

**Placed near:** [S014](#S014) · PDF p.2 · 印刷页 2

![Fig. 2](assets/figures/F002.webp)

<a id="C002"></a>

**Original caption:** [FIG. 2](#F002). **Stable low-error CZ gate performance.** (**A**) Benchmarking methods based on repeated CZ gate applications: global echo randomized benchmarking (“echo RB”) [[24](#R024)] and symmetric stabilizer benchmarking (“SSB”) [[29](#R029)]. (**B**) Return probability as a function of number of CZ gates, fitted to an exponential decay, giving a raw fidelity of 99.854(4)% and a loss-postselected fidelity of 99.941(3)%. (**C**) Comparison of CZ gate fidelity measured with different benchmarking protocols: echo RB with and without an extra single-qubit $\pi$ pulse before readout, resonant pushout of $\ket{1}$ versus state-selective readout (SSR), and SSB versus echo RB. (**D**) Stability of the CZ fidelity measured for over 10 hours with echo RB, with no recalibration of the gate. Each data point consists of a fit to the decay of return probabilities for 0, 8, 12, and 20 CZ gates. (**E**) Number of errors per repetition (raw and loss-postselected), where a repetition consists of benchmarking on two rows of 16 atoms brought into the entangling zone, for the data shown in **D**, consisting of 127,680 repetitions. Solid curves are sums of individual Poissonian fits for each number of CZ gates. (**F**) Sensitivity of the raw and loss-postselected CZ gate fidelity under perturbation in the 1015-nm Rydberg beam power, keeping the gate pulse parameters unchanged.

**中文图注:** [图 2](#F002)．**稳定的低误差 CZ 门性能。**（A）两种通过重复施加 CZ 门来表征性能的方法：全局回波随机基准测试（echo RB）[[24](#R024)] 和对称稳定子基准测试（SSB）[[29](#R029)]。（B）返回概率随 CZ 门数量变化的曲线。指数衰减拟合给出 99.854(4)% 的原始保真度以及 99.941(3)% 的丢失后选择保真度。（C）对比不同基准测试与读出方案测得的 CZ 保真度：读出前是否附加单量子比特 $\pi$ 脉冲、共振推出 $\ket{1}$ 与态选择性读出（SSR），以及 SSB 与 echo RB。（D）用 echo RB 连续测量逾 10 小时的 CZ 保真度，期间未重校准门。每个数据点由 0、8、12、20 个 CZ 门时的返回概率作衰减拟合得到。（E）对应 D 中 127,680 次重复的数据，给出每次重复的错误数（原始与丢失后选择）。一次重复包含将两排、每排 16 个原子移入纠缠区并进行基准测试。实线是分别对各 CZ 门数量作泊松拟合后求和的结果。（F）保持门脉冲参数不变，对 1015 nm 里德堡光束的功率施加扰动，测量原始和丢失后选择 CZ 保真度的灵敏度。

<a id="F009"></a>

**Source:** PDF p.15 · 印刷页 15 · F009

### Fig. S4

**Placed near:** [S014](#S014) · PDF p.2 · 印刷页 2

![Fig. S4](assets/figures/F009.webp)

<a id="C011"></a>

**Original caption:** [FIG. S4](#F009). **Understanding leakage in CZ gates.** Measurement of the buildup of population in $F=1$ during the echo RB sequence. At the end of the RB sequence, population in $F=2$ is expelled from the trap with near-resonant pushout light. Then, a single-qubit $\pi$ pulse transfers $\ket{0}$ to $F=2$, and we perform state-selective readout. Plotted is the residual population in $F=1$ as a function of the number of CZ gates, consisting of buildup of leakage population. The green curve is for the raw data, and the tan curve is for postselecting on the other atom being in the correct state at the end of the sequence.

**中文图注:** [图 S4](#F009)．**了解 CZ 门中的泄漏。** 测量 echo RB 序列期间 $F=1$ 布居的积累。序列结束后，用近共振推出光将 $F=2$ 布居逐出光阱，再用单量子比特 $\pi$ 脉冲把 $\ket{0}$ 转移到 $F=2$，随后作态选择性读出。图中是残余 $F=1$ 布居随 CZ 门数的变化，反映泄漏布居积累。绿色曲线是原始数据，棕褐色曲线是仅保留另一个原子在序列末处于正确状态的事件。

<a id="page-3"></a>

<a id="S015"></a>

**Source:** PDF p.2–3 · 印刷页 2–3 · S015

**Original:** To test the robustness of the gate performance, we measure the CZ fidelity across several different benchmarking and readout methods ([Fig. 2C](#F002)). First, we compare echo RB to the symmetric stabilizer benchmarking (SSB) protocol developed in Ref. [[29](#R029)], which is theoretically insensitive to single-qubit gate errors and requires calibration of the single-qubit phase from the CZ gate ([fig. S3](#F008)). We find that both the raw and loss-postselected fidelities are equivalent for the two RB methods, consistent with no measurable effect from single-qubit gate errors or miscalibration of the single-qubit phase of the gate. We additionally compare state-selective readout with destructive spin-to-loss readout based on resonant blowout of one of the qubit states, and again find comparable results for echo RB ([fig. S2B](#F007)). Finally, we measure similar fidelities with and without an extra single-qubit $\pi$ pulse before readout, which suggests that any residual effects of leakage on the RB results are relatively balanced between the $F=1$ and $F=2$ levels ([fig. S2A](#F007)).

**中文:** 为了检验门性能测量的稳健性，我们用几种基准测试与读出方法分别测量 CZ 保真度（[图 2C](#F002)）。首先比较 echo RB 与文献 [[29](#R029)] 的对称稳定子基准测试（SSB）。理论上，SSB 对单量子比特门误差不敏感，但需要校准 CZ 门引入的单量子比特相位（[图 S3](#F008)）。两种基准测试方法给出的原始保真度和丢失后选择保真度一致，符合单量子比特门误差及门的单量子比特相位校准偏差均未产生可测影响的情形。随后，比较态选择性读出与通过共振吹出一个量子比特态实现的破坏性自旋到丢失读出，echo RB 的结果也相近（[图 S2B](#F007)）。最后，无论读出前是否额外施加单量子比特 $\pi$ 脉冲，测得的保真度都相似。这表明，泄漏对 RB 结果的残余影响，在 $F=1$ 与 $F=2$ 能级之间相对均衡（[图 S2A](#F007)）。

#### 解读 · 两种保真度各自对应哪些样本

> 原始结果包含丢失事件，后选择结果以两个原子均存活为条件。两者相差约 0.087 个百分点。若每个原子的丢失概率均为 $p$，则一对中至少一个丢失的概率是 $2p-P(L_1\cap L_2)$。作者用它解释为何每原子的 0.054% 不能简单乘二当作对级丢失率。将丢失用作擦除信号还依赖读出能定位丢失，以及解码器能正确处理该信息。

<a id="F007"></a>

**Source:** PDF p.12 · 印刷页 12 · F007

### Fig. S2

**Placed near:** [S015](#S015) · PDF p.2–3 · 印刷页 2–3

![Fig. S2](assets/figures/F007.webp)

<a id="C007"></a>

**Original caption:** [FIG. S2](#F007). **Readout methods and spatial homogeneity for echo RB.** Echo RB curves for the data plotted in [Fig. 2C](#F002). Measured return probability as a function of number of CZ gates (**A**) with and without a single-qubit $\pi$ pulse before state-selective readout (**B**) with pushout versus state-selective readout (SSR). (**C**) CZ fidelity across the gate sites used for the data in [Fig. 2B](#F002).

**中文图注:** [图 S2](#F007)．**echo RB 的读出方法与空间均匀性。** [图 2C](#F002) 数据对应的 echo RB 曲线。返回概率随 CZ 门数量变化：（A）态选择性读出前有无单量子比特 $\pi$ 脉冲；（B）推出读出与态选择性读出（SSR）的比较。（C）获得[图 2B](#F002) 数据所用各门位的 CZ 保真度。

<a id="F008"></a>

**Source:** PDF p.12 · 印刷页 12 · F008

### Fig. S3

**Placed near:** [S015](#S015) · PDF p.2–3 · 印刷页 2–3

![Fig. S3](assets/figures/F008.webp)

<a id="C008"></a>

**Original caption:** [FIG. S3](#F008). **Symmetric stabilizer benchmarking.** (**A**) Circuit used for symmetric stabilizer benchmarking (SSB); figure adapted from Ref. [[29](#R029)]. (**B**) Optimization of single-particle phase $\phi$ after the CZ gate, here looking at the return probability after 12 CZ gates. (**C**) Comparison of SSB and echo RB approaches, taken interspersed with each other to avoid any potential bias from experimental drift. Measured fidelities are within error bars of each other.

**中文图注:** [图 S3](#F008)．**对称稳定子基准测试。**（A）SSB 所用线路，图改编自文献 [[29](#R029)]。（B）优化 CZ 门之后的单粒子相位 $\phi$，示例取 12 个 CZ 门后的返回概率。（C）比较 SSB 和 echo RB。两者交错测量，以免实验漂移引入偏差。测得的保真度在彼此误差棒范围内一致。

<a id="S016"></a>

**Source:** PDF p.3 · 印刷页 3 · S016

**Original:** To test the stability of our gates, we track the fidelity over long durations ([Fig. 2D](#F002)). Remarkably, we observe stable performance at $\sim 99.85\%$ fidelity for over 10 hours without any recalibration of the gate. For this large dataset, consisting of roughly 2 million runs of the RB sequence averaged over the array, we further observe that both the raw and loss-postselected return probabilities follow Poisson distributions with no observed large-scale correlated error events spanning the system ([Fig. 2E](#F002)). We find that the residual drift in the gate fidelity typically originates from drifts in the Rydberg laser powers and positions, such that peak performance can generally be recovered by small adjustments in beam powers and positions, with calibrated gate pulse parameters remaining unchanged. To understand the magnitude of the effect of drifts, in [Fig. 2F](#F002) we intentionally adjust the power of 1015-nm Rydberg beam away from optimal, and observe that the gate is sensitive to $\sim 0.1\%$-scale power changes. We further find that the sensitivity of the CZ gate to perturbations in the Rydberg beam powers and positions is well-captured by numerical error simulations that include the effects on gate detuning and $T_{2}^{*}$ ([fig. S5](#F010)). These observations suggest that neutral-atom devices with sufficiently stable Rydberg beams can achieve high-fidelity performance over long durations passively, and over even longer timescales with automated stabilization of beam positions and powers, for example via real-time steering of QEC performance [[42](#R042)].

**中文:** 为检验门的稳定性，我们长时间跟踪其保真度（[图 2D](#F002)）。在全程没有重校准门的情况下，保真度在约 $99.85\%$ 处稳定保持了逾 10 小时。这组大规模数据包含约 200 万次 RB 序列运行，并在阵列上取平均。我们还观察到，原始与丢失后选择的返回统计均服从泊松分布，未观察到横跨整个系统的大规模相关误差事件（[图 2E](#F002)）。门保真度的残余漂移通常来自里德堡激光的功率和位置变化。略微调整光束功率与位置通常即可恢复最佳性能，已经校准的门脉冲参数无需改动。为测量漂移的影响量级，我们在[图 2F](#F002) 中故意令 1015 nm 里德堡光束偏离最佳功率，发现门对约 $0.1\%$ 量级的功率变化已很敏感。将扰动对门失谐和 $T_2^*$ 的影响计入后，数值误差模拟可以很好地描述 CZ 门对里德堡光束功率和位置变化的灵敏度（[图 S5](#F010)）。这些观察表明，只要里德堡光束足够稳定，中性原子设备可以被动维持长期高保真运行。通过自动稳定光束位置和功率，例如利用量子纠错性能作实时调节 [[42](#R042)]，还可能进一步延长稳定运行时间。

#### 解读 · 两个层次的相关误差

> 同一对原子的相关丢失和横跨阵列的罕见失效是不同的统计尺度。[图 2E](#F002) 的结果支持该数据集未见大规模相关突发。拟合和有限观测时间不能确定任意小概率的尾部事件。

<a id="F010"></a>

**Source:** PDF p.16 · 印刷页 16 · F010

### Fig. S5

**Placed near:** [S016](#S016) · PDF p.3 · 印刷页 3

![Fig. S5](assets/figures/F010.webp)

<a id="C012"></a>

**Original caption:** [FIG. S5](#F010). **Understanding sensitivity of CZ fidelity to drifts.** Sensitivity of the measured CZ gate fidelity to Rydberg beam (**A-B**) powers and (**C-D**) positions. Red points are loss-postselected, and blue points are raw CZ fidelities. Faint colored curves are quadratic fits for beam powers and quartic fits for beam positions, and the black curves are from numerical simulations with offsets added as the only free parameter (see text for more details). (**E**) Positions of Rydberg beams on camera used for tracking and active feedback, averaged between each experimental repetition. These positions were tracked during the data taking for [Fig. 2D](#F002).

**中文图注:** [图 S5](#F010)．**CZ 保真度对漂移的灵敏度。** CZ 门实测保真度对里德堡光束（A–B）功率和（C–D）位置变化的灵敏度。红点是丢失后选择保真度，蓝点是原始 CZ 保真度。淡色曲线分别以二次式拟合光束功率数据、以四次式拟合位置数据。黑线来自数值模拟，唯一的自由参数是偏移量（详见正文）。（E）相机记录的里德堡光束位置，用于跟踪和主动反馈，按各次实验重复之间的记录取平均。[图 2D](#F002) 的数据采集期间跟踪了这些位置。

<a id="S017"></a>

**Source:** PDF p.3 · 印刷页 3 · S017

**Original:** The remaining CZ gate errors can be largely explained by a numerical error model, with the dominant contributions being decay from the Rydberg state due to finite lifetime and from the intermediate excited state in the form of off-resonant scattering ([Fig. 3](#F003)). Using our numerical error model, we project that raw CZ gate fidelities at the level of 99.9-99.95% could be enabled by improved $T_{2}^{*}$, suppressed coupling to $|r^{\prime}\rangle$, and higher laser intensities ([fig. S6](#F011)).

**中文:** 数值误差模型可以解释大部分剩余 CZ 门误差，其中主要贡献来自里德堡态有限寿命导致的衰减，以及中间激发态的非共振散射（[图 3](#F003)）。模型预计，延长 $T_2^*$、抑制与 $\ket{r^{\prime}}$ 的耦合并提高激光强度，有望使原始 CZ 门保真度达到 99.9–99.95%（[图 S6](#F011)）。

<a id="F003"></a>

**Source:** PDF p.4 · 印刷页 4 · F003

### Fig. 3

**Placed near:** [S017](#S017) · PDF p.3 · 印刷页 3

![Fig. 3](assets/figures/F003.webp)

<a id="C003"></a>

**Original caption:** [FIG. 3](#F003). **Error breakdown and path to further improvement.** (**A**) Illustration of error sources for Rydberg entangling gates, including scattering from the intermediate state $\gamma_{e}$, Rydberg state lifetime $\gamma_{r}$, ground-Rydberg coherence $T_{2}^{*}$, and coupling to the other Rydberg state $\ket{r^{\prime}}=53S_{1/2},m_{J}=+1/2$. (**B**) Numerical error budget showing contributions of individual errors, total theoretical errors, and experimental data. Error breakdowns are shown for the current configuration, as well as projected values attainable with technical improvements and higher laser intensities [[38](#R038)].

**中文图注:** [图 3](#F003)．**误差分解与进一步改进的路径。**（A）里德堡纠缠门的误差源示意图，包括中间态散射 $\gamma_e$、里德堡态寿命 $\gamma_r$、基态与里德堡态间相干时间 $T_2^*$，以及与另一里德堡态 $\ket{r^{\prime}}=53S_{1/2},m_J=+1/2$ 的耦合。（B）数值误差预算，给出各项误差、理论总误差和实验数据。图中同时展示当前配置的误差分解，以及通过技术改进和增强激光强度预计可达到的数值 [[38](#R038)]。

<a id="F011"></a>

**Source:** PDF p.17 · 印刷页 17 · F011

### Fig. S6

**Placed near:** [S017](#S017) · PDF p.3 · 印刷页 3

![Fig. S6](assets/figures/F011.webp)

<a id="C013"></a>

**Original caption:** [FIG. S6](#F011). **Path to higher CZ fidelity.** Numerical projection of the CZ fidelity for improved parameters. (**A**) CZ error as a function of Rabi frequency (relative to current Rabi frequency $\Omega_{0}$), with and without contributions of the other Rydberg $m_{J}$ state $\ket{r^{\prime}}$. (**B**) CZ error as a function of detuning, relative to the current detuning $\Delta_{0}$, where the optimum balances contributions from Rydberg $T_{2}^{*}$ and intermediate state scattering. The other $m_{J}$ level is not included for this plot. (**C**) CZ error as a function of $\Delta$ and $\Omega$, compared to our current Rabi frequency $\Omega_{0}$ and intermediate state detuning $\Delta_{0}$ (colorbar is log-scale). Dashed lines denote equal beam intensity, for $1\times$, $2\times$, and $3\times$ current intensity $I_{0}$ used in this work. The effect of coupling to $\ket{r^{\prime}}$ prevents going to much higher Rabi frequencies. (**D**) Projection of CZ fidelity improvements achievable with higher laser intensities, as a function of $\Delta$ and $\Omega$. For this plot, we consider a configuration with $2\times$ improved 1015-nm $T_{2}^{*}$ and no coupling to $\ket{r^{\prime}}$. The white stars mark the optimal configuration that minimizes CZ error for each intensity, with the associated CZ error labeled.

**中文图注:** [图 S6](#F011)．**提高 CZ 保真度的路径。** 参数改善后的数值预测。（A）CZ 误差随拉比频率（相对当前值 $\Omega_0$）变化，比较计入和不计入另一里德堡 $m_J$ 态 $\ket{r^{\prime}}$ 的结果。（B）CZ 误差随失谐（相对当前值 $\Delta_0$）变化。最优点折中了里德堡 $T_2^*$ 和中间态散射的贡献。此面板未计入另一 $m_J$ 能级。（C）CZ 误差随 $\Delta$ 和 $\Omega$ 变化，以当前拉比频率 $\Omega_0$ 和中间态失谐 $\Delta_0$ 为基准，色条为对数刻度。虚线是等光束强度线，分别为当前强度 $I_0$ 的 $1\times$、$2\times$、$3\times$。耦合到 $\ket{r^{\prime}}$ 的效应限制了拉比频率的进一步提高。（D）预测增强激光强度后、以 $\Delta$ 和 $\Omega$ 为变量的 CZ 保真度改善。此处假设 1015 nm 光对应的 $T_2^*$ 提升为原来的 $2\times$，且不存在与 $\ket{r^{\prime}}$ 的耦合。白色星号标出各强度下使 CZ 误差最小的配置，并注明相应误差。

<a id="H004"></a>

**Source:** PDF p.3 · 印刷页 3 · H004

## 涉及原子移动的高保真线路

**Original heading:** High-fidelity circuits with atom motion

<a id="page-4"></a>

<a id="S018"></a>

**Source:** PDF p.3–4 · 印刷页 3–4 · S018

**Original:** We next extend our benchmarking of CZ gates to quantum circuits based on coherent rearrangement of atomic qubits. Several additional challenges can arise when incorporating high-fidelity entangling gates into quantum circuits. In our randomized benchmarking circuits, we place the two atoms in two traps generated by the same spatial light modulator (SLM), which allows us to put the atoms uniformly close together ($\approx 1.7\mu$m spacing). By contrast, in quantum circuits, we perform gates between atoms in stationary SLM traps and atoms in moving traps generated by acousto-optic deflectors (AODs) [[16](#R016)]. We find that to perform these gates with high fidelity, it is important for the spacing between traps to be uniform across the array, and for the focus of the two trap arrays to be in the same plane [[38](#R038)]. When properly calibrated, we can realize similarly high CZ gate performance, as shown in [Fig. 4A](#F004).

**中文:** 随后，我们把 CZ 门基准测试扩展到通过相干重排原子量子比特实现的量子线路。在线路中加入高保真纠缠门会遇到一些额外挑战。在随机基准测试线路里，两个原子处于同一空间光调制器（SLM）生成的两个光阱中，因此各对原子均可保持较小且一致的间距（约 $1.7\,\mu\mathrm{m}$）。在量子线路里，门操作发生于静止 SLM 光阱中的原子与声光偏转器（AOD）生成的移动光阱中的原子之间 [[16](#R016)]。要使这些门达到高保真度，整个阵列上的光阱间距必须均匀，两套光阱阵列也必须聚焦在同一平面 [[38](#R038)]。适当校准后，我们可实现同样高的 CZ 门性能，如[图 4A](#F004) 所示。

<a id="F004"></a>

**Source:** PDF p.4 · 印刷页 4 · F004

### Fig. 4

**Placed near:** [S018](#S018) · PDF p.3–4 · 印刷页 3–4

![Fig. 4](assets/figures/F004.webp)

<a id="C004"></a>

**Original caption:** [FIG. 4](#F004). **High-fidelity quantum circuits with atom motion.** (**A**) Raw and loss-postselected CZ fidelity measured with echo RB, with one atom in a static trap generated by a spatial light modulator (SLM) and one atom in a moving trap generated by an acousto-optic deflector (AOD). (**B**) Protocol for making and unmaking one-dimensional cluster states to study CZ gate performance in a quantum circuit. (**C**) Decay of global return probability $P_{\text{return}}$ as a function of the number of total CZ gates, fit to an exponential decay, for $N=20$ qubits. (**D**) Stability of the fitted decay over time, without recalibration.

**中文图注:** [图 4](#F004)．**涉及原子移动的高保真量子线路。**（A）通过 echo RB 测得的原始和丢失后选择 CZ 保真度。一个原子位于空间光调制器（SLM）生成的静止光阱，另一个位于声光偏转器（AOD）生成的移动光阱。（B）借助制备与逆转一维簇态来研究量子线路中 CZ 门性能的方案。（C）对于 $N=20$ 个量子比特，测量全局返回概率 $P_{\text{return}}$ 随 CZ 门总数的衰减，并作指数拟合。（D）不重校准时，拟合衰减随时间的稳定性。

<a id="S019"></a>

**Source:** PDF p.4 · 印刷页 4 · S019

**Original:** To understand the CZ performance in quantum circuits with atom motion, we perform a characterization circuit corresponding to repeatedly making and disentangling 20-atom cluster states ([Fig. 4B](#F004)). We measure the probability that all atoms in the array return to the initial state $\ket{0}^{\otimes 20}$ after 0, 4, 8, 12, and 16 nearest-neighbor CZ gate layers, defined as the global return probability $P_{\text{return}}$. By fitting $P_{\text{return}}$ as a function of the total number of CZ gates applied across the entire qubit array, we infer the corresponding CZ gate fidelity ([Fig. 4C](#F004)). We find a raw fidelity of 99.843(6)% and a loss post-selected value of 99.956(5)%, similar to the fidelity measured in gate benchmarking sequences. While not a rigorous benchmarking method, we observe in numerical simulations that the extracted fidelity from this characterization circuit approximately agrees with the CZ gate fidelity ([fig. S7](#F012)). To test the stability of the CZ gate performance within this circuit, we leave the experiment running for 15 hours, and find that the extracted CZ fidelity remains high without any recalibration ([Fig. 4D](#F004)).

**中文:** 为了了解带原子移动的量子线路中的 CZ 性能，我们运行一条表征线路，反复制备并解纠缠由 20 个原子组成的簇态（[图 4B](#F004)）。分别施加 0、4、8、12、16 层最近邻 CZ 门后，测量阵列中所有原子一起返回初态 $\ket{0}^{\otimes20}$ 的概率，定义为全局返回概率 $P_{\text{return}}$。用整个量子比特阵列上施加的 CZ 门总数作为自变量，对 $P_{\text{return}}$ 进行拟合，从而推断相应的 CZ 门保真度（[图 4C](#F004)）。所得原始保真度为 99.843(6)%，丢失后选择后的值为 99.956(5)%，与门基准测试序列测得的数值相近。这一表征线路给出的保真度虽属近似估计，但在数值模拟中与 CZ 门保真度近似吻合（[图 S7](#F012)）。为了检验该线路中 CZ 门性能的稳定性，我们让实验运行 15 小时，发现提取的 CZ 保真度始终维持在较高水平，期间无须重新校准（[图 4D](#F004)）。

#### 解读 · 簇态制备与逆转线路

> 理想的最近邻 CZ 对所选边作用两次会抵消，因为 $\mathrm{CZ}^2=I$；中间可形成一维簇态，末端用基旋转测全体返回。把原子移动和单比特脉冲保持不变，有利于将随 CZ 数目增长的误差单独估出。用一个指数拟合折算单门保真度，需要误差近似可用等效衰减描述，相关误差或系统性相干抵消会改变解释。[图 S7](#F012) 比较了在所选噪声模型下，折算值和模拟输入。

<a id="F012"></a>

**Source:** PDF p.18 · 印刷页 18 · F012

### Fig. S7

**Placed near:** [S019](#S019) · PDF p.4 · 印刷页 4

![Fig. S7](assets/figures/F012.webp)

<a id="C014"></a>

**Original caption:** [FIG. S7](#F012). **Numerical simulation of fidelity in cluster state circuit.** Comparison between fitted fidelity of the decay in global return probability and the true CZ fidelity put into the numerical simulation, for the cluster state circuit in [Fig. 4](#F004). Black lines denote $y=x$.

**中文图注:** [图 S7](#F012)．**簇态线路保真度的数值模拟。** 对[图 4](#F004) 的簇态线路，比较由全局返回概率衰减拟合提取的保真度与数值模拟中作为输入的真实 CZ 保真度。黑线表示 $y=x$。

<a id="H005"></a>

**Source:** PDF p.4 · 印刷页 4 · H005

## 混沌非局域线路

**Original heading:** Chaotic nonlocal circuits

<a id="S020"></a>

**Source:** PDF p.4 · 印刷页 4 · S020

**Original:** Finally, we explore high-fidelity entanglement in more complex circuits with longer-range qubit connectivity. Owing to the high degree of connectivity, such circuits are known to be effective in scrambling quantum information, and can be difficult to simulate classically [[43](#R043), [44](#R044)]. In [Fig. 5](#F005), as an example, we design and study a class of nonlocal circuits with increasingly long-range gates as a function of depth, interspersed with $\pi/4$ single-qubit gates between layers. This circuit structure leads to super-ballistic scrambling of quantum information, in which entanglement entropy saturates at the Page entropy, the near-maximal value expected for a random pure state, in a depth which scales as $\sqrt{N}$ for system size $N$ ([Fig. 5B](#F005) and [fig. S9](#F014)). Our circuits can also be interpreted as nonlocal kicked Ising models, where the corresponding nearest-neighbor circuit does not scramble ([fig. S9A](#F014)) [[38](#R038)]. The output random states are related to the physics of black holes [[45](#R045)], and have been used for benchmarking quantum devices [[46](#R046), [47](#R047)] and quantum advantage experiments [[48](#R048)].

**中文:** 最后，我们在具有更远程量子比特连接的复杂线路中研究高保真纠缠。高连接度的此类线路已知能有效扰乱量子信息，也可能难以用经典方法模拟 [[43](#R043), [44](#R044)]。以[图 5](#F005) 为例，我们设计并研究了一类非局域线路：门的作用距离随线路深度逐步增加，层间穿插 $\pi/4$ 单量子比特门。这种结构产生超弹道量子信息扰乱。对于大小为 $N$ 的系统，纠缠熵在深度约按 $\sqrt{N}$ 缩放时达到 Page 熵，即随机纯态预期的近最大值（[图 5B](#F005) 与[图 S9](#F014)）。这些线路也可解释为非局域踢击伊辛模型，而相应的最近邻线路不会产生扰乱（[图 S9A](#F014)）[[38](#R038)]。输出的随机态与黑洞物理有关 [[45](#R045)]，并已用于量子设备的基准测试 [[46](#R046), [47](#R047)] 和量子优势实验 [[48](#R048)]。

#### 解读 · 非局域连接与超弹道标度

> 若第 $k$ 层可用的连接距离增长如 $k$，通过多层传递的最大影响范围可按 $\sum_{k=1}^{d} k=O(d^2)$ 增加，所以覆盖长度 $N$ 的链需要的深度量级可为 $\sqrt N$。这只是几何上的直观估计，达到 Page 熵还依赖所选门图、$X(\pi/4)$ 旋转及动力学。[图 S9](#F014) 的饱和规律来自线路的数值研究，实验采样另用 10 和 20 量子比特。

<a id="F005"></a>

**Source:** PDF p.5 · 印刷页 5 · F005

### Fig. 5

**Placed near:** [S020](#S020) · PDF p.4 · 印刷页 4

![Fig. 5](assets/figures/F005.webp)

<a id="C005"></a>

**Original caption:** [FIG. 5](#F005). **High-fidelity scrambling circuits with nonlocal connectivity.** (**A**) Nonlocal quantum circuit implementation. CZ gates of increasing nonlocal connectivity (with labels given below the circuit) are interspersed with single-qubit gates, $R=X(\pi/4)$. The resulting connectivity for the 20-qubit circuit is illustrated on the right. (**B**) Theoretical values for the half-system-size von Neumann entanglement entropy and $\text{XEB}_{\text{ideal}}$ as a function of the degree of nonlocal CZ gates added to the circuit (“nonlocal connectivity”). Dashed lines indicate the Page entropy value and $\text{XEB}_{\text{ideal}}=1$. (**C**) Loss per qubit per CZ gate compared for different circuits in this work: randomized benchmarking (RB), the cluster state circuit in [Fig. 4B](#F004), and the nonlocal quantum circuit in [Fig. 5A](#F005). (**D**) Sampled outcome distribution for the 10-qubit nonlocal quantum circuit, run with the depth shown in **A**, comparing the experimental data to the ideal theory expectation and a Porter-Thomas distribution. (**E**) Sampled outcome distribution for the 20-qubit nonlocal circuit, with the outcomes binned in 100 groups by their probability. Comparison to numerical simulations with noise is shown. (**F**) Experimentally measured XEB for the 20-qubit circuit, for different degrees of nonlocal connectivity, compared to numerical simulations with noise. Solid bars are raw data, and lighter bars correspond to postselection on no atom loss.

**中文图注:** [图 5](#F005)．**具有非局域连接的高保真扰乱线路。**（A）非局域量子线路的实现。随着连接距离增加，CZ 门（标注见线路下方）与单量子比特门 $R=X(\pi/4)$ 交替施加。右侧绘出所得 20 量子比特线路的连接关系。（B）理论计算的半系统冯·诺依曼纠缠熵与 $\text{XEB}_{\text{ideal}}$，随加入线路的非局域 CZ 门连接程度变化。虚线分别是 Page 熵值及 $\text{XEB}_{\text{ideal}}=1$。（C）比较本文不同线路中每个量子比特、每个 CZ 门对应的丢失率：随机基准测试（RB）、[图 4B](#F004) 的簇态线路以及[图 5A](#F005) 的非局域量子线路。（D）10 量子比特非局域线路以 A 中所示深度运行所得的采样分布，比较实验数据、理想理论预测与 Porter–Thomas 分布。（E）20 量子比特非局域线路的采样分布，按结果概率将其分为 100 组，并与含噪声的数值模拟比较。（F）对非局域连接程度不同的 20 量子比特线路，比较实验测得的 XEB 与含噪声的数值模拟。实色柱是原始数据，浅色柱对应仅保留无原子丢失的事件。

<a id="F014"></a>

**Source:** PDF p.20 · 印刷页 20 · F014

### Fig. S9

**Placed near:** [S020](#S020) · PDF p.4 · 印刷页 4

![Fig. S9](assets/figures/F014.webp)

<a id="C016"></a>

**Original caption:** [FIG. S9](#F014). **Theoretical analysis of nonlocal circuits.** (**A**) Entanglement entropy as a function of circuit depth, comparing our nonlocal circuit to applying only nearest-neighbor gates at all depths. (**B**) Entanglement entropy as a function of depth, for different rotation angles $\theta$ for the single-qubit gates in the circuit, where we use $\theta=0.25$ corresponding to a 45-degree $X$ rotation. (**C**) Distribution of ordered outcome probabilities as a function of nonlocal connectivity, compared to the Porter-Thomas distribution (PT). (**D**) KL divergence from PT($x$) as a function of nonlocal connectivity. (**E**) Distribution of eigenvalues of the reduced density matrices for subsystems on the boundary, compared to the Marchenko-Pastur distribution (black curve) expected for Haar-random pure states, for nonlocal connectivity of 11.

**中文图注:** [图 S9](#F014)．**非局域线路的理论分析。**（A）纠缠熵随线路深度变化，比较本文非局域线路与所有深度均只施加最近邻门的情况。（B）在线路单量子比特门取不同旋转角 $\theta$ 时，纠缠熵随深度变化。本文取 $\theta=0.25$，对应绕 $X$ 轴转 45 度。（C）在不同非局域连接程度下，比较排序后的结果概率分布与 Porter–Thomas（PT）分布。（D）相对 PT($x$) 的 KL 散度随非局域连接程度变化。（E）非局域连接程度为 11 时，边界子系统约化密度矩阵的本征值分布，与 Haar 随机纯态预期的 Marchenko–Pastur 分布（黑线）比较。

<a id="page-5"></a>

<a id="S021"></a>

**Source:** PDF p.4–5 · 印刷页 4–5 · S021

**Original:** We first assess fidelity of the CZ gate in these nonlocal quantum circuits applied on 20 qubits through measurement of atom loss, which we find to be a useful proxy for the in-situ performance of the gate in circuits. We measure the loss per qubit per CZ gate to be consistent across the randomized benchmarking, cluster state, and nonlocal circuits throughout this work ([Fig. 5C](#F005)). Additionally, we observe that the loss per shot for both circuits follows a Poisson distribution, with no evidence of large-scale loss events ([fig. S8C](#F013)).

**中文:** 为了评估这些 20 量子比特非局域线路中的 CZ 门保真度，我们先测量原子丢失。实测表明，丢失率可作为门在线路中实际性能的一项间接指标。本文所用的随机基准测试、簇态线路与非局域线路中，每个量子比特每个 CZ 门的丢失率一致（[图 5C](#F005)）。此外，两种线路每次运行的丢失数均服从泊松分布，未发现大规模丢失事件的证据（[图 S8C](#F013)）。

<a id="F013"></a>

**Source:** PDF p.19 · 印刷页 19 · F013

### Fig. S8

**Placed near:** [S021](#S021) · PDF p.4–5 · 印刷页 4–5

![Fig. S8](assets/figures/F013.webp)

<a id="C015"></a>

**Original caption:** [FIG. S8](#F013). **Nonlocal circuit setup and supplementary data.** (**A**) Atom images for the CZ gate locations for the nonlocal circuit in [Fig. 4](#F004) (cluster state circuit repeats the first two nearest-neighbor moves). (**B**) Sampling from 10-qubit circuit, showing first 30 unordered outcomes. (**C**) Distribution of atoms lost per shot (out of 20 atoms total), for the 670,890 shots for the cluster state circuit and the 26,140 shots for the nonlocal circuit. The solid curves are a sum of Poissonian fits of the loss distributions for each different number of CZ gates.

**中文图注:** [图 S8](#F013)．**非局域线路设置及补充数据。**（A）[图 4](#F004) 所述非局域线路各 CZ 门位置的原子图像（簇态线路重复前两次最近邻移动）。（B）从 10 量子比特线路采样，展示前 30 个未排序结果。（C）每次运行丢失的原子数（总计 20 个原子）的分布，来自簇态线路的 670,890 次运行和非局域线路的 26,140 次运行。实线是各 CZ 门数量对应的丢失分布分别作泊松拟合后再相加的结果。

<a id="S022"></a>

**Source:** PDF p.5 · 印刷页 5 · S022

**Original:** Next, we sample from the output of this circuit, by measuring all qubits in the Pauli $Z$ basis and plotting the probability of each outcome ordered by theoretical expectation. For random states, the ideal probability distribution $p(x)$ is an exponentially distributed Porter-Thomas distribution PT$(x)$ [[49](#R049)]. Such probability distributions can be studied using cross-entropy benchmarking (XEB), where $\text{XEB}=2^{n}\sum_{x}q(x)p(x)-1$ for outcomes $x$ and system size $n$. The ideal value in the absence of noise is given by the second moment of the probability distribution, $\text{XEB}_{\text{ideal}}=2^{n}\sum_{x}p^{2}(x)-1$, often called the collision probability, for which the Porter-Thomas distribution PT$(x)$ has $\text{XEB}_{\text{ideal}}=1$. We find that the theoretical output distributions of our circuits converge to PT$(x)$ for sufficient depth ([Fig. 5B](#F005) and [fig. S9](#F014)).

**中文:** 接下来，我们在泡利 $Z$ 基下测量所有量子比特，对线路输出采样，并按理论预期的大小排序，绘出各结果的概率。对于随机态，理想概率分布 $p(x)$ 服从指数形式的 Porter–Thomas 分布 PT$(x)$ [[49](#R049)]。可用交叉熵基准测试（XEB）分析此类概率分布。对于结果 $x$ 和系统大小 $n$，定义 $\text{XEB}=2^{n}\sum_x q(x)p(x)-1$。无噪声时的理想值由概率分布二阶矩给出，即 $\text{XEB}_{\text{ideal}}=2^{n}\sum_xp^2(x)-1$，常与碰撞概率联系在一起。对于 Porter–Thomas 分布 PT$(x)$，有 $\text{XEB}_{\text{ideal}}=1$。理论计算显示，线路深度足够时，输出分布收敛至 PT$(x)$（[图 5B](#F005) 与[图 S9](#F014)）。

[核对原图 · XEB 两式](assets/equations/XEB.webp)

#### 解读 · 从采样定义到 XEB

> 给定理论输出概率 $p(x)$、实验分布 $q(x)$，对每次样本计算 $2^np(x)-1$ 再平均，即得文中的 XEB。设 $q$ 为均匀分布，利用 $\sum_xp(x)=1$ 得零。设 $q=p$，则取值由二阶矩决定。Porter–Thomas 极限中 $z=2^np(x)$ 近似均值为 1 的指数变量，二阶矩为 2，因此理想 XEB 接近 1。把 XEB 换算为线路保真度还需要噪声模型。

<a id="S023"></a>

**Source:** PDF p.5 · 印刷页 5 · S023

**Original:** Experimentally, we start by studying the distribution in a 10-qubit circuit, where we can measure the probability of all $2^{N}$ outcomes ([fig. S8B](#F013)). We find that the resulting distribution is similar to PT$(x)$ for outcomes $x$ ([Fig. 5D](#F005)). Next, we extend to sampling from the 20-qubit circuit by binning the outcomes into groups ([Fig. 5E](#F005)). We find that our results are well described by numerical simulations with noise, with decoherence making the distribution closer to the uniform distribution. To characterize the $2^{20}$ sampled outcomes more quantitatively, in [Fig. 5F](#F005) we compare XEB for the 20-qubit circuit sampling distribution to numerical simulations, and find good agreement for the same error model across three different circuit depths [[38](#R038)]. While we do not directly probe the CZ gate fidelity as in [Fig. 4](#F004), the combination of low atom loss per gate and agreement with numerical simulations suggests high-fidelity performance in these complex nonlocal circuits.

**中文:** 实验先从 10 量子比特线路着手，此时可以测量全部 $2^{N}$ 个结果的概率（[图 S8B](#F013)）。所得结果分布接近 PT$(x)$（[图 5D](#F005)）。随后我们在 20 量子比特线路中采样，并将结果分组（[图 5E](#F005)）。含噪声的数值模拟很好地描述了实验结果，其中退相干使分布更趋近于均匀。为更定量地表征这 $2^{20}$ 种采样结果，[图 5F](#F005) 将 20 量子比特线路采样分布的 XEB 与数值模拟相比较。在三种线路深度下，同一个误差模型都与实验吻合良好 [[38](#R038)]。虽然这里没有像[图 4](#F004) 那样直接探查 CZ 门保真度，但每门原子丢失较低、且结果与数值模拟一致，两点合起来表明这些复杂非局域线路很可能实现了高保真运行。

<a id="H006"></a>

**Source:** PDF p.5 · 印刷页 5 · H006

## 讨论与展望

**Original heading:** Discussion and outlook

<a id="page-6"></a>

<a id="S024"></a>

**Source:** PDF p.5–6 · 印刷页 5–6 · S024

**Original:** Our results pave the way for practical fault-tolerant quantum computation with atomic processors. Corresponding to more than 3$\times$ improvement from our previous CZ gates used in below-threshold performance of a surface code logical qubit [[35](#R035)], these higher fidelities, in combination with improving single-qubit operations, should enable $>10\times$ below-threshold QEC performance, while leveraging the ability to detect atom loss errors [[39](#R039)]. These improved fidelities were achieved with $\approx 1.7\times$ higher Rabi frequency, requiring suppression of coupling to $\ket{r^{\prime}}$, stronger blockade with closer spacing, improved Rydberg coherence ($T_{2}^{*}$), as well as fast calibration of the gate pulse [[38](#R038)]. We find that the remaining CZ gate errors are dominated by Rydberg state lifetime and intermediate state scattering. Through technical improvements to further suppress coupling to $\ket{r^{\prime}}$ and improve the Rydberg $T_{2}^{*}$, we expect that reaching 99.9-99.95% raw CZ fidelity will be achievable by scaling up the available laser power ([fig. S6](#F011)).

**中文:** 我们的结果为使用原子处理器实现实用容错量子计算奠定基础。相对于此前使表面码逻辑量子比特达到阈值以下运行的 CZ 门 [[35](#R035)]，性能提升超过 3 倍。若同时改善单量子比特操作，并利用可探测的原子丢失误差 [[39](#R039)]，这些较高保真度应能使量子纠错性能达到阈值以下逾 10 倍的水平。为实现这些保真度，我们采用约为此前 $1.7$ 倍的拉比频率，并抑制与 $\ket{r^{\prime}}$ 的耦合，缩小间距以增强阻塞，改善里德堡相干时间 $T_2^*$，同时快速校准门脉冲 [[38](#R038)]。研究表明，剩余 CZ 误差主要来自里德堡态有限寿命和中间态散射。若技术改进能进一步抑制与 $\ket{r^{\prime}}$ 的耦合并改善里德堡 $T_2^*$，我们预计增加可用激光功率后，原始 CZ 保真度可达 99.9–99.95%（[图 S6](#F011)）。

<a id="S025"></a>

**Source:** PDF p.6 · 印刷页 6 · S025

**Original:** Future work will focus on implementing these high-fidelity entangling gates across larger atomic systems with up to $10,000$ or more qubits, for instance leveraging efficient beam shaping [[50](#R050)], fast beam scanning [[34](#R034), [51](#R051), [52](#R052)], higher-power and pulsed lasers [[53](#R053)], and different Rydberg excitation schemes [[25](#R025), [29](#R029)]. Furthermore, our techniques can be extended to other gate schemes, including entangling gates at constant atomic velocity [[32](#R032)] and multi-qubit gates such as CCZ [[24](#R024), [54](#R054)].

**中文:** 今后的工作将着重把这些高保真纠缠门扩展到具有 10,000 个乃至更多量子比特的原子系统。例如，可采用高效光束整形 [[50](#R050)]、快速光束扫描 [[34](#R034), [51](#R051), [52](#R052)]、更高功率的激光器和脉冲激光 [[53](#R053)]，以及其他里德堡激发方案 [[25](#R025), [29](#R029)]。这些技术还可以推广到其他门方案，包括原子匀速运动时实施的纠缠门 [[32](#R032)]，以及 CCZ 等多量子比特门 [[24](#R024), [54](#R054)]。

<a id="S026"></a>

**Source:** PDF p.6 · 印刷页 6 · S026

**Original:** The high-fidelity quantum circuits demonstrated in this work form the basis for wide-ranging explorations of highly-entangled quantum systems and fault-tolerant architectures. Extensions of our nonlocal circuits could be used to simulate nonlocal quantum models, including efficient encoding of fermions with qubits [[55](#R055)] and models for gravity [[56](#R056)]. Additionally, such circuits can be used to probe complex properties of quantum many-body systems, providing optimal system-size-independent sample complexity for measuring linear observables [[57](#R057)]. Most significantly, implementing complex nonlocal circuits with high fidelity should enable the realization of high-rate quantum error correcting codes to achieve low error rates on large numbers of logical qubits [[6](#R006), [7](#R007)].

**中文:** 本文展示的高保真量子线路为广泛研究高度纠缠量子系统和容错架构提供了基础。扩展后的非局域线路可用于模拟非局域量子模型，例如用量子比特高效编码费米子 [[55](#R055)] 和模拟引力模型 [[56](#R056)]。此类线路还可探测量子多体系统的复杂性质，并以与系统大小无关的最优样本复杂度测量线性可观测量 [[57](#R057)]。尤其是，高保真实现复杂的非局域线路，应可支持实现高码率量子纠错码，使大量逻辑量子比特以低误差率运行 [[6](#R006), [7](#R007)]。

<a id="S027"></a>

**Source:** PDF p.6 · 印刷页 6 · S027

**Original:** **Acknowledgments:** We thank Oana Bazavan, Matteo Bergonzoni, Oriol Rubies Bigorda, Sergio Cantu, Michael Gullans, Dominik Hangleiter, Jonas Helsen, Simon Hollerith, Dhruv Kedar, Sylvain de Léséleuc, Alexander Lukin, James MacArthur, Tom Manovitz, Ognjen Marković, Takuya Matsubara, Stefan Ostermann, Guido Pupillo, Xiangkai Sun, and Tout Wang for fruitful discussions. We especially thank Simon Hollerith for his careful reading and feedback on the manuscript. **Funding:** We acknowledge financial support from the US Department of Energy (DOE/LBNL Quantum Systems Accelerator Center, grant number DE-AC02-05CH11231), the IARPA and the Army Research Office, under the Entangled Logical Qubits program (Cooperative Agreement Number W911NF-23-2-0219), DARPA MeasQuIT program (grant number HR0011-24-9-0359), the Center for Ultracold Atoms (an NSF Physics Frontier Center, grant number PHY-2317134), the National Science Foundation (grant numbers PHY-2012023, CCF-2313084, and NVQL grant PHY-2410716), Wellcome Leap Quantum for Bio program, and QuEra Computing. S.J.E. acknowledges support from the National Defense Science and Engineering Graduate (NDSEG) fellowship. M.X. acknowledges support from the Harvard Quantum Initiative Postdoctoral Fellowship in Science and Engineering.

**中文:** **致谢。** 感谢 Oana Bazavan、Matteo Bergonzoni、Oriol Rubies Bigorda、Sergio Cantu、Michael Gullans、Dominik Hangleiter、Jonas Helsen、Simon Hollerith、Dhruv Kedar、Sylvain de Léséleuc、Alexander Lukin、James MacArthur、Tom Manovitz、Ognjen Marković、Takuya Matsubara、Stefan Ostermann、Guido Pupillo、Xiangkai Sun 和 Tout Wang 的深入讨论。特别感谢 Simon Hollerith 仔细审读文稿并提出反馈。**资助。** 本研究得到美国能源部（DOE/LBNL 量子系统加速器中心，项目 DE-AC02-05CH11231）、IARPA 和美国陆军研究办公室（纠缠逻辑量子比特项目，合作协议 W911NF-23-2-0219）、DARPA MeasQuIT 项目（HR0011-24-9-0359）、超冷原子中心（美国国家科学基金会物理前沿中心，PHY-2317134）、美国国家科学基金会（PHY-2012023、CCF-2313084 及 NVQL 项目 PHY-2410716）、Wellcome Leap Quantum for Bio 项目和 QuEra Computing 的资助。S.J.E. 获美国国防科学与工程研究生奖学金（NDSEG）资助。M.X. 获哈佛量子计划科学与工程博士后奖学金资助。

<a id="S028"></a>

**Source:** PDF p.6 · 印刷页 6 · S028

**Original:** **Author contributions:** S.J.E., M.X., S.H.L., and A.A.G. contributed to building the experimental setup, performed measurements, analyzed the data, and developed gate error understanding. J.P.B.A., N.M., and C.K. carried out theoretical analysis and numerical simulations of quantum circuits. M.K. and D.B. contributed to understanding error sources and initial development of gate improvements. All work was supervised by M.G., V.V., and M.D.L. All authors contributed to the project vision, discussed the results, and contributed to the manuscript.

**中文:** **作者贡献。** S.J.E.、M.X.、S.H.L. 和 A.A.G. 参与搭建实验系统、实施测量、分析数据并研究门误差。J.P.B.A.、N.M. 和 C.K. 负责量子线路的理论分析与数值模拟。M.K. 和 D.B. 参与研究误差来源以及门改进方案的早期开发。M.G.、V.V. 和 M.D.L. 指导全部工作。所有作者均参与制定项目目标、讨论结果与撰写文稿。

<a id="S029"></a>

**Source:** PDF p.6 · 印刷页 6 · S029

**Original:** **Competing interests:** M.G., V.V., and M.D.L. are co-founders and shareholders, V.V. is Chief Technology Officer, M.G. is a consultant, M.D.L. is Chief Scientist, J.P.B.A. has served as a consultant, N.M. was a part-time employee, and C.K. is an employee of QuEra Computing.

**中文:** **利益冲突。** 就 QuEra Computing 而言，M.G.、V.V. 和 M.D.L. 是联合创始人及股东，V.V. 是首席技术官，M.G. 担任顾问，M.D.L. 是首席科学家，J.P.B.A. 曾担任顾问，N.M. 曾是兼职员工，C.K. 是公司员工。

<a id="S030"></a>

**Source:** PDF p.6 · 印刷页 6 · S030

**Original:** **Data, code, and materials availability:** All data are available in the manuscript and the supplementary materials.

**中文:** **数据、代码与材料可用性。** 全部数据均见论文正文和补充材料。

<a id="H007"></a>

**Source:** PDF p.6 · 印刷页 6 · H007

## 参考文献

**Original heading:** References

<a id="R001"></a>

**Source:** PDF p.6 · 印刷页 6 · R001

**Original:** [1] J. Preskill, Quantum computing in the NISQ era and beyond. Quantum **2**, 79 (2018).

**中文:** **题名：** NISQ 时代及其后的量子计算。 原刊信息：[1] J. Preskill, Quantum computing in the NISQ era and beyond. Quantum **2**, 79 (2018).

<a id="R002"></a>

**Source:** PDF p.6 · 印刷页 6 · R002

**Original:** [2] A. G. Fowler, M. Mariantoni, J. M. Martinis, A. N. Cleland, Surface codes: Towards practical large-scale quantum computation. Physical Review A **86**, 032324 (2012).

**中文:** **题名：** 表面码：迈向实用的大规模量子计算。 原刊信息：[2] A. G. Fowler, M. Mariantoni, J. M. Martinis, A. N. Cleland, Surface codes: Towards practical large-scale quantum computation. Physical Review A **86**, 032324 (2012).

<a id="R003"></a>

**Source:** PDF p.6 · 印刷页 6 · R003

**Original:** [3] M. E. Beverland, et al., Assessing requirements to scale to practical quantum advantage (2022), https://arxiv.org/abs/2211.07629.

**中文:** **题名：** 评估扩展到实用量子优势所需的资源。 原刊信息：[3] M. E. Beverland, et al., Assessing requirements to scale to practical quantum advantage (2022), https://arxiv.org/abs/2211.07629.

<a id="R004"></a>

**Source:** PDF p.6 · 印刷页 6 · R004

**Original:** [4] C. Gidney, How to factor 2048 bit RSA integers with less than a million noisy qubits (2025), https://arxiv.org/abs/2505.15917.

**中文:** **题名：** 如何用不到一百万个有噪量子比特分解 2048 位 RSA 整数。 原刊信息：[4] C. Gidney, How to factor 2048 bit RSA integers with less than a million noisy qubits (2025), https://arxiv.org/abs/2505.15917.

<a id="R005"></a>

**Source:** PDF p.6 · 印刷页 6 · R005

**Original:** [5] A. Gu, J. P. Bonilla Ataides, M. D. Lukin, S. F. Yelin, Scalable neural decoders for practical fault-tolerant quantum computation (2026), https://arxiv.org/pdf/2604.08358.

**中文:** **题名：** 面向实用容错量子计算的可扩展神经解码器。 原刊信息：[5] A. Gu, J. P. Bonilla Ataides, M. D. Lukin, S. F. Yelin, Scalable neural decoders for practical fault-tolerant quantum computation (2026), https://arxiv.org/pdf/2604.08358.

<a id="R006"></a>

**Source:** PDF p.6 · 印刷页 6 · R006

**Original:** [6] S. Bravyi, et al., High-threshold and low-overhead fault-tolerant quantum memory. Nature **627**, 778–782 (2024).

**中文:** **题名：** 高阈值、低开销的容错量子存储。 原刊信息：[6] S. Bravyi, et al., High-threshold and low-overhead fault-tolerant quantum memory. Nature **627**, 778–782 (2024).

<a id="R007"></a>

**Source:** PDF p.6 · 印刷页 6 · R007

**Original:** [7] Q. Xu, et al., Constant-overhead fault-tolerant quantum computation with reconfigurable atom arrays. Nature Physics **20**, 1084–1090 (2024).

**中文:** **题名：** 基于可重构原子阵列的恒定开销容错量子计算。 原刊信息：[7] Q. Xu, et al., Constant-overhead fault-tolerant quantum computation with reconfigurable atom arrays. Nature Physics **20**, 1084–1090 (2024).

<a id="R008"></a>

**Source:** PDF p.6 · 印刷页 6 · R008

**Original:** [8] M. Cain, et al., Correlated decoding of logical algorithms with transversal gates. Physical Review Letters **133**, 240602 (2024).

**中文:** **题名：** 具有横向门的逻辑算法的相关解码。 原刊信息：[8] M. Cain, et al., Correlated decoding of logical algorithms with transversal gates. Physical Review Letters **133**, 240602 (2024).

<a id="R009"></a>

**Source:** PDF p.6 · 印刷页 6 · R009

**Original:** [9] H. Zhou, et al., Low-overhead transversal fault tolerance for universal quantum computation. Nature **646**, 303–308 (2025).

**中文:** **题名：** 通用量子计算的低开销横向容错。 原刊信息：[9] H. Zhou, et al., Low-overhead transversal fault tolerance for universal quantum computation. Nature **646**, 303–308 (2025).

<a id="R010"></a>

**Source:** PDF p.6 · 印刷页 6 · R010

**Original:** [10] D. Bluvstein, et al., A quantum processor based on coherent transport of entangled atom arrays. Nature **604**, 451–456 (2022).

**中文:** **题名：** 基于纠缠原子阵列相干输运的量子处理器。 原刊信息：[10] D. Bluvstein, et al., A quantum processor based on coherent transport of entangled atom arrays. Nature **604**, 451–456 (2022).

<a id="R011"></a>

**Source:** PDF p.6 · 印刷页 6 · R011

**Original:** [11] H. J. Manetsch, et al., A tweezer array with 6,100 highly coherent atomic qubits. Nature **647**, 60–67 (2025).

**中文:** **题名：** 包含 6100 个高相干原子量子比特的光镊阵列。 原刊信息：[11] H. J. Manetsch, et al., A tweezer array with 6,100 highly coherent atomic qubits. Nature **647**, 60–67 (2025).

<a id="page-7"></a>

<a id="R012"></a>

**Source:** PDF p.6–7 · 印刷页 6–7 · R012

**Original:** [12] R. Tao, M. Ammenwerth, F. Gyger, I. Bloch, J. Zeiher, High-fidelity detection of large-scale atom arrays in an optical lattice. Physical Review Letters **133**, 013401 (2024).

**中文:** **题名：** 光晶格中大规模原子阵列的高保真探测。 原刊信息：[12] R. Tao, M. Ammenwerth, F. Gyger, I. Bloch, J. Zeiher, High-fidelity detection of large-scale atom arrays in an optical lattice. Physical Review Letters **133**, 013401 (2024).

<a id="R013"></a>

**Source:** PDF p.7 · 印刷页 7 · R013

**Original:** [13] N.-C. Chiu, et al., Continuous operation of a coherent 3,000-qubit system. Nature **646**, 1075–1080 (2025).

**中文:** **题名：** 相干 3000 量子比特系统的连续运行。 原刊信息：[13] N.-C. Chiu, et al., Continuous operation of a coherent 3,000-qubit system. Nature **646**, 1075–1080 (2025).

<a id="R014"></a>

**Source:** PDF p.7 · 印刷页 7 · R014

**Original:** [14] Y. Li, Y. Bao, M. Peper, C. Li, J. D. Thompson, Fast, continuous and coherent atom replacement in a neutral atom qubit array (2025), https://arxiv.org/abs/2506.15633.

**中文:** **题名：** 中性原子量子比特阵列中的快速、连续、相干原子补充。 原刊信息：[14] Y. Li, Y. Bao, M. Peper, C. Li, J. D. Thompson, Fast, continuous and coherent atom replacement in a neutral atom qubit array (2025), https://arxiv.org/abs/2506.15633.

<a id="R015"></a>

**Source:** PDF p.7 · 印刷页 7 · R015

**Original:** [15] M. A. Norcia, et al., Iterative assembly of 171Yb atom arrays with cavity-enhanced optical lattices. PRX Quantum **5**, 030316 (2024).

**中文:** **题名：** 用腔增强光晶格迭代组装镱-171 原子阵列。 原刊信息：[15] M. A. Norcia, et al., Iterative assembly of 171Yb atom arrays with cavity-enhanced optical lattices. PRX Quantum **5**, 030316 (2024).

<a id="R016"></a>

**Source:** PDF p.7 · 印刷页 7 · R016

**Original:** [16] D. Bluvstein, et al., Logical quantum processor based on reconfigurable atom arrays. Nature **626**, 58–65 (2024).

**中文:** **题名：** 基于可重构原子阵列的逻辑量子处理器。 原刊信息：[16] D. Bluvstein, et al., Logical quantum processor based on reconfigurable atom arrays. Nature **626**, 58–65 (2024).

<a id="R017"></a>

**Source:** PDF p.7 · 印刷页 7 · R017

**Original:** [17] P. S. Rodriguez, et al., Experimental demonstration of logical magic state distillation. Nature **645**, 620–625 (2025).

**中文:** **题名：** 逻辑魔态蒸馏的实验演示。 原刊信息：[17] P. S. Rodriguez, et al., Experimental demonstration of logical magic state distillation. Nature **645**, 620–625 (2025).

<a id="R018"></a>

**Source:** PDF p.7 · 印刷页 7 · R018

**Original:** [18] J. A. Muniz, et al., Repeated ancilla reuse for logical computation on a neutral atom quantum computer. Physical Review X **15**, 041040 (2025).

**中文:** **题名：** 中性原子量子计算机上为逻辑计算反复复用辅助量子比特。 原刊信息：[18] J. A. Muniz, et al., Repeated ancilla reuse for logical computation on a neutral atom quantum computer. Physical Review X **15**, 041040 (2025).

<a id="R019"></a>

**Source:** PDF p.7 · 印刷页 7 · R019

**Original:** [19] B. W. Reichardt, et al., Fault-tolerant quantum computation with a neutral atom processor (2024), https://arxiv.org/abs/2411.11822.

**中文:** **题名：** 使用中性原子处理器进行容错量子计算。 原刊信息：[19] B. W. Reichardt, et al., Fault-tolerant quantum computation with a neutral atom processor (2024), https://arxiv.org/abs/2411.11822.

<a id="R020"></a>

**Source:** PDF p.7 · 印刷页 7 · R020

**Original:** [20] D. Jaksch, et al., Fast quantum gates for neutral atoms. Phys. Rev. Lett. **85**, 2208–2211 (2000).

**中文:** **题名：** 中性原子的快速量子门。 原刊信息：[20] D. Jaksch, et al., Fast quantum gates for neutral atoms. Phys. Rev. Lett. **85**, 2208–2211 (2000).

<a id="R021"></a>

**Source:** PDF p.7 · 印刷页 7 · R021

**Original:** [21] M. Saffman, T. G. Walker, K. Mølmer, Quantum information with Rydberg atoms. Reviews of Modern Physics **82**, 2313 (2010).

**中文:** **题名：** 利用里德堡原子处理量子信息。 原刊信息：[21] M. Saffman, T. G. Walker, K. Mølmer, Quantum information with Rydberg atoms. Reviews of Modern Physics **82**, 2313 (2010).

<a id="R022"></a>

**Source:** PDF p.7 · 印刷页 7 · R022

**Original:** [22] H. Levine, et al., Parallel implementation of high-fidelity multiqubit gates with neutral atoms. Physical Review Letters **123**, 170503 (2019).

**中文:** **题名：** 高保真多量子比特门的并行实现。 原刊信息：[22] H. Levine, et al., Parallel implementation of high-fidelity multiqubit gates with neutral atoms. Physical Review Letters **123**, 170503 (2019).

<a id="R023"></a>

**Source:** PDF p.7 · 印刷页 7 · R023

**Original:** [23] T. M. Graham, et al., Rydberg-mediated entanglement in a two-dimensional neutral atom qubit array. Physical Review Letters **123**, 230501 (2019).

**中文:** **题名：** 二维中性原子量子比特阵列中由里德堡相互作用介导的纠缠。 原刊信息：[23] T. M. Graham, et al., Rydberg-mediated entanglement in a two-dimensional neutral atom qubit array. Physical Review Letters **123**, 230501 (2019).

<a id="R024"></a>

**Source:** PDF p.7 · 印刷页 7 · R024

**Original:** [24] S. J. Evered, et al., High-fidelity parallel entangling gates on a neutral-atom quantum computer. Nature **622**, 268–272 (2023).

**中文:** **题名：** 中性原子量子计算机上的高保真并行纠缠门。 原刊信息：[24] S. J. Evered, et al., High-fidelity parallel entangling gates on a neutral-atom quantum computer. Nature **622**, 268–272 (2023).

<a id="R025"></a>

**Source:** PDF p.7 · 印刷页 7 · R025

**Original:** [25] S. Ma, et al., High-fidelity gates and mid-circuit erasure conversion in an atomic qubit. Nature **622**, 279–284 (2023).

**中文:** **题名：** 原子量子比特中的高保真量子门与线路中途擦除转换。 原刊信息：[25] S. Ma, et al., High-fidelity gates and mid-circuit erasure conversion in an atomic qubit. Nature **622**, 279–284 (2023).

<a id="R026"></a>

**Source:** PDF p.7 · 印刷页 7 · R026

**Original:** [26] M. Peper, et al., Spectroscopy and modeling of 171Yb Rydberg states for high-fidelity entangling gates. Physical Review X **15**, 011009 (2025).

**中文:** **题名：** 用于高保真纠缠门的镱-171 里德堡态光谱与建模。 原刊信息：[26] M. Peper, et al., Spectroscopy and modeling of 171Yb Rydberg states for high-fidelity entangling gates. Physical Review X **15**, 011009 (2025).

<a id="R027"></a>

**Source:** PDF p.7 · 印刷页 7 · R027

**Original:** [27] J. A. Muniz, et al., High-fidelity universal gates in the 171Yb ground-state nuclear-spin qubit. PRX Quantum **6**, 020334 (2025).

**中文:** **题名：** 镱-171 基态核自旋量子比特上的高保真通用门。 原刊信息：[27] J. A. Muniz, et al., High-fidelity universal gates in the 171Yb ground-state nuclear-spin qubit. PRX Quantum **6**, 020334 (2025).

<a id="R028"></a>

**Source:** PDF p.7 · 印刷页 7 · R028

**Original:** [28] A. G. Radnaev, et al., Universal neutral-atom quantum computer with individual optical addressing and nondestructive readout. PRX Quantum **6**, 030334 (2025).

**中文:** **题名：** 具备单原子光学寻址和非破坏性读出的通用中性原子量子计算机。 原刊信息：[28] A. G. Radnaev, et al., Universal neutral-atom quantum computer with individual optical addressing and nondestructive readout. PRX Quantum **6**, 030334 (2025).

<a id="R029"></a>

**Source:** PDF p.7 · 印刷页 7 · R029

**Original:** [29] R. B.-S. Tsai, X. Sun, A. L. Shaw, R. Finkelstein, M. Endres, Benchmarking and fidelity response theory of high-fidelity Rydberg entangling gates. PRX Quantum **6**, 010331 (2025).

**中文:** **题名：** 高保真里德堡纠缠门的基准测试与保真度响应理论。 原刊信息：[29] R. B.-S. Tsai, X. Sun, A. L. Shaw, R. Finkelstein, M. Endres, Benchmarking and fidelity response theory of high-fidelity Rydberg entangling gates. PRX Quantum **6**, 010331 (2025).

<a id="R030"></a>

**Source:** PDF p.7 · 印刷页 7 · R030

**Original:** [30] A. Senoo, et al., High-fidelity entanglement and coherent multi-qubit mapping in an atom array (2025), https://arxiv.org/abs/2506.13632.

**中文:** **题名：** 原子阵列中的高保真纠缠和相干多量子比特映射。 原刊信息：[30] A. Senoo, et al., High-fidelity entanglement and coherent multi-qubit mapping in an atom array (2025), https://arxiv.org/abs/2506.13632.

<a id="R031"></a>

**Source:** PDF p.7 · 印刷页 7 · R031

**Original:** [31] R. Lin, et al., Sustaining high-fidelity quantum logic in neutral-atom circuits via mid-circuit operations (2026), https://arxiv.org/abs/2603.01612.

**中文:** **题名：** 通过线路中途操作维持中性原子线路中的高保真量子逻辑。 原刊信息：[31] R. Lin, et al., Sustaining high-fidelity quantum logic in neutral-atom circuits via mid-circuit operations (2026), https://arxiv.org/abs/2603.01612.

<a id="R032"></a>

**Source:** PDF p.7 · 印刷页 7 · R032

**Original:** [32] O. Lib, et al., Velocity-enabled quantum computing with neutral atoms (2026), https://arxiv.org/abs/2603.15561.

**中文:** **题名：** 利用原子速度进行中性原子量子计算。 原刊信息：[32] O. Lib, et al., Velocity-enabled quantum computing with neutral atoms (2026), https://arxiv.org/abs/2603.15561.

<a id="R033"></a>

**Source:** PDF p.7 · 印刷页 7 · R033

**Original:** [33] B. Zhang, et al., Leveraging erasure errors in logical qubits with metastable 171Yb atoms (2025), https://arxiv.org/abs/2506.13724.

**中文:** **题名：** 利用亚稳态镱-171 原子的擦除误差改善逻辑量子比特。 原刊信息：[33] B. Zhang, et al., Leveraging erasure errors in logical qubits with metastable 171Yb atoms (2025), https://arxiv.org/abs/2506.13724.

<a id="R034"></a>

**Source:** PDF p.7 · 印刷页 7 · R034

**Original:** [34] R. Rines, et al., Demonstration of a logical architecture uniting motion and in-place entanglement (2025), https://arxiv.org/abs/2509.13247.

**中文:** **题名：** 结合移动与原位纠缠的逻辑架构演示。 原刊信息：[34] R. Rines, et al., Demonstration of a logical architecture uniting motion and in-place entanglement (2025), https://arxiv.org/abs/2509.13247.

<a id="R035"></a>

**Source:** PDF p.7 · 印刷页 7 · R035

**Original:** [35] D. Bluvstein, et al., A fault-tolerant neutral-atom architecture for universal quantum computation. Nature **649**, 39–46 (2026).

**中文:** **题名：** 用于通用量子计算的容错中性原子架构。 原刊信息：[35] D. Bluvstein, et al., A fault-tolerant neutral-atom architecture for universal quantum computation. Nature **649**, 39–46 (2026).

<a id="R036"></a>

**Source:** PDF p.7 · 印刷页 7 · R036

**Original:** [36] S. Jandura, G. Pupillo, Time-optimal two- and three-qubit gates for Rydberg atoms. Quantum **6**, 712 (2022).

**中文:** **题名：** 里德堡原子的时间最优双量子比特门与三量子比特门。 原刊信息：[36] S. Jandura, G. Pupillo, Time-optimal two- and three-qubit gates for Rydberg atoms. Quantum **6**, 712 (2022).

<a id="R037"></a>

**Source:** PDF p.7 · 印刷页 7 · R037

**Original:** [37] A. Pagano, et al., Error budgeting for a controlled-phase gate with strontium-88 Rydberg atoms. Physical Review Research **4**, 033019 (2022).

**中文:** **题名：** 锶-88 里德堡原子受控相位门的误差预算。 原刊信息：[37] A. Pagano, et al., Error budgeting for a controlled-phase gate with strontium-88 Rydberg atoms. Physical Review Research **4**, 033019 (2022).

<a id="R038"></a>

**Source:** PDF p.7 · 印刷页 7 · R038

**Original:** [38] Materials and methods are available as supplementary materials.

**中文:** 材料与方法见补充材料。

<a id="R039"></a>

**Source:** PDF p.7 · 印刷页 7 · R039

**Original:** [39] G. Baranes, et al., Leveraging qubit loss detection in fault-tolerant quantum algorithms. Physical Review X **16**, 011002 (2026).

**中文:** **题名：** 在容错量子算法中利用量子比特丢失探测。 原刊信息：[39] G. Baranes, et al., Leveraging qubit loss detection in fault-tolerant quantum algorithms. Physical Review X **16**, 011002 (2026).

<a id="R040"></a>

**Source:** PDF p.7 · 印刷页 7 · R040

**Original:** [40] S. J. Evered, et al., Probing the Kitaev honeycomb model on a neutral-atom quantum computer. Nature **645**, 341–347 (2025).

**中文:** **题名：** 在中性原子量子计算机上探测 Kitaev 蜂窝模型。 原刊信息：[40] S. J. Evered, et al., Probing the Kitaev honeycomb model on a neutral-atom quantum computer. Nature **645**, 341–347 (2025).

<a id="R041"></a>

**Source:** PDF p.7 · 印刷页 7 · R041

**Original:** [41] H. Perrin, G. Roger, G. Pupillo, Correlated atom loss as a resource for quantum error correction (2026), https://arxiv.org/pdf/2603.24237.

**中文:** **题名：** 作为量子纠错资源的相关原子丢失。 原刊信息：[41] H. Perrin, G. Roger, G. Pupillo, Correlated atom loss as a resource for quantum error correction (2026), https://arxiv.org/pdf/2603.24237.

<a id="R042"></a>

**Source:** PDF p.7 · 印刷页 7 · R042

**Original:** [42] V. Sivak, et al., Reinforcement learning control of quantum error correction (2025), https://arxiv.org/abs/2511.08493.

**中文:** **题名：** 量子纠错的强化学习控制。 原刊信息：[42] V. Sivak, et al., Reinforcement learning control of quantum error correction (2025), https://arxiv.org/abs/2511.08493.

<a id="R043"></a>

**Source:** PDF p.7 · 印刷页 7 · R043

**Original:** [43] S. Ghosh, D. Hangleiter, J. Helsen, Random regular graph states are complex at almost any depth. PRX Quantum **6**, 040328 (2025).

**中文:** **题名：** 随机正则图态在几乎任意深度都具有复杂性。 原刊信息：[43] S. Ghosh, D. Hangleiter, J. Helsen, Random regular graph states are complex at almost any depth. PRX Quantum **6**, 040328 (2025).

<a id="R044"></a>

**Source:** PDF p.7 · 印刷页 7 · R044

**Original:** [44] M. DeCross, et al., Computational power of random quantum circuits in arbitrary geometries. Physical Review X **15**, 021052 (2025).

**中文:** **题名：** 任意几何结构中随机量子线路的计算能力。 原刊信息：[44] M. DeCross, et al., Computational power of random quantum circuits in arbitrary geometries. Physical Review X **15**, 021052 (2025).

<a id="R045"></a>

**Source:** PDF p.7 · 印刷页 7 · R045

**Original:** [45] P. Hayden, J. Preskill, Black holes as mirrors: Quantum information in random subsystems. Journal of High Energy Physics (2007).

**中文:** **题名：** 作为镜子的黑洞：随机子系统中的量子信息。 原刊信息：[45] P. Hayden, J. Preskill, Black holes as mirrors: Quantum information in random subsystems. Journal of High Energy Physics (2007).

<a id="R046"></a>

**Source:** PDF p.7 · 印刷页 7 · R046

**Original:** [46] A. W. Cross, L. S. Bishop, S. Sheldon, P. D. Nation, J. M. Gambetta, Validating quantum computers using randomized model circuits. Physical Review A **100**, 032328 (2019).

**中文:** **题名：** 用随机模型线路验证量子计算机。 原刊信息：[46] A. W. Cross, L. S. Bishop, S. Sheldon, P. D. Nation, J. M. Gambetta, Validating quantum computers using randomized model circuits. Physical Review A **100**, 032328 (2019).

<a id="R047"></a>

**Source:** PDF p.7 · 印刷页 7 · R047

**Original:** [47] J. Choi, et al., Preparing random states and benchmarking with many-body quantum chaos. Nature **613**, 468–473 (2023).

**中文:** **题名：** 使用多体量子混沌制备随机态并进行基准测试。 原刊信息：[47] J. Choi, et al., Preparing random states and benchmarking with many-body quantum chaos. Nature **613**, 468–473 (2023).

<a id="R048"></a>

**Source:** PDF p.7 · 印刷页 7 · R048

**Original:** [48] F. Arute, et al., Quantum supremacy using a programmable superconducting processor. Nature **574**, 505–510 (2019).

**中文:** **题名：** 利用可编程超导处理器实现量子优越性。 原刊信息：[48] F. Arute, et al., Quantum supremacy using a programmable superconducting processor. Nature **574**, 505–510 (2019).

<a id="R049"></a>

**Source:** PDF p.7 · 印刷页 7 · R049

**Original:** [49] C. E. Porter, R. G. Thomas, Fluctuations of nuclear reaction widths. Physical Review **104**, 483 (1956).

**中文:** **题名：** 核反应宽度的涨落。 原刊信息：[49] C. E. Porter, R. G. Thomas, Fluctuations of nuclear reaction widths. Physical Review **104**, 483 (1956).

<a id="R050"></a>

**Source:** PDF p.7 · 印刷页 7 · R050

**Original:** [50] S. Ebadi, et al., Quantum phases of matter on a 256-atom programmable quantum simulator. Nature **595**, 227–232 (2021).

**中文:** **题名：** 256 原子可编程量子模拟器中的物质的量子相。 原刊信息：[50] S. Ebadi, et al., Quantum phases of matter on a 256-atom programmable quantum simulator. Nature **595**, 227–232 (2021).

<a id="R051"></a>

**Source:** PDF p.7 · 印刷页 7 · R051

**Original:** [51] X. Wei, et al., A 10 megahertz spatial light modulator (2026), https://arxiv.org/pdf/2601.08906v1.

**中文:** **题名：** 一种 10 MHz 空间光调制器。 原刊信息：[51] X. Wei, et al., A 10 megahertz spatial light modulator (2026), https://arxiv.org/pdf/2601.08906v1.

<a id="R052"></a>

**Source:** PDF p.7 · 印刷页 7 · R052

**Original:** [52] E. Bytyqi, J. Sinclair, J. Ramette, V. Vuletić, Device for MHz-rate rastering of arbitrary 2D optical potentials (2026), http://arxiv.org/abs/2602.16025.

**中文:** **题名：** 用于对任意二维光势进行 MHz 速率栅格扫描的装置。 原刊信息：[52] E. Bytyqi, J. Sinclair, J. Ramette, V. Vuletić, Device for MHz-rate rastering of arbitrary 2D optical potentials (2026), http://arxiv.org/abs/2602.16025.

<a id="R053"></a>

**Source:** PDF p.7 · 印刷页 7 · R053

**Original:** [53] Y. Chew, et al., Ultrafast energy exchange between two single Rydberg atoms on a nanosecond timescale. Nature Photonics **16**, 724–729 (2022).

**中文:** **题名：** 两个独立里德堡原子之间纳秒尺度的超快能量交换。 原刊信息：[53] Y. Chew, et al., Ultrafast energy exchange between two single Rydberg atoms on a nanosecond timescale. Nature Photonics **16**, 724–729 (2022).

<a id="R054"></a>

**Source:** PDF p.7 · 印刷页 7 · R054

**Original:** [54] A. Cao, et al., Multi-qubit gates and Schrödinger cat states in an optical clock. Nature **634**, 315–320 (2024).

**中文:** **题名：** 光钟中的多量子比特门与薛定谔猫态。 原刊信息：[54] A. Cao, et al., Multi-qubit gates and Schrödinger cat states in an optical clock. Nature **634**, 315–320 (2024).

<a id="R055"></a>

**Source:** PDF p.7 · 印刷页 7 · R055

**Original:** [55] N. Maskara, M. Kalinowski, D. Gonzalez-Cuadra, M. D. Lukin, Fast simulation of fermions with reconfigurable qubits (2025), http://arxiv.org/abs/2509.08898.

**中文:** **题名：** 用可重构量子比特快速模拟费米子。 原刊信息：[55] N. Maskara, M. Kalinowski, D. Gonzalez-Cuadra, M. D. Lukin, Fast simulation of fermions with reconfigurable qubits (2025), http://arxiv.org/abs/2509.08898.

<a id="page-8"></a>

<a id="R056"></a>

**Source:** PDF p.7–8 · 印刷页 7–8 · R056

**Original:** [56] R. Sahay, M. D. Lukin, J. Cotler, Emergent holographic forces from tensor networks and criticality. Physical Review X **15**, 021078 (2025).

**中文:** **题名：** 由张量网络与临界性涌现的全息力。 原刊信息：[56] R. Sahay, M. D. Lukin, J. Cotler, Emergent holographic forces from tensor networks and criticality. Physical Review X **15**, 021078 (2025).

<a id="R057"></a>

**Source:** PDF p.8 · 印刷页 8 · R057

**Original:** [57] H.-Y. Huang, R. Kueng, J. Preskill, Predicting many properties of a quantum system from very few measurements. Nature Physics **16**, 1050–1057 (2020).

**中文:** **题名：** 由极少量测量预测量子系统的多种性质。 原刊信息：[57] H.-Y. Huang, R. Kueng, J. Preskill, Predicting many properties of a quantum system from very few measurements. Nature Physics **16**, 1050–1057 (2020).

<a id="R058"></a>

**Source:** PDF p.8 · 印刷页 8 · R058

**Original:** [58] M. O. Brown, T. Thiele, C. Kiehl, T.-W. Hsu, C. A. Regal, Gray-molasses optical-tweezer loading: Controlling collisions for scaling atom-array assembly. Physical Review X **9**, 011057 (2019).

**中文:** **题名：** 灰摩擦冷却下的光镊装载：控制碰撞以扩展原子阵列组装。 原刊信息：[58] M. O. Brown, T. Thiele, C. Kiehl, T.-W. Hsu, C. A. Regal, Gray-molasses optical-tweezer loading: Controlling collisions for scaling atom-array assembly. Physical Review X **9**, 011057 (2019).

<a id="R059"></a>

**Source:** PDF p.8 · 印刷页 8 · R059

**Original:** [59] H. Levine, et al., Dispersive optical systems for scalable Raman driving of hyperfine qubits. Physical Review A **105**, 032618 (2022).

**中文:** **题名：** 面向超精细量子比特可扩展拉曼驱动的色散光学系统。 原刊信息：[59] H. Levine, et al., Dispersive optical systems for scalable Raman driving of hyperfine qubits. Physical Review A **105**, 032618 (2022).

<a id="R060"></a>

**Source:** PDF p.8 · 印刷页 8 · R060

**Original:** [60] N. Šibalić, J. D. Pritchard, C. S. Adams, K. J. Weatherill, ARC: An open-source library for calculating properties of alkali Rydberg atoms. Computer Physics Communications **220**, 319–331 (2017).

**中文:** **题名：** ARC：用于计算碱金属里德堡原子性质的开源库。 原刊信息：[60] N. Šibalić, J. D. Pritchard, C. S. Adams, K. J. Weatherill, ARC: An open-source library for calculating properties of alkali Rydberg atoms. Computer Physics Communications **220**, 319–331 (2017).

<a id="R061"></a>

**Source:** PDF p.8 · 印刷页 8 · R061

**Original:** [61] M. S. Safronova, U. I. Safronova, Critically evaluated theoretical energies, lifetimes, hyperfine constants, and multipole polarizabilities in 87Rb. Physical Review A **83**, 052508 (2011).

**中文:** **题名：** 对铷-87 的理论能量、寿命、超精细常数和多极极化率的评估。 原刊信息：[61] M. S. Safronova, U. I. Safronova, Critically evaluated theoretical energies, lifetimes, hyperfine constants, and multipole polarizabilities in 87Rb. Physical Review A **83**, 052508 (2011).

<a id="R062"></a>

**Source:** PDF p.8 · 印刷页 8 · R062

**Original:** [62] T. Denecker, et al., Measurement and feed-forward correction of the fast phase noise of lasers (2024), https://arxiv.org/abs/2411.10021.

**中文:** **题名：** 激光快速相位噪声的测量与前馈校正。 原刊信息：[62] T. Denecker, et al., Measurement and feed-forward correction of the fast phase noise of lasers (2024), https://arxiv.org/abs/2411.10021.

<a id="R063"></a>

**Source:** PDF p.8 · 印刷页 8 · R063

**Original:** [63] C. Tuchendler, A. M. Lance, A. Browaeys, Y. R. P. Sortais, P. Grangier, Energy distribution and cooling of a single atom in an optical tweezer. Physical Review A **78**, 033425 (2008).

**中文:** **题名：** 单原子在光镊中的能量分布与冷却。 原刊信息：[63] C. Tuchendler, A. M. Lance, A. Browaeys, Y. R. P. Sortais, P. Grangier, Energy distribution and cooling of a single atom in an optical tweezer. Physical Review A **78**, 033425 (2008).

<a id="R064"></a>

**Source:** PDF p.8 · 印刷页 8 · R064

**Original:** [64] D. N. Page, Average entropy of a subsystem. Phys. Rev. Lett. **71**, 1291–1294 (1993).

**中文:** **题名：** 子系统的平均熵。 原刊信息：[64] D. N. Page, Average entropy of a subsystem. Phys. Rev. Lett. **71**, 1291–1294 (1993).

<a id="R065"></a>

**Source:** PDF p.8 · 印刷页 8 · R065

**Original:** [65] R. Modak, V. Alba, P. Calabrese, Entanglement revivals as a probe of scrambling in finite quantum systems. Journal of Statistical Mechanics: Theory and Experiment **2020**, 083110 (2020).

**中文:** **题名：** 通过纠缠复现探测有限量子系统中的扰乱。 原刊信息：[65] R. Modak, V. Alba, P. Calabrese, Entanglement revivals as a probe of scrambling in finite quantum systems. Journal of Statistical Mechanics: Theory and Experiment **2020**, 083110 (2020).

<a id="R066"></a>

**Source:** PDF p.8 · 印刷页 8 · R066

**Original:** [66] B. Collins, I. Nechita, K. Życzkowski, Random graph states, maximal flow and Fuss–Catalan distributions. Journal of Physics A: Mathematical and Theoretical **43**, 275303 (2010).

**中文:** **题名：** 随机图态、最大流与 Fuss–Catalan 分布。 原刊信息：[66] B. Collins, I. Nechita, K. Życzkowski, Random graph states, maximal flow and Fuss–Catalan distributions. Journal of Physics A: Mathematical and Theoretical **43**, 275303 (2010).

<a id="H008"></a>

**Source:** PDF p.9 · 印刷页 9 · H008

## 补充材料

**Original heading:** Supplementary Materials

<a id="H020"></a>

**Source:** PDF p.9 · 印刷页 9 · H020

### 目录

**Original heading:** Contents

- [1. Experimental system](#H009) · [1. 实验系统](#H009) · 9
- [1.1. Rydberg excitation](#H010) · [1.1. 里德堡激发](#H010) · 9
- [1.2. CZ gate profile and calibration](#H011) · [1.2. CZ 门波形与校准](#H011) · 10
- [2. Benchmarking protocols](#H012) · [2. 基准测试协议](#H012) · 11
- [3. CZ gate error sources](#H013) · [3. CZ 门的误差来源](#H013) · 13
- [3.1. Understanding loss and leakage errors](#H014) · [3.1. 理解丢失与泄漏误差](#H014) · 14
- [3.2. Understanding sensitivity to experimental drift](#H015) · [3.2. 理解对实验漂移的灵敏度](#H015) · 15
- [3.3. Choice of $n$](#H016) · [3.3. 主量子数 $n$ 的选择](#H016) · 16
- [3.4. Path to further improvements in CZ fidelity](#H017) · [3.4. 进一步提高 CZ 保真度的路径](#H017) · 17
- [4. High-fidelity quantum circuits](#H018) · [4. 高保真量子线路](#H018) · 18
- [5. Theoretical analysis of nonlocal circuits](#H019) · [5. 非局域线路的理论分析](#H019) · 20

<a id="H009"></a>

**Source:** PDF p.9 · 印刷页 9 · H009

## 1. 实验系统

**Original heading:** 1. Experimental system

<a id="page-9"></a>

<a id="S031"></a>

**Source:** PDF p.9 · 印刷页 9 · S031

**Original:** Our experiments begin by stochastically loading rubidium-87 atoms from a magneto-optic trap (MOT) into an array of static 852-nm optical tweezers generated with a spatial light modulator (SLM, Hamamatsu X13138-02) using 795-nm lambda-enhanced gray molasses for enhanced loading of $\sim 75\%$ [[58](#R058)]. We rearrange the atoms using a second set of 852-nm optical tweezers generated from two-dimensional acousto-optic deflectors (AODs, DTSX-400, AA Opto-Electronic). For benchmarking gates and performing high-fidelity quantum circuits, we use a reservoir of 374 atoms, and bring up to 20 atoms at a time into the entangling zone ([Fig. S1A](#F006)). We image the atoms with a 0.65-NA objective (Special Optics) onto a CMOS camera (Hamamatsu ORCA-Quest C15550-20UP). Compared to our previous work benchmarking high-fidelity gates in Ref. [[24](#R024)], here we only use 3D polarization gradient cooling (PGC), as we find that errors from atomic temperature form a small part of our overall error budget ([Fig. 3B](#F003)).

**中文:** 实验开始时，我们用 795 nm 的 Λ 增强灰摩擦冷却，把铷-87 原子从磁光阱（MOT）随机装载到空间光调制器（SLM，Hamamatsu X13138-02）生成的 852 nm 静态光镊阵列中，使装载率提高到约 $75\%$ [[58](#R058)]。我们用二维声光偏转器（AOD，DTSX-400，AA Opto-Electronic）生成另一组 852 nm 光镊，用于重排原子。为测量门性能和运行高保真量子线路，储库含 374 个原子，每次最多将 20 个移入纠缠区（[图 S1A](#F006)）。用数值孔径为 0.65 的物镜（Special Optics）将原子成像到 CMOS 相机（Hamamatsu ORCA-Quest C15550-20UP）上。与文献 [[24](#R024)] 中的高保真门基准测试相比，这里只使用三维偏振梯度冷却（PGC），因为原子温度引入的误差只占整体误差预算的一小部分（[图 3B](#F003)）。

<a id="S032"></a>

**Source:** PDF p.9 · 印刷页 9 · S032

**Original:** The qubit states are encoded in the $m_{F}=0$ states in the ground hyperfine manifolds, $\ket{0}=\ket{F=1,m_{F}=0}$ and $\ket{1}=\ket{F=2,m_{F}=0}$, with coherence time $T_{2}>1$s [[35](#R035)]. At the start of the quantum circuits, the qubits are prepared in $\ket{0}$ using Raman-assisted optical pumping. A global Raman beam illuminating the entire array, including atoms in all zones, is used to implement single-qubit operations [[59](#R059)], with an intermediate state detuning of $\sim 550$ GHz to reduce scattering error and achieve fidelities for BB1 composite pulses of $\sim 99.99\%$ [[35](#R035)].

**中文:** 量子比特编码在基态超精细流形的 $m_F=0$ 态上：$\ket{0}=\ket{F=1,m_F=0}$ 和 $\ket{1}=\ket{F=2,m_F=0}$，相干时间为 $T_2>1$ s [[35](#R035)]。在线路开始时，用拉曼辅助光抽运把量子比特制备到 $\ket{0}$。用照射所有分区、覆盖整个阵列的全局拉曼光束实施单量子比特操作 [[59](#R059)]。中间态失谐约为 $550$ GHz，以减小散射误差，使 BB1 复合脉冲保真度达到约 $99.99\%$ [[35](#R035)]。

<a id="S033"></a>

**Source:** PDF p.9 · 印刷页 9 · S033

**Original:** We implement loss-resolved qubit readout, as described in Ref. [[35](#R035)]. In this approach, state-selective qubit readout is achieved using a one-dimensional state-selective optical lattice potential, which pins one of the two qubit states and allows us to move the other with a moving AOD trap. We split the two qubit states into two different vertical positions in the entangling zone, and then we move them in parallel to the bottom of the reservoir zone to image them. This approach retains the majority of atoms, enabling us to reuse the qubits in subsequent repetitions, in addition to refilling from the large reservoir. Throughout this work, we perform 40-80 repeated experiments before loading an atom array from the MOT.

**中文:** 我们采用文献 [[35](#R035)] 的可识别原子丢失的量子比特读出方法。态选择性读出通过一维态选择性光晶格势实现，它固定两个量子比特态中的一个，另一个则可由 AOD 移动光阱搬运。我们在纠缠区把两个量子比特态分离到两个不同的纵向位置，再并行移到储库区底部进行成像。这种方法保留了绝大多数原子，因此除了从大型储库补充原子外，还能在后续重复中复用量子比特。本文各项实验均先重复 40–80 次，再从磁光阱重新装载原子阵列。

<a id="S034"></a>

**Source:** PDF p.9 · 印刷页 9 · S034

**Original:** The entangling zone used for benchmarking CZ gates and realizing high-fidelity circuits consists of 17 total gate sites. For benchmarking, we typically use a sparse array of 8 gate sites, in order to reduce the effect of decay of Rydberg states to nearby $P$ states on the measured fidelity [[24](#R024)]. Since this effect does not impact quantum circuits, in which CZ gates are spaced further apart in time due to additional time overhead from movement [[35](#R035)], we use the denser arrangement of gate sites for the circuit implementations.

**中文:** 用于 CZ 门基准测试和高保真线路的纠缠区共有 17 个门位。在基准测试中，我们通常选用稀疏排布的 8 个门位，以降低里德堡态衰减到邻近 $P$ 态对实测保真度的影响 [[24](#R024)]。量子线路中，由于移动原子带来额外时间开销，CZ 门在时间上间隔更长 [[35](#R035)]，这一影响不会左右线路结果，所以运行线路时采用更密集的门位排布。

<a id="H010"></a>

**Source:** PDF p.9 · 印刷页 9 · H010

### 1.1. 里德堡激发

**Original heading:** 1.1. Rydberg excitation

<a id="page-10"></a>

<a id="S035"></a>

**Source:** PDF p.9–10 · 印刷页 9–10 · S035

**Original:** For realizing CZ gates, we excite atoms from the qubit state $\ket{1}$ to the Rydberg state 53$S_{1/2}$, using a smooth-amplitude gate (see section below for details) [[24](#R024)]. We use circularly polarized 420-nm and 1015-nm light in a two-photon transition, with an intermediate state detuning of $7.8$ GHz ([Fig. S1B](#F006)). We operate with the pair of atoms within each gate site separated by about 1.73$\mu$m, where the blockade energy is around 950 MHz. We pulse the traps off for a few hundred nanoseconds during the gate.

**中文:** 为实现 CZ 门，我们用平滑振幅门脉冲，把原子从量子比特态 $\ket{1}$ 激发到里德堡态 $53S_{1/2}$（详见下一节）[[24](#R024)]。双光子跃迁使用波长为 420 nm 和 1015 nm 的圆偏振光，中间态失谐为 $7.8$ GHz（[图 S1B](#F006)）。每个门位的两个原子相距约 $1.73\,\mu\mathrm m$，对应阻塞能约为 950 MHz。施门时关闭光阱几百纳秒。

<a id="S036"></a>

**Source:** PDF p.10 · 印刷页 10 · S036

**Original:** The laser systems for Rydberg excitation are the same as reported in Ref. [[24](#R024)]. By operating red-detuned from the intermediate state, we ensure that the $\sigma^{-}$ polarized 420-nm light is further detuned for the other qubit state $\ket{0}$. The $\sigma^{+}$ polarized $1015$-nm laser primarily couples to $\ket{r}$ with $m_{J}=-1/2$ in this magnetic field configuration, but also couples to the other $m_{J}=+1/2$ Rydberg state $\ket{r^{\prime}}$ with a two-photon Rabi frequency suppressed by a factor of three. To mitigate the effect of this spurious coupling, we increase our bias magnetic field strength to $B=13.7$ G, with a larger $38.5$ MHz splitting between the two Rydberg levels than in our previous work. As in previous work, staying close to the dark state during the two-photon Rydberg excitation is crucial for reducing scattering error [[24](#R024)]. This suppression is achieved by choosing the detuning of the Rydberg gate to start with a positive sign. As a result, the peak Rabi frequency occurs at negative detuning. The combination of magnetic field direction and laser polarization ensures that at peak Rabi frequency, we remain far detuned from $\ket{r^{\prime}}$, to reduce unwanted excitation to this Rydberg state.

**中文:** 里德堡激发激光系统与文献 [[24](#R024)] 所述相同。相对中间态采用红失谐，可使 $\sigma^-$ 偏振的 420 nm 光对另一个量子比特态 $\ket{0}$ 的失谐更大。在此磁场配置下，$\sigma^+$ 偏振的 1015 nm 激光主要耦合到 $m_J=-1/2$ 的 $\ket{r}$，也会耦合到另一个 $m_J=+1/2$ 的里德堡态 $\ket{r^{\prime}}$，其双光子拉比频率为前者的三分之一。为减小这种非预期耦合，我们把偏置磁场提高到 $B=13.7$ G，使两个里德堡能级之间的劈裂达到 $38.5$ MHz，较此前工作更大。与此前工作相同，双光子里德堡激发过程中保持接近暗态，对减小散射误差至关重要 [[24](#R024)]。为此将里德堡门的初始失谐取为正值，拉比频率达到峰值时的失谐因此为负。磁场方向和激光偏振的配合使系统在峰值拉比频率时仍与 $\ket{r^{\prime}}$ 大幅失谐，从而减少进入此态的非预期激发。

<a id="S037"></a>

**Source:** PDF p.10 · 印刷页 10 · S037

**Original:** We use high Rabi frequencies reaching a peak of $\Omega\approx 2\pi\times 17$ MHz in this work. The effective single-photon Rabi frequencies of the two legs of the two-photon transition are $\Omega_{\text{420,peak}}=2\pi\times 670$ MHz and $\Omega_{\text{1015}}=2\pi\times 460$ MHz for the peak 420-nm and 1015-nm intensities, respectively. The two-photon Rabi frequency is given by $\Omega=\sqrt{3/4}\frac{\Omega_{\text{420,peak}}\Omega_{\text{1015}}}{2\Delta}$, where the prefactor of $\sqrt{3/4}$ comes from the presence of multiple intermediate states [[24](#R024)]. To achieve these high Rabi frequencies, we generate circularly symmetric beams with Gaussian waists of roughly 30 microns and 35 microns for the 420-nm and 1015-nm beams, respectively, to cover a one-dimensional entangling zone. The $420$-nm laser beam profile is Gaussian and is created by displaying a phase grating on the SLM (Hamamatsu). The $1015$-nm laser beam profile is a circular tophat profile created by the SLM (Hamamatsu). These Rydberg beams are stabilized on cameras between each sequence, using active feedback to piezo-controlled mirrors.

**中文:** 本文采用高拉比频率，峰值达 $\Omega\approx2\pi\times17$ MHz。双光子跃迁两段对应的有效单光子拉比频率分别为 $\Omega_{\text{420,peak}}=2\pi\times670$ MHz 和 $\Omega_{\text{1015}}=2\pi\times460$ MHz，对应 420 nm 和 1015 nm 光的峰值强度。双光子拉比频率为 $\Omega=\sqrt{3/4}\frac{\Omega_{\text{420,peak}}\Omega_{\text{1015}}}{2\Delta}$，系数 $\sqrt{3/4}$ 源于存在多个中间态 [[24](#R024)]。为达到这样的拉比频率并覆盖一维纠缠区，我们生成圆对称光束，420 nm 与 1015 nm 光束的高斯束腰分别约为 30 和 35 微米。420 nm 光为高斯分布，由空间光调制器（Hamamatsu）上的相位光栅生成。1015 nm 光的轮廓为圆形平顶，也由空间光调制器（Hamamatsu）生成。两次序列之间，用相机监测光束，并向压电控制反射镜施加主动反馈来稳定两束里德堡光。

[核对原图 · 双光子拉比频率](assets/equations/Rabi.webp)

#### 解读 · 双光子拉比频率的来由

> 当中间态失谐远大于两条单光子耦合时，可在低阶近似下消去中间态。两个耦合在有效哈密顿量中相乘，再除以失谐。本文多个中间态通道的矩阵元另贡献 $\sqrt{3/4}$ 的系数。用[表 S1](#T001) 的 MHz 数值代入约得 17.1 MHz（这里同时把角频率除以 $2\pi$）。这是峰值及大失谐估计，精确的布居和散射仍由完整模型决定。

<a id="H011"></a>

**Source:** PDF p.10 · 印刷页 10 · H011

### 1.2. CZ 门波形与校准

**Original heading:** 1.2. CZ gate profile and calibration

<a id="S038"></a>

**Source:** PDF p.10 · 印刷页 10 · S038

**Original:** We use the following parametrization for the smooth-amplitude gate in this work, with phase profile $\phi(t)$ and Rabi frequency profile $\Omega_{420}(t)$:

**中文:** 本文的平滑振幅门采用以下参数化形式。$\phi(t)$ 是相位波形，$\Omega_{420}(t)$ 是拉比频率波形：

<a id="E001"></a>

**Source:** PDF p.11 · 印刷页 11 · E001

$$
\Omega_{420}(t)/\Omega_{420,\mathrm{peak}} =\Omega_{0}+A\mathrm{sech}[\omega_{\Omega}\tau]^{\alpha},
$$

[核对原图](assets/equations/E001.webp)

<a id="E002"></a>

**Source:** PDF p.11 · 印刷页 11 · E002

$$
\Omega_{0} =\frac{A_{\mathrm{min}}\cosh[\omega_{\Omega}T/2]^{\alpha}-A_{\mathrm{max}}}{\cosh[\omega_{\Omega}T/2]^{\alpha}-1},
$$

[核对原图](assets/equations/E002.webp)

<a id="E003"></a>

**Source:** PDF p.11 · 印刷页 11 · E003

$$
A =\frac{(A_{\mathrm{max}}-A_{\mathrm{min}})\cosh[\omega_{\Omega}T/2]^{\alpha}}{\cosh[\omega_{\Omega}T/2]^{\alpha}-1},
$$

[核对原图](assets/equations/E003.webp)

<a id="E004"></a>

**Source:** PDF p.11 · 印刷页 11 · E004

$$
\phi(t) =\delta_{0}\,\tau+B\tanh(\lambda\,\tau),
$$

[核对原图](assets/equations/E004.webp)

<a id="page-11"></a>

<a id="S039"></a>

**Source:** PDF p.11 · 印刷页 11 · S039

**Original:** where $\tau=t-T/2$.

**中文:** 其中 $\tau=t-T/2$。

#### 解读 · 振幅边界条件与相位控制

> 令 $C=\cosh(\omega_\Omega T/2)^\alpha$。把 $\tau=0$ 和 $\tau=\pm T/2$ 代入振幅公式，分别得到归一化振幅 $A_{\max}$ 和 $A_{\min}$。联立 $\Omega_0+A=A_{\max}$ 与 $\Omega_0+A/C=A_{\min}$，可复得上方两条系数公式。相位的时间导数为 $\delta_0+B\lambda\operatorname{sech}^2(\lambda\tau)$。把导数读成失谐时需沿用实验所用的旋转框架符号。在实验中还叠加了切比雪夫振幅修正。

<a id="S040"></a>

**Source:** PDF p.11 · 印刷页 11 · S040

**Original:** Theoretical parameters for ideal smooth amplitude gates are given in our earlier work [[24](#R024)]. The following parameters are the experimental values used in [Fig. 2B](#F002):

**中文:** 理想平滑振幅门的理论参数已在此前工作中给出 [[24](#R024)]。以下是[图 2B](#F002) 使用的实验参数：

<a id="E005"></a>

**Source:** PDF p.11 · 印刷页 11 · E005

$$
A_{\mathrm{min}} =-0.1565,\qquad B =-2\pi\times 0.3569,
$$

[核对原图](assets/equations/E005.webp)

<a id="E006"></a>

**Source:** PDF p.11 · 印刷页 11 · E006

$$
A_{\mathrm{max}} =0.9622,\qquad \lambda =1.1195\,\Omega,
$$

[核对原图](assets/equations/E006.webp)

<a id="E007"></a>

**Source:** PDF p.11 · 印刷页 11 · E007

$$
\omega_{\Omega} =-0.2962\,\Omega,\qquad \delta_{0} =0.775\,\Omega,
$$

[核对原图](assets/equations/E007.webp)

<a id="E008"></a>

**Source:** PDF p.11 · 印刷页 11 · E008

$$
\alpha =0.3,
$$

[核对原图](assets/equations/E008.webp)

<a id="S041"></a>

**Source:** PDF p.11 · 印刷页 11 · S041

**Original:** For the other experiments, the parameters are similar, with small adjustments from performing recalibration. To compensate for pulse imperfections arising from our experimental setup, we additionally apply amplitude pulse corrections in the form of Chebyshev polynomials $T_{n}(t)=\cos\!\big(n\arccos(t/t_{\text{max}})\big)$ [[25](#R025)], which we sum together with coefficients $c_{n}$ and multiply by the amplitude profile. We find that most of these corrections have optimal coefficients near zero ($<0.01$). There is, however, a finite value of $c_{1}=-0.214$ for the linear correction $T_{1}(t)=t/t_{\text{max}}$. Adding this term improves the fidelity at the $\sim 0.02-0.03\%$ level. We attribute its nonzero optimal value to imperfections in our experimental setup which make the pulse asymmetric.

**中文:** 其他实验的参数相近，重校准时会作小幅调整。为补偿实验装置引起的脉冲缺陷，我们还以切比雪夫多项式形式修正脉冲振幅，即 $T_n(t)=\cos\!\big(n\arccos(t/t_{\text{max}})\big)$ [[25](#R025)]。各项按系数 $c_n$ 相加后乘入振幅波形。多数修正项的最优系数接近零（$<0.01$），但线性修正 $T_1(t)=t/t_{\text{max}}$ 的系数为 $c_1=-0.214$。加入该项使保真度提高约 0.02–0.03 个百分点。我们认为，该项的最优系数不为零，是因为实验装置的缺陷使脉冲产生不对称。

<a id="S042"></a>

**Source:** PDF p.11 · 印刷页 11 · S042

**Original:** We calibrate the CZ gate experimentally by starting from close to a theoretically optimal gate, and then scanning individual gate parameters to maximize the return probability of the echo RB sequence. Compared to our previous work [[24](#R024)], here we are able to detect loss errors using state-selective readout, and we observe that this can be helpful in gaining intuition for the calibration process. First, the loss postselected fidelity is very sensitive to certain parameters such as detuning, but relatively insensitive to other parameters such as pulse duration. This observation is consistent with the role of different gate parameters: certain parameters more strongly affect the gate trajectory, which determines the population returning to the ground hyperfine manifold and loss error, whereas other parameters primarily determine the accumulated phase during the gate and the resulting phase error. Relatedly, we observe that at the beginning of calibration, the optimal parameters for raw and loss-postselected fidelity can differ, but as the gate becomes calibrated, the optimal parameter values converge to be the same. We find that this convergence can be a useful proxy for determining whether the gate is optimally calibrated. While in this work we find that our simple calibration method works robustly, more optimal methods could improve the speed of calibration, such as using a more ideal Hessian basis for scanning [[27](#R027)], and automated calibration via Nelder-Mead optimization or machine learning.

**中文:** 实验校准 CZ 门时，从接近理论最优的门开始，逐个扫描门参数，使 echo RB 序列的返回概率最大化。与此前的工作 [[24](#R024)] 相比，这里能用态选择性读出探测丢失误差，这有助于理解校准过程。首先，丢失后选择保真度对失谐等参数非常敏感，对脉冲时长等另一些参数则相对不敏感。这与各参数的作用一致：有些参数更强地影响门的演化轨迹，进而决定回到基态超精细流形的布居和丢失误差；另一些参数主要决定门内累积相位和相应的相位误差。我们还发现，校准初期分别使原始保真度和丢失后选择保真度最优的参数可能不同，随校准推进，两者逐渐收敛到相同值。这个现象可用于间接判断门是否已调到最优。本文的简单校准方法运行稳定，而采用更合适的 Hessian 基来扫描 [[27](#R027)]，或使用 Nelder–Mead 优化或机器学习作自动校准，都可能进一步提高校准速度。

#### 解读 · 将校准与表征分开读

> [图 1C](#F001) 用选定门深处的返回概率扫描参数，先提高测量效率；[图 2B](#F002) 用多个门深的衰减提取每门保真度。校准中的原始与无丢失最优点趋同，是这套装置上看见的经验判据。近理论最优的初值、较稳定的光束和态选择性读出都帮助它工作。

<a id="H012"></a>

**Source:** PDF p.11 · 印刷页 11 · H012

## 2. 基准测试协议

**Original heading:** 2. Benchmarking protocols

<a id="S043"></a>

**Source:** PDF p.11 · 印刷页 11 · S043

**Original:** We use global randomized benchmarking (RB) sequences in this work, mostly focusing on RB sequences which include global single-qubit $X$ gates between pairs of CZ gates. We find that this benchmarking scheme is a robust way to calibrate and track the fidelity of CZ gates over time. The results are averaged over 8 CZ gate sites, for which the gate performance is relatively homogeneous ([Fig. S2C](#F007)). To assess the effects of our readout protocol on the measured fidelity, we perform two variants of this RB sequence: (a) with an additional single-qubit Raman $\pi$ pulse before readout and (b) using resonant blowout of $F=2$ instead of state-selective readout. We observe that all three sequences result in consistent measured fidelities ([Fig. S2A](#F007)-B).

**中文:** 本文使用全局随机基准测试（RB）序列，主要采用在成对 CZ 门之间插入全局单量子比特 $X$ 门的方案。我们发现，此方法可以稳定地校准并跟踪 CZ 门保真度。结果对 8 个 CZ 门位取平均，这些门位的性能相对均匀（[图 S2C](#F007)）。为判断读出协议对测得保真度的影响，我们运行两种变体：（a）在读出前增加一个单量子比特拉曼 $\pi$ 脉冲；（b）以共振吹出 $F=2$ 取代态选择性读出。三种序列测得的保真度一致（[图 S2A](#F007)–B）。

<a id="page-12"></a>

<a id="S044"></a>

**Source:** PDF p.11–12 · 印刷页 11–12 · S044

**Original:** To check the sensitivity of the measured gate fidelities to the exact benchmarking sequence, we additionally measure the fidelity in the symmetric stabilizer benchmarking (SSB) sequence developed in Ref. [[29](#R029)]. This benchmarking sequence was designed to be insensitive to single-qubit gate errors compared to the echo RB sequence, for which sufficiently large single-qubit error rates can lead to an underestimation of the CZ fidelity [[29](#R029)]. For our experiment, we expect that the single-qubit fidelity is sufficiently high, and that the two benchmarking schemes should offer consistent results [[29](#R029)]. In contrast to the echo RB sequence, in which the global $X$ gate between a pair of consecutive CZ gates eliminates the effect of accumulated single-qubit phase during the gate pulse, the SSB sequence is sensitive to the single-qubit phase of the CZ gate, which arises both from the gate trajectory and from the 420-nm differential lightshift on the qubit states. We first calibrate the CZ gate using echo RB, and then optimize the single-qubit phase $Z(\phi)$ in the SSB sequence ([Fig. S3B](#F008)). We verify that the optimal single-qubit phase is independent of the number of CZ gates, which we find useful for verifying that there is no bias from other possible spurious single-qubit phases in the sequence. We find that the CZ gate fidelity measured with the SSB sequence agrees with that obtained from our echo RB sequence, which shows that the fidelity can be maintained in applications where an echo pulse cannot be applied between adjacent CZ gates.

**中文:** 为检验门保真度测量对具体序列的依赖，我们也用文献 [[29](#R029)] 的对称稳定子基准测试（SSB）测量保真度。这个序列专门设计为对单量子比特门误差不敏感。相比之下，在 echo RB 中，单量子比特误差率足够高时会低估 CZ 保真度 [[29](#R029)]。在本实验中，我们预计单量子比特保真度足够高，两种方法应给出一致结果 [[29](#R029)]。Echo RB 在相邻两个 CZ 之间施加全局 $X$ 门，消除门脉冲期间积累的单量子比特相位。SSB 则对这个相位敏感，它来自门的演化轨迹和 420 nm 光在量子比特态之间造成的差分光移。我们先用 echo RB 校准 CZ，再优化 SSB 序列中的单量子比特相位 $Z(\phi)$（[图 S3B](#F008)）。验证最优相位与 CZ 门数量无关，有助于确认序列中没有其他非预期单量子比特相位造成偏差。SSB 测得的 CZ 保真度与 echo RB 一致，说明在无法在相邻 CZ 之间加入回波脉冲的应用中也能维持这种保真度。

<a id="page-13"></a>

<a id="S045"></a>

**Source:** PDF p.12–13 · 印刷页 12–13 · S045

**Original:** Finally, we test two different trap configurations for benchmarking the gate. For the CZ gate benchmarking data presented in [Figs. 1](#F001)-3, we place two SLM traps close to each other to form the gate site. In quantum circuits with reconfigurable atom positions and connectivity, we typically perform gates between static and moving arrays of traps. In [Fig. 4A](#F004), we check that the fidelity is comparable when the gate sites are composed of an AOD and an SLM trap to when both sites are SLM traps. The AOD-SLM trap configuration is used when performing CZ gates for the cluster state and nonlocal circuits presented in [Figs. 4](#F004)-5.

**中文:** 最后，我们用两种光阱配置对门作基准测试。[图 1](#F001)–3 的 CZ 基准测试使用两个彼此靠近的 SLM 光阱构成一个门位。在线路中，原子位置和连接可重构，门通常在静止光阱阵列和移动光阱阵列之间实施。[图 4A](#F004) 检验由一个 AOD 光阱和一个 SLM 光阱组成的门位，其保真度是否与两个 SLM 光阱的相当。[图 4](#F004)–5 中簇态线路与非局域线路的 CZ 门均采用 AOD–SLM 配置。

<a id="H013"></a>

**Source:** PDF p.13 · 印刷页 13 · H013

## 3. CZ 门的误差来源

**Original heading:** 3. CZ gate error sources

<a id="S046"></a>

**Source:** PDF p.13 · 印刷页 13 · S046

**Original:** The experimental gate errors can be largely explained by our numerical error model ([Fig. 3B](#F003)). We compute the errors in the system through a combination of exact diagonalization and simulation of incoherent error sources [[24](#R024), [29](#R029)], with relevant parameters such as $T_{1}$ and $T_{2}^{*}$ informed by experimental measurements. We numerically model the Hamiltonian of our two-photon Rydberg excitation of 87Rb atoms, which includes the qubit states $|0\rangle,|1\rangle$, three excited states in the 6P3/2 hyperfine manifold with $m_{F}=1$ and $F=1,2,3$, and two Rydberg states with $m_{J}=+1/2$ and $m_{J}=-1/2$ (see diagram in [Fig. S1B](#F006)). We apply the exact smooth-amplitude gate pulse in the numerical model, ignoring the effect of the finite rise time of the AOM. A finite rise time effectively applies a Gaussian window function in the frequency domain to the amplitude profile. The measured rise time of the 420-nm AOMs is around $10$ns, therefore, the smooth pulse profile does not contain high-frequency components which would fall outside the window function.

**中文:** 实验门误差大体可由数值误差模型解释（[图 3B](#F003)）。我们结合精确对角化和非相干误差源模拟计算系统误差 [[24](#R024), [29](#R029)]，其中 $T_1$ 与 $T_2^*$ 等参数以实测为依据。我们对铷-87 双光子里德堡激发的哈密顿量进行数值建模，包含量子比特态 $\ket{0},\ket{1}$，$6P_{3/2}$ 超精细流形中 $m_F=1$ 且 $F=1,2,3$ 的三个激发态，以及 $m_J=+1/2$ 与 $m_J=-1/2$ 的两个里德堡态（见[图 S1B](#F006)）。数值模型施加完整的平滑振幅门脉冲，忽略声光调制器（AOM）有限上升时间的影响。有限上升时间等效于在频域对振幅波形施加高斯窗。420 nm 光的 AOM 实测上升时间约为 10 ns，因此平滑脉冲中没有超出该窗的高频分量。

<a id="S047"></a>

**Source:** PDF p.13 · 印刷页 13 · S047

**Original:** To model the incoherent error sources, intermediate-state scattering, and Rydberg lifetime, we compare the full density-matrix simulation, including an additional leakage state [[24](#R024)], with calculations using the decay rate equation with the corresponding population in the intermediate states and Rydberg state. We find that the difference between these two methods is negligible. We measure the Rydberg lifetime $T_{1}$ to be roughly $80\mu$s in our experiment (with Rydberg lasers off), similar to the theoretical prediction of $72\mu$s given by the Alkali Rydberg Calculator [[60](#R060)]. We assume the lifetime of the intermediate states to be $110$ns [[61](#R061)]. To model the effects of intensity, frequency, and position noise of the Rydberg beams, we adapt the Fidelity Response Theory (FRT) developed in Ref. [[29](#R029)] to the two-photon excitation configuration. One key difference for two-photon excitation is that intensity noise can be converted to frequency noise, due to the presence of a large ground-Rydberg lightshift. We numerically find that the relative intensity noise (RIN) and frequency noise of both the $1015$-nm laser, which is filtered by a ULE cavity, and the $420$-nm laser, which is frequency-doubled from a Ti-Sapphire laser [[62](#R062)], lead to negligible errors. Instead, frequency noise of the gate pulse is dominated by position fluctuations of the laser beams, which leads to time-dependent variations in the lightshifts. This is validated by direct measurements of the $T_{2}^{*}$ coherence between $\ket{1}$ and $\ket{r}$ ([Table S1](#T001)). In particular, we measure independent decoherence contributions from finite atomic temperature, compared to frequency noise induced by the $420$-nm and $1015$-nm lasers through three different $\ket{1}$-$\ket{r}$ Ramsey $T_{2}^{*}$ measurements. During the wait time between the two $\pi/2$ Rydberg pulses we either (a) keep both Rydberg lasers off, (b) keep only the 1015-nm laser on, or (c) keep only the 420-nm laser on. From the $T_{2}^{*}$ measured in the absence of any Rydberg lasers, we estimate the atom temperature to be around $12\mu$K from a Doppler decoherence model, similar to estimates from drop-recapture measurements [[63](#R063)].

**中文:** 为了建立中间态散射与里德堡态有限寿命这两类非相干误差的模型，我们比较了含一个额外泄漏态的完整密度矩阵模拟 [[24](#R024)]，与基于中间态和里德堡态布居、用衰减速率方程进行的计算。两种方法的差别可忽略。实验测得里德堡寿命 $T_1$ 约为 $80\,\mu\mathrm{s}$（关闭里德堡激光），接近碱金属里德堡计算器（ARC）[[60](#R060)] 给出的理论值 $72\,\mu\mathrm{s}$。中间态寿命取 110 ns [[61](#R061)]。为模拟里德堡光束的强度、频率和位置噪声，我们把文献 [[29](#R029)] 的保真度响应理论（FRT）推广到双光子激发构型。一个关键区别是，较大的基态与里德堡态间光移会将强度噪声转化为频率噪声。数值结果显示，经超低热膨胀（ULE）腔滤波的 1015 nm 激光，以及由钛宝石激光器倍频得到的 420 nm 激光 [[62](#R062)]，其相对强度噪声（RIN）和频率噪声所致误差均可忽略。门脉冲的频率噪声主要来自光束位置波动，使光移随时间变化。对 $\ket{1}$ 与 $\ket{r}$ 之间 $T_2^*$ 的直接测量验证了这一点（[表 S1](#T001)）。具体而言，我们用三组 $\ket{1}$–$\ket{r}$ 的 Ramsey $T_2^*$ 测量，区分有限原子温度与 420 nm、1015 nm 激光各自引起的频率噪声对退相干的贡献。两次 $\pi/2$ 里德堡脉冲之间分别采取：（a）关闭两束里德堡激光；（b）只打开 1015 nm 光；（c）只打开 420 nm 光。根据无里德堡激光时测得的 $T_2^*$ 和多普勒退相干模型，估计原子温度约为 $12\,\mu\mathrm K$，与释放再俘获测量的估值相近 [[63](#R063)]。

<a id="T001"></a>

**Source:** PDF p.14 · 印刷页 14 · T001

### Table S1

**Placed near:** [S047](#S047) · PDF p.13 · 印刷页 13

![Table S1](assets/tables/T001.webp)

<a id="C009"></a>

**Original caption:** [TABLE S1](#T001). **Experiment parameters.** Parameters which are used for our numerical simulations of the experiment, informed by our measurements. The value for $T_{1}$ is given by the Alkali Rydberg Calculator (ARC) [[60](#R060)].

**中文图注:** [表 S1](#T001)．**实验参数。** 数值模拟所用的实验参数，取值以测量为依据。$T_1$ 的表中取值来自碱金属里德堡计算器（ARC）[[60](#R060)]。

| English | 中文 | Value / 数值 |
|---|---|---|
| Peak two-photon Rabi frequency | 峰值双光子拉比频率 | $\Omega=2\pi\times 17$ MHz |
| Single-photon 420-nm Rabi frequency | 420 nm 单光子拉比频率 | $\Omega_{\text{420}}=2\pi\times 670$ MHz |
| Single-photon 1015-nm Rabi frequency | 1015 nm 单光子拉比频率 | $\Omega_{\text{1015}}=2\pi\times 460$ MHz |
| Intermediate state detuning | 中间态失谐 | $\Delta=2\pi\times 7.8$ GHz |
| $T_{2}^{*}$ for $\ket{1}$-$\ket{r}$ with no Rydberg light | $\ket{1}$–$\ket{r}$ 的 $T_2^*$（关闭里德堡光） | $4.7$ $\mu$s |
| $T_{2}^{*}$ for $\ket{1}$-$\ket{r}$ with 420-nm light on | $\ket{1}$–$\ket{r}$ 的 $T_2^*$（开启 420 nm 光） | $3.8$ $\mu$s |
| $T_{2}^{*}$ for $\ket{1}$-$\ket{r}$ with 1015-nm light on | $\ket{1}$–$\ket{r}$ 的 $T_2^*$（开启 1015 nm 光） | $2.8$ $\mu$s |
| $T_{1}$ of Rydberg state ($53S$) | 里德堡态（$53S$）的 $T_1$ | 72 $\mu$s |

<a id="S048"></a>

**Source:** PDF p.13 · 印刷页 13 · S048

**Original:** We additionally model the position errors of the atoms, which are composed of the motional spread of atoms at finite temperatures and variation in tweezer trap positions. The latter may originate from misalignment or relative focus between the two tweezers, in particular for the AOD-SLM trap configuration, which leads to a variation of the interatomic spacing. As a result, the blockade energy, which scales approximately as $r^{-6}$, will vary across the array, for example causing different detunings due to the light shift from the doubly-occupied Rydberg pair state $\ket{rr}$. At $12\mu$K with a radial trapping frequency of around $80$kHz and axial trapping frequency of around $20$kHz, the atom motional spread has a standard deviation of approximately $70$nm in the radial direction and $270$nm in the axial direction. To estimate the infidelity due to position error in the SLM-SLM trap configuration, where the position spread mainly comes from finite temperature effects, we sample from a Gaussian distribution with a standard deviation of $100$nm ($400$nm) to generate radial (axial) position errors. We obtain the blockade energy $V_{\mathrm{blockade}}(r)$ as a function of gate site spacing $r$ using the Alkali Rydberg Calculator [[60](#R060)]. We generate $10,000$ sampled blockade energy values and use them in the gate pulse Hamiltonian optimized at $V_{\mathrm{blockade}}=$950 MHz to obtain a mean infidelity of around $0.001\%$ resulting from position errors. In the AOD-SLM configuration, we scan the focal plane of the SLM tweezers and ensure the traps are aligned in the axial direction. We further fine tune the relative in-plane positions of the AOD-SLM tweezers by optimizing on site-resolved fidelities.

**中文:** 我们还对原子位置误差建模，它包括有限温度导致的原子运动展宽，以及光镊阱位置的变化。后者可能来自两个光镊对准偏差或焦度差，尤其是在 AOD–SLM 配置下，会使原子间距变化。因此，近似按 $r^{-6}$ 缩放的阻塞能在阵列上并不一致。例如，双里德堡占据态 $\ket{rr}$ 的光移会使失谐各不相同。当温度为 $12\,\mu\mathrm K$、径向俘获频率约 80 kHz、轴向俘获频率约 20 kHz 时，原子运动的标准差在径向约为 70 nm、轴向约为 270 nm。SLM–SLM 配置下的位置展宽主要源于有限温度。为估计该配置的位置误差造成的保真度损失，我们对标准差为 100 nm（径向）和 400 nm（轴向）的高斯分布采样。借助碱金属里德堡计算器 [[60](#R060)] 得到阻塞能 $V_{\mathrm{blockade}}(r)$ 随门位间距 $r$ 的关系。对阻塞能抽取 10,000 个样本，并代入在 950 MHz 阻塞能处优化得到的门脉冲哈密顿量，得到由位置误差引起的平均保真度损失约为 $0.001\%$。对 AOD–SLM 配置，我们扫描 SLM 光镊焦平面，使两阱在轴向对准，再按各门位保真度进一步微调两组光镊在平面内的相对位置。

#### 解读 · 为什么间距校准影响误差

> 在范德华阻塞区，$V\propto r^{-6}$ 给出小位移的一阶相对扰动 $\delta V/V\approx-6\delta r/r$。模型把位置波动转换为不同的 里德堡 阻塞能，再对固定波形的结果取平均。AOD–SLM 有额外的相对对焦和面内位置自由度，需分门位优化。有限阻塞的相位影响不能直接由移动距离本身读出。

<a id="page-14"></a>

<a id="S049"></a>

**Source:** PDF p.13–14 · 印刷页 13–14 · S049

**Original:** We also estimate the error due to off-resonant excitation to the $m_{J}=+1/2$ Rydberg state $|r^{\prime}\rangle$. This coupling grows rapidly as we increase the Rabi frequency ([Fig. S6a](#F011),c). This can be alleviated by increasing the Zeeman splitting between the Rydberg states and fine tuning the phase profile of the gate. With $38.5$ MHz Zeeman splitting and $2\pi\times 17$ MHz peak Rabi frequency, we numerically find that the error due to coupling to $|r^{\prime}\rangle$ can be reduced to below $0.005\%$ with further optimization of the phase profile. In particular, the off-resonant excitation fraction is not simply given by $\Omega^{2}/4\Delta_{\text{Zeeman}}^{2}$ but can form a nearly closed trajectory with appropriately chosen phase profiles. In [Table S2](#T002), we specify a range for the $m_{J}=+1/2$ error, corresponding to how well-optimized the pulse profile is.

**中文:** 我们还估计了非共振激发到 $m_J=+1/2$ 里德堡态 $\ket{r^{\prime}}$ 的误差。随着拉比频率升高，这项耦合迅速增强（[图 S6a](#F011)、c）。增大里德堡态的塞曼劈裂并微调门的相位波形可缓解这一效应。塞曼劈裂为 $38.5$ MHz、峰值拉比频率为 $2\pi\times17$ MHz 时，数值计算表明，进一步优化相位波形可将与 $\ket{r^{\prime}}$ 的耦合误差降到 $0.005\%$ 以下。具体而言，非共振激发比例并非简单等于 $\Omega^2/4\Delta_{\text{Zeeman}}^2$，恰当选择相位波形可使演化轨迹近乎闭合。[表 S2](#T002) 给出 $m_J=+1/2$ 导致的误差范围，对应不同的脉冲波形优化程度。

<a id="T002"></a>

**Source:** PDF p.14 · 印刷页 14 · T002

### Table S2

**Placed near:** [S049](#S049) · PDF p.13–14 · 印刷页 13–14

![Table S2](assets/tables/T002.webp)

<a id="C010"></a>

**Original caption:** [TABLE S2](#T002). **Error budget for the smooth-amplitude gate used in this work.** Values plotted in [Fig. 3B](#F003) for the current configuration. Scattering errors for the qubit state $\ket{0}$ originate from off-resonant scattering from the 420-nm light. The range for the contribution from coupling to the other Rydberg $m_{J}$ level $\ket{r^{\prime}}$ relates to optimization of the gate profile (see text).

**中文图注:** [表 S2](#T002)．**本文平滑振幅门的误差预算。** 表中给出[图 3B](#F003) 现有配置所用数值。量子比特态 $\ket{0}$ 的散射误差源于 420 nm 光的非共振散射。耦合到另一个里德堡 $m_J$ 能级 $\ket{r^{\prime}}$ 的误差取值范围与门波形优化程度有关（见正文）。

| English | 中文 | Value / 数值 |
|---|---|---|
| Scattering $\ket{1}$ | $\ket{1}$ 散射 | 0.028% |
| Scattering $\ket{0}$ | $\ket{0}$ 散射 | 0.018% |
| Rydberg $T_{1}$ | 里德堡态 $T_1$ | 0.046% |
| 1015-nm $T_{2}^{\ast}$ | 1015 nm 光对应 $T_2^*$ | 0.008% |
| 420-nm $T_{2}^{\ast}$ | 420 nm 光对应 $T_2^*$ | 0.001% |
| Doppler $T_{2}^{\ast}$ | 多普勒 $T_2^*$ | 0.007% |
| Rydberg blockade | 里德堡阻塞 | 0.001% |
| Rydberg $m_{J}{=\frac{1}{2}}$ | 里德堡态 $m_J=1/2$ | 0.002–0.030% |
| **Total fidelity** | 总保真度 | **99.861–99.889%** |

<a id="H014"></a>

**Source:** PDF p.14 · 印刷页 14 · H014

### 3.1. 理解丢失与泄漏误差

**Original heading:** 3.1. Understanding loss and leakage errors

<a id="S050"></a>

**Source:** PDF p.14 · 印刷页 14 · S050

**Original:** Loss errors in Rydberg gates can arise from several different sources, including Rydberg decay, intermediate state scattering, miscalibration, $T_{2}^{*}$, and coupling to the other Rydberg level $\ket{r^{\prime}}$. Additionally, decay from the Rydberg state to lower-lying excited states and off-resonant scattering from the intermediate state can potentially result in leakage errors into other hyperfine $m_{F}$ states in the ground-state hyperfine manifold. To estimate the breakdown of different error types, we consider a simple numerical model described in Ref. [[24](#R024)]. We assume that any remaining population in the Rydberg state, which can arise from error in the closure of the gate, blackbody-mediated decay to a nearby Rydberg state, or coupling to the other Rydberg state $|r^{\prime}\rangle$, is converted to loss. This loss conversion occurs because the tweezer traps are turned on within $100$ns after the end of the gate pulse, and the Rydberg state is anti-trapped. With this numerical model, for the parameters used in our experiments, we find that the total numerical error of $0.127\%$ can be decomposed into $0.061\%$ loss error, $0.035\%$ potential leakage error, $0.024\%$ Pauli-Z error, and $0.003\%$ Pauli-X(Y) error. We note that this error budget may overestimate the leakage error and more precise simulations would need to account for several additional effects. For example, excited states are anti-trapped which can lead to loss when the traps are turned back on depending on the exact timing, excited state lifetime, and branching ratios. Additionally, leakage population can be converted to loss by re-excitation in subsequent CZ gates in the benchmarking circuit. Below, we present experimental characterizations which can guide these more detailed numerical simulations.

**中文:** 里德堡门的丢失误差可来自多个途径，包括里德堡衰减、中间态散射、校准偏差、$T_2^*$，以及与另一里德堡能级 $\ket{r^{\prime}}$ 的耦合。此外，里德堡态衰减到较低激发态，以及中间态的非共振散射，都可能产生泄漏，使布居进入基态超精细流形中的其他 $m_F$ 超精细态。为估计各类误差的占比，我们采用文献 [[24](#R024)] 所述的简单数值模型。模型假定留在里德堡态的任何布居都会转化为丢失，其来源可以是门没有完全闭合、黑体辐射介导的衰减进入邻近里德堡态，或耦合到另一里德堡态 $\ket{r^{\prime}}$。门脉冲结束后 100 ns 内重新打开光镊，而光阱对里德堡态呈反俘获，因此会发生这种转换。以实验参数代入该模型，数值总误差 $0.127\%$ 可分解为 $0.061\%$ 的丢失、$0.035\%$ 的潜在泄漏、$0.024\%$ 的泡利 $Z$ 误差和 $0.003\%$ 的泡利 $X(Y)$ 误差。该预算可能高估泄漏误差，更精确的模拟需要考虑多项额外效应。例如，激发态处于反俘获状态，重新开阱后是否丢失取决于具体时序、激发态寿命与分支比。此外，基准测试线路中后续 CZ 门的再次激发也可能把泄漏布居转化为丢失。下文给出的实验表征可为更详细的数值模拟提供依据。

<a id="S051"></a>

**Source:** PDF p.14 · 印刷页 14 · S051

**Original:** To understand the effect of leakage into other $m_{F}$ sublevels, we performed several different measurements. First, as described previously, we compare our randomized benchmarking results with and without the addition of a single-qubit $\pi$ pulse on both qubits before readout ([Fig. 2C](#F002) and [Fig. S2A](#F007)). If the leakage errors are strongly asymmetric between $F=2$ and $F=1$ sublevels, we would measure a different CZ gate fidelity for these two protocols. We instead find that the outcomes are consistent with each other.

**中文:** 为了解泄漏到其他 $m_F$ 子能级的影响，我们实施了几种测量。首先，如前所述，将读出前对两个量子比特都额外施加单量子比特 $\pi$ 脉冲时的结果，与无此脉冲的随机基准测试结果作比较（[图 2C](#F002)、[图 S2A](#F007)）。如果 $F=1$、$F=2$ 子能级的泄漏误差高度不对称，两种协议就会给出不同的 CZ 保真度。实际测得的两组结果一致。

<a id="page-15"></a>

<a id="S052"></a>

**Source:** PDF p.15 · 印刷页 15 · S052

**Original:** Second, in [Fig. S4](#F009), we measure leakage into $F=1$ sublevels from the CZ gates [[29](#R029)]. For this, we perform the echo RB sequence with up to 40 CZ gates, and afterwards push out $F=2$ and perform a single-qubit $\pi$ pulse to transfer $F=1,m_{F}=0$ to $F=2,m_{F}=0$. Then we use our state-selective readout to separately read out $F=1$ and $F=2$ populations, in which $F=2$ population is optically pumped to the dark state of the state-selective lattice and $F=1$ population remains in a bright state [[35](#R035)]. We plot the mean population measured in $F=1$, which consists of population left in the leakage states $m_{F}=+1$ and $m_{F}=-1$. We find that the population increases as $0.008(1)\%$ per qubit per CZ. However, often a leakage error on one atom results in a different type of error on the other atom and therefore is detected in our randomized benchmarking. To understand this, we postselect on the other atom in the pair having correctly returned to the $|0\rangle$ state at the end of the sequence, and find that the leakage population is $0.004(1)\%$ per qubit per CZ. This suggests that our measured fidelity might be overestimated by $\sim 2\times 0.004\%$. Future work can employ similar techniques combined with population transfer between $m_{F}$ levels to map out the full leakage populations, in particular for the $F=2$ manifold. Additionally, studying how leakage is converted to loss through re-excitation to Rydberg states in subsequent CZ gates is another important avenue for understanding leakage and loss in this high-fidelity regime and their impact in fault-tolerant quantum circuits. Practically, we observe no signature of large-scale correlated loss events down to the $\sim 10^{-5}-10^{-6}$ level in the cluster state and nonlocal circuits ([Fig. S8](#F013)), suggesting that leakage does not lead to detrimental correlated loss events in our complex quantum circuits.

**中文:** 其次，[图 S4](#F009) 测量了 CZ 门引起的、向 $F=1$ 子能级的泄漏 [[29](#R029)]。先运行最多含 40 个 CZ 门的 echo RB，再推出 $F=2$ 的原子，并用一个单量子比特 $\pi$ 脉冲把 $F=1,m_F=0$ 转移到 $F=2,m_F=0$。随后用态选择性读出分别测量 $F=1$ 和 $F=2$ 的布居。$F=2$ 布居被光抽运到态选择性晶格的暗态，$F=1$ 布居仍处于亮态 [[35](#R035)]。图中绘出测得的平均 $F=1$ 布居，也就是留在 $m_F=+1$ 和 $m_F=-1$ 泄漏态中的布居。它以每个量子比特每个 CZ 门 $0.008(1)\%$ 的速率增加。但一个原子的泄漏往往会在另一个原子上造成其他类型的误差，因此随机基准测试也能发现其中部分事件。为厘清这一点，我们只保留同一对中另一个原子在序列结束时正确返回 $\ket{0}$ 的事件，并测得泄漏布居为每个量子比特每个 CZ 门 $0.004(1)\%$。这表明实测保真度可能高估了约 $2\times0.004\%$。未来可以结合类似技术与 $m_F$ 能级间的布居转移，测绘全部泄漏布居，尤其是 $F=2$ 流形。另一个重要方向是研究后续 CZ 门重新激发里德堡态时，泄漏如何转化为丢失，由此理解高保真区间中的两类误差及其对容错量子线路的影响。实际运行中，在簇态和非局域线路中下探到约 $10^{-5}$–$10^{-6}$ 的量级仍未见大规模相关丢失事件（[图 S8](#F013)），表明泄漏很可能没有在这些复杂线路中引起有害的相关丢失。

#### 解读 · 目前泄漏测量覆盖了哪些态

> 先推出 $F=2$，再把正常的 $F=1,m_F=0$ 转到 $F=2$，剩余 $F=1,m_F=\pm1$ 信号即为这部分泄漏。另一个原子必须正确返回的筛选，估计的是在联合回归判据中更容易漏看的部分。$F=2$ 流形中的完整泄漏仍需另外测量。

<a id="S053"></a>

**Source:** PDF p.15 · 印刷页 15 · S053

**Original:** We additionally consider possible leakage from the 420-nm light driving $m_{F}$-changing Raman transitions. Polarization impurity alone is insufficient to cause substantial leakage, since a mixture of $\sigma^{+}$ and $\sigma^{-}$ light cannot drive $m_{F}$ transitions in the limit of being far-detuned from $6P_{3/2}$ [[59](#R059)]. By contrast, if the external magnetic field is at an angle with respect to the beam’s propagation axis, then the 420-nm light has a $\pi$ polarization component which can drive transitions with $\Delta m_{F}=\pm 1$. Our choice of $\sigma^{-}$ polarization results in a vector lightshift that increases the Zeeman splitting between the $m_{F}$ levels, which is favorable for reducing this effect. We experimentally observe coherent oscillations between $m_{F}$ levels if we intentionally misalign the magnetic field, consistent with numerical simulations. However, when we carefully align the magnetic field, this effect becomes negligible and does not factor into our error budget.

**中文:** 我们还考虑了 420 nm 光驱动改变 $m_F$ 的拉曼跃迁、由此引起泄漏的可能。只有偏振不纯并不足以造成显著泄漏，因为在相对 $6P_{3/2}$ 大失谐的极限下，混合的 $\sigma^{+}$ 与 $\sigma^{-}$ 光无法驱动 $m_F$ 跃迁 [[59](#R059)]。但若外磁场与光束传播轴成一定角度，则 420 nm 光会有 $\pi$ 偏振成分，可驱动 $\Delta m_F=\pm1$ 的跃迁。采用 $\sigma^{-}$ 偏振会产生矢量光移，增大各 $m_F$ 能级之间的塞曼劈裂，有助于减轻这一效应。故意使磁场失准时，实验中可观察到 $m_F$ 能级之间的相干振荡，与数值模拟一致。精确对准磁场后，该效应可忽略，因此未计入误差预算。

<a id="H015"></a>

**Source:** PDF p.15 · 印刷页 15 · H015

### 3.2. 理解对实验漂移的灵敏度

**Original heading:** 3.2. Understanding sensitivity to experimental drift

<a id="page-16"></a>

<a id="S054"></a>

**Source:** PDF p.15–16 · 印刷页 15–16 · S054

**Original:** In [Fig. 2](#F002), we demonstrate that we can robustly achieve roughly 99.85% fidelity gates for 10 hours without recalibration of the gate. To understand the requirements needed to achieve such stability, we perturb the system and measure how much the fidelity decreases. In particular, for our CZ gates, the main sources of drift are the positions and powers of the Rydberg beams; we find that performance can generally be recovered by tuning the position back and adjusting the powers slightly. For the 1015-nm Rydberg beam, due to the large (roughly 50 MHz) differential light shift on the $\ket{1}-\ket{r}$ transition, the stability requirements are at roughly 0.1% for intensity and a few hundred nanometers for beam position for our choice of Rydberg parameters and beam size ([Fig. S5](#F010)). Since the 420-nm beam is lower in intensity, the gate is less sensitive to perturbations for that beam.

**中文:** [图 2](#F002) 表明，不重新校准门也可以在 10 小时内稳定达到约 99.85% 的保真度。为理解维持这种稳定性需要什么条件，我们给系统施加扰动并测量保真度的降低。对于本文的 CZ 门，主要漂移源是里德堡光束的位置与功率。通常把位置调回并略微调整功率即可恢复性能。1015 nm 里德堡光在 $\ket{1}$–$\ket{r}$ 跃迁上造成很大的差分光移（约 50 MHz），所以对于本文设置的里德堡参数和光斑尺寸，强度需稳定到约 0.1%，光束位置需稳定到几百纳米（[图 S5](#F010)）。420 nm 光强较低，因而门对这束光的扰动较不敏感。

<a id="S055"></a>

**Source:** PDF p.16 · 印刷页 16 · S055

**Original:** The experimentally measured change in fidelity can be well captured by our numerical modeling with no free parameters other than offsets. We observe that the fidelity change as a function of laser power can be described by a quadratic fit. The sensitivity to the $420$-nm laser intensity is approximately a factor of four weaker than the sensitivity to the $1015$-nm laser intensity, which is consistent with the fact that the lightshift from the $420$-nm beam is about four times smaller than the lightshift from the $1015$-nm beam. This suggests that the primary mechanism for such fidelity reduction is the detuning change from the lightshift. Next, we consider the effect of changing the Rydberg beam positions ([Fig. S5C](#F010)-D). For a Gaussian laser beam profile, at the center of the beam where the atoms are located, the intensity changes quadratically as a function of beam displacement, which would result in a quartic response in CZ fidelity to beam position when the detuning is suboptimal. However, the fluctuations of lightshift due to position noise also get worse once atoms are not at the center of the beams and, therefore, the resulting fidelity change can deviate from a quartic fit. Our numerical simulation takes into account the deteriorating $T_{2}^{*}$ due to increased sensitivity to pointing noise when the beam is misaligned, and agrees with the experimental data.

**中文:** 除偏移量以外无需引入任何自由参数，数值模型就能很好地描述实测保真度的变化。保真度随激光功率的变化可用二次式拟合。对 420 nm 光强的灵敏度约为对 1015 nm 光强的四分之一，与前者的光移约为后者四分之一相符。这表明保真度降低主要源于光移导致的失谐变化。然后考察里德堡光束位置变化的影响（[图 S5C](#F010)–D）。对于高斯光束，原子位于光束中心时，光强变化与位移呈二次关系。若失谐偏离最优，CZ 保真度对光束位置的响应可表现为四次关系。但原子一旦偏离光束中心，指向噪声导致的光移波动也会变严重，因此所得保真度变化可能偏离四次拟合。模拟计入光束失准时对指向噪声更加敏感、从而导致 $T_2^*$ 变短的效应，结果与实验数据一致。

#### 解读 · 二次和四次响应的近似条件

> 若原子在高斯束中心，则 $I(x)/I(0)=e^{-2x^2/w^2}$ 的首项变化为 $-2x^2/w^2$。光移与光强近似成正比，且当误差对小失谐近似二次时，中心处的失谐误差项便随位移四次增长。偏离中心后指向噪声有一阶耦合，能额外恶化 $T_2^*$。

<a id="H016"></a>

**Source:** PDF p.16 · 印刷页 16 · H016

### 3.3. 主量子数 $n$ 的选择

**Original heading:** 3.3. Choice of $n$

<a id="page-17"></a>

<a id="S056"></a>

**Source:** PDF p.16–17 · 印刷页 16–17 · S056

**Original:** We choose the same principal quantum number $n=53$ for the Rydberg state as in previous work [[24](#R024)]. Many properties of the Rydberg state depend on $n$, including the Rydberg state lifetime ($\propto n^{3}$ for radiative decay, $\propto n^{2}$ for black-body decay), the dipole matrix element of the $1015$-nm transition ($\propto n^{-3/2}$), the blockade strength given by the van der Waals interaction ($\propto n^{11}$), and sensitivity to electric fields ($\propto n^{7}$). It may seem beneficial to increase $n$ until sensitivity to electric fields starts to limit coherence time $T_{2}^{*}$, which reduces errors due to increased Rydberg lifetime and blockade strength. However, for two-photon Rydberg excitation, our error model indicates a more stringent tradeoff between coherence time, which is limited by Rydberg beam lightshift fluctuations, and suppression of Rydberg decay. The polarizabilities at $1015$nm of the ground state, and of the Rydberg state at our large intermediate state detuning of $7.8$ GHz, remain nearly constant as the transition dipole matrix element changes with $n$. For constant laser intensity, the error contribution from the $1015$-nm lightshift therefore scales as $1/\Omega^{2}\propto n^{3}$. In contrast, the error contribution from Rydberg decay scales as $n^{-1/2}$ for black-body decay and as $n^{-3/2}$ for radiative decay. We find that our choice of $n$ is nearly optimal in balancing these different error sources. In particular, this suggests that the position and intensity stability of the $1015$-nm laser need to be further improved for higher $n$ to be favorable. This may provide an alternative route to increasing Rabi frequency, in order to suppress Rydberg decay error. However, we additionally note that in circuit contexts, an extra benefit of using lower $n$ is the ability to pack gate sites more densely in the entangling zone, especially within a two-dimensional region, owing to the weaker interaction strength.

**中文:** 我们沿用此前工作 [[24](#R024)] 的里德堡态主量子数 $n=53$。许多里德堡态性质依赖于 $n$，包括寿命（辐射衰变 $\propto n^3$，黑体辐射衰变 $\propto n^2$）、1015 nm 跃迁偶极矩阵元（$\propto n^{-3/2}$）、由范德华作用决定的阻塞强度（$\propto n^{11}$）和对电场的灵敏度（$\propto n^7$）。乍看可以增大 $n$，直到对电场的灵敏度开始限制相干时间 $T_2^*$，借较长寿命和较强阻塞来减小误差。但我们的误差模型表明，对于双光子里德堡激发，受里德堡光束光移波动限制的相干时间，与抑制里德堡衰减之间存在更严格的权衡。尽管跃迁偶极矩阵元随 $n$ 变化，在 1015 nm 光下，基态及在 7.8 GHz 大中间态失谐下的里德堡态极化率几乎不变。因此在激光强度固定时，1015 nm 光移带来的误差按 $1/\Omega^2\propto n^3$ 缩放。相比之下，里德堡衰减误差对黑体辐射衰变按 $n^{-1/2}$ 缩放，对辐射衰变按 $n^{-3/2}$ 缩放。我们选取的 $n$ 在平衡这些误差方面接近最优。这尤其意味着，要使更高 $n$ 有利，还需提高 1015 nm 激光的位置和强度稳定性。这可能是除提高拉比频率外抑制里德堡衰减误差的另一条路径。但在线路中，较低 $n$ 因相互作用较弱，还能让门位在纠缠区内排列得更密，尤其是在二维区域内。

<a id="H017"></a>

**Source:** PDF p.17 · 印刷页 17 · H017

### 3.4. 进一步提高 CZ 保真度的路径

**Original heading:** 3.4. Path to further improvements in CZ fidelity

<a id="S057"></a>

**Source:** PDF p.17 · 印刷页 17 · S057

**Original:** The error budget and our experimental characterization point to a few areas where Rydberg gates could be improved in the future. The error budget is dominated by decay from the Rydberg state due to finite lifetime and by the intermediate excited state in the form of off-resonant scattering. At the current laser intensities, the finite coherence time $T_{2}^{*}$ between the qubit state $\ket{1}$ and the Rydberg state $\ket{r}$, which is limited by finite atom temperature and intensity fluctuations of the two Rydberg lasers, also contributes to gate errors. Residual errors mainly come from off-resonant coupling to the other Rydberg level $\ket{r^{\prime}}$ with $m_{J}=+1/2$.

**中文:** 误差预算与实验表征指出了今后可改进里德堡门的若干方向。两项主导误差是里德堡态有限寿命造成的衰减和中间激发态的非共振散射。在当前激光强度下，量子比特态 $\ket{1}$ 和里德堡态 $\ket{r}$ 之间的有限相干时间 $T_2^*$ 也导致门误差，它受原子温度以及两束里德堡激光的强度波动限制。其余误差主要来自对另一个 $m_J=+1/2$ 里德堡能级 $\ket{r^{\prime}}$ 的非共振耦合。

<a id="page-18"></a>

<a id="S058"></a>

**Source:** PDF p.17–18 · 印刷页 17–18 · S058

**Original:** Using our numerical error budget, we project that a raw CZ gate fidelity at the level of 99.9-99.95% should be achievable with this gate scheme. It may seem straightforward to reduce the dominant errors with higher laser intensity. In particular, a higher Rabi frequency reduces the duration of the gate pulse, thereby decreasing error from Rydberg state lifetime. Additionally, a larger intermediate state detuning suppresses off-resonant scattering error during the gate, for which higher laser intensity is necessary to maintain the same Rabi frequency. However, in practice, there are additional experimental challenges, as illustrated in [Fig. S6C](#F011). As the Rabi frequency is increased, we begin to couple strongly to the other Rydberg state $|r^{\prime}\rangle$ which is shifted up in energy by the bias magnetic field ([Fig. S6A](#F011),C). This off-resonant coupling constitutes a hard limit on our ability to increase Rabi frequency. However, this effect can be mitigated in the future, for example through the use of a higher magnetic field to increase the Zeeman splitting or by coupling through the $6P_{1/2}$ intermediate state where selection rules only allow coupling to one $m_{J}$ level.

**中文:** 数值误差预算预测，这一门方案应可实现 99.9–99.95% 的原始 CZ 保真度。用更高的激光强度降低主要误差似乎很直接。提高拉比频率可缩短门脉冲，从而减小里德堡态有限寿命带来的误差。增大中间态失谐可抑制门期间的非共振散射误差，但要维持原拉比频率就需要更高光强。实际还有额外挑战，见[图 S6C](#F011)。提高拉比频率后，系统开始与另一里德堡态 $\ket{r^{\prime}}$ 强烈耦合，偏置磁场已将该态的能量上移（[图 S6A](#F011)、C）。这种非共振耦合对继续提高拉比频率构成了硬限制。将来可以通过增大磁场以扩大塞曼劈裂，或改经 $6P_{1/2}$ 中间态耦合来缓解。后一方案的选择定则只允许耦合一个 $m_J$ 能级。

<a id="S059"></a>

**Source:** PDF p.18 · 印刷页 18 · S059

**Original:** As the intermediate state detuning is increased, the $T_{2}^{*}$ error eventually increases considerably due to the high $1015$-nm laser intensities causing large lightshifts on the $\ket{1}-\ket{r}$ transition. The contribution from finite coherence time scales as $(\Omega T_{2}^{*})^{-2}$ or $(\delta f/\Omega)^{2}$, where $\Omega$ is the two-photon Rabi frequency and $\delta f$ is the integrated frequency noise. In the case where $\delta f$ is dominated by the $420$-nm lightshift fluctuation, it is proportional to the two-photon Rabi frequency $\delta f=\Omega_{420}^{2}/4\Delta=\Omega/2$ and therefore the infidelity contribution is also a constant, assuming the single-photon Rabi frequencies are balanced between the $420$-nm and $1015$-nm lasers. In contrast, the polarizability from the $1015$-nm laser is nearly a constant when intermediate state detuning is increased away from $7.8$ GHz, for both the ground state and the Rydberg state. As a result, the infidelity due to the $1015$-nm lightshift scales as $(\Omega_{1015}^{2}/\Omega)^{2}=\Delta^{2}$, growing quadratically with increasing intermediate state detuning. As a result, by improving the 1015-nm $T_{2}^{*}$ by a factor of 2 from our current value, we can increase $\Delta$ further ([Fig. S6B](#F011)).

**中文:** 中间态失谐继续增大后，较高的 1015 nm 光强会给 $\ket{1}$–$\ket{r}$ 跃迁带来很大的光移，$T_2^*$ 误差最终明显增加。有限相干时间的误差贡献按 $(\Omega T_2^*)^{-2}$ 或 $(\delta f/\Omega)^2$ 缩放，其中 $\Omega$ 是双光子拉比频率，$\delta f$ 是积分频率噪声。如果 $\delta f$ 主要来自 420 nm 光移波动，它与双光子拉比频率成正比，$\delta f=\Omega_{420}^2/4\Delta=\Omega/2$，所以若 420 nm 和 1015 nm 激光对应的单光子拉比频率均衡，保真度损失的这一项也保持不变。另一方面，当中间态失谐从 7.8 GHz 增大时，1015 nm 激光对应的基态和里德堡态的极化率几乎不变。因此，1015 nm 光移造成的保真度损失按 $(\Omega_{1015}^2/\Omega)^2=\Delta^2$ 缩放，随中间态失谐二次增长。若将 1015 nm 光对应的 $T_2^*$ 提高到现有值的两倍，就可以进一步增大 $\Delta$（[图 S6B](#F011)）。

<a id="S060"></a>

**Source:** PDF p.18 · 印刷页 18 · S060

**Original:** With these two technical improvements of suppressed coupling to $\ket{r^{\prime}}$ and improved 1015-nm $T_{2}^{*}$, the CZ gate fidelity can then be improved further through scaling the laser intensities ([Fig. S6D](#F011)). In particular, for a given intensity available for the two Rydberg lasers, there exists an optimal configuration of Rabi frequency and intermediate state detuning which minimizes the error, by making most efficient use of the available laser power. As shown in [Fig. S6D](#F011), this gives a path towards reaching raw CZ gate fidelities approaching the $\sim 99.95\%$ level through an increase in available laser power. [Fig. 3B](#F003) summarizes how the error breakdown changes with these three improvements: better $T_{2}^{*}$, suppression of the effect of the other Rydberg level $\ket{r^{\prime}}$, and higher power excitation.

**中文:** 通过抑制与 $\ket{r^{\prime}}$ 的耦合并延长 1015 nm 光对应的 $T_2^*$，再提高激光强度即可进一步提升 CZ 门保真度（[图 S6D](#F011)）。具体而言，在两束里德堡激光可用强度给定时，存在使误差最小的拉比频率与中间态失谐组合，可以最有效地利用可用激光功率。如[图 S6D](#F011) 所示，增加可用激光功率有望使原始 CZ 门保真度接近 $99.95\%$。[图 3B](#F003) 总结了延长 $T_2^*$、抑制另一里德堡能级 $\ket{r^{\prime}}$ 的影响、使用更高功率激发这三项改进如何改变误差分解。

#### 解读 · 把预测与实测分开

> [图 S6D](#F011) 假设抑制另一里德堡能级耦合、改善 1015 nm 光对应的 $T_2^*$，再在固定功率下寻找误差最低的失谐和拉比频率。99.9–99.95% 是这些条件下的模型预测。本文实验的原始保真度读[图 2B](#F002)，丢失后选择值对应另一组条件样本。

<a id="H018"></a>

**Source:** PDF p.18 · 印刷页 18 · H018

## 4. 高保真量子线路

**Original heading:** 4. High-fidelity quantum circuits

<a id="S061"></a>

**Source:** PDF p.18 · 印刷页 18 · S061

**Original:** To benchmark our ability to perform quantum circuits based on atom movement, we perform the sequence in [Fig. 4B](#F004), in which one-dimensional cluster states are created and then unmade repeatedly over time. We then calculate the global return probability, which is defined as the probability that all 20 atoms are measured as $\ket{0}$ after the final $\pi/2$ single-qubit gate used to measure in the $X$ basis. We fit an exponential decay of this global return as a function of the total number of CZ gates applied across the array. For all numbers of CZ gates, we include the same full single-qubit sequence, including all atom moves, in order to isolate the effect of the CZ gates themselves (similar to the RB sequences). In addition to the CZ gates performed between pairs of atoms during the circuit, the unpaired atoms at the edges of the array are also excited to the Rydberg state and can experience gate errors. To be more conservative in our analysis, we do not count these unpaired atoms in the sum for the total number of CZ gates, which leads to a small decrease in the extracted CZ fidelity. Finally, we note that while such a sequence is not as rigorous of a CZ gate benchmarking protocol as the RB sequences, we find in numerical simulations that the extracted fidelity is similar to the CZ fidelity ([Fig. S7](#F012)). Therefore, our measurements suggest that maintaining low-error regimes during quantum circuits is achievable.

**中文:** 为评估利用原子移动运行量子线路的能力，我们实施[图 4B](#F004) 所示序列，随时间反复制备和逆转一维簇态。定义全局返回概率为用于测量 $X$ 基的最后一个单量子比特 $\pi/2$ 门之后，全部 20 个原子均被测为 $\ket{0}$ 的概率。以阵列上施加的 CZ 门总数为自变量，对全局返回作指数衰减拟合。改变 CZ 门数量时，完整的单量子比特序列和全部原子移动均保持相同，以便隔离 CZ 门自身的影响，做法类似 RB 序列。除线路中成对原子接受 CZ 门之外，阵列边缘未成对的原子也会被激发到里德堡态，并可能发生门误差。为使估计更保守，我们不把这些未成对原子纳入 CZ 门总数，所得 CZ 保真度略低。最后，这种序列对 CZ 的表征严谨程度低于 RB 序列，但数值模拟显示提取的保真度与 CZ 门保真度相近（[图 S7](#F012)）。因此，测量结果表示量子线路在运行时可以维持低误差。

<a id="page-19"></a>

<a id="S062"></a>

**Source:** PDF p.18–19 · 印刷页 18–19 · S062

**Original:** [Fig. S8A](#F013) shows images of atoms in the locations of the CZ gates used in the nonlocal circuits; for the cluster state circuit, only nearest-neighbor moves are used. The circuit structure is designed such that one half of the atoms are in static SLM traps and the other half are in moving AOD traps, and there are no transfers between different traps during the circuit.

**中文:** [图 S8A](#F013) 是非局域线路实施 CZ 门时各原子位置的图像。簇态线路只使用最近邻移动。线路结构设计为一半原子处于静止 SLM 光阱，另一半处于移动 AOD 光阱，在线路运行期间不在不同光阱之间转移原子。

<a id="S063"></a>

**Source:** PDF p.19 · 印刷页 19 · S063

**Original:** For the nonlocal circuit implementation in [Fig. 5](#F005), we find that the measured cross-entropy benchmarking (XEB) results match well to an error budget consisting of a CZ gate Pauli error of $0.06\%$ with $0.09\%$ loss error, initialization Pauli error of $0.36\%$ with $0.37\%$ loss, measurement Pauli error of $0.5\%$ with $0.69\%$ loss, and total error from idling, single-qubit gates, and atom moves during each move layer of $0.091\%$ Pauli error and $0.033\%$ loss error. We further empirically measure the loss during the circuit and upper bound the loss per qubit per move at $<0.03\%$. For the loss per atom per CZ gate measurement shown in [Fig. 5C](#F005), we only consider atoms which perform CZ gates in all of the circuit layers, excluding the atoms on the edge of the array. Finally, we find that for both the cluster state and nonlocal circuits, there is no evidence for large-scale correlated loss events, as shown in [Fig. S8C](#F013).

**中文:** 对于[图 5](#F005) 实现的非局域线路，实测交叉熵基准测试（XEB）结果与以下误差预算吻合良好：CZ 门的泡利误差为 $0.06\%$、丢失误差 $0.09\%$；初始化泡利误差 $0.36\%$、丢失 $0.37\%$；测量泡利误差 $0.5\%$、丢失 $0.69\%$；每个移动层的等待、单量子比特门和原子移动合计造成 $0.091\%$ 的泡利误差及 $0.033\%$ 的丢失误差。我们还在线路中实测丢失，将每量子比特每次移动的丢失率上界定为 $<0.03\%$。[图 5C](#F005) 测量每原子每 CZ 门的丢失率时，只统计参与所有线路层 CZ 操作的原子，排除阵列边缘原子。最后，两种线路均未发现大规模相关丢失事件的证据，见[图 S8C](#F013)。

<a id="H019"></a>

**Source:** PDF p.20 · 印刷页 20 · H019

## 5. 非局域线路的理论分析

**Original heading:** 5. Theoretical analysis of nonlocal circuits

<a id="page-20"></a>

<a id="S064"></a>

**Source:** PDF p.20 · 印刷页 20 · S064

**Original:** Here we discuss the theoretical properties of our nonlocal circuits described in [Fig. 5](#F005). We first numerically study the circuits by evaluating the entanglement entropy, which we define throughout this work as the half-system-size von Neumann entropy (first Renyi entropy), $S_{1}(A)=-\mathrm{Tr}\left(\rho_{A}\log\rho_{A}\right)$, where we consider the half system $A$ with a cut in the middle of the chain. Specifically, we choose nonlocal quantum circuits that generate states with entanglement entropy close to the Page entropy [[64](#R064)], which has a value of $\sim 9.28$ for 20 qubits. We find that the circuit structure shown in [Fig. 5A](#F005) gives rise to super-ballistic scrambling, in which the time to saturate the Page entropy scales as $\sqrt{N}$ for system size $N$. The intuition underlying this scaling is that the range of CZ gate connectivity expands linearly with circuit depth, as compared to the case of only nearest-neighbor CZ gates where the connectivity is constant with depth. Further, performing the same circuit with only nearest-neighbor gates causes the entanglement entropy not to saturate at the Page entropy ([Fig. S9A](#F014)). In this case, the failure to reach the Page entropy is attributed to the integrability of the circuit dynamics, which constrains the system’s evolution and leads to revivals in the block entanglement entropy [[65](#R065)]. Note that a modification of the nearest-neighbor circuit, such as additional single-qubit $z$-axis rotations in the bulk $e^{-i\phi\sum_{j}Z_{j}}$, could break integrability and lead to scrambling, but in a time that scales linearly with system size $N$. An additional component of our circuits is the choice of the 45-degree single-qubit rotation $R=X(\pi/4)$ between CZ layers. We explore this rotation angle in theory, finding that larger or smaller angles do not saturate to the Page theory value ([Fig. S9B](#F014)).

**中文:** 这里讨论[图 5](#F005) 所示非局域线路的理论性质。首先通过计算纠缠熵作数值研究。本文将其定义为半系统冯·诺依曼熵（第一 Rényi 熵），$S_1(A)=-\mathrm{Tr}(\rho_A\log\rho_A)$，其中 $A$ 是在链中间切分所得的半系统。具体来说，我们选用产生纠缠熵接近 Page 熵 [[64](#R064)] 的态的非局域量子线路。对于 20 个量子比特，两等分时该熵约为 $9.28$。[图 5A](#F005) 的线路结构产生超弹道扰乱，大小为 $N$ 的系统达到 Page 熵的时间按 $\sqrt{N}$ 缩放。直观原因是 CZ 门的连接范围随线路深度线性增长，而只用最近邻 CZ 时连接范围恒定。在同一线路中只使用最近邻门，纠缠熵无法饱和到 Page 熵（[图 S9A](#F014)）。这里，原因归于线路动力学的可积性，它约束系统演化并使区块纠缠熵出现复现 [[65](#R065)]。对最近邻线路作修改，例如在体区加入绕 $z$ 轴的单量子比特旋转 $e^{-i\phi\sum_j Z_j}$，可打破可积性并造成扰乱，但时间将随系统大小 $N$ 线性缩放。线路的另一项设计是每两层 CZ 之间选用 45 度单量子比特旋转 $R=X(\pi/4)$。理论考察发现，旋转角更大或更小时，熵均不能饱和到理论 Page 值（[图 S9B](#F014)）。

[核对原图 · 半系统熵](assets/equations/Entropy.webp)

#### 解读 · Page 熵采用的单位

> 对均分的 20 量子比特，子系统维数为 $d=2^{10}$，最大熵为 10 bit。Haar 随机纯态的等维近似给出 $\log_2 d-1/(2\ln 2)\approx9.28$ bit，说明论文此处的数值采用以 2 为底的熵。[图 S9E](#F014) 的纠缠谱比较提供了与半系统熵不同的检验。

<a id="S065"></a>

**Source:** PDF p.20 · 印刷页 20 · S065

**Original:** When sampling the output of these circuits in the Pauli $Z$ basis, we find that the resulting ideal distribution of outcome probabilities approaches the Porter-Thomas distribution PT($x$) as a function of depth ([Fig. S9C](#F014)). We can compare between our circuit’s output distribution q($x$) and PT($x$) more quantitatively by calculating the KL divergence, $D_{\text{KL}}=\sum_{x}\text{PT}(x)\,\log\frac{\text{PT}(x)}{q(x)}$. In [Fig. S9D](#F014), we find that $D_{\text{KL}}$ approaches zero for our circuits with sufficient depth. Finally, we characterize the scrambling in these nonlocal circuits more rigorously by examining the distribution of eigenvalues of the reduced density matrices for subsystems on the boundary. In particular, for sufficiently deep circuits (nonlocal connectivity of 11), we find that this eigenvalue distribution is well-described by a Marchenko–Pastur distribution [[66](#R066)], consistent with the entanglement spectrum expected for Haar-random pure states ([Fig. S9E](#F014)).

**中文:** 当在泡利 $Z$ 基下对这些线路的输出采样时，理想输出概率的分布随深度增加而接近 Porter–Thomas 分布 PT($x$)（[图 S9C](#F014)）。计算 KL 散度 $D_{\text{KL}}=\sum_x\text{PT}(x)\,\log\frac{\text{PT}(x)}{q(x)}$，可以更定量地比较线路输出分布 $q(x)$ 与 PT($x$)。[图 S9D](#F014) 显示，线路足够深时 $D_{\text{KL}}$ 趋近于零。最后我们进一步考察边界子系统约化密度矩阵的本征值分布，从而更严格地表征非局域线路的扰乱。对于足够深的线路（非局域连接程度为 11），本征值分布可由 Marchenko–Pastur 分布很好地描述 [[66](#R066)]，与 Haar 随机纯态预期的纠缠谱相符（[图 S9E](#F014)）。

[核对原图 · KL 散度](assets/equations/KL.webp)

## 术语表

| 原文 | 译法 | 用法 |
|---|---|---|
| controlled-Z gate (CZ) | 受控 Z 门（CZ） | 理想门仅为双激发逻辑态引入条件相位。 |
| global echo randomized benchmarking (echo RB) | 全局回波随机基准测试 | 与 SSB 比较时保留两种协议的区别。 |
| symmetric stabilizer benchmarking (SSB) | 对称稳定子基准测试 | 独立校准 CZ 的单量子比特相位。 |
| atom loss / leakage / erasure | 原子丢失／泄漏／擦除 | 丢失是物理事件，擦除还要求错误位置已被标记。 |
| loss postselection | 丢失后选择 | 仅保留未发生指定原子丢失的事件。 |
| Rabi frequency / detuning | 拉比频率／失谐 | 带 $2\pi$ 的量通常表示角频率。 |
| Rydberg blockade / lightshift | 里德堡阻塞／光移 | 光移特指激光引起的能级移动。 |
| state-selective readout (SSR) | 态选择性读出 | 通过自旋到位置转换区分逻辑态和丢失。 |
| spatial light modulator (SLM) | 空间光调制器 | 本文用于生成静止光阱。 |
| acousto-optic deflector (AOD) | 声光偏转器 | 本文用于生成移动光阱。 |
| scrambling / super-ballistic | 扰乱／超弹道 | 本文的标度讨论针对所设计的门图。 |
| cross-entropy benchmarking (XEB) | 交叉熵基准测试 | 这里采用线性 XEB 指标。 |
| Page entropy / Porter–Thomas | Page 熵／Porter–Thomas 分布 | 前者用于纠缠熵，后者用于输出概率。 |

## 阅读提示

- 图 1C 与补充材料 1.2 解释如何校准，图 2B 与补充材料第 2 节解释保真度如何测得。
- 图 4 是含原子移动的线路级表征，图 5 则用采样、丢失率及噪声模拟考察非局域线路。
- 图 3、表 S2 和图 S6 分别查看误差预算、现有配置细目与改进条件。
