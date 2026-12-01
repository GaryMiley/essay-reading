# 单原子相干光激发至里德伯态过程中的非理想因素分析

Analysis of imperfections in the coherent optical excitation of single atoms to Rydberg states

**Authors:** Sylvain de Léséleuc, Daniel Barredo, Vincent Lienhard, Antoine Browaeys, Thierry Lahaye

**作者：** 同上，姓名保留原文。

**Affiliation:** Laboratoire Charles Fabry, Institut d’Optique Graduate School, CNRS, Université Paris-Saclay, 91127 Palaiseau Cedex, France

**单位：** 法国巴黎-萨克雷大学、法国国家科学研究中心、光学研究所研究生院，Charles Fabry实验室，91127 Palaiseau Cedex，法国

**版本：** 用户提供的 arXiv:1802.10424v1，2018-02-28，9页，9图。正式发表信息：Physical Review A 97, 053803 (2018)。[arXiv](https://arxiv.org/abs/1802.10424v1) · [DOI](https://doi.org/10.1103/PhysRevA.97.053803)。

**阅读方式：** 本文件逐段对照；[三栏阅读版](reader.html)把英文、中文和解读并列。[深度分析与相关工作](analysis.md)包含补充推导、证据评价和9篇扩展阅读。页码指原PDF，S为正文段落、F为图、C为图注、R为原参考文献；解释均为阅读者补充，未混入原文。

## 页面与章节索引

| 原PDF页 | 内容 | 起始段落 |
|---|---|---|
| 1 | 摘要、引言、实验序列开头 | [S001](#S001) |
| 2 | 双光子方案、SPAM | [S007](#S007) |
| 3 | 探测标定、多普勒效应 | [S013](#S013) |
| 4 | 中间态散射、相位噪声 | [S018](#S018) |
| 5 | 相位噪声、排除其他误差 | [S024](#S024) |
| 6 | 综合模型、改进、致谢、附录起始 | [S029](#S029) |
| 7 | 附录A、参考[1–10] | [S034](#S034) |
| 8 | 参考[10–49] | [R010](#R010) |
| 9 | 参考[50–57] | [R050](#R050) |

## 摘要 Abstract

<a id="S001"></a>

**Source:** p.1 S001

**Original:** We study experimentally various physical limitations and technical imperfections that lead to damping and finite contrast of optically-driven Rabi oscillations between ground and Rydberg states of a single atom. Finite contrast is due to preparation and detection errors and we show how to model and measure them accurately. Part of these errors originates from the finite lifetime of Rydberg states and we observe its $n^3$-scaling with the principal quantum number $n$. To explain the damping of Rabi oscillations, we use simple numerical models, taking into account independently measured experimental imperfections, and show that the observed damping actually results from the accumulation of several small effects, each at the level of a few percents. We discuss prospects for improving the coherence of ground-Rydberg Rabi oscillations in view of applications in quantum simulation and quantum information processing with arrays of single Rydberg atoms.

**中文:** 我们通过实验研究了多种物理限制和技术上的非理想因素，它们会使单原子基态与里德伯态之间由光驱动的拉比振荡发生衰减，并使振荡对比度受限。有限的对比度源于制备和探测误差，我们展示了如何准确地建立模型并测量这些误差。其中一部分误差来自里德伯态有限的寿命，我们观察到其寿命随主量子数 $n$ 呈 $n^3$ 标度。为解释拉比振荡的衰减，我们使用简单的数值模型，将独立测得的实验非理想因素纳入其中，并表明观察到的衰减实际上来自若干个小效应的累积，每个效应都处于百分之几的水平。面向单里德伯原子阵列在量子模拟和量子信息处理中的应用，我们讨论了提高基态—里德伯态拉比振荡相干性的前景。

**解读（补充）:** 这里的 n³ 指寿命随 n 的标度；后文假阴性误差随衰变率约按 n⁻³ 缩放。核心方法是先独立标定误差，再预测拉比曲线。

## 引言 Introduction

<a id="S002"></a>

**Source:** p.1 S002

**Original:** Arrays of single atoms trapped in optical tweezers and excited to Rydberg states are a promising platform for quantum simulation [1–5] and quantum information processing [6]. They combine a hyperfine qubit with demonstrated individual control and one-qubit gates with high fidelities [7–9], the possibility to scale the system to large numbers of qubits [10–12] and strong interactions. Coherent ground-Rydberg Rabi oscillations have been observed in dilute gases [13, 14], in single atoms [15–18] and in blockaded ensemble “superatoms” [19–21]. Long coherence times of ground-Rydberg Rabi oscillations are a crucial element in the context of both quantum simulation, to accurately emulate interacting systems and study their ground-state or dynamical properties [2–4, 22–24], and quantum information processing, for the implementation of two-qubit gates. Recent experimental efforts have shown an improvement in the fidelities of two-qubit gates [25, 26], but they still remain below their theoretically predicted intrinsic fidelities [27, 28], as compared to other experimental platforms such as trapped ions [29, 30] or superconducting qubits [31–33]. Part of this is due to imperfections in the coherent optical excitation of single atoms to Rydberg states.

**中文:** 由光镊俘获、并被激发到里德伯态的单原子阵列，是量子模拟 [1–5] 和量子信息处理 [6] 的有前景平台。这类系统兼具超精细能级量子比特、已经实现的单粒子控制和高保真单比特门 [7–9]、扩展至大量量子比特的潜力 [10–12]，以及强相互作用。基态—里德伯态的相干拉比振荡已经在稀薄气体 [13,14]、单原子 [15–18] 和处于阻塞状态的原子系综“超原子” [19–21] 中被观察到。较长的振荡相干时间，对于准确模拟相互作用系统、研究其基态或动力学性质的量子模拟 [2–4,22–24]，以及通过双比特门实现量子信息处理，都至关重要。近期实验虽然提高了双比特门的保真度 [25,26]，但相较于囚禁离子 [29,30] 或超导量子比特 [31–33] 等平台，其保真度仍未达到理论预测的本征水平 [27,28]。这部分归因于单原子相干光激发到里德伯态时的非理想因素。

**解读（补充）:** 这是 2018 年的研究背景，不能当作 2026 年各平台性能的排序。超精细基态量子比特与本文用于诊断的 |g⟩↔|r⟩ 两能级也应区分。

<a id="S003"></a>

**Source:** p.1 S003

**Original:** In all such experiments reported so far, one observes that the optically driven Rabi oscillations between the ground state $|g\rangle$ and the targeted Rydberg state $|r\rangle$ are damped and have a finite contrast. Figure 1 gives a typical example; similar behaviors are observed in other setups [3, 18, 21, 34, 35]. Typical $1/e$ damping times, for a 2 MHz Rabi frequency, are about 5 µs, much lower than the lifetime of Rydberg states, in the ∼200 µs range. This limits for instance the fidelity of preparation of $|r\rangle$ by a π-pulse to about 95%. The purpose of the present study is to understand quantitatively the origins of these limitations.

**中文:** 在迄今报道的这类实验中，基态 $|g\rangle$ 与目标里德伯态 $|r\rangle$ 之间的光驱动拉比振荡都会衰减，并且对比度有限。图1给出了典型例子；其他装置也有类似表现 [3,18,21,34,35]。当拉比频率为 2 MHz 时，典型的振幅 $1/e$ 衰减时间约为 5 µs，远短于约 200 µs 的里德伯态寿命。例如，这会把使用 π 脉冲制备 $|r\rangle$ 的保真度限制在约 95%。本研究的目的就是定量理解这些限制的来源。

**解读（补充）:** 5 µs 是受驱振荡包络的时间尺度，200 µs 是布居寿命；二者不是同一种相干指标。原文的约95%还涉及探测等误差，不能只由两个时间直接算出。

<a id="F001"></a>

### 图1：要解释的受阻尼拉比振荡

**Placed near:** p.1 S003

**Source:** p.1 F001 / C001

![图1：要解释的受阻尼拉比振荡](assets/fig1.png)

<a id="C001"></a>

**Original caption:** A typical Rabi oscillation between the ground state $|g\rangle$ and the Rydberg state $|r\rangle$ (with $n=62$) when all the parameters are optimized on the experiment. The solid line is a fit by a damped sine.

**中文图注:** 在实验各项参数均已优化时，基态 $|g\rangle$ 与里德伯态 $|r\rangle$（$n=62$）之间的典型拉比振荡。实线为阻尼正弦函数拟合。

**Reading note:** 先看峰值：第一个峰就低于1，说明存在读出/制备或动力学误差；再看后续峰谷间距缩小，说明存在随时间累积的衰减。阻尼正弦只是描述曲线，还没有解释机制。

<a id="S004"></a>

**Source:** p.1 S004

**Original:** As we shall see below, they arise from the combination of several small effects due to technical imperfections in the experiment. As trying to decrease one type of imperfection may actually enhance another one, it is desirable to have a detailed understanding of all the effects at play in order to reach for the best experimental trade-off. To do so we model these imperfections as simply as possible, and compare the predictions of our models with the observed behavior, sometimes by deliberately increasing the magnitude of the deleterious effects.

**中文:** 如下文所示，这些限制来自实验技术非理想因素所产生的若干小效应的共同作用。由于减小某一类误差的尝试可能反而增强另一类误差，因此必须详细理解所有相关效应，才能获得最佳实验折中。为此，我们尽可能用简单模型描述这些非理想因素，并将模型预测与观测结果比较；有时还会有意增大有害效应的强度。

**解读（补充）:** 最有说服力的部分是干预实验：主动减小单光子失谐、主动增大相位噪声，检验模型是否能预测响应，而不只是拟合一条曲线。

<a id="S005"></a>

**Source:** p.1 S005

**Original:** This article is organized as follows: after briefly recalling the characteristics of our setup, we review and quantify (i) the finite efficiencies of state preparation and detection, that give a finite contrast for the Rabi flopping, but without any damping, and (ii) the effects giving rise to damping or dephasing, among which the most significant ones are the Doppler effect, the spontaneous emission via the intermediate state used for the two-photon excitation, and the laser phase noise. Then, combining all the effects in a global simulation, we compare with experimental results and discuss possible routes towards an improvement of the fidelities.

**中文:** 本文结构如下：简要介绍装置后，我们回顾并量化两类因素：（i）态制备和探测的有限效率，它们使拉比振荡的对比度有限，但本身不造成衰减；（ii）导致衰减或退相位的效应，其中最重要的是多普勒效应、双光子激发所经中间态的自发辐射，以及激光相位噪声。最后把这些效应纳入整体模拟，与实验结果比较，并讨论提高保真度的可能途径。

**解读（补充）:** “SPAM不造成衰减”依赖其误差率在扫描时间内近似固定；若释放时间增长导致额外失原子，测量误差也可能随时间改变。

## I. 实验装置 Experimental setup

<a id="S006"></a>

**Source:** p.1–2 S006

**Original:** The geometry of our experimental setup [2] is shown in Fig. 2(a). A Rydberg excitation sequence is as follows. We first check for the presence of a single $^{87}$Rb atom in the 1 mK-deep tweezers by shinning the molasses beams during 50 ms and collecting the fluorescence photons on an EMCCD camera. The atom is then cooled from a temperature of 60 µK after imaging to about $T=30$ µK by first increasing the detuning of the molasses beam and then by adiabatic lowering of the trap depth [36]. An external magnetic field along $z$ of typically 7 G is then switched on to define the quantization axis, and, after 50 ms, we optically pump the atom into the ground state $|g\rangle=|5S_{1/2},F=2,m_F=2\rangle$.

**中文:** 实验装置 [2] 的几何布局见图2(a)。里德伯激发序列如下：首先用光学黏团光束照射 50 ms，并用 EMCCD 相机收集荧光，以确认深度为 1 mK 的光镊中存在单个 $^{87}$Rb 原子。成像后原子温度约为 60 µK；先增大黏团光束的失谐，再绝热降低阱深 [36]，可将其冷却至约 $T=30$ µK。随后沿 $z$ 方向开启通常为 7 G 的外磁场，定义量子化轴；50 ms 后通过光抽运把原子制备到基态 $|g\rangle=|5S_{1/2},F=2,m_F=2\rangle$。

**解读（补充）:** 制备、成像是毫秒尺度，拉比动力学是微秒尺度。失原子误差必须按整个实验序列计入，不能只看激发脉冲持续时间。

<a id="F002"></a>

### 图2：装置与四能级结构

**Placed near:** p.1–2 S006

**Source:** p.2 F002 / C002

![图2：装置与四能级结构](assets/fig2.png)

<a id="C002"></a>

**Original caption:** (a): The excitation setup. The tweezers has a $1/e^2$ radius of 1.1 µm, and the blue and red beams have elliptical cross-sections, with waists $(w_x,w_y)=24\times50$ µm² and $(w_x,w_z)=50\times200$ µm², respectively. (b): Relevant levels involved in the Rydberg excitation (see text).

**中文图注:** (a) 激发装置。光镊的 $1/e^2$ 半径为 1.1 µm；蓝光和红光具有椭圆截面，束腰分别为 $(w_x,w_y)=24\times50$ µm² 和 $(w_x,w_z)=50\times200$ µm²。(b) 里德伯激发涉及的相关能级，见正文。

**Reading note:** 右图中红光耦合g↔p，蓝光耦合p↔r。中间态以Γ/3返回g，以2Γ/3进入其他基态g′。这张图是四能级主方程和泄漏机制的物理依据。

<a id="S007"></a>

**Source:** p.2 S007

**Original:** We then switch off the tweezers, and illuminate the atom with our Rydberg excitation lasers for a time $\tau$. As shown in Fig. 2(b), we use a two-photon scheme (wavelengths 795 nm and 475 nm, Rabi frequencies $\Omega_r$ and $\Omega_b$, polarizations π and σ⁺) with a single-photon detuning $\Delta=2\pi\times740$ MHz from the intermediate state $|p\rangle=|5P_{1/2},F'=2,m_{F'}=2\rangle$. This results in a coherent coupling with an effective Rabi frequency $\Omega=\Omega_r\Omega_b/(2\Delta)$ between $|g\rangle$ and a single Rydberg Zeeman state $|r\rangle=|nD_{3/2},m_J=3/2\rangle$. With this choice of lasers polarizations, we avoid the off-resonant coupling to other Zeeman states, which would lead to dephasing. To vary $\Omega$, we tune $\Omega_r$ (by varying the 795 nm laser power) and keep $\Omega_b$ maximized. The latter depends on the principal quantum number and, using Autler-Townes spectroscopy [37], we measured $\Omega_b/(2\pi)=34.8(5)\times(n^\star/60)^{-3/2}$ MHz, with the effective principal quantum number $n^\star=n-\delta_0$, where $\delta_0\simeq1.35$ is the quantum defect of $^{87}$Rb $D_{3/2}$ states.

**中文:** 接下来关闭光镊，用里德伯激发激光照射原子，持续时间为 $\tau$。如图2(b)，采用双光子方案：波长为 795 nm 和 475 nm，拉比频率分别为 $\Omega_r$ 和 $\Omega_b$，偏振分别为 π 和 σ⁺；相对于中间态 $|p\rangle=|5P_{1/2},F'=2,m_{F'}=2\rangle$ 的单光子失谐为 $\Delta=2\pi\times740$ MHz。这在 $|g\rangle$ 与单个里德伯塞曼态 $|r\rangle=|nD_{3/2},m_J=3/2\rangle$ 之间形成有效拉比频率为 $\Omega=\Omega_r\Omega_b/(2\Delta)$ 的相干耦合。这样的偏振选择避免了对其他塞曼态的非共振耦合，从而避免相应退相位。改变 $\Omega$ 时，通过调整 795 nm 激光功率来改变 $\Omega_r$，并始终让 $\Omega_b$ 达到可用最大值。后者依赖主量子数；利用 Autler–Townes 光谱 [37] 测得 $\Omega_b/(2\pi)=34.8(5)\times(n^\star/60)^{-3/2}$ MHz，其中有效主量子数 $n^\star=n-\delta_0$，$\delta_0\simeq1.35$ 为 $^{87}$Rb $D_{3/2}$ 态的量子亏损。

**解读（补充）:** 下标 r/b 在 Ωr、Ωb 中表示红/蓝激光；|r⟩中的 r 表示里德伯态。34.8(5)表示34.8±0.5。有效双能级公式来自大失谐绝热消去中间态。

<a id="S008"></a>

**Source:** p.2 S008

**Original:** Finally, after this excitation time $\tau$, which takes up to a few microseconds, we switch on the tweezers again. An atom in $|g\rangle$ is recaptured with high efficiency (see below), while an atom in $|r\rangle$ is repelled by the tweezers and thus lost. We then take a second fluorescence image to check for the presence of the atom. Repeating this sequence (typically 100 to 200 times) allows us to reconstruct the recapture probability, that we denote $P_g$ as, to a first approximation, it gives the population of $|g\rangle$. The inferred Rydberg excitation probability is denoted as $P_r=1-P_g$.

**中文:** 最后，在持续至多几微秒的激发时间 $\tau$ 结束后，重新开启光镊。处于 $|g\rangle$ 的原子会以较高效率被重新俘获，而处于 $|r\rangle$ 的原子会受到光镊排斥并丢失。然后拍摄第二张荧光图像，检查原子是否仍在。将序列重复通常 100–200 次，即可重建重新俘获概率，记作 $P_g$，因为它在一级近似下给出 $|g\rangle$ 的布居。由此推断的里德伯激发概率记作 $P_r=1-P_g$。

**解读（补充）:** 直接观测量是“原子在不在”，并非里德伯布居本身。这是全文必须建立测量模型的原因。

## II. 制备与探测误差 SPAM

<a id="S009"></a>

**Source:** p.2 S009

**Original:** Even if the excitation process of an atom in $|g\rangle$ to the Rydberg state $|r\rangle$ were perfect, the measured recapture probability would not show perfectly contrasted oscillations due to state preparation and measurement errors (‘SPAM’ errors). We identify three different components: (a) the finite efficiency of the optical pumping leading to a preparation error with probability $\eta$, (b) the “false positive” errors in the Rydberg detection, as we have a probability $\varepsilon=P(r|g)$ to incorrectly infer that a ground-state atom was in $|r\rangle$ because it was lost, e.g. due to background-gas collisions, and (c) the “false negative” errors, with a probability $\varepsilon'=P(g|r)$ to recapture a Rydberg atom which has quickly decayed back to the ground-state.

**中文:** 即便把处于 $|g\rangle$ 的原子激发到里德伯态 $|r\rangle$ 的过程完全理想，态制备和测量误差（SPAM）仍会使测得的重新俘获概率无法呈现完美对比度的振荡。我们区分三种成分：（a）光抽运效率有限，导致概率为 $\eta$ 的制备错误；（b）里德伯探测中的“假阳性”，即基态原子因为背景气体碰撞等原因丢失，而以概率 $\varepsilon=P(r|g)$ 被错误推断为处于 $|r\rangle$；（c）“假阴性”，即里德伯原子迅速衰变回基态并被重新俘获，其概率为 $\varepsilon'=P(g|r)$。

**解读（补充）:** 阳性=判为里德伯态。假阳性抬高曲线谷值；假阴性压低峰值；制备失败使部分原子根本不参与目标振荡。

<a id="S010"></a>

**Source:** p.2 S010

**Original:** We denote by $\widetilde P_g$ and $\widetilde P_r$ the actual population of the states $|g\rangle$ and $|r\rangle$ due to the evolution of the system under the excitation laser, possibly in the presence of the damping and dephasing mechanisms to be discussed in Sec. III. Due to the nonzero values of $(\eta,\varepsilon,\varepsilon')$, the measured probabilities of recapture $P_g$ and of loss $P_r$ are slightly altered and become:
$$P_g=\eta(1-\varepsilon)+(1-\eta)(1-\varepsilon)[\widetilde P_g+\varepsilon'\widetilde P_r],\tag{1}$$
$$P_r=\eta\varepsilon+(1-\eta)[\varepsilon\widetilde P_g+(1-\varepsilon'+\varepsilon\varepsilon')\widetilde P_r].\tag{2}$$

**中文:** 用 $\widetilde P_g$ 和 $\widetilde P_r$ 表示系统在激发激光作用下演化得到的真实布居；演化中可能包含第三节讨论的衰减和退相位机制。由于 $(\eta,\varepsilon,\varepsilon')$ 不为零，测得的重新俘获概率 $P_g$ 和丢失概率 $P_r$ 会稍有改变：
$$P_g=\eta(1-\varepsilon)+(1-\eta)(1-\varepsilon)[\widetilde P_g+\varepsilon'\widetilde P_r],\tag{1}$$
$$P_r=\eta\varepsilon+(1-\eta)[\varepsilon\widetilde P_g+(1-\varepsilon'+\varepsilon\varepsilon')\widetilde P_r].\tag{2}$$

**解读（补充）:** 此处采用有效归一化约定：后文四能级模型里应把非里德伯的暗态也归入会被俘获的布居，即使用 1−ρrr，而不能只把ρgg代入。详见深度分析中的推导。

<a id="S011"></a>

**Source:** p.2 S011

**Original:** It implies that, even if the “real” population $\widetilde P_r$ undergoes a perfect Rabi oscillation $\widetilde P_r(t)=\sin^2(\Omega\tau/2)$, the measured one $P_r(t)$ has a finite contrast. Figure 3 illustrates the effect to lowest order in $(\varepsilon,\varepsilon',\eta)$. In principle, one can invert the above equations [38], e.g. using a maximum likelihood procedure, to correct the measured populations for these errors and recover the “real” populations, even for many qubits [3]. In our publications we however include these SPAM errors on the theoretically calculated populations when comparing with data [2, 39]. In the following, we investigate in detail the causes of those ‘SPAM’ errors.

**中文:** 这意味着，即使“真实”布居 $\widetilde P_r$ 呈现完美拉比振荡 $\widetilde P_r(t)=\sin^2(\Omega\tau/2)$，测得的 $P_r(t)$ 的对比度仍然有限。图3展示了对 $(\varepsilon,\varepsilon',\eta)$ 取最低阶近似时的影响。原则上，可以反演上述方程 [38]，例如采用最大似然方法，校正测得布居并恢复“真实”布居，甚至对多量子比特也适用 [3]。不过，我们在发表的研究中，是先把 SPAM 误差作用于理论布居，再与数据比较 [2,39]。下文将详细研究这些误差的来源。

**解读（补充）:** “向前模拟测量”通常比直接反演实验数据更稳健；反演时校准误差和统计噪声会被放大。图3是固定误差下的示意，并非时间相关退相位。

<a id="F003"></a>

### 图3：固定SPAM误差如何改变对比度

**Placed near:** p.2 S011

**Source:** p.2 F003 / C003

![图3：固定SPAM误差如何改变对比度](assets/fig3.png)

<a id="C003"></a>

**Original caption:** Effect of small but finite values of $(\varepsilon,\varepsilon',\eta)$ on the measured probability $P_r$ (solid line) assuming a perfect Rabi oscillation $\widetilde P_r$ (dashed line).

**中文图注:** 假定真实布居 $\widetilde P_r$ 为完美拉比振荡（虚线），展示较小但非零的 $(\varepsilon,\varepsilon',\eta)$ 对测量概率 $P_r$（实线）的影响。

**Reading note:** 谷底约为ε，顶部约为1−η−ε′。在固定误差近似下，波形被压缩和平移，周期不变，也不产生随时间增加的包络衰减。

<a id="S012"></a>

**Source:** p.2 S012

**Original:** a. Efficiency of optical pumping. The optical pumping into $|g\rangle$ is not entirely perfect, and we denote by $\eta$ the probability that after optical pumping, the atom is not in $|g\rangle$ but in another Zeeman or hyperfine state of $5S_{1/2}$. Measurements using microwave transitions between the two hyperfine levels of $5S_{1/2}$ allow us to estimate an upper-bound on the preparation error $\eta<0.005$.

**中文:** a. 光抽运效率。向 $|g\rangle$ 的光抽运并不完全理想。用 $\eta$ 表示抽运结束后，原子没有处于 $|g\rangle$，而处于 $5S_{1/2}$ 的其他塞曼态或超精细态的概率。利用 $5S_{1/2}$ 两个超精细能级之间的微波跃迁进行测量，可以估计制备误差的上界为 $\eta<0.005$。

**解读（补充）:** 这是小于0.5%的上界，并非精确测量值。建模时不要把上界当作无不确定度的校准常数。

<a id="S013"></a>

**Source:** p.2–3 S013

**Original:** b. Detection errors: false positives. The detection of the final state of the atom relies on its recapture, which ideally always occurs if the atom is in $|g\rangle$, and never occurs if it is in $|r\rangle$. However, there is a finite probability $\varepsilon$ to lose a ground-state atom during the sequence. A first source of errors are collisions of the single atom with the background gas, which gives a vacuum-limited lifetime of 20 s for an atom in the 1 mK deep tweezers without any cooling light. Integrated over the ≃50 ms required to perform the experiment (limited by eddy currents when switching off the external B-field), it amounts to an error rate of 0.3%. During the fluorescence imaging, when the molasses beam are let on, the single atom lifetime is reduced to 8 s while the atom temperature does not increase. This could be due to the trapped atom dynamics under illumination with cooling light [40] or to residual loading from background Rb vapor. The atom can thus leave the trap during the 50 ms fluorescence images and we estimate that this second cause of detection errors amount to 0.6%. A third reason for losing the atom comes from its displacement, due to its finite temperature $T$, when the optical tweezers is switched off during the experimental time $\tau$, as explained in Appendix A. We calculate that the probability for this event remains below 1% for $T=30$ µK and $\tau<6$ µs, such that by adding all three contributions we predict a false positive rate $\varepsilon<2\%$. When measuring it by repeating the experimental sequence described in Sec. I with the traps switched off during a time $\tau\simeq1–6$ µs but without shining the excitation beam, we indeed obtain a typical loss rate $\varepsilon\simeq1–2\%$, in good agreement with the above estimate.

**中文:** b. 探测误差：假阳性。原子末态的探测依赖重新俘获；理想情况下，$|g\rangle$ 原子总被俘获，$|r\rangle$ 原子从不被俘获。但序列中仍存在概率为 $\varepsilon$ 的基态失原子。第一种误差来源是背景气体碰撞：在阱深 1 mK、没有冷却光的光镊中，真空限制的寿命为 20 s。对完成实验所需约 50 ms（受关闭外磁场时的涡流限制）积分，误差率约为 0.3%。荧光成像时开启黏团光束，单原子寿命降至 8 s，但温度并未上升；这可能来自冷却光照射下的阱中动力学 [40]，或背景铷蒸气的残余装载。因此在 50 ms 荧光成像期间原子也可能离开阱，估计这一项误差约为 0.6%。第三种原因是，在实验时间 $\tau$ 内关闭光镊时，有限温度 $T$ 使原子发生位移，详见附录A。计算表明，当 $T=30$ µK 且 $\tau<6$ µs 时，此概率低于 1%；三项相加，预期假阳性率 $\varepsilon<2\%$。实际测量时重复第一节序列，关闭光阱约 $\tau=1–6$ µs，但不开激发光，得到典型丢失率 $\varepsilon\simeq1–2\%$，与上述估计符合良好。

**解读（补充）:** 最直接的空白对照：不激发里德伯态，仍然丢失的部分就是假阳性背景。0.3%、0.6%均是近似预算，不适合过度解读末位数字。

<a id="S014"></a>

**Source:** p.3 S014

**Original:** c. Detection errors: false negatives. Conversely, an atom that has been excited to $|r\rangle$ has a small but nonzero probability to be recaptured as it can decay back to the trapped ground state before having been expelled from the trapping region. An atom in $|r\rangle$ is repelled by the optical tweezers due to the ponderomotive force (see Appendix A). The effect is well captured by a measured characteristic time $t_{\rm recap}=10$ µs during which a Rydberg atom stays in the trapping region. The probability of false negative $\varepsilon'=P(g|r)$ is then directly linked to the rate $\Gamma_R$ at which a Rydberg state decays to the ground-state (via low-lying excited states), which scales with the principal quantum number as $n^{-3}$. For $n>50$, $t_{\rm recap}$ is much shorter than the inverse decay rate $\Gamma_R^{-1}>100$ µs and we can approximate $\varepsilon'$ by $\Gamma_Rt_{\rm recap}$ (Fig. 4, solid black curve). For lower $n$, the approximation is not valid anymore and $\varepsilon'$ is given by Eq. (A1) (solid red curve). We measure the detection error by (i) exciting the atom to $|r\rangle$ with probability $\widetilde P_r$, (ii) pushing out, with unit efficiency, atoms still in $|g\rangle$ [41], and (iii) observing the presence or absence of the atom, which effectively measures $\varepsilon'\widetilde P_r$. Together with the measurement of $P_r$ and Eq. (2), we extract the real Rydberg fraction $\widetilde P_r$ and the false detection error rate $\varepsilon'$. The results obtained for Rydberg states ranging from $n=20$ to 90 (disks) show the expected $n^{-3}$-scaling and are in quantitative agreement with our model. In our experiments, we use $n>50$ Rydberg state and the false negative rate is limited to $\varepsilon'<0.05$. This error becomes more severe with tweezers schemes also trapping Rydberg states as proposed in [42]. To improve this detection method, one could consider, e.g, ionizing the Rydberg atoms by applying a strong electric field.

**中文:** c. 探测误差：假阴性。反过来，已被激发到 $|r\rangle$ 的原子也可能在离开俘获区域前衰变回可被束缚的基态，因此有一个虽小却非零的概率被重新俘获。$|r\rangle$ 原子受到光镊产生的有质动力排斥（见附录A）。这一过程可用测得的特征时间 $t_{\rm recap}=10$ µs 描述，它表征里德伯原子停留在俘获区域的时间。因此，假阴性概率 $\varepsilon'=P(g|r)$ 直接关联于里德伯态经低激发态衰变回基态的速率 $\Gamma_R$，后者约按 $n^{-3}$ 缩放。对于 $n>50$，$t_{\rm recap}$ 远小于 $\Gamma_R^{-1}>100$ µs，因此可近似 $\varepsilon'\simeq\Gamma_Rt_{\rm recap}$（图4黑实线）。更低的 $n$ 不再满足此近似，需要式(A1)（红实线）。测量步骤是：（i）以概率 $\widetilde P_r$ 激发原子；（ii）近乎单位效率地推出仍处于 $|g\rangle$ 的原子 [41]；（iii）观察原子存在与否，实际测得 $\varepsilon'\widetilde P_r$。结合 $P_r$ 的测量和式(2)，可求出真实里德伯比例和假阴性率。对 $n=20–90$ 的测量（圆点）展示出预期的 $n^{-3}$ 标度，并与模型定量一致。实验使用 $n>50$ 的态，假阴性率限制在 $\varepsilon'<0.05$。对于也能俘获里德伯态的光镊方案 [42]，这种误差会更严重。改进探测时可以考虑施加强电场将里德伯原子电离等方法。

**解读（补充）:** 10 µs 更严格地说是重新俘获概率曲线的面积，而不是确定的逃逸时刻。该探测方案反而需要反俘获：让里德伯原子在衰变前尽快离开。

<a id="F004"></a>

### 图4：假阴性与里德伯寿命标度

**Placed near:** p.3 S014

**Source:** p.3 F004 / C004

![图4：假阴性与里德伯寿命标度](assets/fig4.png)

<a id="C004"></a>

**Original caption:** Detection errors $\varepsilon'$ caused by the finite Rydberg state lifetime. Black solid line: $\Gamma_Rt_{\rm recap}$. Red solid line: Eq. (A1). The red dashed line takes into account the 4 µs push-out time to remove atoms in $|g\rangle$, see Appendix A.

**中文图注:** 里德伯态有限寿命造成的探测误差 $\varepsilon'$。黑实线为 $\Gamma_Rt_{\rm recap}$，红实线为式(A1)。红虚线还计入了移除 $|g\rangle$ 原子所需的 4 µs 推出时间，见附录A。

**Reading note:** 横轴实际标为有效主量子数n⋆；不要把图中拟合的横轴与正文简写n完全混同。低n端近似失效，4 µs推出过程也不能忽略；高n端近似和完整模型接近。

## III.A 多普勒效应 Doppler effect

<a id="S015"></a>

**Source:** p.3 S015

**Original:** We now turn to effects that lead to a decreasing amplitude of the Rabi oscillation when the excitation time $\tau$ increases.

**中文:** 现在转向那些使拉比振荡振幅随激发时间 $\tau$ 增加而减小的效应。

**解读（补充）:** 从固定读出映射，转入真正改变时间演化的动力学误差。

<a id="S016"></a>

**Source:** p.3 S016

**Original:** The first contribution to damping is the Doppler effect. In our setup (Fig. 2(a)), the two excitation lasers with wavevectors $\mathbf k_r$ and $\mathbf k_b$ are orthogonal to each other, resulting in an effective wavevector of magnitude $k_{\rm eff}\simeq1.5\times10^7$ m⁻¹. A temperature $T=30$ µK corresponds to a one-dimensional r.m.s. velocity spread $\Delta v=\sqrt{k_BT/m}\simeq50$ mm/s. This means that for each realization of the experiment, the detuning of the excitation laser seen by the atom is a random variable with a centered Gaussian probability distribution of standard deviation $k_{\rm eff}\Delta v\sim2\pi\times120$ kHz. Figure 5 shows the calculated influence of the Doppler effect for various Rabi frequencies $\Omega/(2\pi)$. One can see that below 1 MHz, the Doppler effect is a very significant source of dephasing, while from 1 MHz up the effect is hardly noticeable.

**中文:** 第一种衰减来源是多普勒效应。在装置中（图2(a)），两束激发光的波矢 $\mathbf k_r$ 和 $\mathbf k_b$ 相互正交，有效波矢的模约为 $k_{\rm eff}\simeq1.5\times10^7$ m⁻¹。$T=30$ µK 对应一维均方根速度展宽 $\Delta v=\sqrt{k_BT/m}\simeq50$ mm/s。因此，每次实验中原子所见的激发激光失谐都是随机变量，服从零均值高斯分布，标准差为 $k_{\rm eff}\Delta v\sim2\pi\times120$ kHz。图5计算了不同拉比频率 $\Omega/(2\pi)$ 下多普勒效应的影响。可以看到，低于 1 MHz 时，多普勒效应是十分显著的退相位来源；1 MHz 及以上时，在所示条件下影响已不明显。

**解读（补充）:** 对正交的795/475 nm两束光，波矢模合成约为1.54×10⁷ m⁻¹，与正文近似一致。使用原文约50 mm/s估算σν≈120 kHz。强驱动降低相对失谐影响，并不代表热运动消失。

<a id="F005"></a>

### 图5：增强驱动可以减轻多普勒影响

**Placed near:** p.3 S016

**Source:** p.3 F005 / C005

![图5：增强驱动可以减轻多普勒影响](assets/fig5.png)

<a id="C005"></a>

**Original caption:** Influence of the Doppler effect on the Rabi oscillations, for a temperature $T=30$ µK and Rabi frequencies $\Omega/(2\pi)$ of 250 kHz (a), 500 kHz (b), 1 MHz (c), and 2 MHz (d).

**中文图注:** 温度 $T=30$ µK 时，多普勒效应对拉比振荡的影响。拉比频率 $\Omega/(2\pi)$ 分别为：(a) 250 kHz；(b) 500 kHz；(c) 1 MHz；(d) 2 MHz。

**Reading note:** 四幅图的横轴范围不同；作者主要在相近振荡周期数下比较。不可只按相同像素位置比较经过的绝对时间。图中只包含多普勒效应，不含SPAM或其他散射。

<a id="S017"></a>

**Source:** p.3–4 S017

**Original:** If we exclude more technically demanding ways to substantially decrease the Doppler effect, e.g. by using three-photon excitation [43] or reducing the temperature by Raman cooling [44, 45], the above results seem to indicate that one should use high Rabi frequencies. However this is not the case, because a competing effect arises, namely spontaneous emission via the intermediate $5P_{1/2}$ state.

**中文:** 若暂不考虑技术要求更高的多普勒抑制方法，例如三光子激发 [43] 或用拉曼冷却降低温度 [44,45]，上述结果似乎建议采用更高的拉比频率。然而不能据此直接得出结论，因为还存在一种竞争效应：经中间态 $5P_{1/2}$ 的自发辐射。

**解读（补充）:** 扫描Ω时作者只增大红光功率、保持蓝光耦合与失谐固定；“更快导致更多散射”依赖这一约束，不能推广到所有增大Ω的方法。

## III.B 中间态自发辐射 Spontaneous emission

<a id="S018"></a>

**Source:** p.4 S018

**Original:** Although the intermediate state detuning $\Delta$ is large compared to $\Omega_{r,b}$, there is still a small probability for the atom to be in the intermediate state $|p\rangle$, which has a natural linewidth $\Gamma\simeq2\pi\times6$ MHz. From $|p\rangle$, the atom decays back to $|g\rangle$ with a probability 1/3, and to the other sublevels of $5S_{1/2}$ with a probability 2/3.

**中文:** 虽然中间态失谐 $\Delta$ 远大于 $\Omega_{r,b}$，原子仍有小概率占据中间态 $|p\rangle$，其自然线宽为 $\Gamma\simeq2\pi\times6$ MHz。原子从 $|p\rangle$ 以 1/3 的概率衰变回 $|g\rangle$，以 2/3 的概率衰变至 $5S_{1/2}$ 的其他子能级。

**解读（补充）:** 中间态“虚占据很小”不等于散射可忽略，因为其衰变很快。光子散射也会破坏相干性；并非只有离开计算空间才算误差。

<a id="S019"></a>

**Source:** p.4 S019

**Original:** To take into account this spontaneous emission in the simplest way, we use a 4-level model for the atoms [17], with the states $|g\rangle$, $|r\rangle$, $|p\rangle$ and an extra state $|g'\rangle$ which accounts for all the ground-state sublevels, other than $|g\rangle$, to which the atom can decay from $|p\rangle$ (see Figure 2b). We solve the optical Bloch equations (OBEs) for the density matrix $\rho$:
$$\frac{d\rho}{dt}=\frac{1}{i\hbar}[H,\rho]+\mathcal L[\rho].\tag{3}$$
where the Hamiltonian reads, in the rotating wave approximation,
$$H=\frac{\Omega_r}{2}(|g\rangle\langle p|+|p\rangle\langle g|)+\frac{\Omega_b}{2}(|p\rangle\langle r|+|r\rangle\langle p|)\tag{4}$$
$$\qquad-\Delta|p\rangle\langle p|-\delta|r\rangle\langle r|.\tag{5}$$
Here $\delta$ is the (small) detuning from the two-photon resonance condition. The dissipator has the Lindblad form:
$$\mathcal L[\rho]=\sum_{i=g,g'}\frac{\Gamma_i}{2}(2|i\rangle\langle p|\rho|p\rangle\langle i|-|p\rangle\langle p|\rho-\rho|p\rangle\langle p|),\tag{6}$$
with $\Gamma_g=\Gamma/3$ and $\Gamma_{g'}=2\Gamma/3$. Here, decay of $|r\rangle$ is neglected (see Sec. III D). The recapture probability is then $1-\rho_{rr}$.

**中文:** 为了以最简单的方式纳入这一自发辐射，我们采用四能级原子模型 [17]：包含 $|g\rangle$、$|r\rangle$、$|p\rangle$，以及额外状态 $|g'\rangle$。后者汇总代表从 $|p\rangle$ 衰变可到达的、除 $|g\rangle$ 以外的所有基态子能级（见图2(b)）。求解密度矩阵 $\rho$ 的光学布洛赫方程：
$$\frac{d\rho}{dt}=\frac{1}{i\hbar}[H,\rho]+\mathcal L[\rho].\tag{3}$$
旋波近似下，哈密顿量写为：
$$H=\frac{\Omega_r}{2}(|g\rangle\langle p|+|p\rangle\langle g|)+\frac{\Omega_b}{2}(|p\rangle\langle r|+|r\rangle\langle p|)\tag{4}$$
$$\qquad-\Delta|p\rangle\langle p|-\delta|r\rangle\langle r|.\tag{5}$$
这里 $\delta$ 是偏离双光子共振条件的较小失谐。耗散项采用 Lindblad 形式：
$$\mathcal L[\rho]=\sum_{i=g,g'}\frac{\Gamma_i}{2}(2|i\rangle\langle p|\rho|p\rangle\langle i|-|p\rangle\langle p|\rho-\rho|p\rangle\langle p|),\tag{6}$$
其中 $\Gamma_g=\Gamma/3$、$\Gamma_{g'}=2\Gamma/3$。此处忽略 $|r\rangle$ 的衰变（见 III.D 节）。此时重新俘获概率为 $1-\rho_{rr}$。

**解读（补充）:** 原文式(4–5)省略了能量单位所需的ℏ：规范写法是将右端定义为H/ℏ，或者给所有频率项乘ℏ。此处忠实保留原式，复现时必须统一单位。|g′⟩是泄漏汇：仍会被探测为“在阱中”，但不能再参与目标激发。

<a id="S020"></a>

**Source:** p.4 S020

**Original:** Figure 6(a,b) shows the results of such simulations for the values of $\Omega_b$ and $\Delta$ that we generally use. The two-photon detuning $\delta$ was adjusted to compensate for the light-shifts $(\Omega_r^2-\Omega_b^2)/(4\Delta)$. When increasing $\Omega_r$ we observe a stronger and stronger damping, which also shows a characteristic asymmetry: the successive maxima of $P_r$ become significantly smaller, while the minima remain quite close to zero. This is simple to understand: spontaneous emission via $|p\rangle$ slowly optically pumps the atoms into the dark state $|g'\rangle$, and these atoms will be detected as ground-state atoms, even though, not being any more in $|g\rangle$, they have no possibility of being excited to $|r\rangle$.

**中文:** 图6(a,b)展示了在通常使用的 $\Omega_b$ 和 $\Delta$ 下的模拟结果。调整双光子失谐 $\delta$，补偿差分光移 $(\Omega_r^2-\Omega_b^2)/(4\Delta)$。随着 $\Omega_r$ 增大，衰减越来越强，并呈现特征性不对称：$P_r$ 的连续峰值明显减小，而谷值仍接近零。原因是，经 $|p\rangle$ 的自发辐射会逐渐把原子光抽运到暗态 $|g'\rangle$；这些原子会被探测成基态原子，但由于不再位于 $|g\rangle$，已经无法被激发到 $|r\rangle$。

**解读（补充）:** 区分衰减形状：退相位通常使曲线向中间值收拢，暗态泄漏则不断移除参与振荡的原子，使峰值下压、谷值仍低。不过单条曲线的形状仍不足以唯一确定误差机制。

<a id="S021"></a>

**Source:** p.4 S021

**Original:** In Fig. 6(c,d) we compare the prediction of the simulation to experimental data where we reduced $\Delta$ to enhance on purpose the effects of spontaneous emission. We get a good agreement (without adjustable parameters), giving confidence in the simple model we use. We note that the problem of spontaneous emission from an intermediate state is avoided when using a direct single-photon excitation scheme [18] or minimized when choosing a higher intermediate state with smaller natural linewidth (for instance, when using an “inverted” two photon scheme as in [3], the linewidth of the intermediate $6P_{1/2}$ state is only 1.3 MHz).

**中文:** 图6(c,d)把模拟预测与实验数据比较；实验中主动减小 $\Delta$，有意增强自发辐射的影响。没有可调参数的模型与实验符合良好，支持所用简单模型。直接单光子激发方案 [18] 可以避免中间态自发辐射的问题；选用自然线宽较小的更高中间态也能减小此效应，例如文献 [3] 中“倒置”双光子方案的中间态 $6P_{1/2}$，其线宽仅为 1.3 MHz。

**解读（补充）:** 此处原文写6P₁/₂，而第IV节写6P₃/₂；保留版本原貌并标注不一致。不能把两个精细结构态默认为同一态。

<a id="F006"></a>

### 图6：中间态散射导致不对称振荡衰减

**Placed near:** p.4 S021

**Source:** p.4 F006 / C006

![图6：中间态散射导致不对称振荡衰减](assets/fig6.png)

<a id="C006"></a>

**Original caption:** Influence of the spontaneous emission from $|p\rangle$. (a-b): Calculated Rabi oscillation obtained by solving the OBE’s for $\Delta=2\pi\times740$ MHz, $\Omega_b=2\pi\times30$ MHz, and $\Omega_r/(2\pi)=30$ MHz (a) and 100 MHz (b). (c-d): Comparison between the simulation and experimental data (with $n=61$), for fixed $\Omega_b=2\pi\times35$ MHz and $\Omega_r=2\pi\times210$ MHz, but for decreasing values of the intermediate state detuning: (c), $\Delta=2\pi\times740$ MHz, (d): $\Delta=2\pi\times477$ MHz.

**中文图注:** 中间态 $|p\rangle$ 自发辐射的影响。(a,b) 解光学布洛赫方程得到的拉比振荡，取 $\Delta=2\pi\times740$ MHz、$\Omega_b=2\pi\times30$ MHz；$\Omega_r/(2\pi)$ 在(a)中为30 MHz，在(b)中为100 MHz。(c,d) 对 $n=61$，比较模拟和实验：固定 $\Omega_b=2\pi\times35$ MHz、$\Omega_r=2\pi\times210$ MHz，但减小中间态失谐；(c) $\Delta=2\pi\times740$ MHz，(d) $\Delta=2\pi\times477$ MHz。

**Reading note:** 上排隔离模型机制，下排用主动减小失谐的实验检验。特别观察“峰值降低、谷值仍接近零”，对应逐步泄漏到不再被激发的g′态。

## III.C 激光相位噪声 Laser phase noise

<a id="S022"></a>

**Source:** p.4 S022

**Original:** Another important effect giving rise to damping of the oscillations is the fact that the excitation lasers have finite phase noise. We use two extended-cavity diode lasers (ECDLs), one at 795 nm, and one at 950 nm which is amplified in a tapered amplifier and frequency-doubled in a resonant cavity. Both ECDLs are locked using the Pound-Drever-Hall (PDH) technique on a high-finesse ultra-stable ULE cavity ($\mathcal F\sim20,000$ for both wavelengths). Their phases $\varphi_i(t)$ ($i=795,950$) are random processes with a power spectral density $S_{\varphi_i}(f)$, where $f$ denotes the Fourier frequency. Measuring $S_{\varphi_i}(f)$ directly is not an easy task, but we obtain a reasonable estimate of $S_{\varphi_i}(f)$ for Fourier frequencies $f$ above acoustic frequencies, where the cavity noise is negligible, by analyzing the in-loop PDH error signal with an RF spectrum analyzer: the noise spectral density of the PDH error signal voltage allows to retrieve $S_{\varphi_i}(f)$, knowing the slope of the PDH error signal at the lock point and taking into account the storage time of light in the cavity which causes a roll-off of the cavity response to frequency fluctuations (see e.g. [46], page 17).

**中文:** 另一种使振荡衰减的重要因素，是激发激光存在相位噪声。我们使用两台外腔半导体激光器（ECDL）：一台波长为 795 nm，另一台为 950 nm，后者经过锥形放大器放大，并在共振腔中倍频。两台 ECDL 都用 Pound–Drever–Hall（PDH）技术锁定在高精细度、超稳定的超低膨胀（ULE）腔上，两个波长的腔精细度均约为 20,000。激光相位 $\varphi_i(t)$（$i=795,950$）是随机过程，其功率谱密度为 $S_{\varphi_i}(f)$，$f$ 表示傅里叶频率。直接测量相位噪声谱并不容易；在高于声学频段、腔噪声可忽略的频率范围，可以用射频频谱分析仪分析环内 PDH 误差信号，得到合理估计。已知锁定点处误差信号的斜率，并计入腔内光储存时间导致的频率响应滚降后，就能从误差电压噪声谱恢复 $S_{\varphi_i}(f)$（例如见 [46] 第17页）。

**解读（补充）:** 环内噪声估计依赖鉴频斜率、腔传递函数和腔噪声假设。作者用人为加噪声的原子响应作独立检验；现代复现还可增加环外拍频，排查环内噪声压低。

<a id="S023"></a>

**Source:** p.4–5 S023

**Original:** Figure 7(a) shows the spectral density of frequency noise $S_{\nu_i}(f)$, which is related to the phase noise spectral density by $S_{\nu_i}(f)=f^2S_{\varphi_i}(f)$ [47]. The solid lines represent the typical frequency noise measured when operating the experiment. We observe a broad maximum of noise around 1 MHz, due to the limited feedback loop bandwidth, which implies that phase noise will have the highest detrimental effects for Rabi frequencies $\Omega/(2\pi)$ around this value (phase fluctuations at $2\pi f\ll\Omega$ are seen as a constant phase by the atoms and do not have any influence, while high-frequency ones are averaged out during the evolution of the atom, resulting in very little dephasing).

**中文:** 图7(a)给出了频率噪声功率谱密度 $S_{\nu_i}(f)$，它与相位噪声谱的关系为 $S_{\nu_i}(f)=f^2S_{\varphi_i}(f)$ [47]。实线是实验正常运行时测得的典型频率噪声。受反馈环路带宽有限的影响，约 1 MHz 处出现一个宽噪声峰；因此当拉比频率 $\Omega/(2\pi)$ 接近这一数值时，相位噪声危害最大。对于 $2\pi f\ll\Omega$ 的相位变化，原子近似看到一个恒定相位，不会影响这里的布居振荡；很高频的变化则在原子演化中被平均掉，因此导致的退相位很小。

**解读（补充）:** 低频相位“无影响”只适用于从能量本征态出发、观察单段驱动的布居；Ramsey相位、多脉冲门和相对相位并非普遍不敏感。Sν=f²Sφ成立于ν以Hz、φ以rad、f以Hz的约定。

<a id="S024"></a>

**Source:** p.5 S024

**Original:** In order to assess quantitatively the influence of laser phase noise, rather than calculating analytically a sensitivity function [48], we perform a direct simulation of the dynamics of the atom in the presence of phase-fluctuating Rabi frequencies of the red and blue lasers. We first draw, for $i\in\{795,950\}$ a realization $\varphi_i(t)$ of a random process with the appropriate, experimentally measured spectral noise density $S_{\varphi_i}(f)$ (see e.g. [49], page 65). We then numerically solve the appropriate dynamical equations (either the Schrödinger equation, either the OBEs) with Rabi frequencies $\Omega(t)=\Omega_0\exp(i\varphi(t))$ for both the red and the blue lasers [50], and average over typically 100 realizations of the phase noise. In Fig. 7(b), we show all individual realizations (thin red lines) and their average (solid black line) for the typical frequency noise spectra, assuming no other damping process, with a global Rabi frequency of 1 MHz and observe a slow damping of the oscillation. The influence of the phase noise is better seen when increasing it on purpose in the 950 nm laser, by applying too much gain in the feedback loop, as shown in Fig. 7(a) in dashed line. In these conditions, the experimental Rabi oscillation damping is increased [disks in Fig. 7(c)]. The agreement between this experiment and the parameter-free simulation validates our estimate of the phase noise and its modeling.

**中文:** 为定量评估激光相位噪声的影响，我们没有解析计算灵敏度函数 [48]，而是直接模拟红、蓝激光拉比耦合具有相位涨落时的原子动力学。首先，对于 $i\in\{795,950\}$，根据实验测得的噪声谱密度 $S_{\varphi_i}(f)$，抽样生成随机过程的一条实现 $\varphi_i(t)$（例如见 [49] 第65页）。随后对两束激光采用 $\Omega(t)=\Omega_0\exp(i\varphi(t))$ [50]，数值求解相应的薛定谔方程或光学布洛赫方程，并通常对 100 次相位噪声实现取平均。图7(b)在不考虑其他衰减、总拉比频率为 1 MHz 时，展示典型噪声谱下所有单次实现（红细线）与平均值（黑实线），可以看到振荡缓慢衰减。通过给反馈环路施加过大的增益，有意增强 950 nm 激光噪声，可更清楚地看出相位噪声效应，见图7(a)虚线。此时实验振荡衰减更强，见图7(c)圆点。实验与无可调参数模拟的一致性，支持相位噪声估计及其建模。

**解读（补充）:** 倍频必须计入φ475=2φ950，对应相位谱放大4倍（注[50]）。若两束激光相关，还需要交叉谱；原文的独立抽样不能涵盖任意相关噪声。

<a id="F007"></a>

### 图7：噪声谱、随机轨迹与加噪声检验

**Placed near:** p.5 S024

**Source:** p.5 F007 / C007

![图7：噪声谱、随机轨迹与加噪声检验](assets/fig7.png)

<a id="C007"></a>

**Original caption:** Influence of laser phase noise. (a): Estimated spectral density $S_\nu(f)$ of the frequency noise of the 795 nm (red) and 950 nm laser (blue). Solid lines: usual noise, dashed line: enhanced noise (see text). (b): Simulated Rabi oscillation in the presence of usual phase noise. Many Rabi oscillations (thin lines), each for a given realization of the random processes $\varphi_i(t)$, are averaged (thick black line). (c): With intentional extra noise added in the 950 nm laser the damping is increased, and the simulation compares well with the experimentally observed Rabi oscillation on $n=54$ (red circles).

**中文图注:** 激光相位噪声的影响。(a) 795 nm（红色）和 950 nm（蓝色）激光频率噪声谱密度 $S_\nu(f)$ 的估计。实线为通常噪声，虚线为增强后的噪声，见正文。(b) 通常相位噪声下的模拟拉比振荡。每一条细线对应随机过程 $\varphi_i(t)$ 的一次实现，对它们平均得到黑色粗线。(c) 有意向 950 nm 激光加入额外噪声后，衰减增加；模拟与在 $n=54$ 上测得的拉比振荡（红圆点）符合良好。

**Reading note:** (b)的单次轨迹仍可保持较大的振荡，但不同轨迹相位逐渐散开，平均后衰减；这与每次实验都发生不可逆散射不同。(a)显示的是950 nm基频，驱动原子的475 nm相位噪声需要计入倍频系数。

## III.D 其他效应 Other possible effects

<a id="S025"></a>

**Source:** p.5 S025

**Original:** Several other effects can in principle contribute to damping and dephasing of the Rabi oscillations. First, the Rydberg states have a finite lifetime due to spontaneous emission leading to decay to low-lying excited states and to black-body radiation transferring the atom to close-by Rydberg states [51]. The latter has been shown to be detrimental to Rydberg-dressing experiments with many particles [52, 53]. We have solved the OBEs with and without including the finite lifetime of Rydberg states $n>50$ and observed no significant differences on the timescale of a few microseconds for the single-atom Rabi oscillation. Thus, so far, this finite lifetime is not a limitation in our setup.

**中文:** 原则上，还有其他效应会使拉比振荡衰减和退相位。首先，里德伯态寿命有限：自发辐射使其衰变到低激发态，黑体辐射则把原子转移到相邻里德伯态 [51]。后者已被证明会损害多粒子里德伯缀饰实验 [52,53]。我们比较了光学布洛赫方程在计入和不计入 $n>50$ 里德伯态有限寿命时的结果，发现在几微秒的单原子拉比振荡时间尺度上没有显著差异。因此，到目前为止，有限寿命尚不是我们装置中的限制因素。

**解读（补充）:** “不限制”是相对于当时更大的其他误差以及微秒窗口而言，不表示寿命对更高保真门无关；也不适用于多体污染里德伯态累积。

<a id="S026"></a>

**Source:** p.5 S026

**Original:** If the excitation beams are not perfectly centered on the trap position, the atom sits on a spatial gradient of Rabi frequency and light-shift, and thus its random thermal motion from shot to shot gives rise to dephasing. We have checked that for our experimental parameters, this effect should be negligible unless the excitation beams are strongly misaligned. Another dephasing mechanism is the shot-to-shot variation in the pulse areas of the excitation beams. We have estimated the relative fluctuations of the intensity of the pulses to be below 0.2% rms, which does not lead to any measurable dephasing over our experimental timescales.

**中文:** 如果激发光束没有准确对准阱中心，原子会处在拉比频率和光移的空间梯度上，因此不同实验轮次的随机热运动会导致退相位。我们检查表明，在本实验参数下，除非光束严重失准，否则该效应可以忽略。另一种机制是激发脉冲面积在各轮次间变化。估计脉冲强度的相对均方根涨落低于 0.2%，在本实验时间尺度内不会造成可测的退相位。

**解读（补充）:** 功率稳定与空间均匀性是不同问题。单点实验中的可忽略效应，在大阵列中可能变成主导误差。

<a id="S027"></a>

**Source:** p.5 S027

**Original:** Finally, stray transverse electric fields leading to mixing between different Zeeman sublevels of the targeted Rydberg state could lead to a degradation of the Rabi oscillation, as $|g\rangle$ would be coupled to several Rydberg states with different coupling strengths. However, using eight independent electrodes under vacuum, we zero out the electric field to better than $|\mathbf E|<5$ mV/cm by performing Stark spectroscopy on high-$n$ Rydberg states (typically $n\sim100$). For such low values of $E$, the expected effect of stray fields is negligible.

**中文:** 最后，横向杂散电场会混合目标里德伯态的不同塞曼子能级，使 $|g\rangle$ 以不同强度耦合到多个里德伯态，从而降低拉比振荡质量。不过，我们利用真空腔内八个独立电极，对高 $n$ 里德伯态（通常 $n\sim100$）进行斯塔克光谱测量，把残余电场补偿到 $|\mathbf E|<5$ mV/cm。在如此低的电场下，预计杂散场影响可忽略。

**解读（补充）:** 高n态对电场更敏感，适合用作原位电场探针。这是通过独立校准排除替代解释，而不是从拉比曲线中拟合电场。

## IV. 综合模型与改进 Combining all effects

<a id="S028"></a>

**Source:** p.5–6 S028

**Original:** Having developed a quantitative modeling of each of the experimentally relevant imperfections listed above, we can now include them all in a global simulation. All parameters (Rabi frequencies of the red and blue lasers, detuning $\Delta$, SPAM errors $(\eta,\varepsilon,\varepsilon')$, atomic temperature $T$, spectral density of the phase noise of lasers...) are given their independently measured values. We draw fluctuating parameters according to their respective distributions, integrate the OBEs with these parameters, and then average over typically 600 realizations. Figure 8(a) shows a comparison between an experimental Rabi oscillation (for $\Omega/(2\pi)=4.8$ MHz, disks) and a parameter-free simulation (solid line) including all effects detailed in this work. The fair agreement between data and simulation allows us to explore, using our numerical simulation, how varying experimental parameters affects the coherence of the Rabi oscillation.

**中文:** 在分别建立上述实验非理想因素的定量模型后，现在可以将它们全部纳入整体模拟。所有参数——红、蓝激光的拉比频率、失谐 $\Delta$、SPAM 误差 $(\eta,\varepsilon,\varepsilon')$、原子温度 $T$、激光相位噪声谱等——都采用独立测量值。按各自分布抽样涨落参数，用这些参数积分光学布洛赫方程，然后通常对 600 次实现取平均。图8(a)比较了 $\Omega/(2\pi)=4.8$ MHz 时的实验振荡（圆点）与包含本文所有效应、无可调参数的模拟（实线）。数据与模拟较好的符合，使我们能够用数值模型研究改变实验参数如何影响拉比振荡相干性。

**解读（补充）:** “parameter-free”表示不为这条曲线额外拟合自由参数，不是模型不需要输入参数。600次蒙特卡洛平均的标准误也不包含全部校准系统误差。

<a id="S029"></a>

**Source:** p.6 S029

**Original:** As an example, we show in Fig. 8(b) how the different effects depend on the Rabi frequency $\Omega$. The simulations are performed for a fixed Rabi frequency of the blue laser $\Omega_b/(2\pi)=35$ MHz (typical for $n\sim60$) and a varying red laser Rabi frequency $\Omega_r$. To characterize the damping of the Rabi oscillation, we extract from the simulations the oscillation amplitude during the fifth half-period [gray shading in Fig. 8(a)]. When including all effects in the simulation (red solid line), we observe that the damping is minimized for $\Omega/(2\pi)\approx2$ MHz. For $\Omega/(2\pi)<0.7$ MHz, the Doppler effect (dash-dotted line) is the dominant source of damping. The phase noise influence (dotted line) peaks at $\Omega/(2\pi)=1$ MHz as predicted from its broad maximum seen in Fig. 7(a). The detrimental effect of spontaneous emission (dashed line) is minimized when $\Omega_r=\Omega_b$, giving $\Omega/(2\pi)=0.8$ MHz for our current parameters.

**中文:** 作为示例，图8(b)展示不同效应随拉比频率 $\Omega$ 的变化。模拟中蓝光拉比频率固定为 $\Omega_b/(2\pi)=35$ MHz（$n\sim60$ 时的典型值），仅改变红光拉比频率 $\Omega_r$。为表征振荡衰减，从模拟提取第五个半周期内的振荡幅度，见图8(a)灰色区域。把所有效应计入后（红实线），发现 $\Omega/(2\pi)\approx2$ MHz 时衰减最小。低于 0.7 MHz 时，多普勒效应（点划线）主导。相位噪声的影响（点线）在 1 MHz 附近达到最大，与图7(a)宽噪声峰的预期相符。自发辐射的有害影响（虚线）在 $\Omega_r=\Omega_b$ 时最小；对当前参数，这对应 $\Omega/(2\pi)=0.8$ MHz。

**解读（补充）:** 2 MHz最优是本装置、本噪声谱、固定蓝光功率和第五半周期指标下的结果。它不是普遍最优门速率，也不是π脉冲或平均门保真度的直接优化结果。

<a id="F008"></a>

### 图8：误差综合与受约束的最优驱动频率

**Placed near:** p.6 S029

**Source:** p.6 F008 / C008

![图8：误差综合与受约束的最优驱动频率](assets/fig8.png)

<a id="C008"></a>

**Original caption:** Including all effects in the simulation. (a) Rabi oscillation (with $n=61$) at $\Omega/(2\pi)=4.8$ MHz with the red solid line showing the result of a parameter-free simulation. The gray-shaded area shows the time window used in panel (b) to quantify the damping (see text). (b) Influence of the Rabi frequency $\Omega$ (varied by changing only $\Omega_r$, with $\Omega_b/(2\pi)=35$ MHz and $\Delta=740$ MHz) on the Rabi oscillation damping. Simulations are done with typical experimental parameters (see text) for each individual source of damping: Doppler effect (dash-dotted line), spontaneous emission (dashed line), laser phase noise (dotted line) and combining all of them (solid black line) and by adding the SPAM errors (solid red line). The shading on the latter curve corresponds to s.e.m. of the Monte-Carlo simulation with 600 runs.

**中文图注:** 把所有效应纳入模拟。(a) $n=61$、$\Omega/(2\pi)=4.8$ MHz 时的拉比振荡，红实线表示无可调参数模拟。灰色区域是在(b)中用于量化衰减的时间窗口，见正文。(b) 拉比频率对振荡衰减的影响：仅改变 $\Omega_r$，固定 $\Omega_b/(2\pi)=35$ MHz，图注原写 $\Delta=740$ MHz。各项模拟采用典型实验参数：多普勒效应（点划线）、自发辐射（虚线）、激光相位噪声（点线）、三者合并（黑实线），以及再加入 SPAM 误差（红实线）。最后一条曲线的阴影为 600 次蒙特卡洛实现的均值标准误。

**Reading note:** 纵轴是第五个半周期的振荡幅度，不是平均门保真度。图注的Δ=740 MHz缺少与正文角频率约定相应的2π；复现应使用Δ/(2π)=740 MHz。不同效应的百分比一般不能简单相加，综合曲线来自同一动力学模型。

<a id="S030"></a>

**Source:** p.6 S030

**Original:** One could possibly improve the coherence by increasing the power or decreasing the size of the blue beam, thus increasing $\Omega_{\rm blue}$, which would allow, for a fixed $\Omega$, to increase $\Delta$ and thus reduce spontaneous emission. However, too small a beam waist will increase sensitivity to beam pointing instability, and, more importantly, will limit the size of the tweezers arrays that can be excited homogeneously [54], so ideally higher powers for the 475 nm laser would be needed. Another solution is to use the inverted excitation scheme, with intermediate state $|6P_{3/2}\rangle$, which has the combined advantage of having a longer lifetime (∼120 ns) and better coupling to Rydberg states (at 1013 nm). Using this scheme, the Harvard group obtained promising coherence times [3, 55].

**中文:** 提高蓝光功率或减小蓝光束尺寸，可以增大 $\Omega_{\rm blue}$；在固定有效 $\Omega$ 下，这允许增大 $\Delta$，从而减小自发辐射并改善相干性。但过小的束腰会增加对光束指向不稳定的敏感度，更重要的是会限制能够均匀激发的光镊阵列尺寸 [54]。因此，理想上需要更高功率的 475 nm 激光。另一方案是采用以 $|6P_{3/2}\rangle$ 为中间态的倒置激发路径，它兼具寿命较长（约 120 ns）和通过 1013 nm 光与里德伯态耦合更强的优点。使用这一方案，哈佛团队已经获得了很有前景的相干时间 [3,55]。

**解读（补充）:** 该段对阵列扩展很重要：缩小光斑只能改善局部耦合，可能牺牲并行激发范围。文献[55]在此v1版本中仍标为“in preparation”；后续正式工作另列于相关工作中。

<a id="S031"></a>

**Source:** p.6 S031

**Original:** So far we have discussed only experimental situations in which the coherent laser drive is continuously on, which is relevant e.g. for the quantum simulation of Ising models [2, 3]. However, for implementing quantum gates [6], or for the quantum simulation of XY quantum magnets [39], one is interested in exciting or de-exciting selected atoms quickly and efficiently. This can be accomplished with π-pulses, in which case we are back to the problem of minimizing the decoherence of Rabi oscillations, but other schemes can be used, such as STIRAP [13, 37, 56, 57], which has the advantage of being more forgiving in terms of fine tuning of parameters. We believe that the modeling of experimental imperfections developed in this work will be useful for finding realistic optimum parameters in those scenarios.

**中文:** 到目前为止，讨论的都是相干激光持续开启的实验情形，这适用于例如伊辛模型量子模拟 [2,3]。但在实现量子门 [6] 或 XY 量子磁体模拟 [39] 时，需要快速、高效地激发或退激发选定原子。π 脉冲可以实现这一点，此时仍需最小化拉比振荡退相干；也可以采用其他方案，例如受激拉曼绝热通道（STIRAP）[13,37,56,57]，其优点是对参数精细调节的要求更宽松。我们认为，本文建立的实验非理想因素模型有助于为这些情形寻找现实条件下的最优参数。

**解读（补充）:** STIRAP可减少中间态占据并提高对部分参数的鲁棒性，但需要绝热条件，时间较长也会增加其他噪声暴露。本文提出前景，没有给出STIRAP与π脉冲的定量对比。

## 致谢 Acknowledgments

<a id="S032"></a>

**Source:** p.6 S032

**Original:** We thank M. Saffman and G. Biedermann for discussions and thoughtful comments on the manuscript, M.J. Martin for insightful suggestions during a stay in our group, and M.D. Lukin and his group for organizing a workshop at ITAMP (Cambridge, MA, USA) with a session dedicated to the issues discussed in this article. This work benefited from financial support by the EU [H2020 FET-PROACT Project RySQ], by the PALM Labex (projects QUANTICA and XYLOS) and by the Région Île-de-France in the framework of DIM Nano-K.

**中文:** 感谢 M. Saffman 和 G. Biedermann 的讨论及对文稿的细致意见，感谢 M.J. Martin 在本组访问期间提出的深刻建议，感谢 M.D. Lukin 及其团队在美国马萨诸塞州剑桥的 ITAMP 组织研讨会，并设置专门场次讨论本文涉及的问题。本研究得到欧盟 H2020 FET-PROACT 项目 RySQ、PALM Labex 的 QUANTICA 和 XYLOS 项目，以及法兰西岛大区 DIM Nano-K 框架的资助。

**解读（补充）:** 致谢与资助信息完整保留；原PDF没有单独的数据可用性、代码可用性或利益冲突声明。

## 附录A 假阴性模型 A simple model for ε′

<a id="S033"></a>

**Source:** p.6–7 S033

**Original:** In this appendix, we derive, using a simple model, the value of the probability $\varepsilon'$ for false negatives. Let us assume that, at $t=0$, just at the end of the excitation sequence, the atom is in $|r\rangle$. We then switch on the tweezers again, and after a delay of about 10 ms (due to the time it takes to open mechanical shutters, for instance), the molasses light, in order to excite fluorescence of the atom if it is in $|g\rangle$. For the atom to emit fluorescence at the end, and thus give a false negative, it needs (i) to decay to $|g\rangle$ at some time $t$, and (ii) to be recaptured in the tweezers after having spent a time $t$ in $|r\rangle$ in the presence of the tweezers. This means that $\varepsilon'$ is given by
$$\varepsilon'=\int_0^\infty p_{\rm recap}(t)\,\dot p_g(t)\,dt.\tag{A1}$$

**中文:** 本附录用简单模型推导假阴性概率 $\varepsilon'$。假设在激发序列刚结束的 $t=0$ 时，原子位于 $|r\rangle$。随后重新开启光镊，并在约 10 ms 延迟后开启黏团光；这一延迟例如来自机械快门开启时间。若原子处于 $|g\rangle$，黏团光将使其发出荧光。要在最后发出荧光、造成假阴性，原子必须：（i）在某一时刻 $t$ 衰变到 $|g\rangle$；（ii）在光镊开启时于 $|r\rangle$ 停留时间 $t$ 后，仍能被光镊重新俘获。因此：
$$\varepsilon'=\int_0^\infty p_{\rm recap}(t)\,\dot p_g(t)\,dt.\tag{A1}$$

**解读（补充）:** 这是对所有衰变时刻求和：在t衰变的概率密度，乘该时刻位置速度仍允许重新俘获的条件概率。积分中的10 µs与开成像光的10 ms相差千倍，勿混淆。

<a id="S034"></a>

**Source:** p.7 S034

**Original:** In this expression, the quantity $p_{\rm recap}(t)$ is the probability for an atom in $|g\rangle$ to be recaptured by the (attractive) trapping potential $U(\mathbf r)$ of the tweezers after having experienced, for a duration $t$, the anti-trapping potential $-\alpha U(\mathbf r)$, $\dot p_g(t)$ is the time derivative of the population of $|g\rangle$ when the atom is initially in $|r\rangle$, and, finally, the upper limit of the integral can safely be replaced by $+\infty$ because the time it takes to switch on the molasses light is long compared to the timescales over which the integrand is non zero (tens of µs). The ratio $\alpha$ of the anti-trapping of $|r\rangle$ and trapping potentials of $|g\rangle$ depends on the trap laser frequency $\nu$. Assuming that the potential experienced by the Rydberg atom is essentially the ponderomotive potential exerted by the tweezers on the nearly-free valence electron, we obtain $\alpha=(\nu+\nu_0)(\nu-\nu_0)/\nu^2\simeq0.17$ (the trap laser at 852 nm corresponds to $\nu=352$ THz, and $\nu_0\simeq382$ THz is the average frequency of the D lines of Rb).

**中文:** 式中 $p_{\rm recap}(t)$ 表示：原子先在反俘获势 $-\alpha U(\mathbf r)$ 中运动时间 $t$，再回到 $|g\rangle$ 时，被光镊吸引势 $U(\mathbf r)$ 重新俘获的概率。$\dot p_g(t)$ 是初态为 $|r\rangle$ 时基态布居的时间导数。由于开启黏团光所需时间远长于被积函数显著非零的时间尺度（数十微秒），积分上限可安全替换为正无穷。里德伯态反俘获势与基态俘获势的比值 $\alpha$ 依赖阱激光频率 $\nu$。假定里德伯原子感受到的势主要来自光镊对近自由价电子施加的有质动力势，得到原文所写 $\alpha=(\nu+\nu_0)(\nu-\nu_0)/\nu^2\simeq0.17$；852 nm 阱光对应 $\nu=352$ THz，$\nu_0\simeq382$ THz 为铷 D 线的平均频率。

**解读（补充）:** 原文存在可核查的符号问题：代入ν=352、ν₀=382，所印表达式得到约−0.178，并非+0.17。按反俘获强度α>0及−αU约定，大小应取(ν+ν₀)(ν₀−ν)/ν²≈0.178。译文保留原式，不静默纠正。

<a id="S035"></a>

**Source:** p.7 S035

**Original:** To evaluate (A1), we first focus on $p_{\rm recap}(t)$. We show in Fig. 9 the effect of the anti-trapping potential on a Rydberg state $|r\rangle$ compared to a free flying atom. The theoretical curves are obtained with a Monte-Carlo simulation of the classical dynamics of a particle at temperature $T=20$ µK either in a repulsive potential $-\alpha U(\mathbf r)$ (solid line), either in free flight (dashed line). In a first experiment (squares), we excite an atom to $|r\rangle$ with a π-pulse, switch on the trap for a variable time $t$ and de-excite it back with a second π-pulse. The reduced contrast of the experimental data with respect to the simulation is due to the finite efficiency of Rydberg (de-)excitation. In a second experiment (circles), we simply measure the recapture probability of an atom in free flight by switching off the trap during a time $t$. Our models are in excellent agreement with the experimental data. We observe that the release and recapture measurement [36] of a Rydberg atom $|r\rangle$ is strongly affected by the slight anti-trapping and drops quickly to zero after ∼10 µs. This anti-trapping thus plays an important role in our detection scheme, where we need the Rydberg atom to leave the trapping region as fast as possible before it decays back to the ground state.

**中文:** 为计算式(A1)，先考察 $p_{\rm recap}(t)$。图9比较里德伯态原子受到反俘获势时与自由飞行原子的行为。理论曲线通过温度 $T=20$ µK 下粒子经典动力学的蒙特卡洛模拟得到，分别对应排斥势 $-\alpha U(\mathbf r)$（实线）和自由飞行（虚线）。第一项实验（方点）先以 π 脉冲激发至 $|r\rangle$，开启阱并保持可变时间 $t$，再用第二个 π 脉冲退激发。实验对比度低于模拟，是里德伯激发和退激发效率有限所致。第二项实验（圆点）关闭阱时间 $t$，测量自由飞行原子的重新俘获概率。模型与实验数据符合极好。可以看到，里德伯原子的释放—再俘获测量 [36] 对微弱反俘获非常敏感，约 10 µs 后重新俘获概率就迅速降为零。由于探测要求原子在衰变前尽快离开俘获区，因此反俘获在本方案中很重要。

**解读（补充）:** 图9的20 µK是该项独立实验条件；不要误写成全文所有模拟均为20 µK。对本探测方案有利的反俘获，在希望保留里德伯原子的其他方案中未必有利。

<a id="F009"></a>

### 图9：反俘获让原子更快离开探测区域

**Placed near:** p.7 S035

**Source:** p.7 F009 / C009

![图9：反俘获让原子更快离开探测区域](assets/fig9.png)

<a id="C009"></a>

**Original caption:** Recapture probability $p_{\rm recap}(t)$ including anti-trapping by the optical tweezers (solid line, red squares) and neglecting the anti-trapping (dashed line, red circles). The simulations take parameters $T=20$ µK, $U_0=1$ mK, and $\alpha=0.17$ and the experiment is detailed in the text.

**中文图注:** 计入光镊反俘获时的重新俘获概率 $p_{\rm recap}(t)$（实线、红方点），以及忽略反俘获时的情况（虚线、红圆点）。模拟参数为 $T=20$ µK、$U_0=1$ mK、$\alpha=0.17$，实验细节见正文。

**Reading note:** 看两条曲线下面积：它们定义不同的有效重新俘获时间。即便反俘获势仅约为基态阱深的17%，仍会让原子更快逃逸，明显减少衰变后被误判为基态的机会。

<a id="S036"></a>

**Source:** p.7 S036

**Original:** Concerning $\dot p_g(t)$, we can write it as $\Gamma_R\exp(-t\Gamma_R)$, where $\Gamma_R$ is the rate at which a Rydberg state decays back to the ground state [51]. At finite temperature black-body radiation does increase the depopulation rate of $|r\rangle$, but by transferring population to neighboring long-lived Rydberg states, and thus it hardly affects the rate at which $|g\rangle$ gets populated.

**中文:** 对于 $\dot p_g(t)$，可写为 $\Gamma_R\exp(-t\Gamma_R)$，其中 $\Gamma_R$ 是里德伯态衰变回基态的速率 [51]。有限温度的黑体辐射确实提高了目标 $|r\rangle$ 态的退布居速率，但主要把布居转移到邻近的长寿命里德伯态，因此对基态获得布居的速率影响不大。

**解读（补充）:** 目标里德伯态的总退布居速率，与“回到可俘获基态”的有效速率ΓR不同。将室温有效寿命直接代入假阴性公式可能高估该项。

<a id="S037"></a>

**Source:** p.7 S037

**Original:** For values of $n>50$, the zero-temperature lifetimes $1/\Gamma_R\propto n^3$ of $|r\rangle$ are in excess of 100 µs, while the variations of $p_{\rm recap}(t)$ occur on just a few microseconds. One can thus approximate (A1) by $\varepsilon'=\Gamma_Rt_{\rm recap}$, where $t_{\rm recap}=\int_0^\infty p_{\rm recap}(t)dt\simeq10$ µs is extracted from Fig. 9 and varies only logarithmically with the atomic temperature.

**中文:** 对于 $n>50$，$|r\rangle$ 的零温寿命 $1/\Gamma_R\propto n^3$ 超过 100 µs，而 $p_{\rm recap}(t)$ 仅在几微秒内就发生变化。因此式(A1)可近似为 $\varepsilon'=\Gamma_Rt_{\rm recap}$，其中 $t_{\rm recap}=\int_0^\infty p_{\rm recap}(t)dt\simeq10$ µs，可从图9提取，并且对原子温度仅呈对数依赖。

**解读（补充）:** 近似条件ΓR·trecap≪1。对小n，必须保留积分中的指数因子；图4即同时验证了这一近似的适用范围与完整积分模型。

## 原参考文献 References

完整保留57条原文条目，中文对应题名或技术注释。私人交流、博士论文和筹备中工作保持原有类型，不补造标题或DOI。此处不是把所有57篇都宣称为已独立全文核验；经联网查证的精选延伸工作另见analysis.md。

<a id="R001"></a>

**Source:** p.7 R001

**Original:** [1] A. Browaeys, D. Barredo, and T. Lahaye, Experimental investigations of dipole-dipole interactions between a few Rydberg atoms, J. Phys. B 49, 152001 (2016).

**中文:** [1] 少量里德伯原子之间偶极—偶极相互作用的实验研究

<a id="R002"></a>

**Source:** p.7 R002

**Original:** [2] H. Labuhn, D. Barredo, S. Ravets, S. de Le´se´leuc, T. Macr`ı, T. Lahaye, and A. Browaeys, Tunable two-dimensional arrays of single Rydberg atoms for realizing quantum Ising models, Nature 534, 667 (2016).

**中文:** [2] 用于实现量子伊辛模型的可调二维单里德伯原子阵列

<a id="R003"></a>

**Source:** p.7 R003

**Original:** [3] H. Bernien, S. Schwartz, A. Keesling, H. Levine, A. Omran, H. Pichler, S. Choi, A. S. Zibrov, M. Endres, M. Greiner, V. Vuletic´, and M. D. Lukin, Probing many-body dynamics on a 51-atom quantum simulator, Nature 551, 579 (2017).

**中文:** [3] 在51原子量子模拟器上探测多体动力学

<a id="R004"></a>

**Source:** p.7 R004

**Original:** [4] V. Lienhard, S. de Le´se´leuc, D. Barredo, T. Lahaye, A. Browaeys, M. Schuler, L.-P. Henry, and A. M. Luchli, Observing the space- and time-dependent growth of correlations in dynamically tuned synthetic Ising antiferromagnets, arXiv:1711.01185 (2017).

**中文:** [4] 观察动态调节的人工伊辛反铁磁体中关联随时间与空间的增长

<a id="R005"></a>

**Source:** p.7 R005

**Original:** [5] H. Kim, Y. Park, K. Kim, H.-S. Sim, and J. Ahn, Detailed Balance of Thermalization dynamics in Rydberg atom quantum simulators, arXiv:1712.02065 (2018).

**中文:** [5] 里德伯原子量子模拟器中热化动力学的细致平衡

<a id="R006"></a>

**Source:** p.7 R006

**Original:** [6] M. Saffman, Quantum computing with atomic qubits and Rydberg interactions: progress and challenges, J. Phys. B 49, 202001 (2016).

**中文:** [6] 利用原子量子比特与里德伯相互作用进行量子计算：进展与挑战

<a id="R007"></a>

**Source:** p.7 R007

**Original:** [7] Y. Wang, X. Zhang, T. A. Corcovilos, A. Kumar, and D. S. Weiss, Coherent Addressing of Individual Neutral Atoms in a 3D Optical Lattice, Phys. Rev. Lett. 115, 043003 (2015).

**中文:** [7] 三维光晶格中单个中性原子的相干寻址

<a id="R008"></a>

**Source:** p.7 R008

**Original:** [8] T. Xia, M. Lichtman, K. Maller, A. W. Carr, M. J. Piotrowicz, L. Isenhower, and M. Saffman, Randomized Benchmarking of Single-Qubit Gates in a 2D Array of Neutral-Atom Qubits, Phys. Rev. Lett. 114, 100503 (2015).

**中文:** [8] 二维中性原子量子比特阵列中单比特门的随机化基准测试

<a id="R009"></a>

**Source:** p.7 R009

**Original:** [9] Y. Wang, A. Kumar, T.-Y. Wu, and D. S. Weiss, Single-qubit gates based on targeted phase shifts in a 3D neutral atom array, Science 352, 1562 (2016).

**中文:** [9] 基于三维中性原子阵列中定点相移的单比特门

<a id="R010"></a>

**Source:** p.7–8 R010

**Original:** [10] D. Barredo, S. de Le´se´leuc, V. Lienhard, T. Lahaye, and A. Browaeys, An atom-by-atom assembler of defect-free arbitrary 2d atomic arrays, Science 354, 1021 (2016).

**中文:** [10] 逐原子组装无缺陷任意二维原子阵列

<a id="R011"></a>

**Source:** p.8 R011

**Original:** [11] M. Endres, H. Bernien, A. Keesling, H. Levine, E. R. Anschuetz, A. Krajenbrink, C. Senko, V. Vuletic, M. Greiner, and M. D. Lukin, Atom-by-atom assembly of defect-free onedimensional cold atom arrays, Science 354, 1024 (2016).

**中文:** [11] 逐原子组装无缺陷一维冷原子阵列

<a id="R012"></a>

**Source:** p.8 R012

**Original:** [12] D. Barredo, V. Lienhard, S. de Le´se´leuc, T. Lahaye, and A. Browaeys, Synthetic three-dimensional atomic structures assembled atom by atom, arXiv:1712.02727 (2017).

**中文:** [12] 逐原子组装人工三维原子结构

<a id="R013"></a>

**Source:** p.8 R013

**Original:** [13] J. Deiglmayr, M. Reetz-Lamour, T. Amthor, S. Westermann, A. de Oliveira, and M. Weidemu¨ller, Coherent excitation of Rydberg atoms in an ultracold gas, Optics Comm. 264, 293 (2006).

**中文:** [13] 超冷气体中里德伯原子的相干激发

<a id="R014"></a>

**Source:** p.8 R014

**Original:** [14] M. Reetz-Lamour, T. Amthor, J. Deiglmayr, and M. Weidemu¨ller, Rabi Oscillations and Excitation Trapping in the Coherent Excitation of a Mesoscopic Frozen Rydberg Gas, Phys. Rev. Lett. 100, 253001 (2008).

**中文:** [14] 介观冻结里德伯气体相干激发中的拉比振荡与激发俘获

<a id="R015"></a>

**Source:** p.8 R015

**Original:** [15] T. A. Johnson, E. Urban, T. Henage, L. Isenhower, D. D. Yavuz, T. G. Walker, and M. Saffman, Rabi Oscillations between Ground and Rydberg States with Dipole-Dipole Atomic Interactions, Phys. Rev. Lett. 100, 113003 (2008).

**中文:** [15] 存在偶极—偶极原子相互作用时基态与里德伯态之间的拉比振荡

<a id="R016"></a>

**Source:** p.8 R016

**Original:** [16] Z. Zuo, M. Fukusen, Y. Tamaki, T. Watanabe, Y. Nakagawa, and K. Nakagawa, Single atom Rydberg excitation in a small dipole trap, Opt. Express 17, 22898 (2009).

**中文:** [16] 小型偶极阱中的单原子里德伯激发

<a id="R017"></a>

**Source:** p.8 R017

**Original:** [17] Y. Miroshnychenko, A. Gae¨tan, C. Evellin, P. Grangier, D. Comparat, P. Pillet, T. Wilk, and A. Browaeys, Coherent excitation of a single atom to a Rydberg state, Phys. Rev. A 82, 013405 (2010).

**中文:** [17] 单原子到里德伯态的相干激发

<a id="R018"></a>

**Source:** p.8 R018

**Original:** [18] A. M. Hankin, Y.-Y. Jau, L. P. Parazzoli, C. W. Chou, D. J. Armstrong, A. J. Landahl, and G. W. Biedermann, Two-atom Rydberg blockade using direct 6S to nP excitation, Phys. Rev. A 89, 033416 (2014).

**中文:** [18] 通过直接6S到nP激发实现双原子里德伯阻塞

<a id="R019"></a>

**Source:** p.8 R019

**Original:** [19] Y. O. Dudin, L. Li, F. Bariani, and A. Kuzmich, Observation of coherent many-body Rabi oscillations, Nat. Phys. 8, 790 (2012).

**中文:** [19] 相干多体拉比振荡的观测

<a id="R020"></a>

**Source:** p.8 R020

**Original:** [20] M. Ebert, M. Kwon, T. G. Walker, and M. Saffman, Coherence and Rydberg Blockade of Atomic Ensemble Qubits, Phys. Rev. Lett. 115, 093601 (2015).

**中文:** [20] 原子系综量子比特的相干性与里德伯阻塞

<a id="R021"></a>

**Source:** p.8 R021

**Original:** [21] J. Zeiher, P. Schauß, S. Hild, T. Macr`ı, I. Bloch, and C. Gross, Microscopic Characterization of Scalable Coherent Rydberg Superatoms, Phys. Rev. X 5, 031015 (2015).

**中文:** [21] 可扩展相干里德伯超原子的微观表征

<a id="R022"></a>

**Source:** p.8 R022

**Original:** [22] P. Schauß, M. Cheneau, M. Endres, T. Fukuhara, S. Hild, A. Omran, T. Pohl, C. Gross, S. Kuhr, and I. Bloch, Observation of mesoscopic crystalline structures in a two-dimensional Rydberg gas, Nature 491, 87 (2012).

**中文:** [22] 二维里德伯气体中介观晶体结构的观测

<a id="R023"></a>

**Source:** p.8 R023

**Original:** [23] P. Schauß, J. Zeiher, T. Fukuhara, S. Hild, M. Cheneau, T. Macri, T. Pohl, I. Bloch, and C. Gross, Crystallization in Ising quantum magnets, Science 347, 1455 (2015).

**中文:** [23] 伊辛量子磁体中的结晶化

<a id="R024"></a>

**Source:** p.8 R024

**Original:** [24] E. Guardado-Sanchez, P. T. Brown, D. Mitra, T. Devakul, D. A. Huse, P. Schauss, and W. S. Bakr, Probing quench dynamics across a quantum phase transition into a 2D Ising antiferromagnet, arXiv:1711.00887 (2017).

**中文:** [24] 跨越进入二维伊辛反铁磁体的量子相变来探测淬火动力学

<a id="R025"></a>

**Source:** p.8 R025

**Original:** [25] K. M. Maller, M. T. Lichtman, T. Xia, Y. Sun, M. J. Piotrowicz, A. W. Carr, L. Isenhower, and M. Saffman, Rydberg-blockade controlled-not gate and entanglement in a two-dimensional array of neutral-atom qubits, Phys. Rev. A 92, 022336 (2015).

**中文:** [25] 二维中性原子阵列中的里德伯阻塞受控非门与纠缠

<a id="R026"></a>

**Source:** p.8 R026

**Original:** [26] Y.-Y. Jau, A. M. Hankin, T. Keating, I. H. Deutsch, and G. W. Biedermann, Entangling atomic spins with a Rydberg-dressed spin-flip blockade, Nat. Phys. 12, 71 (2015).

**中文:** [26] 利用里德伯缀饰的自旋翻转阻塞纠缠原子自旋

<a id="R027"></a>

**Source:** p.8 R027

**Original:** [27] T. Xia, X. L. Zhang, and M. Saffman, Analysis of a controlled phase gate using circular Rydberg states, Phys. Rev. A 88, 062337 (2013).

**中文:** [27] 采用圆形里德伯态的受控相位门分析

<a id="R028"></a>

**Source:** p.8 R028

**Original:** [28] D. Petrosyan, F. Motzoi, M. Saffman, and K. Mølmer, High-fidelity Rydberg quantum gate via a two-atom dark state, Phys. Rev. A 96, 042306 (2017).

**中文:** [28] 通过双原子暗态实现高保真里德伯量子门

<a id="R029"></a>

**Source:** p.8 R029

**Original:** [29] T. Monz, P. Schindler, J. T. Barreiro, M. Chwalla, D. Nigg, W. A. Coish, M. Harlander, W. Ha¨nsel, M. Hennrich, and R. Blatt, 14-Qubit Entanglement: Creation and Coherence, Phys. Rev. Lett. 106, 130506 (2011).

**中文:** [29] 14量子比特纠缠：产生与相干性

<a id="R030"></a>

**Source:** p.8 R030

**Original:** [30] C. J. Ballance, T. P. Harty, N. M. Linke, M. A. Sepiol, and D. M. Lucas, High-Fidelity Quantum Logic Gates Using Trapped-Ion Hyperfine Qubits, Phys. Rev. Lett. 117, 060504 (2016).

**中文:** [30] 采用囚禁离子超精细量子比特的高保真量子逻辑门

<a id="R031"></a>

**Source:** p.8 R031

**Original:** [31] J. M. Chow, J. M. Gambetta, A. D. Co´rcoles, S. T. Merkel, J. A. Smolin, C. Rigetti, S. Poletto, G. A. Keefe, M. B. Rothwell, J. R. Rozen, M. B. Ketchen, and M. Steffen, Universal Quantum Gate Set Approaching Fault-Tolerant Thresholds with Superconducting Qubits, Phys. Rev. Lett. 109, 060501 (2012).

**中文:** [31] 超导量子比特中接近容错阈值的通用量子门集合

<a id="R032"></a>

**Source:** p.8 R032

**Original:** [32] R. Barends et al., Superconducting quantum circuits at the surface code threshold for fault tolerance, Nature 508, 500 (2014).

**中文:** [32] 达到表面码容错阈值的超导量子电路

<a id="R033"></a>

**Source:** p.8 R033

**Original:** [33] C. Song et al., 10-Qubit Entanglement and Parallel Logic Operations with a Superconducting Circuit, Phys. Rev. Lett. 119, 180511 (2017).

**中文:** [33] 超导电路中的10量子比特纠缠与并行逻辑操作

<a id="R034"></a>

**Source:** p.8 R034

**Original:** [34] X. L. Zhang, L. Isenhower, A. T. Gill, T. G. Walker, and M. Saffman, Deterministic entanglement of two neutral atoms via Rydberg blockade, Phys. Rev. A 82, 030306 (2010).

**中文:** [34] 通过里德伯阻塞确定性地产生两个中性原子的纠缠

<a id="R035"></a>

**Source:** p.8 R035

**Original:** [35] Private communications by S. Schwartz, M.J. Martin, and M. Saffman.

**中文:** [35] S. Schwartz、M.J. Martin与M. Saffman的私人交流；此项不是可公开检索的论文

<a id="R036"></a>

**Source:** p.8 R036

**Original:** [36] C. Tuchendler, A. M. Lance, A. Browaeys, Y. R. P. Sortais, and P. Grangier, Energy distribution and cooling of a single atom in an optical tweezer, Phys. Rev. A 78, 033425 (2008).

**中文:** [36] 光镊中单原子的能量分布与冷却

<a id="R037"></a>

**Source:** p.8 R037

**Original:** [37] G. Higgins, F. Pokorny, C. Zhang, Q. Bodart, and M. Hennrich, Coherent Control of a Single Trapped Rydberg Ion, Phys. Rev. Lett. 119, 220501 (2017).

**中文:** [37] 单个囚禁里德伯离子的相干控制

<a id="R038"></a>

**Source:** p.8 R038

**Original:** [38] C. Shen and L.-M. Duan, Correcting detection errors in quantum state engineering through data processing, New J. Phys. 14, 053053 (2012).

**中文:** [38] 通过数据处理校正量子态工程中的探测误差

<a id="R039"></a>

**Source:** p.8 R039

**Original:** [39] D. Barredo, H. Labuhn, S. Ravets, T. Lahaye, A. Browaeys, and C. S. Adams, Coherent Excitation Transfer in a Spin Chain of Three Rydberg Atoms, Phys. Rev. Lett. 114, 113002 (2015).

**中文:** [39] 三个里德伯原子组成的自旋链中的相干激发转移

<a id="R040"></a>

**Source:** p.8 R040

**Original:** [40] M. Martinez-Dorantes, W. Alt, J. Gallego, S. Ghosh, L. Ratschbacher, and D. Meschede, State-dependent fluorescence of neutral atoms in optical potentials, arXiv:1710.07964 (2017).

**中文:** [40] 光势中中性原子的态依赖荧光

<a id="R041"></a>

**Source:** p.8 R041

**Original:** [41] A laser beam resonant on the $|F=2\rangle\to|F′=3\rangle$ cycling transition at 780 nm is shone during 4 µs (in the presence of a repumper beam). Atoms in any hyperfine and Zeeman levels of $5S_{1/2}$ are ejected with a probability better than 99.5%, while atoms in $|r\rangle$ are not affected. A similar technique was used for the detection of Rydberg states on a dark background in [22].

**中文:** [41] 技术注释：在有再抽运光时，以780 nm光照射F=2→F′=3循环跃迁4 µs，可用超过99.5%的概率推出5S₁/₂任意超精细与塞曼态中的原子，而不影响里德伯态原子。文献[22]曾用相似方法在暗背景上探测里德伯态。

<a id="R042"></a>

**Source:** p.8 R042

**Original:** [42] S. Zhang, F. Robicheaux, and M. Saffman, Magic-wavelength optical traps for Rydberg atoms, Phys. Rev. A 84, 043408 (2011).

**中文:** [42] 里德伯原子的魔术波长光阱

<a id="R043"></a>

**Source:** p.8 R043

**Original:** [43] I. I. Ryabtsev, I. I. Beterov, D. B. Tretyakov, V. M. Entin, and E. A. Yakshina, Doppler- and recoil-free laser excitation of Rydberg states via three-photon transitions, Phys. Rev. A 84, 053409 (2011).

**中文:** [43] 通过三光子跃迁实现无多普勒和无反冲的里德伯态激光激发

<a id="R044"></a>

**Source:** p.8 R044

**Original:** [44] A. M. Kaufman, B. J. Lester, and C. A. Regal, Cooling a Single Atom in an Optical Tweezer to Its Quantum Ground State, Phys. Rev. X 2, 041014 (2012).

**中文:** [44] 将光镊中的单原子冷却至运动量子基态

<a id="R045"></a>

**Source:** p.8 R045

**Original:** [45] J. D. Thompson, T. G. Tiecke, A. S. Zibrov, V. Vuletic´, and M. D. Lukin, Coherence and Raman Sideband Cooling of a Single Atom in an Optical Tweezer, Phys. Rev. Lett. 110, 133001 (2013).

**中文:** [45] 光镊中单原子的相干性与拉曼边带冷却

<a id="R046"></a>

**Source:** p.8 R046

**Original:** [46] M.G. Tarallo, PhD thesis, Universita` degli studi di Pisa, (2009).

**中文:** [46] M.G. Tarallo博士论文，比萨大学，2009年；原条目未给出论文题名

<a id="R047"></a>

**Source:** p.8 R047

**Original:** [47] F. Riehle, Frequency standards, basics and applications, Wiley- VCH, Weinheim (2004).

**中文:** [47] 《频率标准：基础与应用》，Wiley-VCH，魏因海姆，2004年

<a id="R048"></a>

**Source:** p.8 R048

**Original:** [48] M.J. Martin, PhD thesis, University of Colorado (2013).

**中文:** [48] M.J. Martin博士论文，科罗拉多大学，2013年；原条目未给出论文题名

<a id="R049"></a>

**Source:** p.8 R049

**Original:** [49] P. Clade´, PhD thesis, Universite´ Paris 6 (2004).

**中文:** [49] P. Cladé博士论文，巴黎第六大学，2004年；原条目未给出论文题名

<a id="R050"></a>

**Source:** p.9 R050

**Original:** [50] The fluctuating phase $\varphi(t)$ of the blue laser is taken equal to $2\varphi_{950}(t)$ as its frequency components are within the bandwidth of the cavity used for frequency doubling.

**中文:** [50] 技术注释：由于相位噪声的频率分量处于倍频腔带宽内，蓝光相位φ(t)取为2φ₉₅₀(t)。

<a id="R051"></a>

**Source:** p.9 R051

**Original:** [51] I. I. Beterov, I. I. Ryabtsev, D. B. Tretyakov, and V. M. Entin, Quasiclassical calculations of blackbody-radiation-induced depopulation rates and effective lifetimes of Rydberg nS, nP , and nD alkali-metal atoms with n ≤ 80, Phys. Rev. A 79, 052504 (2009).

**中文:** [51] 主量子数n≤80的碱金属里德伯nS、nP和nD态黑体辐射诱导退布居速率与有效寿命的准经典计算

<a id="R052"></a>

**Source:** p.9 R052

**Original:** [52] E. A. Goldschmidt, T. Boulier, R. C. Brown, S. B. Koller, J. T. Young, A. V. Gorshkov, S. L. Rolston, and J. V. Porto, Anomalous Broadening in Driven Dissipative Rydberg Systems, Phys. Rev. Lett. 116, 113001 (2016).

**中文:** [52] 受驱耗散里德伯系统中的反常展宽

<a id="R053"></a>

**Source:** p.9 R053

**Original:** [53] J. Zeiher, R. van Bijnen, P. Schauß, S. Hild, J.-y. Choi, T. Pohl, I. Bloch, and C. Gross, Many-body interferometry of a Rydberg-dressed spin lattice, Nat. Phys. 12, 1095 (2016).

**中文:** [53] 里德伯缀饰自旋晶格的多体干涉测量

<a id="R054"></a>

**Source:** p.9 R054

**Original:** [54] K. Gillen-Christandl, G. D. Gillen, M. J. Piotrowicz, and M. Saffman, Comparison of Gaussian and super Gaussian laser beams for addressing atomic qubits, Applied Physics B 122, 131 (2016).

**中文:** [54] 用于原子量子比特寻址的高斯与超高斯激光束的比较

<a id="R055"></a>

**Source:** p.9 R055

**Original:** [55] H. Levine, A. Keesling, A. Omran, H. Bernien, S. Schwartz, A. S. Zibrov, M. Endres, M. Greiner, V. Vuletic`, M. D. Lukin, Improved coherent control of Rydberg atom qubits and entangled pairs, in preparation (2018).

**中文:** [55] 里德伯原子量子比特与纠缠原子对的改进相干控制；原稿标为筹备中（2018），不是已发表文献

<a id="R056"></a>

**Source:** p.9 R056

**Original:** [56] T. Cubel, B. K. Teo, V. S. Malinovsky, J. R. Guest, A. Reinhard, B. Knuffman, P. R. Berman, and G. Raithel, Coherent population transfer of ground-state atoms into Rydberg states, Phys. Rev. A 72, 023405 (2005).

**中文:** [56] 从基态到里德伯态的相干布居转移

<a id="R057"></a>

**Source:** p.9 R057

**Original:** [57] N. V. Vitanov, A. A. Rangelov, B. W. Shore, and K. Bergmann, Stimulated Raman adiabatic passage in physics, chemistry, and beyond, Rev. Mod. Phys. 89, 015006 (2017).

**中文:** [57] 物理、化学及其他领域中的受激拉曼绝热通道

## 术语表

| English / Symbol | 中文 | 本文含义 |
|---|---|---|
| Rydberg state | 里德伯态 | 高主量子数电子激发态 |
| Rabi oscillation / Ω | 拉比振荡 / 有效拉比角频率 | g与r之间的受驱布居振荡；Ω/(2π)以Hz表示 |
| Ωr, Ωb | 红光、蓝光单光子拉比角频率 | 不同于有效双光子Ω |
| Δ, δ | 单光子失谐、双光子失谐 | 与中间态失谐和最终两光子共振条件分别相关 |
| SPAM | 态制备和测量误差 | State preparation and measurement |
| η / ε / ε′ | 制备失败 / 假阳性 / 假阴性 | 见式(1–2)，阳性指判为里德伯态 |
| damping / dephasing | 衰减 / 退相位 | 前者描述振荡幅度下降，后者描述相位关系丢失 |
| dark state g′ | 暗态 / 不参与激发的基态集合 | 四能级模型中非目标基态泄漏汇；勿与STIRAP相干暗态混同 |
| intermediate-state scattering | 中间态散射 | 经短寿命p态自发辐射 |
| ponderomotive force | 有质动力 | 光场对近自由电子的平均作用力 |
| anti-trapping | 反俘获 | 光镊排斥里德伯原子，加快其离开 |
| recapture / trecap | 重新俘获 / 有效再俘获时间 | trecap是precap曲线面积 |
| quantum defect / n⋆ | 量子亏损 / 有效主量子数 | n⋆=n−δ₀ |
| OBE / Lindblad | 光学布洛赫方程 / Lindblad主方程 | 密度矩阵的相干和耗散演化 |
| PDH / ULE | PDH稳频 / 超低膨胀腔 | 激光锁定技术与参考腔材料 |
| power spectral density | 功率谱密度 | 描述噪声随傅里叶频率的分布 |
| STIRAP | 受激拉曼绝热通道 | 沿相干暗态转移布居的替代方案 |
| Rydberg dressing | 里德伯缀饰 | 非共振混入小部分里德伯态的方案 |

## 阅读提示

优先对照图2理解耦合与泄漏，再看图3区分测量压缩与动力学衰减，随后通过图6、7理解两项主动干预检验，最后用图8理解受约束最优点。详细推导、模型限制、原稿符号问题以及9篇相关文献，见[深度分析](analysis.md)。
