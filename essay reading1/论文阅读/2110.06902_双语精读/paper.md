# 利用离子实跃迁控制碱土类原子光镊阵列中的里德堡激发

**Controlling Rydberg excitations using ion core transitions in alkaline earth atom tweezer arrays**

Alex P. Burgers, Shuo Ma, Sam Saskin, Jack Wilson, Miguel A. Alarcón, Chris H. Greene, Jeff D. Thompson.

来源：用户提供的 arXiv:2110.06902v1，2021-10-13，共10页（正文与文献p.1–6，补充材料p.7–10）。以此版本为翻译依据。机构：Princeton University电气与计算机工程系、物理系；Purdue University物理与天文学系及量子科学与工程研究所。通讯邮箱：jdthompson@princeton.edu。

阅读方式：下方每段按“英文原文—中文翻译—解读”对齐。页码始终指PDF物理页码，补充材料印刷页码另从1开始。解读为阅读者分析；不属于作者原文。复杂公式用原PDF高清裁图保存。文献编号保留作者原有编号，新增相关工作位于文末。

[详细分析](#analysis) · [补充材料](#page7) · [相关工作](analysis.md) · [源PDF](source.pdf) · [三栏阅读版](reader.html)

## 页码索引

[p.1 摘要与引言](#page1) · [p.2 理论与资源标度](#page2) · [p.3 光谱和单原子实验](#page3) · [p.4 双原子实验与卫星谱线](#page4) · [p.5 结论、致谢](#page5) · [p.7 补充材料：MQDT](#page7) · [p.8 MQDT限制与保真度测量](#page8) · [p.9 补充材料：动力学模拟](#page9) · [p.10 探测映射和经验修正](#page10)

<a id="page1"></a>

## p.1 · 摘要与引言

<a id="S001"></a>

**Source:** p.1 S001

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** Scalable, local control over gate operations is an outstanding challenge in the field of quantum computing and programmable quantum simulation with Rydberg atom arrays. One approach is to use a global field to excite atoms to the Rydberg state, and tune individual atoms in and out of resonance via local light shifts. In this work, we point out that photon scattering errors from light shifts can be significantly reduced if the light shift is applied to the Rydberg state instead of the ground state, which can be realized in Rydberg states of alkaline earth atoms using optical transitions in the ion core. As a proof-of-concept, we experimentally demonstrate global control of Rydberg excitations in a Yb optical tweezer array via light shifts induced by a laser tuned near the Yb+ 6s →6p1/2 transition. We also perform detailed spectroscopy of the induced light shift and scattering rates of the 6sns 3S1 Rydberg states and reveal the existence of satellite lines where losses from autoionization are strongly suppressed. This work can be readily extended to implement local gate operations in Rydberg atom arrays. | **中文:** 在基于里德堡原子阵列的量子计算与可编程量子模拟领域，实现可扩展的局域门操作控制仍是一项突出挑战。一种方案是使用全局场将原子激发至里德堡态，再通过局域光移使各个原子进入或离开共振。本文指出，如果将光移施加于里德堡态而非基态，就能显著降低光移引起的光子散射误差；对于碱土类原子的里德堡态，可以利用离子实的光学跃迁实现这一点。作为概念验证，我们利用调谐到 Yb⁺ 6s → 6p₁/₂ 跃迁附近的激光所产生的光移，在 Yb 光镊阵列中实验演示了里德堡激发的全局控制。我们还对 6sns ³S₁ 里德堡态的光移和散射率进行了详细光谱测量，发现了自电离损耗受到强烈抑制的卫星谱线。本工作可进一步扩展，以实现里德堡原子阵列中的局域门操作。 | 摘要提出两项收益：移动里德堡能级降低寻址散射；利用卫星线进一步降低自电离。第一项是普适控制策略，第二项依赖双电子光谱。实验对象是¹⁷⁴Yb，不能直接当作¹⁷¹Yb核自旋量子门的实现。 |

<a id="S002"></a>

**Source:** p.1 S002

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** Neutral atoms trapped in reconfigurable optical tweezer arrays are a leading platform for quantum computation and quantum simulation. Key features of this approach are bottom-up control afforded by optical tweezer technology [1–3] and strong, controllable interactions via Rydberg excitations [4, 5]. In recent years, this platform has been used to microscopically probe the properties and dynamics of quantum phase transitions [6–9], to generate and probe large-scale entangled states [10, 11], and implement high-fidelity gate operations in multi-qubit arrays [12–14]. | **中文:** 囚禁于可重构光镊阵列中的中性原子，是量子计算和量子模拟的主要平台之一。这种方案的关键特点包括光镊技术提供的自下而上的控制能力 [1–3]，以及通过里德堡激发实现的强且可控的相互作用 [4,5]。近年来，该平台已被用于从微观尺度探测量子相变的性质与动力学 [6–9]，制备和探测大规模纠缠态 [10,11]，并在多量子比特阵列中实现高保真门操作 [12–14]。 | 先区分两种工具：光镊负责原子的空间定位；里德堡激发提供原子之间强相互作用。本文解决的是“哪些原子参与激发”的选择问题。 |

<a id="S003"></a>

**Source:** p.1 S003

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** An outstanding challenge in the field of Rydberg atom arrays is scalable, local addressing of gate operations, especially for multi-qubit gates involving excitation to the Rydberg state. Generating rapidly switchable, reconfigurable and focused Rydberg excitation beams across an atomic array is demanding for optical modulators, as the intensity, pointing and frequency of these beams must be tightly regulated [15]. This challenge is exacerbated for the wavelengths needed for single-photon Rydberg excitation (near or below 300 nm [14, 16, 17]), for which very few optical materials are transparent. | **中文:** 里德堡原子阵列领域的一项突出挑战，是对门操作进行可扩展的局域寻址，尤其是涉及里德堡激发的多量子比特门。在整个原子阵列上产生可快速开关、可重构且聚焦的里德堡激发光束，对光学调制器要求很高，因为这些光束的强度、指向和频率都必须受到严格控制 [15]。单光子里德堡激发所需的波长接近或短于 300 nm [14,16,17]，能在该波段透光的光学材料很少，使这一挑战更加严峻。 | 深紫外光束若逐点寻址，需要同时控制功率、位置、频率；全局激发加局域失谐，把较复杂的激发光路与空间选择分开。 |

<a id="S004"></a><a id="S005"></a>

**Source:** p.1 S004 / p.1 S005

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** An alternative approach is to apply local light shifts using non-resonant control beams, to tune the ground to Rydberg (&#124;g⟩→&#124;r⟩) transition on individual sites out of resonance with a global Rydberg excitation beam (Fig. 1a). In addition to relaxing the stability requirements for the addressing beam, this approach also readily scales to parallel gate implementation [12], an important consideration for fault-tolerant quantum computing [18]. Local control with light shifts has been demonstrated with Rydberg tweezer arrays [10, 19, 20], and with microwave transitions in optical lattices [21, 22]. In the particular case of implementing Rydberg blockade gates on qubits encoded in hyperfine atomic levels, the local light shift determines which atoms participate in the gate, and which are spectators [19]. To avoid spurious interactions with spectator atoms, the magnitude of the light shift must be much larger than the global Rydberg Rabi frequency. At the same time, photon scattering from local addressing beams must be suppressed to avoid gate errors. Consequently, to achieve high-fidelity operation these conditions must be balanced, requiring both a large detuning and large intensity of the control beam. | **中文:** 另一种方案是利用非共振控制光束施加局域光移，使各个格点的基态到里德堡态跃迁（&#124;g⟩ → &#124;r⟩）相对于全局里德堡激发光束失谐（图1a）。除降低寻址光束的稳定性要求外，这种方案也容易扩展到并行门操作 [12]，而并行性是容错量子计算的重要考虑因素 [18]。利用光移进行局域控制，已在里德堡光镊阵列 [10,19,20] 和光晶格中的微波跃迁 [21,22] 上得到演示。特别是，当量子比特编码在原子的超精细能级中并实施里德堡阻塞门时，局域光移决定了哪些原子参与门操作，哪些是旁观原子 [19]。为避免旁观原子产生非预期相互作用，光移幅度必须远大于全局里德堡拉比频率。同时，还必须抑制局域寻址光束引起的光子散射，以免产生门误差。因此，要实现高保真操作，就必须平衡这两个条件，从而需要较大的控制光失谐和较高的控制光强。 | 控制光照到的旁观原子被移出共振；未照到的目标原子仍可参与全局门。因此，本文控制光在基本示意中充当“禁止激发”的开关。<br><br>大光移抑制非目标激发，但传统方案中基态一直有布居，控制光也就一直可能散射。这是理论比较的出发点。 |

<a id="F001"></a>

### 图1：方案、能级和开关演示

**Source:** p.2 F001；Placed near: p.1 S004 / p.1 S005

![图1：方案、能级和开关演示](assets/F001.png)

**Original caption:** FIG. 1. (a) In the conventional approach to local control with light shifts, the |g⟩→|r⟩transition is detuned via a shift on |g⟩ generated by driving the |g⟩→|e⟩transition, using a control field with Rabi frequency Ωc and detuning ∆. |e⟩is an excited state with linewidth Γ. A second ground state |g′⟩ used to encode a qubit will typically also experience a light shift. (b) In the approach presented here, the light shift is generated with a control field tuned near a transition from |r⟩to another highly excited state, |r′⟩ , which leaves the ground states unshifted. (c) Levels in 174Yb relevant to this work: |g⟩= 1S0 is coupled to the Rydberg state |r⟩= 6sns 3S1 by a two-photon transition through 3P1 with intermediate detuning ∆T P = 40 MHz. The control field drives the 6sns →6p1/2ns transition. (d) Schematic of the experiment, indicating the propagation direction and polarization of the driving fields shown in (c). The Rydberg and control beams are focused to approximately 15 μm 1/e2 radius at the position of the atoms. (e) Rabi oscillations between |g⟩and |r⟩(black) are suppressed by the addition of increasing control beam intensities (black to blue: Ic = 0, 15, 90, 600 W/cm2). The solid lines show the result of a numerical simulation.

**中文图注／公式说明:** (a)传统光移局域控制方案：以拉比频率Ω_c、失谐Δ的控制光驱动|g⟩→|e⟩，移动|g⟩，从而使|g⟩→|r⟩失谐。激发态|e⟩线宽为Γ。用于编码量子比特的第二个基态|g′⟩通常也会受到光移。(b)本文方案：控制光调谐至|r⟩通向另一个高激发态|r′⟩的跃迁附近，使基态不发生位移。(c)相关¹⁷⁴Yb能级：|g⟩=¹S₀经由³P₁，以双光子过程耦合至|r⟩=6sns ³S₁，中间态失谐Δ_TP=40 MHz。控制场驱动6sns→6p₁/₂ns跃迁。(d)实验示意，展示(c)中光场的传播方向和偏振；在原子位置，里德堡光和控制光的1/e²半径均约15 μm。(e)增加控制光强抑制|g⟩与|r⟩之间的拉比振荡。由黑至蓝：I_c=0、15、90、600 W/cm²。实线为数值模拟。

<a id="S006"></a>

**Source:** p.1 S006

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** In this Letter, we point out that the scattering error can be significantly reduced if the control beam only couples to the Rydberg state, &#124;r⟩(Fig. 1b). In this case, the scattering errors occur primarily from &#124;r⟩, but the population of this state is suppressed for atoms illuminated by the control beam, which remain in the ground state. As a consequence, the control beam can be operated at much smaller detunings and lower powers. | **中文:** 本文指出，如果控制光束只耦合到里德堡态 &#124;r⟩（图1b），散射误差就能显著减小。在这种情况下，散射误差主要发生于 &#124;r⟩，但对于被控制光照射的原子，该态的布居受到抑制，原子保持在基态。因此，控制光束可以在小得多的失谐和低得多的功率下工作。 | 关键多出一个小因子P_r：只有旁观原子那一点被非共振激发的里德堡布居，才容易被控制光散射。它仍有虚激发和残余布居，并非完全没有光作用。 |

<a id="S007"></a>

**Source:** p.1 S007

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** Unfortunately, in alkali atoms such as Rb and Cs, there are no strong optical transitions connected to &#124;r⟩. In alkaline earth atoms (AEAs) with two valence electrons, the situation is different: the Rydberg electron orbits an optically active ion core, which has strong, allowed transitions. The far off-resonance polarizability of these transitions has been used for trapping Yb [23] and Sr [24] Rydberg atoms, while the short lifetime (via autoionization decay) of core excited states has been used for efficient state detection in Sr atomic gases [25] and tweezer arrays [14]. | **中文:** 遗憾的是，在 Rb 和 Cs 等碱金属原子中，没有与 &#124;r⟩ 相连的强光学跃迁。对于具有两个价电子的碱土类原子（AEA），情况不同：里德堡电子绕一个具有光学活性的离子实运动，而这个离子实具有强的允许跃迁。人们已利用这些跃迁的远失谐极化率来囚禁 Yb [23] 和 Sr [24] 的里德堡原子；离子实激发态通过自电离衰变而具有的短寿命，则被用于 Sr 原子气体 [25] 和光镊阵列 [14] 的高效态探测。 | Yb是类碱土原子。一个价电子到高n轨道后，剩余的6s电子构成可光学激发的Yb⁺离子实。吸收369 nm光主要激发离子实；外层电子仍参与态结构与自电离。 |

<a id="S008"></a><a id="S009"></a>

**Source:** p.1 S008 / p.2 S009

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** In this work, we explore the use of these ion core transitions to control Rydberg excitations in Yb (Fig. 1). We first quantify the control field intensity Ic needed to realize locally addressed operations with an error rate ε by shifting the ground states or the Rydberg states, and find that scaling is improved from Ic ∝1/ε3 to Ic ∝1/ε2 in the latter case. We then experimentally demonstrate control of Rydberg excitations in an optical tweezer array of 174Yb atoms [23, 26] using a light shift induced on the Rydberg state by a control beam tuned near the 369 nm 6s →6p1/2 transition in the Yb+ ion core. We investigate the influence of the control beam on the 6sns 3S1 Rydberg states in detail, and find that, near resonance, the light shift and autoionization scattering rate can be described by a two-level system model, consistent with the isolated core electron (ICE) approximation for doubly excited Rydberg states [27]. We then use the global control beam to switch on and offthe excitation of both single atoms and high-fidelity Bell states (F > 0.948(12)) in a dimerized array, using a control beam intensity equivalent to only 1.3 μW in a diffractionlimited spot. Lastly, we observe that for larger control beam detunings (comparable to the spacing between Rydberg levels), satellite features called “shake-up” lines [28] appear, giving rise to an additional suppression of the scattering rate without altering the light shift. We demonstrate an additional reduction in scattering errors from the control beam at these special detunings. These proof-of-concept experiments demonstrate global control over Rydberg excitations from &#124;g⟩→&#124;r⟩ and can be readily extended to locally controlled quantum gate operations. This extension requires two additional steps: focusing the 369 nm light down to single sites, and introducing a second stable level &#124;g′⟩to define a qubit. This could be the 3P0 clock state in 174Yb, or an additional hyperfine state in an odd isotope such as 171Yb. The latter approach has the advantage that the differential light shift on the qubit levels is extremely small, further relaxing the intensity stability requirements for the control beam. | **中文:** 本文探索利用这些离子实跃迁来控制 Yb 的里德堡激发（图1）。首先，我们定量分析：分别移动基态或里德堡态时，要以误差率 ε 实现局域寻址操作，所需控制场强度 I_c 为多少；发现后一种方案将标度从 I_c ∝ 1/ε³ 改善为 I_c ∝ 1/ε²。随后，我们通过实验演示了在 ¹⁷⁴Yb 光镊阵列 [23,26] 中，通过调谐到 Yb⁺ 离子实 369 nm 的 6s → 6p₁/₂ 跃迁附近的控制光，在里德堡态上诱导光移，从而控制里德堡激发。我们详细研究了控制光对 6sns ³S₁ 里德堡态的影响，发现近共振处的光移和自电离散射率可由二能级模型描述，这与双激发里德堡态的孤立实电子（ICE）近似一致 [27]。接着，我们利用全局控制光束，对二聚化阵列中单原子激发和高保真贝尔态激发（F > 0.948(12)）进行开关控制；所用控制光强等效于衍射极限光斑中仅 1.3 μW 的功率。最后，我们发现，当控制光失谐较大、与里德堡能级间隔相当时，会出现称为“shake-up”（伴随激发）谱线的卫星结构 [28]；它们能在不改变光移的情况下进一步抑制散射率。我们在这些特殊失谐处实验演示了控制光散射误差的进一步降低。<br><br>这些概念验证实验展示了对 &#124;g⟩ → &#124;r⟩ 里德堡激发的全局控制，并可进一步扩展为局域控制的量子门操作。这种扩展还需要两个步骤：将 369 nm 光聚焦到单个格点，以及引入第二个稳定能级 &#124;g′⟩ 来定义量子比特。后者可以是 ¹⁷⁴Yb 的 ³P₀ 钟态，也可以是 ¹⁷¹Yb 等奇数同位素中的另一个超精细态。后一方案的优势在于两个量子比特能级之间的差分光移极小，从而进一步放宽控制光束的强度稳定性要求。 | ε⁻³和ε⁻²是带有特定误差预算与门时长假设的渐近标度；不能只根据指数，断言任意两套实验装置的绝对功率比。<br><br>1.3 μW是按衍射极限光斑折算的功率，实际演示使用约15 μm半径的宽光束。贝尔态F的数值是下界。实现局域逻辑门还需要单格点聚焦和第二个稳定编码态。 |

<a id="page2"></a>

## p.2 · 理论与资源标度

<a id="S010"></a><a id="S011"></a>

**Source:** p.2 S010 / p.2 S011

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** We first establish the theoretical scaling of the addressing fidelity with the intensity of the control light. We consider the following scenario: given a regular array of atoms with qubits encoded in hyperfine ground states (Fig. 1a), we wish to apply an entangling Rydberg blockade gate using a global Rydberg beam [12, 29] (with Rabi frequency Ωr) to a sparse subset of nearest-neighbor qubit pairs, while realizing no operation (up to singlequbit phases) on the remaining, spectator qubits. Given a control beam that shifts the state &#124;g⟩in the spectator atoms relative to &#124;r⟩by an amount ∆LS = Ω2 c/(4∆), and induces a scattering rate ΓLS = ΓΩ2 c/(4∆2) [30] (see Fig. 1a for variable definitions), there are two dominant errors. The first is the probability for a spectator atom to be excited off-resonantly to &#124;r⟩, Pr ∝(Ωr/∆LS)2, and thereby blockade the intended gate, which results in an error probability εrot ∝Pr. The second is a photon scattering error in the spectator atom, with a probability εsc ∝ΓLStg (tg ∝2π/Ωr is the gate duration). We note that the former error is improved with larger control field intensity, while the latter gets worse, resulting in a minimum total error that can only be reduced by increasing ∆. | **中文:** 首先，我们建立寻址保真度随控制光强度变化的理论标度。考虑如下情形：给定一个规则原子阵列，量子比特编码在超精细基态中（图1a）；我们希望使用全局里德堡光束 [12,29]（拉比频率 Ω_r），仅对一组稀疏的最近邻量子比特对实施纠缠性里德堡阻塞门，而其余旁观量子比特保持不变（允许附加单量子比特相位）。假设控制光使旁观原子的 &#124;g⟩ 相对于 &#124;r⟩ 移动 Δ_LS = Ω_c²/(4Δ)，并诱导散射率 Γ_LS = ΓΩ_c²/(4Δ²) [30]（变量定义见图1a），则主要有两类误差。第一类是旁观原子以 P_r ∝ (Ω_r/Δ_LS)² 的概率被非共振激发到 &#124;r⟩，进而阻塞原本要执行的门，对应误差概率 ε_rot ∝ P_r。第二类是旁观原子的光子散射误差，概率为 ε_sc ∝ Γ_LS t_g，其中 t_g ∝ 2π/Ω_r 是门时长。提高控制光强可减小前一种误差，却会增大后一种误差，因此总误差存在最小值，而要进一步降低它，就必须增加 Δ。 | 这里比较的是旁观原子保护的资源开销。不是完整门误差的无条件最优化。<br><br>Ω_c是控制光对离子实跃迁的拉比频率；Ω_r是全局里德堡激发的拉比频率。Δ_LS是能级位移；Γ_LS是处于被移动态时的散射率。别将其与包含P_r的实际旁观原子散射误差混淆。 |

<a id="S012"></a>

**Source:** p.2 S012

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** There is also an intrinsic gate error on the qubits participating in the gate, resulting from the finite lifetime of the Rydberg state, ε ∝tgΓr = 2πΓr/Ωr, where Γr is the decay rate of &#124;r⟩. A natural condition is that the addressing errors should be comparable to the intrinsic error, εrot + εsc = ε, and the minimum detuning and control intensity needed to realize this are ̃∆∝Γ/ε3/2, and ̃Ic ∝&#124; ̃Ωc&#124;2 ∝ΓΓr/ε3. | **中文:** 参与门操作的量子比特还存在一种由里德堡态有限寿命引起的内禀门误差：ε ∝ t_g Γ_r = 2πΓ_r/Ω_r，其中 Γ_r 是 &#124;r⟩ 的衰变率。一个自然的要求是寻址误差与内禀误差相当，即 ε_rot + ε_sc = ε。满足这一条件所需的最小失谐和控制光强分别为 Δ̃ ∝ Γ/ε^(3/2)，以及 Ĩ_c ∝ &#124;Ω̃_c&#124;² ∝ ΓΓ_r/ε³。 | 设目标ε下降，则作者同时要求Ω_r∝Γ_r/ε，使门更快；因而功率标度包含Γ_r。若把Ω_r固定，不能原样搬用ε⁻³/ε⁻²结论。 |

<a id="S013"></a><a id="S014"></a>

**Source:** p.2 S013 / p.3 S014

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** If the light shift is applied on the state &#124;r⟩by coupling to another state &#124;r′⟩(Fig. 1b), the spectator qubit error probability εrot is the same, but now the scattering error is strongly suppressed, since only the &#124;r⟩state experiences loss. In this case, εsc ∝ΓLStgPr, with Pr ∝εrot as before. Since εrot ∝Ω−4 c and ΓLS ∝Ω−2 c , both errors now decrease monotonically with increasing control power. The condition εrot +εsc = ε can be satisfied with ̃∆∝Γ/√ε, and ̃Ic ∝&#124; ̃Ωc&#124;2 ∝ΓΓr/ε2. | **中文:** 若通过把 &#124;r⟩ 耦合到另一个态 &#124;r′⟩ 来对 &#124;r⟩ 施加光移（图1b），旁观量子比特的 ε_rot 不变，但散射误差会受到强烈抑制，因为只有 &#124;r⟩ 态会经历损耗。此时，ε_sc ∝ Γ_LS t_g P_r，且与前面一样有 P_r ∝ ε_rot。原文接着写道：“由于 ε_rot ∝ Ω_c⁻⁴ 且 Γ_LS ∝ Ω_c⁻²，两种误差现在均随控制功率增加而单调减小。”满足 ε_rot + ε_sc = ε 的条件，可取 Δ̃ ∝ Γ/√ε，以及 Ĩ_c ∝ &#124;Ω̃_c&#124;² ∝ ΓΓ_r/ε²。〔原文 Γ_LS 的幂律疑有笔误，详见旁注；此处保留原文陈述。〕 | 两种方案的非共振激发概率相同，差别在于发生散射所要求的初态布居不同。<br><br>【原文疑似笔误】固定Δ时，Γ_LS=ΓΩ_c²/(4Δ²)应∝Ω_c²，而ε_sc=Γ_LS t_g P_r∝Ω_c⁻²。原文写Γ_LS∝Ω_c⁻²很可能把ε_sc写成Γ_LS。这由同页/前页公式直接判断，译文没有静默更改。 |

<a id="page3"></a>

## p.3 · 光谱和单原子实验

<a id="S015"></a>

**Source:** p.3 S015

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** We now turn to an experimental demonstration of controlling Rydberg excitations by shifting &#124;r⟩using an ion core transition. Our experiment begins by creating a 1D, defect-free array [2, 3] of 10 174Yb atoms in the 1S0 ground state &#124;g⟩. This state is coupled to the 6s75s 3S1 (mJ = +1) Rydberg state &#124;r⟩in a two-photon process via the 3P1 state (Fig. 1c), with an intermediate state detuning of ∆T P = 40 MHz and two-photon Rabi frequency Ωr = 2π × 0.7 MHz. The 369 nm control beam with intensity Ic is co-propagating with the Rydberg lasers, and is stabilized near the &#124;r⟩→&#124;r′⟩transition using a wavemeter with 60 MHz accuracy. At the end of the experiment, any population in &#124;r⟩is removed using a second pulse of the 369 nm beam, at full power, before detecting the remaining atoms in &#124;g⟩[14]. Without this pulse, approximately 20% of atoms in &#124;r⟩return to &#124;g⟩ before detection as they are trapped [23]. | **中文:** 下面转向实验：利用离子实跃迁移动 &#124;r⟩，以控制里德堡激发。实验首先制备一个由10个 ¹⁷⁴Yb 原子组成、处于 ¹S₀ 基态 &#124;g⟩ 的一维无缺陷阵列 [2,3]。经由 ³P₁ 态的双光子过程（图1c），该态耦合到 6s75s ³S₁（m_J = +1）里德堡态 &#124;r⟩；中间态失谐为 Δ_TP = 40 MHz，双光子拉比频率为 Ω_r = 2π × 0.7 MHz。光强为 I_c 的 369 nm 控制光与里德堡激光同向传播，使用精度为 60 MHz 的波长计将其稳定在 &#124;r⟩ → &#124;r′⟩ 跃迁附近。每轮实验结束时，在探测剩余的 &#124;g⟩ 原子之前，先施加第二个满功率 369 nm 脉冲，移除所有处于 &#124;r⟩ 的布居 [14]。若不施加这一脉冲，由于里德堡原子被囚禁，约20%的 &#124;r⟩ 原子会在探测前返回 &#124;g⟩ [23]。 | 读出前的强369 nm脉冲是有意使里德堡原子自电离，以区分&#124;g⟩与&#124;r⟩；门过程中较弱且失谐的控制光则用于光移。两者用途、功率和时序不同。 |

<a id="S016"></a>

**Source:** p.3 S016

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** The essential result is illustrated in Fig. 1e. With the control beam turned off, we observe Rabi oscillations between &#124;g⟩and &#124;r⟩with a high visibility. Applying the control beam with successively higher intensities, these oscillations become damped and eventually cease, with the atoms remaining in the initial state &#124;g⟩. The control light is detuned by ∆= −5 GHz from the &#124;r⟩→&#124;r′⟩ transition. They decay from &#124;r′⟩is predominantly via autoionization, which leads to atom loss. Therefore, the high survival probability in &#124;g⟩directly illustrates that the rate of these scattering events is small. We note that only modest control beam power is required: the highest Ic, 600 W/cm2, is equivalent to only 1.3 μW in a diffraction-limited spot with w0 = λ. | **中文:** 核心结果见图1e。关闭控制光时，观察到 &#124;g⟩ 与 &#124;r⟩ 之间高可见度的拉比振荡。逐步提高控制光强后，振荡受到阻尼并最终停止，原子保持在初态 &#124;g⟩。控制光相对于 &#124;r⟩ → &#124;r′⟩ 跃迁的失谐为 Δ = −5 GHz。&#124;r′⟩ 的衰变主要经由自电离进行，导致原子丢失。因此，&#124;g⟩ 的高存活概率直接表明这些散射事件的发生率很小。所需控制功率也很适中：最高光强 600 W/cm²，等效于束腰 w₀ = λ 的衍射极限光斑中仅 1.3 μW 的功率。 | 仅仅看见振荡消失不能排除原子被损坏；这里还观察到原子高概率留在&#124;g⟩，支持“抑制激发且损耗较小”。折算公式P=I₀πw₀²/2给出约1.28 μW。 |

<a id="S017"></a>

**Source:** p.3 S017

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** To better understand and quantitatively model the properties of the &#124;r⟩→&#124;r′⟩transition, we measure the light shift and scattering rate of &#124;r⟩in the presence of the 369 nm control beam with variable detuning from the Yb+ resonance at f+ = 811.29150(40) THz (Fig. 2a) [31]. The light shift, ∆LS, is extracted from the resonance shift of the &#124;g⟩→&#124;r⟩transition, while the scattering rate, ΓLS, is measured from the lifetime of &#124;r⟩[23], assuming that most scattering events result in autoionization of the atom. These measurements have been performed over a range of powers, with linear scaling observed in all cases. | **中文:** 为更好地理解并定量建模 &#124;r⟩ → &#124;r′⟩ 跃迁的性质，我们改变 369 nm 控制光相对于 Yb⁺ 共振频率 f₊ = 811.29150(40) THz [31] 的失谐，测量 &#124;r⟩ 的光移和散射率（图2a）。光移 Δ_LS 由 &#124;g⟩ → &#124;r⟩ 跃迁的共振位移提取；散射率 Γ_LS 则由 &#124;r⟩ 的寿命测量获得 [23]，其中假设大多数散射事件会使原子自电离。这些测量涵盖多个功率，所有情况下均观察到线性标度。 | Δ_LS由共振位置读出，Γ_LS由已制备里德堡态的寿命读出；这是两项独立测量。控制实验中原子主要处于基态，其实际损失还要乘受抑制的里德堡占据。 |

<a id="S018"></a><a id="S019"></a>

**Source:** p.3 S018 / p.3 S019

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** The data is well-described by a two-level system model, ∆LS = Ω2 c∆/(4∆2 +Γ2) and ΓLS = ΓΩ2 c/(4∆2 + Γ2) [32]. From a fit to the scattering rate, ΓLS, we extract the parameters ∆= f−(f++∆+), Γ = 2π×0.92(3) GHz and a dipole moment d = ħΩc/Ec = 1.46(2)ea0 (where Ec is the electric field strength of the control beam). The transition is centered at a frequency ∆+ = −0.73(7) GHz below the Yb+ transition frequency. The dipole moment is also consistent with that of the bare Yb+ 6p1/2 transition [33], taking into account a ClebschGordan coefficient for the σ+/−polarization of the laser. The same model describes the light shift ∆LS, although the magnitude of the light shift is approximately 30% smaller than would be predicted from the parameters above. We have repeated these measurements at n = 50 and 65 to understand the scaling properties of these parameters. Both &#124;∆+&#124; and Γ scale as 1/n∗3 as expected (Fig. 2b and c) [28]. | **中文:** 这些数据可由二能级模型较好描述：Δ_LS = Ω_c²Δ/(4Δ² + Γ²)，Γ_LS = ΓΩ_c²/(4Δ² + Γ²) [32]。拟合散射率 Γ_LS，得到参数 Δ = f − (f₊ + Δ₊)、Γ = 2π × 0.92(3) GHz，以及偶极矩 d = ℏΩ_c/E_c = 1.46(2)ea₀，其中 E_c 是控制光电场强度。跃迁中心比 Yb⁺ 的跃迁频率低 Δ₊ = −0.73(7) GHz。所获偶极矩也与裸Yb⁺ 的 6p₁/₂ 跃迁 [33] 一致，其中考虑了激光 σ⁺/⁻ 偏振对应的 Clebsch–Gordan 系数。同一模型也能描述光移 Δ_LS 的形状，但光移幅值比利用上述参数所预测的值约小30%。为研究这些参数的标度性质，我们在 n = 50 和65时重复测量。&#124;Δ₊&#124; 和 Γ 均按预期呈 1/(n*)³ 标度（图2b、c）[28]。 | 近共振时分母保留Γ²，远失谐才恢复1/Δ和1/Δ²形式。正文混用以Hz标注的失谐和角频率记号，复现时应统一到角频率：δ=2π×频率失谐，Ω与Γ也用s⁻¹。<br><br>30%的幅值差异是实质性模型限制，补充材料用经验重标度修正。n*=n−4.439；n*⁻³标度符合Rydberg能级密度和核心穿透效应的典型趋势，但并不等于完整模型已获唯一验证。 |

<a id="F002"></a>

### 图2：近共振光移与散射谱

**Source:** p.3 F002；Placed near: p.3 S018 / p.3 S019

![图2：近共振光移与散射谱](assets/F002.png)

**Original caption:** FIG. 2. (a) ∆LS (red) and ΓLS (blue) for the 6s75s 3S1 state, as a function of the control beam detuning from the Yb+ 6s →6p1/2 transition frequency, f+. The lines are fits to the expressions in the text. (b) The extracted linewidth, Γ and (c) center frequency offset ∆+ as a function of n∗= n−δ with δ = 4.439 [23]. A fit to (n∗)−3 is included from which we extract the following: Γ(n∗) = 2π × 2.9 × 1014 s−1/n∗3 and |∆+(n∗)| = 2.2 × 1014 Hz/n∗3.

**中文图注／公式说明:** (a)6s75s ³S₁态的Δ_LS（红）和Γ_LS（蓝）随控制光相对于Yb⁺ 6s→6p₁/₂跃迁频率f₊的失谐变化。曲线为正文公式拟合。(b)提取的线宽Γ和(c)中心频率偏移Δ₊随n*=n−δ的变化，δ=4.439 [23]。按(n*)⁻³拟合，得到Γ(n*)=2π×2.9×10¹⁴ s⁻¹/(n*)³，|Δ₊(n*)|=2.2×10¹⁴ Hz/(n*)³。

<a id="S020"></a>

**Source:** p.3 S020

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** We now study the effectiveness of the control beam at modulating Rydberg excitation induced by Ωr in the case of isolated, non-interacting atoms (Fig. 3a). To do this, we apply Ωr for a time tg = π/Ωr ≈700 ns (π-pulse), while varying the control beam intensity Ic. The control beam detuning is fixed at ∆= −5 GHz. In this experiment, the atoms are spaced by d = 21 μm, such that the van der Waals interaction is negligible compared to Ωr. In the absence of the control beam, around 97% of the ground state population is transferred to &#124;r⟩, limited by residual technical noise, Doppler shifts and photon scattering. However, at the maximum Ic, the Rydberg excitation is suppressed and the atoms remain in &#124;g⟩with 98.7(2)% probability. The data is in excellent agreement with a numerical simulation based on parameters extracted from Fig. 2a [34]. | **中文:** 下面研究控制光调制 Ω_r 所驱动里德堡激发的效果，先考虑孤立、互不相互作用的原子（图3a）。施加 Ω_r 的时长为 t_g = π/Ω_r ≈ 700 ns（π脉冲），并改变控制光强 I_c。控制光失谐固定为 Δ = −5 GHz。原子间距为 d = 21 μm，因此范德瓦耳斯相互作用相对于 Ω_r 可忽略。不施加控制光时，约97%的基态布居转移到 &#124;r⟩，其限制因素是残余技术噪声、多普勒频移和光子散射。最高 I_c 下，里德堡激发受到抑制，原子以 98.7(2)% 的概率保持在 &#124;g⟩。基于图2a提取参数的数值模拟 [34] 与数据符合极好。 | 98.7(2)%表示98.7%±0.2个百分点的报告不确定度。它是指定脉冲条件下保持&#124;g⟩的概率，既不是完整逻辑门保真度，也不等于所有散射过程的单独误差预算。 |

<a id="S021"></a><a id="S022"></a>

**Source:** p.3 S021 / p.4 S022

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** Next, we demonstrate control over coherent excitations in the Rydberg blockade regime using a dimerized array (Fig. 3b). The intra-dimer spacing is 3.15 μm, for which we estimate a blockade strength V ≫100 MHz [35]. We apply Ωr for a time tg = π/( √ 2Ωr) ≈500 ns, which drives a π pulse on the blockaded transition &#124;gg⟩→ &#124;φ⁺⟩ = (&#124;gr⟩+ &#124;rg⟩)/ √ 2. When Ic is small, we extract a lower bound of the state fidelity (with respect to the Bell state &#124;φ⁺⟩ ) of Fφ+ > 0.948(12), based on a lower bound on the state purity after a 2tg pulse [14, 34]. However, at the maximum Ic, the oscillations are highly suppressed and the fidelity with the starting state is Fgg = 0.978(3). | **中文:** 接着，我们演示对相干激发的控制具体采用里德堡阻塞区中的二聚化阵列（图3b）。二聚体内部间距为 3.15 μm，据此估计阻塞强度 V ≫ 100 MHz [35]。施加 Ω_r 的时长为 t_g = π/(√2 Ω_r) ≈ 500 ns，在被阻塞的跃迁 &#124;gg⟩ → &#124;φ⁺⟩ = (&#124;gr⟩ + &#124;rg⟩)/√2 上驱动一个π脉冲。I_c 较小时，根据施加 2t_g 脉冲后的态纯度下界 [14,34]，提取出相对于贝尔态 &#124;φ⁺⟩ 的态保真度下界 F_φ⁺ > 0.948(12)。最高 I_c 下，振荡受到强烈抑制，最终态相对于初态的保真度为 F_gg = 0.978(3)。 | 接下来从单粒子开关推进到有相互作用的集体激发。<br><br>强阻塞排除&#124;rr⟩，&#124;gg⟩与对称单激发态的耦合增强为√2Ω_r，因此π脉冲从约700 ns缩短至约500 ns。作者把该态记为φ⁺；在常用计算基约定中它也常被称为Ψ⁺，这里保持原记号。 |

<a id="F003"></a>

### 图3：单原子与双原子开关

**Source:** p.4 F003；Placed near: p.3 S021 / p.4 S022

![图3：单原子与双原子开关](assets/F003.png)

**Original caption:** FIG. 3. (a) Probability to find an atom in |g⟩after an attempted π pulse to |r⟩, for varying control intensities Ic with ∆= −5 GHz. At high intensities, the population transfer is strongly suppressed and 98.7(2)% of the atoms remain in |g⟩. (b) Final state fidelity with |φ⁺⟩ (red points: experimental lower bound) and |gg⟩(blue) after a π pulse in a dimerized array with a strong intra-dimer Rydberg blockade. The control beam switches the final state from having > 0.948(12) fidelity with |φ⁺⟩ , to 0.978(3) fidelity with |gg⟩. The curves show simulations of the same quantities using parameters from Fig. 2a and adding phenomenological dephasing and detection errors. The green curve shows the exact fidelity Fφ+, while the red curve shows the experimentally measurable lower bound on Fφ+.

**中文图注／公式说明:** (a)Δ=−5 GHz时，尝试施加|g⟩→|r⟩的π脉冲后，原子仍处于|g⟩的概率随I_c变化。高光强强烈抑制布居转移，98.7(2)%原子保持在|g⟩。(b)在二聚化阵列中，二聚体内部有强里德堡阻塞；π脉冲后最终态相对于|φ⁺⟩（红点：实验下界）和|gg⟩（蓝）的保真度。控制光将最终态从相对于|φ⁺⟩的保真度>0.948(12)，切换到相对于|gg⟩的保真度0.978(3)。曲线使用图2a参数，并加入唯象退相位和探测误差。绿线为精确的理论F_φ⁺，红线为实验可测的下界。

<a id="page4"></a>

## p.4 · 双原子实验与卫星谱线

<a id="S023"></a><a id="S024"></a>

**Source:** p.4 S023 / p.4 S024

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** Lastly, we study the the scattering rate and light shift over a broader range of control beam detunings. Near the transition to other Rydberg states, such as 6s75s →6p1/274s (∆≈−19 GHz below the transition to 6p1/275s), the scattering rate shows sharp, Fano-like features (Fig. 4a) known as “shake-up” resonances [28]. These features can be reproduced with a MQDT model [34], and arise from zeros in the overlap integral of the Rydberg electron wavefunction in the initial and final states [36]. Experimentally, we observe a dip in the scattering rate that is a factor of 34 below the value predicted by the two-level model for ΓLS. | **中文:** 最后，我们在更宽的控制光失谐范围内研究散射率与光移。在通向其他里德堡态的跃迁附近，例如 6s75s → 6p₁/₂74s（比通向 6p₁/₂75s 的跃迁低约19 GHz），散射率呈现尖锐的类 Fano 结构（图4a），称为 shake-up 共振 [28]。MQDT 模型可以复现这些结构 [34]；其起因是初、末态里德堡电子波函数的重叠积分出现零点 [36]。实验观察到的散射率谷值比预测值低34倍，预测来自Γ_LS 的二能级模型。 | “shake-up”指离子实被激发时外电子量子态也改变，例如75s→74s。卫星线不只是额外吸收峰，附近还能有波函数重叠为零造成的抑制谷。<br><br>34倍是相对于二能级模型在相应失谐的散射率预测，不是相对于所有基态寻址方案的固定改进倍数，也不是门保真度提高34倍。 |

<a id="S025"></a>

**Source:** p.4 S025

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** Importantly, the light shift does not show any irregular behavior near the shake-up resonance. Therefore, operating the control laser at a detuning corresponding to the scattering minimum (∆min) is beneficial, reducing εsc or allowing the same total addressing error εrot+εsc to be realized with less power. We experimentally demonstrate the reduction in εsc by simultaneously applying Ωr and the control light for a long duration (t ≈7π/Ωr), at three detunings near ∆min (Fig. 4b). The light shift (∆LS ≈5.8 −4.6 MHz) suppresses coherent oscillations to ∼1% for each detuning. However, there is gradual population loss from εsc that is linear in ΓLS, and we find that this loss vanishes, within our experimental resolution at ∆min. The behavior agrees with a master equation simulation, where the shake-up resonance is incorporated as a reduction in Γ to match the experimentally measured ΓLS at each of the starred detunings in Fig. 4a. | **中文:** 关键是，光移在 shake-up 共振附近并未表现出异常。因此，让控制激光工作在散射率最小处的失谐 Δ_min 是有利的：可以降低 ε_sc，或者以较低功率实现相同的总寻址误差 ε_rot + ε_sc。我们在 Δ_min 附近选取三个失谐，同时施加 Ω_r 和控制光，持续较长时间（t ≈ 7π/Ω_r），实验验证 ε_sc 的减小（图4b）。各个失谐下的光移（Δ_LS 约为5.8至4.6 MHz）都将相干振荡抑制到约1%。不过，ε_sc 会导致布居逐渐损失，其损失与 Γ_LS 成线性关系；在 Δ_min 处，该损失在实验分辨率以内消失。这与主方程模拟一致：模拟通过降低 Γ，把 shake-up 共振纳入模型，使其与图4a中各星标失谐处实测 Γ_LS 相符。 | 图4中光移平滑但散射有窄谷：可以维持失谐屏蔽，同时减少损耗。最小处“在实验分辨率内消失”是上限受测量能力限制的表述，不能外推为严格零散射。 |

<a id="F004"></a>

### 图4：卫星谱线与低损耗工作点

**Source:** p.4 F004；Placed near: p.4 S025

![图4：卫星谱线与低损耗工作点](assets/F004.png)

**Original caption:** FIG. 4. (a) |∆LS| (red) and ΓLS (blue) for the 6s75s 3S1 state, as in Fig. 2 but over a broader range of detunings with a fit of ΓLS (blue dashed line) and a MQDT model (purple line) of the autoionization spectrum described in the supplementary information [34]. The positions of the 6p1/2ns states (black lines) and the detuning that minimizes the scattering rate ∆min = −18.7 GHz (green star) are indicated. (b) Rabi oscillations to |r⟩(black, Ic = 0) are strongly suppressed by applying the control field at detunings near ∆min [colors correspond to starred points in panel (a)] and show good agreement with simulation (solid lines). We find that population decay (inset) from autoionization is suppressed to within our experimental resolution when ∆= ∆min.

**中文图注／公式说明:** (a)与图2相同的6s75s ³S₁态|Δ_LS|（红）和Γ_LS（蓝），但覆盖更宽失谐；蓝虚线为Γ_LS拟合，紫线为补充材料所述的自电离光谱MQDT模型 [34]。黑线标出6p₁/₂ns态的位置，绿星标出散射率最小处Δ_min=−18.7 GHz。(b)无控制光时的|r⟩拉比振荡（黑，I_c=0），在Δ_min附近加入控制场后受到强烈抑制；颜色对应(a)中的星标，实线模拟与实验符合良好。在Δ=Δ_min处，自电离导致的布居衰减（插图）被抑制至实验分辨率以内。

<a id="S026"></a><a id="S027"></a>

**Source:** p.4 S026 / p.5 S027

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** In conclusion, we have demonstrated that a light shift of the Rydberg states using a core electron transition can be used to control Rydberg excitations in an optical tweezer array. In contrast to applying a light shift on the ground state, shifting the Rydberg state has reduced laser power requirements to achieve a given error rate from photon scattering or off-target excitation. This demonstration was carried out with a global control laser, however, the main application of this result will be with locally addressed control fields, and using the 171Yb isotope with qubits encoded in the nuclear spin sublevels of the J = 0 1S0 or 3P0 states. The latter approach has the additional benefit that the qubit states experience negligible differential light shift from the control field, significantly relaxing the technical demands for local control. | **中文:** 总之，我们已经证明，通过离子实电子跃迁对里德堡态施加的光移可以用来控制光镊阵列中的里德堡激发。相较于对基态施加光移，移动里德堡态能以较低的激光功率，实现给定的光子散射或非目标激发误差率。本次演示使用全局控制激光，但本结果的主要应用将是局域寻址控制场，并使用 ¹⁷¹Yb 同位素，将量子比特编码于 J = 0 的 ¹S₀ 或 ³P₀ 态的核自旋子能级中。后一方案还具有一个额外优势：控制场对两个量子比特态产生的差分光移可以忽略，从而显著降低局域控制的技术要求。 | 结论跨页，论证仍围绕光移控制的可行性及资源优势。<br><br>J=0核自旋编码有利于抑制两个编码态的差分光移，但本文未实测完整核自旋量子比特的局域门串扰、随机基准或误差校正性能。 |

<a id="page5"></a>

## p.5 · 结论、致谢

<a id="S028"></a>

**Source:** p.5 S028

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** We acknowledge helpful conversations with Dolev Bluvstein. A.P.B., S.M., S.S., J.W. and J.D.T. were supported by ARO PECASE (W911NF-18-10215), ONR (N00014-20-1-2426), DARPA ONISQ (W911NF20-10021) and the Sloan Foundation. S.S. was additionally supported by an ARO QuaGCR fellowship. M.A.A. and C. H. G. are supported in part by the AFOSRMURI, grant number FA9550-20-1-0323. | **中文:** 感谢与 Dolev Bluvstein 的有益讨论。A.P.B.、S.M.、S.S.、J.W. 和 J.D.T. 获得 ARO PECASE（W911NF-18-10215）、ONR（N00014-20-1-2426）、DARPA ONISQ（W911NF20-10021）和 Sloan 基金会的支持。S.S. 还获得 ARO QuaGCR 研究奖学金支持。M.A.A. 与 C.H.G. 的部分支持来自 AFOSR-MURI，资助编号 FA9550-20-1-0323。 | 本段为致谢与经费信息，按原文保留项目编号。 |

<a id="page7"></a>

## p.7 · 补充材料：MQDT

<a id="S029"></a>

**Source:** p.7 S029

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** In order to describe the autoionization process we propose a five channel model that aims to fit the spectrum by finding the appropriate multichannel quantum defect theory (MQDT) parameters. The control laser couples to odd parity 6p1/2nl states with both J′ = 0 and J′ = 1. Under the assumption that photoionization occurs via an isolated core excitation (ICE) process, the odd J′ = 2 symmetry is not accessible for final Rydberg states attached to the 6p1/2 threshold. Omitting the open f shell channels that are suspected to be irrelevant, there are in total 18 channels, from which 5 correspond to J′ = 0 and 13 correspond to J′ = 1. | **中文:** 为描述自电离过程，我们提出一个五通道模型，通过寻找合适的多通道量子亏损理论（MQDT）参数来拟合光谱。控制激光耦合到总角动量 J′ = 0 和 J′ = 1 的奇宇称 6p₁/₂nl 态。若假设光电离通过孤立实激发（ICE）过程发生，则对归属于 6p₁/₂ 阈值的末态里德堡态，奇宇称 J′ = 2 对称性不可达。忽略推测不重要的开放 f 壳层通道后，总共有18个通道，其中5个对应 J′ = 0，13个对应 J′ = 1。 | MQDT将短程电子相关与长程库仑运动分开：不同角动量和阈值定义不同通道。“开放”通道可让电子逃逸，闭通道对应尚未达到该离化阈值的束缚分量。 |

<a id="S030"></a>

**Source:** p.7 S030

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** The simplest semi-realistic model includes only a single open channel (as proposed for Ba in Ref. [1]), and only the 6p1/2 closed channels, which results in a total of 5 channels: two for J′ = 0 and three for J′ = 1 (Table SI). The latter restriction is justified by the form of the dipole matrix elements in the ICE, which involves the overlap between the radial wavefunctions in the closed channels. | **中文:** 最简单且具有一定真实物理基础的模型，仅包含一个开放通道（如文献[1]针对 Ba 提出的方案），以及归属于 6p₁/₂ 的闭通道，因此总共包含5个通道：J′ = 0 有2个，J′ = 1 有3个（表SI）。只保留这些闭通道的理由来自 ICE 近似下偶极矩阵元的形式，其中涉及闭通道径向波函数之间的重叠。 | 所谓五通道是J′=0子空间2个、J′=1子空间3个的总数；不能误读为每个对称性各有5个。此处主动截断了更完整的18通道描述。 |

<a id="T001"></a>

### 表SI：五通道模型

**Source:** p.7 T001；Placed near: p.7 S030

![表SI：五通道模型](assets/T001.png)

**Original caption:** TABLE SI. Five channel model with a single continuum.

**中文图注／公式说明:** 含单一连续谱的五通道模型。J=0包括6s₁/₂εp₁/₂和6p₁/₂ns₁/₂；J=1还包括6p₁/₂nd₃/₂。

<a id="S031"></a>

**Source:** p.7 S031

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** The matrix K describing the short-range behavior is parameterized by the μ matrix [2], which we fit to the experimental data. This matrix is connected to the K matrix by K = tan(πμ) where the tan is understood to be a matrix function. | **中文:** 描述短程行为的 K 矩阵由 μ 矩阵参数化 [2]，后者通过实验数据拟合。二者关系为 K = tan(πμ)，这里的 tan 应理解为矩阵函数。 | tan(πμ)是矩阵函数，通常通过对角化等方式定义；不能简单对每个矩阵元素分别取正切。 |

<a id="S032"></a>

**Source:** p.7 S032

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** To compare to the data, we compute the photoionization rate, R as a function of the energy of the autoionizing atomic state E = E75 +ω, where E75 = 50421.0303 cm−1 is the energy of the 6s75s 3S1 state [3], and ω is the control laser frequency. Adopting the notation of Ref. [4] for the outgoing wave function of the autoionizing state, and the approximate overlap of the closed channel functions [5], we find: | **中文:** 为了与数据比较，我们计算光电离率 R 随自电离原子态能量 E = E₇₅ + ω 的变化；其中 E₇₅ = 50421.0303 cm⁻¹ 是 6s75s ³S₁ 态的能量 [3]，ω 是控制激光频率。采用文献[4]对自电离态出射波函数的记号，以及闭通道函数重叠的近似 [5]，得到下式（S1）。 | S1原式以高清裁图保留。可将其分成“离子实跃迁强度×外电子径向重叠平方×通道混合权重”三部分理解；计算时务必统一原子单位、频率和波数单位。 |

<a id="E001"></a>

### 公式S1：光电离率

**Source:** p.7 E001；Placed near: p.7 S032

![公式S1：光电离率](assets/E001.png)

**中文图注／公式说明:** 原公式按PDF版式保留，符号与物理意义见相邻正文和旁注。

<a id="S033"></a>

**Source:** p.7 S033

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** Here ν0 = 70.561 is the effective quantum number of the 6s75s 3S1 state with respect to the 6s1/2 threshold [3], and ν(E) = √[RYb/(I6p1/2 −E)] is the effective quantum number of the final autoionizing state with respect to the 6p1/2 threshold, I6p1/2, with the Yb Rydberg constant RYb = R × mYb/(mYb + me). Z21(E) is the coefficient of the closed channel function in the incoming wave boundary condition wave function as described in Ref. [4], and D6p1/2,6s1/2 = 2.6829ea0 is the reduced matrix element of the electric dipole operator in the core states [6]. The μ matrix that produces the best agreeemnt with the experimental photoionization spectrum (Fig. 4a) is given in Table SII. | **中文:** 这里，ν₀ = 70.561 是 6s75s ³S₁ 态相对于 6s₁/₂ 阈值的有效量子数 [3]；ν(E) = √[R_Yb/(I_6p₁/₂ − E)] 是末态自电离态相对于 6p₁/₂ 阈值 I_6p₁/₂ 的有效量子数，其中 Yb 的里德堡常量为 R_Yb = R × m_Yb/(m_Yb + m_e)。Z₂₁(E) 是文献[4]所述、满足入射波边界条件的波函数中闭通道函数的系数；D_6p₁/₂,6s₁/₂ = 2.6829ea₀ 是离子实态之间电偶极算符的约化矩阵元 [6]。与实验光电离光谱（图4a）最吻合的 μ 矩阵见表SII。 | ν不是简单整数n，而是相对特定离化阈值定义的有效量子数；初末态的阈值不同。Z项承载MQDT通道耦合信息，不能忽略后把整个光谱当作纯二能级。 |

<a id="S034"></a><a id="S035"></a>

**Source:** p.7 S034 / p.8 S035

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** The counter-intuitive structure of this spectrum is worth some explanation. Since the electric dipole matrix element for an ICE is proportional to the overlap between closed channel functions, and in this limited MQDT model all the closed channels are attached to the same threshold, the ionization rates vanish exactly when ν0 −ν(E) is an integer different from zero. This exact vanishing will not happen if closed channels attached to the 6p3/2 channels are included, which may be the origin of the finite scattering rate at ∆min observed in the experiment. This can also be modified by considering an initial wave function that includes amplitude in channels other than one attached to the 6s1/2 threshold. However, a complete MQDT model for the 3S1 series in 174Yb does not exist as this series was only recently observed for the first time [3]. | **中文:** 这一光谱的反直觉结构值得解释。ICE 的电偶极矩阵元正比于闭通道函数之间的重叠；而在这个受限的 MQDT 模型中，所有闭通道都归属于同一阈值。因此，当 ν₀ − ν(E) 是非零整数时，电离率严格消失。如果加入归属于 6p₃/₂ 阈值的闭通道，这种严格为零的情况就不再发生，这或许能解释实验中 Δ_min 处的有限散射率。如果考虑初态波函数还含有其他通道的振幅，而非仅包含归属于6s₁/₂ 阈值的通道，结果也可能改变。不过，目前还没有关于 ¹⁷⁴Yb 的 ³S₁ 系列的完整 MQDT 模型，因为这一系列直到最近才首次被观测到 [3]。 | S1中的sin[π(ν−ν₀)]使非零整数差处出现零点；ν=ν₀时分子分母同时趋零，应取极限而非判为零。<br><br>实验的有限谷底可能来自被截断通道或初态混合。作者明确说明缺乏完整模型，这是重要的不确定性来源。 |

<a id="page8"></a>

## p.8 · MQDT限制与保真度测量

<a id="S036"></a>

**Source:** p.8 S036

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** The five-channel model has more parameters than can be accurately constrained by the experimental data. In order to fit both the satellite lines and the main feature, it has proved necessary for the J′ = 0 and J′ = 1 ns resonances to be close in energy and overlapping, since the main feature at zero detuning does not suggest a composite peak. However, their relative energy ordering and widths are not strongly constrained by the current experimental data, which does not distinguish these symmetries. Similarly, the small outlying feature in the fit at detuning ∆≈−11 GHz and ∆≈−31 GHz comes from the zero of a Fano resonance [7] in the J′ = 1 states. This feature is not observed in the sparsely sampled data in this detuning range, and could in fact lie elsewhere. | **中文:** 五通道模型的参数多于实验数据所能精确约束的数量。为了同时拟合卫星谱线和主结构，发现必须让 J′ = 0 与 J′ = 1 的 ns 共振在能量上接近并发生重叠，因为零失谐附近的主结构并不呈现复合峰。但现有实验无法区分这些对称性，因此不能严格约束它们的相对能量顺序和宽度。同样，拟合中 Δ ≈ −11 GHz 和 −31 GHz 处的小型偏离结构，来自 J′ = 1 态中的 Fano 共振零点 [7]。在这一失谐范围内采样稀疏的数据中，并未观测到该结构，它实际上也可能位于其他位置。 | 模型能解释结构并不意味着参数唯一。模型中的额外窄结构未被稀疏数据证实，因此不能把这些结构当作实验发现。 |

<a id="T002"></a>

### 表SII：拟合μ矩阵参数

**Source:** p.8 T002；Placed near: p.8 S036

![表SII：拟合μ矩阵参数](assets/T002.png)

**Original caption:** TABLE SII. μ matrix elements corresponding to the fit in Fig. 4 of the main text.

**中文图注／公式说明:** 与正文图4拟合对应的μ矩阵元素。原表数值及科学记数法见裁图；μ⁰与μ¹分别对应两个总角动量对称性。

<a id="S037"></a>

**Source:** p.8 S037

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** We can also compute the light shift predited by the MQDT model. Adapting the formula of Ref. [8] to the autoionizing states, we find the following energy shift: | **中文:** 我们还可以计算 MQDT 模型预测的光移。把文献[8]的公式推广到自电离态后，得到以下能量位移（S2）。 | S2给出复能移：实部是色散光移，虚部是不可逆损耗。下面的完整原式使用图片，避免多栏PDF抽取破坏括号和上下标。 |

<a id="E002"></a>

### 公式S2：复能量位移

**Source:** p.8 E002；Placed near: p.8 S037

![公式S2：复能量位移](assets/E002.png)

**中文图注／公式说明:** 原公式按PDF版式保留，符号与物理意义见相邻正文和旁注。

<a id="S038"></a>

**Source:** p.8 S038

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** where P indicates the Cauchy principal value of the integral. The real part of ∆E75 gives the light shift, while the imaginary part reproduces the photoionization rate in agreement with Eq. (S1), R = −2Im(∆E75). In Fig. S1, we plot the real part along with the light shift data from Figs. 2a and 4a from the main text. The predicted light shift from the MQDT model is scaled by 0.7 to account for the 30% discrepancy between the predicted light shift from the scattering rate model and the data, as was noted in the main text. The absence of a feature in the light shift near the satellite lines reflects the fact that the integral in Eq. S2 derives most of its weight from the main resonance near zero detuning. | **中文:** 其中 P 表示积分的柯西主值。ΔE₇₅ 的实部给出光移，虚部则复现与式（S1）一致的光电离率，即 R = −2 Im(ΔE₇₅)。图S1将其实部与正文图2a和图4a的光移数据一起绘出。MQDT 预测的光移乘以0.7，以计入正文已提及的30%差异：散射率模型所预测的光移与实测值不一致。卫星谱线附近的光移没有对应结构，反映出式（S2）的积分权重主要来自零失谐附近的主共振。 | 损耗由特定频率处的吸收决定；光移与整个频谱的主值积分有关，所以局域吸收窄谷不必对应同样显著的光移突变。0.7缩放也再次说明拟合仍含经验修正。 |

<a id="F005"></a>

### 图S1：MQDT光移预测

**Source:** p.9 F005；Placed near: p.8 S038

![图S1：MQDT光移预测](assets/F005.png)

**Original caption:** FIG. S1. Scaled light shift curve using the MQDT model parameters and Eqn. S2 with data from the main text. Importantly, the MQDT model for the light shift does not predict a feature near the satellite lines (n=74 indicated with a black line).

**中文图注／公式说明:** 使用MQDT模型参数和式S2得到、经过缩放的光移曲线，与正文数据比较。MQDT光移模型在卫星谱线附近不预测明显结构；黑线标出n=74。

<a id="S039"></a>

**Source:** p.8 S039

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** The Bell state fidelity Fφ+ is not directly accessible in the experiment without a local probe or the ability to perform single-qubit rotations on the &#124;g⟩−&#124;r⟩subspace without the influence of the Rydberg blockade. Therefore, we quantify the fidelity with a lower bound using the method from Ref. [9], which is based on the state purity extracted from the populations at a time 2tg: | **中文:** 若没有局域探针，或无法在不受里德堡阻塞影响的情况下对 &#124;g⟩–&#124;r⟩ 子空间施加单量子比特旋转，就无法在实验中直接获得贝尔态保真度 F_φ⁺。因此，我们采用文献[9]的方法，用保真度的下界进行量化；该方法基于从 2t_g 时刻布居提取的态纯度，公式见（S3）。 | 仅有&#124;gr⟩和&#124;rg⟩各约一半的布居，无法区分纠缠叠加与经典混合；这里通过回转后的纯度约束间接限制相干项，才能给出保真度下界。 |

<a id="E003"></a>

### 公式S3：贝尔态保真度下界

**Source:** p.8 E003；Placed near: p.8 S039

![公式S3：贝尔态保真度下界](assets/E003.png)

**中文图注／公式说明:** 原公式按PDF版式保留，符号与物理意义见相邻正文和旁注。

<a id="S040"></a>

**Source:** p.8 S040

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** We use the two-atom basis populations (shown in Table SIII) averaged over the smallest three values of Ic to calculate the fidelity quoted in the text, Fφ+ > 0.948(12). We note that these populations correspond to raw measurement outcomes, and are not corrected for any state preparation or measurement errors. | **中文:** 我们对最低三个 I_c 下的双原子基矢布居（表SIII）取平均，用它们计算正文报告的保真度 F_φ⁺ > 0.948(12)。这些布居对应原始测量结果，没有对任何态制备和测量误差进行校正。 | 这些原始布居没有SPAM（态制备与测量）校正。阅读不同论文的保真度时应检查是否下界、是否后选择、是否做了SPAM校正。 |

<a id="T003"></a>

### 表SIII：贝尔态保真度计算的布居

**Source:** p.9 T003；Placed near: p.8 S040

![表SIII：贝尔态保真度计算的布居](assets/T003.png)

**Original caption:** TABLE SIII. Two-atom basis populations for the lowest three values of Ic at tg and 2tg used to calculate the fidelity from Eqn. S3

**中文图注／公式说明:** 用于式S3保真度计算的双原子基矢布居：取最低三个I_c的平均值，分别列出t_g与2t_g时刻。

<a id="page9"></a>

## p.9 · 补充材料：动力学模拟

<a id="S041"></a>

**Source:** p.9 S041

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** Here we provide details of the single and two-atom simulations used to model the Rydberg excitation dynamics in the presence of the control field, as presented in Fig. 3 of the main text. | **中文:** 这里给出单原子和双原子模拟的细节，用于建模控制场存在时的里德堡激发动力学，对应正文图3。 | 这是对实验曲线的主方程建模说明，不是完整容错量子门的性能模拟。 |

<a id="S042"></a>

**Source:** p.9 S042

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** For isolated, non-interacting atoms, we solve the master equation for the following Hamiltonian: | **中文:** 对于孤立、无相互作用的原子，我们针对下面的哈密顿量求解主方程（S4）。 | H₁的基底至少含&#124;g⟩、&#124;r⟩、&#124;r′⟩和损耗汇&#124;d⟩。取ℏ=1，驱动项含Ω/2；−ΔP_r′来自选定旋转参考系。 |

<a id="E004"></a>

### 公式S4：单原子哈密顿量

**Source:** p.9 E004；Placed near: p.9 S042

![公式S4：单原子哈密顿量](assets/E004.png)

**中文图注／公式说明:** 原公式按PDF版式保留，符号与物理意义见相邻正文和旁注。

<a id="S043"></a>

**Source:** p.9 S043

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** We include an additional state, &#124;d⟩, in the Hilbert space to capture decay from the autoionizing state &#124;r′⟩, governed by the collapse operator c1 = √ Γσ− r′,d. We also include an additional collapse operator, c2 = √γrσz g,r to incorporate the observed dephasing of the Rabi oscillations at a phenomenological level. The dephasing rate, γr, is chosen to match the simulated ground state population after a π-pulse, Pg(π/Ωr), to the experimental value when Ic = 0. We then compute Pg(π/Ωr) as a function of Ic to generate the curve in Fig. 3a. | **中文:** 在希尔伯特空间中加入额外态 &#124;d⟩，表示从自电离态 &#124;r′⟩ 发生的衰变；其坍缩算符为 c₁ = √Γ σ⁻_r′,d。还加入另一个坍缩算符 c₂ = √γ_r σᶻ_g,r，以唯象方式计入观测到的拉比振荡退相位。选择退相位率 γ_r，使 I_c = 0 时，模拟的π脉冲后基态布居 P_g(π/Ω_r) 与实验一致。随后计算 P_g(π/Ω_r) 随 I_c 的变化，生成图3a的曲线。 | Γ描述核心激发态向损耗态的不可逆衰变；γ_r是为匹配实验振荡引入的唯象退相位参数。退相位主要损坏相干性，不等同于人口损失。 |

<a id="S044"></a>

**Source:** p.9 S044

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** To facilitate the comparison with the experiment, the simulated Pg is multiplied by the ground state detection fidelity Fg = 0.994, extracted from an independent measurement with no Rydberg excitation. | **中文:** 为便于与实验比较，将模拟的 P_g 乘以基态探测保真度 F_g = 0.994；该值来自不施加里德堡激发时的独立测量。 | 模拟中乘探测保真度，是把理论结果映射到原始测量可见量，不能据此声称实验结果已被校正到理想探测。 |

<a id="S045"></a>

**Source:** p.9 S045

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** To model the Rydberg excitation dynamics in the presence of interactions, we extend our previous model into the following two-atom Hamiltonian: | **中文:** 为了描述有相互作用时的里德堡激发动力学，将前面的模型扩展为下面的双原子哈密顿量（S5）。 | U_int P_r⊗P_r只抬升双里德堡态&#124;rr⟩的能量。它与单原子光移是两个独立作用。 |

<a id="E005"></a>

### 公式S5：双原子哈密顿量

**Source:** p.9 E005；Placed near: p.9 S045

![公式S5：双原子哈密顿量](assets/E005.png)

**中文图注／公式说明:** 原公式按PDF版式保留，符号与物理意义见相邻正文和旁注。

<a id="page10"></a>

## p.10 · 探测映射和经验修正

<a id="S046"></a>

**Source:** p.10 S046

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** We now include four collapse operators: c1 = √ Γσ− r′,d ⊗1, c2 = √ Γ1 ⊗σ− r′,d, c3 = √γrσz g,r ⊗1, c4 = √γr1 ⊗σz g,r. In order to account for imperfect ground state detection we transform the simulated populations using the following matrix: | **中文:** 此时包含四个坍缩算符：c₁ = √Γ σ⁻_r′,d ⊗ 1，c₂ = √Γ 1 ⊗ σ⁻_r′,d，c₃ = √γ_r σᶻ_g,r ⊗ 1，c₄ = √γ_r 1 ⊗ σᶻ_g,r。为计入不完美的基态探测，使用下面的矩阵（S6）变换模拟得到的布居。 | S6每列和为1：探测漏失会把真实&#124;gg⟩误记成单失原子或双失原子结果。需沿用矩阵的基底顺序，才能正确复现。 |

<a id="E006"></a>

### 公式S6：探测映射矩阵

**Source:** p.10 E006；Placed near: p.10 S046

![公式S6：探测映射矩阵](assets/E006.png)

**中文图注／公式说明:** 原公式按PDF版式保留，符号与物理意义见相邻正文和旁注。

<a id="S047"></a>

**Source:** p.10 S047

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** We directly simulate the ground state probability Pgg(tg) and the fidelity of the Bell state Fφ+ = Tr [ρ(tg) &#124;φ+⟩⟨φ+&#124;] after a pulse of duration tg = π/ √ 2Ωr, for various Ic (here, ρ(t) is the two-atom density matrix at time t). We also compute the fidelity lower bound from Eq. (S3) and plot this in Fig. 3a. The good agreement with the measurement suggests that the observed infidelity is significantly limited by the lack of a direct entanglement probe. | **中文:** 对不同 I_c，直接模拟时长 t_g = π/(√2 Ω_r) 的脉冲后的基态概率 P_gg(t_g)，以及贝尔态保真度 F_φ⁺ = Tr[ρ(t_g)&#124;φ⁺⟩⟨φ⁺&#124;]；这里 ρ(t) 是 t 时刻的双原子密度矩阵。我们还利用式（S3）计算保真度下界并将其绘于图3a。与测量结果的良好一致性表明，观测到的保真度不足在很大程度上受到缺乏直接纠缠探针的限制。〔图号按原文保留；双原子结果实际在正文图3b。〕 | 绿色理论曲线与红色可测下界的差距反映诊断方式的保守性；它不提供对真实实验保真度的直接测量，也不能拿更高的理论值替代实验下界。 |

<a id="S048"></a>

**Source:** p.10 S048

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** Lastly, we note that these simulations treat the &#124;r⟩→&#124;r′⟩transition as a two-level system. However, as discussed above, the observed light shift and scattering rate on this transition are not self-consistently described by a single linewidth and dipole moment, with the apparent strength of the light shift being smaller by a factor of 0.7. To incorporate this into the simulation, we increase the linewidth by a factor of 1/0.7, and scale the control intensity by 0.7. For values of ∆≫Γ, this accurately reproduces the experimentally measured ∆LS and ΓLS. Without this modification, the agreement between the simulation and experiment in Fig. 3b is considerably worse. | **中文:** 最后说明，上述模拟把 &#124;r⟩ → &#124;r′⟩ 跃迁视为二能级系统。但如前所述，不能用同一组线宽和偶极矩自洽描述实测光移与散射率：表观光移强度较小，比例因子为0.7。为将这一点纳入模拟，将线宽增大为原来的 1/0.7 倍，同时将控制光强乘以0.7。当 Δ ≫ Γ 时，这样可以准确复现实测的 Δ_LS 和 Γ_LS。若不作这一修正，模拟与实验在图3b中的一致性会明显变差。 | 修正Γ→Γ/0.7、I→0.7I后，远失谐光移乘0.7，而ΓI近似保持不变，因此散射率近似不变。这是一种同时匹配两类实测量的经验修正。 |

<a id="page5"></a>

## p.5 · 结论、致谢

<a id="S049"></a>

**Source:** p.5 S049

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** [30] This is the total scattering rate including both Raman and Rayleigh scattering, but we treat it as Raman scattering when Δ < Δ_f, the fine structure splitting [37]. Given the required value of Δ derived below, this is self-consistent for gate errors ε ≳ 10⁻⁴ in Rb and Cs, given Δ_r/Γ ≈ 10⁶ in these atoms. | **中文:** [30]这是包括拉曼与瑞利散射在内的总散射率；当Δ小于精细结构分裂Δ_f时，我们将其视为拉曼散射 [37]。结合下文推得的所需Δ值，对于Rb和Cs中约ε≳10⁻⁴的门误差，这一处理是自洽的，因为这些原子的Δ_r/Γ≈10⁶。〔Δ_r按原文保留；勿与里德堡衰变率Γ_r混淆。〕 | 这一注释限定传统方案的散射误差估算。更大失谐下瑞利/拉曼散射的干涉与区分会影响模型，不能无限外推幂律。 |

<a id="S050"></a>

**Source:** p.6 S050

| English original | 中文翻译 | 解释与解读 |
|---|---|---|
| **Original:** [35] We extract a scaled C6 coefficient of C6 n⁻¹¹ ≈ −21 (+9, −7) (a.u.) at n = 50 by determining the onset of blockaded Rabi oscillations vs. the separation between atoms. The error is due to the uncertainty of our imaging system magnification. | **中文:** [35]在n=50时，通过测量不同原子间距下阻塞拉比振荡的出现，提取得到缩放后的C₆系数C₆n⁻¹¹≈−21（上偏差+9、下偏差−7）原子单位。误差来自成像系统放大倍率的不确定性。 | 这是阻塞强度估计所依赖的相互作用标定；n¹¹近似标度与距离R⁻⁶依赖会放大标定误差。 |

<a id="analysis"></a>

# 详细解读：控制问题、推导、证据与相关工作

> 分析依据：用户提供的 arXiv:2110.06902v1（2021-10-13），共10页，含补充材料。以下“解读”是阅读者的推导或评价，与对照正文中的作者原话分开。正式发表版为 [PRX Quantum 3, 020326 (2022)](https://journals.aps.org/prxquantum/abstract/10.1103/PRXQuantum.3.020326)；本阅读版不以期刊版替换v1内容。

## 1. 论文到底解决什么问题？

一个阵列里可能只有若干相邻原子需要执行两比特操作。全局里德堡激光却会照到整排原子：如果旁观原子也进入里德堡态，它可能与目标原子相互作用，使门出错。因此，需要一种空间选择机制，让目标原子保持共振、旁观原子移出共振。

常规思路是对旁观原子的基态施加AC Stark光移。难点在于：光移要大，才能挡住全局驱动；散射又要小，才能保住量子信息。大失谐能降低单位光移的散射，却需要更大光强。这就是本文所针对的控制资源瓶颈，而非提高里德堡相互作用强度本身。（p.1–2，S003–S012）

作者提出将控制光作用于里德堡态。当旁观原子的里德堡能级被移开时，它主要留在基态；控制光最容易散射的态恰好只有很小的布居。因此，误差中增加一个小因子P_r。这种“使易损耗态同时难以占据”的设计，是最值得迁移到其他系统的物理思路。（S006、S013–S014）

## 2. 双电子结构为什么有用？

对类碱土Yb，可以把6sns态近似理解为“较紧束缚的6s离子实电子＋远处的ns里德堡电子”。369 nm光主要驱动离子实6s→6p₁/₂，同时外电子仍在高激发轨道上，得到6p₁/₂ns双激发态。这个态能通过电子间相互作用把一个电子释放出去，发生自电离，所以其线宽很大。

这看似不利：控制光连接了一个容易损耗的态。但旁观原子很少进入&#124;r⟩，也就很少进一步访问&#124;r′⟩。实验目的不是在这个宽态中存储信息，而是通过离共振耦合借用它的色散光移。原子始终在近似中性系统的能级结构中操作，不应把离子实误理解成阵列里事先放入的独立离子。（p.1，S007；图1）

ICE是“离子实激发近似”，它把内层跃迁与外电子运动部分分离。它能解释主共振附近的行为，但卫星线附近需要把外电子波函数重叠和多通道耦合计入，因此不能用ICE二能级近似包办所有光谱细节。

## 3. 从公式推导功率标度

统一用角频率表示失谐δ、拉比频率Ω与衰变率Γ。远失谐且弱饱和时，忽略常数因子：

Δ_LS ∼ Ω_c²/δ， Γ_LS ∼ ΓΩ_c²/δ² ∼ ΓΔ_LS/δ， P_r ∼ Ω_r²/Δ_LS²。

设寻址旋转误差ε_rot与目标误差ε同阶，需要Δ_LS ∼ Ω_r/√ε。作者同时把门时长与里德堡寿命误差关联：t_g ∼ 1/Ω_r，ε ∼ Γ_r/Ω_r，因而Ω_r ∼ Γ_r/ε。这两个约束是以下结果的共同前提。

### 3.1 移动基态

基态布居约为1，故ε_sc ∼ Γ_LS/Ω_r ∼ Γ/(δ√ε)。要让它不超过ε，需要δ ∼ Γ/ε^(3/2)。于是：

Ω_c² ∼ δΔ_LS ∼ [Γ/ε^(3/2)] [Γ_r/ε^(3/2)] = ΓΓ_r/ε³。

因此 I_c ∝ ε⁻³。这里反映的是：缩短门时长要求更快的里德堡驱动，而旁观原子的抑制光移也要跟着提高。

### 3.2 移动里德堡态

实际旁观原子散射误差多乘P_r ∼ ε：ε_sc ∼ (Γ_LS/Ω_r) P_r ∼ Γ√ε/δ。于是δ ∼ Γ/√ε，得到：

Ω_c² ∼ δΔ_LS ∼ [Γ/√ε] [Γ_r/ε^(3/2)] = ΓΓ_r/ε²。

因此 I_c ∝ ε⁻²。若只讨论指数，目标误差缩小10倍，传统方案所需光强增加约1000倍，新方案增加约100倍。这是相对各自基准值的增长因子，不是两个实际装置的绝对功率比。

### 3.3 固定Ω_r会怎样？

若不再通过Ω_r ∼ Γ_r/ε缩短门时长，同样的误差分配给出：移动基态时I_c ∼ ΓΩ_r/ε²；移动里德堡态时I_c ∼ ΓΩ_r/ε。可见本文的ε⁻³/ε⁻²结果依赖具体优化条件，不能脱离约束单独引用。

### 3.4 v1的疑似笔误

p.3第一段原文写“Γ_LS ∝ Ω_c⁻²”。但固定失谐时，它自己的公式给出Γ_LS ∝ Ω_c²。真正随Ω_c⁻²下降的是：

ε_sc ∝ Γ_LS P_r t_g ∝ Ω_c² × Ω_c⁻⁴ = Ω_c⁻²。

所以最合理的解释是原文把ε_sc误写成Γ_LS。对照版保留了原句，并在S014标注这一推断，不将推断伪装成作者已作的更正。

## 4. 实验的证据链

| 问题 | 操作与主要观测 | 能支持的结论 | 尚不能推出的结论 |
|---|---|---|---|
| 能否移动&#124;r⟩而抑制激发？ | 图1：控制光增强，拉比振荡减弱，原子留在基态 | 能开关里德堡激发，且不是主要靠损坏原子实现 | 已完成逐原子局域控制 |
| 作用是否符合离子实耦合？ | 图2：测量光移和散射，主共振近似二能级，线宽与偏移呈(n*)⁻³ | 简化模型捕捉主共振与量级 | 同一组二能级参数已自洽解释全部数据 |
| 单原子开关多有效？ | 图3a：无控制时约97%转移；强控制时98.7(2)%保持基态 | 指定脉冲下激发受到较好抑制 | 逻辑门保真度为98.7% |
| 能否作用于有相互作用的激发？ | 图3b：贝尔态生成开关；F_φ⁺>0.948(12)，关闭后F_gg=0.978(3) | 可控制阻塞机制下的集体激发 | 已实现任意编码输入下的高保真CZ门 |
| 能否继续降低损耗？ | 图4：−18.7 GHz附近散射比二能级预测低34倍，光移无明显异常 | 存在保留光移而降低散射的工作点 | 任意时间、功率和频率噪声下都严格无散射 |

### 图1的阅读重点

先看a、b比较控制光连接哪一层能级，再看c、d确认两类激光职责。556 nm与308 nm负责双光子里德堡激发；369 nm负责离子实控制。e中曲线趋向“始终留在基态”，比单纯看到振荡阻尼更能说明控制是否有效。

### 图2的阅读重点

红线是色散型光移，蓝线是损耗谱；二者与同一个复响应相关。主共振拟合得到Γ=2π×0.92(3) GHz、偶极矩约1.46(2)ea₀、相对Yb⁺跃迁的中心偏移−0.73(7) GHz。但光移幅度比散射拟合预期低约30%，作者未给出无经验参数的完整解释。补充材料实际将预测光移乘以0.7。

### 图3的阅读重点

单原子间距21 μm，用于使相互作用可忽略；二聚体内间距3.15 μm，用于进入强阻塞区。这两种几何条件不能混在一起。双原子的&#124;gg⟩只耦合到对称单激发态，耦合增强√2，因而脉冲约500 ns。

红点是实验保真度下界；绿色是模型计算出的精确保真度，不是另一次更高保真的实验测量。不能把绿线数值作为实验成绩。作者使用&#124;φ⁺⟩表示(&#124;gr⟩+&#124;rg⟩)/√2，阅读时应遵从其定义，而不是仅凭Φ/Ψ字母猜测态。

### 图4的阅读重点

横向比较相同失谐处红色光移和蓝色散射；蓝线出现窄谷，而红色保持平滑。在卫星谱线附近，外电子初末态的径向重叠可能变得很小，压低自电离通道的跃迁振幅。相应零点由MQDT解释，但完整通道模型尚缺失。

局部吸收降低而色散保留，并不违反色散与吸收之间的联系：色散取决于更宽频谱的主值积分，不能仅由单个频点的吸收大小确定。补充图S1正是这一点的模型检验。（S032–S038）

## 5. 对补充材料的进一步理解

### 五通道模型的解释能力与限制

模型包含J′=0的两个通道及J′=1的三个通道，分别耦合到连续谱。它对主结构和卫星线提供统一的物理图像，但参数并非都能由现有数据唯一约束，J′=0/1的能级顺序与宽度也不能完全分辨。因此“模型符合”主要支持机制合理性，不代表全部通道参数已确定。（p.7–8，S029–S036）

S1中sin[π(ν−ν₀)]在ν−ν₀为非零整数时为零；这与相同阈值闭通道之间的近似正交性相关。ν=ν₀时分母也为零，应取极限，所以不能将主共振一并判为零。更完整的6p₃/₂通道或初态混合能破坏完美零点，符合实验只能给出有限精度损耗约束的事实。

### 贝尔态下界究竟使用了什么信息？

表SIII中t_g时的两项单激发布居为0.487(8)和0.494(8)，总计约0.981；2t_g后&#124;gg⟩布居回到0.968(3)。这支持相干演化，但仅靠第一时刻布居仍不能证明纠缠。作者用回转后的纯度约束补足相干项信息，得到F>0.948(12)，且未对SPAM误差校正。（p.8–9，S039–S040、式S3）

把表中中心值代入S3，可得约0.947；与报告的0.948在表值舍入和实验不确定度下相容。这里应报告“下界约94.8%”，不应报告“精确贝尔态保真度94.8%”。

### 主方程重标度为什么有效？

单原子模型包含控制耦合、里德堡激发、损耗汇及唯象退相位；双原子再加入U_int&#124;rr⟩⟨rr|。为了同时匹配散射和光移，把Γ增大1/0.7、把I乘0.7。远失谐时Δ_LS∝I，因此光移降低30%；Γ_LS∝ΓI，两因子抵消，散射不变。这解释了重标度的代数效果，也说明它是一种经验处理。（p.9–10，S042–S048）

## 6. 这篇工作的贡献与边界

最清楚的贡献有三项：第一，把寻址散射误差与被移动态的布居联系起来，给出优于基态光移的资源标度；第二，在Yb光镊阵列中验证离子实光移可控制单原子与阻塞集体激发；第三，发现并利用卫星谱线附近的散射抑制谷，把复杂多电子结构变成可用控制资源。

需要保留的边界也很明确：实际使用全局控制束，未测单格点串扰；实验采用¹⁷⁴Yb的&#124;g⟩–&#124;r⟩激发，并未构建两个稳定核自旋态之间的完整逻辑门；二能级模型有30%幅度不一致，MQDT参数也不完全受约束；窄谷对频率噪声、功率变化及长期漂移的稳健性还需额外评估。后一点是可提出的研究问题，并非本文已测得的缺陷。

若要在自己的实验中使用该方案，最有价值的后续检验包括：单格点控制下邻位光强尾部和相位串扰；控制束开关瞬态；完整编码门中旁观原子的相干性；以及在目标功率下扫描低损耗谷并量化频率噪声平均后的损失。论文的理论优势并不自动替代这些系统级测量。

## 7. 相关与类似工作：按问题串起来读

以下为定向阅读清单，区分本文之前的技术基础和之后的相关发展，并非截至当前的穷尽综述。链接均为原始论文或正式发表页面。

| 工作 | 与本文的关系 | 最值得比较的问题 |
|---|---|---|
| [Levine et al., Parallel implementation of high-fidelity multi-qubit gates with neutral atoms (2019)](https://arxiv.org/abs/1908.06101) | 前置门架构：以全局驱动实现并行多比特门，使用长寿命超精细态编码 | 本文的局域失谐选择如何接入全局门协议？门选择误差与目标门误差如何分开？ |
| [Trapped arrays of alkaline earth Rydberg atoms in optical tweezers (2019预印本)](https://arxiv.org/abs/1912.08754)；[正式发表：PRL 128, 033201 (2022)](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.128.033201) | 直接平台基础：利用Yb⁺离子实极化率囚禁Yb里德堡态 | 同一离子实的远失谐响应用于囚禁，近共振响应用于本文控制；两者的功率、损耗和光谱模型有何不同？ |
| [Madjarov et al., High-fidelity entanglement and detection of alkaline-earth Rydberg atoms, Nature Physics (2020)](https://www.nature.com/articles/s41567-020-0903-z) | 直接实验方法基础：利用双价电子结构实现碱土类原子的里德堡控制、纠缠和探测；本文采用其保真度下界方法 | 自电离既可作为读出工具，也可成为操作损耗；如何通过时序和失谐区分两种角色？ |
| [Erasure conversion for fault-tolerant quantum computing in alkaline earth Rydberg atom arrays, Nature Communications (2022)](https://www.nature.com/articles/s41467-022-32094-6) | 后续相关理论：使用亚稳态编码与可探测泄漏，将主要错误转为位置已知的擦除错误 | 本文目标是减少散射；该工作目标是让发生的错误更容易定位。两种策略可互补，但本文未演示擦除转换。 |
| [Ma et al., High-fidelity gates and mid-circuit erasure conversion in an atomic qubit, Nature (2023)](https://www.nature.com/articles/s41586-023-06438-1) | 后续Yb架构实验：在¹⁷¹Yb亚稳态核自旋量子比特上实现门与中途擦除检测 | 本文展望的稳定核自旋编码如何进入真正逻辑门与错误诊断？后续成果不能倒算成2021论文已经实现的能力。 |
| [Erasure conversion in a high-fidelity Rydberg quantum simulator, Nature (2023)](https://www.nature.com/articles/s41586-023-06516-4) | 平行相关路线：碱土原子中通过快速成像识别泄漏事件 | 比较实验保真度时，应分开原始数据、擦除后选择及SPAM校正；该工作的成像时序也不等同于任意叠加态上的中途测量。 |

建议阅读顺序：先读2019年的Yb囚禁工作和2020年的Sr纠缠/探测，再回到本文的图1–4与理论标度；若关心计算架构，补读Levine的全局门协议；若关心容错，再读2022年的擦除转换理论和2023年的两项实验。

## 8. 术语和符号速查

| English | 中文／物理含义 |
|---|---|
| optical tweezer array | 光镊阵列；负责空间囚禁与排列 |
| Rydberg state | 里德堡态；一个电子处于高主量子数轨道 |
| ion core / isolated core excitation (ICE) | 离子实／孤立实激发近似 |
| light shift / AC Stark shift | 光移／交流Stark位移 |
| spectator atom | 旁观原子；本轮不应参与目标门的原子 |
| autoionization | 自电离；双激发态通过电子相关释放一个电子 |
| shake-up satellite | 伴随外电子态改变的卫星谱线 |
| Rydberg blockade | 里德堡阻塞；相互作用使双激发失谐 |
| MQDT | 多通道量子亏损理论 |
| fidelity lower bound | 保真度下界；不是精确实测保真度 |
| differential light shift | 差分光移；两个编码态的光移之差 |
| erasure error | 擦除错误；发生位置可被识别的错误 |
| Ω_r / Ω_c | 全局里德堡驱动／控制光驱动的拉比频率 |
| Γ_r / Γ / Γ_LS | 里德堡态衰变率／离子实激发态线宽／光诱导散射率 |
| n* | n−δ；δ在此为量子亏损，勿与失谐符号混淆 |

最适合用来检验是否理解的三个问题是：为什么更容易损耗的&#124;r′⟩仍能带来更低的控制误差？为什么散射谷不要求光移同时消失？为什么贝尔态激发开关还不是完整逻辑两比特门？前面三条证据链分别回答了这些问题。


## 原文参考文献与补充参考文献

作者姓名、期刊名与卷页号按原文保留，不进行可能损坏检索标识的音译。正文[30]与[35]的实质性说明已在S049、S050提供中英对照。

<a id="B001"></a>

**Source:** p.5–6 B001

∗jdthompson@princeton.edu

[1] N. Schlosser, G. Reymond, I. Protsenko, and P. Grangier, Nature 411, 1024 (2001).

[2] M. Endres, H. Bernien, A. Keesling, H. Levine, E. R. Anschuetz, A. Krajenbrink, C. Senko, V. Vuletic, M. Greiner, and M. D. Lukin, Science 354, 3752 (2016).

[3] D. Barredo, S. de L ́es ́eleuc, V. Lienhard, T. Lahaye, and A. Browaeys, Science 354, 1021 (2016).

[4] M. D. Lukin, M. Fleischhauer, R. Cote, L. M. Duan, D. Jaksch, J. I. Cirac, and P. Zoller, Phys. Rev. Lett. 87, 037901 (2001).

[5] M. Saffman, T. G. Walker, and K. Mølmer, Rev. Mod. Phys. 82, 2313 (2010).

[6] H. Bernien, S. Schwartz, A. Keesling, H. Levine, A. Omran, H. Pichler, S. Choi, A. S. Zibrov, M. Endres, M. Greiner, V. Vuleti ́c, and M. D. Lukin, Nature 551, 579 (2017).

[7] S. de L ́es ́eleuc, V. Lienhard, P. Scholl, D. Barredo, S. Weber, N. Lang, H. P. B ̈uchler, T. Lahaye, and A. Browaeys, Science 365, 775 (2019).

[8] P. Scholl, M. Schuler, H. J. Williams, A. A. Eberharter, D. Barredo, K.-N. Schymik, V. Lienhard, L.-P. Henry, T. C. Lang, T. Lahaye, A. M. L ̈auchli, and A. Browaeys, Nature 595, 233 (2021).

[9] S. Ebadi, T. T. Wang, H. Levine, A. Keesling, G. Semeghini, A. Omran, D. Bluvstein, R. Samajdar, H. Pichler, W. W. Ho, S. Choi, S. Sachdev, M. Greiner, V. Vuleti ́c, and M. D. Lukin, Nature 595, 227 (2021).

[10] A. Omran, H. Levine, A. Keesling, G. Semeghini, T. T. Wang, S. Ebadi, H. Bernien, A. S. Zibrov, H. Pichler, S. Choi, J. Cui, M. Rossignolo, P. Rembold, S. Montangero, T. Calarco, M. Endres, M. Greiner, V. Vuleti ́c, and M. D. Lukin, Science 365, 570 (2019).

[11] J. Choi, A. L. Shaw, I. S. Madjarov, X. Xie, J. P. Covey, J. S. Cotler, D. K. Mark, H.-Y. Huang, A. Kale, H. Pichler, F. G. S. L. Brand ̃ao, S. Choi, and M. Endres, Emergent randomness and benchmarking from many-body quantum chaos (2021), arXiv:2103.03535 [quant-ph].

[12] H. Levine, A. Keesling, G. Semeghini, A. Omran, T. T. Wang, S. Ebadi, H. Bernien, M. Greiner, V. Vuleti ́c, H. Pichler, and M. D. Lukin, Phys. Rev. Lett. 123, 170503 (2019).

[13] T. M. Graham, M. Kwon, B. Grinkemeyer, Z. Marra, X. Jiang, M. T. Lichtman, Y. Sun, M. Ebert, and M. Saffman, Phys. Rev. Lett. 123, 230501 (2019).

[14] I. S. Madjarov, J. P. Covey, A. L. Shaw, J. Choi, A. Kale, A. Cooper, H. Pichler, V. Schkolnik, J. R. Williams, and M. Endres, Nature Physics 16, 857 (2020).

[15] C. Monroe and J. Kim, Science 339, 1164 (2013).

[16] P. Schauß, M. Cheneau, M. Endres, T. Fukuhara, S. Hild, A. Omran, T. Pohl, C. Gross, S. Kuhr, and I. Bloch, Nature 491, 87 (2012).

[17] A. M. Hankin, Y.-Y. Jau, L. P. Parazzoli, C. W. Chou, D. J. Armstrong, A. J. Landahl, and G. W. Biedermann, Phys. Rev. A 89, 033416 (2014).

[18] J. Preskill, Fault-tolerant quantum computation, in Introduction to Quantum Computation and Information (WORLD SCIENTIFIC, 1998) pp. 213–269.

[19] H. Labuhn, S. Ravets, D. Barredo, L. B ́eguin, F. Nogrette, T. Lahaye, and A. Browaeys, Phys. Rev. A 90, 023415 (2014).

[20] H. Levine, A. Keesling, A. Omran, H. Bernien, S. Schwartz, A. S. Zibrov, M. Endres, M. Greiner, V. Vuleti ́c, and M. D. Lukin, Phys. Rev. Lett. 121, 123603 (2018).

[21] C. Weitenberg, M. Endres, J. F. Sherson, M. Cheneau, P. Schauß, T. Fukuhara, I. Bloch, and S. Kuhr, Nature 471, 319 (2011).

[22] Y. Wang, X. Zhang, T. A. Corcovilos, A. Kumar, and D. S. Weiss, Phys. Rev. Lett. 115, 043003 (2015).

[23] J. Wilson, S. Saskin, Y. Meng, S. Ma, R. Dilip, A. P. Burgers, and J. D. Thompson, Trapped arrays of alkaline earth rydberg atoms in optical tweezers (2019), arXiv:1912.08754 [quant-ph].

[24] R. G. Corti ̃nas, M. Favier, B. Ravon, P. M ́ehaignerie, Y. Machu, J. M. Raimond, C. Sayrin, and M. Brune, Phys. Rev. Lett. 124, 123201 (2020).

[25] G. Lochead, D. Boddy, D. P. Sadler, C. S. Adams, and M. P. A. Jones, Phys. Rev. A 87, 053409 (2013).

[26] S. Saskin, J. T. Wilson, B. Grinkemeyer, and J. D. Thompson, Phys. Rev. Lett. 122, 143002 (2019).

[27] W. E. Cooke, T. F. Gallagher, S. A. Edelstein, and R. M. Hill, Phys. Rev. Lett. 40, 178 (1978).

[28] T. F. Gallagher, J. Opt. Soc. Am. B 4, 794 (1987).

[29] M. Saffman, I. I. Beterov, A. Dalal, E. J. P ́aez, and B. C. Sanders, Phys. Rev. A 101, 062309 (2020).

[30] This is the total scattering rate including both Raman and Rayleigh scattering, but we treat it as Raman scattering when ∆< ∆f, the fine structure splitting

[37]. Given the required value of ∆derived below, this is selfconsistent for gate errors ε ≳10−4 in Rb and Cs, given ∆r/Γ ≈106 in these atoms.

[31] I. Zalivako, I. Semerikov, A. Borisenko, V. Smirnov, P. Vishnyakov, M. Aksenov, P. Sidorov, N. Kolachevsky, and K. Khabarova, Journal of Russian Laser Research 40, 375 (2019).

[32] R. Grimm, M. Weidem ̈uller, and Y. B. Ovchinnikov, Adv. At. Mol. Opt. Phys. 42, 95 (2000).

[33] S. Olmschenk, D. Hayes, D. N. Matsukevich, P. Maunz, D. L. Moehring, K. C. Younge, and C. Monroe, Phys. Rev. A 80, 022502 (2009).

[34] See supplementary information.

[35] We extract a scaled C6 coefficient of C6n−11 ≈ −21+9 −7(a.u.) at n = 50 by determining the onset of block-
aded Rabi oscillations vs. the separation between atoms. The error is due to the uncertainty of our imaging system magnification.

[36] N. H. Tran, R. Kachru, and T. F. Gallagher, Phys. Rev. A 26, 3016 (1982).

[37] R. A. Cline, J. D. Miller, M. R. Matthews, and D. J. Heinzen, Opt. Lett. 19, 207 (1994).

<a id="B002"></a>

**Source:** p.10 B002

[1] N. H. Tran, P. Pillet, R. Kachru, and T. F. Gallagher, Physical Review A 29, 2640 (1984).

[2] N. Y. Du and C. H. Greene, The Journal of Chemical Physics 85, 5430 (1986).

[3] J. Wilson, S. Saskin, Y. Meng, S. Ma, R. Dilip, A. P. Burgers, and J. D. Thompson, Trapped arrays of alkaline earth rydberg atoms in optical tweezers (2019), arXiv:1912.08754 [quant-ph].

[4] M. Aymar, C. H. Greene, and E. Luc-Koenig, Rev. Mod. Phys. 68, 1015 (1996).

[5] S. A. Bhatti, C. L. Cromer, and W. E. Cooke, Physical Review A 24, 161 (1981).

[6] U. I. Safronova and M. S. Safronova, Phys. Rev. A 79, 022512 (2009).

[7] U. Fano, Physical Review 124, 1866 (1961).

[8] B. Shore, The theory of coherent atomic excitation (Wiley, New York, 1990).

[9] I. S. Madjarov, J. P. Covey, A. L. Shaw, J. Choi, A. Kale, A. Cooper, H. Pichler, V. Schkolnik, J. R. Williams, and M. Endres, Nature Physics 16, 857 (2020).

