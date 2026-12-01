---
title: "Generation and manipulation of Schrödinger cat states in Rydberg atom arrays"
title_zh: "里德堡原子阵列中薛定谔猫态的产生与操控"
authors: "A. Omran et al."
journal: "Science 365, 570–574 (2019)"
doi: "10.1126/science.aax9743"
source_version: "arXiv:1905.05721v3"
source_pdf_pages: 15
---

# 里德堡原子阵列中薛定谔猫态的产生与操控

底本为用户提供的 arXiv v3 PDF，含正文与补充材料。p.1–15 指底本 PDF 页码。每个段落内先列英文原文，再列中文译文。正文与补充材料各自编号的公式保留原编号，并用唯一的 E 锚点区分。公式原图链接可用于核对排版。解读为阅读者所加。

[来源映射](source_map.json) · [翻译与校订说明](translation_notes.md)

## 页码与章节索引

- [p.1](#S004)　摘要、引言与哈密顿量
- [p.2](#S019b)　能谱工程与 GHZ 制备
- [p.3](#S046d)　布居、相干与纠缠认证
- [p.4](#S074c)　纠缠分配、最优控制与测量局限
- [p.5](#S110)　退相干、讨论与致谢
- [p.6](#R002)　正文参考文献续
- [p.7](#H002)　补充材料、实验装置与最优控制
- [p.8](#S147b)　RedCRAB、扫描比较
- [p.9](#S164b)　扫描比较续、最优控制动力学、探测标定
- [p.10](#S183d)　探测标定续、误判反演
- [p.11](#H008)　相干度下界证明
- [p.12](#S243b)　证明续、二聚体与宇称读出
- [p.13](#H010)　交错场标定、全尺寸保真度和误差
- [p.14](#S327)　误差续、基态编码和补充参考文献
- [p.15](#R004)　补充参考文献续

## 正文 / Main text

<a id="S001"></a>

**Source:** p.1 S001

**Original:** Generation and manipulation of Schrödinger cat states in Rydberg atom arrays

**中文:** 里德堡原子阵列中薛定谔猫态的产生与操控

<a id="S002"></a>

**Source:** p.1 S002

**Original:** A. Omran,1, ∗H. Levine,1, ∗A. Keesling,1 G. Semeghini,1 T. T. Wang,1, 2 S. Ebadi,1 H. Bernien,3 A. S. Zibrov,1 H. Pichler,1, 4 S. Choi,5 J. Cui,6 M. Rossignolo,7 P. Rembold,6 S. Montangero,8 T. Calarco,6, 9 M. Endres,10 M. Greiner,1 V. Vuletić,11 and M. D. Lukin1, †

**中文:** 作者：A. Omran、H. Levine（共同第一作者）、A. Keesling、G. Semeghini、T. T. Wang、S. Ebadi、H. Bernien、A. S. Zibrov、H. Pichler、S. Choi、J. Cui、M. Rossignolo、P. Rembold、S. Montangero、T. Calarco、M. Endres、M. Greiner、V. Vuletić 和 M. D. Lukin。姓名及上标单位对应关系见左栏原文。

<a id="S003"></a>

**Source:** p.1 S003

**Original:** 1Department of Physics, Harvard University, Cambridge, MA 02138, USA 2Department of Physics, Gordon College, Wenham, MA 01984, USA 3Institute for Molecular Engineering, University of Chicago, Chicago, IL 60637, USA 4ITAMP, Harvard-Smithsonian Center for Astrophysics, Cambridge, MA 02138, USA 5Department of Physics, University of California Berkeley, Berkeley, CA 94720, USA 6Forschungszentrum Jülich, Institute of Quantum Control (PGI-8), D-52425 Jülich, Germany 7Institute for Quantum Optics and IQST Center, Universität Ulm, D-89081 Ulm, Germany 8Dipartimento di Fisica e Astronomia ”G. Galilei”, Universit`a degli Studi di Padova & INFN, I-35131 Italy 9Institute for Theoretical Physics, University of Cologne, D-50937 Cologne, Germany 10Division of Physics, Mathematics and Astronomy, California Institute of Technology, Pasadena, CA 91125, USA 11Department of Physics and Research Laboratory of Electronics, Massachusetts Institute of Technology, Cambridge, MA 02139, USA

**中文:** 作者单位：1 美国哈佛大学物理系；2 美国戈登学院物理系；3 美国芝加哥大学分子工程研究所；4 哈佛—史密松天体物理中心理论原子、分子与光物理研究所（ITAMP）；5 美国加州大学伯克利分校物理系；6 德国于利希研究中心量子控制研究所（PGI-8）；7 德国乌尔姆大学量子光学研究所及综合量子科学与技术中心（IQST）；8 意大利帕多瓦大学“G. Galilei”物理与天文学系及国家核物理研究所（INFN）；9 德国科隆大学理论物理研究所；10 美国加州理工学院物理、数学与天文学部；11 美国麻省理工学院物理系及电子学研究实验室。完整邮址见原文。

<a id="S004"></a>

**Source:** p.1 S004

**Original:** Quantum entanglement involving coherent superpositions of macroscopically distinct states is among the most striking features of quantum theory, but its realization is challenging because such states are extremely fragile. Using a programmable quantum simulator based on neutral atom arrays with interactions mediated by Rydberg states, we demonstrate the creation of “Schrödinger cat” states of the Greenberger-Horne-Zeilinger (GHZ) type with up to 20 qubits. Our approach is based on engineering the energy spectrum and using optimal control of the many-body system. We further demonstrate entanglement manipulation by using GHZ states to distribute entanglement to distant sites in the array, establishing important ingredients for quantum information processing and quantum metrology.

**中文:** 涉及宏观上可区分状态之相干叠加的量子纠缠，是量子理论最引人注目的特征之一；然而，由于这类状态极为脆弱，实现它们具有挑战性。我们利用一种可编程量子模拟器，其中中性原子阵列通过里德堡态介导相互作用，展示了包含多达20个量子比特的 Greenberger–Horne–Zeilinger（GHZ）型“薛定谔猫”态的产生。我们的方法基于多体系统的能谱工程和最优控制。我们还利用 GHZ 态将纠缠分配到阵列中相距较远的格点，展示了纠缠操控，为量子信息处理与量子计量建立了重要基础。

<a id="S005a"></a>

**Source:** p.1 S005a

**Original:** Greenberger-Horne-Zeilinger (GHZ) states constitute an important class of entangled many-body states [1]. Such states provide an important resource for applications ranging from quantum metrology [2] to quantum error correction [3]. However, these are among the most fragile many-body states because a single error on any one of the N qubits collapses the superposition, resulting in a statistical mixture. Remarkably, despite their highly entangled nature, GHZ states can be characterized by just two diagonal and two off-diagonal terms in the N-particle density matrix. In contrast to quantifying the degree of entanglement in general many-body states, which is extremely challenging [4–6], the GHZ state fidelity (F > 0.5) constitutes an accessible witness for Npartite entanglement [7]. For these reasons, GHZ state creation can serve as an important benchmark for characterizing the quality of any given quantum hardware. Such states have been previously generated and characterized by using systems of nuclear spins [8, 9], individually controlled optical photons [10–12], trapped ions [7, 13–15], and superconducting quantum circuits [16, 17]. Largescale superposition states have also been generated in systems of microwave photons [18] and atomic ensembles without individual particle addressing [2].

**中文:** Greenberger–Horne–Zeilinger（GHZ）态是一类重要的多体纠缠态[1]。它们为从量子计量[2]到量子纠错[3]的应用提供重要资源。然而，它们也是最脆弱的多体态之一：N个量子比特中任意一个上的单次错误，都可能使叠加坍缩为统计混合。值得注意的是，尽管 GHZ 态具有高度纠缠，其表征只需N粒子密度矩阵中的两个对角项和两个非对角项。一般多体态的纠缠程度极难量化[4–6]，相比之下，GHZ 态保真度 F>0.5 是一种易于测量的N体纠缠见证[7]。因此，GHZ 态制备可以作为评估量子硬件质量的重要基准。此前，研究者已在核自旋[8,9]、可逐个控制的光子[10–12]、囚禁离子[7,13–15]和超导量子电路[16,17]等系统中产生并表征了这类状态；微波光子系统[18]和无法逐粒子寻址的原子系综[2]中也已产生大尺度叠加态。

<a id="S005b"></a>

<a id="S008"></a>

<a id="S019"></a>

**Source:** p.1 S005b

**Original:** Here, we demonstrate the preparation of N-particle GHZ states 

<a id="E001"></a>

$$
|\mathrm{GHZ}_N\rangle=\frac{1}{\sqrt2}\left(|0101\cdots\rangle+|1010\cdots\rangle\right) \tag{1}
$$

 in a one dimensional array of individually trapped neutral $^{87}\mathrm{Rb}$ atoms, in which the qubits are encoded in an atomic ground state |0⟩ and a Rydberg state |1⟩(phase convention is provided in [27]). Our entangling operation relies on the strong van-der-Waals interaction between atoms in states |1⟩ and on engineering the energy spectrum of the quantum many-body system to allow for a robust quantum evolution from an initial product state to a GHZ state. For both generating and characterizing GHZ states ([Fig. 1](#F001)), all the atoms were homogeneously coupled to the Rydberg state |1⟩ by means of a two-photon transition with an effective coupling strength Ω(t) and detuning ∆(t) [19, 20]. In addition, we used addressing beams to introduce local energy shifts $\delta_i$ on specific sites i along the array ([Fig. 1A](#F001)). The resulting many-body Hamiltonian is 

<a id="E002"></a>

$$
\frac{H}{\hbar}=\frac{\Omega(t)}2\sum_{i=1}^{N}\sigma_x^{(i)}-\sum_{i=1}^{N}\Delta_i(t)n_i+\sum_{i<j}\frac{V}{|i-j|^6}n_i n_j \tag{2}
$$

 where $\sigma_x^{(i)}=|0\rangle\langle1|_i+|1\rangle\langle0|_i$ is the qubit flip operator, $\Delta_i(t)=\Delta(t)+\delta_i$ is the local effective detuning set by the Rydberg laser and the local light shift, $n_i=|1\rangle\langle1|_i$ is the number of Rydberg excitations on site i, and V is the interaction strength of two Rydberg atoms on neighboring sites. The separation between adjacent sites was chosen so that the nearest-neighbor interaction $V=2\pi\cdot24\,\mathrm{MHz}\gg\Omega$ results in the Rydberg blockade [21–23], forbidding the simultaneous excitation of adjacent atoms into the state |1⟩.

**中文:** 本文展示N粒子 GHZ 态的制备： 

$$
|\mathrm{GHZ}_N\rangle=\frac{1}{\sqrt2}\left(|0101\cdots\rangle+|1010\cdots\rangle\right) \tag{1}
$$

 系统是一维、逐个俘获的中性⁸⁷Rb原子阵列，其中量子比特编码在原子基态 |0⟩ 和里德堡态 |1⟩ 中（相位约定见[27]）。纠缠操作依赖 |1⟩ 态原子之间强烈的范德瓦耳斯相互作用，并通过设计量子多体系统的能谱，使初始直积态稳健地演化到 GHZ 态。在 GHZ 态的产生与表征过程中（[图1](#F001)），所有原子均通过双光子跃迁均匀耦合至里德堡态 |1⟩，有效耦合强度为 Ω(t)，失谐为 Δ(t)[19,20]。此外，我们用寻址光束在阵列中特定格点 i 上引入局域能移 δᵢ（[图1A](#F001)）。由此得到如下多体哈密顿量。 

$$
\frac{H}{\hbar}=\frac{\Omega(t)}2\sum_{i=1}^{N}\sigma_x^{(i)}-\sum_{i=1}^{N}\Delta_i(t)n_i+\sum_{i<j}\frac{V}{|i-j|^6}n_i n_j \tag{2}
$$

 其中，σₓ⁽ⁱ⁾=|0⟩⟨1|ᵢ+|1⟩⟨0|ᵢ 为量子比特翻转算符；Δᵢ(t)=Δ(t)+δᵢ 是由里德堡激光及局域光移共同确定的局域有效失谐；nᵢ=|1⟩⟨1|ᵢ 表示格点 i 上的里德堡激发数；V 是相邻格点上两个里德堡原子的相互作用强度。我们选择相邻格点的距离，使最近邻相互作用 V=2π·24 MHz 远大于 Ω，从而产生里德堡阻塞[21–23]，禁止相邻原子同时激发至 |1⟩。

**公式校核图**　[式(1)原图](assets/E001.png)（p.1 E001） · [式(2)原图](assets/E002.png)（p.1 E002）

<a id="F001"></a>

<a id="C001"></a>

<a id="S044"></a>

### Fig. 1. 实验方案与纠缠过程

**Placed near:** p.1 S005b  
**Source:** p.2 C001 · F001

![Fig. 1](assets/F001.png)

**Original caption:** FIG. 1. Experimental scheme and entanglement procedure. A, $^{87}\mathrm{Rb}$ atoms initially in a ground state $|0\rangle=|5S_{1/2},F=2,m_F=-2\rangle$ are coupled to a Rydberg state $|1\rangle=|70S_{1/2},m_J=-1/2\rangle$ by a light field with a coupling strength Ω/(2π) ≤5 MHz and a variable detuning ∆. Local addressing beams at 840 nm target the edge atoms, reducing the energy of |0⟩ at those sites by a light shift δe. B, Many-body energy gap spectrum of N = 8 atoms, including energy shifts on the edge atoms. For positive detuning, the states with one ground state atom on the edges are favored over states with a Rydberg atom on both edges. An adiabatic pathway connects the state |GN⟩= |000 · · · ⟩ with the two GHZ components. Gray lines in the spectrum are energies associated with antisymmetric states, which are not coupled to the initial state by Hamiltonian (2). C, Method to control the phase φ of GHZ states. Every other site of the array is illuminated with a local addressing beam at 420 nm, which imposes a negative differential light shift δp on the |0⟩-to-|1⟩ transition. The offset in state |0101 · · · ⟩ relative to |1010 · · · ⟩ leads to an evolving dynamical phase.

**中文图注:** 图1｜实验方案与纠缠过程。A，初始处于基态 |0⟩=|5S₁/₂,F=2,mF=−2⟩ 的⁸⁷Rb原子，经耦合强度 Ω/(2π)≤5 MHz、失谐 Δ 可调的光场耦合至里德堡态 |1⟩=|70S₁/₂,mJ=−1/2⟩。840 nm局域寻址光束照射边缘原子，以光移 δₑ 降低这些格点上 |0⟩ 的能量。B，包含边缘原子能移的N=8多体能隙谱。正失谐时，边缘有一个基态原子的构型优于两端都是里德堡原子的构型。绝热路径将 |Gₙ⟩=|000…⟩ 与两个 GHZ 分量相连。灰线代表反对称态的能量；哈密顿量(2)不会将初态耦合到这些态。C，GHZ 相位 φ 的控制方法。用420 nm局域寻址光束照射隔一个的格点，在 |0⟩→|1⟩ 跃迁上产生负的差分光移 δₚ。|0101…⟩ 相对于 |1010…⟩ 的能量偏移使动力学相位随时间演化。

<a id="S019b"></a>

<a id="S045"></a>

<a id="S046a"></a>

**Source:** p.1 / p.2 S019b

**Original:** To prepare GHZ states, we uesd arrays with an even number $N$ of atoms. For large negative detuning ∆ of the Rydberg laser, the many-body ground state of the Hamiltonian (2) is $|G_N\rangle=|0000\cdots\rangle$. For large uniform positive detuning $\Delta_i=\Delta$, the ground-state manifold consists of N/2 + 1 nearly degenerate classical configurations with N/2 Rydberg excitations. These include in particular the two target antiferromagnetic configurations $|A_N\rangle$= |0101 · · · 01⟩ and $|\overline A_N\rangle$ = |1010 · · · 10⟩[24], as well as other states with nearly identical energy (up to a weak second-nearest neighbor interaction), with both edges excited, such as |10010 · · · 01⟩. To isolate a coherent superposition of states $|A_N\rangle$ and $|\overline A_N\rangle$ , we introduced local light shifts δe using off-resonant laser beams at 840 nm, generated with an acousto-optic deflector (AOD), which energetically penalize the excitation of edge atoms ([Fig. 1A](#F001)), and effectively eliminate the contribution of undesired components. In this case, the ground state for positive detuning is given by the GHZ state (1) and there exists in principle an adiabatic pathway that transforms the state |GN⟩ into |GHZN⟩ by adiabatically increasing ∆(t) from negative to positive values ([Fig. 1B](#F001)).

**中文:** 为了制备 GHZ 态，我们采用原子数 N 为偶数的阵列。 对于较大的负失谐 Δ，哈密顿量(2)的多体基态是 |Gₙ⟩=|0000…⟩。对于较大的均匀正失谐 Δᵢ=Δ，基态流形包含 N/2+1 个近简并经典构型，每个构型均有 N/2 个里德堡激发。它们包括两个目标反铁磁构型 |Aₙ⟩=|0101…01⟩ 与 |Āₙ⟩=|1010…10⟩[24]，还包括能量几乎相同（差别仅来自较弱次近邻相互作用）、两个边缘都被激发的其他状态， 例如 |10010…01⟩。为了分离出 |Aₙ⟩ 与 |Āₙ⟩ 的相干叠加，我们使用声光偏转器（AOD）产生的840 nm失谐激光束引入局域光移 δₑ，在能量上惩罚边缘原子的激发（[图1A](#F001)），有效消除不需要的分量。此时，正失谐下的基态由式(1)的 GHZ 态给出；原则上存在一条绝热路径，通过将 Δ(t) 从负值缓慢增加到正值，把 |Gₙ⟩ 转变为 |GHZₙ⟩（[图1B](#F001)）。

**解读**

令 $N=2m$。最近邻阻塞下，放置 $m$ 个互不相邻的激发至少需要 $m-1$ 个内部空位。链上共有 $m$ 个空位，剩下的一个可放在两个端点或 $m-1$ 个内部间隔，共 $m+1$ 种构型。两个端点方案给出目标交错态，内部方案使两个边缘同时激发。由正文式(2)，边缘光移项为 $-\hbar\delta_e(n_1+n_N)$。取 $\delta_e<0$ 时，内部方案比目标方案多付出 $\hbar|\delta_e|$ 的边缘能量。该计数采用偶数、开放边界和强最近邻阻塞。若末端关闭驱动，两个目标经典构型仍可简并。图 1 的制备路径还利用初态与理想驱动的反射对称性，使演化保持在可达的对称扇区。

<a id="S046b"></a>

**Source:** p.2 S046b

**Original:** In practice, the time necessary to adiabatically prepare such a GHZ state grows with system size and becomes prohibitively long for large N, owing to small energy gaps in the many-body spectrum. To address this limitation, we used optimal control methods to find laser pulses that maximize the GHZ state preparation fidelity while minimizing the amount of time necessary. Our specific implementation, the remote dressed chopped-random basis algorithm (RedCRAB) [25, 26], yields optimal shapes of the laser intensity and detuning for the given experimental conditions [27]. For N ≤8 atoms, we performed this optimization using $\delta_e/(2\pi)\approx-4.5\,\mathrm{MHz}$ light shifts on the edge atoms. For larger systems of N > 8, the preparation was found to be more robust by increasing the edge light shifts to $\delta_e/(2\pi)\approx-6\,\mathrm{MHz}$ and adding $\delta_{4,N-3}/(2\pi)\approx-1.5\,\mathrm{MHz}$ light shifts on the third site from both edges.

**中文:** 实际中，由于多体能谱中的能隙很小，绝热制备 GHZ 态所需时间随系统尺寸增加，对大N会长到难以实施。为解决这一限制，我们使用最优控制，寻找在尽量短时间内最大化 GHZ 制备保真度的激光脉冲。所用远程修饰截断随机基算法（RedCRAB）[25,26]，针对给定实验条件产生最优的激光强度与失谐波形[27]。N≤8时，边缘光移 δₑ/(2π)≈−4.5 MHz；N>8时，增大至约−6 MHz，并在原文所称“距两端第三个格点”增加 δ₄,ₙ₋₃/(2π)≈−1.5 MHz 光移，可使制备更稳健。

<a id="S046c"></a>

**Source:** p.2 S046c

**Original:** Our experiments are based on the optical tweezer platform and experimental procedure described previously [20]. After the initialization of a defect-free N-atom array, the traps were switched off while the atoms were illuminated with the Rydberg and local light shift beams. The internal state of the atoms is subsequently measured by imaging state |0⟩ atoms recaptured in the traps, while Rydberg atoms are repelled by the trapping light [28]. The results of such experiments for a 20-atom array are demonstrated in [Fig. 2](#F002). After applying the optimized pulse shown in [Fig. 2B](#F002), we measured the probability of observing different patterns $p_n=\langle n|\rho|n\rangle$ in the computational basis, where ρ is the density operator of the prepared state. The measured probability to observe each one of the $2^{20}$ possible patterns in a 20-atom array is shown in [Fig. 2A](#F002). The states $|A_{20}\rangle$ and $|\overline A_{20}\rangle$ clearly stand out ([Fig. 2A](#F002), blue bars) with a combined probability of 0.585(14) and almost equal probability of observing each one.

**中文:** 实验基于此前报道的光镊平台与流程[20]。初始化无缺陷N原子阵列后，关闭光阱，同时施加里德堡激光与局域光移光束。随后通过成像检测重新被光阱俘获的 |0⟩ 原子；里德堡原子则被俘获光排斥[28]。[图2](#F002)给出20原子阵列的结果。施加[图2B](#F002)的优化脉冲后，在计算基测量各种构型的概率 pₙ=⟨n|ρ|n⟩，ρ 为制备态的密度算符。[图2A](#F002)显示了20原子阵列全部2²⁰种可能构型的测量概率。|A₂₀⟩ 与 |Ā₂₀⟩ 明显突出（蓝柱），总概率为0.585(14)，且两者出现概率几乎相等。

<a id="F002"></a>

<a id="C002"></a>

<a id="S068"></a>

### Fig. 2. 20 原子 GHZ 态表征

**Placed near:** p.2 S046c  
**Source:** p.3 C002 · F002

![Fig. 2](assets/F002.png)

**Original caption:** FIG. 2. Characterization of a 20-atom GHZ state. A, Probability of observing different patterns, showing a large population of the two target patterns out of $2^{20}=1{,}048{,}576$ possible states. Shown here are the raw measured values (blue bars) and the populations inferred by using maximum likelihood estimation (orange bars) for the two target states. (Insets) fluorescence images of the two target patterns, where red circles mark empty sites corresponding to atoms in state |1⟩. B, Optimal control pulse used for state preparation. C, Parity oscillations produced by acquiring a relative phase between the GHZ components. We apply a staggered field with a shift of δp/(2π) = ±3.8 MHz on all sites, followed by an operation Ux so that subsequent parity measurements are sensitive to φ [27]. From the population measurement and the oscillation amplitude, we infer a lower bound on the 20-atom GHZ fidelity of F ≥0.542(18). Error bars denote 68% confidence intervals.

**中文图注:** 图2｜20原子 GHZ 态的表征。A，各种构型的出现概率：在2²⁰=1,048,576种可能状态中，两个目标构型占据较大布居。蓝柱为原始测量值，橙柱为用最大似然估计推断的两个目标态布居。插图为目标构型的荧光图像，红圈标出对应 |1⟩ 原子的空位。B，制备态所用的最优控制脉冲。C，GHZ 两分量积累相对相位产生的宇称振荡。在所有格点上施加 δₚ/(2π)=±3.8 MHz 的交错场，随后施加 Uₓ，使宇称测量对 φ 敏感[27]。根据布居和振荡幅度，推断20原子 GHZ 保真度下界 F≥0.542(18)。误差棒表示68%置信区间。

**解读**

计算基测量只给出密度矩阵对角元。理想 GHZ 与 $\tfrac12(|A_N\rangle\langle A_N|+|\overline A_N\rangle\langle\overline A_N|)$ 有相同的目标构型布居。图 2A 测的是布居，图 2C 的宇称振荡才提供额外的相干信息。

<a id="S046d"></a>

<a id="S049"></a>

<a id="S069"></a>

**Source:** p.2 / p.3 S046d

**Original:** To characterize the experimentally prepared state ρ, we evaluated the GHZ state fidelity 

<a id="E003"></a>

$$
\mathcal F=\langle\mathrm{GHZ}_N|\rho|\mathrm{GHZ}_N\rangle=\frac12\left(p_{A_N}+p_{\overline A_N}+c_N+c_N^*\right) \tag{3}
$$

 where $p_{A_N}$ and $p_{\overline A_N}$ are the populations in the target components and $c_N=\langle\overline A_N|\rho|A_N\rangle$  is the off-diagonal matrix element, which can be measured by using the maximal sensitivity of the GHZ state to a staggered magnetic field. Specifically, evolving the system with the Hamiltonian $H_p=\frac{\hbar\delta_p}{2}\sum_{i=1}^{N}(-1)^i\sigma_z^{(i)}$ , the amplitude cN acquires a phase φ at a rate of $\dot\phi=N\delta_p$. Measuring an observable that oscillates at this frequency provides a lower bound on the coherence |cN| through the oscillation contrast [27, 29]. In our experiments, the staggered field was implemented by applying off-resonant focused beams of equal intensity at 420 nm, generated by another AOD, to every other site of the array ([Fig. 1C](#F001)), resulting in a local energy shift δp [27]. Subsequently, we drove the atoms resonantly, applying a unitary operation Ux in order to change the measurement basis [27], so that a measurement of the parity $\mathcal P=\prod_i\sigma_z^{(i)}$ becomes sensitive to the phase of cN. The measured parity is shown in [Fig. 2C](#F002) as a function of the phase accumulated on each atom, demonstrating the coherence of the created state.

**中文:** 为表征实验制备态ρ，我们计算 GHZ 态保真度，见式(3)。 

$$
\mathcal F=\langle\mathrm{GHZ}_N|\rho|\mathrm{GHZ}_N\rangle=\frac12\left(p_{A_N}+p_{\overline A_N}+c_N+c_N^*\right) \tag{3}
$$

 其中 pA 与 pĀ 为两个目标分量的布居，cₙ=⟨Āₙ|ρ|Aₙ⟩ 是非对角矩阵元。 利用 GHZ 态对交错磁场的最大敏感性可以测量这个矩阵元。具体而言，在哈密顿量 Hₚ=(ℏδₚ/2)Σᵢ(−1)ⁱσz⁽ⁱ⁾ 下演化，相干振幅 cₙ 以 φ̇=Nδₚ 的速率获得相位 φ。测量以该频率振荡的可观测量，其振荡对比度给出相干度 |cₙ| 的下界[27,29]。实验中，用另一个 AOD 生成等强度420 nm失谐聚焦光束，照射阵列中隔一个的格点（[图1C](#F001)），产生局域能移 δₚ[27]，由此实现交错场。随后共振驱动原子，施加幺正操作 Uₓ 来改变测量基[27]，使宇称 P=∏ᵢσz⁽ⁱ⁾ 的测量对 cₙ 的相位敏感。[图2C](#F002)给出测得宇称随每个原子积累相位的变化，展示了所产生状态的相干性。

**公式校核图**　[式(3)原图](assets/E003.png)（p.2 E003）

**解读**

把式(1)左右各代入一次 $\langle\mathrm{GHZ}_N|\rho|\mathrm{GHZ}_N\rangle$，得到两个对角项和互为共轭的两个非对角项。交错场下两个目标构型的交错磁化为 $\pm N$，所以能量差大小为 $N\hbar|\delta_p|$，对应宇称信号的最高角频率 $N|\delta_p|$。对齐目标相位时，可以把宇称振幅给出的相干度下界用于保真度估计。相位偏离时，式(3)需要的是 $\operatorname{Re}(c_N)$。

<a id="S071"></a>

<a id="S074a"></a>

**Source:** p.3 S071

**Original:** To extract the entanglement fidelity for large atomic states, we carefully characterized our detection process used to identify atoms in |0⟩ and |1⟩ because it has a small but finite error. We have independently determined the probability to misidentify the state of a particle to be p(1|0) = 0.0063(1), and p(0|1) = 0.0227(42) [27]. Subsequently, we use a maximum-likelihood estimation procedure to infer the properties of created states on the basis of the raw measurement results. Using this procedure, we infer a probability of preparing states $|A_{20}\rangle$ and $|\overline A_{20}\rangle$ to be 0.782(32) ([Fig. 2A](#F002), orange bars) and an amplitude of oscillation of 0.301(18) ([Fig. 2C](#F002), orange points). From these measurements, we extracted a lower bound for the 20-atom GHZ state fidelity of F ≥0.542(18).

**中文:** 为提取大原子体系的纠缠保真度，我们仔细标定了区分 |0⟩ 和 |1⟩ 的探测过程，因为它存在虽小但非零的误差。独立确定的粒子态误判概率为 p(1|0)=0.0063(1)，p(0|1)=0.0227(42)[27]。随后根据原始测量，用最大似然估计推断所制备状态的性质。得到 |A₂₀⟩ 与 |Ā₂₀⟩ 的总制备概率0.782(32)（[图2A](#F002)橙柱），振荡幅度0.301(18)（[图2C](#F002)橙点）。根据这些测量， 提取20原子 GHZ 态保真度下界 F≥0.542(18)。

**解读**

用误判模型修正后，目标总布居为 $0.782(32)$，最高频振幅为 $0.301(18)$。两者相加除以二得到 $0.5415$，即所报 $0.542(18)$。同样用原始数据计算得到 $(0.585+0.211)/2=0.398$。修正使用独立标定的读出误判率。相互作用导致的分析旋转对比度损失仍保留在下界中。误差区间及五个规模的数值见 [表 S1](#T001)。

<a id="S074b"></a>

**Source:** p.3 S074b

**Original:** This protocol was applied for multiple system sizes of 4 ≤N ≤20, using 1.1 μs control pulses optimized for each N individually. Consistent with expected GHZ dynamics ([Fig. 1C](#F001)) [13], the frequency of the measured parity oscillations grows linearly with N ([Fig. 3A](#F003)). Extracting the GHZ fidelity from these measurements shows that we surpass the threshold of F = 0.5 for all system sizes studied ([Fig. 3B](#F003) and [table S1](#T001)). We further characterized the lifetime of the created GHZ state by measuring the parity signal after a variable delay ([Fig. 3C](#F003)). These observations are most consistent with Gaussian decay, while characteristic lifetimes are reduced relatively slowly for increasing system sizes, indicating the presence of a non-Markovian environment [3, 14].

**中文:** 我们将协议用于4≤N≤20的多个系统尺寸，对每个N分别优化1.1 μs的控制脉冲。与预期 GHZ 动力学一致（[图1C](#F001)）[13]，测得的宇称振荡频率随N线性增加（[图3A](#F003)）。提取的 GHZ 保真度对所有研究尺寸均超过 F=0.5 阈值（[图3B](#F003)及[表S1](#T001)）。通过在制备后等待不同时间再测宇称，进一步表征 GHZ 态寿命（[图3C](#F003)）。结果最符合高斯衰减；系统尺寸增大时特征寿命下降相对缓慢，提示非马尔可夫环境的存在[3,14]。

<a id="F003"></a>

<a id="C003"></a>

<a id="S089"></a>

### Fig. 3. 不同系统尺寸的纠缠表征

**Placed near:** p.3 S074b  
**Source:** p.4 C003 · F003

![Fig. 3](assets/F003.png)

**Original caption:** FIG. 3. Quantifying entanglement for different system sizes. A, Parity oscillations measured on different system sizes. We apply a staggered field with a shift of δp/(2π) = ±3.8 MHz on all sites and observe a scaling of the phase accumulation rate proportional to the system size N. B, Inferred GHZ fidelity for different system sizes (orange circles) [27]. Blue diamonds show the result of simulations that account for dephasing during state preparation, decay from off-resonant photon scattering, and imperfect detection of coherence through parity oscillations [27]. Pale blue triangles show identical simulations for the initial guess pulses for the RedCRAB optimization, consisting of a T = 1.1 μs linear detuning sweep and $\Omega(t)=\Omega_{\max}[1-\cos^{12}(\pi t/T)]$. The gray shaded area marks a region not measurable with our parity observable [27]. C, Lifetime of the GHZ state coherence. For all system sizes N, we measure the state parity after a variable delay following the GHZ state preparation, which (inset) decays to zero. We fit the individual parity data to the tail of a Gaussian decay curve because we assume that the dephasing started during state preparation - before τ = 0. The gray line shows a theoretical prediction with no free parameters, accounting for known dephasing mechanisms in our system.

**中文图注:** 图3｜不同系统尺寸的纠缠量化。A，施加 δₚ/(2π)=±3.8 MHz 的交错场后，不同N的宇称振荡相位积累速率正比于N。B，不同N的推断 GHZ 保真度（橙圆）[27]。蓝菱形为计入制备中退相位、非共振光子散射衰减和宇称振荡相干度探测不完美的模拟。浅蓝三角为对 RedCRAB 初始猜测脉冲作相同模拟：T=1.1 μs线性失谐扫描，Ω(t)=Ωmax[1−cos¹²(πt/T)]。灰区为该宇称可观测量无法测得的区域。C，GHZ 相干寿命。在制备后等待不同延迟，再测宇称；信号衰减至零。假设退相位在制备时、即τ=0之前已开始，用高斯衰减尾部拟合。灰线为计入已知退相位机制、无自由参数的理论预测。

<a id="T001"></a>

<a id="C014"></a>

<a id="S326"></a>

<a id="S324"></a>

### Table S1. 各尺寸 GHZ 态的测量数据

**Placed near:** p.3 S074b  
**Source:** p.14 C014 · T001

![Table S1](assets/T001.png)

| 量 / Quantity | 4 | 8 | 12 | 16 | 20 |
|:--|--:|--:|--:|--:|--:|
| Raw populations / 原始布居 | 0.893(6) | 0.797(8) | 0.695(9) | 0.629(12) | 0.585(14) |
| Inferred populations / 推断布居 | 0.946(10) | 0.892(17) | 0.824(21) | 0.791(29) | 0.782(32) |
| Raw coherence / 原始相干信号 | 0.710(12) | 0.516(11) | 0.371(10) | 0.282(11) | 0.211(11) |
| Inferred coherence / 推断相干信号 | 0.759(11) | 0.598(16) | 0.462(19) | 0.373(19) | 0.301(18) |
| Raw fidelity / 原始保真度 | 0.801(7) | 0.657(7) | 0.533(7) | 0.455(8) | 0.398(9) |
| Inferred fidelity / 推断保真度 | 0.852(7) | 0.745(12) | 0.643(14) | 0.582(17) | 0.542(18) |

**Original caption:** TABLE S1. Measured GHZ data for all system sizes. Errors denote 68% confidence intervals.

**中文图注:** 表S1｜所有系统尺寸的GHZ测量数据。误差表示68%置信区间。

**解读**

GHZ 态在任意非平凡二分下的两个 Schmidt 系数均为 $1/\sqrt{2}$。因此该二分下的乘积态与它的重叠平方至多 $1/2$。对不同二分的可分纯态作凸混合仍保持此上界，故 $F>1/2$ 可以认证真正的 $N$ 体纠缠。本文用探测误差修正后的下界跨过阈值，研究的规模为 $4,8,12,16,20$，脉冲在固定 1.1 μs 时长下按规模各自优化。

<a id="S074c"></a>

**Source:** p.3 / p.4 S074c

**Original:** As an application of our entanglement manipulation technique, we demonstrate its use for entanglement distribution between distant atoms. Specifically, we consider the preparation of Bell states between atoms at the two opposite edges of the array. Our approach was based on first creating the GHZ state by using the above procedure, followed by an operation that disentangles all but two target atoms. The latter is realized by shifting the transition frequencies of the two target edge atoms by using two strong, blue-detuned addressing beams at 420 nm. Subsequently, we performed a reverse detuning sweep of the Rydberg laser that effectively disentangles all atoms except those at the edges. The resulting state corresponds to a coherent superposition of two pinned excitations that can be converted into a Bell state $|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt{2}$ by applying a resonant π/2 pulse on the edge atoms ([Fig. 4A](#F004)).

**中文:** 作为纠缠操控的应用，我们展示了远距离原子间的纠缠分配，具体是阵列两端原子间 Bell 态的制备。首先用上述方法制备 GHZ 态，再施加操作，解除除两个目标原子以外其余原子的纠缠。用两束强的420 nm蓝失谐寻址光束移动两端目标原子的跃迁频率，随后反向扫描里德堡激光失谐，有效解除内部原子的纠缠，仅保留两端。得到的是两个钉扎激发位置的相干叠加，可通过对两端施加共振π/2脉冲，将其转为 Bell 态 |Φ⁺⟩=(|00⟩+|11⟩)/√2（[图4A](#F004)）。

<a id="F004"></a>

<a id="C004"></a>

<a id="S134"></a>

### Fig. 4. 远端纠缠分配

**Placed near:** p.3 / p.4 S074c  
**Source:** p.5 C004 · F004

![Fig. 4](assets/F004.png)

**Original caption:** FIG. 4. Demonstration of entanglement distribution. A, Experimental protocol for N = 8. Edge atoms are addressed by light shift beams, and a reverse sweep of the Rydberg laser detuning is performed to disentangle the bulk of the array, leaving a Bell state $|\Psi^+\rangle\propto$|1 · · · 0⟩+ |0 · · · 1⟩ on the edge. A π/2 pulse resonant only with the edge atoms is applied to convert the state $|\Psi^+\rangle$ to $|\Phi^+\rangle\propto$|0 · · · 0⟩+ |1 · · · 1⟩. B, Measured Rydberg populations on each site after entanglement distribution. (Inset) Probabilities for different patterns on the edge atoms, which are consistent with the Bell state $|\Phi^+\rangle$ . Blue bars show the raw data, while orange bars are the statistically inferred probabilities given our detection errors. C, Measurement of the Bell state coherence. GHZ entanglement is distributed to the edges, and a π/2 pulse is applied at laser phase φ = 0, followed by a second π/2 pulse at varying phase φ. The amplitude of the parity oscillation provides a lower bound on the coherence of the Bell state, yielding a fidelity of F ≥0.605(13).

**中文图注:** 图4｜纠缠分配的演示。A，N=8的实验协议。用光移光束寻址边缘原子，反向扫描里德堡激光失谐以解除阵列内部纠缠，在两端留下 |Ψ⁺⟩∝|1…0⟩+|0…1⟩。仅对边缘原子共振的π/2脉冲将其转为 |Φ⁺⟩∝|0…0⟩+|1…1⟩。B，纠缠分配后各格点里德堡布居；插图为两端各种构型的概率，与 |Φ⁺⟩ 一致。蓝柱为原始数据，橙柱为考虑探测误差的统计推断概率。C，Bell 相干度测量。先把 GHZ 纠缠分配至两端，以φ=0施加π/2脉冲，再以可变φ施加第二个π/2脉冲。宇称振荡幅度给出 Bell 态相干度下界，得到 F≥0.605(13)。

<a id="S092"></a>

**Source:** p.4 S092

**Original:** To demonstrate this protocol experimentally, we prepare a GHZ-state of 8 atoms, and turn on the detuned 420 nm addressing beams on the edge atoms, resulting in a shift of $\delta_{1,8}/(2\pi)=6\,\mathrm{MHz}$. We then used an optimized Rydberg laser pulse to distribute the entanglement and observed the patterns |00000000⟩ and |10000001⟩ with a total probability of 0.729(9) after accounting for detection errors ([Fig. 4B](#F004)). We verified the coherence of the remote Bell pair by applying an additional π/2 pulse with a variable laser phase, and observed parity oscillations with an amplitude of 0.481(24) ([Fig. 4C](#F004)). Combining these results, we obtained the edge atom Bell state fidelity of 0.605(13).

**中文:** 实验中，先制备8原子 GHZ 态，再开启两端的420 nm失谐寻址光束，产生 δ₁,₈/(2π)=6 MHz 能移。随后用优化的里德堡激光脉冲分配纠缠；计入探测误差后，观测到 |00000000⟩ 与 |10000001⟩ 的总概率0.729(9)（[图4B](#F004)）。增加一个激光相位可变的π/2脉冲，观察到幅度0.481(24)的宇称振荡，从而验证远距离 Bell 对的相干性（[图4C](#F004)）。结合这些结果，得到边缘原子 Bell 态保真度0.605(13)。

**解读**

理想分配操作把两个 GHZ 分量映射为相同的内部原子态与不同的边缘态。忽略归一化，得到 $(|10\rangle+e^{i\phi}|01\rangle)_{\rm edge}\otimes|0\cdots0\rangle_{\rm bulk}$。内部态相同使边缘保留相干。对两端再施加合适的旋转后，可用目标布居和宇称振幅认证 Bell 态。报告值由 $(0.729+0.481)/2=0.605$ 得到，图 4 图注将其标为下界。

<a id="S093"></a>

**Source:** p.4 S093

**Original:** Regarding our experimental observations, the optimal control provides a substantial improvement over naïve analytic pulses ([Fig. 3B](#F003)), while bringing our protocol close to the speed set by a more conventional protocol of building up entanglement through a series of two-qubit operations [27]. By contrast, a simple linear detuning sweep only allows for the creation of GHZ states for N ≤16 within a fixed 1.1 μs window ([Fig. 3B](#F003)), even under ideal conditions. Our analysis reveals that the reason for this improvement stems from diabatic excitations and de-excitations in the many-body spectrum, related to the recently proposed mechanisms for quantum optimization speedup [27, 30, 31].

**中文:** 最优控制相较于朴素解析脉冲带来显著改进（[图3B](#F003)），使本协议的速度接近通过一系列双量子比特操作逐步建立纠缠的常规协议[27]。相比之下，即使在理想条件下，固定1.1 μs窗口内的简单线性失谐扫描也只允许制备N≤16的 GHZ 态（[图3B](#F003)）。分析表明，改进来自多体能谱中的非绝热激发与去激发，这与近期提出的量子优化加速机制有关[27,30,31]。

<a id="S109"></a>

**Source:** p.4 S109

**Original:** The measured entanglement fidelity is partially limited by imperfect qubit rotations used for parity measurements. Specifically, the qubit rotation operation Ux in our experiment is induced by an interacting Hamiltonian, which complicates this step [27]. The resulting evolution can be understood in terms of quantum manybody scars [20, 32], which gives rise to coherent qubit rotations, even in the presence of strong interactions. The deviations from an ideal parity measurement arise from the Rydberg blockade constraint and long-range interactions [27]. These grow with the system size, resulting in finite fidelities even for a perfect initial GHZ state ([Fig. 3B](#F003), gray shaded area). Our quoted fidelity values do not include the correction for this imperfection and represent the lower bound on the actual GHZ state fidelities.

**中文:** 测得的纠缠保真度部分受宇称测量中量子比特旋转不完美的限制。实验中的 Uₓ 由含相互作用的哈密顿量产生，使操作变得复杂[27]。该演化可用量子多体疤痕理解[20,32]：即便存在强相互作用，仍出现相干量子比特旋转。里德堡阻塞约束及长程相互作用使测量偏离理想宇称测量[27]。这种偏离随系统尺寸增大，因此即使初态是完美 GHZ 态，测得保真度仍有限（[图3B](#F003)灰区）。本文所报保真度没有修正这种不完美，因而代表实际 GHZ 保真度的下界。

<a id="S110"></a>

**Source:** p.4 / p.5 S110

**Original:** Entanglement generation, manipulation and lifetime are further limited by several sources of decoherence. The finite temperature of the atoms leads to random Doppler shifts on every site as well as position fluctuations that influence interaction energies. These thermal dephasing mechanisms lead to a Gaussian decay of the GHZ state coherence, whose time scale decreases with the system size as $1/\sqrt{N}$, which is in good agreement with our observations ([Fig. 3C](#F003)). Additionally, off-resonant laser scattering introduces a small rate of decoherence on each site in the array. We find that numerical simulations of the state preparation accounting for these imperfections predict higher GHZ fidelities than those obtained experimentally ([Fig. 3B](#F003)) [27]. We can attribute this discrepancy to several additional sources of errors. Laser phase noise likely contributes to the finite fidelity of the state preparation. Drifts in the beam positions of the Rydberg lasers can lead to changing light shifts, giving rise to uncontrolled detunings, and drifts in the addressing beam positions can lead to an imbalance in the local energy shifts and thereby in the populations of the two GHZ components, limiting the maximum possible coherence. This analysis highlights the utility of GHZ states for uncovering sources of errors. We emphasize that all of these known error sources can be mitigated through technical improvements [27].

**中文:** 纠缠产生、操控与寿命还受若干退相干来源限制。有限原子温度导致各格点随机多普勒频移，以及影响相互作用能量的位置涨落。这些热退相位机制使 GHZ 相干性呈高斯衰减，其特征时间随系统尺寸按 $1/\sqrt N$ 缩短，与观测吻合（[图3C](#F003)）。此外，非共振激光散射在每个格点引入较小退相干率。计入这些不完美的数值模拟仍预测比实验更高的 GHZ 保真度（[图3B](#F003)）[27]。差距可归因于其他误差：激光相位噪声可能降低制备保真度；里德堡光束位置漂移改变光移，导致不可控失谐；寻址光束位置漂移使局域能移不平衡，进而使两个 GHZ 分量布居失衡，限制最大相干度。这说明 GHZ 态有助于揭示误差来源。所有这些已知误差均可通过技术改进减轻[27]。

**解读**

在简化的独立、准静态高斯频移模型下，两个分量间的差频为 $X=\sum_i s_i x_i$，其中 $s_i=\pm1$，各 $x_i$ 的方差为 $\sigma^2$。于是 $\mathrm{Var}(X)=N\sigma^2$，重复实验平均给出 $\langle e^{-iXt}\rangle=e^{-N\sigma^2t^2/2}$，因此特征时间随 $1/\sqrt N$ 缩短。这是对标度的模型推导。空间相关噪声、动态噪声和不同编码都可能改变标度。两分量布居若不平衡，密度矩阵正性还要求 $|c_N|\leq\sqrt{p_{A_N}p_{\overline A_N}}$。

<a id="S137a"></a>

**Source:** p.5 S137a

**Original:** Our experiments demonstrate a new promising approach for the deterministic creation and manipulation of large-scale entangled states, enabling the realization of GHZ-type entanglement in system sizes of up to N = 20 atoms. These results show the utility of this approach for benchmarking quantum hardware, demonstrating that Rydberg atom arrays constitute a competitive platform for quantum information science and engineering. Specifically, the entanglement generation and distribution could potentially be used for applications that range from quantum metrology and quantum networking to quantum error correction and quantum computation. Our method can be extended by mapping the Rydberg qubit states used here to ground-state hyperfine sublevels, so that the entangled atoms can remain trapped and maintain their quantum coherence over very long times [22, 23, 27, 33]. This could enable the sophisticated manipulation of entanglement and realization of deep quantum circuits for applications such as quantum optimization [30, 31].

**中文:** 实验展示了一种有前景的大尺度纠缠态确定性产生与操控方法，在多达N=20个原子的体系中实现了 GHZ 型纠缠。结果表明该方法可用于量子硬件基准测试，并展示里德堡原子阵列作为量子信息科学与工程平台的竞争力。纠缠产生与分配可能用于量子计量、量子网络、量子纠错和量子计算。将本文里德堡量子比特映射到基态超精细子能级，可使纠缠原子保持俘获并长期保有量子相干性[22,23,27,33]，从而支持更复杂的纠缠操控及用于量子优化等任务的深量子电路[30,31]。

<a id="S137b"></a>

**Source:** p.5 S137b

**Original:** During the completion of this work, we became aware of related results demonstrating large GHZ state preparation using superconducting quantum circuits [34, 35].

**中文:** 在完成本文期间，我们获悉超导量子电路中大规模 GHZ 态制备的相关结果[34,35]。

<a id="H001"></a>

## ACKNOWLEDGMENTS / 致谢

**Source:** p.5 H001

**Original:** ACKNOWLEDGMENTS

**中文:** 致谢

<a id="S139"></a>

**Source:** p.5 S139

**Original:** We thank Dries Sels and Christian Reimer for helpful discussions. The authors acknowledge financial support from the Center for Ultracold Atoms, the National Science Foundation, Vannevar Bush Faculty Fellowship, the US Department of Energy and the Office of Naval Research. H.L. acknowledges support from the National Defense Science and Engineering Graduate (NDSEG) fellowship. G.S. acknowledges support from a fellowship from the Max Planck/Harvard Research Center for Quantum Optics. J.C., S.M., and T.C. acknowledge funding from the EC H2020 grants 765267 (QuSCo), 817482 (PASQuANS), and QuantERA QTFLAG; the DFG SPP 1929 (GiRyd) and TWITTER; the IQST Alliance; and the Italian PRIN 2017.

**中文:** 致谢：感谢 Dries Sels 和 Christian Reimer 的讨论。研究获超冷原子中心、美国国家科学基金会、Vannevar Bush教员奖学金、美国能源部及海军研究办公室支持。H.L.获美国国防科学与工程研究生（NDSEG）奖学金支持；G.S.获马克斯·普朗克／哈佛量子光学研究中心奖学金支持。J.C.、S.M.和T.C.获欧盟H2020项目765267（QuSCo）、817482（PASQuANS）、QuantERA QTFLAG，德国研究联合会SPP 1929（GiRyd）及TWITTER，IQST联盟，以及意大利PRIN 2017支持。

<a id="R001a"></a>

**Source:** p.5 R001a

**Original:** ∗These authors contributed equally to this work † To whom correspondence should be addressed; E-mail: lukin@physics.harvard.edu

**中文:** ∗ 这些作者对本工作贡献相同。† 通讯作者。电子邮件：lukin@physics.harvard.edu。

<a id="R001"></a>

### 参考文献 / References

**Source:** p.5 R001

**Original:** [1] D. M. Greenberger, M. A. Horne, A. Zeilinger, Bell’s Theorem, Quantum Theory and Conceptions of the Universe, M. Kafatos, ed., Fundamental Theories of Physics (Springer Netherlands, Dordrecht, 1989), pp. 69–72.

[2] L. Pezz`e, A. Smerzi, M. K. Oberthaler, R. Schmied, P. Treutlein, Rev. Mod. Phys. 90, 035005 (2018).

[3] M. A. Nielsen, I. L. Chuang, Quantum Computation and Quantum Information: 10th Anniversary Edition (Cambridge University Press, New York, NY, USA, 2011), 10th edn.

**中文:** 书目条目保留原文编号、作者、期刊、卷页和年份。

<a id="R002"></a>

**Source:** p.6 R002

**Original:** [4] L. Amico, R. Fazio, A. Osterloh, V. Vedral, Rev. Mod. Phys. 80, 517 (2008).

[5] O. Gühne, G. Tóth, Physics Reports 474, 1 (2009).

[6] R. Islam, et al., Nature 528, 77 (2015).

[7] C. A. Sackett, et al., Nature 404, 256 (2000).

[8] R. Laflamme, E. Knill, W. H. Zurek, P. Catasti, S. V. S. Mariappan, Philosophical Transactions of the Royal So- ciety of London. Series A: Mathematical, Physical and Engineering Sciences 356, 1941 (1998).

[9] P. Neumann, et al., Science 320, 1326 (2008).

[10] D. Bouwmeester, J.-W. Pan, M. Daniell, H. Weinfurter, A. Zeilinger, Phys. Rev. Lett. 82, 1345 (1999).

[11] J.-W. Pan, M. Daniell, S. Gasparoni, G. Weihs, A. Zeilinger, Phys. Rev. Lett. 86, 4435 (2001).

[12] X.-L. Wang, et al., Phys. Rev. Lett. 120, 260502 (2018).

[13] D. Leibfried, et al., Nature 438, 639 (2005).

[14] T. Monz, et al., Phys. Rev. Lett. 106, 130506 (2011).

[15] N. Friis, et al., Phys. Rev. X. 8, 021012 (2018).

[16] L. DiCarlo, et al., Nature 467, 574 (2010).

[17] C. Song, et al., Phys. Rev. Lett. 119, 180511 (2017).

[18] B. Vlastakis, et al., Science 342, 607 (2013).

[19] H. Labuhn, et al., Nature 534, 667 (2016).

[20] H. Bernien, et al., Nature 551, 579 (2017).

[21] D. Jaksch, et al., Phys. Rev. Lett. 85, 2208 (2000).

[22] T. Wilk, et al., Phys. Rev. Lett. 104, 010502 (2010).

[23] L. Isenhower, et al., Phys. Rev. Lett. 104, 010503 (2010).

[24] R. Islam, et al., Science 340, 583 (2013).

[25] N. Rach, M. M. Müller, T. Calarco, S. Montangero, Phys. Rev. A 92, 062343 (2015).

[26] R. Heck, et al., PNAS 115, E11231 (2018).

[27] See Supplementary Materials

[28] S. de L´es´eleuc, D. Barredo, V. Lienhard, A. Browaeys, T. Lahaye, Phys. Rev. A 97, 053803 (2018).

[29] M. Gärttner, et al., Nature Physics 13, 781 (2017).

[30] E. Farhi, J. Goldstone, S. Gutmann, arXiv:1411.4028 (2014).

[31] L. Zhou, S.-T. Wang, S. Choi, H. Pichler, M. D. Lukin, arXiv:1812.01041 [cond-mat, physics:quant-ph] (2018).

[32] C. J. Turner, A. A. Michailidis, D. A. Abanin, M. Serbyn, Z. Papić, Nature Physics 14, 745 (2018).

[33] C. J. Picken, R. Legaie, K. McDonnell, J. D. Pritchard, Quantum Sci. Technol. 4, 015011 (2018).

[34] C. Song, et al., arXiv:1905.00320 (2019).

[35] K. X. Wei, et al., arXiv:1905.05720 (2019).

**中文:** 书目条目保留原文编号、作者、期刊、卷页和年份。

<a id="H002"></a>

## SUPPLEMENTARY MATERIALS / 补充材料

**Source:** p.7 H002

**Original:** SUPPLEMENTARY MATERIALS

**中文:** 补充材料

<a id="H003"></a>

### Experimental setup / 实验装置

**Source:** p.7 H003

**Original:** Experimental setup

**中文:** 实验装置

<a id="S143a"></a>

**Source:** p.7 S143a

**Original:** The Rydberg excitations are enabled by a two-color laser system at 420 nm and 1013 nm wavelength. The 420 nm light is derived from a frequency-doubled titanium sapphire laser (M Squared SolsTiS 4000 PSX F) locked to an ultrastable reference cavity (by Stable Laser Systems). The 1013 nm light is obtained from a high-power fiber amplifier (ALS-IR-1015-10-A-SP by Azur Light Systems). The seed light is derived from a Fabry-Pérot laser diode injection locked to an external cavity diode laser (CEL002 by MOGLabs) stabilized to the same reference cavity and filtered by the cavity transmission [36]. The detuning of both Rydberg lasers to the intermediate state $|6P_{3/2}, F=3,m_F=-3\rangle$ is approximately 2π × 2 GHz. The individual Rabi frequencies of the two Rydberg lasers are $\Omega_{420}/(2\pi)\approx174\,\mathrm{MHz}$ and $\Omega_{1013}/(2\pi)\approx115\,\mathrm{MHz}$. This gives a two-photon Rabi frequency of $\Omega=\Omega_{420}\Omega_{1013}/(2\Delta)\approx2\pi\times5\,\mathrm{MHz}$. We define the local phases of each atom’s states |0⟩ and |1⟩ in the reference frame associated with the local phases of Rydberg excitation lasers, such that the two GHZ components have a relative phase φ = 0 after state preparation.

**中文:** 里德堡激发使用420 nm和1013 nm双色激光系统。420 nm光来自锁定超稳参考腔（Stable Laser Systems）的倍频钛宝石激光器（M Squared SolsTiS 4000 PSX F）。1013 nm光来自高功率光纤放大器（Azur Light Systems，ALS-IR-1015-10-A-SP）；种子光来自法布里–珀罗激光二极管，由外腔二极管激光器（MOGLabs，CEL002）注入锁定，后者锁定至同一参考腔，并用腔透射滤波[36]。两束光相对中间态 |6P₃/₂,F=3,mF=−3⟩ 的失谐约2π×2 GHz，单光子拉比频率分别约 Ω₄₂₀/(2π)=174 MHz、Ω₁₀₁₃/(2π)=115 MHz，因此双光子拉比频率 Ω=Ω₄₂₀Ω₁₀₁₃/(2Δ)≈2π×5 MHz。各原子 |0⟩、|1⟩ 的局域相位在当地里德堡激发激光的相位参考系中定义，使制备后两 GHZ 分量相对相位φ=0。

**解读**

中间态失谐的量级为 $2\pi\times2\,\mathrm{GHz}$，与正文扫描的有效双光子失谐 $\Delta(t)$ 属于不同参数。在大失谐近似下消去 $6P$ 中间态，虚跃迁给出的有效哈密顿量非对角耦合量级为 $\hbar\Omega_{420}\Omega_{1013}/(4\Delta)$，与二能级写法 $\hbar\Omega_{\rm eff}/2$ 对应。频率用相同单位代入可得 $\Omega_{\rm eff}/(2\pi)=174\times115/(2\times2000)\,\mathrm{MHz}\approx5.0\,\mathrm{MHz}$。该近似要求中间态失谐显著大于单光子耦合。有效双光子共振还取决于差分光移。

<a id="S143b"></a>

**Source:** p.7 S143b

**Original:** To drive the optimal control pulses, we modulate the 420 nm Rydberg laser with an acousto-optic modulator (AOM) driven by an arbitrary waveform generator (AWG, M4i.6631-x8 by Spectrum). We correct the nonlinear response of the AOM to the drive amplitude by a feed-forward approach to obtain the target output intensity pattern. Furthermore, the AOM efficiency changes with changing frequency, which we compensate by feeding forward onto the waveform amplitude to suppress the intensity variations with frequency. In addition, the light shift on the Rydberg transition from the 420 nm laser can be as large as 2π × 4 MHz. While the pulse intensity changes, this light shift changes, modifying the detuning profile. We therefore correct the frequency profile as a function of the pulse intensity to compensate this shift. These steps ensure that the experimentally applied pulse is a faithful representation of the desired profile.

**中文:** 为产生最优控制脉冲，用任意波形发生器（AWG，Spectrum M4i.6631-x8）驱动声光调制器（AOM），调制420 nm里德堡激光。通过前馈校正 AOM 对驱动幅度的非线性响应，以获得目标强度波形。AOM效率随频率变化，因此前馈调整波形幅度以抑制频率变化引起的强度变化。420 nm光在里德堡跃迁上可产生高达2π×4 MHz光移；强度变化也会改变光移和失谐，因此同时根据脉冲强度修正频率波形。这些步骤保证实际脉冲忠实反映目标形状。

<a id="S143c"></a>

**Source:** p.7 S143c

**Original:** The local addressing beam patterns are generated by two AODs (DTSX400-800 by AA Opto-electronic), each driven by multiple frequencies obtained from an arbitrary waveform generator (M4i.6631-x8 by Spectrum).

**中文:** 局域寻址光束图案由两个 AOD（AA Opto-electronic，DTSX400-800）产生，各自由AWG（Spectrum M4i.6631-x8）输出的多个频率驱动。

<a id="H004"></a>

### Optimal control / 最优控制

**Source:** p.7 H004

**Original:** Optimal control

**中文:** 最优控制

<a id="S145"></a>

<a id="S147a"></a>

**Source:** p.7 S145

**Original:** Optimal control was originally developed as a tool to harness chemical reactions to obtain the largest amount of desired products with given resources, and then introduced in quantum information processing as a standard way of designing quantum protocols and quantum devices [37–40] as well as in manipulating quantum many-body systems to exploit complex phenomena [26, 41–49]. Quantum optimal control theory identifies the optimal shape of a time-dependent control pulse to drive a quantum many-body system to accomplish given task, e.g. state preparation or quantum gate implementation. The quality of the transformation is certified by a Figure of Merit (FoM) that can be calculated or measured, e.g. the fidelity of the final state with respect to the target one, the final occupation, or the energy.

**中文:** 最优控制最初用于在给定资源下操控化学反应，以最大化所需产物，随后成为设计量子信息协议与器件的标准方法[37–40]，也用于操纵量子多体系统， 以利用复杂现象[26,41–49]。量子最优控制理论寻找时间依赖控制脉冲的最优形状，驱动量子多体系统完成指定任务，如态制备或量子门。变换质量由可计算或测量的评价指标（FoM）衡量，例如末态与目标态的保真度、最终布居或能量。

<a id="S147b"></a>

<a id="S156a"></a>

**Source:** p.7 / p.8 S147b

**Original:** In this work, the optimization is achieved through RedCRAB, the remote version of the dressed Chopped RAndom Basis (dCRAB) optimal control via a cloud server [26, 41, 48]. Within the optimization, control fields such as the Rabi coupling Ω(t) are adjusted as $\Omega(t)=\Omega_0(t)+f(t)$, where Ω0(t) is an initial guess function obtained from physical intuition or existing suboptimal solutions. The correcting function f(t) is expanded by randomized basis functions. In this work, we chose a truncated Fourier basis. Thus, $f(t)=\Gamma(t)\sum_{k=1}^{n_c}[A_k\sin(\omega_kt)+B_k\cos(\omega_kt)]$, where $\omega_k=2\pi(k+r_k)/\tau$ are randomized Fourier frequencies with rk ∈ [−0.5, 0.5], τ is the final time, and Γ(t) is a fixed scaling function to keep the values at initial and final times unchanged, i.e., Γ(0) = Γ(τ) = 0. The optimization task is then translated into a search for the optimal combination of $\{A_k,B_k\}$ with a given rk to maximize the fidelity between the target state and the time evolved state at τ. It can be solved by iteratively updating $\{A_k,B_k\}$ using a standard Nelder-Mead algorithm [50]. In the basic version of the CRAB algorithm, all rk are fixed and the local control landscape is explored for all nc frequencies simultaneously. This leads to a restriction in the number of frequencies that can be efficiently optimised. Using the dressed CRAB (dCRAB) algorithm, only one Fourier frequency ωk is optimised at a time. We then move on to ωk+1 after a certain number of iterations of the CRAB routine. This enables the method to include an arbitrarily large number of Fourier components and deriving the solutions without – whenever no other constraints are present – being trapped by local optima [25].

**中文:** 本文通过云服务器上的远程修饰截断随机基（dCRAB）算法 RedCRAB 完成优化[26,41,48]。控制场如 Ω(t) 调整为 Ω₀(t)+f(t)，其中 Ω₀(t) 为根据物理直觉或已有次优解得到的初始猜测。修正函数 f(t) 以随机化基函数展开。本文选截断傅里叶基：f(t)=Γ(t)Σₖ₌₁ⁿᶜ[Aₖsin(ωₖt)+Bₖcos(ωₖt)]，ωₖ=2π(k+rₖ)/τ，rₖ∈[−0.5,0.5]，τ为终止时间；固定包络Γ满足Γ(0)=Γ(τ)=0，以保持起止值。优化于是转为在给定rₖ下寻找{Aₖ,Bₖ}的最佳组合，最大化 目标态与演化到时刻 $\tau$ 的状态之间的保真度。可用标准 Nelder–Mead 算法[50]迭代更新{Aₖ,Bₖ}。基本 CRAB 固定所有rₖ，同时在nᶜ个频率上搜索局域控制景观，限制了可高效优化的频率数。dCRAB每次只优化一个傅里叶频率ωₖ，经过一定CRAB迭代再转至ωₖ₊₁。这允许引入任意多傅里叶分量，并在没有其他约束时避免陷入局域最优[25]。

**解读**

优化变量是有限个傅里叶系数，包络 $\Gamma(0)=\Gamma(\tau)=0$ 保持初始猜测的端点。改变随机频率方向能扩大搜索空间。本文的开环目标来自模拟终态保真度。原文关于避开局部最优的陈述带有无其他约束的条件，实验幅度、带宽和总时长约束会改变可搜索的控制空间。

<a id="S156b"></a>

**Source:** p.8 S156b

**Original:** In the RedCRAB optimization, the server generates and transmits a trial set of controls to the client user, who will then evaluate the corresponding FoM and communicates the feedback information to the server finishing one iteration loop ([Fig. S1](#F005)). The optimization continues iteratively and the optimal set of controls, as well as the corresponding FoM are derived. In the RedCRAB optimization, the user can either evaluate the FoM by numerical calculation, namely open-loop optimization, or by experimental measurement, which is called closed-loop optimization. In this work, open-loop optimization was carried out only. The resulting controls could later serve as the initial guess for a future closed-loop optimization. This last step would ensure that the resulting controls are robust, since all unknown or not modelled experimental defects and perturbations would automatically be corrected for.

**中文:** RedCRAB服务器向客户端发送试探控制，客户端计算FoM并回传反馈（[图S1](#F005)）；迭代后得到最优控制及FoM。FoM可由数值计算评估（开环）或实验测量评估（闭环）。本文只实施开环优化；所得控制可作为未来闭环优化的初始猜测。作者认为后一步可自动补偿未知或未建模的实验缺陷和扰动，从而提高控制的稳健性。

<a id="F005"></a>

<a id="C005"></a>

<a id="S146"></a>

### Fig. S1. RedCRAB 优化循环

**Placed near:** p.8 S156b  
**Source:** p.7 C005 · F005

![Fig. S1](assets/F005.png)

**Original caption:** FIG. S1. RedCRAB optimization loop. The remote dCRAB server generates and transmits a trial set of controls to the user, who evaluates the corresponding performance in terms of a FoM and sends the feedback information to the server, concluding one iteration loop. In the next loop, the server tends to generate an improved set of controls based on previous feedback information. The optimization continues until it converges. The FoM evaluation can be achieved either by numerical calculation (open-loop optimization) or experimental measurement (closed-loop optimization).

**中文图注:** 图S1｜RedCRAB优化循环。远程dCRAB服务器生成一组试探控制并传给用户；用户通过评价指标（FoM）评估性能，将反馈发回服务器，完成一次迭代。服务器基于已有反馈尝试产生更好的控制，直至优化收敛。FoM可由数值计算获得（开环优化），也可由实验测量获得（闭环优化）。

<a id="S156c"></a>

**Source:** p.8 S156c

**Original:** For the open-loop optimization of the pulse, we constrained the preparation time to 1.1 μs and allowed the detuning ∆/(2π) to vary between −20 MHz and 20 MHz, while Ω/(2π) could vary between 0 −5 MHz. The resulting pulses are shown in [Fig. S2](#F006). While shorter pulses can work sufficiently well for smaller system sizes, we use an equal pulse duration for all N for better comparability. We find that the optimized pulses for larger systems appear smoother than for smaller system sizes, where the pulses bear less resemblance to an adiabatic protocol. However, the adiabaticity does not improve for larger system sizes, owing to the shrinking energy gaps.

**中文:** 开环优化中，制备时间固定为1.1 μs，Δ/(2π)允许在−20至20 MHz之间变化，Ω/(2π)在0至5 MHz之间变化；所得脉冲见[图S2](#F006)。较小体系可用更短脉冲，但为便于比较，所有N使用相同时间。大体系优化脉冲看上去比小体系更平滑，小体系脉冲与绝热协议更不相似；但能隙缩小使大体系的绝热性并未改善。

<a id="F006"></a>

<a id="C006"></a>

<a id="S155"></a>

### Fig. S2. 各尺寸的最优控制脉冲

**Placed near:** p.8 S156c  
**Source:** p.8 C006 · F006

![Fig. S2](assets/F006.png)

**Original caption:** FIG. S2. Optimal control pulse diagrams. Shown are the Rabi frequency (top) and detuning profiles (bottom) for the different system sizes investigated here.

**中文图注:** 图S2｜最优控制脉冲图。上排为本文研究的各系统尺寸的拉比频率波形，下排为失谐波形。

<a id="H005"></a>

### Optimal control dynamics / 最优控制动力学

**Source:** p.8 H005

**Original:** Optimal control dynamics

**中文:** 最优控制动力学

<a id="S164a"></a>

**Source:** p.8 S164a

**Original:** To gain insight into the timescales required to prepare a GHZ state in our setup, we can compare our optimal control protocol with a minimal quantum circuit consisting of a series of two-qubit gates that would achieve the same task. In this circuit, a Bell pair is created in the first layer p = 1 in the middle of the array using the Rydberg blockade, which for our maximal coupling strength of Ω/(2π) = 5 MHz takes $100\,\mathrm{ns}/\sqrt{2}$. The entanglement can be spread to the two atoms adjacent to this Bell pair by simultaneously applying a pair of local π pulses of 100 ns to those sites, corresponding to controlled rotations. A sequence of such gate layers p = 2, ..., 10, including operations on qubit pairs and the free evolution of other qubits, leads to the same GHZ state we prepare. This gate sequence requires approximately 1 μs, which is within 10% of the total evolution time required in our optimal control sequence, which builds up the entanglement in parallel. Furthermore, the fidelity of each layer of such a circuit effectively acting on all N = 20 qubits needs to be higher than 0.94 to achieve the 20-qubit GHZ fidelity demonstrated in this work.

**中文:** 为理解制备 GHZ 态所需时间，可把最优控制协议与完成同一任务的最小双比特门电路比较。第一层p=1用里德堡阻塞在阵列中心产生Bell对；最大Ω/(2π)=5 MHz时需要100 ns/√2。 同时对相邻两个原子施加100 ns局域π脉冲（对应受控旋转），可将纠缠扩展至它们。p=2,…,10的门层序列，结合双比特操作和其他比特自由演化，产生同样GHZ态。门序列约需1 μs，与并行建立纠缠的最优控制总时长相差不到10%。若要获得本文20比特GHZ保真度，这种有效作用于全部20比特的电路，每层保真度需高于0.94。

<a id="S164b"></a>

<a id="S172"></a>

**Source:** p.8 / p.9 S164b

**Original:** It is interesting to compare this required evolution time with a parameter ramp that tries to adiabatically connect the initial state to the GHZ state. To this end, we parametrize the detuning and Rabi frequency as $\Delta(s)=(1-s)\Delta_0+s\Delta_1$ and $\Omega(s)=\Omega_{\max}[1-\cos^{12}(\pi s)]$ respectively. A naïve (unoptimized) linear ramp of the detuning corresponds to choosing s = t/T. Alternatively, one can adjust the local ramp speed to minimize diabatic transitions, for example by choosing s(t) minimizing 

<a id="E004"></a>

$$
D=\left(\frac{ds}{dt}\right)^2\sum_{n>0}\frac{|\langle E_n(s)|\partial_s H(s)|E_0(s)\rangle|^2}{(E_n(s)-E_0(s))^2}
$$

 during a ramp of duration T. Here $|E_n(s)\rangle$ are the instantaneous eigenstates of the Hamiltonian H(s) specified by the parameters Ω(s) and ∆(s), with $|E_0(s)\rangle$ denoting the instantaneous ground state. In [Fig. S3](#F007), we show the results of numerical simulations using both the linear sweep and a sweep that minimizes the strength of diabatic processes quantified by D. Both sweep profiles require larger total evolution time T than the optimal control pulse to reach similar fidelities.

**中文:** 还可与试图绝热连接初态和GHZ态的参数扫描比较。令 Δ(s)=(1−s)Δ₀+sΔ₁，$\Omega(s)=\Omega_{\max}[1-\cos^{12}(\pi s)]$。朴素线性扫描对应s=t/T；也可调整局部扫描速度来减少非绝热跃迁，例如选择使下式D最小的s(t)。 

$$
D=\left(\frac{ds}{dt}\right)^2\sum_{n>0}\frac{|\langle E_n(s)|\partial_s H(s)|E_0(s)\rangle|^2}{(E_n(s)-E_0(s))^2}
$$

 扫描总时长为T。|Eₙ(s)⟩ 是由Ω(s)、Δ(s)确定的瞬时哈密顿量H(s)的本征态， 其中 |E₀(s)⟩ 是瞬时基态。[图S3](#F007)展示线性扫描及使D所量化的非绝热过程强度最小的扫描的数值结果。两者若达到与最优控制脉冲相近的保真度，都需要更长总演化时间T。

**公式校核图**　[未编号公式原图](assets/E004.png)（p.8 E004）

<a id="F007"></a>

<a id="C007"></a>

<a id="S179"></a>

### Fig. S3. 不同扫描波形的保真度比较

**Placed near:** p.8 / p.9 S164b  
**Source:** p.9 C007 · F007

![Fig. S3](assets/F007.png)

**Original caption:** FIG. S3. Comparison of ramping profile fidelities. Comparison of linear ramps (blue) to optimized adiabatic ramps (orange) for N = 12 as a function of the total ramp time T. The optimal control pulse used in the experiment takes T = 1.1 μs and achieves a higher fidelity than either the linear ramp or the optimized adiabatic ramp.

**中文图注:** 图S3｜不同扫描波形的保真度比较。对N=12，比较线性扫描（蓝）和优化绝热扫描（橙）随总时间T的变化。实验所用最优控制脉冲耗时1.1 μs，保真度高于这两类扫描。

<a id="S181"></a>

**Source:** p.9 S181

**Original:** To understand the origin of the speedup through optimal control, we numerically simulate the corresponding evolution and analyze the population of the instantaneous energy eigenstates ([Fig. S4](#F008)). The optimal control dynamics can be divided into three different regions: (I) A fast initial quench, (II) a slow quench, and (III) a fast final quench. Even though the change in the Hamiltonian parameters in region (I) is rather rapid, the system remains mostly in the instantaneous ground state, with negligible populations of the exited states, since the energy gap is large. In contrast, in region (II) the parameters change slows down, reflecting the fact that the energy gap becomes minimal. Unlike the adiabatic case however, one can observe nontrivial population dynamics, with a temporary population of excited states. Importantly, the optimal control finds a path in the parameter space such that the population is mostly recaptured in the ground state at the end of region (II). Finally, in region (III) the gap is large again and the system parameters are quickly changed to correct also for higher order contributions. This suggests that it actively uses diabatic transitions that go beyond the adiabatic principle. This mechanism is related to the recently discussed speedup in the context of the quantum approximate optimization algorithm (QAOA) [30, 31].

**中文:** 为理解最优控制加速的来源，我们数值模拟演化并分析瞬时能量本征态布居（[图S4](#F008)）。动力学分为三段：(I)快速初始淬火，(II)缓慢淬火，(III)快速末端淬火。I段参数变化虽快，但因能隙较大，系统基本留在瞬时基态，激发态布居可忽略。II段能隙最小，参数变化减慢；但与绝热过程不同，会暂时占据激发态。最优控制找到一条参数路径，使II段结束时布居大部分重新回到基态。III段能隙再次增大，迅速改变参数以修正高阶贡献。这提示协议主动利用了超出绝热原理的非绝热跃迁，其机制与近期量子近似优化算法（QAOA）的加速讨论有关[30,31]。

<a id="F008"></a>

<a id="C008"></a>

<a id="S197"></a>

### Fig. S4. 20 原子 GHZ 态的最优控制动力学

**Placed near:** p.9 S181  
**Source:** p.10 C008 · F008

![Fig. S4](assets/F008.png)

**Original caption:** FIG. S4. Dynamics of an optimized 20-atom GHZ state preparation. A, Optimized control parameters Ω(t) and ∆(t) for N = 20 atoms. B, Energy eigenvalues of instantaneous eigenstates of the Hamiltonian relative to the ground state energy. The population in each energy eigenstate is color coded on a logarithmic scale. Light gray points correspond to populations smaller than 0.01. C, Probability in each instantaneous eigenstate as the initial state evolves under the timedependent Hamiltonian. The probability is dominated by the ground state and a few excited states. The time evolution is computed by exact numerical integration of Schrödinger’s equation, and 100 lowest energy eigenstates are obtained by using Krylov subspace method algorithms. For computational efficiency, we only consider the even parity sector of the Hamiltonian with no more than three nearest neighboring Rydberg excitations owing to the Rydberg blockade.

**中文图注:** 图S4｜优化的20原子GHZ制备动力学。A，N=20时优化控制参数Ω(t)、Δ(t)。B，瞬时本征能量相对基态能量的差；颜色以对数尺度标出各本征态布居，浅灰点表示布居小于0.01。C，初态在含时哈密顿量下演化时，各瞬时本征态的概率，主要集中于基态及少数激发态。通过精确数值积分薛定谔方程计算演化，用Krylov子空间算法求最低100个能量本征态。为提高效率，考虑阻塞，计算只保留哈密顿量偶对称扇区及不超过三个最近邻里德堡激发的构型。

**解读**

图 S4 的纵轴概率是随时间变化的瞬时本征态布居。中间阶段允许激发态取得暂时布居，末端利用后续相干演化把振幅收回低能分支。图 S3 对比的是论文设定的线性、局部优化绝热扫描与 RedCRAB 脉冲，比较成立于所给哈密顿量、控制约束及数值模型。

<a id="H006"></a>

### QUANTIFYING DETECTION / 探测标定

**Source:** p.9 H006

**Original:** QUANTIFYING DETECTION

**中文:** 探测标定

<a id="S183a"></a>

**Source:** p.9 S183a

**Original:** The many-body dynamics involving coherent excitation to Rydberg states occurs during a few-microsecond time window in which the optical tweezers are turned off. After the coherent dynamics, the tweezers are turned back on, and atoms in the ground state |0⟩ are recaptured. However, there is a small but finite chance of losing these atoms. To quantify this error, we perform the GHZ state preparation experiment while disabling the 420 nm Rydberg pulse. This keeps all atoms in state |0⟩, and we measure the loss probability to find a 0.9937(1) detection fidelity.

**中文:** 相干激发至里德堡态的多体动力学，在关闭光镊的几微秒窗口内发生。随后重新开启光镊，重新俘获基态 |0⟩ 原子，但有小概率丢失。为量化该误差，执行相同GHZ制备流程但禁用420 nm里德堡脉冲，使原子全留在 |0⟩；测得其探测保真度0.9937(1)。

<a id="S183b"></a>

**Source:** p.9 S183b

**Original:** Atoms in state |1⟩ on the other hand have a small chance of being misidentified as being in state |0⟩, as these atoms can decay prematurely from the Rydberg state to the ground state and get recaptured by the tweezers. This error probability can be measured by preparing atoms at sufficiently large distances as to be noninteracting and applying a calibrated π pulse to transfer all atoms to |1⟩ and measure the probability of recapturing them. However, part of this signal is given by the π pulse infidelity, i.e. a small fraction of atoms which did not get excited to |1⟩ in the first place.

**中文:** |1⟩ 原子则可能过早从里德堡态衰减至基态并被重新俘获，从而被误判为 |0⟩。可将原子分开放至无相互作用距离，用标定π脉冲全部转入 |1⟩，再测重新俘获概率。但信号也包含π脉冲不完美所留下的未激发原子。

<a id="S183c"></a>

**Source:** p.9 S183c

**Original:** To quantify the π pulse fidelity, we note that a Rydberg atom that decays and is recaptured can decay either into the F = 2 or F = 1 ground states with branching ratios α and β, respectively (α + β = 1). Our initial optical pumping of atoms into |0⟩ has high fidelity > 0.998, measured using microwave spectroscopy on different sublevels of the F = 2 manifold. Thus, the final population of F = 1 atoms should be given only by Rydberg atom decay/recapture events. Following a π pulse to excite all atoms to the Rydberg state, the final measured population in F = 1 is p1 = p×β, where p is the total decay and recapture probability of a Rydberg atom. Meanwhile, the final measured population in F = 2 is p2 = p × α + ϵ, which includes both decay events from Rydberg atoms as well as residual population ϵ left from an imperfect π pulse. Experimentally, we separately measure the total recaptured ground state population (p1 + p2), as well as the F = 1 population p1 only (by a resonant push-out of F = 2 atoms). We additionally can vary the overall recapture probability p by changing the depth of the tweezers that we recapture atoms in, which changes the repulsive force exerted by the optical tweezers on Rydberg atoms [28]. We measure p1 and (p1 + p2) at four different total recapture probabilities to extract the π pulse infidelity as ϵ = 0.006(3) ([Fig. S5](#F009)). From these measurements, we conclude a Rydberg detection fidelity of 0.9773(42).

**中文:** 为量化π脉冲保真度，考虑衰减后重新俘获原子以分支比α、β分别进入F=2、F=1基态，α+β=1。初始光泵浦至 |0⟩ 的保真度大于0.998，由F=2不同子能级的微波光谱测得。因此末态F=1布居应仅来自里德堡衰减／再俘获。激发π脉冲后，p₁=pβ，其中p为总衰减再俘获概率；F=2布居p₂=pα+ε，ε为不完美π脉冲残余。实验分别测总再俘获基态布居p₁+p₂和F=1布居p₁，后者通过共振推出F=2原子测得。改变再俘获光镊深度可改变对里德堡原子的排斥力[28]，调节p。在四种再俘获概率下测量p₁及p₁+p₂，提取π脉冲不保真度ε=0.006(3)（[图S5](#F009)），最终得到里德堡态探测保真度0.9773(42)。

<a id="F009"></a>

<a id="C009"></a>

<a id="S207"></a>

### Fig. S5. 探测误差标定

**Placed near:** p.9 S183c  
**Source:** p.10 C009 · F009

![Fig. S5](assets/F009.png)

**Original caption:** FIG. S5. Quantifying detection errors. A, Measurement of the recaptured Rydberg atoms in the ground state (blue points) and in the F = 1 ground-state manifold (orange points) as a function of the tweezer depth upon recapture. B, Recaptured populations in all ground state levels. The intersection with the horizontal axis gives an estimate of the atoms that were not excited to the Rydberg state, bounding the π pulse fidelity.

**中文图注:** 图S5｜探测误差量化。A，重新俘获时，基态中的里德堡衰减原子总量（蓝点）及F=1基态流形中的量（橙点）随光镊深度的变化。B，所有基态能级中的再俘获布居。与水平轴的交点估计未激发到里德堡态的原子数量，从而约束π脉冲保真度。

<a id="S183d"></a>

<a id="S198"></a>

**Source:** p.9 / p.10 S183d

**Original:** Detection errors of |0⟩ can be mitigated by implementing ground-state cooling in the tweezers [51, 52], which reduces the probability of loss after releasing the atoms. The detection fidelity of |1⟩ can be improved by using Rydberg states with a longer radiative lifetime, actively ionizing the Rydberg atoms by electric or optical fields, or by pulling them away from the trapping region with electric field gradients.

**中文:** 在光镊中实现运动基态冷却可减小释放后的原子丢失，缓解 |0⟩ 探测误差[51,52]；改善 $|1\rangle$ 的探测保真度可使用 辐射寿命更长的里德堡态；也可通过电场或光场主动电离里德堡原子，或用电场梯度将其拉离俘获区域。

<a id="H007"></a>

### ACCOUNTING FOR DETECTION IMPERFECTIONS / 计入探测误差

**Source:** p.10 H007

**Original:** ACCOUNTING FOR DETECTION IMPERFECTIONS

**中文:** 计入探测误差

<a id="S200"></a>

**Source:** p.10 S200

**Original:** The small imperfections in state detection of single qubits leads to a prominent effect on the analysis of large systems. The probability for a single detection error is sufficiently low that multiple errors per chain are very unlikely, and we observe that the reduction in probability of observing the correct GHZ pattern is dominated by these errors, as opposed to excitations of the system ([Fig. S6A](#F010)). This conclusion is further confirmed by noting that near-ideal correlations extend across the entire system ([Fig. S7](#F011)).

**中文:** 单比特探测的小误差会显著影响大系统分析。单次探测误差概率很低，每条链上多次误差不太可能。正确GHZ构型观测概率的降低，主要由这些误差而非系统实际激发导致（[图S6A](#F010)）；整个体系近乎理想的关联（[图S7](#F011)）进一步支持这一判断。

<a id="F010"></a>

<a id="C010"></a>

<a id="S222"></a>

### Fig. S6. 宇称及布居反演

**Placed near:** p.10 S200  
**Source:** p.11 C010 · F010

![Fig. S6](assets/F010.png)

**Original caption:** FIG. S6. Inference of parity and populations. A, Histogram of observed patterns after preparing a 20-atom GHZ state. Open circles denote atoms in |0⟩ and filled circles denote atoms in state |1⟩. Blue domains mark regions where a single detection error has likely occurred, since such patterns are energetically costly at large positive detuning of the Rydberg laser. Red domains mark true domain walls, where the antiferromagnetic order is broken. Following the correct GHZ patterns, the 14 most observed patterns are consistent with a single detection error. B, Distribution of number of excitations measured for two different times of the parity oscillation for a 20-atom array, with the upper (lower) plot at φ = 0 (φ = π/20) of phase accumulation per atom, showing a net positive (negative) parity. Blue bars show directly measured values, orange bars show the statistically inferred parent distribution, and red bars denote the parent distribution after adding simulated errors to compare to the raw data. C, Staggered magnetization Mn extracted from the measurement of GHZ populations for 20 atoms. The vertically split bars with different shading denote different occurrences of number of excitations.

**中文图注:** 图S6｜宇称与布居的推断。A，制备20原子GHZ后的构型直方图。空圈表示 |0⟩，实圈表示 |1⟩。蓝区标出很可能为单次探测误差的区域，因为这些构型在大正失谐下能量代价很高；红区为反铁磁序真正破坏的畴壁。除正确GHZ构型外，最常见14种构型都与单次探测误差一致。B，20原子体系在宇称振荡两时刻的激发数分布：上图每原子相位φ=0，净宇称正；下图φ=π/20，净宇称负。蓝柱为直接测量，橙柱为推断的母分布，红柱为对母分布加入模拟误差后的结果，以与原始数据比较。C，由20原子GHZ布居测量提取的交错磁化，不同深浅的竖向分段柱表示不同激发数的出现。

<a id="F011"></a>

<a id="C011"></a>

<a id="S280"></a>

### Fig. S7. 20 原子 GHZ 态的密度关联

**Placed near:** p.10 S200  
**Source:** p.12 C011 · F011

![Fig. S7](assets/F011.png)

**Original caption:** FIG. S7. Density-density correlations for a 20-atom GHZ state. A, We evaluate the correlation function $g^{(2)}(i,j)=\langle n_i n_j\rangle-\langle n_i\rangle\langle n_j\rangle$ and observe strong correlations of Rydberg excitations across the entire system. B, The density-density correlations over distance, given by $g^{(2)}(d)\propto\sum_i g^{(2)}(i,i+d)$ decay only very slowly throughout the array.

**中文图注:** 图S7｜20原子GHZ态的密度–密度关联。A，计算 g⁽²⁾(i,j)=⟨nᵢnⱼ⟩−⟨nᵢ⟩⟨nⱼ⟩，在整个体系观察到很强的里德堡激发关联。B，按距离求和的 g⁽²⁾(d)∝Σᵢg⁽²⁾(i,i+d) 在阵列内衰减很慢。

<a id="S208a"></a>

**Source:** p.10 S208a

**Original:** To properly infer the obtained fidelities, we account for these imperfections using the following procedure:

**中文:** 为正确推断保真度，采用如下流程计入探测不完美。

<a id="S208b"></a>

**Source:** p.10 S208b

**Original:** Coherences: The coherences are extracted from the amplitude of parity oscillations. Each point in the parity oscillation is analyzed from the measured distribution of the number of excitations in the system. We encode this measured probability distribution in the vector W, where Wn is the probability to observe exactly n excitations in the system (0 ≤n ≤N). The true probability distribution of excitation numbers, prior to the effect of detection errors, is denoted V. Detection errors transform this distribution according to a matrix M, where Mmn encodes the probability that a state with n excitations will be detected as having m excitations. Each matrix element is calculated using combinatoric arguments from the measured detection fidelities. We determine the true distribution V as the one that minimizes the cost function $|MV-W|^2$. ([Fig. S6B](#F010)). This procedure is similar to applying the inverse matrix $M^{-1}$ to the measured distribution W, but is more robust in the presence of statistical noise on the measured distribution. Error bars on the inferred values are evaluated by random sampling of detection fidelities, given our measured values and uncertainties.

**中文:** 相干度：由宇称振荡幅度提取。每个振荡采样点根据测得激发数分布分析。以向量W表示测量分布，Wₙ为恰观测到n个激发的概率（0≤n≤N），V为探测误差作用前的真实激发数分布。探测误差由矩阵M作用，Mₘₙ为实际n激发被读出为m激发的概率，各元由已测探测保真度和组合计数算出。寻找使‖MV−W‖²最小的V（[图S6B](#F010)）。这类似对W施加M⁻¹，但在统计噪声下更稳健。通过按已测值及不确定度随机抽样探测保真度，评估推断值误差棒。

<a id="S208c"></a>

<a id="S223"></a>

**Source:** p.10 / p.11 S208c

**Original:** Populations: We carry out a similar procedure for the population data; however, we are interested in assessing the probability of two particular target states, which are defined not only by their number of excitations but also by their staggered magnetizations $M_n=\sum_{i=1}^N(-1)^i\langle\sigma_z^{(i)}\rangle$. Our procedure therefore operates by grouping all possible microstates according to their common staggered magnetization and number of excitations ([Fig. S6C](#F010)). For N particles, there are in general $(N/2+1)^2$ such groups. As before, we denote the raw measured distribution with respect to these groups as W. We construct a detection error matrix M that redistributes populations between groups according to the measured detection error rates. We optimize over all possible true distributions to find the inferred distribution V that minimizes the cost function $|MV-W|^2$. Following this procedure, we sum the populations in the two groups that uniquely define the two target GHZ components with a staggered magnetization of ±N, and N/2 excitations.

**中文:** 布居：采取类似流程，但两个目标态不仅由激发数，还由交错磁化 Mₙ=Σᵢ(−1)ⁱ⟨σz⁽ⁱ⁾⟩ 定义。因此按共同激发数及交错磁化把所有微观构型分组（[图S6C](#F010)）。对N粒子一般有(N/2+1)²组。仍以W表示原始组分布，构造探测矩阵M，根据测得误判率在各组间重新分配概率。 在所有可能的真实分布上进行优化，寻找使‖MV−W‖²最小的推断分布V。随后将交错磁化±N、激发数N/2所唯一确定的两组概率相加，得到两个目标GHZ分量的总布居。

**解读**

设真实有 $n$ 个激发。漏判 $a$ 个 1、将 $b$ 个 0 错判成 1 时，读数为 $m=n-a+b$。在独立且同类误判概率相同的模型下，$a$ 与 $b$ 分别服从参数为 $(n,p(0|1))$ 和 $(N-n,p(1|0))$ 的二项分布。对所有满足该关系的 $a,b$ 求和，即得 $M_{mn}$。布居反演把奇、偶子格的激发数分别编码，两者等价于总激发数和交错磁化。正文用“最大似然估计”一词，补充段明确给出了平方残差目标。若存在相关误判或格点依赖的误判，需相应修改矩阵模型。

<a id="H008"></a>

#### Bounding the GHZ state coherence / 给出 GHZ 态相干度下界

**Source:** p.11 H008

**Original:** Bounding the GHZ state coherence

**中文:** 给出 GHZ 态相干度下界

<a id="S225"></a>

<a id="S230"></a>

**Source:** p.11 S225

**Original:** We expand an experimental GHZ-like density matrix in the following form 

<a id="E005"></a>

$$
\rho=\alpha_1|A_N\rangle\langle A_N|+\alpha_2|\overline A_N\rangle\langle\overline A_N|+\left(\beta|A_N\rangle\langle\overline A_N|+\beta^*|\overline A_N\rangle\langle A_N|\right)+\rho' \tag{1}
$$

 where $|A_N\rangle$= |0101 · · · ⟩ and $|\overline A_N\rangle$ = |1010 · · · ⟩ are the target GHZ components, αi characterizes the diagonal populations in these states ($0\leq\alpha_i\leq1$), β characterizes the off-diagonal coherence between these states ($0\leq|\beta|\leq1/2$), and ρ′ contains all other parts of the density matrix. The GHZ fidelity of state ρ is given by: 

<a id="E006"></a>

$$
\mathcal F=\langle\mathrm{GHZ}_N|\rho|\mathrm{GHZ}_N\rangle=\frac{\alpha_1+\alpha_2}{2}+\operatorname{Re}(\beta) \tag{2}
$$

**中文:** 将实验产生的类GHZ密度矩阵展开为如下形式。 

$$
\rho=\alpha_1|A_N\rangle\langle A_N|+\alpha_2|\overline A_N\rangle\langle\overline A_N|+\left(\beta|A_N\rangle\langle\overline A_N|+\beta^*|\overline A_N\rangle\langle A_N|\right)+\rho' \tag{1}
$$

 其中 |Aₙ⟩=|0101…⟩、|Āₙ⟩=|1010…⟩ 为目标GHZ分量；αᵢ为两态对角布居，0≤αᵢ≤1；β为两态间非对角相干度，0≤|β|≤1/2；ρ′包含密度矩阵其余部分。ρ的GHZ保真度如下。 

$$
\mathcal F=\langle\mathrm{GHZ}_N|\rho|\mathrm{GHZ}_N\rangle=\frac{\alpha_1+\alpha_2}{2}+\operatorname{Re}(\beta) \tag{2}
$$

**公式校核图**　[式(1)原图](assets/E005.png)（p.11 E005） · [式(2)原图](assets/E006.png)（p.11 E006）

<a id="S233"></a>

**Source:** p.11 S233

**Original:** To measure the coherence |β|, we implement a staggered magnetic field to which the target GHZ state is maximally sensitive: 

<a id="E007"></a>

$$
H_{\mathrm{st}}=\frac{\hbar\delta}{2}\sum_{i=1}^{N}(-1)^i\sigma_z^{(i)} \tag{3}
$$

**中文:** 为测量 |β|，施加目标GHZ态最敏感的交错磁场： 

$$
H_{\mathrm{st}}=\frac{\hbar\delta}{2}\sum_{i=1}^{N}(-1)^i\sigma_z^{(i)} \tag{3}
$$

**公式校核图**　[式(3)原图](assets/E007.png)（p.11 E007）

<a id="S243a"></a>

**Source:** p.11 S243a

**Original:** Applying Hst to the system for time T results in unitary phase accumulation $U(T)=\exp(-iH_{\rm st}T/\hbar)$. We then apply a unitary U to the system and measure in the computational basis. From repeated measurements, we calculate the expectation value of the global parity operator $\mathcal P=\prod_i\sigma_z^{(i)}$ as a function of the phase accumulation time T. Denote the time-dependent expectation value E(T), where −1 ≤E(T) ≤1.

**中文:** 施加 Hst 时间T，得到相位积累幺正 U(T)=exp(−iHstT/ℏ)。随后施加另一幺正U，在计算基测量，重复实验求全局宇称 P=∏ᵢσz⁽ⁱ⁾ 随相位积累时间T的期望值E(T)，其范围为−1至1。

<a id="S243c"></a>

**Source:** p.11 S243c

**Original:** We show that if E(T) has a frequency component that oscillates at a frequency of Nδ, then the amplitude of this frequency component sets a lower bound for |β|. Importantly, this holds for any unitary U used to detect the phase accumulation.

**中文:** 若E(T)包含频率Nδ的分量，该分量幅度便给出 |β| 的下界。此结论对任意用于探测相位的幺正U成立。

<a id="S243b"></a>

<a id="S247"></a>

<a id="S250"></a>

<a id="S251"></a>

**Source:** p.11 / p.12 S243b

**Original:** Proof: The expectation value E(T) can be written explicitly as the expectation value of the time-evolved observable $\mathcal P\to U^\dagger(T)U^\dagger\mathcal P U U(T)$. In particular, 

<a id="E008"></a>

$$
\begin{aligned}E(T)&=\operatorname{Tr}[\rho U^\dagger(T)U^\dagger\mathcal P U U(T)]\\&=\sum_n\langle n|\rho U^\dagger(T)U^\dagger\mathcal P U U(T)|n\rangle\end{aligned} \tag{4}
$$

 where |n⟩ labels all computational basis states. Since the phase accumulation Hamiltonian Hst is diagonal in the computational basis, the basis states |n⟩ are eigenvectors of U(T) with eigenvalues denoting the phase accumulation. Specifically, 

<a id="E009"></a>

$$
H_{\mathrm{st}}|n\rangle=\frac{\hbar\delta}{2}M_n|n\rangle\Rightarrow U(T)|n\rangle=e^{-i\delta T M_n/2}|n\rangle \tag{5}
$$

 where Mn is the staggered magnetization of state |n⟩ defined earlier. The staggered magnetization of the state $|A_N\rangle$ is maximal: $M_{A_N}=N$, and the staggered magnetization of $|\overline A_N\rangle$ is minimal: $M_{\overline A_N}=-N$. Note that all other computational basis states have strictly smaller staggered magnetizations. Inserting an identity operator in Eq. (4): 

<a id="E010"></a>

$$
\begin{aligned}E(T)&=\sum_{n,m}\langle n|\rho|m\rangle\langle m|U(T)^\dagger U^\dagger\mathcal P U U(T)|n\rangle\\&=\sum_{n,m}e^{-i\delta T(M_n-M_m)/2}\langle n|\rho|m\rangle\langle m|U^\dagger\mathcal P U|n\rangle\end{aligned} \tag{6}
$$

**中文:** 证明：E(T)可写为时间演化可观测量 U†(T)U†PUU(T) 的期望值，具体如下。 

$$
\begin{aligned}E(T)&=\operatorname{Tr}[\rho U^\dagger(T)U^\dagger\mathcal P U U(T)]\\&=\sum_n\langle n|\rho U^\dagger(T)U^\dagger\mathcal P U U(T)|n\rangle\end{aligned} \tag{4}
$$

 |n⟩ 遍历计算基。由于相位积累哈密顿量Hst在计算基对角，|n⟩ 也是U(T)本征矢，其本征值编码积累相位，具体如下。 

$$
H_{\mathrm{st}}|n\rangle=\frac{\hbar\delta}{2}M_n|n\rangle\Rightarrow U(T)|n\rangle=e^{-i\delta T M_n/2}|n\rangle \tag{5}
$$

 Mₙ是前面定义的 |n⟩ 的交错磁化。 |Aₙ⟩ 的交错磁化最大，为+N；|Āₙ⟩ 最小，为−N。其他计算基态的交错磁化绝对值都严格小于N。在式(4)插入单位算符，得到： 

$$
\begin{aligned}E(T)&=\sum_{n,m}\langle n|\rho|m\rangle\langle m|U(T)^\dagger U^\dagger\mathcal P U U(T)|n\rangle\\&=\sum_{n,m}e^{-i\delta T(M_n-M_m)/2}\langle n|\rho|m\rangle\langle m|U^\dagger\mathcal P U|n\rangle\end{aligned} \tag{6}
$$

**公式校核图**　[式(4)原图](assets/E008.png)（p.11 E008） · [式(5)原图](assets/E009.png)（p.11 E009） · [式(6)原图](assets/E010.png)（p.12 E010）

<a id="S256"></a>

**Source:** p.12 S256

**Original:** The highest frequency component comes from the states with maximally separated staggered magnetization, |n⟩= $|A_N\rangle$ and |m⟩= An . Separating out this frequency component as F(T), we obtain: 

<a id="E011"></a>

$$
\begin{aligned}F(T)&=2\operatorname{Re}\left[e^{-iN\delta T}\langle A_N|\rho|\overline A_N\rangle\langle\overline A_N|U^\dagger\mathcal P U|A_N\rangle\right]\\&=2\operatorname{Re}\left[\beta e^{-iN\delta T}\langle\overline A_N|U^\dagger\mathcal P U|A_N\rangle\right]\end{aligned} \tag{7}
$$

**中文:** 最高频率分量来自交错磁化相差最大的两态，即 |n⟩=|Aₙ⟩、|m⟩=|Āₙ⟩。将此频率分量记为F(T)，得到： 

$$
\begin{aligned}F(T)&=2\operatorname{Re}\left[e^{-iN\delta T}\langle A_N|\rho|\overline A_N\rangle\langle\overline A_N|U^\dagger\mathcal P U|A_N\rangle\right]\\&=2\operatorname{Re}\left[\beta e^{-iN\delta T}\langle\overline A_N|U^\dagger\mathcal P U|A_N\rangle\right]\end{aligned} \tag{7}
$$

**公式校核图**　[式(7)原图](assets/E011.png)（p.12 E011）

<a id="S261"></a>

**Source:** p.12 S261

**Original:** We note that the parity matrix element is bounded as $0\leq|\langle\overline A_N|U^\dagger\mathcal P U|A_N\rangle|\leq1$. Furthermore, the matrix element is real-valued and positive for the unitary U considered in the experiment. Fitting F(T) to an oscillation with amplitude C ≥0 and phase φ according to F(T) = C cos(NδT −φ), we produce our lower bound for the off-diagonal coherence β: 

<a id="E012"></a>

$$
|\beta|\geq C/2;\qquad \arg(\beta)=\phi \tag{8}
$$

**中文:** 宇称矩阵元的绝对值在0与1之间。对实验使用的U，该矩阵元还是正实数。将F(T)拟合为 Ccos(NδT−φ)，其中幅度C≥0、相位φ，便得到非对角相干度β的下界如下。 

$$
|\beta|\geq C/2;\qquad \arg(\beta)=\phi \tag{8}
$$

**公式校核图**　[式(8)原图](assets/E012.png)（p.12 E012）

**解读**

式(6)中，频率为 $\delta(M_n-M_m)/2$。只有两个目标态能达到 $|M_n-M_m|=2N$，其余密度矩阵元落在较低频率。令 $q=\langle\overline A_N|U^\dagger\mathcal P U|A_N\rangle$。由于 $\mathcal P$ 的算符范数为 1 且 $U$ 幺正，有 $|q|\leq1$，所以振幅 $C=2|\beta q|\leq2|\beta|$。这一步要求扫描积相时间时使用同一读出 $U$，且交错场确实给出式(3)的谱。拟合相位等于 $\arg\beta$ 还需要原文所用的 $q>0$ 实数约定。

<a id="H009"></a>

#### Parity detection / 宇称探测

**Source:** p.12 H009

**Original:** Parity detection

**中文:** 宇称探测

<a id="S264a"></a>

**Source:** p.12 S264a

**Original:** The ideal observable to measure GHZ phase is the parity $\mathcal P_x=\prod_i\sigma_x^{(i)}$ . However, the presence of Rydberg interactions and the Rydberg blockade prevents us from rotating all qubits such that we can measure in this basis. Instead, in this work we generate a unitary $U_x=\exp(-i\Omega t\sum_i\sigma_x^{(i)}/2-iH_{\mathrm{int}}t/\hbar)$ by resonantly driving all atoms in the presence of these interactions given by Hint for a fixed, optimized time ([Fig. S8](#F012)), and subsequently measure the parity $\mathcal P=\prod_i\sigma_z^{(i)}$ in the computational basis. The finite duration of the unitary Ux incurs a small amount of additional infidelity, owing both to dephasing and an additional laser scattering. However, we estimate that this effect should only lead to small losses in fidelity on the percent level.

**中文:** 测量GHZ相位的理想可观测量是 Pₓ=∏ᵢσₓ⁽ⁱ⁾。 但里德堡相互作用和阻塞使我们无法把所有量子比特旋转到这一测量基。因此，在相互作用存在时，对所有原子进行共振驱动，产生幺正操作 Uₓ=exp[−i(Ωt/2)Σᵢσₓ⁽ⁱ⁾−iHint t/ℏ]， 驱动持续一个固定、经优化的时间（[图S8](#F012)），随后在计算基测量宇称 P=∏ᵢσz⁽ⁱ⁾。 Uₓ的有限持续时间还会因退相位与额外激光散射造成少量保真度损失，估计仅在百分比量级。

<a id="F012"></a>

<a id="C012"></a>

<a id="S306"></a>

### Fig. S8. 宇称随分析脉冲时间的变化

**Placed near:** p.12 S264a  
**Source:** p.13 C012 · F012

![Fig. S8](assets/F012.png)

**Original caption:** FIG. S8. Parity signal measured as a function of the time the operation Ux is applied. The total time includes delays in the AOM response and the finite laser pulse rise time.

**中文图注:** 图S8｜宇称信号随Uₓ施加时间的变化。总时间包括AOM响应延迟和激光脉冲有限上升时间。

<a id="S264b"></a>

<a id="S282"></a>

**Source:** p.12 S264b

**Original:** While it is not obvious that the parity observable used here is suitable, we can understand the parity oscillations in the picture of weakly interacting spin-1 particles defined on dimers of neighboring pairs of sites. For two adjacent sites, we can define eigenstates of a spin-1 Sz operator as |◦•⟩= |−⟩, |◦◦⟩= |0⟩, and |•◦⟩= |+⟩. In this notation, the antiferromagnetic GHZ state we prepare is given by a ferromagnetic GHZ state in the spin-1 basis: 

<a id="E013"></a>

$$
|\mathrm{GHZ}_N\rangle=\frac{1}{\sqrt2}\left(|+++\cdots\rangle+|---\cdots\rangle\right) \tag{9}
$$

 We must express all operations on the GHZ state in this new notation. In particular, the transverse field of the form $\hbar\Omega/2\sum_i\sigma_x^{(i)}$ applied to individual atoms gets transformed to an operation $\hbar\Omega/\sqrt{2}\sum_jS_x^{(j)}$ on all dimers. Furthermore, the staggered field $\hbar\delta/2\sum_i(-1)^i\sigma_z^{(i)}$ we apply to individual atoms to rotate the GHZ phase is equivalent to an operation of the form $\hbar\delta\sum_j S_z^{(j)}$ acting on individual dimers.

**中文:** 这种宇称观测量为何适用，可用相邻原子成对构成的弱相互作用自旋1粒子图像理解。定义自旋1算符Sz的本征态 |○●⟩=|−⟩、|○○⟩=|0⟩、|●○⟩=|+⟩。于是所制备的反铁磁GHZ态，在自旋1基中可写为铁磁GHZ态： 

$$
|\mathrm{GHZ}_N\rangle=\frac{1}{\sqrt2}\left(|+++\cdots\rangle+|---\cdots\rangle\right) \tag{9}
$$

 将GHZ态上的所有操作改写到这一表示中：单原子横场(ℏΩ/2)Σᵢσₓ⁽ⁱ⁾，变成对所有二聚体的(ℏΩ/√2)ΣⱼSₓ⁽ʲ⁾。 用于旋转GHZ相位的单原子交错场(ℏδ/2)Σᵢ(−1)ⁱσz⁽ⁱ⁾，等价于各二聚体上的ℏδΣⱼSz⁽ʲ⁾。

**公式校核图**　[式(9)原图](assets/E013.png)（p.12 E013）

<a id="S282b"></a>

<a id="S292"></a>

**Source:** p.12 S282b

**Original:** The parity operator in the single-qubit basis $\mathcal P=\prod_i \sigma_z^{(i)}$ can be transformed into the dimer basis as 

<a id="E014"></a>

$$
\mathcal P=\prod_j\left(-|+\rangle\langle+|_j-|-\rangle\langle-|_j+|0\rangle\langle0|_j\right) \tag{10}
$$

 by noting that the three dimer states are eigenstates of P, i.e. P |±⟩= −|±⟩ and P |0⟩= |0⟩.

**中文:** 单比特基中的宇称 P=∏ᵢσz⁽ⁱ⁾，在二聚体基中改写如下。 

$$
\mathcal P=\prod_j\left(-|+\rangle\langle+|_j-|-\rangle\langle-|_j+|0\rangle\langle0|_j\right) \tag{10}
$$

 因为二聚体三态是宇称本征态：P|±⟩=−|±⟩、P|0⟩=|0⟩。

**公式校核图**　[式(10)原图](assets/E014.png)（p.12 E014）

<a id="S292b"></a>

<a id="S298"></a>

**Source:** p.12 / p.13 S292b

**Original:** Assuming we begin from a GHZ state, applying a rotation on all dimers for a duration given by $\Omega t=\pi/\sqrt2$ saturates the difference in P between GHZ states of opposite phase. This shows that such a protocol would be optimal if the dimer approximation were exact. However, interactions between dimers cannot be neglected. In particular, the Rydberg blockade suppresses configurations of the form |· · · −+ · · · ⟩ owing to the strong nearest-neighbor interaction V , and neighboring dimers of the same type such as |· · · ± ± · · · ⟩ have a weak interaction given by the next-to-nearest neighbor interaction strength $V_2=V/2^6$. We can thus express the interactions in the system as 

<a id="E015"></a>

$$
\begin{aligned}\frac{H_{\mathrm{int}}}{\hbar}={}&\sum_{j=1}^{N/2-1} V_2|+\rangle\langle+|_j|+\rangle\langle+|_{j+1}+V_2|-\rangle\langle-|_j|-\rangle\langle-|_{j+1}\\&+V|-\rangle\langle-|_j|+\rangle\langle+|_{j+1}\end{aligned} \tag{11}
$$

 An exact simulation of the dimer rotation under the interaction Hamiltonian (11) shows that both these interaction effects reduce the parity contrast by a small amount. In the recently discussed context of quantum many-body scars [20, 32, 53, 54], these effects of residual interactions lead of small deviations from a stable periodic trajectory through phase space.

**中文:** 若从GHZ态出发，对全部二聚体旋转Ωt=π/√2， 便使相反相位GHZ态之间的宇称差达到最大。若二聚体近似完全准确，该协议就是最优的。然而二聚体之间相互作用不可忽略：强最近邻相互作用V造成阻塞，压制 |…−+…⟩ 构型；相同类型的相邻二聚体 |…±±…⟩ 有较弱次近邻相互作用 V₂=V/2⁶。因此系统相互作用可表示为下式。 

$$
\begin{aligned}\frac{H_{\mathrm{int}}}{\hbar}={}&\sum_{j=1}^{N/2-1} V_2|+\rangle\langle+|_j|+\rangle\langle+|_{j+1}+V_2|-\rangle\langle-|_j|-\rangle\langle-|_{j+1}\\&+V|-\rangle\langle-|_j|+\rangle\langle+|_{j+1}\end{aligned} \tag{11}
$$

 对式(11)相互作用哈密顿量下二聚体旋转的精确模拟表明，这两种效应都会小幅降低宇称对比度。在近期量子多体疤痕的讨论框架中[20,32,53,54]，这些残余相互作用使系统略微偏离相空间中稳定的周期轨道。

**公式校核图**　[式(11)原图](assets/E015.png)（p.12 E015）

**解读**

阻塞截去二聚体的 $|11\rangle$ 后，$|10\rangle,|00\rangle,|01\rangle$ 构成有效自旋 1。横场在其中把 $|00\rangle$ 分别耦合到两个单激发态，投影后得到 $(\hbar\Omega/\sqrt2)S_x$。理想独立二聚体的最佳读出依赖这三态模型。跨二聚体的阻塞和 $V_2=V/64$ 残余相互作用降低转换对比度，因此文中把读出幅度用于相干度下界。

<a id="H010"></a>

#### Staggered field calibration / 交错场标定

**Source:** p.13 H010

**Original:** Staggered field calibration

**中文:** 交错场标定

<a id="S309"></a>

**Source:** p.13 S309

**Original:** To apply the staggered field (3), we address each of the even sites in the array with a focused off-resonant laser beam at 420 nm. However, the unitary in question requires a staggered field with opposite sign on every site. We compensate for the missing acquired phase on the sites in between the addressed ones by shifting the phase of the Rydberg laser, through a change in phase of the radio-frequency drive of the AOM. The intensity of each addressing beam is measured by applying a spin-echo sequence with an addressing pulse of variable duration to determine the light shift on the Rydberg transition. We correct for inhomogeneous intensities so that all atoms are subject to the same light shift.

**中文:** 为施加式(3)的交错场，用420 nm失谐聚焦激光照射每个偶数格点。目标幺正要求各格点符号交替；通过改变AOM射频驱动的相位，调整里德堡激光相位，补偿未寻址格点缺少的积累相位。用含不同时长寻址脉冲的自旋回波序列测各光束强度，以确定里德堡跃迁光移；校正强度不均匀，使各原子光移一致。

<a id="S310"></a>

**Source:** p.13 S310

**Original:** We measure and calibrate the staggered field by measuring the effect of the field on each atom individually. To do so, we alternately rearrange the atoms to form different subsets of the 20-atom system that are sufficiently far apart to avoid interactions between them. In this configuration, every atom is then subject to a π/2 rotation about the x-axis, followed by the staggered field for variable duration, then a π/2 rotation about the y-axis, to distinguish positive from negative phase evolution. With an additional π rotation about the y-axis, we perform a spin echo to mitigate effects of dephasing. The outcome of this protocol is shown in [Fig. S9](#F013) and demonstrates the implementation of the staggered magnetic field. By switching the local addressing beams to the opposite set of alternating sites, we switch the sign of the staggered field, enabling the measurement of both positive and negative phase accumulation.

**中文:** 通过逐原子测量标定交错场。交替重排原子，形成20原子系统的不同子集，使它们足够远而不相互作用。依次施加x轴π/2旋转、持续时间可变的交错场、y轴π/2旋转，以区分正负相位演化。再加y轴π旋转形成自旋回波，减轻退相位。[图S9](#F013)验证了交错磁场实现。将局域寻址光切换到另一组交替格点，可反转交错场符号，测量正负相位积累。

<a id="F013"></a>

<a id="C013"></a>

<a id="S318"></a>

### Fig. S9. 逐原子交错相位标定

**Placed near:** p.13 S310  
**Source:** p.13 C013 · F013

![Fig. S9](assets/F013.png)

**Original caption:** FIG. S9. Phase accumulation measured on an array of 20 sites. The left panel demonstrates application of a negative staggered field by applying local addressing beams on the odd sites in the array. The right panel shows a positive staggered field by instead applying local addressing beams on the even sites in the array. Phase is accumulated on each site at a rate of 2π × 3.8 MHz.

**中文图注:** 图S9｜20格点阵列的相位积累。左侧通过寻址奇数格点施加负交错场；右侧改为寻址偶数格点，实现正交错场。每个格点相位积累速率为2π×3.8 MHz。

<a id="H011"></a>

#### Measured GHZ fidelities / 测得的 GHZ 保真度

**Source:** p.13 H011

**Original:** Measured GHZ fidelities

**中文:** 测得的 GHZ 保真度

<a id="S320"></a>

**Source:** p.13 S320

**Original:** For each system size N, we measure the GHZ populations and the GHZ coherence by parity oscillations (Figs. 2, 3 of the main text). From the raw measurements, we infer the true GHZ fidelity using the maximum likelihood procedure discussed in Section “Accounting for detection imperfections”. All measured values are shown in [table S1](#T001). Error bars on raw populations represent a 68% confidence interval for the measured value. Error bars on the raw coherences are fit uncertainties from the parity oscillations. Error bars on the inferred values include propagation of the uncertainty in the estimation of the detection fidelities.

**中文:** 对每个N，测量GHZ布居及由宇称振荡给出的相干度（正文[图2](#F002)、3）。按“计入探测不完美”一节的最大似然流程，从原始测量推断真实GHZ保真度。[表S1](#T001)列出全部值。原始布居误差棒为68%置信区间；原始相干度误差棒为宇称振荡拟合不确定度；推断值误差还传播了探测保真度估计的不确定度。

<a id="H012"></a>

#### Experimental Imperfections / 实验误差来源

**Source:** p.13 H012

**Original:** Experimental Imperfections

**中文:** 实验误差来源

<a id="S322"></a>

**Source:** p.13 S322

**Original:** We identify a number of experimental imperfections that to varying degrees can limit the coherent control of our atomic system.

**中文:** 我们确定了若干实验不完美，它们在不同程度上限制原子体系的相干控制。

<a id="S323"></a>

**Source:** p.13 S323

**Original:** 1. Atomic temperature: The atom temperature of ∼10 μK leads to fluctuating Doppler shifts in the addressing lasers of order ∼2π ×43 kHz, as well as fluctuations in atomic position that leads to variation in Rydberg interactions strengths. These fluctuations are included in the simulations shown in the main text [Fig. 3](#F003). These effects can be dramatically reduced by improved atomic cooling, most notably by sideband cooling within the optical tweezers to the motional ground state [51, 52].

**中文:** 1. 原子温度：约10 μK温度导致寻址激光约2π×43 kHz的随机多普勒频移，以及改变里德堡相互作用强度的位置涨落。正文[图3](#F003)模拟已计入这些涨落。改善冷却，尤其在光镊中通过边带冷却达到运动基态，可显著降低这些影响[51,52]。

<a id="S327"></a>

**Source:** p.14 S327

**Original:** 2. Laser scattering: The two-photon excitation scheme to our chosen Rydberg state leads to offresonant scattering from the intermediate state, 6P3/2. This scattering rate has a timescale of 50 −100µs for the two laser fields, and can be reduced by higher laser powers and further detuning from the intermediate state.

**中文:** 2. 激光散射：所选里德堡态的双光子激发方案会产生来自中间态6P₃/₂的非共振散射。两束激光对应的散射时间尺度为50–100 μs；提高激光功率并进一步增大相对中间态的失谐，可降低散射。

<a id="S328"></a>

**Source:** p.14 S328

**Original:** 3. Rydberg state lifetime: The 70S Rydberg state has an estimated lifetime of 150 μs [55], limited both by radiative decay and blackbody-stimulated transitions. This effect could be mitigated by selecting a higher Rydberg state with a longer lifetime or by cryogenic cooling of the blackbody environment.

**中文:** 3. 里德堡态寿命：70S态估计寿命150 μs[55]，同时受辐射衰减及黑体诱导跃迁限制。可选择寿命更长的高里德堡态，或低温冷却黑体环境来缓解。

<a id="S329"></a>

**Source:** p.14 S329

**Original:** Additional error sources that may limit our coherence properties include laser phase noise, which can be mitigated by better laser sources and stabilization schemes, and fluctuations in local addressing beam intensities and positions, which can be addressed by active feedback on the beam positions and improved thermal and mechanical stability of the setup. Simulations predict that we could go beyond the system sizes studied here. While GHZ states of N = 24 could be within reach with current parameters, generation of even larger GHZ states should be feasible with the additional technical improvements discussed above.

**中文:** 其他可能限制相干性的误差包括激光相位噪声，可通过更好的激光源和稳频方案改善；以及局域寻址光强度、位置涨落，可通过光束位置主动反馈和提升热学、机械稳定性来减轻。模拟预测可超过本文研究尺寸：当前参数有望达到N=24，更大GHZ态则可能需要上述技术改进。

<a id="H013"></a>

### GROUND-STATE QUBIT ENCODING / 基态量子比特编码

**Source:** p.14 H013

**Original:** GROUND-STATE QUBIT ENCODING

**中文:** 基态量子比特编码

<a id="S331"></a>

<a id="S332"></a>

**Source:** p.14 S331

**Original:** The GHZ state parity could be more easily detected and manipulated if the qubits were encoded in a basis of hyperfine sublevels of the electronic ground state. In particular, one can consider two alternative qubit states $|\tilde0\rangle=|5S_{1/2},F=1,m_F=-1\rangle$ and $|\tilde1\rangle=|5S_{1/2},F=2,m_F=-2\rangle$ . Rotations between these states are possible through stimulated Raman transitions or microwave driving, and the interactions are introduced by coupling |˜1⟩ to a Rydberg level |r⟩. This type of hyperfine encoding has been employed in multiple experiments with cold Rydberg atoms [22, 23, 33]. To prepare GHZ states in this basis, all atoms can be initialized in |˜1⟩ and the system transferred to the state |˜1r˜1r · · · ⟩+|r˜1r˜1 · · · ⟩ using the method described in this work. A ground-state qubit π pulse followed by a π pulse on the Rydberg transition transforms the state into |˜0˜1˜0˜1 · · · ⟩+ |˜1˜0˜1˜0 · · · ⟩, enabling the long-lived storage of entanglement. Additionally, local qubit rotations can flip the state of every other site to prepare the canonical form of the GHZ state, |˜0˜0˜0 · · · ⟩+ |˜1˜1˜1 · · · ⟩, which can achieve entanglement-enhanced metrological sensitivity to homogeneous external fields [2]. Incorporating this type of hyperfine qubit encoding with Rydberg qubit control will be important for realizing quantum gates and deeper quantum circuits in future experiments.

**中文:** 若量子比特编码于电子基态的超精细子能级，GHZ宇称可更容易检测和操控。可取 |0̃⟩=|5S₁/₂,F=1,mF=−1⟩、|1̃⟩=|5S₁/₂,F=2,mF=−2⟩。通过受激拉曼跃迁或微波驱动实现旋转，以 |1̃⟩ 耦合至里德堡态 |r⟩ 引入相互作用。此类编码已用于多项冷里德堡原子实验[22,23,33]。制备时先将所有原子初始化为 |1̃⟩，再转为 |1̃r1̃r…⟩+|r1̃r1̃…⟩， 这一转移使用本文所述的方法。接着施加基态比特π脉冲，再施加里德堡跃迁π脉冲，将状态变为 |0̃1̃0̃1̃…⟩+|1̃0̃1̃0̃…⟩，实现纠缠的长时间存储。进一步对隔一个格点做局域翻转，便得到标准GHZ形式 |0̃0̃0̃…⟩+|1̃1̃1̃…⟩，可提高对均匀外场的计量灵敏度[2]。将超精细编码与里德堡控制结合，对未来实现量子门与更深量子电路具有重要意义。

**解读**

文中的两次 $\pi$ 脉冲先把 $\tilde 1$ 交换为 $\tilde 0$，再把 $r$ 映射至 $\tilde 1$。要保留叠加，相位与脉冲误差都需受控。这里描述的是把纠缠转存至长寿命超精细态的方案，正文实验的数据对应基态与里德堡态编码。

<a id="R003a"></a>

**Source:** p.14 R003a

**Original:** ∗These authors contributed equally to this work † To whom correspondence should be addressed; E-mail: lukin@physics.harvard.edu

**中文:** ∗ 这些作者对本工作贡献相同。† 通讯作者。电子邮件：lukin@physics.harvard.edu。

<a id="R003"></a>

### 补充参考文献 / Supplementary references

**Source:** p.14 R003

**Original:** [36] H. Levine, et al., Phys. Rev. Lett. 121, 123603 (2018).

[37] S. Montangero, T. Calarco, R. Fazio, Phys. Rev. Lett. 99, 170501 (2007).

[38] C. Brif, R. Chakrabarti, H. Rabitz, New J. Phys. 12, 075008 (2010).

[39] J. Cui, F. Mintert, New J. Phys. 17, 093014 (2015).

[40] C. P. Koch, J. Phys.: Condens. Matter 28, 213001 (2016).

[41] P. Doria, T. Calarco, S. Montangero, Phys. Rev. Lett. 106, 190501 (2011).

[42] S. J. Glaser, et al., Eur. Phys. J. D 69, 279 (2015).

[43] I. Brouzos, et al., Phys. Rev. A 92, 062110 (2015).

[44] S. Lloyd, S. Montangero, Phys. Rev. Lett. 113, 010502 (2014).

[45] S. van Frank, et al., Scientific Reports 6, 34187 (2016).

[46] M. M. Müller, et al., Phys. Rev. A 87, 053412 (2013).

[47] T. Caneva, et al., Phys. Rev. Lett. 103, 240501 (2009).

[48] T. Caneva, T. Calarco, R. Fazio, G. E. Santoro, S. Montangero, Phys. Rev. A 84, 012312 (2011).

[49] J. Cui, R. van Bijnen, T. Pohl, S. Montangero, T. Calarco, Quantum Sci. Technol. 2, 035006 (2017).

[50] J. A. Nelder, R. Mead, Comput J 7, 308 (1965).

[51] A. M. Kaufman, B. J. Lester, C. A. Regal, Phys. Rev. X 2, 041014 (2012).

[52] J. D. Thompson, T. G. Tiecke, A. S. Zibrov, V. Vuletic, M. D. Lukin, Phys. Rev. Lett. 110, 133001 (2013).

[53] V. Khemani, C. R. Laumann, A. Chandran, Phys. Rev. B 99, 161101 (2019).

**中文:** 书目条目保留原文编号、作者、期刊、卷页和年份。

<a id="R004"></a>

**Source:** p.15 R004

**Original:** [54] W. W. Ho, S. Choi, H. Pichler, M. D. Lukin, Phys. Rev. Lett. 122, 040603 (2019).

[55] I. I. Beterov, I. I. Ryabtsev, D. B. Tretyakov, V. M. Entin, Phys. Rev. A 79, 052504 (2009).

**中文:** 书目条目保留原文编号、作者、期刊、卷页和年份。

## 术语表

| English | 中文 |
|---|---|
| Rydberg blockade | 里德堡阻塞 |
| detuning / light shift | 失谐 / 光移 |
| energy gap / ground-state manifold | 能隙 / 基态流形 |
| population / coherence | 布居 / 相干度 |
| staggered field / staggered magnetization | 交错场 / 交错磁化 |
| parity oscillation | 宇称振荡 |
| genuine multipartite entanglement | 真正多体纠缠 |
| diabatic transition | 非绝热跃迁 |
| open-loop / closed-loop optimization | 开环 / 闭环优化 |
| dephasing / decoherence | 退相位 / 退相干 |
| ground-state hyperfine encoding | 基态超精细编码 |

## 阅读提示

实验主张可由 [图 1](#F001) 的能谱工程、[图 2](#F002) 的布居和相干读出及 [表 S1](#T001) 的分尺寸结果逐项核对。相干下界的推导位于 [p.11–12](#H008)。引用 20 原子结果时应标明探测误差修正及保真度下界的口径。
