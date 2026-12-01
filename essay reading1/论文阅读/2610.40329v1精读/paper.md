# 低温原子阵列中的高保真通用量子门

**High-Fidelity Universal Quantum Gates in a Cryogenic Atom Array**

Junlan Jin, Donghyuk Seo, Yue Shi, Yukai Lu, Jeff D. Thompson, Waseem S. Bakr；Princeton University（普林斯顿大学物理系／电气与计算机工程系）。Junlan Jin 与 Donghyuk Seo 同等贡献；通信作者 Waseem S. Bakr（wbakr@princeton.edu）。

来源：用户提供的 `2610.40329v1.pdf`，10 页，arXiv v1；提交日期 2026-10-29，PDF 首页署日期 2026-10-30。制作与相关工作核验日期：2026-11-02。

阅读方式：每段保留英文、中文和单独标注的解读；页码均为 PDF 页码。公式以可读符号或原始 LaTeX 保留，HTML 的英文栏保留 MathML。正文、全部附录、5 幅图与表 I、致谢和利益冲突均已覆盖。参考文献保留完整原始书目信息，避免翻译姓名、卷页与期刊缩写造成检索歧义。本文未设置独立 Data/Code Availability 段落。

[原文入口](https://arxiv.org/abs/2610.40329v1) · [详细分析与相关工作](analysis.md) · [三栏阅读版](reader.html) · [翻译与核验说明](translation_notes.md)


## 章节索引

- [低温原子阵列中的高保真通用量子门](#S001)

- [I 引言](#S003)

- [II 实验装置与态制备](#S008)

- [III 单量子位控制](#S013)

- [IV 双量子位纠缠门](#S018)

- [IV.A 单光子里德伯激发](#S020)

- [IV.B 控制里德伯 P 态相互作用](#S025)

- [IV.C 时间最优 CZ 门的基准测试](#S029)

- [IV.D 误差预算及预期改进](#S034)

- [V 结论与展望](#S039)

- [附录 A：实验时序](#S045)

- [附录 B：单量子位门校准](#S049)

- [附录 C：CZ 门设计与误差来源](#S053)

- [C.1 脉冲设计](#S054)

- [C.2 误差来源](#S060)

- [C.3 预期改进](#S065)


## 全文中英对照


<a id="S001"></a>

**Source:** p.1 S001


## 低温原子阵列中的高保真通用量子门

**Original:** High-Fidelity Universal Quantum Gates in a Cryogenic Atom Array

**中文:** 低温原子阵列中的高保真通用量子门



<a id="S002"></a>

**Source:** p.1 S002


**Original:** Neutral atoms in optical tweezer arrays have emerged as a leading platform for quantum information processing. The fidelity of entangling gates mediated by Rydberg interactions has improved rapidly and is increasingly constrained by blackbody-radiation-induced transitions, which shorten Rydberg lifetimes and create contaminant states that can cause correlated errors. Cryogenic environments can suppress these transition rates by more than an order of magnitude. However, realizing a universal gate set in such an environment has remained an outstanding challenge.
Here, we demonstrate a universal quantum gate set
in a cryogenic 133 Cs atom array, with a single-qubit gate
fidelity of 99.970(2)% and a raw two-qubit entangling-gate
fidelity of 99.76(8)%, within the range of leading
room-temperature implementations.
The entangling gate uses direct single-photon coupling
between the electronic ground state and a Rydberg P state, avoiding scattering and light shifts associated with two-photon coupling.
The gate operates at a modest Rabi frequency of 2\pi\times 4.3 MHz.
The measured fidelity agrees with our error model dominated by atomic motion, indicating a straightforward route to higher fidelity through improved cooling, while the fundamental error contribution from Rydberg decay is below 3\times 10^{-4} . These results establish a path to entangling-gate fidelities substantially beyond the current state of the art through cryogenic suppression of Rydberg decay, reducing the overhead for fault-tolerant computation.

**中文:** 光镊阵列中的中性原子已成为量子信息处理的主要平台之一。由里德伯相互作用介导的纠缠门保真度迅速提高，并越来越受到黑体辐射诱导跃迁的限制：这些跃迁缩短里德伯态寿命，并产生可能引起关联误差的污染态。低温环境能将这些跃迁速率抑制一个数量级以上。然而，在这种环境中实现通用门集合仍是一项尚未解决的挑战。本文在低温 ¹³³Cs 原子阵列中演示了通用量子门集合，单量子位门保真度为 99.970(2)%，未经后选择的双量子位纠缠门保真度为 99.76(8)%，处于领先室温实现的水平范围内。纠缠门通过电子基态与里德伯 P 态之间的直接单光子耦合实现，避免了双光子耦合相关的散射和光移。门以适中的拉比频率 2π×4.3 MHz 工作。实测保真度与原子运动主导的误差模型一致，表明改善冷却可直接通向更高保真度；里德伯衰变的基本误差贡献低于 3×10⁻⁴。这些结果确立了通过低温抑制里德伯衰变、使纠缠门保真度显著超越当前水平的路径，从而有望降低容错计算的开销。

**解读（非原文）：** 摘要建立的是：低温抑制寿命误差→运动成为主要瓶颈→冷却带来下一步提升。99.76(8)% 表示 99.76%±0.08 个百分点；不是 ±0.08 的绝对保真度。raw 在此保留为未经后选择的门指标，不能据此断言完全没有 SPAM 影响。



<a id="S003"></a>

**Source:** p.1 S003


## I 引言

**Original:** I Introduction

**中文:** I 引言



<a id="S004"></a>

**Source:** p.1 S004


**Original:** Neutral atoms in optical tweezer arrays have emerged as a promising platform for scalable quantum computation, combining large qubit registers, reconfigurable nonlocal connectivity, and high-fidelity quantum control [ 1 , 2 , 3 ] . Recent experiments have demonstrated logical-qubit operations [ 4 , 5 , 6 , 7 , 8 ] and repeated syndrome extraction [ 9 , 10 , 11 ] , marking significant progress toward fault-tolerant quantum computation. Entangling gates are a key building block, and improving their fidelity can substantially reduce logical error rates and the resource overhead of fault-tolerant quantum computation [ 12 , 13 ] . Recent advances have pushed entangling-gate fidelities above 99% across multiple neutral-atom platforms [ 14 , 15 , 16 , 17 , 18 , 19 , 20 ] , with the highest reported raw fidelity reaching 99.85% [ 21 ] .

**中文:** 光镊阵列中的中性原子将大型量子位寄存器、可重构的非局域连通性和高保真量子控制结合起来，已成为可扩展量子计算的有前景平台 [1–3]。近期实验演示了逻辑量子位操作 [4–8] 和重复综合征提取 [9–11]，标志着朝容错量子计算迈出了重要步伐。纠缠门是关键构件，提高其保真度可以显著降低逻辑错误率与容错量子计算的资源开销 [12,13]。近期进展已使多个中性原子平台的纠缠门保真度超过 99% [14–20]，其中已报告的最高未经后选择保真度达到 99.85% [21]。

**解读（非原文）：** 99.85% 是本文引言所引文献的基准，不能把本文 99.76% 描述为刷新原始保真度纪录。



<a id="S005"></a>

**Source:** p.1 S005


**Original:** Entangling gates in neutral-atom arrays rely on transient excitation to strongly interacting Rydberg states.
Their finite lifetimes impose a fundamental limit on gate fidelity through decay during the gate [ 22 ] .
Sustained technical advances have suppressed other sources of error, such that leading gate implementations are increasingly approaching this lifetime limit [ 14 , 15 , 21 ] .
At room temperature, Rydberg lifetimes are limited by both spontaneous emission and blackbody-radiation (BBR)-induced transitions to neighboring Rydberg states, with the latter making the larger contribution [ 23 ] . Suppressing BBR-induced transitions would therefore substantially improve two-qubit gate fidelities. It would also mitigate a second problem: these transitions populate contaminant Rydberg states whose strong, long-range dipolar interactions perturb subsequent operations, introducing errors correlated across space and time [ 24 , 25 , 10 ] . Such errors can be reduced by increasing the spatial and temporal separation between gates [ 10 , 21 ] , but at the cost of reduced gate parallelism and a lower effective clock rate.

**中文:** 中性原子阵列中的纠缠门依靠瞬时激发到强相互作用的里德伯态。里德伯态寿命有限，门操作期间的衰变因此对门保真度施加基本限制 [22]。持续的技术进步已压低其他误差来源，使领先的门实现逐渐接近这一寿命极限 [14,15,21]。室温下，里德伯态寿命同时受到自发辐射和黑体辐射（BBR）诱导的向邻近里德伯态跃迁的限制，后者的贡献更大 [23]。因此，抑制 BBR 诱导跃迁可显著提高双量子位门保真度。它还可缓解第二个问题：这些跃迁会布居污染里德伯态，其强而长程的偶极相互作用会扰动后续操作，引入时空关联误差 [24,25,10]。增大门之间的空间和时间间隔可以减少这类误差 [10,21]，但会牺牲门并行度，降低有效时钟频率。

**解读（非原文）：** 污染态不是普通的独立随机翻转：一个异常里德伯原子可能影响邻居及后续门。这解释了为何只提高平均门保真度还不足以评价纠错性能。



<a id="S006"></a>

**Source:** p.1 S006


**Original:** Cryogenic operation provides a direct approach to suppressing BBR-induced transitions by reducing the thermal photon occupation at the relevant Rydberg transition frequencies [ 26 , 27 , 28 , 29 ] . It complements techniques that engineer the electromagnetic density of states, which have extended the lifetimes of circular Rydberg states [ 30 , 31 , 32 , 33 , 34 , 35 ] .
Recent experiments with cryogenic atom arrays have demonstrated trapping lifetimes of thousands of seconds [ 36 , 37 ] , defect-free arrays of more than a thousand atoms [ 38 ] , and a more than threefold enhancement of Rydberg lifetimes with an effective BBR temperature of approximately 10 K [ 39 ] . Despite these advances, high-fidelity universal quantum gates have yet to be demonstrated in cryogenic atom arrays. Achieving these operations requires precise coherent control of ground-state qubits and Rydberg interactions despite restricted optical access and the challenges of electric- and magnetic-field control inside the cryostat.

**中文:** 低温运行通过减少相关里德伯跃迁频率处的热光子占据数，提供了直接抑制 BBR 诱导跃迁的方法 [26–29]。它与调控电磁态密度的方法相互补充，后者已用于延长圆形里德伯态的寿命 [30–35]。近期低温原子阵列实验已实现数千秒俘获寿命 [36,37]、超过一千个原子的无缺陷阵列 [38]，并在约 10 K 的有效 BBR 温度下实现里德伯寿命三倍以上的延长 [39]。尽管如此，此前低温原子阵列中尚未演示高保真通用量子门。要实现这些操作，必须在受限的光学通道以及低温恒温器内部电磁场控制困难的条件下，精确相干控制基态量子位和里德伯相互作用。

**解读（非原文）：** 4 K 是屏蔽层温度；原子看到的有效辐射温度可约为 10 K。两者不能混用，也不同于原子平动的微开尔文温度。



<a id="S007"></a>

**Source:** p.1–2 S007


**Original:** Here, we demonstrate high-fidelity universal quantum gates in a cryogenic atom array for the first time, achieving a single-qubit gate fidelity of 99.970(2)% and a raw two-qubit controlled- Z (CZ) gate fidelity of 99.76(8)%.
The CZ gate fidelity is comparable to leading room-temperature implementations [ 14 , 15 , 19 , 21 ] despite operating at a modest excitation Rabi frequency of \Omega=2\pi\times 4.3\, MHz.
The entangling gate employs direct single-photon excitation from the electronic ground state to a Rydberg P state [ 40 , 41 , 42 ] , avoiding the short-lived intermediate state involved in conventional two-photon excitation schemes for alkali atoms.
Compared with the Rydberg S states commonly used for entangling gates, P states present additional challenges owing to their larger static electric polarizabilities and strongly anisotropic interactions. We address these challenges through stray-field compensation and the choice of an atom-pair geometry. The gate performance is consistent with our theoretical error model, which identifies finite-temperature atomic motion, rather than Rydberg decay, as the dominant source of infidelity.
By suppressing the fundamental error from Rydberg decay, cryogenic operation opens a route to entangling-gate fidelities substantially beyond the current state of the art.

**中文:** 本文首次在低温原子阵列中演示高保真通用量子门，单量子位门保真度为 99.970(2)%，未经后选择的双量子位受控 Z（CZ）门保真度为 99.76(8)%。尽管激发拉比频率仅为适中的 Ω=2π×4.3 MHz，CZ 门保真度仍与领先室温实现相当 [14,15,19,21]。纠缠门使用电子基态到里德伯 P 态的直接单光子激发 [40–42]，避免了碱金属原子常规双光子方案中的短寿命中间态。相较于纠缠门常用的里德伯 S 态，P 态具有更大的静态电极化率和强各向异性相互作用，带来额外挑战。我们通过杂散场补偿和原子对几何布局解决这些问题。门性能与理论误差模型一致，该模型表明，有限温度下的原子运动是保真度损失的主要来源。通过抑制里德伯衰变的基本误差，低温运行开辟了使纠缠门保真度显著超越当前水平的路径。

**解读（非原文）：** 创新是低温、直接 UV 激发、P 态几何与校准的组合；time-optimal CZ 的基本协议来自前人 [61]。首次性表述是作者的文献定位。



<a id="S008"></a>

**Source:** p.2 S008


## II 实验装置与态制备

**Original:** II Experimental setup and state preparation

**中文:** II 实验装置与态制备



<a id="S009"></a>

**Source:** p.2 S009


**Original:** Our cryogenic apparatus, described in Ref. [ 39 ] , consists of a room-temperature vacuum chamber enclosing two radiation shields maintained at 35 K and 4 K [Fig. 1 (a)]. The central assembly within the 4 K shield contains aspheric lenses with a numerical aperture of 0.5, superconducting coils for generating magnetic fields, and electrodes for controlling the local electric field.

**中文:** 低温装置详见文献 [39]：室温真空腔内装有两个辐射屏蔽层，分别维持在 35 K 和 4 K [图 1(a)]。4 K 屏蔽层内部的中央组件包括数值孔径 0.5 的非球面透镜、产生磁场的超导线圈以及控制局域电场的电极。

**解读（非原文）：** 装置保留室温外腔，通过内层冷屏蔽控制辐射环境；冷却对象不等于把整个真空腔降至 4 K。



<a id="S010"></a>

**Source:** p.2 S010


**Original:** We encode the qubit in the hyperfine clock states \ket{0}=\ket{F=3, m_F=0} and \ket{1}=\ket{F=4, m_F=0} [Fig. 1 (b)], reducing sensitivity to
magnetic-field fluctuations. A magnetic field of 13.8 G along the vertical z direction, generated by the superconducting coils, defines the quantization axis and produces a Zeeman splitting of 25.8 MHz between adjacent magnetic sublevels of the 55P_{3/2} Rydberg state. The field remains on throughout state preparation and gate operations and is turned off before readout.

**中文:** 量子位编码于超精细钟态 |0⟩=|F=3,mF=0⟩ 和 |1⟩=|F=4,mF=0⟩ [图 1(b)]，以降低对磁场涨落的敏感度。超导线圈沿竖直 z 方向产生 13.8 G 磁场，定义量子化轴，并使 55P₃/₂ 里德伯态相邻磁子能级间产生 25.8 MHz 塞曼分裂。该磁场在态制备和门操作期间始终开启，在读出前关闭。

**解读（非原文）：** 钟态降低一阶磁敏感性，不意味着在有限偏置场下严格免疫磁噪声。磁场还要把目标里德伯态与邻近态分开。



<a id="S011"></a>

**Source:** p.2–3 S011


**Original:** After loading, we prepare the atoms in state \ket{1} .
Conventional optical pumping exploits the forbidden transition \ket{F,m_F=0}\rightarrow\ket{F'=F,m_F'=0} to make the target state dark to \pi -polarized light [ 43 , 3 ] . Maintaining the required high-purity linear polarization at the atoms, however, is challenging because of the multiple optical windows inside the cryostat. Furthermore, the forbidden transition becomes weakly allowed in a finite magnetic field due to mixing between excited-state hyperfine levels.
Instead, we employ a cyclic optical-pumping scheme using the Cs D2 line ( 6S_{1/2}\rightarrow 6P_{3/2} ), similar to Ref. [ 44 ] . Co-propagating, \pi -polarized optical pumping and repumping beams drive the F=4\rightarrow F^{\prime}=4 and F=3\rightarrow F^{\prime}=4 transitions, respectively, and are applied alternately [Fig. 1 (c)]. Between optical pulses, Raman \pi pulses transfer population between \ket{4,0} and \ket{3,0} , shelving the prepared population in the hyperfine manifold not addressed by the next pulse. The shelved population is thus kept dark by the 9.2 GHz hyperfine splitting rather than by a forbidden optical transition, making the scheme less sensitive to polarization impurity and excited-state mixing.

**中文:** 装载后，将原子制备到 |1⟩ 态。常规光抽运利用禁戒跃迁 |F,mF=0⟩→|F′=F,mF′=0⟩，使目标态对 π 偏振光呈暗态 [43,3]。但低温装置中有多片光学窗口，难以在原子处保持所需的高纯度线偏振；有限磁场还会通过激发态超精细能级混合，使原本禁戒的跃迁变为弱允许跃迁。因此，我们采用类似文献 [44] 的铯 D2 线（6S₁/₂→6P₃/₂）循环光抽运方案。共线传播的 π 偏振抽运与再抽运光分别驱动 F=4→F′=4 和 F=3→F′=4 跃迁，并交替施加 [图 1(c)]。光脉冲之间用拉曼 π 脉冲在 |4,0⟩ 和 |3,0⟩ 之间转移布居，将已制备好的布居暂存于下一脉冲不作用的超精细流形。因此，这些布居依靠 9.2 GHz 超精细分裂保持暗态，而不依赖禁戒光学跃迁，从而减小对偏振不纯和激发态混合的敏感性。

**解读（非原文）：** 核心技巧是搁置保护：把已经准备好的原子暂时放到下一束抽运光碰不到的能级。用频率分辨替代极高偏振纯度要求。



<a id="C001"></a>

**Source:** p.2 C001


<a id="F001"></a>

**Placed near:** S011；**Source:** p.2 C001

![F001](assets/fig1.png)


**Original:** Figure 1: Experimental setup and state preparation. (a) Simplified schematic of the experimental setup, showing the 4 K and 35 K radiation shields enclosed within a vacuum chamber, superconducting coils, electrodes, aspheric lenses, and laser beam paths. Inset: a 7\times 2 atom array, with interpair and intrapair spacings of 12 \mu m and 3.2 \mu m, respectively, is located at the focus of the lenses. The tweezer trapping light is at the cesium magic wavelength of 936 nm, where the 6 S_{1/2} and 6 P_{3/2} states have similar dynamic polarizabilities. (b) Energy-level diagram of 133 Cs showing the relevant transitions. The qubit is encoded in the hyperfine clock states \ket{0}=\ket{3,0} and \ket{1}=\ket{4,0} . The Raman transition is driven by far-detuned light (851 nm), while optical pumping and repumping use near-resonant light on the cesium D2 line (852 nm). Single-photon Rydberg excitation with \sigma^{+} -polarized light at 319 nm couples \ket{1} to \ket{r}=\ket{55P_{3/2},m_J=3/2} and off-resonantly to \ket{r'}=\ket{55P_{3/2},m_J=1/2} . (c) Cyclic clock-state preparation. Inset: Sequence for a single preparation cycle, consisting of Raman transfers in steps i) and iii), optical pumping in step ii), and repumping in step iv).

**中文:** 图 1：实验装置与态制备。(a) 简化装置示意图，包括真空腔内的 4 K 和 35 K 辐射屏蔽层、超导线圈、电极、非球面透镜及激光路径。插图：透镜焦点处的 7×2 原子阵列，对间距和对内间距分别为 12 μm 与 3.2 μm。光镊采用铯的 936 nm 魔术波长，在此波长下 6S₁/₂ 和 6P₃/₂ 态的动态极化率相近。(b) ¹³³Cs 相关跃迁的能级图。量子位编码于超精细钟态 |0⟩=|3,0⟩ 与 |1⟩=|4,0⟩。拉曼跃迁由远失谐的 851 nm 光驱动，光抽运和再抽运使用铯 D2 线附近的 852 nm 光。319 nm、σ⁺ 偏振的单光子里德伯激发将 |1⟩ 耦合到 |r⟩=|55P₃/₂,mJ=3/2⟩，并非共振耦合到 |r′⟩=|55P₃/₂,mJ=1/2⟩。(c) 循环钟态制备。插图：单个制备循环，步骤 i)、iii) 为拉曼转移，ii) 为光抽运，iv) 为再抽运。

**解读（非原文）：** 看图时区分三套光：936 nm 负责困住原子，851 nm 负责基态量子位旋转，319 nm 负责纠缠门。936 nm 魔术条件针对 D2 成像跃迁，不表示钟态量子位完全没有差分光移。



<a id="S012"></a>

**Source:** p.3 S012


**Original:** For state-selective readout, we apply light resonant with the F=4\rightarrow F^{\prime}=5 transition to remove atoms in \ket{1} , followed by imaging that distinguishes the qubit states by atom presence ( \ket{0} ) or absence ( \ket{1} ). To characterize the preparation fidelity, we apply a Raman pulse to transfer the population from \ket{1} to \ket{0} , leaving any population in other F=4 sublevels to be removed by the state-selective pushout. With N=25 cycles,
the measured population of 98.4% corresponds to a preparation fidelity of about 99.2% after accounting for about 0.8% readout loss [Fig. 1 (c)].
Raman pulse errors contribute approximately 0.1% to the preparation infidelity, while the remainder may arise from residual spectral contamination in the optical beams, which can drive unwanted scattering from shelved atoms.

**中文:** 态选择读出时，施加与 F=4→F′=5 跃迁共振的光移除 |1⟩ 原子，再成像，以有原子（|0⟩）或无原子（|1⟩）区分量子位态。为表征制备保真度，先用拉曼脉冲将 |1⟩ 布居转到 |0⟩，其他 F=4 子能级的布居则被态选择推出光移除。N=25 个循环后测得 98.4% 布居，计入约 0.8% 读出损失后，对应约 99.2% 制备保真度 [图 1(c)]。拉曼脉冲误差约贡献 0.1% 的制备不保真度；其余可能来自光束中的残余频谱污染，使被暂存原子发生不希望的散射。

**解读（非原文）：** 99.2% 是制备指标，99.970% 是门指标，二者并不矛盾。推出读出中的原子缺失还可能混入非目标损失，因此应把读出误差与门误差分开。



<a id="S013"></a>

**Source:** p.3 S013


## III 单量子位控制

**Original:** III Single-qubit control

**中文:** III 单量子位控制



<a id="S014"></a>

**Source:** p.3 S014


**Original:** Having prepared the atoms in a hyperfine clock state, we next turn to single-qubit control. We drive global rotations between the clock states using a two-photon Raman transition. The Raman frequency components are generated from a single laser blue-detuned by 725\,\mathrm{GHz} from the 6S_{1/2}\rightarrow 6P_{3/2} transition, using an electro-optic modulator (EOM) and a chirped Bragg grating [ 45 ] . An in-phase and quadrature (IQ)-modulated microwave drive to the EOM provides independent control of amplitude and phase, enabling arbitrary single-qubit rotations.

**中文:** 将原子制备在超精细钟态后，接着进行单量子位控制。使用双光子拉曼跃迁驱动钟态之间的全局旋转。通过电光调制器（EOM）和啁啾布拉格光栅，从一台相对 6S₁/₂→6P₃/₂ 跃迁蓝失谐 725 GHz 的激光器产生拉曼频率分量 [45]。驱动 EOM 的同相与正交（IQ）调制微波允许独立控制振幅和相位，实现任意单量子位旋转。

**解读（非原文）：** 这里的双光子拉曼负责单量子位门；本文所谓单光子方案指里德伯激发，两者不要混淆。全局控制与任意逐点寻址是不同能力。



<a id="S015"></a>

**Source:** p.3 S015


**Original:** The Raman drive induces coherent Rabi oscillations between the clock states at a Rabi frequency of \Omega_{R}=2\pi\times 350\,\mathrm{kHz} [Fig. 2 (a)].
Ramsey interferometry yields a coherence time of T_{2}^{*}=3.14(2)\,\mathrm{ms} , obtained by averaging the coherence times extracted from fits to individual-site Ramsey signals [Fig. 2 (b)].
The observed dephasing arises mainly from variations in the tweezer-induced differential light shift caused by atomic thermal motion [ 46 , 47 ] , yielding a simulated coherence time of T_{2}^{*}=4.1 ms at our measured temperature.
Averaging the populations across the array before fitting results in a lower value of 1.92(4) ms due to tweezer intensity inhomogeneity.
Applying repeated XY16 dynamical decoupling sequences [ 48 ] , with 1 ms between successive \pi pulses, extends the array-averaged coherence time to 413(24) ms.

**中文:** 拉曼驱动以 ΩR=2π×350 kHz 在钟态间产生相干拉比振荡 [图 2(a)]。Ramsey 干涉给出 T₂*=3.14(2) ms，这是各格点 Ramsey 信号分别拟合所得相干时间的平均值 [图 2(b)]。观测到的退相干主要源于原子热运动导致的光镊差分光移变化 [46,47]；在实测温度下，模拟得到 T₂*=4.1 ms。若先对阵列布居平均再拟合，由于光镊强度不均匀，会得到更短的 1.92(4) ms。施加重复 XY16 动态解耦序列 [48]、相邻 π 脉冲间隔 1 ms，可将阵列平均相干时间延长到 413(24) ms。

**解读（非原文）：** 413 ms 是动态解耦条件下的存储相干时间，不能直接视为运行任意计算电路时始终可用的相干时间。



<a id="C002"></a>

**Source:** p.3 C002


<a id="F002"></a>

**Placed near:** S015；**Source:** p.3 C002

![F002](assets/fig2.png)


**Original:** Figure 2: Coherent control of the clock-state qubit. (a) Raman-driven clock-state Rabi oscillations with a Rabi frequency of 2\pi\times 349.8(7) kHz.
(b) Ramsey measurement. Orange points and the solid line show the array-averaged data and a Gaussian fit with a 1/e decay time of 1.92(4) ms. The shaded decay envelope corresponds to T_{2}^{*}=3.14(2)\, ms, the average coherence time extracted from individual-site fits.
(c) Randomized benchmarking of single-qubit gates. An exponential fit with a baseline of 1/2 yields an average Clifford gate fidelity of 99.970(2)%. Inset: Randomized benchmarking circuit. C_{r} , C_{f} , and n denote a random Clifford gate, the final recovery gate, and the number of Clifford gates, respectively.

**中文:** 图 2：钟态量子位的相干控制。(a) 拉曼驱动的钟态拉比振荡，拉比频率为 2π×349.8(7) kHz。(b) Ramsey 测量。橙色点与实线分别为阵列平均数据及高斯拟合，1/e 衰减时间为 1.92(4) ms；阴影包络对应从各格点单独拟合后平均得到的相干时间 T₂*=3.14(2) ms。(c) 单量子位门的随机基准测试。基线为 1/2 的指数拟合给出平均 Clifford 门保真度 99.970(2)%。插图为随机基准测试电路；Cr、Cf 和 n 分别表示随机 Clifford 门、最终恢复门和 Clifford 门数。

**解读（非原文）：** 图 2(b) 的两个时间来自不同平均顺序，不是作者给出了互相矛盾的测量。



<a id="S016"></a>

**Source:** p.3 S016


**Original:** To suppress rotation errors arising from temporal drifts and spatial inhomogeneity in the Raman Rabi frequency, we employ BB1 composite pulses [ 49 , 50 ] . Together with virtual Z rotations [ 51 ] , implemented by updating the phase of subsequent Raman pulses, we realize arbitrary single-qubit rotations. The relative phase accumulated between pulses due to Raman-induced light shift is also compensated (Appendix B ).

**中文:** 为抑制拉曼拉比频率随时间漂移和空间不均匀造成的旋转误差，采用 BB1 复合脉冲 [49,50]。结合通过更新后续拉曼脉冲相位实现的虚拟 Z 旋转 [51]，可实现任意单量子位旋转。同时补偿拉曼光移导致的脉冲间相对相位积累（附录 B）。

**解读（非原文）：** BB1 用更长的组合旋转抵消幅度误差；虚拟 Z 通过改变后续脉冲的相位参考实现。高保真来自校准与鲁棒控制的配合。



<a id="S017"></a>

**Source:** p.3 S017


**Original:** We characterize the single-qubit gate fidelity using randomized benchmarking (RB) [ 52 , 53 ] , with each Clifford gate decomposed into physical X rotations and virtual Z rotations. Fitting the decay of the averaged return probability yields an average Clifford fidelity of 99.970(2)% [Fig. 2 (c)]. We estimate that spontaneous photon scattering contributes approximately 8\times 10^{-5} to the gate infidelity, while the remaining infidelity may arise from imperfect compensation of the differential light shift from Raman light and imperfections in the IQ modulation.

**中文:** 使用随机基准测试（RB）表征单量子位门保真度 [52,53]，每个 Clifford 门分解为物理 X 旋转和虚拟 Z 旋转。对平均返回概率的衰减进行拟合，得到平均 Clifford 保真度 99.970(2)% [图 2(c)]。估计自发光子散射对门不保真度的贡献约为 8×10⁻⁵，其余可能来自拉曼光差分光移补偿不完善和 IQ 调制缺陷。

**解读（非原文）：** 平均 Clifford 不等同于每个基础 π/2 脉冲的保真度。不能在不知道编译器平均物理脉冲数的情况下，直接换算基础门误差。



<a id="S018"></a>

**Source:** p.3 S018


## IV 双量子位纠缠门

**Original:** IV Two-qubit entangling gate

**中文:** IV 双量子位纠缠门



<a id="S019"></a>

**Source:** p.3 S019


**Original:** Our CZ gate departs from previous implementations in two respects: it uses direct single-photon excitation from the ground state, and it is mediated by Rydberg P state interactions.

**中文:** 我们的 CZ 门与以往实现有两点不同：采用从基态出发的直接单光子激发，并由里德伯 P 态相互作用介导。

**解读（非原文）：** 这是实现路线的变化，不是 CZ 逻辑矩阵的变化。



<a id="S020"></a>

**Source:** p.4 S020


## IV.A 单光子里德伯激发

**Original:** IV.1 Single-photon Rydberg excitation

**中文:** IV.A 单光子里德伯激发



<a id="S021"></a>

**Source:** p.4 S021


**Original:** We employ direct single-photon excitation from \ket{1} to the Rydberg state \ket{r}=\ket{55P_{3/2},m_J=3/2} using \sigma^{+} -polarized 319 nm light. Unlike conventional two-photon excitation schemes for alkali atoms, this approach avoids scattering and light shifts associated with two-photon excitation.

**中文:** 使用 319 nm、σ⁺ 偏振光，将 |1⟩ 直接单光子激发到里德伯态 |r⟩=|55P₃/₂,mJ=3/2⟩。相较于碱金属原子的常规双光子激发方案，这种方法避免了双光子激发相关的散射和光移。

**解读（非原文）：** 避免中间态相关误差不等于完全没有 AC Stark 光移：下一段实际测到了非零光移。



<a id="S022"></a>

**Source:** p.4 S022


**Original:** Our ultraviolet (UV) laser system [ 39 ] produces approximately 1 W of light at 319 nm, of which about 270 mW is available at the fiber output for delivery to atoms, after losses from the acousto-optic modulator (AOM) and fiber coupling. The UV beam propagates along the quantization axis. We optimize its polarization purity by minimizing the Rabi frequency of the \ket{1}\rightarrow\ket{55P_{3/2},m_J=-3/2} transition driven by residual \sigma^{-} polarization, reducing the polarization impurity to below 0.8% in power. With a beam waist of 25 \mu m ( 1/e^{2} intensity radius), we observe coherent Rydberg Rabi oscillations at a frequency of \Omega=2\pi\times 4.63 MHz [Fig. 3 (a)]. We operate at \Omega=2\pi\times 4.3\, MHz for the entangling gates.

**中文:** 紫外（UV）激光系统 [39] 在 319 nm 产生约 1 W 光；经过声光调制器（AOM）和光纤耦合损耗后，光纤输出端约有 270 mW 可送往原子。UV 光沿量子化轴传播。通过最小化残余 σ⁻ 偏振驱动的 |1⟩→|55P₃/₂,mJ=−3/2⟩ 跃迁拉比频率，优化偏振纯度，将按功率计的偏振杂质降到 0.8% 以下。光束腰为 25 μm（强度 1/e² 半径）时，观测到 Ω=2π×4.63 MHz 的相干里德伯拉比振荡 [图 3(a)]。纠缠门使用 Ω=2π×4.3 MHz。

**解读（非原文）：** 1 W 是光源输出，不是到达原子的功率；4.63 MHz 是表征点，4.3 MHz 是门工作点。



<a id="S023"></a>

**Source:** p.4 S023


**Original:** We next characterize the coherence of the ground-Rydberg transition using Ramsey interferometry. Fitting the Ramsey signals at individual array sites yields an average Gaussian 1/e coherence time of T_{2}^{*}=3.7(1)\,\mu s [Fig. 3 (b)]. Assuming Doppler-dominated dephasing, this corresponds to a temperature of 6.0(3)\,\mu K along the excitation beam.

**中文:** 随后使用 Ramsey 干涉表征基态—里德伯跃迁的相干性。逐格点拟合 Ramsey 信号得到平均高斯 1/e 相干时间 T₂*=3.7(1) μs [图 3(b)]。若假设退相干由多普勒效应主导，对应激发光传播方向上的温度为 6.0(3) μK。

**解读（非原文）：** 温度是带假设的反推结果，不是独立于模型的直接测温；若存在额外退相干，温度估计会受影响。



<a id="S024"></a>

**Source:** p.4 S024


**Original:** We also measure the intensity-dependent light shift of the ground-Rydberg transition by tracking its resonance frequency at different Rabi frequencies. The measured shift is fitted to \Delta\nu=\alpha(\Omega/2\pi)^{2} , yielding \alpha=0.025(3)\,\mathrm{MHz}^{-1} [Fig. 3 (c)].
This corresponds to a light shift of 0.46 MHz at our gate operating Rabi frequency, about 40 times smaller than that
for two-photon excitation at a similar Rabi frequency [ 2 ] . Therefore, the gate-error contribution from intensity-induced light-shift fluctuations is negligible (Appendix C.2 ).

**中文:** 通过跟踪不同拉比频率下的共振频率，还测量了依赖光强的基态—里德伯跃迁光移。将测量值拟合到 Δν=α(Ω/2π)²，得到 α=0.025(3) MHz⁻¹ [图 3(c)]。在门工作拉比频率下，这对应 0.46 MHz 光移，比相近拉比频率下双光子激发的光移小约 40 倍 [2]。因此，光强引起的光移涨落对门误差的贡献可以忽略（附录 C.2）。

**解读（非原文）：** 0.025×4.3²≈0.462 MHz，可直接核对。稳定光移可以校准，真正造成随机误差的是其涨落。40 倍是特定参数比较，不能推广为所有双光子门。



<a id="C003"></a>

**Source:** p.4 C003


<a id="F003"></a>

**Placed near:** S024；**Source:** p.4 C003

![F003](assets/fig3.png)


**Original:** Figure 3: Coherent control of the ground-Rydberg transition.
(a) Rydberg Rabi oscillations with a Rabi frequency of 2\pi\times 4.629(8) MHz.
(b) Ramsey measurement. Purple points and the solid line show the array-averaged data and a Gaussian fit with a 1/e decay time of 3.4(1)\,\mu s. The shaded decay envelope corresponds to T_{2}^{*}=3.7(1)\,\mu s, the average coherence time extracted from individual-site fits.
(c) Light shift of the ground-Rydberg transition.

**中文:** 图 3：基态—里德伯跃迁的相干控制。(a) 里德伯拉比振荡，拉比频率为 2π×4.629(8) MHz。(b) Ramsey 测量。紫色点和实线分别为阵列平均数据及高斯拟合，其 1/e 衰减时间为 3.4(1) μs；阴影包络对应各格点分别拟合后平均得到的 T₂*=3.7(1) μs。(c) 基态—里德伯跃迁的光移。

**解读（非原文）：** 图 3 的微秒相干时间针对光学基态—里德伯叠加；图 2 的毫秒时间针对两个基态超精细钟态。



<a id="S025"></a>

**Source:** p.4 S025


## IV.B 控制里德伯 P 态相互作用

**Original:** IV.2 Controlling Rydberg P state interactions

**中文:** IV.B 控制里德伯 P 态相互作用



<a id="S026"></a>

**Source:** p.4 S026


**Original:** Having characterized coherent single-atom Rydberg excitation, we next consider the interactions that mediate the entangling gate.
While early Rydberg-blockade experiments employed Rydberg D states [ 55 , 56 , 57 , 58 ] , recent high-fidelity Rydberg gates have predominantly relied on Rydberg S states [ 21 , 17 , 2 , 19 , 14 , 18 , 15 , 16 ] , which offer isotropic interactions and relatively low electric polarizability.
Rydberg P states have previously been used for Rydberg dressing to realize quantum gates [ 40 , 59 ] and for quantum simulation [ 41 , 60 ] .
Their use in high-fidelity resonant Rydberg gates poses challenges due to their anisotropic interactions and large sensitivity to stray electric fields.

**中文:** 表征单原子里德伯相干激发后，接着考虑介导纠缠门的相互作用。早期里德伯阻塞实验使用 D 态 [55–58]；近年的高保真里德伯门主要依赖 S 态 [21,17,2,19,14,18,15,16]，因为其相互作用各向同性且电极化率较低。P 态此前已通过里德伯缀饰用于量子门 [40,59] 和量子模拟 [41,60]。将其用于高保真共振里德伯门的挑战，在于各向异性相互作用和对杂散电场的高敏感性。

**解读（非原文）：** P 态相互作用用于纠缠并非从本文才开始；本文的首次性要限定在高保真共振门等具体范围。



<a id="S027"></a>

**Source:** p.4 S027


**Original:** The interactions between Rydberg P states depend strongly on the angle \theta between the interatomic and quantization axes [Fig. 4 (a)]. At an interatomic separation of 3.2 \mu m, the relevant pair-state potential closest to resonance has an interaction shift of V/h\approx-45.9 MHz for \theta=90^{\circ} , compared with only -4.4 MHz for \theta=0^{\circ} . To obtain strong intrapair interactions, we therefore orient each gate pair perpendicular to the quantization axis, arranging the atoms into seven pairs with an intrapair separation of 3.2 \mu m and an interpair spacing of 12 \mu m along the quantization axis [Fig. 1 (a)]. At this spacing, the interaction shift between atoms in neighboring pairs is approximately -1.6\, kHz, making interpair crosstalk negligible.

**中文:** 里德伯 P 态相互作用强烈依赖原子间连线与量子化轴夹角 θ [图 4(a)]。原子间距为 3.2 μm 时，最接近共振的相关双原子势能支在 θ=90° 时的相互作用位移 V/h≈−45.9 MHz，而 θ=0° 时仅为 −4.4 MHz。因此，为获得强对内相互作用，将每个门原子对排列为垂直量子化轴，七个原子对的对内间距为 3.2 μm，沿量子化轴的对间距为 12 μm [图 1(a)]。该间距下，相邻原子对之间的相互作用位移约为 −1.6 kHz，对间串扰可忽略。

**解读（非原文）：** |V|/(ℏΩ)≈45.9/4.3≈10.7，阻塞强但不是无限强；需要在优化中计入有限相互作用。−1.6 kHz 是当前几何下的估计，不代表任意密集阵列均无串扰。



<a id="S028"></a>

**Source:** p.4–5 S028


**Original:** In addition to their anisotropic interactions, Rydberg P states exhibit substantially larger static electric polarizabilities than Rydberg S states, making their energies particularly sensitive to residual electric fields. For example, the polarizability of the \ket{55P_{3/2},m_J = 3/2} state is approximately 2710\, MHz cm 2 /V 2 , about 22 times that of the \ket{55S_{1/2},m_J = 1/2} state. The surfaces of the aspheric lenses facing the atoms are coated with indium tin oxide (ITO) to reduce stray charge buildup. We also compensate the residual electric field using electrodes inside the 4 K radiation shield, suppressing its magnitude to below 7 mV/cm.

**中文:** 除各向异性外，P 态的静态电极化率也显著大于 S 态，能量因此对残余电场特别敏感。例如 |55P₃/₂,mJ=3/2⟩ 的极化率约为 2710 MHz·cm²/V²，约为 |55S₁/₂,mJ=1/2⟩ 的 22 倍。朝向原子的非球面透镜表面镀有氧化铟锡（ITO），以减少杂散电荷积累。同时使用 4 K 辐射屏蔽层内部的电极补偿残余电场，将其幅值压到 7 mV/cm 以下。

**解读（非原文）：** 电场补偿是使 P 态方案可工作的关键工程条件。文中给出残余场幅值，但没有完整长期漂移谱，后续规模化还需检查稳定性。



<a id="S029"></a>

**Source:** p.5 S029


## IV.C 时间最优 CZ 门的基准测试

**Original:** IV.3 Benchmarking the time-optimal CZ gate

**中文:** IV.C 时间最优 CZ 门的基准测试



<a id="S030"></a>

**Source:** p.5 S030


**Original:** Building on the characterized Rydberg excitation and interactions, we implement the time-optimal CZ gate protocol [ 61 ] . We numerically optimize the laser phase profile for a fixed amplitude envelope [Fig. 4 (b)]. The optimization accounts for finite Rydberg interactions, off-resonant coupling to \ket{r'}=\ket{55P_{3/2},m_J=1/2} , and fluctuations in the interactions due to thermal motion (Appendix C.1 ). The resulting pulse implements a CZ gate up to single-qubit phases, with a duration of 316 ns and a plateau Rabi frequency of \Omega_{\text{max}}=2\pi\times 4.3 MHz.

**中文:** 基于已表征的里德伯激发和相互作用，实施时间最优 CZ 门协议 [61]。在固定振幅包络下数值优化激光相位波形 [图 4(b)]。优化包含有限里德伯相互作用、对 |r′⟩=|55P₃/₂,mJ=1/2⟩ 的非共振耦合以及热运动造成的相互作用涨落（附录 C.1）。所得脉冲在相差单量子位相位的意义下实现 CZ 门，持续 316 ns，平台拉比频率为 Ωmax=2π×4.3 MHz。

**解读（非原文）：** 所得操作还带局域 Z 相位；补偿后才与标准 CZ 等价。time-optimal 是沿用协议及控制约束下的称呼，文中没有证明真实多能级设备中的全局最短时间。



<a id="C004"></a>

**Source:** p.5 C004


<a id="F004"></a>

**Placed near:** S030；**Source:** p.5 C004

![F004](assets/fig4.png)


**Original:** Figure 4: High-fidelity time-optimal CZ gate using Rydberg P state interactions. (a) Interaction energies of relevant Rydberg pair states versus interatomic separation R at \theta=90^{\circ} (left) and versus \theta at the experimental separation of R=3.2\,\mu m (right), calculated using ARC [ 54 ] . The colors of the solid lines indicate the coupling strength between \ket{1r} and the pair states.
(b) Amplitude (purple) and phase (light blue) profiles of the time-optimal CZ gate.
(c) Echo randomized benchmarking and (d) symmetric stabilizer benchmarking of the CZ gate. Exponential fits with zero offset yield fidelities of 99.76(8)% and 99.78(10)%, respectively. Insets: Circuit diagrams. n denotes the number of CZ gates. R_{c} is a single-qubit rotation randomly drawn from \{X_{\pm\pi/2},Y_{\pm\pi/2}\} . U_{\mathrm{init}} and U_{\mathrm{rec}} are the initialization and recovery unitaries, with U_{\mathrm{init}} preparing one of twelve symmetric stabilizer states [ 14 ] .

**中文:** 图 4：利用里德伯 P 态相互作用的高保真时间最优 CZ 门。(a) 使用 ARC [54] 计算的相关里德伯双原子态相互作用能：左图为 θ=90° 时随原子间距 R 的变化，右图为实验间距 R=3.2 μm 时随 θ 的变化。实线颜色表示 |1r⟩ 与各双原子态的耦合强度。(b) 时间最优 CZ 门的振幅（紫）和相位（浅蓝）波形。(c) CZ 门回波随机基准测试与 (d) 对称稳定子基准测试。零偏置指数拟合分别得到 99.76(8)% 和 99.78(10)% 保真度。插图为电路。n 为 CZ 门数；Rc 从 {X±π/2,Y±π/2} 中随机选取；Uinit 和 Urec 为初始化与恢复幺正操作，Uinit 制备十二个对称稳定子态之一 [14]。

**解读（非原文）：** 这是全文核心图：相互作用几何、脉冲设计和两套门保真度测量都集中在此。两种结果一致提高可信度，但并不构成完整过程层析或相关误差测量。



<a id="S031"></a>

**Source:** p.5 S031


**Original:** To characterize the entangling-gate fidelity, we implement the echo randomized benchmarking sequence [ 2 ] . The tweezers are switched off during each CZ gate to eliminate their light shift of the Rydberg transition.
We modulate the tweezer depth periodically throughout the benchmarking sequence and gradually vary the duty cycle to ramp the modulation in and out, which reduces motional heating [ 6 ] .
The modulation alternates 20 \mu s tweezer-on and 1 \mu s tweezer-off intervals, with each CZ gate placed in a tweezer-off interval. The single-qubit gates are performed entirely within the tweezer-on intervals, where the tweezer-induced differential light shift between the qubit states is constant, avoiding uncontrolled Z rotations.

**中文:** 为表征纠缠门保真度，采用回波随机基准测试序列 [2]。每个 CZ 门期间关闭光镊，消除光镊对里德伯跃迁的光移。在整个基准序列中周期调制光镊深度，并逐渐改变占空比以平滑开启和关闭调制，从而减少运动加热 [6]。调制交替包含 20 μs 光镊开启和 1 μs 光镊关闭区间，每个 CZ 门置于关闭区间。单量子位门全部在开启区间完成，此时光镊对两个量子位态的差分光移恒定，可避免不可控 Z 旋转。

**解读（非原文）：** 316 ns 是纠缠脉冲宽度；当前测试中的开关镊节拍约为 21 μs。不能用 1/316 ns 直接宣称整机可持续门速率。



<a id="S032"></a>

**Source:** p.5 S032


**Original:** Starting from \ket{00} , we vary the number of CZ gates while keeping both the number of single-qubit operations and the number of tweezer-off intervals fixed. The sequence ideally returns the atoms to \ket{00} . Fitting the return probability to an exponential decay with zero offset yields a raw CZ gate fidelity of 99.76(8)% [Fig. 4 (c)].

**中文:** 从 |00⟩ 出发，在保持单量子位操作数与关闭光镊区间数固定的同时改变 CZ 门数。理想情况下序列使原子返回 |00⟩。以零偏置指数衰减拟合返回概率，得到未经后选择的 CZ 门保真度 99.76(8)% [图 4(c)]。

**解读（非原文）：** 固定其他操作数，是为了把随 CZ 数增长的误差与共同背景分离。零偏置是此协议采用的拟合形式，不能照搬普通单量子位 RB 的 1/2 基线。



<a id="S033"></a>

**Source:** p.5 S033


**Original:** We also perform symmetric stabilizer benchmarking following Ref. [ 14 ] , which is designed to reduce sensitivity to single-qubit gate errors. Given our high single-qubit gate fidelity, we expect the effect of single-qubit errors on the inferred CZ gate error to be small.
This measurement yields
a consistent fidelity of 99.78(10)% [Fig. 4 (d)].

**中文:** 还遵循文献 [14] 进行了对称稳定子基准测试，其设计目的是降低对单量子位门误差的敏感性。鉴于本实验单量子位门保真度很高，预计单量子位误差对推断 CZ 门误差的影响较小。该测量给出一致的保真度 99.78(10)% [图 4(d)]。

**解读（非原文）：** 两个估计差 0.02 个百分点，远小于各自不确定度。不应将它们当成完全独立测量后随意合并以缩小误差条。



<a id="S034"></a>

**Source:** p.5 S034


## IV.D 误差预算及预期改进

**Original:** IV.4 Error budget and projected improvements

**中文:** IV.D 误差预算及预期改进



<a id="S035"></a>

**Source:** p.5 S035


**Original:** Our measured CZ gate fidelity is comparable to the state of the art [ 14 , 15 , 19 , 21 ] and agrees with the fidelity of 99.80% predicted by our error model (Fig. 5 ). The model accounts for Doppler shifts and finite-interaction fluctuations arising from thermal atomic motion, Rydberg decay, and frequency and intensity noise of the excitation laser.

**中文:** 实测 CZ 门保真度与先进水平相当 [14,15,19,21]，并与误差模型预测的 99.80% 一致（图 5）。模型考虑了原子热运动产生的多普勒频移和有限相互作用涨落、里德伯衰变，以及激发激光的频率和光强噪声。

**解读（非原文）：** 一致意味着总误差在测量精度内相符，并不意味着每个模型误差通道都已经被独立实验验证。



<a id="S036"></a>

**Source:** p.5–6 S036


**Original:** Beyond the achieved fidelity, the cryogenic platform offers a distinct route to further improvement. In state-of-the-art room-temperature implementations, the finite Rydberg lifetime is a dominant source of gate error. By contrast, the extended Rydberg lifetime of approximately 406 \mu s in our cryogenic system [ 39 ] suppresses the calculated contribution from Rydberg decay to only 2.7\times 10^{-4} . The remaining infidelity is dominated by atomic motion, primarily through Doppler shifts ( 1.26\times 10^{-3} ), with a smaller contribution from fluctuations in the Rydberg interaction strength. Whereas increasing excitation power has been an important strategy for reducing errors in room-temperature implementations [ 21 , 14 ] , the distinct error budget of our cryogenic platform makes improved atomic cooling a particularly promising route to higher gate fidelities.

**中文:** 除已实现的保真度外，低温平台还提供了独特的进一步改进路径。最先进的室温实现中，有限里德伯寿命是主要门误差来源之一。相比之下，本低温系统中约 406 μs 的延长里德伯寿命 [39] 将衰变的计算误差贡献压到仅 2.7×10⁻⁴。剩余不保真度由原子运动主导，主要来自多普勒频移（1.26×10⁻³），相互作用强度涨落贡献较小。提高激发功率曾是室温方案减小误差的重要策略 [21,14]；本低温平台不同的误差预算使改善原子冷却成为特别有前景的提升路径。

**解读（非原文）：** 多普勒项约占模型总误差 64.3%，衰变约 13.8%。主导项已转移，但衰变没有消失。



<a id="C005"></a>

**Source:** p.6 C005


<a id="F005"></a>

**Placed near:** S036；**Source:** p.6 C005

![F005](assets/fig5.png)


**Original:** Figure 5: Simulated error budget for the time-optimal CZ gate and projected improvements.
Error contributions are shown for current experimental conditions, Raman sideband cooling to mean motional occupations of \bar{n}_{r}=0.1 and \bar{n}_{a}=1 , and the same cooling combined with tripled excitation intensity and cavity filtering of laser frequency noise (Appendix C.3 ).
The simulated total infidelities for the three cases are 1.96\times 10^{-3} , 0.71\times 10^{-3} and 0.31\times 10^{-3} , respectively.
The open circle indicates the measured CZ gate error of 0.24(8)%.

**中文:** 图 5：时间最优 CZ 门的模拟误差预算与预期改进。分别展示当前实验条件、拉曼边带冷却至平均运动占据数 n̄r=0.1 与 n̄a=1，以及在相同冷却基础上将激发光强增至三倍并对激光频率噪声进行腔滤波的误差贡献（附录 C.3）。三种情形模拟的总不保真度依次为 1.96×10⁻³、0.71×10⁻³ 和 0.31×10⁻³。空心圆表示实测 CZ 门误差 0.24(8)%。

**解读（非原文）：** 注意纵轴是百分数。0.31×10⁻³ 是概率 0.00031，对应误差 0.031%，保真度约 99.969%。



<a id="S037"></a>

**Source:** p.6 S037


**Original:** In our current experiment, polarization gradient cooling yields a temperature of 6.0(3)\,\mu K along the UV excitation beam, corresponding to a mean radial motional occupation of \bar{n}_{r}=2.75(17) at a trapping frequency of 38.9 kHz. Raman sideband cooling (RSC) provides an established technique for reaching substantially lower temperatures, with previous experiments achieving mean motional occupations of \bar{n}_{r}<0.1 and \bar{n}_{a}<1 in the radial and axial directions, respectively [ 62 , 63 , 64 , 47 ] . Following RSC, atoms cooled in a stretched state can be transferred to the clock state using coherent Raman pulses, minimizing additional heating.

**中文:** 当前实验使用偏振梯度冷却，沿 UV 激发方向温度为 6.0(3) μK；在 38.9 kHz 俘获频率下，对应平均径向运动占据数 n̄r=2.75(17)。拉曼边带冷却（RSC）是达到更低温度的成熟技术，先前实验已分别在径向和轴向达到 n̄r<0.1 与 n̄a<1 [62–64,47]。RSC 后，可用相干拉曼脉冲将已冷却到伸展态的原子转入钟态，尽量减少额外加热。

**解读（非原文）：** 低温屏蔽并不会自动把原子运动冷到基态。环境温度控制 BBR，激光冷却控制原子速度，是两个独立旋钮。



<a id="S038"></a>

**Source:** p.6 S038


**Original:** To quantify the potential improvement, we first consider mean motional occupations of \bar{n}_{r}=0.1 and \bar{n}_{a}=1 , while keeping all other parameters unchanged. Under these conditions, our model predicts a raw CZ gate fidelity of 99.93%.
Higher excitation power offers further improvement.
UV laser output of up to 3 W has been demonstrated at the nearby wavelength of 317 nm [ 65 ] , three times our current power.
Laser frequency noise can also be reduced by cavity filtering [ 14 ] .
With these improvements and a reoptimized pulse, our model predicts a raw CZ gate fidelity of 99.97% (Fig. 5 and Appendix C.3 ).
Additional gains may be achieved by reducing the intrapair separation, increasing the magnetic field, and choosing a higher-lying Rydberg state with a longer lifetime.

**中文:** 为量化潜在提升，首先考虑 n̄r=0.1、n̄a=1，保持其他参数不变。此时模型预测未经后选择 CZ 门保真度为 99.93%。更高激发功率可进一步改善性能。在邻近的 317 nm 波长，已实现最高 3 W 的 UV 输出 [65]，是当前功率的三倍。激光频率噪声还可通过腔滤波降低 [14]。结合这些改进与重新优化的脉冲，模型预测未经后选择 CZ 门保真度为 99.97%（图 5、附录 C.3）。减小对内间距、增大磁场、选择寿命更长的更高里德伯态也可能带来额外提升。

**解读（非原文）：** 这是组合改进后的预测，不是只靠把屏蔽温度降低就能达到的结果。三倍光强只使拉比频率提高 √3 倍。



<a id="S039"></a>

**Source:** p.6 S039


## V 结论与展望

**Original:** V Conclusions and outlook

**中文:** V 结论与展望



<a id="S040"></a>

**Source:** p.6 S040


**Original:** In this work, we have demonstrated the first universal quantum gate set in a cryogenic atom array, with single- and two-qubit gate fidelities on par with those of leading room-temperature implementations. These results show that high-fidelity universal quantum logic can be realized in a cryogenic environment that strongly suppresses BBR-induced Rydberg transitions and extends Rydberg lifetimes.
To our knowledge, our CZ gate is also the first high-fidelity entangling gate based on single-photon Rydberg excitation in alkali atoms and the first high-fidelity entangling gate mediated by Rydberg P state interactions. This implementation combines precise control of residual electric fields with an atom-array geometry that accounts for the strongly anisotropic P state interactions.

**中文:** 本工作在低温原子阵列中演示了首个通用量子门集合，其单、双量子位门保真度达到领先室温实现的同等水平。这表明，在强烈抑制 BBR 诱导里德伯跃迁并延长里德伯寿命的低温环境中，可以实现高保真通用量子逻辑。据我们所知，该 CZ 门还是碱金属原子中首个基于单光子里德伯激发的高保真纠缠门，也是首个由里德伯 P 态相互作用介导的高保真纠缠门。该实现将残余电场的精确控制与适应 P 态强各向异性相互作用的阵列几何结合起来。

**解读（非原文）：** 通用门集合的物理构件已演示；这并不同时证明大型阵列任意单点寻址、逻辑纠错或深电路能力。



<a id="S041"></a>

**Source:** p.6 S041


**Original:** By suppressing errors from finite Rydberg lifetimes, cryogenic operation leaves atomic motion as the dominant source of infidelity. Our model projects a raw CZ fidelity of 99.97% with improved cooling, higher excitation intensity, and cavity filtering of laser frequency noise. The extended Rydberg lifetime also provides greater flexibility for implementing robust gates by reducing the decay penalty associated with longer gate durations [ 66 , 67 , 68 ] . More broadly, suppressing BBR-induced contaminant Rydberg states may reduce correlated errors and relax constraints on parallel and repeated gate operations.

**中文:** 通过抑制有限里德伯寿命引起的误差，低温运行使原子运动成为不保真度的主要来源。模型预测，改善冷却、提高激发光强并对激光频率噪声做腔滤波后，未经后选择 CZ 保真度可达 99.97%。延长里德伯寿命还减轻了更长门操作的衰变代价，为实现鲁棒门提供更大灵活性 [66–68]。更广泛地说，抑制 BBR 诱导污染里德伯态可能减小关联误差，放宽并行和重复门操作的约束。

**解读（非原文）：** 降低污染态关联误差是有物理依据的展望；本文并未直接展示其时空关联函数或逻辑错误率改善。



<a id="S042"></a>

**Source:** p.6 S042


**Original:** Looking forward, the cryogenic atom array could be scaled to substantially larger sizes. We currently use an array within an 80 \mu m-diameter region, limited by the field of view of the aspheric lenses. This could accommodate a few hundred tweezers at 4 \mu m spacing.
Larger arrays could be realized through aberration correction [ 69 ] or in-vacuum microscope objectives [ 37 , 38 ] , which have enabled approximately two thousand tweezers in a cryogenic array [ 38 ] .
Another constraint is the cryostat’s cooling power. At 3 mW per tweezer and an estimated 1% absorption of the tweezer light, the available cooling power of about 0.4 W at the 4 K stage can support more than ten thousand tweezers.

**中文:** 展望未来，低温阵列可扩展至更大规模。当前阵列位于直径 80 μm 的区域内，受非球面透镜视场限制；以 4 μm 间距可容纳数百个光镊。通过像差校正 [69] 或真空内显微物镜 [37,38] 可实现更大阵列；后者已在低温阵列中实现约两千个光镊 [38]。另一约束是制冷功率：按每个光镊 3 mW、光镊光吸收约 1% 估计，4 K 级约 0.4 W 的制冷能力可支持一万多个光镊。

**解读（非原文）：** 0.4/(0.003×0.01)≈13333 是仅按该光吸收热负载估算的数量级，不是已证明一万原子的操控、装载与门能力。



<a id="S043"></a>

**Source:** p.6–7 S043


**Original:** Acknowledgments —
We would like to thank Chenyuan Li and Yicheng Bao for helpful discussions. We thank Jingxin Deng for assistance in building the single-qubit gate setup.
This work was supported by the U.S. Department of Energy, Office of Science, National Quantum Information Science Research Centers, Co-design Center for Quantum Advantage (C2QA) under contract number DE-SC0012704, the National Science Foundation (QLCI grant OMA-2120757), the Brown Science Foundation and the David and Lucile Packard Foundation (grant no. 2016-65128). D.S. was supported by the Daishin Songchon Foundation Graduate Research Fellowship.

**中文:** 致谢——感谢 Chenyuan Li 和 Yicheng Bao 的有益讨论，感谢 Jingxin Deng 帮助搭建单量子位门装置。本工作得到美国能源部科学办公室国家量子信息科学研究中心之量子优势协同设计中心（C2QA，合同 DE-SC0012704）、美国国家科学基金会（QLCI 项目 OMA-2120757）、Brown Science Foundation，以及 David and Lucile Packard Foundation（项目 2016-65128）支持。D.S. 获得 Daishin Songchon Foundation 研究生研究奖学金支持。

**解读（非原文）：** 保留机构、姓名及项目编号，避免把致谢段从全文翻译中省去。



<a id="S044"></a>

**Source:** p.7 S044


**Original:** Competing interests — J.D.T. is a shareholder in Logiqal, Inc.

**中文:** 利益冲突——J.D.T. 为 Logiqal, Inc. 的股东。

**解读（非原文）：** 这是作者披露，不影响对数据的直接读取；评价仍需依据方法与证据。



<a id="S045"></a>

**Source:** p.7 S045


## 附录 A：实验时序

**Original:** Appendix A Experimental sequence

**中文:** 附录 A：实验时序



<a id="S046"></a>

**Source:** p.7 S046


**Original:** Atoms are first loaded into a 3D magneto-optical trap (MOT) for 200 ms, followed by a 40 ms optical-molasses stage for tweezer loading. The tweezers remain on throughout both stages. The total loading time of 240 ms yields a typical array filling fraction of approximately 55%. Both tweezers in a pair are occupied with a probability of about 30%. The tweezers have a waist of 1.12 \mu m and a trap depth of 1.1 mK. The tweezer light is at 936 nm, a magic wavelength for the cesium D2 line.

**中文:** 首先在三维磁光阱（MOT）中装载原子 200 ms，随后进行 40 ms 光学黏团阶段，将原子装入光镊。两个阶段光镊始终开启。总装载时间 240 ms，典型阵列填充率约 55%，一个原子对的两个光镊均被占据的概率约 30%。光镊腰为 1.12 μm，阱深 1.1 mK，波长 936 nm，为铯 D2 线的魔术波长。

**解读（非原文）：** 0.55²≈0.30，与双占据概率相符。7×2 是器件布局，并非每次实验都确定性填满 14 个原子。



<a id="S047"></a>

**Source:** p.7 S047


**Original:** Following loading, we apply a first stage of polarization gradient cooling (PGC). The tweezer trap depth is then ramped down to 300\,\mu K and the atoms are imaged with a 30\,\text{ms} exposure time at a detuning of \Delta=-15\,\Gamma , where \Gamma=2\pi\times 5.22\, MHz is the natural linewidth of the D2 transition. Subsequently, we apply the second stage of PGC at \Delta=-23\,\Gamma .
We then switch to a magnetic bias field of 13.8 G along the z direction for state preparation and gate operations. For readout, we turn off the bias field, remove atoms in F=4 using resonant pushout light, and image the remaining atoms.

**中文:** 装载后进行第一阶段偏振梯度冷却（PGC），随后将光镊阱深降至 300 μK；在失谐 Δ=−15Γ 下曝光 30 ms 成像，其中 Γ=2π×5.22 MHz 为 D2 跃迁自然线宽。接着在 Δ=−23Γ 下进行第二阶段 PGC。然后切换到沿 z 方向的 13.8 G 偏置磁场，用于态制备和门操作。读出时关闭偏置场，使用共振推出光移除 F=4 原子，并成像剩余原子。

**解读（非原文）：** 阱深以温度单位表示能量 U/kB，不是原子温度等于 300 μK。



<a id="S048"></a>

**Source:** p.7 S048


**Original:** We control the magnetic field using a pair of superconducting coils inside the 4 K radiation shield and three pairs of coils outside the room-temperature vacuum chamber.
The superconducting coils generate the magnetic-field gradient for the 3D MOT. A current of 1.2 A through each coil produces a gradient of 8.4 G/cm. An H-bridge switches the coils from an anti-Helmholtz to a Helmholtz configuration, providing a bias field of 13.8 G during state preparation and gate operations. Changes in the magnetic field have a settling time of approximately 60 ms, limited by eddy currents in the apparatus.
The external coils provide small bias fields to improve MOT–tweezer overlap during loading and compensate for background fields during PGC and imaging.
Field changes produced by these coils take about 200 ms to settle, so they are kept at the background-field compensation settings after loading.

**中文:** 磁场由 4 K 辐射屏蔽层内的一对超导线圈，以及室温真空腔外的三对线圈控制。超导线圈产生三维 MOT 磁场梯度，每个线圈通入 1.2 A 可产生 8.4 G/cm 梯度。H 桥将线圈从反亥姆霍兹配置切换为亥姆霍兹配置，在态制备和门操作阶段提供 13.8 G 偏置场。磁场改变后约需 60 ms 稳定，受装置涡流限制。外部线圈提供小偏置场，在装载时改善 MOT 与光镊重合，并在 PGC 和成像时补偿背景场。这些线圈改变磁场后约需 200 ms 稳定，因此装载后保持在背景场补偿设置。

**解读（非原文）：** 可扩展性不能只看 316 ns 门：磁场切换、装载、成像都决定实验吞吐率。



<a id="S049"></a>

**Source:** p.7 S049


## 附录 B：单量子位门校准

**Original:** Appendix B Single-qubit gate calibration

**中文:** 附录 B：单量子位门校准



<a id="S050"></a>

**Source:** p.7 S050


**Original:** We generate the 9.2 GHz microwave signal by IQ-modulating a 4.6 GHz oscillator and subsequently frequency doubling its output. We first characterize the IQ modulator electrically, compensating DC offsets, gain imbalances, and quadrature errors. We then refine the Raman pulse amplitudes and phases using error-amplification measurements on the atoms [ 70 ] .

**中文:** 对 4.6 GHz 振荡器进行 IQ 调制，再将输出倍频，产生 9.2 GHz 微波信号。首先用电学方法表征 IQ 调制器，补偿直流偏置、增益不平衡和正交误差，再通过原子上的误差放大测量进一步校准拉曼脉冲的振幅和相位 [70]。

**解读（非原文）：** 误差放大用重复操作把小系统误差累积成易测偏差；电路端校准后仍需用原子端响应校准。



<a id="S051"></a>

**Source:** p.7 S051


**Original:** The Raman light induces a differential ac Stark shift between the clock states, causing the qubit resonance frequency to differ between illuminated and dark intervals. We determine the resonance frequency under Raman illumination and use Ramsey interferometry to measure the frequency shift and calibrate the phase accumulated between pulses. At our operating intensity, the differential Stark shift is approximately 11 kHz. We find that additional pulse-phase corrections are needed, possibly due to switching transients and pulse distortions.

**中文:** 拉曼光使钟态间产生差分交流 Stark 光移，导致光照与暗区间的量子位共振频率不同。我们确定拉曼光照下的共振频率，并用 Ramsey 干涉测量频移、校准脉冲间累积相位。在工作光强下，差分 Stark 光移约为 11 kHz。实验发现还需要额外的脉冲相位修正，可能源于开关瞬态和脉冲畸变。

**解读（非原文）：** 不要把基态拉曼光移 11 kHz 与 UV 基态—里德伯光移 0.46 MHz 混为一谈。



<a id="S052"></a>

**Source:** p.7 S052


**Original:** To suppress errors due to amplitude variation, we implement BB1 composite rotations. In our Clifford gate compiler, there is only one type of physical gate pulse: a BB1 composite \pi/2 rotation consisting of the target \pi/2 pulse and a corrective \pi – 2\pi – \pi sequence. We calibrate the individual pulses while preserving their relative timing within the Raman pulse illumination window to minimize the effects of switching transients. Residual coherent-control errors, including imperfect Stark-shift compensation and IQ calibration, may contribute to the measured single-qubit gate infidelity.

**中文:** 为抑制振幅变化引起的误差，采用 BB1 复合旋转。在 Clifford 门编译器中仅使用一种物理门脉冲：由目标 π/2 脉冲与校正 π–2π–π 序列组成的 BB1 复合 π/2 旋转。校准各脉冲时保持其在拉曼光照窗口内的相对时序，以尽量减小开关瞬态影响。残余相干控制误差，包括 Stark 光移补偿不完善与 IQ 校准误差，可能贡献实测单量子位门不保真度。

**解读（非原文）：** 这里说明基础物理脉冲本身已经是复合脉冲。文中未给出完整控制参数表，严格复现实验还需要波形与校准细节。



<a id="S053"></a>

**Source:** p.7 S053


## 附录 C：CZ 门设计与误差来源

**Original:** Appendix C CZ gate design and error sources

**中文:** 附录 C：CZ 门设计与误差来源



<a id="S054"></a>

**Source:** p.7 S054


## C.1 脉冲设计

**Original:** C.1 Pulse design

**中文:** C.1 脉冲设计



<a id="S055"></a>

**Source:** p.7 S055


**Original:** We design the time-optimal CZ gate using phase-modulated excitation with a fixed amplitude envelope, following the protocol of Ref. [ 61 ] . We use a Tukey amplitude envelope with smooth rise and fall segments of 31.4\,\mathrm{ns} each and a plateau Rabi frequency of \Omega_{\max}=2\pi\times 4.3\, MHz. We numerically optimize the phase profile for a total pulse duration of 316 ns, including finite Rydberg interactions and off-resonant coupling to the neighboring Zeeman sublevel.

**中文:** 遵循文献 [61]，用固定振幅包络的相位调制激发设计时间最优 CZ 门。使用 Tukey 振幅包络，平滑上升和下降段各为 31.4 ns，平台拉比频率 Ωmax=2π×4.3 MHz。在总时长 316 ns 下数值优化相位波形，并计入有限里德伯相互作用与邻近塞曼子能级的非共振耦合。

**解读（非原文）：** 与理想方波门相比，有限上升下降时间与多能级泄漏都纳入设计。不能仅由图形唯一恢复完整波形。



<a id="S056"></a>

**Source:** p.7 S056


**Original:** The single-atom model includes the two qubit states and two Rydberg states, \{\ket{0},\ket{1},\ket{r},\ket{r'}\} . The excitation light resonantly couples \ket{1} to \ket{r} with a Rabi frequency \Omega(t) , while coupling \ket{1} to \ket{r'} with a Rabi frequency \Omega(t)/\sqrt{3} and a detuning of 25.8 MHz. Including \ket{r'} in the phase-profile optimization suppresses errors from coupling to this state. The state \ket{0} is treated as uncoupled.

**中文:** 单原子模型包含两个量子位态和两个里德伯态，即 {|0⟩,|1⟩,|r⟩,|r′⟩}。激发光以拉比频率 Ω(t) 共振耦合 |1⟩ 与 |r⟩，同时以 Ω(t)/√3 耦合 |1⟩ 与 |r′⟩，失谐为 25.8 MHz。将 |r′⟩ 纳入相位优化，可以压低耦合到该态产生的误差。|0⟩ 被视为不耦合。

**解读（非原文）：** 目标 Ω/2π=4.3 MHz；邻态耦合约 2.48 MHz、失谐 25.8 MHz，足够小但不能在 10⁻³ 精度要求下直接忽略。



<a id="S057"></a>

**Source:** p.7 S057


**Original:** To model the interactions, we numerically diagonalize the Rydberg-pair Hamiltonian using ARC [ 54 ] and calculate the optical couplings to the resulting eigenstates.
To account for thermal fluctuations in the interatomic separation, we optimize candidate pulses at several design separations and select the pulse with the highest fidelity averaged over the thermal position distribution. For the nominal experimental separation of 3.2\,\mu m, the selected pulse is optimized at a design separation of 3.4\,\mu m.

**中文:** 为模拟相互作用，使用 ARC [54] 数值对角化里德伯双原子哈密顿量，并计算与所得本征态的光学耦合。为计入原子间距的热涨落，在多个设计间距下优化候选脉冲，再选择对热位置分布平均后保真度最高的脉冲。实验标称间距为 3.2 μm，最终选择的脉冲在设计间距 3.4 μm 下优化得到。

**解读（非原文）：** 3.4 μm 是优化模型参数，不是实验实际把原子移到了 3.4 μm。分布平均的最优点可偏离标称位置。



<a id="S058"></a>

**Source:** p.7 S058


**Original:** We evaluate the gate fidelity averaged over pure input states drawn from the Haar measure on the full two-qubit computational space, counting population outside this space as error. The target operation is a CZ gate up to an identical single-qubit phase on each qubit.

**中文:** 门保真度通过对完整双量子位计算空间中按 Haar 测度抽取的纯输入态求平均来评估，并把流出该空间的布居计作误差。目标操作是在每个量子位上附带相同单量子位相位的 CZ 门。

**解读（非原文）：** 这是模拟所用平均门保真度定义，包含泄漏惩罚。实验基准测试是间接推断，不能与每一种特定输入态保真度画等号。



<a id="S059"></a>

**Source:** p.7–8 S059


**Original:** With the designed CZ pulse waveform, we experimentally optimize the overall amplitude and center frequency by maximizing the return probability in an echo randomized benchmarking sequence containing 16 CZ gates. For symmetric stabilizer benchmarking (SSB), we additionally calibrate the single-qubit phase using an SSB sequence containing 18 CZ gates.

**中文:** 采用设计好的 CZ 脉冲波形后，在包含 16 个 CZ 门的回波随机基准序列中，通过最大化返回概率实验优化整体振幅和中心频率。对称稳定子基准测试（SSB）还使用含 18 个 CZ 门的序列额外校准单量子位相位。

**解读（非原文）：** 需要区分用于调参的序列与最终拟合数据。文中没有完整列出样本数和长期稳定性统计，不宜额外推断。



<a id="S060"></a>

**Source:** p.8 S060


## C.2 误差来源

**Original:** C.2 Error sources

**中文:** C.2 误差来源



<a id="S061"></a>

**Source:** p.8 S061


**Original:** Our model predicts a total gate infidelity of approximately 1.96\times 10^{-3} , dominated by Doppler shifts, with individual contributions summarized in Table 1 .
We use a temperature of 6\,\mu K along the excitation-beam direction, extracted from the Rydberg Ramsey measurement. Our optical pumping and repumping beams propagate along the y direction [Fig. 1 (a)]. Numerical simulations suggest that this beam geometry produces approximately 3\,\mu K more heating along y than along the other directions during optical pumping. We therefore use temperatures of (T_{x},T_{y},T_{z})=(6,9,6)\,\mu K in the gate-error simulations. The tweezer axis lies along x , and the measured radial and axial trapping frequencies are 38.9 and 5.1 kHz, respectively.

**中文:** 模型预测总门不保真度约为 1.96×10⁻³，由多普勒频移主导，各项贡献见表 I。沿激发光方向采用从里德伯 Ramsey 测量提取的 6 μK 温度。抽运和再抽运光沿 y 方向传播 [图 1(a)]；数值模拟表明，该几何在光抽运时使 y 方向相较其他方向多加热约 3 μK。因此门误差模拟采用 (Tx,Ty,Tz)=(6,9,6) μK。光镊轴沿 x，测得径向和轴向俘获频率分别为 38.9 和 5.1 kHz。

**解读（非原文）：** 不是三个方向都独立实测为 6、9、6 μK：9 μK 包含加热模拟假设。检查误差模型时应对该假设做敏感性分析。



<a id="C006"></a>

**Source:** p.8 C006


<a id="T001"></a>

**Placed near:** S061；**Source:** p.8 C006

![T001](assets/table1.png)


| Error source / 误差来源 | Current / 当前 | RSC | RSC + 3× intensity + cavity filtering / 综合改进 |
|---|---:|---:|---:|
| Doppler shifts / 多普勒频移 | 12.6 | 2.26 | 0.76 |
| Finite interaction / 有限相互作用 | 2.3 | 0.10 | 0.16 |
| Rydberg decay / 里德伯衰变 | 2.7 | 2.68 | 1.59 |
| Laser frequency noise / 激光频率噪声 | 1.9 | 1.96 | 0.45 |
| Laser intensity noise / 激光强度噪声 | 0.1 | 0.10 | 0.10 |
| Total / 总计 | 19.6 | 7.10 | 3.06 |


**Original:** Table 1: Simulated CZ gate error budget under current and projected conditions. All infidelities are in units of 10^{-4} . The RSC projection uses \bar{n}_{r}=0.1 and \bar{n}_{a}=1 . The final column additionally includes tripled excitation intensity and cavity filtering.

**中文:** 表 I：当前及预期条件下的 CZ 门模拟误差预算。所有不保真度单位均为 10⁻⁴。RSC 预测采用 n̄r=0.1、n̄a=1；最后一列还包括三倍激发光强及腔滤波。

**解读（非原文）：** 表内当前模型总和为 19.6×10⁻⁴；最终预测细值为 3.06×10⁻⁴，与正文的约 3.1×10⁻⁴ 一致。



<a id="S062"></a>

**Source:** p.8 S062


**Original:** The finite-interaction contribution includes errors from coupling to both singly and doubly excited Rydberg states, including \ket{r'} .

**中文:** 有限相互作用贡献包含与单激发和双激发里德伯态耦合引起的误差，其中包括 |r′⟩。

**解读（非原文）：** 这个分类比简单的 Ω²/V² 阻塞泄漏更广，不能只套一个两能级公式代替完整计算。



<a id="S063"></a>

**Source:** p.8 S063


**Original:** We estimate the errors from laser frequency and intensity noise using the linear-response approach [ 14 ] and the measured noise spectra of the 638 nm light before second-harmonic generation (SHG). The calculation accounts for frequency doubling and filtering by the SHG cavity, with a linewidth of approximately 1 MHz. The estimated contribution from laser intensity noise, including intensity-induced light-shift fluctuations, is about 1\times 10^{-5} .

**中文:** 利用线性响应方法 [14] 和二次谐波产生（SHG）前 638 nm 光的实测噪声谱，估计激光频率及强度噪声的误差。计算考虑倍频与 SHG 腔的滤波效应，腔线宽约 1 MHz。激光强度噪声（包括强度诱导光移涨落）的估计贡献约为 1×10⁻⁵。

**解读（非原文）：** 使用可测噪声谱预测门响应，比只给激光线宽更有信息；门误差取决于噪声频谱和脉冲响应函数的重叠。



<a id="S064"></a>

**Source:** p.8 S064


**Original:** We also evaluate fluctuations in the interaction angle about \theta=90^{\circ} due to atomic motion along the z direction. The radial confinement of the tweezers limits these angular fluctuations, resulting in an additional infidelity below 1\times 10^{-6} .

**中文:** 还评估了沿 z 方向原子运动引起的、θ=90° 附近的相互作用角度涨落。光镊径向束缚限制了这些角涨落，使其额外不保真度低于 1×10⁻⁶。

**解读（非原文）：** 方向依赖很强不意味着角度涨落必然主导：局部工作点、束缚强度与运动幅度共同决定误差。



<a id="S065"></a>

**Source:** p.8 S065


## C.3 预期改进

**Original:** C.3 Projected improvements

**中文:** C.3 预期改进



<a id="S066"></a>

**Source:** p.8 S066


**Original:** We first consider the improvement from Raman sideband cooling alone, using mean motional occupations of \bar{n}_{r}=0.1 and \bar{n}_{a}=1 .
We reoptimize the pulse at the experimental interatomic separation of 3.2\,\mu m. With all other physical parameters unchanged, the total projected infidelity decreases to 7.1\times 10^{-4} , including a Doppler contribution of 2.26\times 10^{-4} . The projected infidelity can be further reduced to 6.0\times 10^{-4} by adiabatically lowering the tweezer depth, balancing reduced Doppler shifts against increased fluctuations in the interatomic separation.

**中文:** 首先仅考虑拉曼边带冷却的提升，设平均运动占据数 n̄r=0.1、n̄a=1，并在实际原子间距 3.2 μm 下重新优化脉冲。其他物理参数不变时，预测总不保真度降至 7.1×10⁻⁴，其中多普勒项为 2.26×10⁻⁴。通过绝热降低光镊深度，在减小多普勒频移和增大原子间距涨落之间取得平衡，还可将预测不保真度降至 6.0×10⁻⁴。

**解读（非原文）：** 即使只改变冷却，脉冲也重新优化；浅阱降低速度分布，却放大位置分布，说明速度和位置误差需要共同优化。



<a id="S067"></a>

**Source:** p.8 S067


**Original:** We then consider a threefold increase in excitation intensity, corresponding to a Rabi frequency of 2\pi\times 7.45\, MHz. We also include filtering of the external-cavity diode laser (ECDL) light through an ultralow-expansion (ULE) cavity with a linewidth of approximately 50 kHz to suppress laser frequency noise. Reoptimizing the pulse under these conditions reduces the total projected infidelity to approximately 3.1\times 10^{-4} .
Individual error contributions for both projections are listed in Table 1 .

**中文:** 接着考虑将激发光强增至三倍，对应拉比频率 2π×7.45 MHz。同时将外腔二极管激光器（ECDL）的光通过线宽约 50 kHz 的超低膨胀（ULE）腔滤波，抑制激光频率噪声。在这些条件下重新优化脉冲，预测总不保真度降至约 3.1×10⁻⁴。两种预测情形的各项误差列于表 I。

**解读（非原文）：** 4.3√3≈7.45；最终预算中衰变重新成为最大单项。下一代优化会再次遇到不同瓶颈，不能无限按当前多普勒占比外推。



## 术语表

| English | 中文 | 本文含义 |
|---|---|---|
| optical tweezer | 光镊 | 强聚焦光形成的单原子阱 |
| Rydberg state | 里德伯态 | 高主量子数的原子激发态 |
| blackbody radiation (BBR) | 黑体辐射 | 环境热辐射，能诱导邻近里德伯态跃迁 |
| contaminant state | 污染态 | 非目标里德伯态，可能带来时空关联误差 |
| clock state | 钟态 | 此处为铯基态两个 mF=0 超精细态 |
| Rabi frequency | 拉比频率 | 本文 Ω 常为角频率，Ω/2π 才以 Hz 表示 |
| raw fidelity | 未经后选择的保真度 | 与丢弃原子损失事件后得到的条件保真度区分 |
| average Clifford fidelity | 平均 Clifford 门保真度 | RB 对编译后 Clifford 操作的估计 |
| echo randomized benchmarking | 回波随机基准测试 | 本文 CZ 主要测量协议 |
| symmetric stabilizer benchmarking | 对称稳定子基准测试 | 减小单量子位误差影响的检验方法 |
| Raman sideband cooling (RSC) | 拉曼边带冷却 | 逐步降低振动量子数 |
| finite interaction | 有限相互作用 | 阻塞强度有限及多能级、运动相关误差 |
| light shift / ac Stark shift | 光移／交流 Stark 位移 | 光场导致能级偏移 |
| shelving | 布居暂存 | 将已准备的布居转入不受下一脉冲作用的能级 |
| virtual Z rotation | 虚拟 Z 旋转 | 通过更新后续脉冲相位实现 |
| time-optimal gate | 时间最优门 | 沿用给定模型与控制约束下的协议称呼 |

## 阅读提示与深入分析

# 详细分析与相关工作

以下是阅读解读，区别于作者原文翻译。出处采用 PDF 页码；S/C 编号见全文阅读版。

## 1. 论文真正解决了什么

这篇论文的价值是把低温环境中的长里德伯寿命转化为可用的通用量子逻辑构件。前序工作已经显示低温可以延长寿命，但高保真门还需要解决低温窗口带来的偏振问题、局域电场、磁场切换、单光子紫外激发和 P 态各向异性。本文把这些条件整合起来，在 7 对原子布局上得到单量子位平均 Clifford 保真度 99.970(2)% 和 raw CZ 保真度 99.76(8)%。（p.1–6，图 1–4）

论文的逻辑不是“实测保真度已经最高”，而是“寿命这一基本误差源被压低，改善运动冷却即可继续提升”。其室温参照 [21] 的 raw 保真度约 99.85%，高于本文中心值。本文的优势是另一条误差工程路线及其潜力。首次性措辞按作者主张理解；这里只核验了关键相关文献，没有做穷尽式优先权检索。

## 2. 物理机制：三个彼此不同的温度

4 K 指内辐射屏蔽层温度；约 10 K 是前序工作报告的有效 BBR 温度；6 μK 是原子沿激发光方向的平动温度。前两者决定原子周围的热光子环境，最后一个决定原子速度和空间分布。低温恒温器不能取代激光冷却。

作为背景解释，热光子平均占据数为 n̄(ω,T)=1/[exp(ℏω/kBT)−1]。降低辐射温度使相邻里德伯态跃迁频率处的热光子减少，从而压低受激跃迁率。总衰变仍含自发辐射，因此“BBR 跃迁率下降一个数量级”与“总寿命提高约三倍”可以同时成立。（p.1、6；前序工作 [39]）

BBR 还有第二条危害链：目标里德伯态→邻近污染态→长程偶极相互作用→影响其他原子和后续门。降低这类事件可能对并行计算和纠错特别重要。但本文没有直接测量污染误差的时空分布，也未给出低温前后逻辑错误率的对照，不能把潜在系统收益当作已验证结论。（p.1、6）

## 3. 为什么用单光子激发与 P 态

常规碱金属里德伯激发常使用两束光经中间激发态到达 S 态。远失谐可以降低中间态散射，但需要在功率、有效拉比频率和光移之间权衡。本文用 319 nm 光直接从 6S 基态到 55P 态，去掉了这个中间态误差源。实测光移系数为 0.025(3) MHz⁻¹，在 4.3 MHz 工作点约有 0.462 MHz 光移；它较小且可校准，并非完全不存在。（p.4，图 3）

代价之一是短波长的多普勒敏感性。自由运动近似下，失谐 δD=k·v，且 k=2π/λ。若速度服从一维高斯分布，σv²=kBT/m，Ramsey 相干包络约为 exp[−k²σv²t²/2]，故 1/e 时间 T₂*=√2/(kσv)。以铯质量、319 nm 和 6 μK 代入，得到约 3.7 μs，与论文温度反推一致。这只是该退相干模型的自洽检查，不能作为独立验证温度的证据。（p.4）

代价之二是 P 态的大电极化率及各向异性。本文目标态静态极化率约为对照 55S 态的 22 倍，需要 ITO 镀膜减少充电，并通过内置电极将残余场降至 7 mV/cm 以下。（p.4–5）

## 4. 几何布局怎样同时获得强门和小串扰

量子化轴沿 z；同一原子对的连线垂直 z，因此 θ=90°，在 3.2 μm 间距得到 V/h≈−45.9 MHz。若改为平行，只有约 −4.4 MHz。原子对之间沿 z 分隔 12 μm，相邻对相互作用估计约 −1.6 kHz。各向异性配合距离实现强对内耦合与弱对间耦合。（p.4–5，图 1、4）

在统一频率单位下，阻塞强度与驱动的比值约为 45.9/4.3≈10.7。有限阻塞不可忽略；真实双原子态还具有多个势能支及不同光学耦合，必须使用 ARC 对角化模型，不能只用单个 C₆/R⁶ 参数描述所有行为。密集阵列或原子移动时，距离和角度的变化都需要重新处理。

## 5. CZ 门究竟怎样形成

作为教学近似，可写 H/ℏ=Σj{[Ω(t)e^{iφ(t)}/2]|rj⟩⟨1j|+h.c.−Δj(t)|rj⟩⟨rj|}+(V/ℏ)|rr⟩⟨rr|。这里仅用于理解，实际模型还包括 |r′⟩ 与完整双原子本征态。

|00⟩ 基本不被激发；|01⟩、|10⟩ 与单原子激发相连；|11⟩ 通过对称单激发态耦合并受到双激发能移影响。调节相位波形使各条路径最终返回计算空间，同时获得非局域相位。若相位满足 φ11−φ10−φ01+φ00=π（模 2π），补偿局域相位后便与 CZ=diag(1,1,1,−1) 等价。（p.5、7）

本文固定 Tukey 振幅包络，上升、下降各 31.4 ns，在 316 ns 总时长下优化相位。模型计入失谐 25.8 MHz、耦合 Ω/√3 的邻近 |r′⟩，以及热运动引起的相互作用变化。对热位置分布平均最优的候选脉冲是在设计间距 3.4 μm 生成的，实际间距仍是 3.2 μm。这个差异是鲁棒优化选择，而非数据矛盾。（p.7）

## 6. 保真度证据应该怎样读

| 指标 | 数值 | 含义与边界 |
|---|---|---|
| 态制备 | 约 99.2% | 经约 0.8% 读出损失修正，不是门保真度 |
| 单量子位 RB | 99.970(2)% | 平均 Clifford 门，不直接等于单个基础旋转 |
| Echo RB 的 CZ | 99.76(8)% | 本文主要 raw 纠缠门结果 |
| SSB 的 CZ | 99.78(10)% | 另一协议得到一致结果；与前者可能共享系统误差 |
| 当前模型 | 99.804% | 表 I 总误差 1.96×10⁻³ 的换算 |
| RSC 模型预测 | 99.929% | 冷却并重新优化脉冲后的预测 |
| 组合改进模型预测 | 99.9694% | 冷却、三倍光强、腔滤波与脉冲再优化 |

制备/测量误差通常进入 RB 的振幅与基线等参数，固定其他操作数有助于隔离 CZ 引入的衰减。这样可以解释制备约 99.2% 而门可达 99.97%；但它并不意味着 SPAM、泄漏、非马尔可夫噪声或相干误差在所有情形下都能自动消失。本文给出了两种基准协议一致性，没有给出完整量子过程层析。最稳妥的结论是：这些实验序列支持在其协议假设下的高保真估计。（p.3、5）

## 7. 误差预算核算与下一步优先级

表 I 的单位均为 10⁻⁴；“有限相互作用”包含多能级耦合与位置涨落相关影响。

| 误差来源 | 当前 | RSC | RSC＋三倍光强＋腔滤波 |
|---|---:|---:|---:|
| 多普勒频移 | 12.6 | 2.26 | 0.76 |
| 有限相互作用 | 2.3 | 0.10 | 0.16 |
| 里德伯衰变 | 2.7 | 2.68 | 1.59 |
| 激光频率噪声 | 1.9 | 1.96 | 0.45 |
| 激光强度噪声 | 0.1 | 0.10 | 0.10 |
| 总计 | 19.6 | 7.10 | 3.06 |

当前模型中多普勒误差占 64.3%，里德伯衰变占 13.8%，有限相互作用占 11.7%，频率噪声占 9.7%。因此先改善运动冷却合理。只降低多普勒误差仍不会使总误差无限趋近零；改善后衰变再次成为最大单项。

表 I 最后一列不是所有误差都下降：相对 RSC 列，有限相互作用项从 0.10 上升到 0.16，因为提高驱动也改变阻塞比和优化权衡。这恰好说明需联合优化，不能按每个噪声源独立单调改善来理解图 5。（p.8）

实测误差 0.0024±0.0008，与模型 0.00196 相差 0.00044，约为报告实验误差条的 0.55 倍。这里仅作相容性量级检查；由于模型本身没有完整不确定度预算，不作正式显著性检验。

## 8. 相关与类似工作：按问题组织

以下链接已于 2026-11-02 核验。只比较直接相关内容；不同基准协议、原子种类、损失处理和电路条件不能直接合成排行榜。

| 工作 | 具体联系 | 本文推进之处／阅读时关注 |
|---|---|---|
| Jin 等，2026，[Extended Rydberg Lifetimes in a Cryogenic Atom Array](https://arxiv.org/abs/2602.05959)，本文 [39] | 同一团队的直接装置前序：55P₃/₂ 寿命 406(36) μs，约为室温的 3.3(3) 倍 | 从寿命与单原子激发，推进到基态单量子位门及 CZ；这是最优先的配套阅读 |
| Jandura 与 Pupillo，2022，[Time-Optimal Two- and Three-Qubit Gates for Rydberg Atoms](https://arxiv.org/abs/2202.00903)，[61] | 提供全局相位控制的时间最优 CZ 理论路线 | 本文将其适配有限 P 态相互作用、旁态耦合、热分布和实际包络 |
| Evered 等，2023，[High-fidelity parallel entangling gates on a neutral-atom quantum computer](https://www.nature.com/articles/s41586-023-06481-y)，[2] | 高保真并行里德伯门、脉冲设计及本文采用的 echo RB 参照 | 对比常规激发路线与本文单光子路线，重点看中间态散射和光移的代价 |
| Tsai 等，2025，[Benchmarking and Fidelity Response Theory of High-Fidelity Rydberg Entangling Gates](https://journals.aps.org/prxquantum/abstract/10.1103/PRXQuantum.6.010331)，[14] | 本文 SSB 和噪声线性响应误差评估的方法来源 | 看“怎样测”与“怎样由噪声谱预测误差”，而不只看最终保真度数字 |
| Evered 等，2026，[High-fidelity entangling gates and nonlocal circuits with neutral atoms](https://arxiv.org/abs/2604.25987)，[21] | 高拉比频率、平滑振幅门的室温路线：raw 99.854(4)%，损失后选择 99.941(3)% | 本文 raw 99.76(8)% 应对比其 raw 值；99.97% 是本文未来模型值，不应放入实测排名 |
| Jau 等，2016，[Entangling atomic spins with a Rydberg-dressed spin-flip blockade](https://www.nature.com/articles/nphys3487)，[40] | 铯原子、里德伯缀饰、利用自旋翻转阻塞制备纠缠，是 P 态相关早期脉络 | 缀饰的有效相互作用及 Bell 态指标不同于本文共振 CZ 的平均门指标 |
| Kaufman 等，2012，[Cooling a Single Atom in an Optical Tweezer to Its Quantum Ground State](https://doi.org/10.1103/PhysRevX.2.041014)，[64] | 光镊中三维运动基态冷却，为 RSC 提供技术先例 | 支撑改进方向的可行性；不保证同样性能可直接复制到本低温铯装置 |
| Jandura、Thompson 与 Pupillo，2023，[Optimizing Rydberg Gates for Logical Qubit Performance](https://arxiv.org/abs/2210.06879)，[68] | 针对强度不均匀、多普勒失谐设计鲁棒门，并关注误差类型与逻辑性能 | 长寿命降低长脉冲的衰变代价，允许重新权衡最快门与更鲁棒的门 |
| Lim 等，2026，[Defect-free arrays at the thousand-atom scale in a 4-K cryogenic environment](https://arxiv.org/abs/2604.07205)，[38] | 约 5000 s 俘获寿命，最多 1024 原子无缺陷阵列 | 说明低温规模化有独立进展，但大规模装载与高保真通用门尚需在同一系统整合 |

建议阅读次序：[39] 寿命前序→本文→[61] 门机制→[14] 基准与误差响应→[21] 室温对照→[68] 逻辑层优化。它们分别回答为何低温、门怎么做、如何证明、如何比较以及最终如何服务纠错。

## 9. 从审稿与复现角度看局限

第一，误差模型虽然与总门误差相符，但主要误差分量并非逐项独立测量。沿光传播方向温度依赖多普勒主导假设，y 方向额外加热来自模拟；需要独立温度表征及灵敏度分析来增强可信度。（p.4、8）

第二，99.93% 与 99.97% 需要同时满足冷却、低噪声和重新优化等条件。RSC 在该低温几何中的光学接入、伸展态到钟态转移是否加热，以及三倍 UV 功率的实际输运损耗，都需要实验验证。（p.6、8）

第三，当前工作不包含低温和室温在完全相同控制条件下的门保真度直接对照，不能将全部实测性能优势单独归因于温度。低温寿命收益有前序工作支持，而单光子、几何布局与脉冲设计也一起改变了误差预算。

第四，关联误差压低、并行密度提高和逻辑开销减少仍需系统级证据，例如时空间隔依赖的串扰测量、连续门序列后的污染态残留、逻辑码循环及损失处理。这里提出的是后续验证建议，不是声称原文已经做过。

第五，阵列为 7 对、典型单镊装载约 55%，无确定性填满演示。80 μm 视场和 0.4 W 制冷量支持的是扩展可行性估算，不等于已完成千原子门阵列。0.4 W/(3 mW×1%)≈1.33 万只计光吸收热负载，未包含全部热源。（p.6–7）

第六，单量子位全局旋转加配对纠缠门构成通用逻辑的基本门种类，但大规模通用处理还需逐点控制、路由、重排、测量与重复使用能力。本文未给出完整处理器功能集的验证。

## 10. 可执行的后续研究问题

最直接的实验是先实现 RSC，再在相同功率下重测两种基准协议，检验误差是否由约 2×10⁻³ 向 7×10⁻⁴ 下降。随后扫描温度和功率，以多普勒项、衰变项和有限阻塞项不同的标度约束模型。再测相邻对门之间的间隔、重复频率与错误关联，检验低温在并行与连续操作中的实际优势。

理论上值得研究温度、位置涨落、多能级耦合与噪声谱的联合鲁棒优化；目标不应只包含平均门不保真度，还可加入泄漏、关联误差和具体纠错码的逻辑错误率。这是根据本文误差结构提出的延伸方向，尚不是本文结论。

## 11. English analytical overview

This work demonstrates the physical ingredients of universal quantum logic in a cryogenic cesium tweezer array. Its central contribution is an integrated implementation combining a cold radiation environment, direct ultraviolet excitation, controlled P-state interactions, and calibrated ground-state operations. The measured raw CZ fidelity is 99.76(8)%; 99.97% is a model projection requiring several improvements, rather than an experimental result.

The error budget supports a shift in priorities: Doppler effects contribute about 64% of the present modeled infidelity, while Rydberg decay contributes about 14%. Improved motional cooling is therefore the immediate opportunity. The longer lifetime may also permit slower, more robust gates, but reduced correlated errors and lower fault-tolerance overhead remain system-level prospects requiring direct tests. The benchmarked single-qubit quantity is an average Clifford fidelity, and the 316-ns entangling pulse should be distinguished from the full experimental operation cycle.


<a id="references"></a>

## 原文参考文献（70 条）


1. D. Bluvstein, H. Levine, G. Semeghini, T. T. Wang, S. Ebadi, M. Kalinowski, A. Keesling, N. Maskara, H. Pichler, M. Greiner, V. Vuletić, and M. D. Lukin, Nature 604 , 451 (2022) .
2. S. J. Evered, D. Bluvstein, M. Kalinowski, S. Ebadi, T. Manovitz, H. Zhou, S. H. Li, A. A. Geim, T. T. Wang, N. Maskara, H. Levine, G. Semeghini, M. Greiner, V. Vuletić, and M. D. Lukin, Nature 622 , 268 (2023) .
3. H. J. Manetsch, G. Nomura, E. Bataille, X. Lv, K. H. Leung, and M. Endres, Nature 647 , 60 (2025) .
4. D. Bluvstein, S. J. Evered, A. A. Geim, S. H. Li, H. Zhou, T. Manovitz, S. Ebadi, M. Cain, M. Kalinowski, D. Hangleiter, J. P. Bonilla Ataides, N. Maskara, I. Cong, X. Gao, P. Sales Rodriguez, T. Karolyshyn, G. Semeghini, M. J. Gullans, M. Greiner, V. Vuletić, and M. D. Lukin, Nature 626 , 58 (2024) .
5. B. W. Reichardt, A. Paetznick, D. Aasen, I. Basov, J. M. Bello-Rivas, P. Bonderson, R. Chao, W. van Dam, M. B. Hastings, R. V. Mishmash, A. Paz, M. P. da Silva, A. Sundaram, K. M. Svore, A. Vaschillo, Z. Wang, M. Zanner, W. B. Cairncross, C.-A. Chen, D. Crow, H. Kim, J. M. Kindem, J. King, M. McDonald, M. A. Norcia, A. Ryou, M. Stone, L. Wadleigh, K. Barnes, P. Battaglino, T. C. Bohdanowicz, G. Booth, A. Brown, M. O. Brown, K. Cassella, R. Coxe, J. M. Epstein, M. Feldkamp, C. Griger, E. Halperin, A. Heinz, F. Hummel, M. Jaffe, A. M. W. Jones, E. Kapit, K. Kotru, J. Lauigan, M. Li, J. Marjanovic, E. Megidish, M. Meredith, R. Morshead, J. A. Muniz, S. Narayanaswami, C. Nishiguchi, T. Paule, K. A. Pawlak, K. L. Pudenz, D. R. Pérez, J. Simon, A. Smull, D. Stack, M. Urbanek, R. J. M. van de Veerdonk, Z. Vendeiro, R. T. Weverka, T. Wilkason, T.-Y. Wu, X. Xie, E. Zalys-Geller, X. Zhang, and B. J. Bloom, arXiv:2411.11822  (2025) .
6. B. Zhang, G. Liu, G. Bornet, S. P. Horvath, P. Peng, S. Ma, S. Huang, S. Puri, and J. D. Thompson, Nat. Phys. 22 , 910 (2026) .
7. R. Rines, B. Hall, M. H. Teo, J. Viszlai, D. C. Cole, D. Mason, C. Barker, M. J. Bedalov, M. Blakely, T. Bothwell, C. Carnahan, F. T. Chong, S. Y. Eubanks, B. Fields, M. Gillette, P. Goiporia, P. Gokhale, G. T. Hickman, M. Iliev, E. B. Jones, R. A. Jones, K. W. Kuper, S. Lee, M. T. Lichtman, K. Loeffler, N. Mackintosh, F. Majdeteimouri, P. T. Mitchell, T. W. Noel, E. Novakoski, V. Omole, D. Owusu-Antwi, A. G. Radnaev, A. Reiter, M. Saffman, B. Thotakura, T. Tomesh, and I. Vinogradov, arXiv:2509.13247  (2025) .
8. P. Sales Rodriguez, J. M. Robinson, P. N. Jepsen, Z. He, C. Duckering, C. Zhao, K.-H. Wu, J. Campo, K. Bagnall, M. Kwon, T. Karolyshyn, P. Weinberg, M. Cain, S. J. Evered, A. A. Geim, M. Kalinowski, S. H. Li, T. Manovitz, J. Amato-Grill, J. I. Basham, L. Bernstein, B. Braverman, A. Bylinskii, A. Choukri, R. J. DeAngelo, F. Fang, C. Fieweger, P. Frederick, D. Haines, M. Hamdan, J. Hammett, N. Hsu, M.-G. Hu, F. Huber, N. Jia, D. Kedar, M. Kornjača, F. Liu, J. Long, J. Lopatin, P. L. S. Lopes, X.-Z. Luo, T. Macrì, O. Marković, L. A. Martínez-Martínez, X. Meng, S. Ostermann, E. Ostroumov, D. Paquette, Z. Qiang, V. Shofman, A. Singh, M. Singh, N. Sinha, H. Thoreen, N. Wan, Y. Wang, D. Waxman-Lenz, T. Wong, J. Wurtz, A. Zhdanov, L. Zheng, M. Greiner, A. Keesling, N. Gemelke, V. Vuletić, T. Kitagawa, S.-T. Wang, D. Bluvstein, M. D. Lukin, A. Lukin, H. Zhou, and S. H. Cantú, Nature 645 , 620 (2025) .
9. J. A. Muniz, D. Crow, H. Kim, J. M. Kindem, W. B. Cairncross, A. Ryou, T. C. Bohdanowicz, C.-A. Chen, Y. Ji, A. M. W. Jones, E. Megidish, C. Nishiguchi, M. Urbanek, L. Wadleigh, T. Wilkason, D. Aasen, K. Barnes, J. M. Bello-Rivas, I. Bloomfield, G. Booth, A. Brown, M. O. Brown, K. Cassella, G. Cowan, J. Epstein, M. Feldkamp, C. Griger, Y. Hassan, A. Heinz, E. Halperin, T. Hofler, F. Hummel, M. Jaffe, E. Kapit, K. Kotru, J. Lauigan, J. Marjanovic, M. Meredith, M. McDonald, R. Morshead, S. Narayanaswami, K. A. Pawlak, K. L. Pudenz, D. R. Pérez, P. Sabharwal, J. Simon, A. Smull, M. Sorensen, D. T. Stack, M. Stone, L. Taneja, R. J. M. van de Veerdonk, Z. Vendeiro, R. T. Weverka, K. White, T.-Y. Wu, X. Xie, E. Zalys-Geller, X. Zhang, J. King, B. J. Bloom, and M. A. Norcia, Phys. Rev. X 15 , 041040 (2025a) .
10. D. Bluvstein, A. A. Geim, S. H. Li, S. J. Evered, J. P. Bonilla Ataides, G. Baranes, A. Gu, T. Manovitz, M. Xu, M. Kalinowski, S. Majidy, C. Kokail, N. Maskara, E. C. Trapp, L. M. Stewart, S. Hollerith, H. Zhou, M. J. Gullans, S. F. Yelin, M. Greiner, V. Vuletić, M. Cain, and M. D. Lukin, Nature 649 , 39 (2026) .
11. Atom Computing and Collaborators, arXiv:2606.04079  (2026) .
12. A. G. Fowler, M. Mariantoni, J. M. Martinis, and A. N. Cleland, Phys. Rev. A 86 , 032324 (2012) .
13. I. Cong, H. Levine, A. Keesling, D. Bluvstein, S.-T. Wang, and M. D. Lukin, Phys. Rev. X 12 , 021049 (2022) .
14. R. B.-S. Tsai, X. Sun, A. L. Shaw, R. Finkelstein, and M. Endres, PRX Quantum 6 , 010331 (2025) .
15. G. Liu, G. Bornet, D. Kurdak, M. Xiao, C. Li, B. Zhang, and J. D. Thompson, arXiv:2606.05060  (2026) .
16. A. Senoo, A. Baumgärtner, J. W. Lis, G. M. Vaidya, Z. Zeng, G. Giudici, H. Pichler, and A. M. Kaufman, Nat. Phys. 22 , 903 (2026) .
17. A. Radnaev, W. Chung, D. Cole, D. Mason, T. Ballance, M. Bedalov, D. Belknap, M. Berman, M. Blakely, I. Bloomfield, P. Buttler, C. Campbell, A. Chopinaud, E. Copenhaver, M. Dawes, S. Eubanks, A. Friss, D. Garcia, J. Gilbert, M. Gillette, P. Goiporia, P. Gokhale, J. Goldwin, D. Goodwin, T. Graham, C. Guttormsson, G. Hickman, L. Hurtley, M. Iliev, E. Jones, R. Jones, K. Kuper, T. Lewis, M. Lichtman, F. Majdeteimouri, J. Mason, J. McMaster, J. Miles, P. Mitchell, J. Murphree, N. Neff-Mallon, T. Oh, V. Omole, C. Parlo Simon, N. Pederson, M. Perlin, A. Reiter, R. Rines, P. Romlow, A. Scott, D. Stiefvater, J. Tanner, A. Tucker, I. Vinogradov, M. Warter, M. Yeo, M. Saffman, and T. Noel, PRX Quantum 6 , 030334 (2025) .
18. J. A. Muniz, M. Stone, D. T. Stack, M. Jaffe, J. M. Kindem, L. Wadleigh, E. Zalys-Geller, X. Zhang, C.-A. Chen, M. A. Norcia, J. Epstein, E. Halperin, F. Hummel, T. Wilkason, M. Li, K. Barnes, P. Battaglino, T. C. Bohdanowicz, G. Booth, A. Brown, M. O. Brown, W. B. Cairncross, K. Cassella, R. Coxe, D. Crow, M. Feldkamp, C. Griger, A. Heinz, A. M. W. Jones, H. Kim, J. King, K. Kotru, J. Lauigan, J. Marjanovic, E. Megidish, M. Meredith, M. McDonald, R. Morshead, S. Narayanaswami, C. Nishiguchi, T. Paule, K. A. Pawlak, K. L. Pudenz, D. R. Pérez, A. Ryou, J. Simon, A. Smull, M. Urbanek, R. J. M. van de Veerdonk, Z. Vendeiro, T.-Y. Wu, X. Xie, and B. J. Bloom, PRX Quantum 6 , 020334 (2025b) .
19. R. Lin, Y. Li, L.-T. Zheng, T.-R. Hu, S.-Y. Chen, H.-M. Wu, Y.-C. Zhang, H.-W. Cheng, Y.-H. Deng, Z. Wu, M.-C. Chen, J. Rui, C.-Y. Lu, and J.-W. Pan, arXiv:2603.01612  (2026) .
20. O. Lib, H. Timme, M. Ammenwerth, F. Gyger, R. Tao, S. Sun, I. Bloch, and J. Zeiher, arXiv:2603.15561  (2026) .
21. S. J. Evered, M. Xu, S. H. Li, A. A. Geim, J. P. Bonilla Ataides, M. Kalinowski, D. Bluvstein, N. Maskara, C. Kokail, M. Greiner, V. Vuletić, and M. D. Lukin, Science 394 , 197 (2026) .
22. M. Saffman, J. Phys. B: At. Mol. Opt. Phys. 49 , 202001 (2016) .
23. I. I. Beterov, I. I. Ryabtsev, D. B. Tretyakov, and V. M. Entin, Phys. Rev. A 79 , 052504 (2009) .
24. E. A. Goldschmidt, T. Boulier, R. C. Brown, S. B. Koller, J. T. Young, A. V. Gorshkov, S. L. Rolston, and J. V. Porto, Phys. Rev. Lett. 116 , 113001 (2016) .
25. L. Festa, N. Lorenz, L.-M. Steinert, Z. Chen, P. Osterholz, R. Eberhard, and C. Gross, Phys. Rev. A 105 , 013109 (2022) .
26. T. F. Gallagher and W. E. Cooke, Phys. Rev. Lett. 42 , 835 (1979) .
27. W. P. Spencer, A. G. Vaidyanathan, D. Kleppner, and T. W. Ducas, Phys. Rev. A 24 , 2513 (1981) .
28. W. P. Spencer, A. G. Vaidyanathan, D. Kleppner, and T. W. Ducas, Phys. Rev. A 25 , 380 (1982) .
29. T. Cantat-Moltrecht, R. Cortiñas, B. Ravon, P. Méhaignerie, S. Haroche, J. M. Raimond, M. Favier, M. Brune, and C. Sayrin, Phys. Rev. Res. 2 , 022032 (2020) .
30. R. G. Hulet, E. S. Hilfer, and D. Kleppner, Phys. Rev. Lett. 55 , 2137 (1985) .
31. T. L. Nguyen, J. M. Raimond, C. Sayrin, R. Cortiñas, T. Cantat-Moltrecht, F. Assemat, I. Dotsenko, S. Gleyzes, S. Haroche, G. Roux, T. Jolicoeur, and M. Brune, Phys. Rev. X 8 , 011032 (2018) .
32. S. R. Cohen and J. D. Thompson, PRX Quantum 2 , 030322 (2021) .
33. H. Wu, R. Richaud, J.-M. Raimond, M. Brune, and S. Gleyzes, Phys. Rev. Lett. 130 , 023202 (2023) .
34. C. Hölzl, A. Götzelmann, E. Pultinevicius, M. Wirth, and F. Meinert, Phys. Rev. X 14 , 021024 (2024) .
35. E. Pultinevicius, A. Götzelmann, F. Thielemann, C. Hölzl, and F. Meinert, Nat. Commun. 17 , 9834 (2026) .
36. K.-N. Schymik, S. Pancaldi, F. Nogrette, D. Barredo, J. Paris, A. Browaeys, and T. Lahaye, Phys. Rev. Appl. 16 , 034013 (2021) .
37. Z. Zhang, T.-W. Hsu, T. Y. Tan, D. H. Slichter, A. M. Kaufman, M. Marinelli, and C. A. Regal, PRX Quantum 6 , 020337 (2025) .
38. D. Lim, H. Mamann, G. Pichard, L. Bourachot, A. Lindberg, C. Hamot, H. Le Bars, F. Fasola, S. Tan, G. Cournez, S. Dutartre, T. Cartry, S. Lemettre, R. Hostein, J. Paris, F. Ferreyrol,
A. Collardey, A. Signoles, T. Lahaye, C. Monmeyran, and B. Ximenez, PRX Quantum 7 , 033032 (2026) .
39. J. Jin, Y. Shi, Y. A. Alaoui, J. Deng, Y. Lu, J. D. Thompson, and W. S. Bakr, PRX Quantum 7 , 033009 (2026) .
40. Y.-Y. Jau, A. M. Hankin, T. Keating, I. H. Deutsch, and G. W. Biedermann, Nat. Phys. 12 , 71 (2016) .
41. J. Zeiher, R. van Bijnen, P. Schauß, S. Hild, J.-y. Choi, T. Pohl, I. Bloch, and C. Gross, Nat. Phys. 12 , 1095 (2016) .
42. J. A. Hines, S. V. Rajagopal, G. L. Moreau, M. D. Wahrman, N. A. Lewis, O. Marković, and M. Schleier-Smith, Phys. Rev. Lett. 131 , 063401 (2023) .
43. G. Avila, V. Giordano, V. Candelier, E. de Clercq, G. Theobald, and P. Cerez, Phys. Rev. A 36 , 3719 (1987) .
44. J. M. McGuirk, G. T. Foster, J. B. Fixler, M. J. Snadden, and M. A. Kasevich, Phys. Rev. A 65 , 033608 (2002) .
45. H. Levine, D. Bluvstein, A. Keesling, T. T. Wang, S. Ebadi, G. Semeghini, A. Omran, M. Greiner, V. Vuletić, and M. D. Lukin, Phys. Rev. A 105 , 032618 (2022) .
46. S. Kuhr, W. Alt, D. Schrader, I. Dotsenko, Y. Miroshnychenko, A. Rauschenbeutel, and D. Meschede, Phys. Rev. A 72 , 023406 (2005) .
47. J. D. Thompson, T. G. Tiecke, A. S. Zibrov, V. Vuletić, and M. D. Lukin, Phys. Rev. Lett. 110 , 133001 (2013) .
48. T. Gullion, D. B. Baker, and M. S. Conradi, J. Magn. Reson. 89 , 479 (1990) .
49. S. Wimperis, J. Magn. Reson., Ser. A 109 , 221 (1994) .
50. L. M. K. Vandersypen and I. L. Chuang, Rev. Mod. Phys. 76 , 1037 (2005) .
51. D. C. McKay, C. J. Wood, S. Sheldon, J. M. Chow, and J. M. Gambetta, Phys. Rev. A 96 , 022330 (2017) .
52. E. Knill, D. Leibfried, R. Reichle, J. Britton, R. B. Blakestad, J. D. Jost, C. Langer, R. Ozeri, S. Seidelin, and D. J. Wineland, Phys. Rev. A 77 , 012307 (2008) .
53. E. Magesan, J. M. Gambetta, and J. Emerson, Phys. Rev. Lett. 106 , 180504 (2011) .
54. N. Šibalić, J. D. Pritchard, C. S. Adams, and K. J. Weatherill, Comput. Phys. Commun. 220 , 319 (2017) .
55. A. Gaëtan, Y. Miroshnychenko, T. Wilk, A. Chotia, M. Viteau, D. Comparat, P. Pillet, A. Browaeys, and P. Grangier, Nat. Phys. 5 , 115 (2009) .
56. E. Urban, T. A. Johnson, T. Henage, L. Isenhower, D. D. Yavuz, T. G. Walker, and M. Saffman, Nat. Phys. 5 , 110 (2009) .
57. L. Isenhower, E. Urban, X. L. Zhang, A. T. Gill, T. Henage, T. A. Johnson, T. G. Walker, and M. Saffman, Phys. Rev. Lett. 104 , 010503 (2010) .
58. T. Wilk, A. Gaëtan, C. Evellin, J. Wolters, Y. Miroshnychenko, P. Grangier, and A. Browaeys, Phys. Rev. Lett. 104 , 010502 (2010) .
59. M. J. Martin, Y.-Y. Jau, J. Lee, A. Mitra, I. H. Deutsch, and G. W. Biedermann, arXiv:2111.14677  (2021) .
60. V. Borish, O. Marković, J. Hines, S. Rajagopal, and M. Schleier-Smith, Phys. Rev. Lett. 124 , 063601 (2020) .
61. S. Jandura and G. Pupillo, Quantum 6 , 712 (2022) .
62. L. R. Liu, J. D. Hood, Y. Yu, J. T. Zhang, K. Wang, Y.-W. Lin, T. Rosenband, and K.-K. Ni, Phys. Rev. X 9 , 021039 (2019) .
63. S. Spence, R. V. Brooks, D. K. Ruttley, A. Guttridge, and S. L. Cornish, New J. Phys. 24 , 103022 (2022) .
64. A. M. Kaufman, B. J. Lester, and C. A. Regal, Phys. Rev. X 2 , 041014 (2012) .
65. A. L. Shaw, Learning, verifying, and erasing errors on a chaotic and highly entangled programmable quantum simulator , Ph.D. thesis , California Institute of Technology, Pasadena, California (2024).
66. Z. Jia, Y. Yu, X. Hu, L. Li, J. Zheng, C. Monroe, and J. P. Covey, arXiv:2608.26446  (2026) .
67. E. Bataille, G. Nomura, and M. Endres, arXiv:2608.27426  (2026) .
68. S. Jandura, J. D. Thompson, and G. Pupillo, PRX Quantum 4 , 020336 (2023) .
69. Y. Machu, G. Creutzer, C. Sayrin, and M. Brune, arXiv:2512.15967  (2025) .
70. S. Sheldon, L. S. Bishop, E. Magesan, S. Filipp, J. M. Chow, and J. M. Gambetta, Phys. Rev. A 93 , 012301 (2016) .