# 利用关联与同步的原子运动提高纠缠门保真度

Enhanced Entanglement Gate Fidelity via Correlated and Synchronized Atom Motion

**作者 / Authors**　Christopher W. Wächtler · Frederic Hummel

**出处 / Source**　[arXiv:2611.15819v1](https://arxiv.org/abs/2611.15819v1) · quant-ph · PDF 署期 2026-11-13（arXiv v1 提交于 2026-11-11）

¹ 马德里材料科学研究所（ICMM-CSIC），西班牙马德里 28049  
¹ Instituto de Ciencia de Materiales de Madrid ICMM-CSIC, Madrid 28049, Spain  
² Atom Computing，美国加利福尼亚州伯克利 94710  
² Atom Computing, Inc., Berkeley, California, 94710, USA

**来源说明**　段落、公式和引文以用户提供的 PDF 为准。正文与补充材料分别编号。

**章节**　[摘要](#abstract) · [引言](#intro) · [原子运动引起的不保真度](#motion) · [纯运动位移](#displacement) · [放宽假设 (ii)–(iv)](#finite) · [耗散耦合下的关联热原子](#thermal) · [原子运动同步：量子 vdP 振子](#vdp) · [数值结果](#results) · [讨论与结论](#discussion) · [致谢](#acknowledgments) · [文末附录](#end-matter) · [附录 A　不保真度下界](#appendix-a) · [附录 B　热原子的协方差动力学](#appendix-b) · [附录 C　门协议](#appendix-c) · [附录 D　参数](#appendix-d) · [参考文献](#references) · [补充材料](#supplement) · [SI　原子运动引起的不保真度推导](#supp-i) · [SII　拟合 $\mathcal A$、$\mathcal B$ 和 $\mathcal C$ 的具体方法](#supp-ii) · [SIII　阻塞力、交换不对称与陷阱频差](#supp-iii) · [补充材料参考文献](#refs-supp) · [术语对照](#glossary) · [阅读提示](#reading-notes)

**PDF 页码**　[PDF 第 1 页](#S001) · [PDF 第 2 页](#S006) · [PDF 第 3 页](#S014) · [PDF 第 4 页](#S022) · [PDF 第 5 页](#S025) · [PDF 第 6 页](#S037) · [PDF 第 7 页](#R014) · [PDF 第 8 页](#R047) · [PDF 第 9 页（补充材料第 1 页，未印页码）](#S043) · [PDF 第 10 页（补充材料第 2 页）](#S049) · [PDF 第 11 页（补充材料第 3 页）](#S056)

<a id="abstract"></a>
## 摘要 / Abstract

<a id="S001"></a>
**Source:** PDF 第 1 页 · S001

**Original:** Engineered collective dissipation can correlate and even synchronize the motion of quantum systems. We show that such motional correlations can suppress motion-induced errors in two-qubit controlled-phase gates based on the Rydberg blockade in neutral-atom tweezer arrays. To leading order in the Lamb–Dicke parameter, the motional contribution to the gate infidelity is determined solely by the two-atom motional occupations and correlations, and is independent of the gate protocol. We illustrate this result for correlated thermal states and synchronized quantum van der Pol oscillators. In each case, motional correlations reduce the gate infidelity relative to independent thermal atoms at finite temperature. Our results establish atomic-motion correlations as a resource for high-fidelity neutral-atom gates and may also find applications in analog quantum simulators.

**中文:** 经过设计的集体耗散可以让量子系统的运动产生关联，甚至实现同步。本文表明，在中性原子光镊阵列中，这类运动关联能够抑制基于里德堡阻塞的双量子比特受控相位门的运动误差。在 Lamb–Dicke 参数的最低非零阶，门不保真度中的运动贡献只由两个原子的运动占据数和关联决定，并且独立于门协议。我们以关联热态和同步的量子 van der Pol 振子为例说明这一结果。两种情形下，相较于有限温度下彼此独立的热原子，运动关联都降低了门不保真度。结果表明，原子运动关联可以作为实现高保真中性原子门的资源，也可能应用于模拟量子仿真器。

<a id="intro"></a>
## 引言 / Introduction

<a id="S002"></a>
**Source:** PDF 第 1 页 · S002

**Original:** Neutral atoms in optical tweezer arrays have emerged as a leading platform for scalable quantum computing [[1](#R001)–[7](#R007)], where entangling operations are typically realized as controlled-phase (CZ) gates mediated by the Rydberg blockade. Their fidelity, however, remains a central bottleneck on the path to fault tolerance [[8](#R008)–[17](#R017)]. A major error source is atomic motion [[18](#R018)]: the photon recoil accompanying Rydberg excitation, together with the thermal spread of the atomic wavepackets, entangles the qubit states with the motion. Moreover, heating accumulated over deep circuits aggravates this error, which in turn motivates elaborate schemes such as re-cooling during mid-circuit measurements [[19](#R019), [20](#R020)].

**中文:** 光镊阵列中的中性原子已成为实现可扩展量子计算的主要平台之一 [[1](#R001)–[7](#R007)]。这类平台通常利用里德堡阻塞实现受控相位（CZ）门，从而产生纠缠。但这类门的保真度仍是走向容错量子计算的关键瓶颈 [[8](#R008)–[17](#R017)]。原子运动是主要误差来源之一 [[18](#R018)]。里德堡激发伴随光子反冲，加上热运动造成的原子波包展宽，会使量子比特的内部状态与运动纠缠。随着线路加深，累积加热进一步放大这一误差，因此人们提出了在线路中途测量时重新冷却等更复杂的方案 [[19](#R019), [20](#R020)]。

<a id="S003"></a>
**Source:** PDF 第 1 页 · S003

**Original:** The standard approach is to maximally cool each atom [[13](#R013), [18](#R018), [21](#R021)–[24](#R024)]. However, since for a two-qubit gate, there are two motional degrees of freedom involved, one may wonder whether motion-correlated atoms are less prone to errors than atoms with independent stochastic motion. Realizing such correlations is by now experimentally accessible [[25](#R025), [26](#R026)]. In particular, quantum synchronization [[27](#R027)–[33](#R033)] of limit-cycle oscillators has been studied extensively in theory [[34](#R034)–[40](#R040)] and has recently been realized with a trapped ion quantum simulator [[26](#R026), [41](#R041)], where an engineered dissipative coupling [[36](#R036)] provides full control over the synchronization of two quantum van der Pol (vdP) oscillators [[26](#R026)]. This raises two questions: can correlated motion improve Rydberg-gate fidelities, and does genuine synchronized atom motion offer an advantage beyond motional correlations alone?

**中文:** 通常的做法是尽可能冷却每个原子 [[13](#R013), [18](#R018), [21](#R021)–[24](#R024)]。不过，双量子比特门涉及两个运动自由度，这就引出一个问题：运动彼此关联的原子，是否比各自随机运动的原子更不容易产生误差？如今，实验上已经可以制备这类关联 [[25](#R025), [26](#R026)]。尤其是极限环振子的量子同步 [[27](#R027)–[33](#R033)]，不仅已有大量理论研究 [[34](#R034)–[40](#R040)]，近期也在囚禁离子量子模拟器中得到实现 [[26](#R026), [41](#R041)]。在该实验中，经过设计的耗散耦合 [[36](#R036)] 可以全面控制两个量子 van der Pol（vdP）振子之间的同步 [[26](#R026)]。由此产生两个问题：关联运动能否提高里德堡门的保真度？在运动关联之外，真正的原子运动同步还能否带来额外优势？

<a id="S004"></a>
**Source:** PDF 第 1 页 · S004

**Original:** In this Letter, we show that both correlated and synchronized atomic motion enter the gate infidelity in a form independent of the specific gate protocol to leading order of the Lamb-Dicke parameter, and reduce the infidelity for all protocols considered here. We further study how the infidelity decrease depends on the atomic occupations and on equal versus unequal trap frequencies. Our results identify correlated atomic motion as an additional, so-far-unexplored knob for suppressing motional gate errors, complementary to, and independent of, atom cooling. We expect contributions to entanglement gate infidelity from motion on the order of a few $10^{-4}$ and the mechanisms discussed here achieve suppression at a comparable scale, which highlights its potential as neutral atom quantum computing technologies evolve and total gate errors enter the sub-$10^{-3}$ regime.

**中文:** 本文表明，在 Lamb–Dicke 参数的最低非零阶，关联运动与同步运动都以同一种形式进入门不保真度。这个形式与具体的门协议无关。对本文考察的所有协议，两种运动均能降低不保真度。我们还研究了这种改善如何随原子运动的占据数和陷阱频率是否相同而变化。结果说明，关联原子运动提供了一个此前尚未探索的调节手段，可以独立于原子冷却抑制运动门误差，并与冷却配合使用。我们预计，运动对纠缠门不保真度的贡献约为几个 $10^{-4}$，而这里讨论的机制可以实现同一量级的抑制。随着中性原子量子计算技术发展，总门误差降至 $10^{-3}$ 以下，这种改善将更值得关注。

<a id="motion"></a>
## 原子运动引起的不保真度 / Infidelity from atomic motion

<a id="S005"></a>
**Source:** PDF 第 1 页 · S005

**Original:** We consider the typical laser-driven Hamiltonian of two atoms trapped at distance $R_{0}$, where a laser couples the computational state $\ket{1_{i}}$ of atom $i=1,2$ to a Rydberg state $\ket{r_{i}}$. We assume that the interatomic axis is parallel to the laser axis and consider motion along this common axis. With $\hbar\equiv 1$, in the rotating frame and after rotating wave approximation in the optical transition, the Hamiltonian reads

**中文:** 考虑两个原子在相距 $R_0$ 的位置被俘获时常用的激光驱动哈密顿量。激光将第 $i=1,2$ 个原子的计算态 $\ket{1_i}$ 耦合到里德堡态 $\ket{r_i}$。假设两原子的连线平行于激光轴，并且只考虑沿这条共同轴线的运动。取 $\hbar\equiv1$，在旋转参考系中对光学跃迁作旋波近似，哈密顿量为

<a id="E1"></a>
**式 (1)** · PDF 第 1 页 · [核对原图](assets/eq-1.png)

$$
\begin{aligned} H(t)&=\sum_{i=1,2}\left[\omega_{i}a_{i}^{\dagger}a_{i}-\Delta\ket{r_{i}}\bra{r_{i}}\right]+B(R)\ket{r_{1}r_{2}}\bra{r_{1}r_{2}}\\ &+\sum_{i=1,2}\left[\frac{\Omega(t)}{2}\ket{r_{i}}\bra{1_{i}}e^{\mathrm{i}\eta(a_{i}^{\dagger}+a_{i})}+\text{h.c.}\right].\end{aligned}
$$

<a id="S006"></a>
**Source:** PDF 第 1–2 页 · S006

**Original:** Here, $\Omega(t)$ describes the gate pulse, $\Delta$ the laser detuning, and $a_{i}$ the annihilation operator of the motional mode of atom $i$ with trap frequency $\omega_{i}$. We assume that the two trap frequencies differ only slightly, $\omega_{1}\approx\omega_{2}\approx\omega$, such that both atoms can be described by a common oscillator length $\ell=(2m\omega)^{-1/2}$ and Lamb–Dicke parameter $\eta=k\ell$, with $k$ the laser wavevector. The position of atom $i$ is then $x_{i}=\ell(a_{i}^{\vphantom{\dagger}}+a_{i}^{\dagger})$, and the Rydberg interaction $B(R)$ depends on the interatomic distance $R=R_{0}+x_{2}-x_{1}$. We assume a strong blockade, $|\Omega|,|\Delta|\ll B(R_{0})$, such that the doubly excited state is populated at most virtually. Furthermore, at the beginning of the gate protocol, the motional state $\ket{\Psi_{0}}$ factorizes from the internal state. Since Eq. [(1)](#E1) couples only $\ket{1_{i}}\leftrightarrow\ket{r_{i}}$, the propagator $U(T)=\mathcal{T}\exp[-\mathrm{i}\int_{0}^{T}H(t)\,dt]$ is block diagonal in the computational basis $j\in\{00,01,10,11\}$, and its diagonal blocks act on the motional degrees of freedom alone. Since our focus is the effect of correlated atom motion on the gate fidelity, we further assume that all Rydberg population returns to the computational subspace at the end of the protocol $t=T$, such that the final motional states $\ket{\Psi_{j}}$ are normalized, and that the phases imprinted by the ideal pulse ($\eta=0$) realize the target gate. The average gate fidelity is then determined by the overlaps of the final motional states $\ket{\Psi_{j}}=\bra{j}U(T)\ket{j}\ket{\Psi_{0}}$ of the different computational states [[42](#R042)],

**中文:** 其中，$\Omega(t)$ 描述门脉冲，$\Delta$ 是激光失谐，$a_i$ 是第 $i$ 个原子运动模式的湮灭算符，对应陷阱频率 $\omega_i$。假设两个陷阱的频率仅略有差别，即 $\omega_1\approx\omega_2\approx\omega$，因此可以采用共同的振子长度 $\ell=(2m\omega)^{-1/2}$ 和 Lamb–Dicke 参数 $\eta=k\ell$，其中 $k$ 是激光波矢。第 $i$ 个原子的位置于是为 $x_i=\ell(a_i+a_i^\dagger)$，里德堡相互作用 $B(R)$ 取决于原子间距 $R=R_0+x_2-x_1$。我们假定处于强阻塞条件 $|\Omega|,|\Delta|\ll B(R_0)$，因此双激发态至多被虚占据。此外，在门协议开始时，运动态 $\ket{\Psi_0}$ 与内部态因子化。由于式 [(1)](#E1) 只耦合 $\ket{1_i}\leftrightarrow\ket{r_i}$，演化算符 $U(T)=\mathcal T\exp[-\mathrm i\int_0^T H(t)\,dt]$ 在计算基 $j\in\{00,01,10,11\}$ 中呈分块对角形式，对角块只作用于运动自由度。为了只考察关联原子运动对门保真度的影响，我们进一步假设在协议结束时 $t=T$，所有里德堡态布居均返回计算子空间，使最终的运动态 $\ket{\Psi_j}$ 归一化，并假设理想脉冲（$\eta=0$）施加的相位恰好实现目标门。于是平均门保真度取决于各计算态对应的最终运动态 $\ket{\Psi_j}=\bra{j}U(T)\ket{j}\ket{\Psi_0}$ 之间的重叠 [[42](#R042)]，

<a id="E2"></a>
**式 (2)** · PDF 第 2 页 · [核对原图](assets/eq-2.png)

$$
1-F=\frac{2}{d(d+1)}\sum_{j<j^{\prime}}\left(1-\text{Re}\braket{\Psi_{j}|\Psi_{j^{\prime}}}\right),
$$

<a id="S007"></a>
**Source:** PDF 第 2 页 · S007

**Original:** with $d=4$ throughout. The infidelity is therefore determined by the pairwise overlaps $\braket{\Psi_{j}|\Psi_{j^{\prime}}}$.

**中文:** 全文取 $d=4$。因此，不保真度由两两重叠 $\braket{\Psi_j|\Psi_{j'}}$ 决定。

<a id="displacement"></a>
## 纯运动位移 / Pure motional displacements

<a id="S008"></a>
**Source:** PDF 第 2 页 · S008

**Original:** As the focus of this Letter is to isolate the effect of correlated atom motion on the gate fidelity, let us first consider an idealized setup. To this end, we assume (i) identical trap frequencies, (ii) infinite Rydberg blockade, (iii) exchange-symmetric motional states, and (iv) instantaneous population transfer, i.e., instantaneous $\pi$-pulses separated by free evolution. These assumptions are relaxed later: lifting (ii)–(iv) still yields a closed expression for the infidelity, derived in the Supplemental Material (SM) [[43](#R043)], while unequal trap frequencies are treated numerically below.

**中文:** 本文的重点是把关联原子运动对门保真度的影响单独取出来，因此先研究一个理想化情形。我们假设 (i) 两个陷阱频率相同，(ii) 里德堡阻塞无限强，(iii) 运动态具有交换对称性，(iv) 布居转移瞬时完成，即瞬时 $\pi$ 脉冲之间只有自由演化。下文会放宽这些假设。去掉 (ii)–(iv) 后，仍可得到不保真度的闭式表达式，推导见补充材料 [[43](#R043)]。至于不同陷阱频率的情形，下文采用数值方法处理。

<a id="S009"></a>
**Source:** PDF 第 2 页 · S009

**Original:** Under assumptions (ii) and (iv), the motional wavefunction is simply displaced while keeping its original shape, i.e., $\ket{\Psi_{j}}=D_{1}(\beta_{1}^{(j)})D_{2}(\beta_{2}^{(j)})\ket{\Psi_{0}}$ with the subscript referring to the atom $i=1,2$ and the superscript to the computational basis state. The displacement operator is defined as $D(\beta)=\exp(\beta a^{\dagger}-\beta^{\ast}a)$, where $\beta$ denotes the displacement. The recoil-induced displacements scale with the Lamb-Dicke parameter $\eta$, such that $\beta_{i}^{(j)}=\mathcal{O}(\eta)$. The overlap between the two states in the computational subspaces $j$ and $j^{\prime}$ is then given by

**中文:** 在假设 (ii) 和 (iv) 下，运动波函数只发生位移，形状保持不变，即 $\ket{\Psi_j}=D_1(\beta_1^{(j)})D_2(\beta_2^{(j)})\ket{\Psi_0}$。下标指原子 $i=1,2$，上标指计算基态。位移算符定义为 $D(\beta)=\exp(\beta a^\dagger-\beta^\ast a)$，其中 $\beta$ 表示位移。反冲造成的位移随 Lamb–Dicke 参数 $\eta$ 缩放，即 $\beta_i^{(j)}=\mathcal O(\eta)$。计算子空间 $j$ 和 $j'$ 对应的两个运动态的重叠为

<a id="E3"></a>
**式 (3)** · PDF 第 2 页 · [核对原图](assets/eq-3.png)

$$
\braket{\Psi_{j}|\Psi_{j^{\prime}}}=\braket{\Psi_{0}|D_{1}(\Delta\beta_{1})D_{2}(\Delta\beta_{2})|\Psi_{0}}e^{\mathrm{i}\phi_{jj^{\prime}}},
$$

<a id="S010"></a>
**Source:** PDF 第 2 页 · S010

**Original:** where we have used the identity $D^{\dagger}(\alpha)D(\beta)=D(\beta-\alpha)\exp\left[\tfrac{1}{2}\left(\beta\alpha^{\ast}-\beta^{\ast}\alpha\right)\right]$ and defined $\Delta\beta_{i}=\beta_{i}^{(j^{\prime})}-\beta_{i}^{(j)}$. The phase in Eq. [(3)](#E3) is given by $\phi_{jj^{\prime}}=\sum_{i}\text{Im}[\beta_{i}^{(j^{\prime})}\beta_{i}^{(j)\ast}]$. Since in Eq. [(2)](#E2) only the real part of the overlap enters, and since the leading correction of $e^{\mathrm{i}\phi_{jj^{\prime}}}$ is purely imaginary, the phase can safely be neglected [[44](#R044)]. We are then left with $\braket{\Psi_{j}|\Psi_{j^{\prime}}}=\braket{\Psi_{0}|\exp(L)|\Psi_{0}}$ with $L=\sum_{i}\left(\Delta\beta_{i}a_{i}^{\dagger}-\Delta\beta_{i}^{\ast}a_{i}\right)=\mathcal{O}(\eta)$. We now assume that the motional steady state has a $U(1)$ symmetry, $a_{i}\to e^{\mathrm{i}\varphi}a_{i}$, such that in the expansion of the exponential, all odd moments of $L$ vanish identically, i.e., $\braket{L}=\braket{L^{3}}=0$, and $\braket{\exp(L)}=1+\frac{1}{2}\braket{L^{2}}+\mathcal{O}(\eta^{4})$. This $U(1)$ symmetry holds for all cases considered below, in particular also for synchronized quantum vdP oscillators, where the steady state is non-Gaussian due to the nonlinear two-phonon loss. The exchange symmetry implies equal occupations, $N\equiv\braket{a_{1}^{\dagger}a_{1}}=\braket{a_{2}^{\dagger}a_{2}}$, and a real-valued correlation $\chi\equiv\braket{a_{1}^{\dagger}a_{2}}$. Together with $\braket{a_{i}a_{i^{\prime}}}=0=\braket{a_{i}^{\dagger}a_{i^{\prime}}^{\dagger}}$, a further consequence of the $U(1)$ symmetry, this gives

**中文:** 这里用到了恒等式 $D^\dagger(\alpha)D(\beta)=D(\beta-\alpha)\exp[\tfrac12(\beta\alpha^\ast-\beta^\ast\alpha)]$，并定义 $\Delta\beta_i=\beta_i^{(j')}-\beta_i^{(j)}$。式 [(3)](#E3) 中的相位为 $\phi_{jj'}=\sum_i\mathrm{Im}[\beta_i^{(j')}\beta_i^{(j)\ast}]$。式 [(2)](#E2) 只取重叠的实部，而 $e^{\mathrm i\phi_{jj'}}$ 的最低阶修正是纯虚数，因此可以忽略这个相位 [[44](#R044)]。剩下的重叠为 $\braket{\Psi_j|\Psi_{j'}}=\bra{\Psi_0}\exp(L)\ket{\Psi_0}$，其中 $L=\sum_i(\Delta\beta_i a_i^\dagger-\Delta\beta_i^\ast a_i)=\mathcal O(\eta)$。现在假定运动稳态具有 $U(1)$ 对称性，即在 $a_i\to e^{\mathrm i\varphi}a_i$ 下不变。于是指数展开中 $L$ 的所有奇数阶矩都严格为零，即 $\braket{L}=\braket{L^3}=0$，并有 $\braket{\exp(L)}=1+\frac12\braket{L^2}+\mathcal O(\eta^4)$。下文所考察的所有情形都具有这一 $U(1)$ 对称性，包括同步的量子 vdP 振子。后者由于存在非线性双声子损耗，稳态是非高斯态。交换对称性意味着两个原子的占据数相同，$N\equiv\braket{a_1^\dagger a_1}=\braket{a_2^\dagger a_2}$，并且关联 $\chi\equiv\braket{a_1^\dagger a_2}$ 为实数。$U(1)$ 对称性还要求 $\braket{a_i a_{i'}}=0=\braket{a_i^\dagger a_{i'}^\dagger}$。合在一起便得到

<a id="E4"></a>
**式 (4)** · PDF 第 2 页 · [核对原图](assets/eq-4.png)

$$
\braket{\Psi_{j}|\Psi_{j^{\prime}}}\approx 1-\left(N+\tfrac{1}{2}\right)\sum_{i=1,2}|\Delta\beta_{i}|^{2}-2\chi\mathrm{Re}\left(\Delta\beta_{1}^{\ast}\Delta\beta_{2}\right).
$$

<a id="S011"></a>
**Source:** PDF 第 2 页 · S011

**Original:** Inserting Eq. [(4)](#E4) into the infidelity, Eq. [(2)](#E2), the motional quantities $N$ and $\chi$ factor out, while all protocol dependence is collected into two real constants:

**中文:** 把式 [(4)](#E4) 代入不保真度公式 [(2)](#E2)，可以提取出运动量 $N$ 和 $\chi$，并把所有对门协议的依赖归入两个实常数，

<a id="E5"></a>
**式 (5)** · PDF 第 2 页 · [核对原图](assets/eq-5.png)

$$
1-F=\frac{1}{d(d+1)}\left[\left(N+\tfrac{1}{2}\right)\mathcal{A}+2\chi\mathcal{B}\right]\geq\frac{\mathcal{A}/2}{d(d+1)}
$$

<a id="S012"></a>
**Source:** PDF 第 2 页 · S012

**Original:** with $\mathcal{A}\equiv\sum_{j<j^{\prime}}2\left(|\Delta\beta_{1}|^{2}+|\Delta\beta_{2}|^{2}\right)_{jj^{\prime}}$ and $\mathcal{B}\equiv\sum_{j<j^{\prime}}2\mathrm{Re}\left[\Delta\beta_{1}^{\ast}\Delta\beta_{2}\right]_{jj^{\prime}}$. Equation [(5)](#E5) separates the gate infidelity into a protocol-dependent part, encoded in the two real constants $\mathcal{A}$ and $\mathcal{B}$, and a motional part, encoded in $N$ and $\chi$, and holds for any two-mode motional state with $U(1)$ symmetry. Since $\mathcal{A}$ is a sum of non-negative terms, $\mathcal{A}\geq 0$ always, and the infidelity retains a floor $\mathcal{A}/[2d(d+1)]$ even at $N=0$ due to the zero-point fluctuations; cf. [Appendix A](#appendix-a). The correlation $\chi$, in contrast, enters through $\mathcal{B}$, a sum of $\text{Re}\left[\Delta\beta_{1}^{\ast}\Delta\beta_{2}\right]$, with no definite sign. Correlations therefore reduce the infidelity whenever $\chi\mathcal{B}<0$. For the positively correlated motional states considered below, this requires $\mathcal{B}<0$, which we find for all Rydberg-blockade gate protocols studied here.

**中文:** 其中 $\mathcal A\equiv\sum_{j<j'}2\bigl(|\Delta\beta_1|^2+|\Delta\beta_2|^2\bigr)_{jj'}$，$\mathcal B\equiv\sum_{j<j'}2\operatorname{Re}[\Delta\beta_1^\ast\Delta\beta_2]_{jj'}$。式 [(5)](#E5) 把门不保真度中的协议依赖归入两个实常数 $\mathcal A$ 和 $\mathcal B$，把运动依赖归入 $N$ 和 $\chi$。该式适用于任意具有 $U(1)$ 对称性的双模运动态。由于 $\mathcal A$ 是若干非负项之和，始终有 $\mathcal A\ge0$。即使在 $N=0$ 时，零点涨落也使不保真度保留一个下限 $\mathcal A/[2d(d+1)]$，参见[附录 A](#appendix-a)。关联 $\chi$ 则通过 $\mathcal B$ 起作用。$\mathcal B$ 是若干 $\operatorname{Re}[\Delta\beta_1^\ast\Delta\beta_2]$ 之和，符号不定。因此，只要 $\chi\mathcal B<0$，关联就能降低不保真度。对于下文考察的正关联运动态，这要求 $\mathcal B<0$，而本文研究的所有里德堡阻塞门协议都满足这个条件。

<a id="read-S012"></a>
### 解读｜补充推导：为什么误差只看二阶矩

把 $L=L_1+L_2$ 代入 $\tfrac12\langle L^2\rangle$。同一个模式只留下 $-|\Delta\beta_i|^2\langle a_ia_i^\dagger+a_i^\dagger a_i\rangle/2=-(N+\tfrac12)|\Delta\beta_i|^2$。跨模式项由 $L_1L_2=L_2L_1$ 合并后得到 $-2\chi\operatorname{Re}(\Delta\beta_1^\ast\Delta\beta_2)$。共同相位旋转使 $\langle aa\rangle$ 和 $\langle a^\dagger a^\dagger\rangle$ 为零，在这一步无需假设高斯态。交换对称性则让占据数相同，关联为实数。对 $j=01$ 与 $j'=10$，若各分支只让一颗原子获得同样的位移 $\beta$，则 $\Delta\beta=(\beta,-\beta)$，这一对分支的不重叠量为 $2|\beta|^2(N-\chi+\tfrac12)$。固定 $N$ 时，正关联降低的是差模的热涨落，零点项仍在。这里算的是六对计算分支中的一对，完整门需按式 [(2)](#E2) 求和。

<a id="finite"></a>
## 放宽假设 (ii)–(iv) / Relaxing assumptions (ii)–(iv)

<a id="S013"></a>
**Source:** PDF 第 2 页 · S013

**Original:** Equation [(5)](#E5) describes instantaneous $\pi$-pulses, perfect blockade, and equal motional states for each atom. A typical gate realized through Hamiltonian [(1)](#E1) violates each of these conditions, but each violation adds a contribution that remains fixed by the pulse protocol alone (see SM [[43](#R043)]). During a pulse of finite duration the atom occupies a coherent superposition of the computational and Rydberg states while it moves in the trap, such that the final motional state of a computational branch is no longer a simple displacement. Since the recoil couplings at different times do not commute in general, the overlaps additionally acquire an offset $\mathcal{C}$. At finite blockade, the collective Rydberg state of both atoms is light-shifted by virtual population of the doubly excited state, and the gradient of that shift exerts a force along the interatomic axis. The force modifies all protocol constants $\mathcal{A},\mathcal{B}$, and $\mathcal{C}$. Furthermore, the force is odd under exchange of the two atoms, while the photon recoil is even, so the interference between the two perturbations is sensitive only to motional moments that are odd under exchange. Relaxing assumption (iii) therefore introduces the occupation imbalance $\delta n=\braket{n_{2}}-\braket{n_{1}}$, and an imaginary-valued correlation $\varkappa=\text{Im}\braket{a^{\dagger}_{1}a_{2}}$. Exchanging the atoms changes both the sign of the moments and the protocol constants. To leading order in $\eta$, we then find (see SM [[43](#R043)])

**中文:** 式 [(5)](#E5) 对应瞬时 $\pi$ 脉冲、完美阻塞以及两个原子具有相同的运动态。由哈密顿量 [(1)](#E1) 实现的典型门会偏离这三个条件，但每放宽一个条件，新增贡献的系数仍只由脉冲协议决定，见补充材料 [[43](#R043)]。在有限时长的脉冲中，原子一边在陷阱中运动，一边处于计算态与里德堡态的相干叠加中，因此一个计算分支的最终运动态不能简单地用位移描述。由于不同时刻的反冲耦合通常不对易，重叠还会多出一个偏置项 $\mathcal C$。当阻塞有限时，双激发态的虚布居会使两原子的集体里德堡态产生光移。这个光移的梯度沿原子连线施加力。该力改变全部三个协议常数 $\mathcal A$、$\mathcal B$ 和 $\mathcal C$。此外，交换两个原子时，这个力变号，而光子反冲保持不变，所以二者的干涉只对交换下为奇的运动矩敏感。放宽假设 (iii) 因而引入占据数不平衡 $\delta n=\braket{n_2}-\braket{n_1}$，以及关联的虚部 $\varkappa=\operatorname{Im}\braket{a_1^\dagger a_2}$。交换原子时，这些矩和相应的协议常数都会变号。保留 $\eta$ 的最低非零阶可得下式，见补充材料 [[43](#R043)]。

<a id="E6"></a>
**式 (6)** · PDF 第 2 页 · [核对原图](assets/eq-6.png)

$$
1-F=\frac{\left(\bar{N}+\tfrac{1}{2}\right)\mathcal{A}+2\chi\mathcal{B}+\mathcal{C}+\delta n\mathcal{D}+2\varkappa\mathcal{E}}{d(d+1)}\geq\frac{\mathcal{A}/2+\mathcal{C}}{d(d+1)},
$$

<a id="S014"></a>
**Source:** PDF 第 3 页 · S014

**Original:** where $\bar{N}=(\braket{n_{1}}+\braket{n_{2}})/2$ is the mean occupation and $\chi=\text{Re}\braket{a_{1}^{\dagger}a_{2}}$ the real part of the correlation. The constants $\mathcal{A}$–$\mathcal{E}$ are properties of the protocol and are derived in the SM [[43](#R043)]. The infidelity is bounded from below by the vacuum; cf. [Appendix A](#appendix-a). Unequal trap frequencies, i.e. assumption (i), affect the gate only through the motional steady state and are treated numerically below.

**中文:** 其中 $\bar N=(\braket{n_1}+\braket{n_2})/2$ 是平均占据数，$\chi=\operatorname{Re}\braket{a_1^\dagger a_2}$ 是关联的实部。$\mathcal A$ 至 $\mathcal E$ 由门协议决定，推导见补充材料 [[43](#R043)]。不保真度的下界是真空运动态对应的值，参见[附录 A](#appendix-a)。两个陷阱的频率不等时，也就是放宽假设 (i) 后，频差只通过运动稳态影响门。下文将对此作数值分析。

<a id="read-S014"></a>
### 解读｜如何理解「与门协议无关」

式 [(6)](#E6) 中，不同门协议共用 $\bar N,\chi,\delta n,\varkappa$ 这一组运动变量和同一种线性形式。系数 $\mathcal A$ 至 $\mathcal E$ 以及不保真度的数值仍随门脉冲和阻塞而变。对交换对称态，固定 $\bar N$ 后，有 $\partial(1-F)/\partial\chi=2\mathcal B/[d(d+1)]$。正关联能改善保真度，取决于 $\mathcal B<0$。

<a id="thermal"></a>
## 耗散耦合下的关联热原子 / Dissipatively correlated thermal atoms

<a id="S015"></a>
**Source:** PDF 第 3 页 · S015

**Original:** While Eqs. [(5)](#E5) and [(6)](#E6) hold for any two-mode motional state with $U(1)$ symmetry, we now consider two specific models of the atomic motion. In the first, the atoms are independently damped at rate $\gamma$ toward thermal occupations $\bar{n}_{i}$, and additionally coupled through a dissipative interaction of strength $V$. The dynamics is then described by a Lindblad equation

**中文:** 式 [(5)](#E5) 和式 [(6)](#E6) 适用于任意具有 $U(1)$ 对称性的双模运动态。下面考虑原子运动的两个具体模型。第一个模型中，每个原子以速率 $\gamma$ 独立弛豫至热占据数 $\bar n_i$，同时又受到强度为 $V$ 的耗散耦合。其动力学由以下 Lindblad 方程描述，

<a id="E7"></a>
**式 (7)** · PDF 第 3 页 · [核对原图](assets/eq-7.png)

$$
\dot{\varrho}=\sum_{i=1,2}\mathcal{L}_{i}(\bar{n}_{i},\gamma)\varrho+V\mathcal{D}[a_{1}-a_{2}]\varrho,
$$

<a id="S016"></a>
**Source:** PDF 第 3 页 · S016

**Original:** where $\mathcal{L}_{i}(\bar{n}_{i},\gamma)\varrho=-\mathrm{i}\omega_{i}[a_{i}^{\dagger}a_{i},\varrho]+\gamma\bar{n}_{i}\mathcal{D}[a_{i}^{\dagger}]\varrho+\gamma(1+\bar{n}_{i})\mathcal{D}[a_{i}]\varrho$ are the single-atom thermalizing Liouvillians, with trap frequency $\omega_{i}$, and $\mathcal{D}[O]\varrho=O\varrho O^{\dagger}-\{O^{\dagger}O,\varrho\}/2$. For $V=0$ this describes two independent thermal atoms with steady state occupation $\braket{n_{i}}=\bar{n}_{i}$ and $\chi=0$. For $V>0$, the coupling correlates the two atoms, and since all jump operators entering Eq. [(7)](#E7) are linear in the operators, the steady state remains Gaussian and is fully characterized by the covariance matrix. Solving the resulting Lyapunov equation for equal trap frequencies $\omega_{1}=\omega_{2}$ (see [App. B](#appendix-b)) gives

**中文:** 其中 $\mathcal L_i(\bar n_i,\gamma)\varrho=-\mathrm i\omega_i[a_i^\dagger a_i,\varrho]+\gamma\bar n_i\mathcal D[a_i^\dagger]\varrho+\gamma(1+\bar n_i)\mathcal D[a_i]\varrho$ 是单原子热化刘维尔算符，$\omega_i$ 是陷阱频率，且 $\mathcal D[O]\varrho=O\varrho O^\dagger-\{O^\dagger O,\varrho\}/2$。$V=0$ 时，模型描述两个独立的热原子，其稳态占据数为 $\braket{n_i}=\bar n_i$，且 $\chi=0$。$V>0$ 时，耦合在两个原子间建立关联。由于式 [(7)](#E7) 中的所有跳跃算符都是线性的，稳态仍是高斯态，完全由协方差矩阵决定。当陷阱频率相等，即 $\omega_1=\omega_2$ 时，求解相应的 Lyapunov 方程可得下式，见[附录 B](#appendix-b)。

<a id="E8"></a>
**式 (8)** · PDF 第 3 页 · [核对原图](assets/eq-8.png)

$$
N_{+}=\frac{\bar{n}_{1}+\bar{n}_{2}}{2},\quad N_{-}=\frac{N_{+}\gamma}{\gamma+2V},\quad\delta n=\delta\bar{n}\frac{\gamma}{\gamma+V}
$$

<a id="S017"></a>
**Source:** PDF 第 3 页 · S017

**Original:** where the common and differential mode occupations are $N_{\pm}=\bar{N}\pm\chi$ and $\delta\bar{n}=\bar{n}_{2}-\bar{n}_{1}$. Furthermore, $\varkappa=0$. The common mode is therefore unaffected by the dissipative coupling, while the differential mode is damped toward its ground state, which is precisely the lever for reducing the infidelity through correlated atom motion. A bath imbalance $\delta\bar{n}\neq 0$ adds the term $\delta n\mathcal{D}$, whose sign depends on the protocol and on which atom has the larger bath occupation, though this contribution is small for realistic parameters (see below).

**中文:** 其中，共模和差模的占据数为 $N_\pm=\bar N\pm\chi$，且 $\delta\bar n=\bar n_2-\bar n_1$。此外，$\varkappa=0$。因此，耗散耦合不改变共模，却把差模向其基态阻尼。这正是利用关联运动降低不保真度的途径。如果两热浴的占据数不等，即 $\delta\bar n\ne0$，还会出现 $\delta n\mathcal D$ 项。它的符号取决于门协议和哪个原子的热浴占据数较大，不过在实际参数下这一贡献很小，见下文。

<a id="read-S017"></a>
### 解读｜补充推导：集体耗散冷却哪个模式

代入 $a_-=(a_1-a_2)/\sqrt2$，有 $V\mathcal D[a_1-a_2]=2V\mathcal D[a_-]$。令 $n_{\rm b}=(\bar n_1+\bar n_2)/2$，等频时两个模式的对角二阶矩分别满足 $\dot N_+=-\gamma N_++\gamma n_{\rm b}$ 和 $\dot N_-=-(\gamma+2V)N_-+\gamma n_{\rm b}$。令左端为零便得到式 [(8)](#E8) 中的两个占据数。提高 $V$ 直接压低 $N_-$；在固定热浴占据数时，$N_+$ 仍由热浴决定。

<a id="vdp"></a>
## 原子运动同步：量子 vdP 振子 / Synchronized atomic motion: quantum vdP oscillators

<a id="S018"></a>
**Source:** PDF 第 3 页 · S018

**Original:** As a second model, we consider synchronized limit-cycle oscillators and ask whether genuine quantum synchronization, beyond simple motional correlations, can provide an additional fidelity advantage over the correlated-thermal case. We consider the paradigmatic model of mutual quantum synchronization: two quantum vdP oscillators coupled dissipatively [[26](#R026), [36](#R036)]

**中文:** 第二个模型采用同步的极限环振子，用来考察真正的量子同步能否在简单的运动关联之外，进一步提高保真度。我们选取量子互同步的典型模型，也就是通过耗散相耦合的两个量子 vdP 振子 [[26](#R026), [36](#R036)]，

<a id="E9"></a>
**式 (9)** · PDF 第 3 页 · [核对原图](assets/eq-9.png)

$$
\dot{\varrho}=\sum_{i=1,2}\mathcal{L}_{i}^{\mathrm{(vdP)}}(\kappa_{+},\kappa_{-})\varrho+V\mathcal{D}[a_{1}-a_{2}]\varrho,
$$

<a id="S019"></a>
**Source:** PDF 第 3 页 · S019

**Original:** with $\mathcal{L}_{i}^{\mathrm{(vdP)}}(\kappa_{+},\kappa_{-})\varrho=-\mathrm{i}\omega_{i}[a_{i}^{\dagger}a_{i},\varrho]+\kappa_{+}\mathcal{D}[a_{i}^{\dagger}]\varrho+\kappa_{-}\mathcal{D}[a_{i}^{2}]\varrho$ the single-atom limit-cycle Liouvillians. The two-phonon loss $\mathcal{D}[a_{i}^{2}]$, analogous to the nonlinear dissipation of a classical Stuart–Landau oscillator, stabilizes a limit cycle with no preferred phase for each atom at $V=0$. For $V>0$, the dissipative coupling synchronizes the two phases, in direct analogy to classical synchronization [[45](#R045), [46](#R046)]. Unlike the thermal case, there is no closed form for $\braket{n_{i}}$ and $\braket{a_{1}^{\dagger}a_{2}}$, so we determine them numerically below.

**中文:** 其中 $\mathcal L_i^{(\mathrm{vdP})}(\kappa_+,\kappa_-)\varrho=-\mathrm i\omega_i[a_i^\dagger a_i,\varrho]+\kappa_+\mathcal D[a_i^\dagger]\varrho+\kappa_-\mathcal D[a_i^2]\varrho$ 为单原子极限环的刘维尔算符。双声子损耗 $\mathcal D[a_i^2]$ 类似于经典 Stuart–Landau 振子的非线性耗散。$V=0$ 时，它让每个原子形成稳定的极限环，且不偏向任何相位。$V>0$ 时，耗散耦合使两者的相位同步，与经典同步直接对应 [[45](#R045), [46](#R046)]。与热原子的情形不同，$\braket{n_i}$ 和 $\braket{a_1^\dagger a_2}$ 没有闭式表达式，因此下文用数值方法求出它们。

<a id="results"></a>
## 数值结果 / Numerical results

<a id="S020"></a>
**Source:** PDF 第 3 页 · S020

**Original:** We now analyze correlated atom motion for specific gate protocols. We first retain assumptions (i) and (iii), i.e., equal trap frequencies and exchange-symmetric motional states, so that $\delta n=\varkappa=0$ in Eq. [(6)](#E6) and only the terms involving $\mathcal{A}$, $\mathcal{B}$, and $\mathcal{C}$ remain. In the following we refer to the three different motional ensembles as *uncorrelated* for the case of independent thermal atomic motion, *correlated* if the atoms are thermal but interact dissipatively ($V>0$) and *synchronized* for the vdP oscillators. The main panel of [Fig. 1a](#F001) shows the infidelity as a function of the correlation $\chi$ at fixed mean occupation for the time-optimal protocol at finite Rydberg blockade (see [App. C](#appendix-c)). At each $V$, we adjust the single-atom dissipation ($\gamma$ and $\bar{n}$ for the correlated, the ratio $\kappa_{+}/\kappa_{-}$ for the synchronized ensemble) such that $\braket{n}$ remains fixed, which isolates the effect of the correlation. The resulting motional steady states are then used as input for full simulations of the gate protocol. Increasing the motional correlation reduces the infidelity, and both ensembles collapse onto the same line. This confirms that, to leading order in $\eta$ the motional state enters only through its second moments. Because $V$ leaves the common mode occupation $N_{+}$ unchanged, the latter sets a finite infidelity floor that cannot be removed by increasing the dissipative coupling $V$ alone. Thus, in [Fig. 1a](#F001), the markers accumulate and approach a finite value of $1-F$ even though $V$ is further increased.

**中文:** 接下来针对具体的门协议分析关联的原子运动。我们先保留假设 (i) 和 (iii)，即陷阱频率相等、运动态具有交换对称性。于是式 [(6)](#E6) 中 $\delta n=\varkappa=0$，只留下含 $\mathcal A$、$\mathcal B$ 和 $\mathcal C$ 的项。下文将三种运动系综分别称为「无关联」系综，即两个原子各自作独立的热运动；「关联」系综，即热原子间存在耗散相互作用（$V>0$）；以及「同步」系综，即 vdP 振子。[图 1a](#F001) 的主图给出了有限里德堡阻塞下，时间最优协议的不保真度如何随关联 $\chi$ 变化，其中平均占据数固定，协议见[附录 C](#appendix-c)。对每个 $V$，我们调整单原子耗散参数，也就是关联系综的 $\gamma$ 和 $\bar n$，或同步系综的比值 $\kappa_+/\kappa_-$，使 $\braket{n}$ 保持固定，从而单独考察关联的效应。所得运动稳态随后作为完整门演化模拟的输入。运动关联越强，不保真度越低，两个系综的数据落在同一条线上。这验证了在 $\eta$ 的最低非零阶，运动态仅通过其二阶矩影响门。由于 $V$ 不改变共模占据数 $N_+$，共模会设定一个有限的不保真度下限，仅靠提高耗散耦合 $V$ 无法消除。因此，即使继续增大 $V$，[图 1a](#F001) 的数据点也只是逐渐聚拢，趋向一个有限的 $1-F$。

<a id="F001"></a>
### 图 1 / Figure 1

**Source:** PDF 第 4 页 · [C001](#C001)

**Placed near:** [S020](#S020)

![图 1 / Figure 1](assets/figure-1.png)

<a id="C001"></a>
**Original caption:** (a) Infidelity $1-F$ versus correlation $\chi$ at fixed occupation $\braket{n_{1}}=\braket{n_{2}}$ for the time-optimal protocol at finite Rydberg blockade and exchange-symmetric motional states ($\delta n=\varkappa=0$). The Rydberg blockade depends on the instantaneous interatomic distance so that it fluctuates with the atomic motion. Uncorrelated states correspond to $\chi=0$. Increasing the dissipative coupling $V$ correlates the atoms, producing the same dependence of the infidelity on $\chi$ for the correlated (triangles) and synchronized ensemble (squares). The markers correspond to full gate simulations and the lines are guides to the eye. Inset: Exact infidelity $(1-F)_{\mathrm{exact}}$ from full gate simulations versus the prediction $(1-F)_{\mathrm{pred}}$ of Eq. [(6)](#E6) for three gate protocols at finite and infinite blockade. (b) Infidelity as a function of dissipative coupling $V$ for the time-optimal protocol and exchange-symmetric motional states. Correlated-thermal atoms (dashed) and vdP oscillators (solid) start from the same mean occupation at $V=0$. The correlated-thermal ensembles are chosen to match the occupation of the vdP oscillator at $V=0$. The vdP oscillators reach lower infidelity over most of the coupling range. Beyond the crossings (dotted vertical lines), the correlated ensemble becomes favorable. Inset: trajectories of the collective-mode occupations $N_{\pm}$ as $V$ is increased starting at the green dot ($V=0$). Gray lines are contours of constant $1-F$, with lower infidelity downward, while the colored lines connect points on the two trajectories at equal $V$. (c) Dependence of the infidelity on trap-frequency mismatch $\Delta\omega$. At each $\Delta\omega$ the mean occupation is held at its $\Delta\omega=0$ value $\bar{N}=0.3$ by readjusting $\kappa_{+}$ (synchronized) or the bath occupation (correlated), with $V$ and $\kappa_{-}$ fixed. As $\Delta\omega$ increases, the infidelity rises toward the uncorrelated value. Dashed lines: $\theta=0$. Solid lines: $\theta=\theta^{\ast}=\arg\langle a_{1}^{\dagger}a_{2}\rangle$, which tracks the detuning-induced phase. Inset: $\chi$ versus $\theta$ for the correlated ensemble. The maximum shifts to $\theta^{\ast}$ as $\Delta\omega$ is increased.

**中文图注:** (a) 有限里德堡阻塞下的时间最优协议。在运动态具有交换对称性（$\delta n=\varkappa=0$）、占据数 $\braket{n_1}=\braket{n_2}$ 固定时，绘出不保真度 $1-F$ 随关联 $\chi$ 的变化。里德堡阻塞取决于瞬时原子间距，因此随原子运动涨落。$\chi=0$ 对应无关联态。增大耗散耦合 $V$ 会在两原子间建立关联，关联系综（三角形）和同步系综（方块）的不保真度对 $\chi$ 的依赖相同。标记来自完整门模拟，曲线用于辅助读图。插图比较有限和无限阻塞下三种门协议的完整模拟结果 $(1-F)_{\mathrm{exact}}$ 与式 [(6)](#E6) 的预测 $(1-F)_{\mathrm{pred}}$。 (b) 时间最优协议在交换对称运动态下的不保真度随耗散耦合 $V$ 的变化。关联热原子（虚线）和 vdP 振子（实线）在 $V=0$ 时具有相同的平均占据数。关联热系综的初始占据数选为与 $V=0$ 时的 vdP 振子相同。在大部分耦合区间内，vdP 振子达到较低的不保真度。越过交点（竖直点线）后，关联系综占优。插图展示 $V$ 从绿点（$V=0$）开始增大时，集体模占据数 $N_\pm$ 的轨迹。灰线是等 $1-F$ 线，越向下不保真度越低。彩色线连接两条轨迹上 $V$ 相等的点。 (c) 不保真度随陷阱频差 $\Delta\omega$ 的变化。固定 $V$ 和 $\kappa_-$，针对每个 $\Delta\omega$，调节同步系综的 $\kappa_+$ 或关联系综的热浴占据数，使平均占据数保持在 $\Delta\omega=0$ 时的值 $\bar N=0.3$。随着 $\Delta\omega$ 增大，不保真度升高并趋近无关联情形的值。虚线对应 $\theta=0$，实线对应跟随频差引起的相位的 $\theta=\theta^\ast=\arg\langle a_1^\dagger a_2\rangle$。插图给出了关联系综的 $\chi$ 随 $\theta$ 的变化。增大 $\Delta\omega$ 后，最大值移至 $\theta^\ast$。

<a id="S021"></a>
**Source:** PDF 第 3 页 · S021

**Original:** The inset of [Fig. 1a](#F001) shows the exact infidelity $(1-F)_{\mathrm{exact}}$ from the gate simulations versus the prediction $(1-F)_{\mathrm{pred}}$ of Eq. [(6)](#E6) at $\delta n=\varkappa=0$, for three different gate protocols (see [App. C](#appendix-c)) at finite and infinite Rydberg blockade. For each protocol, we fit $\mathcal{A}$, $\mathcal{B}$, and $\mathcal{C}$ to the uncorrelated and correlated ensembles only, and use the resulting constants to predict the infidelity of the synchronized ensemble without any free parameter (see SM [[43](#R043)] for details). Since the synchronized steady state is non-Gaussian, its agreement with the prediction provides an independent test that, to leading order in $\eta$, the motional state enters the infidelity only through its second moments.

**中文:** [图 1a](#F001) 的插图将门模拟得到的精确不保真度 $(1-F)_{\mathrm{exact}}$ 与式 [(6)](#E6) 在 $\delta n=\varkappa=0$ 时的预测 $(1-F)_{\mathrm{pred}}$ 进行比较，覆盖三种门协议在有限和无限里德堡阻塞下的结果，见[附录 C](#appendix-c)。对每种协议，我们仅使用无关联和关联系综拟合 $\mathcal A$、$\mathcal B$ 和 $\mathcal C$，随后用所得常数预测同步系综的不保真度，不再引入自由参数，详见补充材料 [[43](#R043)]。由于同步稳态是非高斯的，预测与模拟一致就提供了一项独立检验，支持运动态在 $\eta$ 的最低非零阶仅通过二阶矩进入不保真度。

<a id="read-S021"></a>
### 解读｜图 1a：拟合与检验用哪些数据

主图固定每个原子的占据数（图例为 0.35 和 0.7），以 $\chi=0$ 的独立热态为基线。插图比较三种双量子比特脉冲、有限与无限阻塞下的完整数值传播和二阶预测。作者用热态数据拟合系数，非高斯的 vdP 数据用于检验。这些点是模拟，纵轴是平均门不保真度 $1-F$，并未测量硬件门误差、态制备开销或达到指定目标误差所需的时间。[图 1b](#F001) 的同耦合强度比较则只在 $V=0$ 匹配占据数。

<a id="S022"></a>
**Source:** PDF 第 3–4 页 · S022

**Original:** To leading order in $\eta$, the gate infidelity depends only on $\braket{n}$ and $\chi$. The dissipative coupling strength $V$ determines which values of $\braket{n}$ and $\chi$ the correlated and the synchronized ensemble can reach and by holding $\braket{n}$ fixed in [Fig. 1a](#F001), we removed their differences. [Figure 1b](#F001) shows the infidelity as a function of $V$, with both ensembles starting from the same mean occupation $\bar{n}$ at $V=0$, set for the vdP oscillators by the ratio $\kappa_{+}/\kappa_{-}$. For all occupations considered, the synchronized ensemble (solid lines) reaches a lower infidelity than the correlated one (dashed lines) over a wide range of coupling strength $V$, until the curves cross and the ordering reverses. The advantage at small $V$ originates from the limit-cycle structure of the vdP oscillators. Their amplitude is stabilized by the nonlinear damping, and only the phase is free to diffuse, so that, as for classical limit-cycle oscillators, a weak coupling suffices to lock the phases of the two atoms. For thermal atoms, in contrast, amplitude and phase fluctuate alike, and the coupling must compete with the full thermal relaxation to correlate the motion. A complementary perspective is provided by the inset, which shows representative trajectories in the $(N_{+},N_{-})$-plane as $V$ is increased. For the correlated thermal atoms, the coupling acts only on the differential mode, so the trajectory is a vertical line at fixed $N_{+}$. The nonlinear dissipation of the vdP oscillators, by contrast, couples the two modes, such that both $N_{-}$ and $N_{+}$ decrease, and the trajectory reaches lower values of both at the same $V$ (colored lines connect points of equal $V$).

**中文:** 在 $\eta$ 的最低非零阶，门不保真度只取决于 $\braket{n}$ 和 $\chi$。耗散耦合强度 $V$ 决定关联系综和同步系综各自能达到怎样的 $\braket{n}$ 和 $\chi$。[图 1a](#F001) 固定了 $\braket{n}$，消除了这两类系综在该量上的差别。[图 1b](#F001) 给出了不保真度随 $V$ 的变化。两种系综在 $V=0$ 时有相同的平均占据数 $\bar n$，对 vdP 振子而言，这个初值由 $\kappa_+/\kappa_-$ 决定。对所有考察的占据数，同步系综（实线）在相当宽的耦合强度区间里都比关联系综（虚线）的不保真度低，直到两条曲线相交，优劣次序反转。小 $V$ 时的优势源于 vdP 振子的极限环结构。非线性阻尼稳定了振幅，只有相位可以自由扩散。因此，和经典极限环振子一样，较弱的耦合就足以锁定两原子的相位。热原子的振幅与相位都在涨落，耦合则必须与整个热弛豫过程竞争，才能建立运动关联。插图从另一个角度展示了这一差别，给出 $V$ 逐渐增大时在 $(N_+,N_-)$ 平面上的代表性轨迹。对关联热原子，耦合只作用于差模，所以轨迹是 $N_+$ 固定的竖线。vdP 振子的非线性耗散则把两个模式耦合起来，使 $N_-$ 和 $N_+$ 都下降。在同一 $V$ 处，两者都能降到更低的值。彩色连线连接相同 $V$ 对应的点。

<a id="S023"></a>
**Source:** PDF 第 4 页 · S023

**Original:** Relaxing assumption (iii) while retaining equal trap frequencies leaves Eq. [(6)](#E6) valid. The exchange-asymmetric terms $\delta n\mathcal{D}$ and $2\varkappa\mathcal{E}$ are negligible for realistic interatomic spacings, whereas the exchange-symmetric force contribution (i.e. the blockade light shift) is comparable to the errors from photon recoil and is likewise suppressed by correlations. Exchange-asymmetric motional states, such as unequal occupations of the two atoms, have correspondingly only a minor effect on the gate fidelity; see SM [[43](#R043)] for more details.

**中文:** 保持陷阱频率相等而放宽假设 (iii) 时，式 [(6)](#E6) 依然成立。在现实的原子间距下，交换反对称项 $\delta n\mathcal D$ 和 $2\varkappa\mathcal E$ 小到可以忽略；交换对称的力贡献（即阻塞光移）则与光子反冲误差量级相当，同样会受到关联抑制。因此，两个原子占据数不同等交换不对称运动态，对门保真度的影响很小，详见补充材料 [[43](#R043)]。

<a id="S024"></a>
**Source:** PDF 第 4 页 · S024

**Original:** Relaxing assumption (i), in contrast, has a significant effect on the infidelity. For unequal trap frequencies, the relative phase between the atoms gets pulled away, such that at steady state, the correlation $\braket{a_{1}^{\dagger}a_{2}^{\vphantom{\dagger}}}$ acquires a phase lag and is reduced in amplitude. To mitigate the phase lag, we introduce a relative phase $\theta$ in the dissipative coupling in Eqs. [(7)](#E7) and [(9)](#E9) to $V\mathcal{D}[a_{1}-e^{\mathrm{i}\theta}a_{2}]$. [Figure 1c](#F001) shows the infidelity as a function of $\Delta\omega$. To isolate the effect of frequency mismatch, we fix $\bar{N}=0.3$ by adjusting $\kappa_{+}$ for the vdP oscillators and $\bar{n}$ for the thermal oscillators, using the same coupling $V=\kappa_{-}$ for both. At $\Delta\omega=0$, this corresponds to the point $V/\kappa_{-}=1.0$ on the $\braket{n}=0.3$ ($\kappa_{+}/\kappa_{-}=0.05$) curve in [Fig. 1b](#F001). For $\theta=0$, the infidelity increases with $\Delta\omega$ for both ensembles, and the vdP oscillators eventually become less favorable than the correlated ones, despite starting from a substantially lower infidelity. However, as shown in the inset of [Fig. 1c](#F001), by tuning $\theta$ one can maximize the correlation $\chi$, and by choosing the optimal phase $\theta^{\ast}$ at each $\Delta\omega$ one can suppress part of the increase in infidelity (solid lines in the main panel). With this adjustment, the synchronized ensemble retains a lower infidelity than the correlated one.

**中文:** 放宽假设 (i) 则显著影响不保真度。当陷阱频率不同时，两原子的相对相位被拉偏，使稳态关联 $\braket{a_1^\dagger a_2}$ 出现相位滞后，幅值也随之减小。为减轻相位滞后，我们在式 [(7)](#E7) 和式 [(9)](#E9) 的耗散耦合中引入相对相位 $\theta$，将其改为 $V\mathcal D[a_1-e^{\mathrm i\theta}a_2]$。[图 1c](#F001) 给出了不保真度随 $\Delta\omega$ 的变化。为了单独考察频率失配的影响，我们调节 vdP 振子的 $\kappa_+$ 和热振子的 $\bar n$，使 $\bar N=0.3$ 固定，并对两种系综采用相同的耦合 $V=\kappa_-$。当 $\Delta\omega=0$ 时，这对应[图 1b](#F001) 上 $\braket{n}=0.3$（$\kappa_+/\kappa_-=0.05$）曲线中的 $V/\kappa_-=1.0$。在 $\theta=0$ 时，两种系综的不保真度都随 $\Delta\omega$ 上升。vdP 振子起初的不保真度明显更低，但最终会高于关联系综。不过，[图 1c](#F001) 的插图显示，通过调节 $\theta$ 可以使关联 $\chi$ 最大化。对每个 $\Delta\omega$ 选择最优相位 $\theta^\ast$，就能抑制不保真度的部分增幅，见主图中的实线。经此调节，同步系综的不保真度仍低于关联系综。

<a id="discussion"></a>
## 讨论与结论 / Discussion and conclusions

<a id="S025"></a>
**Source:** PDF 第 4–5 页 · S025

**Original:** In this Letter, we have shown that correlated atomic motion provides an additional route to reducing motional errors in Rydberg-blockade gates. In particular, correlating thermal atoms dissipatively already improves the fidelity, while synchronized quantum van der Pol oscillators can provide an additional advantage in regimes where the nonlinear dynamics reshapes the motional correlations. In our analysis, we deliberately isolate the roles of occupation, correlations, symmetry breaking, and trap-frequency mismatch in order to study the underlying mechanisms. In an experimental implementation, however, these quantities will generally not be independently tunable, and their interplay will depend on the specific platform and coupling scheme. A more complete optimization therefore requires a system-specific treatment. Extending our analysis beyond $U(1)$-symmetric states, e.g., to squeezed states as recently demonstrated in optical tweezers [[47](#R047)], could reveal further ways to mitigate motional errors.

**中文:** 本文表明，关联原子运动为抑制里德堡阻塞门的运动误差提供了另一条途径。利用耗散在热原子间建立关联，就已经能提高保真度。当非线性动力学改变运动关联时，同步的量子 van der Pol 振子还可能带来额外优势。为弄清背后的机制，我们在分析中分别考察了占据数、关联、对称性破缺和陷阱频率失配的作用。但在实际实验中，这些量一般无法独立调节，它们如何共同起作用取决于具体平台和耦合方案。因此，更全面的优化需要针对所用系统展开。把分析推广到超出 $U(1)$ 对称范围的运动态，例如近期已在光镊中实现的压缩态 [[47](#R047)]，或许还能找到缓解运动误差的其他办法。

<a id="S026"></a>
**Source:** PDF 第 5 页 · S026

**Original:** Beyond quantum gates, correlated atomic motion may also be relevant for analog quantum simulation with Rydberg tweezer arrays. Through the position dependence of the Rydberg interactions, atomic motion couples to the spin degrees of freedom, giving rise to spin-phonon coupling and distortions of the atomic configuration [[48](#R048)], which can result in bond disorder and act as a source of decoherence that limits the coherent spin dynamics [[49](#R049), [50](#R050)]. Such effects may be particularly relevant in frustrated systems, where small changes in the interaction geometry can influence the competition between different spin configurations. This raises the possibility that correlations or synchronization of the motional degrees of freedom could provide an additional means of controlling such effects. Whether and to what extent this can help protect the frustrated spin physics or facilitate the preparation of the corresponding target states is an interesting direction for future work.

**中文:** 除了量子门，关联原子运动也可能对利用里德堡光镊阵列开展模拟量子仿真有意义。由于里德堡相互作用随位置变化，原子运动会与自旋自由度耦合，引发自旋–声子耦合，并使原子的空间构型发生畸变 [[48](#R048)]。这可能造成键无序，成为限制相干自旋动力学的退相干来源 [[49](#R049), [50](#R050)]。在受挫系统中，这些效应可能尤其重要，因为相互作用几何构型的细微变化就可能改写不同自旋构型之间的竞争。因此，建立运动自由度之间的关联或同步，或许可以提供另一种控制这些效应的手段。它能否以及在多大程度上保护受挫自旋物理，或有助于制备相应的目标态，是值得后续研究的问题。

<a id="acknowledgments"></a>
## 致谢 / Acknowledgments

<a id="S027"></a>
**Source:** PDF 第 5 页 · S027

**Original:** The authors thank Qiming Wu, Jeffrey M. Epstein, and Johannes Agerskov for helpful comments. C.W.W. received funding from the European Union’s Horizon Europe research and innovation programme under the Marie Skłodowska-Curie Actions (MSCA) grant agreement No. 101149948. Views and opinions expressed are, however, those of the author(s) only and do not necessarily reflect those of the European Union or the European Research Council. Neither the European Union nor the granting authority can be held responsible for them.

**中文:** 作者感谢 Qiming Wu、Jeffrey M. Epstein 和 Johannes Agerskov 提出的有益意见。C.W.W. 获得欧盟“地平线欧洲”研究与创新计划资助，资助来自玛丽·斯克沃多夫斯卡-居里行动（MSCA），协议编号为 101149948。本文表达的观点和意见仅代表作者，不一定反映欧盟或欧洲研究委员会的立场。欧盟与资助机构均不对这些观点和意见负责。

<a id="end-matter"></a>
## 文末附录 / End matter

<a id="appendix-a"></a>
### 附录 A　不保真度下界 / Appendix A: Lower bound on the infidelity

<a id="S028"></a>
**Source:** PDF 第 5 页 · S028

**Original:** Here we show that, for any motional state with $U(1)$ symmetry, the infidelity in Eq. [(6)](#E6) is bounded from below by its value for the motional ground state. Since all Rydberg population returns to the computational subspace, the final motional states $\ket{\Psi_{j}}$ are normalized. With the ideal gate phases absorbed into $\ket{\Psi_{j}}$, each term in Eq. [(2)](#E2) can therefore be written as

**中文:** 这里证明，对任意具有 $U(1)$ 对称性的运动态，式 [(6)](#E6) 给出的不保真度都以运动基态的相应值为下界。由于全部里德堡布居都返回计算子空间，最终的各个运动态 $\ket{\Psi_j}$ 均已归一化。把理想门的相位吸收到 $\ket{\Psi_j}$ 中后，式 [(2)](#E2) 的每一项都可以写成

<a id="E10"></a>
**式 (10)** · PDF 第 5 页 · [核对原图](assets/eq-10.png)

$$
1-\mathrm{Re}\braket{\Psi_{j}|\Psi_{j^{\prime}}}=\tfrac{1}{2}\left(\bra{\Psi_{j}}-\bra{\Psi_{j^{\prime}}}\right)\left(\ket{\Psi_{j}}-\ket{\Psi_{j^{\prime}}}\right),
$$

<a id="S029"></a>
**Source:** PDF 第 5 页 · S029

**Original:** For the ideal pulse, $\ket{\Psi_{j}}=\ket{\Psi_{0}}$ for all $j$, such that the difference $\ket{\Psi_{j}}-\ket{\Psi_{j^{\prime}}}$ is of first order in the motional couplings. Both the photon recoil and the blockade-induced force are linear in $a_{i}$ and $a_{i}^{\dagger}$. At the order of Eq. [(6)](#E6), we thus have $\ket{\Psi_{j}}-\ket{\Psi_{j^{\prime}}}=K\ket{\Psi_{0}}$ with

**中文:** 对理想脉冲，所有 $j$ 都满足 $\ket{\Psi_j}=\ket{\Psi_0}$，所以差 $\ket{\Psi_j}-\ket{\Psi_{j'}}$ 是运动耦合的一阶量。光子反冲和阻塞诱导的力都正比于 $a_i$ 和 $a_i^\dagger$ 的线性组合。在式 [(6)](#E6) 所保留的阶次上，因此可以写成 $\ket{\Psi_j}-\ket{\Psi_{j'}}=K\ket{\Psi_0}$，其中

<a id="E11"></a>
**式 (11)** · PDF 第 5 页 · [核对原图](assets/eq-11.png)

$$
K=\sum_{i=1,2}\left(u_{i}a_{i}^{\dagger}-v_{i}a_{i}\right),
$$

<a id="S030"></a>
**Source:** PDF 第 5 页 · S030

**Original:** where the complex coefficients $u_{i},v_{i}$ depend on $j$, $j^{\prime}$, and the pulse protocol. For a $U(1)$-symmetric state, $\braket{a_{i}a_{i^{\prime}}}=0=\braket{a_{i}^{\dagger}a_{i^{\prime}}^{\dagger}}$, and normal ordering gives

**中文:** 复系数 $u_i,v_i$ 取决于 $j$、$j'$ 和脉冲协议。对具有 $U(1)$ 对称性的运动态，有 $\braket{a_i a_{i'}}=0=\braket{a_i^\dagger a_{i'}^\dagger}$，经正规排序得到

<a id="E12"></a>
**式 (12)** · PDF 第 5 页 · [核对原图](assets/eq-12.png)

$$
\braket{\Psi_{0}|K^{\dagger}K|\Psi_{0}}=\sum_{i}|u_{i}|^{2}+\braket{c_{u}^{\dagger}c_{u}}+\braket{c_{v}^{\dagger}c_{v}}\geq\sum_{i}|u_{i}|^{2},
$$

<a id="S031"></a>
**Source:** PDF 第 5 页 · S031

**Original:** with $c_{u}=\sum_{i}u_{i}^{\ast}a_{i}$ and $c_{v}=\sum_{i}v_{i}a_{i}$. The right-hand side is the value in the motional ground state, where $\bar{N}=\chi=\delta n=\varkappa=0$. Each term in Eq. [(2)](#E2), and hence the infidelity, is therefore bounded from below by its ground-state value.

**中文:** 其中 $c_u=\sum_i u_i^\ast a_i$，$c_v=\sum_i v_i a_i$。右端就是运动基态的结果，此时 $\bar N=\chi=\delta n=\varkappa=0$。因此，式 [(2)](#E2) 的每一项都以其基态值为下界，不保真度也满足同样的下界。

<a id="appendix-b"></a>
### 附录 B　热原子的协方差动力学 / Appendix B: Covariance dynamics of thermal atoms

<a id="S032"></a>
**Source:** PDF 第 5 页 · S032

**Original:** Since the Lindblad Eq. [(7)](#E7) is quadratic in the bosonic operators, the second moments obey closed equations of motion, which is most easily expressed in terms of the covariance matrix $C$ with entries $C_{ij}=\braket{a_{i}^{\dagger}a_{j}}$. The equation of motion of the covariance matrix is given by a Lyapunov equation for $C$,

**中文:** 由于 Lindblad 方程 (7) 对玻色算符是二次的，二阶矩的运动方程是封闭的。用元素为 $C_{ij}=\braket{a_i^\dagger a_j}$ 的协方差矩阵 $C$ 来表示最为方便。该矩阵的运动方程是 Lyapunov 方程，

<a id="E13"></a>
**式 (13)** · PDF 第 5 页 · [核对原图](assets/eq-13.png)

$$
\dot{C}=A\,C+C\,A^{\dagger}+D,
$$

<a id="S033"></a>
**Source:** PDF 第 5 页 · S033

**Original:** with drift and diffusion matrices (assuming equal traps here $\omega\equiv\omega_{i}$)

**中文:** 其中漂移矩阵和扩散矩阵如下，这里取相同的陷阱频率 $\omega\equiv\omega_i$。

<a id="E14"></a>
**式 (14)** · PDF 第 5 页 · [核对原图](assets/eq-14.png)

$$
A=-\left(\mathrm{i}\omega+\frac{\gamma}{2}\right)\mathbb{I}-\frac{V}{2}\begin{pmatrix}1&-1\\ -1&1\end{pmatrix},\quad D=\gamma\begin{pmatrix}\bar{n}_{1}&0\\ 0&\bar{n}_{2}\end{pmatrix}
$$

<a id="S034"></a>
**Source:** PDF 第 5 页 · S034

**Original:** Solving for $\dot{C}=0$ then results in the expressions

**中文:** 令 $\dot C=0$ 并求解，可得

<a id="E15"></a>
**式 (15)** · PDF 第 5 页 · [核对原图](assets/eq-15.png)

$$
\bar{N}=\frac{\bar{n}_{1}+\bar{n}_{2}}{2}\left(\frac{\gamma+V}{\gamma+2V}\right),\quad\chi=\frac{\bar{n}_{1}+\bar{n}_{2}}{2}\left(\frac{V}{\gamma+2V}\right),
$$

<a id="S035"></a>
**Source:** PDF 第 5 页 · S035

**Original:** and

**中文:** 以及

<a id="E16"></a>
**式 (16)** · PDF 第 5 页 · [核对原图](assets/eq-16.png)

$$
\delta n=\frac{\gamma}{\gamma+V}(\bar{n}_{2}-\bar{n}_{1}),\quad\varkappa=0.
$$

<a id="S036"></a>
**Source:** PDF 第 5 页 · S036

**Original:** For the common and differential modes, $a_{\pm}=(a_{1}\pm a_{2})/\sqrt{2}$, given by $N_{\pm}=\braket{a_{\pm}^{\dagger}a_{\pm}}=\bar{N}\pm\chi$ we then find the expressions of the main text.

**中文:** 对共模和差模 $a_\pm=(a_1\pm a_2)/\sqrt2$，由 $N_\pm=\braket{a_\pm^\dagger a_\pm}=\bar N\pm\chi$ 即可得到正文中的表达式。

<a id="appendix-c"></a>
### 附录 C　门协议 / Appendix C: Gate protocols

<a id="S037"></a>
**Source:** PDF 第 5–6 页 · S037

**Original:** Throughout we use the time-optimal gate protocol with finite blockade except in the inset of [Fig. 1a](#F001), where we test our predictions against two additional standard CZ protocols for infinite and finite blockade. In all three protocols, the target is a CZ gate up to single-qubit $Z$-rotations and we summarize them below.

**中文:** 除[图 1a](#F001) 的插图外，全文均采用有限阻塞下的时间最优门协议。插图还用另外两种标准 CZ 协议检验了有限和无限阻塞下的预测。三种协议的目标都是实现一个相差单量子比特 $Z$ 旋转的 CZ 门。下面分别概述。

<a id="S038"></a>
**Source:** PDF 第 6 页 · S038

**Original:** (1) *$\pi-2\pi-\pi$ protocol* [[8](#R008)]: three resonant local pulses, a $\pi$-pulse on atom 1, a $2\pi$-pulse on atom 2, and a $\pi$-pulse on atom 1. The protocol has no free parameters.

**中文:** (1) $\pi-2\pi-\pi$ 协议 [[8](#R008)]。依次施加三个共振局域脉冲：对原子 1 施加 $\pi$ 脉冲，对原子 2 施加 $2\pi$ 脉冲，再对原子 1 施加 $\pi$ 脉冲。该协议没有自由参数。

<a id="S039"></a>
**Source:** PDF 第 6 页 · S039

**Original:** (2) *Levine–Pichler protocol* [[9](#R009)]: two global pulses of equal duration $\tau$ and detuning $\Delta$, with a jump $\xi$ of the laser phase between them. We use the values optimized for infinite blockade without re-optimization.

**中文:** (2) Levine–Pichler 协议 [[9](#R009)]。施加两个持续时间均为 $\tau$、失谐均为 $\Delta$ 的全局脉冲，两个脉冲之间的激光相位跳变 $\xi$。我们沿用无限阻塞下优化得到的参数，不作重新优化。

<a id="S040"></a>
**Source:** PDF 第 6 页 · S040

**Original:** (3) *Time-optimal protocol* [[11](#R011), [51](#R051)]: a single global pulse of duration $T$ with laser phase $\phi(t)=A\cos(\nu t-\phi_{0})+\delta_{0}t$. The parameters $A$, $\nu/\Omega$, $\phi_{0}$, $\delta_{0}/\Omega$, and $\Omega T$ are optimized numerically for each blockade strength.

**中文:** (3) 时间最优协议 [[11](#R011), [51](#R051)]。施加时长为 $T$ 的单个全局脉冲，激光相位为 $\phi(t)=A\cos(\nu t-\phi_0)+\delta_0t$。针对每个阻塞强度，分别对 $A$、$\nu/\Omega$、$\phi_0$、$\delta_0/\Omega$ 和 $\Omega T$ 进行数值优化。

<a id="S041"></a>
**Source:** PDF 第 6 页 · S041

**Original:** In the absence of motion, the time-optimal protocol realizes the CZ gate to numerical precision at both finite and infinite blockade. The same holds for the $\pi$-$2\pi$-$\pi$ and Levine–Pichler protocols at infinite blockade. At finite blockade, the latter two retain a motion-independent infidelity, since their parameters are ideal only for $B\to\infty$; this contribution is absorbed into $\mathcal{C}$. In the main text, we focus on the time-optimal protocol.

**中文:** 不考虑运动时，时间最优协议在有限和无限阻塞下都能在数值精度内实现 CZ 门。$\pi-2\pi-\pi$ 和 Levine–Pichler 协议在无限阻塞下也能做到。有限阻塞时，后两种协议仍有一个与运动无关的不保真度，因为其参数只在 $B\to\infty$ 时才是理想的。这部分贡献被吸收到 $\mathcal C$ 中。正文重点讨论时间最优协议。

<a id="read-S041"></a>
### 解读｜两比特脉冲如何产生条件相位

以无限阻塞的 $\pi-2\pi-\pi$ 协议为例，取各脉冲的轴相同。$|00\rangle$ 不受驱动，$|01\rangle$ 经过靶原子的 $2\pi$ 往返而得到 $-1$。$|10\rangle$ 和 $|11\rangle$ 都经历控制原子的两次 $\pi$ 脉冲并得到 $-1$，其中 $|11\rangle$ 分支的中间靶脉冲被阻塞。于是得到 $\operatorname{diag}(1,-1,-1,-1)$，乘上两个局域 $Z$ 后即为 CZ。论文比较的是三种脉冲对同一目标门的实现。[附录 C](#appendix-c) 列出脉冲结构，PDF 未给出线路图。

<a id="appendix-d"></a>
### 附录 D　参数 / Appendix D: Parameters

<a id="S042"></a>
**Source:** PDF 第 6 页 · S042

**Original:** Throughout, we use parameters for $^{171}\mathrm{Yb}$, with values and relative scales typical of current tweezer experiments [[12](#R012)–[14](#R014)]. They are listed in Tab. 1.

**中文:** 本文统一采用 $^{171}\mathrm{Yb}$ 的参数，其数值和相对量级与当前典型的光镊实验相符 [[12](#R012)–[14](#R014)]。参数列于[表 I](#T001)。

<a id="T001"></a>
### 表 I / Table I

**Source:** PDF 第 6 页 · [C002](#C002)

**Placed near:** [S042](#S042)

![表 I / Table I](assets/table-I.png)

<a id="C002"></a>
**Original caption:** Atomic parameters used throughout.

**中文图注:** 本文统一使用的原子参数。

| 参数 / Quantity | 符号 / Symbol | 值 / Value |
| :--- | :--- | ---: |
| 激发波长 / Excitation wavelength | $\lambda$ | 302 nm |
| 对应反冲频率 / Corresponding recoil | $\omega_r/2\pi$ | 12.8 kHz |
| 陷阱频率 / Trap frequencies | $\omega_i/2\pi$ | 100 kHz |
| Rabi 频率 / Rabi frequency | $\Omega/2\pi$ | 10 MHz |
| 阻塞强度 / Blockade strength | $B/\Omega$ | 10 |
| Lamb–Dicke 参数 / Lamb-Dicke parameter | $\eta$ | 0.358 |

<a id="N001"></a>
**Source:** PDF 第 6 页 · N001

**Original:** Both authors contributed equally to this work.

**中文:** 两位作者对本工作贡献相同。

<a id="references"></a>
## 参考文献 / References

<a id="R001"></a>
**Source:** PDF 第 6 页 · R001

**Original:** [1] M. Saffman, T. G. Walker, and K. Mølmer, Quantum information with Rydberg atoms, Reviews of Modern Physics 82, 2313 (2010).

**中文:** [1] 含里德堡原子的量子信息

<a id="R002"></a>
**Source:** PDF 第 6 页 · R002

**Original:** [2] A. M. Kaufman and K.-K. Ni, Quantum science with optical tweezer arrays of ultracold atoms and molecules, Nature Physics 17, 1324 (2021).

**中文:** [2] 超冷原子与分子光镊阵列中的量子科学

<a id="R003"></a>
**Source:** PDF 第 6 页 · R003

**Original:** [3] D. Bluvstein, H. Levine, G. Semeghini, T. T. Wang, S. Ebadi, M. Kalinowski, A. Keesling, N. Maskara, H. Pichler, M. Greiner, V. Vuletić, and M. D. Lukin, A quantum processor based on coherent transport of entangled atom arrays, Nature 604, 451 (2022).

**中文:** [3] 基于纠缠原子阵列相干输运的量子处理器

<a id="R004"></a>
**Source:** PDF 第 6 页 · R004

**Original:** [4] D. Bluvstein, S. J. Evered, A. A. Geim, S. H. Li, H. Zhou, T. Manovitz, S. Ebadi, M. Cain, M. Kalinowski, D. Hangleiter, J. P. Bonilla Ataides, N. Maskara, I. Cong, X. Gao, P. Sales Rodriguez, T. Karolyshyn, G. Semeghini, M. J. Gullans, M. Greiner, V. Vuletić, and M. D. Lukin, Logical quantum processor based on reconfigurable atom arrays, Nature 626, 58 (2024).

**中文:** [4] 基于可重构原子阵列的逻辑量子处理器

<a id="R005"></a>
**Source:** PDF 第 6 页 · R005

**Original:** [5] M. A. Norcia, H. Kim, W. B. Cairncross, M. Stone, A. Ryou, M. Jaffe, M. O. Brown, K. Barnes, P. Battaglino, T. C. Bohdanowicz, A. Brown, K. Cassella, C.-A. Chen, R. Coxe, D. Crow, J. Epstein, C. Griger, E. Halperin, F. Hummel, A. M. W. Jones, J. M. Kindem, J. King, K. Kotru, J. Lauigan, M. Li, M. Lu, E. Megidish, J. Marjanovic, M. McDonald, T. Mittiga, J. A. Muniz, S. Narayanaswami, C. Nishiguchi, T. Paule, K. A. Pawlak, L. S. Peng, K. L. Pudenz, D. Rodríguez Pérez, A. Smull, D. Stack, M. Urbanek, R. J. M. van de Veerdonk, Z. Vendeiro, L. Wadleigh, T. Wilkason, T.-Y. Wu, X. Xie, E. Zalys-Geller, X. Zhang, and B. J. Bloom, Iterative assembly of *171*yb atom arrays with cavity-enhanced optical lattices, PRX Quantum 5, 030316 (2024).

**中文:** [5] 利用腔增强光晶格迭代组装 ¹⁷¹Yb 原子阵列

<a id="R006"></a>
**Source:** PDF 第 6 页 · R006

**Original:** [6] H. J. Manetsch, G. Nomura, E. Bataille, X. Lv, K. H. Leung, and M. Endres, A tweezer array with 6,100 highly coherent atomic qubits, Nature 647, 60 (2025).

**中文:** [6] 包含 6100 个高相干原子量子比特的光镊阵列

<a id="R007"></a>
**Source:** PDF 第 6 页 · R007

**Original:** [7] N.-C. Chiu, E. C. Trapp, J. Guo, M. H. Abobeih, L. M. Stewart, S. Hollerith, P. L. Stroganov, M. Kalinowski, A. A. Geim, S. J. Evered, S. H. Li, X. Lyu, L. M. Peters, D. Bluvstein, T. T. Wang, M. Greiner, V. Vuletić, and M. D. Lukin, Continuous operation of a coherent 3,000-qubit system, Nature 646, 1075 (2025).

**中文:** [7] 一个相干的 3000 量子比特系统的连续运行

<a id="R008"></a>
**Source:** PDF 第 6 页 · R008

**Original:** [8] D. Jaksch, J. I. Cirac, P. Zoller, S. L. Rolston, R. Côté, and M. D. Lukin, Fast Quantum Gates for Neutral Atoms, Physical Review Letters 85, 2208 (2000).

**中文:** [8] 中性原子的快速量子门

<a id="R009"></a>
**Source:** PDF 第 6 页 · R009

**Original:** [9] H. Levine, A. Keesling, G. Semeghini, A. Omran, T. T. Wang, S. Ebadi, H. Bernien, M. Greiner, V. Vuletić, H. Pichler, and M. D. Lukin, Parallel Implementation of High-Fidelity Multiqubit Gates with Neutral Atoms, Physical Review Letters 123, 170503 (2019).

**中文:** [9] 在中性原子上并行实现高保真多量子比特门

<a id="R010"></a>
**Source:** PDF 第 6 页 · R010

**Original:** [10] I. S. Madjarov, J. P. Covey, A. L. Shaw, J. Choi, A. Kale, A. Cooper, H. Pichler, V. Schkolnik, J. R. Williams, and M. Endres, High-fidelity entanglement and detection of alkaline-earth Rydberg atoms, Nature Physics 16, 857 (2020).

**中文:** [10] 高保真纠缠与碱土金属里德堡原子的探测

<a id="R011"></a>
**Source:** PDF 第 6 页 · R011

**Original:** [11] S. J. Evered, D. Bluvstein, M. Kalinowski, S. Ebadi, T. Manovitz, H. Zhou, S. H. Li, A. A. Geim, T. T. Wang, N. Maskara, H. Levine, G. Semeghini, M. Greiner, V. Vuletić, and M. D. Lukin, High-fidelity parallel entangling gates on a neutral-atom quantum computer, Nature 622, 268 (2023).

**中文:** [11] 中性原子量子计算机上的高保真并行纠缠门

<a id="R012"></a>
**Source:** PDF 第 6 页 · R012

**Original:** [12] S. Ma, G. Liu, P. Peng, B. Zhang, S. Jandura, J. Claes, A. P. Burgers, G. Pupillo, S. Puri, and J. D. Thompson, High-fidelity gates and mid-circuit erasure conversion in an atomic qubit, Nature 622, 279 (2023).

**中文:** [12] 原子量子比特中的高保真门与线路中途的擦除转换

<a id="R013"></a>
**Source:** PDF 第 6 页 · R013

**Original:** [13] J. A. Muniz, M. Stone, D. T. Stack, M. Jaffe, J. M. Kindem, L. Wadleigh, E. Zalys-Geller, X. Zhang, C.-A. Chen, M. A. Norcia, J. Epstein, E. Halperin, F. Hummel, T. Wilkason, M. Li, K. Barnes, P. Battaglino, T. C. Bohdanowicz, G. Booth, A. Brown, M. O. Brown, W. B. Cairncross, K. Cassella, R. Coxe, D. Crow, M. Feldkamp, C. Griger, A. Heinz, A. M. W. Jones, H. Kim, J. King, K. Kotru, J. Lauigan, J. Marjanovic, E. Megidish, M. Meredith, M. McDonald, R. Morshead, S. Narayanaswami, C. Nishiguchi, T. Paule, K. A. Pawlak, K. L. Pudenz, D. Rodríguez Pérez, A. Ryou, J. Simon, A. Smull, M. Urbanek, R. J. M. van de Veerdonk, Z. Vendeiro, T.-Y. Wu, X. Xie, and B. J. Bloom, High-fidelity universal gates in the *171*yb ground-state nuclear-spin qubit, PRX Quantum 6, 020334 (2025a).

**中文:** [13] ¹⁷¹Yb 基态核自旋量子比特中的高保真通用门

<a id="R014"></a>
**Source:** PDF 第 6–7 页 · R014

**Original:** [14] M. Peper, Y. Li, D. Y. Knapp, M. Bileska, S. Ma, G. Liu, P. Peng, B. Zhang, S. P. Horvath, A. P. Burgers, and J. D. Thompson, Spectroscopy and Modeling of Yb 171 Rydberg States for High-Fidelity Two-Qubit Gates, Physical Review X 15, 011009 (2025).

**中文:** [14] 用于高保真双量子比特门的 ¹⁷¹Yb 里德堡态光谱与建模

<a id="R015"></a>
**Source:** PDF 第 7 页 · R015

**Original:** [15] R. B.-S. Tsai, X. Sun, A. L. Shaw, R. Finkelstein, and M. Endres, Benchmarking and Fidelity Response Theory of High-Fidelity Rydberg Entangling Gates, PRX Quantum 6, 010331 (2025).

**中文:** [15] 高保真里德堡纠缠门的基准测试和保真度响应理论

<a id="R016"></a>
**Source:** PDF 第 7 页 · R016

**Original:** [16] A. Senoo, A. Baumgärtner, J. W. Lis, G. M. Vaidya, Z. Zeng, G. Giudici, H. Pichler, and A. M. Kaufman, High-fidelity entanglement and coherent multi-qubit mapping in an atom array, Nature Physics 22, 903 (2026).

**中文:** [16] 原子阵列中的高保真纠缠与相干多量子比特映射

<a id="R017"></a>
**Source:** PDF 第 7 页 · R017

**Original:** [17] S. J. Evered, M. Xu, S. H. Li, A. A. Geim, J. P. Bonilla Ataides, M. Kalinowski, D. Bluvstein, N. Maskara, C. Kokail, M. Greiner, V. Vuletić, and M. D. Lukin, High-fidelity entangling gates and nonlocal circuits with neutral atoms (2026), arXiv:2604.25987 [quant-ph].

**中文:** [17] 中性原子中的高保真纠缠门与非局域线路

<a id="R018"></a>
**Source:** PDF 第 7 页 · R018

**Original:** [18] F. Robicheaux, T. M. Graham, and M. Saffman, Photon-recoil and laser-focusing limits to Rydberg gate fidelity, Physical Review A 103, 022424 (2021).

**中文:** [18] 光子反冲和激光聚焦对里德堡门保真度的限制

<a id="R019"></a>
**Source:** PDF 第 7 页 · R019

**Original:** [19] Atom Computing and Collaborators, Quantum error correction with the toric code (2026), arXiv:2606.04079 [quant-ph].

**中文:** [19] 用环面码进行量子纠错

<a id="R020"></a>
**Source:** PDF 第 7 页 · R020

**Original:** [20] J. Muniz, D. Crow, H. Kim, J. Kindem, W. Cairncross, A. Ryou, T. Bohdanowicz, C.-A. Chen, Y. Ji, A. Jones, E. Megidish, C. Nishiguchi, M. Urbanek, L. Wadleigh, T. Wilkason, D. Aasen, K. Barnes, J. Bello-Rivas, I. Bloomfield, G. Booth, A. Brown, M. Brown, K. Cassella, G. Cowan, J. Epstein, M. Feldkamp, C. Griger, Y. Hassan, A. Heinz, E. Halperin, T. Hofler, F. Hummel, M. Jaffe, E. Kapit, K. Kotru, J. Lauigan, J. Marjanovic, M. Meredith, M. McDonald, R. Morshead, S. Narayanaswami, K. Pawlak, K. Pudenz, D. R. Pérez, P. Sabharwal, J. Simon, A. Smull, M. Sorensen, D. Stack, M. Stone, L. Taneja, R. Van De Veerdonk, Z. Vendeiro, R. Weverka, K. White, T.-Y. Wu, X. Xie, E. Zalys-Geller, X. Zhang, J. King, B. Bloom, and M. Norcia, Repeated Ancilla Reuse for Logical Computation on a Neutral Atom Quantum Computer, Physical Review X 15, 041040 (2025b).

**中文:** [20] 在中性原子量子计算机上反复复用辅助比特以实现逻辑计算

<a id="R021"></a>
**Source:** PDF 第 7 页 · R021

**Original:** [21] A. M. Kaufman, B. J. Lester, and C. A. Regal, Cooling a single atom in an optical tweezer to its quantum ground state, Physical Review X 2, 041014 (2012).

**中文:** [21] 将光镊中的单个原子冷却至量子基态

<a id="R022"></a>
**Source:** PDF 第 7 页 · R022

**Original:** [22] J. D. Thompson, T. G. Tiecke, A. S. Zibrov, V. Vuletić, and M. D. Lukin, Coherence and Raman sideband cooling of a single atom in an optical tweezer, Physical Review Letters 110, 133001 (2013).

**中文:** [22] 光镊中单原子的相干性及拉曼边带冷却

<a id="R023"></a>
**Source:** PDF 第 7 页 · R023

**Original:** [23] S. Jandura, J. D. Thompson, and G. Pupillo, Optimizing Rydberg gates for logical-qubit performance, PRX Quantum 4, 020336 (2023).

**中文:** [23] 针对逻辑量子比特性能优化里德堡门

<a id="R024"></a>
**Source:** PDF 第 7 页 · R024

**Original:** [24] R. B.-S. Tsai, L. R. B. Picard, X. Sun, Y. Le, K. H. Leung, and M. Endres, Gate-based Readout and Cooling of Neutral Atoms (2026), arXiv:2603.21643 [quant-ph].

**中文:** [24] 基于门的中性原子读出与冷却

<a id="R025"></a>
**Source:** PDF 第 7 页 · R025

**Original:** [25] W. Chen, Y. Lu, S. Zhang, K. Zhang, G. Huang, M. Qiao, X. Su, J. Zhang, J.-N. Zhang, L. Banchi, and others, Scalable and programmable phononic network with trapped ions, Nature Physics 19, 877 (2023).

**中文:** [25] 基于囚禁离子的可扩展、可编程声子网络

<a id="R026"></a>
**Source:** PDF 第 7 页 · R026

**Original:** [26] J. Liu, Q. Wu, J. E. Moore, H. Haeffner, and C. W. Wächtler, Observation of Synchronization between Two Quantum van der Pol Oscillators in Trapped Ions, Physical Review X 16, 021062 (2026).

**中文:** [26] 在囚禁离子中观测两个量子 van der Pol 振子的同步

<a id="R027"></a>
**Source:** PDF 第 7 页 · R027

**Original:** [27] P. Solanki, A. Cabot, F. Iemini, F. Carollo, M. Krishna, Y. Ibrahim, M. Hajdušek, I. Lesanovsky, R. Fazio, R. Zambrini, and S. Vinjanampathy, Quantum Synchronization (2026), arXiv:2607.19328 [quant-ph].

**中文:** [27] 量子同步

<a id="R028"></a>
**Source:** PDF 第 7 页 · R028

**Original:** [28] F. Schmolke and E. Lutz, Synchronization in the quantum regime (2026), arXiv:2606.21226 [quant-ph].

**中文:** [28] 量子区间中的同步

<a id="R029"></a>
**Source:** PDF 第 7 页 · R029

**Original:** [29] C. W. Wächtler and J. E. Moore, Topological quantum synchronization of fractionalized spins, Physical Review Letters 132, 196601 (2024).

**中文:** [29] 分数量子化自旋的拓扑量子同步

<a id="R030"></a>
**Source:** PDF 第 7 页 · R030

**Original:** [30] B. Çakmak, K. Sümer, S. Campbell, and G. Karpat, Synchronization in a dissipative quantum many-body system, Physical Review A 114, L030202 (2026).

**中文:** [30] 耗散量子多体系统中的同步

<a id="R031"></a>
**Source:** PDF 第 7 页 · R031

**Original:** [31] C. W. Wächtler and G. Platero, Synchronized Aharonov-Bohm Motifs via Engineered Dissipation, Physical Review Letters 137, 030405 (2026).

**中文:** [31] 利用设计耗散实现同步的 Aharonov–Bohm 基元

<a id="R032"></a>
**Source:** PDF 第 7 页 · R032

**Original:** [32] Y. J. Zhao, J. E. Moore, J. Thingna, and C. W. Wächtler, Quantum Synchronization of Perturbed Oscillating Coherences (2025), arXiv: 2510.11601 [quant-ph] Number: arXiv:2510.11601.

**中文:** [32] 受扰振荡相干性的量子同步

<a id="R033"></a>
**Source:** PDF 第 7 页 · R033

**Original:** [33] T. Murtadho, S. Vinjanampathy, and J. Thingna, Cooperation and Competition in Synchronous Open Quantum Systems, Physical Review Letters 131, 030401 (2023).

**中文:** [33] 同步开放量子系统中的合作与竞争

<a id="R034"></a>
**Source:** PDF 第 7 页 · R034

**Original:** [34] T. E. Lee and H. R. Sadeghpour, Quantum Synchronization of Quantum van der Pol Oscillators with Trapped Ions, Physical Review Letters 111, 234101 (2013).

**中文:** [34] 囚禁离子中的量子 van der Pol 振子的量子同步

<a id="R035"></a>
**Source:** PDF 第 7 页 · R035

**Original:** [35] S. Walter, A. Nunnenkamp, and C. Bruder, Quantum synchronization of a driven self-sustained oscillator, Physical Review Letters 112, 094102 (2014), number of pages: 5.

**中文:** [35] 受驱自持振子的量子同步

<a id="R036"></a>
**Source:** PDF 第 7 页 · R036

**Original:** [36] S. Walter, A. Nunnenkamp, and C. Bruder, Quantum synchronization of two Van der Pol oscillators, Annales de Physique 527, 131 (2015).

**中文:** [36] 两个 van der Pol 振子的量子同步

<a id="R037"></a>
**Source:** PDF 第 7 页 · R037

**Original:** [37] S. Sonar, M. Hajdušek, M. Mukherjee, R. Fazio, V. Vedral, S. Vinjanampathy, and L.-C. Kwek, Squeezing Enhances Quantum Synchronization, Physical Review Letters 120, 163601 (2018).

**中文:** [37] 压缩增强量子同步

<a id="R038"></a>
**Source:** PDF 第 7 页 · R038

**Original:** [38] N. Thomas and M. Senthilvelan, Quantum synchronization in quadratically coupled quantum van der Pol oscillators, Physical Review A: Atomic, Molecular, and Optical Physics 106, 012422 (2022).

**中文:** [38] 二次耦合的量子 van der Pol 振子中的量子同步

<a id="R039"></a>
**Source:** PDF 第 7 页 · R039

**Original:** [39] C. W. Wächtler and G. Platero, Topological synchronization of quantum van der Pol oscillators, Phys. Rev. Res. 5, 023021 (2023).

**中文:** [39] 量子 van der Pol 振子的拓扑同步

<a id="R040"></a>
**Source:** PDF 第 7 页 · R040

**Original:** [40] A. Cabot, G. L. Giorgi, and R. Zambrini, Nonequilibrium Transition between Dissipative Time Crystals, PRX Quantum 5, 030325 (2024).

**中文:** [40] 耗散时间晶体之间的非平衡跃迁

<a id="R041"></a>
**Source:** PDF 第 7 页 · R041

**Original:** [41] Y. Li, Z. Xie, X. Yang, Y. Li, X. Zhao, X. Cheng, X. Peng, J. Li, E. Lutz, Y. Lin, and J. Du, Experimental realization and synchronization of a quantum van der Pol oscillator, Science Advances 11, eady5649 (2025).

**中文:** [41] 实验实现量子 van der Pol 振子及其同步

<a id="R042"></a>
**Source:** PDF 第 7 页 · R042

**Original:** [42] M. A. Nielsen, A simple formula for the average gate fidelity of a quantum dynamical operation, Physics Letters A 303, 249 (2002).

**中文:** [42] 量子动力学操作的平均门保真度的一个简单公式

<a id="R043"></a>
**Source:** PDF 第 7 页 · R043

**Original:** [43] See Supplemental Material [url] for I. the derivation of the gate infidelity from first principles, and II. numerical details regarding the fitting of the protocol dependent parameters, and III. a discussion of the influence of breaking exchange-symmetry.

**中文:** [43] 参见补充材料 [url]。其中 I 从第一性原理推导门不保真度，II 给出协议相关参数的数值拟合细节，III 讨论破坏交换对称性的影响。 [补充材料](#supplement)

<a id="R044"></a>
**Source:** PDF 第 7 页 · R044

**Original:** [44] The real part enters only at $\mathcal{O}(\eta^{4})$.

**中文:** [44] 实部直到 $mathcal O(eta^4)$ 阶才有贡献。

<a id="R045"></a>
**Source:** PDF 第 7 页 · R045

**Original:** [45] A. Pikovsky, J. Kurths, and M. Rosenblum, *Synchronization: a universal concept in nonlinear sciences* (Cambridge university press, 2003).

**中文:** [45] 同步：非线性科学中的一个普遍概念

<a id="R046"></a>
**Source:** PDF 第 7 页 · R046

**Original:** [46] S. Strogatz, Synchronization: A Universal Concept in Nonlinear Sciences, Physics Today 56, 47 (2003).

**中文:** [46] 同步：非线性科学中的一个普遍概念

<a id="R047"></a>
**Source:** PDF 第 7–8 页 · R047

**Original:** [47] V. Lienhard, R. Martin, Y. T. Chew, T. Tomita, K. Ohmori, and S. de Léséleuc, Generation of motional squeezed states for neutral atoms in optical tweezers, Phys. Rev. Lett. 135, 253404 (2025).

**中文:** [47] 在光镊中制备中性原子的运动压缩态

<a id="R048"></a>
**Source:** PDF 第 8 页 · R048

**Original:** [48] M. Magoni, R. Joshi, and I. Lesanovsky, Molecular Dynamics in Rydberg Tweezer Arrays: Spin-Phonon Entanglement and Jahn-Teller Effect, Physical Review Letters 131, 093002 (2023).

**中文:** [48] 里德堡光镊阵列中的分子动力学：自旋–声子纠缠和 Jahn–Teller 效应

<a id="R049"></a>
**Source:** PDF 第 8 页 · R049

**Original:** [49] Z. Zhang, M. Yuan, B. Sundar, and K. R. A. Hazzard, Motional decoherence in ultracold-Rydberg-atom quantum simulators of spin models, Physical Review A 110, 053321 (2024).

**中文:** [49] 超冷里德堡原子自旋模型量子模拟器中的运动退相干

<a id="R050"></a>
**Source:** PDF 第 8 页 · R050

**Original:** [50] C. B. Dağ, H. Ma, P. M. Eugenio, F. Fang, and S. F. Yelin, Emergent Disorder and Sub-ballistic Dynamics in Quantum Simulations of the Ising Model Using Rydberg Atom Arrays, Physical Review Letters 135, 250403 (2025).

**中文:** [50] 利用里德堡原子阵列量子模拟伊辛模型时的涌现无序与次弹道动力学

<a id="R051"></a>
**Source:** PDF 第 8 页 · R051

**Original:** [51] S. Jandura and G. Pupillo, Time-Optimal Two- and Three-Qubit Gates for Rydberg Atoms, Quantum 6, 712 (2022).

**中文:** [51] 里德堡原子的时间最优双量子比特和三量子比特门

<a id="supplement"></a>
## 补充材料 / Supplemental Material

<a id="sup-meta"></a>
**Source:** PDF 第 9 页（补充材料第 1 页，未印页码） · sup-meta

**Original:** Supplemental Material to “Enhanced Entanglement Gate Fidelity via Correlated and Synchronized Atom Motion”<br>Christopher W. Wächtler · Frederic Hummel<br>¹ Instituto de Ciencia de Materiales de Madrid ICMM-CSIC, Madrid 28049, Spain<br>² Atom Computing, Inc., Berkeley, California, 94710, USA

**中文:** 《利用关联与同步的原子运动提高纠缠门保真度》补充材料<br>Christopher W. Wächtler · Frederic Hummel<br>¹ 马德里材料科学研究所（ICMM-CSIC），西班牙马德里 28049<br>² Atom Computing，美国加利福尼亚州伯克利 94710

<a id="supp-i"></a>
### SI　原子运动引起的不保真度推导 / SI. Derivation of the infidelity due to atom motion

<a id="S043"></a>
**Source:** PDF 第 9 页（补充材料第 1 页，未印页码） · S043

**Original:** In this section, we derive the motional contribution to the gate infidelity from first principles. We consider the typical laser-driven Hamiltonian of two atoms as described in Eq. [(1)](#E1) of the main text. To derive an expression for the gate infidelity as described in Eq. [(2)](#E2) of the main text, we need to evaluate the overlaps $\braket{\Psi_{j}|\Psi_{j^{\prime}}}$. To this end, we split $H(t)=H_{\mathrm{free}}(t)+V(t)$, where $H_{\mathrm{free}}(t)=\omega\sum_{i}a_{i}^{\dagger}a_{i}^{\vphantom{\dagger}}+H_{0}(t)$ contains the trap and the internal Hamiltonian $H_{0}(t)$ at $\eta=0$. Expanding the recoil factor in Eq. [(1)](#E1) in powers of $\eta$, the first-order term yields

**中文:** 本节从第一性原理推导原子运动对门不保真度的贡献。考虑正文式 [(1)](#E1) 给出的典型双原子激光驱动哈密顿量。要得到正文式 [(2)](#E2) 所描述的门不保真度表达式，需要计算各个重叠 $\braket{\Psi_j|\Psi_{j'}}$。为此，将哈密顿量拆成 $H(t)=H_{\mathrm{free}}(t)+V(t)$，其中 $H_{\mathrm{free}}(t)=\omega\sum_ia_i^\dagger a_i+H_0(t)$ 包含陷阱项和 $\eta=0$ 时的内部哈密顿量 $H_0(t)$。将式 [(1)](#E1) 中的反冲因子按 $\eta$ 展开，一阶项为

<a id="ES1"></a>
**式 (S1)** · PDF 第 9 页（补充材料第 1 页，未印页码） · [核对原图](assets/eq-S1.png)

$$
V(t)=\eta\sum_{i}\left(a_{i}^{\vphantom{\dagger}}+a_{i}^{\dagger}\right)F_{i}(t),\qquad F_{i}(t)=\mathrm{i}\frac{\Omega(t)}{2}\ket{r_{i}}\bra{1_{i}}+\text{h.c.}
$$

<a id="S044"></a>
**Source:** PDF 第 9 页（补充材料第 1 页，未印页码） · S044

**Original:** At second order, the expansion corrects the laser drive already present in $H_{0}$ by a factor involving $(a_{i}+a_{i}^{\dagger})^{2}$. By the $U(1)$ symmetry of $\ket{\Psi_{0}}$, only the diagonal contribution proportional to the motional occupation survives. It rescales the Rabi frequency (i.e. the Debye–Waller effect) and imprints a phase that, at order $\eta^{2}$, does not enter $\text{Re}\braket{\Psi_{j}|\Psi_{j^{\prime}}}$. We therefore retain only the linear recoil in $V$ below. The force arising at finite blockade enters in the same way and is discussed later.

**中文:** 展开到二阶，会给 $H_0$ 中已有的激光驱动乘上一个涉及 $(a_i+a_i^\dagger)^2$ 的修正因子。由 $\ket{\Psi_0}$ 的 $U(1)$ 对称性，只有与运动占据数成正比的对角贡献会保留下来。它改变 Rabi 频率的大小，也就是 Debye–Waller 效应，并施加一个相位。在 $\eta^2$ 阶，该相位不进入 $\operatorname{Re}\braket{\Psi_j|\Psi_{j'}}$。所以下面的 $V$ 只保留线性反冲。有限阻塞产生的力以同样的方式进入，稍后讨论。

<a id="S045"></a>
**Source:** PDF 第 9 页（补充材料第 1 页，未印页码） · S045

**Original:** In the interaction picture with respect to $H_{\mathrm{free}}$, the overlap is $\braket{\Psi_{j}|\Psi_{j^{\prime}}}=\braket{\Psi_{0}|G_{j}^{\dagger}(T)\,G_{j^{\prime}}(T)|\Psi_{0}}$, where $G_{j}(T)$ follow from the Dyson series to second order, i.e.,

**中文:** 在相对于 $H_{\mathrm{free}}$ 的相互作用绘景中，重叠为 $\braket{\Psi_j|\Psi_{j'}}=\bra{\Psi_0}G_j^\dagger(T)G_{j'}(T)\ket{\Psi_0}$，其中 $G_j(T)$ 由 Dyson 级数展开到二阶得到，即

<a id="ES2"></a>
**式 (S2)** · PDF 第 9 页（补充材料第 1 页，未印页码） · [核对原图](assets/eq-S2.png)

$$
\begin{aligned}G_j(T)=1 &-\mathrm{i}\eta\sum_{i}\int_{0}^{T}dt\left[\tilde{a}_{i}(t)+\tilde{a}_{i}^{\dagger}(t)\right]\bra{j}\tilde{F}_{i}(t)\ket{j}\\ &-\eta^{2}\sum_{i,k}\int_{0}^{T}dt^{\prime}\int_{0}^{t^{\prime}}dt\left[\tilde{a}_{i}(t^{\prime})+\tilde{a}_{i}^{\dagger}(t^{\prime})\right]\left[\tilde{a}_{k}(t)+\tilde{a}_{k}^{\dagger}(t)\right]\bra{j}\tilde{F}_{i}(t^{\prime})\tilde{F}_{k}(t)\ket{j},\end{aligned}
$$

<a id="S046"></a>
**Source:** PDF 第 9 页（补充材料第 1 页，未印页码） · S046

**Original:** where $\tilde{O}$ denotes operators in the interaction picture. Inserting Eq. [(S2)](#ES2) into the overlaps, all terms of first order in $\eta$ are linear in $a_{i}^{\vphantom{\dagger}}$ and $a_{i}^{\dagger}$ and vanish due to the $U(1)$ symmetry. At second order,

**中文:** 其中 $\tilde O$ 表示相互作用绘景中的算符。把式 [(S2)](#ES2) 代入重叠后，所有 $\eta$ 的一阶项都与 $a_i$ 和 $a_i^\dagger$ 线性相关，因 $U(1)$ 对称性而消失。对二阶项，

<a id="ES3"></a>
**式 (S3)** · PDF 第 9 页（补充材料第 1 页，未印页码） · [核对原图](assets/eq-S3.png)

$$
\Braket{\Psi_{0}|\left[\tilde{a}_{i}(t^{\prime})+\tilde{a}_{i}^{\dagger}(t^{\prime})\right]\left[\tilde{a}_{k}(t)+\tilde{a}_{k}^{\dagger}(t)\right]|\Psi_{0}}=\begin{cases}(2\braket{n_{i}}+1)\cos(\omega\tau)-\mathrm{i}\sin(\omega\tau),&i=k,\\[3.0pt] 2\,\text{Re}\!\left[\braket{a_{i}^{\dagger}a_{k}^{\vphantom{\dagger}}}e^{\mathrm{i}\omega\tau}\right],&i\neq k,\end{cases}
$$

<a id="S047"></a>
**Source:** PDF 第 9 页（补充材料第 1 页，未印页码） · S047

**Original:** with $\tau=t^{\prime}-t$ and $\braket{n_{i}}=\braket{a_{i}^{\dagger}a_{i}^{\vphantom{\dagger}}}$. The motional state therefore enters the infidelity only through its second moments, namely the occupations $\braket{n_{1,2}}$ and the correlation $\braket{a_{1}^{\dagger}a_{2}^{\vphantom{\dagger}}}$, and every contribution is linear in them, with coefficients fixed by the pulse protocol alone. For the same mode, $i=k$, the $\cos(\omega\tau)$ part of the correlator yields a contribution proportional to $\braket{n_{i}}+\tfrac{1}{2}$. The $\sin(\omega\tau)$ part stems from the commutator $[a_{i}^{\vphantom{\dagger}},a_{i}^{\dagger}]=1$ and yields an occupation-independent offset, which is nonzero whenever the recoil couplings at different times do not commute. For different modes, $i\neq k$, the contributions are weighted by the correlation $\braket{a_{1}^{\dagger}a_{2}^{\vphantom{\dagger}}}$.

**中文:** 其中 $\tau=t'-t$，$\braket{n_i}=\braket{a_i^\dagger a_i}$。因此，运动态只通过二阶矩进入不保真度，也就是占据数 $\braket{n_{1,2}}$ 和关联 $\braket{a_1^\dagger a_2}$。每项对这些矩都是线性的，系数只由脉冲协议决定。对于同一个模式 $i=k$，关联函数中的 $\cos(\omega\tau)$ 项带来正比于 $\braket{n_i}+\frac12$ 的贡献。$\sin(\omega\tau)$ 项来自对易子 $[a_i,a_i^\dagger]=1$，它给出一个与占据数无关的偏置。不同时刻的反冲耦合不对易时，这个偏置就不为零。对不同模式 $i\ne k$，相应贡献以关联 $\braket{a_1^\dagger a_2}$ 为权重。

<a id="S048"></a>
**Source:** PDF 第 9 页（补充材料第 1 页，未印页码） · S048

**Original:** *Structure in each computational subspace.* For $j=00$, no atom is driven and $G_{00}=1$. For $j=10$ and $j=01$, a single atom is driven, and only its own motional mode contributes. The pairs $(00,10)$ and $(00,01)$ therefore depend only on $\braket{n_{1}}$ and $\braket{n_{2}}$, respectively. In the pair $(01,10)$, the two atoms receive the same recoil kick, and the product of the two first-order terms in Eq. [(S2)](#ES2) couples their modes. This yields a contribution $-2\chi|\beta|^{2}$, where $\chi=\text{Re}\braket{a_{1}^{\dagger}a_{2}^{\vphantom{\dagger}}}$ and $\beta=\eta\,\omega\int_{0}^{T}dt\,e^{\mathrm{i}\omega t}P_{r}(t)$ is the recoil displacement accumulated during the pulse, with $P_{r}(t)$ the Rydberg population of the ideal single-atom pulse. Positive correlations therefore reduce the infidelity of this pair.

**中文:** **各计算子空间中的结构。** 对于 $j=00$，两个原子都不受驱动，$G_{00}=1$。对于 $j=10$ 和 $j=01$，只驱动一个原子，只有它自身的运动模式参与。因此，$(00,10)$ 和 $(00,01)$ 两对分支分别只依赖 $\braket{n_1}$ 和 $\braket{n_2}$。在 $(01,10)$ 这一对中，两个原子接受相同的反冲，式 [(S2)](#ES2) 中两个一阶项的乘积把两个模式耦合起来。这给出 $-2\chi|\beta|^2$ 的贡献，其中 $\chi=\operatorname{Re}\braket{a_1^\dagger a_2}$，$\beta=\eta\omega\int_0^T dt\,e^{\mathrm i\omega t}P_r(t)$ 是脉冲期间积累的反冲位移，$P_r(t)$ 为理想单原子脉冲产生的里德堡态布居。因此，正关联降低了这一对分支的不保真度贡献。

<a id="S049"></a>
**Source:** PDF 第 9–10 页（补充材料第 1–2 页） · S049

**Original:** For $j=11$, both atoms are driven. The ideal drive couples $\ket{11}$ only to the bright state $\ket{W}=(\ket{1r}+\ket{r1})/\sqrt{2}$, while the dark state $\ket{D}=(\ket{1r}-\ket{r1})/\sqrt{2}$ remains unpopulated. Expressed in terms of the center-of-mass and relative modes, $a_{\pm}=(a_{2}\pm a_{1})/\sqrt{2}$, the recoil splits into two channels: the bright channel, $\ket{11}\leftrightarrow\ket{W}$, couples to $a_{+}$, and the dark channel, $\ket{11}\leftrightarrow\ket{D}$, couples to $a_{-}$. The corresponding occupations are $\braket{n_{\pm}}=\bar{N}\pm\chi$ with $\bar{N}=(\braket{n_{1}}+\braket{n_{2}})/2$. At finite blockade, the virtual population of $\ket{r_{1}r_{2}}$ additionally gives rise to a light shift of the bright state that depends on the interatomic distance $R$. Its gradient exerts a force on the relative coordinate, which, after expanding $R$ to first order in $\ell/R_{0}$, couples the bright-state population linearly to $a_{-}^{\vphantom{\dagger}}+a_{-}^{\dagger}$. Positive correlations thus increase the occupation seen by the bright channel but decrease that seen by the dark channel and the force.

**中文:** 对于 $j=11$，两个原子都受驱动。理想驱动只把 $\ket{11}$ 与亮态 $\ket W=(\ket{1r}+\ket{r1})/\sqrt2$ 耦合，暗态 $\ket D=(\ket{1r}-\ket{r1})/\sqrt2$ 没有布居。改用质心模和相对模 $a_\pm=(a_2\pm a_1)/\sqrt2$ 表示，反冲分成两个通道：亮通道 $\ket{11}\leftrightarrow\ket W$ 耦合到 $a_+$，暗通道 $\ket{11}\leftrightarrow\ket D$ 耦合到 $a_-$。相应占据数是 $\braket{n_\pm}=\bar N\pm\chi$，其中 $\bar N=(\braket{n_1}+\braket{n_2})/2$。在有限阻塞下，$\ket{r_1r_2}$ 的虚布居还会产生随原子间距 $R$ 变化的亮态光移。光移的梯度对相对坐标施加力。将 $R$ 按 $\ell/R_0$ 展开到一阶后，该力把亮态布居线性耦合到 $a_-+a_-^\dagger$。因此，正关联使亮通道感受到的占据数增加，同时使暗通道和阻塞力感受到的占据数下降。

<a id="read-S049"></a>
### 解读｜补充推导：亮态和暗态为什么看到不同的运动

展开式 [(1)](#E1) 中的反冲指数后，$|11\rangle\to|r1\rangle$ 的线性反冲正比于 $x_1$，$|11\rangle\to|1r\rangle$ 的线性反冲正比于 $x_2$。投影到亮态给出 $(x_2+x_1)/\sqrt2$，投影到暗态给出 $(x_2-x_1)/\sqrt2$。两个投影分别选择共模与差模。有限阻塞时，$B(R)$ 随 $x_2-x_1$ 变化，所以阻塞力也选中差模。在固定 $\bar N$ 下提高 $\chi$，两通道的一升一降由 $\mathcal B$ 加权决定净效果。

<a id="S050"></a>
**Source:** PDF 第 10 页（补充材料第 2 页） · S050

**Original:** The force also interferes with the bright-channel recoil. These cross terms couple the center-of-mass and relative modes and are weighted by the correlator

**中文:** 阻塞力也会与亮通道的反冲发生干涉。这些交叉项将质心模和相对模耦合起来，其权重为以下关联函数，

<a id="ES4"></a>
**式 (S4)** · PDF 第 10 页（补充材料第 2 页） · [核对原图](assets/eq-S4.png)

$$
\Braket{\Psi_{0}|\left[\tilde{a}_{+}(t^{\prime})+\tilde{a}_{+}^{\dagger}(t^{\prime})\right]\left[\tilde{a}_{-}(t)+\tilde{a}_{-}^{\dagger}(t)\right]|\Psi_{0}}=\delta n\,\cos(\omega\tau)-2\varkappa\sin(\omega\tau),
$$

<a id="S051"></a>
**Source:** PDF 第 10 页（补充材料第 2 页） · S051

**Original:** with the occupation imbalance $\delta n=\braket{n_{2}}-\braket{n_{1}}$ and $\varkappa=\text{Im}\braket{a_{1}^{\dagger}a_{2}^{\vphantom{\dagger}}}$. Under atom exchange $1\leftrightarrow 2$, the moments $\bar{N}$ and $\chi$ are symmetric, while $\delta n$ and $\varkappa$ are antisymmetric. The recoil is exchange-symmetric, so after summing pairwise over computational states in Eq. [(2)](#E2) of the main text every purely recoil-induced contribution can depend only on the symmetric moments $\bar{N}$ and $\chi$. The force on the other hand, acting on the relative coordinate, is exchange-antisymmetric: its second-order contributions are symmetric and involve again only $\bar{N}$ and $\chi$, whereas the interfering term including both recoil and force, is antisymmetric and retains $\delta n$ and $\varkappa$.

**中文:** 其中占据数不平衡 $\delta n=\braket{n_2}-\braket{n_1}$，且 $\varkappa=\operatorname{Im}\braket{a_1^\dagger a_2}$。交换原子 $1\leftrightarrow2$ 时，$\bar N$ 和 $\chi$ 保持不变，而 $\delta n$ 和 $\varkappa$ 变号。反冲在交换下对称，因此在正文式 [(2)](#E2) 中对计算态两两求和以后，纯反冲贡献只能依赖对称的矩 $\bar N$ 和 $\chi$。作用在相对坐标上的力在交换下反对称。它的二阶贡献仍是对称的，同样只涉及 $\bar N$ 和 $\chi$，而由反冲和力共同产生的干涉项则是反对称的，因此保留 $\delta n$ 和 $\varkappa$。

<a id="S052"></a>
**Source:** PDF 第 10 页（补充材料第 2 页） · S052

**Original:** *Total infidelity.* Summing the contributions of all computational subspaces in Eq. [(2)](#E2), we finally obtain

**中文:** **总不保真度。** 在正文式 [(2)](#E2) 中加总所有计算子空间的贡献，最终得到

<a id="ES5"></a>
**式 (S5)** · PDF 第 10 页（补充材料第 2 页） · [核对原图](assets/eq-S5.png)

$$
1-F=\frac{1}{d(d+1)}\left[\left(\bar{N}+\tfrac{1}{2}\right)\mathcal{A}+2\chi\,\mathcal{B}+\mathcal{C}+\delta n\,\mathcal{D}+2\varkappa\,\mathcal{E}\right],
$$

<a id="S053"></a>
**Source:** PDF 第 10 页（补充材料第 2 页） · S053

**Original:** which separates the motional moments $\bar{N}$, $\chi$, $\delta n$, and $\varkappa$ from five protocol constants $\mathcal{A}$–$\mathcal{E}$. The latter depend only on the gate pulse, i.e. its amplitudes, phase profile, and duration, and on the blockade interaction, not on the motional state. The constants $\mathcal{D}$ and $\mathcal{E}$ arise exclusively from the interference between recoil and blockade force and vanish at infinite blockade. For instantaneous pulses and infinite blockade, the motional states are rigidly displaced, $\mathcal{C}$ vanishes, and $\mathcal{A}$ and $\mathcal{B}$ reduce to the expressions given below Eq. [(4)](#E4) of the main text. For exchange-symmetric motional states, $\delta n=\varkappa=0$, only the terms involving $\mathcal{A}$, $\mathcal{B}$, and $\mathcal{C}$ remain.

**中文:** 这个表达式把运动矩 $\bar N$、$\chi$、$\delta n$ 和 $\varkappa$ 与五个协议常数 $\mathcal A$ 至 $\mathcal E$ 分开。协议常数只取决于门脉冲的幅度、相位随时间的变化、脉冲时长和阻塞相互作用。$\mathcal D$ 和 $\mathcal E$ 全部来自反冲与阻塞力的干涉，在无限阻塞时为零。对瞬时脉冲和无限阻塞，运动态作刚性位移，$\mathcal C$ 消失，$\mathcal A$ 和 $\mathcal B$ 化为正文式 [(4)](#E4) 下方给出的表达式。对交换对称的运动态，$\delta n=\varkappa=0$，只剩下涉及 $\mathcal A$、$\mathcal B$ 和 $\mathcal C$ 的项。

<a id="supp-ii"></a>
### SII　拟合 $\mathcal A$、$\mathcal B$ 和 $\mathcal C$ 的具体方法 / SII. Details on the fitting procedure for $\mathcal A$, $\mathcal B$, and $\mathcal C$

<a id="S054"></a>
**Source:** PDF 第 10 页（补充材料第 2 页） · S054

**Original:** In this section, we describe how we verify Eq. [(S5)](#ES5) numerically for the case where $\delta n=0$ and $\varkappa=0$. To this end, we first determine the gate parameters and target phases in the absence of motion. For the $\pi$–$2\pi$–$\pi$ and Levine–Pichler protocols, we use the parameters given in [App. C](#appendix-c) of the main text. For the time-optimal protocol, we minimize the gate infidelity in the absence of motion ($\eta=0$) separately for finite and infinite blockade. In both cases, the optimization reaches $1-F=0$ to numerical precision. The target is a CZ gate up to single-qubit $Z$-rotations, i.e., $U=\mathrm{diag}\left(1,e^{\mathrm{i}\phi_{1}},e^{\mathrm{i}\phi_{2}},e^{\mathrm{i}(\phi_{1}+\phi_{2}+\pi)}\right)$, where the single-qubit phases $\phi_{1}$ and $\phi_{2}$ are read off from the propagator in the absence of motion. These target phases are kept fixed for all motional states. In actual experiments, the single-qubit phases would be calibrated on the motional ensemble, i.e., optimized for its average phase. Here we instead use the phases of the gate without motion. Since optimizing the phases for the motional ensemble can only lower the infidelity, our values are an upper bound with respect to this choice.

**中文:** 本节说明如何在 $\delta n=0$ 且 $\varkappa=0$ 时用数值方法检验式 [(S5)](#ES5)。首先，在无运动的条件下确定门参数和目标相位。对 $\pi-2\pi-\pi$ 和 Levine–Pichler 协议，采用正文[附录 C](#appendix-c) 的参数。对时间最优协议，分别在有限和无限阻塞下最小化无运动时（$\eta=0$）的门不保真度。两种情况下，优化都在数值精度内达到 $1-F=0$。目标门是在单量子比特 $Z$ 旋转意义下等价的 CZ 门，即 $U=\mathrm{diag}(1,e^{\mathrm i\phi_1},e^{\mathrm i\phi_2},e^{\mathrm i(\phi_1+\phi_2+\pi)})$。单量子比特相位 $\phi_1$ 和 $\phi_2$ 从无运动时的演化算符读出，对所有运动态保持相同。实际实验通常用运动系综来校准单量子比特相位，也就是根据系综的平均相位来优化。这里采用无运动时门的相位。由于针对运动系综优化相位只会降低不保真度，因此相对于这一选择，本文的数值构成上界。

<a id="S055"></a>
**Source:** PDF 第 10 页（补充材料第 2 页） · S055

**Original:** We then construct the motional steady states of the uncorrelated, correlated, and synchronized ensembles at two fixed values of the mean occupation $\braket{n}$, i.e., we vary the dissipative coupling $V$ and readjust one single-atom parameter at each value of $V$. For the uncorrelated ensemble, the motional state is the product of two thermal states, $\varrho_{\mathrm{th}}(\braket{n})\otimes\varrho_{\mathrm{th}}(\braket{n})$, such that $\chi=0$. For the correlated ensemble, the steady state of Eq. [(7)](#E7) of the main text is Gaussian, and the common and differential modes are independently thermal with occupations given by Eq. [(8)](#E8) of the main text. For the synchronized ensemble, we compute the steady state of Eq. [(9)](#E9) of the main text numerically with $\kappa_{-}$ fixed, and determine $\kappa_{+}$ at each $V$ such that $\braket{n}$ attains its target value. In all cases, the occupation $\braket{n}$ and the correlation $\chi$ entering the analysis below are evaluated from the actual motional state.

**中文:** 然后选取平均占据数 $\braket{n}$ 的两个固定值，分别构造无关联、关联及同步系综的运动稳态。具体而言，改变耗散耦合 $V$，在每个 $V$ 下重新调整一个单原子参数。无关联系综的运动态是两个热态的直积 $\varrho_{\mathrm{th}}(\braket{n})\otimes\varrho_{\mathrm{th}}(\braket{n})$，所以 $\chi=0$。对关联系综，正文式 [(7)](#E7) 的稳态是高斯态，共模和差模各自处于独立的热态，占据数由正文式 [(8)](#E8) 给出。对同步系综，在固定 $\kappa_-$ 的条件下数值求解正文式 [(9)](#E9) 的稳态，并对每个 $V$ 调整 $\kappa_+$，直到 $\braket{n}$ 达到目标值。在所有情况下，下文分析所用的 $\braket{n}$ 和 $\chi$ 都从实际的运动态计算。

<a id="S056"></a>
**Source:** PDF 第 10–11 页（补充材料第 2–3 页） · S056

**Original:** Next, we propagate both atoms, each described by the three levels $\ket{0_{i}}$, $\ket{1_{i}}$, and $\ket{r_{i}}$, together with both motional modes under the Hamiltonian [(1)](#E1) of the main text, where we specifically keep the dependence of the Rydberg blockade on the interatomic distance $R$. Moreover, $\Omega(t)$ and $\Delta$ contain the protocol-specific amplitudes, phases, and detunings, and the laser is tuned to the recoil-shifted resonance. The photon recoil enters through the operator $e^{\mathrm{i}\eta(a_{i}^{\dagger}+a_{i})}$ without any Lamb–Dicke expansion. The motion is initialized in the full motional density matrix $\varrho_{\mathrm{mot}}$ of the respective ensemble, and the average gate fidelity is computed after tracing out the motion. For each protocol and blockade strength, we fit Eq. [(5)](#E5) with $\delta n=\varkappa=0$ by linear least squares, using *only* the uncorrelated and correlated ensembles at both values of $\braket{n}$. With the constants fixed, we then predict the infidelity of the synchronized ensemble from Eq. [(5)](#E5) without any free parameter.

**中文:** 接着，在正文哈密顿量 [(1)](#E1) 下同时演化两个原子及其两个运动模式。每个原子用三个能级 $\ket{0_i}$、$\ket{1_i}$ 和 $\ket{r_i}$ 描述。这里明确保留了里德堡阻塞对原子间距 $R$ 的依赖。$\Omega(t)$ 和 $\Delta$ 还包含与门协议对应的幅度、相位和失谐，激光调到计入反冲位移的共振频率。光子反冲用完整的算符 $e^{\mathrm i\eta(a_i^\dagger+a_i)}$ 表示，不作 Lamb–Dicke 展开。用各系综完整的运动密度矩阵 $\varrho_{\mathrm{mot}}$ 初始化运动，迹掉运动自由度后再计算平均门保真度。对每种门协议和阻塞强度，我们在线性最小二乘拟合式 [(5)](#E5) 时取 $\delta n=\varkappa=0$，并且只用对应于两个 $\braket{n}$ 取值的无关联与关联系综数据。然后固定这些常数，用式 [(5)](#E5) 预测同步系综的不保真度，不再引入自由参数。

<a id="S057"></a>
**Source:** PDF 第 11 页（补充材料第 3 页） · S057

**Original:** As we do not use the synchronized ensemble, which is non-Gaussian, to fit any of the parameters, it provides an independent test. The agreement between the predicted and the numerically obtained infidelities directly tests whether the motional state enters the gate infidelity only through its second moments to leading order.

**中文:** 非高斯的同步系综没有参与任何参数的拟合，因此提供了一项独立检验。比较预测值和数值模拟得到的不保真度，可以直接检验在最低非零阶上，运动态是否只通过其二阶矩影响门不保真度。

<a id="supp-iii"></a>
### SIII　阻塞力、交换不对称与陷阱频差 / SIII. Blockade force, exchange asymmetry, and trap-frequency mismatch

<a id="S058"></a>
**Source:** PDF 第 11 页（补充材料第 3 页） · S058

**Original:** In this section, we quantify the contributions to Eq. [(S5)](#ES5) that arise from the position dependence of the blockade, namely the force on the relative coordinate and, with it, the terms proportional to $\delta n$ and $\varkappa$. We then discuss how the same mechanism governs the sensitivity to unequal trap frequencies.

**中文:** 本节量化阻塞随位置变化而给式 [(S5)](#ES5) 带来的各项贡献，包括作用于相对坐标的力，以及随之出现的正比于 $\delta n$ 和 $\varkappa$ 的项。随后我们讨论同一机制如何决定门对陷阱频率不等的敏感性。

<a id="S059"></a>
**Source:** PDF 第 11 页（补充材料第 3 页） · S059

**Original:** *Blockade force.* At finite blockade, the bright state $\ket{W}$ is light-shifted by $\Omega^{2}/2B$ through the virtual population of $\ket{r_{1}r_{2}}$. The pulse parameters are calibrated to this shift at an ideal separation $R_{0}$. The shift, however, depends on the interatomic distance $R=R_{0}+x_{2}-x_{1}$, and for a van der Waals interaction, $B\propto R^{-6}$, it varies by a factor $1-6(x_{2}-x_{1})/R_{0}$ to first order. Since the gate is short compared to the trap period, $\omega\ll\Omega$, the relative coordinate is frozen during the pulse, and each realization of $x_{2}-x_{1}$ acts as a static miscalibration of the light shift, i.e., a detuning error on the $\ket{11}\leftrightarrow\ket{W}$ transition. In the language of Eq. [(S5)](#ES5), the force adds to $\mathcal{A}$ and $\mathcal{B}$ with $\Delta\mathcal{B}=-\Delta\mathcal{A}/2$ and leaves $\mathcal{C}$ unchanged to leading order in $\omega T$. It depends on the motional state only through the occupation $N_{-}$ of the relative mode, which is the same quantity that controls the dark recoil channel in [Sec. SI](#supp-i). Positive correlations therefore suppress the light-shift error, and a perfectly synchronized pair, $\chi\to\bar{N}$, retains only the zero-point spread of the relative coordinate. For realistic parameters, the gate error due to the blockade force is comparable to the photon recoil contribution.

**中文:** **阻塞力。** 阻塞有限时，$\ket{r_1r_2}$ 的虚布居使亮态 $\ket W$ 产生大小为 $\Omega^2/2B$ 的光移。脉冲参数根据理想间距 $R_0$ 下的光移校准。然而，光移取决于原子间距 $R=R_0+x_2-x_1$。对于满足 $B\propto R^{-6}$ 的范德瓦耳斯相互作用，一阶下它按因子 $1-6(x_2-x_1)/R_0$ 变化。由于门时长远短于陷阱周期，即 $\omega\ll\Omega$，在脉冲期间可以把相对坐标视为冻结。每个具体的 $x_2-x_1$ 都相当于给光移引入一个静态的校准偏差，也就是 $\ket{11}\leftrightarrow\ket W$ 跃迁的失谐误差。在式 [(S5)](#ES5) 中，阻塞力对 $\mathcal A$ 和 $\mathcal B$ 增添的贡献满足 $\Delta\mathcal B=-\Delta\mathcal A/2$。在 $\omega T$ 的最低阶，$\mathcal C$ 不变。该力只通过相对模占据数 $N_-$ 感知运动态，$N_-$ 也正是补充材料[第 SI 节](#supp-i)中控制暗态反冲通道的量。因此，正关联抑制光移误差。对完全同步的原子对，$\chi\to\bar N$，相对坐标只剩零点展宽。在实际参数下，阻塞力引起的门误差与光子反冲的贡献量级相当。

<a id="read-S059"></a>
### 解读｜原文中的展开因子

PDF 把 $1-6(x_2-x_1)/R_0$ 写在光移的句子里。按同一段给出的 $B\propto R^{-6}$，这个因子是 $B(R)/B(R_0)$ 的一阶展开。若直接展开与 $1/B$ 成正比的光移，其相对变化因子为 $1+6(x_2-x_1)/R_0$。原文与译文保留原符号，复算阻塞力以及它与反冲的干涉时需要核对符号约定。

<a id="S060"></a>
**Source:** PDF 第 11 页（补充材料第 3 页） · S060

**Original:** *Exchange-asymmetric terms.* The constants $\mathcal{D}$ and $\mathcal{E}$ arise from the interference of recoil and blockade force. They are therefore bilinear in $\eta$ and $(\Omega/B)(\ell/R_{0})$ and, at fixed $B/\Omega$, scale as $1/R_{0}$. A bath imbalance $\bar{n}_{1}\neq\bar{n}_{2}$ yields $\delta n\neq 0$ and $\varkappa=0$, see [App. B](#appendix-b) of the main text. A relative phase $\theta$ in the collective dissipator, $V\mathcal{D}[a_{1}-e^{\mathrm{i}\theta}a_{2}]$, instead rotates the correlation: since the local rotation $a_{2}\to e^{\mathrm{i}\theta}a_{2}$ commutes with the single-atom Liouvillians of both ensembles, the steady state follows $\braket{a_{1}^{\dagger}a_{2}^{\vphantom{\dagger}}}\to e^{-\mathrm{i}\theta}\braket{a_{1}^{\dagger}a_{2}^{\vphantom{\dagger}}}$, such that $\chi\to\chi\cos\theta$ and $\varkappa\to-\chi\sin\theta$ at unchanged occupations. The infidelity then depends on $\theta$ through $2\chi(\mathcal{B}\cos\theta-\mathcal{E}\sin\theta)$, and the optimal phase, $\tan\theta^{\ast}=-\mathcal{E}/\mathcal{B}$, lowers the infidelity by an amount of second order in $\mathcal{E}/\mathcal{B}$. In the simulations with $B(R)$ at $R_{0}=2\,\mu$m, we find $\mathcal{E}\approx 1.6\times 10^{-5}\approx|\mathcal{B}|/5$, which yields a gain below $10^{-6}$ for the ensembles of [Fig. 1b](#F001) of the main text, while the slope of the infidelity with respect to $\delta n$ at fixed $\bar{N}$ is only of order $10^{-9}$. The term $\delta n\mathcal{D}$ is therefore negligible, and $2\varkappa\mathcal{E}$ contributes only if the motional state carries $\varkappa\neq 0$, which requires a dissipator phase or unequal trap frequencies. A thermal imbalance alone affects the gate only through $\bar{N}$ and $\chi$. The phase $\theta$ nevertheless becomes relevant for unequal trap frequencies, where it compensates a precession-induced phase lag of $\braket{a_{1}^{\dagger}a_{2}^{\vphantom{\dagger}}}$, see [Fig. 1c](#F001) of the main text and below.

**中文:** **交换反对称项。** 常数 $\mathcal D$ 和 $\mathcal E$ 来自反冲与阻塞力的干涉，所以对 $\eta$ 和 $(\Omega/B)(\ell/R_0)$ 呈双线性。在固定 $B/\Omega$ 时，它们随 $1/R_0$ 缩放。热浴不平衡 $\bar n_1\ne\bar n_2$ 会使 $\delta n\ne0$，但 $\varkappa=0$，见正文[附录 B](#appendix-b)。在集体耗散项 $V\mathcal D[a_1-e^{\mathrm i\theta}a_2]$ 中引入相对相位 $\theta$ 则会旋转关联。局域旋转 $a_2\to e^{\mathrm i\theta}a_2$ 与两个系综各自的单原子刘维尔算符对易，所以稳态中 $\braket{a_1^\dagger a_2}\to e^{-\mathrm i\theta}\braket{a_1^\dagger a_2}$，即 $\chi\to\chi\cos\theta$、$\varkappa\to-\chi\sin\theta$，占据数保持不变。因此，不保真度通过 $2\chi(\mathcal B\cos\theta-\mathcal E\sin\theta)$ 依赖于 $\theta$。最优相位满足 $\tan\theta^\ast=-\mathcal E/\mathcal B$，所降低的不保真度是 $\mathcal E/\mathcal B$ 的二阶量。在 $R_0=2\,\mu\mathrm m$ 下保留 $B(R)$ 的模拟中，我们得到 $\mathcal E\approx1.6\times10^{-5}\approx|\mathcal B|/5$。对正文[图 1b](#F001) 的系综，由此带来的改善低于 $10^{-6}$。固定 $\bar N$ 时，不保真度对 $\delta n$ 的斜率也仅为 $10^{-9}$ 量级。因此 $\delta n\mathcal D$ 项可忽略，且只有运动态含有非零 $\varkappa$ 时，$2\varkappa\mathcal E$ 才有贡献。这需要耗散器的相位或不相等的陷阱频率。仅有热不平衡时，门只通过 $\bar N$ 和 $\chi$ 受到影响。不过，陷阱频率不等时，$\theta$ 仍然重要，因为它能补偿进动引起的 $\braket{a_1^\dagger a_2}$ 相位滞后，见正文[图 1c](#F001) 和下文。

<a id="S061"></a>
**Source:** PDF 第 11 页（补充材料第 3 页） · S061

**Original:** *Trap-frequency mismatch.* For short gate times $\Delta\omega\sim\omega\ll\Omega$, mismatched trap frequencies $\Delta\omega=\omega_{1}-\omega_{2}$ do not affect the gate dynamics itself but only the motional steady state, so that Eq. [(S5)](#ES5) remains applicable. Since both the dark state coupling and the blockade force are controlled by $N_{-}$, these error channels grow together. Pictorially speaking, the relative atom velocity acts as a differential Doppler detuning between the atoms, which couples the bright state $\ket{W}$ to the dark state $\ket{D}$, with a variance proportional to $\eta^{2}\omega^{2}(2N_{-}+1)$. Compensating the phase lag by a suitable $\theta$ restores part of $\chi$ and thereby reduces $N_{-}$, which is the mechanism behind the partial recovery shown in [Fig. 1c](#F001) of the main text. With the position-dependent blockade, the phase lag also produces $\varkappa\neq 0$ and thus a contribution $2\varkappa\mathcal{E}$ that is first order in the lag. For the parameters of [Fig. 1c](#F001) and $R_{0}=2\,\mu$m, it amounts to up to $2.5\times 10^{-6}$ and is removed together with the lag by the same phase $\theta^{\ast}$. Optimizing $\theta$ beyond this compensation, i.e., exploiting $\mathcal{E}$, gains less than $10^{-6}$ of fidelity. Finally, we note that a differential polarizability of the Rydberg state would introduce a position-dependent detuning that is quadratic in $x_{i}$. For Gaussian motional states, such a term would again enter through the second moments and be reduced for correlated motion, since its differential part involves the product of the relative and center-of-mass spreads. We omit a corresponding discussion here.

**中文:** **陷阱频率失配。** 在短门时长条件 $\Delta\omega\sim\omega\ll\Omega$ 下，陷阱频差 $\Delta\omega=\omega_1-\omega_2$ 只影响运动稳态，对门动力学本身没有影响，因此式 [(S5)](#ES5) 仍适用。由于暗态耦合和阻塞力都由 $N_-$ 控制，这两个误差通道会一并增强。直观地说，原子间的相对速度相当于两原子之间的差分多普勒失谐，使亮态 $\ket W$ 与暗态 $\ket D$ 耦合，其方差与 $\eta^2\omega^2(2N_-+1)$ 成正比。用适当的 $\theta$ 补偿相位滞后，可以恢复一部分 $\chi$，从而降低 $N_-$。这就是正文[图 1c](#F001) 所示部分恢复的机制。在阻塞随位置变化时，相位滞后还会使 $\varkappa\ne0$，从而产生对滞后一阶敏感的贡献 $2\varkappa\mathcal E$。对[图 1c](#F001) 的参数和 $R_0=2\,\mu\mathrm m$，此贡献最高为 $2.5\times10^{-6}$，并随相位滞后一起被相同的 $\theta^\ast$ 消除。在这项补偿之外，继续利用 $\mathcal E$ 优化 $\theta$，可增加的保真度小于 $10^{-6}$。最后，里德堡态的差分极化率会带来依赖位置的失谐，这一项对 $x_i$ 是二次的。对于高斯运动态，这一项同样通过二阶矩进入，并可由关联运动降低，因为其差分部分涉及相对坐标与质心坐标展宽的乘积。本文省略对此的进一步讨论。

<a id="N002"></a>
**Source:** PDF 第 11 页（补充材料第 3 页） · N002

**Original:** C.W.W. and F.H. contributed equally to this work.

**中文:** C.W.W. 与 F.H. 对本工作贡献相同。

<a id="refs-supp"></a>
## 补充材料参考文献 / References

<a id="RS001"></a>
**Source:** PDF 第 11 页（补充材料第 3 页） · RS001

**Original:** [S1] M. A. Nielsen, “A simple formula for the average gate fidelity of a quantum dynamical operation,” Physics Letters A 4, 249 (2002).

**中文:** [S1] 量子动力学操作的平均门保真度的一个简单公式

<a id="RS002"></a>
**Source:** PDF 第 11 页（补充材料第 3 页） · RS002

**Original:** [S2] S. Jandura and G. Pupillo, “Time-optimal two- and three-qubit gates for Rydberg atoms,” Quantum 6, 712 (2022).

**中文:** [S2] 里德堡原子的时间最优双量子比特和三量子比特门

<a id="glossary"></a>
## 术语对照 / Terminology

| 英文 | 中文 |
| :--- | :--- |
| Rydberg blockade | 里德堡阻塞 |
| gate infidelity | 门不保真度 $1-F$ |
| occupation | 占据数 |
| common and differential modes | 共模与差模，亦称质心模与相对模 |
| exchange symmetry | 交换对称性 |
| engineered collective dissipation | 经过设计的集体耗散 |
| limit-cycle oscillator | 极限环振子 |
| blockade force | 阻塞力 |
| light shift | 光移 |

<a id="reading-notes"></a>
## 阅读提示 / Reading notes

使用[式 (6)](#E6) 复算时，先确认门结束时的泄漏处理、目标相位、频率失配与门时长的比值，再计算运动稳态的二阶矩。数值对照见[图 1](#F001)、[参数表](#T001)和[补充材料 SII](#supp-ii)。精确脉冲参数、运动 Fock 空间截断和数值收敛阈值等复现细节见 [translation_notes.md](translation_notes.md) 中的记录。
