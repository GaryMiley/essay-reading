# 利用里德堡阻塞在光镊中快速制备单原子

*Fast single-atom preparation in optical tweezers via Rydberg blockade*

**版本**　arXiv:2606.03922v1。页码对应用户提供的 11 页 PDF。  
**作者**　Yiyi Li、Vernon M. Hughes、Michael Peper、Yicheng Bao、Chenyuan Li、Sanzhar Bissenali、Jeff D. Thompson。  
**阅读方式**　每个锚点对应一个原文段落或图注。下方「解读」为补充推导或证据说明。公式采用 Markdown 的 LaTeX 数学语法。

[原文版本](https://arxiv.org/abs/2606.03922v1) · [定位映射](source_map.json) · [翻译与校对说明](translation_notes.md) · [相关工作与扩展分析](analysis.md)

## 章节与页码索引


- [标题与作者 · Title and authors](#S001) · PDF p.1

- [摘要 · Abstract](#S005) · PDF p.1

- [I. 引言 · Introduction](#S006) · PDF p.1

- [II. 利用里德堡阻塞制备单原子 · Single-atom preparation using the Rydberg blockade](#S012) · PDF p.2

- [II.A 实验装置 · Experimental setup](#S014) · PDF p.2

- [II.B 阱内集体里德堡动力学 · Collective intra-tweezer Rydberg dynamics](#S017) · PDF p.3

- [II.C 单原子制备性能 · Single-atom preparation performance](#S019) · PDF p.4

- [III. 单光子里德堡激发制备单原子 · Single-atom preparation with single-photon Rydberg excitation](#S024) · PDF p.5

- [IV. 讨论 · Discussion](#S031) · PDF p.6

- [V. 致谢 · Acknowledgements](#S033) · PDF p.6

- [附录 A　里德堡态的选择 · Choice of Rydberg states](#S034) · PDF p.6

- [附录 B　从基态进行里德堡激发的细节 · Details of Rydberg excitation from the ground state](#S036) · PDF p.6

- [B.2 模拟细节 · Simulation details](#S037) · PDF p.7

- [附录 C　从 ³P₀ 态进行里德堡激发的细节 · Details of Rydberg excitation from the ³P₀ state](#S040) · PDF p.7

- [C.2 模拟细节 · Simulation details](#S043) · PDF p.8

- [附录 D　确定性装载 · Deterministic loading](#S044) · PDF p.8

- [参考文献 · References](#R001) · PDF p.9


PDF 页码　[1](#S001) · [2](#S011) · [3](#S014) · [4](#S018) · [5](#S021) · [6](#S027) · [7](#S036) · [8](#S042) · [9](#S046) · [10](#R020) · [11](#R047)


## 标题与作者 · Title and authors

<a id="S001"></a>

**Source:** PDF p.1 · S001

**Original:** Fast single-atom preparation in optical tweezers via Rydberg blockade

**中文:** 利用里德堡阻塞在光镊中快速制备单原子

<a id="S002"></a>

**Source:** PDF p.1 · S002

**Original:** Yiyi Li¹∗, Vernon M. Hughes¹˒²∗, Michael Peper¹, Yicheng Bao¹, Chenyuan Li¹˒², Sanzhar Bissenali¹˒³, and Jeff D. Thompson¹†

**中文:** Yiyi Li¹∗，Vernon M. Hughes¹˒²∗，Michael Peper¹，Yicheng Bao¹，Chenyuan Li¹˒²，Sanzhar Bissenali¹˒³，Jeff D. Thompson¹†

<a id="S003"></a>

**Source:** PDF p.1 · S003

**Original:** 1. Department of Electrical and Computer Engineering, Princeton University, Princeton, New Jersey 08544, USA 
2. Department of Physics, Princeton University, Princeton, NJ 08544, USA 
3. California Institute of Technology, Pasadena, California 91125, USA

(Dated: June 3, 2026)

**中文:** 1. 美国普林斯顿大学电气与计算机工程系，新泽西州普林斯顿 08544
2. 美国普林斯顿大学物理系，新泽西州普林斯顿 08544
3. 美国加州理工学院，加利福尼亚州帕萨迪纳 91125。

（文内日期：2026年6月3日。）

<a id="S004"></a>

**Source:** PDF p.1 · S004

**Original:** ∗These authors contributed equally to this work. † jdthompson@princeton.edu

**中文:** ∗ 这些作者对本工作贡献相同。† 通讯邮箱：jdthompson@princeton.edu。


## 摘要 · Abstract

<a id="S005"></a>

**Source:** PDF p.1 · S005

**Original:** Continuously replenished optical tweezer arrays will unlock unlimited-depth quantum circuits with neutral atom qubits. A key bottleneck limiting the cycle time of these systems is removing atoms from tweezers initially loaded with more than one atom. In the conventional technique of light-assisted collisions, slow collisional dynamics limit the timescale for removing excess atoms to several milliseconds. Here, we propose and demonstrate a scheme for selectively removing one atom at a time from multiply occupied tweezers on a microsecond timescale, using intra-tweezer Rydberg blockade and autoionization. We demonstrate the protocol in ${}^{171}$Yb in two complementary regimes. With two-photon Rydberg excitation from the ground state, we reduce the multi-atom probability to $1\%$ in $64.8\,\mu\mathrm{s}$, while retaining single atoms in $58.2(2)\%$ of the tweezers, which is comparable to the filling fraction achieved with light-assisted collisions under the same experimental conditions, but over two orders of magnitude faster. With single-photon excitation from the metastable state ${}^{3}P_0$, reduced single-atom loss enables a higher filling fraction of $74.8(3)\%$, at the cost of additional temporal overhead to prepare the atoms in ${}^{3}P_0$. The final filling fraction is limited by an unexplained two-body loss mechanism, which, if solved, could enable fast, quasi-deterministic loading.

**中文:** 持续补充原子的光镊阵列将使中性原子量子比特能够执行深度不受原子耗尽限制的量子线路。限制这些系统循环时间的一个关键瓶颈，是从初始装载了多个原子的光镊中移除多余原子。在传统的光辅助碰撞技术中，缓慢的碰撞动力学使移除多余原子所需的时间达到数毫秒。本文提出并演示一种方案，利用光镊内部的里德堡阻塞和自电离，在微秒时间尺度上从多重占据的光镊中每次选择性移除一个原子。我们在 ${}^{171}\mathrm{Yb}$ 中演示了两种互补工作方式。从基态进行双光子里德堡激发时，我们在 64.8 µs 内把多原子概率降至 1%，同时使 58.2(2)% 的光镊保留单原子。这与相同实验条件下光辅助碰撞所达到的填充率相近，但快了两个数量级以上。从亚稳态 ${}^3P_0$ 进行单光子激发时，较低的单原子损失使填充率提高至 74.8(3)%，代价是将原子制备到 ${}^3P_0$ 所需的额外时间。最终填充率受一种尚未解释的二体损失机制限制。若能解决这一问题，就有望实现快速、准确定性的装载。


## I. 引言 · Introduction

<a id="S006"></a>

**Source:** PDF p.1 · S006

**Original:** Neutral atoms in optical tweezer arrays are a promising platform for fault-tolerant quantum computing [1– 5], quantum simulation [6–11], and quantum metrology [12, 13]. In all of these applications, quantum operations begin with a deterministically filled array of singly occupied optical tweezers. Preparing such arrays typically involves several stages, including atom loading from a magneto-optical trap (MOT), removal of multiply occupied tweezers via light-assisted collisions (LAC) [14, 15], measuring the occupied sites, and atom rearrangement [16–18]. Historically, atom loading had the longest duration of all of these operations, which created little incentive to make the other steps faster. However, recent advances in fast atomic reloading from a cold reservoir have shortened atom loading times to the millisecond-scale [19–24], which makes the other steps rate-limiting.

**中文:** 光镊阵列中的中性原子，是容错量子计算 [1–5]、量子模拟 [6–11] 和量子计量 [12,13] 的有前景平台。这些应用的量子操作均从一个确定性填充、每个光镊恰有一个原子的阵列开始。制备这类阵列通常包括几个阶段：从磁光阱（MOT）装载原子，借助光辅助碰撞（LAC）清除多重占据 [14,15]，测量哪些位置被占据，以及原子重排 [16–18]。过去，原子装载是其中最慢的操作，因此加快其他步骤的动力有限。然而，近期从冷原子储库快速补载的进展，已把装载时间缩短至毫秒量级 [19–24]，使其他步骤成为限速因素。

<a id="S007"></a>

**Source:** PDF p.1 · S007

**Original:** There has been considerable progress on improving the speed of measurement through non-destructive measurements in free-space [25, 26] and cavity arrays [27], as well as destructive measurements [28, 29]. Similarly, many works have studied accelerated rearrangement protocols [30–32] and novel optical systems architectures for fast rearrangement [33, 34]. However, there has been less progress on improving the speed of single-atom preparation.

**中文:** 在加快测量方面已有相当进展，包括自由空间 [25,26] 和腔阵列 [27] 中的无损测量，以及破坏性测量 [28,29]。同样，许多研究考察了加速重排协议 [30–32] 和用于快速重排的新型光学系统架构 [33,34]。相比之下，加快单原子制备的进展较少。

<a id="S008"></a>
<a id="S009"></a>

**Source:** PDF p.1 · S008

**Original:** Loading atoms into an optical tweezer from a MOT or an atomic reservoir results in a Poisson distribution of atom occupancies. The prevailing approach to preparing singly occupied tweezers is light-assisted collisions [14, 15], which eject atom pairs until the occupancy of each tweezer is either zero or one atom, reaching a steady-state filling fraction of $50-60\%$. As LAC relies on molecular potentials acting over length scales of tens of nanometers, the resulting collisional rates of atoms in optical tweezers are small [35–37], leading to preparation times around $10\,\mathrm{ms}$ in typical optical tweezers, across many atomic species [20, 23, 24]. By tailoring the optical potentials used for LAC, the collision dynamics can be modified to preferentially remove one atom at a time, increasing the final occupancy at the expense of increasing the preparation time to tens or hundreds of milliseconds [38–42]. We note that millisecond-scale LAC has been achieved in more tightly confining optical traps including 3D optical lattices [43] and nanofiber traps [44].

**中文:** 从 MOT 或原子储库向光镊装载原子，会得到泊松分布的原子占据数。制备单占据光镊最常用的方法是光辅助碰撞 [14,15]：它不断逐对移除原子，直到每个光镊中只剩零个或一个原子，稳态填充率约为 50–60%。LAC 所依赖的分子势作用长度只有几十纳米，因此光镊中原子的碰撞速率较低 [35–37]，使许多原子种类的典型光镊制备时间约为 10 ms [20,23,24]。通过调节 LAC 的光学势，可以改变碰撞动力学，使其优先每次移除一个原子，从而提高最终占据率，但制备时间也增加至几十甚至几百毫秒 [38–42]。需要指出，在约束更紧的光阱中，例如三维光晶格 [43] 和纳米光纤阱 [44]，已经实现了毫秒量级的 LAC。

> **解读 · S008**
>
> 理想的纯成对损失 $N\to N-2$ 保留原子数奇偶性。若初态为泊松分布，最后留下一颗的概率为奇数项之和 $(1-e^{-2\overline N})/2$，随 $\overline N$ 增大趋近 $50\%$。图3(b)的拟合中还有 $2\to1$ 通道，因而实验值可超过 $50\%$。

<a id="S010"></a>

**Source:** PDF p.1 · S010

**Original:** A conceptually distinct strategy exploits the Rydberg blockade for single atom preparation [45, 46]. In this scheme, the Rydberg blockade is used to transfer at most one atom into a different hyperfine state, while the remaining atoms are pushed out of the trap. As the Rydberg interaction acts over micrometer length scales, the protocol duration is not limited by the rate of collisions between ground state atoms, and is instead limited by the time required to eject atoms from the trap, which can be as short as 10 microseconds [1]. Using this *keep-one* approach, a single-atom preparation fidelity of $62\%$ was achieved [46]. Extensions to higher single-atom occupancy with larger initial fillings have been proposed, but the practical performance is limited by collisions with nearby ground state atoms, Rydberg *spaghetti* effects, and long-range finite blockade effects [47–49].

**中文:** 一种概念上不同的策略利用里德堡阻塞制备单原子 [45,46]。在该方案中，里德堡阻塞最多把一个原子转移到另一个超精细态，其余原子被推出阱。里德堡相互作用的作用范围达到微米，因此协议时长不再受基态原子的碰撞速率限制，而是受把原子逐出阱所需的时间限制。后者可短至 10 微秒 [1]。这种“保留一个”（keep-one）方法已实现 62% 的单原子制备保真度 [46]。已有方案提出通过提高初始填充来进一步提高单原子占据，但实际性能受到与附近基态原子的碰撞、里德堡 spaghetti 效应和长距离有限阻塞效应的限制 [47–49]。

<a id="S011"></a>

**Source:** PDF p.2 · S011

**Original:** In this work, we demonstrate a distinct method of using the Rydberg blockade to prepare singly occupied tweezers, using repeated cycles of Rydberg excitation and autoionization to eject extra atoms one at a time. This *remove-one* approach is fast — each cycle of Rydberg excitation and autoionization occurs on the microsecond timescale — and can reach high loading probabilities by avoiding multi-atom loss in a single cycle. In a ${}^{171}$Yb tweezer array using two-photon Rydberg excitation from the ground state, we achieve 1% multi-atom occupancy with 18 cycles of excitation and ejection with a total duration of $64.8\,\mu\mathrm{s}$, over two orders of magnitude faster than LAC under the same experimental conditions. The single-atom filling fraction is $58.2(2)\%$, which is limited by single-atom loss ($2\%$ per cycle) caused by ground-Rydberg decoherence from intermediate state scattering and finite Rydberg lifetime during the Rydberg excitation step. To circumvent this limitation, we apply the same approach using single-photon excitation to a Rydberg state with higher principal quantum number from the metastable state ${}^3P_0$. This reduces the single-atom loss to 0.26% per cycle, and increases the final single-atom filling fraction to $74.8(3)\%$. However, in this regime, the single-atom occupancy becomes limited by an unexplained two-atom loss process, and the protocol duration extends to several milliseconds, because of the need to pre-cool atoms before transferring to ${}^3P_0$. This technique requires no additional hardware or control beyond what is already needed for high-fidelity two-qubit gates, and can be implemented in any atomic species where fast Rydberg state removal can be engineered. Future work reducing the unexplained two-atom loss could enable fast, near-deterministic tweezer loading.

**中文:** 本文演示了一种不同的里德堡阻塞单原子制备方法：反复进行里德堡激发与自电离，每次逐出一个多余原子。这种“移除一个”（remove-one）方法速度快——每轮里德堡激发和自电离都在微秒尺度完成——并且通过避免单轮多原子损失，有望达到较高装载概率。在 ${}^{171}\mathrm{Yb}$ 光镊阵列中，从基态进行双光子里德堡激发，经 18 轮激发与逐出、总共 64.8 µs，就能达到 1% 的多原子占据，比相同实验条件下 LAC 快两个数量级以上。单原子填充率为 58.2(2)%，其限制来自每轮 2% 的单原子损失。该损失由激发步骤中的中间态散射和有限里德堡寿命引起的基态—里德堡态退相干造成。为绕过这一限制，我们从亚稳态 ${}^3P_0$ 单光子激发到主量子数更高的里德堡态。这使单原子损失降到每轮 0.26%，最终单原子填充率提高到 74.8(3)%。但在此工作方式下，单原子占据开始受一种尚未解释的双原子损失过程限制。同时，转移到 ${}^3P_0$ 前需要预冷，协议时长延伸到数毫秒。除高保真双量子比特门本已需要的硬件和控制外，该技术不需额外配置。原则上可用于任何能够实现快速移除里德堡原子的原子种类。未来若能降低尚不明原因的双原子损失，就有望实现快速、近确定性的光镊装载。


## II. 利用里德堡阻塞制备单原子 · Single-atom preparation using the Rydberg blockade

<a id="S012"></a>

**Source:** PDF p.2 · S012

**Original:** The basic mechanism underlying our protocol is illustrated in [Fig. 1](#F001). For $N$ atoms in a tweezer within the Rydberg blockade radius ([Fig. 1](#F001)(a)), the Rabi frequency of collective excitation to the singly-excited state $\left|W\right\rangle=\frac{1}{\sqrt{N}}\sum_{i=1}^N\left|g_1\cdots r_i \cdots g_N\right\rangle$ is $\sqrt{N} \Omega$, where $\Omega$ is the single-atom Rabi frequency [50]. Applying a pulse with duration $T=2\pi/\Omega$ returns the atom to the ground state when $N=1$, but leaves one atom in the Rydberg state with probability $P(\left|W\right\rangle)=\frac{1}{2}\Big(1-\cos(2\pi\sqrt{N})\Big)$ when $N>1$. Using autoionization to eject any Rydberg population at the end of the pulse from the trap [51–53], we can implement $N\to N-1$ population transfer, while preserving $N=1$ population ([Fig. 1](#F001)(b)). The process can be repeated to reduce the multi-atom occupancy to the desired level $P_{\mathrm{th}}$. An on-resonance $2\pi$ pulse also returns all atoms to the ground state when $\sqrt{N}$ is an integer ($N=4,9,\dots$), which would lead to population accumulation at these atom numbers. This problem can be circumvented by detuning the Rydberg excitation by $\Delta$, changing the Rabi frequency scaling to $\sqrt{N\Omega^2 + \Delta^2}$.

**中文:** 协议的基本机制见[图1](#F001)。对于同一光镊内、处于里德堡阻塞半径以内的 $N$ 个原子（[图1](#F001)(a)），到单激发态 $\left|W\right\rangle=\frac{1}{\sqrt{N}}\sum_{i=1}^{N}\left|g_1\cdots r_i\cdots g_N\right\rangle$ 的集体激发拉比频率为 $\sqrt N\,\Omega$，其中 $\Omega$ 为单原子拉比频率 [50]。施加时长 $T = 2\pi/\Omega$ 的脉冲，当 $N=1$ 时原子回到基态。当 $N>1$ 时，则以 $P(\left|W\right\rangle)=\frac12\bigl(1-\cos(2\pi\sqrt N)\bigr)$ 的概率留下一个里德堡原子。脉冲结束后，利用自电离将里德堡布居逐出阱 [51–53]，就能在保留 $N=1$ 布居的同时，实现 $N\to N-1$ 的布居转移（[图1](#F001)(b)）。重复这一过程可把多原子占据降至所需阈值 $P_{\mathrm{th}}$。但是当 $\sqrt N$ 为整数（$N=4,9,\dots$）时，共振 $2\pi$ 脉冲也使所有原子回到基态，导致这些原子数上的布居积累。将里德堡激发失谐 $\Delta$，可把拉比频率的标度改为 $\sqrt{N\Omega^2+\Delta^2}$，从而绕开这一问题。

<a id="F001"></a>
<a id="C013"></a>

### 图 1 · 集体拉比振荡与逐个移除方案

**Placed near:** PDF p.2 · [S012](#S012)  
**Source:** PDF p.2 · C013

![图 1 原图](assets/fig1.png)

**Original caption:** FIG. 1. (a) Collective Rabi oscillations for various atom numbers $N$ (colors indicated in the legend), with on-resonance excitation (top) and detuned excitation (bottom, $\Delta = \Omega$ where the effective Rabi frequency is $\Omega'=\sqrt{\Omega^2+\Delta^2}$). Dashed lines denote single-atom $2\pi$ pulse durations. (b) Scheme for single-atom preparation, involving $m$ cycles with two steps per cycle. First, a Rydberg $2\pi$ pulse excites one atom from a multiply occupied tweezer to the Rydberg state (orange), while keeping the atom in a singly occupied tweezer in the ground state (blue). Second, autoionization removes Rydberg population from the trap.

**中文图注:** (a) 不同原子数 $N$ 的集体拉比振荡，颜色见图例。上图为共振激发，下图为失谐激发（$\Delta=\Omega$，有效拉比频率 $\Omega^\prime=\sqrt{\Omega^2+\Delta^2}$）。虚线表示单原子 $2\pi$ 脉冲时长。(b) 单原子制备方案，共 $m$ 轮，每轮两步：首先，里德堡 $2\pi$ 脉冲从多重占据光镊中激发一个原子到里德堡态（橙色），而使单占据光镊中的原子仍处于基态（蓝色）。其次，通过自电离把里德堡布居移出阱。

**读图**　比较虚线时刻各颜色的末端激发概率。图1(b)的两步分别是选中单激发和移除该布居。

> **解读 · S012**
>
> 令 $\left|G_N\right\rangle=\left|g_1\cdots g_N\right\rangle$。在强阻塞且各原子驱动幅度相同的条件下，激光从 $\left|G_N\right\rangle$ 通往 $N$ 个单激发基态的矩阵元各为 $\hbar\Omega/2$。投影到归一化对称叠加态 $\left|W\right\rangle$ 后，$N$ 条路径相干相加，再除以 $\sqrt N$，得到 $\hbar\sqrt N\,\Omega/2$。共振矩形脉冲给出 $P_W(t)=\sin^2(\sqrt N\,\Omega t/2)$。代入单原子回转时长 $T=2\pi/\Omega$，就得到正文的余弦式。脉冲末端的里德堡激发布居经自电离转移到 $N-1$ 扇区。
>
> 加入失谐 $\Delta$ 时，取单原子回转时长 $T_1(\Delta)=2\pi/\sqrt{\Omega^2+\Delta^2}$。理想模型的激发概率为
>
> $$
> q_N(\Delta)=
> \frac{N\Omega^2}{N\Omega^2+\Delta^2}
> \sin^2\!\left(\pi\sqrt{\frac{N\Omega^2+\Delta^2}{\Omega^2+\Delta^2}}\right).
> $$
>
> 前因子是失谐对最大激发幅度的压低，正弦项决定回转角。固定失谐可移开共振时的 $N=4,9,\ldots$ 暗点，同时可能在其他 $N$ 出现低移除概率。有限阻塞、退相干、脉冲误差和不完全电离都会改变实测转移。


### II.A 实验装置 · Experimental setup

<a id="S014"></a>

**Source:** PDF p.2–3 · S014

**Original:** Using an apparatus previously described in Ref. [23], we first demonstrate the proposed scheme by performing Rydberg excitation from the ground state. In brief, tweezers are loaded from a continuously maintained reservoir of cold ${}^{171}$Yb atoms and subsequently transported out of the reservoir with a movable tweezer array. The atoms are then optically pumped into the $\left|g\right\rangle=\left|{}^1S_0,m_F=-1/2\right\rangle$ state using 556 nm light on the ${}^3P_1$ intercombination line ([Fig. 2](#F002)(a)), followed by excitation to the Rydberg state. The Rydberg state $\left|r\right\rangle = \left|36.28,L=2,F=5/2,m_F=-5/2\right\rangle$ is chosen such that the interaction strength $V$ is large compared to the Rabi frequency for interatomic separations within a tweezer ($V = 275\,\mathrm{MHz}$ at $\sim1\,\mu\mathrm{m}$), but negligible for atoms in neighboring traps ($V < 7\,\mathrm{kHz}$ at $6.25\,\mu\mathrm{m}$, see Appendix A). We use a two-photon excitation through an intermediate state $\left|e\right\rangle=\left|6s6p\,^1P_1\right\rangle$, with counterpropagating beams at wavelengths of $399\,\mathrm{nm}$ and $395\,\mathrm{nm}$. Details of the laser parameters are given in Appendix B. To avoid anti-trapping of the Rydberg state and differential light shifts on the Rydberg transition caused by the tweezer light, we adiabatically ramp to intensity-modulated tweezers with a modulation period of $1.8\,\mu\mathrm{s}$ [4]. During the trap off period, we perform Rydberg excitation followed by an autoionization pulse with a $369\,\mathrm{nm}$ laser driving a transition to a $6p\nu d$ state. The Rydberg state is autoionized with a $1/e$ removal time of $\tau_{1/e}=170\,\mathrm{ns}$. To ensure complete removal of Rydberg population, the autoionization pulse remains on until the next Rydberg excitation pulse, with a pulse duration of $\sim 3\mu$s. During the autoionization time, we also perform optical pumping again to transfer population that decayed to $\left|{}^1S_0, m_F = +1/2\right\rangle$ back to $\left|g\right\rangle$. To allow enough time for optical pumping, Rydberg excitation is performed during every other trap-off period. Each cycle consisting of a Rydberg $2\pi$ pulse, autoionization and optical pumping takes a combined $3.6\,\mu\mathrm{s}$ ([Fig. 2](#F002)(b)).

**中文:** 我们使用文献 [23] 描述的装置，首先从基态进行里德堡激发以演示该方案。简言之，光镊从持续维持的冷 ${}^{171}\mathrm{Yb}$ 储库中装载原子，再利用可移动光镊阵列将其运出储库。随后使用 ${}^3P_1$ 互组合线上的 556 nm 光，把原子光抽运到 $\left|g\right\rangle=\left|{}^1S_0,m_F=-1/2\right\rangle$（[图2](#F002)(a)），再进行里德堡激发。所选里德堡态为 $\left|r\right\rangle=\left|36.28,L=2,F=5/2,m_F=-5/2\right\rangle$，使同一阱内原子间的相互作用强度 $V$ 远大于拉比频率（间距约 1 µm 时 $V=275$ MHz），但相邻阱间相互作用可忽略（6.25 µm 时 $V<7$ kHz。见附录A）。我们使用波长 399 nm 与 395 nm 的反向传播光束，经中间态 $\left|e\right\rangle=\left|6s6p\,{}^1P_1\right\rangle$ 实现双光子激发。激光参数见附录B。为避免光镊光引起里德堡态反俘获及里德堡跃迁的差分光移，我们绝热切换到调制周期为 1.8 µs 的强度调制光镊 [4]。在关阱阶段，先里德堡激发，再施加 369 nm 激光驱动到 $6p\nu d$ 态的自电离脉冲。里德堡原子的自电离 $1/e$ 移除时间为 $\tau_{1/e}=170\,\mathrm{ns}$。为确保移除里德堡布居，自电离光持续到下一次里德堡激发脉冲，时长约 3 µs。自电离期间还再次进行光抽运，将衰变至 $\left|{}^1S_0,m_F=+1/2\right\rangle$ 的布居送回 $\left|g\right\rangle$。为了留出足够光抽运时间，里德堡激发每两个关阱窗口执行一次。包含里德堡 $2\pi$ 脉冲、自电离和光抽运的一轮总时长为 3.6 µs（[图2](#F002)(b)）。

<a id="F002"></a>
<a id="C016"></a>

### 图 2 · 双光子激发装置、时序和原子数分辨

**Placed near:** PDF p.2–3 · [S014](#S014)  
**Source:** PDF p.3 · C016

![图 2 原图](assets/fig2.png)

**Original caption:** FIG. 2. (a) Relevant transitions for the two-photon excitation scheme. The $556\,\mathrm{nm}$ laser is used for optical pumping, $399\,\mathrm{nm}$ and $395\,\mathrm{nm}$ are used for two-photon Rydberg excitations, and $369\,\mathrm{nm}$ is used for autoionization of the Rydberg state. (b) Timing diagram of the protocol for the two-photon excitation scheme. (c) Exemplary single-shot image of the $4\times25$ tweezer array with number-resolved imaging. (d) Photon-count histogram of number-resolved images recorded after loading $\overline{N}=1.9$ atoms per tweezer. Dashed lines show Gaussian fits for each atom number $N$, while the solid black line is the cumulative fit. The inset shows the extracted atom-number probability $P(N)$, compared with a Poisson distribution (black dashed bars). (e) Experimental data (circles) and simulation (solid line) of single-atom Rabi oscillations between the ground and Rydberg states, with a Rabi frequency of $\Omega/2\pi=4.6\,\mathrm{MHz}$ and detuning $\Delta=0$. (f) Multi-atom collective Rabi oscillations. Circles show the measured probability $P(N)$ as a function of Rydberg pulse duration, for an initial average loading of $\overline{N}=1.35$. Solid lines are simulation curves described in the main text. The Rabi frequency is $\Omega/2\pi=4.7\,\mathrm{MHz}$ and the detuning is $\Delta/2\pi=-0.4\,\mathrm{MHz}$.

**中文图注:** (a) 双光子激发方案涉及的跃迁：556 nm 用于光抽运，399 nm 和 395 nm 用于双光子里德堡激发，369 nm 用于里德堡态自电离。(b) 双光子方案的时序。(c) $4\times 25$ 光镊阵列的一次数分辨图像。(d) 平均每阱装载 $\overline{N}=1.9$ 后记录的数分辨成像光子计数直方图。虚线为各原子数 $N$ 的高斯拟合，黑实线为总拟合。插图将提取的 $P(N)$ 与泊松分布（黑色虚线柱）比较。(e) 基态与里德堡态之间单原子拉比振荡的实验数据（圆点）和模拟（实线），$\Omega/2\pi=4.6\,\mathrm{MHz}$、$\Delta=0$。(f) 多原子集体拉比振荡。圆点表示初始平均装载 $\overline{N}=1.35$ 时，$P(N)$ 随里德堡脉冲时长的变化。实线为正文介绍的模拟曲线。$\Omega/2\pi=4.7\,\mathrm{MHz}$，$\Delta/2\pi=-0.4\,\mathrm{MHz}$。

**读图**　图2(b)给出开关阱及各束光的时序。图2(d)中各峰的面积用于估计原子数概率。

> **解读 · S014**
>
> 关阱窗口用于消除光镊引起的差分光移和反俘获。$1.8\,\mu\mathrm{s}$ 是调制周期，基态方案每两个窗口激发一次，故一轮是 $3.6\,\mu\mathrm{s}$。$170\,\mathrm{ns}$ 是自电离的特征时间，约 $3\,\mu\mathrm{s}$ 是该光实际开启的时长。

<a id="S015"></a>

**Source:** PDF p.3 · S015

**Original:** To characterize the protocol performance and probe collective Rydberg dynamics, we measure the atom occupancies in the optical tweezers by performing high-speed number-resolved imaging on the ${}^1S_0\to{{}^1P_1}$ ($399\,\mathrm{nm}$) transition in $10\,\mu\mathrm{s}$ [26]. The imaging time is much shorter than the timescale of light-assisted collisions by the imaging light, allowing the atom-number distribution in the tweezers to be measured before collisional loss occurs. An example single-shot image of the stochastically loaded $4\times25$ array is shown in [Fig. 2](#F002)(c), while a photon-count histogram is presented in [Fig. 2](#F002)(d). We extract the atom number distribution by fitting the photon-count histogram with a sum of seven Gaussian functions. The probability $P(N)$ is obtained from the enclosed area of each Gaussian function.

**中文:** 为了评估协议性能并研究集体里德堡动力学，我们在 ${}^1S_0\to {}^1P_1$（399 nm）跃迁上进行 10 µs 的高速原子数分辨成像，测量光镊中的原子占据 [26]。成像时间远短于成像光导致光辅助碰撞的时间尺度，因此可在碰撞损失前测出阱内原子数分布。[图2](#F002)(c)给出随机装载的 $4\times 25$ 阵列的一次成像，[图2](#F002)(d)为光子计数直方图。我们用七个高斯函数之和拟合直方图，从各高斯峰的积分面积得到原子数概率 $P(N)$。


### II.B 阱内集体里德堡动力学 · Collective intra-tweezer Rydberg dynamics

<a id="S017"></a>

**Source:** PDF p.3 · S017

**Original:** An example of single-atom Rabi oscillations is shown in [Fig. 2](#F002)(e), where the Rabi frequency is $\Omega/2\pi = 4.6\,\mathrm{MHz}$. The observed oscillations agree with a master-equation simulation using experimental parameters, and the visibility of the Rabi oscillations is limited by intermediate state scattering ($T_2^{\mathrm{Rabi}} = 2.7\,\mu\mathrm{s}$) and the Rydberg-state lifetime (7 $\mu$s).

**中文:** [图2](#F002)(e)给出单原子拉比振荡，$\Omega/2\pi=4.6\,\mathrm{MHz}$。观测振荡与采用实验参数的主方程模拟相符。其可见度受中间态散射（$T_2^{\mathrm{Rabi}}=2.7\,\mu\mathrm{s}$）及里德堡态寿命（7 µs）限制。

<a id="S018"></a>

**Source:** PDF p.3–4 · S018

**Original:** To confirm that multiple atoms are blockaded within a tweezer, we measure the atom number distribution as a function of the Rydberg excitation duration ([Fig. 2](#F002)(f)). The results exhibit complex multi-frequency Rabi oscillations, where the oscillation of $P(N)$ has components of $\sqrt{N}\Omega$ and $\sqrt{N+1}\Omega$. The complex multi-frequency oscillations are well captured by a master-equation-based simulation that incorporates the single-atom dynamics and Rydberg blockade, with an extra phenomenological dephasing rate $\Gamma_N$ for atom numbers $N\ge 2$ (details of the simulation are discussed in Appendix B). This multi-atom decoherence is also observed in Ref. [46, 47], where possible explanations include short-range effects from ground-Rydberg molecules or Rydberg *spaghetti* and long-range effects such as finite blockade [48, 49, 54].

**中文:** 为了验证单阱内多个原子确实被阻塞，我们测量原子数分布随里德堡激发时长的变化（[图2](#F002)(f)）。结果呈现复杂的多频拉比振荡：$P(N)$ 的振荡中包含 $\sqrt N\,\Omega$ 和 $\sqrt{N+1}\,\Omega$ 两种频率分量。在包含单原子动力学、里德堡阻塞，并针对 $N\ge 2$ 增加现象学退相位率 $\Gamma_N$ 的主方程模拟中，可较好再现这些复杂振荡（模拟细节见附录B）。文献 [46,47] 也观察到多原子退相干，可能原因包括基态—里德堡分子或 Rydberg spaghetti 所引起的短程效应，以及有限阻塞等长程效应 [48,49,54]。

> **解读 · S018**
>
> 若一轮只允许 $N\to N-1$，初始占据为 $N$ 的阱以概率 $q_N$ 流出，初始占据为 $N+1$ 的阱以概率 $q_{N+1}$ 流入，所以 $P_N'=(1-q_N)P_N+q_{N+1}P_{N+1}$。这解释了图2(f)中一条 $P(N)$ 曲线为何含两种集体频率。该式假定移除效率已计入 $q_N$，并忽略二体损失。


### II.C 单原子制备性能 · Single-atom preparation performance

<a id="S019"></a>

**Source:** PDF p.4 · S019

**Original:** Now, we turn to demonstrating single-atom preparation using the approach. [Fig. 3](#F003)(a) shows the probability to find zero, one or more than one atom in the tweezers after a variable number of repetitions, starting from $\overline{N}=2.3$ atoms and using a detuning of $\Delta/\Omega = 0.75$. After $m=18$ cycles (total duration $64.8\,\mu\mathrm{s}$), the multi-atom probability reaches $P_{\mathrm{th}} = 1\%$ while maintaining a single-atom filling fraction of $58.2(2)\%$. For comparison, LAC using the same initial conditions and trap depth achieves a similar filling fraction at 1% multi-atom occupancy ($53.9(2)$%), but requires $10\,\mathrm{ms}$ ([Fig. 3](#F003)(b)). Lowering the multi-atom threshold to 0.1% requires additional excitation cycles, increasing the protocol duration to $165.6\,\mu\mathrm{s}$ and reducing the final filling fraction to $35.6(4)\%$. This reduction in the filling fraction arises from single-atom loss, which is independently measured to be $2.0(2)\%$ per cycle for the detuning $\Delta/\Omega=0.75$, reduced from $5.4(1)\%$ per cycle for on-resonant pulses due to decreased intermediate-state scattering and less time spent in the Rydberg state.

**中文:** 接下来演示利用该方法制备单原子。[图3](#F003)(a)给出初始 $\overline{N}=2.3$、失谐 $\Delta/\Omega=0.75$ 时，重复不同轮数后光镊内零原子、单原子和多原子的概率。经过 $m=18$ 轮（总时长64.8 µs），多原子概率降至 $P_{\mathrm{th}}=1\%$，同时维持 58.2(2)% 的单原子填充率。相同初始条件和阱深下，LAC 在多原子占据为1%时得到相近的填充率53.9(2)%，但耗时10 ms（[图3](#F003)(b)）。若把多原子阈值降低至0.1%，则需更多激发轮次，协议时长增至165.6 µs，最终填充率降到35.6(4)%。填充率下降源于单原子损失：在 $\Delta/\Omega=0.75$ 时独立测得每轮损失2.0(2)%。这比共振脉冲的5.4(1)%更低，原因是中间态散射减少、处于里德堡态的时间缩短。

<a id="F003"></a>
<a id="C023"></a>

### 图 3 · 双光子单原子制备与光辅助碰撞对照

**Placed near:** PDF p.4 · [S019](#S019)  
**Source:** PDF p.4 · C023

![图 3 原图](assets/fig3.png)

**Original caption:** FIG. 3. (a) Experimental results (circles) and simulations (dashed and solid lines) for $P(0)$ (red), $P(1)$ (blue), and $P(>1)$ (gray) as a function of total protocol duration. Dashed lines depict master-equation-based simulations described in the main text. Solid lines include an additional $8\%$ probability of $N=2\to0$ loss per pulse. (b) Experimental data (squares) and simulations (solid lines) for LAC. The solid lines are based on population evolutions with fitted rates of $\gamma_{1\to 0}=0(3)\,\mathrm{s}^{-1}$, $\gamma_{2\to 0}=353(4)\,\mathrm{s}^{-1}$, and $\gamma_{2\to 1}=177(6)\,\mathrm{s}^{-1}$. The insets in (a) and (b) show the same data on a logarithmic $y$-axis scale. The average initial number of atoms loaded is $\overline{N}=2.3$ for both (a) and (b). (c) Single-atom filling fraction $P^* (1)$, after reaching $P(>1)<P_{\mathrm{th}}$, as a function of average number of atoms loaded, $\overline{N}$. The dark and light blue stars denote $P^*(1)$ for $P_{\mathrm{th}} = 1\%$ and $0.1\%$, respectively, extracted from the data in (a), while the circles depict the experimental results for $P_{\mathrm{th}} = 1\%$ from a different dataset. The dashed (solid) lines depict simulations without (with) the $8\%$ probability of $N=2\to 0$ loss per pulse. The gray shaded region represents the initial $N=0$ probability given by $e^{-\overline{N}}$. (d) The number of cycles required ($m^*$) to reach $P(>1)<P_{\mathrm{th}}$, as a function of average number of atoms loaded, $\overline{N}$.

**中文图注:** (a) 零原子$P(0)$（红）、单原子$P(1)$（蓝）、多原子$P(>1)$（灰）概率随协议总时长变化的实验数据（圆点）和模拟（虚线及实线）。虚线是正文的主方程模拟。实线额外包含每脉冲8%的$N=2\to 0$损失。(b) LAC实验数据（方块）和模拟（实线），拟合布居转移率为$\gamma_{1\to0}$=0(3) $\mathrm{s}^{-1}$、$\gamma_{2\to0}$=353(4) $\mathrm{s}^{-1}$、$\gamma_{2\to1}$=177(6) $\mathrm{s}^{-1}$。(a)(b)插图用对数纵轴呈现相同数据，二者初始平均装载均为$\overline{N}=2.3$。(c) 达到$P(>1)<P_{\mathrm{th}}$后单原子填充率$P^*(1)$随初始平均原子数$\overline{N}$的变化。深蓝、浅蓝星形分别来自(a)中$P_{\mathrm{th}}=1\%$和0.1%的数据。圆点来自另一组$P_{\mathrm{th}}=1\%$的数据。虚线/实线分别为不含/包含每轮8%的$N=2\to 0$损失的模拟。灰色阴影为初始空阱概率$e^{-\overline N}$。(d) 达到$P(>1)<P_{\mathrm{th}}$所需轮数$m^*$随$\overline{N}$的变化。

**读图**　图3(a,b)在相同残留标准下对照时间。图3(a)的对数插图还显示多原子尾部清除变慢。

> **解读 · S019**
>
> 同初始条件、同阱深且多原子残留都约为 $1\%$ 时，速度比为 $10\,\mathrm{ms}/64.8\,\mu\mathrm{s}\approx154$。这两个时间对应单原子化步骤。门槛从 $1\%$ 收紧到 $0.1\%$，轮数由 $18$ 增至 $165.6/3.6=46$，填充率由 $58.2\%$ 降至 $35.6\%$。$P(1)$ 以所有光镊为分母，空阱也计入。

<a id="S020"></a>

**Source:** PDF p.4 · S020

**Original:** To understand the population evolution, we compare the measurements with master-equation simulations (dashed line in [Fig. 3](#F003)(a)). However, we observe two effects not captured by the model. First, as shown in [Fig. 3](#F003)(a), the measured zero-atom population increases faster than predicted from single-atom loss alone, which can be empirically reproduced by including an $8\%$ probability of $2\rightarrow0$ loss per cycle in the simulations (solid lines in [Fig. 3](#F003)(a)). Second, we observe that the removal of multi-atom population slows down later in the protocol (inset, [Fig. 3](#F003)(a)), resulting in additional pulses compared to simulations for reaching lower multi-atom thresholds. Neither effect is understood.

**中文:** 为理解布居演化，我们将测量与主方程模拟比较（[图3](#F003)(a)虚线）。但观察到两项模型未能描述的效应。首先，实测零原子布居的增长快于仅由单原子损失预测的增长。在模拟中额外加入每轮8%的$2\to 0$损失，可经验性地复现这一现象（[图3](#F003)(a)实线）。其次，在协议后期，多原子布居的移除速度变慢（[图3](#F003)(a)插图），导致达到更低多原子阈值所需的脉冲多于模拟预测。这两种效应均尚未得到理解。

> **解读 · S020**
>
> 额外的 $2\to0$ 通道把两原子布居直接送入空阱，因而能改善空阱曲线的拟合。每轮 $8\%$ 是经验参数。对数插图还显示后期清除减速，正文指出其原因同样未知。

<a id="S021"></a>

**Source:** PDF p.4–5 · S021

**Original:** The ultimate filling fraction, $P^*(1)$, is limited by the initial filling, single-atom losses, and two-atom losses. We study this systematically by varying the initial loading $\overline{N}$ by changing the tweezer loading time. As shown in [Fig. 3](#F003)(c), $P^*(1)$ initially increases with $\overline{N}$, reflecting the decreasing initial empty-tweezer probability $e^{-\overline{N}}$, but saturates near $\overline{N}=2$. This trend is reproduced qualitatively by our simulations as above. We observe that the experimentally achieved filling fractions are systematically lower than the simulations, which we attribute to the simulations not capturing the observed slowdown described above. In addition, the discrepancy between the circle and star data arises from fluctuations in the 394 nm laser power, which changes the resonance and calibrated $2\pi$ pulse duration, leading to slightly higher single-atom loss for the circle data.

**中文:** 最终填充率 $P^*(1)$ 受初始填充、单原子损失和双原子损失限制。我们通过改变光镊装载时间来调节初始平均原子数 $\overline{N}$，系统考察其影响。[图3](#F003)(c)显示，$P^*(1)$ 起初随 $\overline{N}$ 增加，这是因为初始空阱概率 $e^{-\overline N}$ 降低。但在 $\overline{N}\approx 2$ 时趋于饱和。上述模拟定性再现这一趋势。实验填充率系统性低于模拟，我们将其归因于模拟未能描述前述的后期减速。此外，圆点与星形数据的差异来自394 nm激光功率波动。波动改变了共振条件和标定的$2\pi$脉冲时长，使圆点数据的单原子损失略高。

> **解读 · S021**
>
> $e^{-\overline N}$ 是泊松初态的空阱概率。只移除原子的协议无法补上这些空阱，因此理想无损上限为 $1-e^{-\overline N}$。增大 $\overline N$ 会提高上限，同时增加需要清除的原子数和损失暴露。该段的 $394\,\mathrm{nm}$ 按 PDF 保留，图2和附录B写作 $395\,\mathrm{nm}$。

<a id="S022"></a>

**Source:** PDF p.5 · S022

**Original:** We find that prior cooling of the atoms in tweezers is not required for the protocol, avoiding additional temporal overhead. The atoms have a temperature of $80\,\mu\mathrm{K}$, as set by the reservoir temperature. Cooling the atoms to $20\,\mu\mathrm{K}$ (requiring $1\,\mathrm{ms}$) before the protocol does not significantly modify the observed dynamics, apart from additional LAC-induced losses during Doppler cooling. Although additional cooling is required for subsequent coherent qubit operations, this cooling can be incorporated into the identification imaging step performed after the protocol and therefore does not introduce additional temporal overhead.

**中文:** 我们发现协议无需事先冷却光镊中的原子，因此避免了额外时间开销。原子温度由储库设定，为80 µK。若在协议前将其冷却至20 µK（需1 ms），除多普勒冷却期间额外的LAC损失外，观测动力学没有显著变化。尽管后续相干量子比特操作需要进一步冷却，但可将其并入协议之后用于识别占据的成像步骤，因此不增加额外时间开销。


## III. 单光子里德堡激发制备单原子 · Single-atom preparation with single-photon Rydberg excitation

<a id="S024"></a>

**Source:** PDF p.5 · S024

**Original:** Further reducing the single-atom loss with two-photon excitation requires both suppressing intermediate-state scattering and choosing a Rydberg state with higher principal quantum number $\nu$, which has a longer lifetime. Using the intermediate state ${}^1P_1$ in ytterbium, this is challenging because of both the difficulty of generating sufficiently high optical power at $395\,\mathrm{nm}$ and the broad linewidth of the ${}^1P_1$ state ($\Gamma/2\pi = 29.1$ MHz). This contrasts with alkali-atom platforms, where low-loss two-photon Rydberg excitation is readily achievable [55]. We overcome this limitation by using single-photon excitation from the metastable ${}^3P_0$ state [28].

**中文:** 若要进一步降低双光子激发中的单原子损失，既要抑制中间态散射，也要选用寿命更长、主量子数$\nu$更高的里德堡态。镱使用${}^1P_1$作中间态时，这一点很困难，因为395 nm光难以提供足够高的功率，且${}^1P_1$线宽很大（$\Gamma/2\pi=29.1\,\mathrm{MHz}$）。相比之下，碱金属原子平台较容易实现低损双光子里德堡激发 [55]。我们通过从亚稳态${}^3P_0$进行单光子激发来克服这一限制 [28]。

<a id="S025"></a>

**Source:** PDF p.5 · S025

**Original:** To prepare atoms in $\left|{}^3P_0, m_F=+1/2\right\rangle$, we perform cooling ($4\,\mathrm{ms}$) followed by optical pumping ($\sim 1\,\mathrm{ms}$) via a Raman transition to the $5d6s \,^3D_1$ state [28] ([Fig. 4](#F004)(a)). Accidental light-assisted collisions during cooling lead to a sub-Poissonian atom-number distribution even without applying any Rydberg pulses, yet the majority of tweezers remain multiply-occupied ([Fig. 4](#F004)(b)). Atom occupancies are measured after the protocol by depumping the $\left|{}^3P_0, m_F=+1/2\right\rangle$ atoms back to the ground state. Additional details of the experimental implementation are given in Appendix C.

**中文:** 为把原子制备到$\left|{}^3P_0,m_F=+1/2\right\rangle$，我们先冷却4 ms，再经通往$5d6s\,{}^3D_1$的拉曼跃迁进行约1 ms光抽运 [28]（[图4](#F004)(a)）。即使不施加里德堡脉冲，冷却中的偶发光辅助碰撞也会产生亚泊松原子数分布，但多数光镊仍被多个原子占据（[图4](#F004)(b)）。协议后将$\left|{}^3P_0,m_F=+1/2\right\rangle$原子退抽运回基态以测量占据。更多实验细节见附录C。

<a id="F004"></a>
<a id="C029"></a>

### 图 4 · 单光子里德堡激发制备单原子

**Placed near:** PDF p.5 · [S025](#S025)  
**Source:** PDF p.5 · C029

![图 4 原图](assets/fig4.png)

**Original caption:** FIG. 4. Single-atom preparation with single-photon Rydberg transitions. (a) Relevant energy levels for single-photon transitions from the metastable ${}^3P_0$ state. (b) Probability distribution of atom number without applying Rydberg pulses (colored bars), compared with a Poisson distribution (black dashed bars). (c) Exemplary single-atom Rabi oscillations. (d) Multi-atom collective Rabi oscillations, measured with $\overline{N}=1.4$. (e) $P(0)$ (red), $P(1)$ (blue), and $P(>1)$ (gray) as a function of the number of cycles, $m$, starting from $\overline{N}=2.0$. The inset depicts logarithmic scaling of the $y$-axis, with dashed lines showing $P_{\mathrm{th}}=10^{-2}$ and $P_{\mathrm{th}}=10^{-3}$ and solid lines showing the simulation results. (f) The single-atom filling fraction, $P^*(1)$, after reaching $P(>1)<P_{\mathrm{th}}$ as a function of the average number of atoms $\overline{N}$ at $m=0$ cycles. The gray shaded region represents the initial $N=0$ probability. (g) The number of cycles required ($m^*$) to reach $P(> 1)<P_{\mathrm{th}}$. In panels (f) and (g), the dark blue circles denote experimental data with $P_{\mathrm{th}}=1\%$ and the light blue triangles correspond to $P_{\mathrm{th}}=0.1\%$. The solid lines in panels (d-g) are based on simulations as described in Appendix C.

**中文图注:** 利用单光子里德堡跃迁制备单原子。(a) 从亚稳态${}^3P_0$进行单光子跃迁所涉及的能级。(b) 未施加里德堡脉冲时的原子数概率分布（彩色柱），与泊松分布（黑虚线柱）对比。(c) 典型单原子拉比振荡。(d) $\overline{N}=1.4$时测得的多原子集体拉比振荡。(e) 从$\overline{N}=2.0$开始，$P(0)$（红）、$P(1)$（蓝）和$P(>1)$（灰）随轮数$m$的变化。插图用对数纵轴，虚线为$P_{\mathrm{th}}=10^{-2}$与$10^{-3}$，实线为模拟。(f) 达到$P(>1)<P_{\mathrm{th}}$后的单原子填充率$P^*(1)$，随$m=0$时平均原子数$\overline{N}$的变化。灰色阴影为初始空阱概率。(g) 达到$P(>1)<P_{\mathrm{th}}$所需的轮数$m^*$。(f)(g)中深蓝圆点为$P_{\mathrm{th}}=1\%$的实验数据，浅蓝三角为$P_{\mathrm{th}}=0.1\%$。(d–g)的实线来自附录C介绍的模拟。

**读图**　图4(c)纵轴是移除后仍有一个原子的概率。图4(e)的蓝线给出填充率，灰线及对数插图给出多原子残留。

<a id="S026"></a>

**Source:** PDF p.5 · S026

**Original:** We excite to the Rydberg state $\left|r^\prime\right\rangle=\left|\nu=52.31,L=0,F=1/2,m_F=-1/2\right\rangle$, chosen for compatibility with high-fidelity two-qubit gates [56], from $\left|{}^3P_0, m_F=+1/2\right\rangle$ using a single-photon transition driven by a $302\,\mathrm{nm}$ laser. Representative single-atom Rabi oscillations and coherent multi-atom Rabi oscillations between $\left|{}^3P_0, m_F=+1/2\right\rangle$ and $\left|r^\prime\right\rangle$ with a Rabi frequency of $\Omega/2\pi = 6\,\mathrm{MHz}$ are shown in [Fig. 4](#F004)(c,d). The single-atom loss is reduced to $0.26(2)\%$ per $2\pi$ pulse because of the absence of intermediate-state scattering and the longer lifetime of the higher-$\nu$ Rydberg state.

**中文:** 我们使用302 nm激光驱动单光子跃迁，从$\left|{}^3P_0,m_F=+1/2\right\rangle$激发到$\left|r^\prime\right\rangle=\left|\nu=52.31,L=0,F=1/2,m_F=-1/2\right\rangle$。选择该态是为兼容高保真双量子比特门 [56]。[图4](#F004)(c,d)给出这两个态之间的典型单原子和相干多原子拉比振荡，$\Omega/2\pi=6\,\mathrm{MHz}$。由于没有中间态散射，且更高$\nu$的里德堡态寿命更长，单原子损失降至每个$2\pi$脉冲0.26(2)%。

<a id="S027"></a>
<a id="S028"></a>

**Source:** PDF p.5–6 · S027

**Original:** The reduced single-atom loss enables higher single-atom filling fractions than in the two-photon implementation. We achieve a filling fraction of $74.8(3)\%$ when reaching a multi-atom probability below $P_{\mathrm{th}} = 1\%$ in $m=11$ cycles, and a filling fraction of $72.4(3)\%$ when $P_{\mathrm{th}}=0.1\%$ with $24$ cycles ([Fig. 4](#F004)(e)). In contrast to the two-photon implementation, where extending the protocol to lower $P_{\mathrm{th}}$ leads to a significant reduction in $P^*(1)$, the single-photon implementation exhibits only a $\sim 2\%$ decrease in filling fraction between these thresholds because of the low single-atom loss. With this approach, filling fractions above $70\%$ can be achieved with an average number of atoms as low as $\overline{N}=1.5$ at $m=0$ ([Fig. 4](#F004)(f,g)).

**中文:** 较低的单原子损失使单光子实现的填充率高于双光子实现。在$m=11$轮、多原子概率低于$P_{\mathrm{th}}=1\%$时，填充率为74.8(3)%。$m=24$轮、$P_{\mathrm{th}}=0.1\%$时为72.4(3)%（[图4](#F004)(e)）。双光子实现延长协议、降低$P_{\mathrm{th}}$会明显牺牲$P^*(1)$，而单光子实现由于单原子损失低，两种阈值间填充率只下降约2%。使用这种方法，即使$m=0$时的平均原子数低至$\overline{N}=1.5$，也能达到超过70%的填充率（[图4](#F004)(f,g)）。

> **解读 · S027**
>
> 两种残留门槛下的填充差为 $74.8-72.4=2.4$ 个百分点。低单原子损失使后续清除对已制备单原子的代价较小。单光子路线另有约 $4\,\mathrm{ms}$ 冷却和约 $1\,\mathrm{ms}$ 态制备，冷却还改变初始原子数分布。比较图4与图3时应纳入这些条件。

<a id="S030"></a>

**Source:** PDF p.6 · S030

**Original:** The achieved single-atom filling fraction is no longer limited by single-atom loss, but instead by the observed $N\to N-2$ loss, which is evident in the sharp rise of $P(0)$ probability in the first few rounds of the protocol. The $N=2\to 0$ loss probability is fitted to be $18\%$ per cycle, over $2\times$ larger than the losses observed with the two-photon implementation. The origin of this two-body loss remains unclear. Possible mechanisms include blockade violations via *Rydberg spaghetti* [49] at short interatomic distances, or effects from Rydberg atoms interacting with nearby ${}^3P_0$ atoms in the form of molecules or collisions [48, 54, 57, 58]. The time required for cooling and state-preparation of atoms in ${}^3P_0$ accounts for the majority of the total protocol duration. However, these overheads are not fundamental to the protocol and could be shortened in future implementations by, for example, starting with colder atomic samples.

**中文:** 此时单原子填充率已不再主要受单原子损失限制，而受观测到的$N\to N-2$损失限制。这一点体现在协议最初几轮$P(0)$的迅速上升。拟合得到$N=2\to 0$损失概率为每轮18%，超过双光子实现的两倍。此二体损失的来源尚不清楚。可能机制包括：近距离时Rydberg spaghetti [49] 引起的阻塞破坏。或者里德堡原子与附近${}^3P_0$原子形成分子或发生碰撞的效应 [48,54,57,58]。把原子冷却并制备到${}^3P_0$所需时间占据协议总时长的大部分。不过，这些开销并非协议的根本限制，未来例如从更冷的原子样品开始，就可能将其缩短。

> **解读 · S030**
>
> 图4(e)早期 $P(0)$ 上升与 $P(N>1)$ 下降同时发生。拟合用 $2\to0$ 描述超出独立单原子损失的空阱增长，得到每轮 $18\%$。布居曲线可约束有效损失，尚不足以在短程阻塞破坏、分子形成和碰撞等候选机制之间作出判定。


## IV. 讨论 · Discussion

<a id="S031"></a>

**Source:** PDF p.6 · S031

**Original:** We have demonstrated a fast single-atom preparation protocol in optical tweezers, achieving over two orders of magnitude speedup compared to conventional light-assisted collisions by exploiting intra-tweezer Rydberg blockade. The essential ingredients for this protocol are low-loss Rydberg excitation and fast removal of Rydberg atoms. Low-loss Rydberg excitation can be readily achieved with tweezer-array experiments using the same ingredients necessary to achieve high-fidelity two-qubit gates. Autoionization is a generic feature of alkaline earth atoms [51, 53] but can be replaced by other Rydberg removal techniques such as anti-trapping or field ionization [59–61].

**中文:** 我们利用光镊内部的里德堡阻塞，演示了快速单原子制备协议，相比传统光辅助碰撞加速超过两个数量级。协议的关键是低损里德堡激发和快速移除里德堡原子。光镊阵列中实现高保真双量子比特门所需的相同条件，通常也能实现低损里德堡激发。自电离是碱土原子的普遍特性 [51,53]，也可由反俘获或场电离等其他里德堡移除方法替代 [59–61]。

<a id="S032"></a>

**Source:** PDF p.6 · S032

**Original:** This protocol can in principle be extended to deterministic loading, due to the $N\to N-1$ ejection mechanism and the high survival probability of single atoms. Operating in the near-deterministic regime could eliminate the need for taking a non-destructive image and rearrangement, removing the other two processes with major temporal overhead in operating a continuous tweezer array. Two-body losses are the main obstacle to achieving higher filling fractions; their origin is not yet understood, and they are observed to be $8\%$ for our two-photon implementation from the ground state and $18\%$ for our single-photon implementation from the metastable state. A single-atom filling fraction of $99\%$ can be reached with single and two-atom losses of $0.1\%$ and $0.05\%$, respectively, starting from $\overline{N}=6$ atoms per tweezer (see Appendix D). This initial loading is lower than our estimate of $\overline{N}\approx 60$ for reaching the same level of determinism with the *keep-one* approach [46].

**中文:** 由于$N\to N-1$的逐出机制以及单原子的高存活概率，该协议原则上可扩展到确定性装载。若进入近确定性工作区间，就可能不再需要无损成像和重排，去除连续光镊阵列中另外两个主要时间开销。目前提高填充率的主要障碍是二体损失，其来源仍不清楚：从基态进行双光子激发时为8%，从亚稳态单光子激发时为18%。从每阱$\overline{N}=6$个原子出发，如果单原子和双原子损失分别降到0.1%和0.05%，则可达到99%的单原子填充率（见附录D）。这低于我们估计“保留一个”方案达到同等确定性所需的$\overline{N}\approx 60$ [46]。


## V. 致谢 · Acknowledgements

<a id="S033"></a>

**Source:** PDF p.6 · S033

**Original:** We acknowledge helpful conversations with Genyue Liu, Guillaume Bornet, Bichen Zhang, Deniz Kurdak, and Mingxuan Xiao. This work was supported by the Gordon and Betty Moore Foundation (grant DOI 10.37807/gbmf12253), the Army Research Office (W911NF2410358), the National Science Foundation through the CAREER program (PHY-2047620), DARPA MeasQuIT (HR00112490363), the Office of Naval Research (N00014-23-1-2621), and the NSF Center for Robust Quantum Simulation (OMA-2120757). J.D.T. is a co-founder and shareholder of Logiqal, Inc.

**中文:** 感谢与Genyue Liu、Guillaume Bornet、Bichen Zhang、Deniz Kurdak和Mingxuan Xiao的有益讨论。本研究得到Gordon and Betty Moore基金会（项目DOI 10.37807/gbmf12253）、美国陆军研究办公室（W911NF2410358）、美国国家科学基金会CAREER项目（PHY-2047620）、DARPA MeasQuIT（HR00112490363）、美国海军研究办公室（N00014-23-1-2621）以及NSF稳健量子模拟中心（OMA-2120757）的支持。J.D.T.是Logiqal, Inc.的联合创始人和股东。


## 附录 A　里德堡态的选择 · Choice of Rydberg states

<a id="S034"></a>

**Source:** PDF p.6 · S034

**Original:** We choose the Rydberg states and tweezer spacings such that the interaction strengths are large for atoms within the same tweezer, ensuring strong blockade during Rydberg excitations, while remaining weak for atoms in neighboring tweezers. To estimate the relevant interaction scales under the experimental trapping conditions, we calculate distributions of effective Rydberg interaction strengths

$$
V_\mathrm{eff}(R,\theta) = \left( \sum_k \left| \frac{c_k(R,\theta)}{\Delta_k(R,\theta)} \right|^2 \right)^{-1/2},\tag{A1}
$$

where $c_k(R,\theta)=\langle \Phi_k(R,\theta)\mid rr\rangle$ is the overlap amplitude between the interacting pair eigenstate $\left|\Phi_k(R,\theta)\right\rangle$ and the target Rydberg pair state $\left|rr\right\rangle$, $\Delta_k(R,\theta)$ denotes the corresponding pair-state energy defect, and $\theta$ is the angle between the internuclear axis and the quantization axis defined by the magnetic field. Based on the thermal atomic position distributions of $R$ and $\theta$, the resulting atom-pair-interaction-strength distributions for the two-photon and single-photon excitation schemes are shown in [Fig. 5](#F005). The spread of the intra-tweezer distributions reflects contributions from both the thermal spread in $R$ and the angular anisotropy of the interaction at short interatomic distances.

**中文:** 我们选择里德堡态和光镊间距，使同一光镊内原子的相互作用很强，以确保里德堡激发时强阻塞。而相邻光镊内原子间相互作用保持较弱。为估计实验俘获条件下的相互作用尺度，我们计算有效里德堡相互作用强度的分布

<a id="EQ-A1"></a>

$$
V_\mathrm{eff}(R,\theta) = \left( \sum_k \left| \frac{c_k(R,\theta)}{\Delta_k(R,\theta)} \right|^2 \right)^{-1/2},\tag{A1}
$$

[核对原图](assets/eq-a1.png) · PDF p.6

其中$c_k(R,\theta)=\langle\Phi_k(R,\theta)\mid rr\rangle$是相互作用双原子本征态$\left|\Phi_k(R,\theta)\right\rangle$与目标里德堡双原子态$\left|rr\right\rangle$的重叠振幅，$\Delta_k(R,\theta)$是相应双原子态的能量失谐。$\theta$是核间连线与磁场定义的量子化轴之间的夹角。基于原子热运动造成的R和$\theta$分布，计算得到双光子及单光子方案的原子对相互作用强度分布，见[图5](#F005)。阱内分布的展宽既来自R的热分布，也来自小原子间距下相互作用的角向各向异性。

<a id="F005"></a>
<a id="C035"></a>

### 图 5 · 阱内与邻阱间的有效里德堡阻塞强度

**Placed near:** PDF p.6 · [S034](#S034)  
**Source:** PDF p.7 · C035

![图 5 原图](assets/fig5.png)

**Original caption:** FIG. 5. Cumulative distribution functions (CDF) of effective Rydberg interaction strengths for atom pairs within the same tweezer (black) and in neighboring tweezers (red): (a) for the $\left|36.28,L=2,F=5/2\right\rangle$ state, for a temperature of $T=80\,\mu\mathrm{K}$ and trap frequencies $(\omega_\mathrm{rad},\omega_\mathrm{ax}) = 2\pi\times(89\,\mathrm{kHz},15\,\mathrm{kHz})$, with an inter-tweezer spacing of $6.25\,\mu\mathrm{m}$; and (b) for the $\left|52.31,L=0,F=1/2\right\rangle$ state for a temperature of $T=9\,\mu\mathrm{K}$ and trap frequencies $(\omega_\mathrm{rad},\omega_\mathrm{ax}) = 2\pi\times(65\,\mathrm{kHz},11\,\mathrm{kHz})$, with an inter-tweezer spacing of $10\,\mu\mathrm{m}$.

**中文图注:** 同阱原子对（黑色）与相邻光镊原子对（红色）的有效里德堡相互作用强度累积分布函数（CDF）。(a) $\left|36.28,L=2,F=5/2\right\rangle$态，T=80 µK，俘获频率$(\omega_\mathrm{rad},\omega_\mathrm{ax})=2\pi\times(89\,\mathrm{kHz},15\,\mathrm{kHz})$，光镊间距6.25 µm。(b) $\left|52.31,L=0,F=1/2\right\rangle$态，T=9 µK，俘获频率$(\omega_\mathrm{rad},\omega_\mathrm{ax})=2\pi\times(65\,\mathrm{kHz},11\,\mathrm{kHz})$，光镊间距10 µm。

**读图**　比较黑、红累积分布在同一强度阈值下的高度。黑线左尾对应可能阻塞不足的同阱原子对。

> **解读 · S034**
>
> [式(A1)](#EQ-A1)可由弱驱动、远离双激发共振的近似理解：若激光经目标双激发态 $\left|rr\right\rangle$ 耦合到双原子本征态 $k$，其扰动振幅随 $c_k/\Delta_k$ 变化，各正交通道的概率贡献按模方相加。因此重叠较大、能量缺陷较小的通道对有效阻塞特别重要。判断阻塞误差和串扰时，应分别看同阱分布的弱相互作用尾部和邻阱分布的强相互作用尾部。


## 附录 B　从基态进行里德堡激发的细节 · Details of Rydberg excitation from the ground state

### B.1 实验细节 · Experimental details

<a id="S036"></a>

**Source:** PDF p.6–7 · S036

**Original:** To excite ground state atoms to the Rydberg state $\left|r\right\rangle$, we use a two-photon excitation with typical Rabi frequencies of $\Omega_{399}/2\pi=130\,\mathrm{MHz}$ (beam power $P=2\,\mathrm{mW}$, beam waist $w_0=500\,\mu\mathrm{m}$) and $\Omega_{395}/2\pi=70\,\mathrm{MHz}$ ($P=280\,\mathrm{mW}$, $w_0=50\,\mu\mathrm{m}$), and an intermediate state detuning of $\Delta_e=-1020\,\mathrm{MHz}$. The sign $\Delta_e\Delta_r<0$ is chosen to mitigate intermediate state scattering [55]. After Rydberg excitation, an autoionization pulse drives a transition to a $6p\nu d$ state lying energetically above the Yb$^+$ ion core. Approximately $93\%$ of the Rydberg population is ionized ($P_{369}=18\,\mathrm{mW}$, $w_0=50\,\mu\mathrm{m}$, $\tau_{1/e}=170\,\mathrm{ns}$), limited by the finite Rydberg lifetime and scattering of the $\left|r\right\rangle$ state back to $\left|g\right\rangle$ induced by $395\,\mathrm{nm}$ photons. The protocol is performed in 488 nm tweezers with depth of 380 $\mu$K. The magnetic field of $8.5\,\mathrm{G}$ is oriented perpendicular to the tweezer axial direction. Due to the orientation of the beams with respect to the $4\times25$ tweezer array, we only select out 50 traps lying along the direction of propagation of the beams for analysis of experiments involving Rydberg dynamics. To evaluate the protocol performance when multi-atom probabilities are less than a few percent, we employ thresholding rather than fitting $P(N)$ by Gaussian functions.

**中文:** 为了将基态原子激发到里德堡态$\left|r\right\rangle$，我们采用双光子激发。典型拉比频率为$\Omega_{399}/2\pi=130\,\mathrm{MHz}$（功率$P=2\,\mathrm{mW}$、束腰$w_0=500\,\mu\mathrm{m}$），$\Omega_{395}/2\pi=70\,\mathrm{MHz}$（$P=280\,\mathrm{mW}$、$w_0=50\,\mu\mathrm{m}$），中间态失谐$\Delta_e=-1020\,\mathrm{MHz}$。选择$\Delta_e\Delta_r<0$以减小中间态散射 [55]。里德堡激发后，自电离脉冲将原子驱动到能量高于$\mathrm{Yb}^{+}$离子实的$6p\nu d$态。约93%的里德堡布居被电离（$P_{369}=18\,\mathrm{mW}$、$w_0=50\,\mu\mathrm{m}$、$\tau_{1/e}=170\,\mathrm{ns}$）。该比例受有限里德堡寿命以及395 nm光子诱导$\left|r\right\rangle$回到$\left|g\right\rangle$的散射限制。协议在阱深380 µK的488 nm光镊中实施，8.5 G磁场垂直于光镊轴向。由于光束与$4\times 25$光镊阵列的相对方向，分析涉及里德堡动力学的实验时，仅选用沿光束传播方向的50个阱。当评估低于几个百分点的多原子概率时，我们采用阈值判别，而非高斯函数拟合$P(N)$。


### B.2 模拟细节 · Simulation details

<a id="S037"></a>

**Source:** PDF p.7 · S037

**Original:** For the two-photon Rydberg excitations from ${}^1S_0$, we model the Rabi oscillations and protocol with master-equation-based simulations with collapse operators to account for intermediate state scattering and finite Rydberg lifetime. For multiple atoms within a tweezer, we account for the Rydberg blockade with a $V/2\pi=100\,\mathrm{MHz}$ interaction energy for pairs of atoms in the Rydberg state.

**中文:** 对于从${}^1S_0$进行的双光子里德堡激发，我们采用主方程模拟拉比振荡和协议，并用塌缩算符描述中间态散射及有限里德堡寿命。对于同阱多个原子，取双里德堡原子相互作用能$V/2\pi=100\,\mathrm{MHz}$以计入阻塞。

<a id="S038"></a>

**Source:** PDF p.7 · S038

**Original:** Our measurements of the ${}^1S_0$ population also include Rydberg atoms that are not properly autoionized, and return to the ground state via decay or scattering. We account for this in simulations by multiplying the Rydberg population at the end of the Rydberg pulse by a fixed probability of autoionizing a Rydberg atom. The autoionization probability is $93\%$, which was independently computed based on measurements of the autoionization timescale, Rydberg lifetime, and inferred $395\,\mathrm{nm}$ scattering. This probability is used for [Fig. 2](#F002)(e) and [Fig. 3](#F003), however, we find a better fit to the data in [Fig. 2](#F002)(f) with an autoionization probability of $90\%$, likely as a result of fluctuating $369\,\mathrm{nm}$ laser intensity.

**中文:** ${}^1S_0$布居的测量还会计入未能自电离、经衰变或散射返回基态的里德堡原子。模拟中以固定自电离概率乘以里德堡脉冲末端的里德堡布居来描述这一点。93%的自电离概率是根据实测自电离时间、里德堡寿命和推断的395 nm散射独立计算的。[图2](#F002)(e)与[图3](#F003)使用该概率。但对[图2](#F002)(f)，取90%可得到更好拟合，可能源于369 nm激光强度波动。

<a id="S039"></a>

**Source:** PDF p.7 · S039

**Original:** For multiple atoms within a tweezer, we include an extra dephasing collapse operator $\sqrt{\Gamma_N}\sigma_z$. We fit $\Gamma_N$ for $N=2$ through $N=4$ to minimize the residuals between the simulated values and experimental data from [Fig. 2](#F002)(f). The fitted values are $\Gamma_2/2\pi=0.116(3)\,\mathrm{MHz}$, $\Gamma_3/2\pi=0.194(6)\,\mathrm{MHz}$, and $\Gamma_4=0.18(3)\,\mathrm{MHz}$.

**中文:** 对于同阱多个原子，额外加入退相位塌缩算符$\sqrt{\Gamma_N}\sigma_z$。对$N=2$至4拟合$\Gamma_N$，使模拟和[图2](#F002)(f)数据残差最小。拟合值为$\Gamma_2/2\pi=0.116(3)\,\mathrm{MHz}$，$\Gamma_3/2\pi=0.194(6)\,\mathrm{MHz}$，以及$\Gamma_4=0.18(3)\,\mathrm{MHz}$。

> **解读 · S039**
>
> $\Gamma_N$ 是拟合多原子振荡衰减的现象学参数。原文前两项以 $\Gamma_N/2\pi$ 给值，第三项印作 $\Gamma_4=0.18(3)\,\mathrm{MHz}$。复算时需核对第三项的频率约定。


## 附录 C　从 ³P₀ 态进行里德堡激发的细节 · Details of Rydberg excitation from the ³P₀ state

### C.1 实验细节 · Experimental details

<a id="S040"></a>

**Source:** PDF p.7 · S040

**Original:** In order to limit atom losses during the preparation and readout of ${}^3P_0$, it is necessary to cool the atoms using gray-molasses cooling detailed in Ref. [23]. The atomic temperature of the ${}^3P_0$ atoms when the protocol is performed is 9 $\mu$K. Light-assisted collisions during the cooling process result in a sub-Poissonian distribution of the atom number, as well as higher temperatures for multiple atoms in a trap due to collisional heating. The sub-Poissonian atom distribution after cooling, pumping to ${}^3P_0$, and depumping can be modeled by a Mandel parameter $Q=\frac{\sigma_{\overline{N}}^2}{\overline{N}}-1$ ranging from $0$ to $-0.25$ for $\overline{N}=0$ through $\overline{N}=2.0$. For simulations in [Fig. 4](#F004)(f,g), we interpolate $Q$ linearly in this range to approximate the initial atom distributions prior to Rydberg evolution.

**中文:** 为限制${}^3P_0$制备和读出期间的原子损失，需要使用文献 [23] 的灰黏团冷却。执行协议时${}^3P_0$原子的温度为9 µK。冷却中的光辅助碰撞导致原子数呈亚泊松分布，并因碰撞加热使多原子阱温度更高。冷却、抽运到${}^3P_0$、再退抽运后，亚泊松原子分布可用Mandel参数$Q=\frac{\sigma_{\overline N}^2}{\overline N}-1$描述：当$\overline{N}$从0变化至2.0时，$Q$从0变化到−0.25。[图4](#F004)(f,g)模拟在该区间对$Q$作线性插值，近似里德堡演化前的初始分布。

> **解读 · S040**
>
> 由定义可得 $\mathrm{Var}(N)=(1+Q)\overline N$。例如 $\overline N=2$、$Q=-0.25$ 对应方差 $1.5$，小于同均值泊松分布的 $2$。均值与方差只约束前两阶矩，无法唯一重建每个 $P(N)$。在 $\overline N=0$ 时比值无定义，这里的 $Q=0$ 应理解为插值端点约定。

<a id="S041"></a>

**Source:** PDF p.7 · S041

**Original:** After cooling, atoms are prepared in the metastable state $\left|{}^3P_0, m_F = +1/2\right\rangle$ using optical pumping. First, we apply a global $\sigma^{+}$ 556 nm beam that drives the $\left|{}^1S_0,m_F=-1/2\right\rangle\rightarrow\left|{}^3P_1,m_F=+1/2\right\rangle$ transition to prepare the atoms in $\left|{}^1S_0,m_F=+1/2\right\rangle$ state. Then, we coherently excite atoms to $5d6s\,^3D_1$ using a two-photon Raman transition $\left|{}^1S_0,m_F=1/2\right\rangle\rightarrow\left|{}^3P_1,m_F=3/2\right\rangle$ (556 nm) and $\left|{}^3P_1,m_F=3/2\right\rangle\rightarrow \left|5d6s\,^3D_1,m_F=3/2\right\rangle$ (1539 nm). The $5d6s\,^3D_1$ state decays into the desired $\left|{}^3P_0, m_F = +1/2\right\rangle$ state, as well as $6s6p\,^3P_1$ and $6s6p\,^3P_2$. $6s6p\,^3P_1$ decays back to ${}^1S_0$ and is pumped again, and $6s6p\,^3P_2$ is constantly depumped through the $6s6d\,^3D_2$ state using a 497 nm laser. The ${}^3P_0$ atoms are trapped in 488 nm tweezers with trap depth of 220 $\mu$K. The magnetic field of $75\,\mathrm{G}$ is oriented perpendicular to the tweezer axial direction. To readout the atom population, we use the spin-selective depumping scheme detailed in Ref. [23] to only transfer atoms in $\left|{}^3P_0, m_F = +1/2\right\rangle$ back to ${}^1S_0$ prior to number-resolved imaging.

**中文:** 冷却后，通过光抽运把原子制备至亚稳态$\left|{}^3P_0,m_F=+1/2\right\rangle$。首先施加全局$\sigma^+$偏振556 nm光束，驱动$\left|{}^1S_0,m_F=-1/2\right\rangle$→$\left|{}^3P_1,m_F=+1/2\right\rangle$跃迁，将原子制备在$\left|{}^1S_0,m_F=+1/2\right\rangle$。随后，通过$\left|{}^1S_0,m_F=1/2\right\rangle$→$\left|{}^3P_1,m_F=3/2\right\rangle$（556 nm）及$\left|{}^3P_1,m_F=3/2\right\rangle$→$\left|5d6s\,{}^3D_1,m_F=3/2\right\rangle$（1539 nm）组成的双光子拉曼跃迁，相干激发至$5d6s\,{}^3D_1$。该态衰变到目标态$\left|{}^3P_0,m_F=+1/2\right\rangle$，也可衰变到$6s6p\,{}^3P_1$和$6s6p\,{}^3P_2$。${}^3P_1$衰变回${}^1S_0$后再次被抽运。${}^3P_2$则由497 nm激光经$6s6d\,{}^3D_2$持续退抽运。${}^3P_0$原子俘获在阱深220 µK的488 nm光镊中，75 G磁场垂直于光镊轴向。读出时，用文献 [23] 的自旋选择退抽运方案，仅把$\left|{}^3P_0,m_F=+1/2\right\rangle$原子送回${}^1S_0$，再进行数分辨成像。

<a id="S042"></a>

**Source:** PDF p.7–8 · S042

**Original:** A 302 nm laser with $\sigma^-$ polarization, power of $P=73\,\mathrm{mW}$ and beam waist of $w_0=20\,\mu\mathrm{m}$ is used to drive the $\left|{}^3P_0, m_F = +1/2\right\rangle$ to the Rydberg state $\left|r^\prime\right\rangle$. Since this $\left|r^\prime\right\rangle$ state has a higher $\nu$ compared to the state chosen for the ground state excitation, the interaction strength and blockade radius are larger, so we increase the tweezer spacing to $10\,\mu\mathrm{m}$. As a result of this larger spacing and the smaller beam waist of the $302\,\mathrm{nm}$ laser, the protocol performance is characterized in a 1D array of 7 atoms. The autoionization removal time of the $\left|r'\right\rangle$ state is $\tau_{1/e}=44(5)\,\mathrm{ns}$.

**中文:** 利用$\sigma^-$偏振、功率73 mW、束腰20 µm的302 nm激光，将$\left|{}^3P_0,m_F=+1/2\right\rangle$驱动至里德堡态$\left|r^\prime\right\rangle$。该态的$\nu$高于基态激发所用态，相互作用和阻塞半径更大，因此光镊间距增加至10 µm。由于间距较大且302 nm光束束腰更小，协议性能在一维7原子阵列中表征。$\left|r^\prime\right\rangle$态自电离的移除时间$\tau_{1/e}=44(5)\,\mathrm{ns}$。


### C.2 模拟细节 · Simulation details

<a id="S043"></a>

**Source:** PDF p.8 · S043

**Original:** For the single-photon Rydberg excitations from ${}^3P_0$, in both the multi-atom Rabi oscillations and single-atom preparation data we observe that the $N=0$ population increases by more than expected from just the single-atom losses of $0.26(2)\%$. The population evolutions are consistent with an additional $N\to N-2$ loss channel. Thus, we include a two-atom loss modeled with an exponential decay, with phenomenological rate $\tau_{2b}^{(N)}$, which we fit for each $N\ge 2$. From the measured autoionization timescale of $44(5)\,\mathrm{ns}$ and Rydberg lifetime of $43(2)\,\mu\mathrm{s}$, we estimate a $99.9\%$ probability of autoionizing Rydberg atoms.

**中文:** 从${}^3P_0$进行单光子里德堡激发时，无论多原子拉比振荡还是单原子制备数据，都显示零原子布居的增长超过仅由 0.26(2)% 的单原子损失所能解释的程度。布居演化与额外$N\to N-2$损失通道相符。因此我们加入用指数衰减描述的双原子损失，其现象学速率记为$\tau_{2b}^{(N)}$，对每个$N\ge 2$分别拟合。根据测得的44(5) ns自电离时间尺度与43(2) µs里德堡寿命，估计里德堡原子的自电离概率为99.9%。

> **解读 · S043**
>
> 若自电离与自然衰变是竞争的一阶过程，电离光照射充分长且其他通道可忽略，先自电离的概率为 $\eta_{\mathrm{AI}}=\tau_r/(\tau_r+\tau_{\mathrm{AI}})$。代入 $43\,\mu\mathrm{s}$ 与 $0.044\,\mu\mathrm{s}$ 得约 $99.90\%$。这是已经激发到里德堡态的条件概率。原文称 $\tau_{2b}^{(N)}$ 为速率，复现时需核对单位。


## 附录 D　确定性装载 · Deterministic loading

<a id="S044"></a>

**Source:** PDF p.8 · S044

**Original:** In our experimental results, we do not observe population accumulation at certain atom numbers $N$ (i.e. $N=4,9,...$ for $\Delta=0$), despite operating at a single static detuning. This is a result of ground-Rydberg multi-atom dephasing and two-atom losses. Should these multi-atom Rydberg effects be mitigated in future experiments, the question of optimal pulse sequencing becomes relevant for quick multi-atom removal that prevents population accumulation at certain $N$. For deterministic loading in the presence of small single and two-atom losses, it is important to control the population evolution so that a majority of the population is successively moved from higher to lower $N$. One mechanism for controlling the population evolution is to use different detunings at each cycle, in order to engineer higher (or lower) $N\to N-1$ transition rates (see [Fig. 6](#F006)(a)).

**中文:** 实验中，即使仅使用单一固定失谐，也没有观察到某些原子数（例如$\Delta=0$时的$N=4,9,\dots$）上的布居积累。这是由基态—里德堡多原子退相位和双原子损失造成的。若未来能抑制这些多原子效应，就需要研究最优脉冲序列，以快速清除多原子并避免在特定$N$处积累。存在少量单原子和双原子损失时，要实现确定性装载，必须控制布居演化，让大多数布居依次由较高$N$转移到较低$N$。一种方法是每轮采用不同失谐，以调节$N\to N-1$转移速率的高低（见[图6](#F006)(a)）。

<a id="F006"></a>
<a id="C047"></a>

### 图 6 · 低损失模型下的确定性装载与失谐优化

**Placed near:** PDF p.8 · [S044](#S044)  
**Source:** PDF p.8 · C047

![图 6 原图](assets/fig6.png)

**Original caption:** FIG. 6. (a) The probability of exciting a single atom to the Rydberg state for $N$ blockaded atoms as a function of detuning $\Delta$ at the single-atom $2\pi$ pulse time $T=2\pi/{\sqrt{\Omega^2+\Delta^2}}$, for $N=2$ through $N=6$. (b) The single-atom probability, $P^*(1)$, after reaching $P(>1)<0.1\%$ as a function of $\overline{N}$, for sequences of optimized detunings. The three curves correspond to different single ($L_1$) and two-atom ($L_2$) loss probabilities of $\{L_1=0.1\%,L_2=0.05\%\}$ (solid dark blue), $\{L_1=0.25\%,L_2=0.25\%\}$ (dot-dashed medium blue), and $\{L_1=1\%,L_2=1\%\}$ (dashed light blue). (c) The number of cycles required ($m^*$) to reach $P(>1)<0.1\%$ as a function of $\overline{N}$, for the sequences corresponding to the curves in (b). (d) The probability evolution for reaching a single-atom filling fraction of $99\%$ with $\overline{N}=6$ with a single-atom loss probability of $0.1\%$ and two-atom loss probability of $0.05\%$ (dark blue curve in (b-c)). The solid red, blue, and black lines correspond to $N=0$, $N=1$, and $N>1$. The dashed curves depict $P(N)$ values for individual $N>1$, with the green and pink curves for $N=2$ and $N=6$, respectively, highlighted. (e) The sequence of detunings used at each step to produce the population evolution in (d).

**中文图注:** (a) 对$N=2$至6个处于阻塞区的原子，在单原子$2\pi$脉冲时长$T=2\pi/\sqrt{\Omega^2+\Delta^2}$处，恰有一个原子被激发到里德堡态的概率随失谐$\Delta$变化。(b) 优化失谐序列后，达到$P(>1)<0.1\%$时的$P^*(1)$随$\overline{N}$变化。三条曲线的单原子/双原子损失概率分别为{$L_1=0.1\%$,$L_2=0.05\%$}（深蓝实线）、$\{L_1=0.25\%,L_2=0.25\%\}$（中蓝点划线）和$\{L_1=1\%,L_2=1\%\}$（浅蓝虚线）。(c) 对(b)的序列，达到$P(>1)<0.1\%$所需轮数$m^*$随$\overline{N}$变化。(d) $\overline{N}=6$、$L_1=0.1\%$、$L_2=0.05\%$时达到99%单原子填充的布居演化，即(b,c)深蓝曲线的情况。红、蓝、黑实线分别为$N=0$、$N=1$、$N>1$。虚线为各个$N>1$的$P(N)$，特别标出$N=2$（绿）和$N=6$（粉）。(e) 产生(d)中演化的逐步失谐序列。

**读图**　图6(a)给原子数选择性，(b,c)比较填充和轮数，(d,e)分别展示同一模拟的布居演化和输入失谐。

> **解读 · S044**
>
> 每轮为所有光镊设定同一个失谐。根据 [S012](#S012) 后给出的 $q_N(\Delta)$，同一脉冲对不同 $N$ 的流出概率不同。图6(a)显示这种选择性，图6(d)显示布居逐步从较高 $N$ 流到较低 $N$，图6(e)给出产生该演化的预设序列。

<a id="S045"></a>

**Source:** PDF p.8 · S045

**Original:** Therefore, we simulate protocols with different detunings for each pulse, based on analytic expressions for superatom Rabi oscillations with small single and two-atom losses. The single-atom losses are modeled based on the Rydberg lifetime, and two-atom losses are modeled as proportional to the pulse length. Given some initial mean number of atoms loaded, $\overline{N}$, and single and two-atom loss probabilities, we find an optimal sequence of detunings $S=\{\Delta_1,...,\Delta_{m}\}$ by minimizing a cost function

$$
C(S)=-P(1)_S+k_1m+k_2\theta(P(>1)_S-P_{\mathrm{th}}),\tag{D1}
$$

where $P(1)_S$ and $P(>1)_S$ are the single and multi-atom probabilities after $m$ pulses, $P_{\mathrm{th}}$ is a multi-atom threshold, and $\theta$ is the Heaviside step function. The constants $k_1=0.001$ and $k_2=10^3$ penalize longer sequences and sequences that do not yield a multi-atom probability below the threshold, respectively. The first term $-P(1)_S$ maximizes the final single-atom probability. Because $k_1=0.001$, a sequence that requires an extra pulse compared to another sequence is only deemed more optimal if it increases $P(1)$ by more than $0.1\%$.

**中文:** 因此，我们基于含少量单原子和双原子损失的超原子拉比振荡解析表达式，模拟每个脉冲采用不同失谐的协议。单原子损失根据里德堡寿命建模，双原子损失取与脉冲时长成正比。给定初始平均装载$\overline{N}$及单原子、双原子损失概率，通过最小化代价函数寻找最优失谐序列$S=\{\Delta_1,\ldots,\Delta_m\}$

<a id="EQ-D1"></a>

$$
C(S)=-P(1)_S+k_1m+k_2\theta(P(>1)_S-P_{\mathrm{th}}),\tag{D1}
$$

[核对原图](assets/eq-d1.png) · PDF p.8

其中$P(1)_S$、$P(>1)_S$分别是$m$个脉冲后的单原子和多原子概率，$P_{\mathrm{th}}$为多原子阈值，$\theta$为Heaviside阶跃函数。$k_1=0.001$惩罚较长序列，$k_2=10^3$惩罚未达到多原子阈值的序列，首项$-P(1)_S$则最大化最终单原子概率。由于$k_1=0.001$，与另一序列相比多用一个脉冲，只有在$P(1)$提高超过0.1%时才被视为更优。

> **解读 · S045**
>
> [式(D1)](#EQ-D1)中的 $k_2=10^3$ 使未通过多原子阈值的序列受到大惩罚。比较两个都达标的序列时，多用一轮要补偿 $k_1=0.001$，即最终 $P(1)$ 须提高超过 $0.1$ 个百分点。模型按里德堡寿命描述单原子损失，并假设二体损失与脉冲时长成正比。由于 $T_1$ 随失谐变动，标称共振损失与每轮实际使用的模型损失应区分。

<a id="S046"></a>

**Source:** PDF p.8–9 · S046

**Original:** In [Fig. 6](#F006)(b-c), we present $P^*(1)$ and $m^*$ as a function of $\overline{N}$, for different single and two-atom loss probabilities. These loss probabilities are given for on-resonant pulses. A single-atom filling fraction of $99\%$ can be reached with a single-atom loss probability of $L_1=0.1\%$, two-atom loss probability of $L_2=0.05\%$, $\overline{N}=6$, and $m=26$. The population evolution and detuning sequence for reaching $99\%$ are shown in [Fig. 6](#F006)(d-e). Meanwhile, $99.9\%$ can be reached with $L_1=0.008\%,L_2=0.005\%,\overline{N}=10$, and $m=39$.

**中文:** [图6](#F006)(b,c)给出不同单原子和双原子损失概率下，$P^*(1)$与$m^*$随$\overline{N}$的变化。这些损失概率按共振脉冲定义。当$L_1=0.1\%$、$L_2=0.05\%$、$\overline{N}=6$、$m=26$时，可达到99%的单原子填充率。相应布居演化和失谐序列见[图6](#F006)(d,e)。当$L_1=0.008\%$、$L_2=0.005\%$、$\overline{N}=10$、$m=39$时，可达到99.9%。

> **解读 · S046**
>
> 图6(d,e)的 $99\%$ 来自 $\overline N=6$、$m=26$ 和指定低损失条件的优化模拟。若初态为泊松分布，单是初始空阱就占 $e^{-6}\approx0.248\%$。$99.9\%$ 对应另一组更低损失、$\overline N=10$ 的模拟条件。正文单光子实验的拟合二体损失约 $18\%$，而 $99\%$ 示例假设的共振标称二体损失为 $0.05\%$。两者定义和条件有差异，数值差距反映了该预测对降低多原子损失的要求。


## 参考文献 · References

<a id="R001"></a>

**Source:** PDF p.9 · R001

**Original:** [1] D. Bluvstein, S. J. Evered, A. A. Geim, S. H. Li, H. Zhou, T. Manovitz, S. Ebadi, M. Cain, M. Kalinowski, D. Hangleiter, J. P. Bonilla Ataides, N. Maskara, I. Cong, X. Gao, P. Sales Rodriguez, T. Karolyshyn, G. Semeghini, M. J. Gullans, M. Greiner, V. Vuleti´c, and M. D. Lukin, Logical quantum processor based on reconfigurable atom arrays, Nature 626, 58 (2024).

**中文:** [1] 题名译文：基于可重构原子阵列的逻辑量子处理器。

<a id="R002"></a>

**Source:** PDF p.9 · R002

**Original:** [2] B. W. Reichardt, A. Paetznick, D. Aasen, I. Basov, J. M. Bello-Rivas, P. Bonderson, R. Chao, W. van Dam, M. B. Hastings, R. V. Mishmash, A. Paz, M. P. da Silva, A. Sundaram, K. M. Svore, A. Vaschillo, Z. Wang, M. Zanner, W. B. Cairncross, C.-A. Chen, D. Crow, H. Kim, J. M. Kindem, J. King, M. McDonald, M. A. Norcia, A. Ryou, M. Stone, L. Wadleigh, K. Barnes, P. Battaglino, T. C. Bohdanowicz, G. Booth, A. Brown, M. O. Brown, K. Cassella, R. Coxe, J. M. Epstein, M. Feldkamp, C. Griger, E. Halperin, A. Heinz, F. Hummel, M. Jaffe, A. M. W. Jones, E. Kapit, K. Kotru, J. Lauigan, M. Li, J. Marjanovic, E. Megidish, M. Meredith, R. Morshead, J. A. Muniz, S. Narayanaswami, C. Nishiguchi, T. Paule, K. A. Pawlak, K. L. Pudenz, D. Rodr´ıguez P´erez, J. Simon, A. Smull, D. Stack, M. Urbanek, R. J. M. van de Veerdonk, Z. Vendeiro, R. T. Weverka, T. Wilkason, T.-Y. Wu, X. Xie, E. Zalys- Geller, X. Zhang, and B. J. Bloom, Fault-tolerant quantum computation with a neutral atom processor, arXiv:2411.11822.

**中文:** [2] 题名译文：使用中性原子处理器进行容错量子计算。

<a id="R003"></a>

**Source:** PDF p.9 · R003

**Original:** [3] M. J. Bedalov, M. Blakely, P. D. Buttler, C. Carnahan, F. T. Chong, W. C. Chung, D. C. Cole, P. Goiporia, P. Gokhale, B. Heim, G. T. Hickman, E. B. Jones, R. A. Jones, P. Khalate, J.-S. Kim, K. W. Kuper, M. T. Lichtman, S. Lee, D. Mason, N. A. Neff-Mallon, T. W. Noel, V. Omole, A. G. Radnaev, R. Rines, M. Saffman, E. Shabtai, M. H. Teo, B. Thotakura, T. Tomesh, and A. K. Tucker, Fault-Tolerant Operation and Materials Science with Neutral Atom Logical Qubits, arXiv:2412.07670.

**中文:** [3] 题名译文：使用中性原子逻辑量子比特实现容错操作和材料科学研究。

<a id="R004"></a>

**Source:** PDF p.9 · R004

**Original:** [4] B. Zhang, G. Liu, G. Bornet, S. P. Horvath, P. Peng, S. Ma, S. Huang, S. Puri, and J. D. Thompson, Leveraging erasure errors in logical qubits with metastable 171Yb atoms, arXiv:2506.13724.

**中文:** [4] 题名译文：利用亚稳态¹⁷¹Yb原子逻辑量子比特中的擦除错误。

<a id="R005"></a>

**Source:** PDF p.9 · R005

**Original:** [5] P. Mathiot, E. Garnaoui, A.-U. Leriche, E. Philip, B. Albrecht, C. Briosne-Fr´ejaville, L. Cardarelli, A. Cornillot, G. Cournez, L. Couturier, J. D. Hond, R. E. Koussaifi, T. Eritzpokoff, F. Fasola, A. A. Gentile, C. Gyurik, C. Hamot, L. Henriet, G. Herc´e, M. Kaicher, L. Lassabli`ere, F.-M. L. R´egent, E. Leroux, Y. Machu, H. Mamann, L. Ortiz, A. Paine, T. Pansiot, A. Peloquin, F. Ponciano, J. Ripoll, R. Selvarajan, A. Signoles, H. Silv´erio, S. Tan, M. Taouzinet, S. Touati, L. Vignoli, A. Browaeys, and P. Scholl, Benchmarking a machinelearning differential equations solver on a neutral-atom logical processor, arXiv:2605.21276.

**中文:** [5] 题名译文：在中性原子逻辑处理器上评测机器学习微分方程求解器。

<a id="R006"></a>

**Source:** PDF p.9 · R006

**Original:** [6] H. Labuhn, D. Barredo, S. Ravets, S. De L´es´eleuc, T. Macr`ı, T. Lahaye, and A. Browaeys, Tunable twodimensional arrays of single Rydberg atoms for realizing quantum Ising models, Nature 534, 667 (2016).

**中文:** [6] 题名译文：用于实现量子伊辛模型的可调二维单里德堡原子阵列。

<a id="R007"></a>

**Source:** PDF p.9 · R007

**Original:** [7] H. Bernien, S. Schwartz, A. Keesling, H. Levine, A. Omran, H. Pichler, S. Choi, A. S. Zibrov, M. Endres, M. Greiner, V. Vuleti´c, and M. D. Lukin, Probing manybody dynamics on a 51-atom quantum simulator, Nature 551, 579 (2017).

**中文:** [7] 题名译文：在51原子量子模拟器上探测多体动力学。

<a id="R008"></a>

**Source:** PDF p.9 · R008

**Original:** [8] A. Browaeys and T. Lahaye, Many-body physics with individually controlled Rydberg atoms, Nat. Phys. 16, 132 (2020).

**中文:** [8] 题名译文：独立控制的里德堡原子中的多体物理。

<a id="R009"></a>

**Source:** PDF p.9 · R009

**Original:** [9] S. Ebadi, T. T. Wang, H. Levine, A. Keesling, G. Semeghini, A. Omran, D. Bluvstein, R. Samajdar, H. Pichler, W. W. Ho, S. Choi, S. Sachdev, M. Greiner, V. Vuleti´c, and M. D. Lukin, Quantum phases of matter on a 256-atom programmable quantum simulator, Nature 595, 227 (2021).

**中文:** [9] 题名译文：256原子可编程量子模拟器中的物质量子相。

<a id="R010"></a>

**Source:** PDF p.9 · R010

**Original:** [10] P. Scholl, M. Schuler, H. J. Williams, A. A. Eberharter, D. Barredo, K.-N. Schymik, V. Lienhard, L.-P. Henry, T. C. Lang, T. Lahaye, A. M. L¨auchli, and A. Browaeys, Quantum simulation of 2D antiferromagnets with hundreds of Rydberg atoms, Nature 595, 233 (2021).

**中文:** [10] 题名译文：使用数百个里德堡原子量子模拟二维反铁磁体。

<a id="R011"></a>

**Source:** PDF p.9 · R011

**Original:** [11] J. Choi, A. L. Shaw, I. S. Madjarov, X. Xie, R. Finkelstein, J. P. Covey, J. S. Cotler, D. K. Mark, H.-Y. Huang, A. Kale, H. Pichler, F. G. S. L. Brand˜ao, S. Choi, and M. Endres, Preparing random states and benchmarking with many-body quantum chaos, Nature 613, 468 (2023).

**中文:** [11] 题名译文：利用多体量子混沌制备随机态并进行基准测试。

<a id="R012"></a>

**Source:** PDF p.9 · R012

**Original:** [12] A. Cao, W. J. Eckner, T. Lukin Yelin, A. W. Young, S. Jandura, L. Yan, K. Kim, G. Pupillo, J. Ye, N. Darkwah Oppong, and A. M. Kaufman, Multi-qubit gates and Schr¨odinger cat states in an optical clock, Nature 634, 315 (2024).

**中文:** [12] 题名译文：光钟中的多量子比特门与薛定谔猫态。

<a id="R013"></a>

**Source:** PDF p.9 · R013

**Original:** [13] A. L. Shaw, R. Finkelstein, R. B.-S. Tsai, P. Scholl, T. H. Yoon, J. Choi, and M. Endres, Multi-ensemble metrology by programming local rotations with atom movements, Nat. Phys. 20, 195 (2024).

**中文:** [13] 题名译文：通过原子移动编程局域旋转实现多系综计量。

<a id="R014"></a>

**Source:** PDF p.9 · R014

**Original:** [14] N. Schlosser, G. Reymond, I. Protsenko, and P. Grangier, Sub-poissonian loading of single atoms in a microscopic dipole trap, Nature 411, 1024 (2001).

**中文:** [14] 题名译文：微观偶极阱中单原子的亚泊松装载。

<a id="R015"></a>

**Source:** PDF p.9 · R015

**Original:** [15] N. Schlosser, G. Reymond, and P. Grangier, Collisional Blockade in Microscopic Optical Dipole Traps, Phys. Rev. Lett. 89, 023005 (2002).

**中文:** [15] 题名译文：微观光学偶极阱中的碰撞阻塞。

<a id="R016"></a>

**Source:** PDF p.9 · R016

**Original:** [16] D. Barredo, S. de L´es´eleuc, V. Lienhard, T. Lahaye, and A. Browaeys, An atom-by-atom assembler of defect-free arbitrary two-dimensional atomic arrays, Science 354, 1021 (2016).

**中文:** [16] 题名译文：逐原子组装任意无缺陷二维原子阵列。

<a id="R017"></a>

**Source:** PDF p.9 · R017

**Original:** [17] M. Endres, H. Bernien, A. Keesling, H. Levine, E. R. Anschuetz, A. Krajenbrink, C. Senko, V. Vuletic, M. Greiner, and M. D. Lukin, Atom-by-atom assembly of defect-free one-dimensional cold atom arrays, Science 354, 1024 (2016).

**中文:** [17] 题名译文：逐原子组装无缺陷一维冷原子阵列。

<a id="R018"></a>

**Source:** PDF p.9 · R018

**Original:** [18] H. Kim, W. Lee, H.-g. Lee, H. Jo, Y. Song, and J. Ahn, In situ single-atom array synthesis using dynamic holographic optical tweezers, Nat. Commun. 7, 13317 (2016).

**中文:** [18] 题名译文：利用动态全息光镊原位合成单原子阵列。

<a id="R019"></a>

**Source:** PDF p.9 · R019

**Original:** [19] L. Pause, T. Preuschoff, D. Sch¨affner, M. Schlosser, and G. Birkl, Reservoir-based deterministic loading of singleatom tweezer arrays, Phys. Rev. Res. 5, L032009 (2023).

**中文:** [19] 题名译文：基于储库的单原子光镊阵列确定性装载。

<a id="R020"></a>

**Source:** PDF p.9–10 · R020

**Original:** [20] M. A. Norcia, H. Kim, W. B. Cairncross, M. Stone, A. Ryou, M. Jaffe, M. O. Brown, K. Barnes, P. Battaglino, T. C. Bohdanowicz, A. Brown, K. Cassella, C.-A. Chen, R. Coxe, D. Crow, J. Epstein, C. Griger, E. Halperin, F. Hummel, A. M. W. Jones, J. M. Kindem, J. King, K. Kotru, J. Lauigan, M. Li, M. Lu, E. Megidish, J. Marjanovic, M. Mc- Donald, T. Mittiga, J. A. Muniz, S. Narayanaswami, C. Nishiguchi, T. Paule, K. A. Pawlak, L. S. Peng, K. L. Pudenz, D. Rodr´ıguez P´erez, A. Smull, D. Stack, M. Urbanek, R. J. M. van de Veerdonk, Z. Vendeiro, L. Wadleigh, T. Wilkason, T.-Y. Wu, X. Xie, E. Zalys- Geller, X. Zhang, and B. J. Bloom, Iterative Assembly of 171Yb Atom Arrays with Cavity-Enhanced Optical Lattices, PRX Quantum 5, 030316 (2024).

**中文:** [20] 题名译文：利用腔增强光晶格迭代组装¹⁷¹Yb原子阵列。

<a id="R021"></a>

**Source:** PDF p.10 · R021

**Original:** [21] F. Gyger, M. Ammenwerth, R. Tao, H. Timme, S. Snigirev, I. Bloch, and J. Zeiher, Continuous operation of large-scale atom arrays in optical lattices, Phys. Rev. Res. 6, 033104 (2024).

**中文:** [21] 题名译文：光晶格中大规模原子阵列的连续运行。

<a id="R022"></a>

**Source:** PDF p.10 · R022

**Original:** [22] J. A. Muniz, D. Crow, H. Kim, J. M. Kindem, W. B. Cairncross, A. Ryou, T. C. Bohdanowicz, C.-A. Chen, Y. Ji, A. M. W. Jones, E. Megidish, C. Nishiguchi, M. Urbanek, L. Wadleigh, T. Wilkason, D. Aasen, K. Barnes, J. M. Bello-Rivas, I. Bloomfield, G. Booth, A. Brown, M. O. Brown, K. Cassella, G. Cowan, J. Epstein, M. Feldkamp, C. Griger, Y. Hassan, A. Heinz, E. Halperin, T. Hofler, F. Hummel, M. Jaffe, E. Kapit, K. Kotru, J. Lauigan, J. Marjanovic, M. Meredith, M. McDonald, R. Morshead, S. Narayanaswami, K. A. Pawlak, K. L. Pudenz, D. Rodr´ıguez P´erez, P. Sabharwal, J. Simon, A. Smull, M. Sorensen, D. T. Stack, M. Stone, L. Taneja, R. J. M. van de Veerdonk, Z. Vendeiro, R. T. Weverka, K. White, T.-Y. Wu, X. Xie, E. Zalys-Geller, X. Zhang, J. King, B. J. Bloom, and M. A. Norcia, Repeated Ancilla Reuse for Logical Computation on a Neutral Atom Quantum Computer, Phys. Rev. X 15, 041040 (2025).

**中文:** [22] 题名译文：在中性原子量子计算机上重复复用辅助原子以实现逻辑计算。

<a id="R023"></a>

**Source:** PDF p.10 · R023

**Original:** [23] Y. Li, Y. Bao, M. Peper, C. Li, and J. D. Thompson, Fast, continuous and coherent atom replacement in a neutral atom qubit array, arXiv:2506.15633.

**中文:** [23] 题名译文：中性原子量子比特阵列中快速、连续、相干的原子替换。

<a id="R024"></a>

**Source:** PDF p.10 · R024

**Original:** [24] N.-C. Chiu, E. C. Trapp, J. Guo, M. H. Abobeih, L. M. Stewart, S. Hollerith, P. L. Stroganov, M. Kalinowski, A. A. Geim, S. J. Evered, S. H. Li, X. Lyu, L. M. Peters, D. Bluvstein, T. T. Wang, M. Greiner, V. Vuleti´c, and M. D. Lukin, Continuous operation of a coherent 3,000- qubit system, Nature 646, 1075 (2025).

**中文:** [24] 题名译文：相干3000量子比特系统的连续运行。

<a id="R025"></a>

**Source:** PDF p.10 · R025

**Original:** [25] J. W. Lis, A. Senoo, W. F. McGrew, F. R¨onchen, A. Jenkins, and A. M. Kaufman, Midcircuit Operations Using the omg Architecture in Neutral Atom Arrays, Phys. Rev. X 13, 041035 (2023).

**中文:** [25] 题名译文：利用omg架构在中性原子阵列中执行线路中途操作。

<a id="R026"></a>

**Source:** PDF p.10 · R026

**Original:** [26] A. Muzi Falconi, R. Panza, S. Sbernardori, R. Forti, R. Klemt, O. Abdel Karim, M. Marinelli, and F. Scazza, Microsecond-Scale High-Survival and Number-Resolved Detection of Ytterbium Atom Arrays, Phys. Rev. Lett. 135, 203402 (2025).

**中文:** [26] 题名译文：镱原子阵列的微秒级高存活率与原子数分辨检测。

<a id="R027"></a>

**Source:** PDF p.10 · R027

**Original:** [27] A. L. Shaw, A. Soper, D. Shadmany, A. Kumar, L. Palm, D.-Y. Koh, V. Kaxiras, L. Taneja, M. Jaffe, D. I. Schuster, and J. Simon, A cavity-array microscope for parallel single-atom interfacing, Nature , 1 (2026).

**中文:** [27] 题名译文：用于并行单原子接口的腔阵列显微镜。

<a id="R028"></a>

**Source:** PDF p.10 · R028

**Original:** [28] S. Ma, G. Liu, P. Peng, B. Zhang, S. Jandura, J. Claes, A. P. Burgers, G. Pupillo, S. Puri, and J. D. Thompson, High-Fidelity Gates and Mid-Circuit Erasure Conversion in an Atomic Qubit, Nature 622, 279 (2023).

**中文:** [28] 题名译文：原子量子比特中的高保真门与线路中途擦除转换。

<a id="R029"></a>

**Source:** PDF p.10 · R029

**Original:** [29] P. Scholl, A. L. Shaw, R. B.-S. Tsai, R. Finkelstein, J. Choi, and M. Endres, Erasure conversion in a highfidelity Rydberg quantum simulator, Nature 622, 273 (2023).

**中文:** [29] 题名译文：高保真里德堡量子模拟器中的擦除转换。

<a id="R030"></a>

**Source:** PDF p.10 · R030

**Original:** [30] R. Lin, H.-S. Zhong, Y. Li, Z.-R. Zhao, L.-T. Zheng, T.-R. Hu, H.-M. Wu, Z. Wu, W.-J. Ma, Y. Gao, Y.-K. Zhu, Z.-F. Su, W.-L. Ouyang, Y.-C. Zhang, J. Rui, M.- C. Chen, C.-Y. Lu, and J.-W. Pan, AI-Enabled Parallel Assembly of Thousands of Defect-Free Neutral Atom Arrays, Phys. Rev. Lett. 135, 060602 (2025).

**中文:** [30] 题名译文：人工智能辅助的数千个无缺陷中性原子阵列并行组装。

<a id="R031"></a>

**Source:** PDF p.10 · R031

**Original:** [31] S. Wang, W. Zhang, T. Zhang, S. Mei, Y. Wang, J. Hu, and W. Chen, Accelerating the Assembly of Defect-Free Atomic Arrays with Maximum Parallelisms, Phys. Rev. Appl. 19, 054032 (2023).

**中文:** [31] 题名译文：以最大并行度加速无缺陷原子阵列的组装。

<a id="R032"></a>

**Source:** PDF p.10 · R032

**Original:** [32] W. Tian, W. J. Wee, A. Qu, B. J. M. Lim, P. R. Datla, V. P. W. Koh, and H. Loh, Parallel Assembly of Arbitrary Defect-Free Atom Arrays with a Multitweezer Algorithm, Phys. Rev. Appl. 19, 034048 (2023).

**中文:** [32] 题名译文：通过多光镊算法并行组装任意无缺陷原子阵列。

<a id="R033"></a>

**Source:** PDF p.10 · R033

**Original:** [33] X. Wei, Z. Li, A. V. Karve, A. L. Shaw, D. I. Schuster, and J. Simon, A 10 Megahertz Spatial Light Modulator, arXiv:2601.08906.

**中文:** [33] 题名译文：10兆赫兹空间光调制器。

<a id="R034"></a>

**Source:** PDF p.10 · R034

**Original:** [34] E. Bytyqi, J. Sinclair, J. Ramette, and V. Vuleti´c, Device for MHz-rate rastering of arbitrary 2D optical potentials, arXiv:2602.16025.

**中文:** [34] 题名译文：用于以兆赫兹速率扫描任意二维光学势的器件。

<a id="R035"></a>

**Source:** PDF p.10 · R035

**Original:** [35] A. Fuhrmanek, R. Bourgain, Y. R. P. Sortais, and A. Browaeys, Light-assisted collisions between a few cold atoms in a microscopic dipole trap, Phys. Rev. A 85, 062708 (2012).

**中文:** [35] 题名译文：微观偶极阱中少量冷原子之间的光辅助碰撞。

<a id="R036"></a>

**Source:** PDF p.10 · R036

**Original:** [36] S. K. Pampel, M. Marinelli, M. O. Brown, J. P. D’Incao, and C. A. Regal, Quantifying Light-Assisted Collisions in Optical Tweezers across the Hyperfine Spectrum, Phys. Rev. Lett. 134, 013202 (2025).

**中文:** [36] 题名译文：跨超精细光谱量化光镊中的光辅助碰撞。

<a id="R037"></a>

**Source:** PDF p.10 · R037

**Original:** [37] D. S. Gr¨un, L. B. Giacomelli, A. Tashchilina, R. Donofrio, F. Borchers, T. Bland, M. J. Mark, and F. Ferlaino, Light-assisted collisions in tweezer-trapped lanthanides, Phys. Rev. Res. 8, 023067 (2026).

**中文:** [37] 题名译文：光镊俘获镧系原子中的光辅助碰撞。

<a id="R038"></a>

**Source:** PDF p.10 · R038

**Original:** [38] T. Gr¨unzweig, A. Hilliard, M. McGovern, and M. Andersen, Near-deterministic preparation of a single atom in an optical microtrap, Nat. Phys. 6, 951 (2010).

**中文:** [38] 题名译文：光学微阱中单原子的近确定性制备。

<a id="R039"></a>

**Source:** PDF p.10 · R039

**Original:** [39] B. J. Lester, N. Luick, A. M. Kaufman, C. M. Reynolds, and C. A. Regal, Rapid production of uniformly filled arrays of neutral atoms, Phys. Rev. Lett. 115, 073003 (2015).

**中文:** [39] 题名译文：快速制备均匀填充的中性原子阵列。

<a id="R040"></a>

**Source:** PDF p.10 · R040

**Original:** [40] M. O. Brown, T. Thiele, C. Kiehl, T.-W. Hsu, and C. A. Regal, Gray-Molasses Optical-Tweezer Loading: Controlling Collisions for Scaling Atom-Array Assembly, Phys. Rev. X 9, 011057 (2019).

**中文:** [40] 题名译文：灰黏团光镊装载：通过控制碰撞扩大原子阵列组装规模。

<a id="R041"></a>

**Source:** PDF p.10 · R041

**Original:** [41] A. Jenkins, J. W. Lis, A. Senoo, W. F. McGrew, and A. M. Kaufman, Ytterbium Nuclear-Spin Qubits in an Optical Tweezer Array, Phys. Rev. X 12, 021027 (2022).

**中文:** [41] 题名译文：光镊阵列中的镱核自旋量子比特。

<a id="R042"></a>

**Source:** PDF p.10 · R042

**Original:** [42] J. Zhu, C. Chen, L. Zhou, X. Xie, C. Jiang, Z. Ding, F. Wu, F. Yang, G. Wang, Q. Gong, P. Zhang, S. Zhang, and P. Peng, High-efficiency loading of 2,400 Ytterbium atoms in optical tweezer arrays, arXiv:2512.19795.

**中文:** [42] 题名译文：光镊阵列中2400个镱原子的高效率装载。

<a id="R043"></a>

**Source:** PDF p.10 · R043

**Original:** [43] M. T. DePue, C. McCormick, S. L. Winoto, S. Oliver, and D. S. Weiss, Unity Occupation of Sites in a 3D Optical Lattice, Phys. Rev. Lett. 82, 2262 (1999).

**中文:** [43] 题名译文：三维光晶格中格点的单位占据。

<a id="R044"></a>

**Source:** PDF p.10 · R044

**Original:** [44] E. Vetsch, S. T. Dawkins, R. Mitsch, D. Reitz, P. Schneeweiss, and A. Rauschenbeutel, Nanofiber-Based Optical Trapping of Cold Neutral Atoms, IEEE J. Sel. Top. Quantum Electron. 18, 1763 (2012).

**中文:** [44] 题名译文：基于纳米光纤的冷中性原子光学俘获。

<a id="R045"></a>

**Source:** PDF p.10 · R045

**Original:** [45] M. Saffman and T. G. Walker, Creating single-atom and single-photon sources from entangled atomic ensembles, Phys. Rev. A 66, 065403 (2002).

**中文:** [45] 题名译文：利用纠缠原子系综创建单原子和单光子源。

<a id="R046"></a>

**Source:** PDF p.10 · R046

**Original:** [46] M. Ebert, A. Gill, M. Gibbons, X. Zhang, M. Saffman, and T. G. Walker, Atomic Fock State Preparation Using Rydberg Blockade, Phys. Rev. Lett. 112, 043602 (2014).

**中文:** [46] 题名译文：利用里德堡阻塞制备原子Fock态。

<a id="R047"></a>

**Source:** PDF p.11 · R047

**Original:** [47] M. Ebert, M. Kwon, T. G. Walker, and M. Saffman, Coherence and Rydberg Blockade of Atomic Ensemble Qubits, Phys. Rev. Lett. 115, 093601 (2015).

**中文:** [47] 题名译文：原子系综量子比特的相干性与里德堡阻塞。

<a id="R048"></a>

**Source:** PDF p.11 · R048

**Original:** [48] A. Gaj, A. T. Krupp, J. B. Balewski, R. L¨ow, S. Hofferberth, and T. Pfau, From molecular spectra to a density shift in dense Rydberg gases, Nat. Commun. 5, 4546 (2014).

**中文:** [48] 题名译文：从分子光谱到稠密里德堡气体中的密度频移。

<a id="R049"></a>

**Source:** PDF p.11 · R049

**Original:** [49] A. Derevianko, P. K´om´ar, T. Topcu, R. M. Kroeze, and M. D. Lukin, Effects of molecular resonances on Rydberg blockade, Phys. Rev. A 92, 063419 (2015).

**中文:** [49] 题名译文：分子共振对里德堡阻塞的影响。

<a id="R050"></a>

**Source:** PDF p.11 · R050

**Original:** [50] M. D. Lukin, M. Fleischhauer, R. Cote, L. M. Duan, D. Jaksch, J. I. Cirac, and P. Zoller, Dipole blockade and quantum information processing in mesoscopic atomic ensembles, Phys. Rev. Lett. 87, 037901 (2001).

**中文:** [50] 题名译文：介观原子系综中的偶极阻塞与量子信息处理。

<a id="R051"></a>

**Source:** PDF p.11 · R051

**Original:** [51] I. S. Madjarov, J. P. Covey, A. L. Shaw, J. Choi, A. Kale, A. Cooper, H. Pichler, V. Schkolnik, J. R. Williams, and M. Endres, High-fidelity entanglement and detection of alkaline-earth Rydberg atoms, Nat. Phys. 16, 857 (2020).

**中文:** [51] 题名译文：碱土里德堡原子的高保真纠缠与检测。

<a id="R052"></a>

**Source:** PDF p.11 · R052

**Original:** [52] A. P. Burgers, S. Ma, S. Saskin, J. Wilson, M. A. Alarc´on, C. H. Greene, and J. D. Thompson, Controlling Rydberg Excitations Using Ion-Core Transitions in Alkaline-Earth Atom-Tweezer Arrays, PRX Quantum 3, 020326 (2022).

**中文:** [52] 题名译文：利用碱土原子光镊阵列中的离子实跃迁控制里德堡激发。

<a id="R053"></a>

**Source:** PDF p.11 · R053

**Original:** [53] A. Cao, T. L. Yelin, W. J. Eckner, N. D. Oppong, and A. M. Kaufman, Autoionization-Enhanced Rydberg Dressing by Fast Contaminant Removal, Phys. Rev. Lett. 134, 133201 (2025).

**中文:** [53] 题名译文：通过快速移除污染原子增强自电离辅助的里德堡缀饰。

<a id="R054"></a>

**Source:** PDF p.11 · R054

**Original:** [54] T. Legrand, X. Wang, M. Simi´c, F. Pausewang, W. Alt, E. Uru˜nuela, M. T. Eiles, and S. Hofferberth, Revealing Electron-Ytterbium Interactions through Rydberg Molecular Spectroscopy, arXiv:2512.20609.

**中文:** [54] 题名译文：通过里德堡分子光谱揭示电子—镱相互作用。

<a id="R055"></a>

**Source:** PDF p.11 · R055

**Original:** [55] S. J. Evered, D. Bluvstein, M. Kalinowski, S. Ebadi, T. Manovitz, H. Zhou, S. H. Li, A. A. Geim, T. T. Wang, N. Maskara, H. Levine, G. Semeghini, M. Greiner, V. Vuleti´c, and M. D. Lukin, High-fidelity parallel entangling gates on a neutral-atom quantum computer, Nature 622, 268 (2023).

**中文:** [55] 题名译文：中性原子量子计算机上的高保真并行纠缠门。

<a id="R056"></a>

**Source:** PDF p.11 · R056

**Original:** [56] G. Liu, G. Bornet, D. Kurdak, M. Xiao, C. Li, B. Zhang, and J. D. Thompson, High-fidelity gates leveraging lowrank Hessian optimization, Manuscript in prep.

**中文:** [56] 题名译文：利用低秩Hessian优化实现高保真门。

<a id="R057"></a>

**Source:** PDF p.11 · R057

**Original:** [57] M. Schlagm¨uller, T. C. Liebisch, F. Engel, K. S. Kleinbach, F. B¨ottcher, U. Hermann, K. M. Westphal, A. Gaj, R. L¨ow, S. Hofferberth, T. Pfau, J. P´erez-R´ıos, and C. H. Greene, Ultracold Chemical Reactions of a Single Rydberg Atom in a Dense Gas, Phys. Rev. X 6, 031020 (2016).

**中文:** [57] 题名译文：稠密气体中单个里德堡原子的超冷化学反应。

<a id="R058"></a>

**Source:** PDF p.11 · R058

**Original:** [58] P. Geppert, M. Alth¨on, D. Fichtner, and H. Ott, Diffusive-like redistribution in state-changing collisions between Rydberg atoms and ground state atoms, Nat. Commun. 12, 3900 (2021).

**中文:** [58] 题名译文：里德堡原子与基态原子变态碰撞中的类扩散再分布。

<a id="R059"></a>

**Source:** PDF p.11 · R059

**Original:** [59] R. M. Potvliege and C. S. Adams, Photo-ionization in faroff-resonance optical lattices, New J. Phys. 8, 163 (2006).

**中文:** [59] 题名译文：远失谐光晶格中的光电离。

<a id="R060"></a>

**Source:** PDF p.11 · R060

**Original:** [60] P. Pillet, W. W. Smith, R. Kachru, N. H. Tran, and T. F. Gallagher, Microwave Ionization of Na Rydberg Levels, Phys. Rev. Lett. 50, 1042 (1983).

**中文:** [60] 题名译文：钠里德堡能级的微波电离。

<a id="R061"></a>

**Source:** PDF p.11 · R061

**Original:** [61] T. F. Gallagher, L. M. Humphrey, W. E. Cooke, R. M. Hill, and S. A. Edelstein, Field ionization of highly excited states of sodium, Phys. Rev. A 16, 1098 (1977).

**中文:** [61] 题名译文：钠高激发态的场电离。

## 术语表

| English | 中文 |
|---|---|
| optical tweezer | 光镊 |
| Rydberg blockade | 里德堡阻塞 |
| autoionization | 自电离 |
| light-assisted collisions (LAC) | 光辅助碰撞 |
| number-resolved imaging | 原子数分辨成像 |
| collective Rabi oscillation | 集体拉比振荡 |
| detuning | 失谐 |
| dephasing | 退相位 |
| gray molasses | 灰黏团冷却 |
| filling fraction | 填充率 |
| two-body loss | 二体损失 |
| superatom | 超原子 |

## 阅读提示

- 图3和图4的实验指标应同时记录 $P(1)$、$P(N>1)$ 与时间。图3比较单原子化时长。图4的亚稳态路线还需冷却和态制备。
- 附录B和C的退相位或二体损失参数用于拟合当前实验。附录D的低损失模型用于探索未来可达性能。比较时分别引用图3、图4或图6对应的条件。
