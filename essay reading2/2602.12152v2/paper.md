# Realization of a cavity-coupled Rydberg array

腔耦合里德伯阵列的实现

Jacopo De Santis, Balázs Dura-Kovács, Mehmet Öncü, Adrien Bouscal, Dimitrios Vasileiadis, and Johannes Zeiher

[arXiv:2602.12152v2 [quant-ph]；PDF 文稿日期：2026 年 10 月 16 日](https://arxiv.org/abs/2602.12152v2)

## 章节目录

[作者与机构](#sec-meta) · [摘要](#sec-abstract) · [引言](#sec-intro) · [实验装置](#sec-setup) · [腔耦合](#sec-cavity) · [里德伯共振](#sec-resonance) · [集体拉比振荡](#sec-rabi) · [结论](#sec-conclusion) · [致谢](#sec-ack) · [数据可用性](#sec-data) · [参考文献](#sec-refs) · [阅读提示与术语](#sec-reading)

## PDF 页码目录

[PDF 1](#S001) · [PDF 2](#S004) · [PDF 3](#S005) · [PDF 4](#S008) · [PDF 5](#S010) · [PDF 6](#S011) · [PDF 7](#S013) · [PDF 8](#R022) · [PDF 9](#R054)

页码按 PDF 文件从 1 起算。第 1 页未印页码；第 2–9 页印刷页码与文件页序一致。跨页段落保留为一组对照，页码入口指向该页的第一个正文或文献段落（可能从前一页开始）。图后的解读及其中的推导由编者补充。

<!-- BEGIN PAPER -->

<a id="sec-meta"></a>

## 作者与机构 / Authors and affiliations

<a id="M001"></a>

**Source:** PDF 第 1 页（首页未印页码） · M001

**Original:** Jacopo De Santis$^{1,2,3,*}$, Balázs Dura-Kovács$^{1,2,3,*}$, Mehmet Öncü$^{1,2,3,*}$, Adrien Bouscal$^{1,2,3,*}$, Dimitrios Vasileiadis$^{1,3,4}$ and Johannes Zeiher$^{3,1,2}$.

1. Max-Planck-Institut für Quantenoptik, 85748 Garching, Germany
2. Munich Center for Quantum Science and Technology (MCQST), 80799 Munich, Germany
3. Fakultät für Physik, Ludwig-Maximilians-Universität, 80799 Munich, Germany
4. Technische Universität München, TUM School of Natural Sciences, 85748 Garching, Germany

(Dated: October 16, 2026)

**中文:** Jacopo De Santis$^{1,2,3,*}$、Balázs Dura-Kovács$^{1,2,3,*}$、Mehmet Öncü$^{1,2,3,*}$、Adrien Bouscal$^{1,2,3,*}$、Dimitrios Vasileiadis$^{1,3,4}$ 和 Johannes Zeiher$^{3,1,2}$。

1. 马克斯·普朗克量子光学研究所，德国加兴 85748
2. 慕尼黑量子科学与技术中心（MCQST），德国慕尼黑 80799
3. 慕尼黑路德维希–马克西米利安大学物理系，德国慕尼黑 80799
4. 慕尼黑工业大学自然科学学院，德国加兴 85748

（文稿日期：2026 年 10 月 16 日）

<a id="sec-abstract"></a>

## 摘要 / Abstract

<a id="S001"></a>

**Source:** PDF 第 1 页（首页未印页码） · S001

**Original:** Scalable quantum computers and quantum networks require the combination of quantum processing nodes with efficient light-matter interfaces to distribute quantum information in local or long-distance quantum networks. Neutral-atom arrays have both been coupled to Rydberg states to enable high-fidelity quantum gates in universal processing architectures, and to optical cavities to realize interfaces to photons. However, combining these two capabilities and coupling atom arrays to highly excited Rydberg states in the mode of an optical cavity has been an outstanding challenge. Here we present a novel cavity-coupled Rydberg array that achieves this long-standing goal. We prepare, detect, and control individual atoms in a scalable optical tweezer array, couple them strongly to the optical mode of a high-finesse optical cavity and excite them in a controlled way to Rydberg states. We show that high-cooperativity coupling to an optical cavity – demonstrated via the dispersive shift of the resonance of the cavity in presence of the atoms – and strong Rydberg interactions – demonstrated via the collective enhancement of Rydberg coupling in the atomic array – can be achieved in our setup at the same spatial location. Our presented experimental platform opens the path to several new directions, including the realization of quantum network nodes, quantum simulation of long-range interacting, open quantum systems and photonic-state engineering leveraging high-fidelity Rydberg control.

**中文:** 可扩展的量子计算机和量子网络需要把量子处理节点与高效的光–物质接口结合起来，以便在局域或长距离量子网络中分发量子信息。中性原子阵列既能耦合到里德伯态，在通用量子处理架构中实现高保真量子门，也能耦合到光学腔，充当与光子对接的接口。然而，要兼具这两种能力，让原子阵列在光学腔模内耦合到高激发里德伯态，仍是一个悬而未决的难题。我们在此展示一种新型腔耦合里德伯阵列，实现了这一长期目标。我们在可扩展的光镊阵列中制备、探测和操控单个原子，使它们与高精细度光学腔的光学模式强耦合，并能以可控的方式将它们激发至里德伯态。我们表明，本装置可在同一空间位置实现与光学腔的高协同性耦合，以及强里德伯相互作用：前者由原子存在时的腔共振色散频移证实，后者由阵列中里德伯耦合的集体增强证实。该实验平台为多个方向开辟了道路，包括实现量子网络节点、对具有长程相互作用的开放量子系统开展量子模拟，以及利用高保真里德伯操控进行光子态工程。

<a id="sec-intro"></a>

## 引言 / Introduction

<a id="S002"></a>

**Source:** PDF 第 1 页（首页未印页码） · S002

**Original:** The realization of efficient and high-quality interfaces between emitters and single photons is a central goal in quantum science [[1](#R001)], and an essential requirement for distributed quantum computing, metrology, or quantum communication, and ultimately a scalable quantum internet [[2](#R002)–[4](#R004)]. Optical cavities are a leading approach to achieving strong coupling between single atoms and single photons in the strong-coupling or high-cooperativity regime of cavity quantum electrodynamics (cQED) [[5](#R005)]. Single- or few-atom cavity-couplings have been leveraged to realize elementary atom-based building blocks of quantum networks, including fast non-destructive detection of atoms [[6](#R006)–[8](#R008)], the creation of entanglement between atoms [[9](#R009)–[11](#R011)] or the realization of photonic entangled states [[12](#R012), [13](#R013)]. Very recently, the capabilities of atomic cQED systems have been expanded by placing arrays of single atoms trapped in optical tweezers inside single-mode cavities [[8](#R008), [14](#R014)–[19](#R019)] or cavity arrays [[20](#R020), [21](#R021)]. In parallel, arrays of atoms coupled to highly excited Rydberg states have rapidly progressed, with advances in quantum computing, quantum simulation and quantum metrology [[22](#R022), [23](#R023)]. In particular, quantum computing based on neutral-atom arrays has become a central focus in the field, with breakthroughs in the realization of high-fidelity gates in different species and qubit implementations [[24](#R024)–[28](#R028)], excellent scalability of the array sizes [[29](#R029)–[33](#R033)] and first demonstrations of logical qubits and circuits [[34](#R034)–[38](#R038)].

**中文:** 在发射体与单光子之间建立高效、高质量的接口，是量子科学的核心目标之一 [[1](#R001)]，也是分布式量子计算、计量或量子通信乃至最终实现可扩展量子互联网的必要条件 [[2](#R002)–[4](#R004)]。在腔量子电动力学（cQED）的强耦合或高协同性区间，光学腔是实现单原子与单光子强耦合的一种主要途径 [[5](#R005)]。单原子或少数原子的腔耦合已用于实现基于原子的量子网络基本组件，包括快速、非破坏性原子探测 [[6](#R006)–[8](#R008)]、原子间纠缠的制备 [[9](#R009)–[11](#R011)]，以及光子纠缠态的生成 [[12](#R012), [13](#R013)]。近来，人们把光镊俘获的单原子阵列置于单模腔 [[8](#R008), [14](#R014)–[19](#R019)] 或腔阵列 [[20](#R020), [21](#R021)] 中，拓展了原子 cQED 系统的能力。与此同时，耦合到高激发里德伯态的原子阵列也在快速发展，推动了量子计算、量子模拟和量子计量 [[22](#R022), [23](#R023)]。其中，基于中性原子阵列的量子计算已成为该领域的研究重点：人们在不同原子种类和量子比特实现方式中制备出高保真量子门 [[24](#R024)–[28](#R028)]，展示了阵列规模的良好可扩展性 [[29](#R029)–[33](#R033)]，并首次演示了逻辑量子比特与逻辑线路 [[34](#R034)–[38](#R038)]。

<a id="S003"></a>

**Source:** PDF 第 1 页（首页未印页码） · S003

**Original:** Complementing the excellent control over individual qubits in Rydberg arrays with an efficient atom-light interface featuring strong coupling between single atoms and single photons opens the path towards remote entanglement between nodes with computing capabilities, which is a cornerstone of scalable neutral-atom-based quantum network nodes [[4](#R004), [39](#R039)–[41](#R041)], smaller-scale logical quantum memories [[42](#R042)], and ultimately distributed quantum computing architectures [[43](#R043)–[45](#R045)]. Promising efforts towards the realization of such a hybrid platform include nano-photonic cavities [[46](#R046), [47](#R047)]. However, the strong electric fields in the vicinity of such devices have to be managed in order to generate Rydberg-based entanglement, which is limited to regions distant from the device [[48](#R048)]. In general, integrating high-fidelity Rydberg coupling with optical cavities poses challenges due to the presence of dielectric surfaces, e.g., in near-planar [[10](#R010), [12](#R012), [13](#R013), [15](#R015)] or fiber-based cavities [[11](#R011), [49](#R049)], or due to the electric field created by the required piezoelectric transducers, which are used to stabilize the length of optical cavities and ensure strong coupling to the atoms. While exciting progress has been made in photonic-state-engineering by ensembles coupled both to the modes of optical cavities and Rydberg states [[50](#R050)–[52](#R052)], these experiments typically do not operate in the single-atom high-cooperativity cQED regime and are lacking single-atom control. Up to now, it has been an outstanding challenge in the field to couple scalable arrays of single atoms to Rydberg states in or even near the mode of optical cavities.

**中文:** 里德伯阵列已经具备出色的单量子比特操控能力。如果再配上能使单原子与单光子强耦合的高效原子–光接口，就有望在具备计算能力的节点之间建立远程纠缠。这是实现基于中性原子的可扩展量子网络节点 [[4](#R004), [39](#R039)–[41](#R041)]、较小规模逻辑量子存储器 [[42](#R042)]，乃至分布式量子计算架构 [[43](#R043)–[45](#R045)] 的基石。利用纳米光子腔 [[46](#R046), [47](#R047)] 构建这类混合平台是一条有希望的路线。然而，要生成基于里德伯态的纠缠，就必须控制这类器件附近的强电场；目前这种纠缠只能在离器件较远的区域实现 [[48](#R048)]。一般来说，在光学腔中实现高保真的里德伯耦合面临两类困难：一是介电表面，例如近乎平面的腔 [[10](#R010), [12](#R012), [13](#R013), [15](#R015)] 或光纤腔 [[11](#R011), [49](#R049)] 中的表面；二是压电换能器产生的电场。光学腔需要这些换能器稳定腔长，以确保腔与原子的强耦合。虽然同时耦合到光学腔模和里德伯态的原子系综已在光子态工程方向取得显著进展 [[50](#R050)–[52](#R052)]，但这类实验通常不在单原子高协同性 cQED 区间工作，也缺乏对单原子的操控。迄今为止，如何在光学腔模内、甚至仅在其附近，将可扩展的单原子阵列耦合到里德伯态，仍是本领域一项未解决的挑战。

<a id="S004"></a>

**Source:** PDF 第 1–2 页（首页未印页码） · S004

**Original:** Here, we overcome several experimental challenges and combine a tweezer array with individual atoms strongly coupled to the optical mode of a high-finesse optical cavity with Rydberg excitation. We prepare, detect, and control individual atoms in a scalable optical tweezer array with up to $48$ traps with high fidelities and couple them strongly to the mode of an optical cavity. We characterize the atom-cavity coupling via the dispersive atom-photon interaction when detuning the cavity from atomic resonance, and show non-destructive state-selective detection using the cavity. Going beyond previous work, we controllably excite Rydberg states at the location of the cavity mode. In particular, we demonstrate that the transition frequency to Rydberg states is only minimally perturbed by the electric fields due to the cavity. Finally, we leverage the arbitrary configurability of the optical tweezers to prepare ensembles of up to four individual atoms in the regime of Rydberg blockade. Optically coupling these blockaded ensembles to a high-lying Rydberg state, we observe a square-root scaling of the Rabi frequency with atom number, a characteristic signature of entangled W-states expected in this regime [[53](#R053), [54](#R054)].

**中文:** 在本文中，我们克服了多项实验难题，把与高精细度光学腔模强耦合的单原子光镊阵列和里德伯激发结合起来。我们在最多含 $48$ 个阱的可扩展光镊阵列中，以高保真度制备、探测和操控单个原子，并使其与光学腔模强耦合。我们将光学腔相对于原子共振失谐，通过原子–光子的色散相互作用表征原子–腔耦合，并展示利用光学腔进行非破坏性态选择探测。在此基础上，我们进一步在腔模所在位置可控地激发里德伯态。特别是，我们表明，光学腔相关电场对里德伯跃迁频率的扰动很小。最后，利用光镊可任意排布的特点，我们制备出最多由四个单原子组成、处于里德伯阻塞区间的系综。用光将这些受阻塞的系综耦合到高激发里德伯态后，我们发现拉比频率随原子数的平方根增长。这是在该区间预期出现的纠缠 W 态的一个特征信号 [[53](#R053), [54](#R054)]。

<a id="sec-setup"></a>

## 实验装置 / Experimental setup

<a id="S005"></a>

**Source:** PDF 第 2–3 页 · S005

**Original:** Our experiments are performed in a new experimental machine based on ${}^{87}\mathrm{Rb}$ atoms, optimized for combining a tweezer array, a near-concentric optical cavity and Rydberg excitations; see [Fig. 1a](#F001). Our tweezer arrays at a wavelength of $1015\,\mathrm{nm}$ are generated using a spatial light modulator, which enables arbitrary tweezer configurations via phase-only modulation [[55](#R055)]. The tweezers are focused in the atomic plane using a microscope objective with a numerical aperture (NA) of $0.6$, resulting in arrays of up to $49$ near diffraction-limited optical tweezers at the center of our optical cavity with a trap depth of approximately $1.2\,\mathrm{mK}$. Fluorescence from the atoms is collected through the same objective and then delivered to a qCMOS camera, yielding a high-signal-to-noise image of individual atoms in the tweezer array for an exposure time of $80\,\mathrm{ms}$; see [Fig. 1b](#F001). By analyzing three subsequent images [[31](#R031)], we find initial loading probabilities of $52.0(2)\%$, imaging fidelities of $99.988(3)\%$ and single-atom survival probabilities as high as $99.88(2)\%$, compatible with other results achieved in alkali atoms; see [Fig. 1d](#F001). The high-finesse cavity is built in a near-concentric configuration, assembled from two mirrors with radius of curvature $R=10.0(1)\,\mathrm{mm}$ <a id="E028"></a>[核对原图](assets/eq028.png) each, and with a mirror separation of $\sim20\,\mathrm{mm}$. The cavity is one-sided with input (output) mirror transmission of $2\,\mathrm{ppm}$ ($30\,\mathrm{ppm}$). This configuration maximizes optical access while simultaneously supporting small optical modes at the cavity center and hence large single-atom cooperativity $C=4g^{2}/\kappa\Gamma$ <a id="E003"></a>[核对原图](assets/eq003.png), where $g$ denotes the vacuum Rabi coupling of the atom to the cavity mode, $\kappa$ the decay rate of the photons out of the cavity, and $\Gamma$ the decay rate of atoms due to photons emitted into free space [[8](#R008), [14](#R014), [56](#R056), [57](#R057)]. In addition to the cavity coupling, we can also controllably excite the atoms to Rydberg states on a two-photon transition via the intermediate $6\mathrm{P}_{3/2}$-state and at interatomic distances where Rydberg blockade is expected; see [Fig. 1c](#F001). In order to ensure mechanical decoupling of the cavity from vibrations of the experimental table and the vacuum chamber, we mount the two mirrors on top of a mechanical vibration isolation tower; see [Fig. 1a](#F001). The combination of stainless steel rings and an ultra-high vacuum compatible fluoroelastomer results in a strong low-passing character of the entire structure. The top part of the tower is manufactured from titanium, which features a low outgassing rate and thus enables long vacuum-limited lifetimes. In fact, we verify that we can hold the atoms in our tweezers under continuous cooling conditions for $322(3)\,\mathrm{s}$ (see [Fig. 1d](#F001)), despite the vicinity of the glued cavity mirror assemblies. At the same time, the metallic titanium platform shields electric fields generated by the piezos used to stabilize the cavity length.

**中文:** 我们使用一套基于铷-87 原子的新装置开展实验。装置专为整合光镊阵列、近共心光学腔和里德伯激发而设计，见[图 1a](#F001)。波长为 $1015\,\mathrm{nm}$ 的光镊阵列由空间光调制器生成；仅对相位进行调制即可任意排布光镊 [[55](#R055)]。数值孔径（NA）为 $0.6$ 的显微物镜将光镊聚焦在原子平面，在腔中心形成最多 $49$ 个接近衍射极限的光镊，阱深约为 $1.2\,\mathrm{mK}$。原子发出的荧光由同一物镜收集，再送往 qCMOS 相机；用 $80\,\mathrm{ms}$ 的曝光时间，即可获得光镊阵列中单原子的高信噪比图像，见[图 1b](#F001)。分析连续拍摄的三幅图像 [[31](#R031)] 后，我们得到 $52.0(2)\%$ 的初始装载概率、$99.988(3)\%$ 的成像保真度，以及高达 $99.88(2)\%$ 的单原子存活概率，与其他碱金属原子实验的结果相符，见[图 1d](#F001)。高精细度腔为近共心构型，由两块曲率半径均为 $R=10.0(1)\,\mathrm{mm}$ [核对原图](assets/eq028.png) 的腔镜组成，镜间距约为 $20\,\mathrm{mm}$。腔采用单侧构型，输入（输出）镜的透射率分别为 $2\,\mathrm{ppm}$（$30\,\mathrm{ppm}$）。这种构型既尽量扩大了光路可用空间，又能在腔中心支持尺寸较小的光学模式，从而获得较大的单原子协同性 $C=4g^{2}/(\kappa\Gamma)$ [核对原图](assets/eq003.png)。其中，$g$ 是原子与腔模之间的真空拉比耦合强度，$\kappa$ 是腔内光子逸出的衰减率，$\Gamma$ 是原子向自由空间发射光子导致的衰减率 [[8](#R008), [14](#R014), [56](#R056), [57](#R057)]。除腔耦合之外，我们还能经 $6\mathrm{P}_{3/2}$ 中间态，通过双光子跃迁把原子可控地激发至里德伯态；原子间距选在预期会发生里德伯阻塞的范围内，见[图 1c](#F001)。为了在机械上隔绝实验台和真空腔体的振动，我们把两块腔镜安装在一座机械隔振塔的顶部，见[图 1a](#F001)。隔振塔由不锈钢环和兼容超高真空的氟弹性体组成，整座结构有很强的低通滤波特性。塔的上部由钛制成，放气率低，因此在真空限制下仍能获得较长的原子寿命。事实上，尽管附近有用胶黏合的腔镜组件，我们验证了在持续冷却条件下，光镊可以俘获原子达 $322(3)\,\mathrm{s}$（见[图 1d](#F001)）。同时，金属钛平台还屏蔽了用于稳定腔长的压电元件所产生的电场。

<a id="F001"></a>

### 图 1：实验装置与阵列生成 / Fig. 1. Experimental setup and array generation

**Placed near:** [S005](#S005) · PDF 第 2 页

**Source:** PDF 第 2 页 · [C001](#C001)

![Fig. 1](assets/fig1.png)

<a id="C001"></a>

**Original caption:** Experimental setup and array generation. **a** Close-up of the optical cavity including the electric-field shielding platform, and atomic array. The counter-propagating dark red (blue) beams along the $x$-axis represent the $1015\,\mathrm{nm}$ ($420\,\mathrm{nm}$) components of the Rydberg excitation. The light red arrow represents the polarizer beam pumping to the state $\ket{F=2,m_{F}=-2}$. The orange arrow represents the Raman beam. The light red shading between the mirrors denotes the cavity mode (not to scale). Along the vertical axis, the optical tweezers are projected through an out-of-vacuum objective (not shown) above the cavity. Atoms from the 2D MOT enter the science region from below, passing through the opening in the science platform, loading a 3D MOT at the center of the cavity. **b** Array of Rydberg-blockaded ensembles of $2\times 2$ tweezers inside the cavity mode volume (red, not to scale), stochastically loaded with ${}^{87}\mathrm{Rb}$ atoms. The magnetic quantization field is aligned with the $x$-axis. The Rydberg blockade disk is indicated in blue. The single-atom coupling to cavity mode $g$, the cavity decay rate $\kappa$, and the free-space atomic decay rate $\Gamma$ are indicated. **c** Level diagram for two atoms, including the Raman, Rydberg, and cavity-coupling transitions. $\ket{g^{\prime}}=\ket{5\mathrm{S}_{1/2},F=2,m_{F}=-2},\ket{g}=\ket{5\mathrm{S}_{1/2},F=1,m_{F}=-1},\ket{e}=\ket{5\mathrm{P}_{3/2},F=3},\ket{i}=\ket{6\mathrm{P}_{3/2},F=3},\ket{r}=\ket{53\mathrm{S}_{1/2}}$ <a id="E001"></a>[核对原图](assets/eq001.png). For a distance $R<R_{b}$ <a id="E002"></a>[核对原图](assets/eq002.png), the Rydberg interaction energy shift $V$ leads to Rydberg blockade. **d** Loading individual atoms in the optical traps, we perform high-fidelity ($99.988(3)\%$) and high-survival ($99.88(2)\%$) imaging with bimodal count histograms. Measurement of the loss dynamics of tweezer-trapped atoms yields a lifetime of $322(3)\,\mathrm{s}$. **e** Starting from atoms optically pumped to the state $\ket{F=2,m_{F}=-2}$ using circularly polarized light, we demonstrate high-fidelity manipulations of the internal states of ${}^{87}\mathrm{Rb}$ via a Raman beam detuned from the $\mathrm{D}_{1}$ line. All errorbars represent the standard error of the mean (s.e.m.).

**中文图注:** 实验装置与阵列生成。**a** 光学腔的局部细节，包括电场屏蔽平台和原子阵列。沿 $x$ 轴反向传播的深红色（蓝色）光束分别代表里德伯激发中的 $1015\,\mathrm{nm}$（$420\,\mathrm{nm}$）分量。浅红色箭头表示将原子抽运到 $\ket{F=2,m_F=-2}$ 的偏振光束，橙色箭头表示拉曼光束。两块腔镜之间的浅红色阴影表示腔模（未按比例绘制）。光镊由腔上方、位于真空腔体之外的物镜（未画出）沿竖直方向投射。二维磁光阱（2D MOT）的原子从下方进入实验区，穿过实验平台的开口，在腔中心装载到三维磁光阱（3D MOT）中。**b** 腔模体积内（红色，未按比例绘制）的里德伯阻塞系综阵列，每个系综由 $2\times2$ 个光镊组成，随机装载铷-87 原子。量子化磁场沿 $x$ 轴；蓝色圆盘表示里德伯阻塞范围。图中标出了单原子–腔模耦合 $g$、腔衰减率 $\kappa$ 以及原子向自由空间的衰减率 $\Gamma$。**c** 两个原子的能级图，包含拉曼跃迁、里德伯跃迁和腔耦合跃迁。$\ket{g'}=\ket{5\mathrm S_{1/2},F=2,m_F=-2}$，$\ket{g}=\ket{5\mathrm S_{1/2},F=1,m_F=-1}$，$\ket{e}=\ket{5\mathrm P_{3/2},F=3}$，$\ket{i}=\ket{6\mathrm P_{3/2},F=3}$，$\ket{r}=\ket{53\mathrm S_{1/2}}$ [核对原图](assets/eq001.png)。当间距满足 $R<R_b$ [核对原图](assets/eq002.png) 时，里德伯相互作用造成的能移 $V$ 导致里德伯阻塞。**d** 将单原子装载到光阱中后，我们以 $99.988(3)\%$ 的成像保真度和 $99.88(2)\%$ 的存活率进行成像，光子计数直方图呈双峰。通过测量光镊俘获原子的损失动力学，得到寿命 $322(3)\,\mathrm s$。**e** 先用圆偏振光把原子光抽运到 $\ket{F=2,m_F=-2}$，再用相对 $\mathrm D_1$ 线失谐的拉曼光束对铷-87 的内态实施高保真操控。所有误差棒均表示均值标准误（s.e.m.）。

<a id="N001"></a>

### 解读｜图 1：从装载到操控，三种跃迁各做什么

> [图 1a](#F001)–c 是装置与能级图，可按实验操作顺序来读：先用磁光阱供给原子，在光镊中随机装载并成像；再用圆偏振光抽运到 $\ket{g'}$，以拉曼光在 $\ket{g'}$ 和 $\ket g$ 之间做相干转动。$780\,\mathrm{nm}$ 腔模探测的是从 $\ket{g'}$ 到 $\ket e$ 的光学跃迁；要操控里德伯相互作用，则走另一条光路，经 $\ket i$ 到 $\ket r$。两条路径共用同一批原子和同一空间区域，承担的任务不同。比较[图 1d](#F001) 的两个数字：成像保真度衡量有无原子的判别，存活率衡量成像后原子是否还在阱中。

<a id="S006"></a>

**Source:** PDF 第 3 页 · S006

**Original:** In order to demonstrate high-fidelity manipulation of the internal atomic states, we first optically pump the atoms to the state $\ket{F=2,m_{F}=-2}$ using a $\sigma^{-}$-polarized beam aligned with the quantization axis ($x$-axis) and stabilized to the $F=2-F^{\prime}=2$ transition in ${}^{87}\mathrm{Rb}$. Subsequently, we drive the $\ket{F=1,m_{F}=-1}$ to $\ket{F=2,m_{F}=-2}$ transition using a Raman beam aligned with the $y$-axis, with an intermediate-state detuning of $\Delta_{\mathrm{R}}=2\pi\times100\,\mathrm{GHz}$ <a id="E004"></a>[核对原图](assets/eq004.png) from the D1 line. We extract a SPAM-corrected $\pi$-pulse fidelity for this transition of 99.2(3)$\%$ from the measured Rabi oscillation at the $\pi$-pulse time. The Raman system uses a combination of a chirped Bragg grating with an electro-optical modulator to generate efficient amplitude modulation [[58](#R058)]. We perform state-selective detection by removal of atoms in $F=2$ to observe Rabi oscillations and thus arbitrary initial-state control at the single-qubit level when combined with phase-control on the Raman beam pair; see [Fig. 1e](#F001). We also use the same Raman beam with a retroreflection mirror in order to drive motional sidebands of the atoms, allowing us to realize Raman sideband cooling down to average motional occupation of $\bar{n}=0.62(15)$ <a id="E005"></a>[核对原图](assets/eq005.png) in one dimension. We note that while Raman cooling is possible in principle in our setup, the measurements presented were achieved without this additional cooling step.

**中文:** 为了验证对原子内态的高保真操控，我们先用沿量子化轴（$x$ 轴）传播的 $\sigma^{-}$ 偏振光，把原子光抽运到 $\ket{F=2,m_F=-2}$。抽运光锁定在铷-87 的 $F=2-F'=2$ 跃迁上。随后，我们用沿 $y$ 轴传播的拉曼光束驱动 $\ket{F=1,m_F=-1}$ 和 $\ket{F=2,m_F=-2}$ 之间的跃迁，其中间态相对 D1 线的失谐为 $\Delta_{\mathrm R}=2\pi\times100\,\mathrm{GHz}$ [核对原图](assets/eq004.png)。取测得的拉比振荡在 $\pi$ 脉冲时刻的结果，校正态制备和测量（SPAM）误差后，得到此跃迁的 $\pi$ 脉冲保真度为 $99.2(3)\%$。拉曼系统结合啁啾布拉格光栅和电光调制器，实现高效的振幅调制 [[58](#R058)]。我们通过移除处于 $F=2$ 的原子进行态选择探测，从而观测拉比振荡；再配合对两束拉曼光相对相位的控制，就可以在单量子比特层面制备任意初态，见[图 1e](#F001)。我们还用同一束拉曼光配合回射镜驱动原子的运动边带，在一维上实施拉曼边带冷却，把平均振动占据数降至 $\bar n=0.62(15)$ [核对原图](assets/eq005.png)。需要说明的是，尽管本装置可以进行拉曼冷却，文中展示的测量都未采用这一步额外的冷却。

<a id="sec-cavity"></a>

## 腔耦合 / Cavity coupling

<a id="S007"></a>

**Source:** PDF 第 3 页 · S007

**Original:** After demonstrating the generation of tweezer arrays as well as high-fidelity preparation and manipulation of atoms, we proceed by showing that they strongly couple to the mode of the optical cavity. We first characterize the cavity without loading atoms using a $780\,\mathrm{nm}$ probe beam coupled into the cavity and detected in transmission using a single-photon counting module (SPCM). We find a free-spectral range of $\mathrm{FSR}=7.65(7)\,\mathrm{GHz}$, yielding a cavity length of $L_{\mathrm{exp}}=19.6(2)\,\mathrm{mm}$ <a id="E006"></a>[核对原图](assets/eq006.png) consistent with our design. To obtain an initial estimate of the cQED parameters of our setup, we measure the photon storage time in the cavity to be $t_{d}=1.44(2)\,\mathrm{\mu s}$, which is equivalent to the cavity full width at half maximum (FWHM) linewidth $\kappa=2\pi\times110(2)\,\mathrm{kHz}$ <a id="E029"></a>[核对原图](assets/eq029.png); see [Fig. 2b](#F002). Combined with the FSR, we find a cavity finesse of $\mathcal{F}=7.0\,(1)\times 10^{4}$ <a id="E007"></a>[核对原图](assets/eq007.png), in good agreement with an independent ringdown measurement obtained by sweeping the probe rapidly across the cavity resonance. To extract the mode shape of the cavity mode, we prepare a stochastically loaded tweezer array with $4\times 12$ traps in the $x-y$-plane, spaced by $4\,\mathrm{\mu m}$ orthogonal to the cavity axis and $12\,\mathrm{\mu m}$ along the cavity axis. We initially increase the probe power coupled into the cavity to a level where the atoms within the mode scatter photons off-resonantly on the cycling transition $F=2-F^{\prime}=3$ in ${}^{87}\mathrm{Rb}$; see [Fig. 2a](#F002). We lower the tweezer depth from the imaging configuration to $0.3\,\mathrm{mK}$, such that this off-resonant scattering heats the atoms in the tweezer array and leads to atom loss at the position of the optical mode. Throughout, the cavity is kept at a fixed detuning $\Delta_{ca}=2\pi\times101(1)\,\mathrm{MHz}$ <a id="E008"></a>[核对原图](assets/eq008.png) with respect to the atomic transition by locking it to a stabilized laser at $840\,\mathrm{nm}$. Scanning the position of the array in the $z$-direction and averaging along the cavity axis, the loss feature reveals a tomographic image of the cavity mode ([Fig. 2b](#F002)) with extracted waists $w_{u}=20(1)\,\mathrm{\mu m}$ and $w_{z}=21(1)\,\mathrm{\mu m}$ <a id="E009"></a>[核对原图](assets/eq009.png) in the $x-y$ plane and $z$-direction, respectively. Combining these measurements, we extract an expected maximal cooperativity on the cycling transition of $C_{\mathrm{th}}=6\mathcal{F}\lambda^{2}/(\pi^{3}w_{u}w_{z})\approx 20(1)$ <a id="E010"></a>[核对原图](assets/eq010.png).

**中文:** 在展示了光镊阵列的生成以及原子的高保真制备与操控之后，我们进一步证明原子与光学腔模强耦合。首先在不装载原子的情况下表征光学腔：将一束 $780\,\mathrm{nm}$ 的探测光耦合入腔，用单光子计数模块（SPCM）探测透射光。测得自由光谱范围 $\mathrm{FSR}=7.65(7)\,\mathrm{GHz}$，对应的腔长 $L_{\mathrm{exp}}=19.6(2)\,\mathrm{mm}$ [核对原图](assets/eq006.png) 与设计相符。为初步估算装置的 cQED 参数，我们测得腔内光子储存时间为 $t_d=1.44(2)\,\mathrm{\mu s}$，对应的腔线宽（半高全宽，FWHM）为 $\kappa=2\pi\times110(2)\,\mathrm{kHz}$ [核对原图](assets/eq029.png)，见[图 2b](#F002)。结合 FSR，可得腔的精细度 $\mathcal F=7.0(1)\times10^4$ [核对原图](assets/eq007.png)，与快速扫过腔共振得到的独立腔衰荡测量结果吻合。为了提取腔模的空间形状，我们在 $x-y$ 平面上制备一个随机装载的 $4\times12$ 光镊阵列，垂直于腔轴的间距为 $4\,\mathrm{\mu m}$，沿腔轴的间距为 $12\,\mathrm{\mu m}$。我们先提高耦合进腔的探测光功率，使腔模内的铷-87 原子在 $F=2-F'=3$ 循环跃迁上发生非共振光子散射，见[图 2a](#F002)。再把光镊阱深从成像时的设置降到 $0.3\,\mathrm{mK}$，使非共振散射加热光镊中的原子，导致腔模位置处发生原子损失。整个过程中，我们把腔锁到一台稳频的 $840\,\mathrm{nm}$ 激光器上，让腔相对于原子跃迁保持固定失谐 $\Delta_{ca}=2\pi\times101(1)\,\mathrm{MHz}$ [核对原图](assets/eq008.png)。沿 $z$ 方向扫描阵列位置、并沿腔轴做平均，所得原子损失分布给出了腔模的层析图像（[图 2b](#F002)）。由此提取出在 $x-y$ 平面内和沿 $z$ 方向的束腰，分别为 $w_u=20(1)\,\mathrm{\mu m}$ 和 $w_z=21(1)\,\mathrm{\mu m}$ [核对原图](assets/eq009.png)。综合这些测量，我们得到循环跃迁上预期的最大协同性 $C_{\mathrm{th}}=6\mathcal F\lambda^2/(\pi^3w_uw_z)\approx20(1)$ [核对原图](assets/eq010.png)。

<a id="F002"></a>

### 图 2：腔的几何构型与原子–腔相互作用 / Fig. 2. Cavity geometry and atom–cavity interaction

**Placed near:** [S007](#S007) · PDF 第 3 页

**Source:** PDF 第 4 页 · [C002](#C002)

![Fig. 2](assets/fig2.png)

<a id="C002"></a>

**Original caption:** Cavity geometry and atom-cavity interaction. **a** Relevant levels to probe the cavity spectrum. The probe beam, resonant with the cavity, is detuned from the $\mathrm{D}_{2}$-cycling transition by $\Delta_{ca}$ and the probe is varied around that point by $\Delta_{pc}$. Atoms in $F=1$ act as spectators not coupled to the cavity. **b** Left panel: Photon storage time in the cavity. An exponential fit yields a decay time of $t_{d}=1.44(2)\,\mathrm{\mu s}$, corresponding to a cavity FWHM of $\kappa=2\pi\times110(2)\,\mathrm{kHz}$ <a id="E012"></a>[核对原图](assets/eq012.png). Right panel: Tomographic atom loss measurement while scanning the array position in the $z$-direction and averaging along the cavity direction. We obtain a image scan of the cavity mode, from which we extract cavity waists of $w_{u}=20(1)\,\mathrm{\mu m}$ and $w_{z}=21(1)\,\mathrm{\mu m}$ <a id="E013"></a>[核对原图](assets/eq013.png). **c** Characterization of the cavity through dispersive shift measurements. The main panel shows the dispersive cavity shift after driving the system from $\ket{F=2,m_{F}=-2}$ to $\ket{F=1,m_{F}=-1}$ using a microwave Rabi pulse with variable duration (orange). The sinusoidal variation reflects the number of atoms in $F=2$ coupled to the cavity. The state-selective cavity measurement is in good agreement with a destructive state-selective fluorescence measurement of the atoms performed in the same sequence after pushing all atoms in $F=2$. Left inset: Lorentzian cavity lineshapes with (orange) and without atoms (grey) together with Lorentzian fits used to extract the cavity shift in the main panel. Orange (grey) ticks indicate the position of the cavity resonance with (without) atoms. Right inset: Atom number-resolved shift extracted from two curves shown in the main panel. We find the expected linear relation between atom number and cavity shift. All errorbars for population measurements represent the standard error of the mean (s.e.m.). For the cavity shift measurements, the error represents the 1-sigma confidence interval for the resonance positions extracted from the fits.

**中文图注:** 腔的几何构型与原子–腔相互作用。**a** 探测腔谱所涉及的能级。与腔共振时，探测光相对于 $\mathrm D_2$ 循环跃迁的失谐为 $\Delta_{ca}$；探测光在这个频点附近扫描，扫描失谐为 $\Delta_{pc}$。处于 $F=1$ 的原子不与腔耦合，充当旁观者。**b** 左图：腔内光子储存时间。指数拟合得到衰减时间 $t_d=1.44(2)\,\mathrm{\mu s}$，对应腔的半高全宽 $\kappa=2\pi\times110(2)\,\mathrm{kHz}$ [核对原图](assets/eq012.png)。右图：沿 $z$ 方向扫描阵列位置并沿腔轴取平均，对原子损失做层析测量。扫描得到腔模图像，由此提取出束腰 $w_u=20(1)\,\mathrm{\mu m}$ 和 $w_z=21(1)\,\mathrm{\mu m}$ [核对原图](assets/eq013.png)。**c** 通过色散频移表征光学腔。主图显示用不同时长的微波拉比脉冲（橙色）驱动系统从 $\ket{F=2,m_F=-2}$ 到 $\ket{F=1,m_F=-1}$ 后测得的腔色散频移。其正弦变化反映了与腔耦合的 $F=2$ 原子数。腔的态选择测量与同一序列中吹除所有 $F=2$ 原子后进行的破坏性态选择荧光测量吻合良好。左侧插图：有原子（橙色）和无原子（灰色）时的洛伦兹型腔谱线，以及用来提取主图中腔频移的洛伦兹拟合。橙色（灰色）刻线标出有（无）原子时的腔共振位置。右侧插图：由主图的两条曲线提取出的、按原子数分辨的频移。结果符合预期的原子数与腔频移之间的线性关系。布居测量的误差棒均表示均值标准误；腔频移测量的误差表示从拟合中得到的共振位置的 $1\sigma$ 置信区间。

<a id="N002"></a>

### 解读｜图 2a–b：用时间和空间两把尺子量腔

> 以强度或光子数衰减计，关掉驱动后有 $n(t)=n(0)e^{-\kappa t}$，于是 $t_d=1/\kappa$。把角频率线宽换成普通频率，$1/(2\pi t_d)\simeq110\,\mathrm{kHz}$；再用自由光谱范围除以该线宽，就得到精细度。对近真空线性腔，由往返时间还能得到腔长。束腰来自另一项测量：此时特意提高探测光功率、降低阱深，用散射造成的原子损失标出腔模位置；稍后读取腔频移时，探测光功率会调低。
 原文依据见[光子储存时间与线宽](#E029)、[腔精细度](#E007)。

$$
L_{\rm exp}=\frac{c}{2\,\mathrm{FSR}}\simeq19.6\,\mathrm{mm},
\qquad \mathcal F=\frac{\mathrm{FSR}}{\kappa/(2\pi)}\simeq 7.0\times10^4.
$$

<a id="S008"></a>

**Source:** PDF 第 3–4 页 · S008

**Original:** After completing the alignment of the array with the cavity mode, we reduce the probe power coupled into the cavity. In this configuration, the atoms prepared in $\ket{F=2,m_{F}=-2}$ couple dispersively to the cavity resonance at minimal atom loss, leading to an expected atom-number dependent shift of the cavity resonance given by $\delta_{N}~=~NC(\Gamma\kappa/4\Delta_{ca})=N(g^{2}/\Delta_{ca})$ <a id="E011"></a>[核对原图](assets/eq011.png) [[56](#R056)]. The cavity shift is measured by scanning the probe beam across the cavity resonance and comparing the resonance positions with and without the atoms present in the cavity; see [Fig. 2c](#F002) left inset. Here, a single trace is obtained by stepping the probe through different $\Delta_{pc}$ and recording the counts on the SPCM for an integration time of $100\,\mathrm{\mu s}$. To obtain an experimental estimate of the cavity cooperativity, we precisely control the number of atoms coupled to the cavity mode using a microwave drive on the $\ket{F=2,m_{F}=-2}$ to $\ket{F=1,m_{F}=-1}$ transition; see [Fig. 2c](#F002). The cavity shift exhibits a clean sinusoidal variation as a function of the Rabi drive duration, directly reflecting the effective number of atoms in $F=2$ coupled to the cavity and thus establishing a non-destructive state-selective atom number probe. We furthermore find excellent correlation with a destructive measurement of the atoms in $F=1$ in the same sequence after pushing atoms in $F=2$ and taking a fluorescence image; see [Fig. 2 c](#F002), right inset.

**中文:** 阵列与腔模对准后，我们降低耦合入腔的探测光功率。在这一配置下，制备在 $\ket{F=2,m_F=-2}$ 的原子与腔共振发生色散耦合，原子损失很小。预期腔共振会产生随原子数变化的频移 $\delta_N=NC(\Gamma\kappa/4\Delta_{ca})=N(g^2/\Delta_{ca})$ [核对原图](assets/eq011.png) [[56](#R056)]。我们用探测光扫过腔共振，比较腔内有原子和无原子时的共振位置，从而测得频移，见[图 2c](#F002) 左侧插图。采集一条谱线时，逐点改变探测光的 $\Delta_{pc}$，并在每个点用 SPCM 积分计数 $100\,\mathrm{\mu s}$。为了从实验估算腔协同性，我们用微波驱动 $\ket{F=2,m_F=-2}$ 和 $\ket{F=1,m_F=-1}$ 之间的跃迁，精确控制与腔模耦合的原子数，见[图 2c](#F002)。腔频移随拉比驱动时长呈清晰的正弦变化，直接反映了与腔耦合的 $F=2$ 有效原子数，由此实现了非破坏性的态选择原子数探测。此外，在同一测量序列中，我们吹除 $F=2$ 的原子，再通过荧光成像对 $F=1$ 的原子进行破坏性测量，发现两种测量的结果高度相关，见[图 2c](#F002) 右侧插图。

<a id="N003"></a>

### 解读｜色散频移：从二阶修正到原子数读出

> 在弱探测下，原子基本处于未饱和区。若原子与腔的失谐量 $\lvert\Delta_{ca}\rvert$ 远大于相关线宽以及集体耦合强度 $\sqrt{\sum_j\lvert g_j\rvert^2}$，就可作色散近似。此时，腔光子态通过耦合强度 $g$ 与原子激发态虚跃迁；二阶能量修正等于耦合矩阵元的平方除以未扰动能级差。按本文的失谐约定，每个原子的贡献为 $g^2/\Delta_{ca}$。多个弱激发原子的贡献相加；不等耦合时应对各原子的 $\lvert g_j\rvert^2$ 求和。微波脉冲把原子从参与读出的 $F=2$ 转到远离探测共振的 $F=1$，因此[图 2c](#F002) 的频移跟随 $F=2$ 的布居变化。荧光读出用来交叉核对这一关系；本实验的色散测量分辨的是有效总布居。
 原文依据见[原子数依赖的色散频移](#E011)。

$$
\delta_N\simeq\sum_j\frac{\lvert g_j\rvert^2}{\Delta_{ca}}\simeq N_{\mathrm{eff}}\frac{g^2}{\Delta_{ca}}.
$$

<a id="S009"></a>

**Source:** PDF 第 4 页 · S009

**Original:** Extracting the cooperativity from these measurements requires the effective number of atoms $N_{\mathrm{eff}}$ coupled to the cavity mode. This number is obtained as $N_{\mathrm{eff}}=\alpha N$, with the correction factor $\alpha=0.23(1)$ <a id="E014"></a>[核对原图](assets/eq014.png) determined from the precise tomographic measurement of the mode and the array parameters in combination with the total atom number in the array, $N$, measured in fluorescence. The correction factor includes the reduction of the coupling due to contributions from the Gaussian transverse mode shape ($0.47(1)$, calculated from the data in [Fig. 2b](#F002)) as well as the averaging over the $\cos^{2}$-axial standing wave of the cavity mode ($0.5$) [[59](#R059)]. Combining the correction factor with the precisely determined cavity shift, we obtain an effective shift per atom of $\bar{\delta}_{1}=\delta_{N}/N_{\mathrm{eff}}=\delta_{N}/(\alpha N)=2\pi\times15.8(6)\,\mathrm{kHz}$ <a id="E015"></a>[核对原图](assets/eq015.png). This yields an estimate for the single-atom cavity coupling of $g=2\pi\times1.26(2)\,\mathrm{MHz}$ <a id="E016"></a>[核对原图](assets/eq016.png). Combined with the cavity linewidth $\kappa$ extracted from the photon storage time and the known decay rate $\Gamma$ of ${}^{87}\mathrm{Rb}$, we determine a lower bound for the cooperativity of our system of $C=4g^{2}/\kappa\Gamma=9.6(4)$ <a id="E017"></a>[核对原图](assets/eq017.png). Our cavity thus operates deep in the single-atom high-cooperativity cQED regime. We attribute the discrepancy with the expected cooperativity $C_{\mathrm{th}}$ mostly to reduction of the coupling for our magnetic field configuration, cavity polarization and alignment of the array, and leave their optimization to future work.

**中文:** 要从这些测量中提取协同性，需要知道与腔模耦合的有效原子数 $N_{\mathrm{eff}}$。我们取 $N_{\mathrm{eff}}=\alpha N$，其中，总原子数 $N$ 由荧光测量得到，修正因子 $\alpha=0.23(1)$ [核对原图](assets/eq014.png) 则根据精确测得的腔模层析图和阵列参数确定。此修正因子计入了横向高斯模形对耦合的削弱（根据[图 2b](#F002) 的数据算得为 $0.47(1)$），以及对腔模轴向 $\cos^2$ 驻波取平均的影响（$0.5$）[[59](#R059)]。将修正因子和精确测得的腔频移结合，得到每个原子引起的有效频移 $\bar{\delta}_{1}=\delta_N/N_{\mathrm{eff}}=\delta_N/(\alpha N)=2\pi\times15.8(6)\,\mathrm{kHz}$ [核对原图](assets/eq015.png)，由此估算出单原子–腔耦合强度 $g=2\pi\times1.26(2)\,\mathrm{MHz}$ [核对原图](assets/eq016.png)。再结合由光子储存时间求得的腔线宽 $\kappa$ 和铷-87 已知的衰减率 $\Gamma$，我们确定了装置协同性的一个下界：$C=4g^{2}/(\kappa\Gamma)=9.6(4)$ [核对原图](assets/eq017.png)。因此，本装置的光学腔已深入单原子高协同性的 cQED 区间。我们认为，实测值与预期协同性 $C_{\mathrm{th}}$ 的差异，主要是本实验的磁场配置、腔偏振和阵列对准使耦合减弱所致；这些因素将在后续工作中优化。

<a id="N004"></a>

### 解读｜如何从频移得到协同性下界

> 用横向权重 $0.47(1)$ 和驻波平均 $0.5$ 估计 $\alpha\simeq0.23$。把总频移除以 $\alpha N$，得到有效单原子频移 $\bar\delta_1$；再由 $\bar\delta_1=g^2/\Delta_{ca}$ 反推 $g$。最后用腔线宽和原子自由空间衰减率计算 $C$。$\bar\delta_1$ 和 $\Delta_{ca}$ 若均用普通频率代入，结果直接是 $g/(2\pi)$。作者把 $9.6(4)$ 报为下界；用束腰和精细度估出的 $20(1)$ 对应理想循环跃迁的最大值，偏振、磁场与对准会影响两者的比较。
 原文依据见[耦合权重](#E014)、[有效单原子频移](#E015)和[协同性](#E017)。

$$
\frac{g}{2\pi}\simeq\sqrt{(0.0158\,\mathrm{MHz})(101\,\mathrm{MHz})}\simeq 1.26\,\mathrm{MHz}.
$$

<a id="sec-resonance"></a>

## 里德伯共振 / Rydberg resonance

<a id="S010"></a>

**Source:** PDF 第 4–5 页 · S010

**Original:** Exciting Rydberg atoms in the cavity poses a substantial challenge due to the vicinity of the dielectric cavity mirror substrates as well as the piezoelectric transducers required to control the length of the cavity. In our near-concentric cavity geometry, effects coming from the mirror surfaces are expected to be small due to the large mirror separation. However, voltages of up to $125\,\mathrm{V}$ may be applied at the piezos at a distance of approximately $10\,\mathrm{mm}$ from the location of the tweezer array and the cavity mode. Rydberg states can couple to this electric field via their strong DC-polarizability, which results in detrimental, fluctuating resonances and long-term drifts at a scale of up to $1\,\mathrm{GHz}$. Conversely, exciting Rydberg atoms enables precise probing of the local electric field environment at the location of the atoms [[60](#R060), [61](#R061)]. To characterize the effectiveness of our titanium platform to shield electric fields generated by the piezos, we couple to the state $53\mathrm{S}_{1/2}$ starting from the $5\mathrm{S}_{1/2}$ ground state. We employ an off-resonant two-photon excitation from the intermediate $6\mathrm{P}_{3/2}$ state involving a blue photon at $420\,\mathrm{nm}$ on the lower leg and a near-infrared photon at $1015\,\mathrm{nm}$ on the upper leg; see [Fig. 3a](#F003). We note that, at our tweezer wavelength, the Rydberg states are antitrapped. To mitigate trap-induced resonance asymmetries due to this trapping mismatch, we rapidly turn off the tweezers during the spectroscopy pulse and apply approximate $\pi$-pulses while scanning the two-photon detuning; see inset of [Fig. 3b](#F003). Tracking the position of the resonance as function of the applied voltage to the piezo, we find only small total shifts on the order of $100\,\mathrm{kHz}$ peak to peak for voltages up to $125\,\mathrm{V}$, in line with the expectation obtained from a 3D finite-element simulation of the electric field configuration at the location of the atoms performed with COMSOL on our manufacturing CAD model. This strong suppression of the electric field is further illustrated in [Fig. 3c](#F003) by finite-element electrostatics simulations comparing the field as a function of the distance from the piezo in the cases of shielded and unshielded piezos. We find that our simple design of burying the piezo in the metallic titanium platform leads to a suppression of the electric field at the position of atoms by more than one order of magnitude, resulting in a reduction of the expected resonance shifts from the $100\,\mathrm{MHz}$-range to approximately $100\,\mathrm{kHz}$. Furthermore, we note that it is unlikely that applying voltages as high as $125\,\mathrm{V}$ will be required to keep the cavity at the working point. In fact, we have confirmed that long term drifts of the cavity resonance can be compensated by controlled heating of the cavity mounts, allowing the piezos to always work in the same limited voltage range. We anticipate that the small modulations required on top of such a large, thermally regulated cavity length, will render fluctuations of the Rydberg resonance completely irrelevant.

**中文:** 在腔内激发里德伯原子相当困难，因为原子附近有介电腔镜基底，也有控制腔长所需的压电换能器。在我们的近共心腔构型中，镜间距较大，因此预期镜面带来的影响较小。然而，压电元件离光镊阵列及腔模所在的位置仅约 $10\,\mathrm{mm}$，施加在其上的电压可高达 $125\,\mathrm{V}$。里德伯态的直流极化率很大，因而会与这一电场耦合，造成有害的共振波动与长期漂移，幅度可达 $1\,\mathrm{GHz}$。反过来，激发原子到里德伯态也能精确探测原子所在位置的局部电场环境 [[60](#R060), [61](#R061)]。为了表征钛平台屏蔽压电元件电场的效果，我们从 $5\mathrm{S}_{1/2}$ 基态出发，耦合到 $53\mathrm{S}_{1/2}$ 态。我们经失谐的 $6\mathrm{P}_{3/2}$ 中间态做双光子激发：下支跃迁使用 $420\,\mathrm{nm}$ 蓝光光子，上支跃迁使用 $1015\,\mathrm{nm}$ 近红外光子，见[图 3a](#F003)。在本实验的光镊波长下，里德伯态处于反俘获状态。为减小两种态所受俘获势不同造成的谱线不对称，我们在光谱脉冲期间迅速关闭光镊，用近似 $\pi$ 脉冲扫描双光子失谐，见[图 3b](#F003) 插图。逐点追踪共振位置与压电元件所加电压的关系后，我们发现即使电压升至 $125\,\mathrm{V}$，总频移的峰峰值也仅为 $100\,\mathrm{kHz}$ 量级。这与在 COMSOL 中利用装置的制造 CAD 模型、对原子所在位置的电场分布进行三维有限元模拟的预期相符。[图 3c](#F003) 的静电有限元模拟进一步说明了电场受到的强烈抑制：图中比较了屏蔽和未屏蔽两种情况下电场随距压电元件距离的变化。将压电元件埋入金属钛平台这一简单设计，可以把原子所在位置的电场压低一个数量级以上，使预期的共振频移从 $100\,\mathrm{MHz}$ 量级降至约 $100\,\mathrm{kHz}$。此外，维持腔在工作点上不大可能需要高达 $125\,\mathrm{V}$ 的电压。我们已证实，可以通过受控加热腔镜支架来补偿腔共振的长期漂移，使压电元件始终工作在同一个有限的电压范围内。我们预计，在用温控调节腔长的大尺度漂移后，只需给压电元件施加很小的调制，里德伯共振的波动就可以忽略不计。

<a id="F003"></a>

### 图 3：电场屏蔽 / Fig. 3. Electric field shielding

**Placed near:** [S010](#S010) · PDF 第 4 页

**Source:** PDF 第 5 页 · [C003](#C003)

![Fig. 3](assets/fig3.png)

<a id="C003"></a>

**Original caption:** Electric field shielding. **a** Rydberg excitation scheme. We couple the Rydberg state $53\mathrm{S}_{1/2}$ starting from the ground state $5\mathrm{S}_{1/2}$ via the intermediate state $6\mathrm{P}_{3/2}$ with an intermediate-state detuning of $\Delta=2\pi\times2\,\mathrm{GHz}$ <a id="E018"></a>[核对原图](assets/eq018.png) via lasers at $420\,\mathrm{nm}$ and $1015\,\mathrm{nm}$. **b** We measure the Rydberg resonance position $\delta_{\mathrm{res}}$ as a function of the applied voltage to the piezos, $U$. With both piezos driven symmetrically, we find only a weak shift that agrees well with our ab-initio modeling of the cavity assembly including the electric field shield when including a small offset electric field at zero piezo voltage (solid line). The inset shows the resonance scan at each piezo voltage from which we extract the shift from a fit and recording the position of the peak. The error represents the 1-sigma confidence interval for the resonance positions extracted from the fits. **c** Comparison of the electric field at the position of the atoms in a configuration where the mirrors sit on exposed piezos (light green) with our configuration where they are buried in a titanium platform (dark green). Top: Case where only one piezo is driven to $100\,\mathrm{V}$. Bottom: Symmetric case where both piezos are driven. The weak dependence observed in b is hence a direct consequence of our shielding of the piezo. We find that a suppression of the electric field by more than one order of magnitude is achieved, which corresponds to close to three orders of magnitude suppression of the resonance shifts (right axis).

**中文图注:** 电场屏蔽。**a** 里德伯激发方案。用 $420\,\mathrm{nm}$ 和 $1015\,\mathrm{nm}$ 激光，从 $5\mathrm S_{1/2}$ 基态经 $6\mathrm P_{3/2}$ 中间态耦合至 $53\mathrm S_{1/2}$ 里德伯态；中间态失谐为 $\Delta=2\pi\times2\,\mathrm{GHz}$ [核对原图](assets/eq018.png)。**b** 测量里德伯共振位置 $\delta_{\mathrm{res}}$ 随压电元件所加电压 $U$ 的变化。对称驱动两个压电元件时，频移很小；对含电场屏蔽结构的腔组件进行第一性原理建模，在计入压电电压为零时的一小部分偏置电场后，模型结果（实线）与测量吻合良好。插图显示各电压下的共振扫描；通过拟合峰位提取频移。误差表示从拟合中得到的共振位置的 $1\sigma$ 置信区间。**c** 对比两种构型下原子位置处的电场：腔镜装在外露的压电元件上（浅绿色），以及本装置采用的将压电元件埋入钛平台的构型（深绿色）。上图：仅驱动一个压电元件至 $100\,\mathrm V$。下图：两个压电元件对称驱动。由此可见，b 中观察到的电压依赖很弱，直接得益于对压电元件的屏蔽。电场强度压低了一个数量级以上，相应的共振频移降低了近三个数量级（右轴）。

<a id="N005"></a>

### 解读｜图 3：用里德伯谱线测残余电场

> 先关光镊，再施加近似 $\pi$ 脉冲并扫描双光子失谐，以激发谱线的峰位追踪共振。中间态失谐足够大时，$6\mathrm{P}_{3/2}$ 主要作为虚中间态。弱直流电场下的二阶斯塔克频移近似与 $E^2$ 成正比；若真实电场为残余场与压电元件电场之和，平方后还包含交叉项。这解释了为什么[图 3b](#F003) 用非零偏置场拟合，也解释了屏蔽对频移的改善可以比对电场的改善更显著。[图 3b](#F003) 的约 $100\,\mathrm{kHz}$ 峰峰频移是实测量；[图 3c](#F003) 中屏蔽与未屏蔽的对比来自静电有限元模拟。
 谱线与屏蔽对照见[图 3b–c](#F003)。

$$
\delta\nu(E)-\delta\nu(E_0)\ \propto\ \lvert\mathbf E_0+\mathbf E_{\rm piezo}\rvert^2-\lvert\mathbf E_0\rvert^2.
$$

<a id="sec-rabi"></a>

## 集体拉比振荡 / Collective Rabi oscillations

<a id="S011"></a>

**Source:** PDF 第 5–6 页 · S011

**Original:** With stable Rydberg resonances established, we finally demonstrate the controlled excitation of Rydberg states in an interacting regime at the location of the cavity mode. Specifically, we adapt the tweezer pattern to feature groups of atoms separated by approximately $3.2\,\mathrm{\mu m}$, within the expected blockade radius of $R_{b}=5.8\,\mathrm{\mu m}$ for the Rydberg state $53\mathrm{S}_{1/2}$ at our expected Rabi frequency $\Omega_{\mathrm{Ryd}}\simeq 2\pi\times1\,\mathrm{MHz}$ <a id="E019"></a>[核对原图](assets/eq019.png). When suddenly switching on the Rydberg coupling under these conditions, we observe coherent Rabi oscillations between the ground and Rydberg states, which are not trapped and thus lost from our tweezers before detection. We group the data according to the atom number obtained from a first image taken before the Rydberg excitation. Limiting the maximum number of lost atoms to one in a second image after the dynamics, we extract the probability of creating a single Rydberg excitation as a function of the initial atom number; see [Fig. 4a](#F004). Double Rydberg excitation due to imperfect blockade or atom loss in the tweezers due to heating lead to a small fraction of $7\%$ of the events where two or more atoms are lost. We note that the oscillation onset delay at $t=0$ comes from the finite rise time of the switching AOM. Fitting a damped oscillation to the data for $N=1$ atom per group, we extract $\Omega_{\mathrm{Ryd}}=2\pi\times0.820(4)\,\mathrm{MHz}$, with a dephasing rate $\Gamma_{\mathrm{Ryd}}=2\pi\times0.12(2)\,\mathrm{MHz}$ <a id="E024"></a>[核对原图](assets/eq024.png). The residual dephasing is likely due to a combination of inhomogeneity of the coupling due to excitation beam size and finite atom temperature. Furthermore, we find that the Rabi frequency increases with the initial atom number $N$ in a four-tweezer group with a characteristic dependence of the coupling strength, $\Omega_{N}=\Omega_{\mathrm{Ryd}}\sqrt{N}$ <a id="E025"></a>[核对原图](assets/eq025.png), signaling the coupling to the multi-partite entangled W-state [[53](#R053), [54](#R054)]; see [Fig. 4b](#F004). To verify the minimal impact of the electric field also in this Rabi oscillation measurement, we perform the same sequence while scanning the cavity piezos between $20\,\mathrm{V}$ and $100\,\mathrm{V}$ with a triangle ramp at a frequency of $42\,\mathrm{Hz}$. Extracting the dephasing time of the Rabi oscillations $\tau$, we find that the “quality factor” $\Omega_{N}\tau$ <a id="E026"></a>[核对原图](assets/eq026.png), i.e. the number of coherent oscillations per decay time is, within errorbar, indistinguishable between the scanned and unscanned cases despite the large scanning amplitude.

**中文:** 在在实现稳定的里德伯共振后，我们进一步在腔模所在位置演示受控的里德伯激发，此时原子之间的相互作用不可忽略。具体来说，我们调整光镊图案，使每组原子间距约为 $3.2\,\mathrm{\mu m}$。在预计使用的拉比频率 $\Omega_{\mathrm{Ryd}}\simeq2\pi\times1\,\mathrm{MHz}$ [核对原图](assets/eq019.png) 下，$53\mathrm{S}_{1/2}$ 态的预期阻塞半径为 $R_b=5.8\,\mathrm{\mu m}$，这些原子处于这一范围内。在这些条件下突然开启里德伯耦合，我们观测到基态与里德伯态之间的相干拉比振荡。里德伯态原子无法被光镊俘获，因此会在探测前从阱中丢失。我们根据里德伯激发前第一张图像中的原子数对数据分组；在动力学演化后拍摄的第二张图像中，我们只保留至多丢失一个原子的事件，从而提取产生一次里德伯激发的概率随初始原子数的变化，见[图 4a](#F004)。约 $7\%$ 的事件丢失了两个或更多原子，可能由不完全阻塞造成的双里德伯激发或受热导致的光镊原子损失所致。$t=0$ 附近振荡的起始延迟来自用作开关的声光调制器（AOM）有限的上升时间。对每组 $N=1$ 的数据做阻尼振荡拟合，得到 $\Omega_{\mathrm{Ryd}}=2\pi\times0.820(4)\,\mathrm{MHz}$，退相位速率为 $\Gamma_{\mathrm{Ryd}}=2\pi\times0.12(2)\,\mathrm{MHz}$ [核对原图](assets/eq024.png)。残余退相位很可能来自激发光束有限尺寸导致的耦合不均匀，以及原子的有限温度。我们还发现，在四光镊组成的一组中，拉比频率随初始原子数 $N$ 增加，呈现 $\Omega_N=\Omega_{\mathrm{Ryd}}\sqrt{N}$ [核对原图](assets/eq025.png) 这一特征关系，表明系统耦合到了多体纠缠 W 态 [[53](#R053), [54](#R054)]，见[图 4b](#F004)。为验证此次拉比振荡测量同样只受到很小的电场影响，我们用频率为 $42\,\mathrm{Hz}$ 的三角波，在 $20\,\mathrm{V}$ 到 $100\,\mathrm{V}$ 之间扫描光学腔的压电元件，同时执行相同的测量序列。从拉比振荡提取退相位时间 $\tau$ 后，我们发现尽管扫描幅度很大，扫描与不扫描两种情况下的“品质因子” $\Omega_N\tau$ [核对原图](assets/eq026.png)（表征一个衰减时间内的相干振荡次数）在误差范围内仍无法区分。

<a id="F004"></a>

### 图 4：集体里德伯耦合 / Fig. 4. Collective Rydberg coupling

**Placed near:** [S011](#S011) · PDF 第 5 页

**Source:** PDF 第 6 页 · [C004](#C004)

![Fig. 4](assets/fig4.png)

<a id="C004"></a>

**Original caption:** Collective Rydberg coupling. **a** Preparing a tweezer array with groups of four tweezers within a Rydberg blockade radius $R_{b}=5.8\,\mathrm{\mu m}$ <a id="E020"></a>[核对原图](assets/eq020.png), indicated by the radius of the circle in the inset in b, we measure the probability of finding maximally one excitation in the system after suddenly turning on the Rydberg coupling light (blue points). When postselecting on the initially prepared number of atoms, $N$, we find that the Rabi frequency increases with atom number, as extracted from a cosinusoidal fit of the form $A(1-e^{-(t-t_{0})/\tilde{\tau}}\cos(\tilde{\Omega}(t-t_{0})+\phi))$ <a id="E021"></a>[核对原图](assets/eq021.png). Errorbars represent the standard error of the mean. **b** We find quantitative agreement with the expected dependence of the extracted Rabi frequency (blue points) with a prediction based on scaling the extracted Rabi frequency $\Omega_{\mathrm{Ryd}}$ for $N=1$ with the square-root of the number of atoms within a blockade radius, $\Omega_{N}=\Omega_{\mathrm{Ryd}}\sqrt{N}$ <a id="E022"></a>[核对原图](assets/eq022.png) (solid line). The left panel in the inset shows the Rabi oscillations in the presence of a full-amplitude piezo scan (cyan datapoints), together with a fit (solid line). The right panel shows the extracted “quality factor” $\Omega_{N}\tau$ <a id="E023"></a>[核对原图](assets/eq023.png) without (with) scanning the piezos in blue (cyan). We find no difference between the two cases within the errorbars, which represent the 1-sigma confidence intervals extracted from the fits.

**中文图注:** 集体里德伯耦合。**a** 制备光镊阵列，每组四个光镊排布在里德伯阻塞半径 $R_b=5.8\,\mathrm{\mu m}$ [核对原图](assets/eq020.png) 内（即 b 的插图中圆圈的半径）。突然开启里德伯耦合光后，测量系统中至多出现一次激发的概率（蓝点）。按初始制备的原子数 $N$ 做后选择，从余弦形式的拟合 $A(1-e^{-(t-t_0)/\tilde{\tau}}\cos(\tilde{\Omega}(t-t_0)+\phi))$ [核对原图](assets/eq021.png) 提取的拉比频率随原子数增加。误差棒表示均值标准误。**b** 提取的拉比频率（蓝点）与理论预期定量吻合：取 $N=1$ 时测得的拉比频率 $\Omega_{\mathrm{Ryd}}$，乘以一个阻塞半径内原子数的平方根，即 $\Omega_N=\Omega_{\mathrm{Ryd}}\sqrt N$ [核对原图](assets/eq022.png)（实线）。左侧插图显示全振幅扫描压电元件时的拉比振荡（青色数据点）与拟合（实线）。右侧插图显示提取出的“品质因子” $\Omega_N\tau$ [核对原图](assets/eq023.png)，蓝色（青色）对应不扫描（扫描）压电元件。两种情况在误差范围内没有可辨差异，误差棒表示拟合得到的 $1\sigma$ 置信区间。

<a id="N006"></a>

### 解读｜图 4：平方根标度为何指向 W 态

> 令 $\ket{G}$ 表示全组都在起始基态，$\ket{j}$ 表示只有第 $j$ 个原子在里德伯态。当组内任意一对原子的双激发相互作用频移远大于相干驱动的拉比频率时，双激发通道受到抑制。以下推导取各原子的驱动幅度相同，并将驱动相位吸收到单激发基矢的定义中。驱动把 $\ket{G}$ 耦合到所有单激发态的相干和；把这个和归一化会带来 $\sqrt N$。若各点驱动相位不同，亮态各分量应带相应相位。[图 4a](#F004) 的读出用原子损失代理里德伯激发，并筛掉丢失多个原子的事件；因此，平方根标度支持对纠缠 W 态的集体耦合，但这里没有给出完整的态层析或 W 态保真度。对 $\Omega_N\tau$ 的无可辨差异也只适用于文中扫描条件和测量精度；若 $\Omega_N$ 用角频率表示，实际振荡周数是 $\Omega_N\tau/(2\pi)$。
 实验拟合见[图 4 的阻尼振荡](#E021)和[集体拉比频率](#E022)。

$$
\ket{W_N}=\frac{1}{\sqrt N}\sum_{j=1}^{N}\ket j,\qquad
H_{\rm drive}\ket G=\frac{\hbar\Omega_{\rm Ryd}}{2}\sum_{j=1}^{N}\ket j
=\frac{\hbar\Omega_{\rm Ryd}\sqrt N}{2}\ket{W_N}.
$$

<a id="S012"></a>

**Source:** PDF 第 6 页 · S012

**Original:** These measurements were intentionally performed at lower Rydberg Rabi frequency to increase the blockade radius. When operating at our maximally achievable Rydberg Rabi frequency of $4.37(2)\,\mathrm{MHz}$, we obtain a SPAM-corrected $\pi$-pulse fidelity of $98.0(4)\,\%$. From a Ramsey measurement we extract a coherence time $T_{2}^{*}=1.8(9)\,\mathrm{\mu s}$ <a id="E027"></a>[核对原图](assets/eq027.png), within errorbars independent of whether the piezo is driven or not.

**中文:** 我们特意以较低的里德伯拉比频率进行上述测量，以增大阻塞半径。当以装置所能达到的最大里德伯拉比频率 $4.37(2)\,\mathrm{MHz}$ 工作时，经 SPAM 误差校正的 $\pi$ 脉冲保真度为 $98.0(4)\%$。通过拉姆齐测量，我们得到相干时间 $T_2^*=1.8(9)\,\mathrm{\mu s}$ [核对原图](assets/eq027.png)；在误差范围内，该时间不随压电元件是否受驱动而改变。

<a id="N007"></a>

### 解读｜为什么阻塞实验和高保真脉冲用不同驱动

> 在范德华相互作用占主导的距离范围内，可用 $\lvert V(R)\rvert\simeq\lvert C_6\rvert/R^6$，并以 $\lvert V(R_b)\rvert\sim\hbar\Omega$ 估量阻塞边界。因此降低驱动通常会扩大阻塞半径。用这一近似可以理解作者为何选用较低的驱动频率。论文给出 $R_b=5.8\,\mathrm{\mu m}$ 的预期值。另一组在最高驱动下得到的 $98.0(4)\%$ 衡量的是里德伯 $\pi$ 脉冲本身的保真度，已校正态制备和测量误差。拉姆齐测得的 $T_2^*$ 与[图 4](#F004)拟合的驱动振荡衰减时间 $\tau$ 也对应不同序列。

<a id="sec-conclusion"></a>

## 结论 / Conclusion

<a id="S013"></a>

**Source:** PDF 第 6–7 页 · S013

**Original:** In summary, we have presented a new experimental setup that combines single tweezer-trapped atoms with a high-cooperativity optical cavity and highly excited Rydberg states. Our results clearly demonstrate the compatibility of these capabilities, which will be enhanced by several improvements to be implemented in the near future. In particular, we are working on a phase-noise reduction system for our Rydberg excitation beam at $1015\,\mathrm{nm}$, which is currently derived from an extended-cavity diode laser locked to an ultralow expansion glass cavity. We expect that the suppression of phase noise in the MHz-regime [[62](#R062)–[64](#R064)] will open a straightforward path towards high-fidelity two-qubit gate operations on the ground-state qubits. Already with the currently achieved parameters, our setup opens the route to a number of interesting directions, including the realization of fast cavity-assisted non-destructive readout [[8](#R008)] and cyclic error correction codes prepared using high-fidelity Rydberg coupling [[34](#R034), [38](#R038)]. Fast, non-destructive readout combined with high-fidelity preparation of entangled states could also be used to realize one-way-quantum computing [[65](#R065)]. The non-local connectivity provided by the cavity opens the route towards novel two-qubit gate schemes [[66](#R066)–[69](#R069)] that could overcome the time-overhead of shuttling qubits over large distances within a node by asynchronous entanglement distribution. Furthermore, leveraging the high-fidelity entangling gates of atom arrays coupled to the optical cavity, we anticipate applications in photonic state engineering, where atomic entanglement is repeatedly swapped to photonic states [[13](#R013), [70](#R070), [71](#R071)], thus paving the way for novel quantum network [[4](#R004), [41](#R041)] and distributed quantum computing [[42](#R042)] protocols. Finally, our system opens a new direction in analog and mixed analog-digital quantum simulations where strong Rydberg interactions compete with long-range cavity interactions and dissipation. Such a setting features a rich and experimentally largely unexplored phase diagram [[72](#R072), [73](#R073)], novel out-of-equilibrium dynamics [[74](#R074)–[76](#R076)], as well as novel routes to engineer interesting entangled states within the cavity [[77](#R077)].

**中文:** 总而言之，我们展示了一套新实验装置，把光镊俘获的单原子、高协同性光学腔和高激发里德伯态结合起来。实验结果明确表明这些能力可以兼容；未来还可通过若干改进进一步提升。具体而言，我们正在为 $1015\,\mathrm{nm}$ 的里德伯激发光开发相位噪声抑制系统。该光束目前由一台锁定在超低膨胀玻璃腔上的外腔半导体激光器产生。我们预计，抑制 MHz 频段的相位噪声 [[62](#R062)–[64](#R064)]，将为在基态量子比特上实现高保真双量子比特门提供直接途径。凭借当前达到的参数，本装置已为若干研究方向打开了大门，包括快速的腔辅助非破坏性读出 [[8](#R008)]，以及借助高保真里德伯耦合制备循环纠错码 [[34](#R034), [38](#R038)]。将快速、非破坏性读出与高保真纠缠态制备结合，还可用于实现单向量子计算 [[65](#R065)]。腔所提供的非局域连接为新的双量子比特门方案 [[66](#R066)–[69](#R069)] 提供了可能；通过异步分发纠缠，这些方案有望克服单个节点内长距离搬运量子比特的时间开销。此外，我们预期可以利用腔耦合原子阵列上的高保真纠缠门开展光子态工程，把原子纠缠反复交换到光子态上 [[13](#R013), [70](#R070), [71](#R071)]，为新的量子网络 [[4](#R004), [41](#R041)] 和分布式量子计算 [[42](#R042)] 协议铺路。最后，本系统也为模拟量子仿真和模拟–数字混合量子仿真开辟了新方向，其中强里德伯相互作用与腔介导的长程相互作用及耗散相互竞争。这种体系具有丰富而在很大程度上尚未经实验探索的相图 [[72](#R072), [73](#R073)]，可呈现新的非平衡动力学 [[74](#R074)–[76](#R076)]，也为在腔内制备有意义的纠缠态提供了新途径 [[77](#R077)]。

<a id="N008"></a>

### 解读｜这篇论文证明到了哪一步

> 把[图 2](#F002)和[图 4](#F004)对照着读：前者检验原子–腔接口的高协同性，后者检验同一空间位置能否发生受控、受阻塞的里德伯激发。两项能力在同一平台兼容，是这项工作的直接结果。高保真双量子比特门、量子网络链路和长程耗散体系的模拟是作者据此提出的方向。

<a id="sec-ack"></a>

## 致谢 / Acknowledgments

<a id="S014"></a>

**Source:** PDF 第 7 页 · S014

**Original:** We acknowledge helpful discussions with Tracy Northup, Dan Stamper-Kurn, Gerhard Rempe, and Darrick Chang and their teams. We are grateful to Pranav Kulkarni, Sebastian Ruffert, Miriam Keim, Mullai Sampangi, and Arda Özkut for early contributions to the experimental setup. We thank Philip Thomas for contributions to the new cavity characterization. We thank Maximilian Ammenwerth for feedback on the manuscript. We acknowledge funding by the Deutsche Forschungsgemeinschaft (DFG, German Research Foundation) under Germany’s Excellence Strategy–EXC-2111–390814868 (MCQST), from the Munich Quantum Valley initiative as part of the High-Tech Agenda Plus of the Bavarian State Government, and from the BMFTR through the program “Quantum technologies—from basic research to market” (SNAQC, Grant No. 13N16265, 13N17337). We also acknowledge funding through JST-DFG 2024: Japanese-German Joint Call for Proposals on “Quantum Technologies” (Japan-JST-DFG-ASPIRE 2024) under DFG Grant No. 554561799. J.D.S, B.D.K, and M.Ö acknowledge funding from the International Max Planck Research School (IMPRS) for Quantum Science and Technology. A.B acknowledges support through a fellowship from the Alexander von Humboldt Foundation.

**中文:** 感谢 Tracy Northup、Dan Stamper-Kurn、Gerhard Rempe、Darrick Chang 及其团队参与有益的讨论。感谢 Pranav Kulkarni、Sebastian Ruffert、Miriam Keim、Mullai Sampangi 和 Arda Özkut 在实验装置研制早期作出的贡献。感谢 Philip Thomas 为新腔的表征作出的贡献，以及 Maximilian Ammenwerth 对稿件的反馈。本研究获得以下资助：德国研究基金会（DFG）在德国卓越战略框架下的 EXC-2111–390814868（MCQST）；巴伐利亚州政府 High-Tech Agenda Plus 计划下的慕尼黑量子谷倡议；以及 BMFTR 的“量子技术：从基础研究到市场”计划（SNAQC，项目编号 13N16265、13N17337）。本研究还通过 JST-DFG 2024 日德“量子技术”联合项目征集（Japan-JST-DFG-ASPIRE 2024），获得 DFG 项目 554561799 的资助。J.D.S、B.D.K 和 M.Ö 感谢国际马克斯·普朗克量子科学与技术研究学校（IMPRS）的资助。A.B 感谢亚历山大·冯·洪堡基金会提供的研究奖学金。

<a id="sec-data"></a>

## 数据可用性 / Data availability

<a id="S015"></a>

**Source:** PDF 第 7 页 · S015

**Original:** The data underlying the experiments are available via Edmond [[78](#R078)].

**中文:** 支持本文实验的数据可通过 Edmond 获取 [[78](#R078)]。

<a id="M002"></a>

**Source:** PDF 第 7 页 · M002

**Original:** ∗These authors contributed equally to this work.

**中文:** ∗ 这些作者对本研究贡献相同。

<a id="sec-refs"></a>

## 参考文献 / References

<a id="R001"></a>

**Source:** PDF 第 7 页 · R001

**Original:** \[1\] D. E. Chang, V. Vuletić, and M. D. Lukin, Quantum nonlinear optics — photon by photon, Nature Photonics 8, 685 (2014).

**中文:** \[1\] D. E. Chang, V. Vuletić, and M. D. Lukin, 量子非线性光学——逐个光子, Nature Photonics 8, 685 (2014).

<a id="R002"></a>

**Source:** PDF 第 7 页 · R002

**Original:** \[2\] H. J. Kimble, The quantum internet, Nature 453, 1023 (2008).

**中文:** \[2\] H. J. Kimble, 量子互联网, Nature 453, 1023 (2008).

<a id="R003"></a>

**Source:** PDF 第 7 页 · R003

**Original:** \[3\] S. Wehner, D. Elkouss, and R. Hanson, Quantum internet: A vision for the road ahead, Science 362, eaam9288 (2018).

**中文:** \[3\] S. Wehner, D. Elkouss, and R. Hanson, 量子互联网的未来愿景, Science 362, eaam9288 (2018).

<a id="R004"></a>

**Source:** PDF 第 7 页 · R004

**Original:** \[4\] J. P. Covey, H. Weinfurter, and H. Bernien, Quantum networks with neutral atom processing nodes, npj Quantum Information 9, 90 (2023).

**中文:** \[4\] J. P. Covey, H. Weinfurter, and H. Bernien, 采用中性原子处理节点的量子网络, npj Quantum Information 9, 90 (2023).

<a id="R005"></a>

**Source:** PDF 第 7 页 · R005

**Original:** \[5\] A. Reiserer and G. Rempe, Cavity-based quantum networks with single atoms and optical photons, Reviews of Modern Physics 87, 1379 (2015).

**中文:** \[5\] A. Reiserer and G. Rempe, 基于光学腔的单原子与光子量子网络, Reviews of Modern Physics 87, 1379 (2015).

<a id="R006"></a>

**Source:** PDF 第 7 页 · R006

**Original:** \[6\] J. Bochmann, M. Mücke, C. Guhl, S. Ritter, G. Rempe, and D. L. Moehring, Lossless State Detection of Single Neutral Atoms, Physical Review Letters 104, 203601 (2010).

**中文:** \[6\] J. Bochmann, M. Mücke, C. Guhl, S. Ritter, G. Rempe, and D. L. Moehring, 单个中性原子的无损态探测, Physical Review Letters 104, 203601 (2010).

<a id="R007"></a>

**Source:** PDF 第 7 页 · R007

**Original:** \[7\] J. Volz, R. Gehr, G. Dubois, J. Estève, and J. Reichel, Measurement of the internal state of a single atom without energy exchange, Nature 475, 210 (2011).

**中文:** \[7\] J. Volz, R. Gehr, G. Dubois, J. Estève, and J. Reichel, 无能量交换的单原子内态测量, Nature 475, 210 (2011).

<a id="R008"></a>

**Source:** PDF 第 7 页 · R008

**Original:** \[8\] E. Deist, Y.-H. Lu, J. Ho, M. K. Pasha, J. Zeiher, Z. Yan, and D. M. Stamper-Kurn, Mid-Circuit Cavity Measurement in a Neutral Atom Array, Physical Review Letters 129, 203602 (2022).

**中文:** \[8\] E. Deist, Y.-H. Lu, J. Ho, M. K. Pasha, J. Zeiher, Z. Yan, and D. M. Stamper-Kurn, 中性原子阵列中的线路中途腔测量, Physical Review Letters 129, 203602 (2022).

<a id="R009"></a>

**Source:** PDF 第 7 页 · R009

**Original:** \[9\] S. Welte, B. Hacker, S. Daiss, S. Ritter, and G. Rempe, Photon-Mediated Quantum Gate between Two Neutral Atoms in an Optical Cavity, Physical Review X 8, 011018 (2018).

**中文:** \[9\] S. Welte, B. Hacker, S. Daiss, S. Ritter, and G. Rempe, 光学腔内两个中性原子之间的光子介导量子门, Physical Review X 8, 011018 (2018).

<a id="R010"></a>

**Source:** PDF 第 7 页 · R010

**Original:** \[10\] S. Daiss, S. Langenfeld, S. Welte, E. Distante, P. Thomas, L. Hartung, O. Morin, and G. Rempe, A quantum-logic gate between distant quantum-network modules, Science 371, 614 (2021).

**中文:** \[10\] S. Daiss, S. Langenfeld, S. Welte, E. Distante, P. Thomas, L. Hartung, O. Morin, and G. Rempe, 远距离量子网络模块之间的量子逻辑门, Science 371, 614 (2021).

<a id="R011"></a>

**Source:** PDF 第 7 页 · R011

**Original:** \[11\] B. Grinkemeyer, E. Guardado-Sanchez, I. Dimitrova, D. Shchepanovich, G. E. Mandopoulou, J. Borregaard, V. Vuletić, and M. D. Lukin, Error-detected quantum operations with neutral atoms mediated by an optical cavity, Science 387, 1301 (2025).

**中文:** \[11\] B. Grinkemeyer, E. Guardado-Sanchez, I. Dimitrova, D. Shchepanovich, G. E. Mandopoulou, J. Borregaard, V. Vuletić, and M. D. Lukin, 光学腔介导的中性原子量子操作及其错误检测, Science 387, 1301 (2025).

<a id="R012"></a>

**Source:** PDF 第 7 页 · R012

**Original:** \[12\] P. Thomas, L. Ruscio, O. Morin, and G. Rempe, Efficient generation of entangled multiphoton graph states from a single atom, Nature 608, 677 (2022).

**中文:** \[12\] P. Thomas, L. Ruscio, O. Morin, and G. Rempe, 用单个原子高效生成多光子纠缠图态, Nature 608, 677 (2022).

<a id="R013"></a>

**Source:** PDF 第 7 页 · R013

**Original:** \[13\] P. Thomas, L. Ruscio, O. Morin, and G. Rempe, Fusion of deterministically generated photonic graph states, Nature 629, 567 (2024).

**中文:** \[13\] P. Thomas, L. Ruscio, O. Morin, and G. Rempe, 确定性制备的光子图态的融合, Nature 629, 567 (2024).

<a id="R014"></a>

**Source:** PDF 第 7 页 · R014

**Original:** \[14\] E. Deist, J. A. Gerber, Y.-H. Lu, J. Zeiher, and D. M. Stamper-Kurn, Superresolution Microscopy of Optical Fields Using Tweezer-Trapped Single Atoms, Physical Review Letters 128, 083201 (2022).

**中文:** \[14\] E. Deist, J. A. Gerber, Y.-H. Lu, J. Zeiher, and D. M. Stamper-Kurn, 利用光镊俘获的单原子对光场进行超分辨显微成像, Physical Review Letters 128, 083201 (2022).

<a id="R015"></a>

**Source:** PDF 第 7 页 · R015

**Original:** \[15\] L. Hartung, M. Seubert, S. Welte, E. Distante, and G. Rempe, A quantum-network register assembled with optical tweezers in an optical cavity, Science 385, 179 (2024).

**中文:** \[15\] L. Hartung, M. Seubert, S. Welte, E. Distante, and G. Rempe, 利用光镊在光学腔内组装量子网络寄存器, Science 385, 179 (2024).

<a id="R016"></a>

**Source:** PDF 第 7 页 · R016

**Original:** \[16\] J. Ho, Y.-H. Lu, T. Xiang, C. C. Rusconi, S. J. Masson, A. Asenjo-Garcia, Z. Yan, and D. M. Stamper-Kurn, Optomechanical self-organization in a mesoscopic atom array, Nature Physics 21, 1071 (2025).

**中文:** \[16\] J. Ho, Y.-H. Lu, T. Xiang, C. C. Rusconi, S. J. Masson, A. Asenjo-Garcia, Z. Yan, and D. M. Stamper-Kurn, 介观原子阵列中的光力自组织, Nature Physics 21, 1071 (2025).

<a id="R017"></a>

**Source:** PDF 第 7 页 · R017

**Original:** \[17\] Z. Wang, S. Guan, G. Teng, P. Yang, P. Zhang, G. Li, and T. Zhang, A cavity QED system with defect-free single-atom array strongly coupled to an optical cavity, Quantum Frontiers 4, 10 (2025).

**中文:** \[17\] Z. Wang, S. Guan, G. Teng, P. Yang, P. Zhang, G. Li, and T. Zhang, 无缺陷单原子阵列与光学腔强耦合的腔量子电动力学系统, Quantum Frontiers 4, 10 (2025).

<a id="R018"></a>

**Source:** PDF 第 7 页 · R018

**Original:** \[18\] B. Hu, J. Sinclair, E. Bytyqi, M. Chong, A. Rudelis, J. Ramette, Z. Vendeiro, and V. Vuletić, Site-Selective Cavity Readout and Classical Error Correction of a 5-Bit Atomic Register, Physical Review Letters 134, 120801 (2025).

**中文:** \[18\] B. Hu, J. Sinclair, E. Bytyqi, M. Chong, A. Rudelis, J. Ramette, Z. Vendeiro, and V. Vuletić, 五比特原子寄存器的位点选择性腔读出与经典纠错, Physical Review Letters 134, 120801 (2025).

<a id="R019"></a>

**Source:** PDF 第 7 页 · R019

**Original:** \[19\] M. L. Peters, G. Wang, D. C. Spierings, N. Drucker, B. Hu, M.-W. Chen, Y.-T. Chen, and V. Vuletić, Cavity-Enabled Real-Time Observation of Individual Atomic Collisions, Physical Review Letters 135, 093402 (2025).

**中文:** \[19\] M. L. Peters, G. Wang, D. C. Spierings, N. Drucker, B. Hu, M.-W. Chen, Y.-T. Chen, and V. Vuletić, 利用光学腔实时观测单次原子碰撞, Physical Review Letters 135, 093402 (2025).

<a id="R020"></a>

**Source:** PDF 第 7 页 · R020

**Original:** \[20\] A. L. Shaw, A. Soper, D. Shadmany, A. Kumar, L. Palm, D.-Y. Koh, V. Kaxiras, L. Taneja, M. Jaffe, D. I. Schuster, and J. Simon, A cavity-array microscope for parallel single-atom interfacing, Nature 650, 320 (2026).

**中文:** \[20\] A. L. Shaw, A. Soper, D. Shadmany, A. Kumar, L. Palm, D.-Y. Koh, V. Kaxiras, L. Taneja, M. Jaffe, D. I. Schuster, and J. Simon, 可并行与单原子建立接口的腔阵列显微镜, Nature 650, 320 (2026).

<a id="R021"></a>

**Source:** PDF 第 7 页 · R021

**Original:** \[21\] A. Soper, D. Shadmany, A. L. Shaw, L. Palm, D. I. Schuster, and J. Simon, Stability, degeneracy, and scalability of a 600-site cavity array microscope, arXiv:2602.06587 (2026).

**中文:** \[21\] A. Soper, D. Shadmany, A. L. Shaw, L. Palm, D. I. Schuster, and J. Simon, 600 位点腔阵列显微镜的稳定性、简并性与可扩展性, arXiv:2602.06587 (2026).

<a id="R022"></a>

**Source:** PDF 第 8 页 · R022

**Original:** \[22\] A. Browaeys and T. Lahaye, Many-body physics with individually controlled Rydberg atoms, Nature Physics 16, 132 (2020).

**中文:** \[22\] A. Browaeys and T. Lahaye, 利用可逐个操控的里德堡原子研究多体物理, Nature Physics 16, 132 (2020).

<a id="R023"></a>

**Source:** PDF 第 8 页 · R023

**Original:** \[23\] A. M. Kaufman and K.-K. Ni, Quantum science with optical tweezer arrays of ultracold atoms and molecules, Nature Physics 17, 1324 (2021).

**中文:** \[23\] A. M. Kaufman and K.-K. Ni, 利用超冷原子和分子的光镊阵列开展量子科学研究, Nature Physics 17, 1324 (2021).

<a id="R024"></a>

**Source:** PDF 第 8 页 · R024

**Original:** \[24\] S. J. Evered, D. Bluvstein, M. Kalinowski, S. Ebadi, T. Manovitz, H. Zhou, S. H. Li, A. A. Geim, T. T. Wang, N. Maskara, H. Levine, G. Semeghini, M. Greiner, V. Vuletić, and M. D. Lukin, High-fidelity parallel entangling gates on a neutral-atom quantum computer, Nature 622, 268 (2023).

**中文:** \[24\] S. J. Evered, D. Bluvstein, M. Kalinowski, S. Ebadi, T. Manovitz, H. Zhou, S. H. Li, A. A. Geim, T. T. Wang, N. Maskara, H. Levine, G. Semeghini, M. Greiner, V. Vuletić, and M. D. Lukin, 中性原子量子计算机上的高保真并行纠缠门, Nature 622, 268 (2023).

<a id="R025"></a>

**Source:** PDF 第 8 页 · R025

**Original:** \[25\] J. A. Muniz, M. Stone, D. T. Stack, M. Jaffe, J. M. Kindem, et al., High-fidelity universal gates in the 171Yb ground state nuclear spin qubit, PRX Quantum 6, 020334 (2025).

**中文:** \[25\] J. A. Muniz, M. Stone, D. T. Stack, M. Jaffe, J. M. Kindem, et al., 镱-171 基态核自旋量子比特的高保真通用门, PRX Quantum 6, 020334 (2025).

<a id="R026"></a>

**Source:** PDF 第 8 页 · R026

**Original:** \[26\] M. Peper, Y. Li, D. Y. Knapp, M. Bileska, S. Ma, G. Liu, P. Peng, B. Zhang, S. P. Horvath, A. P. Burgers, and J. D. Thompson, Spectroscopy and Modeling of 171Yb Rydberg States for High-Fidelity Two-Qubit Gates, Physical Review X 15, 011009 (2025).

**中文:** \[26\] M. Peper, Y. Li, D. Y. Knapp, M. Bileska, S. Ma, G. Liu, P. Peng, B. Zhang, S. P. Horvath, A. P. Burgers, and J. D. Thompson, 面向高保真双量子比特门的镱-171 里德堡态光谱测量与建模, Physical Review X 15, 011009 (2025).

<a id="R027"></a>

**Source:** PDF 第 8 页 · R027

**Original:** \[27\] R. Tao, O. Lib, F. Gyger, H. Timme, M. Ammenwerth, I. Bloch, and J. Zeiher, Universal global gates for a fine-structure qubit in strontium-88, Physical Review Letters 136, 153602 (2026).

**中文:** \[27\] R. Tao, O. Lib, F. Gyger, H. Timme, M. Ammenwerth, I. Bloch, and J. Zeiher, 锶-88 精细结构量子比特的全局通用门, Physical Review Letters 136, 153602 (2026).

<a id="R028"></a>

**Source:** PDF 第 8 页 · R028

**Original:** \[28\] A. Senoo, A. Baumgärtner, J. W. Lis, G. M. Vaidya, Z. Zeng, G. Giudici, H. Pichler, and A. M. Kaufman, High-fidelity entanglement and coherent multi-qubit mapping in an atom array, Nature Physics 22, 903 (2026).

**中文:** \[28\] A. Senoo, A. Baumgärtner, J. W. Lis, G. M. Vaidya, Z. Zeng, G. Giudici, H. Pichler, and A. M. Kaufman, 原子阵列中的高保真纠缠与相干多量子比特映射, Nature Physics 22, 903 (2026).

<a id="R029"></a>

**Source:** PDF 第 8 页 · R029

**Original:** \[29\] F. Gyger, M. Ammenwerth, R. Tao, H. Timme, S. Snigirev, I. Bloch, and J. Zeiher, Continuous operation of large-scale atom arrays in optical lattices, Physical Review Research 6, 033104 (2024).

**中文:** \[29\] F. Gyger, M. Ammenwerth, R. Tao, H. Timme, S. Snigirev, I. Bloch, and J. Zeiher, 光晶格中大规模原子阵列的连续运行, Physical Review Research 6, 033104 (2024).

<a id="R030"></a>

**Source:** PDF 第 8 页 · R030

**Original:** \[30\] M. A. Norcia, H. Kim, W. B. Cairncross, M. Stone, A. Ryou, et al., Iterative Assembly of 171Yb Atom Arrays with Cavity-Enhanced Optical Lattices, PRX Quantum 5, 030316 (2024).

**中文:** \[30\] M. A. Norcia, H. Kim, W. B. Cairncross, M. Stone, A. Ryou, et al., 利用腔增强光晶格迭代组装镱-171 原子阵列, PRX Quantum 5, 030316 (2024).

<a id="R031"></a>

**Source:** PDF 第 8 页 · R031

**Original:** \[31\] H. J. Manetsch, G. Nomura, E. Bataille, X. Lv, K. H. Leung, and M. Endres, A tweezer array with 6,100 highly coherent atomic qubits, Nature 647, 60 (2025).

**中文:** \[31\] H. J. Manetsch, G. Nomura, E. Bataille, X. Lv, K. H. Leung, and M. Endres, 包含 6,100 个高相干性原子量子比特的光镊阵列, Nature 647, 60 (2025).

<a id="R032"></a>

**Source:** PDF 第 8 页 · R032

**Original:** \[32\] N.-C. Chiu, E. C. Trapp, J. Guo, M. H. Abobeih, L. M. Stewart, et al., Continuous operation of a coherent 3,000-qubit system, Nature 646, 1075 (2025).

**中文:** \[32\] N.-C. Chiu, E. C. Trapp, J. Guo, M. H. Abobeih, L. M. Stewart, et al., 3,000 量子比特相干系统的连续运行, Nature 646, 1075 (2025).

<a id="R033"></a>

**Source:** PDF 第 8 页 · R033

**Original:** \[33\] J. Zhu, C. Chen, L. Zhou, X. Xie, C. Jiang, Z. Ding, F. Wu, F. Yang, G. Wang, Q. Gong, P. Zhang, S. Zhang, and P. Peng, High-Efficiency Loading of 2400 Ytterbium Atoms in Optical Tweezer Arrays, Physical Review Letters 137, 063201 (2026).

**中文:** \[33\] J. Zhu, C. Chen, L. Zhou, X. Xie, C. Jiang, Z. Ding, F. Wu, F. Yang, G. Wang, Q. Gong, P. Zhang, S. Zhang, and P. Peng, 将 2400 个镱原子高效装载到光镊阵列中, Physical Review Letters 137, 063201 (2026).

<a id="R034"></a>

**Source:** PDF 第 8 页 · R034

**Original:** \[34\] D. Bluvstein, S. J. Evered, A. A. Geim, S. H. Li, H. Zhou, et al., Logical quantum processor based on reconfigurable atom arrays, Nature 626, 58 (2024).

**中文:** \[34\] D. Bluvstein, S. J. Evered, A. A. Geim, S. H. Li, H. Zhou, et al., 基于可重构原子阵列的逻辑量子处理器, Nature 626, 58 (2024).

<a id="R035"></a>

**Source:** PDF 第 8 页 · R035

**Original:** \[35\] B. W. Reichardt, A. Paetznick, D. Aasen, I. Basov, J. M. Bello-Rivas, et al., Fault-tolerant quantum computation with a neutral atom processor, arXiv:2411.11822 (2024).

**中文:** \[35\] B. W. Reichardt, A. Paetznick, D. Aasen, I. Basov, J. M. Bello-Rivas, et al., 利用中性原子处理器进行容错量子计算, arXiv:2411.11822 (2024).

<a id="R036"></a>

**Source:** PDF 第 8 页 · R036

**Original:** \[36\] B. Zhang, G. Liu, G. Bornet, S. P. Horvath, P. Peng, S. Ma, S. Huang, S. Puri, and J. D. Thompson, Logical qubits with erasure conversion using metastable neutral atoms, Nature Physics 22, 910 (2026).

**中文:** \[36\] B. Zhang, G. Liu, G. Bornet, S. P. Horvath, P. Peng, S. Ma, S. Huang, S. Puri, and J. D. Thompson, 利用亚稳态中性原子实现具有擦除转换能力的逻辑量子比特, Nature Physics 22, 910 (2026).

<a id="R037"></a>

**Source:** PDF 第 8 页 · R037

**Original:** \[37\] R. Rines, B. Hall, M. H. Teo, J. Viszlai, D. C. Cole, et al., Demonstration of a Logical Architecture Uniting Motion and In-Place Entanglement, arXiv:2509.13247 (2025).

**中文:** \[37\] R. Rines, B. Hall, M. H. Teo, J. Viszlai, D. C. Cole, et al., 结合原子搬运与原位纠缠的逻辑架构演示, arXiv:2509.13247 (2025).

<a id="R038"></a>

**Source:** PDF 第 8 页 · R038

**Original:** \[38\] D. Bluvstein, A. A. Geim, S. H. Li, S. J. Evered, J. P. Bonilla Ataides, et al., A fault-tolerant neutral-atom architecture for universal quantum computation, Nature 649, 39 (2026).

**中文:** \[38\] D. Bluvstein, A. A. Geim, S. H. Li, S. J. Evered, J. P. Bonilla Ataides, et al., 面向通用量子计算的中性原子容错架构, Nature 649, 39 (2026).

<a id="R039"></a>

**Source:** PDF 第 8 页 · R039

**Original:** \[39\] A. Reiserer, Colloquium: Cavity-enhanced quantum network nodes, Reviews of Modern Physics 94, 041003 (2022).

**中文:** \[39\] A. Reiserer, 综述｜腔增强量子网络节点, Reviews of Modern Physics 94, 041003 (2022).

<a id="R040"></a>

**Source:** PDF 第 8 页 · R040

**Original:** \[40\] W. Huie, S. G. Menon, H. Bernien, and J. P. Covey, Multiplexed telecommunication-band quantum networking with atom arrays in optical cavities, Physical Review Research 3, 043154 (2021).

**中文:** \[40\] W. Huie, S. G. Menon, H. Bernien, and J. P. Covey, 利用光学腔内的原子阵列实现电信波段多路复用量子组网, Physical Review Research 3, 043154 (2021).

<a id="R041"></a>

**Source:** PDF 第 8 页 · R041

**Original:** \[41\] Y.-L. Zhang, Q.-X. Jie, M. Li, S.-H. Wu, Z.-B. Wang, X.-B. Zou, P.-F. Zhang, G. Li, T. Zhang, G.-C. Guo, and C.-L. Zou, Architecture for a quantum repeater based on Rydberg-atom quantum processors, Physical Review Applied 24, 024052 (2025).

**中文:** \[41\] Y.-L. Zhang, Q.-X. Jie, M. Li, S.-H. Wu, Z.-B. Wang, X.-B. Zou, P.-F. Zhang, G. Li, T. Zhang, G.-C. Guo, and C.-L. Zou, 基于里德堡原子量子处理器的量子中继器架构, Physical Review Applied 24, 024052 (2025).

<a id="R042"></a>

**Source:** PDF 第 8 页 · R042

**Original:** \[42\] J. Sinclair, J. Ramette, B. Grinkemeyer, D. Bluvstein, M. D. Lukin, and V. Vuletić, Fault-tolerant optical interconnects for neutral-atom arrays, Physical Review Research 7, 013313 (2025).

**中文:** \[42\] J. Sinclair, J. Ramette, B. Grinkemeyer, D. Bluvstein, M. D. Lukin, and V. Vuletić, 面向中性原子阵列的容错光互连, Physical Review Research 7, 013313 (2025).

<a id="R043"></a>

**Source:** PDF 第 8 页 · R043

**Original:** \[43\] C. Monroe, R. Raussendorf, A. Ruthven, K. R. Brown, P. Maunz, L.-M. Duan, and J. Kim, Large-scale modular quantum-computer architecture with atomic memory and photonic interconnects, Physical Review A 89, 022317 (2014).

**中文:** \[43\] C. Monroe, R. Raussendorf, A. Ruthven, K. R. Brown, P. Maunz, L.-M. Duan, and J. Kim, 采用原子存储器和光子互连的大规模模块化量子计算机架构, Physical Review A 89, 022317 (2014).

<a id="R044"></a>

**Source:** PDF 第 8 页 · R044

**Original:** \[44\] Y. Li and J. D. Thompson, High-Rate and High-Fidelity Modular Interconnects between Neutral Atom Quantum Processors, PRX Quantum 5, 020363 (2024).

**中文:** \[44\] Y. Li and J. D. Thompson, 中性原子量子处理器之间的高速率高保真模块化互连, PRX Quantum 5, 020363 (2024).

<a id="R045"></a>

**Source:** PDF 第 8 页 · R045

**Original:** \[45\] S. Sunami, S. Tamiya, R. Inoue, H. Yamasaki, and A. Goban, Scalable Networking of Neutral-Atom Qubits: Nanofiber-Based Approach for Multiprocessor Fault-Tolerant Quantum Computers, PRX Quantum 6, 010101 (2025).

**中文:** \[45\] S. Sunami, S. Tamiya, R. Inoue, H. Yamasaki, and A. Goban, 利用纳米光纤实现中性原子量子比特的可扩展组网，面向多处理器容错量子计算机, PRX Quantum 6, 010101 (2025).

<a id="R046"></a>

**Source:** PDF 第 8 页 · R046

**Original:** \[46\] T. Ðorđević, P. Samutpraphoot, P. L. Ocola, H. Bernien, B. Grinkemeyer, I. Dimitrova, V. Vuletić, and M. D. Lukin, Entanglement transport and a nanophotonic interface for atoms in optical tweezers, Science 373, 1511 (2021).

**中文:** \[46\] T. Ðorđević, P. Samutpraphoot, P. L. Ocola, H. Bernien, B. Grinkemeyer, I. Dimitrova, V. Vuletić, and M. D. Lukin, 光镊俘获原子的纠缠传输与纳米光子接口, Science 373, 1511 (2021).

<a id="R047"></a>

**Source:** PDF 第 8 页 · R047

**Original:** \[47\] S. G. Menon, N. Glachman, M. Pompili, A. Dibos, and H. Bernien, An integrated atom array-nanophotonic chip platform with background-free imaging, Nature Communications 15, 6156 (2024).

**中文:** \[47\] S. G. Menon, N. Glachman, M. Pompili, A. Dibos, and H. Bernien, 具备无背景成像能力的原子阵列与纳米光子芯片集成平台, Nature Communications 15, 6156 (2024).

<a id="R048"></a>

**Source:** PDF 第 8 页 · R048

**Original:** \[48\] P. L. Ocola, I. Dimitrova, B. Grinkemeyer, E. Guardado-Sanchez, T. Ðorđević, P. Samutpraphoot, V. Vuletić, and M. D. Lukin, Control and Entanglement of Individual Rydberg Atoms near a Nanoscale Device, Physical Review Letters 132, 113601 (2024).

**中文:** \[48\] P. L. Ocola, I. Dimitrova, B. Grinkemeyer, E. Guardado-Sanchez, T. Ðorđević, P. Samutpraphoot, V. Vuletić, and M. D. Lukin, 纳米尺度器件附近单个里德堡原子的操控与纠缠, Physical Review Letters 132, 113601 (2024).

<a id="R049"></a>

**Source:** PDF 第 8 页 · R049

**Original:** \[49\] D. Hunger, T. Steinmetz, Y. Colombe, C. Deutsch, T. W. Hänsch, and J. Reichel, A fiber Fabry–Perot cavity with high finesse, New Journal of Physics 12, 065038 (2010).

**中文:** \[49\] D. Hunger, T. Steinmetz, Y. Colombe, C. Deutsch, T. W. Hänsch, and J. Reichel, 高精细度光纤法布里–珀罗腔, New Journal of Physics 12, 065038 (2010).

<a id="R050"></a>

**Source:** PDF 第 8 页 · R050

**Original:** \[50\] J. Ningyuan, A. Georgakopoulos, A. Ryou, N. Schine, A. Sommer, and J. Simon, Observation and characterization of cavity Rydberg polaritons, Physical Review A 93, 041802 (2016).

**中文:** \[50\] J. Ningyuan, A. Georgakopoulos, A. Ryou, N. Schine, A. Sommer, and J. Simon, 腔内里德堡极化激元的观测与表征, Physical Review A 93, 041802 (2016).

<a id="R051"></a>

**Source:** PDF 第 8 页 · R051

**Original:** \[51\] T. Stolz, H. Hegels, M. Winter, B. Röhr, Y.-F. Hsiao, L. Husel, G. Rempe, and S. Dürr, Quantum-Logic Gate between Two Optical Photons with an Average Efficiency above 40%, Physical Review X 12, 021035 (2022).

**中文:** \[51\] T. Stolz, H. Hegels, M. Winter, B. Röhr, Y.-F. Hsiao, L. Husel, G. Rempe, and S. Dürr, 平均效率超过 40% 的双光子量子逻辑门, Physical Review X 12, 021035 (2022).

<a id="R052"></a>

**Source:** PDF 第 8 页 · R052

**Original:** \[52\] J. Vaneecloo, S. Garcia, and A. Ourjoumtsev, Intracavity Rydberg Superatom for Optical Quantum Engineering: Coherent Control, Single-Shot Detection, and Optical π Phase Shift, Physical Review X 12, 021034 (2022).

**中文:** \[52\] J. Vaneecloo, S. Garcia, and A. Ourjoumtsev, 用于量子光学工程的腔内里德堡超原子及其相干操控、单次探测和光学 π 相移, Physical Review X 12, 021034 (2022).

<a id="R053"></a>

**Source:** PDF 第 8 页 · R053

**Original:** \[53\] Y. O. Dudin, L. Li, F. Bariani, and A. Kuzmich, Observation of coherent many-body Rabi oscillations, Nature Physics 8, 790 (2012).

**中文:** \[53\] Y. O. Dudin, L. Li, F. Bariani, and A. Kuzmich, 相干多体拉比振荡的观测, Nature Physics 8, 790 (2012).

<a id="R054"></a>

**Source:** PDF 第 9 页 · R054

**Original:** \[54\] J. Zeiher, P. Schauß, S. Hild, T. Macrì, I. Bloch, and C. Gross, Microscopic Characterization of Scalable Coherent Rydberg Superatoms, Physical Review X 5, 031015 (2015).

**中文:** \[54\] J. Zeiher, P. Schauß, S. Hild, T. Macrì, I. Bloch, and C. Gross, 可扩展相干里德堡超原子的微观表征, Physical Review X 5, 031015 (2015).

<a id="R055"></a>

**Source:** PDF 第 9 页 · R055

**Original:** \[55\] F. Nogrette, H. Labuhn, S. Ravets, D. Barredo, L. Béguin, A. Vernier, T. Lahaye, and A. Browaeys, Single-atom trapping in holographic 2D arrays of microtraps with arbitrary geometries, Physical Review X 4, 021034 (2014).

**中文:** \[55\] F. Nogrette, H. Labuhn, S. Ravets, D. Barredo, L. Béguin, A. Vernier, T. Lahaye, and A. Browaeys, 在具有任意几何构型的全息二维微阱阵列中俘获单原子, Physical Review X 4, 021034 (2014).

<a id="R056"></a>

**Source:** PDF 第 9 页 · R056

**Original:** \[56\] H. Tanji-Suzuki, I. D. Leroux, M. H. Schleier-Smith, M. Cetina, A. T. Grier, J. Simon, and V. Vuletić, Chapter 4 - interaction between atomic ensembles and optical resonators: Classical description, in Advances in Atomic, Molecular, and Optical Physics, Vol. 60 (Academic Press, 2011) pp. 201–237.

**中文:** \[56\] H. Tanji-Suzuki, I. D. Leroux, M. H. Schleier-Smith, M. Cetina, A. T. Grier, J. Simon, and V. Vuletić, 第 4 章　原子系综与光学谐振腔相互作用的经典描述, in Advances in Atomic, Molecular, and Optical Physics, Vol. 60 (Academic Press, 2011) pp. 201–237.

<a id="R057"></a>

**Source:** PDF 第 9 页 · R057

**Original:** \[57\] A. Periwal, E. S. Cooper, P. Kunkel, J. F. Wienand, E. J. Davis, and M. Schleier-Smith, Programmable interactions and emergent geometry in an array of atom clouds, Nature 600, 630 (2021).

**中文:** \[57\] A. Periwal, E. S. Cooper, P. Kunkel, J. F. Wienand, E. J. Davis, and M. Schleier-Smith, 原子云阵列中的可编程相互作用与涌现几何, Nature 600, 630 (2021).

<a id="R058"></a>

**Source:** PDF 第 9 页 · R058

**Original:** \[58\] H. Levine, D. Bluvstein, A. Keesling, T. T. Wang, S. Ebadi, G. Semeghini, A. Omran, M. Greiner, V. Vuletić, and M. D. Lukin, Dispersive optical systems for scalable raman driving of hyperfine qubits, Physical Review A 105, 032618 (2022).

**中文:** \[58\] H. Levine, D. Bluvstein, A. Keesling, T. T. Wang, S. Ebadi, G. Semeghini, A. Omran, M. Greiner, V. Vuletić, and M. D. Lukin, 用于对超精细量子比特实施可扩展拉曼驱动的色散光学系统, Physical Review A 105, 032618 (2022).

<a id="R059"></a>

**Source:** PDF 第 9 页 · R059

**Original:** \[59\] Z. Yan, J. Ho, Y.-H. Lu, S. J. Masson, A. Asenjo-Garcia, and D. M. Stamper-Kurn, Superradiant and subradiant cavity scattering by atom arrays, Physical Review Letters 131, 253603 (2023).

**中文:** \[59\] Z. Yan, J. Ho, Y.-H. Lu, S. J. Masson, A. Asenjo-Garcia, and D. M. Stamper-Kurn, 原子阵列在腔内的超辐射与亚辐射散射, Physical Review Letters 131, 253603 (2023).

<a id="R060"></a>

**Source:** PDF 第 9 页 · R060

**Original:** \[60\] A. Osterwalder and F. Merkt, Using high Rydberg states as electric field sensors, Physical Review Letters 82, 1831 (1999).

**中文:** \[60\] A. Osterwalder and F. Merkt, 利用高主量子数里德堡态探测电场, Physical Review Letters 82, 1831 (1999).

<a id="R061"></a>

**Source:** PDF 第 9 页 · R061

**Original:** \[61\] J. A. Sedlacek, A. Schwettmann, H. Kübler, R. Löw, T. Pfau, and J. P. Shaffer, Microwave electrometry with Rydberg atoms in a vapour cell using bright atomic resonances, Nature Physics 8, 819 (2012).

**中文:** \[61\] J. A. Sedlacek, A. Schwettmann, H. Kübler, R. Löw, T. Pfau, and J. P. Shaffer, 利用蒸气池中里德堡原子的亮共振测量微波电场, Nature Physics 8, 819 (2012).

<a id="R062"></a>

**Source:** PDF 第 9 页 · R062

**Original:** \[62\] S. de Léséleuc, D. Barredo, V. Lienhard, A. Browaeys, and T. Lahaye, Analysis of imperfections in the coherent optical excitation of single atoms to Rydberg states, Physical Review A 97, 053803 (2018).

**中文:** \[62\] S. de Léséleuc, D. Barredo, V. Lienhard, A. Browaeys, and T. Lahaye, 将单原子相干光激发至里德堡态时的误差分析, Physical Review A 97, 053803 (2018).

<a id="R063"></a>

**Source:** PDF 第 9 页 · R063

**Original:** \[63\] X. Jiang, J. Scott, M. Friesen, and M. Saffman, Sensitivity of quantum gate fidelity to laser phase and intensity noise, Physical Review A 107, 042611 (2023).

**中文:** \[63\] X. Jiang, J. Scott, M. Friesen, and M. Saffman, 量子门保真度对激光相位噪声和强度噪声的敏感性, Physical Review A 107, 042611 (2023).

<a id="R064"></a>

**Source:** PDF 第 9 页 · R064

**Original:** \[64\] T. Denecker, Y. T. Chew, O. Guillemant, G. Watanabe, T. Tomita, K. Ohmori, and S. de Léséleuc, Measurement and feedforward correction of the fast phase noise of lasers, Physical Review A 111, 042614 (2025).

**中文:** \[64\] T. Denecker, Y. T. Chew, O. Guillemant, G. Watanabe, T. Tomita, K. Ohmori, and S. de Léséleuc, 激光快速相位噪声的测量与前馈校正, Physical Review A 111, 042614 (2025).

<a id="R065"></a>

**Source:** PDF 第 9 页 · R065

**Original:** \[65\] R. Raussendorf and H. J. Briegel, A One-Way Quantum Computer, Physical Review Letters 86, 5188 (2001).

**中文:** \[65\] R. Raussendorf and H. J. Briegel, 单向量子计算机, Physical Review Letters 86, 5188 (2001).

<a id="R066"></a>

**Source:** PDF 第 9 页 · R066

**Original:** \[66\] J. Borregaard, P. Kómár, E. M. Kessler, A. S. Sørensen, and M. D. Lukin, Heralded Quantum Gates with Integrated Error Detection in Optical Cavities, Physical Review Letters 114, 110502 (2015).

**中文:** \[66\] J. Borregaard, P. Kómár, E. M. Kessler, A. S. Sørensen, and M. D. Lukin, 光学腔中集成错误检测的预示型量子门, Physical Review Letters 114, 110502 (2015).

<a id="R067"></a>

**Source:** PDF 第 9 页 · R067

**Original:** \[67\] W. Chen, J. Hu, Y. Duan, B. Braverman, H. Zhang, and V. Vuletić, Carving Complex Many-Atom Entangled States by Single-Photon Detection, Physical Review Letters 115, 250502 (2015).

**中文:** \[67\] W. Chen, J. Hu, Y. Duan, B. Braverman, H. Zhang, and V. Vuletić, 通过单光子探测塑造复杂的多原子纠缠态, Physical Review Letters 115, 250502 (2015).

<a id="R068"></a>

**Source:** PDF 第 9 页 · R068

**Original:** \[68\] J. Ramette, J. Sinclair, Z. Vendeiro, A. Rudelis, M. Cetina, and V. Vuletić, Any-To-Any Connected Cavity-Mediated Architecture for Quantum Computing with Trapped Ions or Rydberg Arrays, PRX Quantum 3, 010344 (2022).

**中文:** \[68\] J. Ramette, J. Sinclair, Z. Vendeiro, A. Rudelis, M. Cetina, and V. Vuletić, 面向囚禁离子或里德堡阵列量子计算的任意两点互连腔介导架构, PRX Quantum 3, 010344 (2022).

<a id="R069"></a>

**Source:** PDF 第 9 页 · R069

**Original:** \[69\] J. Ramette, J. Sinclair, Z. Li, and V. Vuletić, Carving entangled multiparticle states with exponentially improved fidelity, Physical Review A 111, 052426 (2025).

**中文:** \[69\] J. Ramette, J. Sinclair, Z. Li, and V. Vuletić, 以指数级提升的保真度塑造多粒子纠缠态, Physical Review A 111, 052426 (2025).

<a id="R070"></a>

**Source:** PDF 第 9 页 · R070

**Original:** \[70\] S. E. Economou, N. Lindner, and T. Rudolph, Optically Generated 2-Dimensional Photonic Cluster State from Coupled Quantum Dots, Physical Review Letters 105, 093601 (2010).

**中文:** \[70\] S. E. Economou, N. Lindner, and T. Rudolph, 利用耦合量子点以光学方法生成二维光子簇态, Physical Review Letters 105, 093601 (2010).

<a id="R071"></a>

**Source:** PDF 第 9 页 · R071

**Original:** \[71\] O. Rubies-Bigorda, S. J. Masson, S. F. Yelin, and A. Asenjo-Garcia, Deterministic Generation of Photonic Entangled States Using Decoherence-Free Subspaces, Physical Review Letters 134, 213603 (2025).

**中文:** \[71\] O. Rubies-Bigorda, S. J. Masson, S. F. Yelin, and A. Asenjo-Garcia, 利用无退相干子空间确定性生成光子纠缠态, Physical Review Letters 134, 213603 (2025).

<a id="R072"></a>

**Source:** PDF 第 9 页 · R072

**Original:** \[72\] J. Gelhausen, M. Buchhold, A. Rosch, and P. Strack, Quantum-optical magnets with competing short- and long-range interactions: Rydberg-dressed spin lattice in an optical cavity, SciPost Physics 1, 004 (2016).

**中文:** \[72\] J. Gelhausen, M. Buchhold, A. Rosch, and P. Strack, 短程和长程相互作用相互竞争的量子光学磁体——光学腔中的里德堡缀饰自旋晶格, SciPost Physics 1, 004 (2016).

<a id="R073"></a>

**Source:** PDF 第 9 页 · R073

**Original:** \[73\] J. Rohn, M. Hörmann, C. Genes, and K. P. Schmidt, Ising model in a light-induced quantized transverse field, Physical Review Research 2, 023131 (2020).

**中文:** \[73\] J. Rohn, M. Hörmann, C. Genes, and K. P. Schmidt, 光诱导量子化横场中的伊辛模型, Physical Review Research 2, 023131 (2020).

<a id="R074"></a>

**Source:** PDF 第 9 页 · R074

**Original:** \[74\] X.-F. Zhang, Q. Sun, Y.-C. Wen, W.-M. Liu, S. Eggert, and A.-C. Ji, Rydberg Polaritons in a Cavity: A Superradiant Solid, Physical Review Letters 110, 090402 (2013).

**中文:** \[74\] X.-F. Zhang, Q. Sun, Y.-C. Wen, W.-M. Liu, S. Eggert, and A.-C. Ji, 腔内里德堡极化激元构成的超辐射固体, Physical Review Letters 110, 090402 (2013).

<a id="R075"></a>

**Source:** PDF 第 9 页 · R075

**Original:** \[75\] A. N. Mikheev, H. Hosseinabadi, and J. Marino, Prethermalization of Light and Matter in Cavity-Coupled Rydberg Arrays, Physical Review Letters 135, 210402 (2025).

**中文:** \[75\] A. N. Mikheev, H. Hosseinabadi, and J. Marino, 腔耦合里德堡阵列中光与物质的预热化, Physical Review Letters 135, 210402 (2025).

<a id="R076"></a>

**Source:** PDF 第 9 页 · R076

**Original:** \[76\] H. Hosseinabadi, R. J. Valencia-Tortora, A. N. Mikheev, D. E. Chang, J. Zeiher, R. Moessner, and J. Marino, Kinetically constrained cavity QED: From blockaded ferromagnetism to long-range quantum scars, PRX Quantum 7, 020357 (2026).

**中文:** \[76\] H. Hosseinabadi, R. J. Valencia-Tortora, A. N. Mikheev, D. E. Chang, J. Zeiher, R. Moessner, and J. Marino, 受动力学约束的腔量子电动力学，从阻塞铁磁性到长程量子疤痕, PRX Quantum 7, 020357 (2026).

<a id="R077"></a>

**Source:** PDF 第 9 页 · R077

**Original:** \[77\] C.-R. Mann, M. A. Oehlgrien, B. Jaworowski, G. Calajó, J. Marino, K. S. Choi, and D. E. Chang, Squeezing Classical Antiferromagnets into Quantum Spin Liquids via Global Cavity Fluctuations, arXiv:2512.05630 (2025).

**中文:** \[77\] C.-R. Mann, M. A. Oehlgrien, B. Jaworowski, G. Calajó, J. Marino, K. S. Choi, and D. E. Chang, 利用全局腔涨落将经典反铁磁体压缩为量子自旋液体, arXiv:2512.05630 (2025).

<a id="R078"></a>

**Source:** PDF 第 9 页 · R078

**Original:** \[78\] J. De Santis et al., Data for: “Realization of a cavity-coupled Rydberg array”, Edmond, V1 (2026), https://doi.org/10.17617/3.60MFFH.

**中文:** \[78\] J. De Santis et al., 《腔耦合里德堡阵列的实现》配套数据, Edmond, V1 (2026), https://doi.org/10.17617/3.60MFFH.

<!-- END PAPER -->

<a id="sec-reading"></a>

## 阅读提示与术语 / Reading notes & terminology

建议依次看 [图 1 的能级与装置](#F001)、[图 2 的色散频移](#F002)、[图 3 的屏蔽对照](#F003) 和 [图 4 的平方根标度](#F004)。最后回看[结论段](#S013)，区分同一位置已经实证的两项能力与尚待实现的门操作及联网用途。

| English | 简体中文 | 本文用法 |
|---|---|---|
| cavity quantum electrodynamics (cQED) | 腔量子电动力学 | 原子与受限光学腔模的相互作用。 |
| cavity finesse | 腔精细度 | 自由光谱范围与半高全宽线宽之比。 |
| cooperativity | 协同性 | 本文定义为 $4g^2/(\kappa\Gamma)$。 |
| dispersive shift | 色散频移 | 原子在失谐条件下引起的腔共振位移。 |
| optical tweezer | 光镊 | 俘获并排布单原子的聚焦光阱。 |
| Rydberg blockade | 里德伯阻塞 | 相互作用使第二次里德伯激发偏离共振。 |
| Raman sideband cooling | 拉曼边带冷却 | 通过分辨运动边带降低振动占据数。 |
| SPAM | 态制备和测量 | 文中的脉冲保真度经过 SPAM 误差校正。 |
| W-state | W 态 | 在多个粒子间相干分布一个激发的态。 |
| s.e.m. | 均值标准误 | 与拟合得到的 $1\sigma$ 置信区间分开理解。 |
