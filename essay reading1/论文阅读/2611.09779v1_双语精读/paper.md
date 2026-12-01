# Differentiable Digital Twins for Optimization, Calibration, and Characterization of Neutral-Atom- and Ion-based Quantum Computers

**中文题名**　面向中性原子与离子量子计算机优化、校准和表征的可微分数字孪生

**作者**　Marco Rossignolo, Lorena C. Bianchet, Anurag Saha Roy, and Shai Machnes

**出处**　arXiv:2611.09779v1 [quant-ph] · 2026-11-06 · [版本页](https://arxiv.org/abs/2611.09779v1)

PDF 文件页序与印刷页码一致（1–27）。[打开离线阅读页](reader.html)

**章节目录**　[摘要](#H001) · [1 引言](#H002) · [2 在 qruise-toolset 中建模](#H003) · [3 在原子系统中的应用](#H019) · [4 结论](#H043) · [致谢](#H044) · [参考文献](#H045) · [附录 A 单比特与双比特量子过程层析](#H046) · [附录 B 封闭与开放量子系统](#H058) · [附录 C 基准测试技术](#H059) · [附录 D 无反冲协议优化](#H062) · [附录 E 双比特门的相关不保真度](#H070) · [附录 F Mølmer–Sørensen 门的最优参数](#H074) · [附录 G 贝叶斯校准的灵敏度分析](#H075)

**PDF 页码目录**　[1](#S001) · [2](#S010) · [3](#S026) · [4](#S036) · [5](#S045) · [6](#S060) · [7](#S067) · [8](#S084) · [9](#S099) · [10](#S106) · [11](#S111) · [12](#S118) · [13](#S125) · [14](#S134) · [15](#S142) · [16](#R016) · [17](#R037) · [18](#S143) · [19](#S155) · [20](#S167) · [21](#S181) · [22](#S192) · [23](#S199) · [24](#S210) · [25](#S224) · [26](#S236) · [27](#C019)

<a id="M001"></a>

**Source:** PDF 第 1 页 · M001

**Original:** Qruise GmbH, 66113 Saarbrücken, Germany

**中文:** Qruise GmbH，德国萨尔布吕肯 66113

<a id="H001"></a>

## 摘要

**Source:** PDF 第 1 页 · H001

**Original:** Abstract

<a id="S001"></a>

**Source:** PDF 第 1 页 · S001

**Original:** Quantum technologies based on individually controlled atoms are among the most promising platforms for scalable quantum computing, owing to their favorable coherence properties and controllability. Nonetheless, achieving reliable and high-fidelity gate operations remains challenging due to the sensitivity of these systems to noise and hardware imperfections. In this work, we introduce a comprehensive software toolset designed to model atomic quantum systems with high precision and simulate qubit gate dynamics. By integrating quantum optimal control and benchmarking techniques with automatic differentiation for efficient and accurate gradient-based optimization, the toolset enables significant improvements in gate performance. We demonstrate its capabilities through detailed case studies involving both neutral atoms and trapped ions, highlighting its effectiveness in enhancing quantum gate fidelities, and providing valuable insights for experimental implementation.

**中文:** 由独立操控的原子构成的量子技术，凭借良好的相干特性和可控性，是最有希望实现可扩展量子计算的平台之一。然而，这些系统对噪声和硬件缺陷敏感，因而可靠、高保真的门操作仍难以实现。本文介绍一套综合软件工具，用于高精度建模原子量子系统并模拟量子比特的门动力学。工具将量子最优控制与基准测试相结合，并借助自动微分实现高效、准确的梯度优化，从而显著改善门性能。我们通过涉及中性原子和囚禁离子的详细案例展示其能力，说明它能有效提高量子门保真度，并为实验实现提供参考。

<a id="H002"></a>

## 1 引言

**Source:** PDF 第 1 页 · H002

**Original:** 1 Introduction

<a id="S002"></a>

**Source:** PDF 第 1 页 · S002

**Original:** Over the past decade, quantum technologies have evolved from primarily academic research into a rapidly developing field with commercial, security, and industrial applications. Neutral atoms \[[1](#R001)–[4](#R004)\] and trapped ions \[[5](#R005)–[8](#R008)\] are promising platforms for large-scale fault-tolerant quantum computing because their qubits are intrinsically identical and combine precise control, strong interactions, flexible connectivity, and long coherence times.

**中文:** 过去十年，量子技术由以学术研究为主，发展成在商业、安全和工业领域均有应用的快速发展领域。中性原子 \[[1](#R001)–[4](#R004)\] 和囚禁离子 \[[5](#R005)–[8](#R008)\] 是实现大规模容错量子计算的有望平台，因为它们的量子比特天然全同，并兼具精确操控、强相互作用、灵活连通性和长相干时间。

<a id="S003"></a>

**Source:** PDF 第 1 页 · S003

**Original:** Realizing this potential requires models that capture relevant device physics and control hardware, together with optimization and calibration methods that connect those models to experiment \[[9](#R009)–[14](#R014)\]. Here we present `qruise-toolset`, a differentiable-digital-twin framework building on established optimization and characterization methods \[[15](#R015)–[17](#R017)\]. Although the examples in this work concern atomic systems, the framework is applicable to other quantum hardware platforms, including superconducting and solid-state qubits \[[18](#R018)–[21](#R021)\].

**中文:** 要发挥这一潜力，需要有模型捕捉相关器件物理与控制硬件特性，还需要优化和校准方法将模型与实验连接起来 \[[9](#R009)–[14](#R014)\]。我们在此提出 qruise-toolset，它是在已有优化和表征方法 \[[15](#R015)–[17](#R017)\] 基础上构建的可微分数字孪生框架。本文示例涉及原子系统，框架也可用于包括超导和固态量子比特在内的其他量子硬件平台 \[[18](#R018)–[21](#R021)\]。

<a id="S004"></a>

**Source:** PDF 第 1 页 · S004

**Original:** We first describe the Hamiltonian, control-stack, simulation, optimization, benchmarking, and calibration components of the framework. We then discuss the physical modeling requirements of neutral-atom and trapped-ion processors and demonstrate the methods using recoil-free and two-qubit neutral-atom gates, analog quantum simulation, trapped-ion gates, and Bayesian calibration.

**中文:** 我们先介绍框架中的哈密顿量、控制栈、仿真、优化、基准测试和校准组件。随后讨论中性原子与囚禁离子处理器的物理建模要求，并通过中性原子无反冲门与双比特门、模拟式量子仿真、囚禁离子门和贝叶斯校准展示这些方法。

<a id="M002"></a>

**Source:** PDF 第 1 页 · M002

**Original:** Marco Rossignolo: rossignolomarco@gmail.com

**中文:** 通讯作者 Marco Rossignolo，电子邮箱 rossignolomarco@gmail.com

<a id="H003"></a>

## 2 在 qruise-toolset 中建模

**Source:** PDF 第 1 页 · H003

**Original:** 2 Modelling in qruise-toolset

<a id="S005"></a>

**Source:** PDF 第 1 页 · S005

**Original:** In this section, we describe how to initialize the system Hamiltonian using symbolic representations and how time-dependent controls are incorporated, including imperfections introduced by control electronics. We outline the various quantum dynamics simulation capabilities of the `qruise-toolset` library, such as exact state evolution and bit-string sampling via our Qiskit-compatible backend. Furthermore, we introduce both optimal and robust optimal control techniques to enhance gate performance, and conclude with benchmarking procedures for evaluating the quantum processing unit (QPU) and calibration methods.

**中文:** 本节介绍如何使用符号表示初始化系统哈密顿量，以及如何纳入含控制电子学缺陷的时变控制。我们概述 qruise-toolset 库的多种量子动力学仿真功能，包括精确的量子态演化，以及通过兼容 Qiskit 的后端进行比特串采样。随后介绍用于改善门性能的最优控制和鲁棒最优控制技术，最后给出评估量子处理单元（QPU）的基准测试流程和校准方法。

<a id="H004"></a>

### 2.1 哈密顿量的符号表示

**Source:** PDF 第 1 页 · H004

**Original:** 2.1 Hamiltonian symbolic representation

<a id="S006"></a>

**Source:** PDF 第 1 页 · S006

**Original:** A general Hamiltonian, $H$, for a quantum system can be written as

**中文:** 量子系统的一般哈密顿量 $H$ 可写为

<a id="E001"></a>

**Source:** PDF 第 1 页 · E001 · (1)

$$
H=H_{0}+H_{D}(t),
$$

[核对原图](assets/E001.png)

<a id="S007"></a>

**Source:** PDF 第 1 页 · S007

**Original:** where $H_{0}$ is the time-independent part, and $H_{D}(t)$ is the time-dependent driving part.

**中文:** 其中 $H_0$ 是时间无关部分，$H_D(t)$ 是时变驱动部分。

<a id="S008"></a>

**Source:** PDF 第 1 页 · S008

**Original:** Since we focus on qubit evolution, we model the Hamiltonian as an interaction with auxiliary degrees of freedom—collectively referred to as motional modes—representing all system components that couple to the qubits.

**中文:** 由于我们关注量子比特演化，建模时将哈密顿量中的量子比特与辅助自由度相互作用纳入考虑。这些辅助自由度统称为运动模，代表系统中所有与量子比特耦合的组成部分。

<a id="S009"></a>

**Source:** PDF 第 1 页 · S009

**Original:** The time-independent part can be expressed as:

**中文:** 时间无关部分可表示为

<a id="E002"></a>

**Source:** PDF 第 1 页 · E002 · (2)

$$
H_{0}=H_{\bar{q}}\otimes\mathbb{I}_{\bar{m}}+\mathbb{I}_{\bar{q}}\otimes H_{\bar{m}}+H_{\bar{q}_{c}}\otimes H_{\bar{m}_{c}},
$$

[核对原图](assets/E002.png)

<a id="S010"></a>

**Source:** PDF 第 1–2 页 · S010

**Original:** where $H_{\bar{q}}$ is the sum of single-particle Hamiltonians for qubits in $\bar{q}=(q_{1},\dots,q_{n})$, $H_{\bar{m}}$ is the sum of single-particle Hamiltonians for motional modes $\bar{m}=(m_{1},\dots,m_{s})$, $H_{\bar{q}_{c}}\otimes H_{\bar{m}_{c}}$ captures couplings between qubits and motional modes as well as internal mode interactions.

**中文:** 其中 $H_{\bar q}$ 是 $\bar q=(q_1,\dots,q_n)$ 中各量子比特单粒子哈密顿量之和，$H_{\bar m}$ 是运动模 $\bar m=(m_1,\dots,m_s)$ 的单粒子哈密顿量之和。$H_{\bar q_c}\otimes H_{\bar m_c}$ 描述量子比特与运动模的耦合以及运动模内部的相互作用。

<a id="S011"></a>

**Source:** PDF 第 2 页 · S011

**Original:** The time-dependent driving part is modeled as:

**中文:** 时变驱动部分建模为

<a id="E003"></a>

**Source:** PDF 第 2 页 · E003 · (3)

$$
H_{D}(t)=H_{\bar{q}_{d}}(t)\otimes H_{\bar{m}_{d}},
$$

[核对原图](assets/E003.png)

<a id="S012"></a>

**Source:** PDF 第 2 页 · S012

**Original:** where $H_{\bar{q}_{d}}(t)$ acts on the driven qubit subspace and $H_{\bar{m}_{d}}$ is the accompanying operator on the motional subspace. Time dependence is typically restricted to $H_{\bar{q}_{d}}(t)$.

**中文:** 其中 $H_{\bar q_d}(t)$ 作用于被驱动的量子比特子空间，$H_{\bar m_d}$ 是作用于运动子空间的对应算符。通常只有 $H_{\bar q_d}(t)$ 随时间变化。

<a id="S013"></a>

**Source:** PDF 第 2 页 · S013

**Original:** In the `qruise-toolset` framework, a symbolic Hamiltonian is specified together with model parameters and their initial values. Its main components are subsystems, couplings, and drives. Each single-particle Hamiltonian, denoted as $H_{0}$, is represented by a subsystem. A subsystem is a collection of local operators that form the building blocks of the total Hamiltonian. The interaction terms are implemented as couplings, which link subsystems and define their mutual interactions. The time-dependent part, $H_{D}(t)$, corresponds to the drives, which incorporate time-dependent functions and symbolic representation of the drive field. An illustration of this framework can be found in [Figure 1](#F001).

**中文:** 在 qruise-toolset 框架中，符号哈密顿量与模型参数及其初值一起指定。它主要包含子系统、耦合和驱动。每个记为 $H_0$ 的单粒子哈密顿量用一个子系统表示。子系统是局域算符的集合，这些算符是构造总哈密顿量的基本单元。相互作用项由耦合实现，耦合连接子系统并定义它们的相互作用。时变部分 $H_D(t)$ 对应驱动，包含时变函数及驱动场的符号表示。框架示意见[图 1](#F001)。

<a id="F001"></a>

##### 图 1

**Source:** PDF 第 2 页 · F001

**Placed near:** [PDF 第 2 页 · S013](#S013)

![Figure 1](assets/F001-1.png)

<a id="C001"></a>

**Original caption:** Figure 1: Pictorial representation of the symbolic-Hamiltonian [Equation 4](#E004) for a composite system. Nodes at left denote qubit (dots) and motional-mode (potential) subsystems. Coupling terms $V_{i}$ connect subsystems, while $D$ denotes a time-dependent drive.

**中文图注:** 图 1　复合系统的符号哈密顿量[式 (4)](#E004) 示意。左侧节点表示量子比特（圆点）和运动模（势阱）子系统。耦合项 $V_i$ 连接子系统，$D$ 表示时变驱动。

<a id="S014"></a>

**Source:** PDF 第 2 页 · S014

**Original:** In the framework notation, the Hamiltonian is written as

**中文:** 采用框架中的记号，哈密顿量写为

<a id="E004"></a>

**Source:** PDF 第 2 页 · E004 · (4)

$$
H=H_{s}+H_{c}+H_{D}(t),
$$

[核对原图](assets/E004.png)

<a id="S015"></a>

**Source:** PDF 第 2 页 · S015

**Original:** where each term is defined as follows:

**中文:** 各项定义如下。

<a id="E005"></a>

**Source:** PDF 第 2 页 · E005 · (5)

$$
H_{s}=\sum_{i=1}^{N}H_{s,i}\left(\hat{\bar{O}}_{i},\bar{\theta}_{i}\right),
$$

[核对原图](assets/E005.png)

<a id="E006"></a>

**Source:** PDF 第 2 页 · E006 · (6)

$$
H_{c}=\sum_{r}H_{c,r}\left(\left\{\hat{\bar{O}}_{1},\ldots,\hat{\bar{O}}_{N}\right\},\bar{\theta}_{r}^{(c)}\right),
$$

[核对原图](assets/E006.png)

<a id="E007"></a>

**Source:** PDF 第 2 页 · E007 · (7)

$$
H_{D}(t)=\sum_{d}H_{D,d}\left(\left\{\hat{\bar{O}}_{1},\ldots,\hat{\bar{O}}_{N}\right\},\bar{\theta}_{d}^{(D)},\bar{f}_{d}(t),\bar{u}_{d}\right),
$$

[核对原图](assets/E007.png)

<a id="S016"></a>

**Source:** PDF 第 2 页 · S016

**Original:** where $N$ is the total number of subsystems, $\hat{\bar{O}}_{i}$ is the set of local operators of the $i^{\text{th}}$ subsystem, $\bar{\theta}_{i}$, $\bar{\theta}_{r}^{(c)}$ and $\bar{\theta}_{d}^{(D)}$ are the model parameters associated with subsystem $i$, the $r^{\text{th}}$ coupling term, and the $d^{\text{th}}$ drive, respectively. The set of symbols $\bar{f}_{d}(t)$ are arbitrary time-dependent modulation functions, and $\bar{u}_{d}$ represents the set of symbolic control fields.

**中文:** 其中 $N$ 是子系统总数，$\hat{\bar O}_i$ 是第 $i$ 个子系统的局域算符集合。$\bar\theta_i$、$\bar\theta_r^{(c)}$ 和 $\bar\theta_d^{(D)}$ 分别是子系统 $i$、第 $r$ 个耦合项与第 $d$ 个驱动的模型参数。符号集合 $\bar f_d(t)$ 表示任意时变调制函数，$\bar u_d$ 表示符号控制场的集合。

<a id="N016"></a>

> ##### 解读｜符号模型如何接上控制链
>
> 式 (5) 中的局域算符实际通过张量积嵌入总希尔伯特空间，未作用的子系统补恒等算符。式 (6) 选择跨子系统的算符组合，式 (7) 把硬件生成的时变信号乘到驱动项上。求导时，梯度沿「包络参数 → 控制栈输出 → 传播子 → 目标函数」反向传播。预测的可信度取决于该链条是否建模了实验中的带宽、时延和非线性。

<a id="H005"></a>

##### 量子比特与运动模作为子系统

**Source:** PDF 第 2 页 · H005

**Original:** Qubits and Motional Modes as Subsystems

<a id="S017"></a>

**Source:** PDF 第 2 页 · S017

**Original:** For a minimal system comprising one qubit and one motional mode, the Hamiltonian is

**中文:** 对于仅含一个量子比特与一个运动模的最小系统，哈密顿量为

<a id="E008"></a>

**Source:** PDF 第 2 页 · E008 · (8)

$$
H=H_{q}\otimes\mathbb{I}_{m}+\mathbb{I}_{q}\otimes H_{m},
$$

[核对原图](assets/E008.png)

<a id="S018"></a>

**Source:** PDF 第 2 页 · S018

**Original:** where $H_{q}$ and $H_{m}$ are the single-particle Hamiltonians for the qubit and motional mode, respectively, and $\mathbb{I}_{q}$ and $\mathbb{I}_{m}$ are identity operators on the respective subspaces.

**中文:** 其中 $H_q$ 和 $H_m$ 分别是量子比特和运动模的单粒子哈密顿量，$\mathbb I_q$ 和 $\mathbb I_m$ 是相应子空间的恒等算符。

<a id="S019"></a>

**Source:** PDF 第 2 页 · S019

**Original:** A qubit Hamiltonian may take the form:

**中文:** 量子比特的哈密顿量可取如下形式。

<a id="E009"></a>

**Source:** PDF 第 2 页 · E009

$$
H_{q}=\frac{\Delta}{2}\sigma_{z},
$$

[核对原图](assets/E009.png)

<a id="S020"></a>

**Source:** PDF 第 2 页 · S020

**Original:** where $\Delta$ is the qubit detuning and $\sigma_{z}$ is the Pauli-Z operator. In `qruise-toolset`, $\Delta$ is a model parameter and $\sigma_{z}$ is a local operator. The subsystem can also contain other local operators like number operators and raising or lowering operators. This allows the definition of the couplings and drives later.

**中文:** 其中 $\Delta$ 是量子比特失谐，$\sigma_z$ 是泡利 $Z$ 算符。在 qruise-toolset 中，$\Delta$ 是模型参数，$\sigma_z$ 是局域算符。子系统也可包含粒子数算符、升算符或降算符等局域算符，供后续定义耦合和驱动。

<a id="S021"></a>

**Source:** PDF 第 2 页 · S021

**Original:** A typical motional Hamiltonian is:

**中文:** 一种典型的运动哈密顿量为

<a id="E010"></a>

**Source:** PDF 第 2 页 · E010

$$
H_{m}=\omega_{m}\hat{a}^{\dagger}\hat{a},
$$

[核对原图](assets/E010.png)

<a id="S022"></a>

**Source:** PDF 第 2 页 · S022

**Original:** where $\omega_{m}$ is the mode frequency, and $\hat{a}$ and $\hat{a}^{\dagger}$ are the annihilation and creation operators of the motional mode, respectively.

**中文:** 其中 $\omega_m$ 是模频率，$\hat a$ 和 $\hat a^\dagger$ 分别是该运动模的湮灭算符和产生算符。

<a id="H006"></a>

##### 量子比特相互作用作为耦合

**Source:** PDF 第 2 页 · H006

**Original:** Qubit interaction as coupling

<a id="S023"></a>

**Source:** PDF 第 2 页 · S023

**Original:** As a coupling example, the Van der Waals interaction between two qubits can be modelled as:

**中文:** 以耦合为例，两个量子比特之间的范德瓦耳斯相互作用可建模为

<a id="E011"></a>

**Source:** PDF 第 2 页 · E011

$$
H_{c,q}=V_{r}\,n_{1}n_{2},
$$

[核对原图](assets/E011.png)

<a id="S024"></a>

**Source:** PDF 第 2 页 · S024

**Original:** where $V_{r}$ is the interaction strength and $n_{i}$ is the projector (number operator) acting on the $i^{\text{th}}$ qubit subsystem. In `qruise-toolset`, the interaction strength, $V_{r}$, is a model parameter, and $n_{i}$ is a local operator that has to be defined in the particle subsystem.

**中文:** 其中 $V_r$ 是相互作用强度，$n_i$ 是作用于第 $i$ 个量子比特子系统的投影算符（粒子数算符）。在 qruise-toolset 中，$V_r$ 是模型参数，$n_i$ 是必须在粒子子系统中定义的局域算符。

<a id="H007"></a>

##### 驱动

**Source:** PDF 第 2 页 · H007

**Original:** Drive

<a id="S025"></a>

**Source:** PDF 第 2 页 · S025

**Original:** A typical example of a drive is:

**中文:** 典型的驱动示例如下。

<a id="E012"></a>

**Source:** PDF 第 2 页 · E012

$$
H_{D}(t)=\frac{\Omega(t)}{2}\left(\sigma_{+}e^{i\eta(\hat{a}+\hat{a}^{\dagger})}+\text{H.c.}\right),
$$

[核对原图](assets/E012.png)

<a id="S026"></a>

**Source:** PDF 第 2–3 页 · S026

**Original:** where $\Omega(t)$ is the time-dependent Rabi frequency defined via a symbolic control field, $\eta$ is the Lamb-Dicke parameter that quantifies the strength of the qubit-motional coupling, and $\sigma_{+}$ is the raising operator acting on the qubit. In `qruise-toolset`, such a drive is constructed by selecting the appropriate subsystem operators (e.g., $\sigma_{+}$, $\hat{a}$), defining symbolic expressions involving exponentials or other operator combinations, and linking the symbolic Hamiltonian term to a user-defined control signal, $\bar{u}_{d}$(e.g., $\Omega(t)$ is the symbolic representation of the control signal $u$).

**中文:** 其中 $\Omega(t)$ 是由符号控制场定义的时变拉比频率，$\eta$ 是量化量子比特与运动耦合强度的 Lamb–Dicke 参数，$\sigma_+$ 是作用于量子比特的升算符。在 qruise-toolset 中，构造这种驱动需要选择合适的子系统算符（如 $\sigma_+$、$\hat a$），定义含指数或其他算符组合的符号表达式，再将哈密顿量符号项关联到用户定义的控制信号 $\bar u_d$（例如 $\Omega(t)$ 是控制信号 $u$ 的符号表示）。

<a id="H008"></a>

##### 说明

**Source:** PDF 第 3 页 · H008

**Original:** Remark

<a id="S027"></a>

**Source:** PDF 第 3 页 · S027

**Original:** All symbols and notations introduced in this section will be consistently used throughout the manuscript to ensure clarity and continuity.

**中文:** 本节引入的符号和记号将在全文中统一使用，以保持清晰和连贯。

<a id="H009"></a>

### 2.2 控制栈建模

**Source:** PDF 第 3 页 · H009

**Original:** 2.2 Control stack modelling

<a id="S028"></a>

**Source:** PDF 第 3 页 · S028

**Original:** The control stack is a layered system responsible for generating, delivering, and managing the physical control signals that manipulate and read out qubit states. To replicate the behaviour of diverse experimental setups, the qruise software provides a flexible and modular framework for modelling quantum control stacks. This includes components such as laser sources, arbitrary waveform generators (AWGs), analog-to-digital converters and local oscillators, among others. Users define the external driving fields through envelope objects, which specify the temporal profile of control signals. These envelopes can be arbitrary piecewise-defined shapes or expansions in a specific basis, such as the Fourier basis. All parameters defining the control fields are collected in the set $\bar{\varphi}^{(e)}$. By incorporating the behavior of electronic components that generate and shape control signals, `qruise-toolse` supports realistic control-layer simulations. Predefined stack models emulate standard AWG behavior, while custom components represent experiment-specific hardware. Hardware parameters form the set $\bar{\varphi}^{(s)}$. Varying stack and envelope parameters quantifies how hardware characteristics and signal distortions affect gate performance. The resulting control pulses construct the driving Hamiltonian and enable fidelity simulations under realistic noise conditions ([Figure 2](#F002)).

**中文:** 控制栈是一个分层系统，负责生成、传送和管理操纵及读出量子比特状态所用的物理控制信号。为复现不同实验装置的行为，qruise 软件为量子控制栈提供了灵活的模块化建模框架，涵盖激光源、任意波形发生器（AWG）、模数转换器和本振等组件。用户借助包络对象定义外部驱动场，指定控制信号的时间轮廓。包络可以是任意分段形状，也可以在傅里叶基等特定基下展开。定义控制场的所有参数构成集合 $\bar\varphi^{(e)}$。纳入生成和整形控制信号的电子组件行为后，qruise-toolse 支持接近实际的控制层仿真。预设的栈模型模拟标准 AWG，自定义组件则表示实验特有的硬件。硬件参数构成集合 $\bar\varphi^{(s)}$。改变控制栈和包络参数，可以量化硬件特性和信号失真如何影响门性能。所得控制脉冲构成驱动哈密顿量，可用于仿真实际噪声条件下的保真度（[图 2](#F002)）。

<a id="F002"></a>

##### 图 2

**Source:** PDF 第 4 页 · F002

**Placed near:** [PDF 第 3 页 · S028](#S028)

![Figure 2](assets/F002-1.png)

<a id="C002"></a>

**Original caption:** Figure 2: For each symbolic drive $u_{k}$, the user has to associate an envelope, e.g. piecewise constant, Fourier basis, sigmoid, or a composition of these. After that, the composite envelope passes through the control electronics, where the hardware imperfections change the shape through a composition of user response functions, summarized by $h(t)$ in the figure. Finally, the resulting signal $\mathcal{S}_{k}(t)$ is used in the system simulation.

**中文图注:** 图 2　用户需为每个符号驱动 $u_k$ 指定一个包络，例如分段常数、傅里叶基、S 形函数或这些函数的组合。合成包络随后通过控制电子学，硬件缺陷通过一系列用户响应函数改变其形状，图中统记为 $h(t)$。最终信号 $\mathcal S_k(t)$ 用于系统仿真。

<a id="H010"></a>

### 2.3 仿真

**Source:** PDF 第 3 页 · H010

**Original:** 2.3 Simulation

<a id="S029"></a>

**Source:** PDF 第 3 页 · S029

**Original:** After building the Hamiltonian system and defining the control stack, the propagation methods simulate closed and open quantum dynamics (Appendix [B](#H058)). Stochastic fluctuations with arbitrary power spectral densities can be injected through the noise-generation toolkit. A custom Qiskit \[[22](#R022)\] backend exposes model-based QPU measurement outcomes.

**中文:** 构建系统哈密顿量并定义控制栈后，使用传播方法仿真封闭和开放量子动力学（[附录 B](#H058)）。噪声生成工具可以注入具有任意功率谱密度的随机涨落。自定义 Qiskit \[[22](#R022)\] 后端提供基于模型的 QPU 测量结果。

<a id="H011"></a>

#### 2.3.1 噪声生成

**Source:** PDF 第 3 页 · H011

**Original:** 2.3.1 Noise Generation

<a id="S030"></a>

**Source:** PDF 第 3 页 · S030

**Original:** To accurately simulate realistic quantum dynamics, noise processes with arbitrary power spectral density (PSD) can be injected into the control parameters. One method for generating such noise traces involves constructing a real-valued, zero-mean Gaussian process $X(t)$ with a target PSD $S_{X}(f)$, using a Fourier-based synthesis approach:

**中文:** 为准确仿真实际量子动力学，可在控制参数中注入具有任意功率谱密度（PSD）的噪声过程。一种生成此类噪声轨迹的方法是用傅里叶合成构造目标 PSD 为 $S_X(f)$ 的实值零均值高斯过程 $X(t)$。

<a id="E013"></a>

**Source:** PDF 第 3 页 · E013

$$
X(t)=\sum_{j=1}^{\infty}2\sqrt{S_{X}(f_{j})\Delta f}\cos(2\pi f_j t + \varphi_j),
$$

[核对原图](assets/E013.png)

<a id="S031"></a>

**Source:** PDF 第 3 页 · S031

**Original:** where the phases $\varphi_{j}$ are independently drawn from the uniform distribution $\mathcal{U}[0,2\pi]$, and the frequencies are defined as $f_{j}=j\Delta f$. This construction ensures that the generated time trace exhibits the correct statistical variance,

**中文:** 其中，相位 $\varphi_j$ 独立地从均匀分布 $\mathcal U[0,2\pi]$ 抽取，频率定义为 $f_j=j\Delta f$。这一构造保证生成的时间轨迹具有正确的统计方差

<a id="E014"></a>

**Source:** PDF 第 3 页 · E014

$$
\sigma_{X}^{2}=2\sum_{j=1}^{\infty}S_{X}(f_{j})\Delta f,
$$

[核对原图](assets/E014.png)

<a id="S032"></a>

**Source:** PDF 第 3 页 · S032

**Original:** faithfully reproducing the desired spectral characteristics of the noise process. An efficient alternative for generating stochastic time series with a given PSD is based on the inverse fast Fourier transform (FFT). The method proposed in \[[23](#R023), [24](#R024)\] proceeds by defining the target PSD, $S(\omega)$, over a discrete frequency grid. For each frequency, $\omega_{i}$, we generate two independent standard normal random variables to construct a complex-valued Fourier component $f(\omega_{i})$, scaled as

**中文:** 由此复现目标噪声过程的频谱特征。生成具有指定 PSD 的随机时间序列的另一种高效方法采用逆快速傅里叶变换（FFT）。文献 \[[23](#R023), [24](#R024)\] 的方法先在离散频率网格上定义目标 PSD $S(\omega)$。对每个频率 $\omega_i$，生成两个独立标准正态随机变量以构造复数傅里叶分量 $f(\omega_i)$，缩放方式为

<a id="E015"></a>

**Source:** PDF 第 3 页 · E015

$$
f(\omega_{i})=\sqrt{\tfrac{1}{2}S(\omega_{i})}\,(a_{i}+ib_{i}),
$$

[核对原图](assets/E015.png)

<a id="S033"></a>

**Source:** PDF 第 3 页 · S033

**Original:** where $a_{i},b_{i}\sim\mathcal{N}(0,1)$. To ensure a real-valued time trace, we enforce Hermitian symmetry in the frequency domain via $f(-\omega_{i})=f^{*}(\omega_{i})$, and set the Nyquist frequency component to be real-valued. Applying the inverse FFT to this symmetrized frequency-domain signal yields a real-valued stochastic process $X(t)$ with the desired spectral and statistical characteristics. This method avoids artifacts such as spurious peaks associated with discrete dominant frequencies, providing smooth and reliable noise traces.

**中文:** 其中 $a_i,b_i\sim\mathcal N(0,1)$。为使时间轨迹为实值，在频域施加厄米对称 $f(-\omega_i)=f^*(\omega_i)$，并令奈奎斯特频率分量为实数。对这一对称化的频域信号作逆 FFT，即得到具有所需频谱和统计性质的实值随机过程 $X(t)$。该方法可避免离散主导频率所伴随的伪峰等伪影，提供平滑而可靠的噪声轨迹。

<a id="N033"></a>

> ##### 解读｜从频谱到实值噪声
>
> 独立均匀相位使不同频率项的交叉项在系综平均下消失，且 $\langle\cos^2\rangle=1/2$。于是每个正频率项贡献 $2S_X(f_j)\Delta f$，与原文的方差式一致。实现逆 FFT 时要用同一套单边或双边 PSD 约定，并处理 DC、奈奎斯特分量与 FFT 归一化。固定振幅随机相位的有限频率和一般只在许多分量共同贡献时近似高斯。

<a id="H012"></a>

#### 2.3.2 Qiskit 后端

**Source:** PDF 第 3 页 · H012

**Original:** 2.3.2 Qiskit backend

<a id="S034"></a>

**Source:** PDF 第 3 页 · S034

**Original:** The `qruise-toolset` provides a custom Qiskit backend built on top of the user-defined system Hamiltonian and control stack. This backend allows seamless integration with the Qiskit ecosystem, enabling tasks such as randomized benchmarking, transpilation, and quantum volume estimation. Users can simulate the execution of Qiskit circuits and retrieve realistic measurement outcomes, bridging the gap between idealized gate-level circuits and physically informed hardware models.

**中文:** qruise-toolset 提供构建于用户自定义系统哈密顿量和控制栈上的 Qiskit 后端。它可与 Qiskit 生态集成，支持随机基准测试、转译和量子体积估计等任务。用户可仿真 Qiskit 线路的执行并获得贴近实际的测量结果，从而将理想化的门级线路与包含物理细节的硬件模型连接起来。

<a id="H013"></a>

### 2.4 最优控制

**Source:** PDF 第 3 页 · H013

**Original:** 2.4 Optimal control

<a id="S035"></a>

**Source:** PDF 第 3 页 · S035

**Original:** The performance of quantum operations is often reduced by noise and coupling to external degrees of freedom. In this work, quantum optimal control (QOC) shaped time-dependent controls to maximize fidelity-based objective functions. Gradient-based algorithms from the BFGS \[[25](#R025)\] or SGD \[[26](#R026)\] families iteratively updated the control parameters. Robust QOC incorporated parameter uncertainties directly in the objective to identify controls that maintained high fidelity across the modeled variations. Applications of QOC and robust QOC appear in [section 3](#H019).

**中文:** 噪声和外部自由度耦合往往会降低量子操作的性能。本文利用量子最优控制（QOC）对时变控制整形，以最大化基于保真度的目标函数。BFGS \[[25](#R025)\] 或 SGD \[[26](#R026)\] 系列的梯度算法迭代更新控制参数。鲁棒 QOC 将参数不确定性直接纳入目标函数，以找到在所建模变化范围内仍保持高保真度的控制。QOC 和鲁棒 QOC 的应用见[第 3 节](#H019)。

<a id="H014"></a>

#### 2.4.1 自动微分

**Source:** PDF 第 4 页 · H014

**Original:** 2.4.1 Automatic differentiation

<a id="S036"></a>

**Source:** PDF 第 4 页 · S036

**Original:** The symbolic Hamiltonian, control envelopes, and propagation routines are differentiable with respect to model and control parameters. Automatic differentiation (AD) evaluates derivatives of a chosen objective function through the complete simulation without finite-difference approximations. In contrast, finite-difference gradients require separate simulations for perturbed parameter values and depend on a manually selected perturbation size: overly large steps introduce truncation error, whereas overly small steps amplify numerical noise. For a model with many control parameters, finite differences also scale linearly with the parameter count, while reverse-mode automatic differentiation evaluates the full gradient at a computational cost comparable to a small number of simulations. The AD engine supports both built-in and custom-defined cost functions based on fidelity metrics. Once a cost function is specified, gradient-based optimization algorithms are employed to iteratively adjust the control parameters and converge toward high fidelity shapes.

**中文:** 符号哈密顿量、控制包络和传播例程对模型参数与控制参数均可微。自动微分（AD）贯穿整个仿真，对给定目标函数求导，无需有限差分近似。有限差分梯度则需针对扰动后的参数值分别仿真，并依赖人工选定的扰动幅度。步长过大会引入截断误差，过小会放大数值噪声。对具有许多控制参数的模型，有限差分成本还随参数个数线性增长，而反向模式自动微分可用相当于少量仿真的成本求得完整梯度。AD 引擎支持基于保真度指标的内置和自定义代价函数。指定代价函数后，采用基于梯度的优化算法反复调整控制参数，使波形收敛至高保真度。

<a id="H015"></a>

### 2.5 基准测试与校准

**Source:** PDF 第 4 页 · H015

**Original:** 2.5 Benchmarking and calibration

<a id="S037"></a>

**Source:** PDF 第 4 页 · S037

**Original:** Once QOC pulses have been designed to implement high-fidelity gate operations, experimental validation becomes crucial. `qruise-toolset` offers a comprehensive suite of benchmarking and calibration tools to assess gate performance and iteratively refine system parameters. This section focuses on quantum process tomography and Bayesian calibration methods. Additional details on implementing randomized benchmarking and quantum volume protocols are provided in Appendix [C](#H059).

**中文:** 设计好执行高保真门操作的 QOC 脉冲后，实验验证至关重要。qruise-toolset 提供一套完整的基准测试与校准工具，用以评估门性能并迭代细化系统参数。本节着重介绍量子过程层析和贝叶斯校准。随机基准测试和量子体积协议的实现细节见[附录 C](#H059)。

<a id="H016"></a>

#### 2.5.1 量子过程层析

**Source:** PDF 第 4 页 · H016

**Original:** 2.5.1 Quantum Process Tomography

<a id="S038"></a>

**Source:** PDF 第 4 页 · S038

**Original:** Assuming an initially uncorrelated qubit–motional mode state, the reduced dynamics of the qubit—treated as an open quantum system—are described by a completely positive map,

**中文:** 假设量子比特和运动模初态无关联，将量子比特视为开放量子系统，其约化动力学由完全正映射描述。

<a id="E016"></a>

**Source:** PDF 第 4 页 · E016

$$
\mathcal{E}(\rho)=\sum_{i}A_{i}\rho A_{i}^{\dagger},
$$

[核对原图](assets/E016.png)

<a id="S039"></a>

**Source:** PDF 第 4 页 · S039

**Original:** where the Kraus operators $\{A_{i}\}$ satisfy $\sum_{i}A_{i}^{\dagger}A_{i}\leq I$, with equality in the trace-preserving case. The total Hilbert space is defined as $\mathcal{H}=\mathcal{H}_{\text{qubit}}\otimes\mathcal{H}_{\text{motion}}$. To reconstruct the map $\mathcal{E}$, we express it in a fixed operator basis $\{E_{i}\}$ for $\mathcal{B}(\mathcal{H})$, chosen to satisfy the orthogonality condition:

**中文:** 其中 Kraus 算符 $\{A_i\}$ 满足 $\sum_i A_i^\dagger A_i\leq I$，保迹时取等号。总希尔伯特空间定义为 $\mathcal H=\mathcal H_{\text{qubit}}\otimes\mathcal H_{\text{motion}}$。为重构映射 $\mathcal E$，将其在 $\mathcal B(\mathcal H)$ 的一组固定算符基 $\{E_i\}$ 上展开，基满足以下正交条件。

<a id="E017"></a>

**Source:** PDF 第 4 页 · E017

$$
\operatorname{Tr}(E_{i}^{\dagger}E_{j})=d\,\delta_{ij},
$$

[核对原图](assets/E017.png)

<a id="S040"></a>

**Source:** PDF 第 4 页 · S040

**Original:** where $d=\dim(\mathcal{H})$. In this basis, the process can be written using the $\chi$-matrix representation:

**中文:** 其中 $d=\dim(\mathcal H)$。在该基下，过程可以用 $\chi$ 矩阵表示。

<a id="E018"></a>

**Source:** PDF 第 4 页 · E018 · (9)

$$
\mathcal{E}(\rho)=\sum_{i,j}\chi_{ij}E_{i}\rho E_{j}^{\dagger},
$$

[核对原图](assets/E018.png)

<a id="S041"></a>

**Source:** PDF 第 4 页 · S041

**Original:** where the $\chi$ matrix is positive semi-definite and contains all information about the quantum process. This description naturally arises from a joint unitary evolution followed by a partial trace over the motional degrees of freedom:

**中文:** 其中 $\chi$ 矩阵为半正定，包含量子过程的全部信息。这一描述可由联合幺正演化后对运动自由度取偏迹自然得到。

<a id="E019"></a>

**Source:** PDF 第 4 页 · E019

$$
\mathcal{E}(\rho_{\text{qubit}})=\operatorname{Tr}_{\text{motion}}[U(\rho_{\text{qubit}}\otimes\rho_{\text{motion}})U^{\dagger}].
$$

[核对原图](assets/E019.png)

<a id="S042"></a>

**Source:** PDF 第 4 页 · S042

**Original:** From this, one can define effective Kraus operators acting only on the qubit subspace, allowing the dynamics to be expressed as:

**中文:** 据此可以定义仅作用于量子比特子空间的有效 Kraus 算符，动力学可表示为

<a id="E020"></a>

**Source:** PDF 第 4 页 · E020

$$
\mathcal{E}(\rho_{\text{qubit}})=\sum_{i,j}\chi_{ij}E_{q,i}\rho_{\text{qubit}}E_{q,j}^{\dagger},
$$

[核对原图](assets/E020.png)

<a id="S043"></a>

**Source:** PDF 第 4 页 · S043

**Original:** where $\{E_{q,i}\}$ form a basis for $\mathcal{B}(\mathcal{H}_{\text{qubit}})$. This formulation enables accurate characterization of gate operations in the presence of entanglement or decoherence with motional modes.

**中文:** 其中 $\{E_{q,i}\}$ 构成 $\mathcal B(\mathcal H_{\text{qubit}})$ 的一组基。该表达可在存在与运动模纠缠或退相干时准确表征门操作。

<a id="N043"></a>

> ##### 解读｜为什么迹掉运动后会出现多个 Kraus 算符
>
> 若 $\rho_m=\sum_n p_n\ket n\bra n$ 且初态无关联，插入运动输出基 $\ket k$ 后得 $A_{kn}=\sqrt{p_n}\langle k|U|n\rangle$。每一对初、末运动指标都产生一个作用于比特的算符。联合幺正且完整迹出运动时，$\sum_{kn}A_{kn}^\dagger A_{kn}=I$。若另行投影到计算子空间并丢弃泄漏结果，则一般只保证小于等于恒等算符。

<a id="H017"></a>

##### 单比特过程层析

**Source:** PDF 第 4 页 · H017

**Original:** Single qubit process tomography

<a id="S044"></a>

**Source:** PDF 第 4 页 · S044

**Original:** In the single qubit case, the process tomography simplifies significantly \[[27](#R027)\]. Using the Hermitian operator basis

**中文:** 对于单量子比特，过程层析显著简化 \[[27](#R027)\]。取如下厄米算符基

<a id="E021"></a>

**Source:** PDF 第 4 页 · E021

$$
\tilde{E}_{0}=I,\quad\tilde{E}_{1}=X,\quad\tilde{E}_{2}=-iY,\quad\tilde{E}_{3}=Z,
$$

[核对原图](assets/E021.png)

<a id="S045"></a>

**Source:** PDF 第 5 页 · S045

**Original:** the process matrix $\chi$ becomes a $4\times 4$ matrix, with up to 12 independent parameters for trace-preserving maps. By preparing four input states ($|0\rangle$, $|+\rangle$, $|-\rangle$, and $|1\rangle$) and applying $\mathcal{E}$, one obtains the corresponding output states, which are then used to construct a block matrix. A fixed congruence transformation with

**中文:** 过程矩阵 $\chi$ 为 $4\times4$ 矩阵，保迹映射至多有 12 个独立参数。制备四个输入态（$|0\rangle$、$|+\rangle$、$|-\rangle$ 和 $|1\rangle$）并施加 $\mathcal E$，得到相应的输出态，再用这些输出态构造分块矩阵。利用下式作固定的合同变换

<a id="E022"></a>

**Source:** PDF 第 5 页 · E022

$$
\Lambda=\frac{1}{2}\begin{bmatrix}I&X\\
X&-I\end{bmatrix}
$$

[核对原图](assets/E022.png)

<a id="S046"></a>

**Source:** PDF 第 5 页 · S046

**Original:** yields the reconstructed $\chi$ matrix. Diagonalizing $\chi$ allows extraction of the Kraus operators:

**中文:** 即可重构 $\chi$ 矩阵。对 $\chi$ 对角化可提取 Kraus 算符。

<a id="E023"></a>

**Source:** PDF 第 5 页 · E023

$$
A_{k}=\sqrt{d_{k}}\sum_{j}U_{jk}\tilde{E}_{j},
$$

[核对原图](assets/E023.png)

<a id="S047"></a>

**Source:** PDF 第 5 页 · S047

**Original:** where $d_{k}$ and $U$ are eigenvalues and eigenvectors of $\chi$. For a comprehensive treatment, the reader is referred to Appendix [A.1](#H047).

**中文:** 其中 $d_k$ 和 $U$ 分别是 $\chi$ 的本征值和本征向量。完整处理见[附录 A.1](#H047)。

<a id="H018"></a>

#### 2.5.2 贝叶斯校准

**Source:** PDF 第 5 页 · H018

**Original:** 2.5.2 Bayesian calibration

<a id="S048"></a>

**Source:** PDF 第 5 页 · S048

**Original:** Calibrating the classical parameters governing quantum gates—such as detunings, Rabi frequencies, and trap depths, among others—is critical for high-fidelity operation. Traditional methods, such as parameter sweeps, scale poorly and fail to account for experimental uncertainty. Bayesian calibration offers a systematic alternative to parameter sweeps. A prior distribution encodes existing knowledge of system parameters, while the likelihood quantifies the probability of the measured data for each parameter value. Bayes’ theorem combines these quantities into a posterior distribution:

**中文:** 校准决定量子门的经典参数（包括失谐、拉比频率和阱深等）对高保真运行至关重要。参数扫描等传统方法难以扩展，也无法计入实验不确定性。贝叶斯校准为参数扫描提供了一种系统化的替代方法。先验分布编码对系统参数的已有认识，似然则量化各参数取值下获得测量数据的概率。贝叶斯定理将两者结合成后验分布。

<a id="E024"></a>

**Source:** PDF 第 5 页 · E024

$$
\textit{Posterior}\propto\textit{Likelihood}\times\textit{Prior}.
$$

[核对原图](assets/E024.png)

<a id="S049"></a>

**Source:** PDF 第 5 页 · S049

**Original:** This Posterior is iteratively updated as new experimental data become available, refining the estimates while quantifying uncertainty. The result is an efficient and robust calibration loop capable of navigating complex parameter landscapes and noisy environments. A detailed use case example is described in [section 3.4](#H039).

**中文:** 随着获得新的实验数据，迭代更新后验分布，在细化估计的同时量化不确定性。由此得到高效、鲁棒的校准回路，可以处理复杂的参数景观和含噪环境。详细用例见[第 3.4 节](#H039)。

<a id="H019"></a>

## 3 在原子系统中的应用

**Source:** PDF 第 5 页 · H019

**Original:** 3 Applications to atomic systems

<a id="S050"></a>

**Source:** PDF 第 5 页 · S050

**Original:** This section applies the framework to neutral-atom and trapped-ion systems. We first summarize the physical effects that must be represented in atomic models, then present neutral-atom recoil-free, controlled-Z, and analog-simulation case studies, followed by trapped-ion gate and calibration examples.

**中文:** 本节将框架应用于中性原子和囚禁离子系统。我们先总结原子模型必须包含的物理效应，然后介绍中性原子无反冲门、受控 $Z$ 门与模拟式量子仿真的案例，最后给出囚禁离子门与校准示例。

<a id="H020"></a>

### 3.1 原子系统的建模要求

**Source:** PDF 第 5 页 · H020

**Original:** 3.1 Atomic-system modelling requirements

<a id="S051"></a>

**Source:** PDF 第 5 页 · S051

**Original:** Atomic quantum processors comprise individually trapped particles whose two-level electronic states encode qubits. Time-dependent electromagnetic fields, typically laser fields, coherently drive transitions and mediate gate interactions.

**中文:** 原子量子处理器由单独囚禁的粒子组成，每个粒子的两个电子能级编码一个量子比特。时变电磁场（通常为激光场）相干地驱动跃迁，并介导门相互作用。

<a id="S052"></a>

**Source:** PDF 第 5 页 · S052

**Original:** Each control signal is tuned to address a specific atomic transition coherently. For example, targeting the transition between the ground state $\ket{g}$ and an excited state $\ket{e}$, these levels act as the $\ket{0}$ and $\ket{1}$ states of a qubit, forming a quantum spin-$\frac{1}{2}$ system.

**中文:** 每个控制信号经调谐以相干寻址特定原子跃迁。例如，寻址基态 $\ket{g}$ 与激发态 $\ket{e}$ 间的跃迁时，这两个能级充当量子比特的 $\ket{0}$ 和 $\ket{1}$ 态，构成量子自旋 $1/2$ 系统。

<a id="S053"></a>

**Source:** PDF 第 5 页 · S053

**Original:** A laser pulse applied to atom $i$, with Rabi frequency $\Omega(t)$, detuning $\delta(t)$, and phase $\phi$, gives the internal Hamiltonian

**中文:** 施加于原子 $i$ 的激光脉冲具有拉比频率 $\Omega(t)$、失谐 $\delta(t)$ 和相位 $\phi$，由此得到内部哈密顿量

<a id="E025"></a>

**Source:** PDF 第 5 页 · E025 · (10)

$$
\frac{H}{\hbar}=\frac{1}{2}\bar{\Omega}(t)\cdot\bar{\sigma},
$$

[核对原图](assets/E025.png)

<a id="S054"></a>

**Source:** PDF 第 5 页 · S054

**Original:** with $\hbar$ being the reduced Planck constant, $\hat{\Omega}(t)=(\Omega(t)\cos(\phi),-\Omega(t)\sin(\phi),-\delta(t))^{T}$, and $\hat{\sigma}=(\sigma^{x},\sigma^{y},\sigma^{z})^{T}$. In the Bloch sphere picture, this corresponds to a rotation around the vector $\bar{\Omega}(t)$ with instantaneous angular velocity $\Omega_{\text{eff}}=\sqrt{\Omega(t)^{2}+\delta(t)^{2}}$ as shown in [Figure 3](#F003).

**中文:** 其中 $\hbar$ 为约化普朗克常数，$\hat\Omega(t)=(\Omega(t)\cos\phi,-\Omega(t)\sin\phi,-\delta(t))^{T}$，$\hat\sigma=(\sigma^x,\sigma^y,\sigma^z)^{T}$。在布洛赫球图像中，这对应绕矢量 $\bar\Omega(t)$ 旋转，瞬时角速度为 $\Omega_{\text{eff}}=\sqrt{\Omega(t)^2+\delta(t)^2}$，如[图 3](#F003) 所示。

<a id="F003"></a>

##### 图 3

**Source:** PDF 第 6 页 · F003

**Placed near:** [PDF 第 5 页 · S054](#S054)

![Figure 3](assets/F003-1.png)

<a id="C003"></a>

**Original caption:** Figure 3: Bloch-sphere representation of a laser-driven two-level atom. The effective rotation vector is $\bar{\Omega}(t)=[\Omega(t)\cos\phi,-\Omega(t)\sin\phi,-\delta(t)]^{T}$, where $\Omega(t)$ is the Rabi frequency, $\delta(t)$ the detuning, and $\phi$ the drive phase.

**中文图注:** 图 3　激光驱动两能级原子的布洛赫球表示。有效旋转矢量为 $\bar\Omega(t)=[\Omega(t)\cos\phi,-\Omega(t)\sin\phi,-\delta(t)]^{T}$，其中 $\Omega(t)$ 为拉比频率，$\delta(t)$ 为失谐，$\phi$ 为驱动相位。

<a id="H021"></a>

##### 运动模的影响

**Source:** PDF 第 5 页 · H021

**Original:** Effect of motional modes

<a id="S055"></a>

**Source:** PDF 第 5 页 · S055

**Original:** In a realistic setup, each atom is not perfectly localized but undergoes quantized motion in its trapping potential. These motional modes couple to the internal dynamics through the laser field, especially in tightly focused beams or when the wavelength of the light is comparable to the spread of the atomic wavefunction. This leads to state-dependent forces and introduces motional sidebands in the spectrum.

**中文:** 在实际装置中，原子并非完全定域，而是在囚禁势内作量子化运动。这些运动模经激光场与内部动力学耦合，尤其是在光束紧聚焦或光波长与原子波函数的空间展宽相近时。这会产生依赖于状态的力，并在频谱中引入运动边带。

<a id="S056"></a>

**Source:** PDF 第 5 页 · S056

**Original:** To capture this effect, the internal Hamiltonian is extended to include motional degrees of freedom. For a single motional mode with creation and annihilation operators $a^{\dagger}$ and $a$, and trap frequency $\omega$, the Hamiltonian becomes

**中文:** 为描述这一效应，将内部哈密顿量扩展到包含运动自由度。对于产生算符和湮灭算符分别为 $a^\dagger$ 和 $a$、阱频为 $\omega$ 的单个运动模，哈密顿量变为

<a id="E026"></a>

**Source:** PDF 第 5 页 · E026 · (11)

$$
\frac{H}{\hbar}=\frac{1}{2}\bar{\Omega}(t)\cdot\bar{\sigma}\otimes\mathbb{I}+\omega\left(a^{\dagger}a+\frac{1}{2}\right)+\frac{H_{\text{int}}}{\hbar},
$$

[核对原图](assets/E026.png)

<a id="S057"></a>

**Source:** PDF 第 5 页 · S057

**Original:** where $H_{\text{int}}$ includes the coupling between spin and motion. In the Lamb-Dicke regime, where the spatial extent of the atomic wavepacket is much smaller than the laser wavelength, the leading-order coupling is:

**中文:** 其中 $H_{\text{int}}$ 包含自旋与运动的耦合。在 Lamb–Dicke 区域，原子波包的空间尺度远小于激光波长，最低阶耦合为

<a id="E027"></a>

**Source:** PDF 第 5 页 · E027

$$
\begin{aligned}\frac{H_{\text{int}}}{\hbar}\approx i\eta\Omega(t)\left(ae^{-i\omega t}-a^{\dagger}e^{i\omega t}\right) \\ \left(\cos(\phi)\sigma_{y}+\sin(\phi)\sigma_{x}\right),\end{aligned}
$$

[核对原图](assets/E027.png)

<a id="S058"></a>

**Source:** PDF 第 5 页 · S058

**Original:** with $\eta$ the Lamb-Dicke parameter. This term describes sideband transitions that can either excite or de-excite motional levels depending on the laser frequency and phase. These couplings can degrade gate fidelity if motional excitation is not properly accounted for or suppressed. However, they can also be exploited for multi-qubit gates (e.g., in entangling schemes based on shared motional modes), motional sideband cooling, or Hamiltonian engineering.

**中文:** 其中 $\eta$ 是 Lamb–Dicke 参数。该项描述边带跃迁，随激光频率和相位不同，可激发或去激发运动能级。若未妥善计入或抑制运动激发，这些耦合会降低门保真度。也可以利用它们实现多比特门（例如基于共享运动模的纠缠方案）、运动边带冷却或哈密顿量工程。

<a id="N058"></a>

> ##### 解读｜边带来自光子反冲的线性展开
>
> 在相互作用绘景中，将位移指数 $e^{i\eta(ae^{-i\omega t}+a^\dagger e^{i\omega t})}$ 展开到 $\eta$ 一阶。零阶给出不改变量子数的载波，一阶含 $a$、$a^\dagger$，分别连接相邻的运动能级。实际判据还涉及占据数，例如 $\eta\sqrt{2n+1}\ll1$。超出这一范围，高阶边带和不同 $n$ 的耦合差异需要纳入模型。

<a id="S059"></a>

**Source:** PDF 第 5 页 · S059

**Original:** Thus, driving two-level transitions in neutral atom devices is intrinsically a spin-motion coupled problem, and optimal control strategies must often take both internal and motional dynamics into account to ensure high-fidelity quantum operations.

**中文:** 因此，中性原子器件中驱动两能级跃迁本质上是自旋–运动耦合问题。为确保高保真量子操作，最优控制策略通常需要同时考虑内部和运动动力学。

<a id="H022"></a>

##### 运动效应引起的门误差

**Source:** PDF 第 6 页 · H022

**Original:** Gate errors induced by motional effects

<a id="S060"></a>

**Source:** PDF 第 6 页 · S060

**Original:** Quantum gates in cold atoms quantum processors are inevitably affected by noise. While many sources of error are well understood—such as imperfections in state preparation and measurement (SPAM), laser inhomogeneities, and dephasing noise, one particularly insidious source arises from the motion of the atoms themselves. Even when atoms are cooled close to their motional ground states, residual thermal excitations and photon recoil can lead to entanglement between internal and motional states during gate operations, ultimately reducing gate fidelity.

**中文:** 冷原子处理器中的量子门不可避免地受噪声影响。许多误差源已得到充分理解，例如态制备与测量（SPAM）缺陷、激光不均匀性和退相位噪声。一个特别隐蔽的误差源来自原子自身的运动。即使原子已冷却到接近运动基态，残余热激发与光子反冲仍可在门操作期间使内部态和运动态纠缠，最终降低门保真度。

<a id="S061"></a>

**Source:** PDF 第 6 页 · S061

**Original:** To realistically simulate these quantum gates, we must model both conventional noise sources and motion-induced errors. SPAM errors include imperfect preparation of the internal qubit state and misidentification during state detection. For example, an atom prepared in one internal state may undergo spontaneous decay, off-resonant optical pumping, or a state-changing collision before detection and consequently be assigned to the wrong qubit state. Conversely, atom loss or imperfect fluorescence collection can cause an atom prepared in the other qubit state to be misidentified. The relative importance of these mechanisms depends on the atomic species, qubit encoding, and detection protocol. Additionally, the finite waist of the addressing laser means that atoms located off-center experience reduced Rabi frequencies, introducing spatial inhomogeneities in the effective gate amplitude across the array. Dephasing noise arises from random interactions with the environment, which can be modelled as probabilistic $Z$-rotations.

**中文:** 要如实仿真这些门，必须同时建模常规噪声与运动诱导误差。SPAM 误差包括内部态制备不完美及探测时的状态误判。例如，制备于一个内部态的原子在探测前可能发生自发衰变、非共振光抽运或改变状态的碰撞，因而被判为错误状态。反过来，原子丢失或荧光收集不完全可能使制备在另一个态的原子被误判。这些机制的相对重要性取决于原子种类、比特编码与探测协议。另因寻址激光的束腰有限，偏离中心的原子感受到较低的拉比频率，造成阵列中有效门幅度的空间不均匀性。退相位噪声源于与环境的随机相互作用，可建模为概率性的 $Z$ 旋转。

<a id="H023"></a>

##### 热效应

**Source:** PDF 第 6 页 · H023

**Original:** Thermal effects

<a id="S062"></a>

**Source:** PDF 第 6 页 · S062

**Original:** Thermal motion introduces Doppler shifts in the laser frequency seen by the atoms, leading to a time-dependent detuning and potentially damping the atom population. At typical experimental temperatures of tens of $\mu\mathrm{K}$, this effect can cause systematic under-rotations or detuning drifts. Its frequency-dependent modulation can also interfere with the motional sidebands. However, it is the motion of the atoms during the laser-driven gate that introduces fundamentally different and often harder-to-suppress errors. Even after laser cooling, atoms occupy a thermal distribution of vibrational states in their trapping potentials. We describe this distribution by a thermal density matrix, characterized by an average phonon number. While high-fidelity cooling can prepare atoms with ground-state population probabilities close to 1, a more conservative estimate of 90% is appropriate in realistic gate sequences where photon recoil from repeated pulses gradually heats the atoms. This assumption ensures that optimized control pulses are robust not only at initialization, but also under heating accumulated across long gate sequences.

**中文:** 热运动使原子看到的激光频率发生多普勒频移，引入时变失谐，并可能抑制原子布居振荡。在几十 $\mu\mathrm K$ 的典型实验温度下，该效应可导致系统性旋转不足或失谐漂移。其频率相关调制也会干扰运动边带。激光驱动门期间的原子运动则引入本质上不同且通常更难抑制的误差。即使经激光冷却，原子仍按热分布占据囚禁势中的振动态。我们用平均声子数表征的热密度矩阵描述此分布。高保真冷却可以将基态布居制备到接近 1，但在实际门序列中，重复脉冲的光子反冲会逐渐加热原子，因此 90% 是更保守的估计。这一假设使优化脉冲在初始化及长门序列累计加热时均保持鲁棒。

<a id="H024"></a>

##### 不同区域

**Source:** PDF 第 6 页 · H024

**Original:** Different regimes

<a id="S063"></a>

**Source:** PDF 第 6 页 · S063

**Original:** Several regimes illustrate how motion affects gate fidelity. In the so-called frozen motion regime, the Rabi frequency, $\Omega$, is much larger than the trap frequency, $\omega$, meaning the atom undergoes Rabi oscillations much faster than its mechanical motion. In this case, motional sidebands are only weakly excited. The probability to excite a phonon during a $\pi$ pulse scales as $\left(\pi\eta\omega/\Omega\right)^{2}$, where $\eta$ is the Lamb-Dicke parameter. This regime is often accessible when using tightly focused addressing beams along the trap axis, enabling high-speed gates with minimal motion-induced error.

**中文:** 若干区域说明运动如何影响门保真度。在所谓运动冻结区域，拉比频率 $\Omega$ 远大于阱频 $\omega$，即拉比振荡远快于机械运动。此时运动边带仅受到微弱激发。$\pi$ 脉冲激发一个声子的概率按 $(\pi\eta\omega/\Omega)^2$ 缩放，其中 $\eta$ 为 Lamb–Dicke 参数。沿阱轴使用紧聚焦寻址光束时通常可达到该区域，实现运动误差很小的高速门。

<a id="S064"></a>

**Source:** PDF 第 6 页 · S064

**Original:** In contrast, the resolved-sideband regime corresponds to the opposite timescale limit, $\Omega\ll\omega$. In this regime, the spectral width of a carrier-resonant drive is much smaller than the spacing between motional sidebands. Carrier and sideband transitions can therefore be addressed selectively, and off-resonant excitation of motional sidebands is suppressed. Unlike the frozen-motion regime, this suppression arises from spectral resolution rather than from a gate duration short compared with the motional period. Conversely, tuning the drive to a sideband enables selective phonon-changing transitions.

**中文:** 分辨边带区域对应相反的时间尺度极限 $\Omega\ll\omega$。此时载波共振驱动的谱宽远小于边带间距，因而可选择性寻址载波与边带跃迁，抑制非共振边带激发。这里的抑制来自频谱分辨能力，与依靠门时间短于运动周期的运动冻结区域不同。将驱动调到边带则可选择性实现改变声子数的跃迁。

<a id="S065"></a>

**Source:** PDF 第 6 页 · S065

**Original:** From a practical standpoint, we must design quantum gates that remain robust despite thermal fluctuations and experimental imperfections. This includes accounting for atoms starting in mixed motional states, as well as trap inhomogeneities across the array of tweezers.

**中文:** 从实际应用看，量子门必须在热涨落与实验缺陷下仍保持鲁棒。这包括考虑初始为混合运动态的原子，以及光镊阵列中囚禁条件的不均匀性。

<a id="H025"></a>

##### 纠缠

**Source:** PDF 第 6 页 · H025

**Original:** Entanglement

<a id="S066"></a>

**Source:** PDF 第 6 页 · S066

**Original:** Aside from the impact on fidelity, it’s important to quantify how much entanglement is created between the motion and the electronic state during each gate. Keeping it low is essential not only for immediate gate fidelity but also for preventing motional heating. If each gate adds even a small amount of energy to the motional mode, the system will gradually heat over the course of many gates, limiting circuit depth and fidelity unless periodic recooling is possible.

**中文:** 除影响保真度之外，还应量化每个门产生的运动–电子态纠缠。将它控制在较低水平，对即时门保真度和防止运动加热都很重要。如果每个门都向运动模注入少量能量，系统就会在多次操作中逐渐升温，限制线路深度和保真度，除非可以定期重新冷却。

<a id="S067"></a>

**Source:** PDF 第 7 页 · S067

**Original:** Understanding and mitigating these motion-induced gate errors is central to scalable, high-fidelity atomic quantum computing.

**中文:** 理解与缓解这些运动诱导门误差，是实现可扩展、高保真原子量子计算的关键。

<a id="H026"></a>

### 3.2 中性原子案例

**Source:** PDF 第 7 页 · H026

**Original:** 3.2 Neutral-atom case studies

<a id="S068"></a>

**Source:** PDF 第 7 页 · S068

**Original:** Neutral-atom processors use alkali or alkaline-earth atoms trapped in optical tweezers or lattices, and support both analog and digital operation.

**中文:** 中性原子处理器使用囚禁在光镊或光晶格中的碱金属或碱土金属原子，支持模拟式与数字式操作。

<a id="S069"></a>

**Source:** PDF 第 7 页 · S069

**Original:** In the analog mode, the system evolves continuously under the influence of shaped laser fields, enabling the simulation of complex many-body quantum dynamics or the realization of adiabatic quantum optimization. The digital mode, by contrast, is based on discrete quantum gate operations, allowing the construction of universal quantum circuits from sequences of single- and multi-qubit gates.

**中文:** 模拟模式下，系统在整形激光场作用下连续演化，可模拟复杂的多体量子动力学或实现绝热量子优化。数字模式则基于离散的量子门操作，可通过单比特和多比特门序列构造通用量子线路。

<a id="S070"></a>

**Source:** PDF 第 7 页 · S070

**Original:** A key feature of neutral atom platforms is the ability to engineer interactions between spin qubits by coupling them to highly excited Rydberg states. Two main types of interaction are utilized. Pair interactions arise when both atoms are simultaneously excited to Rydberg states, resulting in a dipole–dipole coupling that enables resonant excitation exchange, which is central to certain entangling gate schemes. Van der Waals interactions, on the other hand, dominate when only one atom is excited. These interactions, which scale as $1/R^{6}$ with the interatomic distance $R$, induce energy shifts that underlie the Rydberg blockade effect used in conditional gate protocols.

**中文:** 中性原子平台的一项关键特性是，可将自旋量子比特耦合到高激发里德伯态，以设计比特间相互作用。主要采用两类相互作用。当两个原子同时被激发至里德伯态时，出现成对相互作用，产生可实现共振激发交换的偶极–偶极耦合，这是某些纠缠门方案的核心。另一方面，原文指出仅有一个原子被激发时范德瓦耳斯相互作用占主导。这种相互作用随原子间距 $R$ 按 $1/R^6$ 缩放，诱发能级移动，构成条件门协议所用里德伯阻塞效应的基础。

<a id="S071"></a>

**Source:** PDF 第 7 页 · S071

**Original:** Single-qubit gates are realized using coherent laser pulses that drive transitions between the qubit states, which are often hyperfine ground states. These gates benefit from long coherence times and high-fidelity control enabled by precise optical addressing.

**中文:** 单比特门通过相干激光脉冲驱动量子比特态之间的跃迁来实现，这些态通常是超精细基态。此类门得益于长相干时间和精确光寻址带来的高保真控制。

<a id="S072"></a>

**Source:** PDF 第 7 页 · S072

**Original:** Two-qubit gates exploit the Rydberg blockade mechanism: when one atom is excited to a Rydberg state, the resulting interaction shifts the energy levels of nearby atoms, effectively preventing their simultaneous excitation. This blockade enables the implementation of conditional operations such as controlled-Z and controlled-NOT gates by selectively coupling the computational states to the Rydberg level. These gates are fast, inherently entangling, and critical for achieving scalable quantum logic.

**中文:** 双比特门利用里德伯阻塞机制。一个原子被激发至里德伯态时，相互作用使附近原子能级移动，有效阻止其同时激发。选择性地将计算态耦合至里德伯能级，可利用阻塞实现受控 $Z$ 和受控非门等条件操作。这些门速度快、具有内在纠缠能力，对可扩展量子逻辑至关重要。

<a id="S073"></a>

**Source:** PDF 第 7 页 · S073

**Original:** In summary, neutral atom quantum processors combine tunable interactions, precise optical control, and the ability to operate in both analog and digital regimes, making them a versatile and competitive platform for quantum computing.

**中文:** 综上，中性原子处理器将可调相互作用、精确光学控制及模拟与数字两种运行方式结合起来，是灵活且具竞争力的量子计算平台。

<a id="S074"></a>

**Source:** PDF 第 7 页 · S074

**Original:** In the following section, we present applications for a single-qubit gate that is recoil-free and robust against entanglement and heating, as well as a two-qubit gate. Additionally, we include a quantum analog application using real hardware.

**中文:** 下文给出无反冲、对纠缠和加热具鲁棒性的单比特门及一种双比特门的应用，并包括一个使用真实硬件的模拟式量子应用。

<a id="H027"></a>

#### 3.2.1 无反冲门

**Source:** PDF 第 7 页 · H027

**Original:** 3.2.1 Recoil-free gates

<a id="S075"></a>

**Source:** PDF 第 7 页 · S075

**Original:** We examine a system consisting of a qubit coupled to a harmonic oscillator, representing the motional state. Our focus is on the physics of $^{88}\mathrm{Sr}$. The atom is trapped along the direction of the driving laser, with a trapping frequency denoted by $\omega$.

**中文:** 我们考察一个量子比特和一个与之耦合、表示运动态的谐振子组成的系统，重点讨论锶-88。原子沿驱动激光方向被囚禁，阱频记为 $\omega$。

<a id="S076"></a>

**Source:** PDF 第 7 页 · S076

**Original:** We assume perfect ground-state preparation for the qubit, while the motional state is initially in a thermal distribution characterized by a ground-state occupation probability $p_{0}$. Laser-intensity inhomogeneities introduce a relative intensity fluctuation $\Delta I/I$, which affects both the detuning and the driving terms in the system Hamiltonian \[[28](#R028), [29](#R029)\]. The resulting Hamiltonian describing the dynamics of a trapped atom driven by the clock laser beam is

**中文:** 假定量子比特被完美制备在基态，初始运动态服从以基态占据概率 $p_0$ 表征的热分布。激光强度不均匀引入相对强度涨落 $\Delta I/I$，影响系统哈密顿量的失谐项及驱动项 \[[28](#R028), [29](#R029)\]。描述受钟跃迁激光驱动的囚禁原子动力学的哈密顿量为

<a id="E028"></a>

**Source:** PDF 第 7 页 · E028

$$
\begin{aligned}\frac{H(t)}{\hbar} & =\omega(1+\delta\omega)\,a^{\dagger}a-\delta(t)\,\sigma_{z} \\ \quad+\frac{\Omega(t)}{2}\left(\sigma_{+}e^{i\eta(a^{\dagger}+a)+i\phi(t)}+\text{h.c.}\right)\end{aligned}
$$

[核对原图](assets/E028.png)

<a id="S077"></a>

**Source:** PDF 第 7 页 · S077

**Original:** Here $\omega$ is the motional trap frequency, $\delta\omega$ its relative fluctuation, and $\delta(t)\sigma_{z}$ is the detuning contribution to the qubit Hamiltonian. The final term drives the transition; $\eta$ is the Lamb-Dicke parameter quantifying photon-recoil coupling between internal and motional states.

**中文:** 其中 $\omega$ 是运动阱频，$\delta\omega$ 为其相对涨落，$\delta(t)\sigma_z$ 为量子比特哈密顿量中的失谐贡献。末项驱动跃迁，$\eta$ 是量化光子反冲所致内部态–运动态耦合的 Lamb–Dicke 参数。

<a id="S078"></a>

**Source:** PDF 第 7 页 · S078

**Original:** The Rabi frequency, $\Omega(t)$, which drives the transition, is proportional to the square root of the laser intensity, $I(t)$, and the magnetic field at the atom’s location, $B(t)$, given by $\Omega(t)=\kappa\sqrt{I(t)}B(t)$.

**中文:** 驱动跃迁的拉比频率 $\Omega(t)$ 正比于激光强度 $I(t)$ 的平方根及原子处的磁场 $B(t)$，即 $\Omega(t)=\kappa\sqrt{I(t)}B(t)$。

<a id="S079"></a>

**Source:** PDF 第 7 页 · S079

**Original:** The Rabi frequency is expressed as

**中文:** 拉比频率表示为

<a id="E029"></a>

**Source:** PDF 第 7 页 · E029 · (12)

$$
\Omega(t)=\Omega_{\text{max}}f(t)\left(1+\frac{1}{2}\frac{\Delta I}{I}\right),
$$

[核对原图](assets/E029.png)

<a id="S080"></a>

**Source:** PDF 第 7 页 · S080

**Original:** where $\Omega_{\text{max}}$ is the maximum Rabi frequency, $f(t)$ is a dimensionless pulse shape bounded between 0 and 1, and $\Delta I/I$ is the relative intensity fluctuation.

**中文:** 其中 $\Omega_{\text{max}}$ 是最大拉比频率，$f(t)$ 为介于 0 和 1 之间的无量纲脉冲形状，$\Delta I/I$ 是相对强度涨落。

<a id="S081"></a>

**Source:** PDF 第 7 页 · S081

**Original:** The detuning, $\delta(t)$, includes the AC Stark shift arising from intensity fluctuations and is modeled as

**中文:** 失谐 $\delta(t)$ 包含强度涨落导致的交流斯塔克频移，其模型为

<a id="E030"></a>

**Source:** PDF 第 7 页 · E030 · (13)

$$
\delta(t)=\frac{\alpha}{2c\varepsilon_{0}K^{2}}\frac{\Omega^{2}(t)}{B^{2}}\,\frac{\Delta I}{I}.
$$

[核对原图](assets/E030.png)

<a id="S082"></a>

**Source:** PDF 第 7 页 · S082

**Original:** Here, $\alpha$ is the differential polarizability between the ${}^{1}S_{0}$ ground state and ${}^{3}P_{0}$ clock state at the clock transition wavelength, $B$ is the magnetic-field amplitude, $K$ is the proportionality constant relating the Rabi frequency to the applied field, $c$ is the speed of light, and $\varepsilon_{0}$ is the vacuum permittivity.

**中文:** 这里 $\alpha$ 为钟跃迁波长处 $ {}^{1}S_0$ 基态与 $ {}^{3}P_0$ 钟态之间的差分极化率，$B$ 是磁场幅度，$K$ 是联系拉比频率和外加场的比例常数，$c$ 是光速，$\varepsilon_0$ 是真空介电常数。

<a id="S083"></a>

**Source:** PDF 第 7 页 · S083

**Original:** The phase $\phi(t)$ appears explicitly in the drive factor $e^{i\phi(t)}$ in the Hamiltonian and is the optimized control field in this protocol.

**中文:** 相位 $\phi(t)$ 显式出现在哈密顿量的驱动因子 $e^{i\phi(t)}$ 中，是本协议优化的控制场。

<a id="H028"></a>

##### 量子过程保真度

**Source:** PDF 第 7 页 · H028

**Original:** Quantum process fidelity

<a id="S084"></a>

**Source:** PDF 第 7–8 页 · S084

**Original:** For a composite qubit–motion system, the full evolution operator does not in general define a unitary operation on the qubit alone: residual qubit–motion entanglement makes the reduced qubit dynamics non-unitary. We therefore use quantum process tomography (QPT) to quantify the qubit operation and residual entanglement with motion.

**中文:** 对量子比特–运动复合系统，完整演化算符一般不会在单独的比特上定义幺正操作。残余比特–运动纠缠使约化比特动力学成为非幺正动力学。因此用量子过程层析（QPT）量化比特操作及其与运动的残余纠缠。

<a id="S085"></a>

**Source:** PDF 第 8 页 · S085

**Original:** To evaluate the single-qubit gate performance, we define the QPT-based fidelity-error cost function (Appendix [D](#H062)):

**中文:** 为评估单比特门性能，定义基于 QPT 的保真度误差代价函数（[附录 D](#H062)）。

<a id="E031"></a>

**Source:** PDF 第 8 页 · E031 · (14)

$$
1-\langle\mathcal{F}\rangle\approx\underbrace{\frac{2}{3}(1-\chi_{0})}_{J_{\text{entanglement}}}+\underbrace{\frac{2}{3}\left(1-\left|\operatorname{Tr}\left(U_{\text{target}}^{\dagger}\hat{E}_{0}\right)/n\right|^{2}\right)}_{J_{\text{unitarity}}}
$$

[核对原图](assets/E031.png)

<a id="S086"></a>

**Source:** PDF 第 8 页 · S086

**Original:** Here $\langle\mathcal{F}\rangle$ is the average gate fidelity, $\chi_{0}$ is the dominant process-matrix eigenvalue, $\hat{E}_{0}$ is its associated effective qubit operator, $n=2$ is the qubit Hilbert-space dimension, and $U_{\text{target}}$ is the target unitary. The first term, $J_{\text{entanglement}}$, captures non-unitarity induced by residual qubit–motion entanglement; the second, $J_{\text{unitarity}}$, measures deviation of the projected qubit operation from $U_{\text{target}}$.

**中文:** 其中 $\langle\mathcal F\rangle$ 是平均门保真度，$\chi_0$ 是过程矩阵的主本征值，$\hat E_0$ 是对应的有效量子比特算符，$n=2$ 是比特希尔伯特空间的维数，$U_{\text{target}}$ 是目标幺正算符。第一项 $J_{\text{entanglement}}$ 描述残余比特–运动纠缠造成的非幺正性，第二项 $J_{\text{unitarity}}$ 衡量投影后的比特操作与 $U_{\text{target}}$ 的偏离。

<a id="N086"></a>

> ##### 解读｜式 (14) 省略的交叉项
>
> 令 $g=|\operatorname{Tr}(U_{\text{target}}^\dagger E_0)/n|^2$。附录 D 保留主分量时，不保真度为 $\tfrac23(1-\chi_0g)$。用 $1-\chi_0g=(1-\chi_0)+(1-g)-(1-\chi_0)(1-g)$ 展开，式 (14) 略去二阶乘积。它在主本征值接近 1、主算符接近目标门时最有解释力。$\chi$ 谱反映约化信道的非幺正性；若还存在经典噪声或泄漏，不能仅凭谱唯一归因于自旋–运动纠缠。

<a id="H029"></a>

##### 无反冲协议

**Source:** PDF 第 8 页 · H029

**Original:** Recoil-free protocol

<a id="S087"></a>

**Source:** PDF 第 8 页 · S087

**Original:** To realize an arbitrary single-qubit rotation, $R_{x}(\theta)$, we decompose it into a sequence of $X$ and $Z$ rotations:

**中文:** 为实现任意单比特旋转 $R_x(\theta)$，将它分解为一串 $X$ 和 $Z$ 旋转。

<a id="E032"></a>

**Source:** PDF 第 8 页 · E032

$$
R_{x}(\theta)=R_{z}(\theta_{1})R_{x}(\pi/2)R_{z}(\theta_{2})R_{x}(-\pi/2)R_{z}(\theta_{3})
$$

[核对原图](assets/E032.png)

<a id="S088"></a>

**Source:** PDF 第 8 页 · S088

**Original:** The recoil-free protocol implements this decomposition with two optimized global $X$-rotation pulses and three local $Z$-rotations, as shown in [Figure 4](#F004). The global pulses were optimized to suppress motional entanglement and recoil-induced heating while implementing the required equatorial rotations. Robust QOC was used to make the pulses resilient to detuning inhomogeneities.

**中文:** 如[图 4](#F004) 所示，无反冲协议以两个优化的全局 $X$ 旋转脉冲和三个局域 $Z$ 旋转实现该分解。优化全局脉冲，使其在实现所需赤道面旋转的同时抑制运动纠缠与反冲加热。鲁棒 QOC 使脉冲能够容忍失谐不均匀性。

<a id="F004"></a>

##### 图 4

**Source:** PDF 第 8 页 · F004

**Placed near:** [PDF 第 8 页 · S088](#S088)

![Figure 4](assets/F004-1.png)

<a id="C004"></a>

**Original caption:** Figure 4: The recoil-free protocol consists of two global optimized pulses (each of duration 20 $\mu$s) and local $Z$-rotations (each of approximately 1 $\mu$s).

**中文图注:** 图 4　无反冲协议包含两个全局优化脉冲（每个时长 $20\,\mu\mathrm s$）及局域 $Z$ 旋转（每个约 $1\,\mu\mathrm s$）。

<a id="N088"></a>

> ##### 解读｜读图 4 的量子线路
>
> 按时间顺序执行的门在算符乘积中由右向左作用。两次固定的全局 $\pm\pi/2$ 转动将中间的局域 $Z$ 旋转共轭为横向旋转，再由两端局域相位设定有效转轴。具体角度的符号依赖 $R_\alpha(\theta)=e^{-i\theta\sigma_\alpha/2}$ 的约定。脉冲优化压低门末端的运动残留，局域 $Z$ 操作的准确性也影响整串门的表现。

<a id="S089"></a>

**Source:** PDF 第 8 页 · S089

**Original:** The local $Z$-rotations are then used to reach arbitrary points on the Bloch sphere. These are implemented using fast, high-fidelity techniques, possibly leveraging local light shifts or microwave fields.

**中文:** 再通过局域 $Z$ 旋转抵达布洛赫球上的任意点。这些旋转通过快速、高保真方法实现，可能利用局域光移或微波场。

<a id="S090"></a>

**Source:** PDF 第 8 页 · S090

**Original:** The recoil-free protocol executes thousands of high-fidelity single-qubit gates, with overall fidelities exceeding 99% \[[29](#R029)\].

**中文:** 无反冲协议可执行数千次高保真单比特门，总体保真度超过 99% \[[29](#R029)\]。

<a id="H030"></a>

#### 3.2.2 受控 Z 门

**Source:** PDF 第 8 页 · H030

**Original:** 3.2.2 Controlled-Z gate

<a id="S091"></a>

**Source:** PDF 第 8 页 · S091

**Original:** We consider two qubits trapped at a triple-magic wavelength, for which the relevant clock and Rydberg states experience matched trapping conditions, with trap frequency $\omega$ along the driving-laser direction. The interaction potential between the Rydberg states is governed by the Van der Waals interaction, characterized by a strength $V_{r}$ at an interatomic distance $d_{\text{atom}}$. Each qubit is coupled to its respective motional degrees of freedom ([Figure 5](#F005)).

**中文:** 考虑两个在三重魔术波长下囚禁的量子比特，使有关钟态和里德伯态处于匹配的囚禁条件，沿驱动激光方向阱频为 $\omega$。里德伯态之间的相互作用势由范德瓦耳斯相互作用决定，在原子间距 $d_{\text{atom}}$ 下的强度为 $V_r$。每个比特与各自的运动自由度耦合（[图 5](#F005)）。

<a id="F005"></a>

##### 图 5

**Source:** PDF 第 9 页 · F005

**Placed near:** [PDF 第 8 页 · S091](#S091)

![Figure 5](assets/F005-1.png)

<a id="C005"></a>

**Original caption:** Figure 5: Level diagram for the two-qubit Rydberg gate. The qubit states are coupled to the Rydberg level via laser pulses with time-dependent Rabi frequency and phase.

**中文图注:** 图 5　双比特里德伯门的能级图。时变拉比频率与相位的激光脉冲将量子比特态耦合至里德伯能级。

<a id="S092"></a>

**Source:** PDF 第 8 页 · S092

**Original:** The system is initially prepared as a tensor product of the qubit ground states, while the motional state follows a thermal distribution according to the Boltzmann distribution, with a ground-state occupation probability $p_{0}$.

**中文:** 系统初始制备为量子比特基态的张量积，运动态则服从玻尔兹曼热分布，基态占据概率为 $p_0$。

<a id="S093"></a>

**Source:** PDF 第 8 页 · S093

**Original:** The Hamiltonian for the two-qubit gate is

**中文:** 双比特门的哈密顿量为

<a id="E033"></a>

**Source:** PDF 第 8 页 · E033

$$
\begin{aligned} H_{r}= & \sum_{i=1}^{2}\Bigg[\Delta\ket{r_i}\bra{r_i} \\ +\frac{\Omega_{\max}}{2}f(t)\Big(\ket{1_i}\bra{r_i}\,e^{i\phi(t)+i\sum_{\alpha}\eta_{\alpha}(a_{i,\alpha}^{\dagger}+a_{i,\alpha})} \\ +\text{h.c.}\Big)\Bigg]+V\ket{r_1 r_2}\bra{r_2 r_1}\end{aligned}
$$

[核对原图](assets/E033.png)

<a id="S094"></a>

**Source:** PDF 第 8 页 · S094

**Original:** where $\ket{r_i}$ is the Rydberg state of atom $i$, $a_{i,\alpha}$ is the motional annihilation operator along $\alpha\in\{x,y,z\}$, $\eta_{\alpha}$ is its Lamb-Dicke parameter, and $V$ is the Rydberg–Rydberg interaction strength.

**中文:** 其中 $\ket{r_i}$ 是原子 $i$ 的里德伯态，$a_{i,\alpha}$ 为沿 $\alpha\in\{x,y,z\}$ 的运动湮灭算符，$\eta_\alpha$ 为相应的 Lamb–Dicke 参数，$V$ 是里德伯态之间的相互作用强度。

<a id="S095"></a>

**Source:** PDF 第 8 页 · S095

**Original:** Two atoms prepared in Rydberg states will experience a repulsive force due to the Van der Waals potential. The Hamiltonian under linear approximation around the equilibrium position is

**中文:** 两个制备于里德伯态的原子会因范德瓦耳斯势而受斥力。哈密顿量在平衡位置附近作线性近似后为

<a id="N095"></a>

> ##### 解读｜线性化的里德伯力
>
> 若 $V(R)=C_6/R^6$，在 $R=d_{\rm atom}$ 处有 $V'(R)=-6V/d_{\rm atom}$。位移沿原子间连线的一阶分量乘这个导数，量子化后各模位移由零点长度乘 $a+a^\dagger$ 表示。适用条件是相对位移远小于平衡间距，并需按实际几何投影。阻塞来自双激发能级的位移，模型中的双里德伯态项是核对 S070 表述的更直接依据。

<a id="E034"></a>

**Source:** PDF 第 8 页 · E034

$$
\begin{aligned} H_{rf} & =-\frac{6V}{d_{\text{atom }}}\ket{r_1 r_2}\bra{r_2 r_1} \\ \sum_{\alpha}\sqrt{\frac{\hbar}{2M\omega_{\alpha}}}\left(a_{2,\alpha}^{\dagger}+a_{2,\alpha}-a_{1,\alpha}^{\dagger}-a_{1,\alpha}\right)\end{aligned}
$$

[核对原图](assets/E034.png)

<a id="S096"></a>

**Source:** PDF 第 8 页 · S096

**Original:** To take into account the decay from the Rydberg states, we introduce a non-Hermitian term contribution to the Hamiltonian with

**中文:** 为计入里德伯态衰变，给哈密顿量加入如下非厄米项。

<a id="E035"></a>

**Source:** PDF 第 8 页 · E035 · (15)

$$
H_{\text{decay}}=-\frac{i}{2}\Gamma_{r}\sum_{i=1,2}\ket{r_i}\bra{r_i}
$$

[核对原图](assets/E035.png)

<a id="S097"></a>

**Source:** PDF 第 8 页 · S097

**Original:** where $M$ is the atomic mass and $\Gamma_{r}=1/(100\penalty\ \mu\mathrm{s})$ is the Rydberg-state decay rate.

**中文:** 其中 $M$ 为原子质量，$\Gamma_r=1/(100\,\mu\mathrm s)$ 为里德伯态衰变率。

<a id="H031"></a>

##### 几何量子门

**Source:** PDF 第 8 页 · H031

**Original:** Geometric quantum gate

<a id="S098"></a>

**Source:** PDF 第 8 页 · S098

**Original:** We implement a geometric CZ gate by shaping the phase control, $\phi(t)$, through optimal control techniques. The optimization targets the total infidelity, incorporating the dominant noise sources of the system (see Appendix [E](#H070)). A smooth envelope is used for the Rabi frequency, inspired by recent advances in high-fidelity gate design \[[30](#R030)–[32](#R032)\].

**中文:** 采用最优控制整形相位 $\phi(t)$，实现几何 CZ 门。优化以总不保真度为目标，纳入系统的主要噪声源（见[附录 E](#H070)）。拉比频率采用平滑包络，受近期高保真门设计进展 \[[30](#R030)–[32](#R032)\] 启发。

<a id="S099"></a>

**Source:** PDF 第 9 页 · S099

**Original:** [Figure 6](#F006) shows the simulated infidelity as a function of scaled gate duration for the modeled motional occupations and trap frequencies. The curves approach a performance plateau beyond $\Omega_{\max}T\approx 1.61$, identifying the operating range used for the optimized phase and amplitude controls in [Figure 7](#F007). Quantitative comparison to experimental results remains pending replacement of the source figure.

**中文:** [图 6](#F006) 给出所建模运动占据数与阱频下仿真不保真度随归一化门时长的变化。曲线在 $\Omega_{\max}T\approx 1.61$ 之后趋于性能平台，据此确定[图 7](#F007) 所示优化相位和幅度控制的工作区间。与实验结果的定量比较仍有待替换源图。

<a id="F006"></a>

##### 图 6

**Source:** PDF 第 9 页 · F006

**Placed near:** [PDF 第 9 页 · S099](#S099)

![Figure 6](assets/F006-1.png)

<a id="C006"></a>

**Original caption:** Figure 6: QPT infidelity versus gate duration for the CZ-gate sweep. Each curve represents one combination of initial motional ground-state occupation $p_{0}$ and trap frequency $\omega_{\mathrm{trap}}$; color denotes $p_{0}\in[0.99,\,0.95,\,0.90]$ respectively black, green, and orange, while line style and marker distinguish trap frequencies $[75,\,125]\text{ KHz}$ respectively solid and dashed. The red and green horizontal lines mark infidelity thresholds of 1% and 0.1%, respectively.

**中文图注:** 图 6　CZ 门参数扫描中的 QPT 不保真度与门时长的关系。每条曲线表示一种初始运动基态占据概率 $p_0$ 与阱频 $\omega_{\mathrm{trap}}$ 的组合。黑、绿、橙色分别表示 $p_0\in[0.99,0.95,0.90]$。线型和标记区分阱频 $[75,125]\,\text{kHz}$，分别对应实线与虚线。红色和绿色水平线分别标记 1% 和 0.1% 不保真度阈值。

<a id="F007"></a>

##### 图 7

**Source:** PDF 第 9 页 · F007

**Placed near:** [PDF 第 9 页 · S099](#S099)

![Figure 7](assets/F007-1.png)

<a id="C007"></a>

**Original caption:** Figure 7: Optimized control signals for CZ gates with durations above the sampled quantum speed limit. The upper panel shows the phase control $\phi(t)$ in radians; the lower panel shows the Rabi-frequency envelope $\Omega(t)/2\pi$ in MHz. Each colored curve corresponds to the gate duration indicated in the legend.

**中文图注:** 图 7　时长超过所采样量子速度极限的 CZ 门优化控制信号。上图给出相位控制 $\phi(t)$，单位为弧度；下图给出拉比频率包络 $\Omega(t)/2\pi$，单位为 MHz。各色曲线对应图例所示门时长。

<a id="N099"></a>

> ##### 解读｜CZ 曲线能支持的结论
>
> 横轴是特定参数扫描下的门时长，曲线比较不同阱频和初始运动布居。几何 CZ 要求回到计算子空间，且去掉单比特相位后的条件相位为 $\pi$。图 6 的平台用于选择图 7 的工作区间，依赖本文的模型、初态和控制约束；原文将与实验的定量对照列为待完成事项。

<a id="H032"></a>

#### 3.2.3 使用 Aquila 进行量子仿真

**Source:** PDF 第 9 页 · H032

**Original:** 3.2.3 Quantum simulation with Aquila

<a id="S100"></a>

**Source:** PDF 第 9 页 · S100

**Original:** We used Aquila, QuEra’s programmable neutral-atom quantum processor, for analog quantum simulation. AWS Braket provided the interface to its analog classical simulator and to the Aquila QPU.

**中文:** 我们使用 QuEra 的可编程中性原子量子处理器 Aquila 进行模拟式量子仿真。AWS Braket 提供其经典模拟器及 Aquila QPU 的接口。

<a id="S101"></a>

**Source:** PDF 第 9 页 · S101

**Original:** We aim to generate an antiferromagnetic state within a square lattice of Rydberg atom arrays. The Hamiltonian we aim to simulate is expressed as follows:

**中文:** 目标是在方形里德伯原子阵列中制备反铁磁态。我们要仿真的哈密顿量如下。

<a id="E036"></a>

**Source:** PDF 第 9 页 · E036

$$
H=\frac{\Omega(t)}{2}\sum_{i}\sigma_{x}^{(i)}-\Delta(t)\sum_{i}n_{i}+\sum_{i<j}\frac{V}{\left|r_{i}-r_{j}\right|^{6}}n_{i}n_{j}
$$

[核对原图](assets/E036.png)

<a id="S102"></a>

**Source:** PDF 第 9 页 · S102

**Original:** In this Hamiltonian, the spin operators act on the $i^{\text{th}}$ spin, and the terms represent the Rabi amplitude, the detuning controls, and the Van der Waals interaction, respectively.

**中文:** 该哈密顿量中，自旋算符作用于第 $i$ 个自旋，各项依次表示拉比幅度、失谐控制和范德瓦耳斯相互作用。

<a id="S103"></a>

**Source:** PDF 第 9 页 · S103

**Original:** The target is an antiferromagnetic state with alternating ground and Rydberg occupations, illustrated schematically in [Figure 9a](#F009).

**中文:** 目标是基态与里德伯态交替占据的反铁磁态，示意见[图 9(a)](#F009)。

<a id="F009"></a>

##### 图 9

**Source:** PDF 第 10 页 · F009

**Placed near:** [PDF 第 9 页 · S103](#S103)

![Figure 9 (a)](assets/F009-1.png)

![Figure 9 (b)](assets/F009-2.png)

<a id="C009"></a>

**Original caption:** (a) Schematic antiferromagnetic target state, with alternating ground and Rydberg occupations.  
(b) Adiabatic control sweep of Rabi amplitude and detuning used for baseline state preparation.

**中文图注:** (a) 反铁磁目标态示意，基态与里德伯态交替占据。  
(b) 基线态制备所用拉比幅度和失谐的绝热控制扫描。

<a id="S104"></a>

**Source:** PDF 第 9 页 · S104

**Original:** Baseline preparation used an adiabatic sweep of the detuning and Rabi amplitude, shown in [Figure 9b](#F009). In [Figure 8](#F008), the Braket baseline histograms were produced by the AWS Braket simulator, while the Aquila vanilla baseline was measured on the QPU. The figure shows that the state produced by this protocol is not fully antiferromagnetic, as significant probabilities associated with other spin states remain.

**中文:** 基线制备采用[图 9(b)](#F009) 所示的失谐和拉比幅度绝热扫描。[图 8](#F008) 中，Braket 基线直方图由 AWS Braket 模拟器生成，Aquila 原始基线由 QPU 实测。该图表明，此协议所得态并非完全反铁磁，因为其他自旋态仍有显著概率。

<a id="F008"></a>

##### 图 8

**Source:** PDF 第 10 页 · F008

**Placed near:** [PDF 第 9 页 · S104](#S104)

![Figure 8](assets/F008-1.png)

<a id="C008"></a>

**Original caption:** Figure 8: Output probabilities for the seven four-atom bitstrings shown on the horizontal axis; $g$ and $r$ denote ground and Rydberg states. Within each bitstring group, bars from left to right represent: Braket vanilla simulation, unmitigated Aquila vanilla, readout-mitigated Aquila vanilla, Braket simulation with Qruise controls, unmitigated Aquila with Qruise controls, and readout-mitigated Aquila with Qruise controls. The vertical axis shows the probability assigned to each bitstring.

**中文图注:** 图 8　横轴所示七个四原子比特串的输出概率，$g$ 与 $r$ 分别表示基态和里德伯态。每组柱形从左到右分别为 Braket 原始仿真、未经缓解的 Aquila 原始结果、经读出缓解的 Aquila 原始结果、使用 Qruise 控制的 Braket 仿真、使用 Qruise 控制但未经缓解的 Aquila 结果，以及使用 Qruise 控制且经读出缓解的 Aquila 结果。纵轴为每个比特串的概率。

<a id="H033"></a>

##### 优化与误差缓解

**Source:** PDF 第 9 页 · H033

**Original:** Optimization and error mitigation

<a id="S105"></a>

**Source:** PDF 第 9 页 · S105

**Original:** To optimize the generation of the antiferromagnetic state, we employed optimal control techniques using the `qruise-toolset` software to fine-tune the Rabi amplitude and detuning. The optimized controls were tested using AWS Braket’s analog classical simulator and subsequently implemented on the Aquila QPU. During optimization, the controls were constrained by the QPU bandwidth and time resolution. Post-processing used readout-error information to mitigate the measured histograms, showing a fully antiferromagnetic state as shown in [Figure 8](#F008) for Braket Qruise simulation and the Aquila Qruise mitigated bars.

**中文:** 为优化反铁磁态的生成，我们用 qruise-toolset 的最优控制技术微调拉比幅度与失谐。优化后的控制在 AWS Braket 经典模拟器上测试，随后在 Aquila QPU 上实现。优化时按 QPU 的带宽和时间分辨率约束控制。后处理用读出误差信息缓解实测直方图误差，呈现完全反铁磁态，见[图 8](#F008) 中 Braket Qruise 仿真和 Aquila Qruise 缓解后的柱形。

<a id="N105"></a>

> ##### 解读｜Aquila 的布居与相干性
>
> 图 8 比较不同脉冲、仿真及是否做读出误差缓解。反铁磁比特串的高布居支持交替占据的目标图样。仅有计算基的概率无法区分两个交替构型的相干叠加与相同布居的经典混合，也无法重构相对相位。

<a id="H034"></a>

### 3.3 囚禁离子

**Source:** PDF 第 10 页 · H034

**Original:** 3.3 Trapped ions

<a id="S106"></a>

**Source:** PDF 第 10 页 · S106

**Original:** Trapped-ion quantum computing stands as one of the most promising platforms for quantum computation, renowned for its long coherence times, high gate fidelities, and precise qubit control. In these systems, qubits are encoded in the computational subspace of the electronic ground state and a metastable excited state of ions, typically alkaline-earth or alkali-like atoms. These ions are confined in a radio frequency (RF) surface trap, forming a Coulomb crystal whose collective dynamics is governed by harmonic oscillator modes. The center-of-mass mode, characterized by the lowest frequency, plays a central role in quantum gate operations due to its strong and uniform coupling across the ion chain.

**中文:** 囚禁离子是最有希望的量子计算平台之一，以长相干时间、高门保真度和精确比特控制著称。此类系统用离子的电子基态与亚稳激发态构成计算子空间来编码比特，离子通常来自碱土金属或类碱金属原子。离子被囚禁于射频（RF）表面阱，形成库仑晶体，集体动力学由谐振子模决定。频率最低的质心模与整条离子链均匀而强地耦合，在量子门操作中发挥核心作用。

<a id="S107"></a>

**Source:** PDF 第 10 页 · S107

**Original:** Among the earliest quantum-computing proposals was the Cirac–Zoller scheme based on individually trapped ions \[[33](#R033)\]. In RF traps, collective motional modes provide a quantum bus that mediates entanglement between ion qubits \[[34](#R034)\].

**中文:** 最早的量子计算方案包括基于单独囚禁离子的 Cirac–Zoller 方案 \[[33](#R033)\]。在射频阱中，集体运动模充当离子量子比特间的纠缠总线 \[[34](#R034)\]。

<a id="S108"></a>

**Source:** PDF 第 10 页 · S108

**Original:** Ion qubits offer intrinsic advantages for quantum computing implementations: they are fundamentally identical (like neutral-atom qubits), exhibit very long coherence times (up to hours), and enable near-perfect qubit-state initialization and detection. In 2000, DiVincenzo \[[35](#R035)\] published five key criteria for a quantum information processor. Trapped ions represent one of only a few qubit technologies which have yet to fulfil all of DiVincenzo’s original criteria with high fidelity.

**中文:** 离子量子比特有内在优势。它们本质上全同（与中性原子比特一样），具有很长的相干时间（可达数小时），可实现近乎完美的初始化及探测。2000 年，DiVincenzo \[[35](#R035)\] 发表量子信息处理器的五项关键判据。原文指出，囚禁离子属于少数尚未以高保真度满足其全部原始判据的量子比特技术之一。

<a id="H035"></a>

##### 系统特性

**Source:** PDF 第 10 页 · H035

**Original:** System characteristics

<a id="S109"></a>

**Source:** PDF 第 10 页 · S109

**Original:** Ions are trapped in an electromagnetic potential under ultra-high vacuum, where the ions repel each other via Coulomb interaction under harmonic electromagnetic force, and are well isolated from their environment. Ions are generally trapped with a DC static potential and an oscillating RF pseudo-potential. These ions are generally cooled via Doppler cooling and loaded into the trap under the RF potential. Since the RF pseudo-potential is approximately one order of magnitude higher than the static DC potential, the ions form a linear chain along the $z$-direction.

**中文:** 离子在超高真空中被囚禁于电磁势内，在谐性电磁力约束下通过库仑相互作用彼此排斥，并与环境良好隔离。离子一般由直流静势与振荡射频赝势囚禁，通常经多普勒冷却后在射频势下装入阱中。由于射频赝势约比直流静势高一个数量级，离子沿 $z$ 方向形成线性链。

<a id="S110"></a>

**Source:** PDF 第 10 页 · S110

**Original:** Several types of qubits can be implemented in ion-based platforms, depending on the specific internal states chosen to define the qubit. Each type exhibits distinct characteristics: Zeeman qubits (with splittings of tens of MHz), hyperfine qubits (tens of GHz), and optical qubits (hundreds of THz)

**中文:** 根据所选的内部能级，离子平台可实现不同类型的比特，各有特征，包括塞曼比特（劈裂几十 MHz）、超精细比特（几十 GHz）与光学比特（数百 THz）。

<a id="H036"></a>

#### 3.3.1 示例：Mølmer–Sørensen 门的仿真与最优控制

**Source:** PDF 第 11 页 · H036

**Original:** 3.3.1 Example: Mølmer-Sørensen gate simulation and optimal control

<a id="S111"></a>

**Source:** PDF 第 11 页 · S111

**Original:** The Mølmer–Sørensen (MS) gate is a trapped-ion entangling gate based on a shared vibrational mode. To first order, it is insensitive to the initial temperature of that mode and can entangle more than two ions in a single operation. [Figure 10](#F010) illustrates the closed phase-space trajectories that disentangle the motion at the end of an ideal gate.

**中文:** Mølmer–Sørensen（MS）门是以共享振动模为基础的囚禁离子纠缠门。一阶近似下，它对该模的初始温度不敏感，并可在一次操作中纠缠两个以上离子。[图 10](#F010) 给出理想门末端运动解纠缠时的闭合相空间轨迹。

<a id="F010"></a>

##### 图 10

**Source:** PDF 第 11 页 · F010

**Placed near:** [PDF 第 11 页 · S111](#S111)

![Figure 10](assets/F010-1.png)

<a id="C010"></a>

**Original caption:** Figure 10: Representative phase-space trajectories for an MS gate \[[36](#R036)\]. A closed trajectory returns the shared motional mode to its initial state while the enclosed area produces the entangling geometric phase.

**中文图注:** 图 10　MS 门有代表性的相空间轨迹 \[[36](#R036)\]。闭合轨迹使共享运动模恢复初态，轨迹包围的面积则产生纠缠几何相位。

<a id="S112"></a>

**Source:** PDF 第 11 页 · S112

**Original:** To implement the gate, two ions are irradiated with a bichromatic laser field with frequencies $\omega_{eg}\pm\delta$, where $\hbar\omega_{eg}$ is the energy splitting of the qubit states, and $\delta$ is a detuning close to the motional frequency of the ions. Depending on the interaction time, this produces the states:

**中文:** 实现该门时，以频率为 $\omega_{eg}\pm\delta$ 的双色激光场照射两个离子，$\hbar\omega_{eg}$ 为量子比特态的能量劈裂，$\delta$ 是接近离子运动频率的失谐。根据相互作用时间，可产生如下量子态。

<a id="E037"></a>

**Source:** PDF 第 11 页 · E037

$$
\begin{aligned}|ee\rangle & \rightarrow(|ee\rangle+i|gg\rangle)/\sqrt{2} \\ |eg\rangle & \rightarrow(|eg\rangle-i|ge\rangle)/\sqrt{2} \\ |ge\rangle & \rightarrow(|ge\rangle-i|eg\rangle)/\sqrt{2} \\ |gg\rangle & \rightarrow(|gg\rangle+i|ee\rangle)/\sqrt{2}\end{aligned}
$$

[核对原图](assets/E037.png)

<a id="S113"></a>

**Source:** PDF 第 11 页 · S113

**Original:** The above is equivalent to the Ising coupling gate $R_{yy}(\pi/2)$. It can be shown that this gate (along with arbitrary single-qubit rotation) produces a universal set of gates.

**中文:** 上述变换等价于 Ising 耦合门 $R_{yy}(\pi/2)$。可证明它与任意单比特旋转构成通用门集。

<a id="S114"></a>

**Source:** PDF 第 11 页 · S114

**Original:** For the MS gate simulation definition, we use two ions and a common motional mode. For the drive, we’ll use a general interaction Hamiltonian for one qubit and one motional state (\[[36](#R036)\] Eq.3) that reads as:

**中文:** 为定义 MS 门仿真，使用两个离子与一个公共运动模。驱动采用一个比特和一个运动态的一般相互作用哈密顿量（\[[36](#R036)\] 式 3），写为

<a id="E038"></a>

**Source:** PDF 第 11 页 · E038

$$
\begin{aligned}\hat{H}_{int}=\frac{\hbar}{2}\Omega\hat{\sigma}^{+}\left[1+i\eta(\hat{a}^{\dagger}e^{i\omega_{m}t}+\hat{a}e^{-i\omega_{m}t})\right]e^{i(\phi-\delta t)} \\ +\text{h.c.}\end{aligned}
$$

[核对原图](assets/E038.png)

<a id="S115"></a>

**Source:** PDF 第 11 页 · S115

**Original:** The Hamiltonian of the system in the interaction picture and with the bichromatic light, after applying the rotating wave approximation, is given by:

**中文:** 在相互作用绘景中，施加双色光并作旋波近似后的系统哈密顿量为

<a id="E039"></a>

**Source:** PDF 第 11 页 · E039 · (16)

$$
\hat{H}_{MS}=\sum^{2}_{j=1}\eta\frac{\hbar\Omega}{2}\left(\hat{a}^{{\dagger}}e^{-\xi_{0}t}e^{i\phi}+\hat{a}e^{\xi_{0}t}e^{-i\phi}\right)\hat{\sigma}^{\phi_{S}}_{j}
$$

[核对原图](assets/E039.png)

<a id="S116"></a>

**Source:** PDF 第 11 页 · S116

**Original:** Here $\omega_{m}$ is the shared motional-mode frequency, $\eta$ the Lamb-Dicke parameter, $\Omega$ the Rabi frequency, $\hat{a}$ and $\hat{a}^{\dagger}$ the phonon annihilation and creation operators, and $\hat{\sigma}_{j}^{\phi_{S}}$ the spin operator for ion $j$. The bichromatic tones are detuned from the blue and red sidebands by $+\xi_{0}$ and $-\xi_{0}$, respectively; the signs follow from the sideband frequencies $\omega_{eg}\pm\omega_{m}$. The phase-dependent spin operator is $\hat{\sigma}^{\phi_{S}}=\hat{\sigma}^{x}\cos{\phi_S}+\hat{\sigma}^{y}\sin{\phi_S}$, where $\phi_{S}$ correlates with the qubit state.

**中文:** 其中 $\omega_m$ 是共享运动模频率，$\eta$ 是 Lamb–Dicke 参数，$\Omega$ 是拉比频率，$\hat a$ 和 $\hat a^\dagger$ 是声子的湮灭与产生算符，$\hat\sigma_j^{\phi_S}$ 为离子 $j$ 的自旋算符。双色分量相对蓝、红边带的失谐分别为 $+\xi_0$ 和 $-\xi_0$，符号来自边带频率 $\omega_{eg}\pm\omega_m$。依赖相位的自旋算符为 $\hat\sigma^{\phi_S}=\hat\sigma^x\cos\phi_S+\hat\sigma^y\sin\phi_S$，其中 $\phi_S$ 与量子比特态相关。

<a id="S117"></a>

**Source:** PDF 第 11 页 · S117

**Original:** The gate duration $t_{\mathrm{gate}}$ is selected so that the motional trajectory closes and the accumulated entangling phase reaches its target value (Appendix [F](#H074)). [Figure 11](#F011) shows the square-amplitude drive and the resulting state populations over four consecutive gates, with total duration $4t_{\mathrm{gate}}$. The drive envelope is plotted at the 10 MHz AWG sampling resolution; the population trajectories are sampled from the saved numerical simulation output.

**中文:** 选择门时长 $t_{\mathrm{gate}}$，使运动轨迹闭合，累积纠缠相位达到目标值（[附录 F](#H074)）。[图 11](#F011) 给出方形幅度驱动及四次连续门操作（总长 $4t_{\mathrm{gate}}$）的态布居。驱动包络按 AWG 的 10 MHz 采样分辨率绘制，布居轨迹由保存的数值仿真结果采样。

<a id="F011"></a>

##### 图 11

**Source:** PDF 第 11 页 · F011

**Placed near:** [PDF 第 11 页 · S117](#S117)

![Figure 11 (a)](assets/F011-1.png)

![Figure 11 (b)](assets/F011-2.png)

<a id="C011"></a>

**Original caption:** (a) Normalized square-amplitude drive pulse.  
(b) State populations over four consecutive gate durations.  
Figure 11: Unoptimized Mølmer–Sørensen gate. The upper panel shows the normalized Rabi-amplitude control sampled at the 10 MHz AWG resolution. The lower panel shows the populations of the computational states and the combined single-phonon states; the remaining motional-state populations are grouped as higher states. The simulated gate infidelity is $0.036$.

**中文图注:** (a) 归一化方形幅度驱动脉冲。  
(b) 四个连续门时长内的态布居。  
图 11　未优化的 Mølmer–Sørensen 门。上图为按 10 MHz AWG 分辨率采样的归一化拉比幅度控制。下图给出计算态及合并后的单声子态布居，其余运动态归为较高态。仿真门不保真度为 $0.036$。

<a id="H037"></a>

##### 优化

**Source:** PDF 第 11 页 · H037

**Original:** Optimization

<a id="S118"></a>

**Source:** PDF 第 11–12 页 · S118

**Original:** Control-electronics imperfections reduce the gate fidelity. QOC therefore optimized the time-dependent Rabi amplitude $\Omega(t)$ to compensate for the modeled distortions. The final, optimized pulse shape is shown in [Figure 12](#F012), together with the population dynamics for that pulse over $4t_{\mathrm{gate}}$. The optimized control compensates for the modeled control-electronics response and produces a gate infidelity of $1.59\times 10^{-5}$ in the saved simulation. The pulse is shown at the 10 MHz AWG sampling resolution.

**中文:** 控制电子学缺陷会降低门保真度。因此用 QOC 优化时变拉比幅度 $\Omega(t)$ 来补偿模型中的失真。[图 12](#F012) 给出最终脉冲及该脉冲在 $4t_{\mathrm{gate}}$ 内的布居动力学。优化控制补偿建模的控制电子学响应，保存的仿真给出 $1.59\times10^{-5}$ 的门不保真度。脉冲按 AWG 的 10 MHz 采样分辨率绘制。

<a id="F012"></a>

##### 图 12

**Source:** PDF 第 12 页 · F012

**Placed near:** [PDF 第 11–12 页 · S118](#S118)

![Figure 12 (a)](assets/F012-1.png)

![Figure 12 (b)](assets/F012-2.png)

<a id="C012"></a>

**Original caption:** (a) Normalized optimized drive pulse.  
(b) State populations over four consecutive gate durations.  
Figure 12: Optimized Mølmer–Sørensen gate. The upper panel shows the optimized normalized Rabi-amplitude control at 10 MHz AWG resolution. The lower panel shows the populations of the computational states and combined single-phonon states; the remaining motional-state populations are grouped as higher states. The saved simulation reports a gate infidelity of $1.59\times 10^{-5}$.

**中文图注:** (a) 归一化优化驱动脉冲。  
(b) 四个连续门时长内的态布居。  
图 12　优化后的 Mølmer–Sørensen 门。上图为 10 MHz AWG 分辨率下优化后的归一化拉比幅度控制。下图给出计算态和合并后的单声子态布居，其余运动态归为较高态。保存的仿真报告门不保真度为 $1.59\times10^{-5}$。

<a id="N118"></a>

> ##### 解读｜读图 10–12 的相空间闭合与误差
>
> 在一阶自旋依赖力模型中，门末端位移为零时共享模解耦，回路面积决定自旋纠缠角。布居回转是动力学诊断，完整门保真度还取决于相位和所纳入的噪声。$0.036$ 与 $1.59\times10^{-5}$ 分别是图 11 和图 12 的仿真不保真度，按文中 10 MHz AWG 与建模电子学条件比较。式 (16) 的指数记号按原 PDF 保留，附录 F 的振荡因子可用来核对这一写法。

<a id="H038"></a>

#### 3.3.2 光移门

**Source:** PDF 第 12 页 · H038

**Original:** 3.3.2 Light-shift gate

<a id="S119"></a>

**Source:** PDF 第 12 页 · S119

**Original:** A two-qubit entangling gate scheme was proposed by Milburn in 2000 \[[37](#R037)\] and demonstrated with ${}^{9}\text{Be}^{+}$ hyperfine qubits, which is the so-called light-shift (LS) gate. Two qubits in a common bus mode where both ions are illuminated simultaneously. Similar to the Mølmer–Sørensen gate scheme, the LS gate is driven by a state-dependent force, and generates the entangling interaction between ion qubits with the collective vibrational mode. However, the $\ket{0}\leftrightarrow\ket{1}$ transition is not required during the LS gate. The LS gate is achieved by applying two beams with a frequency difference close to a target vibrational mode, with the coupling acting along the direction of the wavevector difference. This geometric phase gate can be executed fast as the laser can be tuned such that off-resonant transitions are unlikely. The Cirac-Zoller and Mølmer-Sørensen gates, on the other hand, require a laser tuned to or close to a sideband transition.

**中文:** Milburn 于 2000 年提出一种双比特纠缠门方案 \[[37](#R037)\]，并以铍-9 离子的超精细比特演示，即光移（LS）门。两个离子同时受照射，两个比特共享一个总线模。与 MS 方案类似，LS 门由依赖状态的力驱动，经集体振动模在比特间产生纠缠相互作用。但 LS 门期间无需 $\ket{0}\leftrightarrow\ket{1}$ 跃迁。两束光的频差接近目标振动模频率时可实现 LS 门，耦合沿两束光波矢差的方向。激光可调到使非共振跃迁不易发生，从而快速执行这种几何相位门。相比之下，Cirac–Zoller 门和 MS 门需将激光调到边带跃迁频率或其附近。

<a id="S120"></a>

**Source:** PDF 第 12 页 · S120

**Original:** In the LS gate, two non-co-propagating laser fields (red and blue-detuned) create a standing wave. Equal and opposite detunings cancel out average AC-Stark shifts that would decohere the system. The ion is driven back to the original motional state after the full gate time. This ensures that the motion is disentangled from the electronic state after the gate operation. This is shown schematically in [Figure 13](#F013).

**中文:** 在 LS 门中，两束非同向传播的激光场（红失谐和蓝失谐）形成驻波。大小相等、符号相反的失谐抵消会导致退相干的平均交流斯塔克频移。完整门时长之后，离子被驱回初始运动态，保证操作结束后运动和电子态解纠缠，示意见[图 13](#F013)。

<a id="F013"></a>

##### 图 13

**Source:** PDF 第 12 页 · F013

**Placed near:** [PDF 第 12 页 · S120](#S120)

![Figure 13](assets/F013-1.png)

<a id="C013"></a>

**Original caption:** Figure 13: $\ket{01}$ and $\ket{10}$ states are driven, undergoing circular trajectories in phase space that return to their origin at a time $t_{gate}$.

**中文图注:** 图 13　驱动 $\ket{01}$ 和 $\ket{10}$，使其沿相空间中的圆形轨迹运动，在 $t_{gate}$ 时回到起点。

<a id="S121"></a>

**Source:** PDF 第 12 页 · S121

**Original:** In the Lamb-Dicke regime and the rotating wave approximation, the interaction Hamiltonian can be written as:

**中文:** 在 Lamb–Dicke 区域与旋波近似下，相互作用哈密顿量可写为

<a id="E040"></a>

**Source:** PDF 第 12 页 · E040

$$
\hat{H}_{LS}=\sum^{2}_{j=1}\eta\frac{\hbar\Omega}{2}\left(\hat{a}^{\dagger}e^{-\xi_{0}t}e^{i\phi}+\hat{a}e^{\xi_{0}t}e^{-i\phi}\right)\hat{\sigma}^{z}_{j}
$$

[核对原图](assets/E040.png)

<a id="S122"></a>

**Source:** PDF 第 12 页 · S122

**Original:** where $a^{\dagger}$ and $a$ are the creation and annihilation operators of phonons in the ions’ collective motional mode, $\hbar\nu$ is the phonon energy, $\xi_{0}$ is the driving frequency detuning, and $\hat{\sigma}^{z}_{j}$ is the Pauli-Z matrix on the $j^{\text{th}}$ qubit \[[36](#R036)\].

**中文:** 其中 $a^\dagger$ 和 $a$ 是离子集体运动模的声子产生和湮灭算符，$\hbar\nu$ 是声子能量，$\xi_0$ 是驱动频率失谐，$\hat\sigma_j^z$ 是第 $j$ 个比特上的泡利 $Z$ 矩阵 \[[36](#R036)\]。

<a id="S123"></a>

**Source:** PDF 第 12 页 · S123

**Original:** After defining the model, the system components, and the drive, we can simulate the system evolution with a square intensity profile for the driving pulse, which is shown in [Figure 14](#F014)(a). Subplot (b) shows the phase-space trajectory of the motional state during the gate. We observe that with these conditions, the phase does not return to the same value at the end of the gate, indicating incomplete disentanglement between the motional and electronic states.

**中文:** 定义模型、系统组件和驱动后，可用方形强度驱动脉冲仿真系统演化，见[图 14(a)](#F014)；子图 (b) 显示门执行期间运动态的相空间轨迹。在这些条件下，相位在门末端未回到同一值，表明运动和电子态未完全解纠缠。

<a id="F014"></a>

##### 图 14

**Source:** PDF 第 13 页 · F014

**Placed near:** [PDF 第 12 页 · S123](#S123)

![Figure 14 (a)](assets/F014-1.png)

![Figure 14 (b)](assets/F014-2.png)

<a id="C014"></a>

**Original caption:** (a) LS gate intensity shape.  
(b) LS gate phase plot.  
Figure 14: LS gate signal and phase dynamics for four times $t_{gate}$. Gate infidelity: $0.0037$

**中文图注:** (a) LS 门强度波形。  
(b) LS 门相图。  
图 14　四倍 $t_{gate}$ 内 LS 门的信号与相动力学。门不保真度为 $0.0037$。

<a id="S124"></a>

**Source:** PDF 第 12 页 · S124

**Original:** For the optimal control, similar to the MS gate example, we use the AC Stark shift, that depends on beam intensity and detuning, to shape the pulse and find the optimal conditions. The improved pulse shape and the new phase trajectory plot can be seen in [Figure 15](#F015)(a), and (b). In this case, phase trajectory is closed, confirming that the spin and motion are disentangled and the gate is clean. The fidelity achieved after the optimization greater than $99.99\%$.

**中文:** 与 MS 门示例相似，最优控制利用依赖光束强度和失谐的交流斯塔克频移整形脉冲，寻找最优条件。改进的脉冲与新相轨迹见[图 15(a)、(b)](#F015)。此时相轨迹闭合，确认自旋和运动解纠缠，门操作干净。优化后保真度超过 $99.99\%$。

<a id="F015"></a>

##### 图 15

**Source:** PDF 第 13 页 · F015

**Placed near:** [PDF 第 12 页 · S124](#S124)

![Figure 15 (a)](assets/F015-1.png)

![Figure 15 (b)](assets/F015-2.png)

<a id="C015"></a>

**Original caption:** (a) Optimized LS gate intensity shape.  
(b) Optimized LS gate phase plot.  
Figure 15: LS gate signal and phase dynamics for four times $t_{gate}$. Gate infidelity: $4.22e^{-7}$

**中文图注:** (a) 优化的 LS 门强度波形。  
(b) 优化的 LS 门相图。  
图 15　四倍 $t_{gate}$ 内 LS 门的信号与相动力学。门不保真度为 $4.22e^{-7}$。

<a id="N124"></a>

> ##### 解读｜光移门与 MS 门的自旋轴
>
> 两者都依赖条件位移闭合，但光移门的力在 $Z$ 基下对角，因此不要求翻转比特。消去闭合运动后，集体自旋平方中的两体交叉项给出 $ZZ$ 型条件相位；MS 门则对应激光相位设定的横向自旋轴。图 15 的闭合与保真度是文中仿真条件下的结果。

<a id="S125"></a>

**Source:** PDF 第 13 页 · S125

**Original:** As a conclusion, we can simulate initial experimental conditions and improve the gate fidelidy with QOC, which brought the gate to have a closed loop in the phase plot, leading to an ideal gate situation after optimization.

**中文:** 综上，我们可以仿真初始实验条件并用 QOC 改善门保真度。优化使门的相图闭合，从而达到理想的门操作情形。

<a id="H039"></a>

### 3.4 囚禁离子门的贝叶斯校准

**Source:** PDF 第 13 页 · H039

**Original:** 3.4 Bayesian calibration of trapped-ion gates

<a id="S126"></a>

**Source:** PDF 第 13 页 · S126

**Original:** This section investigates the experimental application of Bayesian techniques for calibrating trapped-ion systems, with a focus on their benefits, challenges, and practical implementation for optimizing gate performance \[[38](#R038)\]. For theoretical details, see [section 2.5.2](#H018).

**中文:** 本节研究贝叶斯技术在囚禁离子系统校准中的实验应用，重点讨论优化门性能的优势、挑战和实际实现 \[[38](#R038)\]。理论细节见[第 2.5.2 节](#H018)。

<a id="S127"></a>

**Source:** PDF 第 13 页 · S127

**Original:** We consider a system of $N$ ions confined in a linear Paul trap and driven by a bichromatic laser field composed of two tones with equal phase. Each ion experiences a uniform, time-dependent Rabi frequency, $\Omega(t)$, allowing for shaped pulses. The transition frequency between the two internal qubit states includes a bare component and an AC Stark shift, the latter arising from off-resonant couplings and scaling with $\Omega(t)^{2}$. The ions’ collective motion is primarily governed by the center-of-mass mode, whose frequency sets the detuning, $\delta$, of the motional sidebands from the carrier.

**中文:** 考虑由 $N$ 个离子组成的系统，它们被囚禁于线性保罗阱，由两个同相分量组成的双色激光场驱动。每个离子受到均匀的时变拉比频率 $\Omega(t)$，允许脉冲整形。两个内部比特态之间的跃迁频率包含裸跃迁频率和交流斯塔克频移，后者来自非共振耦合，按 $\Omega(t)^2$ 缩放。离子的集体运动主要由质心模支配，其频率决定运动边带相对载波的失谐 $\delta$。

<a id="S128"></a>

**Source:** PDF 第 13 页 · S128

**Original:** The laser-ion interaction, under the rotating wave approximation, leads to the effective Hamiltonian:

**中文:** 在旋波近似下，激光–离子相互作用产生如下有效哈密顿量。

<a id="E041"></a>

**Source:** PDF 第 13 页 · E041 · (17)

$$
\begin{aligned}\hat{H} & =-\eta\Omega(t)\left(a^{\dagger}e^{i\delta t}+ae^{-i\delta t}\right) \\ \left[S_{y}\cos(\varphi+\Lambda(t))+S_{x}\sin(\varphi+\Lambda(t))\right]\end{aligned}
$$

[核对原图](assets/E041.png)

<a id="S129"></a>

**Source:** PDF 第 13 页 · S129

**Original:** where $\eta$ is the Lamb-Dicke parameter, $a^{\dagger}$ and $a$ are phonon ladder operators of the center-of-mass mode, $S_{x}$ and $S_{y}$ are collective spin operators, $\varphi$ is the phase of the laser tones, and $\Lambda(t)$ accounts for accumulated phase errors due to center-line detuning.

**中文:** 其中 $\eta$ 是 Lamb–Dicke 参数，$a^\dagger$ 和 $a$ 是质心模的声子阶梯算符，$S_x$ 和 $S_y$ 是集体自旋算符，$\varphi$ 为激光频率分量的相位，$\Lambda(t)$ 则计入中心线失谐累积的相位误差。

<a id="S130"></a>

**Source:** PDF 第 13 页 · S130

**Original:** This configuration enables the realization of entangling Mølmer-Sørensen gates with high fidelity, provided the control parameters are properly calibrated.

**中文:** 只要控制参数得到妥善校准，这一配置就能实现高保真的纠缠 Mølmer–Sørensen 门。

<a id="H040"></a>

##### 关键运行参数

**Source:** PDF 第 13 页 · H040

**Original:** Key operational parameters

<a id="S131"></a>

**Source:** PDF 第 13 页 · S131

**Original:** An unavoidable time-dependent AC Stark shift introduces deviations from the ideal conditions required for a perfect MS gate. Consequently, the calibration process aims to identify and optimize the control parameters that mitigate the effects of the AC Stark shift, thereby restoring the system to the gate’s ideal operating conditions.

**中文:** 不可避免的时变交流斯塔克频移使系统偏离完美 MS 门所需的理想条件。因此，校准过程旨在识别并优化能减轻交流斯塔克频移影响的控制参数，使系统回到门的理想工作条件。

<a id="S132"></a>

**Source:** PDF 第 13 页 · S132

**Original:** The control parameters to be optimized are represented by the set

**中文:** 待优化的控制参数表示为集合

<a id="E042"></a>

**Source:** PDF 第 13 页 · E042

$$
\Theta_{c}=\left(t_{g},f_{cl},f_{sb},\phi\right)
$$

[核对原图](assets/E042.png)

<a id="S133"></a>

**Source:** PDF 第 13 页 · S133

**Original:** which includes the gate duration $t_{g}$, the mean laser frequency $f_{cl}$, the frequency detuning $f_{sb}$, and the phase difference $\phi$ shared by consecutive gates. Specifically, these parameters are the gate time, the mean frequency of the bichromatic tones, the frequency difference between the tones, and the relative phase between consecutive gate operations.

**中文:** 其中包括门时长 $t_g$、激光平均频率 $f_{cl}$、频率失谐 $f_{sb}$ 和连续门共享的相位差 $\phi$。具体而言，这些参数是门时间、双色频率分量的平均频率、两分量之差，以及连续门操作之间的相对相位。

<a id="S134"></a>

**Source:** PDF 第 13–14 页 · S134

**Original:** The process combines the theoretical system model with experimental measurements to achieve optimal calibration. This iterative approach updates the control parameters step by step, refining them until the system’s behavior aligns with the idealized physics of the MS gate. We employ an iterative workflow based on Bayesian inference to restore the system to ideal physics.

**中文:** 该过程将理论系统模型与实验测量结合以实现最优校准。通过逐步迭代更新控制参数，使系统行为与 MS 门的理想物理相符。我们采用基于贝叶斯推断的迭代流程将系统恢复到理想物理条件。

<a id="H041"></a>

##### 校准过程

**Source:** PDF 第 14 页 · H041

**Original:** Calibration process

<a id="S135"></a>

**Source:** PDF 第 14 页 · S135

**Original:** The `qruise-toolset` employs a particle filter to approximate the probability distributions of model parameters. This filter represents the parameter space as an ensemble of weighted particles, each corresponding to a possible set of parameter values at a given iteration.

**中文:** qruise-toolset 采用粒子滤波器近似模型参数的概率分布。滤波器用一组加权粒子表示参数空间，每个粒子对应当前迭代的一种可能参数取值。

<a id="S136"></a>

**Source:** PDF 第 14 页 · S136

**Original:** The filter is initialized with a Gaussian distribution, characterized by mean values and standard deviations based on prior expectations of the parameters. During each iteration, the particle weights are updated according to insights from the digital twin, and the updated ensemble is used to compute new expected values and variances for the parameters. A particle filtering algorithm based on a Monte Carlo resampling strategy is employed to explore the parameter space efficiently while maintaining a representative distribution. The control parameters are dynamically updated based on the newly inferred model parameters.

**中文:** 滤波器以高斯分布初始化，其均值和标准差取自对参数的先验预期。每次迭代根据数字孪生提供的信息更新粒子权重，用更新后的粒子集合计算参数的新期望值与方差。基于蒙特卡洛重采样的粒子滤波算法可有效探索参数空间，同时维持有代表性的分布。控制参数根据新推断的模型参数动态更新。

<a id="S137"></a>

**Source:** PDF 第 14 页 · S137

**Original:** Measurement settings for subsequent iterations are chosen using calibration strategies designed to minimize the uncertainty in the parameters quickly and effectively ([Appendix G](#H075)). One such strategy is variance minimization, which prioritizes measurement settings that reduce the variances of the particle distribution.

**中文:** 后续迭代的测量设置按校准策略选择，目的是快速、有效地减小参数不确定性（[附录 G](#H075)）。一种策略是方差最小化，优先选用可减小粒子分布方差的测量设置。

<a id="S138"></a>

**Source:** PDF 第 14 页 · S138

**Original:** Stopping criteria determine when the calibration process has converged, ensuring that the system has reached the desired level of accuracy.

**中文:** 停止准则用于判断校准过程何时收敛，以确保系统达到所需精度。

<a id="H042"></a>

##### 结果

**Source:** PDF 第 14 页 · H042

**Original:** Results

<a id="S139"></a>

**Source:** PDF 第 14 页 · S139

**Original:** [Figure 16](#F016) illustrates the gate performance before and after applying the Bayesian calibration algorithm. (a) shows the performance of a non-optimized gate, while (b) depicts the improved performance after calibration. In the calibrated case, the system evolves to achieve a maximally entangled qubit state at the final time, demonstrating the effectiveness of the algorithm. This result highlights the capability of the Bayesian calibration process to restore ideal physical dynamics through the iterative feedback loop between experimental measurements and the digital twin model.

**中文:** [图 16](#F016) 展示应用贝叶斯校准算法前后的门性能。(a) 为未优化门，(b) 为校准后改善的性能。校准后，系统在末时刻演化到最大纠缠的量子比特态，说明算法有效。这一结果体现了贝叶斯校准通过实验测量与数字孪生模型之间的迭代反馈回路恢复理想物理动力学的能力。

<a id="F016"></a>

##### 图 16

**Source:** PDF 第 14 页 · F016

**Placed near:** [PDF 第 14 页 · S139](#S139)

![Figure 16 (a)](assets/F016-1.png)

![Figure 16 (b)](assets/F016-2.png)

<a id="C016"></a>

**Original caption:** (a) Dynamics before calibration.  
(b) Dynamics after calibration.  
Figure 16

**中文图注:** (a) 校准前的动力学。  
(b) 校准后的动力学。  
图 16

<a id="N139"></a>

> ##### 解读｜粒子权重与测量设置
>
> 若粒子 $\theta_k$ 的旧权重为 $w_k$，给定测量设置 $s$ 与数据 $y$，用孪生模型的似然将权重更新为 $w'_k\propto w_k p(y\mid\theta_k,s)$ 后归一化，再在有效粒子数过低时重采样。设置选择需要兼顾参数可辨识性与采样噪声。图 16 的布居变化展示校准效果；单靠布居曲线无法独立验证末态纠缠相干性。

<a id="S140"></a>

**Source:** PDF 第 14 页 · S140

**Original:** In conclusion, Bayesian calibration represents a significant advance for experimental quantum computing, offering a robust framework for refining critical system parameters. Its application to trapped-ion systems enhances efficiency and accuracy, addressing key challenges in maintaining qubit fidelity and coherence. Future research could focus on scaling these methods for larger systems and integrating them with machine learning techniques to further automate the calibration process.

**中文:** 总之，贝叶斯校准为实验量子计算提供了改进关键系统参数的鲁棒框架，是一项重要进展。在囚禁离子系统中的应用提高了效率和精度，回应了维持比特保真度和相干性的关键挑战。未来可研究将方法扩展到更大系统，并结合机器学习进一步自动化校准过程。

<a id="H043"></a>

## 4 结论

**Source:** PDF 第 14 页 · H043

**Original:** 4 Conclusions

<a id="S141"></a>

**Source:** PDF 第 14 页 · S141

**Original:** In this work, we have presented the capabilities of the Qruise software toolset for the modelling, simulation, and optimization of atomic quantum systems. We detailed the modular structure of the modelling framework and highlighted advanced simulation features, including noise generation, quantum optimal control, and benchmarking and calibration tools. These components enable high-fidelity simulation and control of quantum gates under realistic experimental conditions. Through real-world use cases on neutral atom and trapped ion platforms, we demonstrated the toolset’s effectiveness in accurately reproducing system dynamics and significantly enhancing gate performance. Our results confirm that the Qruise toolset is a robust and versatile platform for accelerating the development of high-fidelity quantum operations in state-of-the-art atomic quantum processors.

**中文:** 本文展示了 Qruise 软件工具集在原子量子系统建模、仿真和优化方面的能力。我们介绍了建模框架的模块化结构，以及包括噪声生成、量子最优控制、基准测试和校准工具在内的仿真功能。这些组件支持在实际实验条件下高保真地仿真和控制量子门。通过中性原子与囚禁离子平台上的实际用例，我们展示了工具准确复现系统动力学、显著改善门性能的效果。我们的结果表明，Qruise 工具集是鲁棒且用途广泛的平台，可加速在先进原子量子处理器上开发高保真量子操作。

<a id="H044"></a>

## 致谢

**Source:** PDF 第 14 页 · H044

**Original:** Acknowledgments

<a id="S142"></a>

**Source:** PDF 第 14–15 页 · S142

**Original:** We acknowledge the contributions of several of our former colleagues. Satyanarayana Bade developed the qruise-braket API and helped in the execution & analysis of experiments on the QuEra Aquila QPU. Yousof Mardoukhi helped the development of the simulation engine and provided insights on noisy simulations of quantum dynamics. Kirsty McGhee reviewed the manuscript and provided helpful advice on content and presentation. We also acknowledge Andrea Alberti and his team at the Max Plank Institute of Quantum Optics, and Robert Zeier and his team at the Forschungzentrum Jülich for useful discussions on single- and two-qubit gates on neutral-atom platform. We acknowledge Janine Hilder and her team at neQxt GmbH for valuable inputs regarding the experimental implementations of trapped ion quantum computers.

**中文:** 我们感谢几位前同事的贡献。Satyanarayana Bade 开发了 qruise-braket API，并协助在 QuEra Aquila QPU 上执行和分析实验。Yousof Mardoukhi 协助开发仿真引擎，并就含噪量子动力学仿真提供见解。Kirsty McGhee 审阅了稿件并就内容与呈现提出有益建议。我们还感谢马克斯·普朗克量子光学研究所的 Andrea Alberti 及其团队、于利希研究中心的 Robert Zeier 及其团队，就中性原子平台的单比特和双比特门进行有益讨论。感谢 neQxt GmbH 的 Janine Hilder 及其团队就囚禁离子量子计算机的实验实现提供宝贵意见。

<a id="H045"></a>

## 参考文献

**Source:** PDF 第 15 页 · H045

**Original:** References

<a id="R001"></a>

**Source:** PDF 第 15 页 · R001

**Original:** [1] Mark Saffman. Quantum computing with neutral atoms. National Science Review, 6(1): 24–25, 09 2018. ISSN 2095-5138. DOI: 10.1093/nsr/nwy088. URL https://doi.org/10.1093/nsr/nwy088.

**中文:** [1] Mark Saffman. 《中性原子量子计算》。 National Science Review, 6(1): 24–25, 09 2018. ISSN 2095-5138. DOI: 10.1093/nsr/nwy088. URL https://doi.org/10.1093/nsr/nwy088.

<a id="R002"></a>

**Source:** PDF 第 15 页 · R002

**Original:** [2] Loïc Henriet, Lucas Beguin, Adrien Signoles, Thierry Lahaye, Antoine Browaeys, Georges-Olivier Reymond, and Christophe Jurczak. Quantum computing with neutral atoms. Quantum, 4:327, September 2020. ISSN 2521-327X. DOI: 10.22331/q-2020-09-21-327. URL https://doi.org/10.22331/q-2020-09-21-327.

**中文:** [2] Loïc Henriet, Lucas Beguin, Adrien Signoles, Thierry Lahaye, Antoine Browaeys, Georges-Olivier Reymond, and Christophe Jurczak. 《中性原子量子计算》。 Quantum, 4:327, September 2020. ISSN 2521-327X. DOI: 10.22331/q-2020-09-21-327. URL https://doi.org/10.22331/q-2020-09-21-327.

<a id="R003"></a>

**Source:** PDF 第 15 页 · R003

**Original:** [3] H.-J. Briegel, T. Calarco, D. Jaksch, J. I. Cirac, and P. Zoller and. Quantum computing with neutral atoms. Journal of Modern Optics, 47(2-3):415–451, 2000. DOI: 10.1080/09500340008244052. URL https://www.tandfonline.com/doi/abs/10.1080/09500340008244052.

**中文:** [3] H.-J. Briegel, T. Calarco, D. Jaksch, J. I. Cirac, and P. Zoller and. 《中性原子量子计算》。 Journal of Modern Optics, 47(2-3):415–451, 2000. DOI: 10.1080/09500340008244052. URL https://www.tandfonline.com/doi/abs/10.1080/09500340008244052.

<a id="R004"></a>

**Source:** PDF 第 15 页 · R004

**Original:** [4] J. I. Cirac and P. Zoller. A scalable quantum computer with ions in an array of microtraps. Nature, 404(6778):579–581, 2000. ISSN 1476-4687. DOI: 10.1038/35007021. URL https://doi.org/10.1038/35007021.

**中文:** [4] J. I. Cirac and P. Zoller. 《微阱阵列中离子的可扩展量子计算机》。 Nature, 404(6778):579–581, 2000. ISSN 1476-4687. DOI: 10.1038/35007021. URL https://doi.org/10.1038/35007021.

<a id="R005"></a>

**Source:** PDF 第 15 页 · R005

**Original:** [5] D. Kielpinski, C. Monroe, and D. J. Wineland. Architecture for a large-scale ion-trap quantum computer. Nature, 417(6890):709–711, 2002. ISSN 1476-4687. DOI: 10.1038/nature00784. URL https://doi.org/10.1038/nature00784.

**中文:** [5] D. Kielpinski, C. Monroe, and D. J. Wineland. 《大规模离子阱量子计算机架构》。 Nature, 417(6890):709–711, 2002. ISSN 1476-4687. DOI: 10.1038/nature00784. URL https://doi.org/10.1038/nature00784.

<a id="R006"></a>

**Source:** PDF 第 15 页 · R006

**Original:** [6] I. Pogorelov, T. Feldker, Ch. D. Marciniak, L. Postler, G. Jacob, O. Krieglsteiner, V. Podlesnic, M. Meth, V. Negnevitsky, M. Stadler, B. Höfer, C. Wächter, K. Lakhmanskiy, R. Blatt, P. Schindler, and T. Monz. Compact ion-trap quantum computing demonstrator. PRX Quantum, 2:020343, 06 2021. DOI: 10.1103/PRXQuantum.2.020343. URL https://link.aps.org/doi/10.1103/PRXQuantum.2.020343.

**中文:** [6] I. Pogorelov, T. Feldker, Ch. D. Marciniak, L. Postler, G. Jacob, O. Krieglsteiner, V. Podlesnic, M. Meth, V. Negnevitsky, M. Stadler, B. Höfer, C. Wächter, K. Lakhmanskiy, R. Blatt, P. Schindler, and T. Monz. 《紧凑型离子阱量子计算演示系统》。 PRX Quantum, 2:020343, 06 2021. DOI: 10.1103/PRXQuantum.2.020343. URL https://link.aps.org/doi/10.1103/PRXQuantum.2.020343.

<a id="R007"></a>

**Source:** PDF 第 15 页 · R007

**Original:** [7] D. Kielpinski, C. Monroe, and D. J. Wineland. Architecture for a large-scale ion-trap quantum computer. Nature, 417(6890):709–711, 2002. ISSN 1476-4687. DOI: 10.1038/nature00784. URL https://doi.org/10.1038/nature00784.

**中文:** [7] D. Kielpinski, C. Monroe, and D. J. Wineland. 《大规模离子阱量子计算机架构》。 Nature, 417(6890):709–711, 2002. ISSN 1476-4687. DOI: 10.1038/nature00784. URL https://doi.org/10.1038/nature00784.

<a id="R008"></a>

**Source:** PDF 第 15 页 · R008

**Original:** [8] Colin D. Bruzewicz, John Chiaverini, Robert McConnell, and Jeremy M. Sage. Trapped-ion quantum computing: Progress and challenges. Applied Physics Reviews, 6(2):021314, 05 2019. ISSN 1931-9401. DOI: 10.1063/1.5088164. URL https://doi.org/10.1063/1.5088164.

**中文:** [8] Colin D. Bruzewicz, John Chiaverini, Robert McConnell, and Jeremy M. Sage. 《囚禁离子量子计算：进展与挑战》。 Applied Physics Reviews, 6(2):021314, 05 2019. ISSN 1931-9401. DOI: 10.1063/1.5088164. URL https://doi.org/10.1063/1.5088164.

<a id="R009"></a>

**Source:** PDF 第 15 页 · R009

**Original:** [9] Daniel Jaschke, Alice Pagano, Sebastian Weber, and Simone Montangero. Ab-initio tree-tensor-network digital twin for quantum computer benchmarking in 2d. Quantum Science and Technology, 9(3):035055, 06 2024. DOI: 10.1088/2058-9565/ad5585. URL https://dx.doi.org/10.1088/2058-9565/ad5585.

**中文:** [9] Daniel Jaschke, Alice Pagano, Sebastian Weber, and Simone Montangero. 《用于二维量子计算机基准测试的从头算树张量网络数字孪生》。 Quantum Science and Technology, 9(3):035055, 06 2024. DOI: 10.1088/2058-9565/ad5585. URL https://dx.doi.org/10.1088/2058-9565/ad5585.

<a id="R010"></a>

**Source:** PDF 第 15 页 · R010

**Original:** [10] Jianlong Lu, Hanqiu Peng, and Ying Chen. Neural quantum digital twins for optimizing quantum annealing, 2025. URL https://arxiv.org/abs/2505.15662.

**中文:** [10] Jianlong Lu, Hanqiu Peng, and Ying Chen. 《用于优化量子退火的神经网络量子数字孪生》。 2025. URL https://arxiv.org/abs/2505.15662.

<a id="R011"></a>

**Source:** PDF 第 15 页 · R011

**Original:** [11] Stefan Mihai, Mahnoor Yaqoob, Dang V. Hung, William Davis, Praveer Towakel, Mohsin Raza, Mehmet Karamanoglu, Balbir Barn, Dattaprasad Shetve, Raja V. Prasad, Hrishikesh Venkataraman, Ramona Trestian, and Huan X. Nguyen. Digital twins: A survey on enabling technologies, challenges, trends and future prospects. IEEE Communications Surveys & Tutorials, 24(4):2255–2291, 2022. DOI: 10.1109/COMST.2022.3208773.

**中文:** [11] Stefan Mihai, Mahnoor Yaqoob, Dang V. Hung, William Davis, Praveer Towakel, Mohsin Raza, Mehmet Karamanoglu, Balbir Barn, Dattaprasad Shetve, Raja V. Prasad, Hrishikesh Venkataraman, Ramona Trestian, and Huan X. Nguyen. 《数字孪生综述：使能技术、挑战、趋势与未来前景》。 IEEE Communications Surveys & Tutorials, 24(4):2255–2291, 2022. DOI: 10.1109/COMST.2022.3208773.

<a id="R012"></a>

**Source:** PDF 第 15 页 · R012

**Original:** [12] S. van Frank, M. Bonneau, J. Schmiedmayer, S. Hild, C. Gross, M. Cheneau, I. Bloch, T. Pichler, A. Negretti, T. Calarco, and S. Montangero. Optimal control of complex atomic quantum systems. Scientific Reports, 6(1):34187, 2016. ISSN 2045-2322. DOI: 10.1038/srep34187. URL https://doi.org/10.1038/srep34187.

**中文:** [12] S. van Frank, M. Bonneau, J. Schmiedmayer, S. Hild, C. Gross, M. Cheneau, I. Bloch, T. Pichler, A. Negretti, T. Calarco, and S. Montangero. 《复杂原子量子系统的最优控制》。 Scientific Reports, 6(1):34187, 2016. ISSN 2045-2322. DOI: 10.1038/srep34187. URL https://doi.org/10.1038/srep34187.

<a id="R013"></a>

**Source:** PDF 第 15 页 · R013

**Original:** [13] Zi-Jie Chen, Hongwei Huang, Lida Sun, Qing-Xuan Jie, Jie Zhou, Ziyue Hua, Yifang Xu, Weiting Wang, Guang-Can Guo, Chang-Ling Zou, Luyan Sun, and Xu-Bo Zou. Robust and optimal control of open quantum systems. Science Advances, 11(9):eadr0875, 2025. DOI: 10.1126/sciadv.adr0875. URL https://www.science.org/doi/abs/10.1126/sciadv.adr0875.

**中文:** [13] Zi-Jie Chen, Hongwei Huang, Lida Sun, Qing-Xuan Jie, Jie Zhou, Ziyue Hua, Yifang Xu, Weiting Wang, Guang-Can Guo, Chang-Ling Zou, Luyan Sun, and Xu-Bo Zou. 《开放量子系统的鲁棒与最优控制》。 Science Advances, 11(9):eadr0875, 2025. DOI: 10.1126/sciadv.adr0875. URL https://www.science.org/doi/abs/10.1126/sciadv.adr0875.

<a id="R014"></a>

**Source:** PDF 第 15 页 · R014

**Original:** [14] V. Nebendahl, H. Häffner, and C. F. Roos. Optimal control of entangling operations for trapped-ion quantum computing. Phys. Rev. A, 79:012312, 01 2009. DOI: 10.1103/PhysRevA.79.012312. URL https://link.aps.org/doi/10.1103/PhysRevA.79.012312.

**中文:** [14] V. Nebendahl, H. Häffner, and C. F. Roos. 《囚禁离子量子计算中纠缠操作的最优控制》。 Phys. Rev. A, 79:012312, 01 2009. DOI: 10.1103/PhysRevA.79.012312. URL https://link.aps.org/doi/10.1103/PhysRevA.79.012312.

<a id="R015"></a>

**Source:** PDF 第 15 页 · R015

**Original:** [15] Nicolas Wittler, Federico Roy, Kevin Pack, Max Werninghaus, Anurag Saha Roy, Daniel J. Egger, Stefan Filipp, Frank K. Wilhelm, and Shai Machnes. Integrated tool set for control, calibration, and characterization of quantum devices applied to superconducting qubits. Phys. Rev. Appl., 15: 034080, 03 2021. DOI: 10.1103/PhysRevApplied.15.034080. URL https://link.aps.org/doi/10.1103/PhysRevApplied.15.034080.

**中文:** [15] Nicolas Wittler, Federico Roy, Kevin Pack, Max Werninghaus, Anurag Saha Roy, Daniel J. Egger, Stefan Filipp, Frank K. Wilhelm, and Shai Machnes. 《应用于超导量子比特的量子器件控制、校准与表征集成工具》。 Phys. Rev. Appl., 15: 034080, 03 2021. DOI: 10.1103/PhysRevApplied.15.034080. URL https://link.aps.org/doi/10.1103/PhysRevApplied.15.034080.

<a id="R016"></a>

**Source:** PDF 第 15–16 页 · R016

**Original:** [16] Marco Rossignolo, Thomas Reisser, Alastair Marshall, Phila Rembold, Alice Pagano, Philipp J Vetter, Ressa S Said, Matthias M Müller, Felix Motzoi, Tommaso Calarco, et al. Quocs: The quantum optimal control suite. Computer Physics Communications, 291:108782, 2023. DOI: 10.1016/j.cpc.2023.108782.

**中文:** [16] Marco Rossignolo, Thomas Reisser, Alastair Marshall, Phila Rembold, Alice Pagano, Philipp J Vetter, Ressa S Said, Matthias M Müller, Felix Motzoi, Tommaso Calarco, et al. 《QuOCS：量子最优控制套件》。 Computer Physics Communications, 291:108782, 2023. DOI: 10.1016/j.cpc.2023.108782.

<a id="R017"></a>

**Source:** PDF 第 16 页 · R017

**Original:** [17] Robert Heck, Oana Vuculescu, Jens Jakob Sørensen, Jonathan Zoller, Morten G Andreasen, Mark G Bason, Poul Ejlertsen, Ottó Elíasson, Pinja Haikka, Jens S Laustsen, et al. Remote optimization of an ultracold atoms experiment by experts and citizen scientists. Proceedings of the National Academy of Sciences, 115(48):E11231–E11237, 2018.

**中文:** [17] Robert Heck, Oana Vuculescu, Jens Jakob Sørensen, Jonathan Zoller, Morten G Andreasen, Mark G Bason, Poul Ejlertsen, Ottó Elíasson, Pinja Haikka, Jens S Laustsen, et al. 《专家与公民科学家远程优化超冷原子实验》。 Proceedings of the National Academy of Sciences, 115(48):E11231–E11237, 2018.

<a id="R018"></a>

**Source:** PDF 第 16 页 · R018

**Original:** [18] Max Werninghaus, Daniel J Egger, Federico Roy, Shai Machnes, Frank K Wilhelm, and Stefan Filipp. Leakage reduction in fast superconducting qubit gates via optimal control. npj Quantum Information, 7(1):14, 2021.

**中文:** [18] Max Werninghaus, Daniel J Egger, Federico Roy, Shai Machnes, Frank K Wilhelm, and Stefan Filipp. 《以最优控制减少高速超导比特门的泄漏》。 npj Quantum Information, 7(1):14, 2021.

<a id="R019"></a>

**Source:** PDF 第 16 页 · R019

**Original:** [19] Anurag Saha Roy, Kevin Pack, Nicolas Wittler, and Shai Machnes. Software tool-set for automated quantum system identification and device bring up. In 2025 17th International Conference on COMmunication Systems and NETworks (COMSNETS), pages 1062–1067, 2025. DOI: 10.1109/COMSNETS63942.2025.10885595.

**中文:** [19] Anurag Saha Roy, Kevin Pack, Nicolas Wittler, and Shai Machnes. 《用于自动量子系统辨识与设备启动的软件工具集》。 In 2025 17th International Conference on COMmunication Systems and NETworks (COMSNETS), pages 1062–1067, 2025. DOI: 10.1109/COMSNETS63942.2025.10885595.

<a id="R020"></a>

**Source:** PDF 第 16 页 · R020

**Original:** [20] Florian Frank, Thomas Unden, Jonathan Zoller, Ressa S Said, Tommaso Calarco, Simone Montangero, Boris Naydenov, and Fedor Jelezko. Autonomous calibration of single spin qubit operations. npj Quantum Information, 3(1):48, 2017.

**中文:** [20] Florian Frank, Thomas Unden, Jonathan Zoller, Ressa S Said, Tommaso Calarco, Simone Montangero, Boris Naydenov, and Fedor Jelezko. 《单自旋量子比特操作的自主校准》。 npj Quantum Information, 3(1):48, 2017.

<a id="R021"></a>

**Source:** PDF 第 16 页 · R021

**Original:** [21] Philipp J Vetter, Thomas Reisser, Maximilian G Hirsch, Tommaso Calarco, Felix Motzoi, Fedor Jelezko, and Matthias M Müller. Gate-set evaluation metrics for closed-loop optimal control on nitrogen-vacancy center ensembles in diamond. npj Quantum Information, 10(1):96, 2024.

**中文:** [21] Philipp J Vetter, Thomas Reisser, Maximilian G Hirsch, Tommaso Calarco, Felix Motzoi, Fedor Jelezko, and Matthias M Müller. 《金刚石氮空位中心系综闭环最优控制的门集评估指标》。 npj Quantum Information, 10(1):96, 2024.

<a id="R022"></a>

**Source:** PDF 第 16 页 · R022

**Original:** [22] Ali Javadi-Abhari, Matthew Treinish, Kevin Krsulich, Christopher J. Wood, Jake Lishman, Julien Gacon, Simon Martiel, Paul D. Nation, Lev S. Bishop, Andrew W. Cross, Blake R. Johnson, and Jay M. Gambetta. Quantum computing with Qiskit, 2024.

**中文:** [22] Ali Javadi-Abhari, Matthew Treinish, Kevin Krsulich, Christopher J. Wood, Jake Lishman, Julien Gacon, Simon Martiel, Paul D. Nation, Lev S. Bishop, Andrew W. Cross, Blake R. Johnson, and Jay M. Gambetta. 《使用 Qiskit 进行量子计算》。 2024.

<a id="R023"></a>

**Source:** PDF 第 16 页 · R023

**Original:** [23] Jens Timmer and Michel Koenig. On generating power law noise. Astronomy and Astrophysics, v. 300, p. 707, 300:707, 1995.

**中文:** [23] Jens Timmer and Michel Koenig. 《关于幂律噪声的生成》。 Astronomy and Astrophysics, v. 300, p. 707, 300:707, 1995.

<a id="R024"></a>

**Source:** PDF 第 16 页 · R024

**Original:** [24] Peter Welch. The use of fast fourier transform for the estimation of power spectra: A method based on time averaging over short, modified periodograms. IEEE Transactions on audio and electroacoustics, 15(2):70–73, 2003.

**中文:** [24] Peter Welch. 《使用快速傅里叶变换估计功率谱：对短时修正周期图取时间平均》。 IEEE Transactions on audio and electroacoustics, 15(2):70–73, 2003.

<a id="R025"></a>

**Source:** PDF 第 16 页 · R025

**Original:** [25] Ciyou Zhu, Richard H Byrd, Peihuang Lu, and Jorge Nocedal. Algorithm 778: L-bfgs-b: Fortran subroutines for large-scale bound-constrained optimization. ACM Transactions on mathematical software (TOMS), 23(4):550–560, 1997.

**中文:** [25] Ciyou Zhu, Richard H Byrd, Peihuang Lu, and Jorge Nocedal. 《算法 778：L-BFGS-B，大规模有界约束优化的 Fortran 子程序》。 ACM Transactions on mathematical software (TOMS), 23(4):550–560, 1997.

<a id="R026"></a>

**Source:** PDF 第 16 页 · R026

**Original:** [26] Sebastian Ruder. An overview of gradient descent optimization algorithms. arXiv preprint arXiv:1609.04747, 2016.

**中文:** [26] Sebastian Ruder. 《梯度下降优化算法概述》。 arXiv preprint arXiv:1609.04747, 2016.

<a id="R027"></a>

**Source:** PDF 第 16 页 · R027

**Original:** [27] Michael A. Nielsen and Isaac L. Chuang. Quantum Computation and Quantum Information: 10th Anniversary Edition. Cambridge University Press, 2010.

**中文:** [27] Michael A. Nielsen and Isaac L. Chuang. 《量子计算与量子信息：十周年版》。 Cambridge University Press, 2010.

<a id="R028"></a>

**Source:** PDF 第 16 页 · R028

**Original:** [28] Alexey V Taichenachev, VI Yudin, CW Oates, CW Hoyt, ZW Barber, and L Hollberg. Magnetic field-induced spectroscopy of forbidden optical transitions with application to lattice-based optical atomic clocks. Physical review letters, 96 (8):083001, 2006.

**中文:** [28] Alexey V Taichenachev, VI Yudin, CW Oates, CW Hoyt, ZW Barber, and L Hollberg. 《禁戒光学跃迁的磁场诱导光谱及其在光晶格原子钟中的应用》。 Physical review letters, 96 (8):083001, 2006.

<a id="R029"></a>

**Source:** PDF 第 16 页 · R029

**Original:** [29] Zhao Zhang, Léo Van Damme, Marco Rossignolo, Lorenzo Festa, Max Melchner, Robin Eberhard, Dimitrios Tsevas, Kevin Mours, Eran Reches, Johannes Zeiher, et al. Recoil-free quantum gates with optical qubits. arXiv preprint arXiv:2408.04622, 2024.

**中文:** [29] Zhao Zhang, Léo Van Damme, Marco Rossignolo, Lorenzo Festa, Max Melchner, Robin Eberhard, Dimitrios Tsevas, Kevin Mours, Eran Reches, Johannes Zeiher, et al. 《使用光学量子比特实现无反冲量子门》。 arXiv preprint arXiv:2408.04622, 2024.

<a id="R030"></a>

**Source:** PDF 第 16 页 · R030

**Original:** [30] Harry Levine, Alexander Keesling, Giulia Semeghini, Ahmed Omran, Tout T Wang, Sepehr Ebadi, Hannes Bernien, Markus Greiner, Vladan Vuletić, Hannes Pichler, et al. Parallel implementation of high-fidelity multiqubit gates with neutral atoms. Physical review letters, 123(17): 170503, 2019.

**中文:** [30] Harry Levine, Alexander Keesling, Giulia Semeghini, Ahmed Omran, Tout T Wang, Sepehr Ebadi, Hannes Bernien, Markus Greiner, Vladan Vuletić, Hannes Pichler, et al. 《使用中性原子并行实现高保真多比特门》。 Physical review letters, 123(17): 170503, 2019.

<a id="R031"></a>

**Source:** PDF 第 16 页 · R031

**Original:** [31] Sven Jandura and Guido Pupillo. Time-optimal two-and three-qubit gates for rydberg atoms. Quantum, 6:712, 2022.

**中文:** [31] Sven Jandura and Guido Pupillo. 《里德伯原子的时间最优双比特和三比特门》。 Quantum, 6:712, 2022.

<a id="R032"></a>

**Source:** PDF 第 16 页 · R032

**Original:** [32] Alice Pagano, Sebastian Weber, Daniel Jaschke, Tilman Pfau, Florian Meinert, Simone Montangero, and Hans Peter Büchler. Error budgeting for a controlled-phase gate with strontium-88 rydberg atoms. Physical Review Research, 4(3): 033019, 2022.

**中文:** [32] Alice Pagano, Sebastian Weber, Daniel Jaschke, Tilman Pfau, Florian Meinert, Simone Montangero, and Hans Peter Büchler. 《锶-88 里德伯原子受控相位门的误差预算》。 Physical Review Research, 4(3): 033019, 2022.

<a id="R033"></a>

**Source:** PDF 第 16 页 · R033

**Original:** [33] J. I. Cirac and P. Zoller. Quantum computations with cold trapped ions. Phys. Rev. Lett., 74:4091–4094, 05 1995. DOI: 10.1103/PhysRevLett.74.4091. URL https://link.aps.org/doi/10.1103/PhysRevLett.74.4091.

**中文:** [33] J. I. Cirac and P. Zoller. 《用冷囚禁离子进行量子计算》。 Phys. Rev. Lett., 74:4091–4094, 05 1995. DOI: 10.1103/PhysRevLett.74.4091. URL https://link.aps.org/doi/10.1103/PhysRevLett.74.4091.

<a id="R034"></a>

**Source:** PDF 第 16 页 · R034

**Original:** [34] C. D. Bruzewicz, John Chiaverini, Robert McConnell, and Jeremy M. Sage. Trapped-ion quantum computing: Progress and challenges. Applied Physics Reviews, 2019. URL https://api.semanticscholar.org/CorpusID:102351008.

**中文:** [34] C. D. Bruzewicz, John Chiaverini, Robert McConnell, and Jeremy M. Sage. 《囚禁离子量子计算：进展与挑战》。 Applied Physics Reviews, 2019. URL https://api.semanticscholar.org/CorpusID:102351008.

<a id="R035"></a>

**Source:** PDF 第 16 页 · R035

**Original:** [35] David P. DiVincenzo. The physical implementation of quantum computation. Fortschritte der Physik, 48(9-11):771–783, 2000. DOI: https://doi.org/10.1002/1521-3978(200009)48:9/11<771::AID-PROP771>3.0.CO;2-E. URL https://onlinelibrary.wiley.com/doi/abs/10.1002/1521-3978%28200009%2948%3A9/11%3C771%3A%3AAID-PROP771%3E3.0.CO%3B2-E.

**中文:** [35] David P. DiVincenzo. 《量子计算的物理实现》。 Fortschritte der Physik, 48(9-11):771–783, 2000. DOI: https://doi.org/10.1002/1521-3978(200009)48:9/11<771::AID-PROP771>3.0.CO;2-E. URL https://onlinelibrary.wiley.com/doi/abs/10.1002/1521-3978%28200009%2948%3A9/11%3C771%3A%3AAID-PROP771%3E3.0.CO%3B2-E.

<a id="R036"></a>

**Source:** PDF 第 16 页 · R036

**Original:** [36] Z. Cai, C.Y. Luan, and L. et al. Ou. Entangling gates for trapped-ion quantum computation and quantum simulation. J. Korean Phys. Soc., 2023. URL https://doi.org/10.1007/s40042-023-00772-3.

**中文:** [36] Z. Cai, C.Y. Luan, and L. et al. Ou. 《用于囚禁离子量子计算与量子仿真的纠缠门》。 J. Korean Phys. Soc., 2023. URL https://doi.org/10.1007/s40042-023-00772-3.

<a id="R037"></a>

**Source:** PDF 第 16–17 页 · R037

**Original:** [37] G.J. Milburn, S. Schneider, and D.F.V. James. Ion trap quantum computing with warm ions. Fortschritte der Physik, 48(9-11):801–810, 2000. DOI: https://doi.org/10.1002/1521-3978(200009)48:9/11<801::AID-PROP801>3.0.CO;2-1. URL https://onlinelibrary.wiley.com/doi/abs/10.1002/1521-3978%28200009%2948%3A9/11%3C801%3A%3AAID-PROP801%3E3.0.CO%3B2-1.

**中文:** [37] G.J. Milburn, S. Schneider, and D.F.V. James. 《用热离子实现离子阱量子计算》。 Fortschritte der Physik, 48(9-11):801–810, 2000. DOI: https://doi.org/10.1002/1521-3978(200009)48:9/11<801::AID-PROP801>3.0.CO;2-1. URL https://onlinelibrary.wiley.com/doi/abs/10.1002/1521-3978%28200009%2948%3A9/11%3C801%3A%3AAID-PROP801%3E3.0.CO%3B2-1.

<a id="R038"></a>

**Source:** PDF 第 17 页 · R038

**Original:** [38] Lukas Gerster, Fernando Martínez-García, Pavel Hrmo, Martin W. van Mourik, Benjamin Wilhelm, Davide Vodola, Markus Müller, Rainer Blatt, Philipp Schindler, and Thomas Monz. Experimental bayesian calibration of trapped-ion entangling operations. PRX Quantum, 3: 020350, 06 2022. DOI: 10.1103/PRXQuantum.3.020350. URL https://link.aps.org/doi/10.1103/PRXQuantum.3.020350.

**中文:** [38] Lukas Gerster, Fernando Martínez-García, Pavel Hrmo, Martin W. van Mourik, Benjamin Wilhelm, Davide Vodola, Markus Müller, Rainer Blatt, Philipp Schindler, and Thomas Monz. 《囚禁离子纠缠操作的实验贝叶斯校准》。 PRX Quantum, 3: 020350, 06 2022. DOI: 10.1103/PRXQuantum.3.020350. URL https://link.aps.org/doi/10.1103/PRXQuantum.3.020350.

<a id="H046"></a>

## 附录 A 单比特与双比特量子过程层析

**Source:** PDF 第 18 页 · H046

**Original:** Appendix A Quantum process tomography: single- and two-qubit cases

<a id="S143"></a>

**Source:** PDF 第 18 页 · S143

**Original:** This appendix expands on the methods used in single- and two-qubit quantum process tomography (QPT) discussed in the main text. We present the mathematical formalism, input-output strategies, and matrix constructions required to reconstruct the process matrix, $\chi$, for both one- and two-qubit channels.

**中文:** 本附录详细介绍正文中用于单比特和双比特量子过程层析（QPT）的方法。我们给出重构单比特及双比特信道的过程矩阵 $\chi$ 所需的数学形式、输入输出策略及矩阵构造。

<a id="H047"></a>

### A.1 单比特过程层析

**Source:** PDF 第 18 页 · H047

**Original:** A.1 Single-qubit process tomography

<a id="S144"></a>

**Source:** PDF 第 18 页 · S144

**Original:** For single-qubit QPT, the goal is to reconstruct the completely positive trace-preserving map $\mathcal{E}$, which maps an input density operator $\rho$ to its output, using a basis expansion.

**中文:** 单比特 QPT 的目标是借助基展开重构完全正保迹映射 $\mathcal E$，它将输入密度算符 $\rho$ 映射到相应输出。

<a id="H048"></a>

#### A.1.1 算符基与展开

**Source:** PDF 第 18 页 · H048

**Original:** A.1.1 Operator basis and expansion

<a id="S145"></a>

**Source:** PDF 第 18 页 · S145

**Original:** We used the following operator basis:

**中文:** 我们使用如下算符基。

<a id="E043"></a>

**Source:** PDF 第 18 页 · E043 · (18)

$$
\tilde{E}_{0}=I,\quad\tilde{E}_{1}=X,\quad\tilde{E}_{2}=-iY,\quad\tilde{E}_{3}=Z.
$$

[核对原图](assets/E043.png)

<a id="S146"></a>

**Source:** PDF 第 18 页 · S146

**Original:** Any completely positive trace-preserving map, $\mathcal{E}$, can then be expressed via the $\chi$ matrix as:

**中文:** 于是任何完全正保迹映射 $\mathcal E$ 都可以用 $\chi$ 矩阵表示为

<a id="E044"></a>

**Source:** PDF 第 18 页 · E044 · (19)

$$
\mathcal{E}(\rho)=\sum_{m,n=0}^{3}\chi_{mn}\tilde{E}_{m}\rho\tilde{E}_{n}^{\dagger},
$$

[核对原图](assets/E044.png)

<a id="S147"></a>

**Source:** PDF 第 18 页 · S147

**Original:** where $\chi\in\mathbb{C}^{4\times 4}$ is Hermitian and positive semi-definite.

**中文:** 其中 $\chi\in\mathbb C^{4\times4}$ 为厄米半正定矩阵。

<a id="H049"></a>

#### A.1.2 输入态与输出重构

**Source:** PDF 第 18 页 · H049

**Original:** A.1.2 Input states and output reconstruction

<a id="S148"></a>

**Source:** PDF 第 18 页 · S148

**Original:** We prepare four input states:

**中文:** 制备四个输入态。

<a id="E045"></a>

**Source:** PDF 第 18 页 · E045 · (20)

$$
\begin{aligned}\rho_{1} & =|0\rangle\langle 0|, \\ \rho_{2} & =|+\rangle\langle+|=\rho_{1}X, \\ \rho_{3} & =|-\rangle\langle-|=X\rho_{1}, \\ \rho_{4} & =|1\rangle\langle 1|=X\rho_{1}X.\end{aligned}
$$

[核对原图](assets/E045.png)

<a id="S149"></a>

**Source:** PDF 第 18 页 · S149

**Original:** The corresponding outputs under $\mathcal{E}$ are:

**中文:** 它们在 $\mathcal E$ 下的相应输出为

<a id="E046"></a>

**Source:** PDF 第 18 页 · E046 · (21)

$$
\begin{aligned}\rho_{1}^{\prime} & =\mathcal{E}(|0\rangle\langle 0|), \\ \rho_{4}^{\prime} & =\mathcal{E}(|1\rangle\langle 1|), \\ \rho_{2}^{\prime} & =\mathcal{E}(|+\rangle\langle+|)-i\mathcal{E}(|-\rangle\langle-|)-\frac{1-i}{2}(\rho_{1}^{\prime}+\rho_{4}^{\prime}), \\ \rho_{3}^{\prime} & =\mathcal{E}(|+\rangle\langle+|)+i\mathcal{E}(|-\rangle\langle-|)-\frac{1+i}{2}(\rho_{1}^{\prime}+\rho_{4}^{\prime}).\end{aligned}
$$

[核对原图](assets/E046.png)

<a id="S150"></a>

**Source:** PDF 第 18 页 · S150

**Original:** These are arranged in a $2\times 2$ block matrix $R$:

**中文:** 将这些输出排列成 $2\times2$ 分块矩阵 $R$。

<a id="N150"></a>

> ##### 解读｜用物理态重构非对角输入算符
>
> 令 $A=|0\rangle\langle1|$，用四个物理态的输出做线性组合求 $\mathcal E(A)$ 和 $\mathcal E(A^\dagger)$。若采用 $\ket{+}=(\ket0+\ket1)/\sqrt2$ 与 $\ket{+i}=(\ket0+i\ket1)/\sqrt2$，则 $A=\rho_++i\rho_{+i}-(1+i)(\rho_{00}+\rho_{11})/2$，其伴随给出另一块。原文式 (20) 混用了物理投影与矩阵单位，附录 D.5 的下标及左右合同变换也有不一致。实现时应按实际态定义及 Choi 矩阵排列重推。

<a id="E047"></a>

**Source:** PDF 第 18 页 · E047 · (22)

$$
R=\begin{bmatrix}\rho_{1}^{\prime}&\rho_{2}^{\prime}\\
\rho_{3}^{\prime}&\rho_{4}^{\prime}\end{bmatrix}.
$$

[核对原图](assets/E047.png)

<a id="H050"></a>

#### A.1.3 过程矩阵重构

**Source:** PDF 第 18 页 · H050

**Original:** A.1.3 Process matrix reconstruction

<a id="S151"></a>

**Source:** PDF 第 18 页 · S151

**Original:** We define the transformation matrix, $\Lambda$:

**中文:** 定义变换矩阵 $\Lambda$。

<a id="E048"></a>

**Source:** PDF 第 18 页 · E048 · (23)

$$
\Lambda=\frac{1}{2}\begin{bmatrix}I&X\\
X&-I\end{bmatrix}.
$$

[核对原图](assets/E048.png)

<a id="S152"></a>

**Source:** PDF 第 18 页 · S152

**Original:** Then the $\chi$ matrix is obtained via:

**中文:** 随后得到 $\chi$ 矩阵。

<a id="E049"></a>

**Source:** PDF 第 18 页 · E049 · (24)

$$
\chi=\Lambda R\Lambda.
$$

[核对原图](assets/E049.png)

<a id="H051"></a>

#### A.1.4 Kraus 算符提取

**Source:** PDF 第 18 页 · H051

**Original:** A.1.4 Kraus operator extraction

<a id="S153"></a>

**Source:** PDF 第 18 页 · S153

**Original:** The Kraus operators are obtained by diagonalizing $\chi$:

**中文:** 通过对 $\chi$ 对角化得到 Kraus 算符。

<a id="E050"></a>

**Source:** PDF 第 18 页 · E050 · (25)

$$
\chi_{mn}=\sum_{k}U_{mk}d_{k}U_{nk}^{*},
$$

[核对原图](assets/E050.png)

<a id="E051"></a>

**Source:** PDF 第 18 页 · E051 · (26)

$$
A_{k}=\sqrt{d_{k}}\sum_{j}U_{jk}\tilde{E}_{j},
$$

[核对原图](assets/E051.png)

<a id="S154"></a>

**Source:** PDF 第 18 页 · S154

**Original:** where $U$ is unitary and $d_{k}$ are eigenvalues of $\chi$.

**中文:** 其中 $U$ 是幺正矩阵，$d_k$ 是 $\chi$ 的本征值。

<a id="H052"></a>

### A.2 双比特过程层析

**Source:** PDF 第 19 页 · H052

**Original:** A.2 Two-qubit process tomography

<a id="S155"></a>

**Source:** PDF 第 19 页 · S155

**Original:** Two-qubit QPT extends this method using the 16-element operator basis $\{\tilde{E}_{i}=\sigma_{\alpha}\otimes\sigma_{\beta}\}$, with $\sigma_{0}=I$, $\sigma_{1}=X$, $\sigma_{2}=-iY$, $\sigma_{3}=Z$. The corresponding process matrix, $\chi$, is $16\times 16$, with up to 240 real parameters in the trace-preserving case. Sixteen linearly independent input states are constructed from tensor products of $\{|0\rangle,|1\rangle,|+\rangle,|+i\rangle\}$. The corresponding output states are arranged in a $4\times 4$ block matrix and transformed using $\Lambda^{(2)}=\Lambda\otimes\Lambda$ to reconstruct $\chi$.

**中文:** 双比特 QPT 采用含 16 个元素的算符基 $\{\tilde E_i=\sigma_\alpha\otimes\sigma_\beta\}$，将该方法扩展到两个量子比特。其中 $\sigma_0=I$、$\sigma_1=X$、$\sigma_2=-iY$、$\sigma_3=Z$。相应过程矩阵 $\chi$ 为 $16\times16$，保迹时至多有 240 个实参数。由 $\{|0\rangle,|1\rangle,|+\rangle,|+i\rangle\}$ 的张量积构造 16 个线性无关的输入态。将对应输出态排成 $4\times4$ 分块矩阵，再用 $\Lambda^{(2)}=\Lambda\otimes\Lambda$ 变换以重构 $\chi$。

<a id="S156"></a>

**Source:** PDF 第 19 页 · S156

**Original:** As a general remark, while two-qubit QPT provides detailed characterizations of entangling gates such as CNOT, CZ, or iSWAP, its exponential resource scaling limits practical usage. For larger systems, compressed sensing, randomized benchmarking, and gate set tomography offer scalable alternatives.

**中文:** 一般而言，双比特 QPT 能详细表征 CNOT、CZ 或 iSWAP 等纠缠门，但其资源开销的指数增长限制了实际应用。对更大系统，压缩感知、随机基准测试和门集层析是可扩展的替代方案。

<a id="H053"></a>

#### A.2.1 算符基与展开

**Source:** PDF 第 19 页 · H053

**Original:** A.2.1 Operator basis and expansion

<a id="S157"></a>

**Source:** PDF 第 19 页 · S157

**Original:** The basis consists of tensor products:

**中文:** 算符基由张量积构成。

<a id="E052"></a>

**Source:** PDF 第 19 页 · E052 · (27)

$$
\tilde{E}_{i}=\sigma_{\alpha}\otimes\sigma_{\beta},\quad\text{for }\alpha,\beta\in\{0,1,2,3\},
$$

[核对原图](assets/E052.png)

<a id="S158"></a>

**Source:** PDF 第 19 页 · S158

**Original:** with:

**中文:** 其中

<a id="E053"></a>

**Source:** PDF 第 19 页 · E053 · (28)

$$
\sigma_{0}=I,\quad\sigma_{1}=X,\quad\sigma_{2}=-iY,\quad\sigma_{3}=Z.
$$

[核对原图](assets/E053.png)

<a id="S159"></a>

**Source:** PDF 第 19 页 · S159

**Original:** Then the quantum process is expanded as:

**中文:** 量子过程于是展开为

<a id="E054"></a>

**Source:** PDF 第 19 页 · E054 · (29)

$$
\mathcal{E}(\rho)=\sum_{m,n=0}^{15}\chi_{mn}\tilde{E}_{m}\rho\tilde{E}_{n}^{\dagger}.
$$

[核对原图](assets/E054.png)

<a id="H054"></a>

#### A.2.2 输入态与层析

**Source:** PDF 第 19 页 · H054

**Original:** A.2.2 Input states and tomography

<a id="S160"></a>

**Source:** PDF 第 19 页 · S160

**Original:** We used 16 tensor-product input states:

**中文:** 我们使用 16 个张量积输入态。

<a id="E055"></a>

**Source:** PDF 第 19 页 · E055 · (30)

$$
\rho_{ij}=\rho_{i}\otimes\rho_{j},\quad\rho_{i}\in\{|0\rangle\langle 0|,|1\rangle\langle 1|,|+\rangle\langle+|,|+i\rangle\langle+i|\}.
$$

[核对原图](assets/E055.png)

<a id="S161"></a>

**Source:** PDF 第 19 页 · S161

**Original:** Apply the process, $\mathcal{E}$, and reconstruct the output density matrices, $\rho_{ij}^{\prime}$, via two-qubit state tomography.

**中文:** 施加过程 $\mathcal E$，并通过双比特态层析重构输出密度矩阵 $\rho_{ij}'$。

<a id="H055"></a>

#### A.2.3 分块矩阵与 χ 重构

**Source:** PDF 第 19 页 · H055

**Original:** A.2.3 Block matrix and $\chi$ reconstruction

<a id="S162"></a>

**Source:** PDF 第 19 页 · S162

**Original:** Arrange the output states into a $4\times 4$ block matrix $R$, with each entry being a $4\times 4$ matrix:

**中文:** 把输出态排成 $4\times4$ 分块矩阵 $R$，每一块都是 $4\times4$ 矩阵。

<a id="E056"></a>

**Source:** PDF 第 19 页 · E056 · (31)

$$
R=\begin{bmatrix}\rho_{00}^{\prime}&\rho_{01}^{\prime}&\rho_{02}^{\prime}&\rho_{03}^{\prime}\\
\rho_{10}^{\prime}&\rho_{11}^{\prime}&\rho_{12}^{\prime}&\rho_{13}^{\prime}\\
\rho_{20}^{\prime}&\rho_{21}^{\prime}&\rho_{22}^{\prime}&\rho_{23}^{\prime}\\
\rho_{30}^{\prime}&\rho_{31}^{\prime}&\rho_{32}^{\prime}&\rho_{33}^{\prime}\end{bmatrix}.
$$

[核对原图](assets/E056.png)

<a id="S163"></a>

**Source:** PDF 第 19 页 · S163

**Original:** Define the two-qubit transformation:

**中文:** 定义双比特变换。

<a id="E057"></a>

**Source:** PDF 第 19 页 · E057 · (32)

$$
\Lambda^{(2)}=\Lambda\otimes\Lambda.
$$

[核对原图](assets/E057.png)

<a id="S164"></a>

**Source:** PDF 第 19 页 · S164

**Original:** Then compute:

**中文:** 然后计算

<a id="E058"></a>

**Source:** PDF 第 19 页 · E058 · (33)

$$
\chi=\Lambda^{(2)}R\Lambda^{(2)}.
$$

[核对原图](assets/E058.png)

<a id="H056"></a>

#### A.2.4 Kraus 算符

**Source:** PDF 第 19 页 · H056

**Original:** A.2.4 Kraus operators

<a id="S165"></a>

**Source:** PDF 第 19 页 · S165

**Original:** Extract Kraus operators as in the single-qubit case:

**中文:** 与单比特情形一样提取 Kraus 算符。

<a id="E059"></a>

**Source:** PDF 第 19 页 · E059 · (34)

$$
\chi=UDU^{\dagger},\quad A_{k}=\sqrt{d_{k}}\sum_{j}U_{jk}\tilde{E}_{j},
$$

[核对原图](assets/E059.png)

<a id="S166"></a>

**Source:** PDF 第 19 页 · S166

**Original:** where $D=\operatorname{diag}(d_{0},\dots,d_{15})$.

**中文:** 其中 $D=\operatorname{diag}(d_0,\dots,d_{15})$。

<a id="H057"></a>

### A.3 资源开销与实际考虑

**Source:** PDF 第 20 页 · H057

**Original:** A.3 Resource scaling and practical considerations

<a id="S167"></a>

**Source:** PDF 第 20 页 · S167

**Original:** While single-qubit QPT is experimentally efficient, two-qubit QPT scales exponentially with the number of qubits. In particular:

**中文:** 单比特 QPT 在实验中较高效，而双比特 QPT 所用方法的开销随量子比特数指数增长。具体而言

<a id="S168"></a>

**Source:** PDF 第 20 页 · S168

**Original:** • Single-qubit QPT requires 4 input states and 4 tomographic measurements.

**中文:** • 单比特 QPT 需要 4 个输入态和 4 次层析测量。

<a id="S169"></a>

**Source:** PDF 第 20 页 · S169

**Original:** • Two-qubit QPT requires 16 input states and 16 two-qubit state tomography routines.

**中文:** • 双比特 QPT 需要 16 个输入态和 16 次双比特态层析。

<a id="S170"></a>

**Source:** PDF 第 20 页 · S170

**Original:** Due to this exponential cost, alternative scalable methods such as randomized benchmarking and gate set tomography are preferred for larger systems, though QPT remains the gold standard for complete gate characterization at small scale.

**中文:** 由于这一指数开销，更大系统优先采用随机基准测试和门集层析等可扩展方法。QPT 仍是小规模完整门表征的金标准。

<a id="H058"></a>

## 附录 B 封闭与开放量子系统

**Source:** PDF 第 20 页 · H058

**Original:** Appendix B Closed and open quantum systems

<a id="S171"></a>

**Source:** PDF 第 20 页 · S171

**Original:** A closed quantum system evolves in isolation, without any exchange of energy or information with the environment. Its evolution is governed by the Schrödinger equation:

**中文:** 封闭量子系统孤立演化，与环境无能量或信息交换。其演化由薛定谔方程描述。

<a id="E060"></a>

**Source:** PDF 第 20 页 · E060

$$
i\hbar\frac{d\ket{\psi}}{dt}=H\ket{\psi},
$$

[核对原图](assets/E060.png)

<a id="S172"></a>

**Source:** PDF 第 20 页 · S172

**Original:** where $H$ is the system Hamiltonian and $\ket{\psi}$ is the state vector of the system. Equivalently, in terms of the density matrix, $\rho(t)$, the system evolution can be described by the von Neumann equation:

**中文:** 其中 $H$ 是系统哈密顿量，$\ket{\psi}$ 是系统态矢。等价地，用密度矩阵 $\rho(t)$ 表示时，系统演化可由冯·诺伊曼方程描述。

<a id="E061"></a>

**Source:** PDF 第 20 页 · E061

$$
i\hbar\frac{d\rho}{dt}=[H,\rho],
$$

[核对原图](assets/E061.png)

<a id="S173"></a>

**Source:** PDF 第 20 页 · S173

**Original:** where $[A,B]=AB-BA$ denotes the commutator operator for two operators $A$ and $B$.

**中文:** 其中 $[A,B]=AB-BA$ 表示算符 $A$ 与 $B$ 的对易子。

<a id="S174"></a>

**Source:** PDF 第 20 页 · S174

**Original:** In practice, all quantum systems interact with their environment to some degree, making them open quantum systems. These interactions lead to decoherence and dissipation, and are described by the Lindblad master equation:

**中文:** 实际中，所有量子系统都在一定程度上与环境相互作用，因而是开放量子系统。这些相互作用导致退相干和耗散，由 Lindblad 主方程描述。

<a id="E062"></a>

**Source:** PDF 第 20 页 · E062

$$
\frac{d\rho}{dt}=-\frac{i}{\hbar}[H,\rho]+\sum_{j}\left(2L_{j}\rho L_{j}^{\dagger}-\left\{L_{j}^{\dagger}L_{j},\rho\right\}\right),
$$

[核对原图](assets/E062.png)

<a id="S175"></a>

**Source:** PDF 第 20 页 · S175

**Original:** where $\{A,B\}=AB+BA$ is the anticommutator, and the $L_{j}$ are Lindblad operators representing different dissipative channels. In contrast to the closed case, the dynamics here are non-unitary.

**中文:** 其中 $\{A,B\}=AB+BA$ 是反对易子，$L_j$ 是表示不同耗散通道的 Lindblad 算符。相较于封闭系统，此处动力学为非幺正。

<a id="S176"></a>

**Source:** PDF 第 20 页 · S176

**Original:** The Lindblad formalism can also be used in a stochastic framework through the method of quantum trajectories, where each trajectory evolves under an effective non-Hermitian Hamiltonian:

**中文:** Lindblad 形式也可通过量子轨迹法用于随机框架，每条轨迹在一个有效非厄米哈密顿量下演化。

<a id="E063"></a>

**Source:** PDF 第 20 页 · E063

$$
H_{\text{eff}}=H-\frac{i}{2}\sum_{k}L_{k}^{\dagger}L_{k}.
$$

[核对原图](assets/E063.png)

<a id="S177"></a>

**Source:** PDF 第 20 页 · S177

**Original:** Averaging over many such trajectories recovers the full Lindblad evolution. The `qruise` software supports both deterministic and trajectory-based approaches to simulate open system dynamics.

**中文:** 对许多这类轨迹取平均即可恢复完整的 Lindblad 演化。qruise 软件同时支持用于仿真开放系统动力学的确定性方法与轨迹方法。

<a id="H059"></a>

## 附录 C 基准测试技术

**Source:** PDF 第 20 页 · H059

**Original:** Appendix C Benchmark techniques

<a id="S178"></a>

**Source:** PDF 第 20 页 · S178

**Original:** This appendix describes two complementary protocols for characterizing the performance of quantum processors. Randomized benchmarking (RB) estimates the average error of a gate set while reducing sensitivity to state-preparation-and-measurement (SPAM) errors. Quantum volume (QV) evaluates the largest class of random square circuits that a processor can execute reliably, thereby combining the effects of gate errors, qubit connectivity, and circuit parallelism. Whereas RB provides a gate-level characterization, QV provides a circuit-level benchmark of the processor’s usable computational capacity.

**中文:** 本附录介绍两个互补的量子处理器性能表征协议。随机基准测试（RB）估计门集的平均误差，同时降低对态制备与测量（SPAM）误差的敏感性。量子体积（QV）评估处理器能可靠执行的最大随机方形线路类别，综合门误差、比特连通性与线路并行性的影响。RB 提供门级表征，QV 则在线路层面对处理器可用计算能力进行基准测试。

<a id="H060"></a>

### C.1 随机基准测试

**Source:** PDF 第 20 页 · H060

**Original:** C.1 Randomized benchmarking

<a id="S179"></a>

**Source:** PDF 第 20 页 · S179

**Original:** Randomized benchmarking (RB) estimates the average fidelity of a gate set by applying sequences of randomly selected Clifford operations. For each random sequence, a final inversion Clifford is appended such that, in the absence of errors, the complete sequence implements the identity operation and returns the initial state to itself. The error per Clifford is then inferred from the decay of the measured survival probability as the sequence length increases.

**中文:** 随机基准测试（RB）通过施加随机选取的 Clifford 操作序列估计门集的平均保真度。每条随机序列末尾附加一个求逆 Clifford 门，使完整序列在无误差时实现恒等操作并恢复初态。随后根据实测存活概率随序列长度的衰减推断每 Clifford 门误差。

<a id="F017"></a>

##### 图 17

**Source:** PDF 第 22 页 · F017

**Placed near:** [PDF 第 20 页 · S179](#S179)

![Figure 17](assets/F017-1.png)

<a id="C017"></a>

**Original caption:** Figure 17: Simulated single-qubit randomized benchmarking. The ground-state population is measured after Clifford sequences of increasing length (markers: mean over 40 random sequences, each averaged over three drive settings; error bars: standard deviation over the sequences) and fitted with an exponential decay $Ap^{n}+b$ (solid line). The fitted error per Clifford is $1.11(30)\times 10^{-3}$.

**中文图注:** 图 17　仿真的单比特随机基准测试。在逐渐加长的 Clifford 序列后测量基态布居。标记为 40 个随机序列的均值，每个序列对三种驱动设置取平均；误差棒为各序列间的标准差。用指数衰减 $Ap^n+b$（实线）拟合，得到每 Clifford 门误差 $1.11(30)\times10^{-3}$。

<a id="S180"></a>

**Source:** PDF 第 20 页 · S180

**Original:** The `qruise-toolset` integrates RB into its simulation and hardware interfaces via Qiskit, supporting the evaluation of user-defined Hamiltonians. This enables a platform-independent fidelity metric robust to SPAM errors.

**中文:** qruise-toolset 通过 Qiskit 将 RB 集成至仿真与硬件接口，支持评估用户定义的哈密顿量，从而提供对 SPAM 误差鲁棒的平台无关保真度指标。

<a id="H061"></a>

### C.2 量子体积

**Source:** PDF 第 21 页 · H061

**Original:** C.2 Quantum Volume

<a id="S181"></a>

**Source:** PDF 第 21 页 · S181

**Original:** Quantum volume (QV) is a hardware-independent benchmark of a quantum processor’s usable circuit capacity. It incorporates the combined effects of gate fidelity, qubit connectivity, and circuit parallelism. The QV is defined as $2^{d}$, where $d$ is the largest square-circuit dimension for which the processor successfully executes representative random circuits of width and depth $d$. For each circuit, the ideal simulation identifies the output bit strings with probabilities above the median; these are called heavy outputs. The processor passes at dimension $d$ when its measured probability of producing heavy outputs exceeds the protocol threshold. Qruise implements the quantum-volume (QV) protocol in four stages. For a candidate circuit dimension $d$, the protocol generates $n_{c}$ random square circuits, each with width $d$ and depth $d$. An ideal simulation of each circuit identifies its heavy outputs, defined as the bit strings whose ideal output probabilities are greater than the median probability of that circuit’s output distribution. Each compiled circuit is executed with $n_{s}$ shots, and the heavy-output probability is evaluated for every circuit.

**中文:** 量子体积（QV）是量子处理器可用线路容量的一项硬件无关基准，综合考虑门保真度、比特连通性和线路并行性的影响。QV 定义为 $2^d$，其中 $d$ 为处理器可成功执行宽度、深度均为 $d$ 的代表性随机线路时的最大方形线路维度。对每条线路，理想仿真识别概率高于中位数的输出比特串，称为重输出。若处理器实测重输出概率超过协议阈值，即在维度 $d$ 通过测试。Qruise 分四个阶段实施量子体积协议。对候选线路维度 $d$，生成 $n_c$ 条宽度与深度均为 $d$ 的随机方形线路。用理想仿真识别每条线路的重输出，即理想输出概率高于该线路输出分布中位数的比特串。每条编译后的线路执行 $n_s$ 次采样，并分别计算其重输出概率。

<a id="S182"></a>

**Source:** PDF 第 21 页 · S182

**Original:** 1. Circuit generation: Random square circuits of width and depth $d$ are generated using Qiskit’s `quantum_volume` module.

**中文:** 1. 线路生成：使用 Qiskit 的 quantum_volume 模块生成宽度与深度均为 $d$ 的随机方形线路。

<a id="S183"></a>

**Source:** PDF 第 21 页 · S183

**Original:** 2. Transpilation: Each abstract circuit is transpiled to the native gate set and connectivity constraints of the modeled backend.

**中文:** 2. 转译：按所建模后端的原生门集与连通性约束转译每条抽象线路。

<a id="S184"></a>

**Source:** PDF 第 21 页 · S184

**Original:** 3. Pulse compilation: The transpiled circuit is mapped to analog control pulses using Qruise’s modular signal chain.

**中文:** 3. 脉冲编译：通过 Qruise 的模块化信号链，将转译后的线路映射为模拟控制脉冲。

<a id="S185"></a>

**Source:** PDF 第 21 页 · S185

**Original:** 4. Execution and analysis: Each compiled circuit is executed with $n_{s}$ shots. For circuit $i$, let $h_{i}$ denote the number of measured heavy outputs. Its heavy-output probability is

**中文:** 4. 执行与分析：每条编译后的线路执行 $n_s$ 次采样。令 $h_i$ 为线路 $i$ 实测重输出的次数，其重输出概率为

<a id="E064"></a>

**Source:** PDF 第 21 页 · E064 · (35)

$$
p_{h,i}=\frac{h_{i}}{n_{s}}.
$$

[核对原图](assets/E064.png)

<a id="S186"></a>

**Source:** PDF 第 21 页 · S186

**Original:** The mean heavy-output probability over the $n_{c}$ circuits is

**中文:** 在 $n_c$ 条线路上取平均，重输出概率为

<a id="E065"></a>

**Source:** PDF 第 21 页 · E065 · (36)

$$
\overline{p}_{h}=\frac{1}{n_{c}}\sum_{i=1}^{n_{c}}p_{h,i}.
$$

[核对原图](assets/E065.png)

<a id="S187"></a>

**Source:** PDF 第 21 页 · S187

**Original:** Its standard error is estimated from the circuit-to-circuit sample standard deviation,

**中文:** 其标准误由线路间的样本标准差估计。

<a id="E066"></a>

**Source:** PDF 第 21 页 · E066 · (37)

$$
\operatorname{SE}(\overline{p}_{h})=\sqrt{\frac{1}{n_{c}(n_{c}-1)}\sum_{i=1}^{n_{c}}\left(p_{h,i}-\overline{p}_{h}\right)^{2}}.
$$

[核对原图](assets/E066.png)

<a id="S188"></a>

**Source:** PDF 第 21 页 · S188

**Original:** The device passes at circuit dimension $d$ when the approximate two-standard-deviation lower confidence bound exceeds $2/3$:

**中文:** 当近似的两倍标准差置信下界超过 $2/3$ 时，器件在维度 $d$ 通过。

<a id="E067"></a>

**Source:** PDF 第 21 页 · E067 · (38)

$$
\overline{p}_{h}-2\operatorname{SE}(\overline{p}_{h})>\frac{2}{3}.
$$

[核对原图](assets/E067.png)

<a id="S189"></a>

**Source:** PDF 第 21 页 · S189

**Original:** The quantum volume is reported as $2^{d}$, where $d$ is the largest circuit dimension that satisfies this success criterion. Here $n_{c}$ is the number of random circuits at dimension $d$, $n_{s}$ is the number of shots per circuit, $h_{i}$ is the number of heavy-output observations for circuit $i$, $p_{h,i}$ is the heavy-output probability of circuit $i$, $\overline{p}_{h}$ is the mean heavy-output probability, and $2\operatorname{SE}(\overline{p}_{h})$ is the approximate 95% lower-confidence margin.

**中文:** 量子体积记为 $2^d$，其中 $d$ 是满足该判据的最大线路维度。这里 $n_c$ 是维度 $d$ 的随机线路数，$n_s$ 是每条线路的采样次数，$h_i$ 是线路 $i$ 观测到重输出的次数，$p_{h,i}$ 是线路 $i$ 的重输出概率，$\overline p_h$ 是平均重输出概率，$2\operatorname{SE}(\overline p_h)$ 是近似 95% 的下置信裕量。

<a id="F018"></a>

##### 图 18

**Source:** PDF 第 22 页 · F018

**Placed near:** [PDF 第 21 页 · S189](#S189)

![Figure 18](assets/F018-1.png)

<a id="C018"></a>

**Original caption:** Figure 18: Quantum-volume benchmark of the simulated four-qubit Rydberg-atom register. Each marker is the heavy-output probability (HOP) of one random square circuit of width and depth four, evaluated from 200 shots per circuit; heavy outputs are the ideal bit strings whose simulated probabilities exceed the median. The solid line is the cumulative mean HOP over the 200 circuits, and the dashed line marks the $2/3$ pass threshold. The mean HOP reaches $83.1\%$, above the threshold, so the processor passes at dimension $d=4$, corresponding to a quantum volume of $2^{4}=16$.

**中文图注:** 图 18　仿真四比特里德伯原子寄存器的量子体积基准测试。每个标记是一个宽度和深度均为 4 的随机方形线路的重输出概率（HOP），根据每条线路 200 次采样计算。重输出指理想仿真概率超过中位数的比特串。实线为 200 条线路的累积平均 HOP，虚线为 $2/3$ 通过阈值。平均 HOP 达到 $83.1\%$，超过该阈值，因此处理器在维度 $d=4$ 时通过，对应量子体积 $2^4=16$。

<a id="N189"></a>

> ##### 解读｜从重输出到量子体积
>
> 中位数在每条线路的理想分布上分别计算。实验计数给出每条线路的重输出频率，再在随机线路层面估计均值和标准误。图 18 的 83.1% 与 $2/3$ 线需结合式 (38) 的下置信界判据理解。这里的 $QV=16$ 是仿真基准结果。

<a id="H062"></a>

## 附录 D 无反冲协议优化

**Source:** PDF 第 21 页 · H062

**Original:** Appendix D Recoil-free protocol optimization

<a id="S190"></a>

**Source:** PDF 第 21 页 · S190

**Original:** The quantum process fidelity is given by:

**中文:** 量子过程保真度为

<a id="E068"></a>

**Source:** PDF 第 21 页 · E068

$$
\begin{aligned}\langle\mathcal{F}\rangle & =\frac{1+n\sum_{k=0}^{3}\chi_{k}\left|\operatorname{Tr}\left(U_{\text{target}}^{\dagger}E_{k}\right)/n\right|^{2}}{1+n} \\ \approx\frac{1+n\chi_{0}\left|\operatorname{Tr}\left(U_{\text{target}}^{\dagger}E_{0}\right)/n\right|^{2}}{1+n}\end{aligned}
$$

[核对原图](assets/E068.png)

<a id="S191"></a>

**Source:** PDF 第 21 页 · S191

**Original:** where $n=2$ is the dimension of the qubit Hilbert space, $\chi_{k}$ are the elements of the process matrix, $E_{k}$ form an operator basis, and $U_{\text{target}}$ is the target unitary. The approximation assumes that most of the process is captured by the $k=0$ component. We proceed as follows:

**中文:** 其中 $n=2$ 为比特希尔伯特空间维数，$\chi_k$ 为过程矩阵的元素，$E_k$ 构成算符基，$U_{\text{target}}$ 为目标幺正算符。近似假定过程的大部分由 $k=0$ 分量描述。步骤如下。

<a id="S192"></a>

**Source:** PDF 第 22 页 · S192

**Original:** 1. Definition of the initial states

**中文:** 1. 定义初态

<a id="S193"></a>

**Source:** PDF 第 22 页 · S193

**Original:** 2. Evolution of the initial states through the quantum process

**中文:** 2. 通过量子过程演化初态

<a id="S194"></a>

**Source:** PDF 第 22 页 · S194

**Original:** 3. Calculation of the reduced density matrices

**中文:** 3. 计算约化密度矩阵

<a id="S195"></a>

**Source:** PDF 第 22 页 · S195

**Original:** 4. Averaging over the Boltzmann distribution

**中文:** 4. 对玻尔兹曼分布取平均

<a id="S196"></a>

**Source:** PDF 第 22 页 · S196

**Original:** 5. Calculation of the $\chi$ process matrix

**中文:** 5. 计算 $\chi$ 过程矩阵

<a id="S197"></a>

**Source:** PDF 第 22 页 · S197

**Original:** 6. Calculation of the Kraus operators

**中文:** 6. 计算 Kraus 算符

<a id="H063"></a>

### D.1 初态

**Source:** PDF 第 22 页 · H063

**Original:** D.1 Initial states

<a id="S198"></a>

**Source:** PDF 第 22 页 · S198

**Original:** The set of initial states is a tensor product between the qubit state and the motional state. In total, we have 4N initial states, where N is the Hilbert space dimension of the motional state.

**中文:** 初态集合由量子比特态与运动态的张量积构成。总计有 4N 个初态，其中 N 为运动态希尔伯特空间的维数。

<a id="E069"></a>

**Source:** PDF 第 22 页 · E069 · (39)

$$
\begin{aligned}\left|\psi_{1}\right\rangle(n)=|0\rangle|n\rangle \\ \left|\psi_{2}\right\rangle(n)=|1\rangle|n\rangle \\ \left|\psi_{3}\right\rangle(n)=|+\rangle|n\rangle=\frac{1}{\sqrt{2}}(|0\rangle+|1\rangle)|n\rangle \\ \left|\psi_{4}\right\rangle(n)=|-\rangle|n\rangle=\frac{1}{\sqrt{2}}(|0\rangle+i|1\rangle)|n\rangle\end{aligned}
$$

[核对原图](assets/E069.png)

<a id="H064"></a>

### D.2 初态经量子过程演化

**Source:** PDF 第 23 页 · H064

**Original:** D.2 Evolution of the initial states through the quantum process

<a id="S199"></a>

**Source:** PDF 第 23 页 · S199

**Original:** We solve the Schrödinger equation associated with the quantum process

**中文:** 求解与量子过程相关的薛定谔方程。

<a id="E070"></a>

**Source:** PDF 第 23 页 · E070

$$
\frac{\partial}{\partial t}\mathcal{U}(t)=-iH\mathcal{U}(t)
$$

[核对原图](assets/E070.png)

<a id="S200"></a>

**Source:** PDF 第 23 页 · S200

**Original:** where

**中文:** 其中

<a id="E071"></a>

**Source:** PDF 第 23 页 · E071

$$
\mathcal{U}(t)=\mathcal{T}e^{-i\int_{0}^{T}dtH(t)}
$$

[核对原图](assets/E071.png)

<a id="S201"></a>

**Source:** PDF 第 23 页 · S201

**Original:** with $\mathcal{T}$ denoting the time-ordering operator and propagate the previous defined initial states:

**中文:** 以 $\mathcal T$ 表示时间排序算符，并对之前定义的初态进行传播。

<a id="E072"></a>

**Source:** PDF 第 23 页 · E072

$$
\left|\psi_{f,i}\right\rangle(n)=\mathcal{U}(T)\left|\psi_{i}\right\rangle(n)
$$

[核对原图](assets/E072.png)

<a id="H065"></a>

### D.3 计算约化密度矩阵

**Source:** PDF 第 23 页 · H065

**Original:** D.3 Calculation of the reduced density matrices

<a id="S202"></a>

**Source:** PDF 第 23 页 · S202

**Original:** For each final state, we calculate the reduced density matrix, tracing out the motional state:

**中文:** 对每个末态，迹掉运动态以计算约化密度矩阵。

<a id="E073"></a>

**Source:** PDF 第 23 页 · E073

$$
\rho_{q,i}^{n}=T_{r_{n}}\left(\left|\psi_{f,i}^{n}\right\rangle\left\langle\psi_{f,i}^{n}\right|\right)
$$

[核对原图](assets/E073.png)

<a id="S203"></a>

**Source:** PDF 第 23 页 · S203

**Original:** where $\quad\left|\psi_{f,i}^{n}\right\rangle=\left|\psi_{f,i}\right\rangle(n)$.

**中文:** 其中 $\left|\psi_{f,i}^{n}\right\rangle=\left|\psi_{f,i}\right\rangle(n)$。

<a id="H066"></a>

### D.4 对玻尔兹曼分布取平均

**Source:** PDF 第 23 页 · H066

**Original:** D.4 Averaging over the Boltzmann distribution

<a id="S204"></a>

**Source:** PDF 第 23 页 · S204

**Original:** We calculate the mixed qubit state by averaging over the possible initial motional states, weighted according to their thermal populations.

**中文:** 根据热布居为各种可能的初始运动态加权，计算平均后的量子比特混合态。

<a id="E074"></a>

**Source:** PDF 第 23 页 · E074

$$
\rho_{q,i}=\sum_{n}p_{n}\rho_{q,i}^{n}
$$

[核对原图](assets/E074.png)

<a id="S205"></a>

**Source:** PDF 第 23 页 · S205

**Original:** where

**中文:** 其中

<a id="E075"></a>

**Source:** PDF 第 23 页 · E075

$$
p_{n}=\frac{e^{n\ln\left(1-p_{0}\right)}}{\sum_{k}e^{k\ln\left(1-p_{0}\right)}}
$$

[核对原图](assets/E075.png)

<a id="S206"></a>

**Source:** PDF 第 23 页 · S206

**Original:** are the weights defined by the Boltzmann distribution.

**中文:** 是由玻尔兹曼分布定义的权重。

<a id="H067"></a>

### D.5 计算 χ 过程矩阵

**Source:** PDF 第 23 页 · H067

**Original:** D.5 Calculation of the chi process matrix

<a id="S207"></a>

**Source:** PDF 第 23 页 · S207

**Original:** We calculate the following basis states for the quantum process tomography:

**中文:** 计算用于量子过程层析的下列基态。

<a id="E076"></a>

**Source:** PDF 第 23 页 · E076

$$
\begin{gathered}\rho_{1}^{\prime}=\rho_{q,1}\\
\rho_{4}^{\prime}=\rho_{q,2}\\
\rho_{2}^{\prime}=\rho_{q,3}-i\rho_{q,1}-\frac{(1-i)}{2}\left(\rho_{1}^{\prime}+\rho_{4}^{\prime}\right)\\
\rho_{3}^{\prime}=\rho_{q,3}+i\rho_{q,4}-\frac{(1+i)}{2}\left(\rho_{1}^{\prime}+\rho_{4}^{\prime}\right)\end{gathered}
$$

[核对原图](assets/E076.png)

<a id="S208"></a>

**Source:** PDF 第 23 页 · S208

**Original:** and the $\chi$ process matrix

**中文:** 以及 $\chi$ 过程矩阵

<a id="E077"></a>

**Source:** PDF 第 23 页 · E077

$$
\chi_{pm}=\Lambda\left[\begin{array}{ll}\rho_{1}^{\prime}&\rho_{2}^{\prime}\\
\rho_{3}^{\prime}&\rho_{4}^{\prime}\end{array}\right]
$$

[核对原图](assets/E077.png)

<a id="S209"></a>

**Source:** PDF 第 23 页 · S209

**Original:** where

**中文:** 其中

<a id="E078"></a>

**Source:** PDF 第 23 页 · E078

$$
\Lambda=\frac{1}{2}\left[\begin{array}{cc}\mathcal{I}_{2}&\sigma_{x}\\
\sigma_{x}&-\mathcal{I}_{2}\end{array}\right]
$$

[核对原图](assets/E078.png)

<a id="H068"></a>

### D.6 计算 Kraus 算符

**Source:** PDF 第 24 页 · H068

**Original:** D.6 Calculation of the Kraus operators

<a id="S210"></a>

**Source:** PDF 第 24 页 · S210

**Original:** To derive the Kraus operators, we diagonalize the chi process matrix:

**中文:** 为导出 Kraus 算符，对 $\chi$ 过程矩阵作对角化。

<a id="E079"></a>

**Source:** PDF 第 24 页 · E079

$$
\left(\chi_{pm}\right)_{rs}=\sum_{k,l}U_{rk}\chi_{k}\delta_{kl}U_{sl}^{*}
$$

[核对原图](assets/E079.png)

<a id="S211"></a>

**Source:** PDF 第 24 页 · S211

**Original:** Finally, the Kraus operators are defined as

**中文:** 最后定义 Kraus 算符。

<a id="E080"></a>

**Source:** PDF 第 24 页 · E080

$$
A_{i}=\sqrt{\chi_{i}}\sum_{j}U_{ji}\tilde{E}_{j}=\sqrt{\chi_{i}}E_{i}
$$

[核对原图](assets/E080.png)

<a id="S212"></a>

**Source:** PDF 第 24 页 · S212

**Original:** where

**中文:** 其中

<a id="E081"></a>

**Source:** PDF 第 24 页 · E081

$$
\begin{gathered}\tilde{E}_{0}=\mathcal{I}_{2}\\
\tilde{E}_{1}=\sigma_{x}\\
\tilde{E}_{2}=-i\sigma_{y}\\
\tilde{E}_{3}=\sigma_{z}\end{gathered}
$$

[核对原图](assets/E081.png)

<a id="H069"></a>

### D.7 量子过程层析小结

**Source:** PDF 第 24 页 · H069

**Original:** D.7 Summary of quantum process tomography

<a id="S213"></a>

**Source:** PDF 第 24 页 · S213

**Original:** We started from a set of initial states for the system (the qubit and motional states) and obtained a quantum process for only the qubit subspace. This is defined as follows:

**中文:** 从系统初态（量子比特态及运动态）的集合出发，得到仅作用在量子比特子空间的量子过程，定义如下。

<a id="E082"></a>

**Source:** PDF 第 24 页 · E082

$$
\mathcal{E}\left(\rho_{q}\right)=\sum_{i=0}^{3}A_{i}\rho_{q}A_{i}^{\dagger}
$$

[核对原图](assets/E082.png)

<a id="S214"></a>

**Source:** PDF 第 24 页 · S214

**Original:** where $\rho_{q}$ is an arbitrary qubit state, and $A_{i}$ satisfies the condition $\operatorname{Tr}\left(A_{i}^{\dagger}A_{j}\right)=\delta_{ij}$. We can rewrite the expression for the quantum process as

**中文:** 其中 $\rho_q$ 为任意量子比特态，$A_i$ 满足 $\operatorname{Tr}(A_i^\dagger A_j)=\delta_{ij}$。可将量子过程重写为

<a id="E083"></a>

**Source:** PDF 第 24 页 · E083

$$
\mathcal{E}\left(\rho_{q}\right)=\sum_{i=0}^{3}\chi_{i}E_{i}\rho_{q}E_{i}^{\dagger}
$$

[核对原图](assets/E083.png)

<a id="S215"></a>

**Source:** PDF 第 24 页 · S215

**Original:** where $\chi_{i}$ are the eigenvalues of the quantum process. They are ordered in decreasing order and sum to 1.

**中文:** 其中 $\chi_i$ 是量子过程的本征值，按降序排列且总和为 1。

<a id="S216"></a>

**Source:** PDF 第 24 页 · S216

**Original:** In the limit of the unitary process, the $0^{\text{th}}$ eigenvalue is equal to 1, and the $0^{\text{th}}$ Kraus operator is unitary. Physically, this means that the entire quantum process, including the qubit and motional state, leaves the two subsystems uncoupled at the final time, or, in other words, the system is no longer entangled.

**中文:** 在幺正过程的极限下，第 0 个本征值等于 1，第 0 个 Kraus 算符为幺正。从物理上说，包含量子比特和运动态的完整过程在末时刻使两个子系统不再耦合，亦即系统不再纠缠。

<a id="H070"></a>

## 附录 E 双比特门的相关不保真度

**Source:** PDF 第 24 页 · H070

**Original:** Appendix E Relevant infidelities for two-qubit gate

<a id="S217"></a>

**Source:** PDF 第 24 页 · S217

**Original:** Here, we define the infidelity for the two-qubit gate. First, we define the following set of labels and states:

**中文:** 这里定义双比特门的不保真度。先定义以下标签和状态。

<a id="S218"></a>

**Source:** PDF 第 24 页 · S218

**Original:** The set of the clock qubit state is defined as

**中文:** 钟量子比特态的集合定义为

<a id="E084"></a>

**Source:** PDF 第 24 页 · E084

$$
\vec{q}=[q_{1},q_{2}]\in\{[0,0],[1,0],[0,1],[1,1]\}.
$$

[核对原图](assets/E084.png)

<a id="S219"></a>

**Source:** PDF 第 24 页 · S219

**Original:** The Fock state for the $i^{\text{th}}$ motional state is

**中文:** 第 $i$ 个运动态的 Fock 态为

<a id="E085"></a>

**Source:** PDF 第 24 页 · E085

$$
\ket{n_i}=\{\ket{0},\ket{1},\cdots,\ket{N}\}\forall i\in\{1,2\}.
$$

[核对原图](assets/E085.png)

<a id="S220"></a>

**Source:** PDF 第 24 页 · S220

**Original:** For a given pair of qubit states $(q_{1},q_{2})$ and motional Fock states $(n_{1},n_{2})$, the initial state of the complete system is

**中文:** 给定一对比特态 $(q_1,q_2)$ 与运动 Fock 态 $(n_1,n_2)$，完整系统的初态为

<a id="E086"></a>

**Source:** PDF 第 24 页 · E086

$$
\left|\psi_{0}(q_{1},q_{2},n_{1},n_{2})\right\rangle=\ket{q_1}\ket{q_2}\ket{n_1}\ket{n_2}.
$$

[核对原图](assets/E086.png)

<a id="S221"></a>

**Source:** PDF 第 24 页 · S221

**Original:** The corresponding initial motional state is

**中文:** 相应的初始运动态为

<a id="E087"></a>

**Source:** PDF 第 24 页 · E087

$$
\ket{\psi_{0,\mathrm{ms}}(n_1,n_2)}=\ket{n_1}\ket{n_2}.
$$

[核对原图](assets/E087.png)

<a id="S222"></a>

**Source:** PDF 第 24 页 · S222

**Original:** After evolution under the propagator $U(T)$, the final state is

**中文:** 在传播算符 $U(T)$ 下演化后的末态为

<a id="E088"></a>

**Source:** PDF 第 24 页 · E088

$$
\left|\psi_{f}(q_{1},q_{2},n_{1},n_{2})\right\rangle=U(T)\left|\psi_{0}(q_{1},q_{2},n_{1},n_{2})\right\rangle.
$$

[核对原图](assets/E088.png)

<a id="S223"></a>

**Source:** PDF 第 24 页 · S223

**Original:** Tracing out the motional degrees of freedom gives the reduced qubit state

**中文:** 对运动自由度取偏迹，得到量子比特约化态。

<a id="E089"></a>

**Source:** PDF 第 24 页 · E089 · (40)

$$
\rho_{n_{1},n_{2}}(q_{1},q_{2})=\operatorname{Tr}_{\mathrm{motion}}\!\left[\ket{\psi_f(q_1,q_2,n_1,n_2)}\bra{\psi_f(q_1,q_2,n_1,n_2)}\right].
$$

[核对原图](assets/E089.png)

<a id="H071"></a>

### E.1 纠缠不保真度

**Source:** PDF 第 25 页 · H071

**Original:** E.1 Entanglement infidelity

<a id="S224"></a>

**Source:** PDF 第 25 页 · S224

**Original:** We can estimate the entanglement between the motional states and the qubits by the following fidelity

**中文:** 可用如下保真度估计运动态与量子比特间的纠缠。

<a id="N224"></a>

> ##### 解读｜附录 E 的空间标签
>
> 式 (40) 对运动取偏迹后得到内部态密度矩阵，E.1 却在它两侧使用运动态矢。按字面两者属于不同空间。若要计算运动返回初态的重叠，需要另行对内部自由度取偏迹，并确认度量是否能将运动激发与真正的纠缠区分开。泄漏项则在内部态空间内用计算子空间投影。

<a id="E090"></a>

**Source:** PDF 第 25 页 · E090

$$
j_{\text{ent }}\left(q_{1},q_{2},n_{1},n_{2}\right)=1-\sqrt{\left\langle\psi_{0,ms}\right|\rho_{n_{1},n_{2}}\left|\psi_{0,m_{s}}\right\rangle}
$$

[核对原图](assets/E090.png)

<a id="S225"></a>

**Source:** PDF 第 25 页 · S225

**Original:** Averaging over different motional level realizations with probabilities according to the boltzmann distribution we have

**中文:** 按玻尔兹曼分布的概率对不同运动能级实现取平均，得到

<a id="E091"></a>

**Source:** PDF 第 25 页 · E091

$$
J_{\text{ent}}=\sum_{n_{1},n_{2}}p_{n_{1}}p_{n_{2}}\left(\frac{j_{\text{ent }}\left(1,0,n_{1},n_{2}\right)}{2}+\frac{j_{\text{ent }}\left(1,1,n_{1},n_{2}\right)}{4}\right)
$$

[核对原图](assets/E091.png)

<a id="H072"></a>

### E.2 泄漏误差

**Source:** PDF 第 25 页 · H072

**Original:** E.2 Leakage error

<a id="S226"></a>

**Source:** PDF 第 25 页 · S226

**Original:** Leakage quantifies the population transferred outside the two-qubit computational subspace. Let $P_{\mathrm{comp}}$ denote the projector onto that subspace, and let $\rho_{\mathrm{int}}(q_{1},q_{2},n_{1},n_{2})$ be the final internal-state density matrix after tracing out the motional degrees of freedom. The leakage for a given initial state is then

**中文:** 泄漏量化转移至双比特计算子空间之外的布居。令 $P_{\mathrm{comp}}$ 为该子空间的投影算符，$\rho_{\mathrm{int}}(q_1,q_2,n_1,n_2)$ 为迹掉运动自由度后的内部态末态密度矩阵。给定初态的泄漏为

<a id="E092"></a>

**Source:** PDF 第 25 页 · E092

$$
j_{\text{leak }}\left(q_{1},q_{2},n_{1},n_{2}\right)=1-\operatorname{Tr}\!\left[P_{\mathrm{comp}}\,\rho_{\mathrm{int}}(q_{1},q_{2},n_{1},n_{2})\right].
$$

[核对原图](assets/E092.png)

<a id="S227"></a>

**Source:** PDF 第 25 页 · S227

**Original:** After averaging over the initial motional Fock states with their Boltzmann probabilities, the total leakage cost is

**中文:** 按玻尔兹曼概率对初始运动 Fock 态取平均，总泄漏代价为

<a id="E093"></a>

**Source:** PDF 第 25 页 · E093 · (41)

$$
J_{\text{leak }}=\sum_{n_{1},n_{2}}p_{n_{1}}p_{n_{2}}\left[\frac{j_{\text{leak }}(1,0,n_{1},n_{2})}{4}+\frac{j_{\text{leak }}(1,1,n_{1},n_{2})}{8}\right].
$$

[核对原图](assets/E093.png)

<a id="H073"></a>

### E.3 相位不保真度

**Source:** PDF 第 25 页 · H073

**Original:** E.3 Phase infidelity

<a id="S228"></a>

**Source:** PDF 第 25 页 · S228

**Original:** The infidelity for the phase difference can be estimated via

**中文:** 相位差的不保真度可由下式估计。

<a id="E094"></a>

**Source:** PDF 第 25 页 · E094

$$
j_{\text{phase }}\left(q_{1},q_{2},n_{1},n_{2}\right)=\operatorname{angle}\left(\left\langle\psi_{f}\mid\psi_{0}\right\rangle\right)
$$

[核对原图](assets/E094.png)

<a id="S229"></a>

**Source:** PDF 第 25 页 · S229

**Original:** Averaging over different motional level realizations with probabilities according to the Boltzmann distribution, we have

**中文:** 按玻尔兹曼分布的概率对不同运动能级实现取平均，得到

<a id="E095"></a>

**Source:** PDF 第 25 页 · E095 · (42)

$$
J_{\text{phase }}=\frac{3}{32}\sum_{n_{1},n_{2}}p_{n_{1}}p_{n_{2}}\left(\phi_{C}\left(n_{1},n_{2}\right)-\pi\right)^{2}
$$

[核对原图](assets/E095.png)

<a id="S230"></a>

**Source:** PDF 第 25 页 · S230

**Original:** with

**中文:** 其中

<a id="E096"></a>

**Source:** PDF 第 25 页 · E096

$$
\phi_{C}\left(n_{1},n_{2}\right)=j_{\text{phase }}\left(1,1,n_{1},n_{2}\right)-j_{\text{phase }}\left(1,0,n_{1},n_{2}\right)-j_{\text{phase }}\left(0,1,n_{1},n_{2}\right)
$$

[核对原图](assets/E096.png)

<a id="H074"></a>

## 附录 F Mølmer–Sørensen 门的最优参数

**Source:** PDF 第 25 页 · H074

**Original:** Appendix F Mølmer-Sørensen gate optimal parameters

<a id="S231"></a>

**Source:** PDF 第 25 页 · S231

**Original:** The Mølmer-Sørensen (MS) gate is denoted $\operatorname{MS}_{\varphi}(\theta)$, where the upright $\operatorname{MS}$ names the gate itself, the subscript $\varphi$ is the phase of the driving laser tones, and $\theta$ is the entangling angle accumulated during the gate. Its action is

**中文:** Mølmer–Sørensen（MS）门记为 $\operatorname{MS}_\varphi(\theta)$，其中正体 $\operatorname{MS}$ 为门的名称，下标 $\varphi$ 为驱动激光分量的相位，$\theta$ 为门期间累积的纠缠角。其作用为

<a id="E097"></a>

**Source:** PDF 第 25 页 · E097 · (43)

$$
\operatorname{MS}_{\varphi}(\theta)=\exp\left(-i\theta S_{\varphi}^{2}\right),
$$

[核对原图](assets/E097.png)

<a id="S232"></a>

**Source:** PDF 第 25 页 · S232

**Original:** where $S_{\varphi}$ is the same collective spin operator introduced in [Equation 17](#E041), expressed as

**中文:** 其中 $S_\varphi$ 是[式 (17)](#E041) 中引入的同一集体自旋算符，表示为

<a id="E098"></a>

**Source:** PDF 第 25 页 · E098 · (44)

$$
S_{\varphi}=S_{y}\cos(\varphi)+S_{x}\sin(\varphi).
$$

[核对原图](assets/E098.png)

<a id="S233"></a>

**Source:** PDF 第 25 页 · S233

**Original:** The gate is maximally entangling for $\theta=\pi/2$.

**中文:** 当 $\theta=\pi/2$ 时，门具有最大纠缠能力。

<a id="S234"></a>

**Source:** PDF 第 25 页 · S234

**Original:** Assuming a zero accumulated phase, i.e. $\Lambda(t)=0$, the evolution operator generated by the Hamiltonian of [Equation 17](#E041) can be integrated analytically as

**中文:** 假定累积相位为零，即 $\Lambda(t)=0$，则由[式 (17)](#E041) 的哈密顿量生成的演化算符可解析积分为

<a id="E099"></a>

**Source:** PDF 第 25 页 · E099 · (45)

$$
\hat{U}(t)=D\left[\gamma(t)S_{\varphi}\right]\exp\left[i\theta(t)S_{\varphi}^{2}\right],
$$

[核对原图](assets/E099.png)

<a id="S235"></a>

**Source:** PDF 第 25 页 · S235

**Original:** where $D[\alpha]=\exp\left(\alpha a^{\dagger}-\alpha^{*}a\right)$ is the displacement operator acting on the shared motional mode, and

**中文:** 其中 $D[\alpha]=\exp(\alpha a^\dagger-\alpha^*a)$ 是作用于共享运动模的位移算符，而

<a id="E100"></a>

**Source:** PDF 第 25 页 · E100 · (46)

$$
\gamma(t)=i\eta\int_{0}^{t}\Omega\left(t^{\prime}\right)e^{it^{\prime}\delta}\,dt^{\prime}
$$

[核对原图](assets/E100.png)

<a id="S236"></a>

**Source:** PDF 第 26 页 · S236

**Original:** is the (generally nonzero) spin-motion coupling accrued during the pulse, while

**中文:** 是脉冲期间累积的自旋–运动耦合（一般非零），而

<a id="E101"></a>

**Source:** PDF 第 26 页 · E101 · (47)

$$
\theta(t)=\eta^{2}\operatorname{Im}\int_{0}^{t}dt^{\prime}\int_{0}^{t^{\prime}}dt^{\prime\prime}\,\Omega\left(t^{\prime}\right)\Omega\left(t^{\prime\prime}\right)e^{-i\delta\left(t^{\prime\prime}-t^{\prime}\right)}
$$

[核对原图](assets/E101.png)

<a id="S237"></a>

**Source:** PDF 第 26 页 · S237

**Original:** is the accumulated entangling angle.

**中文:** 为累积纠缠角。

<a id="S238"></a>

**Source:** PDF 第 26 页 · S238

**Original:** A perfect MS gate requires the ions’ internal and motional states to be disentangled at the end of the gate, i.e. $\gamma(t_{g})=0$, together with a maximal entangling angle $\theta(t_{g})=\pi/2$. For a constant Rabi frequency $\Omega$, these two conditions are satisfied simultaneously by choosing the gate duration and detuning such that

**中文:** 完美的 MS 门要求门末端离子内部态与运动态解纠缠，即 $\gamma(t_g)=0$，且具有最大纠缠角 $\theta(t_g)=\pi/2$。拉比频率 $\Omega$ 恒定时，选择如下门时长和失谐可以同时满足两个条件。

<a id="E102"></a>

**Source:** PDF 第 26 页 · E102 · (48)

$$
\frac{(\eta\Omega)^{2}t_{g}}{\delta}=\frac{\pi}{2}
$$

[核对原图](assets/E102.png)

<a id="S239"></a>

**Source:** PDF 第 26 页 · S239

**Original:** and

**中文:** 以及

<a id="E103"></a>

**Source:** PDF 第 26 页 · E103 · (49)

$$
|\delta|=\frac{2\pi}{t_{g}}.
$$

[核对原图](assets/E103.png)

<a id="S240"></a>

**Source:** PDF 第 26 页 · S240

**Original:** [Equation 49](#E103) ensures that the motional trajectory in phase space closes exactly one loop over the gate duration, so that $\gamma(t_{g})=0$ regardless of the initial motional state, while [Equation 48](#E102) fixes the corresponding entangling angle to $\pi/2$. Using these analytically derived values as the experimental parameters therefore yields a maximally entangling gate between the two qubits.

**中文:** [式 (49)](#E103) 保证运动相空间轨迹在门时长内恰好闭合一圈，因此无论初始运动态为何，$\gamma(t_g)=0$；[式 (48)](#E102) 将相应纠缠角固定为 $\pi/2$。故采用这些解析推导值作为实验参数，得到在两个量子比特之间产生最大纠缠的门。

<a id="N240"></a>

> ##### 解读｜式 (46)–(49) 的两个闭合条件
>
> 方波时，积分给出 $\gamma(t)=\eta\Omega(e^{i\delta t}-1)/\delta$，所以 $|\delta|t_g=2\pi$ 使位移归零。在本文相位约定下，双积分给出 $\theta(t)=(\eta\Omega)^2(\delta t-\sin\delta t)/\delta^2$。一圈时只剩 $(\eta\Omega)^2t_g/\delta$，其符号随失谐变化。这里还假定 $\Lambda(t)=0$、共享单运动模、Lamb–Dicke 一阶和旋波近似。

<a id="H075"></a>

## 附录 G 贝叶斯校准的灵敏度分析

**Source:** PDF 第 26 页 · H075

**Original:** Appendix G Bayesian calibration sensitivity analysis

<a id="S241"></a>

**Source:** PDF 第 26 页 · S241

**Original:** We construct a digital twin of the trapped-ion experiment to analyze the system’s sensitivity. Using the digital twin, we investigate how the populations evolve across various ranges of the model parameters. This analysis enables us to quantify the experiment’s sensitivity to parameter miscalibrations, providing insights into the system’s robustness. Additionally, it informs decisions about which calibration protocols are most effective, guiding strategies to enhance convergence and optimize the parameter landscape.

**中文:** 我们构建囚禁离子实验的数字孪生来分析系统灵敏度，考察模型参数在多个范围内变化时的布居演化。由此量化实验对参数失准的敏感性，并了解系统的鲁棒性。分析也有助于判定哪些校准协议最有效，指导提高收敛性及优化参数空间的策略。

<a id="S242"></a>

**Source:** PDF 第 26 页 · S242

**Original:** [Figure 19](#F019) shows, for two candidate gate sequences, how the final-state population responds to a miscalibration of each control parameter $\Theta_{c}$: the center-line frequency $f_{cl}$ (panel a), the sideband detuning $f_{sb}$ (panel b), the relative gate phase $\phi$ (panel c), and the Rabi frequency $\Omega$ (panel d). Comparing the two curves in each panel reveals which sequence is more robust to that particular miscalibration, and thereby which calibration protocol should be used to correct it.

**中文:** [图 19](#F019) 给出两种候选门序列的末态布居对各控制参数 $\Theta_c$ 失准的响应，分别是中心线频率 $f_{cl}$（a）、边带失谐 $f_{sb}$（b）、门间相对相位 $\phi$（c）和拉比频率 $\Omega$（d）。对照各子图的两条曲线可见哪种序列对相应失准更鲁棒，从而判断应使用哪种协议来校准它。

<a id="F019"></a>

##### 图 19

**Source:** PDF 第 27 页 · F019

**Placed near:** [PDF 第 26 页 · S242](#S242)

![Figure 19 (a)](assets/F019-1.png)

![Figure 19 (b)](assets/F019-2.png)

![Figure 19 (c)](assets/F019-3.png)

![Figure 19 (d)](assets/F019-4.png)

<a id="C019"></a>

**Original caption:** (a) Sensitivity to the center-line frequency.  
(b) Sensitivity to the sideband detuning.  
(c) Sensitivity to the gate phase.  
(d) Sensitivity to the Rabi frequency.  
Figure 19: Population sensitivity of two candidate gate sequences, the two-pulse sequence $\mathrm{MS}_{0}\left(\frac{\pi}{2}\right)\mathrm{MS}_{\frac{\pi}{4}}\left(\frac{\pi}{2}\right)$ (dashed line) and the three-pulse sequence $\mathrm{MS}_{0}\left(\frac{\pi}{2}\right)\mathrm{MS}_{0}\left(\frac{\pi}{2}\right)\mathrm{MS}_{0}\left(\frac{\pi}{2}\right)$ (solid line), to miscalibration of each control parameter in $\Theta_{c}$.

**中文图注:** (a) 对中心线频率的灵敏度。  
(b) 对边带失谐的灵敏度。  
(c) 对门相位的灵敏度。  
(d) 对拉比频率的灵敏度。  
图 19　两种候选门序列的布居对 $\Theta_c$ 中各控制参数失准的灵敏度。虚线为双脉冲序列 $\mathrm{MS}_0(\pi/2)\mathrm{MS}_{\pi/4}(\pi/2)$，实线为三脉冲序列 $\mathrm{MS}_0(\pi/2)\mathrm{MS}_0(\pi/2)\mathrm{MS}_0(\pi/2)$。

<a id="S243"></a>

**Source:** PDF 第 26 页 · S243

**Original:** In [Figure 19](#F019)(c), the dashed two-pulse sequence is first-order insensitive to phase miscalibrations: the outcome probability has a local minimum at zero miscalibration, so the population barely changes for small phase errors, and its symmetry about zero also means the sign of the miscalibration cannot be determined from the population alone. The same sequence is, however, first-order sensitive to Rabi-frequency miscalibrations, as shown by the steep, antisymmetric response of the dashed curve in panel (d). For the solid three-pulse sequence, this pattern is reversed: it is first-order sensitive to phase miscalibrations but first-order insensitive to Rabi-frequency miscalibrations. In other words, a calibration protocol targeting the gate phase should use the three-pulse sequence, while one targeting the Rabi frequency should use the two-pulse sequence. The original text further associated this same trade-off with panels (a) and (b), stating that the qualitative sensitivity to the center-line frequency mirrors the sensitivity to phase, and the sensitivity to the sideband detuning mirrors the sensitivity to the Rabi frequency.

**中文:** 在[图 19(c)](#F019) 中，虚线所示的双脉冲序列对相位失准一阶不敏感。结果概率在零失准处有局部极小值，布居随小相位误差变化很小，且关于零对称，因此单凭布居不能判断失准的符号。该序列对拉比频率失准却一阶敏感，如 (d) 中陡峭且反对称的虚线所示。实线三脉冲序列的情况相反，对相位失准一阶敏感，对拉比频率失准一阶不敏感。因此，应以三脉冲序列校准门相位，用双脉冲序列校准拉比频率。原文还将这一取舍与 (a)、(b) 联系起来，称中心线频率的定性灵敏度与相位相似，而边带失谐的灵敏度与拉比频率相似。

<a id="N243"></a>

> ##### 解读｜用斜率读校准灵敏度
>
> 若观测布居 $p(\epsilon)$ 在零失准附近的一阶导数不为零，小偏差会产生带符号的线性响应。若 $p'(0)=0$ 且曲线近似偶对称，小偏差只能从较弱的二阶变化估计，方向也难以辨识。附录 G 的两条序列在相位和拉比频率上的相反响应提供了选择测量设置的依据。

<a id="glossary"></a>

## 术语对照

| English | 中文 |
| --- | --- |
| differentiable digital twin | 可微分数字孪生 |
| control stack / envelope | 控制栈 / 包络 |
| automatic differentiation (AD) | 自动微分 |
| quantum optimal control (QOC) | 量子最优控制 |
| motional mode / sideband | 运动模 / 边带 |
| Lamb–Dicke parameter | Lamb–Dicke 参数 |
| recoil-free gate | 无反冲门 |
| Rydberg blockade | 里德伯阻塞 |
| average gate fidelity | 平均门保真度 |
| quantum process tomography (QPT) | 量子过程层析 |
| light-shift gate (LS gate) | 光移门 |
| particle filter | 粒子滤波器 |
| randomized benchmarking (RB) | 随机基准测试 |
| quantum volume (QV) / heavy output | 量子体积 / 重输出 |
| state preparation and measurement (SPAM) | 态制备与测量 |

## 阅读提示

对照 [3.2.1 无反冲门](#H027) 与 [附录 D](#H062) 可追踪作者如何用约化过程矩阵构造优化目标。[3.3.1 的 MS 门](#H036) 和 [附录 F](#H074) 把相空间闭合与纠缠角联系起来。核对实验与仿真的范围时可比较 [图 6](#F006)、[图 8](#F008)、[图 12](#F012) 和 [图 16](#F016)。

详见 [翻译与校对备注](translation_notes.md) 和 [来源映射](source_map.json)。
