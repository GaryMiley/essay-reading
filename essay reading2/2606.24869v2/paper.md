# Rapid Cavity-Based Mid-Circuit Measurement and Feedforward in a Neutral Atom Array

中性原子阵列中基于光腔的快速中途测量与前馈

Tsai-Chen Lee, Jacquelyn Ho, Yue-Hui Lu, Tai Xiang, Nathaniel B. Vilas, Zhenjie Yan, Dan M. Stamper-Kurn

Phys. Rev. Lett. 137, 203601 (2026) · [arXiv:2606.24869v2](https://arxiv.org/abs/2606.24869v2) · [DOI: 10.1103/q8k6-mj9z](https://doi.org/10.1103/q8k6-mj9z)

## 章节目录

[摘要](#abstract) · [研究背景](#intro) · [腔读出与屏蔽](#readout) · [Ramsey 验证与相位前馈](#ramsey) · [自适应判别与条件态制备](#adaptive) · [讨论](#discussion) · [致谢](#ack) · [正文参考文献](#refs) · [I. 选址照明](#supp1) · [II. 1529 nm 光屏蔽](#supp2) · [III. 探测保真度分析](#supp3) · [IV. 屏蔽量子位的测量诱导退相干](#supp4) · [V. 通过测量与前馈判别和制备量子态](#supp5) · [补充材料参考文献](#supprefs) · [阅读提示与术语](#reading)

## PDF 页码目录

[PDF 1](#S001) · [PDF 2](#S007) · [PDF 3](#S011) · [PDF 4](#S016) · [PDF 5](#S019) · [PDF 6](#R20) · [PDF 7（印刷页 未标页码）](#S023) · [PDF 8（印刷页 S2）](#S028) · [PDF 9（印刷页 S3）](#S032) · [PDF 10（印刷页 S4）](#S037) · [PDF 11（印刷页 S5）](#S045)

<a id="M001"></a>

**Source:** PDF 1 · M001

**Original:** Tsai-Chen Lee, Jacquelyn Ho, Yue-Hui Lu, Tai Xiang, Nathaniel B. Vilas, Zhenjie Yan, Dan M. Stamper-Kurn ($^{1,2}$ Lee, Ho, Lu, Xiang, Vilas; $^{1,3}$ Yan; $^{1,2,4,*}$ Stamper-Kurn). 1. Department of Physics, University of California, Berkeley, California 94720  
2. Challenge Institute for Quantum Computation, University of California, Berkeley, California 94720  
3. Department of Physics, Columbia University, New York, NY 10027  
4. Materials Sciences Division, Lawrence Berkeley National Laboratory, Berkeley, California 94720

**中文:** Tsai-Chen Lee, Jacquelyn Ho, Yue-Hui Lu, Tai Xiang, Nathaniel B. Vilas, Zhenjie Yan, Dan M. Stamper-Kurn（机构编号同原文）。1. 加州大学伯克利分校物理系，加利福尼亚州伯克利 94720  
2. 加州大学伯克利分校挑战量子计算研究所，加利福尼亚州伯克利 94720  
3. 哥伦比亚大学物理系，纽约州纽约市 10027  
4. 劳伦斯伯克利国家实验室材料科学部，加利福尼亚州伯克利 94720

<a id="abstract"></a>

## 摘要 / Abstract

<a id="S001"></a>

**Source:** PDF 1 · S001

**Original:** Measuring part of a quantum system in the midst of its evolution and acting on the result in real time is essential for numerous quantum information protocols. Neutral-atom arrays are a leading platform for quantum information processing, but their mid-circuit measurement-and-feedforward cycle times have remained slow, typically exceeding 1 ms. Here we demonstrate fast mid-circuit measurement and real-time feedforward in an array of atomic qubits coupled to a high-finesse optical cavity. Local light shifts tune individual data qubits out of resonance with the cavity, shielding their coherence, while a near-resonant probe drives a selected qubit whose emission is collected with Purcell enhancement. Mid-circuit measurements of four qubits with sub-percent infidelity reduce the coherence of a fifth unmeasured data qubit by less than 2%. We implement real-time feedforward to correct measurement-induced phase shifts and to realize an adaptive circuit for optimal quantum-state discrimination and conditional state preparation. Our approach reduces the measurement-and-feedforward cycle time to below 100 $\mu$s and establishes optical cavities as a route to fast control of neutral-atom quantum systems.

**中文:** 许多量子信息协议都需要在量子系统演化途中测量其中一部分，并实时根据结果采取操作。中性原子阵列是量子信息处理的主流平台之一，但其中途测量与前馈的周期仍然较长，通常超过 1 ms。我们在与高精细度光腔耦合的原子量子位阵列中演示了快速中途测量与实时前馈。局部光移使各数据量子位偏离腔共振，从而保护其相干性。近共振探测光驱动选定的量子位，随后借助珀塞尔增强收集其发射的光子。在以低于 1% 的测量不保真度读出四个量子位后，第五个未测量量子位的相干性下降不到 2%。我们利用实时前馈校正测量诱导的相移，并实现用于最优量子态判别和条件态制备的自适应线路。这一方法将测量与前馈周期缩短到 100 µs 以下，表明光腔可用于快速控制中性原子量子系统。

<a id="intro"></a>

## 研究背景 / Introduction

<a id="S002"></a>

**Source:** PDF 1 · S002

**Original:** The state of an evolving quantum system becomes nondeterministic owing both to inherent quantum uncertainty and to errors incurred from imprecise operations or environmental decoherence. Mid-circuit measurement, wherein information is extracted from a portion of a quantum system, and feedforward control conditioned on such information allows one to steer quantum systems toward more certain outcomes and functions. Mid-circuit measurement and feedforward is central to many quantum information applications, including error correction [[1](#R1)–[6](#R6)], measurement-based computation [[7]](#R7), adaptive circuits [[8](#R8)–[11](#R11)], optimized measurement [[12](#R12)–[14](#R14)], preparation and stabilization of entangled states [[8](#R8), [15](#R15)–[17](#R17)], and studies of measurement-induced phase transitions [[18](#R18)–[20](#R20)].

**中文:** 量子系统在演化中会呈现不确定性，既源于量子理论本身，也来自操作不精确和环境退相干引入的误差。在线路执行途中测量系统的一部分，再根据获得的信息实施前馈控制，可以把系统引向更确定的结果，使其执行预期功能。中途测量与前馈是许多量子信息应用的核心，包括量子纠错 [[1](#R1)–[6](#R6)]、基于测量的量子计算 [[7]](#R7)、自适应线路 [[8](#R8)–[11](#R11)]、优化测量 [[12](#R12)–[14](#R14)]、纠缠态的制备与稳定 [[8](#R8), [15](#R15)–[17](#R17)]，以及测量诱导相变研究 [[18](#R18)–[20](#R20)]。

<a id="S003"></a>

**Source:** PDF 1 · S003

**Original:** Neutral atom arrays have emerged as a leading platform for quantum science [[21]](#R21). Mid-circuit measurement [[4](#R4), [22](#R22)–[31](#R31)] and adaptive feedforward protocols [[25](#R25), [28](#R28), [29](#R29), [32](#R32), [33](#R33)] have been demonstrated in these systems. However, measurement-and-feedforward cycles in neutral atom systems remain limited to $\gtrsim 1$ ms, more than three orders of magnitude slower than typical coherent quantum operations. This speed limit is set by the long times needed to transport atoms to dedicated measurement zones and to collect photons fluoresced into free space.

**中文:** 中性原子阵列已成为量子科学的主流平台之一 [[21]](#R21)，其中已经实现中途测量 [[4](#R4), [22](#R22)–[31](#R31)] 和自适应前馈协议 [[25](#R25), [28](#R28), [29](#R29), [32](#R32), [33](#R33)]。不过，这类系统的测量与前馈周期仍在约 1 ms 或更长，比典型的相干量子操作慢三个数量级以上。主要耗时来自把原子运送到专用测量区，以及收集原子向自由空间发出的荧光光子。

<a id="S004"></a>

**Source:** PDF 1 · S004

**Original:** In this work, we speed up mid-circuit measurement and feedforward control in a neutral-atom qubit array by combining two techniques. To eliminate the time needed for atom transport, we use site-selective *in-situ* light-induced energy shifts to separate the optical resonances of unmeasured data qubits from those of unshifted measured qubits, protecting them from mid-circuit optical measurement errors [[26](#R26), [34](#R34)]. To reduce the time needed for photodetection, we couple the array strongly to an optical cavity, enabling rapid Purcell-enhanced collection of photons emitted by measured qubits that are exposed to a site-selective near-resonant optical drive [[23](#R23), [34](#R34)–[36](#R36)]. Sequential mid-circuit measurements of four atomic qubits with sub-percent infidelity are found to reduce the coherence of a fifth unmeasured data qubit by less than 2%. Furthermore, we demonstrate two applications of rapid feedforward control conditioned on mid-circuit measurement outcomes: adaptive correction of coherent phase shifts on data qubits that are contingent on the states of measured qubits, and an adaptive quantum circuit for quantum-state discrimination and coherent state preparation. Altogether, we reduce measurement-and-feedforward cycle times to as low as 45 $\mu$s, improving on current free-space atom array approaches by an order of magnitude.

**中文:** 本文结合两种技术，加快中性原子量子位阵列的中途测量和前馈控制。为省去搬运原子的时间，我们在选定位置原位施加光致移频，使未测量数据位与未移频的被测位具有不同的光学共振频率，保护数据位免受中途光学读出引起的误差 [[26](#R26), [34](#R34)]。为缩短光子探测时间，我们将阵列与光腔强耦合，并用局域近共振光驱动被测量子位，借助珀塞尔增强快速收集其发射的光子 [[23](#R23), [34](#R34)–[36](#R36)]。四个原子量子位依次进行中途测量，测量不保真度低于 1%，第五个未测量数据位的相干性下降不到 2%。我们还展示了两种由中途测量结果触发的快速前馈：一是自适应校正数据位上取决于被测位状态的相干相移，二是运行用于量子态判别和相干态制备的自适应线路。测量与前馈周期最短为 45 µs，比现有自由空间原子阵列方案快约一个数量级。

<a id="readout"></a>

## 腔读出与屏蔽 / Cavity readout and shielding

<a id="S005"></a>

**Source:** PDF 1 · S005

**Original:** In our apparatus [[23](#R23), [37](#R37)], we load a one-dimensional tweezer array containing five $^{87}$Rb atoms into a near-concentric Fabry–Perot optical cavity whose TEM$_{00}$ mode resonance is near the D$_2$ transition of $^{87}$Rb at a wavelength of $\lambda=780$ nm ([Fig. 1](#F001)(a)). The atoms are placed along the cavity axis with $19.5\,\mu$m ($25 \lambda$) spacing, on antinodes of the cavity mode. The maximal single-atom cooperativity is $C=g_0^2/2\kappa\gamma=3.0$, with $\{g_0,\kappa,\gamma\}=2\pi\times\{3.1,0.53,3.0\}$ MHz. Here, $2g_0$ is the single-photon Rabi frequency for an atom at a cavity antinode driven on the $\lvert F=2,m_F=2\rangle\rightarrow \lvert F'=3,m_F'=3\rangle$ cycling transition, and $\kappa$ and $\gamma \equiv \Gamma/2$ are the half-linewidths of the cavity and atomic resonances, respectively.

**中文:** 装置 [[23](#R23), [37](#R37)] 将一维光镊阵列中的五个 $^{87}\mathrm{Rb}$ 原子置于近同心法布里–珀罗光腔内。其 $\mathrm{TEM}_{00}$ 模式的共振频率接近 $^{87}\mathrm{Rb}$ 的 $\mathrm D_2$ 跃迁，对应波长 $\lambda=780$ nm（[图 1](#F001)(a)）。相邻原子沿腔轴相隔 19.5 µm（$25\lambda$），位于腔模波腹。单原子最大协同性为 $C=g_0^2/(2\kappa\gamma)=3.0$，其中 $\{g_0,\kappa,\gamma\}=2\pi\times\{3.1,0.53,3.0\}$ MHz。在腔模波腹，$2g_0$ 是原子在循环跃迁 $\lvert F=2,m_F=2\rangle\rightarrow\lvert F'=3,m_F'=3\rangle$ 上的单光子拉比频率，$\kappa$ 和 $\gamma\equiv\Gamma/2$ 分别是腔共振和原子共振的半线宽。

<a id="F001"></a>

### 图 1 / Fig. 1

**Source:** PDF 2 · [C001](#C001)

**首次讨论:** [S005](#S005)

![Fig. 1](assets/fig-1.png)

<a id="C001"></a>

**Source:** PDF 2 · C001

**Original caption:** Cavity detection of a 5-qubit atom array. (a) Experimental setup. AODs direct probe and shielding light onto each atom and AOMs control the light intensities. A single-photon counting module (SPCM) detects cavity emission. An FPGA processes the SPCM signal for adaptively gated measurement and feedforward control of a microwave driving field. (b) Probe light is detuned from the $F\!=\!2$ to $F'\!=\!3$ transition and resonant with the cavity. Shielding light shifts the average frequency of the $F^\prime =3$ levels, decoupling the unmeasured qubits from near-resonant light. (c) Histograms of cavity-emission photon counts in 40 $\mu$s of cavity detection for atoms prepared in the $F=1$ manifold (blue), and in the $|F=2,m_F=0\rangle$ state without (orange) and with (green) adaptive gating for all the atoms in the array. In this data set, probe light is detuned by $\Delta_\mathrm{pa}= -2\pi \times 20$ MHz and undetected atoms are shielded by $\Delta_\mathrm{s}=-2\pi\times700$ MHz. (d) Detection infidelity (blue) and atom loss (red) as a function of maximum detection time with adaptive gating for atoms prepared in $|F=2,m_F=0\rangle$. Infidelity is quantified by limiting the photon detection window, and loss by post-selecting events according to the detection time. Gray dashed lines denote detection infidelities for each of the 5 atoms. Shading indicates uncertainty (68% confidence interval) in the array-averaged values.

**中文图注:** 五量子位原子阵列的腔读出。(a) 实验装置。声光偏转器（AOD）将探测光和屏蔽光分别导向各原子，声光调制器（AOM）控制光强。单光子计数模块（SPCM）探测腔发射。FPGA 处理 SPCM 信号，用于自适应门控测量及驱动微波场的前馈控制。(b) 探测光偏离 $F=2\rightarrow F'=3$ 跃迁，但与腔共振。屏蔽光使 $F'=3$ 能级的平均频率移动，让未测量量子位与近共振光解耦。(c) 对阵列内所有原子进行 40 µs 腔读出得到的光子计数直方图。蓝色对应 $F=1$ 流形，橙色、绿色分别对应 $\lvert F=2,m_F=0\rangle$ 态下无门控和有自适应门控。此组数据取 $\Delta_\mathrm{pa}=-2\pi\times20$ MHz，未测量原子的屏蔽移频为 $\Delta_\mathrm s=-2\pi\times700$ MHz。(d) 对制备在 $\lvert F=2,m_F=0\rangle$ 的原子启用门控时，读出不保真度（蓝色）和原子丢失（红色）随最大探测时长的变化。不保真度通过限制光子探测窗口求得，丢失则通过按探测时长后选择事件估计。灰色虚线是五个原子各自的读出不保真度，阴影表示阵列平均值的 68% 置信区间。

<a id="S006"></a>

**Source:** PDF 1 · S006

**Original:** Each ground-state atom encodes one qubit in a hyperfine-state basis. To prepare atoms in the $|F=2, m_F =0\rangle \equiv \lvert \uparrow\rangle$ hyperfine state, we apply a 3 G magnetic field along an axis ($z$) that is perpendicular to the cavity axis ($x$) and illuminate the atoms with $\pi$-polarized light resonant with the $F=2 \rightarrow F^\prime =2$ transition and additional repump light resonant with the $F=1 \rightarrow F^\prime = 2$ transition, both on the $\mathrm{D}_2$ line. Coherent single-qubit gates are effected by exposing the array to microwave pulses that drive atoms to the $\left|F=1, m_F = 0 \right\rangle \equiv \lvert \downarrow\rangle$ state.

**中文:** 每个基态原子用超精细态编码一个量子位。为将原子制备到 $\lvert F=2,m_F=0\rangle\equiv\lvert\uparrow\rangle$，沿垂直于腔轴 $x$ 的 $z$ 方向施加 3 G 磁场，并在 $\mathrm D_2$ 线上同时照射与 $F=2\rightarrow F'=2$ 共振的 $\pi$ 偏振光和与 $F=1\rightarrow F'=2$ 共振的再泵浦光。对整个阵列施加微波脉冲，可驱动原子向 $\lvert F=1,m_F=0\rangle\equiv\lvert\downarrow\rangle$ 跃迁，从而实现相干单量子位门。

<a id="S007"></a>

**Source:** PDF 2 · S007

**Original:** We perform mid-circuit measurement by illuminating the atom array with two colors of light; see [Figs. 1](#F001)(a) and (b). A 780-nm-wavelength probe beam, slightly detuned (by $\Delta_\mathrm{pa}$) from the cycling transition and resonant with the cavity, is focused onto a single measurement qubit. A measured atom initially in the $F=2$ hyperfine manifold scatters photons brightly into the cavity while an atom initially in the $F=1$ hyperfine manifold is dark. By counting probe photons emitted from the cavity, we discriminate between the logical states of the measured qubit.

**中文:** 中途测量使用两种波长的光，见[图 1](#F001)(a) 和 (b)。波长为 780 nm 的探测光束聚焦到单个被测量子位上。它与腔共振，与循环跃迁之间有少量失谐 $\Delta_\mathrm{pa}$。初始处于 $F=2$ 超精细流形的被测原子会向腔内强烈散射光子，处于 $F=1$ 流形的原子则表现为暗态。对从腔中射出的探测光子计数，即可区分被测量子位的逻辑态。

<a id="S008"></a>

**Source:** PDF 2 · S008

**Original:** Simultaneously, shielding beams, at a wavelength of 1529 nm and detuned by $\Delta_\mathrm{D}$ from the $5\mathrm{P}_{3/2}\rightarrow4\mathrm{D}_{5/2}$ atomic transition, are focused onto each of the remaining data qubits. The ac Stark effect of these shielding beams shifts the energies of the $5 \mathrm{P}_{3/2}$ states, tuning the $\mathrm{D}_2$ optical transitions of shielded atoms away from those of measured atoms. One can quantify this shielding by an average frequency shift $\Delta_\mathrm{s}$ on the $\ket{5 \mathrm{P}_{3/2}, F^\prime = 3}$ states, which increases in magnitude with the shielding beam optical intensity and decreases with $|\Delta_\mathrm{D}|$; see the Supplemental Material [[38]](#R38). The offset optical response of the shielded atoms reduces their sensitivity to cavity photons and protects their coherence during mid-circuit measurement. The shielding light has little effect on the ground-state coherence of shielded atoms [[38]](#R38). Both sets of beams are steered through acousto-optic deflectors (AODs), allowing for site-selective readout of the array.

**中文:** 同时，将波长为 1529 nm 的屏蔽光分别聚焦到其余各数据位上。它相对于 $5\mathrm P_{3/2}\rightarrow4\mathrm D_{5/2}$ 原子跃迁失谐 $\Delta_\mathrm D$。屏蔽光通过交流斯塔克效应移动 $5\mathrm P_{3/2}$ 能级，使受屏蔽原子的 $\mathrm D_2$ 光学跃迁避开被测原子的跃迁。屏蔽强度可用 $\lvert5\mathrm P_{3/2},F'=3\rangle$ 态的平均频移 $\Delta_\mathrm s$ 衡量，其绝对值随屏蔽光强增大而增大，随 $|\Delta_\mathrm D|$ 增大而减小，详见补充材料 [[38]](#R38)。屏蔽原子的光学响应移频后，对腔内光子的敏感度降低，中途测量期间的相干性因而得以保护。屏蔽光对这类原子的基态相干性影响很小 [[38]](#R38)。两种光束均通过声光偏转器（AOD）定位，从而逐站点读出阵列。

<a id="S009"></a>

**Source:** PDF 2 · S009

**Original:** We report first on the detection infidelity for measurement qubits. Here, to reduce the impact of imperfect $m_F$ state optical pumping, we replace the state preparation in the $\lvert \downarrow\rangle$ state with optical depumping into the $F=1$ manifold using a depump beam that addresses the $F=2\rightarrow F'=2$ transition. Since our measurement is not $m_F$-state-discriminating, the bright state infidelity is unaffected. After state preparation, the array is sequentially measured using $40 \mu \mathrm{s}$ detection windows, with 20 $\mu \mathrm{s}$ switching intervals between atoms. Our circularly polarized probe beam pumps bright-state atoms into the stretched state. This $m_F$ state pumping reduces the probability of optical depumping of bright atoms into the $F=1$ manifold. As shown in [Fig. 1](#F001)(c), the histograms of cavity emission photocounts during each detection window discriminate strongly between bright and dark atomic hyperfine states. Setting a minimum threshold of two photons to detect a bright-state atom, we achieve per-atom detection infidelities as low as $0.9^{+0.4}_{-0.3}\% $ for the bright state, and $0.2^{+0.4}_{-0.2}\%$ for the dark state, averaged over the array. The bright state readout infidelity is limited by recoil-induced mechanical effects and early-time depumping, which stops the atom from fluorescing into the cavity before two photons are collected; see Supplemental Material [[38]](#R38).

**中文:** 我们首先报告被测量子位的读出不保真度。为减小 $m_F$ 态光抽运不完美的影响，暗态基准采用与 $F=2\rightarrow F'=2$ 跃迁共振的去泵浦光，把原子转移到 $F=1$ 流形。读出本身不分辨 $m_F$，这一改动不影响亮态读出不保真度。制备完成后，依次读出阵列，探测窗口为 40 µs，原子间的切换间隔为 20 µs。圆偏振探测光将亮态原子泵入伸展态，降低其被去泵浦到 $F=1$ 流形的概率。[图 1](#F001)(c) 给出的窗口内腔发射计数直方图显示，亮、暗超精细态区分明显。以至少两个光子为亮态判据，阵列平均的单原子读出不保真度最低为亮态 $0.9^{+0.4}_{-0.3}\%$、暗态 $0.2^{+0.4}_{-0.2}\%$。亮态误判受到反冲引起的机械效应和早期去泵浦限制，后者会使原子在收集到两个光子前停止向腔内发出荧光，见补充材料 [[38]](#R38)。

<a id="S010"></a>

**Source:** PDF 2 · S010

**Original:** While longer probe times ideally allow for larger photon counts and greater state discrimination ([Fig. 1](#F001)(d)), they also raise the probability of losing the measured atom from its tweezer owing to recoil forces and heating, and increase the disturbance of data qubits owing to residual interactions with cavity photons. To reduce these deleterious effects while maintaining low measurement infidelity, we adopt an adaptive gating method using a field programmable gate array (FPGA) that shuts off the probe light, through an acousto-optical modulator (AOM) switch, after two photons are detected [[34](#R34), [39](#R39)]. This gating decreases the atom loss rate from 95% to an average of 8%, and reduces the mean bright-state detection time to $9.5 \mu$s.

**中文:** 原则上，延长探测时间可获得更多计数，提高态判别能力（[图 1](#F001)(d)），但反冲力和加热也更容易使被测原子从光镊中丢失。腔光子的残余相互作用还会加大对数据位的扰动。为抑制这些影响并维持较低的测量不保真度，我们采用基于现场可编程门阵列（FPGA）的自适应门控：探测到第二个光子后，由声光调制器（AOM）关闭探测光 [[34](#R34), [39](#R39)]。门控将原子丢失率从 95% 降至平均 8%，亮态平均探测时间缩短到 9.5 µs。

<a id="A001"></a>

### 解读 · 原位读出省掉了哪一段时间

解读 · [图 1](#F001)，PDF 第 1–2 页。前代工作已用腔收集荧光 [[23]](#R23)、用局域光移屏蔽邻位 [[26](#R26), [34](#R34)]，也已提出按光子计数门控 [[34](#R34), [39](#R39)]。这里把三者接入同一条控制链。780 nm 光只驱动被测位，1529 nm 光移开旁观位的光学跃迁，FPGA 收到第二个光子就关泵，并把结果送给微波控制。原位屏蔽省去搬运，腔增强缩短收光，早停主要减少反冲和腔场曝光。暗态通常仍须等到读出窗口结束。[图 1](#F001)(d) 应同时看误判与丢失，两者随窗口延长的变化方向相反。

<a id="ramsey"></a>

## Ramsey 验证与相位前馈 / Ramsey test and phase feedforward

<a id="S011"></a>

**Source:** PDF 2 / PDF 3 · S011

**Original:** To qualify our detection as a mid-circuit measurement, we confirm that the quantum information in data qubits is conserved during the measurement. To do this, we embed mid-circuit measurements on four qubits within a simple quantum circuit, comprising single-qubit gates, that realizes a Ramsey pulse sequence on a fifth qubit ([Fig. 2](#F002)(a)). Specifically, all five atoms in the array are prepared in the $\lvert \uparrow\rangle$ state and then subjected to a global $\pi/2$ rotation in the logical basis. Four atoms (labeled $q_1$ through $q_4$) are measured sequentially using the local probe, optical shielding, and adaptive gating methods described above. A spin-echo $\pi$-pulse is applied and then, after a delay, a final $\pi/2$-pulse is applied with variable microwave phase before the state of the fifth qubit ($q_5$) is read out. The spin echo $\pi$-pulse is equally spaced between the two $\pi/2$-pulses to suppress sensitivity to shot-to-shot variations in the energy difference between the logical basis states induced by the tweezer trapping light.

**中文:** 要验证这确实是中途测量，需要确认测量期间数据量子位中的量子信息得到保留。为此，在一条由单量子位门组成的简单线路中，对四个量子位执行中途测量，同时在第五位上运行 Ramsey 脉冲序列（[图 2](#F002)(a)）。首先将五个原子都制备到 $\lvert\uparrow\rangle$，再在逻辑基中全局旋转 $\pi/2$。随后用前述局域探测、光学屏蔽和自适应门控依次测量 $q_1$ 至 $q_4$。施加一个自旋回波 $\pi$ 脉冲，延时后再施加相位可调的末尾 $\pi/2$ 微波脉冲，最后读出第五位 $q_5$。回波脉冲到前后两个 $\pi/2$ 脉冲的间隔相等，以降低对光镊俘获光引起的逻辑基态能级差逐次波动的敏感度。

<a id="F002"></a>

### 图 2 / Fig. 2

**Source:** PDF 3 · [C002](#C002)

**首次讨论:** [S011](#S011)

![Fig. 2](assets/fig-2.png)

<a id="C002"></a>

**Source:** PDF 3 · C002

**Original caption:** Mid-circuit measurement and phase shift feedforward correction. (a) Experimental sequence for the Ramsey measurement with echo. (b) Probability $P_{5}(\uparrow)$ of atom $q_5$ being measured in the $\lvert \uparrow\rangle$ state after mid-circuit measurements of $q_1$-$q_4$ with shielded detunings of $\Delta_\mathrm{s} = -2\pi\times 1130$ MHz (blue triangles) and $\Delta_\mathrm{s} = -2\pi \times 80$ MHz (red triangles). Reference data taken without mid-circuit measurement are shown as gray circles. Solid curves are sinusoidal fits. (c) Ramsey phase shift (top) and normalized contrast (bottom) vs. $\Delta_\mathrm{s}$ without (purple triangles) and with (green squares) feedforward correction. The gray shaded bar represents the uncertainty in the phase of the reference data. Solid curves show theoretical calculations that account for photon scattering and stochastic variations in the accumulated phase shift, without phase shift correction. The dashed curve shows the fundamental limit to contrast due to interaction with cavity photons [[38]](#R38). All data are taken at $\Delta_\mathrm{D} = -2\pi \times 12$ GHz, with the exception of the points at $\Delta_\mathrm{s} = - 2\pi \times 1130$ MHz, which use $\Delta_\mathrm{D} = -2\pi \times 6$ GHz for stronger shielding. Inset: Phase shift vs. total mid-circuit detection time with (green squares) and without (purple triangles) phase shift feedforward correction, at $\Delta_\mathrm{s} = -2\pi\times 270$ MHz. Data points are binned into 10 $\mu$s time intervals. Error bars denote one standard error of the mean. The measurements in this figure are made with a probe detuning $\Delta_\text{pa} = -2\pi \times 10$ MHz and a maximum detection time of 30 $\mu$s, with similar infidelity as in [Fig 1](#F001). We do not observe a systematic dependence of infidelity on the shielding strength. The largest variation (an increase of infidelity by $3\%$) occurs at $\Delta_\mathrm{s} = -2\pi\times 80$ MHz for the final measured atom, which may experience more depumping during the preceding measurements.

**中文图注:** 中途测量与相移前馈校正。(a) 带回波的 Ramsey 实验序列。(b) 中途测量 $q_1$ 至 $q_4$ 后，将 $q_5$ 测为 $\lvert\uparrow\rangle$ 的概率 $P_5(\uparrow)$。屏蔽移频为 $\Delta_\mathrm s=-2\pi\times1130$ MHz（蓝色三角）和 $-2\pi\times80$ MHz（红色三角）。灰色圆点是不做中途测量的参考数据，实线为正弦拟合。(c) Ramsey 相移（上）和归一化对比度（下）随 $\Delta_\mathrm s$ 的变化，紫色三角为未前馈校正，绿色方块为已校正。灰色阴影带表示参考相位的不确定度。实线是未做相位校正的理论计算，计入光子散射和累积相移的随机变化。虚线给出腔光子相互作用造成的对比度基本极限 [[38]](#R38)。除 $\Delta_\mathrm s=-2\pi\times1130$ MHz 的点使用 $\Delta_\mathrm D=-2\pi\times6$ GHz 以获得更强屏蔽外，其余均取 $\Delta_\mathrm D=-2\pi\times12$ GHz。插图给出 $\Delta_\mathrm s=-2\pi\times270$ MHz 时相移与中途探测总时长的关系，颜色与符号同上，数据按 10 µs 分箱。误差棒为一个均值标准误。此图取探测光失谐 $\Delta_\mathrm{pa}=-2\pi\times10$ MHz、最大探测时长 30 µs，读出不保真度与[图 1](#F001) 相近。未观察到不保真度对屏蔽强度的系统依赖。最大变化出现在 $\Delta_\mathrm s=-2\pi\times80$ MHz 时最后一个被测原子，不保真度增加 3%，可能因为它在先前的测量中更容易发生去泵浦。

<a id="S012"></a>

**Source:** PDF 3 · S012

**Original:** The resulting Ramsey contrast curves for the data qubit with and without the mid-circuit measurements are shown in [Fig. 2](#F002)(b). Without mid-circuit measurements on the first four qubits, we observe a baseline Ramsey contrast of 87(1)% (gray circles), limited by the fidelity of state preparation into the $\left|\uparrow\right\rangle$ state (89(2)%). With measurements on the four qubits and a shifted detuning of $\Delta_\mathrm{s}=-2\pi\times1130$ MHz, the same contrast is observed (blue triangles) with a Ramsey phase shift of $\Delta\phi= 0.03(5)$ rad relative to the baseline data. We define the normalized contrast $\mathcal{V}=1.00(3)$ as the ratio of the Ramsey contrast with mid-circuit measurement to the baseline contrast. The state-preserving fidelity [[40]](#R40) after mid-circuit measurements is [the displayed expression](#E000). Here $\rho$ ($\rho_\mathrm{ref}$) is the density matrix of the data qubit right after (right before) the mid-circuit detection, and $\rho_{\uparrow\downarrow}$ is the coherence of the data qubit after mid-circuit readout in the $\{\left |\uparrow\right\rangle,\left|\downarrow\right\rangle\}$ basis, measured by the Ramsey experiments.

**中文:** [图 2](#F002)(b) 给出了有、无中途测量时数据位的 Ramsey 条纹。前四位不接受中途测量时，基准对比度为 87(1)%（灰色圆点），受 $\lvert\uparrow\rangle$ 态制备保真度 89(2)% 限制。对四位执行中途测量，并设 $\Delta_\mathrm s=-2\pi\times1130$ MHz 时，得到相同的对比度（蓝色三角），相对于基准的 Ramsey 相移为 $\Delta\phi=0.03(5)$ rad。归一化对比度 $\mathcal V=1.00(3)$ 定义为中途测量与基准的对比度之比。中途测量后的保态保真度 [[40]](#R40) 见[下式](#E000)。$\rho$ 和 $\rho_\mathrm{ref}$ 分别是中途探测刚结束和刚开始前的数据位密度矩阵。$\rho_{\uparrow\downarrow}$ 是中途读出后在 $\{\lvert\uparrow\rangle,\lvert\downarrow\rangle\}$ 基中的相干项，由 Ramsey 实验测得。

<a id="E000"></a>

### 原文无编号公式

**Source:** PDF 3

$$
\mathcal{F} \equiv (\operatorname{Tr} \sqrt{\rho^{1 / 2} \rho_{\mathrm{ref}} \rho^{1 / 2}})^2=\frac{1}{2}+\mathrm{Re}(\rho_{\uparrow\downarrow})=\frac{1}{2}(1+\mathcal{V}\operatorname{cos}\Delta\phi) = 100(2)\%
$$

[核对原图](assets/e000.png)

<a id="A002"></a>

### 解读 · Ramsey 条纹如何给出保态保真度

补充推导 · [图 2](#F002) 与 [正文无编号保真度式](#E000)，PDF 第 2–3 页。把初始 $\pi/2$ 后的理想参照写成 $\lvert+\rangle$，把测量诱导的额外相移记作 $\Delta\phi$。若仅受相位及对比度变化影响，参照归一化相干项可写为 $\rho_{\uparrow\downarrow}=\mathcal V e^{-i\Delta\phi}/2$。用 $\langle+|\rho|+\rangle$ 展开，对角项之和给 $1/2$，交叉项给 $\operatorname{Re}\rho_{\uparrow\downarrow}$，即 $(1+\mathcal V\cos\Delta\phi)/2$。例如 $\mathcal V=1$ 而 $\Delta\phi=\pi/2$ 时，条纹幅度仍完整，保态保真度却为 $1/2$。因此[图 2](#F002)(b,c) 的幅度与相位都要读。这里的 $\mathcal V$ 已除以无中途读出时的基准，保真度针对参照态与该回波实验。若参考态一般为混态，则不能直接用此化简替代混态保真度，也不能据此给出整个量子通道的过程保真度。

<a id="S013"></a>

**Source:** PDF 3 · S013

**Original:** While near-unity state-preserving fidelity is obtained when applying shielding beams at the maximum shielding condition, weaker shielding (lower $|\Delta_\mathrm{s}|$) of data qubits during mid-circuit measurements leads to reduced coherence and increased Ramsey phase shifts from fluorescence photons circulating in the cavity [[41]](#R41). The observed Ramsey phase shift and normalized contrast after mid-circuit measurement are plotted in [Fig. 2](#F002)(c) vs. $\Delta_\mathrm{s}$. We understand the reduced normalized contrast as coming from two sources: Spontaneous scattering of photons circulating in the cavity collapses the data qubit, eliminating coherence. Additionally, the data qubit dephases owing to variations in the phase shift accumulated between basis states depending on the random outcomes of mid-circuit measurements, the variable duration of the adaptively gated probe pulse, position fluctuations of data qubits that change their coupling strength to the cavity field, and quantum-optical fluctuations. The observed phase shifts and contrast reductions agree well with theoretical calculations (solid curves) that include all these effects; see Supplemental Material [[38]](#R38).

**中文:** 在屏蔽最强时，保态保真度接近 1。屏蔽变弱（$|\Delta_\mathrm s|$ 减小）时，腔内循环的荧光光子会降低数据位相干性，并增大 Ramsey 相移 [[41]](#R41)。[图 2](#F002)(c) 绘出了中途测量后的 Ramsey 相移和归一化对比度随 $\Delta_\mathrm s$ 的变化。对比度下降可归于两种机制。其一，腔内光子发生自发散射，使数据位坍缩，相干性消失。其二，两基态间累积的相移在各次实验中有波动，造成退相位。这些波动来自随机的中途测量结果、自适应门控后不固定的探测脉冲时长、使数据位与腔场耦合强度变化的位置起伏，以及量子光学涨落。实验中的相移和对比度下降与包括上述效应的理论计算（实线）吻合，详见补充材料 [[38]](#R38)。

<a id="S014"></a>

**Source:** PDF 3 · S014

**Original:** Now we describe the integration of rapid mid-circuit measurement with feedforward control of an atom array. We present two examples of such integration.

**中文:** 下文展示在原子阵列中结合快速中途测量和前馈控制的两个实例。

<a id="S015"></a>

**Source:** PDF 3 · S015

**Original:** First, we utilize feedforward control to mitigate cross-talk errors in our mid-circuit measurement. Grouping the Ramsey curves generated by our measurement circuit by the total detection time, conditioned on whether the measured atom is observed to be in the $\lvert \uparrow\rangle$ state, we find that the average phase shift on the data qubit is proportional to the total time the cavity is filled with probe photons. To accentuate this effect, we operate purposely at weak shielding ($\Delta_\mathrm{s} = -2\pi\times 270$ MHz), and observe a mean Ramsey phase shift per detection time of $0.020(2) \text{rad}/\mu\text{s}$ (Fig.\, 2(c) inset). We therefore adopt feedforward control in our Ramsey experiment, using our FPGA device to track the total bright-cavity detection time over the four mid-circuit measurements and to shift the phase of the final $\pi/2$-pulse in our Ramsey circuit according to the calibration obtained above. After feedforward corrections, the Ramsey phase shift slope is reduced to $0.002(2) \text{rad}/\mu\text{s}$, and the state-preserving fidelity is increased from $\mathcal{F} = 96(2)\%$ to $\mathcal{F} = 99(2)\%$.

**中文:** 第一个实例用前馈减轻中途测量的串扰。根据被测原子是否判为 $\lvert\uparrow\rangle$，将线路产生的 Ramsey 数据按总探测时长分组后，发现数据位的平均相移与腔中存在探测光子的总时长成正比。为使效应更明显，刻意选用较弱屏蔽 $\Delta_\mathrm s=-2\pi\times270$ MHz，得到每单位探测时长的平均 Ramsey 相移为 $0.020(2)\,\mathrm{rad}/\mu\mathrm{s}$（[图 2](#F002)(c) 插图）。因此在 Ramsey 实验中，FPGA 累计四次中途测量中腔内有亮态散射的探测时长，再根据上述标定调整末尾 $\pi/2$ 脉冲的相位。前馈校正后，相移斜率降至 $0.002(2)\,\mathrm{rad}/\mu\mathrm{s}$，保态保真度从 $\mathcal F=96(2)\%$ 提升到 $\mathcal F=99(2)\%$。

<a id="A003"></a>

### 解读 · 为什么前馈能校正平均相位

解读 · [图 2(c)](#F002)、[式 (S1a)](#E-S1a) 与 [式 (S1b)](#E-S1b)，PDF 第 3、9–10 页。设 $T_\mathrm{bright}$ 为四个亮态读出窗口的累计实际探测时长。若每次亮窗给数据位的平均相移近似 $\alpha t$，则按同一 Ramsey 相位约定抵消 $\alpha T_\mathrm{bright}$，就能平坦化按时长分箱的条纹相位。弱屏蔽测试将斜率从 $0.020(2)$ 降至 $0.002(2)\,\mathrm{rad}/\mu\mathrm s$。这一操作去除可预测的相位分量，散射和剩余随机相位仍会降低对比度。[图 2](#F002)(c) 的点为硬件实测，实线来自蒙特卡洛与解析退相位模型，虚线表示作者模型中的腔光子限制。最强屏蔽下 $\mathcal V=1.00(3)$ 表示与基准相容，应连同不确定度阅读。

<a id="adaptive"></a>

## 自适应判别与条件态制备 / Adaptive discrimination and conditional preparation

<a id="S016"></a>

**Source:** PDF 3 / PDF 4 · S016

**Original:** Second, we use mid-circuit measurement and feedforward control for the following quantum information task: An ensemble of $N$ qubits is prepared randomly in one of several non-orthogonal product states selected from a set $\left\{\lvert j\rangle^{\otimes N}\right\}$. Qubits are detected sequentially from this ensemble with two different objectives: discriminating which product state was prepared, and coherently preparing an unmeasured qubit from the ensemble in a fiducial state (specifically $\lvert \uparrow\rangle$). While neither objective can be realized with perfect success, the minimum-error protocol for both state discrimination and conditional coherent state preparation with local measurements requires sequential mid-circuit measurement and feedforward control [[12](#R12), [42](#R42)].

**中文:** 第二个实例用中途测量和前馈完成如下任务。将 $N$ 个量子位随机制备到集合 $\{\lvert j\rangle^{\otimes N}\}$ 中的某个非正交乘积态，再逐位测量。目标有两个：判断制备的是哪个乘积态，以及通过相干操作将尚未测量的量子位制备到基准态，这里取 $\lvert\uparrow\rangle$。两个目标的成功率都无法达到 100%。在局域测量的限制下，状态判别和条件相干态制备的最小误差协议都需要顺序中途测量和前馈控制 [[12](#R12), [42](#R42)]。

<a id="S017"></a>

**Source:** PDF 4 · S017

**Original:** In the experiment, we identically prepare three atoms (qubits $q_1$-$q_3$) in a state chosen from the set $\{ \left | 1\right\rangle = \left|\uparrow\right\rangle$, $\left|2\right\rangle = \cos(\frac{\pi}{3})\left|\uparrow\right\rangle+\sin(\frac{\pi}{3})\left|\downarrow\right\rangle$, $\left|3\right\rangle = \cos(\frac{\pi}{3})\left|\uparrow\right\rangle-\sin(\frac{\pi}{3})\left|\downarrow\right\rangle \}$, each with equal probability ([Fig. 3](#F003)(a)) [[12](#R12), [43](#R43)]. Next, we sequentially measure the qubits using the circuit shown in [Fig. 3](#F003)(b). Each measurement is made by applying a global microwave rotation followed by a local mid-circuit measurement, such that qubit $q_i$ is measured along an axis defined by the polar angle $\theta_i$, with measurement outcome $m_i$. The measurement outcomes $m_1$ and $m_2$ are used to determine the state discrimination success probability by comparing the true prepared state to the inferred state [[38]](#R38). The final measurement outcome $m_3$ is used to determine the state preparation success probability, $P_{3}(\uparrow)$. A 5 $\mu$s wait time after each 40 $\mu$s detection window is used to process measurement information and program the ensuing microwave pulse duration; together, these define a measurement-and-feedforward cycle time of 45 $\mu$s. The time required to implement the entire sequence of [Fig. 3](#F003)(b) is $\sim 300 \mathrm{\mu s}$, limited by the long duration of microwave pulses driven at low Rabi frequency.

**中文:** 实验将三个原子 $q_1$ 至 $q_3$ 制备到同一个态，从 $\lvert1\rangle=\lvert\uparrow\rangle$、$\lvert2\rangle=\cos(\pi/3)\lvert\uparrow\rangle+\sin(\pi/3)\lvert\downarrow\rangle$ 和 $\lvert3\rangle=\cos(\pi/3)\lvert\uparrow\rangle-\sin(\pi/3)\lvert\downarrow\rangle$ 中等概率选取（[图 3](#F003)(a)）[[12](#R12), [43](#R43)]。然后按[图 3](#F003)(b) 的线路依次测量。每次先施加全局微波旋转，再执行局域中途测量，相当于沿极角为 $\theta_i$ 的轴测量 $q_i$，得到 $m_i$。前两次结果 $m_1,m_2$ 用于推断初态，并与实际制备态比较以计算判别成功率 [[38]](#R38)。最后的结果 $m_3$ 用于估计态制备成功率 $P_3(\uparrow)$。每个 40 µs 探测窗口后等待 5 µs，用于处理测量信息并设定接下来的微波脉冲时长，两者合计构成 45 µs 的测量与前馈周期。[图 3](#F003)(b) 的整条序列约耗时 300 µs，主要受低拉比频率下较长的微波脉冲所限。

<a id="F003"></a>

### 图 3 / Fig. 3

**Source:** PDF 4 · [C003](#C003)

**首次讨论:** [S017](#S017)

![Fig. 3](assets/fig-3.png)

<a id="C003"></a>

**Source:** PDF 4 · C003

**Original caption:** Quantum-state discrimination and coherent state preparation using mid-circuit measurement and feedforward control. (a) Three atoms in an array are prepared identically in one of three possible single-particle states, shown on the Bloch sphere (blue arrows). A measurement and feedforward protocol is used to identify the initial state based on measurements on $q_1$ and $q_2$ and to prepare $q_3$ coherently in the $\lvert \uparrow\rangle$ state, as confirmed by a final measurement on $q_3$. The measurements are along axes defined by polar angles $\theta_i$ (red arrow) for atoms $q_i$. (b) Circuit diagram of the experimental protocol. Global microwave rotations by angles $\Delta \theta_{ij} = \theta_i-\theta_j$ are applied prior to measurements in the $z$ basis; see [Tab. I](#T001). (c) Experimental (blue) and ideal theoretical (pink) quantum-state discrimination success probability under two fixed-measurement schemes and the optimal adaptive-measurement scheme. Dashed lines show experimental (blue) and theoretical (pink) baselines where all measurements are made in the $z$ basis. (d) Measured and calculated coherent state preparation success probabilities, determined from measurement outcomes on $q_3$.

**中文图注:** 利用中途测量与前馈进行量子态判别和相干态制备。(a) 阵列中三个原子都制备到三个候选单粒子态之一，蓝色箭头标出相应 Bloch 向量。根据 $q_1$ 与 $q_2$ 的测量结果推断初态，并通过前馈将 $q_3$ 相干地制备到 $\lvert\uparrow\rangle$，再用末次测量检验。原子 $q_i$ 沿极角 $\theta_i$ 所定的轴测量，见红色箭头。(b) 实验线路。在 $z$ 基读出前施加角度为 $\Delta\theta_{ij}=\theta_i-\theta_j$ 的全局微波旋转，见[表 I](#T001)。(c) 两种固定轴测量及最优自适应测量的量子态判别成功率，蓝色为实测，粉色为理想理论值。虚线是全程用 $z$ 基测量的基线，蓝色为实测，粉色为理论。(d) 根据 $q_3$ 的测量结果得到的相干态制备成功率，含实测值和计算值。

<a id="T001"></a>

### 表 I / Table I

**Source:** PDF 4 · [C004](#C004)

**首次讨论:** [S017](#S017)

![Table I](assets/table-i.png)

<a id="C004"></a>

**Source:** PDF 4 · C004

**Original caption:** Schemes for quantum state discrimination and coherent state preparation of qubit $q_3$ conditioned on mid-circuit measurement outcomes $m_1$ and $m_2$ for qubits $q_1$ and $q_2$, respectively. Here, $m_i=1$ ($0$) corresponds to a bright (dark) measurement outcome. Spin projections of $q_i$ along an axis with polar angle $\theta_i$ (in the $x$-$z$ pseudo-spin plane) are measured. The XX scheme is optimal for the case $\theta_1=\theta_2$, while the ZX scheme is optimal for the case where $\theta_2$ cannot be chosen adaptively.

**中文图注:** 给定 $q_1$ 和 $q_2$ 的中途测量结果 $m_1,m_2$ 时，用于量子态判别及相干制备 $q_3$ 的方案。$m_i=1$ 和 $0$ 分别对应亮、暗结果。沿赝自旋 $x$–$z$ 平面中极角为 $\theta_i$ 的轴测量 $q_i$ 的自旋投影。$\theta_1=\theta_2$ 时 XX 方案最优，$\theta_2$ 无法自适应选择时 ZX 方案最优。

<a id="S018"></a>

**Source:** PDF 4 · S018

**Original:** Results for the state discrimination and state preparation success probabilities are shown in [Fig. 3](#F003)(c) for several detection schemes. Specifically, we demonstrate two suboptimal fixed-axis measurement schemes (the “XX” and “ZX” schemes) that do not make use of feedforward to select the measurement angle $\theta_2$, and compare them to the optimal adaptive-measurement scheme, where conditional feedforward is used to determine $\theta_2$ based on measurement outcome $m_1$. For all three schemes, conditional feedforward is used to select the final measurement axis, $\theta_3$, which is chosen to maximize the probability of measuring the qubit in the bright state. In the lab frame, this maximizes coherent state preparation of qubit $q_3$ in the $\lvert \uparrow\rangle$ state given the measurement outcomes $m_1$ and $m_2$. The schemes are summarized in [Table I](#T001) and described further in the Supplemental Material [[38]](#R38).

**中文:** [图 3](#F003)(c) 展示了不同探测方案的态判别和态制备成功率。我们实现两种次优的固定轴方案（XX 和 ZX），它们的第二个测量角 $\theta_2$ 不经过前馈选取。与之比较的最优自适应方案根据 $m_1$ 决定 $\theta_2$。三种方案均使用条件前馈选取末次测量轴 $\theta_3$，使第三位被测为亮态的概率最大。在实验室坐标系中，这对应于给定 $m_1,m_2$ 时，最大化 $q_3$ 被相干制备到 $\lvert\uparrow\rangle$ 的概率。三种方案见[表 I](#T001)，更多细节见补充材料 [[38]](#R38)。

<a id="S019"></a>

**Source:** PDF 4 / PDF 5 · S019

**Original:** The adaptive-measurement scheme, empowered by mid-circuit measurement and feedforward control, outperforms the fixed-measurement schemes in both objectives. Quantum-state discrimination succeeds with a probability of $81(2)\%$ with adaptive measurement, compared with probabilities of $69(1)\%$ and $73(2)\%$ in the fixed-measurement XX and ZX schemes, respectively. Conditional coherent state preparation produces a $\lvert \uparrow\rangle$ measurement result on $q_3$ with probability $85(2)\%$ with adaptive measurement, compared with probabilities of $72(2)\%$ and $78(2)\%$ in the fixed-measurement XX and ZX schemes, respectively. All three of these schemes outperform a baseline approach in which no state rotations are performed, so that all measurements are made in the initial $z$ basis, for which we measure probabilities of $52(1)\%$ and $61(2)\%$ for the state-discrimination and state-preparation success, respectively. The underperformance of all three feedforward schemes relative to ideal implementation is largely due to imperfect initial state preparation in the $\lvert \uparrow\rangle$ state ($89(2)\%$ fidelity) and residual microwave-pulse errors.

**中文:** 结合中途测量及前馈的自适应方案在两项任务上均优于固定轴方案。自适应态判别成功率为 81(2)%，XX 和 ZX 分别为 69(1)% 和 73(2)%。条件相干制备后，$q_3$ 被读为 $\lvert\uparrow\rangle$ 的概率在自适应方案中为 85(2)%，XX 和 ZX 分别为 72(2)% 和 78(2)%。三种方案也都优于不做态旋转、始终在初始 $z$ 基测量的基线。正文列出的基线实测值为态判别 52(1)%、态制备 61(2)%。三种前馈方案低于理想计算，主要由于初始 $\lvert\uparrow\rangle$ 态制备不完美（保真度 89(2)%）和微波脉冲的残余误差。

<a id="A004"></a>

### 解读 · 三态线路比较的口径

解读 · [图 3](#F003)、[表 I](#T001)，PDF 第 4–5 页。三原子实验用前两位做判别，第三位用于测量条件制备成功率。XX、ZX 和自适应方案都按两次结果选择末端旋转，真正的控制区别是第二测量轴是否随 $m_1$ 改变。同装置实测中，自适应相对较强的固定轴 ZX，两项成功率分别提升 8 和 7 个百分点。粉色柱是理想计算，蓝色柱才是硬件数据。45 µs 为 40 µs 窗口加 5 µs 处理和编程，整条线路约 300 µs。引言引用的自由空间约 1 ms 或更久是跨工作的量级对照，原文未给统一系统规模、同一目标误差和计时边界。[图 3](#F003) 虚线与正文固定 $z$ 基线的实测数值疑似对调，详见文末的阅读提示。

<a id="discussion"></a>

## 讨论 / Discussion

<a id="S020"></a>

**Source:** PDF 5 · S020

**Original:** We have demonstrated fast sequential mid-circuit readout and feedforward control of a neutral-atom qubit array coupled to an optical cavity. We achieve high-fidelity single-qubit measurements with fixed-duration measurement windows of 30 to 40 $\mu$s, while the optical probe duration within each window is reduced to even shorter times by adaptive gating. Programming times of 5 $\mu$s are used to initiate conditional microwave pulses and of 20 $\mu$s to switch to a new qubit for mid-circuit measurement. Altogether, we establish the capacity to implement measurement-and-feedforward control, in a variety of potential applications, with cycle times well below 100 $\mu$s. Various technical modifications of our setup would further reduce the cycle time, such as increasing the fluorescence detection rate using higher-cooperativity cavities, increased photodetection quantum efficiency, and higher-intensity counter-propagating probe beams; reducing the measurement times upon adaptive gating; and implementing much faster gates using all-optical means [[44]](#R44) (rather than the current, much slower, microwave pulses).

**中文:** 我们在与光腔耦合的中性原子量子位阵列中实现了快速顺序中途读出与前馈控制。单量子位的高保真测量使用 30–40 µs 的固定窗口，自适应门控使窗口内的实际光学探测更短。启动条件微波脉冲需要 5 µs 的编程时间，切换到下一被测位需要 20 µs。总体而言，装置可在多类潜在应用中实现远低于 100 µs 的测量与前馈周期。进一步缩短周期的途径包括提高腔的协同性和光子探测量子效率，使用强度更大的对向传播探测光以提高荧光探测速率，在发生自适应关断后提前结束测量，以及用更快的全光门 [[44]](#R44) 代替当前较慢的微波脉冲。

<a id="S021"></a>

**Source:** PDF 5 · S021

**Original:** Rapid mid-circuit measurements and feedforward control enable several future advances in quantum information science. In the area of many-body quantum physics, measuring and acting on a system mid-evolution shows an advantage in preparing long-range entangled states beyond constraints from local gates [[8](#R8), [15](#R15)], in steering systems through measurement-induced phase transitions [[18](#R18), [19](#R19)], and in facilitating efficient simulation of complex Hamiltonians [[45](#R45), [46](#R46)]. The cavity interface for atom arrays is naturally suited to quantum networking and gate teleportation [[47](#R47), [48](#R48)] and quantum key distribution [[49]](#R49). Augmenting the strongly coupled cavity-tweezer platform with coherent Rydberg quantum gates [[50]](#R50) would lead to Rydberg quantum processors that are rapidly monitored and stabilized through cavity-based measurement.

**中文:** 快速中途测量与前馈可为量子信息科学的若干进展创造条件。在多体量子物理中，演化途中测量并采取操作，有助于突破局域门的限制来制备长程纠缠态 [[8](#R8), [15](#R15)]，使系统跨越测量诱导相变 [[18](#R18), [19](#R19)]，以及高效模拟复杂哈密顿量 [[45](#R45), [46](#R46)]。原子阵列的腔接口也适合量子网络与门传态 [[47](#R47), [48](#R48)]，以及量子密钥分发 [[49]](#R49)。若能在强耦合腔–光镊平台加入相干里德伯量子门 [[50]](#R50)，将有望实现可通过腔读出快速监测和稳定的里德伯量子处理器。

<a id="ack"></a>

## 致谢 / Acknowledgments

<a id="S022"></a>

**Source:** PDF 5 · S022

**Original:** We acknowledge support from the AFOSR (Grant No. FA9550-1910328), from ARO through the DURIP program (Grant No. W911NF2310244), from DARPA (Grant No. W911NF2010090), from the NSF through the Challenge Institute of Quantum Computing (Grant No. OMA-2016245) and the MRI program (Grant No. OMA-2216201), and from the U.S. Department of Energy (Grant No. 7562496). J.H. acknowledges support from the Department of Defense through the National Defense Science and Engineering Graduate (NDSEG) Fellowship Program. N.B.V. acknowledges support from the Miller Institute for Basic Research in Science.

**中文:** 本研究获得 AFOSR（FA9550-1910328）、ARO 的 DURIP 项目（W911NF2310244）、DARPA（W911NF2010090）、NSF 的 Challenge Institute for Quantum Computing（OMA-2016245）和 MRI 项目（OMA-2216201），以及美国能源部（7562496）的资助。J. H. 获得美国国防部 NDSEG 研究生奖学金资助。N. B. V. 获得米勒基础科学研究所支持。

<a id="M002"></a>

**Source:** PDF 5 · M002

**Original:** * Corresponding author: dmsk@berkeley.edu

**中文:** * 通讯作者：dmsk@berkeley.edu

<a id="refs"></a>

## 正文参考文献 / References

<a id="R1"></a>

### [1]

**Source:** PDF 5 · R1

**Original:** P. Shor, Fault-tolerant quantum computation, in Proc. 37th Conf. Found. Comput. Sci. (IEEE Comput. Soc. Press, 1996) pp. 56–65.

**中文:** 题名译文 · 《容错量子计算》

<a id="R2"></a>

### [2]

**Source:** PDF 5 · R2

**Original:** E. Dennis, A. Kitaev, A. Landahl, and J. Preskill, Topological quantum memory, J. Math. Phys. 43, 4452 (2002).

**中文:** 题名译文 · 《拓扑量子存储器》

<a id="R3"></a>

### [3]

**Source:** PDF 5 · R3

**Original:** A. Steane, Multiple-particle interference and quantum error correction, Proc. R. Soc. London. Ser. A Math. Phys. Eng. Sci. 452, 2551 (1996).

**中文:** 题名译文 · 《用于量子纠错的多粒子干涉》

<a id="R4"></a>

### [4]

**Source:** PDF 5 · R4

**Original:** D. Bluvstein, A. A. Geim, S. H. Li, S. J. Evered, J. P. Bonilla Ataides, G. Baranes, A. Gu, T. Manovitz, M. Xu, M. Kalinowski, S. Majidy, C. Kokail, N. Maskara, E. C. Trapp, L. M. Stewart, S. Hollerith, H. Zhou, M. J. Gullans, S. F. Yelin, M. Greiner, V. Vuletić, M. Cain, and M. D. Lukin, A faulttolerant neutral-atom architecture for universal quantum computation, Nature 649, 39 (2025).

**中文:** 题名译文 · 《用于通用量子计算的容错中性原子架构》

<a id="R5"></a>

### [5]

**Source:** PDF 5 · R5

**Original:** A. Katabarwa, K. Gratsea, A. Caesura, and P. D. Johnson, Early fault-tolerant quantum computing, PRX Quantum 5, 020101 (2024).

**中文:** 题名译文 · 《早期容错量子计算》

<a id="R6"></a>

### [6]

**Source:** PDF 5 · R6

**Original:** S. Krinner et al., Realizing repeated quantum error correction in a distance-three surface code, Nature 605, 669 (2022).

**中文:** 题名译文 · 《在分布式系统中实现重复量子纠错》

<a id="R7"></a>

### [7]

**Source:** PDF 5 · R7

**Original:** R. Raussendorf and H. J. Briegel, A one-way quantum computer, Phys. Rev. Lett. 86, 5188 (2001).

**中文:** 题名译文 · 《单向量子计算机》

<a id="R8"></a>

### [8]

**Source:** PDF 5 · R8

**Original:** M. Foss-Feig, A. Tikku, T.-C. Lu, K. Mayer, M. Iqbal, T. M. Gatterman, J. A. Gerber, K. Gilmore, D. Gresh, A. Hankin, N. Hewitt, C. V. Horst, M. Matheny, T. Mengle, B. Neyenhuis, H. Dreyer, D. Hayes, T. H. Hsieh, and I. H. Kim, Experimental demonstration of the advantage of adaptive quantum circuits (2023), arXiv:2302.03029 [quant-ph].

**中文:** 题名译文 · 《实验展示自适应量子线路的优势》

<a id="R9"></a>

### [9]

**Source:** PDF 5 · R9

**Original:** R. B. Griffiths and C.-S. Niu, Semiclassical Fourier transform for quantum computation, Phys. Rev. Lett. 76, 3228 (1996).

**中文:** 题名译文 · 《量子傅里叶变换的半经典形式》

<a id="R10"></a>

### [10]

**Source:** PDF 5 · R10

**Original:** E. Bäumer, V. Tripathi, A. Seif, D. Lidar, and D. S. Wang, Quantum Fourier transform using dynamic circuits, Phys. Rev. Lett. 133, 150602 (2024).

**中文:** 题名译文 · 《使用动态线路实现量子傅里叶变换》

<a id="R11"></a>

### [11]

**Source:** PDF 5 · R11

**Original:** A. Lemelin, C. Pere, O. Landon-Cardinal, and C. Coti, Mid-circuit measurement as an algorithmic primitive (2025), arXiv:2506.00118 [quant-ph].

**中文:** 题名译文 · 《中途测量作为算法原语》

<a id="R12"></a>

### [12]

**Source:** PDF 5 · R12

**Original:** A. Peres and W. K. Wootters, Optimal detection of quantum information, Phys. Rev. Lett. 66, 1119 (1991).

**中文:** 题名译文 · 《量子信息的最优探测》

<a id="R13"></a>

### [13]

**Source:** PDF 5 · R13

**Original:** L. O. Conlon, T. Vogl, C. D. Marciniak, I. Pogorelov, S. K. Yung, F. Eilenberger, D. W. Berry, F. S. Santana, R. Blatt, T. Monz, et al., Approaching optimal entangling collective measurements on quantum computing platforms, Nature Physics 19, 351 (2023).

**中文:** 题名译文 · 《逼近量子计算平台上的最优纠缠集体测量》

<a id="R14"></a>

### [14]

**Source:** PDF 5 · R14

**Original:** K. Zhou, C. Yi, W.-Z. Yan, Z. Hou, H. Zhu, G.-Y. Xiang, C.-F. Li, and G.-C. Guo, Experimental realization of genuine three-copy collective measurements for optimal information extraction, Phys. Rev. Lett. 134, 210201 (2025).

**中文:** 题名译文 · 《面向最优信息提取的真正三副本集体测量的实验实现》

<a id="R15"></a>

### [15]

**Source:** PDF 5 · R15

**Original:** T.-C. Lu, L. A. Lessa, I. H. Kim, and T. H. Hsieh, Measurement as a shortcut to long-range entangled quantum matter, PRX Quantum 3, 040337 (2022).

**中文:** 题名译文 · 《通过测量缩短长程纠缠量子物质的制备过程》

<a id="R16"></a>

### [16]

**Source:** PDF 5 · R16

**Original:** K. C. Smith, A. Khan, B. K. Clark, S. Girvin, and T.-C. Wei, Constant-depth preparation of matrix product states with adaptive quantum circuits, PRX Quantum 5, 030344 (2024).

**中文:** 题名译文 · 《使用自适应线路实现矩阵乘积态的常深度制备》

<a id="R17"></a>

### [17]

**Source:** PDF 5 · R17

**Original:** J. Feldmeier, Y.-J. Liu, M. D. Lukin, and S. Choi, Digital dissipative state preparation for frustration-free gapless quantum systems (2026), arXiv:2603.10119 [quant-ph].

**中文:** 题名译文 · 《无挫折无能隙哈密顿量基态的数字耗散制备》

<a id="R18"></a>

### [18]

**Source:** PDF 5 · R18

**Original:** Y. Li, X. Chen, and M. P. A. Fisher, Quantum Zeno effect and the many-body entanglement transition, Phys. Rev. B 98, 205136 (2018).

**中文:** 题名译文 · 《量子 Zeno 效应与量子轨迹中的多体纠缠转变》

<a id="R19"></a>

### [19]

**Source:** PDF 5 · R19

**Original:** B. Skinner, J. Ruhman, and A. Nahum, Measurement-induced phase transitions in the dynamics of entanglement, Phys. Rev. X 9, 031009 (2019).

**中文:** 题名译文 · 《随机量子线路中的测量诱导相变》

<a id="R20"></a>

### [20]

**Source:** PDF 5 / PDF 6 · R20

**Original:** A. Chan, R. M. Nandkishore, M. Pretko, and G. Smith, Unitary-projective entanglement dynamics, Phys. Rev. B 99, 224307 (2019).

**中文:** 题名译文 · 《量子线路中的幺正–投影纠缠动力学》

<a id="R21"></a>

### [21]

**Source:** PDF 6 · R21

**Original:** A. M. Kaufman and K.-K. Ni, Quantum science with optical tweezer arrays of ultracold atoms and molecules, Nature Physics 17, 1324 (2021).

**中文:** 题名译文 · 《超冷原子和分子光镊阵列中的量子科学》

<a id="R22"></a>

### [22]

**Source:** PDF 6 · R22

**Original:** T. Đorđević, P. Samutpraphoot, P. L. Ocola, H. Bernien, B. Grinkemeyer, I. Dimitrova, V. Vuletić, and M. D. Lukin, Entanglement transport and a nanophotonic interface for atoms in optical tweezers, Science 373, 1511 (2021).

**中文:** 题名译文 · 《光镊中原子的纠缠传输和纳米光子接口》

<a id="R23"></a>

### [23]

**Source:** PDF 6 · R23

**Original:** E. Deist, Y.-H. Lu, J. Ho, M. K. Pasha, J. Zeiher, Z. Yan, and D. M. Stamper-Kurn, Mid-circuit cavity measurement in a neutral atom array, Phys. Rev. Lett. 129, 203602 (2022).

**中文:** 题名译文 · 《中性原子阵列中的光腔中途测量》

<a id="R24"></a>

### [24]

**Source:** PDF 6 · R24

**Original:** T. M. Graham, L. Phuttitarn, R. Chinnarasu, Y. Song, C. Poole, K. Jooya, J. Scott, A. Scott, P. Eichler, and M. Saffman, Midcircuit measurements on a single-species neutral alkali atom quantum processor, Phys. Rev. X 13, 041051 (2023).

**中文:** 题名译文 · 《单物种中性碱金属原子量子处理器的中途测量》

<a id="R25"></a>

### [25]

**Source:** PDF 6 · R25

**Original:** K. Singh, C. E. Bradley, S. Anand, V. Ramesh, R. White, and H. Bernien, Mid-circuit correction of correlated phase errors using an array of spectator qubits, Science 380, 1265 (2023).

**中文:** 题名译文 · 《使用旁观量子位阵列进行相关相位误差的中途校正》

<a id="R26"></a>

### [26]

**Source:** PDF 6 · R26

**Original:** M. A. Norcia, W. B. Cairncross, K. Barnes, P. Battaglino, A. Brown, M. O. Brown, K. Cassella, C.-A. Chen, R. Coxe, D. Crow, J. Epstein, C. Griger, A. M. W. Jones, H. Kim, J. M. Kindem, J. King, S. S. Kondov, K. Kotru, J. Lauigan, M. Li, M. Lu, E. Megidish, J. Marjanovic, M. McDonald, T. Mittiga, J. A. Muniz, S. Narayanaswami, C. Nishiguchi, R. Notermans, T. Paule, K. A. Pawlak, L. S. Peng, A. Ryou, A. Smull, D. Stack, M. Stone, A. Sucich, M. Urbanek, R. J. M. Van De Veerdonk, Z. Vendeiro, T. Wilkason, T.-Y. Wu, X. Xie, X. Zhang, and B. J. Bloom, Midcircuit Qubit Measurement and Rearrangement in a Yb 171 Atomic Array, Phys. Rev. X 13, 041034 (2023).

**中文:** 题名译文 · 《镱-171 原子阵列中量子位的中途测量与重排》

<a id="R27"></a>

### [27]

**Source:** PDF 6 · R27

**Original:** S. Ma, G. Liu, P. Peng, B. Zhang, S. Jandura, J. Claes, A. P. Burgers, G. Pupillo, S. Puri, and J. D. Thompson, High-fidelity gates and mid-circuit erasure conversion in an atomic qubit, Nature 622, 279 (2023).

**中文:** 题名译文 · 《原子量子位中的高保真门和中途擦除转换》

<a id="R28"></a>

### [28]

**Source:** PDF 6 · R28

**Original:** J. W. Lis, A. Senoo, W. F. McGrew, F. Rönchen, A. Jenkins, and A. M. Kaufman, Midcircuit operations using the omg architecture in neutral atom arrays, Phys. Rev. X 13, 041035 (2023).

**中文:** 题名译文 · 《在中性原子阵列中使用 omg 架构执行中途操作》

<a id="R29"></a>

### [29]

**Source:** PDF 6 · R29

**Original:** D. Bluvstein et al., Logical quantum processor based on reconfigurable atom arrays, Nature 626, 58 (2024).

**中文:** 题名译文 · 《基于可重构原子阵列的逻辑量子处理器》

<a id="R30"></a>

### [30]

**Source:** PDF 6 · R30

**Original:** Y. Wang, R. Cimmino, K. Wang, S. Lopez, J. Li, J. M. Koh, J. N. Hallén, A. Matthies, N. Y. Yao, and K.-K. Ni, Multi-qubit stabilizer readout on a dual-species Rydberg array (2026), arXiv:2605.10924 [quant-ph].

**中文:** 题名译文 · 《双物种里德伯阵列上的多量子位稳定子读出》

<a id="R31"></a>

### [31]

**Source:** PDF 6 · R31

**Original:** O. Lib, H. Timme, M. Ammenwerth, F. Gyger, R. Tao, S. Sun, I. Bloch, and J. Zeiher, Velocity-enabled quantum computing with neutral atoms (2026), arXiv:2603.15561 [quant-ph].

**中文:** 题名译文 · 《借助原子运动实现的中性原子量子计算》

<a id="R32"></a>

### [32]

**Source:** PDF 6 · R32

**Original:** W. Huie, L. Li, N. Chen, X. Hu, Z. Jia, W. K. C. Sun, and J. P. Covey, Repetitive readout and real-time control of nuclear spin qubits in 171Yb atoms, PRX Quantum 4, 030337 (2023).

**中文:** 题名译文 · 《镱-171 原子核自旋量子位的重复读出和实时控制》

<a id="R33"></a>

### [33]

**Source:** PDF 6 · R33

**Original:** S. J. Evered, M. Kalinowski, A. A. Geim, T. Manovitz, D. Bluvstein, S. H. Li, N. Maskara, H. Zhou, S. Ebadi, M. Xu, J. Campo, M. Cain, S. Ostermann, S. F. Yelin, S. Sachdev, M. Greiner, V. Vuletić, and M. D. Lukin, Probing the Kitaev honeycomb model on a neutral-atom quantum computer, Nature 645, 341 (2025).

**中文:** 题名译文 · 《在中性原子量子计算机上探测 Kitaev 蜂窝模型》

<a id="R34"></a>

### [34]

**Source:** PDF 6 · R34

**Original:** B. Hu, J. Sinclair, E. Bytyqi, M. Chong, A. Rudelis, J. Ramette, Z. Vendeiro, and V. Vuletić, Site-selective cavity readout and classical error correction of a 5-bit atomic register, Phys. Rev. Lett. 134, 120801 (2025).

**中文:** 题名译文 · 《五比特原子寄存器的选址腔读出与经典纠错》

<a id="R35"></a>

### [35]

**Source:** PDF 6 · R35

**Original:** J. Bochmann, M. Mücke, C. Guhl, S. Ritter, G. Rempe, and D. L. Moehring, Lossless state detection of single neutral atoms, Phys. Rev. Lett. 104, 2 (2010).

**中文:** 题名译文 · 《单个中性原子的无损态探测》

<a id="R36"></a>

### [36]

**Source:** PDF 6 · R36

**Original:** J. Wang, D.-Y. Huang, X.-L. Zhou, Z.-M. Shen, S.-J. He, Q.-Y. Huang, Y.-J. Liu, C.-F. Li, and G.-C. Guo, Ultra-fast high-fidelity state readout of single neutral atom (2024), arXiv:2412.12584 [quant-ph].

**中文:** 题名译文 · 《单个中性原子的超快高保真态读出》

<a id="R37"></a>

### [37]

**Source:** PDF 6 · R37

**Original:** E. Deist, J. A. Gerber, Y.-H. Lu, J. Zeiher, and D. M. Stamper-Kurn, Superresolution microscopy of optical fields using tweezer-trapped single atoms, Phys. Rev. Lett. 128, 083201 (2022).

**中文:** 题名译文 · 《用光镊俘获的单原子对光场进行超分辨显微成像》

<a id="R38"></a>

### [38]

**Source:** PDF 6 · R38

**Original:** See the Supplemental Material for more details.

**中文:** 更多细节见补充材料。

<a id="R39"></a>

### [39]

**Source:** PDF 6 · R39

**Original:** M. N. H. Chow, B. J. Little, and Y.-Y. Jau, High-fidelity low-loss state detection of alkali-metal atoms in optical tweezer traps, Phys. Rev. A 108, 032407 (2023).

**中文:** 题名译文 · 《光镊中碱金属原子的高保真、低损耗态探测》

<a id="R40"></a>

### [40]

**Source:** PDF 6 · R40

**Original:** R. Jozsa, Fidelity for mixed quantum states, Journal of Modern Optics 41, 2315 (1994).

**中文:** 题名译文 · 《混合量子态的保真度》

<a id="R41"></a>

### [41]

**Source:** PDF 6 · R41

**Original:** Direct illumination by probe light focused onto measured atoms has no discernible effect on other atoms in the array; see Supplemental Material [[38]](#R38).

**中文:** 聚焦到被测原子的探测光直接照射时，对阵列中其他原子的影响不可分辨，见补充材料 [[38]](#R38)。

<a id="R42"></a>

### [42]

**Source:** PDF 6 · R42

**Original:** E. Chitambar and M.-H. Hsieh, Revisiting the optimal detection of quantum information, Phys. Rev. A 88, 020302(R) (2013).

**中文:** 题名译文 · 《重新审视量子信息的最优探测》

<a id="R43"></a>

### [43]

**Source:** PDF 6 · R43

**Original:** G. Weir, C. Hughes, S. M. Barnett, and S. Croke, Optimal measurement strategies for the trine states with arbitrary prior probabilities, Quantum Science and Technology 3, 035003 (2018).

**中文:** 题名译文 · 《任意先验概率下三重态的最优测量策略》

<a id="R44"></a>

### [44]

**Source:** PDF 6 · R44

**Original:** H. Levine, D. Bluvstein, A. Keesling, T. T. Wang, S. Ebadi, G. Semeghini, A. Omran, M. Greiner, V. Vuletić, and M. D. Lukin, Dispersive optical systems for scalable Raman driving of hyperfine qubits, Phys. Rev. A 105, 032618 (2022).

**中文:** 题名译文 · 《用于可扩展超精细量子位 Raman 驱动的色散光学系统》

<a id="R45"></a>

### [45]

**Source:** PDF 6 · R45

**Original:** A. Aspuru-Guzik, A. D. Dutoi, P. J. Love, and M. Head-Gordon, Simulated quantum computation of molecular energies, Science 309, 1704 (2005).

**中文:** 题名译文 · 《分子能量的模拟量子计算》

<a id="R46"></a>

### [46]

**Source:** PDF 6 · R46

**Original:** B. P. Lanyon, J. D. Whitfield, G. G. Gillett, M. E. Goggin, M. P. Almeida, I. Kassal, J. D. Biamonte, M. Mohseni, B. J. Powell, M. Barbieri, et al., Towards quantum chemistry on a quantum computer, Nature Chemistry 2, 106 (2010).

**中文:** 题名译文 · 《迈向量子计算机上的量子化学》

<a id="R47"></a>

### [47]

**Source:** PDF 6 · R47

**Original:** J. P. Covey, H. Weinfurter, and H. Bernien, Quantum networks with neutral atom processing nodes, npj Quantum Information 9, 90 (2023).

**中文:** 题名译文 · 《以中性原子为处理节点的量子网络》

<a id="R48"></a>

### [48]

**Source:** PDF 6 · R48

**Original:** J. Ramette, J. Sinclair, Z. Vendeiro, A. Rudelis, M. Cetina, and V. Vuletić, Any-to-any connected cavity-mediated architecture for quantum computing with trapped ions or Rydberg arrays, PRX Quantum 3, 010344 (2022).

**中文:** 题名译文 · 《用于俘获离子或里德伯阵列量子计算的任意两点腔介导互联架构》

<a id="R49"></a>

### [49]

**Source:** PDF 6 · R49

**Original:** D. Gottesman and H.-K. Lo, Proof of security of quantum key distribution with two-way classical communications, IEEE Transactions on Information Theory 49, 457 (2003).

**中文:** 题名译文 · 《带双向经典通信的量子密钥分发安全性证明》

<a id="R50"></a>

### [50]

**Source:** PDF 6 · R50

**Original:** J. D. Santis, B. Dura-Kovács, M. Öncü, A. Bouscal, D. Vasileiadis, and J. Zeiher, Realization of a cavity-coupled Rydberg array (2026), arXiv:2602.12152 [quant-ph].

**中文:** 题名译文 · 《腔耦合里德伯阵列的实现》

<a id="supp1"></a>

## I. 选址照明 / I. Site-selective illumination

<a id="M003"></a>

**Source:** PDF 7（印刷页 未标页码） · M003

**Original:** Supplemental Material for Rapid Cavity-Based Mid-Circuit Measurement and Feedforward in a Neutral Atom Array

Tsai-Chen Lee, Jacquelyn Ho, Yue-Hui Lu, Tai Xiang, Nathaniel B. Vilas, Zhenjie Yan, Dan M. Stamper-Kurn

1. Department of Physics, University of California, Berkeley, California 94720  
2. Challenge Institute for Quantum Computation, University of California, Berkeley, California 94720  
3. Department of Physics, Columbia University, New York, NY 10027  
4. Materials Sciences Division, Lawrence Berkeley National Laboratory, Berkeley, California 94720

**中文:** 《中性原子阵列中基于光腔的快速中途测量与前馈》补充材料

Tsai-Chen Lee, Jacquelyn Ho, Yue-Hui Lu, Tai Xiang, Nathaniel B. Vilas, Zhenjie Yan, Dan M. Stamper-Kurn

1. 加州大学伯克利分校物理系，加利福尼亚州伯克利 94720  
2. 加州大学伯克利分校挑战量子计算研究所，加利福尼亚州伯克利 94720  
3. 哥伦比亚大学物理系，纽约州纽约市 10027  
4. 劳伦斯伯克利国家实验室材料科学部，加利福尼亚州伯克利 94720

<a id="S023"></a>

**Source:** PDF 7（印刷页 未标页码） · S023

**Original:** In our setup, both the fluorescence probe light (780 nm wavelength) and the shielding light (1529 nm wavelength) are imaged into the vacuum chamber and onto the atom array from below ($z$ axis, perpendicular to the cavity axis). Both beams are re-imaged upon exit from the chamber through the high numerical aperture lens that is used to focus optical tweezer light (from above) onto the atoms. The focused probe and shielding beam waists ($1/e^2$ intensity radius) are measured to be 3.3 µm and 4.6 µm, respectively, both smaller than the separation between atoms. With the re-imaging system, we observe no leakage of probe light onto data qubits from illumination of a measurement qubit. As an additional check, we post-select outcomes of the mid-circuit measurement Ramsey circuit (described in the main text in [Fig. 2](#F002)) for events when all four measured atoms are dark (state $\lvert\downarrow\rangle$). The phase shift in the Ramsey signal in those data would reflect the exposure of the data qubit to stray probe illumination. Even at low shielding ($\Delta_s=-2\pi\times80$ MHz) we discern no Ramsey phase shift or contrast reduction in these data compared with those in which no probe-light illumination is used. This observation supports our conclusion that probe light is focused on single atoms with essentially no direct exposure onto neighboring atoms in the array.

**中文:** 在装置中，荧光探测光（波长 780 nm）和屏蔽光（波长 1529 nm）均从下方沿 $z$ 轴成像进入真空室，照到原子阵列上，与腔轴垂直。两束光出射时由同一个高数值孔径透镜再次成像，该透镜也负责从上方将光镊聚焦到原子上。测得探测光和屏蔽光的束腰（强度降至峰值 $1/e^2$ 处的半径）分别为 3.3 µm 和 4.6 µm，均小于原子间距。通过再成像系统观察，照射被测量子位时未见探测光泄漏到数据位。为进一步检验，我们从正文[图 2](#F002) 的中途测量 Ramsey 线路中后选择四个被测原子均为暗态（$\lvert\downarrow\rangle$）的事件。此时若数据位受到杂散探测光直接照射，Ramsey 信号便会出现相移。即使屏蔽较弱（$\Delta_s=-2\pi\times80$ MHz），与完全不照探测光的结果相比，也未发现可辨别的相移或对比度下降。这支持探测光仅聚焦在单个原子上、几乎不直接照射相邻原子的判断。

<a id="S024"></a>

**Source:** PDF 7（印刷页 未标页码） · S024

**Original:** The shielding light, which is focused (onto data qubits) to a larger beam waist than the probe light, does overlap somewhat onto neighboring atoms in the array. We quantify this overlap by detecting the fluorescence brightness in the $\mathrm D_2$ optical resonance frequency of one atom while shielding light is focused onto the location of a neighboring site of the array. We observe a light shift that is $2\times10^{-3}$ as large as the light shift produced at the shielding beam’s focus. Even at the strongest shielding, this degree of overlap does not significantly affect the fidelity of mid-circuit measurement.

**中文:** 聚焦到数据位的屏蔽光束腰较大，与邻近原子有少量重叠。为量化重叠，将屏蔽光聚焦到相邻站点，并检测某一原子在 $\mathrm D_2$ 共振附近的荧光亮度。测得光移为屏蔽光焦点处光移的 $2\times10^{-3}$。即使屏蔽最强，这种重叠程度也不会显著影响中途测量保真度。

<a id="supp2"></a>

## II. 1529 nm 光屏蔽 / II. Shielding with 1529-nm-wavelength light

<a id="S025"></a>

**Source:** PDF 7（印刷页 未标页码） · S025

**Original:** Shielding light couples the $5\mathrm P_{3/2}$ and $4\mathrm D_{3/2,5/2}$ states of $^{87}\mathrm{Rb}$ with detuning $\Delta_\mathrm D$ relative to the $5\mathrm P_{3/2}(F=3)\rightarrow4\mathrm D_{5/2}(F=4)$ transition, as shown in [Fig. S1](#F004)(a). Plots of the ac polarizability of the $5\mathrm P_{3/2}$ and $5\mathrm S_{1/2}$ states at optical frequencies near resonance with these transitions are shown in [Fig. S1](#F004)(b). These show that the scalar polarizability of $5\mathrm P_{3/2}$ is $>10^4$ times larger than that of the $5\mathrm S_{1/2}$ state. The differential polarizability between hyperfine qubit states is $10^{-2}$ a.u. at $\Delta_\mathrm D=-2\pi\times12$ GHz, and shows little variation over different $\Delta_\mathrm D$.

**中文:** 如[图 S1](#F004)(a) 所示，屏蔽光耦合 $^{87}\mathrm{Rb}$ 的 $5\mathrm P_{3/2}$ 与 $4\mathrm D_{3/2,5/2}$ 态，$\Delta_\mathrm D$ 表示它相对于 $5\mathrm P_{3/2}(F=3)\rightarrow4\mathrm D_{5/2}(F=4)$ 跃迁的失谐。[图 S1](#F004)(b) 给出接近这些跃迁的光频下，$5\mathrm P_{3/2}$ 和 $5\mathrm S_{1/2}$ 态的交流极化率。$5\mathrm P_{3/2}$ 态的标量极化率比 $5\mathrm S_{1/2}$ 态大逾 $10^4$ 倍。在 $\Delta_\mathrm D=-2\pi\times12$ GHz 时，两超精细量子位态的差分极化率为 $10^{-2}$ a.u.，且随 $\Delta_\mathrm D$ 变化很小。

<a id="F004"></a>

### 图 S1 / Fig. S1

**Source:** PDF 8（印刷页 S2） · [C005](#C005)

**首次讨论:** [S025](#S025)

![Fig. S1](assets/fig-s1.png)

<a id="C005"></a>

**Source:** PDF 8（印刷页 S2） · C005

**Original caption:** Shielding with 1529-nm-wavelength light. (a) Energy level structure (not to scale). (b) ac polarizabilities of relevant states as a function of $\Delta_\mathrm D$. Top: scalar polarizability of $5\mathrm P_{3/2}$ and $5\mathrm S_{1/2}$. The $5\mathrm S_{1/2}$ state has a scalar polarizability of 420 a.u. across the range of detunings in the plot. Bottom: Differential polarizability, $\Delta\alpha$, of magnetic sublevels in the $5\mathrm P_{3/2}(F=3)$ manifold, defined here as the difference between the $\lvert F=3,|m_F|=3\rangle$ and the $\lvert F=3,m_F=0\rangle$ state polarizabilities when exposed to linearly polarized light as in the experiment. There is a magic detuning where $\Delta\alpha=0$ at $\Delta_\mathrm D\approx2\pi\times24$ GHz (vertical dotted line). Polarizablities are plotted in units of $1~\mathrm{a.u.}=4\pi\epsilon_0a_0^3$. (c) Energy eigenvalues of $5\mathrm P_{3/2}(F=3,m_F)$ states vs. $\Delta_\mathrm D$ at shielding powers of 0.1 mW and 1 mW per atom (assuming a 4.6 µm Gaussian beam waist). For comparison, the expected energies based on the scalar polarizability are shown as solid gray curves. (d) Energy eigenvalues of $5\mathrm P_{3/2}$ hyperfine states (labeled on the left of the plot) vs. shielding beam power (with a 4.6 µm Gaussian waist) at $\Delta_\mathrm D=-2\pi\times12$ GHz. The average $\lvert5\mathrm P_{3/2},F=3\rangle$ frequency shifts, $\Delta_s$, are shown as black dashed curves in (c) and (d).

**中文图注:** 用波长 1529 nm 的光进行屏蔽。(a) 能级结构，未按比例绘制。(b) 相关态的交流极化率随 $\Delta_\mathrm D$ 变化。上图是 $5\mathrm P_{3/2}$ 与 $5\mathrm S_{1/2}$ 的标量极化率。图示失谐范围内 $5\mathrm S_{1/2}$ 的标量极化率为 420 a.u.。下图是 $5\mathrm P_{3/2}(F=3)$ 磁子能级的差分极化率 $\Delta\alpha$，定义为实验所用线偏振照射下 $\lvert F=3,|m_F|=3\rangle$ 和 $\lvert F=3,m_F=0\rangle$ 的极化率之差。$\Delta_\mathrm D\approx2\pi\times24$ GHz 时存在使 $\Delta\alpha=0$ 的魔术失谐（竖向点线）。极化率的单位为 $1~\mathrm{a.u.}=4\pi\epsilon_0a_0^3$。(c) 单原子屏蔽光功率为 0.1 mW 和 1 mW 时，$5\mathrm P_{3/2}(F=3,m_F)$ 态的能量本征值随 $\Delta_\mathrm D$ 变化，假定高斯束腰为 4.6 µm。灰色实线给出由标量极化率预期的能量。(d) 当 $\Delta_\mathrm D=-2\pi\times12$ GHz、高斯束腰为 4.6 µm 时，$5\mathrm P_{3/2}$ 各超精细态（标在图左侧）的能量本征值随屏蔽光功率变化。(c,d) 的黑色虚线为 $\lvert5\mathrm P_{3/2},F=3\rangle$ 态的平均频移 $\Delta_\mathrm s$。

<a id="S026"></a>

**Source:** PDF 7（印刷页 未标页码） · S026

**Original:** At the combination of optical intensities and detunings used in the experiment, the $5\mathrm P$ and $4\mathrm D$ manifolds are coupled sufficiently strongly that the ac polarizability (based on second order perturbation theory) does not accurately describe the effect of the shielding light on the atoms. To account for this, we diagonalize a Hamiltonian describing electric dipole interactions of shielding light with all hyperfine states within the $5\mathrm P_{3/2}$, $4\mathrm D_{5/2}$, and $4\mathrm D_{3/2}$ manifolds. [Fig. S1](#F004)(c,d) shows energy eigenvalues of this Hamiltonian at several shielding beam powers (on a single atom) and detunings. For comparison, calculations using the atomic polarizability are also shown in [Fig. S1](#F004)(c).

**中文:** 在实验所用的光强和失谐下，$5\mathrm P$ 与 $4\mathrm D$ 流形间耦合很强，用二阶微扰理论得到的交流极化率无法准确描述屏蔽光对原子的作用。因此，我们对哈密顿量直接作对角化，其中包含屏蔽光与 $5\mathrm P_{3/2}$、$4\mathrm D_{5/2}$ 和 $4\mathrm D_{3/2}$ 各流形内所有超精细态的电偶极相互作用。[图 S1](#F004)(c,d) 给出若干单原子屏蔽光功率和失谐下的能量本征值，[图 S1](#F004)(c) 同时绘出用原子极化率得到的结果以供比较。

<a id="S027"></a>

**Source:** PDF 7（印刷页 未标页码） · S027

**Original:** To calibrate the intensity of the 1529-nm-wavelength shielding beams in the experiment precisely, we rely on a “magic” detuning at $\Delta_\mathrm D=2\pi\times24$ GHz, at which frequency the differential polarizability between $m_F$ sublevels in the $5\mathrm P_{3/2}(F=3)$ manifold crosses through zero (see [Fig. S1](#F004)(b)). We illuminate atoms with probe light blue detuned above the $5\mathrm S_{1/2}(F=2)\rightarrow5\mathrm P_{3/2}(F=3)$ resonance frequency while applying shielding light at the magic detuning with variable power. At specific shielding-beam powers, the atomic transition is brought into resonance with the probe, causing atoms to be resonantly heated out of the tweezers. Comparison with the Hamiltonian described above (which uses known $^{87}\mathrm{Rb}$ atomic parameters) provides a precise calibration of the laser intensity at each atom site. We observe a variation of approximately 10% in the intensity of the shielding beams across the 5-atom array.

**中文:** 为精确标定波长 1529 nm 的屏蔽光强，实验利用 $\Delta_\mathrm D=2\pi\times24$ GHz 附近的“魔术”失谐。此处 $5\mathrm P_{3/2}(F=3)$ 流形内 $m_F$ 子能级的差分极化率过零，见[图 S1](#F004)(b)。我们用相对于 $5\mathrm S_{1/2}(F=2)\rightarrow5\mathrm P_{3/2}(F=3)$ 跃迁蓝失谐的探测光照射原子，同时将屏蔽光设在魔术失谐并改变其功率。当屏蔽光达到特定功率，原子跃迁与探测光共振，原子被共振加热并逃离光镊。将结果与使用已知 $^{87}\mathrm{Rb}$ 参数的上述哈密顿量比较，便能精确标定每个站点的激光强度。五个站点间的屏蔽光强相差约 10%。

<a id="S028"></a>

**Source:** PDF 8（印刷页 S2） · S028

**Original:** Away from the magic detuning, the Zeeman states and $F$ manifolds are shifted by different amounts, so there is no unique shielding shift for the transition. Therefore, we quantify the degree of shielding using $\Delta_s$, which is defined as the average frequency shift of the seven states originating as the $\lvert5\mathrm P_{3/2},F=3,m_F\rangle$ states at zero power, relative to the unperturbed $\lvert5\mathrm P_{3/2},F=3\rangle$ state energy. $\Delta_s$ is plotted with dashed curves in [Fig. S1](#F004)(c-d).

**中文:** 偏离魔术失谐后，各 Zeeman 态和 $F$ 流形的位移量不同，无法用单一频移描述这条跃迁。为表征屏蔽程度，$\Delta_s$ 定义为从零功率下的 $\lvert5\mathrm P_{3/2},F=3,m_F\rangle$ 演化而来的七个态，相对于未扰动 $\lvert5\mathrm P_{3/2},F=3\rangle$ 能级的平均频移。[图 S1](#F004)(c–d) 用虚线标出 $\Delta_s$。

<a id="supp3"></a>

## III. 探测保真度分析 / III. Analysis of detection fidelity

<a id="S029"></a>

**Source:** PDF 8（印刷页 S2） · S029

**Original:** The infidelity for bright-state ($F=2$) cavity detection comes from a combination of depumping into $\lvert F=1\rangle$ states, recoil-induced atom loss and heating, and state preparation errors. These effects are explained in more detail below.

**中文:** 亮态（$F=2$）腔读出不保真度来自去泵浦至 $\lvert F=1\rangle$ 态、反冲引起的原子丢失和加热，以及态制备误差。下面分别说明。

<a id="S030"></a>

**Source:** PDF 8（印刷页 S2） · S030

**Original:** Unlike the work in [[S1]](#RS1), we do not use cavity detection to discriminate between a tweezer loaded with a dark state atom and a tweezer with no trapped atom. We confirm atom occupation with 200 ms of fluorescence imaging. The photon-count histograms with and without an atom are non-overlapping [[S2]](#RS2), allowing for unambiguous occupation discrimination.

**中文:** 与文献 [[S1]](#RS1) 不同，这里用腔读出区分明暗态，用 200 ms 荧光成像另行确认光镊中是否有原子。存在原子和空阱的光子计数直方图完全分离 [[S2]](#RS2)，可明确判定站点占据情况。

<a id="S031"></a>

**Source:** PDF 8（印刷页 S2） · S031

**Original:** During cavity detection, we use circularly polarized probe light that optically pumps the bright state atom into the $\lvert F=2,m_F=2\rangle$ stretched state, where the coupling to the cavity is maximized and the probability of depumping into $F=1$ becomes zero. However, depumping errors can still occur due to imperfect laser polarization, as well as during the first few photon scattering events, before the atoms are fully optically pumped into the stretched state. To understand these optical pumping effects, we modeled the system theoretically with a Rabi frequency of $2\pi\times15$ MHz for the probe light (defined on the $\lvert F=2,m_F=2\rangle\rightarrow\lvert F'=3,m_F'=3\rangle$ stretched transition) and a probe-atom detuning $\Delta_\mathrm{pa}=-2\pi\times20$ MHz. With these parameters, we find that the optical pumping process happens in around 5 µs. With pure $\sigma^+$ polarization, depumping error (i.e., an atom undergoing spontaneous decay to an $\lvert F=1\rangle$ state before two photons are collected) is found to be 0.2% based on Monte-Carlo simulations. With 10% polarization impurity, the infidelity increases to 0.4% after a detection time of 40 µs.

**中文:** 进行腔读出时，圆偏振探测光将亮态原子泵入 $\lvert F=2,m_F=2\rangle$ 伸展态。在该态上，原子与腔的耦合最强，去泵浦到 $F=1$ 的概率为零。激光偏振若不纯，或最初几次散射发生时原子尚未完全泵入伸展态，仍可能出现去泵浦误差。为分析这些抽运效应，我们将探测光的拉比频率设为 $2\pi\times15$ MHz（以 $\lvert F=2,m_F=2\rangle\rightarrow\lvert F'=3,m_F'=3\rangle$ 伸展态跃迁定义），设探测光相对原子失谐 $\Delta_\mathrm{pa}=-2\pi\times20$ MHz，再对系统建模。在这些条件下，光抽运约耗时 5 µs。蒙特卡洛模拟得到，纯 $\sigma^+$ 偏振时，收集到两个光子前自发衰变到 $\lvert F=1\rangle$ 的去泵浦误差为 0.2%。偏振杂质为 10% 时，40 µs 探测后的不保真度升至 0.4%。

<a id="S032"></a>

**Source:** PDF 8（印刷页 S2） / PDF 9（印刷页 S3） · S032

**Original:** Probing with a single-sided beam makes the detection more susceptible to mechanical motion and the Doppler shift. Experimentally, we observe that the frequency of the light scattered by the atoms decreases with longer probe times; we attribute this to the Doppler shift during the probe process. This effect results in a larger detuning between the scattered light and cavity resonance and leads to a decrease in the late-time signal.

**中文:** 从单侧入射探测光，使读出更容易受到原子机械运动和多普勒频移的影响。实验观察到，探测时间越长，原子散射光的频率越低。我们将此归因于探测过程中产生的多普勒频移。散射光因此进一步偏离腔共振，使探测后期的信号变弱。

<a id="supp4"></a>

## IV. 屏蔽量子位的测量诱导退相干 / IV. Measurement-induced decoherence on shielded qubits

<a id="S033"></a>

**Source:** PDF 9（印刷页 S3） · S033

**Original:** In our experiment, the phase accumulated by a data qubit during each mid-circuit measurement is affected by four stochastic processes: fluctuations of the atom-cavity coupling due to the finite atomic temperature, the duration of the detection pulse, the state into which the measured atom is projected, and additional quantum fluctuations. We include the first three effects in a Monte Carlo simulation when calculating the theory curves in [Fig. 2](#F002)(c). Quantum-optical fluctuations are accounted for based on an analytic dephasing model.

**中文:** 每次中途测量中，数据位积累的相位受到四种随机过程影响：有限原子温度引起的原子–腔耦合涨落、探测脉冲时长的变化、被测原子投影到哪个态，以及额外的量子涨落。计算[图 2](#F002)(c) 的理论曲线时，前三项用蒙特卡洛模拟，量子光学涨落则由解析退相位模型描述。

<a id="S034"></a>

**Source:** PDF 9（印刷页 S3） · S034

**Original:** The thermal motion of trapped atoms along the $x$ axis induces atom-cavity coupling fluctuations since $g(x)=g_0\cos(kx)$, where $k=2\pi/(780~\mathrm{nm})$. The temperature of the atoms in the 808-nm-wavelength tweezers is estimated to be 30 µK from a combination of release-recapture measurements and from the measured Ramsey coherence time, which is limited by thermal motion of the atoms in the tweezers. This position-dependent coupling is included in our model for both the shielded atom and for the atom illuminated by probe light (the latter of which causes variations in the intra-cavity optical field) by sampling over a Gaussian distribution of atomic position.

**中文:** 俘获原子沿 $x$ 轴的热运动会引起原子–腔耦合涨落，因为 $g(x)=g_0\cos(kx)$，其中 $k=2\pi/(780~\mathrm{nm})$。结合释放再俘获测量与 Ramsey 相干时间的测量结果，估计 808 nm 光镊中的原子温度为 30 µK。Ramsey 相干时间受光镊内原子热运动限制。模型从高斯位置分布采样，纳入受屏蔽原子与探测光照射原子的位置依赖耦合，后者的耦合变化会使腔内光场起伏。

<a id="S035"></a>

**Source:** PDF 9（印刷页 S3） · S035

**Original:** The probe duration of each detection window $t_\mathrm{det}$ is sampled from an Erlang probability distribution $f(t;k_s,\lambda_r)$. The rate parameter $\lambda_r=0.29$ ct/µs corresponds to the photon detection rate, and the shape parameter $k_s=2$ corresponds to 2 photons being received. When the local probe pulse turns on and excites a single atom, it establishes a cavity field if the measured atom is projected into the $\lvert\uparrow\rangle$ state, which occurs with a probability of 50%. After two photons are detected, the probe shuts off. A fit of the Erlang distribution to our experimental data is shown in [Fig. S2](#F005). Our total cavity photon detection efficiency, including optical losses and detector quantum efficiency, is measured to be 20%. We can therefore infer the average intra-cavity photon number, $\bar n_\mathrm{cav}$, based on the measured photon detection rate.

**中文:** 各探测窗口的照射时长 $t_\mathrm{det}$ 从 Erlang 分布 $f(t;k_s,\lambda_r)$ 采样。速率参数 $\lambda_r=0.29$ 计数/µs 对应光子探测速率，形状参数 $k_s=2$ 对应接收到两个光子。局域探测脉冲激发单个原子时，若被测原子投影到 $\lvert\uparrow\rangle$（概率 50%），就会建立腔场。探测到两个光子后关掉探测光。Erlang 分布对实验数据的拟合见[图 S2](#F005)。腔光子总探测效率实测为 20%，其中计入光学损耗和探测器的量子效率。据此可从实测光子探测速率推算平均腔内光子数 $\bar n_\mathrm{cav}$。

<a id="F005"></a>

### 图 S2 / Fig. S2

**Source:** PDF 9（印刷页 S3） · [C006](#C006)

**首次讨论:** [S035](#S035)

![Fig. S2](assets/fig-s2.png)

<a id="C006"></a>

**Source:** PDF 9（印刷页 S3） · C006

**Original caption:** Histogram of times at which the second photon is detected for atoms prepared in $\lvert\uparrow\rangle$. The dashed line is a fit to an Erlang distribution. The mean probe duration is 7 µs for the detection parameters used in [Fig 2](#F002) in the main text.

**中文图注:** 对制备在 $\lvert\uparrow\rangle$ 的原子，第二个光子的到达时刻直方图。虚线为 Erlang 分布拟合。采用正文[图 2](#F002) 的探测参数时，平均探测时长为 7 µs。

<a id="S036"></a>

**Source:** PDF 9（印刷页 S3） · S036

**Original:** We model the phase shift and decoherence on the data qubit for the Ramsey sequence in [Fig. 2](#F002)(a) of the main text using a Monte Carlo simulation. In each realization, the atom-cavity coupling strengths $g$ (and thus the cavity photon number $\bar n_\mathrm{cav}$), the projected states of the four measurement qubits, and the probe durations ($t_\mathrm{det}$) are randomly sampled as described above. Due to large ground state hyperfine splitting, the light circulating in the cavity interacts only with the $\lvert\uparrow\rangle$ state, imposing a coherent phase shift and potentially exciting the atom to emit a photon into free space. In the regime $|\Delta_s-\Delta_\mathrm{pa}|\gg g$, it suffices to treat the shielded atoms and the excited single-atom-plus-cavity system separately. Therefore, the phase shift, $\Delta\phi$, and the rate of spontaneous emission to free space, $\Gamma_\mathrm{sc}$, during detection time $t_\mathrm{det}$ can be calculated by summing over all excited states in the dressed $5\mathrm P_{3/2}-4\mathrm D$ manifold:

**中文:** 我们用蒙特卡洛模拟研究正文[图 2](#F002)(a) 的 Ramsey 序列中数据位的相移和退相干。每次模拟均按前述方法随机抽取原子–腔耦合强度 $g$（以及由此确定的 $\bar n_\mathrm{cav}$）、四个被测位的投影态与探测时长 $t_\mathrm{det}$。由于基态超精细分裂很大，腔内循环光只与 $\lvert\uparrow\rangle$ 相互作用，引起相干相移，也可能激发原子向自由空间发射光子。在 $|\Delta_s-\Delta_\mathrm{pa}|\gg g$ 的条件下，可分别处理屏蔽原子和受激的单原子–腔系统。因此，探测时长 $t_\mathrm{det}$ 内的相移 $\Delta\phi$ 与向自由空间的自发发射速率 $\Gamma_\mathrm{sc}$，可对缀饰 $5\mathrm P_{3/2}$–$4\mathrm D$ 流形中所有激发态求和得到。

<a id="E-S1a"></a>

### 式 (S1a)

**Source:** PDF 10（印刷页 S4）

$$
\Delta\phi=\frac{4t_\mathrm{det}\bar n_\mathrm{cav}|g|^2}{|\langle5\mathrm S_{1/2}\Vert\vec d\Vert5\mathrm P_{3/2}\rangle|^2}\times\sum_i\frac{|\langle F=2,m_F=0|\vec d\cdot\hat\epsilon_\mathrm{cav}|i\rangle|^2}{\Delta_\mathrm{pa}-\Delta_{s,i}}\tag{S1a}
$$

[核对原图](assets/e-s1a.png)

<a id="E-S1b"></a>

### 式 (S1b)

**Source:** PDF 10（印刷页 S4）

$$
\Gamma_\mathrm{sc}=\frac{4\Gamma\bar n_\mathrm{cav}|g|^2}{|\langle5\mathrm S_{1/2}\Vert\vec d\Vert5\mathrm P_{3/2}\rangle|^2}\times\sum_i\frac{|\langle F=2,m_F=0|\vec d\cdot\hat\epsilon_\mathrm{cav}|i\rangle|^2}{(\Delta_\mathrm{pa}-\Delta_{s,i})^2}\tag{S1b}
$$

[核对原图](assets/e-s1b.png)

<a id="S037"></a>

**Source:** PDF 10（印刷页 S4） · S037

**Original:** Here, the sum is over all eigenstates $\lvert i\rangle$ of the shielding Hamiltonian described in sec. II (each with eigenenergy $E_i$), $\hat\epsilon_\mathrm{cav}$ is the polarization of the cavity mode, $\Delta_\mathrm{pa}$ is the cavity detuning from the $5\mathrm S_{1/2}(F=2)\rightarrow5\mathrm P_{3/2}(F=3)$ transition, $\Delta_{s,i}=[E_i-E_{5\mathrm P_{3/2}(F=3)}]/\hbar$ is the detuning of eigenstate $\lvert i\rangle$ relative to $5\mathrm P_{3/2}(F=3)$, $\vec d$ is the electric dipole operator, and $\langle5\mathrm S_{1/2}\Vert\vec d\Vert5\mathrm P_{3/2}\rangle=5.98$ a.u. is the reduced dipole matrix element of the $\mathrm D_2$ transition.

**中文:** 求和遍历补充材料第 II 节屏蔽哈密顿量的所有本征态 $\lvert i\rangle$，本征能量为 $E_i$。$\hat\epsilon_\mathrm{cav}$ 是腔模偏振，$\Delta_\mathrm{pa}$ 是腔相对于 $5\mathrm S_{1/2}(F=2)\rightarrow5\mathrm P_{3/2}(F=3)$ 跃迁的失谐，$\Delta_{s,i}=[E_i-E_{5\mathrm P_{3/2}(F=3)}]/\hbar$ 是本征态 $\lvert i\rangle$ 相对于 $5\mathrm P_{3/2}(F=3)$ 的频移。$\vec d$ 为电偶极算符，$\langle5\mathrm S_{1/2}\Vert\vec d\Vert5\mathrm P_{3/2}\rangle=5.98$ a.u. 是 $\mathrm D_2$ 跃迁的约化偶极矩阵元。

<a id="S038"></a>

**Source:** PDF 10（印刷页 S4） · S038

**Original:** For a data qubit initially in the superposition state $\lvert+\rangle=\frac{1}{\sqrt2}(\lvert\uparrow\rangle+\lvert\downarrow\rangle)$ exposed to a coherent drive on the bright-to-excited state transition, coherence is destroyed upon a free-space spontaneous photon scattering event. On average, this causes the coherence to decay with time as $\sim e^{-\Gamma_\mathrm{sc}t/2}$. In a strongly coupled cavity, additional decoherence is expected due to quantum-optical fluctuations in the phase shift induced by cavity photons. In the dispersive regime, the dephasing rate owing to this effect is given by $\Gamma_\phi=4\theta_s^2\kappa n_\mathrm{cav}$ [[S3]](#RS3), where $\theta_s=\Delta\phi/(2\kappa n_\mathrm{cav}t_\mathrm{det})$ is the differential phase shift on the qubit states due to interactions with a single photon in the cavity. Therefore, the overall decay of coherence during the mid-circuit detection time is described by $\rho_{\uparrow\downarrow}(t)=\tfrac12e^{-(\Gamma_\phi+\Gamma_\mathrm{sc}/2)t}$, where $\rho_{\uparrow\downarrow}$ is the coherence of the qubit states.

**中文:** 对于初态为 $\lvert+\rangle=(\lvert\uparrow\rangle+\lvert\downarrow\rangle)/\sqrt2$ 的数据位，在亮态到激发态的跃迁上施加相干驱动，一次向自由空间的自发光子散射就会破坏相干性。平均而言，相干项随时间按 $\sim e^{-\Gamma_\mathrm{sc}t/2}$ 衰减。强耦合腔中，腔光子产生的相移还存在量子光学涨落，带来额外的退相干。在色散区，这一机制的退相位速率为 $\Gamma_\phi=4\theta_s^2\kappa n_\mathrm{cav}$ [[S3]](#RS3)，其中 $\theta_s=\Delta\phi/(2\kappa n_\mathrm{cav}t_\mathrm{det})$ 是腔内单个光子与量子位相互作用引起的两基态相对相移。因此，中途探测期间相干项的总衰减为 $\rho_{\uparrow\downarrow}(t)=\tfrac12 e^{-(\Gamma_\phi+\Gamma_\mathrm{sc}/2)t}$。

<a id="S039"></a>

**Source:** PDF 10（印刷页 S4） · S039

**Original:** After averaging the accumulated phase and contrast over thousands of realizations, the simulated normalized contrast is obtained from the absolute value of $\langle2\rho_{\uparrow\downarrow}e^{i\Delta\phi}\rangle$ for the final state, and the average phase accumulation is given by $\langle\Delta\phi\rangle$. The theory curve is computed at $\Delta_\mathrm D=-2\pi\times12$ GHz with varied shielding light strength to obtain different $\Delta_s$, and matches our data in [Fig. 2](#F002)(c) of the main text. Although one data point in the figure uses $\Delta_\mathrm D=-2\pi\times6$ GHz, we note that the comparison remains valid because the relevant control parameter is the shifted detuning.

**中文:** 在数千次模拟上平均累积相位和对比度后，取最终态的 $|\langle2\rho_{\uparrow\downarrow}e^{i\Delta\phi}\rangle|$ 得到模拟的归一化对比度，取 $\langle\Delta\phi\rangle$ 得到平均累积相位。计算理论曲线时设 $\Delta_\mathrm D=-2\pi\times12$ GHz，通过改变屏蔽光强得到不同的 $\Delta_s$，所得结果与正文[图 2](#F002)(c) 的数据吻合。图中有一个数据点取 $\Delta_\mathrm D=-2\pi\times6$ GHz。作者指出，由于相关控制参数是移频后的失谐，对比仍然成立。

<a id="supp5"></a>

## V. 通过测量与前馈判别和制备量子态 / V. State discrimination and preparation with measurement and feed-forward

<a id="S040"></a>

**Source:** PDF 10（印刷页 S4） · S040

**Original:** As described in the main text, we utilize single-atom mid-circuit measurements and feedforward to determine the state of an ensemble of qubits and to prepare a qubit coherently in the fiducial $\lvert\uparrow\rangle$ state. In defining the optimal choices of mid-circuit and final measurement axes, we maximize the probability of coherent preparation of the final (third) qubit. A variety of other metrics have also been used in optimizing state-discrimination problems [[S4](#RS4), [S5](#RS5)], including Shannon entropy, minimum error, and others.

**中文:** 如正文所述，我们利用单原子中途测量和前馈判别量子位集合的初态，并将一个量子位相干地制备到基准态 $\lvert\uparrow\rangle$。选择最优中途测量轴和最终测量轴时，目标是最大化最后一个（第三个）量子位的相干制备概率。此前的态判别优化也采用过 Shannon 熵、最小错误率等指标 [[S4](#RS4), [S5](#RS5)]。

<a id="S041"></a>

**Source:** PDF 10（印刷页 S4） · S041

**Original:** We identify the optimal strategy by identifying three polar angles, $\theta_1$, $\theta_2$ and $\tilde\theta_2$, with $\theta_1$ defining the axis for measuring the first qubit, and $\theta_2$ ($\tilde\theta_2$) defining the axis for measuring the second qubit in the case where the first measurement yields a bright (dark) outcome $m_1=1$ ($m_1=0$). After two measurements with outcomes $m_1$ and $m_2$, the state of the third qubit is described by the density matrix

**中文:** 最优策略由三个极角 $\theta_1,\theta_2,\tilde\theta_2$ 确定。$\theta_1$ 确定第一位的测量轴。第一位得到亮态 $m_1=1$ 时，第二位使用 $\theta_2$，得到暗态 $m_1=0$ 时使用 $\tilde\theta_2$。两次测量得到 $m_1$ 和 $m_2$ 后，第三位由下列密度矩阵描述。

<a id="E-S2"></a>

### 式 (S2)

**Source:** PDF 10（印刷页 S4）

$$
\rho(m_1,m_2)=\sum_j P(j\mid m_1m_2)\rho_j,\tag{S2}
$$

[核对原图](assets/e-s2.png)

<a id="S042"></a>

**Source:** PDF 10（印刷页 S4） · S042

**Original:** Here $j\in\{1,2,3\}$ labels the initial states, which are described by density matrices $\rho_j=\lvert j\rangle\langle j\rvert$, where $\lvert j\rangle=\cos(\phi_j/2)\lvert\uparrow\rangle+\sin(\phi_j/2)\lvert\downarrow\rangle$ and $\phi_j=\{0,\frac23\pi,\frac43\pi\}$. The posterior probabilities $P(j\mid m_1m_2)$ are calculated by Bayesian inference and are dependent on $\theta_1,\theta_2,\tilde\theta_2$. For each measurement outcome $(m_1,m_2)$, the maximum (initial-state-averaged) probability of measuring qubit $q_3$ in the $\lvert\uparrow\rangle$ state, after a measurement-conditioned coherent rotation, is the maximum eigenvalue of $\rho(m_1,m_2)$, which we label $\lambda_{\max}[\rho_{m_1,m_2}]$. The measurement axis (described by polar angle $\theta_3$) that achieves this maximum is defined by the eigenvector of $\rho(m_1,m_2)$ corresponding to $\lambda_{\max}[\rho_{m_1,m_2}]$.

**中文:** 其中 $j\in\{1,2,3\}$ 标记初态，其密度矩阵为 $\rho_j=\lvert j\rangle\langle j\rvert$，且 $\lvert j\rangle=\cos(\phi_j/2)\lvert\uparrow\rangle+\sin(\phi_j/2)\lvert\downarrow\rangle$，$\phi_j\in\{0,2\pi/3,4\pi/3\}$。后验概率 $P(j\mid m_1m_2)$ 通过贝叶斯推断得到，取决于 $\theta_1,\theta_2,\tilde\theta_2$。给定每个测量结果 $(m_1,m_2)$，先做依赖该结果的相干旋转，再测量 $q_3$。对初态取后验平均后，将 $q_3$ 测为 $\lvert\uparrow\rangle$ 的最大概率是 $\rho(m_1,m_2)$ 的最大本征值，记为 $\lambda_{\max}[\rho_{m_1,m_2}]$。实现该概率的测量轴（极角 $\theta_3$）由对应本征向量决定。

<a id="S043"></a>

**Source:** PDF 10（印刷页 S4） · S043

**Original:** Numerical optimization was performed to maximize

**中文:** 通过数值优化最大化下面的概率。

<a id="E-S3"></a>

### 式 (S3)

**Source:** PDF 10（印刷页 S4）

$$
P_3(\uparrow)=\sum_j\sum_{m_1,m_2}P(j,m_1m_2)\lambda_{\max}[\rho_{m_1,m_2}],\tag{S3}
$$

[核对原图](assets/e-s3.png)

<a id="S044"></a>

**Source:** PDF 10（印刷页 S4） · S044

**Original:** with $P(j,m_1m_2)$ being the joint probability of initial state preparation $\lvert j\rangle$ and obtaining measurement outcomes $m_1$ and $m_2$. The angles $\theta_1,\theta_2$ and $\tilde\theta_2$ defined by this optimization are shown in the main text [[S6]](#RS6).

**中文:** 这里 $P(j,m_1m_2)$ 是制备初态 $\lvert j\rangle$ 并获得测量结果 $m_1$ 和 $m_2$ 的联合概率。该优化给出的 $\theta_1,\theta_2,\tilde\theta_2$ 列于正文 [[S6]](#RS6)。

<a id="A005"></a>

### 解读 · 从两个测量比特算出第三位的旋转

补充推导 · [式 (S2)](#E-S2)、[式 (S3)](#E-S3) 与 [表 I](#T001)，PDF 第 4、10–11 页。给定候选态 $j$，在理想局域投影下，亮态似然为 $p(1\mid j,\theta)=[1+\cos(\phi_j-\theta)]/2$，暗态取补概率。由于输入在给定 $j$ 时是乘积态，分支 $m=(m_1,m_2)$ 对各 $j$ 的未归一化后验权重是 $w_j=p_j p(m_1\mid j,\theta_1)p(m_2\mid j,\theta_2(m_1))$。归一化得到 $P(j\mid m)=w_j/\sum_k w_k$，第三位按[式 (S2)](#E-S2) 从候选纯态混合。判别选择最大 $w_j$ 的标签，制备则选择把后验密度矩阵的最大本征向量转到实验室 $z$ 轴北极的门。后者最大化目标态重叠，结果为 $(1+|\mathbf r|)/2$，其中 $\mathbf r$ 为后验加权的 Bloch 向量。再按分支概率 $\sum_j w_j$ 求平均即得[式 (S3)](#E-S3)。

取[表 I](#T001) 自适应的 $11$ 分支，$\theta_1=\pi/6$、$\theta_2=-0.11\pi$、先验各为 $1/3$。用前两位的似然计算，后验约为 $(0.913,0.060,0.028)$，$\mathbf r\approx(0.027,0,0.869)$。主轴极角 $\operatorname{atan2}(r_x,r_z)\approx0.010\pi$，与[表 I](#T001) 的 $\theta_3$ 相符。这一分支的理想条件制备概率约 0.935；它是单分支计算，[图 3](#F003)(d) 是含所有分支的平均。原文用数值搜索优化 $x$–$z$ 平面局域投影角，附录另行优化判别目标，两组角度约在 0.02 rad 以内。此处的最优范围是指定的输入集合和局域策略，不能由实测推出任意集体 POVM 的最优性。

<a id="S045"></a>

**Source:** PDF 11（印刷页 S5） · S045

**Original:** A separate procedure was applied to select angles $\theta_1,\theta_2$, and $\tilde\theta_2$ to maximize instead the success rate of correctly inferring the state based on mid-circuit measurements of qubits $q_1$ and $q_2$. We found that the angles determined by this separate procedure were all very close (within about 0.02 rad) to those identified above for the state-preparation objective.

**中文:** 我们还用另一套流程选择 $\theta_1,\theta_2,\tilde\theta_2$，以最大化根据 $q_1$ 和 $q_2$ 的中途测量正确推断初态的概率。由此得到的角度与上述态制备目标所给出的角度十分接近，差值均在约 0.02 rad 内。

<a id="supprefs"></a>

## 补充材料参考文献 / Supplemental references

<a id="M004"></a>

**Source:** PDF 11（印刷页 S5） · M004

**Original:** * dmsk@berkeley.edu

**中文:** * 通讯作者：dmsk@berkeley.edu

<a id="RS1"></a>

### [S1]

**Source:** PDF 11（印刷页 S5） · RS1

**Original:** E. Deist, Y.-H. Lu, J. Ho, M. K. Pasha, J. Zeiher, Z. Yan, and D. M. Stamper-Kurn, Mid-circuit cavity measurement in a neutral atom array, Phys. Rev. Lett. 129, 203602 (2022).

**中文:** 题名译文 · 《中性原子阵列中的光腔中途测量》

<a id="RS2"></a>

### [S2]

**Source:** PDF 11（印刷页 S5） · RS2

**Original:** E. Deist, J. A. Gerber, Y.-H. Lu, J. Zeiher, and D. M. Stamper-Kurn, Superresolution microscopy of optical fields using tweezer-trapped single atoms, Phys. Rev. Lett. 128, 083201 (2022).

**中文:** 题名译文 · 《用光镊俘获的单原子对光场进行超分辨显微成像》

<a id="RS3"></a>

### [S3]

**Source:** PDF 11（印刷页 S5） · RS3

**Original:** A. Blais, R.-S. Huang, A. Wallraff, S. M. Girvin, and R. J. Schoelkopf, Cavity quantum electrodynamics for superconducting electrical circuits: An architecture for quantum computation, Phys. Rev. A 69, 062320 (2004).

**中文:** 题名译文 · 《超导电路的腔量子电动力学：一种量子计算架构》

<a id="RS4"></a>

### [S4]

**Source:** PDF 11（印刷页 S5） · RS4

**Original:** A. Peres and W. K. Wootters, Optimal detection of quantum information, Phys. Rev. Lett. 66, 1119 (1991).

**中文:** 题名译文 · 《量子信息的最优探测》

<a id="RS5"></a>

### [S5]

**Source:** PDF 11（印刷页 S5） · RS5

**Original:** E. Bagan, A. Monras, and R. Muñoz Tapia, Comprehensive analysis of quantum pure-state estimation for two-level systems, Phys. Rev. A 71, 062318 (2005).

**中文:** 题名译文 · 《二能级系统量子纯态估计的全面分析》

<a id="RS6"></a>

### [S6]

**Source:** PDF 11（印刷页 S5） · RS6

**Original:** We note that $P_3(\uparrow)$ is equivalently calculated using Bayesian probability theory by the expression below, where $P(m_1m_2\uparrow\mid j)$ is the probability of the third measurement outcome being $\uparrow$ given initial state $j$. In contrast to [Eq. S3](#E-S3), maximizing $P_3(\uparrow)$ based on this approach requires performing optimization over an additional four angles corresponding to the conditional rotations done on the final qubit.

**中文:** 也可用贝叶斯概率论按下式计算 $P_3(\uparrow)$，其中 $P(m_1m_2\uparrow\mid j)$ 是给定初态 $j$ 时第三次测量得到 $\uparrow$ 的概率。相比[式 (S3)](#E-S3)，用这种方法最大化 $P_3(\uparrow)$，还需要对最后一个量子位的四个条件旋转角进行优化。

<a id="E-S6"></a>

### 原文无编号公式

**Source:** PDF 11（印刷页 S5）

$$
P_3(\uparrow)=\frac13\sum_j\sum_{m_1,m_2}P(m_1m_2\uparrow\mid j),
$$

[核对原图](assets/e-s6.png)

<a id="reading"></a>

## 阅读提示与术语 / Reading notes and terminology

<a id="A006"></a>

### 解读 · 基线标注与复现条件

[图 3](#F003) 的蓝色虚线在 (c) 态判别面板约为 0.61，在 (d) 制备面板约为 0.52。[正文](#S019) 将固定 $z$ 基线依次写为 52(1)% 和 61(2)%。此处保留原图和原文；复现时需要逐面板核对归属。自适应、XX、ZX 的柱状图及正文数字相符。

复现时优先核对探测光失谐、逐站点屏蔽光强、光子总探测效率和两计数阈值，以及 30/40 µs 窗口分别对应的实验。Ramsey 还需要无中途测量基准、亮态累计时长与微波相位的标定。三态线路需要等先验、[表 I](#T001) 的轮次角度和相同的 $m_i$ 编码。原文未给出可直接复跑的 FPGA 固件、逐次光子计数数据与优化器实现。

<a id="glossary"></a>

| 原文术语 | 本译文 |
| --- | --- |
| Mid-circuit measurement | 中途测量 |
| Feedforward | 前馈 |
| Adaptive gating | 自适应门控 |
| Cooperativity | 协同性 |
| Shielding light | 屏蔽光 |
| Depumping | 去泵浦 |
| Stretched state | 伸展态 |
| State-preserving fidelity | 保态保真度 |
| Ramsey contrast | Ramsey 条纹对比度 |
| Trine states | Bloch 球上间隔 120° 的三态 |
