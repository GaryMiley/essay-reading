# 量子纠错：入门指南｜全文中英文对照与旁注

作者：Joschka Roffe；英国谢菲尔德大学物理与天文学系。

英文题名：*Quantum Error Correction: An Introductory Guide*。源版本：1907.11157v1，29 页。联系邮箱：j.roffe@sheffield.ac.uk。

[三栏阅读版](reader.html) · [详细解读](analysis.md) · [相关工作](related_work.md) · [翻译与校勘](translation_notes.md) · [原始 PDF](source.pdf)

本稿完整翻译论文正文与附录；公式以原图为准。**解释、推导和勘误均为阅读稿补充，不是原文。** 2019 年的实验和资源预测保留其历史语境。

## 页码索引

[p.1](#page1) · [p.2](#page2) · [p.3](#page3) · [p.4](#page4) · [p.5](#page5) · [p.6](#page6) · [p.7](#page7) · [p.8](#page8) · [p.9](#page9) · [p.10](#page10) · [p.11](#page11) · [p.12](#page12) · [p.13](#page13) · [p.14](#page14) · [p.15](#page15) · [p.16](#page16) · [p.17](#page17) · [p.18](#page18) · [p.19](#page19) · [p.20](#page20) · [p.21](#page21) · [p.22](#page22) · [p.23](#page23) · [p.24](#page24) · [p.25](#page25) · [p.26](#page26) · [p.27](#page27) · [p.28](#page28) · [p.29](#page29)


<a id="page1"></a>
## PDF 第 1 页

[查看原始页](assets/page01.png)


<a id="S001"></a>
**Source:** p.1 S001

**Original:** Quantum error correction protocols will play a central role in the realisation of quantum computing; the choice of error correction code will influence the full qu antum computing stack, from the layout of qubits at the physical level to gate compilation strategies at the software level. As such, familiarity with quantum coding is an essential prerequisite for the underst anding of current and future quantum computing architectures. In this review, we provide an introducto ry guide to the theory and implementation of quantum error correction codes. Where possible, fundament al concepts are described using the simplest examples of detection and correction codes, the working of w hich can be verified by hand. We outline the construction and operation of the surface code, the most widely pursued error correction protocol for experiment. Finally, we discuss issues that arise in the pra ctical implementation of the surface code and other quantum error correction codes. Keywords: Quantum computing; quantum error correction; stabilizer c odes; surface codes

**中文:** 量子纠错协议将在量子计算的实现中发挥核心作用；纠错码的选择会影响整个量子计算技术栈，从物理层的量子比特布局，到软件层的量子门编译策略。因此，熟悉量子编码是理解当前及未来量子计算架构的重要前提。本综述为量子纠错码的理论与实现提供入门指南。我们尽可能用最简单的检测码和纠错码解释基本概念，其工作原理可手工验证。我们介绍表面码的构造与运行方式；它是实验中最广泛探索的纠错协议。最后讨论表面码及其他量子纠错码在实际实现中出现的问题。关键词：量子计算；量子纠错；稳定子码；表面码。

**解释与解读:** 文章是教学综述，贡献在于组织知识和建立直觉，不能按“提出一种新码并超过基线”的原创算法论文来评价。


<a id="S002"></a>
**Source:** p.1 S002

**Original:** 1. Introduction In place of the bits in traditional computers, quantum compu ters work by controlling and manipulating quantum bits (qubits). Through the precise cont rol of quantum phenomena such as entanglement, it is in principle possible for such qubit-ba sed devices to outperform their classical counterparts. To this end, efficient quantum computing al gorithms have been developed with applications such as integer factorisation [1], search [2] , optimisation [3] and quantum chemistry [4].

**中文:** 1．引言。传统计算机使用比特，量子计算机则通过控制和操纵量子比特工作。精确控制纠缠等量子现象，原则上可以使量子设备超越经典设备。为此，人们已经提出用于整数分解 [1]、搜索 [2]、优化 [3] 和量子化学 [4] 等任务的高效量子算法。

**解释与解读:** 作者引用 [3] 实际是量子机器学习入门综述，“优化”在这里是概括性应用分类，不能视为已经证明所有优化问题都有量子加速。


<a id="S003"></a>
**Source:** p.1 S003

**Original:** There is currently no preferred qubit technology; a variety of physical systems are being explored for use as qubits, including photons [5,6], trapped ions [7– 10], superconducting circuits [11–13] and spins in semiconductors [14–16]. A shortcoming shared by al l of these approaches is that it is difficult to sufficiently isolate the qubits from the effects of ex ternal noise, meaning errors during quantum computation are inevitable. In contrast, bits in a c lassical computer are typically realised as the robust on/off states of transistor switches which are differentiated by bil lions of electrons. This provides classical bits with high error margins that ne ar-eradicate failures at the physical level. For quantum computers, where qubits are realised as f ragile quantum systems, there is no such security against errors. As such, any circuit-model qu antum computer based on current and future qubit technologies will require some sort of active e rror correction.

**中文:** 目前尚无公认首选的量子比特技术；正在探索的物理系统包括光子 [5,6]、囚禁离子 [7–10]、超导电路 [11–13] 和半导体自旋 [14–16]。这些路线共同的不足，是很难将量子比特与外部噪声充分隔离，因此计算中不可避免地出现错误。相比之下，经典比特通常由晶体管开关的稳健开／关状态实现，两种状态由数十亿个电子加以区分，因此具有很大的容错余量，几乎能在物理层消除失效。由脆弱量子系统实现的量子比特没有这种保障。因此，基于当前及未来量子比特技术的电路模型量子计算机，需要某种主动纠错。

**解释与解读:** 这是 2019 年的背景论述。“需要纠错”针对可靠、可扩展的长计算；短时噪声实验仍可在未完全纠错时运行。


<a id="S004"></a>
**Source:** p.1 S004

**Original:** Driven by the demands of high-performance communication ne tworks and the Internet, there is a well-developed theory of classical error correction [17– 19]. However, adapting existing classical methods for quantum error correction is not straightforwar d. Qubits are subject to the no-cloning theorem [20], meaning quantum information cannot be duplic ated in the same way as classical information. Furthermore, it is not possible to perform arb itrary measurements on a qubit register due to the problem of wavefunction collapse. It was initiall y feared that these constraints would pose an insurmountable challenge to the viability of quantu m computing. However, a breakthrough

**中文:** 高性能通信网络和互联网的需求，推动了成熟的经典纠错理论 [17–19]。但将经典方法迁移到量子领域并不直接：不可克隆定理 [20] 禁止像复制经典信息那样复制量子信息；波函数坍缩又使我们不能任意测量量子寄存器。人们一度担心，这些限制会给量子计算的可行性带来无法克服的障碍。然而，突破随后到来——

**解释与解读:** 本段接下一页。核心障碍不是“不能测量”，而是不能在纠错时泄露未知逻辑态的信息。


<a id="page2"></a>
## PDF 第 2 页

[查看原始页](assets/page02.png)


<a id="S005"></a>
**Source:** p.2 S005

**Original:** was reached in 1995 by Peter Shor with a paper proposing the fir st quantum error correction scheme [21]. Shor’s method demonstrated how quantum inform ation can be redundantly encoded by entangling it across an expanded system of qubits. Subseq uent results then demonstrated that extensions to this technique can in principle be used to arbi trarily suppress the quantum error rate, provided certain physical conditions on the qubits th emselves are met [22–26]. It was with these developments in quantum error correction that the fiel d of quantum computing moved from a theoretical curiosity to a practical possibility.

**中文:** 1995 年，Peter Shor 提出了第一种量子纠错方案 [21]。该方法表明，可以通过将量子信息纠缠到更多量子比特上，进行冗余编码。随后研究证明，只要物理量子比特满足一定条件，扩展这一技术原则上便能任意压低量子错误率 [22–26]。量子纠错的这些发展，使量子计算从理论上的奇想转变为具有实践可能性的方案。

**解释与解读:** “任意压低”受阈值、噪声局域性、资源可扩展性等假设约束，不表示有限设备能达到严格零错误。


<a id="S006"></a>
**Source:** p.2 S006

**Original:** Many reviews have been written covering quantum error corre ction and its associated subfields [27–33]. This work is intended as an introductory guide wher e we describe the essential concepts behind quantum error correction codes through the use of sim ple examples. The ultimate aim is to provide the reader with sufficient background to understand t he construction and operating principles behind the surface code, the most widely pursued erro r correction scheme for experimental implementation [34]. Crucially, our descriptions of the su rface code do not rely upon terminology from topology and homology, as is the case with many of the ori ginal sources. Whilst this review does not require prior knowledge of coding theory or error co rrection, we do assume an understanding of elementary quantum mechanics and the circuit mo del of quantum computing. The reader should be comfortable with quantum circuit notation , as seen for example in [35], and be familiar with standard gates such as the Hadamard gate ( H), the controlled-NOT gate ( CNOT) and measurement operations in the computational basis. A brief outline of these gates, as well as the conventions we adopt for labelling quantum states and opera tors, can be found in appendices A-C.

**中文:** 已有许多关于量子纠错及其子领域的综述 [27–33]。本文定位为入门指南，以简单例子解释量子纠错码的基本概念，最终使读者理解表面码的构造与工作原理；表面码是实验中最广泛探索的纠错方案 [34]。关键是，我们不用许多原始文献中的拓扑学和同调术语。本文不要求编码理论或纠错背景，但假定读者理解基础量子力学及量子计算电路模型，熟悉文献 [35] 一类的电路记号，以及 Hadamard 门 H、受控非门 CNOT 和计算基测量。附录 A–C 简述这些门及本文的态和算符记号。

**解释与解读:** 优点是门槛低；代价是对同调、最优解码和严格纠错条件的讨论不完整。阅读附录 A–D 可先统一记号。


<a id="S007"></a>
**Source:** p.2 S007

**Original:** In section 2, we begin by explaining the differences between bi ts and qubits, before describing the principal challenges in designing quantum error correc tion codes. Section 3 outlines how quantum information is redundantly encoded, and explains how er rors can be detected by performing projective measurements. In section 4, we introduce the sta bilizer framework which allows for the construction a large class of quantum error correction code s. Following this, the surface code is described in section 5. Finally, in section 6, we discuss som e of the practical issues that arise when considering the implementation of quantum error correctio n codes on realistic hardware.

**中文:** 第 2 节先解释比特与量子比特的区别，再说明设计量子纠错码的主要挑战。第 3 节介绍量子信息的冗余编码及利用投影测量检测错误。第 4 节引入能构造一大类量子纠错码的稳定子框架。第 5 节介绍表面码。第 6 节讨论在真实硬件上实现量子纠错码时遇到的实践问题。

**解释与解读:** 全篇路线：错误模型 → 码空间 → 综合征 → 稳定子 → 逻辑算符 → 表面码 → 容错。


<a id="S008"></a>
**Source:** p.2 S008

**Original:** 2. F rom classical to quantum error correction Classical information technologies employ binary encodin gs in which data is represented as sequences of bits takings values ‘0’ or ‘1’. The basic principl e behind error correction is that the number of bits used to encode a given amount of information is increased. The exact way in which this redundant encoding is achieved is specified by a set of instructions kno wn as an error correction code [18,19].

**中文:** 2．从经典纠错到量子纠错。经典信息技术使用二进制编码，以取值为 0 或 1 的比特序列表示数据。纠错的基本原理，是增加表示一定信息量所使用的比特数。具体怎样引入这种冗余，由一组称为纠错码的规则规定 [18,19]。

**解释与解读:** 冗余并非额外存一份可直接读出的量子态，而是把允许状态限制在更大空间的一个子空间。


<a id="S009"></a>
**Source:** p.2 S009

**Original:** The simplest example of an error correction code is the three -bit repetition code, the encoder for which duplicates each bit value 0 → 000 and 1 → 111. More formally, we can define the three-bit encoder as a mapping from a ‘raw’ binary alphabet B to a code alphabet C3 B = {0, 1} three− bit encoding − − − − − − − − − − − − →C3 = {000, 111}, (1) where the encoded bit-strings ‘000’ and ‘111’ are referred t o as the logical codewords of the code C3. As an example, consider the simple case where we wish to comm unicate a single-bit message ‘0’ to a recipient in a different location. Using the three bit e ncoding, the message that we would send would be the ‘000’ codeword.

**中文:** 最简单的纠错码是三比特重复码，编码器将 0 映为 000、1 映为 111。形式上，它把原始二进制字母表 B={0,1} 映到码字集合 C₃={000,111}〔式 (1)〕。编码后的 000、111 称为逻辑码字。例如，要给异地接收者发送单比特消息 0，采用三比特编码后发送的就是码字 000。

**解释与解读:** 这里是经典编码；下一节会解释为什么量子编码 α|0⟩+β|1⟩ 不能简单复制三份。


<a id="E1"></a>
**原版公式 (1)，p.2：**

![原版公式 (1)](assets/eq1.png)


<a id="S010"></a>
**Source:** p.2 S010

**Original:** Now, imagine that the message is subject to a single bit-flip e rror during transmission so that the bit-string the recipient receives is ‘010’. In this scen ario, the recipient will be able to infer that the intended codeword is ‘000’ via a majority vote. The same w ill be true for all cases where the codeword is subject to only a single error. However, if the co deword is subject to two bit-flip errors, the majority vote will lead to the incorrect codeword. The fin al scenario to consider is when all

**中文:** 假设传输中发生一次比特翻转，接收者得到 010，他可以通过多数表决推断原码字为 000。只发生一次错误时，这一结论总成立。但若发生两次翻转，多数表决会给出错误结果。最后一种情况，是三个比特全部翻转——

**解释与解读:** 纠错保证是最坏情形的保证；“两次错误必定不能正确恢复”是针对这里的多数表决规则。


<a id="page3"></a>
## PDF 第 3 页

[查看原始页](assets/page03.png)


<a id="S011"></a>
**Source:** p.3 S011

**Original:** three bits are flipped so that the codeword ‘000’ becomes ‘111 ’. In this case, the corrupted message is also a codeword: the recipient will therefore have no way o f knowing an error has occurred. The distance of a code is defined as the minimum number of errors that will ch ange one codeword to another in this way. We can relate the distance d of a code to the number of errors it can correct as follows d = 2t + 1. (2) where t is the number of errors the code can correct. It is clear that t he above equation is satisfied for the three-bit code where t = 1 and d = 3.

**中文:** 三个比特全部翻转时，000 变为 111，损坏后的消息本身也是合法码字，接收者因此无法知道发生过错误。码距定义为使一个码字变为另一个码字所需的最少错误数。码距 d 与可纠正错误数 t 的关系写为 d=2t+1〔式 (2)〕。三比特码满足 t=1、d=3。

**解释与解读:** 更一般的准确写法是 t=⌊(d−1)/2⌋，或保证纠正 t 个任意错误需 d≥2t+1。等号仅覆盖奇数距离的边界情况。


<a id="E2"></a>
**原版公式 (2)，p.3：**

![原版公式 (2)](assets/eq2.png)


<a id="S012"></a>
**Source:** p.3 S012

**Original:** In general, error correction codes are described in terms of the [ n, k, d] notation, where n is the total number of bits per codeword, k is the number of encoded bits (the length of the original bit-string) and d is the code distance. Under this notation, the three-bit rep etition code is labelled [3, 1, 3].

**中文:** 一般用 [n,k,d] 描述经典纠错码：n 为每个码字的总比特数，k 为被编码的信息比特数，即原始比特串长度，d 为码距。因此三比特重复码记为 [3,1,3]。

**解释与解读:** n 计入冗余，k 计入有效信息；码率为 k/n。


<a id="S013"></a>
**Source:** p.3 S013

**Original:** 2.1. From bits to qubits In place of bits in classical systems, the fundamental unit o f quantum information is the qubit. The general qubit state can be written as follows |ψ⟩ = α |0⟩ + β |1⟩ , (3) where α and β are complex numbers that satisfy the condition |α|2 + |β|2 = 1. Details regarding the notation we use to represent quantum states can be found i n appendix A. Qubits can encode information in a superposition of their basis states, meani ng quantum computers have access to a computational space that scales as 2 n where n is the total number of qubits [35]. It is by exploiting superposition, in combination with other quantum effects suc h as entanglement, that it is possible to construct algorithms that provide a quantum advantage [1 ,2]. However, if such algorithms are ever to be realised on current or future quantum hardware, it will be necessary for the qubits to be error corrected.

**中文:** 2.1．从比特到量子比特。量子信息的基本单位是量子比特，其一般态为 |ψ⟩=α|0⟩+β|1⟩〔式 (3)〕，其中 α、β 为复数，且 |α|²+|β|²=1。态的记号见附录 A。量子比特可处于基态的叠加，使 n 个量子比特的计算空间维数为 2ⁿ [35]。利用叠加以及纠缠等量子效应，可以构造具有量子优势的算法 [1,2]；但要在当前或未来硬件上实现这些算法，需要量子纠错。

**解释与解读:** 空间维数为 2ⁿ 不等于一次测量能读出 2ⁿ 个经典答案，也不自动意味着任意任务都有指数加速。


<a id="E3"></a>
**原版公式 (3)，p.3：**

![原版公式 (3)](assets/eq3.png)


<a id="S014"></a>
**Source:** p.3 S014

**Original:** 2.2. The digitisation of quantum errors In classical information, bits are either in the ‘0’ or ‘1’ st ate. Therefore, the only error-type to be considered is the bit-flip that takes 0 → 1 and vice-versa. In contrast, the general qubit state define d in equation (3) can assume a continuum of values between its b asis states. From the perspective of

**中文:** 2.2．量子错误的离散化。经典比特只能处于 0 或 1，因此只需考虑 0↔1 的比特翻转。相比之下，式 (3) 的量子比特态可在基态之间连续变化。从设计纠错码的角度，这意味着潜在错误有无穷多种——

**解释与解读:** “离散化”是纠错可行性的关键；它依赖错误算符空间的线性结构，而不是假设物理噪声原本就是随机 Pauli 翻转。


<a id="E3"></a>
**原版公式 (3)，p.3：**

![原版公式 (3)](assets/eq3.png)


<a id="page4"></a>
## PDF 第 4 页

[查看原始页](assets/page04.png)


<a id="S015"></a>
**Source:** p.4 S015

**Original:** developing error correction codes, this property is proble matic as it means the qubit is subject to an infinite number of errors. To illustrate this more clearly , it is useful to rewrite the general qubit state in terms of a geometric representation given by |ψ⟩ = cos θ 2 |0⟩ + eiφ sin θ 2 |1⟩ , (4) where the probability amplitudes maintain the condition th at |cos θ 2 |2 + |eiφ sin θ 2 |2 = 1. In this form, the qubit state corresponds to a point, specified by the angles θ and φ, on the surface of a so-called Bloch sphere. An example state in this representa tion is shown in figure 1.

**中文:** 为了更清楚地说明这一问题，可将一般量子比特态改写为几何形式：|ψ⟩=cos(θ/2)|0⟩+e^(iφ)sin(θ/2)|1⟩〔式 (4)〕，两项概率模平方之和仍为 1。该态对应 Bloch 球表面上由 θ、φ 指定的一点，如图 1。

**解释与解读:** 这里表示的是单量子比特纯态；一般混态位于 Bloch 球内部。


<a id="E4"></a>
**原版公式 (4)，p.4：**

![原版公式 (4)](assets/eq4.png)


<a id="F001"></a>
### 图 1｜Bloch 球

**Placed near:** S015  
**Source:** p.3 C001

![图 1｜Bloch 球](assets/f001.png)

<a id="C001"></a>
**Original caption:** Figure 1. In the geometric representation, the state of a qub it |ψ⟩ = cos θ 2 |0⟩ + eiφ sin θ 2 |1⟩ can be represented as a point on the surface of a Bloch sphere.

**中文图注:** 几何表示中，量子比特 |ψ⟩=cos(θ/2)|0⟩+e^(iφ)sin(θ/2)|1⟩ 对应 Bloch 球表面的一点。

**Reading note:** 看 θ 控制两基态振幅比例，φ 控制相对相位；纯态位于球面。


<a id="S016"></a>
**Source:** p.4 S016

**Original:** Qubit errors can occur by a variety of physical processes. Th e simplest case to examine are errors which cause the qubit to coherently rotate from one point on t he Bloch sphere to another. Such qubit errors could, for example, arise from systematic cont rol faults in the hardware with which the qubits are realised. Mathematically, coherent errors are d escribed by a unitary operation U (δθ, δφ) which evolves the qubit state as follows U (δθ, δφ) |ψ⟩ = cos θ + δθ 2 |0⟩ + ei(φ+δφ) sin θ + δθ 2 |1⟩ , (5) where θ + δθ and φ + δφ are the new coordinates on the Bloch sphere. From this, we see that qubits are susceptible to a continuum of coherent errors obtained b y varying the parameters δθ and δφ. It would therefore seem, at first glance, that quantum error c orrection protocols should have to be based on techniques from classical analogue computation fo r which the theory of error correction is not well developed. Luckily, however, it turns out that qu antum errors can be digitised so that the ability to correct for a finite set of errors is sufficient to correct for any error [36]. To see how this is possible, we first note that coherent noise processes are described by matrices that can be expanded terms of a Pauli basis. 1 For example, the Pauli basis for two-dimensional matrices i s given by 11 = ( 1 0 0 1 ) , X = ( 0 1 1 0 ) , Y = ( 0 − i i 0 ) , Z = ( 1 0 0 − 1 ) . (6)

**中文:** 量子比特错误可由多种物理过程产生。最简单的是使态在 Bloch 球上从一点相干旋转到另一点的错误，例如硬件系统性控制误差。数学上用幺正操作 U(δθ,δφ) 描述：态被写为 cos[(θ+δθ)/2]|0⟩+e^[i(φ+δφ)]sin[(θ+δθ)/2]|1⟩〔式 (5)〕。改变 δθ、δφ 可得到连续多种相干错误。乍看之下，量子纠错似乎要借助尚不成熟的经典模拟计算纠错技术。但量子错误可以离散化：纠正有限错误集，就足以纠正相应空间内任意错误 [36]。相干噪声矩阵可在 Pauli 基下展开。二维矩阵的一组基为 I=[[1,0],[0,1]]、X=[[0,1],[1,0]]、Y=[[0,−i],[i,0]]、Z=[[1,0],[0,−1]]〔式 (6)〕。脚注 1：Pauli 群的更详细定义与本文记号见附录 B。

**解释与解读:** 式 (5) 是对单个态坐标变化的示意。一般固定幺正变换对所有态的作用，并不能统一解释为与初始态无关的 θ、φ 常量平移。


<a id="E5"></a>
**原版公式 (5)，p.4：**

![原版公式 (5)](assets/eq5.png)


<a id="E6"></a>
**原版公式 (6)，p.4：**

![原版公式 (6)](assets/eq6.png)


<a id="S017"></a>
**Source:** p.4 S017

**Original:** The single-qubit coherent error process described in equat ion (5) can be expanded in the above basis as follows U (δθ, δφ) |ψ⟩ = αI 11 |ψ⟩ + αXX |ψ⟩ + αZ Z |ψ⟩ + αY Y |ψ⟩ (7) where αI,X,Y,Z are the expansion coefficients. By noting that the Pauli Y -matrix is equivalent (up to a phase) to the product XZ , this expression can be further simplified to U (δθ, δφ) |ψ⟩ = αI 11 |ψ⟩ + αXX |ψ⟩ + αZ Z |ψ⟩ + αXZ XZ |ψ⟩ . (8) The above expression shows that any coherent error process c an be decomposed into a sum from the Pauli set {11, X, Z, XZ}. In the following sections, we will see that the error correc tion process itself involves performing projective measurements that c ause the above superposition to collapse to a subset of its terms. As a result, a quantum error correcti on code with the ability to correct errors described the by the X- and Z-Pauli matrices will be able to correct any coherent error. This effect, referred to as the digitisation of the error, is cr ucial to the success of quantum error correction codes. 1For a more detailed definition of the Pauli group, and details of the Pauli notation used in this review, see appendix B.

**中文:** 式 (5) 的单比特相干错误可展开为 U|ψ⟩=α_I I|ψ⟩+α_X X|ψ⟩+α_Z Z|ψ⟩+α_Y Y|ψ⟩〔式 (7)〕。由于 Y 与 XZ 仅差一个相位，该式可改写为 α_I I|ψ⟩+α_X X|ψ⟩+α_Z Z|ψ⟩+α_XZ XZ|ψ⟩〔式 (8)〕。因此，任意相干错误均可表示为 {I,X,Z,XZ} 中算符的线性组合。后文将说明，纠错中的投影测量会将这种叠加投影到部分项上。能纠正所需 X、Z 及其组合作用的量子码，因而能纠正相应的相干错误。这种错误离散化对量子纠错的成功至关重要。

**解释与解读:** 必须同时覆盖所声明可纠正位置／权重范围内的 Pauli 基。只会纠正某些 X 和某些 Z，而不能纠正需要的组合，并不足以推出可纠正任意噪声。相同综合征的项也可能保留相干性。


<a id="E5"></a>
**原版公式 (5)，p.4：**

![原版公式 (5)](assets/eq5.png)


<a id="E7"></a>
**原版公式 (7)，p.4：**

![原版公式 (7)](assets/eq7.png)


<a id="E8"></a>
**原版公式 (8)，p.4：**

![原版公式 (8)](assets/eq8.png)


<a id="page5"></a>
## PDF 第 5 页

[查看原始页](assets/page05.png)


<a id="S018"></a>
**Source:** p.5 S018

**Original:** 2.3. Quantum error-types As a result of the digitisation of the error there are two fund amental quantum error-types that need to be accounted for by quantum codes. Pauli X-type errors can be thought of as quantum bit-flips that map X |0⟩ = |1⟩ and X |1⟩ = |0⟩. The action of an X-error on the general qubit state is X |ψ⟩ = αX |0⟩ + βX |1⟩ = α |1⟩ + β |0⟩ . (9) The second quantum error type, the Z-error, is often referred to as a phase-flip and has no classic al analogue. Phase-flips map the qubit basis states Z |0⟩ = |0⟩ and Z |1⟩ = − |1⟩, and therefore have the following action on the general qubit state Z |ψ⟩ = αZ |0⟩ + βZ |1⟩ = α |0⟩ − β |1⟩ . (10) So far, for simplicity, I have restricted discussion to cohe rent errors acting on single-qubits. However, the digitisation of the error result generalises to arbitra ry quantum error processes, including those that describe incoherent evolution of the quantum state as a result of the qubits’ interaction with their environment [36].

**中文:** 2.3．量子错误类型。离散化后，需要处理两种基本错误。Pauli X 错误是量子比特翻转，满足 X|0⟩=|1⟩、X|1⟩=|0⟩；因此 X|ψ⟩=α|1⟩+β|0⟩〔式 (9)〕。第二种是 Z 错误，即相位翻转，它没有经典对应物：Z|0⟩=|0⟩、Z|1⟩=−|1⟩，所以 Z|ψ⟩=α|0⟩−β|1⟩〔式 (10)〕。此前为简便，仅讨论作用于单比特的相干错误；但离散化结论可推广到任意量子错误过程，包括量子比特与环境相互作用引起的非相干演化 [36]。

**解释与解读:** 相位翻转改变相对相位，因此即使计算基测量概率未变，量子算法也可能已被破坏。一般噪声用 Kraus 算符展开即可接到纠错条件。


<a id="E9"></a>
**原版公式 (9)，p.5：**

![原版公式 (9)](assets/eq9.png)


<a id="E10"></a>
**原版公式 (10)，p.5：**

![原版公式 (10)](assets/eq10.png)


<a id="S019"></a>
**Source:** p.5 S019

**Original:** 2.4. The challenges of quantum error correction The digitisation of quantum errors means it is possible to re use certain techniques from classical coding theory in quantum error correction. However, there r emain a number of complications that prevent the straight-forward translation of classical cod es to quantum codes. The first complication is the no-cloning theorem for quantum states [20], which ass erts that it is not possible to construct a unitary operator Uclone which performs the following operation Uclone(|ψ⟩ ⊗ | 0⟩) → | ψ⟩ ⊗ | ψ⟩ , (11) where |ψ⟩ is the state to be cloned. In contrast, classical codes work u nder the assumption that data can be arbitrarily duplicated. For quantum coding, it i s therefore necessary to find alternative ways of adding redundancy to the system.

**中文:** 2.4．量子纠错的挑战。错误离散化使我们能够借用经典编码理论的一些技术，但仍存在障碍。首先，不可克隆定理 [20] 指出，不存在能对任意未知态完成 U_clone(|ψ⟩⊗|0⟩)→|ψ⟩⊗|ψ⟩ 的幺正算符〔式 (11)〕。经典码则假定可以任意复制数据。因此，量子编码必须用其他方式添加冗余。

**解释与解读:** α|00⟩+β|11⟩ 与 (α|0⟩+β|1⟩)⊗² 一般不同，前者只存一份逻辑量子信息。


<a id="E11"></a>
**原版公式 (11)，p.5：**

![原版公式 (11)](assets/eq11.png)


<a id="S020"></a>
**Source:** p.5 S020

**Original:** The second complication in quantum coding arises from the fa ct that qubits are susceptible to both bit-flips ( X-errors) and phase-flips ( Z-errors). Quantum error correction codes must therefore be designed with the ability to detect both error-types simu ltaneously. In contrast, in classical coding, only bit-flip errors need to be considered.

**中文:** 其次，量子比特同时受 X 比特翻转和 Z 相位翻转影响，因此量子码必须具有检测这两类错误的能力；经典码只需考虑比特翻转。

**解释与解读:** 对称噪声下两者都重要；若噪声有偏置，可有针对性地使用非对称码，但仍需明确保护范围。


<a id="S021"></a>
**Source:** p.5 S021

**Original:** The final complication specific to quantum error correction i s the problem of wavefunction collapse. In a classical system, it is possible to measure arbit rary properties of the bit register without risk of compromising the encoded information. For quantum c odes, however, any measurements of the qubits performed as part of the error correction procedu re must be carefully chosen so as not to cause the wavefunction to collapse and erase the encoded i nformation. In the next section, we will see how this is achieved through the use of a special type of projective measurement referred to as a stabilizer measurement [37].

**中文:** 最后一个量子特有的困难是波函数坍缩。经典系统可以测量寄存器的任意性质而不损坏数据；量子纠错中必须慎重选择测量，避免坍缩抹去编码信息。下一节将用称为稳定子测量 [37] 的特殊投影测量说明如何做到这一点。

**解释与解读:** 只测“是否违反约束”，不测 α、β 或逻辑 0/1，便能保留码空间内的叠加。


<a id="S022"></a>
**Source:** p.5 S022

**Original:** 3. Quantum redundancy & stabilizer measurement As outlined in the previous section, quantum error correcti on is complicated by the no-cloning theorem, wavefunction collapse and the existence of a uniqu ely quantum error-type, the phase-flip. So, faced with these challenges, how is redundancy added to a quantum system to allow errors to

**中文:** 3．量子冗余与稳定子测量。上一节指出，不可克隆、波函数坍缩以及相位翻转使量子纠错复杂化。面对这些挑战，怎样向量子系统加入冗余，以便实时检测错误？

**解释与解读:** 此问题在下一页用最小的两比特检测码回答。


<a id="page6"></a>
## PDF 第 6 页

[查看原始页](assets/page06.png)


<a id="S023"></a>
**Source:** p.6 S023

**Original:** be detected in real time? Classical repetition codes work by increasing the resources used to encode the data beyond the theoretical minimum. Analogously, in qu antum codes redundancy is added by expanding the Hilbert space in which the qubits are encoded [ 21]. To see how this is achieved in practice, we now describe the two-qubit code, a prototypica l quantum code designed to detect a single-bit flip error. The encode stage of the two-qubit code , acting on the general state |ψ⟩, has the following action |ψ⟩ = α |0⟩ + β |1⟩ two-qubit encoder − − − − − − − − − − − → |ψ⟩L = α |00⟩ + β |11⟩ = α |0⟩L + β |1⟩L , (12)

**中文:** 经典重复码使用超出表示数据所需最小值的资源；量子码类似地通过扩大编码所在的 Hilbert 空间增加冗余 [21]。现在考虑可检测单次比特翻转的两量子比特码。编码把 |ψ⟩=α|0⟩+β|1⟩ 映成 |ψ⟩_L=α|00⟩+β|11⟩=α|0⟩_L+β|1⟩_L〔式 (12)〕，其中 |0⟩_L=|00⟩、|1⟩_L=|11⟩。

**解释与解读:** 编码可以由输入控制、辅助比特作目标的 CNOT 实现。只有对基态才看起来像复制。


<a id="E12"></a>
**原版公式 (12)，p.6：**

![原版公式 (12)](assets/eq12.png)


<a id="F002"></a>
### 图 2｜两比特检测电路

**Placed near:** S023  
**Source:** p.6 C002

![图 2｜两比特检测电路](assets/f002.png)

<a id="C002"></a>
**Original caption:** Figure 2. Circuit diagram for the two qubit code. Encode stag e: the information contained in |ψ⟩1 is entangled with a redundancy qubit |0⟩2 to create a logical state |ψ⟩L. Error stage: during the error window (shown by the circuit e lement E), the two code qubits are potentially subject to bit-flip error s. Syndrome extraction stage: the Z1Z2 operator, controlled by the ancilla qubit A, is applied to the code qubits. The subsequent measurement o f the ancilla gives the code syndrome S.

**中文图注:** 编码阶段：|ψ⟩₁ 与冗余比特 |0⟩₂ 纠缠为 |ψ⟩_L。错误阶段：E 区域可能发生比特翻转。综合征提取：辅助比特 A 控制 Z₁Z₂ 操作；测量 A 得到综合征 S。

**Reading note:** H—受控 Z₁Z₂—H 把稳定子本征值映到辅助比特。


<a id="S024"></a>
**Source:** p.6 S024

**Original:** where after encoding the logical codewords are |0⟩L = |00⟩ and |1⟩L = |11⟩. Note that this does not correspond to cloning the state as |ψ⟩L = α |00⟩ + β |11⟩ ̸= |ψ⟩ ⊗ | ψ⟩ . (13)

**中文:** 注意，这不等于克隆，因为 α|00⟩+β|11⟩≠|ψ⟩⊗|ψ⟩〔式 (13)〕。

**解释与解读:** 展开右边会出现 α²|00⟩、αβ|01⟩、αβ|10⟩、β²|11⟩，与左边不同。


<a id="E13"></a>
**原版公式 (13)，p.6：**

![原版公式 (13)](assets/eq13.png)


<a id="S025"></a>
**Source:** p.6 S025

**Original:** The effect of the encoding operation is to distribute the quant um information in the initial state |ψ⟩ across the entangled two-party logical state |ψ⟩L. This introduces redundancy to the encoding that can be exploited for error detection. To understand exa ctly how this works, it is instructive to consider the computational Hilbert spaces before and after encoding. Prior to encoding, the single qubit is parametrised within a two-dimensional Hilbert spa ce |ψ⟩ ∈ H 2 = span {|0⟩ , |1⟩}. After encoding the logical qubit occupies a four-dimensional Hil bert space |ψ⟩ ∈ H 4 = span{|00⟩ , |01⟩ , |10⟩ , |11⟩}. (14)

**中文:** 编码把初始态中的量子信息分布到一个两方纠缠的逻辑态中，引入可供检测错误的冗余。编码前，单比特位于二维空间 H₂=span{|0⟩,|1⟩}。编码后，物理系统位于四维空间 H₄=span{|00⟩,|01⟩,|10⟩,|11⟩}〔式 (14)〕。

**解释与解读:** 物理 Hilbert 空间扩大了，但未知信息仍只有一个逻辑量子比特。


<a id="E14"></a>
**原版公式 (14)，p.6：**

![原版公式 (14)](assets/eq14.png)


<a id="S026"></a>
**Source:** p.6 S026

**Original:** More specifically the logical qubit is defined within a two-di mensional subspace of this expanded Hilbert space |ψ⟩L ∈ C = span{|00⟩ , |11⟩} ⊂ H 4, (15) where C is called the codespace. Now, imagine that the logical qubit is subject a bit-flip error on the first qubit resulting in the state X1 |ψ⟩L = α |10⟩ + β |01⟩ , (16)

**中文:** 更准确地说，逻辑量子比特处于扩大空间中的二维子空间 C=span{|00⟩,|11⟩}⊂H₄〔式 (15)〕，C 称为码空间。若第一个量子比特发生翻转，则 X₁|ψ⟩_L=α|10⟩+β|01⟩〔式 (16)〕。

**解释与解读:** 其余二维空间 span{|01⟩,|10⟩} 为检测错误提供了空间。


<a id="E15"></a>
**原版公式 (15)，p.6：**

![原版公式 (15)](assets/eq15.png)


<a id="E16"></a>
**原版公式 (16)，p.6：**

![原版公式 (16)](assets/eq16.png)


<a id="page7"></a>
## PDF 第 7 页

[查看原始页](assets/page07.png)


<a id="S027"></a>
**Source:** p.7 S027

**Original:** where X1 is a bit-flip error acting on the first qubit. The resultant sta te is rotated into a new subspace X1 |ψ⟩L ∈ F ⊂ H 4, (17) where we call F the error subspace. Notice that an X2-error will also rotate the logical state into the F subspace. If the logical state |ψ⟩L is uncorrupted, it occupies the codespace C, whereas if it has been subject to a single-qubit bit-flip, it occupies the e rror space F. As the C and F subspaces are mutually orthogonal, it is possible to distinguish whic h subspace the logical qubit occupies via a projective measurement without compromising the encoded quantum information. In the context of quantum coding, measurements of this type are called stab ilizer measurements.

**中文:** 这里 X₁ 表示作用于第一个量子比特的比特翻转。结果态被转入新的子空间 F⊂H₄〔式 (17)〕，称为错误子空间。X₂ 同样把逻辑态转入 F。未损坏的态位于 C，单次翻转后的态位于 F。因为 C 与 F 相互正交，我们能用投影测量区分它们，而不损坏编码信息。在量子编码中，这类测量称为稳定子测量。

**解释与解读:** 可测量“相同还是不同”：C 中两比特同值，F 中异值；测量不区分 00 与 11，所以不泄露逻辑态。


<a id="E17"></a>
**原版公式 (17)，p.7：**

![原版公式 (17)](assets/eq17.png)


<a id="S028"></a>
**Source:** p.7 S028

**Original:** For the purposes of differentiating between the codespace C and the error space F, a projective measurement of the form Z1Z2 is performed. The Z1Z2 operator yields a (+1) eigenvalue when applied to the logical state Z1Z2 |ψ⟩L = Z1Z2(α |00⟩ + β |11⟩) = (+1) |ψ⟩L . (18) The Z1Z2 operator is said to stabilize the logical qubit |ψ⟩L as it leaves it unchanged [28]. Conversely, the Z1Z2 operator projects the errored states, X1 |ψ⟩L and X2 |ψ⟩L, onto the ( − 1) eigenspace. Notice that for either outcome, the informatio n encoded in the α and β coefficients of the logical state remains undisturbed.

**中文:** 为了区分 C 与 F，执行 Z₁Z₂ 投影测量。Z₁Z₂|ψ⟩_L=Z₁Z₂(α|00⟩+β|11⟩)=(+1)|ψ⟩_L〔式 (18)〕，因此称 Z₁Z₂ 稳定该逻辑态 [28]。相反，X₁|ψ⟩_L 和 X₂|ψ⟩_L 属于 −1 本征空间。不论结果为何，α、β 中编码的信息都不受扰动。

**解释与解读:** “投影测量”读取的是本征值。写成投影算符更清楚：Π₀=(I+Z₁Z₂)/2，Π₁=(I−Z₁Z₂)/2。


<a id="E18"></a>
**原版公式 (18)，p.7：**

![原版公式 (18)](assets/eq18.png)


<a id="S029"></a>
**Source:** p.7 S029

**Original:** Figure 2 shows the circuit implementation of the two-qubit c ode. In the encode stage, a CNOT gate is used to entangle the |ψ⟩ state with a redundancy qubit to create the logical state |ψ⟩L. Following this, we assume the logical qubit is subject to a bit-flip erro r E, applied during the stage of the circuit labelled ‘E’. Following the error stage, an ancilla qubit |0⟩A is introduced to perform the measurement of the Z1Z2 stabilizer. The syndrome extraction stage of the circuit tr ansforms the quantum state as follows E |ψ⟩L |0⟩A syndrome extraction − − − − − − − − − − − − →1 2 (111112 + Z1Z2)E |ψ⟩L |0⟩A + 1 2 (111112 − Z1Z2)E |ψ⟩L |1⟩A , (19) where E is an error from the set {11, X1, X2, X1X2}. Now, consider the case where E = X1 so that the logical state occupies the error space E |ψ⟩L ∈ F . In this scenario, it can be seen that the first term in equation (19) goes to zero. The ancilla qubit is there fore measured deterministically as ‘1’. Considering the other error patterns, we see that if the logical state is in the codespace (i.e., if E = {11, X1X2}) then the ancilla is measured as ‘0’. Likewise, if the logica l state is in the error subspace (i.e., if E = {X1, X2}) then the ancilla is measured as ‘1’. The outcome of the ancil la qubit measurement is referred to as a syndrome, and tells us whether or not the logical state has

**中文:** 图 2 给出两比特码电路。编码阶段用 CNOT 将 |ψ⟩ 与冗余比特纠缠得到 |ψ⟩_L；随后在 E 区域引入比特翻转错误。再加入辅助比特 |0⟩_A 测量 Z₁Z₂。综合征提取的映射为 E|ψ⟩_L|0⟩_A→½(I+Z₁Z₂)E|ψ⟩_L|0⟩_A+½(I−Z₁Z₂)E|ψ⟩_L|1⟩_A〔式 (19)，I 为两比特恒等算符〕。E∈{I,X₁,X₂,X₁X₂}。若 E=X₁，第一项为零，辅助比特必测得 1；若 E=I 或 X₁X₂，则测得 0；若 E=X₁ 或 X₂，则测得 1。辅助比特测量结果称为综合征，它说明逻辑态是否出现该检测码能识别的错误。

**解释与解读:** 综合征为 0 也可能已经发生 X₁X₂ 逻辑错误。不能把“检查通过”等同于“信息正确”。


<a id="E19"></a>
**原版公式 (19)，p.7：**

![原版公式 (19)](assets/eq19.png)


<a id="T001"></a>
### 表 1｜两比特码综合征

**Placed near:** S029  
**Source:** p.7 C011

![表 1｜两比特码综合征](assets/t001.png)

<a id="C011"></a>
**Original caption:** Table 1. The syndrome table for the two-qubit code. The syndrome S is bit a string where each bit corresponds to the outcome of a stabilizer measurement.

**中文图注:** 每一位综合征对应一个稳定子测量结果。

**Reading note:** I→0；X₁→1；X₂→1；X₁X₂→0。两次翻转会漏检。


<a id="page8"></a>
## PDF 第 8 页

[查看原始页](assets/page08.png)


<a id="S030"></a>
**Source:** p.8 S030

**Original:** been subject to an error. The syndromes for all bit-flip error types in the two-qubit code are shown in table 1.

**中文:** 两比特码所有比特翻转错误的综合征见表 1。

**解释与解读:** 表 1 保留了双翻转漏检这一重要情况。


<a id="S031"></a>
**Source:** p.8 S031

**Original:** Up to this point, we have assumed that the error introduced by the circuit element labelled ‘E’ is deterministic. We now demonstrate how the two qubit code works under a more general probabilistic error of the type discussed in section 2.2. Fo r the purposes of this example, we will assume that each qubit in the two-qubit code is subject to a co herent error of the form E = αI 11 + αX X, (20) where |αI |2 + |αX |2 = 1. Here we see that |αX |2 = pX is the probability of an X-error occurring on the qubit. The probability of no-error occurring is therefo re equal to |αI |2 = 1 − pX. The combined action of the error operator E acting on both qubits is given by E = E1 ⊗ E 2 = α2 I 111112 + αI αX(X1 + X2) + α2 XX1X2. (21)

**中文:** 此前假设 E 是确定性错误。现在考虑第 2.2 节的更一般的概率性错误：设每个量子比特受 ℰ=α_I I+α_X X 作用〔式 (20)〕，满足 |α_I|²+|α_X|²=1。作者令 |α_X|²=p_X 表示 X 错误概率，|α_I|²=1−p_X 表示无错概率。两比特共同作用为 E=ℰ₁⊗ℰ₂=α_I²I₁I₂+α_Iα_X(X₁+X₂)+α_X²X₁X₂〔式 (21)〕。

**解释与解读:** 需谨慎：若 ℰ 真是相干幺正误差，仅模平方和为 1 还不够，还需 Re(α_I*α_X)=0。相干展开系数也不能无条件当成经典互斥事件概率。


<a id="E20"></a>
**原版公式 (20)，p.8：**

![原版公式 (20)](assets/eq20.png)


<a id="E21"></a>
**原版公式 (21)，p.8：**

![原版公式 (21)](assets/eq21.png)


<a id="S032"></a>
**Source:** p.8 S032

**Original:** With the above error operator E, the syndrome extraction stage in figure 2 stage transforms t he quantum state as follows E |ψ⟩L |0⟩A syndrome extraction − − − − − − − − − − − − →(α2 I 111112 + α2 XX1X2) |ψ⟩L |0⟩A + αI αX(X1 + X2) |ψ⟩L |1⟩A . (22) If the syndrome is measured as ‘0’, the state collapses to a su bset of its terms (α2 I 111112 + α2 XX1X2) √ |α2 I |2 + |α2 X|2 |ψ⟩L |0⟩A , (23) where the the denominator ensures normalisation. By calcul ating the square-norm in the first term in the above, we can calculate the probability pL that the logical state is subject to an error pL = ⏐ ⏐ ⏐ ⏐ ⏐ ⏐ α2 X √ |α2 I |2 + |α2 X |2 ⏐ ⏐ ⏐ ⏐ ⏐ ⏐ 2 = p2 x (1 − px)2 + p2 x ≈ p2 x (24) where the above approximation is made under the assumption t hat px is small. For the single qubit |ψ⟩, the probability of error is px when it is subject to the error operator E. For the logical qubit |ψ⟩L subject to the error operator E1 ⊗ E 2, the logical error rate is pL = p2 x. From this, we see that the two-qubit code suppresses the error rate relative to the un-encoded case.

**中文:** 在上述 E 下，综合征提取给出 (α_I²I₁I₂+α_X²X₁X₂)|ψ⟩_L|0⟩_A+α_Iα_X(X₁+X₂)|ψ⟩_L|1⟩_A〔式 (22)〕。若测得综合征 0，态投影到 (α_I²I₁I₂+α_X²X₁X₂)|ψ⟩_L|0⟩_A，作者以 √(|α_I²|²+|α_X²|²) 作归一化分母〔式 (23)〕。据此给出条件逻辑错误率 p_L=p_X²/[(1−p_X)²+p_X²]≈p_X²〔式 (24)，p_X 很小时〕。与单个未编码比特的 p_X 相比，作者据此说明两比特检测码能够抑制错误。

**解释与解读:** 这是全文最需限定的一处：式 (24) 严格对应独立随机 X 翻转、且仅保留综合征 0 的后选择模型。对任意相干输入，式 (23) 的范数通常含交叉项，不能直接据此定义同样的经典逻辑错误概率。后文“关键推导”给出正确区分。


<a id="E22"></a>
**原版公式 (22)，p.8：**

![原版公式 (22)](assets/eq22.png)


<a id="E23"></a>
**原版公式 (23)，p.8：**

![原版公式 (23)](assets/eq23.png)


<a id="E24"></a>
**原版公式 (24)，p.8：**

![原版公式 (24)](assets/eq24.png)


<a id="S033"></a>
**Source:** p.8 S033

**Original:** 3.1. The three-qubit error correction code The syndrome produced by the two-qubit code informs us of the presence of an error, but does not provide enough information to allow us to infer which qubit t he error occurred on. It is therefore a detection code. In order to create an error correction code with the ability to both detect and localise errors, multiple stabilizer measurements need to be performed.

**中文:** 3.1．三量子比特纠错码。两比特码的综合征只能告知存在错误，不能确定发生在哪一个比特上，因此是检测码。要既检测又定位错误，必须执行多个稳定子测量。

**解释与解读:** 检测失败后的重新尝试只适用于可重复制备的任务；不能要求把任意未知量子输入重新复制一份。


<a id="S034"></a>
**Source:** p.8 S034

**Original:** We now describe the three-qubit code, the natural extension of the two-qubit code in which the encoding operation distributes the quantum informatio n across an entangled three-party state to give a logical state of the form |ψ⟩L = α |000⟩ + β |111⟩. This logical state occupies an eightdimensional Hilbert space that can be partitioned into four two-dimensional subspaces as follows C = span{|000⟩ , |111⟩}, F1 = span{|100⟩ , |110⟩}, F2 = span{|010⟩ , |101⟩}, F3 = span{|001⟩ , |110⟩}, (25)

**中文:** 三比特码是其自然扩展，将信息分布到 |ψ⟩_L=α|000⟩+β|111⟩。八维物理空间可分为四个二维子空间：C=span{|000⟩,|111⟩}；F₁=span{|100⟩,|110⟩}；F₂=span{|010⟩,|101⟩}；F₃=span{|001⟩,|110⟩}〔式 (25)，此处按原文保留〕。

**解释与解读:** 原文式 (25) 的 F₁ 第二个态是笔误，应为 |011⟩。因为 X₁|111⟩=|011⟩；修正后四个子空间才互相正交并覆盖全部八个基态。


<a id="E25"></a>
**原版公式 (25)，p.8：**

![原版公式 (25)](assets/eq25.png)


<a id="page9"></a>
## PDF 第 9 页

[查看原始页](assets/page09.png)


<a id="S035"></a>
**Source:** p.9 S035

**Original:** where C is the logical code space, and F{1,2,3} are the logical error spaces. We see that each singlequbit error from the set E = {X1, X2, X3} will rotate the codespace to a unique error space so that Xi |ψ⟩L ∈ F i. In order to differentiate between these subspaces, we perfor m two stabilizer measurements Z1Z2 and Z2Z3 via the circuit shown in figure 3. The resultant syndrome tabl e for single-qubit errors is given in table 2. From this we see that each single-qubit error produces a unique two-bit syndrome S = s1s2, enabling us to choose a suitable recovery operation.

**中文:** C 为逻辑码空间，F₁、F₂、F₃ 为错误空间。每个单比特错误 E∈{X₁,X₂,X₃} 将 C 转到唯一的 F_i。按图 3 测量 Z₁Z₂ 和 Z₂Z₃，便能区分它们。表 2 给出综合征；每种单比特错误都有唯一的两位综合征 S=s₁s₂，因此可选择相应恢复操作。

**解释与解读:** 依次测 Z₁Z₂、Z₂Z₃：无错 00，X₁→10，X₂→11，X₃→01。双翻转与单翻转仍可能同综合征，保证成立需错误数不超出能力。


<a id="F003"></a>
### 图 3｜三比特重复码

**Placed near:** S035  
**Source:** p.9 C003

![图 3｜三比特重复码](assets/f003.png)

<a id="C003"></a>
**Original caption:** Figure 3. The circuit diagram of the three-qubit code. Encod e stage: The information contained in a single qubit |ψ⟩ is entangled with two redundancy qubits |0⟩2 and |0⟩3 to create a logical qubit |ψ⟩L. The stabilizers Z1Z2 and Z2Z3 are measured on the logical qubit via two operations controlled on t he ancilla qubits A1 and A2 respectively. The subsequent measurement of the ancilla qubits gives a two-bit syndrome S.

**中文图注:** 将单比特 |ψ⟩ 与两个冗余比特 |0⟩₂、|0⟩₃ 纠缠为逻辑态。辅助比特 A₁、A₂ 分别控制测量 Z₁Z₂、Z₂Z₃，读出后形成两位综合征。

**Reading note:** 与图 2 比较：多一次独立校验，便可定位单次 X 错误。


<a id="T002"></a>
### 表 2｜三比特码综合征

**Placed near:** S035  
**Source:** p.9 C012

![表 2｜三比特码综合征](assets/t002.png)

<a id="C012"></a>
**Original caption:** Table 2. The syndrome table for all bit-flip erros on the three qubit code. The syndrome S is a two-bit string formed by concatenating the results of the two stabilizer measurements.

**中文图注:** 三比特码所有比特翻转的综合征。两位结果按两个稳定子测量的顺序拼接。

**Reading note:** I→00；X₁→10；X₂→11；X₃→01；X₁X₂→01；X₂X₃→10；X₁X₃→11；X₁X₂X₃→00。


<a id="S036"></a>
**Source:** p.9 S036

**Original:** 3.2. Quantum code distance As is the case for classical codes, the distance of a quantum c ode is defined as the minimum size error that will go undetected. Alternatively, this minimum size error can be viewed as a logical Pauli operator that transforms one codeword state to anothe r. For the three-qubit code described in section 3.1, we see that the logical Pauli- X operator is given by ̄X = X1X2X3, so that ̄X |0⟩L = |1⟩L and ̄X |1⟩L = |0⟩L , (26) where |0⟩L = |000⟩ and |1⟩L = |111⟩ are the logical codewords for the three-qubit code. If it wer e the case that qubits were only susceptible to X-errors, then the three-qubit code would have distance d = 3. However, as qubits are also susceptible to phase-flip err ors, it is also necessary to consider the logical Pauli-Z operator ̄Z when determining the code distance. To do this, it is useful t o switch

**中文:** 3.2．量子码距。作者将量子码距描述为可漏检的最小错误大小，或把一个码字变为另一个码字的逻辑 Pauli 算符最小权重。三比特码的逻辑 X 为 X̄=X₁X₂X₃，满足 X̄|0⟩_L=|1⟩_L、X̄|1⟩_L=|0⟩_L〔式 (26)〕，其中 |0⟩_L=|000⟩、|1⟩_L=|111⟩。若仅存在 X 错误，距离为 3；但考虑相位翻转后，还必须检查逻辑 Z。为此需要从计算基转到共轭基——

**解释与解读:** 严格说，码距是作用非平凡、又不可由稳定子识别的最小 Pauli 权重；稳定子本身也不可检测，但无害，不能把它计入码距。


<a id="E26"></a>
**原版公式 (26)，p.9：**

![原版公式 (26)](assets/eq26.png)


<a id="page10"></a>
## PDF 第 10 页

[查看原始页](assets/page10.png)


<a id="S037"></a>
**Source:** p.10 S037

**Original:** from the computational basis, {|0⟩ , |1⟩}, to the conjugate basis, {|+⟩ , |−⟩}, where we define |+⟩ = 1√ 2 (|0⟩ + |1⟩) and |−⟩ = 1√ 2 (|0⟩ − | 1⟩). (27) A Z-error maps the conjugate basis states as follows Z |+⟩ = |−⟩ and Z |−⟩ = |+⟩. Now, encoding the conjugate basis states with the three-qubit code gives t he logical states |+⟩L = 1√ 2 (|000⟩ + |111⟩) and |−⟩L = 1√ 2 (|000⟩ − | 111⟩). (28) A weight-one logical Pauli-Z operator ̄Z = Z1 will transform Z |+⟩L = |−⟩L, meaning the code is unable to detect the presence of single-qubit Z-errors. As a result, the three-qubit code has a quantum distance d = 1. In the next section, we outline the construction of gener al stabilizer codes capable of detecting both X- and Z-errors.

**中文:** 从计算基 {|0⟩,|1⟩} 转到共轭基 {|+⟩,|−⟩}，其中 |+⟩=(|0⟩+|1⟩)/√2、|−⟩=(|0⟩−|1⟩)/√2〔式 (27)〕。Z 把 |+⟩ 与 |−⟩ 互换。编码后 |±⟩_L=(|000⟩±|111⟩)/√2〔式 (28)〕。权重为 1 的 Z̄=Z₁ 即可使 |+⟩_L→|−⟩_L，因此三比特码不能检测单比特 Z 错误，总量子码距 d=1。下一节介绍同时检测 X、Z 的一般稳定子码。

**解释与解读:** 所以这个量子重复码应理解为 [[3,1,1]]，并具有 X 方向距离 3。经典 [3,1,3] 的距离不能直接照搬。


<a id="E27"></a>
**原版公式 (27)，p.10：**

![原版公式 (27)](assets/eq27.png)


<a id="E28"></a>
**原版公式 (28)，p.10：**

![原版公式 (28)](assets/eq28.png)


<a id="S038"></a>
**Source:** p.10 S038

**Original:** 4. Stabilizer codes The three-qubit code works by de-localising the informatio n in a single-qubit across three qubits. The resultant logical state is then encoded in a two-dimensi onal subspace (the codespace) of the expanded Hilbert space. The three-qubit code is designed su ch that if an X-error occurs, the logical state is rotated to an orthogonal error space, an event that c an be detected via a sequence of two stabilizer measurements. This section describes how the pr ocedure to can be generalised to create [[n, k, d]] stabilizer codes, where n is the total number of qubits, k is the number of logical qubits and d is the code distance. Note the use of double brackets to differe ntiate quantum codes from classical codes which are labelled with single brackets.

**中文:** 4．稳定子码。三比特码把一个量子比特的信息离域分布到三个比特上，在扩大的 Hilbert 空间中选定二维码空间。X 错误将态转到正交错误空间，两个稳定子测量可检测这一变化。本节将其推广到 [[n,k,d]] 稳定子码：n 为总物理比特数，k 为逻辑比特数，d 为码距。双中括号用于区别经典码的单中括号。

**解释与解读:** 编码 k 个逻辑比特时码空间维数为 2ᵏ，物理空间维数为 2ⁿ。


<a id="S039"></a>
**Source:** p.10 S039

**Original:** The circuit in figure 4 shows the basic structure of an [[ n, k, d]] stabilizer code. A register of k data qubits, |ψ⟩D, is entangled with m = n − k redundancy qubits |0⟩R via an encoding operation to create a logical qubit |ψ⟩L. At this stage, the data previously stored solely in |ψ⟩D is distributed across the expanded Hilbert space. Errors can then be detected by pe rforming m stabilizer measurements Pi as shown to the right of figure 4.

**中文:** 图 4 展示一般结构：k 比特数据寄存器 |ψ⟩_D 与 m=n−k 个冗余比特 |0⟩_R 通过编码纠缠，得到逻辑态 |ψ⟩_L。原来只存在于数据寄存器中的信息被分布到更大的 Hilbert 空间；随后执行 m 个稳定子测量 P_i 检测错误。

**解释与解读:** m=n−k 指独立生成元的数目；实际硬件可以测量额外冗余校验。


<a id="F004"></a>
### 图 4｜一般稳定子码电路

**Placed near:** S039  
**Source:** p.10 C004

![图 4｜一般稳定子码电路](assets/f004.png)

<a id="C004"></a>
**Original caption:** Figure 4. Circuit illustrating the structure of an [[ n, k, d]] stabilizer code. A quantum data register |ψ⟩D = |ψ1ψ2...ψk⟩ is entangled with redundancy qubits |0⟩R = |0102...0n−k⟩ via an encoding operation to create a logical qubit |ψ⟩L. After encoding, a sequence of n − k stabilizer checks Pi are performed on the register, and each result copied to an an cilla qubit Ai. The subsequent measurement of the ancilla qubits provides an m-bit syndrome.

**中文图注:** k 比特数据寄存器 |ψ⟩_D 与 n−k 个冗余比特 |0⟩_R 经过编码形成逻辑态。之后执行 n−k 个稳定子 P_i 的测量，将各结果传给辅助比特 A_i，读出 m 位综合征。

**Reading note:** 图中斜线表示一束线路；数据和冗余共 n 个比特，测量辅助比特额外计数。


<a id="page11"></a>
## PDF 第 11 页

[查看原始页](assets/page11.png)


<a id="S040"></a>
**Source:** p.11 S040

**Original:** In the circuit in figure 4, each of the stabilizers is measured using the same syndrome extraction method that was used for the two-qubit code in figure 2. For eac h stabilizer Pi, the syndrome extraction circuit maps the logical state as follows E |ψ⟩L |0⟩Ai syndrome extraction − − − − − − − − − − − − →1 2 (11⊗ n + Pi)E |ψ⟩L |0⟩Ai + 1 2 (11⊗ n − Pi)E |ψ⟩L |1⟩Ai . (29) From the above, we see that if the stabilizer Pi commutes with an error E the measurement of ancilla qubit Ai returns ‘0’. If the stabilizer Pi anti-commutes with an error E the measurement returns ‘1’. The task of constructing a good code therefore i nvolves finding stabilizers that anticommute with the errors to be detected. In general, two Pauli operators will commute with one another if they intersect non-trivially on an even number of qubits, and anti-commute if otherwise. For specific examples of Pauli commutation relations, see ap pendix D.

**中文:** 图 4 对每个稳定子使用与图 2 相同的综合征提取：E|ψ⟩_L|0⟩_Ai→½(I^⊗n+P_i)E|ψ⟩_L|0⟩_Ai+½(I^⊗n−P_i)E|ψ⟩_L|1⟩_Ai〔式 (29)〕。若 P_i 与 Pauli 错误 E 对易，则测得 0；若反对易，则测得 1。构造好码需要找到能与目标错误反对易的稳定子。两个 Pauli 串若在偶数个位置发生非平凡交叠则对易，否则反对易，例见附录 D。

**解释与解读:** “非平凡交叠”指同一位置两个局域 Pauli 都非 I 且彼此不同。例如 X 与 X 的重叠不计入反对易次数。


<a id="E29"></a>
**原版公式 (29)，p.11：**

![原版公式 (29)](assets/eq29.png)


<a id="S041"></a>
**Source:** p.11 S041

**Original:** The results of the m stabilizer measurements are combined to give an m-bit syndrome. For a well designed code, the syndrome allows us to deduce the best recovery operation to restore the logical state to the codespace.

**中文:** m 个稳定子的结果组合为 m 位综合征。对于设计良好的码，可据此推断将逻辑态恢复到码空间的最佳操作。

**解释与解读:** 最佳恢复取决于噪声先验和目标；相同综合征一般对应多个候选错误。


<a id="S042"></a>
**Source:** p.11 S042

**Original:** 4.1. Properties of the code stabilizers The stabilizers Pi of an [[ n, k, d]] code must satisfy the following properties: (1) They must be Pauli-group elements, Pi ∈ G n. Here Gn is the Pauli Group over n-qubits (see appendix B for the definition of the Pauli Group). (2) They must stabilize all logical states |ψ⟩L of the code. This means that each Pi has the action Pi |ψ⟩L = (+1) for all possible values of |ψ⟩L. (3) All the stabilizers of a code must commute with one anothe r, so that [ Pi, Pj] = 0 for all i and j. This property is necessary so that the stabilizers can be me asured simultaneously (or in a way independent of their ordering) as depicted in figure 4. In the language of group theory, the stabilizers Pi of an [[ n, k, d]] code form an Abelian subgroup S of the Pauli Group. The stabilizer requirements listed abov e are incorporated into the definition of S as follows S = {Pi ∈ G n | Pi |ψ⟩L = (+1) |ψ⟩L ∀ | ψ⟩L ∧ [Pi, Pj] = 0 ∀ (i, j)}. (30)

**中文:** 4.1．稳定子的性质。[[n,k,d]] 码的稳定子 P_i 必须满足：(1) 属于 n 比特 Pauli 群 G_n；(2) 稳定所有逻辑态，即 P_i|ψ⟩_L=(+1)|ψ⟩_L；(3) 两两对易，[P_i,P_j]=0，因此测量顺序不会改变共同本征空间。用群论语言，稳定子组成 Pauli 群的 Abel 群子群 S。式 (30) 用“稳定全部码态且两两对易”来定义 S。

**解释与解读:** 还需 −I∉S，否则不可能有非零的共同 +1 本征态。原文性质 (2) 的等式漏写右侧态矢，本译文明确补足并在校勘表记录。


<a id="E30"></a>
**原版公式 (30)，p.11：**

![原版公式 (30)](assets/eq30.png)


<a id="S043"></a>
**Source:** p.11 S043

**Original:** An important point to note is that any product of the stabiliz ers PiPj will also be a stabilizer as PiPj |ψ⟩L = Pi(+1) |ψ⟩L = (+1) |ψ⟩L. Given this, it is import to ensure that the set of m = n − k stabilizers that are actually measured in the syndrome extr action process form a minimal set of the stabilizer group S = ⟨G1, G2, ..., Gm⟩ (31) In a minimal set it is not possible to obtain one stabilizer Gi as a product of any of the other elements Gj. As a simple example, consider the following set of stabiliz ers for the three-qubit code S = {Z1Z2, Z2Z3, Z1Z3}. This is not a minimal set, as it is possible to obtain the thir d stabilizer as a product of the first two. A possible minimal set is S = ⟨Z1Z2, Z2Z3⟩, which are the two stabilizers measured in the example in section 3.1.

**中文:** 稳定子的乘积仍是稳定子，因为 P_iP_j|ψ⟩_L=|ψ⟩_L。因此，实际测量的 m=n−k 个稳定子应构成生成群的最小独立集合 S=⟨G₁,…,G_m⟩〔式 (31)〕；任何一个 G_i 都不能由其余项的乘积得到。例如三比特码的 {Z₁Z₂,Z₂Z₃,Z₁Z₃} 并不独立，因为第三项是前两项之积；可选的最小生成集为 ⟨Z₁Z₂,Z₂Z₃⟩，这正是第 3.1 节测量的两个稳定子。

**解释与解读:** 每加入一个独立且相容的二值稳定子，允许空间维数减半，故 2ⁿ/2ᵐ=2ᵏ。


<a id="E31"></a>
**原版公式 (31)，p.11：**

![原版公式 (31)](assets/eq31.png)


<a id="S044"></a>
**Source:** p.11 S044

**Original:** 4.2. The logical operators of stabilizer codes An [[n, k, d]] stabilizer code has 2 k logical Pauli operators that allow for logical states to be m odified without having to decode then re-encode. For each logical qu bit i, there is a logical Pauli- X operator

**中文:** 4.2．稳定子码的逻辑算符。[[n,k,d]] 码有 2k 个独立的逻辑 Pauli 生成算符，使我们能够在不先解码再编码的情况下修改逻辑态。对每个逻辑比特 i，有逻辑 X̄_i 和 Z̄_i——

**解释与解读:** 2k 是生成元数目，完整逻辑 Pauli 群模相位有 4ᵏ 个元素，不是只有 2k 个元素。


<a id="page12"></a>
## PDF 第 12 页

[查看原始页](assets/page12.png)


<a id="S045"></a>
**Source:** p.12 S045

**Original:** ̄Xi and a logical Pauli- Z operator ̄Zi. Each pair of logical operators, ̄Xi and ̄Zi, satisfy the following properties (1) They commute with all the code stabilizers in S. (2) They anti-commute with one another, so that [ ̄Xi, ̄Zi]+ = ̄Xi ̄Zi + ̄Zi ̄Xi = 0 for all qubits i.

**中文:** 每对 X̄_i、Z̄_i 满足：(1) 与 S 中全部稳定子对易；(2) 同一逻辑比特的 X̄_i、Z̄_i 反对易，即 {X̄_i,Z̄_i}=0。

**解释与解读:** 还应满足不同逻辑比特之间相应算符对易，才能代表 k 个彼此独立的量子比特。


<a id="S046"></a>
**Source:** p.12 S046

**Original:** Any product of a logical operator ̄Li and stabilizer Pj will also be a logical operator. This is clear from the fact that the stabilizer maps the logical state onto its (+1) eigenspace. Any product ̄LiPj therefore has the following action on the logical state ̄LiPj |ψ⟩L = ̄Li |ψ⟩L.

**中文:** 逻辑算符 L̄_i 与稳定子 P_j 的乘积仍表示同一个逻辑作用，因为 P_j 对码态作用为 +1，所以 L̄_iP_j|ψ⟩_L=L̄_i|ψ⟩_L。

**解释与解读:** 等价逻辑算符形成陪集 L̄S；表面码中“可以挪动一条链而不改变逻辑作用”由此而来。


<a id="S047"></a>
**Source:** p.12 S047

**Original:** 4.3. Example: The [[4,2,2]] detection code The [[4 , 2, 2]] detection code is the smallest stabilizer code to offer pro tection against a quantum noise model in which the qubits are susceptible to both X- and Z-errors [38,39]. As such, it provides a useful demonstration of the structure and properties of a s tabilizer code.

**中文:** 4.3．例：[[4,2,2]] 检测码。该码是能够对同时存在 X 和 Z 错误的噪声模型提供检测保护的最小稳定子码 [38,39]，适合展示稳定子码的结构与性质。

**解释与解读:** 它编码两个逻辑比特，检测任意单比特 Pauli 错误，但不能对未知位置的任意单错进行确定性纠正。


<a id="S048"></a>
**Source:** p.12 S048

**Original:** An encoder for the [[4 , 2, 2]] code is shown in figure 5. A two-qubit register |ψ⟩1 |ψ⟩2 is entangled across four qubits to give the code state |ψ1ψ2⟩L. As there are two encoded logical qubits in the [[4, 2, 2]] code, its codespace is four-dimensional and is spanned b y C[[4,2,2]] = span          |00⟩L = 1 √ 2 (|0000⟩ + |1111⟩) |01⟩L = 1√ 2 (|0110⟩ + |1001⟩ , |10⟩L = 1√ 2 (|1010⟩ + |0101⟩) |11⟩L = 1√ 2 (|1100⟩ + |0011⟩)          . (32) The stabilizers of the above logical basis states are S[[4,2,2]] = ⟨X1X2X3X4, Z1Z2Z3Z4⟩. It is clear that these stabilizers commute with one another, as require d by the definition in equation (30). These stabilizers can be measured using the syndrome extrac tion circuit shown to the right of figure 5. From equation (29), we know that for a syndrome measuremen t to be non-zero, the error E has to anti-commute with the stabilizer being measured. Consid ering first the single-qubit X-errors (E = {X1, X2, X3, X4}), we see that they all anti-commute with the Z1Z2Z3Z4 stabilizer. Likewise, the single-qubit Z-errors (E = {Z1, Z2, Z3, Z4}) anti-commute with the X1X2X3X4 stabilizer. Any

**中文:** 图 5 的编码器把两比特输入 |ψ⟩₁|ψ⟩₂ 编到四个物理比特，得到编码两个逻辑比特的态 |ψ₁ψ₂⟩_L。四维码空间的一组基为：|00⟩_L=(|0000⟩+|1111⟩)/√2；|01⟩_L=(|0110⟩+|1001⟩)/√2；|10⟩_L=(|1010⟩+|0101⟩)/√2；|11⟩_L=(|1100⟩+|0011⟩)/√2〔式 (32)〕。稳定子为 S=⟨X₁X₂X₃X₄,Z₁Z₂Z₃Z₄⟩，二者对易。按图 5 提取综合征；由式 (29)，若错误与所测稳定子反对易，就会得到非零结果。所有单比特 X 错误均与 ZZZZ 反对易；所有单比特 Z 错误均与 XXXX 反对易。因此任意单比特错误——

**解释与解读:** 四个局域反对易产生 (−1)⁴=+1，所以 XXXX 与 ZZZZ 相容。Y 同时触发两类检查。


<a id="E32"></a>
**原版公式 (32)，p.12：**

![原版公式 (32)](assets/eq32.png)


<a id="F005"></a>
### 图 5｜[[4,2,2]] 检测码

**Placed near:** S048  
**Source:** p.12 C005

![图 5｜[[4,2,2]] 检测码](assets/f005.png)

<a id="C005"></a>
**Original caption:** Figure 5. Circuit diagram for the four-qubit code. Encode st age: the information contained in two-qubit register |ψ⟩1 |ψ⟩2 is distributed across two redundancy qubits, |0⟩3 and |0⟩4, to create a logical state |ψ1ψ2⟩L that encodes two qubits. Syndrome extraction stage: the code stabilizers, Z1Z2Z3Z4 and X1X2X3X4, are measured on the code qubits and results copied to the ancilla qubits. The subsequent measurement of the ancil la qubits provides a two-bit syndrome S that informs of the occurrence of an error.

**中文图注:** 两比特输入 |ψ⟩₁|ψ⟩₂ 与 |0⟩₃、|0⟩₄ 一起编码，形成存储两个逻辑比特的 |ψ₁ψ₂⟩_L。随后测 Z₁Z₂Z₃Z₄ 和 X₁X₂X₃X₄，将结果读出为两位综合征。

**Reading note:** 它识别错误类型，却不能确定发生位置；所以检测能力不等于纠错能力。


<a id="page13"></a>
## PDF 第 13 页

[查看原始页](assets/page13.png)


<a id="S049"></a>
**Source:** p.13 S049

**Original:** single-qubit error on the [[4 , 2, 2]] code will therefore trigger a non-zero syndrome. The syn drome table for all single-qubit errors in the [[4 , 2, 2]] code is shown in table 3. For completeness, table 3 also includes the syndromes for single-qubit Y -errors, which are equivalent to the simultaneous occurrence of an X- and Z-error.

**中文:** 任意单比特错误都会触发非零综合征，完整结果见表 3，其中还列出了等效于 X、Z 同时发生的 Y 错误。

**解释与解读:** 表 3 的位顺序按电路先 ZZZZ 后 XXXX：X→10，Z→01，Y→11。


<a id="T003"></a>
### 表 3｜[[4,2,2]] 单错综合征

**Placed near:** S049  
**Source:** p.13 C013

![表 3｜[[4,2,2]] 单错综合征](assets/t003.png)

<a id="C013"></a>
**Original caption:** Table 3. The syndrome table for the [[4 , 2, 2]] code for all single-qubit X-, Z- and Y -errors.

**中文图注:** [[4,2,2]] 码全部单比特 X、Z、Y 错误的综合征。

**Reading note:** i=1,2,3,4 时均有 X_i→10、Z_i→01、Y_i→11；无法仅凭综合征区分位置。


<a id="S050"></a>
**Source:** p.13 S050

**Original:** The [[4 , 2, 2]] code has Pauli- X and Pauli- Z logical operators for each of its encoded logical qubits. A possible choice of these logical operators is give n by L[[4,2,2]] =        ̄X1 = X1X3 ̄Z1 = Z1Z4 ̄X2 = X2X3 ̄Z2 = Z2Z4        . (33) Each logical operators commutes with the two stabilizers of the code so that [ Li, Pi] = 0 for all Li ∈ L [[4,2,2]] and Pi ∈ S . Furthermore, it can be checked that the requirement [ ̄Xi, ̄Zi ] + = 0 is satisfied for each pair of logical operators. The minimum wei ght logical operator in L[[4,2,2]] is two, which sets the code distance to d = 2. As the distance of the [[4 , 2, 2]] code is less than three, it is a detection code rather than a full correction code. In secti on 4.6, we introduce the Shor [[9 , 1, 3]] code as an example of a code capable of both detecting and corr ecting errors.

**中文:** 对两个编码比特，可选逻辑算符为 X̄₁=X₁X₃、Z̄₁=Z₁Z₄、X̄₂=X₂X₃、Z̄₂=Z₂Z₄〔式 (33)〕。它们与稳定子对易，每对 X̄_i、Z̄_i 反对易。最小非平凡逻辑算符权重为 2，因此 d=2。距离小于 3，所以它是检测码；第 4.6 节介绍可纠错的 Shor [[9,1,3]] 码。

**解释与解读:** 例如 X₁X₃ 与 Z₁Z₄ 仅在位置 1 非平凡交叠，因此反对易；与 ZZZZ 则交叠两次，故对易。


<a id="E33"></a>
**原版公式 (33)，p.13：**

![原版公式 (33)](assets/eq33.png)


<a id="S051"></a>
**Source:** p.13 S051

**Original:** 4.4. A general encoding circuit for stabilizer codes The quantum codes presented this review have included bespo ke encoding circuits to prepare the logical states. Special methods exist for constructing suc h circuits given a set of stabilizers [40,41]. In this section we describe a general method for preparing th e logical states of stabilizer code using the same circuits that are used for syndrome extraction.

**中文:** 4.4．稳定子码的一般编码电路。此前例子使用专门设计的编码电路，也可从稳定子出发用特定方法构造电路 [40,41]。这里介绍利用同一套综合征提取电路制备逻辑态的一般方法。

**解释与解读:** 投影进码空间与把任意未知 k 比特态完整编码，是两个不同任务；本节主要讨论码态制备。


<a id="S052"></a>
**Source:** p.13 S052

**Original:** The |0⟩L codeword of any [[ n, k, d]] stabilizer can be obtained via a projection onto the (+1) eigenspace of all of its stabilizers |0⟩L = 1 N ∏ Pi∈⟨S⟩ (11⊗ n + Pi) |0⊗ n⟩ , (34) where ⟨S⟩ is the minimal set of the code stabilizers and the 1 /N term is a factor that ensures normalisation. For example, the |00⟩L codeword of the four-qubit code defined in section 4.3 is given by |00⟩L = 1√ 2 (11⊗ 4 + X1X2X3X4)(11⊗ 4 + Z1Z2Z3Z4) |0000⟩ = 1√ 2 (|0000⟩ + |1111⟩). (35) The remaining codewords of the code can be obtained by applyi ng logical operators to the |0⟩L codeword.

**中文:** 作者写道，任意 [[n,k,d]] 稳定子码的 |0⟩_L 可由全零物理态投影到全部稳定子的 +1 本征空间得到：|0⟩_L=(1/N)∏(I^⊗n+P_i)|0⟩^⊗n〔式 (34)，乘积取独立生成元，1/N 为归一化因子〕。四比特码的例子给出 |00⟩_L=(|0000⟩+|1111⟩)/√2〔式 (35)〕；其余码字可用逻辑算符生成。

**解释与解读:** 一般码中还需选择逻辑 Z 本征值；全零态投影可能为零，也未必唯一指定目标逻辑零态。原式 (35) 左边投影乘积的归一化因子不对：若使用 (I+XXXX)(I+ZZZZ)，前因子应为 1/(2√2)，不是 1/√2。


<a id="E34"></a>
**原版公式 (34)，p.13：**

![原版公式 (34)](assets/eq34.png)


<a id="E35"></a>
**原版公式 (35)，p.13：**

![原版公式 (35)](assets/eq35.png)


<a id="page14"></a>
## PDF 第 14 页

[查看原始页](assets/page14.png)


<a id="S053"></a>
**Source:** p.14 S053

**Original:** The |0⟩L codeword of any stabilizer code can be prepared via the proje ction in equation (34) by applying the general syndrome extraction circuit (shown on the right-hand-side of figure 4) to a |0⟩⊗ n state. As an example, consider the case where we apply the syn drome extraction circuit to the state |0⟩⊗ 4 to prepare the |0⟩L codeword of the four-qubit code. The intermediary state immediately after the extraction of the X1X2X3X4 stabilizer is given by 1 2 (11⊗ 4 + X1X2X3X4) |0000⟩ |0⟩A + 1 2 (11⊗ 4 − X1X2X3X4) |0000⟩ |1⟩A . (36) When the ancilla is measured, the above state collapses to ei ther the (+1) or ( − 1) projection with equal probability. In the case where the ‘1’ syndrome is meas ured, a correction needs to be applied to transform the state back onto the (+1) eigenspace of the st abilizer. Repeating this procedure for the remaining stabilizers leads to the preparation of th e |0⟩L codeword.

**中文:** 作者进一步说明，可将图 4 的综合征提取作用于 |0⟩^⊗n，以实现式 (34) 的投影。以四比特码为例，测量 XXXX 前的联合态为 ½(I+XXXX)|0000⟩|0⟩_A+½(I−XXXX)|0000⟩|1⟩_A〔式 (36)〕。辅助比特以相同概率输出 0 或 1。若测得 1，需施加纠正使态回到 +1 本征空间；对其余稳定子重复操作便得到相应逻辑零码字。

**解释与解读:** 此四比特例子成立。若测得 XXXX=−1，可用 Z₁ 将其翻到 +1，同时不改变 ZZZZ 的本征值。


<a id="E36"></a>
**原版公式 (36)，p.14：**

![原版公式 (36)](assets/eq36.png)


<a id="S054"></a>
**Source:** p.14 S054

**Original:** 4.5. Quantum error correction with stabilizer codes As is the case for classical codes, the distance of a quantum c ode is related to the number of correctable errors t via the relation d = 2 t + 1. As a result, stabilizer codes with d ≥ 3 are error correction codes for which active recovery operation s can be applied. In contrast, detection protocols such as the [[4 , 2, 2]] code require a repeat-until-success approach.

**中文:** 4.5．用稳定子码进行量子纠错。作者沿用 d=2t+1 关联距离与可纠正错误数。因此 d≥3 可对单错进行主动恢复；[[4,2,2]] 等检测协议则采用失败后重新尝试的方法。

**解释与解读:** 普适表述仍是 t=⌊(d−1)/2⌋。距离 2 也可纠正一个已知位置的擦除，但不能保证纠正一个未知位置的任意 Pauli 错误。


<a id="S055"></a>
**Source:** p.14 S055

**Original:** Figure 6 shows the general error correction procedure for a s ingle cycle of an [[ n, k, d ≥ 3]] stabilizer code. The encoded logical state |ψ⟩L is subject to an error process described by the circuit-element E. Next, the code stabilizers are measured (using the syndrom e extraction method illustrated in figure 4), and the results copied to a register of m = n − k ancilla qubits |A⟩⊗ m. The ancilla qubits are then read out to give an m-bit syndrome S.

**中文:** 图 6 是 [[n,k,d≥3]] 稳定子码的一轮纠错。逻辑态 |ψ⟩_L 经错误过程 E 后，测量稳定子，将结果传给 m=n−k 个辅助比特，再读出为 m 位综合征 S。

**解释与解读:** 一轮包含噪声、测量、经典处理与恢复，实际设备中这些步骤本身都可能有错误。


<a id="F006"></a>
### 图 6｜主动恢复的一轮纠错

**Placed near:** S055  
**Source:** p.15 C006

![图 6｜主动恢复的一轮纠错](assets/f006.png)

<a id="C006"></a>
**Original caption:** Figure 6. The general procedure for active recovery in a quan tum error correction code. The logical qubit |ψ⟩L of an [[n, k, d]] stabilizer code is subject to an error process E. A generating set of stabilizers S are measured on the logical state to yield an m-bit syndrome S. This syndrome is processed by a decoder to determine the bes t recovery operation R to return the logical state to the codespace. After the recovery has be en applied, the output of the error correction cycle is RE |ψ⟩L. Double lines indicate classical information flow.

**中文图注:** 逻辑态经错误 E 后测量稳定子生成集，得到 m 位综合征 S；经典解码器由 S 决定恢复操作 R，输出 RE|ψ⟩_L。双线表示经典信息流。

**Reading note:** 解码是经典推断；恢复可以实际施加门，也可在适合时更新 Pauli frame。


<a id="S056"></a>
**Source:** p.14 S056

**Original:** The next step in the error correction procedure is referred t o as decoding, and involves processing the syndrome to determine the best unitary operation R to return the logical state to the codespace. After this recovery operation has been applied, the output o f the code-cycle is given by RE |ψ⟩L ∈ C[[n,k,d]]. The decoding step is a success if the combined action of RE on the code state is as follows RE |ψ⟩L = (+1) |ψ⟩L . (37) The above condition is trivially satisfied if R = E† so that RE = 11. However, this is not the only solution. Equation (37) is also satisfied for any produc t RE that is an element of the code stabilizer such that RE = P ∈ S . In section 4.6, we will see that the fact that the solution fo r R is not unique means it is possible to design degenerate quantum codes for which multiple errors can map to the same syndrome.

**中文:** 下一步称为解码：处理综合征，决定使态回到码空间的最佳幺正恢复操作 R。输出为 RE|ψ⟩_L∈C。若 RE|ψ⟩_L=(+1)|ψ⟩_L，则解码成功〔式 (37)〕。当 R=E†、RE=I 时显然成功；但只要 RE 是任意稳定子，也同样成功。第 4.6 节将说明，这种不唯一性允许构造多个错误共享综合征的简并码。

**解释与解读:** 恢复的是逻辑信息，不必逐一辨认真实的物理错误。全局相位没有物理影响，因此成功条件可适当放宽到整体相位。


<a id="E37"></a>
**原版公式 (37)，p.14：**

![原版公式 (37)](assets/eq37.png)


<a id="S057"></a>
**Source:** p.14 S057

**Original:** The decoding step fails if the recovery operation maps the co de state as follows RE |ψ⟩L = L |ψ⟩L , (38) where L is a logical operator of the code. In this case, the state is re turned to the codespace, but the recovery operation leads to a change in the encoded infor mation.

**中文:** 若 RE|ψ⟩_L=L|ψ⟩_L，其中 L 是非平凡逻辑算符，则解码失败〔式 (38)〕：态虽回到码空间，所存逻辑信息却改变了。

**解释与解读:** “码空间合法”只证明约束满足，并不能证明逻辑态正确。


<a id="E38"></a>
**原版公式 (38)，p.14：**

![原版公式 (38)](assets/eq38.png)


<a id="S058"></a>
**Source:** p.14 S058

**Original:** 4.6. Example: The Shor [[9,1,3]] code The Shor nine-qubit code was the first quantum error correcti on scheme to be proposed. It is an example of a distance-three degenerate code for which it is p ossible to apply a successful recovery operation for any single-qubit error [21]. We now outline ho w the Shor code can be constructed via a method known as code concatenation.

**中文:** 4.6．例：Shor [[9,1,3]] 码。Shor 九比特码是首个提出的量子纠错方案 [21]，也是距离为 3 的简并码，可成功恢复任意单比特错误。下面用码级联说明其构造。

**解释与解读:** 重点是“简并也能纠错”，不必要求每个可纠正物理错误都有唯一综合征。


<a id="page15"></a>
## PDF 第 15 页

[查看原始页](assets/page15.png)


<a id="S059"></a>
**Source:** p.15 S059

**Original:** Code concatenation involves embedding the output of one cod e into the input of another. In the construction of the Shor nine-qubit code, the two codes that are concatenated are the three-qubit code for bit-flips and the three-qubit code for phase-flips [3 2]. The three-qubit code for bit-flips C3b was described in section 3.1 and is defined as follows C3b = span{|0⟩3b = |000⟩ , |1⟩3b = |111⟩}, S3b = ⟨Z1Z2, Z2Z3⟩, (39) where S3b are the code stabilizers. Similarly, the three-qubit code f or phase-flips C3p is defined C3p = span{|0⟩3p = |+ + +⟩ , |1⟩3p = |− − −⟩} , S3p = ⟨X1X2, X2X3⟩, (40)

**中文:** 码级联把一个码的输出嵌入另一个码的输入。Shor 码级联了三比特比特翻转码与三比特相位翻转码 [32]。前者 C₃b=span{|000⟩,|111⟩}，S₃b=⟨Z₁Z₂,Z₂Z₃⟩〔式 (39)〕；后者 C₃p=span{|+++⟩,|−−−⟩}，S₃p=⟨X₁X₂,X₂X₃⟩〔式 (40)〕。

**解释与解读:** 相位翻转码是在 X 基下的重复码，与比特翻转码互补。


<a id="E39"></a>
**原版公式 (39)，p.15：**

![原版公式 (39)](assets/eq39.png)


<a id="E40"></a>
**原版公式 (40)，p.15：**

![原版公式 (40)](assets/eq40.png)


<a id="S060"></a>
**Source:** p.15 S060

**Original:** To construct the nine-qubit code, the bit-flip code is embedd ed into the codewords of the phase-flip code. This concatenation maps the |0⟩3p codeword of the phase-flip code to a nine-qubit codeword |0⟩9 as follows |0⟩3p = |+ + +⟩ concatenation− − − − − − − − → |0⟩9 = |+⟩3b |+⟩3b |+⟩3b , (41) where |+⟩3b = 1√ 2 (|000⟩ + |111⟩) is a logical state of the bit-flip code. Similarly, the conca tenation maps the |1⟩3p codeword of the phase-flip code to |1⟩3p = |− − −⟩ concatenation− − − − − − − − → |1⟩9 = |−⟩3b |−⟩3b |−⟩3b , (42) where |−⟩3b = 1√ 2 (|000⟩ − |111⟩). The code defined by the codewords |0⟩9 and |1⟩9 is the nine-qubit Shor code with paramaters [[9 , 1, 3]]. Rewriting the right-hand-sides of Equations 41 and 42 i n the computational basis, we get the following codespace for the Shor code C[[9,1,3]] = span      |0⟩9 = 1 √ 8 (|000⟩ + |111⟩)(|000⟩ + |111⟩)(|000⟩ + |111⟩) |1⟩9 = 1√ 8 (|000⟩ − |111⟩)(|000⟩ − |111⟩)(|000⟩ − | 111⟩)      . (43) The stabilizers of the above code are given by S[[9,3,3]] = ⟨Z1Z2, Z2Z3, Z4Z5, Z5Z6, Z7Z8, Z8Z9, X1X2X3X4X5X6, X4X5X6X7X8X9⟩. (44)

**中文:** 将比特翻转码嵌入相位翻转码的每个码字分量：|0⟩₃p=|+++⟩→|0⟩₉=|+⟩₃b|+⟩₃b|+⟩₃b〔式 (41)〕，其中 |+⟩₃b=(|000⟩+|111⟩)/√2；类似地 |1⟩₃p=|−−−⟩→|1⟩₉=|−⟩₃b|−⟩₃b|−⟩₃b〔式 (42)〕，其中 |−⟩₃b=(|000⟩−|111⟩)/√2。因此码空间由 |0⟩₉=∏₍三个块₎(|000⟩+|111⟩)/√8 和 |1⟩₉=∏₍三个块₎(|000⟩−|111⟩)/√8 张成〔式 (43)〕。稳定子为 ⟨Z₁Z₂,Z₂Z₃,Z₄Z₅,Z₅Z₆,Z₇Z₈,Z₈Z₉,X₁X₂X₃X₄X₅X₆,X₄X₅X₆X₇X₈X₉⟩〔式 (44)〕。

**解释与解读:** 式 (44) 的原文下标误写为 [[9,3,3]]，应为 [[9,1,3]]：9 个物理比特、8 个独立校验，故 k=1。


<a id="E41"></a>
**原版公式 (41)，p.15：**

![原版公式 (41)](assets/eq41.png)


<a id="E42"></a>
**原版公式 (42)，p.15：**

![原版公式 (42)](assets/eq42.png)


<a id="E43"></a>
**原版公式 (43)，p.15：**

![原版公式 (43)](assets/eq43.png)


<a id="E44"></a>
**原版公式 (44)，p.15：**

![原版公式 (44)](assets/eq44.png)


<a id="page16"></a>
## PDF 第 16 页

[查看原始页](assets/page16.png)


<a id="S061"></a>
**Source:** p.16 S061

**Original:** The first six terms are the stabilizers of the bit-flip codes in the three-blocks of the code. The final two stabilizers derive from the stabilizers of the phase-fli p code.

**中文:** 前六个稳定子来自三个块中的比特翻转码，最后两个来自相位翻转码。

**解释与解读:** 八个稳定子既能定位块内 X 错误，又能识别哪一块出现相位错误。


<a id="S062"></a>
**Source:** p.16 S062

**Original:** Table 4 shows the syndromes for all single-qubit errors in th e nine-qubit code. Each of the Xerrors produce unique syndromes. In contrast, Z-errors that occur in the same block of the code have the same syndrome. Fortunately, this degeneracy in the code syndromes does not reduce the code distance. To see why this is the case, consider the singl e-qubit errors Z1 and Z2, both of which map to the syndrome ‘00000010’. The decoder therefore has in sufficient information to differentiate between the two errors, and will output the same recovery ope ration for either. For the purposes of this example, we will assume that the recovery operation t he decoder outputs is R = Z1. For the case where the error is E = Z1, the recovery operation trivially restores the logical sta te as RE |ψ⟩9 = Z1Z1 |ψ⟩9 = |ψ⟩9. In the event where E = Z2, the recovery operation still restores the logical state as RE = Z1Z2 is in the stabilizer of C[[9,1,3]], and therefore acts on the logical state as follows Z1Z2 |ψ⟩9 = |ψ⟩9. The same arguments can be applied to the remaining degenera te errors of the code. As a result, the nine-qubit code has the ability t o correct all single-qubit errors and has distance d = 3.

**中文:** 表 4 给出九比特码单比特错误的综合征。每个 X 错误都有唯一综合征，但同一块内的 Z 错误具有相同综合征。这种简并不降低码距。例如 Z₁、Z₂ 都对应 00000010，解码器无法分辨二者，设均选择 R=Z₁。若 E=Z₁，则 RE=I，恢复成功；若 E=Z₂，则 RE=Z₁Z₂∈S，对码态作用仍为恒等。其余简并错误同理。因此九比特码能纠正所有单比特错误，距离为 3。

**解释与解读:** Y=iXZ 的综合征是相应 X、Z 综合征按位异或，也在单比特可纠正集合中。


<a id="T004"></a>
### 表 4｜Shor 码单错综合征

**Placed near:** S062  
**Source:** p.16 C014

![表 4｜Shor 码单错综合征](assets/t004.png)

<a id="C014"></a>
**Original caption:** Table 4. The syndrome table for single-qubit X- and Z-errors on the nine-qubit code. The nine-qubit code is a degenerate code, as certain Z-errors share the same syndrome.

**中文图注:** 九比特码单比特 X 与 Z 错误综合征。某些 Z 错误共享综合征，因此该码是简并码。

**Reading note:** X₁…X₉：10000000、11000000、01000000、00100000、00110000、00010000、00001000、00001100、00000100。Z₁…Z₃：00000010；Z₄…Z₆：00000011；Z₇…Z₉：00000001。


<a id="S063"></a>
**Source:** p.16 S063

**Original:** 5. The surface code The challenge in creating quantum error correction codes li es in finding commuting sets of stabilizers that enable errors to be detected without disturbing the encoded information. Finding such sets is non-trivial, and special code constructions are req uired to find stabilizers with the desired properties. In section 4.6 we saw how a code can be constructe d by concatenating two smaller codes. Other constructions include methods for repurposing class ical codes to obtain commuting stabilizer checks [42–45]. In this section, we outline a construction k nown as the surface code [46,47].

**中文:** 5．表面码。设计量子纠错码的挑战在于找到一组相互对易的稳定子，使其能检测错误又不扰动逻辑信息。这需要特殊构造。第 4.6 节给出级联法；还有从经典码构造相容稳定子的方案 [42–45]。本节介绍表面码 [46,47]。

**解释与解读:** CSS 构造要求二元校验矩阵满足 H_X H_Zᵀ=0，正是对易条件的矩阵版本。


<a id="S064"></a>
**Source:** p.16 S064

**Original:** The realisation of a surface code logical qubit is key goal fo r many quantum computing hardware efforts [48–52]. Surface codes belong to a broader family of so -called topological codes [53]. The general design principle behind topological codes is that t he code is built up by ‘patching’ together repeated elements. We will see that this modular approach en sures that the surface code can be straight-forwardly scaled in size whilst ensuring stabi lizer commutativity. In terms of actual implementation, the specific advantage of surface code for c urrent hardware platforms is that it requires only nearest-neighbour interactions. This is adv antageous as many quantum computing platforms are unable to perform high-fidelity long-range in teractions between qubits.

**中文:** 实现表面码逻辑比特是许多硬件研究的主要目标 [48–52]。表面码属于拓扑码家族 [53]，基本思想是把重复单元拼接起来。这种模块化方式便于扩大规模，同时保证稳定子对易。对实际硬件而言，关键优势是只需最近邻相互作用，因为许多平台难以实现高保真的远距离量子比特操作。

**解释与解读:** 这是硬件匹配优势：局域校验与二维耦合自然相容。代价是单逻辑比特面积随距离平方增长。


<a id="page17"></a>
## PDF 第 17 页

[查看原始页](assets/page17.png)


<a id="S065"></a>
**Source:** p.17 S065

**Original:** 5.1. The surface code four-cycle For surface codes it is beneficial to adopt a pictorial repres entation of the code qubits in place of the circuit notation we have used up to this point. Figure 7a s hows a surface code four-cycle, the fundamental building block around which surface codes are c onstructed. The circles in figure 7a represent the code qubits and the squares the ancilla qubits . The red edges represent controlled- X gates, each controlled on an ancilla qubit A and acting on a data qubit D. Likewise, the blue edges represent controlled- Z operations, each controlled by an an ancilla qubit and actin g on a data qubit. These controlled operations are the gates with w hich the stabilizers of the four-cycle are measured. Ancilla qubit A1 connects to data qubits D1 and D2 via red edges, and therefore measures the stabilizer XD1XD2. Likewise, ancilla qubit A2 measures the stabilizer ZD1ZD2. For comparison, the four-cycle is shown in quantum circuit nota tion in figure 7b.

**中文:** 5.1．表面码四环。描述表面码时，用图形代替电路更方便。图 7a 是基本四环：圆为数据比特，方为辅助比特；红边为辅助比特控制的数据比特 X 门，蓝边对应受控 Z。A₁ 通过红边连接 D₁、D₂，因此测 X_D₁X_D₂；A₂ 测 Z_D₁Z_D₂。图 7b 给出等价电路。

**解释与解读:** 这里是含两个数据节点、两个校验节点的四边环；不等同于“用四个数据比特编码一个逻辑比特”。


<a id="F007"></a>
### 图 7｜表面码四环

**Placed near:** S065  
**Source:** p.17 C007

![图 7｜表面码四环](assets/f007.png)

<a id="C007"></a>
**Original caption:** Figure 7. The surface code four-cycle. (a) Pictorial repres entation. The code qubits, D1 and D2, are represented by the circular nodes. The ancilla qubits, A1 and A2, are represented by the square nodes. The red and blue edges d epict controlled- X and controlled- Z operations controlled on the ancilla qubits and acting on th e code qubits. (b) An equivalent surface code four-cycle in circuit notation.

**中文图注:** (a) 圆为数据比特 D₁、D₂，方为辅助比特 A₁、A₂。红边为受控 X，蓝边为受控 Z，均由辅助比特控制并作用于数据比特。(b) 等价电路。

**Reading note:** XX 与 ZZ 两个独立稳定子把两个数据比特固定为一个 Bell 态，没有逻辑自由度。


<a id="S066"></a>
**Source:** p.17 S066

**Original:** The stabilizers of the four-cycle, XD1XD2 and ZD1ZD2, commute with one another as they intersect non-trivially on an even number of code qubits. Th is can easily be verified by inspection of figure 7b.

**中文:** 四环的 XX 与 ZZ 稳定子在偶数个数据比特上非平凡交叠，因此对易，可直接检查图 7b 验证。

**解释与解读:** 共享两个位置，每处交换贡献一个负号，乘起来为正。


<a id="S067"></a>
**Source:** p.17 S067

**Original:** The |0⟩L codeword of the four-cycle can be prepared by setting the ini tial state of the code qubits to |D1D2⟩ = |00⟩, and following the general encoding procedure outlined in s ection 4.4. However, as the four-cycle has two code qubits n = 2 and two stabilizers m = 2, the number of logical qubits it encodes is equal to k = n − m = 0. As a result, the four-cycle is not in itself a useful code. However, we will see that working detection and correction c odes can be formed by tiling together multiple four-cycles to form square lattices.

**中文:** 从 |D₁D₂⟩=|00⟩ 出发，按第 4.4 节投影可制备该四环的码态。不过它有 n=2 个数据比特、m=2 个独立稳定子，所以 k=n−m=0，并不编码逻辑比特。将多个四环平铺成方格后，才可形成有用的检测码和纠错码。

**解释与解读:** XX=ZZ=+1 选出唯一 Bell 态 (|00⟩+|11⟩)/√2。原文称其 |0⟩_L 只是宽松说法，因为根本没有逻辑自由度。


<a id="S068"></a>
**Source:** p.17 S068

**Original:** 5.2. The [[5, 1, 2]] surface code Figure 8a shows the five-qubit surface code formed by tiling t ogether four four-cycles in a square lattice [54]. By inspecting which data qubits each ancilla q ubit connects to, the stabilizers of the code in figure 8 can be read off to give S[[5,1,2]] = ⟨XD1XD2XD3, Z D1ZD3ZD4, Z D2ZD3ZD5, X D3XD4XD5⟩. (45) The first term in the above is the stabilizer measured by ancil la qubit A1, the second by ancilla A2 etc. The stabilizers in S[[5,1,2]] commute with one another, as the X- and Z-type stabilizers all intersect on an even number of code qubits. From figure 8, we se e that there are five code qubits and four stabilizers meaning the code encodes one logical qu bit.

**中文:** 5.2．[[5,1,2]] 表面码。图 8a 将四个四环拼为方格 [54]。从辅助比特与数据比特的连接可读出 S=⟨X_D₁X_D₂X_D₃,Z_D₁Z_D₃Z_D₄,Z_D₂Z_D₃Z_D₅,X_D₃X_D₄X_D₅⟩〔式 (45)〕。四项依次由 A₁、A₂、A₃、A₄ 测量。X、Z 稳定子的非平凡交叠均为偶数，因此两两对易；五个数据比特、四个独立稳定子编码一个逻辑比特。

**解释与解读:** 这里的 n=5 不包括四个测量辅助比特。一次并行提取电路若全使用这些辅助比特，共用 9 个物理比特。


<a id="E45"></a>
**原版公式 (45)，p.17：**

![原版公式 (45)](assets/eq45.png)


<a id="F008"></a>
### 图 8｜五比特表面码及检测

**Placed near:** S068  
**Source:** p.18 C008

![图 8｜五比特表面码及检测](assets/f008.png)

<a id="C008"></a>
**Original caption:** Figure 8. (a) The [[5 , 1, 2]] surface code formed by tiling together four four-cycles in a square lattice. (b) Examples of error detection in the [[5 , 1, 2]] surface code. The ZD1 error on qubit D1 anti-commutes with the stabilizer measured by ancilla qubit A1. The A1 qubit is coloured red to indicate it will measured as a ‘1’. Li kewise, the XD5 error on qubit D5 is detected by the stabilizer measured by ancilla qubit A3.

**中文图注:** (a) 四个四环拼成 [[5,1,2]] 表面码。(b) D₁ 上的 Z 错误触发 A₁ 所测稳定子，A₁ 红色表示读出 1；D₅ 上的 X 错误由 A₃ 所测稳定子检测。

**Reading note:** 图注的 A₃ 正确；正文跨页写 A₄ 是笔误。


<a id="S069"></a>
**Source:** p.17 S069

**Original:** Figure 7b shows two examples of errors on the surface code and how they are detected. The ZD1-error on qubit D1 anti-commutes with the XD1XD2XD3 stabilizer, and therefore triggers a ‘1’ syndrome. This is depicted by the red filling in the ancill a qubit A1. Likewise, the XD5-error anti-commutes with the ZD2ZD3ZD5 stabilizer and triggers a ‘1’ syndrome measurement in ancil la

**中文:** 作者举两个错误检测例子：Z_D₁ 与 X_D₁X_D₂X_D₃ 反对易，因此 A₁ 输出 1，图中以红色填充；X_D₅ 与 Z_D₂Z_D₃Z_D₅ 反对易，也会触发相应辅助比特输出 1——

**解释与解读:** 此段原文把图 8b 误写为图 7b。后续跨页写 A₄，但正确辅助比特是 A₃，与图 8 图注及式 (45) 相符。


<a id="page18"></a>
## PDF 第 18 页

[查看原始页](assets/page18.png)


<a id="S070"></a>
**Source:** p.18 S070

**Original:** qubit A4.

**中文:** ——原文此处写作辅助比特 A₄〔应为 A₃〕。

**解释与解读:** 明确保留原文笔误位置，避免误学电路连线。


<a id="S071"></a>
**Source:** p.18 S071

**Original:** From figure 7 it can be seen that the surface code is a square lat tice with two types of boundaries. The vertical boundaries are formed of blue edges representi ng Z-type stabilizer measurements. The horizontal boundaries are formed of red-edges representin g X-type stabilizer measurements. The logical operators of the surface code can be defined as chains of Pauli operators along the edges of these boundaries.

**中文:** 表面码方格有两类边界：竖直边界为表示 Z 型稳定子测量的蓝边，水平边界为 X 型稳定子测量的红边。逻辑算符可定义为沿相应边界作用的 Pauli 链。

**解释与解读:** 原文此处“图 7”应结合图 8、9 理解；边界颜色是本文约定，不能直接套到其他论文。


<a id="S072"></a>
**Source:** p.18 S072

**Original:** Figure 9a shows a two-qubit Pauli chain XD1XD4 along the left-hand boundary of the five-qubit surface code. The XD1XD4 operator commutes with all the stabilizers in S[[5,1,2]], in particular the stabilizer ZD1ZD3ZD4 with which is shares two qubits. Similarly, figure 9b shows an operator ZD1ZD2 which acts across the top of the lattice. It can easily be chec ked that this operator also commutes with all the code stabilizers. Finally, we note tha t the operators XD1XD4 and ZD1ZD2 anti-commute. As outlined in section 4.2, the Pauli- X and Pauli- Z logical operators for each encoded qubit are pairs of operators that commute with all the c ode stabilizers but anti-commute with one another. A suitable choice for the logical operator s of the [[5 , 1, 2]] surface code would therefore be ̄X = XD1XD4 and ̄Z = ZD1ZD2. (46) From the above we see that the minimum weight of the logical op erators is 2, meaning the [[5 , 1, 2]] code is a detection code with d = 2.

**中文:** 图 9a 的 X_D₁X_D₄ 沿五比特表面码左边界作用，与所有稳定子对易，尤其与 Z_D₁Z_D₃Z_D₄ 交叠两个比特。图 9b 的 Z_D₁Z_D₂ 沿顶部作用，也与全部稳定子对易。二者彼此反对易，满足第 4.2 节逻辑算符要求，因此可选 X̄=X_D₁X_D₄、Z̄=Z_D₁Z_D₂〔式 (46)〕。最小逻辑算符权重为 2，所以 [[5,1,2]] 是距离 2 的检测码。

**解释与解读:** 检查三件事：与稳定子全对易、X̄ 与 Z̄ 反对易、算符不属于稳定子群。仅前一条件还不够。


<a id="E46"></a>
**原版公式 (46)，p.18：**

![原版公式 (46)](assets/eq46.png)


<a id="F009"></a>
### 图 9｜表面码逻辑算符

**Placed near:** S072  
**Source:** p.18 C009

![图 9｜表面码逻辑算符](assets/f009.png)

<a id="C009"></a>
**Original caption:** Figure 9. The logical operators of a surface code can be define d as chains of Pauli operations that act along the boundaries of the lattice. (a) The Pauli- X logical operator ̄X = XD1 XD4 acts along the boundary along which Z-type stabilizers are measured. (b) The Pauli- Z logical operator ̄Z = ZD1 ZD2 acts along the boundary along which X-type stabilizers are measured. The two logical operators anti-commute with one anot her.

**中文图注:** 逻辑算符可由边界上的 Pauli 链定义。(a) X̄=X_D₁X_D₄ 沿 Z 校验边界；(b) Z̄=Z_D₁Z_D₂ 沿 X 校验边界。两个逻辑算符相互反对易。

**Reading note:** 两条链交叉一次，因此其整体算符反对易。注意它们都与稳定子对易。


<a id="page19"></a>
## PDF 第 19 页

[查看原始页](assets/page19.png)


<a id="S073"></a>
**Source:** p.19 S073

**Original:** 5.3. Scaling the surface code The distance of a surface code can be increased simply by scal ing the size of lattice. In general, a surface code with distance d = λ will encode a single logical qubit and have code parameters given by [[n = λ2 + (λ − 1)2, k = 1, d = λ]]. (47) For example, the distance-three [[13 , 1, 3]] surface code is depicted in figure 10. The Pauli- X logical operator of a surface code can be defined as a chain of X-Pauli operators along the boundary of the code along which the Z-stabilizers are applied (the blue boundary in our pictoria l representation). Likewise, the Z-Pauli logical operator can be defined as a chain of Z-operators across the adjacent boundary along which the X-type stabilizers are applied (the red edges in our pictoria l representation). For the distance-three code, a choice of logical op erators would be ̄X = XD1XD6XD11 and ̄Z = ZD1ZD2ZD3. The [[13 , 1, 3]] code is the smallest surface code capable of detecting an d correcting errors.

**中文:** 5.3．扩大表面码。扩大方格尺寸即可增加码距。一般 d=λ 的此类表面码编码一个逻辑比特，参数为 [[n=λ²+(λ−1)²,k=1,d=λ]]〔式 (47)〕。图 10 是距离 3 的 [[13,1,3]] 码。逻辑 X 可沿 Z 校验边界取 X 链；逻辑 Z 可沿相邻 X 校验边界取 Z 链。此例可选 X̄=X_D₁X_D₆X_D₁₁、Z̄=Z_D₁Z_D₂Z_D₃。作者称 [[13,1,3]] 是能检测并纠正错误的最小表面码。

**解释与解读:** “最小”限于本节未旋转平面布局。旋转表面码距离 3 只需 9 个数据比特；不能把 13 当作所有表面码的绝对下界。这里 n 不含辅助比特。


<a id="E47"></a>
**原版公式 (47)，p.19：**

![原版公式 (47)](assets/eq47.png)


<a id="F010"></a>
### 图 10｜距离 3 的表面码

**Placed near:** S073  
**Source:** p.19 C010

![图 10｜距离 3 的表面码](assets/f010.png)

<a id="C010"></a>
**Original caption:** Figure 10. A distance-three surface code with parameters [[ 13, 1, 3]]. A possible choice for the logical operators of this code would be ̄X = XD1 XD6 XD11 and ̄Z = ZD1 ZD2 ZD3 .

**中文图注:** [[13,1,3]] 表面码。可选逻辑算符 X̄=X_D₁X_D₆X_D₁₁，Z̄=Z_D₁Z_D₂Z_D₃。

**Reading note:** 13 个数据比特加 12 个图示测量辅助比特，共 25 个。与现代旋转码的 9+8=17 个区分。


<a id="S074"></a>
**Source:** p.19 S074

**Original:** 6. Practical considerations for quantum error correction Up to this point, we have described stabilizer codes in an ide alised, theoretical setting. In this section, we outline some of the practical issues that arise w hen considering the implementation of quantum error correction codes on actual hardware.

**中文:** 6．量子纠错的实践考虑。此前稳定子码在理想理论环境中讨论；本节概述在真实硬件上实现时出现的问题。

**解释与解读:** 从码的代数性质转向系统工程，重点是解码延迟、故障传播和资源开销。


<a id="S075"></a>
**Source:** p.19 S075

**Original:** 6.1. Efficient decoding algorithms Given a code syndrome S, the role of the decoder is to find the best recovery operation R to restore the encoded quantum information to the codespace. Measurin g the stabilizers of an [[ n, k, d]] code will produce an m-bit syndrome where m = n − k. As a result, there are 2 m possible syndromes for each code. For the small code examples described in this r eview, it is possible to compute lookup-tables that exhaustively list the best recovery ope ration for each of the 2 m syndromes. However, such a decoding strategy rapidly becomes impracti cal as the code size is increased. As

**中文:** 6.1．高效解码算法。给定综合征 S，解码器需找到使逻辑信息恢复的最佳 R。[[n,k,d]] 码有 m=n−k 位独立综合征，因此有 2ᵐ 种可能结果。小码可穷举查表，但码增大后这种办法迅速失去可行性。例如——

**解释与解读:** 2ᵐ 的瓶颈是直接枚举所有综合征，并不证明每一种解码算法都要指数时间。


<a id="page20"></a>
## PDF 第 20 页

[查看原始页](assets/page20.png)


<a id="S076"></a>
**Source:** p.20 S076

**Original:** an example, consider the distance-five surface code which ha s parameters [[41 , 1, 5]]. This code produces syndromes of length m = 40, and would therefore need a lookup table of size 2 40 ≈ 1012.

**中文:** 距离 5 的表面码为 [[41,1,5]]，综合征长 m=40，查表需要约 2⁴⁰≈10¹² 项。

**解释与解读:** 这还未包括连续多轮测量历史；真实查表规模更困难。


<a id="S077"></a>
**Source:** p.20 S077

**Original:** In place of lookup tables, large-scale quantum error correc tion codes use approximate inference techniques to determine the most likely error to have occurr ed given a certain syndrome S. Such methods allow for recovery operations to be chosen and appli ed in real-time between successive stabilizer code cycles. Unfortunately, there is no known un iversal decoder that can be efficiently applied to all quantum error correction codes. Instead, bes poke decoding algorithms need to be developed that are designed for specific code constructions . For surface codes, a technique known as minimum weight perfect matching (MWPM) can be used for decod ing, which works by identifying error chains between positive syndrome measurements [55,5 6].

**中文:** 大规模纠错改用近似推断，根据综合征估计最可能错误，在相邻纠错周期之间实时决定恢复。目前没有已知可高效处理所有量子码的通用解码器；需针对构造设计。表面码可用最小权重完美匹配 MWPM，根据出现非零综合征的位置之间的错误链进行解码 [55,56]。

**解释与解读:** 更准确的简并最大似然解码应比较逻辑等价类的总概率，而不只是单条最可能错误链。MWPM 是给定图模型下的优化，不等同于一般量子最优解码。


<a id="S078"></a>
**Source:** p.20 S078

**Original:** As outlined in section 4.5, the decode stage of an error corre ction cycle fails when RE = L, where R is the recovery operation output by the decoder, E is the error and L is a logical operator of the code. The frequency with which the decoder fails in thi s way gives a logical error rate pL. As decoding algorithms are based on approximate inference t echniques, some perform better than others. As such, the logical error rate of a quantum error cor rection code will depend heavily on the decoder used. The logical error rate can be determined by sim ulating stabilizer code cycles with errors sampled from a noise model. The specifics of the noise m odel are motivated by the physical device on which the code is to be run.

**中文:** 按第 4.5 节，当 RE=L 为非平凡逻辑作用时，解码失败。失败频率定义逻辑错误率 p_L。不同近似推断算法性能不同，所以 p_L 很依赖所用解码器。可从与真实设备相应的噪声模型采样错误，仿真稳定子纠错周期来估计逻辑错误率。

**解释与解读:** 报告 p_L 时必须说明是每轮、每门还是整段存储任务的错误率，以及噪声和解码器。


<a id="S079"></a>
**Source:** p.20 S079

**Original:** 6.2. Code thresholds A code construction provides a method for building a set of co des with a shared underlying structure. An example are the surface codes, for which the code dis tance can be increased by expanding the size of the qubit lattice. Given the increase in qubit ove rhead, scaling the code in this way is only ‘worthwhile’ if the resultant larger code has a lower lo gical error rate.

**中文:** 6.2．码阈值。同一种构造给出共享结构的一族码，例如扩大表面码方格可提高距离。由于增加了物理比特开销，只有扩大后逻辑错误率下降，这种扩展才值得。

**解释与解读:** 阈值是“随规模增大越来越好”的分界，不是单个小码的某个固定保真度。


<a id="S080"></a>
**Source:** p.20 S080

**Original:** The threshold theorem for stabilizer codes states that increasing the distance of a code will result in a corresponding reduction in the logical error rate pL, provided the physical error rate p of the individual code qubits is below a threshold p < p th. The significance of this theorem is that it means that quantum error correction codes can in principle b e used to arbitrarily suppress the logical error rate [22–26]. Conversely, if the physical err or rate is above the threshold, the process of quantum encoding becomes self defeating. The threshold o f a code therefore provides a minimum experimental benchmark that quantum computing experiment s must reach before quantum error correction becomes viable.

**中文:** 阈值定理说明：当物理错误率 p 低于阈值 p_th 时，增加码距可相应降低 p_L，因此原则上能任意抑制逻辑错误 [22–26]。若 p 高于阈值，编码反而可能适得其反。阈值由此成为实验实现有用纠错所需达到的基本性能指标。

**解释与解读:** 需在一族码、确定噪声模型、容错电路和解码器下理解。单个器件的平均门错误率低于某个数，并不自动满足整个系统阈值条件。


<a id="S081"></a>
**Source:** p.20 S081

**Original:** Upper bounds on the threshold pth for a code under a given noise model can be obtained using methods from statistical mechanics. Alternatively, more r ealistic thresholds can be numerically estimated by simulating code cycles and decoding using effici ent inference algorithms as discussed in section 6.1. For the surface code, assuming X- and Z-errors are treated independently, the upper bound on the threshold is ≈ 10.9% [57]. In practice, decoders based on the MWPM algorithm ca n achieve thresholds as high as ≈ 10.3% [58].

**中文:** 给定噪声模型下，可用统计物理方法求阈值上界；也可仿真纠错周期并采用高效解码器，估计更实际的阈值。在将 X、Z 错误独立处理的表面码模型中，文中上界约为 10.9% [57]；MWPM 解码阈值可达约 10.3% [58]。

**解释与解读:** 这些约 10% 数值对应理想测量下的数据错误模型，不能作为实际两比特门允许错误率。6.3 的约 1% 属于更实际的测量／电路噪声讨论。


<a id="S082"></a>
**Source:** p.20 S082

**Original:** 6.3. Fault tolerance In the discussion of quantum error correction codes so far, w e have assumed that errors only occur in certain locations in the circuit. For example, in the circ uit diagram for the two-qubit code shown in figure 2, errors are the restricted to the region labelled ‘ E’. In doing this, we assume that all of the apparatus associated with encoding and syndrome extrac tion operates without error. However, in practice this is not the case. In fact, for many quantum com puting technologies two-qubit gates, as well as measurement operations, can be dominant sources o f error. As such, it is unrealistic to assume that any part of the circuit is error free. A quantum error correction code is said to be fault tolerant if it can account for errors (of size

**中文:** 6.3．容错。此前假定错误只发生在特定电路位置，如图 2 的 E 区域，等于假定编码和综合征提取设备完全无错。实际并非如此，许多平台的两比特门和测量反而是主要误差源，所以不能把任何电路部分当作绝对无错。作者接着说，若量子纠错能处理电路任何位置出现的错误——

**解释与解读:** 容错是电路级性质，距离是码的性质。好码搭配不当电路，仍可让一个辅助比特故障扩散成不可纠正错误。


<a id="page21"></a>
## PDF 第 21 页

[查看原始页](assets/page21.png)


<a id="S083"></a>
**Source:** p.21 S083

**Original:** up to the code distance) that occur at any location in the circ uit [26,59]. Various techniques exist for modifying quantum circuits to make them fault tolerant [ 60–62]. In the simplest terms, these methods ensure that small sub-distance errors do not spread uncontrollably through the circuit.

**中文:** ——原文称错误大小可“达到码距” [26,59]。有多种方法将电路改造为容错电路 [60–62]；基本目标是避免少量、低于码距的错误在电路中失控扩散。

**解释与解读:** 此处是宽松乃至误导的表述。标准 t 容错条件按故障数和传播后的纠错能力定义，通常需 t≤⌊(d−1)/2⌋；不是任意 d 个错误都可纠正。


<a id="S084"></a>
**Source:** p.21 S084

**Original:** Modifying a quantum error correction circuit for fault tole rance can add considerable overhead in terms of the total number of additional ancilla qubits req uired. For example, a fault tolerant syndrome extraction procedure proposed by Shor requires λ ancilla qubits to measure each stabilizer, where λ is the number of non-identity elements in the stabilizer [60 ]. Under this scheme, eight ancilla qubits would be required to measure the two stabiliz ers of the four-qubit code depicted in figure 5. More efficient schemes exist [63], but a fault toleran t version of a code will always have increased overhead relative to the original circuit.

**中文:** 容错修改可能显著增加辅助比特开销。例如 Shor 的稳定子提取方案，对权重 λ 的稳定子使用 λ 个辅助比特 [60]。于是图 5 中两个四体稳定子需要八个辅助比特。存在更高效方案 [63]，但作者指出容错实现相较原电路会增加开销。

**解释与解读:** 具体开销可体现为空间、时间、验证轮次或电路复杂度。不能把“总要增加物理辅助比特数”当作普适定理。


<a id="S085"></a>
**Source:** p.21 S085

**Original:** For a quantum circuit with noisy ancilla measurements, it is not always possible to decode the error correction code in a single round of syndrome extracti on. To illustrate this, consider the case where the S = 10 syndrome is measured in the three-qubit code outlined in section 3.1. From table 2, we see that this syndrome is triggered by an X1 error. However, if the ancillas themselves are subject to error, then the same syndrome could equally ha ve resulted from an error on ancilla qubit A1. To differentiate between these two possibilities, it is nece ssary to perform two (or more) rounds of stabilizer measurements and compare the syndrome s over time. It should be noted that decoding over time in this way, in addition to any other modifi cations required for fault tolerance, will reduce the threshold for the code. For example, the thre shold for the surface code with noisy ancilla measurements is ≈ 1%, compared to ≈ 10% in the ideal case [34,64].

**中文:** 辅助测量带噪时，单轮综合征往往不足。例如三比特码测得 S=10，既可能是数据 X₁ 错误，也可能是 A₁ 测量链路出错。必须重复两轮或更多轮稳定子测量，比较时间上的综合征以区分。时间解码及其他容错修改会降低阈值：带噪测量／实际电路下的表面码阈值约 1%，理想情形约 10% [34,64]。

**解释与解读:** 时间方向也是解码图的一部分。只说“测量带噪”还不够确定阈值，现象学模型和完整电路噪声模型也不同。


<a id="S086"></a>
**Source:** p.21 S086

**Original:** 6.4. Encoded computation A universal quantum computer is a device that can perform any unitary operation U that evolves a qubit register from one state to another U |ψ⟩ = |ψ′⟩. It has been shown that any such operation U can be efficiently compiled from a finite set of elementary gate s [65]. An example of a universal gate set is ⟨U ⟩ = ⟨X, Z, Y, H, CNOT, T ⟩, where T = diag(1, eiπ/4).

**中文:** 6.4．编码态上的计算。通用量子计算机能实现把寄存器 |ψ⟩ 变为 |ψ′⟩ 的任意幺正 U。可由有限初等门集高效编译近似任意操作 [65]。一个通用门集例子是 ⟨X,Z,Y,H,CNOT,T⟩，T=diag(1,e^(iπ/4))。

**解释与解读:** 有限离散门集通常是以所需精度近似一般幺正；“任意”不意味着有限步精确表示每个连续参数操作。


<a id="S087"></a>
**Source:** p.21 S087

**Original:** In this review, we have seen how Pauli logical ̄X and ̄Z operators can be defined for a variety of stabilizer codes. These gates allow computation to be per formed directly on the encoded logical states, removing the need to decode then re-encode every tim e the state is to be evolved. However, the ̄X and ̄Z logical gates do not alone form a universal set, and addition al logical operators need to be defined to achieve arbitrary computation on encoded sta tes.

**中文:** 本文已经展示各种码的逻辑 X̄、Z̄，它们使计算直接作用于编码态，避免每次演化都先解码再编码。但 X̄、Z̄ 本身不通用，还需其他逻辑门。

**解释与解读:** 必须区分解码器的经典推断，与把量子信息物理解码回裸比特。


<a id="S088"></a>
**Source:** p.21 S088

**Original:** The major challenge in constructing a universal encoded gat e set is to find ways in which the relevant gates can be performed fault tolerantly. For many c odes, it is possible to fault tolerantly implement a subset of the gates in ⟨U ⟩ without having to introduce additional qubits. This is achieved by defining the logical operators with a property kn own as tranversality that guarantees errors will not spread uncontrollably through the circuit. However, a no-go theorem exists that prohibits the implementation of a full universal gate set in this way on a quantum computer [66]. As such, alternative techniques are required to perform unive rsal encoded logic. Various methods have been proposed [67–70], but these typically impose a high cos t in terms of the number of additional qubits required. To put this into context, it has proposed th at the surface code could realise a universal gate set using a method called magic state injecti on [67]. However, estimates suggest that the fault tolerant implementation of this technique co uld result in an order-of-magnitude increase in the total number of qubits required in the quantu m computer [33].

**中文:** 实现通用编码门集的主要困难是容错。许多码可利用横向性，以不引入额外比特的方式容错实现部分门；横向性防止错误失控扩散。但一个不可能性定理禁止以这种方式实现完整通用门集 [66]。因此需要其他方案 [67–70]，往往要付出更多比特资源。例如表面码可借助魔态注入实现通用门 [67]，而其容错实现的资源估算可能让总比特数增加约一个数量级 [33]。

**解释与解读:** Eastin–Knill 定理不等于禁止通用容错计算，只限制固定有限维纠错码的横向通用性。魔态制备、蒸馏与注入应区分；数量级开销依任务和目标精度而变。


<a id="S089"></a>
**Source:** p.21 S089

**Original:** 6.5. Experimental implementations of quantum error correction The realisation of the first fault tolerant logical qubit wil l mark an important milestone in the journey to build a quantum computer. To this end, laboratori es at places such as Google [49], IBM Research [71,72] and TU Delft [73] are currently building su perconducting devices with the long-

**中文:** 6.5．量子纠错的实验实现。首个容错逻辑比特将是构建量子计算机的重要里程碑。Google [49]、IBM [71,72]、代尔夫特 [73] 等实验室正建设超导设备，长期目标是表面码逻辑比特——

**解释与解读:** 这一段是 2019 年的进展描述。后续实验对照见“相关工作与时代更新”。


<a id="page22"></a>
## PDF 第 22 页

[查看原始页](assets/page22.png)


<a id="S090"></a>
**Source:** p.22 S090

**Original:** term goal of realising a surface code logical qubit. Other effo rts are currently underway pursuing qubit architectures based on ion-trap trap technology [48] and quantum optics [6].

**中文:** 其他研究则探索基于离子阱 [48] 和量子光学 [6] 的架构。

**解释与解读:** 原文离子阱表述有重复词，不影响含义。


<a id="S091"></a>
**Source:** p.22 S091

**Original:** The threshold for the surface code under a realistic noise as sumptions is approximately 1% [64]. State-of-the-art qubit hardware has already been demonstr ated with error rates below this level [11,74]. However, suppressing the logical error rate to the point where the logical qubit outperforms an un-encoded qubit will require levels of scaleability tha t are not yet possible with current experiments. It is predicted that the first fault tolerant surface code logical qubits will require a lattice with over a thousand qubits [34]. To put the scale of the chall enge that remains into context, the largest quantum computers to date have less than one hundred qubits. Furthermore, achieving this goal will only be the first step: a quantum computer with only a single logical qubit will be no more powerful than an abacus with one bead. In fact, it is curr ently estimated that a fault tolerant surface code quantum computer with the ability to outperfor m a classical device for a useful task will require over a million qubits in total [33,75].

**中文:** 现实噪声假设下表面码阈值约 1% [64]，已有硬件展示低于此值的错误率 [11,74]。但作者指出，要使逻辑比特优于裸比特，还需当时尚不具备的扩展能力。他引用预测称首批容错表面码逻辑比特需要超过一千个比特 [34]，而当时最大设备不足一百个。单逻辑比特只是起点，犹如只有一颗珠子的算盘；估计要在有用任务上超过经典设备，容错表面码计算机总计需要超过百万个比特 [33,75]。

**解释与解读:** 这些是历史资源估算，不是下界或今日事实。2024 年在线发表的 Willow 工作已展示 101 比特距离 7 表面码存储器的低于阈值行为；但量子存储实验不能等同于通用容错算法完成。


<a id="S092"></a>
**Source:** p.22 S092

**Original:** The first quantum protocols to achieve fault tolerance will l ikely be quantum detection codes. As the smallest code capable of protecting against a quantum error model, the [[4 , 2, 2]] code is a promising candidate. Several proof-of-concept implement ations of the [[4 , 2, 2]] code have already been demonstrated in [41,76–78]. Repetition codes (from th e same family as the two- and threequbit codes outlined in this review) have also been implemen ted on qubit hardware [79]. Over the past couple of years, several quantum computing hardware pr ojects have developed cloud platforms to allow the public to program their devices. This makes it is possible for interested readers to test some of the early proof-of-concept quantum codes. For examp le, a tutorial showing how a repetition code can be implemented on the IBM Q device can be found in the s upplementary material of [79].

**中文:** 作者认为最先实现容错的协议可能是量子检测码。[[4,2,2]] 作为能检测一般单比特量子错误的最小码，是有希望的候选，已有多个概念验证实现 [41,76–78]。重复码也已在硬件实现 [79]。近年来云量子平台允许公众编程，读者可测试早期小型码，例如 [79] 补充材料含在 IBM Q 上实现重复码的教程。

**解释与解读:** 后选择检测、带反馈纠错、逻辑寿命超过裸比特、随距离增加抑错，这几种实验指标不同，应分别评价。


<a id="S093"></a>
**Source:** p.22 S093

**Original:** 7. Outlook & Summary A major hurdle in the realisation of a full-scale quantum com puter stems from the challenge of controlling qubits in an error free way. Quantum error corre ction protocols offer a solution to this problem, in principle allowing for arbitrary suppression o f the logical error rate provided certain threshold conditions on the physical qubits are met. Howeve r, there is a trade-off: quantum error correction protocols require large number of qubits to oper ate effectively. This will significantly increase the overheads associated with quantum computing.

**中文:** 7．展望与总结。实现大规模量子计算的一大障碍，是难以无误控制量子比特。量子纠错提供解决途径：满足物理错误阈值等条件时，原则上可任意压低逻辑错误率，但代价是需要大量量子比特，显著增加资源开销。

**解释与解读:** 评价路线不能只看阈值，还要看码率、逻辑门、测量时间和连接要求。


<a id="S094"></a>
**Source:** p.22 S094

**Original:** Developing quantum codes is not straightforward. Complica tions arise due the no-cloning theorem, the problem of wavefunction collapse and necessity to d eal with multiple error types. Stabilizer codes provide a formalism that allow quantum error correcti on codes to be constructed within these constraints. For stabilizer codes, quantum redundancy is a chieved by entangling the quantum information in the initial register across an expanded space o f qubits. Errors can then be detected by performing a series of projective stabilizer measurements , and the results interpreted to determine the best recovery operation to restore the quantum informat ion to its intended state.

**中文:** 量子码设计受不可克隆、坍缩和多类错误的限制。稳定子框架允许在这些约束下构造纠错码：把初始寄存器中的量子信息纠缠到更大的空间形成冗余，再进行投影稳定子测量，由结果决定恢复操作。

**解释与解读:** 最核心的操作链：编码 → 综合征提取 → 经典解码 → 恢复或更新 Pauli frame。


<a id="S095"></a>
**Source:** p.22 S095

**Original:** The surface code is currently the most widely pursued quantu m error correction scheme for experiment. This is due to its comparatively high threshold combined with the fact it requires only nearest-neighbour interactions. However, there are drawb acks to the surface code, most notably its poor encoding density. The distance of the surface code can b e increased simply by scaling the size of the qubit lattice, but this results in a vanishing code rat e, where the rate is defined as the ratio of encoded qubits to physical qubits R = k/n. Another disadvantage to the surface code is that resource intensive methods are required to obtain a univers al encoded gate set.

**中文:** 表面码因较高阈值、只需最近邻相互作用，是实验中最广泛探索的方案。不过，其编码密度低：扩大晶格虽能提高距离，却使码率 R=k/n 趋于零。实现通用编码门集也需要大量资源。

**解释与解读:** 对本篇单逻辑比特平面码族，n∼2d²、k=1，所以 R∼1/(2d²)。这也是后续 qLDPC 路线的重要动机。


<a id="S096"></a>
**Source:** p.22 S096

**Original:** Alternatives to the surface code have been proposed based on different tilings of the qubit lattice [80], as well as extensions to higher dimensions [70,81]. Th ese constructions typically have lower thresholds, but offer other advantages such as (potentially) easier access to universal encoded gate sets [70]. Efforts are also in progress to develop code constru ctions with non-vanishing rates based on principles from high-performance classical codes [45,5 9]. However, for these codes, it is often

**中文:** 替代方案包括不同晶格铺砌 [80] 和更高维构造 [70,81]。这些方案往往阈值较低，但可能更容易实现某些通用逻辑门。还有从高性能经典码思想出发、追求非零渐近码率的构造 [45,59]。不过这类码往往——

**解释与解读:** 这里不是对所有替代码的普适阈值排序。现代 qLDPC 的理论与具体有限规模协议已超出 2019 年综述范围。


<a id="page23"></a>
## PDF 第 23 页

[查看原始页](assets/page23.png)


<a id="S097"></a>
**Source:** p.23 S097

**Original:** necessary to perform arbitrary long range interactions bet ween the code qubits.

**中文:** ——需要数据比特之间的远距离相互作用。

**解释与解读:** 码率优势可能用更复杂连接换取，硬件代价需一起计算。


<a id="S098"></a>
**Source:** p.23 S098

**Original:** In the quest to build a circuit model quantum computer there a re many challenges to be overcome. At the hardware level, methods for the realisation and contr ol of qubits need to be improved. In addition to this, a major theoretical challenge lies in findi ng better ways to achieve fault tolerant error correction. These two problems will have to be approac hed in parallel, with advances in either influencing the direction of the other.

**中文:** 要构建电路模型量子计算机，还需克服很多挑战：硬件上改善量子比特实现与控制，理论上寻找更好的容错纠错方法。两方面必须并行推进，其进展彼此影响。

**解释与解读:** 本文的结论是软硬件协同设计，而非仅改进一个码的参数。


<a id="S099"></a>
**Source:** p.23 S099

**Original:** Acknowledgement(s) JR acknowledges the support of the QCDA project which has rec eived funding from the QuantERA ERA-NET Cofund in Quantum Technologies implemented wi thin the European Unions Horizon 2020 Programme. Many thanks to Viv Kendon for useful discussions and help preparing and checking the manuscript. Special thanks to Benjamin Jon es and Armanda Ottaviano Quintavalle for reading through eary versions of the manuscript and providing valuable suggestions for improvement. Thanks also to Earl Campbell and Yingkai Ouyan g for useful discussions, as well as to Jasminder Sidhu for helping with tikz drawings. The quant um circuit diagrams in this review were drawn using the QPIC package [82].

**中文:** 致谢。JR 感谢 QCDA 项目支持，该项目获欧盟 Horizon 2020 计划下 QuantERA ERA-NET Cofund 量子技术项目资助。感谢 Viv Kendon 的讨论及对文稿准备和检查的帮助；特别感谢 Benjamin Jones 和 Armanda Ottaviano Quintavalle 阅读早期稿并提出建议；也感谢 Earl Campbell、Yingkai Ouyang 的讨论，以及 Jasminder Sidhu 对 TikZ 绘图的帮助。本文量子电路使用 QPIC 软件包 [82] 绘制。

**解释与解读:** 人员与项目名保留原文拼写。致谢不构成技术论证。


<a id="S100"></a>
**Source:** p.23 S100

**Original:** Notes on contributor(s) Joschka Roffe studied MPhys physics at The University Manches ter, graduating in 2015. Following this, he studied a PhD in Quantum Computing at Durham Univers ity under the supervision of Viv Kendon. He now works as a research associate at the The Uni versity of Sheffield as part of the Quantum Codes Designs and Architectures (QCDA) project.

**中文:** 作者简介。Joschka Roffe 于 2015 年获得曼彻斯特大学物理学 MPhys 学位，随后在杜伦大学随 Viv Kendon 攻读量子计算博士。当时在谢菲尔德大学担任研究助理，参与 Quantum Codes Designs and Architectures（QCDA）项目。

**解释与解读:** 这里保留论文发表时的作者经历，不代表其当前任职。


<a id="R001"></a>
**Source:** p.23 R001

**Original:** [1] Shor PW. Polynomial-time algorithms for prime factorization and dis crete logarithms on a quantum computer. SIAM Journal on Computing. 1997;26(5):1484–1509.

**中文:** [1] 标题译名：量子计算机上用于素因数分解与离散对数的多项式时间算法。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R002"></a>
**Source:** p.23 R002

**Original:** [2] Grover LK. A fast quantum mechanical algorithm for database s earch. In: STOC; 1996.

**中文:** [2] 标题译名：用于数据库搜索的快速量子力学算法。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R003"></a>
**Source:** p.23 R003

**Original:** [3] Schuld M, Sinayskiy I, Petruccione F. An introduction to quantum machine learning. Contemporary Physics. 2014;56(2):172–185. Available from: https://doi.org/10.1080/00107514.2014.964942.

**中文:** [3] 标题译名：量子机器学习导论。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R004"></a>
**Source:** p.23 R004

**Original:** [4] Aspuru-Guzik A, Dutoi AD, Love PJ, et al. Simulated quantum com putation of molecular energies. Science. 2005;309(5741):1704–1707. A vailable from: https://science.sciencemag.org/content/309/5741/1704.

**中文:** [4] 标题译名：分子能量的模拟量子计算。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R005"></a>
**Source:** p.23 R005

**Original:** [5] Wang XL, Chen LK, Li W, et al. Experimental ten-photon entang lement. Physical Review Letters. 2016;117(21). Available from: https://doi.org/10.1103/physrevlett.117.210502.

**中文:** [5] 标题译名：十光子纠缠的实验实现。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R006"></a>
**Source:** p.23 R006

**Original:** [6] Qiang X, Zhou X, Wang J, et al. Large-scale silicon quantum photon ics implementing arbitrary two-qubit processing. Nature Photonics. 2018;12(9 ):534–539. Available from: https://doi.org/10.1038/s41566-018-0236-y .

**中文:** [6] 标题译名：实现任意双量子比特处理的大规模硅量子光子学。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R007"></a>
**Source:** p.23 R007

**Original:** [7] Randall J, Weidt S, Standing ED, et al. Efficient preparation and de tection of microwave dressed-state qubits and qutrits with trapped ions. Physical Review A. 2015;91(1) .

**中文:** [7] 标题译名：利用囚禁离子高效制备与探测微波缀饰态量子比特及三能级量子系统。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R008"></a>
**Source:** p.23 R008

**Original:** [8] Ballance C, Harty T, Linke N, et al. High-fidelity quantum logic gates using trapped-ion hyperfine qubits. Physical Review Letters. 2016;117(6).

**中文:** [8] 标题译名：利用囚禁离子超精细量子比特实现高保真量子逻辑门。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R009"></a>
**Source:** p.23 R009

**Original:** [9] Brandl MF, van Mourik MW, Postler L, et al. Cryogenic setup for t rapped ion quantum computing. Review of Scientific Instruments. 2016;87(11):113103.

**中文:** [9] 标题译名：用于囚禁离子量子计算的低温装置。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R010"></a>
**Source:** p.23 R010

**Original:** [10] Debnath S, Linke NM, Figgatt C, et al. Demonstration of a small p rogrammable quantum computer with atomic qubits. Nature. 2016;536(7614):63.

**中文:** [10] 标题译名：基于原子量子比特的小型可编程量子计算机演示。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R011"></a>
**Source:** p.23 R011

**Original:** [11] Chow JM, Gambetta JM, C ́ orcoles AD, et al. Universal quantum gate set approaching fault- tolerant thresholds with superconducting qubits. Physical Review Letters. 2012;109(6). Available from: https://doi.org/10.1103/physrevlett.109.060501.

**中文:** [11] 标题译名：超导量子比特中接近容错阈值的通用量子门集。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R082"></a>
**Source:** p.23 R082

**Original:** [82] Draper T, Kutin S. QPIC: Quantum circuit diagrams in LaTeX. ??? ?;Available from: https://github.com/qpic/qpic.

**中文:** [82] 标题译名：QPIC：用 LaTeX 绘制量子电路图。作者、期刊、出版信息及链接按左栏英文保留。


<a id="page24"></a>
## PDF 第 24 页

[查看原始页](assets/page24.png)


<a id="R012"></a>
**Source:** p.24 R012

**Original:** [12] Chen Y, Neill C, Roushan P, et al. Qubit architecture with high coh erence and fast tunable coupling. Phys Rev Lett. 2014;113:220502. A vailable from: https://link.aps.org/doi/10.1103/PhysRevLett.113.220502.

**中文:** [12] 标题译名：具有高相干性和快速可调耦合的量子比特架构。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R013"></a>
**Source:** p.24 R013

**Original:** [13] Wendin G. Quantum information processing with superconductin g circuits: a review. Reports on Progress in Physics. 2017;80(10):106001. Ava ilable from: https://doi.org/10.1088/1361-6633/aa7e1a.

**中文:** [13] 标题译名：超导电路量子信息处理综述。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R014"></a>
**Source:** p.24 R014

**Original:** [14] Kane BE. A silicon-based nuclear spin quantum computer. Natur e. 1998;393(6681):133–137. Available from: https://doi.org/10.1038/30156.

**中文:** [14] 标题译名：基于硅的核自旋量子计算机。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R015"></a>
**Source:** p.24 R015

**Original:** [15] Hill CD, Peretz E, Hile SJ, et al. A surface code quantum compute r in silicon. Science Advances. 2015; 1(9):e1500707. Available from: https://doi.org/10.1126/sciadv.1500707.

**中文:** [15] 标题译名：基于硅的表面码量子计算机。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R016"></a>
**Source:** p.24 R016

**Original:** [16] van der Heijden J, Kobayashi T, House MG, et al. Readout and c ontrol of the spin-orbit states of two coupled acceptor atoms in a silicon transistor. Science Advances. 2 018;4(12):eaat9199. Available from: https://doi.org/10.1126/sciadv.aat9199.

**中文:** [16] 标题译名：硅晶体管中两个耦合受主原子自旋轨道态的读出与控制。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R017"></a>
**Source:** p.24 R017

**Original:** [17] Shannon CE. A mathematical theory of communication. Univers ity of Illinois Press; 1949.

**中文:** [17] 标题译名：通信的数学理论。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R018"></a>
**Source:** p.24 R018

**Original:** [18] Hamming R W. Error detecting and error correcting codes. Bell System Technical Journal. 1950; 29(2):147–160. Available from: https://doi.org/10.1002/j.1538-7305.1950.tb00463.x.

**中文:** [18] 标题译名：错误检测码与错误纠正码。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R019"></a>
**Source:** p.24 R019

**Original:** [19] MacKay DJ. Information theory, inference and learning algorit hms. Cambridge University Press; 2003.

**中文:** [19] 标题译名：信息论、推断与学习算法。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R020"></a>
**Source:** p.24 R020

**Original:** [20] Wootters WK, Zurek WH. A single quantum cannot be cloned. Nat ure. 1982;299(5886):802–803.

**中文:** [20] 标题译名：单个量子不可克隆。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R021"></a>
**Source:** p.24 R021

**Original:** [21] Shor PW. Scheme for reducing decoherence in quantum comput er memory. Phys Rev A. 1995;52:R2493.

**中文:** [21] 标题译名：减少量子计算机存储器退相干的方案。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R022"></a>
**Source:** p.24 R022

**Original:** [22] Preskill J. Reliable quantum computers. Proceedings of the Roy al Society of London A: Mathematical, Physical and Engineering Sciences. 1998;454(196 9):385–410. Available from: http://rspa.royalsocietypublishing.org/content/454/1969/385.

**中文:** [22] 标题译名：可靠的量子计算机。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R023"></a>
**Source:** p.24 R023

**Original:** [23] Kitaev AY. Quantum computations: algorithms and error corre ction. Russian Mathematical Surveys. 1997;52(6):1191–1249. Available from: https://doi.org/10.1070/rm1997v052n06abeh002155.

**中文:** [23] 标题译名：量子计算：算法与纠错。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R024"></a>
**Source:** p.24 R024

**Original:** [24] Aharonov D, Ben-Or M. Fault-tolerant quantum computation w ith constant error. In: Proceedings of the Twenty-ninth Annual ACM Symposium on Theory of Computing; N ew York, NY, USA. ACM; 1997. p. 176–188; STOC ’97. Available from: http://doi.acm.org/10.1145/258533.258579.

**中文:** [24] 标题译名：常数错误率下的容错量子计算。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R025"></a>
**Source:** p.24 R025

**Original:** [25] Knill E. Resilient quantum computation. Science. 1998;279(5349 ):342–345. Available from: https://doi.org/10.1126/science.279.5349.342.

**中文:** [25] 标题译名：有韧性的量子计算。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R026"></a>
**Source:** p.24 R026

**Original:** [26] Gottesman D. Theory of fault-tolerant quantum computation . Physical Review A. 1998;57(1):127.

**中文:** [26] 标题译名：容错量子计算理论。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R027"></a>
**Source:** p.24 R027

**Original:** [27] Gaitan F. Quantum error correction and fault tolerant quantu m computing. CRC Press; 2008.

**中文:** [27] 标题译名：量子纠错与容错量子计算。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R028"></a>
**Source:** p.24 R028

**Original:** [28] Gottesman D. An introduction to quantum error correction an d fault-tolerant quantum computation. arXiv:09042557. 2009;.

**中文:** [28] 标题译名：量子纠错与容错量子计算导论。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R029"></a>
**Source:** p.24 R029

**Original:** [29] Quantum information processing and quantum error correctio n: An engineering approach. Elsevier; 2012. Available from: https://doi.org/10.1016/c2010-0-66917-3 .

**中文:** [29] 标题译名：量子信息处理与量子纠错：工程方法。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R030"></a>
**Source:** p.24 R030

**Original:** [30] Devitt SJ, Munro WJ, Nemoto K. Quantum error correction for beginners. Reports on Progress in Physics. 2013;76(7):076001. Available from: https://doi.org/10.1088/0034-4885/76/7/076001.

**中文:** [30] 标题译名：面向初学者的量子纠错。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R031"></a>
**Source:** p.24 R031

**Original:** [31] Lidar D, Brun T. Quantum error correction. Cambridge Univers ity Press; 2013.

**中文:** [31] 标题译名：量子纠错。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R032"></a>
**Source:** p.24 R032

**Original:** [32] Terhal BM. Quantum error correction for quantum memories. Reviews of Modern Physics. 2015; 87(2):307–346. Available from: https://doi.org/10.1103/revmodphys.87.307.

**中文:** [32] 标题译名：量子存储器的量子纠错。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R033"></a>
**Source:** p.24 R033

**Original:** [33] Campbell ET, Terhal BM, Vuillot C. Roads towards fault-toleran t universal quantum computation. Nature. 2017;549(7671):172–179. Available from: https://doi.org/10.1038/nature23460.

**中文:** [33] 标题译名：迈向容错通用量子计算的道路。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R034"></a>
**Source:** p.24 R034

**Original:** [34] Fowler AG, Mariantoni M, Martinis JM, et al. Surface codes: Tow ards practical large-scale quantum computation. Physical Review A. 2012;86( 3). Available from: https://doi.org/10.1103/physreva.86.032324.

**中文:** [34] 标题译名：表面码：迈向实用大规模量子计算。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R035"></a>
**Source:** p.24 R035

**Original:** [35] Nielsen M, Chuang I. Quantum computation and quantum informa tion: 10th anniversary edition. Cambridge University Press, Cambridge, United Kingdom; 2010.

**中文:** [35] 标题译名：量子计算与量子信息：十周年版。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R036"></a>
**Source:** p.24 R036

**Original:** [36] Knill E, Laflamme R. Theory of quantum error-correcting code s. Physical Review A. 1997;55(2):900– 911.

**中文:** [36] 标题译名：量子纠错码理论。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R037"></a>
**Source:** p.24 R037

**Original:** [37] Gottesman D. The Heisenberg representation of quantum com puters. Group22: Proceedings of the XXII International Colloquium on Group Theoretical Methods in Phy sics, pp 32-43, Cambridge, MA, International Press. 1999;.

**中文:** [37] 标题译名：量子计算机的 Heisenberg 表示。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R038"></a>
**Source:** p.24 R038

**Original:** [38] Vaidman L, Goldenberg L, Wiesner S. Error prevention scheme w ith four particles. Physical Review A. 1996;54(3):R1745–R1748.

**中文:** [38] 标题译名：使用四个粒子的错误预防方案。作者、期刊、出版信息及链接按左栏英文保留。


<a id="page25"></a>
## PDF 第 25 页

[查看原始页](assets/page25.png)


<a id="R039"></a>
**Source:** p.25 R039

**Original:** [39] Grassl M, Beth T, Pellizzari T. Codes for the quantum erasure channel. Physical Review A. 1997; 56(1):33–38.

**中文:** [39] 标题译名：量子擦除信道的编码。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R040"></a>
**Source:** p.25 R040

**Original:** [40] Gottesman DE. Stabilizer codes and quantum error correction [dissertation]; 1997. Available from: http://resolver.caltech.edu/CaltechETD:etd-07162004 -113028.

**中文:** [40] 标题译名：稳定子码与量子纠错〔博士论文〕。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R041"></a>
**Source:** p.25 R041

**Original:** [41] Roffe J, Headley D, Chancellor N, et al. Protecting quantum memo ries using coherent parity check codes. Quantum Science and Technology. 2018;3(3):035010.

**中文:** [41] 标题译名：利用相干奇偶校验码保护量子存储器。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R042"></a>
**Source:** p.25 R042

**Original:** [42] Calderbank AR, Shor PW. Good quantum error-correcting cod es exist. Phys Rev A. 1996;54:1098–1106.

**中文:** [42] 标题译名：好的量子纠错码是存在的。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R043"></a>
**Source:** p.25 R043

**Original:** [43] Steane A. Error correcting codes in quantum theory. Phys Re v Lett. 1996;77:793–797.

**中文:** [43] 标题译名：量子理论中的纠错码。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R044"></a>
**Source:** p.25 R044

**Original:** [44] Kovalev AA, Pryadko LP. Quantum kronecker sum-product low -density paritycheck codes with finite rate. Physical Review A. 2013;88(1). Availab le from: https://doi.org/10.1103/physreva.88.012311.

**中文:** [44] 标题译名：具有有限码率的量子 Kronecker 和积低密度奇偶校验码。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R045"></a>
**Source:** p.25 R045

**Original:** [45] Tillich JP, Zemor G. Quantum LDPC codes with positive rate and minim um distance proportional to the square root of the blocklength. IEEE Transactions on Inform ation Theory. 2014;60(2):1193.

**中文:** [45] 标题译名：具有正码率且最小距离正比于码长平方根的量子 LDPC 码。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R046"></a>
**Source:** p.25 R046

**Original:** [46] Bravyi SB, Kitaev AY. Quantum codes on a lattice with boundary . arXiv:quant-ph/9811052. 1998;.

**中文:** [46] 标题译名：带边界晶格上的量子码。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R047"></a>
**Source:** p.25 R047

**Original:** [47] Freedman MH, Meyer DA. Projective plane and planar quantum c odes ; 1998.

**中文:** [47] 标题译名：射影平面与平面量子码。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R048"></a>
**Source:** p.25 R048

**Original:** [48] Nickerson NH, Fitzsimons JF, Benjamin SC. Freely scalable quant um technologies using cells of 5-to-50 qubits with very lossy and noisy photonic links. Physical Review X. 201 4;4(4):041041.

**中文:** [48] 标题译名：通过高损耗高噪声光子链路连接 5 至 50 比特单元的自由可扩展量子技术。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R049"></a>
**Source:** p.25 R049

**Original:** [49] Kelly J, Barends R, Fowler AG, et al. Scalablein situqubit calibration during repetitive error detection. Physical Review A. 2016;94(3).

**中文:** [49] 标题译名：重复错误检测期间可扩展的原位量子比特校准。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R050"></a>
**Source:** p.25 R050

**Original:** [50] Sete EA, Zeng WJ, Rigetti CT. A functional architecture for s calable quantum computing. In: 2016 IEEE International Conference on Rebooting Computing (ICRC). IEEE; 2016.

**中文:** [50] 标题译名：可扩展量子计算的功能架构。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R051"></a>
**Source:** p.25 R051

**Original:** [51] O’Gorman J, Nickerson NH, Ross P, et al. A silicon-based surface code quantum computer. npj Quantum Information. 2016;2(1). Available from: https://doi.org/10.1038/npjqi.2015.19.

**中文:** [51] 标题译名：基于硅的表面码量子计算机。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R052"></a>
**Source:** p.25 R052

**Original:** [52] Takita M, Cross A W, C ́ orcoles A, et al. Experimental demonstr ation of fault-tolerant state preparation with superconducting qubits. Physical Review Letters. 2017;119( 18).

**中文:** [52] 标题译名：利用超导量子比特实验演示容错态制备。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R053"></a>
**Source:** p.25 R053

**Original:** [53] Kitaev A. Fault-tolerant quantum computation by anyons. Ann als of Physics. 2003;303(1):2–30. Available from: https://doi.org/10.1016/s0003-4916(02)00018-0 .

**中文:** [53] 标题译名：利用任意子的容错量子计算。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R054"></a>
**Source:** p.25 R054

**Original:** [54] Horsman C, Fowler A, Devitt S, et al. Surface code quantum com puting by lattice surgery. New Journal of Physics. 2012;14(12):123011.

**中文:** [54] 标题译名：通过晶格手术进行表面码量子计算。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R055"></a>
**Source:** p.25 R055

**Original:** [55] Edmonds J. Paths, trees, and flowers. Canadian Journal of M athematics. 1965;17:449–467.

**中文:** [55] 标题译名：路径、树与花。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R056"></a>
**Source:** p.25 R056

**Original:** [56] Kolmogorov V. Blossom v: a new implementation of a minimum cost pe rfect matching algorithm. Mathematical Programming Computation. 2009;1(1):43–67.

**中文:** [56] 标题译名：Blossom V：最小费用完美匹配算法的新实现。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R057"></a>
**Source:** p.25 R057

**Original:** [57] Dennis E, Kitaev A, Landahl A, et al. Topological quantum memor y. Journal of Mathematical Physics. 2002;43(9):4452–4505.

**中文:** [57] 标题译名：拓扑量子存储器。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R058"></a>
**Source:** p.25 R058

**Original:** [58] Criger B, Ashraf I. Multi-path Summation for Decoding 2D Topolo gical Codes. Quantum. 2018;2:102. Available from: https://doi.org/10.22331/q-2018-10-19-102 .

**中文:** [58] 标题译名：二维拓扑码解码中的多路径求和。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R059"></a>
**Source:** p.25 R059

**Original:** [59] Gottesman D. Fault-tolerant quantum computation with const ant overhead. Quantum Info Comput. 2014;14(15-16):1338–1372. Available from: http://dl.acm.org/citation.cfm?id=2685179.2685184.

**中文:** [59] 标题译名：常数开销的容错量子计算。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R060"></a>
**Source:** p.25 R060

**Original:** [60] Shor P. Fault-tolerant quantum computation. In: Proceeding s of 37th Conference on Foundations of Computer Science. IEEE Comput. Soc. Press; ??? ? Available from: https://doi.org/10.1109/sfcs.1996.548464.

**中文:** [60] 标题译名：容错量子计算。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R061"></a>
**Source:** p.25 R061

**Original:** [61] Steane AM. Active stabilization, quantum computation, and qua ntum state synthesis. Physical Review Letters. 1997;78(11):2252.

**中文:** [61] 标题译名：主动稳定、量子计算与量子态合成。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R062"></a>
**Source:** p.25 R062

**Original:** [62] DiVincenzo DP, Aliferis P. Effective fault-tolerant quantum comp utation with slow measurements. Physical Review Letters. 2007;98(2). Availab le from: https://doi.org/10.1103/physrevlett.98.020501.

**中文:** [62] 标题译名：慢速测量条件下的有效容错量子计算。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R063"></a>
**Source:** p.25 R063

**Original:** [63] Chao R, Reichardt BW. Quantum error correction with only two e xtra qubits. Physical Review Letters. 2018;121(5). Available from: https://doi.org/10.1103/physrevlett.121.050502.

**中文:** [63] 标题译名：仅使用两个额外量子比特的量子纠错。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R064"></a>
**Source:** p.25 R064

**Original:** [64] Wang DS, Fowler AG, Stephens AM, et al. Threshold error rates for the toric and planar codes. Quantum Info Comput. 2010;10(5):456–469. Av ailable from: http://dl.acm.org/citation.cfm?id=2011362.2011368.

**中文:** [64] 标题译名：环面码与平面码的错误率阈值。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R065"></a>
**Source:** p.25 R065

**Original:** [65] Dawson CM, Nielsen MA. The solovay-kitaev algorithm. 2005;.

**中文:** [65] 标题译名：Solovay–Kitaev 算法。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R066"></a>
**Source:** p.25 R066

**Original:** [66] Eastin B, Knill E. Restrictions on transversal encoded quantu m gate sets. Physical Review Letters. 2009;102(11). Available from: https://doi.org/10.1103/physrevlett.102.110502.

**中文:** [66] 标题译名：横向编码量子门集的限制。作者、期刊、出版信息及链接按左栏英文保留。


<a id="page26"></a>
## PDF 第 26 页

[查看原始页](assets/page26.png)


<a id="S101"></a>
**Source:** p.26 S101

**Original:** Appendix A. Notation for quantum states In this review quantum states are represented using Dirac br a-ket notation. Unless otherwise stated, we use the computational basis, given by {|0⟩ , |1⟩} in the single-qubit case. For example, the general qubit state is written |ψ⟩ = α |0⟩ + β |1⟩ . (A1) For multi-qubit systems, we adopt a labelling convention wh ereby qubits are implicitly labelled 1, .., n from left-to-right, where n is the total number of qubits. For example, the three-qubit b asis element |010⟩ is equivalent to |0⟩1 ⊗ |1⟩2 ⊗ |0⟩3 in its full tensor product form.

**中文:** 附录 A．量子态记号。本文使用 Dirac 左右矢记号。除非特别说明，均采用计算基；单比特为 {|0⟩,|1⟩}，一般态写为 |ψ⟩=α|0⟩+β|1⟩〔式 (A1)〕。多比特从左到右依次编号 1,…,n。例如 |010⟩ 等价于 |0⟩₁⊗|1⟩₂⊗|0⟩₃。

**解释与解读:** 该编号约定可能不同于量子软件使用的大小端顺序，编程时需检查。


<a id="EA1"></a>
**原版公式 (A1)，p.26：**

![原版公式 (A1)](assets/eqA1.png)


<a id="S102"></a>
**Source:** p.26 S102

**Original:** Appendix B. Pauli operator notation The Pauli group on a single-qubit, G1, is defined as the set of Pauli operators G1 = {± 11, ± i11, ± X, ± iX, ± Y, ± iY, ± Z, ± iZ}, (B1)

**中文:** 附录 B．Pauli 算符记号。单比特 Pauli 群 G₁={±I,±iI,±X,±iX,±Y,±iY,±Z,±iZ}〔式 (B1)〕。

**解释与解读:** 相位因子保证乘法封闭，例如 XZ=−iY。


<a id="EB1"></a>
**原版公式 (B1)，p.26：**

![原版公式 (B1)](assets/eqB1.png)


<a id="R067"></a>
**Source:** p.26 R067

**Original:** [67] Bravyi S, Kitaev A. Universal quantum computation with ideal c lifford gates and noisy ancillas. Physical Review A. 2005;71(2). Available from: https://doi.org/10.1103/physreva.71.022316.

**中文:** [67] 标题译名：利用理想 Clifford 门和带噪辅助态实现通用量子计算。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R068"></a>
**Source:** p.26 R068

**Original:** [68] Landahl AJ, Ryan-Anderson C. Quantum computing by color-c ode lattice surgery ; 2014.

**中文:** [68] 标题译名：通过色码晶格手术进行量子计算。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R069"></a>
**Source:** p.26 R069

**Original:** [69] Yoder TJ. Universal fault-tolerant quantum computation with bacon-shor codes. arXiv:170501686. 2017; .

**中文:** [69] 标题译名：利用 Bacon–Shor 码实现通用容错量子计算。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R070"></a>
**Source:** p.26 R070

**Original:** [70] Vasmer M, Browne DE. Universal quantum computing with 3d sur face codes. arXiv:180104255. 2018;.

**中文:** [70] 标题译名：利用三维表面码实现通用量子计算。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R071"></a>
**Source:** p.26 R071

**Original:** [71] Gambetta JM, Chow JM, Steffen M. Building logical qubits in a super conducting quantum computing system. npj Quantum Information. 2017;3( 1). Available from: https://doi.org/10.1038/s41534-016-0004-0 .

**中文:** [71] 标题译名：在超导量子计算系统中构建逻辑量子比特。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R072"></a>
**Source:** p.26 R072

**Original:** [72] Takita M, Cross A W, C ́ orcoles A, et al. Experimental demonstr ation of fault-tolerant state preparation with superconducting qubits. Physical Review Letters. 2017;119( 18).

**中文:** [72] 标题译名：利用超导量子比特实验演示容错态制备〔与 [52] 重复〕。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R073"></a>
**Source:** p.26 R073

**Original:** [73] Rist` e D, Poletto S, Huang MZ, et al. Detecting bit-flip errors in a logical qubit using stabilizer measurements. Nature Communications. 2015;6(1). Available from: https://doi.org/10.1038/ncomms7983.

**中文:** [73] 标题译名：利用稳定子测量检测逻辑量子比特中的比特翻转错误。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R074"></a>
**Source:** p.26 R074

**Original:** [74] Harty T, Allcock D, Ballance C, et al. High-fidelity preparation, ga tes, memory, and readout of a trapped-ion quantum bit. Physical Review Letters. 2014;113(22) .

**中文:** [74] 标题译名：囚禁离子量子比特的高保真制备、门操作、存储与读出。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R075"></a>
**Source:** p.26 R075

**Original:** [75] O’Gorman J, Campbell ET. Quantum computation with realistic mag ic-state factories. Physical Review A. 2017;95(3). Available from: https://doi.org/10.1103/physreva.95.032338.

**中文:** [75] 标题译名：使用现实魔态工厂的量子计算。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R076"></a>
**Source:** p.26 R076

**Original:** [76] Linke NM, Gutierrez M, Landsman KA, et al. Fault-tolerant quan tum error detection. Science Advances. 2017;3(10):e1701074. Available from: https://doi.org/10.1126/sciadv.1701074.

**中文:** [76] 标题译名：容错量子错误检测。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R077"></a>
**Source:** p.26 R077

**Original:** [77] Vuillot C. Is error detection helpful on IBM 5q chips? Quantum In formation and Computation. 2018;, Vol. 18, No. 11-12:0949–0964.

**中文:** [77] 标题译名：错误检测对 IBM 五比特芯片有帮助吗？。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R078"></a>
**Source:** p.26 R078

**Original:** [78] Harper R, Flammia ST. Fault-tolerant logical gates in the IBM qua ntum experience. Phys Rev Lett. 2019;122:080504. Available from: https://link.aps.org/doi/10.1103/PhysRevLett.122.080504.

**中文:** [78] 标题译名：IBM Quantum Experience 上的容错逻辑门。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R079"></a>
**Source:** p.26 R079

**Original:** [79] Wootton JR, Loss D. Repetition code of 15 qubits. Physical Rev iew A. 2018;97(5). Available from: https://doi.org/10.1103/physreva.97.052313.

**中文:** [79] 标题译名：十五量子比特重复码。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R080"></a>
**Source:** p.26 R080

**Original:** [80] Bombin H, Martin-Delgado MA. Optimal resources for topologica l two-dimensional stabilizer codes: Comparative study. Physical Review A. 2007;76(1 ). Available from: https://doi.org/10.1103/physreva.76.012305.

**中文:** [80] 标题译名：二维拓扑稳定子码的最优资源：比较研究。作者、期刊、出版信息及链接按左栏英文保留。


<a id="R081"></a>
**Source:** p.26 R081

**Original:** [81] Breuckmann NP, Terhal BM. Constructions and noise thresho ld of hyperbolic surface codes. IEEE Transactions on Information Theory. 2016;62(6):3731.

**中文:** [81] 标题译名：双曲表面码的构造与噪声阈值。作者、期刊、出版信息及链接按左栏英文保留。


<a id="page27"></a>
## PDF 第 27 页

[查看原始页](assets/page27.png)


<a id="S103"></a>
**Source:** p.27 S103

**Original:** where the ± 1 and ± i terms are included to ensure G1 is closed under multiplication and thus forms a legitimate group. In matrix form, the four Pauli operators are given by 11 = ( 1 0 0 1 ) , X = ( 0 1 1 0 ) , Y = ( 0 − i i 0 ) , Z = ( 1 0 0 − 1 ) . (B2) The general Pauli group, G, consists of the set of all operators that are formed from ten sor products of the matrices in G1. For example, the operator 11 ⊗ X ⊗ 11 ⊗ Y ∈ G (B3) is an element of the four-qubit Pauli group. The support of a Pauli operator is given by the list of its non-identity elements. For example, the support of the P auli operator in equation (B3) is X2Y4 where the indices point to the qubit each element acts on. In t his review, Pauli errors are always written in terms of their support. As an example, we would say that the bit-flip error X2 acts on the two-qubit basis element |00⟩ as follows X2 |00⟩ = |01⟩.

**中文:** 包含 ±1、±i 是为使 G₁ 在乘法下封闭，从而构成群。I、X、Y、Z 的矩阵同式 (6)〔这里为式 (B2)〕。一般 Pauli 群由这些矩阵的张量积组成。例如 I⊗X⊗I⊗Y 是四比特 Pauli 群的元素〔式 (B3)〕。算符的支撑是其非恒等作用的位置；此例简写 X₂Y₄，下标指出作用在哪个比特。本文始终按此方式书写 Pauli 错误，例如 X₂|00⟩=|01⟩。

**解释与解读:** 严格说 support 是位置集合 {2,4}，X₂Y₄ 同时写出了局域算符；本文宽松地混用。weight 则为支撑大小 2。


<a id="EB2"></a>
**原版公式 (B2)，p.27：**

![原版公式 (B2)](assets/eqB2.png)


<a id="EB3"></a>
**原版公式 (B3)，p.27：**

![原版公式 (B3)](assets/eqB3.png)


<a id="S104"></a>
**Source:** p.27 S104

**Original:** Appendix C. Quantum circuit notation Quantum circuit notation provides a useful way of represent ing quantum algorithms. This appendix introduces the basic elements of quantum circuit notation n ecessary to understand quantum error correction circuits.

**中文:** 附录 C．量子电路记号。量子电路是表示量子算法的方便方式，本附录介绍理解纠错电路所需的基本元素。

**解释与解读:** 本节图形保存在附录电路裁图，并可在原始 PDF 逐页核对。


<a id="S105"></a>
**Source:** p.27 S105

**Original:** C.1. Single qubit gates In quantum circuit representation of quantum algorithms ea ch qubit in the quantum register is assigned a wire. These wires are labelled with quantum gates from left-to-right in the order in which they are applied during the quantum computation. As an example, consider the quantum computation described by the application of the unitary ope ration U = X1Z1 to a general qubit state, |ψ⟩ = α |0⟩ + β |1⟩ U =X1Z1 − − − − − →X1Z1 |ψ⟩ = α |1⟩ − β |0⟩ . (C1) The quantum circuit for the above computation on a single-qu bit is shown below |ψ⟩ Z X XZ |ψ⟩ , where the input state is on the left and the output on the right . Note that the Z-gate is placed before the X-gate as it is applied first. An important single-qubit gate for quantum error correctio n (and quantum algorithms in general) is the Hadamard gate which is defined in matrix-form as H = ( 1 1 1 − 1 ) . (C2)

**中文:** C.1．单比特门。电路中每个量子比特对应一条线，门从左到右按时间顺序排列。例如 U=X₁Z₁ 作用于 |ψ⟩=α|0⟩+β|1⟩，得到 X₁Z₁|ψ⟩=α|1⟩−β|0⟩〔式 (C1)〕。图中输入在左，输出在右；Z 门放在 X 门前，因为 Z 先作用。重要单比特门 Hadamard 的原文矩阵为 H=[[1,1],[1,−1]]〔式 (C2)，按原文保留〕。

**解释与解读:** 原式 (C2) 漏写 1/√2，正确幺正门为 H=(1/√2)[[1,1],[1,−1]]。矩阵乘法先作用最右边因子。


<a id="EC1"></a>
**原版公式 (C1)，p.27：**

![原版公式 (C1)](assets/eqC1.png)


<a id="EC2"></a>
**原版公式 (C2)，p.27：**

![原版公式 (C2)](assets/eqC2.png)


<a id="AFC1"></a>
### 附录 C.1：先 Z 后 X 的单比特电路

**Placed near:** S105  
**Source:** p.27 AFC1

![附录 C.1：先 Z 后 X 的单比特电路](assets/afc1.png)

**Original caption:** 附录 C.1：先 Z 后 X 的单比特电路

**中文图注:** 附录 C.1：先 Z 后 X 的单比特电路

**Reading note:** 原始电路裁图；相邻正文已提供中英文对照。


<a id="page28"></a>
## PDF 第 28 页

[查看原始页](assets/page28.png)


<a id="S106"></a>
**Source:** p.28 S106

**Original:** The Hadamard gate has the following effect on the computationa l basis states H |0⟩ = 1√ 2 (|0⟩ + |1⟩), H |1⟩ = 1√ 2 (|0⟩ − | 1⟩). (C3)

**中文:** Hadamard 对计算基的作用为 H|0⟩=(|0⟩+|1⟩)/√2、H|1⟩=(|0⟩−|1⟩)/√2〔式 (C3)〕。

**解释与解读:** 式 (C3) 本身有正确归一化，可与前页矩阵相互校验。


<a id="EC3"></a>
**原版公式 (C3)，p.28：**

![原版公式 (C3)](assets/eqC3.png)


<a id="S107"></a>
**Source:** p.28 S107

**Original:** C.2. Multi-qubit gates A gate spanning two wires in a quantum circuit represents a mu lti-qubit operation. As an example, the quantum circuit for the operation U = X1X2 applied the state |ψ⟩ = |00⟩ is given by |0⟩ |0⟩ X1X2 |1⟩ |1⟩ .

**中文:** C.2．多比特门。跨越多条线路的门表示多比特操作。例如图中的 U=X₁X₂ 把 |00⟩ 变为 |11⟩。

**解释与解读:** 这里 X₁X₂=X⊗X，可分解为两个单比特门；跨线绘制不必意味着它是纠缠门。


<a id="AFC2"></a>
### 附录 C.2：X₁X₂ 作用于 |00⟩

**Placed near:** S107  
**Source:** p.28 AFC2

![附录 C.2：X₁X₂ 作用于 |00⟩](assets/afc2.png)

**Original caption:** 附录 C.2：X₁X₂ 作用于 |00⟩

**中文图注:** 附录 C.2：X₁X₂ 作用于 |00⟩

**Reading note:** 原始电路裁图；相邻正文已提供中英文对照。


<a id="S108"></a>
**Source:** p.28 S108

**Original:** C.3. Controlled-gates A controlled gate is a gate whose action is conditional on the value of a ‘control’ qubit. In general, controlled gates are represented as follows in quantum circ uit notation |C⟩ |T ⟩ G . In the above circuit, the top qubit C is the control and the lower qubit T is the target. The singlequbit G-gate is applied to the target if the control qubit is set to |C⟩ = |1⟩. If the control qubit is set to |C⟩ = 0, the G-gate is not applied to the target. A commonly occurring gate in quantum error correction is the controlled-NOT ( CNOT ) gate. In this review, we use the two equivalent symbols for the CNOT gate = X .

**中文:** C.3．受控门。受控门是否作用取决于控制比特的值。图中上方 C 为控制、下方 T 为目标；若 C=|1⟩，便对 T 施加 G，若 C=|0⟩则不施加。纠错中常见的是受控非门 CNOT；本文给出两种等价画法。

**解释与解读:** 若控制处于叠加，受控操作按线性性作用于两个分支，不是先暗中测量控制比特。


<a id="AFC3"></a>
### 附录 C.3：受控 G 门

**Placed near:** S108  
**Source:** p.28 AFC3

![附录 C.3：受控 G 门](assets/afc3.png)

**Original caption:** 附录 C.3：受控 G 门

**中文图注:** 附录 C.3：受控 G 门

**Reading note:** 原始电路裁图；相邻正文已提供中英文对照。


<a id="AFC4"></a>
### 附录 C.3：CNOT 的两种记号

**Placed near:** S108  
**Source:** p.28 AFC4

![附录 C.3：CNOT 的两种记号](assets/afc4.png)

**Original caption:** 附录 C.3：CNOT 的两种记号

**中文图注:** 附录 C.3：CNOT 的两种记号

**Reading note:** 原始电路裁图；相邻正文已提供中英文对照。


<a id="S109"></a>
**Source:** p.28 S109

**Original:** C.4. Measurement in the computation basis In all the circuits in this review measurement is performed i n the computation basis. As an example, consider the following quantum circuit for generating random numbers (the ‘Hello World’ of quantum computing) |0⟩ H . where the computational basis measurement is depicted by th e gate to the right. The above circuit outputs ‘0’ or ‘1’ with equal probability. The double lines a t the end of the circuit indicate that the output is classical information.

**中文:** C.4．计算基测量。本文所有电路都在计算基读出。例图为量子随机数生成：|0⟩ 先过 H，再测量，以相同概率输出 0 或 1。电路末端双线表示输出已是经典信息。

**解释与解读:** 通过测量前加 H，可用计算基硬件间接测 X。稳定子提取同样把多体本征值转移到可读出的辅助比特上。


<a id="AFC5"></a>
### 附录 C.4：H 后测量的随机数电路

**Placed near:** S109  
**Source:** p.28 AFC5

![附录 C.4：H 后测量的随机数电路](assets/afc5.png)

**Original caption:** 附录 C.4：H 后测量的随机数电路

**中文图注:** 附录 C.4：H 后测量的随机数电路

**Reading note:** 原始电路裁图；相邻正文已提供中英文对照。


<a id="page29"></a>
## PDF 第 29 页

[查看原始页](assets/page29.png)


<a id="S110"></a>
**Source:** p.29 S110

**Original:** Appendix D. Commutation properties for Pauli operators The elements of the Pauli group have eigenvalues {± 1, ± i}. As a result, Pauli errors either commute or anti-commute with one another. In this appendix, we outli ne how to determine whether Pauli operators commute with one another.

**中文:** 附录 D．Pauli 算符的对易性质。Pauli 群元素的本征值属于 {±1,±i}；Pauli 串两两要么对易、要么反对易。本附录说明如何判断。

**解释与解读:** 可测稳定子通常取厄米且平方为 I 的 Pauli 串，其结果为 ±1；含 ±i 的群元素不能直接作为厄米可观测量。


<a id="S111"></a>
**Source:** p.29 S111

**Original:** First, recall that two operators, Fi and Fj, commute if FiFj = FjFi, and anti-commute if FiFj = (− 1)Fj Fi. For single-qubit Pauli-operators, we see that all pairs of distinct operators anti-commute X1Z1 = − Z1X1, X 1Y1 = − Y1X1, Z 1Y1 = − Y1Z1. (D1)

**中文:** 若 F_iF_j=F_jF_i，两算符对易；若 F_iF_j=−F_jF_i，则反对易。单比特不同的非恒等 Pauli 两两反对易：X₁Z₁=−Z₁X₁，X₁Y₁=−Y₁X₁，Z₁Y₁=−Y₁Z₁〔式 (D1)〕。

**解释与解读:** I 与所有算符对易，所以原文“不同算符”需理解为不同的非恒等 X、Y、Z。


<a id="ED1"></a>
**原版公式 (D1)，p.29：**

![原版公式 (D1)](assets/eqD1.png)


<a id="S112"></a>
**Source:** p.29 S112

**Original:** Now consider the operators Z1Z2 and X1X2. These multi-qubit operators commute as Z1Z2X1X2 = Z1X1Z2X2 = (− 1)X1Z1(− 1)X2Z2 = X1X2Z1Z2. (D2)

**中文:** 考虑 Z₁Z₂ 与 X₁X₂：把不同位置因子交换不产生符号；在位置 1、2 各交换一次 X 与 Z，产生两个负号，故 Z₁Z₂X₁X₂=X₁X₂Z₁Z₂〔式 (D2)〕。

**解释与解读:** 偶数个局域反对易 → 全局对易。


<a id="ED2"></a>
**原版公式 (D2)，p.29：**

![原版公式 (D2)](assets/eqD2.png)


<a id="S113"></a>
**Source:** p.29 S113

**Original:** In general, two Pauli operators will commute with one anothe r if they intersect non-trivially on an even number of qubits as above. Conversely, if the number o f non-trivial intersections is odd, then the two operators anti-commute. As an example, conside r the two operators X1Z2Z3Z5X7 and X1X2X5Z7. These operators intersect on the qubits 1, 2, 5 and 7. Howeve r, the intersection on qubit 1 is trivial as both operators apply the same X-gate to that qubit. The number of non-trivial intersections that remain is therefore three. As the two ope rators intersect non-trivially an odd number of times, the two operators anti-commute.

**中文:** 一般地，若两 Pauli 串在偶数个位置非平凡交叠则对易，奇数个则反对易。例如 X₁Z₂Z₃Z₅X₇ 与 X₁X₂X₅Z₇ 共同作用于 1、2、5、7；位置 1 都是 X，为平凡交叠；剩余 2、5、7 三处非平凡交叠，因此反对易。

**解释与解读:** 这是检查表面码校验与逻辑算符的手算工具；二元辛表示可把该规则化成向量内积。


## 术语表

| English | 中文 | 说明 |
|---|---|---|
| quantum error correction | 量子纠错 | 不读取未知逻辑内容而恢复信息 |
| physical / logical qubit | 物理／逻辑量子比特 | 多个物理系统共同编码一个或多个逻辑自由度 |
| codespace | 码空间 | 全部稳定子的共同 +1 本征空间 |
| stabilizer / generator | 稳定子／生成元 | 约束与其独立生成集合 |
| syndrome | 综合征 | 稳定子测量结果组成的经典比特串 |
| code distance | 码距 | 最小非平凡逻辑 Pauli 权重 |
| weight / support | 权重／支撑 | 非 I 作用数／位置集合 |
| decoder | 解码器 | 由综合征估计恢复的经典程序 |
| degeneracy | 简并性 | 不同物理错误可以具有等价逻辑作用 |
| threshold | 阈值 | 指定噪声、电路、解码器下的可扩展抑错分界 |
| fault tolerance | 容错 | 控制电路故障传播、保持可恢复能力 |
| postselection | 后选择 | 按测量结果保留部分运行样本 |
| transversal gate | 横向门 | 限制故障跨码块传播的门结构 |
| magic state | 魔态 | 补充非 Clifford 计算资源 |
| lattice surgery | 晶格手术 | 通过合并／分裂码片进行逻辑操作 |
| qLDPC | 量子低密度奇偶校验码 | 校验与比特的关联度受限；不自动保证几何局域 |

## 阅读提示与延伸

两比特检测码展示测量为什么不破坏逻辑信息；三比特码展示综合征如何定位受限错误；四比特码展示一般 Pauli 检测；Shor 码展示简并恢复；表面码将其转换成局域几何构造。完整推导、局限与比较见 [详细解读](analysis.md) 和 [相关工作](related_work.md)。
