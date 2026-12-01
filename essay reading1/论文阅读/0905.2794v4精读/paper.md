# 量子纠错入门：中英文全文对照与精读

Quantum Error Correction for Beginners
**作者：** Simon J. Devitt · William J. Munro · Kae Nemoto（按本地PDF顺序）

**单位：** National Institute of Informatics, Tokyo · NTT Basic Research Laboratories, Atsugi, Japan；日本国立信息学研究所（东京）· NTT基础研究实验室（厚木）
**底本：** 用户提供的41页PDF，页边标记arXiv:0905.2794v4（2013-06-21）；首页另印2024-11-26。正式论文：Reports on Progress in Physics 76, 076001 (2013)。[arXiv记录](https://arxiv.org/abs/0905.2794) · [出版DOI](https://doi.org/10.1088/0034-4885/76/7/076001)。本地页数、图数及首页日期与网页注释存在差别，详见翻译说明。
**阅读方式：** [三栏HTML阅读版](reader.html)将英文、中文和解读并排。[详细分析与11篇相关工作](analysis.md)补充推导、限制和学习路线。Original是PDF抽取正文，修复断行与连字；中文侧重保留技术含义，并重新排版公式。英文公式的分数、上下标可能在文本抽取中展平，应点原页图像或PDF核对。解读栏均为阅读者补充。
## 页面与章节索引

| PDF页 | 定位 |
|---|---|
| 1 | [摘要 Abstract](#S001) · [原页图像](assets/pages/p01.jpg) |
| 2 | [I. 引言 Introduction](#S003) · [原页图像](assets/pages/p02.jpg) |
| 3 | [I. 引言 Introduction](#S010) · [原页图像](assets/pages/p03.jpg) |
| 4 | [II. 预备知识 Preliminaries](#S016) · [原页图像](assets/pages/p04.jpg) |
| 5 | [III. 量子错误：原因与影响](#S025) · [原页图像](assets/pages/p05.jpg) |
| 6 | [III. 量子错误：原因与影响](#S034) · [原页图像](assets/pages/p06.jpg) |
| 7 | [III. 量子错误：原因与影响](#S042) · [原页图像](assets/pages/p07.jpg) |
| 8 | [IV. 三比特码 The 3-qubit code](#S047) · [原页图像](assets/pages/p08.jpg) |
| 9 | [IV. 三比特码 The 3-qubit code](#S053) · [原页图像](assets/pages/p09.jpg) |
| 10 | [IV. 三比特码 The 3-qubit code](#S058) · [原页图像](assets/pages/p10.jpg) |
| 11 | [V. Shor九比特码](#S063) · [原页图像](assets/pages/p11.jpg) |
| 12 | [VI. 量子检错 Quantum error detection](#S067) · [原页图像](assets/pages/p12.jpg) |
| 13 | [VII. 稳定子形式 Stabiliser formalism](#S072) · [原页图像](assets/pages/p13.jpg) |
| 14 | [VIII. 稳定子码的制备与纠错](#S076) · [原页图像](assets/pages/p14.jpg) |
| 15 | [VIII. 稳定子码的制备与纠错](#S081) · [原页图像](assets/pages/p15.jpg) |
| 16 | [VIII. 稳定子码的制备与纠错](#S084) · [原页图像](assets/pages/p16.jpg) |
| 17 | [IX. 量子错误的离散化 Digitization](#S090) · [原页图像](assets/pages/p17.jpg) |
| 18 | [IX. 量子错误的离散化 Digitization](#S093) · [原页图像](assets/pages/p18.jpg) |
| 19 | [IX. 量子错误的离散化 Digitization](#S102) · [原页图像](assets/pages/p19.jpg) |
| 20 | [X. 容错纠错与阈值定理](#S107) · [原页图像](assets/pages/p20.jpg) |
| 21 | [X. 容错纠错与阈值定理](#S113) · [原页图像](assets/pages/p21.jpg) |
| 22 | [X. 容错纠错与阈值定理](#S118) · [原页图像](assets/pages/p22.jpg) |
| 23 | [X. 容错纠错与阈值定理](#S121) · [原页图像](assets/pages/p23.jpg) |
| 24 | [XI. 编码数据上的容错逻辑门](#S127) · [原页图像](assets/pages/p24.jpg) |
| 25 | [XI. 编码数据上的容错逻辑门](#S130) · [原页图像](assets/pages/p25.jpg) |
| 26 | [XI. 编码数据上的容错逻辑门](#S133) · [原页图像](assets/pages/p26.jpg) |
| 27 | [XII. 逻辑态制备的容错电路](#S137) · [原页图像](assets/pages/p27.jpg) |
| 28 | [XIII. 丢失保护 Loss protection](#S144) · [原页图像](assets/pages/p28.jpg) |
| 29 | [XIII. 丢失保护 Loss protection](#S147) · [原页图像](assets/pages/p29.jpg) |
| 30 | [完整容错制备电路（全页图17）](#F017) · [原页图像](assets/pages/p30.jpg) |
| 31 | [XIII. 丢失保护 Loss protection](#S151) · [原页图像](assets/pages/p31.jpg) |
| 32 | [XIV. 子系统码与拓扑码](#S159) · [原页图像](assets/pages/p32.jpg) |
| 33 | [XIV. 子系统码与拓扑码](#S165) · [原页图像](assets/pages/p33.jpg) |
| 34 | [XIV. 子系统码与拓扑码](#S171) · [原页图像](assets/pages/p34.jpg) |
| 35 | [XIV. 子系统码与拓扑码](#S176) · [原页图像](assets/pages/p35.jpg) |
| 36 | [XIV. 子系统码与拓扑码](#S180) · [原页图像](assets/pages/p36.jpg) |
| 37 | [XV. 结论与展望](#S183) · [原页图像](assets/pages/p37.jpg) |
| 38 | [XVI. 致谢 Acknowledgments](#S189) · [原页图像](assets/pages/p38.jpg) |
| 39 | [原参考文献](#R040) · [原页图像](assets/pages/p39.jpg) |
| 40 | [原参考文献](#R083) · [原页图像](assets/pages/p40.jpg) |
| 41 | [原参考文献](#R124) · [原页图像](assets/pages/p41.jpg) |

## 摘要 Abstract


<a id="S001"></a>

**Source:** p.1 S001 · [原页](assets/pages/p01.jpg)

**Original:** Quantum error correction (QEC) and fault-tolerant quantum computation represent one of the most vital theoretical aspect of quantum information processing. It was well known from the early developments of this exciting field that the fragility of coherent quantum systems would be a catastrophic obstacle to the development of large scale quantum computers. The introduction of quantum error correction in 1995 showed that active techniques could be employed to mitigate this fatal problem. However, quantum error correction and fault-tolerant computation is now a much larger field and many new codes, techniques, and methodologies have been developed to implement error correction for large scale quantum algorithms. In response, we have attempted to summarize the basic aspects of quantum error correction and fault-tolerance, not as a detailed guide, but rather as a basic introduction. This development in this area has been so pronounced that many in the field of quantum information, specifically researchers who are new to quantum information or people focused on the many other important issues in quantum computation, have found it difficult to keep up with the general formalisms and methodologies employed in this area. Rather than introducing these concepts from a rigorous mathematical and computer science framework, we instead examine error correction and fault-tolerance largely through detailed examples, which are more relevant to experimentalists today and in the near future.

**中文:** 量子纠错（QEC）与容错量子计算是量子信息处理最关键的理论内容之一。早在这一领域发展初期，人们就已认识到，相干量子系统的脆弱性将严重阻碍大规模量子计算机的实现。1995年量子纠错的提出表明，可以利用主动技术缓解这一致命问题。然而，如今量子纠错与容错计算已发展成更大的领域，出现了许多新编码、技术和方法，以支持大规模量子算法的纠错。因此，我们尝试概述量子纠错和容错的基本内容，提供基础入门，而非详尽指南。该方向发展迅速，许多量子信息研究者，尤其是初入领域者或关注量子计算其他重要问题的人，难以跟上常用的通用形式体系与方法。本文不从严格的数学和计算机科学框架引入概念，而主要通过详细实例讨论纠错和容错；这些例子与当前及近期实验研究更为相关。

**解读（阅读者补充）:** 这是教学型综述，没有单一新算法或新实验。阅读目标是建立从噪声模型、编码、综合征到容错电路的完整联系。


## I. 引言 Introduction


<a id="S002"></a>

**Source:** p.1 S002 · [原页](assets/pages/p01.jpg)

**Original:** I. INTRODUCTION The micro-computer revolution of the late 20th century has arguably been of greater impact to the world than any other technological revolution in history. The advent of transistors, integrated circuits, and the modern microprocessor has spawned literally hundreds of devices from pocket calculators to the iPod, all now integrated through

**中文:** I. 引言。20世纪末的微型计算机革命，对世界的影响可能超过历史上其他任何技术革命。晶体管、集成电路和现代微处理器催生了从袖珍计算器到iPod等数百种设备，如今这些设备通过……

**解读（阅读者补充）:** 本段跨p.1–2；下页继续。iPod等例子体现原稿的年代背景。


<a id="S003"></a>

**Source:** p.2 S003 · [原页](assets/pages/p02.jpg)

**Original:** an extensive worldwide communications system. However, as we enter the 21st century ever increasing computational power is driving us quickly to the realm where quantum physics dominates. The component size of individual transistors on modern microprocessors are becoming so small that quantum effects will soon begin to dominate. Unfortunately, quantum mechanical behaviour will tend to result in unpredictable and unwanted operation in classical microprocessor designs. We therefore have two choices: keep trying to suppressing quantum effects in classically fabricated electronics or move to the field of quantum information processing (QIP) where we exploit them. This leads to a paradigm shift in the way we view and process information and has commanded considerable interest from physicists, engineers, computer scientists and mathematicians. The counter-intuitive and strange rules of quantum physics offers enormous possibilities for information processing and the development of a large scale quantum computer is the holy grail for many researchers worldwide.

**中文:** ……覆盖全球的广泛通信系统相互连接。然而，进入21世纪后，不断增强的计算能力正迅速把我们带向量子物理占主导的领域。现代微处理器中单个晶体管的尺寸越来越小，量子效应将很快占据重要地位。不幸的是，量子行为往往使经典微处理器产生不可预测且不希望出现的操作。因此，我们有两种选择：继续抑制经典电子器件中的量子效应，或转向利用这些效应的量子信息处理（QIP）。后者改变了我们理解和处理信息的方式，吸引了物理学家、工程师、计算机科学家和数学家的关注。量子物理反直觉且奇特的规则，为信息处理提供了巨大可能；建造大规模量子计算机成为世界各地许多研究者追求的目标。

**解读（阅读者补充）:** 这是引言的动机叙述，并非对半导体尺寸或量子优势作定量预测。


<a id="S004"></a>

**Source:** p.2 S004 · [原页](assets/pages/p02.jpg)

**Original:** While the advent of Shor’s algorithm (Sho97) certainly spawned great interest in quantum information processing, demonstrating that quantum algorithms could be far more efficient than those used in classical computing, there was a great deal of debate surrounding the practicality of building a large scale, controllable, quantum system. It was well known even before the introduction of quantum information that coherent quantum states were extremely fragile and many believed that to maintain large, multi-qubit, coherent quantum states for a long enough time to complete any quantum algorithm was unrealistic (Unr95). Additionally, classical error correction techniques are intrinsically based on a digital framework, unlike quantum computing where the readout of qubits is digital but actual manipulations are analogue. Therefore, how can we adapt the vast knowledge gained from classical coding theory to the quantum regime?

**中文:** Shor算法（Sho97）的出现表明，量子算法可以比经典算法高效得多，因而引发了量子信息处理的研究热潮；但人们仍广泛争论大规模可控量子系统是否能实际建造。量子信息概念出现之前，相干量子态的脆弱性就已为人所知；许多人认为，让大规模多量子比特系统保持相干足够长时间以完成量子算法，并不现实（Unr95）。此外，经典纠错本质上建立在数字框架上；量子计算虽有离散读出，其实际操控却是模拟的。因此，如何将经典编码理论积累的知识迁移到量子领域？

**解读（阅读者补充）:** “模拟操控”指幅度、相位和旋转角连续，不能简单套用经典比特翻转模型。


<a id="S005"></a>

**Source:** p.2 S005 · [原页](assets/pages/p02.jpg)

**Original:** Starting in 1995, several papers appeared, in rapid succession, proposing codes which were appropriate to perform error correction on quantum data (Sho95; Ste96a; CS96; LMPZ96; BSW96). This was a key theoretical development needed to convince the general community that quantum computation was indeed a possibility. Since this initial introduction, the progress in this field has been extensive.

**中文:** 从1995年开始，多篇论文接连提出了适用于量子数据纠错的编码（Sho95; Ste96a; CS96; LMPZ96; BSW96）。这一关键理论进展使学界相信量子计算确实可能实现。自最初提出以来，该领域取得了广泛进展。

**解读（阅读者补充）:** Shor九比特码首先解决原则可行性，随后CSS码、五比特码和稳定子理论形成通用工具。


<a id="S006"></a>

**Source:** p.2 S006 · [原页](assets/pages/p02.jpg)

**Original:** Initial research on error correction focused heavily on developing quantum codes (Ste96c; Ste96b; Got96; PVK97; KL97; Kni96), introducing a more rigorous theoretical framework for the structure, properties and operation of QEC (BSW96; KL00; CRSS98; Got97; CG97; KLV00). Additionally, the introduction of concepts such as fault-tolerant quantum computation (Sho96; DS96; Got98; KLZ98; Got00) leading directly to the threshold theorem for concatenated QEC (KLZ96; ABO97).

**中文:** 早期纠错研究主要发展量子编码（Ste96c; Ste96b; Got96; PVK97; KL97; Kni96），并为量子纠错的结构、性质和操作建立更严格的理论框架（BSW96; KL00; CRSS98; Got97; CG97; KLV00）。容错量子计算等概念的引入（Sho96; DS96; Got98; KLZ98; Got00），进一步直接导向级联量子纠错的阈值定理（KLZ96; ABO97）。

**解读（阅读者补充）:** 码能纠正存储错误，尚不足以保证带噪声的纠错电路本身可靠；这是容错理论补上的环节。


<a id="S007"></a>

**Source:** p.2 S007 · [原页](assets/pages/p02.jpg)

**Original:** In more recent years, QEC protocols have been developed for various systems, such as, continuous variables (LS98; Bra98; vL08; ATK+09), ion-traps and other systems containing motional degrees of freedom (ST00), adiabatic computation (JFS06) and globally controlled quantum computers (BBK03). Work also continues on not only developing better (and in some ways, more technologically useful) protocols such as subsystem codes (KLP05; KLPL06; Bac06) and topological codes (Kit97; DKLP02; BMD06; BMD07b; BMD07a; RHG07; FSG09). Advanced techniques to analyse faulttolerant thresholds (AGP08; PR12; BMD08; BAO +12) have also been developed to implement error correction in a fault-tolerant manner with concatenated codes (Ste97a; Ste02; DA07; Kni05) and topological codes (BMD07b; KBAMD10; Bom11).

**中文:** 此后，量子纠错方案扩展到连续变量（LS98; Bra98; vL08; ATK+09）、离子阱及其他含运动自由度的系统（ST00）、绝热计算（JFS06）和全局控制的量子计算机（BBK03）。人们继续发展更好的、在某些方面也更实用的方案，例如子系统码（KLP05; KLPL06; Bac06）和拓扑码（Kit97; DKLP02; BMD06; BMD07b; BMD07a; RHG07; FSG09）。也出现了分析容错阈值的高级方法（AGP08; PR12; BMD08; BAO+12），以及以容错方式实现级联码（Ste97a; Ste02; DA07; Kni05）和拓扑码纠错的方法（BMD07b; KBAMD10; Bom11）。

**解读（阅读者补充）:** “近年”指该综述形成时的研究时期，不代表2026年的前沿概况。


<a id="S008"></a>

**Source:** p.2 S008 · [原页](assets/pages/p02.jpg)

**Original:** Along with QEC, other methods of protecting quantum information were also developed. These other techniques would technically be placed in a separate category of error suppression rather than error correction. The distinction between error suppression and error correction is also known as passive and active QEC, the latter terminology is much more prevalent in the theoretical community. The most well known techniques of error suppression are protocols such as decoherence free subspaces (DFS) (PSE96; DG97; LCW98; DG98b; ZR97b; ZR97a; DG98a; LW03). DFS protocols are passive, encoding information in a subspace which is invariant under the dynamics that generate errors. Active methods for error suppression include applying repeated rotations to qubits such that these rotations, combined with the natural dynamics that induce errors partially cancel. These methods were initially referred to as Bang-Bang control (VL98; VT99; Zan99) and developed primarily for NMR systems. In recent years these techniques have been further generalized and optimized for use in essentially all quantum information processing systems (VKL99; FLP04; VK03; VK05; KL05; Uhr07). These more advanced techniques are now routinely categorized as dynamical decoupling protocols. As with QEC, this field is vast, incorporating well established ideas from quantum control to create specially designed control sequences to suppress errors before more resource intensive encoding is applied.

**中文:** 除量子纠错外，人们也发展了其他保护量子信息的方法。这些技术更准确地属于错误抑制，而非错误纠正。两者的区别也常被称为被动和主动量子纠错，后者的术语在理论研究中更常见。最知名的错误抑制方案之一是无退相干子空间（DFS）（PSE96; DG97; LCW98; DG98b; ZR97b; ZR97a; DG98a; LW03）：把信息编码在产生错误的动力学下保持不变的子空间中，属于被动保护。主动错误抑制则反复对量子比特施加旋转，使这些旋转与自然致错动力学部分抵消。这些最初称为Bang-Bang控制的方法（VL98; VT99; Zan99）主要针对核磁共振系统发展；后来被推广和优化，应用于几乎所有量子信息处理平台（VKL99; FLP04; VK03; VK05; KL05; Uhr07），通常统称为动力学解耦。与量子纠错一样，该方向内容庞大，利用量子控制中的成熟思想设计控制序列，在采用资源消耗较大的编码之前先抑制错误。

**解读（阅读者补充）:** 动力学解耦降低底层噪声，主动QEC提取并利用综合征；二者可以结合。


<a id="S009"></a>

**Source:** p.2 S009 · [原页](assets/pages/p02.jpg)

**Original:** This review deals exclusively with the concepts of QEC and fault-tolerant quantum computation. Many papers have reviewed error correction and faulttolerance (Got97; NC00; Got02; KLA +02; Ste01; Got09), however to cater for a large audience, we attempt to describe QEC and fault-tolerance in a more basic manner, largely through examples. Instead of providing a more rigorous review of error correction, we instead focus on more practical issues involved when working with these ideas. For those who have recently begun investigating quantum information processing or those who are focused on other important theoretical and/or experimental aspects related to quantum computing, searching through this enormous collection of work is daunting es-

**中文:** 本文只讨论量子纠错与容错量子计算。已有许多综述（Got97; NC00; Got02; KLA+02; Ste01; Got09），但为照顾更广泛的读者，我们尽量通过实例，以基础方式说明这些概念。本文不追求严格全面的纠错综述，而更关注实际使用这些思想时遇到的问题。对刚开始研究量子信息处理、或主要关注量子计算其他理论与实验问题的人来说，在庞大文献中检索会令人望而生畏，尤其……

**解读（阅读者补充）:** 段落跨p.2–3；作者主动限定了本文的数学严谨度和覆盖范围。


<a id="S010"></a>

**Source:** p.3 S010 · [原页](assets/pages/p03.jpg)

**Original:** pecially if a basic working knowledge of QEC is all that is required. This review of the basic aspects of QEC and fault-tolerance is designed to allow those with little knowledge of the field to quickly become accustomed to the various techniques and tricks that are commonly used. The examples in this review are selected due to their relative simplicity. For individuals seriously interested in examining new ideas for QEC and fault-tolerant computation we strongly advise that the references cited throughout are consulted.

**中文:** ……当所需的只是量子纠错的基本工作知识时。本文旨在帮助对该方向了解较少的读者迅速熟悉常用技术和技巧。所选实例主要考虑了相对简单这一点。如果有意研究量子纠错与容错计算的新思想，我们强烈建议进一步查阅文中引文。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S011"></a>

**Source:** p.3 S011 · [原页](assets/pages/p03.jpg)

**Original:** We begin the discussion in section II where we describe some preliminary concepts on the required properties of any quantum error correcting protocol. In section III we review some basic noise models from the context of how they influence quantum algorithms. Section IV introduces quantum error correction through the traditional example of the 3-qubit code, illustrating the circuits used for encoding and correction and why the principle of redundant encoding suppresses the failure of encoded qubits. Sections V and VI introduce the first examples of complete quantum codes, Shor’s 9-qubit code and a 4- qubit error detection code. Sections VII and VIII introduces the stabiliser formalism, demonstrating how QEC circuits are synthesized once the structure of the code is known. In section IX we briefly return to noise models and relate the abstract analysis of QEC, where errors are assumed to be discrete and probabilistic, to some of the physical mechanisms which can cause errors. Sections X and XI introduce the concept of fault-tolerant error correction, the threshold theorem and how logical gate operations can be applied directly to encoded data. We then move onto circuit synthesis in section XII, presenting a fault-tolerant circuit design for state preparation using the 7-qubit Steane code as a representative example. Finally, in section XIV, we review specific codes for qubit loss and examine two more modern techniques for error correction. We briefly examine quantum subsystem codes (KLP05; KLPL06; Bac06) and topological surface codes (DKLP02; FSG09) due to both their theoretical elegance and their increasing relevance in quantum architecture designs (IFI+02; DFS+09; SJ09; MLFY10).

**中文:** 第II节先介绍纠错方案需要具备的基本性质；第III节从量子算法受影响的角度讨论基本噪声模型。第IV节通过传统的三比特码引入量子纠错，说明编码和纠错电路，以及冗余编码为何降低失败概率。第V、VI节介绍Shor九比特码和四比特检错码。第VII、VIII节引入稳定子形式，展示已知码结构后如何合成纠错电路。第IX节重新讨论噪声模型，将离散、概率性的抽象错误分析与实际致错机制联系起来。第X、XI节讨论容错纠错、阈值定理及对编码数据直接施加逻辑门。第XII节以七比特Steane码为例，给出容错态制备电路。最后讨论量子比特丢失的专门编码，以及子系统码（KLP05; KLPL06; Bac06）和拓扑表面码（DKLP02; FSG09）；它们既有理论优美性，也越来越适合量子计算体系结构（IFI+02; DFS+09; SJ09; MLFY10）。

**解读（阅读者补充）:** 原文把丢失保护并入“第XIV节”的路线描述，但目录中丢失保护实际为第XIII节。译文不将此误写为新的章节事实。


## II. 预备知识 Preliminaries


<a id="S012"></a>

**Source:** p.3 S012 · [原页](assets/pages/p03.jpg)

**Original:** II. PRELIMINARIES Before discussing quantum errors and how they can be corrected, we first introduce the basics of qubits and quantum gates. We assume a basic working knowledge with quantum information (EJ96; NC00) and this brief discussion is used simply to define our notation for the remainder of this review.

**中文:** II. 预备知识。在讨论量子错误及其纠正方式之前，先介绍量子比特与量子门的基础。假定读者已具备量子信息的基本知识（EJ96; NC00）；这里主要统一后文记号。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S013"></a>

**Source:** p.3 S013 · [原页](assets/pages/p03.jpg)

**Original:** A. Basic structure of the qubit The fundamental unit of quantum information is the qubit. Unlike the classical bit, the qubit can exist in coherent superpositions of its two states, denoted as |0⟩ and|1⟩. These basis states can be, for example, photonic polarization, atomic spin states, electronic states of an ion or charge states of superconducting systems. An arbitrary state of an individual qubit,|φ⟩, can be expressed as, |φ⟩ = α|0⟩ + β|1⟩ (1) where|0⟩ and|1⟩ are the two orthonormal basis states of the qubit and |α|2 +|β|2 = 1. Quantum gate operations are represented by unitary operations acting on the Hilbert space of a collection of qubits. Unlike classical information processing, conservation of probability for quantum states require that all operations be reversible and hence unitary.

**中文:** A. 量子比特的基本结构。量子信息的基本单位是量子比特。与经典比特不同，它可以处于两个状态 $|0\rangle$ 和 $|1\rangle$ 的相干叠加。这些基态可由光子偏振、原子自旋、离子电子态或超导系统电荷态等实现。单个量子比特的任意态可写为
$$|\phi\rangle=\alpha|0\rangle+\beta|1\rangle.\tag{1}$$
两个基态正交归一，且 $|\alpha|^2+|\beta|^2=1$。量子门由作用在多个量子比特希尔伯特空间上的幺正算符表示。概率守恒要求这里讨论的量子门可逆，因此为幺正操作。

**解读（阅读者补充）:** “所有操作必须幺正”限于封闭系统的门操作；测量、复位和开放系统信道一般不是幺正的。


<a id="S014"></a>

**Source:** p.3 S014 · [原页](assets/pages/p03.jpg)

**Original:** When describing a quantum gate on an individual qubit, any dynamical operation, G, is a member of the unitary group U(2), which consists of all 2 × 2 matrices where G† = G−1. Up to a global (and unphysical) phase factor, any single qubit operation can be expressed as a linear combination of the generators of SU (2) as, G = cI σI + cxσx + cyσy + czσz (2) where, σx = ( 0 1 1 0 ) , σ y = (0 −i i 0 ) , σ z = (1 0 0 −1 ) , (3) are the Pauli matrices, σI is the 2 × 2 identity matrix, cI is a real number, and (cx, cy, cz) are complex numbers satisfying, |cI|2 +|cx|2 +|cy|2 +|cz|2 = 1, ℜ(cI c∗ x) +ℑ(cyc∗ z) = 0, ℜ(cI c∗ y) +ℑ(cxc∗ z) = 0, ℜ(cI c∗ z) +ℑ(cxc∗ y) = 0. (4) Hereℜ andℑ are the real and imaginary components respectively.

**中文:** 对单量子比特，任意幺正门 $G\in U(2)$，即满足 $G^\dagger=G^{-1}$ 的 $2\times2$ 矩阵。忽略不具物理意义的整体相位，可将其写成泡利基上的线性组合：
$$G=c_I I+c_xX+c_yY+c_zZ.\tag{2}$$
泡利矩阵为
$$X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad Y=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\quad Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.\tag{3}$$
$I$ 为单位矩阵；原文选 $c_I$ 为实数，其余为复数，并列出约束：
$$|c_I|^2+|c_x|^2+|c_y|^2+|c_z|^2=1,$$
$$\Re(c_Ic_x^*)+\Im(c_yc_z^*)=0,\quad\Re(c_Ic_y^*)+\Im(c_xc_z^*)=0,\quad\Re(c_Ic_z^*)+\Im(c_xc_y^*)=0.\tag{4}$$
其中 $\Re$、$\Im$ 分别表示实部、虚部。

**解读（阅读者补充）:** 需要区分“任意矩阵可在泡利基展开”和“展开系数对应幺正矩阵”。原文式(4)混合项的符号需谨慎，分析文件给出直接由 $GG^\dagger=I$ 得到的检验形式。


<a id="S015"></a>

**Source:** p.3 S015 · [原页](assets/pages/p03.jpg)

**Original:** B. Some general requirements of quantum error correction Although the field of QEC is largely based on classical coding theory, there are several issues that need to be considered when transferring classical error correction techniques to the quantum regime. First, coding based on data-copying, which is extensively used in classical error correction cannot be used due to the no-cloning theorem of quantum mechanics (WZ82). This result implies that there exists no transformation resulting in the following mapping, U(|φ⟩⊗| ψ⟩) =|φ⟩⊗| φ⟩ ∀| φ⟩ . (5)

**中文:** B. 量子纠错的一些一般要求。虽然量子纠错主要建立在经典编码理论之上，但将经典技术移到量子领域时，必须考虑若干问题。首先，经典纠错中广泛使用的数据复制方法，受到量子不可克隆定理限制（WZ82）。不存在对所有未知态都满足
$$U(|\phi\rangle\otimes|\psi\rangle)=|\phi\rangle\otimes|\phi\rangle\quad\forall|\phi\rangle\tag{5}$$
的变换。

**解读（阅读者补充）:** 编码把未知态等距嵌入更大空间，不是生成独立的多个未知态副本。


<a id="S016"></a>

**Source:** p.4 S016 · [原页](assets/pages/p04.jpg)

**Original:** i.e. it is impossible to perfectly copy an unknown quantum state. This means that quantum data cannot be protected from errors by simply making multiple copies. Secondly, direct measurement cannot be used to effectively protect against errors, since this will act to destroy any quantum superposition that is being used for computation. Error correction protocols must therefore be employed, which can detect and correct errors without determining any information regarding the qubit state. Unlike classical information, qubits are susceptible to both traditional bit errors |0⟩↔| 1⟩, and also phase errors|0⟩↔| 0⟩,|1⟩↔−| 1⟩. Hence any error correction procedure needs to be able to simultaneously correct for both. Finally, errors in quantum information are intrinsically continuous (i.e. qubits do not experience full bit or phase flips but rather an angular shift of the qubit state by any angle). This issue will be discussed in more depth in Section IX

**中文:** 也就是说，未知量子态不可能被完美复制，因此不能单纯通过保存多个副本保护量子数据。其次，直接测量会破坏计算所需的量子叠加，因而不能据此有效保护数据；纠错方案必须在不获知量子比特逻辑态信息的情况下检测并纠正错误。与经典信息不同，量子比特既会发生比特错误 $|0\rangle\leftrightarrow|1\rangle$，也会发生相位错误 $|0\rangle\mapsto|0\rangle, |1\rangle\mapsto-|1\rangle$，因此需要同时处理二者。最后，量子错误本质上是连续的：量子态通常经历任意小角度偏转，而不只是完整的比特或相位翻转；第IX节将进一步讨论。

**解读（阅读者补充）:** 不能测的是携带未知逻辑信息的可观测量；允许测量只揭示错误子空间的稳定子。


<a id="S017"></a>

**Source:** p.4 S017 · [原页](assets/pages/p04.jpg)

**Original:** At its most basic level, QEC utilizes the idea of redundant encoding. This is where the total size of the Hilbert space is expanded beyond what is needed to store a single qubit of information. This way, errors on individual qubits are mapped to large set of mutually orthogonal subspaces, the size of which is determined by the number of qubits utilized in the code. Finally, the error correction protocol cannot allow us to gain information regarding the coefficients, α and β of the encoded state; as doing so would collapse the system.

**中文:** 量子纠错最基本的思想是冗余编码：把希尔伯特空间扩大到超过存储一个量子比特所需的维数，使单个量子比特上的错误映射到一组相互正交的子空间，其数量取决于编码所用的量子比特数。纠错过程不能泄露编码态中系数 $\alpha$ 和 $\beta$ 的信息，否则会使系统坍缩。

**解读（阅读者补充）:** 正交错误子空间的说法适用于非简并情形；简并码允许不同错误具有相同作用，后文九比特码会说明。


## III. 量子错误：原因与影响


<a id="S018"></a>

**Source:** p.4 S018 · [原页](assets/pages/p04.jpg)

**Original:** III. QUANTUM ERRORS: CAUSE AND EFFECT Before we begin discussing the details of QEC, we first examine some of the common sources of errors in quantum information processing and contextualize what they imply for computation. We will consider several important sources of errors and how they influence two trivial, single qubit quantum algorithms.

**中文:** III. 量子错误：原因与影响。讨论纠错细节之前，先考察量子信息处理中常见的错误来源及其对计算的含义。我们通过两个极简单的单量子比特算法，独立考察几种重要噪声。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S019"></a>

**Source:** p.4 S019 · [原页](assets/pages/p04.jpg)

**Original:** The first algorithm is a computation consisting of a single qubit, initialized in the |0⟩ state undergoing N identity operations. If this algorithm is performed perfectly the final state is, |ψ⟩final = N∏ i Ii|0⟩ =|0⟩ , (6) where I≡ σI is the identity gate. Measurement of the qubit in the|0⟩,|1⟩ basis will consequently yield the result 0 with a probability of unity.

**中文:** 第一个算法从 $|0\rangle$ 出发，执行 $N$ 次单位操作。理想输出为
$$|\psi\rangle_{\rm final}=\prod_i^N I_i|0\rangle=|0\rangle.\tag{6}$$
因此在 $\{|0\rangle,|1\rangle\}$ 基中测量，结果0的概率为1。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S020"></a>

**Source:** p.4 S020 · [原页](assets/pages/p04.jpg)

**Original:** The second illustration is an algorithm of three gates, |ψ⟩final = HIH|0⟩ = HI 1√ 2(|0⟩ +|1⟩) = H 1√ 2(|0⟩ +|1⟩) =|0⟩ . (7) This algorithm will ideally yield a result |0⟩ with probability of 1 when measured in the |0⟩,|1⟩ basis. This algorithm implements two H ≡ Hadamard operations separated by a wait stage, represented by the Identity gate.

**中文:** 第二个算法包含三个门：
$$|\psi\rangle_{\rm final}=HIH|0\rangle=HI\frac{|0\rangle+|1\rangle}{\sqrt2}=H\frac{|0\rangle+|1\rangle}{\sqrt2}=|0\rangle.\tag{7}$$
理想测量结果仍以概率1为0。这里 $H$ 是Hadamard门，两次 $H$ 之间用单位门表示等待阶段。

**解读（阅读者补充）:** 第二个H把中间态的相位相干性转化成最终可测的布居差异，因此能探测退相位。


<a id="S021"></a>

**Source:** p.4 S021 · [原页](assets/pages/p04.jpg)

**Original:** We examine, independently, several common sources of error from the effect they have on these two quantum algorithms. Hopefully, this introductory section will show that while quantum errors are complicated physical effects, in QIP the relevant measure is the theoretical success probability of a given quantum algorithm.

**中文:** 下面分别考察常见错误对两个算法的影响。希望这些例子说明：尽管物理错误机制复杂，对量子信息处理而言，相关指标是给定量子算法的理论成功概率。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S022"></a>

**Source:** p.4 S022 · [原页](assets/pages/p04.jpg)

**Original:** Errors that exist on any quantum system are highly dependent on the specific physical mechanisms that govern the system. The situations that follow are only basic illustrative examples which can often arise in discussions related to errors and QEC. It is important to stress that the types of errors and the way in which they are analyzed needs to be considered in the context of the physical system under consideration.

**中文:** 量子系统中具体出现的错误高度依赖其物理机制。以下只是纠错讨论中常见的基础示例；必须强调，错误的类型与分析方式都要结合具体物理系统判断。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S023"></a>

**Source:** p.4 S023 · [原页](assets/pages/p04.jpg)

**Original:** A. Coherent quantum errors: Gates which are incorrectly applied The first possible source of error is coherent, systematic control errors. This type of error is typically associated with incorrect knowledge of the system dynamics. Namely, otherwise perfect control assuming a system governed by a Hamiltonian H′ when the actual system dynamics is governed by H. As qubit systems must be characterized prior to being used (PCZ97; CSG +05), finite experimental resolution with these processes will lead to coherent control errors. As these errors are coherent inaccuracies applied to the qubit, they can be mitigated using coherent techniques such as composite pulse sequences (LF79; Lev86; BHC04; Jon09). Other control errors (e.g. arising from fluctuations in control fields) are not coherent processes and are dealt with in a similar way to environmental coupling described further on.

**中文:** A. 相干量子错误：门被错误施加。第一类是相干的系统性控制误差，通常源于对系统动力学认识不准确：按哈密顿量 $H'$ 设计了原本完美的控制，但实际系统由 $H$ 支配。量子比特使用前必须表征（PCZ97; CSG+05），有限实验分辨率会留下相干控制误差。这类误差可用复合脉冲等相干技术缓解（LF79; Lev86; BHC04; Jon09）。控制场涨落等其他控制错误未必是相干过程，应采用类似后文环境耦合的方法处理。

**解读（阅读者补充）:** 固定过旋转会相干累积；每次独立波动的过旋转在平均后可表现为随机信道。两者不能只因单次读出概率相同就混同。


<a id="S024"></a>

**Source:** p.4 S024 · [原页](assets/pages/p04.jpg)

**Original:** As this source of error is coherent and systematic it causes you to apply the same, undesired gate operation and can be analyzed without moving to the density matrix formalism. With respect to the first of our algorithms, we are able to model this several different ways. To keep things simple, we assume that incorrect characterization of the control dynamics leads to a gate which is not σI, but instead introduces a small rotation around the X-axis of the Bloch sphere. This results in the state, |ψ⟩final = N∏ eiϵσx|0⟩ = cos(N ϵ)|0⟩ + i sin(N ϵ)|1⟩ . (8) We now measure the system in the|0⟩,|1⟩ basis. Due to these errors, the probability of measuring the system in the|0⟩ or|1⟩ state is, P (|0⟩) = cos2(N ϵ)≈ 1− (N ϵ)2, P (|1⟩) = sin2(N ϵ)≈ (N ϵ)2. (9)

**中文:** 由于这里的误差相干且系统性，每次都会施加同样的不希望出现的门，因此无需密度矩阵也能分析。对于第一个算法，假定错误表征使单位门变成绕布洛赫球X轴的小旋转，则
$$|\psi\rangle_{\rm final}=\prod^N e^{i\epsilon X}|0\rangle=\cos(N\epsilon)|0\rangle+i\sin(N\epsilon)|1\rangle.\tag{8}$$
测量概率为
$$P(0)=\cos^2(N\epsilon)\simeq1-(N\epsilon)^2,\quad P(1)=\sin^2(N\epsilon)\simeq(N\epsilon)^2.\tag{9}$$

**解读（阅读者补充）:** 原文用 $e^{+i\epsilon X}$，对应常见 $R_x(\theta)=e^{-i\theta X/2}$ 的 $\theta=-2\epsilon$；不要把两个角度直接等同。


<a id="S025"></a>

**Source:** p.5 S025 · [原页](assets/pages/p05.jpg)

**Original:** Hence, the probability of error in this trivial quantum algorithm is given by perror≈ (N ϵ)2, which will be small given that N ϵ≪ 1. The systematic error in this system is quadratic in both the small systematic over rotation and the total number of applied identity operations. This is expected as this rotational error always acts in the same direction every time it is applied.

**中文:** 因此，这个简单算法的错误概率约为 $p_{\rm error}\simeq(N\epsilon)^2$；当 $N\epsilon\ll1$ 时很小。错误概率对小的系统性过旋转和所施加的门数都呈二次依赖，这是因为每次误差旋转的方向相同。

**解读（阅读者补充）:** 适用的是小角度区间；较大N时概率呈振荡，不能无限按N²外推。


<a id="S026"></a>

**Source:** p.5 S026 · [原页](assets/pages/p05.jpg)

**Original:** B. Environmental decoherence Environmental decoherence is another important source of errors in quantum systems. We will take a simple decoherence model and examine how our second algorithm behaves. Later in section IX we will illustrate a more complicated decoherence model that arises from standard mechanisms.

**中文:** B. 环境退相干。环境退相干是另一类重要错误来源。我们先用简单模型观察第二个算法的行为；第IX节再展示由标准物理机制产生的更复杂模型。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S027"></a>

**Source:** p.5 S027 · [原页](assets/pages/p05.jpg)

**Original:** Consider a very simple environment, which is another two level quantum system. This environment has two basis states,|e0⟩ and|e1⟩, that satisfy the completeness relations, ⟨ei| ej⟩ = δij, |e0⟩⟨ e0| +|e1⟩⟨ e1| = I. (10)

**中文:** 设环境本身也是二能级量子系统，基态 $|e_0\rangle,|e_1\rangle$ 满足
$$\langle e_i|e_j\rangle=\delta_{ij},\qquad|e_0\rangle\langle e_0|+|e_1\rangle\langle e_1|=I.\tag{10}$$

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S028"></a>

**Source:** p.5 S028 · [原页](assets/pages/p05.jpg)

**Original:** We will also assume that the environment couples to the qubit in a specific way. When the qubit is in the |1⟩ state, the coupling flips the environmental state, while if the qubit is in the |0⟩ state nothing happens to the environment. Finally, this model assumes the system/environment interaction only occurs during the wait stage of the algorithm (while the Identity gate is being applied). As with the first algorithm we should measure the state|0⟩ with probability one. The reason for utilizing the second of our algorithms in this example is that this specific decoherence model acts to reduce coherence between the |0⟩ and|1⟩ states. Therefore, we require a coherent superposition to observe any effect from the environmental coupling. We assume the environment is initialized in the state, |E⟩ =|e0⟩, and then coupled to the system, HIH|0⟩| E⟩ = 1 2(|0⟩ +|1⟩)|e0⟩ + 1 2(|0⟩−| 1⟩)|e1⟩ (11)

**中文:** 再假定特定耦合：量子比特为 $|1\rangle$ 时翻转环境态，为 $|0\rangle$ 时环境不变；耦合只发生在等待即单位门阶段。理想算法仍应以概率1读出0。选择第二个算法，是因为这种耦合会削弱 $|0\rangle$ 与 $|1\rangle$ 间的相干性，必须先形成相干叠加才能观察其作用。环境从 $|e_0\rangle$ 出发，耦合并完成算法后，
$$|\Psi_f\rangle=\tfrac12(|0\rangle+|1\rangle)|e_0\rangle+\tfrac12(|0\rangle-|1\rangle)|e_1\rangle.\tag{11}$$

**解读（阅读者补充）:** 总体系仍为纯纠缠态；只有忽略环境后，量子比特的约化态才成为混合态。


<a id="S029"></a>

**Source:** p.5 S029 · [原页](assets/pages/p05.jpg)

**Original:** As we are considering environmental decoherence, pure states will be transformed into classical mixtures, hence we now move into the density matrix representation for the state HIH|0⟩| E⟩, ρf = 1 4(|0⟩⟨ 0| +|0⟩⟨ 1| +|1⟩⟨ 0| +|1⟩⟨ 1|)|e0⟩⟨ e0| + 1 4(|0⟩⟨ 0|−| 0⟩⟨ 1|−| 1⟩⟨ 0| +|1⟩⟨ 1|)|e1⟩⟨ e1| + 1 4(|0⟩⟨ 0|−| 0⟩⟨ 1| +|1⟩⟨ 0|−| 1⟩⟨ 1|)|e0⟩⟨ e1| + 1 4(|0⟩⟨ 0| +|0⟩⟨ 1|−| 1⟩⟨ 0|−| 1⟩⟨ 1|)|e1⟩⟨ e0| . (12)

**中文:** 为描述环境退相干后量子比特的混合态，转入密度矩阵表示。总态的密度矩阵为
$$\begin{aligned}\rho_f={}&\tfrac14(|0\rangle\langle0|+|0\rangle\langle1|+|1\rangle\langle0|+|1\rangle\langle1|)\otimes|e_0\rangle\langle e_0|\\
&+\tfrac14(|0\rangle\langle0|-|0\rangle\langle1|-|1\rangle\langle0|+|1\rangle\langle1|)\otimes|e_1\rangle\langle e_1|\\
&+\tfrac14(|0\rangle\langle0|-|0\rangle\langle1|+|1\rangle\langle0|-|1\rangle\langle1|)\otimes|e_0\rangle\langle e_1|\\
&+\tfrac14(|0\rangle\langle0|+|0\rangle\langle1|-|1\rangle\langle0|-|1\rangle\langle1|)\otimes|e_1\rangle\langle e_0|.\end{aligned}\tag{12}$$

**解读（阅读者补充）:** 交叉项属于总态相干性；偏迹后它们因环境基态正交而消失。


<a id="S030"></a>

**Source:** p.5 S030 · [原页](assets/pages/p05.jpg)

**Original:** As we have no access to the environmental degrees of freedom, we trace over this part of the system, giving, TrE(ρf) = 1 4(|0⟩⟨ 0| +|0⟩⟨ 1| +|1⟩⟨ 0| +|1⟩⟨ 1|) + 1 4(|0⟩⟨ 0|−| 0⟩⟨ 1|−| 1⟩⟨ 0| +|1⟩⟨ 1|) = 1 2(|0⟩⟨ 0| +|1⟩⟨ 1|). (13) Measurement of the system will consequently return |0⟩ 50% of the time and |1⟩ 50% of the time. This final state is a complete mixture of the two qubit states and is consequently a classical system. The coupling to the environment removed all the coherences between the |0⟩ and|1⟩ states and the second Hadamard transform, intended to rotate (|0⟩ +|1⟩)/ √ 2→| 0⟩, has no effect on the qubit state.

**中文:** 由于无法访问环境自由度，对环境作偏迹得到
$$\begin{aligned}\operatorname{Tr}_E\rho_f={}&\tfrac14(|0\rangle\langle0|+|0\rangle\langle1|+|1\rangle\langle0|+|1\rangle\langle1|)\\
&+\tfrac14(|0\rangle\langle0|-|0\rangle\langle1|-|1\rangle\langle0|+|1\rangle\langle1|)\\
={}&\tfrac12(|0\rangle\langle0|+|1\rangle\langle1|).\end{aligned}\tag{13}$$
因此0和1各以50%概率出现。量子比特成为两个基态的完全混合，原文据此称其为经典系统。环境耦合去除了基态间的相干性，原本要把 $(|0\rangle+|1\rangle)/\sqrt2$ 旋回 $|0\rangle$ 的第二个H门，对这一完全混合态没有影响。

**解读（阅读者补充）:** 完全混合态在任意基下相同，但不能据此把整个量子系统一般地视为经典；这是针对该约化态的描述。


<a id="S031"></a>

**Source:** p.5 S031 · [原页](assets/pages/p05.jpg)

**Original:** As we assumed that the system/environment coupling during the wait stage causes the environmental degree of freedom to “flip” (when the qubit is in the |1⟩ state) this decoherence model implicitly incorporates a temporal effect. The temporal interval of the identity gate in the above algorithm is long enough to enact the controlledflip operation. If we assumed a controlled rotation that is not a full flip on the environment, the final mixture will not be 50/50. Instead there would be a residual coherence between the qubit states and an increased probability of our algorithm returning a|0⟩. Section IX revisits the decoherence model and illustrates how time-dependence is explicitly incorporated.

**中文:** 假设等待阶段的耦合能够在量子比特为1时把环境完全翻转，已隐含时间条件：等待足够久，能完成受控翻转。若耦合只使环境部分旋转，最终混合比例就不会是50/50，而会保留部分相干性，并提高算法返回0的概率。第IX节将重新讨论这一模型，显式引入时间依赖。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S032"></a>

**Source:** p.5 S032 · [原页](assets/pages/p05.jpg)

**Original:** C. Simple models of loss, leakage, measurement and initialization Other sources of error such as qubit initialization, measurement errors, qubit loss and qubit leakage can be modeled in a very similar manner. As with coherent control errors and environmental decoherence, the specifics of other error channels can be modeled in a coherent or incoherent manner, depending on the physical mechanisms. The examples shown below are commonplace within QEC analysis and adequately apply to a large number of systems.

**中文:** C. 丢失、泄漏、测量和初始化的简单模型。初始化、测量、量子比特丢失及泄漏等错误可用类似方式建模。与控制误差及环境退相干一样，其具体信道可以是相干或非相干的，取决于物理机制。以下是量子纠错分析中常见、适用于许多系统的例子。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S033"></a>

**Source:** p.5 S033 · [原页](assets/pages/p05.jpg)

**Original:** Measurement errors can be modeled in the same way as environmental decoherence, acting incoherently on the system. Measurement errors can be described in two slightly different ways. The first it to use the following positive operator value measures (POVM’s), F0 = (1− pM)|0⟩⟨ 0| + pM|1⟩⟨ 1| , F1 = (1− pM)|1⟩⟨ 1| + pM|0⟩⟨ 0| , (14) where pM is the probability of measurement error. These are not measurement projectors asF 2 0̸= F0 and F 2 1̸= F1. The second method is to apply the following mapping to

**中文:** 测量错误可像环境退相干一样，用非相干作用建模。第一种方法用正算符值测量（POVM）的效应算符：
$$F_0=(1-p_M)|0\rangle\langle0|+p_M|1\rangle\langle1|,\quad F_1=(1-p_M)|1\rangle\langle1|+p_M|0\rangle\langle0|.\tag{14}$$
$p_M$ 是测量错误概率。因为 $F_i^2\ne F_i$，它们并非投影算符。第二种方法则先对量子比特施加下页的映射。

**解读（阅读者补充）:** POVM效应只确定结果概率；测量后的状态还需要指定测量工具，即对应的Kraus算符。


<a id="S034"></a>

**Source:** p.6 S034 · [原页](assets/pages/p06.jpg)

**Original:** the qubit, ρ→ ρ′ = (1− pM)ρ + pM XρX (15) followed by a perfect measurement in the (|0⟩ ,|1⟩) basis. These two models give exactly the same probabilities for each outcome. Defining A0 =|0⟩⟨ 0| and A1 =|1⟩⟨ 1| as the measurement projectors onto the ( |0⟩ ,|1⟩) basis we find, Tr(F0ρ) = (1− pM)Tr(A0ρ) + pMTr(A1ρ), Tr(F1ρ) = (1− pM)Tr(A1ρ) + pMTr(A0ρ), (16) Tr(A0ρ′) = (1− pM)Tr(A0ρ) + pMTr(XA0Xρ) = (1− pM)Tr(A0ρ) + pMTr(A1ρ), Tr(A1ρ′) = (1− pM)Tr(A1ρ) + pMTr(XA1Xρ) = (1− pM)Tr(A1ρ) + pMTr(A0ρ). (17)

**中文:** 第二种方法为
$$\rho\mapsto\rho'=(1-p_M)\rho+p_MX\rho X,\tag{15}$$
然后在计算基中完美测量。两种方法给出完全相同的结果概率。定义 $A_i=|i\rangle\langle i|$，则
$$\operatorname{Tr}(F_0\rho)=(1-p_M)\operatorname{Tr}(A_0\rho)+p_M\operatorname{Tr}(A_1\rho),$$
$$\operatorname{Tr}(F_1\rho)=(1-p_M)\operatorname{Tr}(A_1\rho)+p_M\operatorname{Tr}(A_0\rho).\tag{16}$$
另一方面，利用 $XA_0X=A_1$ 和 $XA_1X=A_0$，
$$\operatorname{Tr}(A_0\rho')=(1-p_M)\operatorname{Tr}(A_0\rho)+p_M\operatorname{Tr}(A_1\rho),$$
$$\operatorname{Tr}(A_1\rho')=(1-p_M)\operatorname{Tr}(A_1\rho)+p_M\operatorname{Tr}(A_0\rho).\tag{17}$$

**解读（阅读者补充）:** 这里是针对最终结果分布的等价，不是完整测量过程的等价。


<a id="S035"></a>

**Source:** p.6 S035 · [原页](assets/pages/p06.jpg)

**Original:** Hence, either method will result in the same probabilities for a given value ofpM. The difference between these two models is the state the measured qubit is projected to.

**中文:** 因此，对相同 $p_M$，两种方法产生相同概率。区别在于测量后的量子态。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S036"></a>

**Source:** p.6 S036 · [原页](assets/pages/p06.jpg)

**Original:** When using the POVM’s in Eq.(14), the collapsed state of the qubit is given by, ρ→ MiρM† i Tr(Fiρ) i = 0, 1, (18) where, M0 = √ 1− pM|0⟩⟨ 0| +√pM|1⟩⟨ 1| , M1 = √ 1− pM|1⟩⟨ 1| +√pM|0⟩⟨ 0| . (19) Therefore the resulting state, after measurement, will not be initialized in a known state. If the second model is used, then the system is initialized to either|0⟩ or|1⟩ depending on which projector is used. To see this explicitly, consider the state, 1√ 2 (|0⟩ +|1⟩) . (20) Using both models, the probability of measuring |0⟩ is 1/2 (as the above state is invariant under a bit-flip error). If the POVM model is used (using the F0 and M0 operators), the state after measurement is, √ (1− pm)|0⟩ +√pm|1⟩ . (21) The collapsed state, after measurement, is a superposition of|0⟩ and|1⟩, with amplitudes related to pm. If we use the second model (using the projector A0), the state after measurement is simply|0⟩. As measurement is generally followed by either discarding the qubit or reinitializing it in a known state, both models can generally be used interchangeably with no adverse consequences.

**中文:** 若对式(14)采用下面给出的测量算符，得到结果i后的状态为
$$\rho\mapsto\frac{M_i\rho M_i^\dagger}{\operatorname{Tr}(F_i\rho)},\quad i=0,1,\tag{18}$$
其中
$$M_0=\sqrt{1-p_M}|0\rangle\langle0|+\sqrt{p_M}|1\rangle\langle1|,$$
$$M_1=\sqrt{1-p_M}|1\rangle\langle1|+\sqrt{p_M}|0\rangle\langle0|.\tag{19}$$
测量后并未把系统初始化到已知基态；第二种模型则按所用投影把系统置于 $|0\rangle$ 或 $|1\rangle$。例如输入
$$\frac{|0\rangle+|1\rangle}{\sqrt2},\tag{20}$$
两种方法读到0的概率都是1/2，因为输入在比特翻转下不变。但第一种模型在0结果后给出
$$\sqrt{1-p_m}|0\rangle+\sqrt{p_m}|1\rangle,\tag{21}$$
仍是叠加态；第二种模型给出 $|0\rangle$。如果测量后丢弃量子比特或重新初始化，两种模型通常可以互换使用。

**解读（阅读者补充）:** 这正好说明同一POVM可以对应不同的测量后状态；中途测量、反馈或重复测量场景必须区分。原文p_m与p_M指同一概率。


<a id="S037"></a>

**Source:** p.6 S037 · [原页](assets/pages/p06.jpg)

**Original:** Qubit loss is modeled in a slightly different manner. When a qubit is lost, it is effectively removed from the system. This channel can be modeled by simply tracing out the lost qubit, Tri(ρ), where i is the index of the lost qubit. This reduces the dimensionality of the qubit space by a factor of two.

**中文:** 量子比特丢失需稍作不同处理：物理量子比特从系统中消失，对丢失的第i个量子比特作偏迹 $\operatorname{Tr}_i\rho$ 即可描述其信息作用；剩余希尔伯特空间维数减半。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S038"></a>

**Source:** p.6 S038 · [原页](assets/pages/p06.jpg)

**Original:** The loss of the physical object means that it cannot be directly measured or coupled to any other ancillary system. Even though this model of qubit loss (with regards to the information stored on the qubit) is equivalent to incoherent processes such as environmental coupling, correcting this type of error requires additional machinery on top of standard QEC protocols. Standard correction protocols can protect against the loss of information on a qubit, provided that the physical object still exists in the computer. Therefore, an initial non-demolition detection must be employed (which determines if the qubit is actually present without performing a projective measurement on the computational state) before standard correction can correct the error. Provided that these nondemolition protocols are employed, loss actually becomes a preferred channel in error correction. If a loss event is detected and the quit is replaced, this heralds the qubit experiencing the error. This additional information can be used within error correction protocols to increase performance.

**中文:** 物理载体消失后，既不能直接测量它，也不能再使它与辅助系统耦合。虽然对信息的作用可等效于某些非相干过程，纠正丢失仍需在标准量子纠错之外增加步骤。标准方案保护的是仍在计算机中的物理载体所承载的信息。因此应先用无损检测确认载体是否存在，且不投影其计算态，再由标准纠错恢复信息。若能检测丢失并补入新量子比特，错误位置就被预告；这项额外信息能改善纠错性能，使丢失成为相对有利的信道。

**解读（阅读者补充）:** 已知位置的错误称为擦除。距离d码可校正至多d−1个擦除，而未知位置一般错误只能保证纠正⌊(d−1)/2⌋个。


<a id="S039"></a>

**Source:** p.6 S039 · [原页](assets/pages/p06.jpg)

**Original:** Initialization of the qubit can be modeled either using a coherent systematic or incoherent process. If an incoherent model is employed, initialization can be modeled essentially the same way as imperfect measurement. If we have a probability pI of initialization error (where pI encapsulates the internal mechanisms that introduce errors) and we initialize the qubit in the |0⟩ state, the initial state of the system is given by the mixture, ρi = (1− pI)|0⟩⟨ 0| + pI|1⟩⟨ 1| . (22)

**中文:** 初始化可采用相干系统误差或非相干模型。非相干时，与不完美测量类似：设初始化错误概率为 $p_I$，目标为 $|0\rangle$，则
$$\rho_i=(1-p_I)|0\rangle\langle0|+p_I|1\rangle\langle1|.\tag{22}$$
这里 $p_I$ 汇总了导致错误的内部机制。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S040"></a>

**Source:** p.6 S040 · [原页](assets/pages/p06.jpg)

**Original:** In contrast, we could consider an initialization model which is achieved via a coherent unitary operation where the target is the desired initial state. In this case, the initial state is pure, but contains a non-zero amplitude of the undesired target, for example, |ψ⟩ = α|0⟩ + β|1⟩ , (23) where|α|2 +|β|2 = 1 and|β|2≪ 1. The interpretation of these two types of initialization models is identical to the coherent and incoherent models presented. Again, the effect of these types of errors relates to the probabilities of measuring the system in an erred state.

**中文:** 如果初始化依靠朝目标态进行的相干幺正操作，实际输入可仍为纯态，但包含非目标态振幅：
$$|\psi\rangle=\alpha|0\rangle+\beta|1\rangle,\quad|\alpha|^2+|\beta|^2=1,\quad|\beta|^2\ll1.\tag{23}$$
这两类初始化模型的区别，与前述相干和非相干错误相同；最终仍要看它们如何影响算法错误输出的概率。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S041"></a>

**Source:** p.6 S041 · [原页](assets/pages/p06.jpg)

**Original:** One final type of error that we can briefly mention is qubit leakage. Qubit leakage manifests due to the fact that most systems utilized for qubits do not consist of just 2 levels. For example, Fig 1 (from Ref. (Ste97b)) illustrates the energy level structure for a 43Ca+ ion utilized for ion trap quantum computing. The qubits in this system are defined with two electronic states, however the system itself contains many more levels (including some which are used for qubit readout and initialization). As

**中文:** 最后简要讨论泄漏。大多数量子比特物理系统实际上不止两个能级。图1取自Ste97b，展示离子阱计算中使用的 $^{43}\mathrm{Ca}^{+}$ 能级结构。虽然只选两个电子态作为量子比特，系统仍包含许多其他能级，其中部分用于读出和初始化。与……

**解读（阅读者补充）:** 下页继续。泄漏指离开所选计算子空间；这不同于仍留在二能级子空间中的X、Y、Z错误。


<a id="F001"></a>

### 图 001 · ⁴³Ca⁺能级与泄漏

**Placed near:** p.6 S041

**Source:** p.7 F001 / C001

![图 001 · ⁴³Ca⁺能级与泄漏](assets/F001.png)

<a id="C001"></a>

**Original caption:** FIG. 1 (from Ref. (Ste97b)) Energy level structure for the 43Ca+ investigated by the Oxford ion-trapping group. The structure of this ion is clearly not a 2-level quantum system. Hence leakage into non-qubit states is an important factor to consider.

**中文图注:** 图1（来自Ste97b）：牛津离子阱团队研究的⁴³Ca⁺能级结构。该离子显然不是仅有两个能级的系统，因此必须考虑向非量子比特态的泄漏。

**Reading note:** 选出的两个计算态不等于器件的全部能级；先分清“计算子空间”和“物理希尔伯特空间”。


<a id="S042"></a>

**Source:** p.7 S042 · [原页](assets/pages/p07.jpg)

**Original:** with systematic errors, leakage can occur when improper control is applied to such a system. In the case of iontraps, qubit transitions are performed by focusing finely tuned lasers resonant on the relevant transitions. If the laser frequency fluctuates or additional levels are not sufficiently detuned from the qubit resonance, the following transformation could occur, U|0⟩ = α|0⟩ + β|1⟩ + γ|2⟩ , (24) where the state |2⟩ is a third level, which is now populated due to improper control. The actual effect of this type of error can manifest in several different ways. As quantum circuits and algorithms are fundamentally designed assuming the computational array is a of 2-level systems, the transformation shown in Eq. (24) (which in this case is operating over a 3-level space) will naturally induce unwanted dynamics. Another important implication of applying non-qubit operations is how these levels interact with the environment and hence how decoherence effects the system. For example, in the above case, the unwanted level, |2⟩, may be extremely short lived leading to an emission of a photon and the system relaxing back to the ground state. For these reasons, leakage is one of the most problematic error channels to correct using QEC. In general, leakage induced errors need to be corrected in a similar manner to loss, which can also be thought of as a leakage process into a vacuum state. Non-demolition techniques are first required to determine if the system is still confined to the qubit subspace (Pre98; GBP97; VWW05) after which standard correction protocols can be utilized. As with qubit loss, if these additional protocols are employed, leakage errors are heralded and the performance of the resulting error correction will increase.

**中文:** ……系统误差类似，不恰当控制可引起泄漏。离子阱中通过精确调谐、与目标跃迁共振的激光执行量子比特操作；若激光频率涨落或其他能级与量子比特共振失谐不够大，就可能发生
$$U|0\rangle=\alpha|0\rangle+\beta|1\rangle+\gamma|2\rangle.\tag{24}$$
$|2\rangle$ 是因错误控制而被占据的第三能级。量子电路按二能级系统设计，进入三能级空间自然会产生不希望的动力学。额外能级与环境的耦合也可能不同，例如 $|2\rangle$ 寿命极短，会发射光子并弛豫到基态。因此泄漏是最难用量子纠错处理的错误之一。通常需要像处理丢失一样，先用无损技术确认系统是否仍在计算子空间（Pre98; GBP97; VWW05），然后采用标准纠错。丢失也可理解为向真空态的泄漏；若能预告泄漏的位置，纠错性能会提高。

**解读（阅读者补充）:** 泄漏在重复纠错中可能持续多轮并传染到相互作用的量子比特，必须把探测、复位或转移机制计入电路与资源。


<a id="S043"></a>

**Source:** p.7 S043 · [原页](assets/pages/p07.jpg)

**Original:** Another well known method is to use a complicated pulse sequence which acts to re-focus an improperly confined operation back to the qubit subspace (WBL02; BLWZ05). This can be advantageous as it does not require additional qubit resources.

**中文:** 另一类常见方法是用复杂脉冲序列把未被正确限制的操作重新聚焦回量子比特子空间（WBL02; BLWZ05）。其优点是不需要额外量子比特资源。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S044"></a>

**Source:** p.7 S044 · [原页](assets/pages/p07.jpg)

**Original:** Leakage effects arise from multiple sources, and the best method for correction is often heavily dependent on the error mechanisms. One example is when internal fluctuations in the system change otherwise perfect qubit dynamics. Unfortunately this leakage source generally cannot be predicted and/or characterized and so dedicated leakage protection will need to be employed. A second source is imprecise fabrication of an otherwise perfect qubit system. This source of leakage can, in principal, be engineered away, thereby eliminating the need for specialized leakage correction. In the context of mass manufacturing of qubit systems, leakage would ideally be quantified immediately after the fabrication of a device (DSO +07) to eliminate these systematic leakage errors. If a particular system is found to be improperly confined to the qubit subspace, it would simply be discarded. Employing characterization at this stage could potentially eliminate the need to implement a large amount of leakage protection in the computer, shortening gate times and ultimately reducing error rates in the computer.

**中文:** 泄漏有多种来源，最佳处理方式高度依赖具体机制。例如，系统内部涨落可能改变原本完美的量子比特动力学，这类泄漏通常无法事先预测或表征，因而需要专门保护。另一来源是制造不精确；原则上可通过工程改进消除，从而减少专门纠正的需求。大规模制造中，理想做法是在器件制成后立即量化泄漏（DSO+07），筛除不能充分限制在计算子空间中的器件。此类制造阶段表征可减少后续计算机所需的泄漏保护，缩短门时间并降低错误率。

**解读（阅读者补充）:** 这是原稿的工程设想；即使制造筛选充分，也不自动消除运行时因驱动和涨落产生的泄漏。


<a id="S045"></a>

**Source:** p.7 S045 · [原页](assets/pages/p07.jpg)

**Original:** In this section we have presented a very basic set of examples to explain some of the ideas of quantum errors and how they effect the success of a quantum algorithm. Section IX will return to a more realistic set of error models. For those interested in a more complete treatment of quantum errors we encourage readers to refer to (Got97; NC00; Got02; KLA +02; Ste01; Got09).

**中文:** 本节用非常基础的例子解释量子错误及其对算法成功率的影响。第IX节将使用更现实的噪声模型。更完整的处理可参见Got97、NC00、Got02、KLA+02、Ste01、Got09。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


## IV. 三比特码 The 3-qubit code


<a id="S046"></a>

**Source:** p.7 S046 · [原页](assets/pages/p07.jpg)

**Original:** IV. THE 3-QUBIT CODE: A GOOD STARTING POINT FOR QUANTUM ERROR CORRECTION The 3-qubit bit-flip code is traditionally used as a basic introduction to the concept of quantum error correction.

**中文:** IV. 三比特码：量子纠错的良好起点。三比特比特翻转码通常用作量子纠错概念的基础入门。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S047"></a>

**Source:** p.8 S047 · [原页](assets/pages/p08.jpg)

**Original:** It should be emphasized that the 3-qubit code does not represent a full quantum code. This is due to the fact that the code cannot simultaneously correct for both bit and phase flips [Sec. IX]. This code is a repetition code extended by Shor (Sho95) to construct the 9-qubit quantum code, demonstrating that QEC was possible.

**中文:** 必须强调，三比特码不是能处理一般量子错误的完整量子码，因为它不能同时纠正比特与相位翻转（见第IX节）。它是重复码，Shor将其推广成九比特码（Sho95），从而证明量子纠错可行。

**解读（阅读者补充）:** 作为只针对X噪声的重复码，它有经典距离3；若按一般量子码距离定义，不能因其三位码字相距3就宣称其任意量子错误距离也为3。


<a id="S048"></a>

**Source:** p.8 S048 · [原页](assets/pages/p08.jpg)

**Original:** The 3-qubit code encodes a single logical qubit into three physical qubits with the property that it can correct for a single, σx, bit-flip error. The two logical basis states |0⟩L and|1⟩L are defined as, |0⟩L =|000⟩ , |1⟩L =|111⟩ , (25) such that an arbitrary single qubit state|ψ⟩ = α|0⟩+β|1⟩ is mapped to, α|0⟩ + β|1⟩→ α|0⟩L + β|1⟩L = α|000⟩ + β|111⟩ =|ψ⟩L . (26) Fig. 2 illustrates the quantum circuit required to encode a single logical qubit via the initialization of two ancilla qubits and two CNOT gates. The reason that this code is able to correct for a single bit-flip error is the binary distance between the two codeword states. Notice that three individual bit flips are required to take |0⟩L↔| 1⟩L, hence if we assume |ψ⟩ =|0⟩L, a single bit flip on any qubit leaves the final state closer to|0⟩L than |1⟩L. The distance between two codeword states, d, defines the number of errors that can be corrected, t, as, t =⌊(d− 1)/2⌋. In this case, d = 3, hence t = 1.

**中文:** 三比特码把一个逻辑量子比特编码成三个物理量子比特，可纠正一个 $\sigma_x$ 比特翻转。逻辑基态为
$$|0\rangle_L=|000\rangle,\qquad|1\rangle_L=|111\rangle.\tag{25}$$
因此未知态映射为
$$\alpha|0\rangle+\beta|1\rangle\mapsto\alpha|000\rangle+\beta|111\rangle=|\psi\rangle_L.\tag{26}$$
图2通过两个初始化辅助比特和两个CNOT实现编码。能纠正一次比特翻转，是因为两个码字的二进制距离为3：三个比特都翻转才会让两个逻辑基态互换。若输入为逻辑0，单次翻转后仍比逻辑1更接近逻辑0。距离d对应可保证纠正的错误数 $t=\lfloor(d-1)/2\rfloor$；这里d=3，故t=1。

**解读（阅读者补充）:** 编码后的三个比特通常彼此纠缠，并不分别携带三个独立的原始未知态副本。图2图注把目标写成|0⟩L，但电路及图注后半描述的是任意|ψ⟩L。


<a id="F002"></a>

### 图 002 · 三比特码编码电路

**Placed near:** p.8 S048

**Source:** p.8 F002 / C002

![图 002 · 三比特码编码电路](assets/F002.png)

<a id="C002"></a>

**Original caption:** FIG. 2 Quantum Circuit to prepare the |0⟩L state for the 3- qubit code where an arbitrary single qubit state,|ψ⟩ is coupled to two freshly initialized ancilla qubits via CNOT gates to prepare|ψ⟩L.

**中文图注:** 图2：三比特码的逻辑态制备电路。任意单比特态|ψ⟩通过CNOT与两个新初始化的辅助比特耦合，制备|ψ⟩L。原图注开头把目标写为|0⟩L。

**Reading note:** 两个CNOT产生α|000⟩+β|111⟩，不是三个|ψ⟩的张量积。图注开头与其后描述不一致。


<a id="S049"></a>

**Source:** p.8 S049 · [原页](assets/pages/p08.jpg)

**Original:** How are we able to correct errors using this code without directly measuring or obtaining information about the logical state? Two additional ancilla qubits are introduced, which are used to extract syndrome information (information regarding possible errors) from the data block without discriminating the exact state of any qubit. The encoding and correction circuit is illustrated in Fig. 3. Correction proceeds by introducing two ancilla qubits and performing a sequence of CNOT gates, which checks the parity of the three qubit data block. For the sake of simplicity we assume that all gate operations are perfect and the only place where the qubits are susceptible to error is the region between encoding and correction (As illustrated in Fig 3). We will return to this issue in section X when we discuss fault-tolerance. We also assume that at most a single, complete bit flip error occurs on one of the three data qubits. Table I summarizes the state of the whole system, for each possible error, just prior to measurement.

**中文:** 如何在不直接测量、不获知逻辑态的情况下纠错？引入两个额外辅助量子比特，从数据块提取关于可能错误的综合征，而不分辨任一数据比特的具体状态。图3展示编码与纠错电路：通过CNOT序列检查数据块的奇偶关系。为简化讨论，先假定所有门都完美，只有编码与纠错之间的区域会出错；第X节讨论容错时再放宽这一点。还假定至多发生一次完整的比特翻转。表I列出测量前不同错误对应的全系统状态。

**解读（阅读者补充）:** 两项奇偶检查可取Z₁Z₂和Z₁Z₃；它们对000与111给出同样结果，所以不泄露α、β。综合征位顺序必须跟随本文电路，不能直接套用其他教材表格。


<a id="F003"></a>

### 图 003 · 单X错误的综合征与恢复

**Placed near:** p.8 S049

**Source:** p.8 F003 / C003

![图 003 · 单X错误的综合征与恢复](assets/F003.png)

<a id="C003"></a>

**Original caption:** FIG. 3 Circuit required to encode and correct for a single σx-error. We assume that after encoding a single bit-flip occurs on one of the three qubits (or no error occurs). Two initialized ancilla are then coupled to the data block which only checks the parity between qubits. These ancilla are then measured, with the measurement result indicating where (or if) an error has occurred, without directly measuring any of the data qubits. Using this syndrome information, the error can be corrected with a classically controlled σx gate.

**中文图注:** 图3：编码并纠正单个σx错误的电路。假定编码后至多一个数据比特翻转或无错误。两个初始化辅助比特只检查奇偶关系，再被测量；读出指出错误是否发生及其位置，而不直接测量数据比特。用该综合征经典控制σx门完成纠正。

**Reading note:** 注意数据线与辅助线的CNOT方向，并按本图定义理解01、10、11的顺序。


<a id="T001"></a>

### 表 001 · 三比特码测量前状态

**Placed near:** p.8 S049

**Source:** p.8 T001 / CT001

![表 001 · 三比特码测量前状态](assets/T001.png)

<a id="CT001"></a>

**Original caption:** TABLE I Final state of the five qubit system prior to the syndrome measurement for no error or a single X error on one of the qubits. The last two qubits represent the state of the ancilla. Note that each possible error will result in a unique measurement result (syndrome) of the ancilla qubits. This allows for a σx correction gate to be applied to the data block which is classically controlled from the syndrome result.

**中文图注:** 表I：无错或一个数据比特发生X时，五比特系统在综合征测量前的状态。末两位是辅助比特，不同单错有不同标签，可据此经典控制X纠正。

**Reading note:** 本文标签：无错00，X₁→11，X₂→10，X₃→01。


<a id="S050"></a>

**Source:** p.8 S050 · [原页](assets/pages/p08.jpg)

**Original:** For each possible situation, either no error or a single bit-flip error, the ancilla qubits are flipped to a unique state based on the parity of the data block. These qubits are then measured to obtain the classical syndrome result. The result of the measurement will then dictate if a correction gate needs to be applied. This is illustrated in Table. II.

**中文:** 无错误或单个比特翻转时，辅助系统因数据奇偶关系而到达唯一的对应状态。测量辅助比特得到经典综合征，再决定是否施加纠正门；表II给出对应关系。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="T002"></a>

### 表 002 · 综合征与纠正位置

**Placed near:** p.8 S050

**Source:** p.9 T002 / CT002

![表 002 · 综合征与纠正位置](assets/T002.png)

<a id="CT002"></a>

**Original caption:** TABLE II Ancilla measurements for a single σx error with the 3-qubit code. Each of the four possible results correspond to either no error or a bit flip on one of the three qubits.

**中文图注:** 表II：三比特码中单个σx错误的辅助读出。四种结果对应无错或三个位置之一的比特翻转。

**Reading note:** 01纠正第3位，10纠正第2位，11纠正第1位。


<a id="S051"></a>

**Source:** p.8 S051 · [原页](assets/pages/p08.jpg)

**Original:** Provided that only a single error has occurred, the data block is restored. At no point during correction do we gain any information regarding the coefficients α and β, hence superpositions of the computational state will remain in-tact during correction.

**中文:** 只要确实只有一次错误，数据块就能恢复。整个过程中没有得到 $\alpha,\beta$ 的任何信息，因而计算态的叠加得以保留。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S052"></a>

**Source:** p.8 S052 · [原页](assets/pages/p08.jpg)

**Original:** This code will only work if a maximum of one error occurs. The 3-qubit code is a d = 3 code, hence if t > 1, then the resulting state becomes “closer” to the wrong

**中文:** 该码仅在错误数最多为1时保证有效。按此处重复码距离d=3的语境，若错误数超过1，所得状态就更接近错误的逻辑态……

**解读（阅读者补充）:** 下一页的表III展示综合征混淆：两个物理X错误会被误认为另一个位置的一次X错误。


<a id="S053"></a>

**Source:** p.9 S053 · [原页](assets/pages/p09.jpg)

**Original:** logical state. This can be seen in Table. III when tracking multiple errors through the correction circuit. In each case, we assume that the total number of errors is > d/2, therefore our correction takes us to the wrong logical state. In every case where t > 1 our mis-correction induces a logical bit flip, causing the code to fail.

**中文:** ……逻辑态。表III通过追踪多个错误经过纠错电路展示这一点。当错误数超过d/2时，基于最小错误假设的纠正会把系统带到错误的逻辑态。这里每种两错或三错情形，误纠正后都会引入逻辑比特翻转，导致编码失败。

**解读（阅读者补充）:** 表III的全部四种情况在本页原表图中保留。


<a id="T003"></a>

### 表 003 · 多错误导致综合征歧义

**Placed near:** p.9 S053

**Source:** p.9 T003 / CT003

![表 003 · 多错误导致综合征歧义](assets/T003.png)

<a id="CT003"></a>

**Original caption:** TABLE III Ambiguity of syndrome results when multiple errors occur.

**中文图注:** 表III：发生多个错误时，综合征结果的歧义。

**Reading note:** X₁X₂与X₃相同标签；X₂X₃与X₁相同；X₁X₃与X₂相同；三个X与无错相同。最小权重恢复后都残留逻辑X。


<a id="S054"></a>

**Source:** p.9 S054 · [原页](assets/pages/p09.jpg)

**Original:** To be absolutely clear on how QEC acts to restore the system and protect against errors let us now consider a different and slightly more physically realistic example. We will assume that the errors acting on the qubits are coherent rotations of the form U = exp( iϵσx) on each qubit, with ϵ≪ 1. We choose coherent rotations so that we can remain in the state vector representation. This is not a necessary requirement, however more general incoherent mappings would require us to move to density matrices.

**中文:** 为更清楚说明纠错如何恢复和保护系统，考虑稍微接近物理实际的例子：每个量子比特都经历相干旋转 $U=\exp(i\epsilon X)$，其中 $\epsilon\ll1$。选择相干旋转只是为了继续使用态矢量；更一般的非相干映射需要密度矩阵，但不是纠错的必要限制。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S055"></a>

**Source:** p.9 S055 · [原页](assets/pages/p09.jpg)

**Original:** We assume that each qubit experiences the same error, hence the error operator acting on the state is, |ψ⟩E = E|ψ⟩L , E = U⊗3 = (cos(ϵ)σI + i sin(ϵ)σx)⊗3 = c0σI σI σI + c1(σxσI σI + σI σxσI + σI σI σx) + c2(σxσxσI + σI σxσx + σxσI σx) + c3σxσxσx. (27) where, c0 = cos3(ϵ), c1 = i cos2(ϵ) sin(ϵ), c2 =− cos(ϵ) sin2(ϵ), c3 =−i sin3(ϵ). (28)

**中文:** 假定每个比特经历相同误差，则
$$|\psi\rangle_E=E|\psi\rangle_L,\quad E=U^{\otimes3}=(\cos\epsilon I+i\sin\epsilon X)^{\otimes3}$$
$$=c_0III+c_1(XII+IXI+IIX)+c_2(XXI+IXX+XIX)+c_3XXX,\tag{27}$$
其中
$$c_0=\cos^3\epsilon,\quad c_1=i\cos^2\epsilon\sin\epsilon,\quad c_2=-\cos\epsilon\sin^2\epsilon,\quad c_3=-i\sin^3\epsilon.\tag{28}$$

**解读（阅读者补充）:** 这是相干的错误幅度展开；测量前不能把这些幅度直接当成互斥经典事件。


<a id="S056"></a>

**Source:** p.9 S056 · [原页](assets/pages/p09.jpg)

**Original:** Now let’s examine the transformation that occurs when we run the error correction circuit in Fig. 3. This is represented via the unitary transformation, UQEC, over both the data and ancilla qubits, UQEC(E|ψ⟩L|00⟩) = c0|ψ⟩L|00⟩ + c1σxσI σI|ψ⟩L|11⟩ + c1σI σxσI|ψ⟩L|10⟩ + c1σI σI σx|ψ⟩L|01⟩ + c2σxσxσI|ψ⟩L|10⟩ + c2σI σxσx|ψ⟩L|11⟩ + c2σxσI σx|ψ⟩L|01⟩ + c3σxσxσx|ψ⟩L|00⟩ (29)

**中文:** 运行图3电路，用作用于数据和辅助比特的 $U_{\rm QEC}$ 表示综合征提取。式(29)把各项与辅助标签相关联：无错误及XXX项对应00，XII对应11，IXI对应10，IIX对应01；双错项则与某个单错共享标签。辅助块测量并按综合征纠正后，未归一化逻辑态列于表IV。
$$\begin{aligned}U_{\rm QEC}E|\psi\rangle_L|00\rangle={}&c_0|\psi\rangle_L|00\rangle+c_1XII|\psi\rangle_L|11\rangle\\&+c_1IXI|\psi\rangle_L|10\rangle+c_1IIX|\psi\rangle_L|01\rangle\\&+c_2XXI|\psi\rangle_L|10\rangle+c_2IXX|\psi\rangle_L|11\rangle\\&+c_2XIX|\psi\rangle_L|01\rangle+c_3XXX|\psi\rangle_L|00\rangle.\end{aligned}\tag{29}$$

**解读（阅读者补充）:** 这里忠实保留原文式(29)。但按前面的表I–III检查，XXI应与IIX共享01，XIX应与IXI共享10；式中这两项标签疑似互换。表IV的最终结构不受此笔误影响。


<a id="S057"></a>

**Source:** p.9 S057 · [原页](assets/pages/p09.jpg)

**Original:** Once again, the ancilla block is measured and the appropriate correction operator is applied, yielding the results (up to renormalisation) shown in Table. IV. In each case, after correction (based on the syndrome result), we are left with approximately the same state, a superposition of a “clean state” with the logically flipped state, σxσxσx|ψ⟩. Let us now examine in detail the amplitudes now associated with each term in these states. If we consider the unitary U acting on a single, unencoded qubit, the rotation takes the state |ψ⟩ to, U|ψ⟩ = cos(ϵ)|ψ⟩ + i sin(ϵ)σx|ψ⟩ , (30) Consequently, the fidelity of the single qubit state is, Funencoded =|⟨ ψ| U|ψ⟩| 2 = cos2 ϵ≈ 1− ϵ2 (31) In contrast, the worst case fidelity 1 of the encoded qubit state after a cycle of error correction is, Fno error detected = |c0|2 |c0|2 +|c3|2 = cos6(ϵ) cos6(ϵ) + sin6(ϵ) ≈ 1− ϵ6, (32) 1 worst case fidelity assumes that the state |ψ⟩L is orthogonal to the state σxσxσx|ψ⟩L.

**中文:** 再次测量辅助系统并施加纠正（表IV）。每种结果下，纠正后都留下干净逻辑态与逻辑翻转态 $XXX|\psi\rangle_L$ 的叠加；下面比较其振幅。对未编码的单比特，
$$U|\psi\rangle=\cos\epsilon|\psi\rangle+i\sin\epsilon X|\psi\rangle.\tag{30}$$
原文给出保真度
$$F_{\rm unencoded}=|\langle\psi|U|\psi\rangle|^2=\cos^2\epsilon\simeq1-\epsilon^2.\tag{31}$$
编码后，无错误检出分支的最坏情况保真度为
$$F_0=\frac{|c_0|^2}{|c_0|^2+|c_3|^2}=\frac{\cos^6\epsilon}{\cos^6\epsilon+\sin^6\epsilon}\simeq1-\epsilon^6.\tag{32}$$
脚注1：最坏情况假定 $|\psi\rangle_L$ 与 $XXX|\psi\rangle_L$ 正交。

**解读（阅读者补充）:** 式(31)对一般输入应为cos²ε+sin²ε|⟨X⟩|²，原文值同样对应最坏情况或⟨X⟩=0；X本征态只积累整体相位。不要把条件分支的ε⁶误当成平均逻辑错误率。


<a id="T004"></a>

### 表 004 · 相干错误纠正后的逻辑态

**Placed near:** p.9 S057

**Source:** p.9 T004 / CT004

![表 004 · 相干错误纠正后的逻辑态](assets/T004.png)

<a id="CT004"></a>

**Original caption:** TABLE IV Resulting logical state after a round of error correction with the 3-qubit code.

**中文图注:** 表IV：三比特码完成一轮纠错后的逻辑态。

**Reading note:** 00分支为c₀|ψ⟩L+c₃X̄|ψ⟩L；其他三个分支均为c₁|ψ⟩L+c₂X̄|ψ⟩L，表中尚未归一化。


<a id="S058"></a>

**Source:** p.10 S058 · [原页](assets/pages/p10.jpg)

**Original:** with probability 1− 3ϵ2 + O(ϵ4) and Ferror detected = |c1|2 |c1|2 +|c2|2 = cos4(ϵ) sin2(ϵ) cos4(ϵ) sin2(ϵ) + sin4(ϵ) cos2(ϵ) ≈ 1− ϵ2, (33) with probability 3 ϵ2 + O(ϵ4). This is the general idea of how QEC suppresses errors at the logical level. During a round of error correction, if no error is detected, the error on the resulting state is suppressed from O(ϵ2) to O(ϵ6). If a single error is detected, the fidelity of the resulting state remains the same. As the 3-qubit code is a single error correcting code, if one error has already been corrected then the failure rate of the logical qubit is conditional on experiencing one further error (which will be proportional to ϵ2). As ϵ≪ 1 the majority of correction cycles will detect no error and the fidelity of the resulting encoded state is higher than when unencoded.

**中文:** 无错误检出分支以 $1-3\epsilon^2+O(\epsilon^4)$ 的概率出现；有错误检出分支总概率为 $3\epsilon^2+O(\epsilon^4)$，其最坏情况保真度为
$$F_1=\frac{|c_1|^2}{|c_1|^2+|c_2|^2}=\frac{\cos^4\epsilon\sin^2\epsilon}{\cos^4\epsilon\sin^2\epsilon+\sin^4\epsilon\cos^2\epsilon}\simeq1-\epsilon^2.\tag{33}$$
这体现了量子纠错抑制逻辑错误的基本思想：没有检出错误时，状态不保真度从 $O(\epsilon^2)$ 降到 $O(\epsilon^6)$；检出一次错误时，条件保真度阶数不变。单错纠正后再失败，需要再发生一次错误，其概率仍正比于 $\epsilon^2$。因为小误差下大多数轮次没有检出错误，编码态的总体保真度优于未编码态。

**解读（阅读者补充）:** 把两类分支加权，最坏情况下平均不保真度为3sin⁴εcos²ε+sin⁶ε≈3ε⁴；这是该例整体抑制阶数。


<a id="S059"></a>

**Source:** p.10 S059 · [原页](assets/pages/p10.jpg)

**Original:** It should be stressed that no error correction scheme will, in general, fully restore a corrupted state to the original logical state . The resulting state will generally contain a superposition or a mixture of a clean state and a logically erred state depending on whether the error process is coherent or incoherent. The point is that the fidelity of the corrupted states, at the logical level, is greater than the corresponding fidelity for unencoded qubits. Consequently the probability of measuring the correct result at the end of a specific algorithm increases when the system is encoded. The example shown here is somewhat unphysical. i.e. it assumes perfect gate operations, errors that only consists of σxrotations at a specific point in the circuit. In the coming sections we will introduce the concepts necessary when relaxing these assumptions.

**中文:** 必须强调，一般而言，任何纠错方案都不能保证把任意受损状态完全恢复为原始逻辑态。最终通常仍是干净态和逻辑错误态的叠加或混合，分别对应相干或非相干错误过程。关键是编码后逻辑保真度高于未编码时，从而提高具体算法最终正确输出的概率。本例仍有不现实的假设：所有门完美，错误只在电路某处表现为X旋转。后文将引入放宽这些假设所需的概念。

**解读（阅读者补充）:** 这一表述针对超出保证纠错集合的一般噪声；对满足纠错条件的错误集合，理想恢复可以精确成立。


## V. Shor九比特码


<a id="S060"></a>

**Source:** p.10 S060 · [原页](assets/pages/p10.jpg)

**Original:** V. THE 9-QUBIT CODE: THE FIRST FULL QUANTUM CODE The nine qubit error correcting code was first developed by Shor (Sho95) in 1995 and is based largely on the 3-qubit repetition code. The Shor code is a degenerate 2 single error correcting code, able to correct a logical qubit from one bit-flip, one phase-flip or one of each, on any of the nine physical qubits. This code is therefore sufficient to correct for an arbitrary single qubit error [Sec. IX]. 2 Degenerate quantum codes are ones where different types of errors have the same effect on the codestates.

**中文:** V. 九比特码：首个完整量子码。Shor在1995年提出的九比特码（Sho95）主要建立在三比特重复码上。这是简并的单错纠正码，可纠正九个物理比特中一次比特翻转、一次相位翻转，或两者各一次，因此足以纠正任意单比特错误（见第IX节）。脚注2：简并码中，不同错误可对码态产生相同作用。

**解读（阅读者补充）:** “各一次”包括某些分布在不同物理位置的X与Z组合，但不等于保证纠正任意两个物理量子比特上的错误。


<a id="S061"></a>

**Source:** p.10 S061 · [原页](assets/pages/p10.jpg)

**Original:** The two basis states for the code are, |0⟩L = 1√ 8(|000⟩ +|111⟩)(|000⟩ +|111⟩)(|000⟩ +|111⟩) |1⟩L = 1√ 8(|000⟩−| 111⟩)(|000⟩−| 111⟩)(|000⟩−| 111⟩) (34) and the circuit to perform the encoding is shown in Fig. 4. Correction for X errors, for each block of three qubits encoded to (|000⟩±| 111⟩)/ √ 2 is identical to the three qubit code shown earlier. By performing the correction circuit shown in Fig. 3 for each block of three qubits, single σx≡ X errors can be detected and corrected. Phase errors (σz≡ Z) are corrected by examining the sign differences between the three blocks. The circuit shown in Fig. 5 achieves this. The first set of six CNOT gates compares the sign of blocks one and two and the second set of CNOT gates compares the sign for blocks two and three. Note that a phase flip on any one qubit in a block of three has the same effect, this is why the 9-qubit code is referred to as a degenerate code. In other error correcting codes, such as the 5- or 7-qubit codes (Ste96a; LMPZ96), there is a one-to-one mapping between correctable errors and unique states. In degenerate codes such as the 9- qubit code, the mapping is not unique. Hence provided we know in which block the error occurs it does not matter which qubit we apply the correction operator to.

**中文:** 逻辑基态为
$$|0\rangle_L=\frac{(|000\rangle+|111\rangle)^{\otimes3}}{\sqrt8},\quad |1\rangle_L=\frac{(|000\rangle-|111\rangle)^{\otimes3}}{\sqrt8}.\tag{34}$$
编码电路见图4。每组三个比特的X纠错与前面的三比特码相同。对每组运行图3电路，就能检测和纠正单个X错误。Z错误则通过比较三个块的正负号来纠正（图5）：第一组六个CNOT比较块1与块2，第二组比较块2与块3。同一组三个比特中，任意一个Z错误作用相同，这就是简并性。五比特码和七比特码的单错有一一对应的可区分作用，而九比特码不要求如此；只要确定出错的块，便可在该块任一比特上施加Z纠正。

**解读（阅读者补充）:** 简并不是缺陷。恢复只需确定错误作用到码空间后的等价类，无需判断实验室中到底哪一个微观错误发生。


<a id="F004"></a>

### 图 004 · Shor九比特码编码

**Placed near:** p.10 S061

**Source:** p.10 F004 / C004

![图 004 · Shor九比特码编码](assets/F004.png)

<a id="C004"></a>

**Original caption:** FIG. 4 Circuit required to encode a single qubit with Shor’s nine qubit code.

**中文图注:** 图4：用Shor九比特码编码单个量子比特的电路。

**Reading note:** 先建立相位层重复，再把每一块扩成三比特GHZ结构。


<a id="F005"></a>

### 图 005 · 九比特码的Z纠错

**Placed near:** p.10 S061

**Source:** p.11 F005 / C005

![图 005 · 九比特码的Z纠错](assets/F005.png)

<a id="C005"></a>

**Original caption:** FIG. 5 Circuit required to perform Z-error correction for the 9-qubit code.

**中文图注:** 图5：九比特码执行Z错误纠正所需的电路。

**Reading note:** 比较三个GHZ块的相对正负号；无需确定同一块中具体哪一个比特发生Z。


<a id="S062"></a>

**Source:** p.10 S062 · [原页](assets/pages/p10.jpg)

**Original:** As the 9-qubit code can correct for a single X error in any one block of three and a single phase error on any of the nine qubits, this code is a full quantum error correcting code. Even if a bit and phase error occurs on the same qubit, the X correction circuit will detect and correct for bit flips, while the Z correction circuit

**中文:** 九比特码能纠正每组三个比特中的一次X错误，以及任意一个物理比特上的单次Z错误，所以是完整的量子纠错码。即使同一比特同时发生X和Z错误，X纠错电路仍可处理比特翻转，而Z纠错电路……

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S063"></a>

**Source:** p.11 S063 · [原页](assets/pages/p11.jpg)

**Original:** will detect and correct for phase flips. As mentioned, the X error correction does have the ability to correct for up to three individual bit flips (provided each bit flip occurs in a different block of three). However, in general, the 9-qubit code is only a single error correcting code as it cannot handle multiple errors if they occur in certain locations.

**中文:** ……检测并纠正相位翻转。如前所述，只要三个X错误分别位于不同的三比特块，X纠错可同时处理它们。但一般而言，九比特码仍只保证单错纠正，因为某些位置组合的多错无法处理。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S064"></a>

**Source:** p.11 S064 · [原页](assets/pages/p11.jpg)

**Original:** The 9-qubit code is in fact related to a useful class of error correcting codes known as Bacon-Shor codes (Bac06). These codes have the property that certain subgroups of error operators do not corrupt the logical space. For example, In the 9-qubit code, specific pairs of phase errors do not corrupt the logical states. Bacon-Shor codes are very nice codes from a computer architectural point of view. Error correction circuits and gates are generally simpler, allowing for circuit structures more amenable to the physical restrictions of a computer architecture (AC07). Additionally, Bacon-Shor codes correcting a larger number of errors have a similar structure. Therefore, are able to perform dynamical switching between codes, in a fault-tolerant manner. This allows us to adapt the amount of error correction to better reflect the noise present at a physical level (SEDH08). We will return and revisit these codes later in section XIV.A.

**中文:** 九比特码与Bacon–Shor码这一实用编码类别有关（Bac06）。后者利用某些错误算符子群不会损坏逻辑空间的性质。例如九比特码中特定的成对相位错误不会破坏逻辑态。从计算机体系结构看，Bacon–Shor码的纠错电路和逻辑门通常更简单，更容易符合物理连接限制（AC07）。可纠正更多错误的Bacon–Shor码也具有相似结构，因此可以容错地动态切换编码，以适应实际物理噪声强弱（SEDH08）；第XIV.A节将进一步讨论。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


## VI. 量子检错 Quantum error detection


<a id="S065"></a>

**Source:** p.11 S065 · [原页](assets/pages/p11.jpg)

**Original:** VI. QUANTUM ERROR DETECTION So far we have focused on the ability not only to detect errors, but also to correct them. Another approach is to not enforce the correction requirement. Post-selected quantum computation, developed by Knill (Kni05) demonstrated that large scale quantum computing could be achieved with much higher noise rates when error detection is employed instead of more costly correction protocols. The basic idea in post-selected schemes is to encode a large number of ancilla qubits with error detecting circuits. Sets of encoded qubits which pass error detection are selected and further utilized as encoded ancillas for error correction. In general, error detection is faster and requires fewer qubits than performing active error correction. By producing and verifying large numbers of encoded ancillas which are post-selected after verification, error correction can be performed without data qubits waiting as long for appropriate ancilla to be prepared, decreasing the number of errors that need to be corrected. One of the downsides to these types of schemes is that although they lead to large tolerable error rates, the resource requirements are much higher.

**中文:** VI. 量子检错。前面同时要求检测并纠正错误，另一条路线是放松“纠正”的要求。Knill的后选择量子计算（Kni05）说明，用检错代替更昂贵的纠错步骤，可使大规模量子计算容忍更高噪声。基本思想是大量制备带检错编码的辅助态，只保留通过检测的块，再用于数据纠错。检错通常更快、所需量子比特更少；提前批量制备和验证，可减少数据等待合适辅助态的时间及等待期间积累的错误。但即使可容忍错误率较高，这类方案的总体资源成本往往更高。

**解读（阅读者补充）:** 后选择适合可重新制备的辅助资源；不能随意丢弃携带未知计算输入的数据，并假定计算可重来。


<a id="S066"></a>

**Source:** p.11 S066 · [原页](assets/pages/p11.jpg)

**Original:** The simplest error detecting circuit is the 4-qubit code (GBP97). This encodes two logical qubits on to four physical qubits with the ability to detect a single error on either of the two logical qubits. The four basis

**中文:** 最简单的检错例子是四比特码（GBP97），把两个逻辑比特编码进四个物理比特，能够检测单个错误。其四个逻辑基态见下页。

**解读（阅读者补充）:** 准确说是检测任意一个物理比特上的单个Pauli错误，通常记为[[4,2,2]]。


<a id="S067"></a>

**Source:** p.12 S067 · [原页](assets/pages/p12.jpg)

**Original:** states for the code are, |00⟩ = 1√ 2(|0000⟩ +|1111⟩), |01⟩ = 1√ 2(|1100⟩ +|0011⟩), |10⟩ = 1√ 2(|1010⟩ +|0101⟩), |11⟩ = 1√ 2(|0110⟩ +|1001⟩). (35) Fig. 6 illustrates the error detection circuit that can be utilized to detect a single bit and/or phase flip on one of these encoded qubits. If a single bit and/or phase flip occurs on one of the four qubits then the ancilla qubits will be measured in the state|1⟩. For example, let us consider the cases when a single bit flip occurs on one of the four qubits. The state of the system, just prior to the measurement of the ancilla, is given in Table. V. Regardless of the location of the bit flip, the ancilla system is measured in the state|10⟩. Similarly if one considers a single phase error on any of the four qubits the ancilla measurement will return |01⟩. In both cases no information is obtained regarding where the error has occurred, hence it is not possible to correct the state. Instead the circuit can must reset and re-run.

**中文:** 该码的基态为
$$\begin{aligned}|00\rangle_L&=(|0000\rangle+|1111\rangle)/\sqrt2,\\|01\rangle_L&=(|1100\rangle+|0011\rangle)/\sqrt2,\\|10\rangle_L&=(|1010\rangle+|0101\rangle)/\sqrt2,\\|11\rangle_L&=(|0110\rangle+|1001\rangle)/\sqrt2.\end{aligned}\tag{35}$$
图6电路可检测单比特上的X、Z或两者组合。出现这类错误时，至少一个辅助比特读出1。表V列出无错误及某一比特发生X错误时测量前的状态；无论X发生在哪里，辅助结果都是10。单个Z则给出01。两种情况都不指出错误位置，因此不能完成一般恢复，必须复位并重跑。

**解读（阅读者补充）:** 其检查可用XXXX和ZZZZ；Y同时反对易于二者，对应11。检测到了“存在错误”，并不等于获得足够信息来纠正。


<a id="F006"></a>

### 图 006 · 四比特检错电路

**Placed near:** p.12 S067

**Source:** p.13 F006 / C006

![图 006 · 四比特检错电路](assets/F006.png)

<a id="C006"></a>

**Original caption:** FIG. 6 Circuit required to detect errors in the 4-qubit error detection code. If both ancilla measurements return |0⟩, then the code state is error free. If either measurement returns |1⟩, an error has occurred. Unlike the 9-qubit code, the detection of an error does not give sufficient information to correct the state.

**中文图注:** 图6：四比特检错码所需电路。两个辅助读出都为0时，原图注称码态无错；任一为1表示检出错误。与九比特码不同，检出结果不足以纠正未知位置的错误。

**Reading note:** 00只能说明未检出错误，不能排除任意高权重逻辑错误；“无错”的保证限于此前单错假设。


<a id="T005"></a>

### 表 005 · 四比特码只能检测单X

**Placed near:** p.12 S067

**Source:** p.12 T005 / CT005

![表 005 · 四比特码只能检测单X](assets/T005.png)

<a id="CT005"></a>

**Original caption:** TABLE V Qubit and ancilla state, just prior to measurement for the 4-qubit error detection code when a single bit-flip has occurred on at most one of the four qubits.

**中文图注:** 表V：四比特检错码中，至多一个物理比特发生X时，测量前的数据与辅助态。

**Reading note:** 任意Xᵢ都给10，所以不能判断i。已知丢失位置后，才可把这些信息用于擦除恢复。


## VII. 稳定子形式 Stabiliser formalism


<a id="S068"></a>

**Source:** p.12 S068 · [原页](assets/pages/p12.jpg)

**Original:** VII. STABILISER FORMALISM So far we have described error correcting codes from the state vector representation of their encoded states. This is a rather inefficient method for describing the codes as the state representations and circuits will differ from code to code. Consequently we would like a representation that has a generalised method for error correction and circuit construction, regardless of the code used. The majority of error correcting codes that are used within the literature are members of a class known as stabilizer codes. Stabilizer codes are very useful to work with. The general formalism applies broadly and there exists general rules to construct preparation circuits, correction circuits and fault-tolerant logical gate operations once the stabilizer structure of the code is known.

**中文:** VII. 稳定子形式。前文用编码态矢量描述纠错码，效率较低，因为不同码的态表示与电路都不同。我们希望有不依赖具体码的通用表示和电路构造方法。文献中广泛使用的量子纠错码大多属于稳定子码：一旦知道其稳定子结构，就有通用规则构造态制备电路、纠错电路和容错逻辑门。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S069"></a>

**Source:** p.12 S069 · [原页](assets/pages/p12.jpg)

**Original:** The stabilizer formalism was first introduced by Daniel Gottesman (Got97) and uses the Heisenberg representation for quantum mechanics. Describing quantum states in terms of operators rather than the states. A state |ψ⟩ is defined to be stabilized by some operator, K, if it is a +1 eigenstate of K, i.e. K|ψ⟩ =|ψ⟩ . (36) For example, the single qubit state |0⟩ is stabilized by the operator K = σz, i.e. σz|0⟩ =|0⟩ . (37) We can definine multi-qubit states in the same way, by examining some of the group properties of multi-qubit operators.

**中文:** Gottesman首先系统引入稳定子形式（Got97），采用类似海森堡表象的方法，用算符而非全部态振幅描述量子态。若
$$K|\psi\rangle=|\psi\rangle,\tag{36}$$
即 $|\psi\rangle$ 为K的+1本征态，便称其被K稳定。例如
$$Z|0\rangle=|0\rangle.\tag{37}$$
多比特态也可通过多比特算符的群性质来定义。

**解读（阅读者补充）:** 稳定子码指定一个共同+1本征子空间；稳定子态则是该空间维数为1的特殊情形。


<a id="S070"></a>

**Source:** p.12 S070 · [原页](assets/pages/p12.jpg)

**Original:** Within the group of all possible, single qubit operators, there exists a subgroup, denoted the Pauli group, P, which contains the following elements, P ={±σI ,±iσI ,±σx,±iσx,±σy,±iσy,±σz,±iσz}. (38) By utilizing the commutation and anti-commutation rules for the Pauli set, {σi}i=x,y,z, [σi, σj] = 2iϵijk σk, {σi, σj} = 2δij, (39) where, ϵijk = { +1 for ( i, j, k)∈{ (1, 2, 3), (2, 3, 1), (3, 1, 2)} −1 for ( i, j, k)∈{ (1, 3, 2), (3, 2, 1), (2, 1, 3)} 0 for i = j, j = k, or k = i (40) and δij = { 1 for i = j 0 for i̸= j (41) it is easy to show that P forms a group under matrix multiplication.

**中文:** 单比特泡利群包含
$$\mathcal P=\{\pm I,\pm iI,\pm X,\pm iX,\pm Y,\pm iY,\pm Z,\pm iZ\}.\tag{38}$$
利用
$$[\sigma_i,\sigma_j]=2i\epsilon_{ijk}\sigma_k,\qquad\{\sigma_i,\sigma_j\}=2\delta_{ij}I,\tag{39}$$
其中Levi–Civita符号在(1,2,3)及循环排列时为+1，反向排列为−1，任意两指标相同时为0（式40）；Kronecker符号在i=j时为1，否则为0（式41），可验证这些算符在矩阵乘法下构成群。

**解读（阅读者补充）:** 原式(39)省略反对易式右侧的单位算符，这里显式写出；不是把标量与矩阵直接等同。


<a id="S071"></a>

**Source:** p.12 S071 · [原页](assets/pages/p12.jpg)

**Original:** The Pauli group extends over N-qubits by simply taking the N fold tensor product of all elements of P, denoted as, PN =P⊗N . (42) An N-qubit stabilizer state,|ψ⟩N is then defined by the N generators of an Abelian (all elements commute) subgroup,G, of the N-qubit Pauli group, G ={ Ki| Ki|ψ⟩ =|ψ⟩ , [Ki, Kj] = 0,∀ (i, j)}⊂P N . (43) The state|ψ⟩N can be equivalently defined either through the state vector representationor by specifying the generators of the stabilizer group, G. As each stabilized state, |ψ⟩, satisfies, K|ψ⟩ =|ψ⟩, and each stabilizer is Hermitian, each stabilizer squares to the identity, K· K = I.

**中文:** N比特泡利群由单比特泡利算符张量积得到，原文记为
$$\mathcal P_N=\mathcal P^{\otimes N}.\tag{42}$$
N比特稳定子态由N个相互独立、彼此对易的生成元指定，它们生成泡利群的一个阿贝尔子群：
$$\mathcal G=\{K_i:K_i|\psi\rangle=|\psi\rangle,\ [K_i,K_j]=0\ \forall i,j\}\subset\mathcal P_N.\tag{43}$$
因此可以用态矢量或稳定子生成元等价地指定态。稳定子为厄米算符，并满足 $K^2=I$。

**解读（阅读者补充）:** 还必须要求独立生成元且群不含−I，否则共同+1空间可能维数不符或为空。这里补出“独立”以明确常规数学条件。


<a id="S072"></a>

**Source:** p.13 S072 · [原页](assets/pages/p13.jpg)

**Original:** Many extremely useful multi-qubit states are stabilizer states, including two-qubit Bell states, Greenberger- Horne-Zeilinger (GHZ) states (GHZ89; GHSZ90), Cluster states (BR01; RB01) and codeword states for QEC. As an example, consider a three qubit GHZ state, |GHZ⟩3 =|000⟩ +|111⟩√ 2 . (44) This state can be expressed via any three linearly independent generators of the |GHZ⟩3 stabilizer group, K1 = σx⊗ σx⊗ σx≡ XXX, K2 = σz⊗ σz⊗ σI≡ ZZI, K3 = σI⊗ σz⊗ σz≡ IZZ, (45) where the right-hand side of each equation is the shorthand representation of stabilizers. Similarly, the four orthogonal Bell states, ⏐⏐Φ±⟩ =|00⟩±| 11⟩√ 2 , ⏐⏐Ψ±⟩ =|01⟩±| 10⟩√ 2 , (46) are stabilized by the operators, K1 = (−1)aXX , and K2 = (−1)bZZ , where [ a, b]∈{ 0, 1}. Each of the four Bell states correspond to the four ±1 eigenstate combinations of these two operators, Φ+≡ (K1 = XX K2 = ZZ ) Φ−≡ (K1 =−XX K2 = ZZ ) Ψ+≡ ( K1 = XX K2 =−ZZ ) Ψ−≡ ( K1 =−XX K2 =−ZZ ) (47)

**中文:** 许多实用的多比特态都是稳定子态，包括双比特Bell态、GHZ态（GHZ89; GHSZ90）、簇态（BR01; RB01）和纠错码字态。例如
$$|\mathrm{GHZ}\rangle_3=(|000\rangle+|111\rangle)/\sqrt2\tag{44}$$
可由稳定子群的任意三个线性独立生成元表示，一种选择是
$$K_1=X\otimes X\otimes X=XXX,\quad K_2=ZZI,\quad K_3=IZZ.\tag{45}$$
右侧是省略张量积符号的简写。类似地，四个Bell态为
$$|\Phi^\pm\rangle=(|00\rangle\pm|11\rangle)/\sqrt2,\quad|\Psi^\pm\rangle=(|01\rangle\pm|10\rangle)/\sqrt2.\tag{46}$$
它们由 $K_1=(-1)^aXX$、$K_2=(-1)^bZZ$ 稳定，a,b取0或1。具体为 $\Phi^+:(XX,ZZ)$，$\Phi^-:(-XX,ZZ)$，$\Psi^+:(XX,-ZZ)$，$\Psi^-:(-XX,-ZZ)$（式47）。

**解读（阅读者补充）:** 一个本征值符号编码相位关系，另一个编码计算基奇偶关系。N个独立生成元只需描述O(N²)个泡利符号，避免列出2ᴺ个振幅。


## VIII. 稳定子码的制备与纠错


<a id="S073"></a>

**Source:** p.13 S073 · [原页](assets/pages/p13.jpg)

**Original:** VIII. QUANTUM ERROR CORRECTION WITH STABILISER CODES The use of the stabilizer formalism to describe quantum error correction codes is extremely useful since it allows easy synthesis of correction circuits and also allows for quick determination of what logical operations can be applied directly on encoded data. The link between stabilizer codes and stabilizer states comes about by defining a relevant coding subspace within the larger Hilbert space of a multi-qubit system.

**中文:** VIII. 用稳定子码进行量子纠错。稳定子形式非常实用：它便于合成纠错电路，并快速判断哪些逻辑门可直接作用于编码数据。稳定子码与稳定子态之间的联系，在于从多比特的大希尔伯特空间中指定一个编码子空间。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S074"></a>

**Source:** p.13 S074 · [原页](assets/pages/p13.jpg)

**Original:** To illustrate this reduction let us examine a simple two qubit example. A 2-qubit system has a Hilbert space dimension of four, however if we require that this two qubit state is stabilized by the XX operator, then there are only two orthogonal basis states which satisfies this condition, |0⟩L≡ 1√ 2 (|01⟩ +|10⟩) , |1⟩L≡ 1√ 2 (|00⟩ +|11⟩) , (48) which can be used to define a effective logical qubit. Hence by using stabilizers we can reduce the size of the Hilbert space for a multi-qubit system to an effective single qubit system. In the context of QEC, the stabilizers that are used to define the logical subspace are utilized to detect and correct for errors. A stabilizer code is therefore a subspace defined via stabilizer operators for a multi-qubit system.

**中文:** 以两个比特为例：总空间维数为4，但若要求态被XX稳定，则满足条件的子空间只有二维，可以选择
$$|0\rangle_L=(|01\rangle+|10\rangle)/\sqrt2,\quad |1\rangle_L=(|00\rangle+|11\rangle)/\sqrt2\tag{48}$$
作为逻辑基。稳定子因此把多比特空间限制成有效单比特空间。在纠错中，定义逻辑子空间的这些算符也用于检测和纠正错误。稳定子码就是由一组稳定子指定的多比特子空间。

**解读（阅读者补充）:** “只有两个正交基态”指维数为2，并不是说只有两个允许的量子态；它们的任意线性叠加也在其中。


<a id="S075"></a>

**Source:** p.13 S075 · [原页](assets/pages/p13.jpg)

**Original:** Returning to QEC, the example we focus on is the most well known quantum code; the 7-qubit Steane code first proposed in 1996 (Ste96a). The 7-qubit code is defined as a [[ n, k, d]] = [[7 , 1, 3]] quantum code, where n = 7 physical qubits encode k = 1 logical qubit with a distance between basis states d = 3, correcting t =⌊(d−1)/2⌋ = 1

**中文:** 回到纠错，我们聚焦1996年提出的七比特Steane码（Ste96a），记为 $[[n,k,d]]=[[7,1,3]]$：n=7个物理比特编码k=1个逻辑比特，距离d=3，因此保证纠正 $t=\lfloor(d-1)/2\rfloor=1$ 个……

**解读（阅读者补充）:** 一般量子码距离是最小非平凡逻辑Pauli的权重，不宜仅理解成两条量子态矢量的“距离”。


<a id="S076"></a>

**Source:** p.14 S076 · [原页](assets/pages/p14.jpg)

**Original:** error. As the code contains a single logical qubit, the code must contain two valid code states: |0⟩L and|1⟩L basis states which are, in state vector notation, |0⟩L = 1√ 8(|0000000⟩ +|1010101⟩ +|0110011⟩ +|1100110⟩ +|0001111⟩ +|1011010⟩ +|0111100⟩ +|1101001⟩), |1⟩L = 1√ 8(|1111111⟩ +|0101010⟩ +|1001100⟩ +|0011001⟩ +|1110000⟩ +|0100101⟩ +|1000011⟩ +|0010110⟩). (49)

**中文:** ……错误。它编码一个逻辑比特，因此有两个逻辑基态：
$$\begin{aligned}|0\rangle_L=\tfrac1{\sqrt8}(&|0000000\rangle+|1010101\rangle+|0110011\rangle+|1100110\rangle\\&+|0001111\rangle+|1011010\rangle+|0111100\rangle+|1101001\rangle),\\
|1\rangle_L=\tfrac1{\sqrt8}(&|1111111\rangle+|0101010\rangle+|1001100\rangle+|0011001\rangle\\&+|1110000\rangle+|0100101\rangle+|1000011\rangle+|0010110\rangle).\end{aligned}\tag{49}$$

**解读（阅读者补充）:** 第二个码字由第一个码字逐位取反得到；这预示逻辑X可由X⊗⁷实现。


<a id="S077"></a>

**Source:** p.14 S077 · [原页](assets/pages/p14.jpg)

**Original:** For a general 7-qubit state, the total dimension of the Hilbert space is 2 7. For a single logically encoded qubit, we must restrict this to a 2-dimensional subspace spanned by the states in Eq. (49). This reduction can be clearly seen via stabilizers. The stabilizer set for the 7-qubit code is fully specified by the six operators, K1 = IIIXXXX, K 2 = XIXIXIX, K3 = IXXIIXX, K 4 = IIIZZZZ K5 = ZIZIZIZ, K 6 = IZZIIZZ. (50) Each of the valid codestates for the 7-qubit code are stabilized by these operators. As the dimensionality of a 7-qubit system is 2 7 and there are six stabilizers, the total dimension of this subspace defined by the stabilizer group is 27−6 = 2. The stabilizer set now defines an effective 2-dimensional subspace, and thus a single encoded qubit3.

**中文:** 一般七比特态所在空间维数为 $2^7$；编码一个逻辑比特只使用式(49)张成的二维子空间。稳定子清楚展示这种缩减。六个生成元为
$$\begin{aligned}K_1&=IIIXXXX,&K_2&=XIXIXIX,&K_3&=IXXIIXX,\\K_4&=IIIZZZZ,&K_5&=ZIZIZIZ,&K_6&=IZZIIZZ.\end{aligned}\tag{50}$$
两个合法码态都被这些算符稳定。六个独立稳定子把空间维数缩至 $2^{7-6}=2$，即一个逻辑比特。

**解读（阅读者补充）:** 脚注3的一般公式是：n个物理比特、r个独立稳定子生成元，编码n−r个逻辑比特。避免把脚注中的“k个生成元”与[[n,k,d]]的k混淆。


<a id="S078"></a>

**Source:** p.14 S078 · [原页](assets/pages/p14.jpg)

**Original:** The final operator fixes the encoded state to one of the two codewords. For the Steane code this operator is ¯Z = ZZZZZZZ = Z⊗7, where ¯Z|0⟩L =|0⟩L and ¯Z|1⟩L = −| 1⟩L. Notice that these generators for the stabilizer set separate into elements consisting solely of X or Z operators. This defines the code as a Calderbank- Shor-Steane (CSS) code. CSS codes are useful since they allow for the straightforward application of several logical gate operations directly to the encoded data [Section XI].

**中文:** 最后再用一个逻辑算符选定两个码字中的一个。对Steane码，$\bar Z=Z^{\otimes7}$，满足 $\bar Z|0\rangle_L=|0\rangle_L$、$\bar Z|1\rangle_L=-|1\rangle_L$。注意生成元可分成只含X与只含Z两组，这使其属于Calderbank–Shor–Steane（CSS）码。CSS结构使一些逻辑门容易直接施加到编码数据上（第XI节）。

**解读（阅读者补充）:** 逻辑Z与全部稳定子对易，却不属于稳定子群；测量它会读取逻辑信息，不能作为未知态纠错中的常规检查。


<a id="S079"></a>

**Source:** p.14 S079 · [原页](assets/pages/p14.jpg)

**Original:** Although the 7-qubit code is the most well-known stabilizer code, there are other stabilizer codes which encode multiple logical qubits and correct for more errors (Got97). Despite these advantages, larger codes generally require more complicated error correction circuits. As the complexity of the error correction circuits increase, adapting such codes to physical computer architectures becomes more difficult. Tables VI and VII show the stabilizer structure of two other well-known codes. 3 In general, for an n qubit system, the total dimensionality of the Hilbert space is 2 n, if a stabilizer set is defined over this system containing k multiplicativity independent generators, then the dimension of the subspace is 2 n−k and therefore the stabilizer set defines a subspace containing n− k logical qubits. The 9-qubit code (Sho95) examined earlier, and the 5- qubit code (LMPZ96) which represents the smallest possible quantum code that corrects for a single error.

**中文:** 七比特码虽最著名，还有许多稳定子码能编码多个逻辑比特或纠正更多错误（Got97）。但更大的码通常需要更复杂的纠错电路，因而更难适应实际计算机体系结构。表VI、VII给出另两个著名例子：前面讨论的Shor九比特码（Sho95），以及可纠正任意单比特错误的最小五比特码（LMPZ96）。

**解读（阅读者补充）:** 码参数好并不自动等于电路表现好；检查权重、连接、辅助比特、时序和译码成本都很关键。


<a id="T006"></a>

### 表 006 · Shor码八个稳定子

**Placed near:** p.14 S079

**Source:** p.14 T006 / CT006

![表 006 · Shor码八个稳定子](assets/T006.png)

<a id="CT006"></a>

**Original caption:** TABLE VI The eight stabilizers for the 9-qubit Shor code, encoding nine physical qubits into one logical qubit to correct for a single X and/or Z error.

**中文图注:** 表VI：九比特Shor码的八个独立稳定子，将9个物理比特编码成1个逻辑比特，纠正单个X和/或Z错误。

**Reading note:** 六个两体Z检查比较块内比特，两个六体X检查比较块间相位。


<a id="T007"></a>

### 表 007 · 五比特码四个稳定子

**Placed near:** p.14 S079

**Source:** p.14 T007 / CT007

![表 007 · 五比特码四个稳定子](assets/T007.png)

<a id="CT007"></a>

**Original caption:** TABLE VII The four stabilizers for the [[5,1,3]] quantum code, encoding five physical qubits into one logical qubit to correct for a single X, Y or Z error. Unlike the 7- and 9- qubit codes, the [[5,1,3]] code is a non-CSS code, since the stabilizer set does not separate into X and Z sectors. Additionally, this code can only correct a single error where as the 7- and 9-qubit codes can correct for a maximum of 2 errors (a single X and Z error provided they occur on different qubits)

**中文图注:** 表VII：[[5,1,3]]码的四个稳定子，纠正任意单个X、Y、Z错误。它不分成纯X和纯Z两组，属于非CSS码。图注还比较七、九比特码对某些不同位置一X一Z组合的纠正能力。

**Reading note:** “可处理两错”只指特定X/Z类型与组合，不是任意双比特错误保证。


<a id="S080"></a>

**Source:** p.14 S080 · [原页](assets/pages/p14.jpg)

**Original:** A. State preparation Using the stabilizer structure for QEC codes, the logical state preparation and error correcting procedure is straightforward. Recall that valid codeword states are defined as simultaneous +1 eigenstates of each generator of the stabilizer group. In order to prepare a logical state from an arbitrary input, we need to project qubits into eigenstates of each of these operators. Consider the circuit shown in Fig. 7. For an arbitrary input state, |ψ⟩I, an ancilla which is initialized in the

**中文:** A. 态制备。知道纠错码的稳定子结构后，就可系统构造逻辑态制备与纠错。合法码态是所有生成元的共同+1本征态；从输入态制备编码态，需要把量子比特投影到这些算符的本征空间。考虑图7：对任意输入 $|\psi\rangle_I$，先初始化一个辅助比特于……

**解读（阅读者补充）:** 此处投影用于制备特定逻辑基态；不能未经分析就声称“测量所有稳定子”能把任意未知单比特自动编码成对应逻辑态。


<a id="F007"></a>

### 图 007 · 通用厄米算符测量

**Placed near:** p.14 S080

**Source:** p.15 F007 / C007

![图 007 · 通用厄米算符测量](assets/F007.png)

<a id="C007"></a>

**Original caption:** FIG. 7 Quantum Circuit required to project an arbitrary state,|ψ⟩I into a ±1 eigenstate of the Hermitian operator, U = U†. The measurement result of the ancilla determines which eigenstate|ψ⟩I is projected to and since the operator, U is Hermitian and unitary can only have the two eigenvalues ±1.

**中文图注:** 图7：把任意输入|ψ⟩I投影到厄米算符U=U†的±1本征空间的电路。辅助测量结果确定投影分支；同时幺正且厄米的U只有±1本征值。

**Reading note:** H—controlled-U—H把U的本征值写到辅助比特；投影为(I±U)/2。


<a id="S081"></a>

**Source:** p.15 S081 · [原页](assets/pages/p15.jpg)

**Original:** |0⟩ state is used as a control qubit for a unitary and Hermitian operation ( U† = U, U2 = I) on |ψ⟩I. After the second Hadamard gate is performed, the state of the system is, |ψ⟩F = 1 2(|ψ⟩I + U|ψ⟩I)|0⟩+ 1 2(|ψ⟩I− U|ψ⟩I)|1⟩ . (51) The ancilla qubit is then measured in the computational basis. If the result is |0⟩, the input state is projected to (neglecting normalisation), |ψ⟩F =|ψ⟩I + U|ψ⟩I . (52) Since U is unitary and Hermitian, U|ψ⟩F =|ψ⟩F , hence |ψ⟩F is a +1 eigenstate of U. If the ancilla is measured to be|1⟩, then the input is projected to the state, |ψ⟩F =|ψ⟩I− U|ψ⟩I , (53) which is the −1 eigenstate of U. Therefore, provided U is Hermitian, the general circuit of Fig. 7 will project an arbitrary input state to a ±1 eigenstate of U.4 This procedure is well known and is referred to as either a “parity” or “operator” measurement (NC00).

**中文:** ……$|0\rangle$，再把它作为控制端，对数据施加既幺正又厄米的U，即 $U^\dagger=U$、$U^2=I$。第二个H之后，
$$|\psi\rangle_F=\tfrac12(|\psi\rangle_I+U|\psi\rangle_I)|0\rangle+\tfrac12(|\psi\rangle_I-U|\psi\rangle_I)|1\rangle.\tag{51}$$
辅助比特在计算基测量，结果0使数据变为未归一化的
$$|\psi\rangle_F=(I+U)|\psi\rangle_I,\tag{52}$$
它是U的+1本征态；结果1则给出
$$|\psi\rangle_F=(I-U)|\psi\rangle_I,\tag{53}$$
为−1本征态。因此图7实现任意输入态对U的±1本征空间投影，称为奇偶或算符测量（NC00）。脚注4：同时厄米且幺正的算符，其本征值只能为±1。

**解读（阅读者补充）:** 真正的投影算符为P±=(I±U)/2。测的是U，而非逐个测量组成U的单比特Pauli，否则通常会泄露更多信息。


<a id="S082"></a>

**Source:** p.15 S082 · [原页](assets/pages/p15.jpg)

**Original:** From this construction it should be clear how QEC state preparation proceeds. Taking the [[7 , 1, 3]] code as an example (the following technique is not unique or optimal for preparing and correcting the 7-qubit code (Ste97a; Ste02) but once this idea is understood, readers should have little difficultly understanding other correction techniques), 7-qubits are first initialized in the state|0⟩⊗7. The circuit shown in Fig. 7 is applied three times with U = K1, K2, K3, projecting the input state into a simultaneous ±1 eigenstate of each X generator of the stabilizer group for the [[7 , 1, 3]] code. The result 4 An operator, U, which is both Hermitian and unitary can only have eigenvalues of±1 of each operator measurement is then used to classically control a single qubit Z gate which is applied to one of the seven qubits at the end of the preparation. This single Z gate converts any −1 projected eigenstates into +1 eigenstates. Notice that the final three stabilizers do not need to be measured due to the input state, |0⟩⊗7, already being a +1 eigenstate of K4, K5 and K6. Additionally as the state |0⟩⊗7 is also a +1 eigenstate of K7, the initial state will be |0⟩L state. Fig. 8 illustrates the final circuit, where instead of one ancilla, three are utilized to speed up the state preparation by performing each operator measurement in parallel.

**中文:** 由此可理解纠错态的制备。以 $[[7,1,3]]$ 为例，先准备 $|0\rangle^{\otimes7}$，再分别以 $U=K_1,K_2,K_3$ 运行图7，使数据成为三个X稳定子的共同±1本征态。该方法不是唯一或最优的（Ste97a; Ste02），但便于理解其他方案。各测量结果控制最后对某一数据比特施加一个Z门，把所有−1本征值转换为+1。后三个Z稳定子无需测量，因为初态本来就为其+1本征态；初态也满足逻辑Z为+1，因此制备的是 $|0\rangle_L$。图8用三个辅助比特并行测量以提速。

**解读（阅读者补充）:** 原文把逻辑Z写作K₇，这不是式(50)六个纠错稳定子中的额外常规检查。若三项测量均为0，不需施加Z，公式i=0应按“不操作”解释。


<a id="F008"></a>

### 图 008 · Steane逻辑0的理想制备

**Placed near:** p.15 S082

**Source:** p.15 F008 / C008

![图 008 · Steane逻辑0的理想制备](assets/F008.png)

<a id="C008"></a>

**Original caption:** FIG. 8 Quantum circuit to prepare the [[7 , 1, 3]] logical |0⟩ state. The input state |0⟩⊗7 is projected into an eigenstate of each of the X stabilizers shown in Eq. (50). After each ancilla measurement the classical results are used to apply a single qubit Z gate to qubit i = 1 M2 + 2M3 + 4M1 which converts the state from a −1 eigenstates of ( K 1, K2, K3) to +1 eigenstates.

**中文图注:** 图8：制备[[7,1,3]]逻辑0的电路。输入|0⟩⊗⁷被投影到式(50)各X稳定子的本征空间。依据辅助测量结果，在i=M₂+2M₃+4M₁处施一个Z，将相关−1本征值变为+1。

**Reading note:** i=0时不操作。测得的是检查本征值，尚未处理测量电路本身的故障传播。


<a id="S083"></a>

**Source:** p.15 S083 · [原页](assets/pages/p15.jpg)

**Original:** As a quick aside, let us detail exactly how the relevant logical basis states can be derived from the stabilizer structure of the code by utilizing this preparation procedure. We will use the stabilizer set shown in Table VII to calculate the |0⟩L state for the 5-qubit code as we have not yet explicitly shown the state vectors for the two logical state. The four stabilizer generators are given by, K1 = XZZXI, K 2 = IXZZX, K3 = XIXZZ, K 4 = ZXIXZ. (54) In an identical way to the 7-qubit code, projecting an arbitrary state into a +1 eigenstate of these operators define the two logical basis states, |0⟩L and|1⟩L. The logical operator, ¯Z = ZZZZZ , then fixes the state to either|0⟩L or|1⟩L. Therefore, calculating|0⟩L from some initial un-encoded state requires us to project the initial state into a +1 eigenstate of these operators. If we take the initial, un-encoded state as|00000⟩, then it is already a +1 eigenstate of ¯Z. Therefore, to find |0⟩L we simply

**中文:** 顺便说明如何由稳定子直接求逻辑基态。五比特码的生成元为
$$K_1=XZZXI,\quad K_2=IXZZX,\quad K_3=XIXZZ,\quad K_4=ZXIXZ.\tag{54}$$
把输入投影到这些生成元的共同+1空间，即得到由 $|0\rangle_L,|1\rangle_L$ 张成的二维空间，再用 $\bar Z=ZZZZZ$ 选定基态。选择 $|00000\rangle$ 作初态时，它已是 $\bar Z$ 的+1本征态，因此只需……

**解读（阅读者补充）:** 下面的投影乘积是代数计算方法；直接实现多比特受控操作时还需额外的容错电路设计。


<a id="S084"></a>

**Source:** p.16 S084 · [原页](assets/pages/p16.jpg)

**Original:** calculate, |0⟩L = 4∏ i=1 (I⊗5 + Ki)|00000⟩ , (55) up to normalization. Expanding out this product, we find, |0⟩L = 1 4(|00000⟩ +|01010⟩ +|10100⟩−| 11110⟩ + |01001⟩−| 00011⟩−| 11101⟩−| 10111⟩ + |10010⟩−| 11000⟩−| 00110⟩−| 01100⟩− |11011⟩−| 10001⟩−| 01111⟩ +|00101⟩). (56) Note, that the above state vector does not match up with those given in (LMPZ96) 5. However, these vectors are equivalent up to local rotations on each qubit.

**中文:** ……计算未归一化的
$$|0\rangle_L\propto\prod_{i=1}^{4}(I^{\otimes5}+K_i)|00000\rangle.\tag{55}$$
展开后得到
$$\begin{aligned}|0\rangle_L=\tfrac14(&|00000\rangle+|01010\rangle+|10100\rangle-|11110\rangle\\&+|01001\rangle-|00011\rangle-|11101\rangle-|10111\rangle\\&+|10010\rangle-|11000\rangle-|00110\rangle-|01100\rangle\\&-|11011\rangle-|10001\rangle-|01111\rangle+|00101\rangle).\end{aligned}\tag{56}$$
这与LMPZ96的态矢量表面上不同，但通过各比特的局域旋转等价。脚注5：稳定子形式是在五比特码提出后才引入的。

**解读（阅读者补充）:** 不同生成元和局域基选择会给出不同码字展开，比较编码时应检查等价变换而非逐项外观。


<a id="S085"></a>

**Source:** p.16 S085 · [原页](assets/pages/p16.jpg)

**Original:** B. Error correction Error correction using stabilizer codes is an extension of the state preparation. Consider an arbitrary single qubit state that has been encoded as, α|0⟩ + β|1⟩→ α|0⟩L + β|1⟩L =|ψ⟩L . (57) Now assume that an error occurs on one (or multiple) qubits which is described via the operator E, where E is a combination of X and/or Z errors over the N physical qubits of the logical state (and therefore an element of the N-qubit Pauli group,PN). By definition of stabilizer codes, Ki|ψ⟩L =|ψ⟩L, i∈ [1, .., N− k], for a code encoding k logical qubits. Hence the erred state, E|ψ⟩L, satisfies, KiE|ψ⟩L = (−1)mEKi|ψ⟩L = (−1)mE|ψ⟩L . (58) where m is defined as m = 0, if [E, Ki] = 0 and m = 1, if {E, Ki} = 0 (E and K are Pauli group operators and all Pauli group operators either commute or anti-commute). Therefore, if the error operator commutes with the stabilizer, the state remains a +1 eigenstate of Ki, if the error operator anti-commutes with the stabilizer then the logical state is flipped to a −1 eigenstate of Ki.

**中文:** B. 纠错。稳定子码纠错是态制备思想的扩展。先将未知单比特编码为
$$\alpha|0\rangle+\beta|1\rangle\mapsto\alpha|0\rangle_L+\beta|1\rangle_L=|\psi\rangle_L.\tag{57}$$
假定一个或多个物理比特出现泡利错误 $E\in\mathcal P_N$。对编码k个逻辑比特的码，$K_i|\psi\rangle_L=|\psi\rangle_L$，i=1,…,N−k。于是
$$K_iE|\psi\rangle_L=(-1)^mEK_i|\psi\rangle_L=(-1)^mE|\psi\rangle_L,\tag{58}$$
其中E与Kᵢ对易时m=0，反对易时m=1。故对易错误保持+1本征值，反对易错误把它翻到−1。

**解读（阅读者补充）:** 综合征测量的核心只有这条代数关系。用二进制表示泡利串后，可把它转化为校验矩阵运算。


<a id="S086"></a>

**Source:** p.16 S086 · [原页](assets/pages/p16.jpg)

**Original:** The general procedure for error correction is identical to state preparation. Each of the code stabilizers is sequentially measured. Since a error free state is already a +1 eigenstate of all the stabilizers, errors which anticommute with any of the stabilizers describing the code will flip the relevant eigenstate and consequently measuring the parity of these stabilizers will return a result of |1⟩. Taking the [[7 , 1, 3]] code as an example, if the error 5 The stabilizer formalism was introduced after the 5-qubit code. operator is E = Xi (where i = 1 , ...,7), representing a bit-flip on any one of the 7 physical qubits, then regardless of the location, E will anti-commute with a unique combination of K4, K5 and K6. Hence the classical results of measuring these three operators will indicate if and where a single X error has occurred. Similarly, if E = Zi, then the error operator will anti-commute with a unique combination of, K1, K2 and K3. Consequently, the first three stabilizers for the [[7, 1, 3]] code correspond to Z error correction while the second three stabilizers correspond to X error correction. Note that correction for Pauli Y errors is achieved by correcting in the X and Z sector since a Y error on a single qubit is equivalent to both an X and Z error on the same qubit, i.e. Y = iXZ .

**中文:** 一般过程与态制备相同：测量各稳定子。无错态的所有本征值为+1；若错误与某稳定子反对易，相应奇偶测量输出1。Steane码中，任意单个 $X_i$ 都会与 $K_4,K_5,K_6$ 的一个独特组合反对易，因此三项结果指出是否有X错误及其位置。类似地，$Z_i$ 由 $K_1,K_2,K_3$ 检出。所以前三个稳定子用于Z纠错，后三个用于X纠错。由于 $Y=iXZ$，同一位置同时检测并纠正X与Z，也就纠正Y。

**解读（阅读者补充）:** 对X型稳定子测量能看见Z错误；对Z型检查则看见X错误。名称反过来是因为用的是反对易关系。


<a id="S087"></a>

**Source:** p.16 S087 · [原页](assets/pages/p16.jpg)

**Original:** The circuit shown in Fig. 9 illustrates the circuit for full error correction with the [[7 , 1, 3]] code. As you can see it is simply an extension of the preparation circuit shown in Fig. 8, where all six stabilizers are measured across the data block. Even though we have specifically used the [[7, 1, 3]] code as an example, this procedure for error correction and state preparation will work for all stabilizer codes (although other correction procedures are possible (Ste97a; Ste02; Kni05)).

**中文:** 图9是完整七比特码纠错电路，是图8制备电路的延伸，测量全部六个稳定子。尽管示例采用Steane码，这种状态制备和纠错思想适用于所有稳定子码；也存在其他具体纠错方案（Ste97a; Ste02; Kni05）。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="F009"></a>

### 图 009 · Steane码完整理想纠错

**Placed near:** p.16 S087

**Source:** p.17 F009 / C009

![图 009 · Steane码完整理想纠错](assets/F009.png)

<a id="C009"></a>

**Original caption:** FIG. 9 Quantum circuit to to correct for a single X and/or Z error using the [[7 , 1, 3]] code. Each of the six stabilizers are measured, with the first three detecting and correcting for Z errors, while the last three detect and correct for X errors.

**中文图注:** 图9：[[7,1,3]]码纠正单个X和/或Z错误的电路。测量全部六个稳定子，前三项检测并纠正Z，后三项检测并纠正X。

**Reading note:** 公式位置索引依检查行顺序定义；同一位置的两类综合征可对应Y。


## IX. 量子错误的离散化 Digitization


<a id="S088"></a>

**Source:** p.16 S088 · [原页](assets/pages/p16.jpg)

**Original:** IX. DIGITIZATION OF QUANTUM ERRORS Up until now we have remained fairly abstract regarding the analysis of quantum errors. Specifically, we have examined QEC from the standpoint of a discrete set of Pauli errors occurring at certain locations within a larger quantum circuit. In this section we examine how this analysis of errors relates to some of the more realistic processes such as environmental decoherence and systematic gate errors.

**中文:** IX. 量子错误的离散化。此前主要从电路特定位置出现离散泡利错误的抽象角度分析量子纠错。本节将其与环境退相干、系统性门误差等更实际的连续过程联系起来。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S089"></a>

**Source:** p.16 S089 · [原页](assets/pages/p16.jpg)

**Original:** Digitization of quantum noise is often assumed when people examine the stability of quantum circuit design or attempt to calculate thresholds for concatenated error correction [Section. X.D]. However, the link between discrete Pauli errors to more general, continuous noise only makes sense when we consider the stabilizer nature of the correction procedure. Recall from section VII that correction is performed by re-projecting a potentially corrupt data block into +1 eigenstates of the code stabilizers. A general continuous mapping from a “clean” codeword state to a corrupt one will not be eigenstates of the code stabilizers. Instead they will be in superpositions of eigenstates. Measuring the parity of each of the stabilizers acts to digitize the quantum noise. We will first introduce how a coherent systematic error, caused by imperfect implementation of quantum gates, are digitized during correction, after which we will briefly discuss environmental decoherence from the standpoint of a Markovian decoherence model.

**中文:** 分析量子电路稳定性或级联纠错阈值时，常直接假定噪声已离散化。但离散泡利错误与一般连续噪声的联系，只有结合稳定子纠错程序才清楚。纠错把受损数据重新投影回稳定子的+1空间。一般连续错误会使干净码态成为多个稳定子本征空间的叠加；测量各稳定子的奇偶值，便把噪声的综合征离散化。下面先讨论不完美量子门产生的相干系统误差，再讨论Markov退相干。

**解读（阅读者补充）:** 测量消除不同综合征间的相干性；同一综合征内的不同逻辑作用仍可能相干，不能据此推断任意噪声都化为独立Pauli噪声。


<a id="S090"></a>

**Source:** p.17 S090 · [原页](assets/pages/p17.jpg)

**Original:** A. Systematic gate errors We have already shown a primitive example of how systematic gate errors are digitized into a discrete set of Pauli operators in Sec. III. However, in that case we only considered a very restrictive type of error, namely the coherent operator U = exp(iϵX). We can easily extend this analysis to cover all types of systematic gate errors. Consider an N qubit unitary operation, UN, which is valid on encoded data. Assume that UN is applied inaccurately such that the resultant operation is actually UN. Given a general encoded state |ψ⟩N, the final state can be expressed as, UN|ψ⟩L = UEUN|ψ⟩L = ∑ j αjEj|ψ2⟩L , (59) where|ψ2⟩L = UN|ψ⟩L is the perfectly applied N qubit gate, (the stabilizer group for|ψ′⟩L remains invariant under the operation UN [see Sec. XI]) and UE is a coherent error operator which is expanded in terms of the N qubit Pauli Group, Ej∈ PN. Now append two ancilla blocks, |A0⟩X and|A0⟩Z. These are generally initialized to the state that corresponds to no detected errors (but can be other initial states up to a redefinition of the measurement results) and are used for X and Z correction. We then run the syndrome extraction procedure, which we represent by the unitary operator, UQEC. It will be assumed that |ψ⟩L is encoded with a QEC code which can correct for a single error (both X and/or Z), and the error operators Ej are a maximum of weight one (i.e. Ej contains at most one non-identity term e.g. E1 = X1⊗ I⊗(N−1)) 6, hence there is a one-to-one map- 6 This assumption is for demonstration purposes. In reality, all qubits will experience errors and henceEj can be of higher weight ping between the error operators, Ej, and the orthogonal basis states of the ancilla blocks, UQECU′ N|ψ⟩L|A0⟩X|A0⟩Z = UQEC ∑ j αjEj|ψ′⟩L|A0⟩X|A0⟩Z = ∑ j αjEj|ψ′⟩L|Aj⟩X|Aj⟩Z . (60)

**中文:** A. 系统性门误差。前面已用 $U=\exp(i\epsilon X)$ 展示离散化，但那只是受限例子。对一般N比特合法逻辑幺正门 $U_N$，设实际执行的是 $U'_N=U_EU_N$。对编码态，
$$U'_N|\psi\rangle_L=U_EU_N|\psi\rangle_L=\sum_j\alpha_jE_j|\psi'\rangle_L,\quad|\psi'\rangle_L=U_N|\psi\rangle_L.\tag{59}$$
将误差算符 $U_E$ 展开为N比特泡利串 $E_j$。增加X与Z纠错辅助块 $|A_0\rangle_X,|A_0\rangle_Z$，通常初始化到无错误标签。为演示，假定码能纠正单个X和/或Z错误，且所有 $E_j$ 权重至多为1，于是可纠正错误与辅助系统的正交综合征状态一一对应：
$$U_{\rm QEC}U'_N|\psi\rangle_L|A_0\rangle_X|A_0\rangle_Z=\sum_j\alpha_jE_j|\psi'\rangle_L|A_j\rangle_X|A_j\rangle_Z.\tag{60}$$

**解读（阅读者补充）:** 撇号在PDF抽取中容易丢失，这里依上下文恢复。两块标签是合并的综合征记号，单个块本身不一定区分全部错误。


<a id="S091"></a>

**Source:** p.17 S091 · [原页](assets/pages/p17.jpg)

**Original:** The above assumes a non-degenerate quantum code 7. The ancilla blocks are then measured, projecting the data blocks into the state Ej|ψ′⟩L with probability|αj|2. After measurement the correction E† j is applied based on the syndrome result. As the error operation Ej is simply an element ofPN, correcting for X and Z independently is sufficient to correct for all error operators (as Y errors are corrected when a bit and phase error is detected and corrected on the same qubit).

**中文:** 上式假定非简并码。测量辅助系统，以概率 $|\alpha_j|^2$ 把数据投影为 $E_j|\psi'\rangle_L$，随后按综合征施加 $E_j^\dagger$。由于Eⱼ是泡利串，分别纠正X与Z足够；Y通过同一位置的比特、相位纠正处理。

**解读（阅读者补充）:** 这是所有展开项均在保证可纠正集合中、且综合征可区分时的结论。简并情形需按错误等价类求和。


<a id="S092"></a>

**Source:** p.17 S092 · [原页](assets/pages/p17.jpg)

**Original:** For well designed gates, very small systematic inaccuracies lead to the expansion co-efficient α0≈ 1, with all other coefficients, αj̸=0 ≪ 1. Hence during correction there will be a very high probability that no error is detected. This is the digitization effect of QEC. Since codeword states are eigenstates of the stabilizers, re-projecting the state when each stabilizer is measured forces any continuous noise operator to collapse. The strength of the error is then related to the probability (up to a weight N operator on an N qubit system). The ability of the error correction code to correct for higher weight errors depend on how all these Ej map the ancilla states under UQEC. 7 A degenerate quantum code is one where multiple unique errors can map to the same state, in the case of Eq. (60) this would mean two operators Ej and E′ j, under the unitary UQEC map |A0⟩X and|A0⟩Z to the same ancilla state

**中文:** 设计良好的门仅有微小系统误差时，展开系数 $\alpha_0\simeq1$，其他 $\alpha_{j\ne0}\ll1$，所以纠错中最可能没有检出错误。这就是量子纠错的离散化作用：码态为稳定子本征态，各项测量使连续噪声对应的叠加投影到综合征分支，误差强度体现为某离散错误分支出现的概率……

脚注6：将Eⱼ限制为权重1只是演示；实际N比特系统中可出现直到权重N的泡利串，能否纠正取决于其在综合征提取中的映射。脚注7：简并码允许不同错误映到相同码态作用及相同辅助标签。

**解读（阅读者补充）:** 小误差不必意味着长电路中所有高权重项都可忽略；还需控制噪声相关性和传播。


<a id="S093"></a>

**Source:** p.18 S093 · [原页](assets/pages/p18.jpg)

**Original:** that the data block collabses to a specific Pauli error acting on the codestate. The physical mechanisms which are used to construct quantum gates is what determines the form of UE and hence the form of the error operators, Ej and their respective coefficients, αj.

**中文:** ……即数据块坍缩到某个泡利错误作用于码态的分支。实际构造量子门的物理机制，决定 $U_E$ 的形式及展开中的 $E_j$ 和系数 $\alpha_j$。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S094"></a>

**Source:** p.18 S094 · [原页](assets/pages/p18.jpg)

**Original:** B. Environmental decoherence A complete analysis of environmental decoherence in relation to quantum information is a lengthy topic. Instead of a detailed review, we will instead present a simplified example to highlight how QEC relates to environmental effects.

**中文:** B. 环境退相干。完整讨论环境退相干与量子信息需要大量篇幅；这里仅给出简化实例，突出它与量子纠错的联系。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S095"></a>

**Source:** p.18 S095 · [原页](assets/pages/p18.jpg)

**Original:** The Lindblad formalism (Gar91; NC00; DWM03) provides an elegant method for analyzing the effect of decoherence on open quantum systems. This model does have several assumptions, most notably that the environmental bath couples weakly to the system (Born approximation), the system and environment are initially in some separable state and that each qubit experiences temporally un-correlated noise (Markovian approximation). While these assumptions are utilized for a variety of systems (BHPC03; BM03; BKD04), it is known that they may not hold in some cases (HMCS00; MCM +05; APN+05; ALKH02). This is particularly important in superconducting systems, where decoherence can be caused by small numbers of fluctuating charges which induces coloured noise therefore violating the assumption of non-markovian dynamics. In this case more specific decoherence models need to be considered.

**中文:** Lindblad形式（Gar91; NC00; DWM03）为开放系统退相干分析提供了方便工具。其常用微观推导依赖若干近似，尤其是弱系统–环境耦合（Born近似）、初始可分离，以及时间上无相关噪声（Markov近似）。这些近似适用于许多系统（BHPC03; BM03; BKD04），但并非总成立（HMCS00; MCM+05; APN+05; ALKH02）。例如超导系统中少数涨落电荷可产生有色噪声，违反Markov假设，此时需要更具体的模型。

**解读（阅读者补充）:** 原文末句误写“violating the assumption of non-markovian dynamics”；按上下文应是违反Markov假设。译文明确按物理含义处理，并在翻译说明中记录。


<a id="S096"></a>

**Source:** p.18 S096 · [原页](assets/pages/p18.jpg)

**Original:** Using this formalism, the evolution of the density matrix can be written as, ∂tρ =− i ℏ[H, ρ] + ∑ k ΓkLk[ρ], (61) where H is the Hamiltonian, representing coherent, dynamical evolution of the system andLk[ρ] = ([Lk, ρL† k]+ [Lkρ, L† k])/2 represents the incoherent evolution. The operators Lk are known as the Lindblad quantum jump operators and are used to model specific decoherence channels, with each operator associated with some rate Γk≥ 0. This differential equation is known as the quantum Louiville equation or more generally, the density matrix master equation.

**中文:** 密度矩阵演化可写为
$$\partial_t\rho=-\frac i\hbar[H,\rho]+\sum_k\Gamma_k\mathcal L_k[\rho],\tag{61}$$
其中H描述相干动力学，
$$\mathcal L_k[\rho]=\tfrac12([L_k,\rho L_k^\dagger]+[L_k\rho,L_k^\dagger])=L_k\rho L_k^\dagger-\tfrac12\{L_k^\dagger L_k,\rho\}$$
描述非相干演化。$L_k$ 是用于特定退相干信道的Lindblad跃迁算符，对应非负速率 $\Gamma_k$。该方程称量子Liouville方程，或更一般地称密度矩阵主方程。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S097"></a>

**Source:** p.18 S097 · [原页](assets/pages/p18.jpg)

**Original:** To link Markovian decoherence to QEC, consider a special set of decoherence channels which represent a single qubit undergoing dephasing, spontaneous emission and spontaneous absorption. This helps to simplify the calculation. Dephasing of a single qubit is modeled by the Lindblad operator L1 = Z while spontaneous emission/absorption are modeled by the operators L2 =|0⟩⟨ 1| and L3 =|1⟩⟨ 0| respectively. For the sake of simplicity, we assume that absorption/emission occur at the same rate, Γ. Although this is unphysical, it does simplify the calculation significantly for this example. The density matrix evolution is given by, ∂tρ =− i ℏ[H, ρ] + ΓZ(ZρZ− ρ) + Γ 2 (XρX + Y ρY− 2ρ). (62)

**中文:** 为联系Markov退相干与纠错，考虑单比特退相位、自发发射和吸收。跃迁算符依次取 $L_1=Z$、$L_2=|0\rangle\langle1|$、$L_3=|1\rangle\langle0|$。为了简化，假定吸收与发射速率同为Γ；原文指出这一假定并不符合其通常物理情景。于是
$$\partial_t\rho=-\frac i\hbar[H,\rho]+\Gamma_z(Z\rho Z-\rho)+\frac\Gamma2(X\rho X+Y\rho Y-2\rho).\tag{62}$$

**解读（阅读者补充）:** 相等升降跃迁使稳态为I/2，是对称的教学模型；通常低温能量弛豫不能直接用同样的Pauli混合精确替代。


<a id="S098"></a>

**Source:** p.18 S098 · [原页](assets/pages/p18.jpg)

**Original:** If we assumed that the qubit is not undergoing any coherent evolution ( H = 0), i.e. a memory stage within a quantum algorithm, then Eq. (62) can be solved by re-expressing the density matrix in the Bloch formalism. Set ρ(t) = I/2 + x(t)X + y(t)Y + z(t)Z, then Eq. (62) with H = 0 reduces to ∂tS(t) = AS(t) with S(t) = (x(t), y(t), z(t))T and A =   −(Γ + 2Γz) 0 0 0 −(Γ + 2Γz) 0 0 0 −2Γ   . (63) This differential equation is easy to solve, leading to, ρ(t) = [1− p(t)]ρ(0) + px(t)Xρ(0)X + py(t)Y ρ(0)Y + pz(t)Zρ(0)Z, (64) where, px(t) =py(t) = 1 4(1− e−2Γt), pz(t) = 1 4(1 + e−2Γt− 2e−(Γ+2Γz)t), p(t) = px(t) + py(t) + pz(t). (65)

**中文:** 若H=0，代表算法中的存储阶段，令 $\rho(t)=I/2+x(t)X+y(t)Y+z(t)Z$，则 $\partial_t\mathbf S=A\mathbf S$，$\mathbf S=(x,y,z)^T$，
$$A=\operatorname{diag}[-(\Gamma+2\Gamma_z),-(\Gamma+2\Gamma_z),-2\Gamma].\tag{63}$$
解为
$$\rho(t)=[1-p(t)]\rho(0)+p_x(t)X\rho(0)X+p_y(t)Y\rho(0)Y+p_z(t)Z\rho(0)Z,\tag{64}$$
其中
$$p_x=p_y=\tfrac14(1-e^{-2\Gamma t}),\quad p_z=\tfrac14[1+e^{-2\Gamma t}-2e^{-(\Gamma+2\Gamma_z)t}],\quad p=p_x+p_y+p_z.\tag{65}$$

**解读（阅读者补充）:** 原文的Bloch展开未在xX等项前乘1/2，因此x,y,z是通常Bloch坐标的一半，但衰减指数不变。


<a id="S099"></a>

**Source:** p.18 S099 · [原页](assets/pages/p18.jpg)

**Original:** If this single qubit is part of an encoded data block, then each term represents a single error on the qubit experiencing decoherence. Two blocks of ancilla qubits, initialized to the state corresponding to no detected error, are added to the system. The error correction protocol is then run. Once the ancilla qubits are measured, the state will collapse to no error with probability 1 − p(t), or a single X,Y or Z error, with probabilities px(t), py(t) and pz(t) respectively. Although the above example is somewhat artificial, the above should allow the reader to perform their own calculations for expected QEC error rates given a more physical complete error models.

**中文:** 若该比特属于编码数据块，各项就分别表示它发生的单比特错误。加入初始化为无错标签的两个辅助块并运行纠错，测量后以概率 $1-p(t)$ 得到无错分支，或以 $p_x,p_y,p_z$ 得到单个X、Y、Z分支。虽然这个模型人为简化，它提供了从具体物理噪声估计纠错错误率的方法。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S100"></a>

**Source:** p.18 S100 · [原页](assets/pages/p18.jpg)

**Original:** We can also see how temporal effects are incorporated into the error correction model. The temporal integration window t of the master equation will influence how probable an error is detected for a fixed rate Γ. The longer between correction cycles, the more probable the qubit experiences an error.

**中文:** 这也表明时间如何进入纠错模型：对固定退相干速率Γ，主方程积分的时间窗t决定检出错误的概率；相邻纠错轮次间隔越长，发生错误越可能。

**解读（阅读者补充）:** 更频繁纠错会增加带噪门和测量次数，因此实际最优轮次间隔还需权衡电路本身的错误。


<a id="S101"></a>

**Source:** p.18 S101 · [原页](assets/pages/p18.jpg)

**Original:** C. More general mappings Both the systematic gate errors and the errors induced by environmental decoherence illustrate the digitization effect of QEC. However, we can generalize digitization to other mappings of the density matrix. In this case

**中文:** C. 更一般的映射。系统性门误差与环境退相干都展示了纠错的离散化作用；我们还可以推广到更一般的密度矩阵映射。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S102"></a>

**Source:** p.19 S102 · [原页](assets/pages/p19.jpg)

**Original:** consider a more general Krauss map on a multi-qubit density matrix, ρ→ ∑ k A† kρAk, (66) where ∑A† kAk = I. For the sake of simplicity let us choose a simple mapping where A1 = (Z1 + iZ2)/ √ 2 and Ak = 0 for k̸= 1. This mapping essentially represents dephasing on two qubits. However, this type of mapping (when considered in the context of error correction) represents independent Z errors on either qubit one or two.

**中文:** 考虑多比特密度矩阵的Kraus映射，原文写为
$$\rho\mapsto\sum_k A_k^\dagger\rho A_k,\qquad\sum_k A_k^\dagger A_k=I.\tag{66}$$
取 $A_1=(Z_1+iZ_2)/\sqrt2$，其他为零。原文把它描述为两个比特上的退相位型作用，并指出在下面的纠错语境中，测量后体现为比特1或2上的Z错误。

**解读（阅读者补充）:** 式(66)采用A†ρA时，保迹条件一般应为ΣAA†=I；通常约定写ΣAρA†、ΣA†A=I。本例A为幺正且正规，两式均满足，所以不影响示例。该单Kraus信道本身是相干幺正过程，并非独立随机退相位。


<a id="S103"></a>

**Source:** p.19 S103 · [原页](assets/pages/p19.jpg)

**Original:** The above discussion assumes that we are working with a non-degenerate quantum code. If the code is degenerate, i.e. if the errors Z1 and Z2 have the same effect on the codestates then the correction protocol does not simplify this error mapping as described above.

**中文:** 上述论证假定非简并码。若码是简并的，例如Z₁和Z₂对码态作用相同，纠错程序就不会按刚才描述的方式把它们区分。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S104"></a>

**Source:** p.19 S104 · [原页](assets/pages/p19.jpg)

**Original:** To illustrate, first expand out the density matrix (neglecting normalization), ρ→ A† 1ρA1 = Z1ρZ1 + Z2ρZ2− iZ1ρZ2 + iZ2ρZ1. (67) Note that only the first two terms in this expansion, on their own, represent physical mixtures. However, the last two off-diagonal terms are removed by the process of syndrome extraction and are irrelevant in the context of QEC. To illustrate, we assume that ρ represents a protected qubit, where Z1 and Z2 are physical errors on qubits comprising the code block. As we are only considering phase errors in this example, we will ignore X correction (but the analysis automatically generalizes if the error mapping contains X terms). A fresh ancilla block, represented by the density matrix ρz 0 is coupled to the system and the unitary UQEC is run, U† QEC ρ′⊗ ρz 0UQEC = Z1ρZ1⊗| Z1⟩⟨ Z1| + Z2ρZ2⊗| Z2⟩⟨ Z2| − iZ1ρZ2⊗| Z1⟩⟨ Z2| + iZ2ρZ1|Z2⟩⟨ Z1| , (68) where|Z1⟩ and|Z2⟩ represent the two orthogonal syndrome states of the ancilla that are used to detect phase errors on qubits one and two respectively. The important part of the above expression is that when the syndrome qubits are measured, the state collapses to, ρ→⟨Z1| ρ|Z1⟩| Z1⟩⟨ Z1| Tr(ρ|Z1⟩⟨ Z1|) or ρ→⟨Z2| ρ|Z2⟩| Z2⟩⟨ Z2| Tr(ρ|Z2⟩⟨ Z2|) . (69) The two cross terms in the above expression are never observed. In this mapping the only two possible states that exist after the measurement of the ancilla system are, Z1ρZ1⊗| Z1⟩⟨ Z1| with Probability = 1 2 , Z2ρZ2⊗| Z2⟩⟨ Z2| with Probability = 1 2 . (70) Therefore, not only are the cross terms eliminated via error correction but the final density matrix again collapses to a single error perturbation of “clean” codeword states with no correlated errors.

**中文:** 忽略归一化，展开为
$$\rho\mapsto Z_1\rho Z_1+Z_2\rho Z_2-iZ_1\rho Z_2+iZ_2\rho Z_1.\tag{67}$$
前两项单独看是物理混合的组成部分；后两项交叉项将被综合征提取消去。设ρ位于编码空间，Z₁、Z₂作用于块内不同物理比特。本例只涉及相位错误，因此省略X纠错，但可直接推广。加入相位纠错辅助态 $\rho_0^z$ 并进行综合征提取，有
$$\begin{aligned}\rho'_{DA}\propto{}&Z_1\rho Z_1\otimes|Z_1\rangle\langle Z_1|+Z_2\rho Z_2\otimes|Z_2\rangle\langle Z_2|\\&-iZ_1\rho Z_2\otimes|Z_1\rangle\langle Z_2|+iZ_2\rho Z_1\otimes|Z_2\rangle\langle Z_1|.\end{aligned}\tag{68}$$
其中 $|Z_1\rangle,|Z_2\rangle$ 是两个正交综合征标签。测量用相应投影并按该结果概率归一化（式69），因此交叉项不出现在条件输出中，最终得到
$$Z_1\rho Z_1\otimes|Z_1\rangle\langle Z_1|\quad\text{或}\quad Z_2\rho Z_2\otimes|Z_2\rangle\langle Z_2|,\tag{70}$$
各以1/2概率出现。本例测量消除了交叉项，把状态投影为一个干净码态上的单错扰动。

**解读（阅读者补充）:** 式(67)按印刷顺序的交叉项符号实际上对应AρA†，与前一句A†ρA约定有出入；式(68)末项原稿漏张量积符号。译文式(68)把张量结构写清，式(69)改用文字解释以避免原稿重复使用ρ造成歧义。


<a id="S105"></a>

**Source:** p.19 S105 · [原页](assets/pages/p19.jpg)

**Original:** Consequently, it is common in standard QEC analysis to assume that discrete X and/or Z errors are applied stochastically to each qubit after each elementary gate operation, measurement, initialization and memory step with some probability p. The QEC protocol itself digitizes the continuous noise, either coherent or incoherent errors, into a discrete set of bit and/or phase flips. The set of discrete errors is determined by the set of errors that are distinguishable by the quantum code used. The magnitude of the continuous error is translated to the probability of detecting a discrete error. In this way error correction can be analyzed by assuming perfect gate operations and discrete, probabilistic errors. The probability of these errors occurring can then be independently calculated via analysis of the physical mechanisms which produce errors. While a local, stochastic error model is generally the most common, depending on the physical system under consideration and the type of quantum codes being used a more complicated analysis may be needed (Pre98).

**中文:** 因此，标准纠错分析常在每次基本门、测量、初始化和等待后，以某概率p施加离散X和/或Z错误。纠错程序把连续相干或非相干噪声投影到可区分的比特/相位错误分支；可区分集合由所用码决定，连续误差强弱则体现为检出某离散分支的概率。这样可用完美门加离散随机错误分析，再从物理机制独立计算错误概率。不过，虽然局域随机噪声模型最常用，具体平台和码可能要求更复杂的分析（Pre98）。

**解读（阅读者补充）:** 不能从这个示例推出“任何物理相关性都被纠错消除”。不同综合征之间的交叉项被消去，同一综合征内的逻辑相干与时空相关仍可能存在。


## X. 容错纠错与阈值定理


<a id="S106"></a>

**Source:** p.19 S106 · [原页](assets/pages/p19.jpg)

**Original:** X. FAULT-TOLERANT QUANTUM ERROR CORRECTION AND THE THRESHOLD THEOREM Section VII detailed the protocols required to correct for quantum errors, however in the discussion so far, we have implicitly assumed the following, 1. Errors only occur during “memory” regions, i.e. when quantum operations or error correction are not being performed and ancilla qubits are error free. 2. The quantum gates themselves do not induce any systematic errors within the logical data block. Clearly these are two very unrealistic assumptions. Fault-tolerant QEC is how we address these two issues. As the name suggests, fault-tolerance is a design methodology that allows us to tolerate faults, allowing QEC to remain effective. Combining error correction techniques with fault-tolerance allows us to design correction procedures and logical gate operations such that they can still function when the above assumptions are relaxed.

**中文:** X. 容错量子纠错与阈值定理。前述纠错讨论隐含两个不现实假定：①错误只发生在未执行门或纠错的存储阶段，辅助量子比特无错；②量子门本身不会在逻辑数据中引入系统性错误。容错纠错正是处理这些问题的设计方法。将编码与容错设计结合，就能在放宽这些假设后，仍让纠错步骤和逻辑门有效运行。

**解读（阅读者补充）:** 原文回指“第VII节”讨论协议，但主要构造在第VIII节。核心区别是：纠错码规定可恢复的错误集合，容错电路限制单个故障产生的错误传播。


<a id="S107"></a>

**Source:** p.20 S107 · [原页](assets/pages/p20.jpg)

**Original:** A. Error propagation Before discussing the nature of fault-tolerant computation, we first examine how errors can propagate in quantum circuits. There are essentially two dominant channels that can cause errors to be copied, the first is quantum gates. For obvious reasons, gates operating on single qubits do not copy errors, however quantum gates which couple qubits can cause errors to propagate.

**中文:** A. 错误传播。在讨论容错计算之前，先考察错误如何在电路中传播。主要有两类过程。第一类是量子门：单比特门不会把错误复制到其他比特，但耦合多个量子比特的门可以传播错误。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S108"></a>

**Source:** p.20 S108 · [原页](assets/pages/p20.jpg)

**Original:** For example, take the two qubit state Ej|ψ⟩, where Ej ={X1I2, Y1I2, Z1I2, I1X2, I1Y2, I1Z2} are each single qubit errors (either on qubit one or two respectively). We now perform a CNOT operation, U =CNOT, where the control is qubit one. This gives, U Ej|ψ⟩ = (U EjU†)U|ψ⟩ , (71) using the identity ( U†U) = I. The effect of the gate is to transform the error Ej to E′ j = (U EjU†). For the six single qubit errors, this gives, U(X1I2)U† = X1X2, U(Y1I2)U† = Y1X2, U(Z1I2)U† = Z1I2, U(I1X2)U† = I1X2, U(I1Y2)U† = Z1Y2, U(I1Z2)U† = Z1Z2. (72) Therefore, the CNOT gate copies X errors from the control qubit to the target and copies Z errors from the target to the control. Error propagation rules for any multi-qubit unitary can also be calculated for an arbitrary gate, U, and error, E.8

**中文:** 例如两比特态 $E_j|\psi\rangle$ 中，Eⱼ可为XI、YI、ZI、IX、IY、IZ之一。施加以比特1为控制端的CNOT门U，有
$$UE_j|\psi\rangle=(UE_jU^\dagger)U|\psi\rangle.\tag{71}$$
于是门后等效错误为 $E'_j=UE_jU^\dagger$。具体为
$$XI\to XX,\quad YI\to YX,\quad ZI\to ZI,\quad IX\to IX,\quad IY\to ZY,\quad IZ\to ZZ.\tag{72}$$
即X从控制端向靶端传播，Z从靶端向控制端传播。任意多比特幺正门都可同样求传播规则。脚注8：若U不属于把泡利群映回泡利群的Clifford群，单个泡利错误一般会变成泡利串的线性组合。

**解读（阅读者补充）:** 这是后面猫态辅助块与横向门设计的基本规则；传播方向与门的控制箭头不总相同。


<a id="S109"></a>

**Source:** p.20 S109 · [原页](assets/pages/p20.jpg)

**Original:** The above example assumes a perfect 2-qubit gate operation, however the gates themselves can also introduce multiple errors when they fail. In the case of coherent errors, an arbitrary 2-qubit unitary, U, can be written in the form, UEUp, where Up is the perfectly applied gate and UE is some coherent error operator. This error operator can be expressed as a linear combination of the 2-qubit Pauli group, UE = 4∑ (i,j)=1 di,j σi⊗ σj, [σ1, σ2, σ3, σ4] = [I, X, Y, Z] (73) Therefore inaccurate application of the gate Up (including complete failure) can introduce a single X, Y or Z error to each of the two qubits or it can introduce an error to both qubits (the details of what kind of errors can 8 If U is not a member of the Clifford group (operators which map Pauli operators to Pauli operators) then E will map to a linear combination of Pauli errors. be introduced by faulty gates is dependent on the mechanisms causing the failure). Therefore, not only can gates coupling qubits copy pre-existing errors but a single failure event can introduce errors on both qubits involved in the interaction. Correlated errors also occur in the density matrix representation when incoherent noise causes gate inaccuracies. This generalizes for higher order operations, e.g. errors on three qubit gates can introduce errors on all three qubits, etc.

**中文:** 上述假定两比特门完美；但门自身故障也可能同时引入多比特错误。将实际门写为 $U_EU_p$，其中Uₚ理想，Uᴇ为相干误差，则
$$U_E=\sum_{i,j=1}^{4}d_{ij}\sigma_i\otimes\sigma_j,\qquad(\sigma_1,\sigma_2,\sigma_3,\sigma_4)=(I,X,Y,Z).\tag{73}$$
不准确施门乃至完全失效，都可能对其中一个或两个比特引入X、Y、Z错误，具体取决于物理机制。因此耦合门既传播已有错误，也可能由一次故障产生关联错误；非相干噪声的密度矩阵描述也有类似现象。三比特门则可能一次故障损坏全部三个比特，依此类推。

**解读（阅读者补充）:** “一个门故障”与“一个物理比特错误”不是同义词，阈值分析必须定义故障位置及其允许作用范围。


<a id="S110"></a>

**Source:** p.20 S110 · [原页](assets/pages/p20.jpg)

**Original:** A second process which can cause errors to cascade is the classical correction of quantum data from a measurement result9. Take the circuit shown in Fig. 10. The measurement result on the top qubit is used to determine if the gate, X, is applied to the second qubit. In this case the gate is applied if the upper qubit is measured in the state|1⟩. If we now assume that this measurement is faulty, then with some probability the “classical” information extracted from the measurement device is wrong. Therefore the correction that is applied to the second qubit should not have been applied. Not only has a bit flip error now occurred on qubit one (due to the inaccurate measurement result), but we also have accidentally introduced a bit flip error on the second qubit due to this inaccurate information.

**中文:** 第二类传播来自测量结果控制的经典反馈。图10中，上方比特测得1时对下方比特施X。若测量读出错误，反馈所用的经典信息就错了，因而可能错误地施加或遗漏X。这样，错误结果不仅影响被测比特的记录，也可能导致第二个比特发生比特翻转。

**解读（阅读者补充）:** 读出错误并不必然意味着被测物理比特真的经历X；这里将其等效为错误经典信息，并追踪其反馈后果。


<a id="F010"></a>

### 图 010 · 读出错误经反馈传播

**Placed near:** p.20 S110

**Source:** p.20 F010 / C010

![图 010 · 读出错误经反馈传播](assets/F010.png)

<a id="C010"></a>

**Original caption:** FIG. 10 Error propagation due to measurement error. If the measurement result for qubit one is faulty, we inadvertently introduce an error to the second qubit.

**中文图注:** 图10：测量错误导致的错误传播。第一个比特的读出有错，会因错误的条件操作而给第二个比特引入错误。

**Reading note:** 反馈链也是错误路径，不能只分析量子门。


<a id="S111"></a>

**Source:** p.20 S111 · [原页](assets/pages/p20.jpg)

**Original:** Hence gates which couple qubits and measurement errors (which subsequently control further quantum gates) can copy errors from qubit to qubit.

**中文:** 因此，耦合多个比特的门，以及随后控制其他量子门的测量错误，都可把错误从一个比特传播到另一个比特。脚注9：测量后反馈可等效为先进行受控量子操作再测量，所以传播机制与直接耦合一致。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S112"></a>

**Source:** p.20 S112 · [原页](assets/pages/p20.jpg)

**Original:** B. Concatenation Concatonation is where an group of encoded qubits are further encoded (not necessarily with the same error correction code). This forms a second level encoded qubit which Fig. 11 illustrates for the [[7 , 1, 3]] code. Starting with a group of unencoded qubits, we first encode into level-1 logical qubits, each containing a block of seven. Each of these logical qubits are now protected with a distance three quantum code. If we now take seven of these level-1 logical qubits are perform the same encoding operation (using valid encoded gate operations, discussed 9 It should be noted that this process is equivalent to directly coupling qubits with quantum gates and then measuring one of the qubits, hence errors will be copied in the same manner as direct coupling.

**中文:** B. 级联。把一组已编码量子比特再编码，便得到第二级逻辑比特；不同层也可使用不同码。图11以Steane码为例：先把物理比特分组，七个一块形成第一级逻辑比特，每块由距离3码保护。再把七个这样的逻辑比特作为下一层输入，使用合法的编码门……

**解读（阅读者补充）:** 级联按层次扩大有效码距，但也需要在每层递归实现纠错和逻辑门。


<a id="F011"></a>

### 图 011 · Steane码两级级联

**Placed near:** p.20 S112

**Source:** p.21 F011 / C011

![图 011 · Steane码两级级联](assets/F011.png)

<a id="C011"></a>

**Original caption:** FIG. 11 Illustration explaining the concept of concatenation with the [[7, 1, 3]] code. 49 physical qubits are first encoded into seven level-1 logical qubits (seven blocks of seven qubits). These seven logical qubits are then encoded into a level-2 logical qubit. This level-2 qubit can correct unto a maximum of (3²−1)/2 = 4 errors on the 49 physical qubits forming the encoded block.

**中文图注:** 图11：49个物理比特先编码成七个第一级逻辑比特，再把这七个逻辑比特编码成一个第二级逻辑比特。有效码距3²=9，因此码本身可纠正任意至多(3²−1)/2=4个物理错误。

**Reading note:** 49只计数据，不含容错检查所需辅助资源和路由空间。实际译码能否达到所有距离允许情形也需说明。


<a id="S113"></a>

**Source:** p.21 S113 · [原页](assets/pages/p21.jpg)

**Original:** in the following sections) we form a level-2 logical qubit. This is now a block containing 49 physical qubits and has a code distance of 3 2 = 9. A level-2 logical qubit can therefore be faithfully recovered if four or less errors occur on any of the 49 physical qubits. This process can be repeated indefinitely, for g levels of concatenation, the encoded state will consist of 7g physical qubits and have a code distance of 3g, allowing for the correction of 3g−1 2 individual errors. Hence for a concatenation scheme, both the number of physical qubits required and the number of errors it can correct scale exponentially (with the number of qubits growing faster than the number of correctable errors)

**中文:** ……完成相同编码，就得到第二级逻辑比特：它含49个物理比特，码距为 $3^2=9$，因此从码空间与理想恢复能力看，可纠正任意不超过4个物理比特错误。重复至g层时，需要 $7^g$ 个物理比特，码距 $3^g$，可保证纠正 $(3^g-1)/2$ 个错误。物理比特数和可纠正错误数都随层数指数增长，但前者增长更快。

**解读（阅读者补充）:** 这是级联码的距离性质。逐层贪心硬判决译码未必能利用所有距离允许的错误组合；阈值推导通常按具体容错组件递归分析。


<a id="S114"></a>

**Source:** p.21 S114 · [原页](assets/pages/p21.jpg)

**Original:** C. Fault-tolerance The concept of fault-tolerance in computation is not a new idea, it was first developed in relation to classical computing (Neu55; G ´83; Avi87). However, in recent years the precise manufacturing of digital circuitry has made large-scale error correction and fault-tolerant circuits largely unnecessary.

**中文:** C. 容错。计算容错并非新概念，早在经典计算中就有研究（Neu55; G´83; Avi87）。原文认为，现代数字电路制造精确，使大规模经典门级纠错与容错电路在许多场景不再必要。

**解读（阅读者补充）:** 这一历史叙述不应解释为现代经典系统没有ECC内存、存储纠错或系统容错。


<a id="S115"></a>

**Source:** p.21 S115 · [原页](assets/pages/p21.jpg)

**Original:** The basic principle of fault-tolerance is that the circuits used for gate operations and error correction procedures should not cause errors to cascade. As shown in the previous section, gates which couple multiple qubits and measurements which are used to control a quantum operation can cause errors to be copied. How do we design operations to avoid cascading errors in quantum algorithms?

**中文:** 容错的基本原则是：门操作和纠错电路不应使错误级联扩散。既然多比特门和测量反馈会复制错误，如何设计量子算法操作避免这种扩散？

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S116"></a>

**Source:** p.21 S116 · [原页](assets/pages/p21.jpg)

**Original:** This can be seen more clearly when we look at a simple CNOT operation between two qubits [Fig. 12]. In this circuit we are performing a sequence of three CNOT gates which act to take the state |111⟩| 000⟩→| 111⟩| 111⟩. In Fig. 12a we consider a single X error which occurs on the top most qubit prior to the first CNOT. This single error will cascade through each of the three gates such that the X error has now propagated to four qubits. Fig. 12b shows a slightly modified design that implements the same operation, but the singleX error now only propagates to two of the six qubits. If we consider each block of three as a single logical qubit, then the staggered circuit will only induce a total of one error in each logical block, given a single X error occurred somewhere during the circuit. Therefore, one of the standard definitions of fault-tolerance is, fault-tolerant circuit element: A single error will cause at most one error in the output for each logical qubit block.

**中文:** 图12以完成 $|111\rangle|000\rangle\to|111\rangle|111\rangle$ 的三个CNOT为例。图12a中，最上方比特在第一门之前出现X，会通过后续门扩展为四个错误。图12b改变耦合方式，完成相同示例变换，但错误只扩到两个比特。如果每组三个比特看作一个编码块，一次X故障最多使每块各有一个错误。因此常用的单错容错定义是：单个故障导致每个输出逻辑块至多一个错误。

**解读（阅读者补充）:** 这两个电路对任意六比特输入并非相同幺正门；它们对所列重复码输入实现相同逻辑变换。容错关注单个逻辑块内是否超过纠错能力。


<a id="F012"></a>

### 图 012 · 同一逻辑变换的不同传播风险

**Placed near:** p.21 S116

**Source:** p.22 F012 / C012

![图 012 · 同一逻辑变换的不同传播风险](assets/F012.png)

<a id="C012"></a>

**Original caption:** FIG. 12 Two circuits to implement the transformation |111⟩| 000⟩→| 111⟩| 111⟩. Subfigure a) shows a version where a single X error can cascade into four errors while Subfigure b) shows an equivalent circuit where the error only propagates to a second qubit.

**中文图注:** 图12：两个电路都对所列输入实现|111⟩|000⟩→|111⟩|111⟩。a中一个X扩散成四错；b中只向第二个比特传播。

**Reading note:** 横向连接保证每个块最多受一个错误；不是要求整个装置永远只有一个物理错误。


<a id="S117"></a>

**Source:** p.21 S117 · [原页](assets/pages/p21.jpg)

**Original:** It should be stressed that the idea of fault-tolerance is a discrete definition, either a certain quantum operation is fault-tolerant or it is not. What is defined to be fault-tolerant can change depending on the error correction code used. For example, for a single error correcting code, the above definition is the only one available, since any more than one error in a logical qubit will result in the error correction procedure failing. However, if the quantum code employed is able to correct multiple errors, then the definition of fault-tolerance can be relaxed, i.e. if the code can correct three errors then circuits may

**中文:** 容错是相对于指定码和故障模型的明确性质：一个操作满足给定条件，或不满足。用单错码时必须限制每块最多一个错误；若码能纠正更多错误，定义可相应放宽，例如可纠正三个错误时，单个故障可以产生至多三个仍可纠正的错误……

**解读（阅读者补充）:** 严格的t容错条件通常还要对输入已有错误和电路内部故障联合计数；不能只检验单个故障的传播。


<a id="S118"></a>

**Source:** p.22 S118 · [原页](assets/pages/p22.jpg)

**Original:** be designed such that a single failure results in at most three errors in the output (which is then correctable). In general, for an code correcting t =⌊(d− 1)/2⌋ errors, fault-tolerance requires that ≤ t errors during an operation does not result in > t errors in the output for each logical qubit.

**中文:** ……因此可以据此设计电路。更一般地，对能纠正 $t=\lfloor(d-1)/2\rfloor$ 个错误的码，操作中的至多t个故障不应在任何一个输出逻辑块内造成超过t个错误。

**解读（阅读者补充）:** 这是教学概括；严格阈值证明通常用带前后纠错的逻辑组件及更完整条件表述。


<a id="S119"></a>

**Source:** p.22 S119 · [原页](assets/pages/p22.jpg)

**Original:** D. Threshold theorem The threshold theorem is truly a remarkable result in quantum information and is a consequence of faulttolerant circuit design and the ability to perform dynamical error correction. Rather than present a detailed derivation of the theorem for a variety of noise models, we will instead take a very simple case where we utilize a quantum code that can only correct for a single error, using a model that assumes uncorrelated errors on individual qubits. For more rigorous derivations of the theorem see (ABO97; Got97; Ali07).

**中文:** D. 阈值定理。该定理来自容错电路设计和主动纠错的结合。本文不对各种噪声模型作严格推导，而只讨论能纠正单错的码和各物理比特独立错误的简单情形。严格论证见ABO97、Got97、Ali07。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S120"></a>

**Source:** p.22 S120 · [原页](assets/pages/p22.jpg)

**Original:** Consider a quantum computer where each physical qubit experiences either an X and/or Z error independently with probability p, per gate operation. Furthermore, it is assumed that logical gate operations and error correction circuits are designed according to the rules of fault-tolerance and that a cycle of error correction is performed after each elementary logical gate operation using a code that corrects for a single error ([[ n, k, 3]] code). If an error occurs during a logical gate operation, then fault-tolerance ensures this error will only propagate to at most one error in each block, after which a cycle of error correction will remove the error. Hence if the failure probability of un-encoded qubits per time step is p, then a single level of error correction will ensure that the logical step fails only when two (or more) errors occur. Hence the failure rate of each logical operation, to leading order, is now p1 L = cp2, where p1 L is the failure rate (per logical gate operation) of a level-1 logical qubit and c is the upper bound for the number of possible 2-error combinations which can occur at a physical level within the sequence of operations consisting of a correction cycle, the logical gate operation and a second correction cycle (Ali07). We now concatenate, encoding the computer further, such that a level-2 logical qubit is formed. We assume this is done using the same [[ n, k, 3]] quantum code level-1 encoded qubit. It is assumed that all error correcting procedures and gate operations at level-2 are self-similar to the level-1 operations (i.e. the circuit structures for the level-2 encoding are identical to the level-1 encoding). Therefore, if the level-1 failure rate per logical time step is p1 L, then by the same argument, the failure rate of a level-2 operation is given by, p2 L = c(p1 L)2 = c3p4. This iterative procedure is then repeated up to level- g, such that the logical failure rate, per time step, of a level-g encoded qubit is given by, pg L = (cp)2g c . (74) Eq. (74) implies that for a finite physical error rate, p, per qubit, per time step, the failure rate of a level- g encoded qubit can be made arbitrarily small if cp < 1. This inequality defines the threshold. The physical error rate experienced by each qubit per time step must be pth < 1/c to ensure that multiple levels of concatenated error correction reduces the failure rate of logical components.

**中文:** 设每次门操作中，物理比特独立地以概率p出现X和/或Z错误。所有逻辑门与纠错电路均满足容错要求；每次基本逻辑门后，用 $[[n,k,3]]$ 码执行纠错。单个故障最多使每块有一个错误，可由纠错去除；只有两个及以上故障才可能使逻辑步骤失败。因此第一级逻辑错误率的主阶为 $p_L^{(1)}=cp^2$，c上界计数前一次纠错、逻辑门及后一次纠错组成的序列中，可能导致失败的两故障组合数（Ali07）。再用同一编码级联，并假定各层电路自相似，则 $p_L^{(2)}=c(p_L^{(1)})^2=c^3p^4$。递推至g层，
$$p_L^{(g)}=\frac{(cp)^{2^g}}c.\tag{74}$$
只要cp<1，就可随层数增加把逻辑错误率压得任意小。这个条件定义阈值；在该简化模型中临界值为1/c，物理错误率需低于它。

**解读（阅读者补充）:** 关键是指数2ᵍ，不是2g。c来自电路中致命故障对的计数，不是简单的码内量子比特对数。将主阶等式提升为严格界还需处理高阶项。


<a id="S121"></a>

**Source:** p.23 S121 · [原页](assets/pages/p23.jpg)

**Original:** Hence, provided sufficient resources are available, an arbitrarily large quantum circuit can be successfully implemented to arbitrary accuracy, once the physical error rate is below threshold. The calculation of thresholds is therefore an extremely important aspect to quantum architecture design. Initial estimates at the threshold, which gave pth≈ 10−4− 10−6 (Kit97; ABO97; Got97), did not sufficiently model the physical architectures. Recent results (SFH08; SDT07; SBF +06; MCT +04; BKSO05) have been estimated for more realistic quantum processor architectures, showing significant differences in threshold when architectural considerations are taken into account. Many of these estimates are summarised in Table. VIII with a brief description of the constraints considered by the model. We order the entries by the level of detail presented in each of the papers with regards to physical implementation of fault-tolerant error correction protocols on realistic quantum architectures.

**中文:** 因此，在资源足够且物理错误率低于阈值时，原则上可用任意所需精度运行任意大的量子电路。阈值估计对体系结构设计非常重要。早期 $10^{-4}$–$10^{-6}$ 的估计（Kit97; ABO97; Got97）未充分建模物理布局；后来的研究（SFH08; SDT07; SBF+06; MCT+04; BKSO05）引入更现实处理器，发现体系结构条件可明显改变阈值。表VIII按与物理实现有关的建模细致程度排列了部分结果，并标明限制条件。

**解读（阅读者补充）:** 阈值是渐近可扩展性的条件，不保证固定小规模设备已优于物理比特，也不直接给出实用算法资源。


<a id="T008"></a>

### 表 008 · 历史阈值估计与物理假设

**Placed near:** p.23 S121

**Source:** p.24 T008 / CT008

![表 008 · 历史阈值估计与物理假设](assets/T008.png)

<a id="CT008"></a>

**Original caption:** TABLE VIII Various threshold estimates, associated geometric constraints and architectural considerations when performing the calculation. We have ordered the table with respect to the level of architectural detail that has been developed compatible with the threshold result. Note that this is not an exhaustive list.

**中文图注:** 表VIII：部分阈值估计及其几何与体系结构条件，按实现建模细致程度排序，并非完整清单。脚注：a任意相互作用；b最近邻；c周期边界；d假定量子门完美的码容量阈值；e仅初步估计。

**Reading note:** 表中18%不是带噪声综合征电路的门错误阈值。表格保留历史数值，不用2026年结果覆盖。


<a id="S122"></a>

**Source:** p.23 S122 · [原页](assets/pages/p23.jpg)

**Original:** From the above table you can see the differences in threshold that occur once more specific architectural considerations are taken into account. This variation is heavily dependant on what error models are assumed in the analysis, if qubit transport can be done directly (such in ion traps where the qubits are physically moved throughout the computational array) or via the application of SWAP gates (required in condensed matter systems such as P:Si, Quantum Dots or NV defects in Diamond) and what is the structure of the QEC code that is ultimately used. In terms of concatenated QEC codes, the majority of analysis was done using the [[7 , 1, 3]] steane code and only the results of Knill (Kni05) show a threshold of the order of 1%. However, the results of Knill have not yet been adapted to a physical architecture and it remains unclear if the constraints of a 1D, 2D or 3D nearest neighbour architecture will reduce the threshold to that of other concatenated codes and/or substantially increase qubit resources to achieve a high threshold.

**中文:** 表中可见，引入具体体系结构约束后，阈值变化显著。这高度依赖噪声模型、量子比特是否可直接移动（例如离子阱），还是需要SWAP门传递状态（例如硅中磷、量子点、金刚石NV等凝聚态平台），以及所用码的结构。级联码分析多采用Steane码，原文列举中只有Knill方案（Kni05）达到约1%的阈值。但当时尚未完整适配物理体系结构，1D、2D或3D最近邻限制是否降低阈值或显著增加资源，仍未确定。

**解读（阅读者补充）:** 这是原文年代的判断。比较表VIII前必须区分噪声参数p的定义，不能把所有数值当作同一种双比特门错误率。


<a id="S123"></a>

**Source:** p.23 S123 · [原页](assets/pages/p23.jpg)

**Original:** Currently, the most detailed architectural designs are based on topological cluster codes (RHG07) and surface codes (Kit97; DKLP02; FSG09). The general framework for this type of error correction is discussed later in Section XIV.B. These codes are promising for large scale computers as they exhibit significantly higher thresholds to concatenation and they have an intrinsic structure that is compatible with 2D or 3D nearest Neighbour architectures.

**中文:** 原文所述当时较详细的体系结构设计基于拓扑簇态码（RHG07）和表面码（Kit97; DKLP02; FSG09），其基本框架将在第XIV.B节介绍。这些码具有较高阈值，并天然适配2D或3D最近邻布局，因而很有希望用于大规模计算。

**解读（阅读者补充）:** “当前”限于论文时期；本阅读版的后续工作单独列在分析部分，避免改写历史原文。


## XI. 编码数据上的容错逻辑门


<a id="S124"></a>

**Source:** p.23 S124 · [原页](assets/pages/p23.jpg)

**Original:** XI. FAULT-TOLERANT OPERATIONS ON ENCODED DATA Sections VII, VIII and X showed how fault-tolerant QEC allows for any quantum algorithm to be run to arbitrary accuracy. However, the results of the threshold theorem assume that logical operations can be performed directly on the encoded data without the need for continual decoding and re-encoding. Using stabilizer codes, a large class of operations can be performed on logical data in an inherently fault-tolerant way. If a given logical state, |ψ⟩L, is stabilized by K, and the logical operation U is applied, the new state, U|ψ⟩L is stabilized by U KU†, i.e, U KU†U|ψ⟩L = U K|ψ⟩L = U|ψ⟩L . (75) In order for the codeword states to remain valid, the stabilizer set for the code, {Gi} ∈ G, must remain fixed through every operation. Hence for U to be a valid operation on the data, U GiU† = Gj, Gj∈G∀ i. As a shorthand notation, we express this relationship asUGU† =G.

**中文:** XI. 对编码数据执行容错操作。阈值定理需要在编码状态上直接完成逻辑门，而不反复解码和重新编码。对稳定子码，许多操作可以按天然容错的方式完成。若K稳定 $|\psi\rangle_L$，施加U后，$U|\psi\rangle_L$ 被 $UKU^\dagger$ 稳定，因为
$$UKU^\dagger U|\psi\rangle_L=UK|\psi\rangle_L=U|\psi\rangle_L.\tag{75}$$
要使码空间保持不变，要求U把稳定子群映回自身：对每个 $G_i\in\mathcal G$，有 $UG_iU^\dagger=G_j\in\mathcal G$，简写为 $U\mathcal G U^\dagger=\mathcal G$。

**解读（阅读者补充）:** 生成元可变成其他生成元的乘积；无需逐个生成元原样不变。但仅保持码空间，还不足以识别具体实现了哪个逻辑门。


<a id="S125"></a>

**Source:** p.23 S125 · [原页](assets/pages/p23.jpg)

**Original:** A. Single qubit operations For an elementary operation A, the equivalent logical operator ¯A will now be formed via a sequence of elementary operations on the physical qubits comprising the code block. The logical ¯X and ¯Z operations on a single encoded qubit are the first examples of valid codeword operations. Taking the [[7 , 1, 3]] code as an example, ¯X and ¯Z are given by, ¯X = XXXXXXX ≡ X⊗7, ¯Z = ZZZZZZZ ≡ Z⊗7. (76) Since the single qubit Pauli operators satisfyXZX =−Z and ZXZ =−X then, ¯XKi ¯X = Ki and ¯ZKi ¯Z = Ki for each of the [[7, 1, 3]] stabilizers given in Eq. (50). The fact that each stabilizer has a weight of four guarantees that U KU† picks up an even number of−1 factors. Since the stabilizers remain fixed, the operations are valid. However, what transformations do Eq. (76) actually perform on encoded data?

**中文:** A. 单比特操作。逻辑门 $\bar A$ 由码块内物理门序列构成。Steane码的逻辑X与Z可取
$$\bar X=X^{\otimes7},\qquad\bar Z=Z^{\otimes7}.\tag{76}$$
由于 $XZX=-Z$、$ZXZ=-X$，而每个检查权重为4，横向施门所得负号出现偶数次，因此所有稳定子保持不变。这证明操作合法，但还需判断它们具体如何作用于逻辑信息。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S126"></a>

**Source:** p.23 S126 · [原页](assets/pages/p23.jpg)

**Original:** For a single qubit, a bit-flip operation X takes|0⟩↔ |1⟩. Recall that for a single qubit Z|0⟩ = |0⟩ and Z|1⟩ = −| 1⟩, hence for ¯X to actually induce a logical bit-flip it must take, |0⟩L↔| 1⟩L. For the [[7 , 1, 3]] code, the final operator which fixes the logical state is K7 = Z⊗7, where K7|0⟩L =|0⟩L and K7|1⟩L =−| 1⟩L. As ¯XK 7 ¯X =−K7, any state stabilized by K7 becomes stabilized by−K7 (and vice-versa) after the operation of ¯X. Therefore, ¯X represents a logical bit flip. The same argument can be used for ¯Z by considering the stabilizer properties of the states|±⟩ = (|0⟩±| 1⟩)/ √ 2. Hence, the logical bit- and phase-flip gates can be applied directly to logical data by simply using seven single qubit X or Z gates, [Fig. 13]. Two other useful gates which can be applied in this manner is the Hadamard rotation and phase gate, H = 1√ 2 ( 1 1 1 −1 ) , P = ( 1 0 0 i ) . (77)

**中文:** 物理X交换0与1，逻辑X也应交换两个逻辑基态。Steane码中，逻辑Z即 $K_7=Z^{\otimes7}$ 区分二者；$\bar XK_7\bar X=-K_7$，因此 $\bar X$ 确实互换它们。对逻辑正负态作相同论证，可识别 $\bar Z$。所以七个逐位X或Z就实现相应逻辑门（图13）。同样可用的还有Hadamard和相位门
$$H=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad P=\begin{pmatrix}1&0\\0&i\end{pmatrix}.\tag{77}$$

**解读（阅读者补充）:** 原文P就是常写的S门；T是另一种π/4相位门，不要混同。


<a id="F013"></a>

### 图 013 · Steane码横向单比特门

**Placed near:** p.23 S126

**Source:** p.25 F013 / C013

![图 013 · Steane码横向单比特门](assets/F013.png)

<a id="C013"></a>

**Original caption:** FIG. 13 Bit-wise application of single qubit gates in the [[7 , 1, 3]] code. Logical X, Z H and P gates can trivially be applied by using seven single qubit gates, fault-tolerantly. Note that the application of seven P gates results in the logical ¯P† being applied and vice-versa.

**中文图注:** 图13：[[7,1,3]]码逐位施加物理门，容错实现逻辑X、Z、H、P。注意七个物理P实现逻辑P†，反之亦然。

**Reading note:** P和P†方向差异是实际逻辑相位，不能忽略。


<a id="S127"></a>

**Source:** p.24 S127 · [原页](assets/pages/p24.jpg)

**Original:** These gates are useful since when combined with the two-qubit CNOT gate, they can generate a subgroup of all multi-qubit gates known as the Clifford group (gates which map Pauli group operators back to the Pauli group). Again, using the stabilizers of the [[7 , 1, 3]] code and the fact that for single qubits, HXH = Z, HZH = X, P XP† = iXZ, P ZP † = Z, (78) a seven qubit bit-wise Hadamard gate will switch X with Z and therefore will simply flip {K1, K2, K3} with {K4, K5, K6}, and is a valid operation. The bit-wise application of the P gate will leave any Z stabilizer invariant, but takes X → iXZ . This is still valid, since provided there are a multiple of four non-identity operators for each generator of the stabilizer group, the factors of i will cancel. Hence seven bit-wise P gates is valid for the [[7, 1, 3]] code.

**中文:** 这些门与CNOT一起生成多比特Clifford群，其共轭把泡利算符映回泡利群。利用
$$HXH=Z,\quad HZH=X,\quad PXP^\dagger=iXZ,\quad PZP^\dagger=Z,\tag{78}$$
可见七个逐位H把X型和Z型稳定子互换，因此合法。逐位P保持Z型检查，对X型检查生成X与Z的乘积；每个生成元有4的倍数个非单位项，i相位相消，所以对Steane码也合法。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S128"></a>

**Source:** p.24 S128 · [原页](assets/pages/p24.jpg)

**Original:** What do these logical operators do to the logical state? For a single qubit, the Hadamard gate flips any Z stabilized state to a X stabilized state, i.e |0, 1⟩↔| +,−⟩. Looking at the transformation of K7, using ¯H = H⊗7 we have, ¯HK 7 ¯H = X⊗7. Therefore, the bit-wise Hadamard gate, ¯H, is the logical Hadamard operation. The single qubit P gate leaves a Z stabilized state invariant, while an X eigenstate becomes stabilized by iXZ . Hence, denoting ¯P† = P⊗7, ¯P (X⊗7) ¯P† =−i(XZ )⊗7 and the bitwise gate, ¯P†, is the logical P† gate. Similarly, bit-wise gate, ¯P = P†⊗7, enacts a logical P gate [Fig. 13]. Each of these fault-tolerant operations on a logically encoded block are commonly referred to as transversal operations. A transversal operation can be defined as a logical operator which is formed by applying the individual physical operators to each qubit in the code block (or between two equivalent physical qubits in the case of entangling operations such as the CNOT gate shown below). The physical operations forming a transversal logical operator need not be the same, for example in Fig.13, the ¯P† gate is formed via individual P operations and visa versa. Hence, valid transversal gates may possibly be constructed from a set of physical operations which are unique to each qubit.

**中文:** 它们对逻辑态的作用可由逻辑Pauli判断：$\bar H=H^{\otimes7}$ 交换逻辑Z、X，因此是逻辑Hadamard。逐位P的逻辑作用带有方向差异：$P^{\otimes7}$ 实现 $\bar P^\dagger$，而 $(P^\dagger)^{\otimes7}$ 实现 $\bar P$（图13）。这些称为横向操作：在每个物理位置独立施门，或在两个码块的对应位置之间施加纠缠门。各位置的物理操作不必相同，可以因位置而异。

**解读（阅读者补充）:** 用码字权重直接验证更直观：|0⟩L中基串权重为0或4，P⊗⁷相位为1；|1⟩L权重为3或7，相位为−i，因此作用确为P†。


<a id="S129"></a>

**Source:** p.24 S129 · [原页](assets/pages/p24.jpg)

**Original:** B. Two-qubit gate A two-qubit logical CNOT operation can also be applied in the same way, as a transversal bit-wise operation of individual CNOT gates between corresponding physical qubits. For un-encoded qubits, a CNOT operation performs the following mapping on the two qubit stabilizer set, X⊗ I→ X⊗ X, I⊗ Z→ Z⊗ Z, Z⊗ I→ Z⊗ I, I⊗ X→ I⊗ X. (79) Where the first operator corresponds to the control qubit and the second operator corresponds to the target. Now consider the bit-wise application of seven CNOT gates between logically encoded blocks of data [Fig. 14]. First

**中文:** B. 两比特门。逻辑CNOT也可通过两个码块对应位置的物理CNOT横向实现。未编码时，控制端在前、靶端在后，有
$$X\otimes I\mapsto X\otimes X,\quad I\otimes Z\mapsto Z\otimes Z,\quad Z\otimes I\mapsto Z\otimes I,\quad I\otimes X\mapsto I\otimes X.\tag{79}$$
考虑图14的七个逐位CNOT，首先必须检查……

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="F014"></a>

### 图 014 · 横向逻辑CNOT

**Placed near:** p.24 S129

**Source:** p.26 F014 / C014

![图 014 · 横向逻辑CNOT](assets/F014.png)

<a id="C014"></a>

**Original caption:** FIG. 14 Bit-wise application of a CNOT gate between two logical qubits. Since each CNOT only couples corresponding qubits in each block, this operation is inherently faulttolerant.

**中文图注:** 图14：两个逻辑比特之间逐位施加CNOT。每个CNOT只耦合两个块的对应比特，因此具有所述单错容错性质。

**Reading note:** 门故障可同时损坏两个块各一个比特，但不会在某一块内扩散成两个。


<a id="S130"></a>

**Source:** p.25 S130 · [原页](assets/pages/p25.jpg)

**Original:** the stabilizer set must remain invariant, CNOTG CNOT ={CNOT (Ki⊗ Kj) CNOT} =G. (80) i.e. each element in G must be mapped to another element ofG. Table IX details the transformation for all the stabilizer generators under seven bit-wise CNOT gates, demonstrating that this operation is valid on the [[7, 1, 3]] code. The transformations in Eq. (79) are trivially extended to the logical space, showing that seven bit-wise CNOT gates invoke a logical CNOT operation. ¯X⊗ I→ ¯X⊗ ¯X, I⊗ ¯Z→ ¯Z⊗ ¯Z, ¯Z⊗ I→ ¯Z⊗ I, I⊗ ¯X→ I⊗ ¯X. (81)

**中文:** ……稳定子群保持不变：
$$\mathrm{CNOT}\,\mathcal G\,\mathrm{CNOT}=\{\mathrm{CNOT}(K_i\otimes K_j)\mathrm{CNOT}\}=\mathcal G.\tag{80}$$
表IX列出生成元组合的变换，证明七个逐位CNOT保持Steane码空间；在逻辑空间中，变换也相同：
$$\bar X\otimes I\mapsto\bar X\otimes\bar X,\ I\otimes\bar Z\mapsto\bar Z\otimes\bar Z,\ \bar Z\otimes I\mapsto\bar Z\otimes I,\ I\otimes\bar X\mapsto I\otimes\bar X.\tag{81}$$
因此实现逻辑CNOT。

**解读（阅读者补充）:** 两块完整稳定子群由Kᵢ⊗I与I⊗Kⱼ生成；表IX列出的乘积足以展示闭合，但不必把整个群逐项枚举。


<a id="T009"></a>

### 表 009 · 横向CNOT下的稳定子闭合

**Placed near:** p.25 S130

**Source:** p.26 T009 / CT009

![表 009 · 横向CNOT下的稳定子闭合](assets/T009.png)

<a id="CT009"></a>

**Original caption:** TABLE IX Transformations of the [[7 , 1, 3]] stabilizer generators under the gate operation U =CNOT⊗7, whereG→ U†GU. Note that the transformation does not take any stabilizer outside the group generated by K i⊗ K j (i, j)∈ [1, .., 6], therefore U =CNOT⊗7 represents a valid operation on the codespace.

**中文图注:** 表IX：U=CNOT⊗⁷下[[7,1,3]]生成元的变换。所有结果仍在Kᵢ⊗Kⱼ生成的稳定子群内，因此U是合法编码操作。

**Reading note:** 检查群闭合证明保码空间；再检查逻辑X、Z的变换才能确定它确实是逻辑CNOT。


<a id="S131"></a>

**Source:** p.25 S131 · [原页](assets/pages/p25.jpg)

**Original:** The issue of fault-tolerance with these logical operations should be clear. The ¯X, ¯Z, ¯H, ¯P† and ¯P gates are trivially fault-tolerant since the logical operation is performed through seven bit-wise single qubit gates. The logical CNOT is also fault-tolerant since each two-qubit gate only operates between counterpart qubits in each logical block. Hence if any gate is inaccurate then, at most, a single error will be introduced in each block.

**中文:** 这些门的容错性很直接：X、Z、H、P及P†由逐位单比特门完成；逻辑CNOT中，每个物理门只连接两个块的对应位置，因此一次门故障至多在每块各引入一个错误。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S132"></a>

**Source:** p.25 S132 · [原页](assets/pages/p25.jpg)

**Original:** In contrast to the [[7,1,3]] code, let us also take a quick look at the [[5,1,3]] code. Unlike the 7-qubit code, the full set of Clifford gates cannot be implemented in the same transversal manner. To see this clearly we can examine how the generators of the stabilizer group for the code transforms under a transversal Hadamard operation, K1 = X Z Z X I K2 = I X Z Z X K3 = X I X Z Z K4 = Z X I X Z H ⊗5 −−−→ Z X X Z I I Z X X Z Z I Z X X X Z I Z X (82) The stabilizer group is not preserved under this transformation and therefore is not a valid logical operation for the [[5,1,3]] code. One thing to briefly note is that there are methods for performing logical Hadamard and phase gates on the [[5,1,3]] code (Got97). However, it

**中文:** 五比特码则不能用同样方式横向实现全部Clifford门。逐位Hadamard把其生成元变为
$$\begin{aligned}XZZXI&\mapsto ZXXZI,&IXZZX&\mapsto IZXXZ,\\XIXZZ&\mapsto ZIZXX,&ZXIXZ&\mapsto XZIZX.\end{aligned}\tag{82}$$
所得群不再是原稳定子群，因此 $H^{\otimes5}$ 不是该码的合法逻辑门。仍有其他方法实现五比特码的逻辑H与相位门（Got97），但它们……

**解读（阅读者补充）:** 这只否定特定的逐位H构造，不是否定五比特码能做逻辑H，也不证明所有非CSS码都缺少横向Clifford集合。


<a id="S133"></a>

**Source:** p.26 S133 · [原页](assets/pages/p26.jpg)

**Original:** essentially involves performing a valid, transversal, three qubit gate and then measuring out two of the logical ancilla. Although it has been demonstrated that a valid set of transversal operations for universal computing is incompatible with a quantum code that correct an arbitrary single error (EK09), it has not been shown that a non-CSS code cannot have a transversal set of operations generating the Clifford group. This example is used to illustrate the transformation for an invalid logical operation on an encoded state.

**中文:** ……主要需要合法的横向三比特操作，再测量两个逻辑辅助比特。已有结果表明：能纠正任意单比特错误的量子码，不可能具有由横向门构成的完整通用门集（EK09）。但这并不等于非CSS码必然没有横向Clifford门集。五比特码的例子只是展示如何检验一个不合法的编码操作。

**解读（阅读者补充）:** 这是Eastin–Knill限制的教学引入。现代方案通过魔态、码切换、规范固定或其他非横向步骤补足通用性。


<a id="S134"></a>

**Source:** p.26 S134 · [原页](assets/pages/p26.jpg)

**Original:** While these gates can be conveniently implemented on error protected data, they do not represent a universal set for quantum computation. In fact it has been shown that by using the stabilizer formalism, these operations can be efficiently simulated on a classical device (Got98; AG04). In order to achieve universality one of the following gates are generally added to the available set, T = (1 0 0 eiπ/4 ) , (83) or the Toffoli gate (Tof81). Applying them in a similar transversal way, for the majority of stabiliser codes, transform the stabilizers out the group and is consequently not a valid operation. Circuits implementing these two gates in a fault-tolerant manner have been developed (NC00; GC99; SI05; SFH08), for various codes (most often the [[7 , 1, 3]] code) but at this stage the circuits are complicated and resource intensive. This has practical implications to encoded operations. If universality is achieved by adding the T gate to the list, arbitrary single qubit rotations require long gate sequences (utilizing the Solovay-Kitaev theorem (Kit97; DN06)) to approximate arbitrary logical qubit rotations and these sequences often require many T gates (Fow05). Finding more efficient methods to achieve universality on encoded data is therefore still an active area of research.

**中文:** 上述门可方便作用于受保护数据，却不是通用量子计算门集。稳定子输入、Clifford门及相应测量构成的电路可以高效经典模拟（Got98; AG04）。通常再加入
$$T=\begin{pmatrix}1&0\\0&e^{i\pi/4}\end{pmatrix}\tag{83}$$
或Toffoli门（Tof81）来获得通用性。多数稳定子码不能直接横向施加这些门，否则会把稳定子移出原群。已有容错实现（NC00; GC99; SI05; SFH08），常以Steane码为例，但电路复杂且资源昂贵。若用T补足通用性，近似任意逻辑单比特旋转需要较长门序列，原文以Solovay–Kitaev定理为例（Kit97; DN06），且可能消耗许多T门（Fow05）。更高效实现编码通用计算仍是重要方向。

**解读（阅读者补充）:** “Clifford可经典模拟”需要稳定子输入和允许的测量等条件；若直接供给非稳定子魔态，Clifford处理已可释放通用计算能力。现代旋转综合可优于通用Solovay–Kitaev构造。


## XII. 逻辑态制备的容错电路


<a id="S135"></a>

**Source:** p.26 S135 · [原页](assets/pages/p26.jpg)

**Original:** XII. FAULT-TOLERANT CIRCUIT DESIGN FOR LOGICAL STATE PREPARATION Section X introduced the basic rules for fault-tolerant circuit design and how these rules lead to the threshold theorem for concatenated error correction. However, what does a full fault-tolerant quantum circuit look like? Here, we introduce a full fault-tolerant circuit to prepare the [[7 , 1, 3]] logical |0⟩ state. As the [[7 , 1, 3]] code is a single error correcting code, we use the one-to-one definition of fault-tolerance and therefore only need to consider the propagation of a single error during the preparation (any more that one error during correction represents a higher order effect and is ignored).

**中文:** XII. 逻辑态制备的容错电路设计。第X节给出容错规则及级联阈值，但完整电路是什么样？这里构造Steane码逻辑0的容错制备。因为码只纠正单错，采用每个故障至多造成每块一个错误的条件，只分析一个故障；多个故障属于高阶过程。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S136"></a>

**Source:** p.26 S136 · [原页](assets/pages/p26.jpg)

**Original:** As described in Section VII, logical state preparation can be done by initializing an appropriate number of physical qubits and measuring each of the X stabilizers that describe the code. Therefore, a circuit which allows the measurement of a Hermitian operator in a fault-tolerant manner needs to be constructed. The general structure of the circuit used was first developed by Shor (Sho96), however it should be noted that several more recent methods for fault-tolerant state preparation and correction now exist (Ste97a; Ste02; DA07; Kni05). The circuits shown in Fig. 15a and 15b, which measure the stabilizer K1 = IIIXXXX are not fault-tolerant, since a single ancilla is used to control each of the four CNOT gates. As CNOT gates can copy X errors [Fig. 12], a single X error on this ancilla can be copied to

**中文:** 制备逻辑态可先初始化物理比特，再测量各X型稳定子。因此需要容错的厄米算符测量电路。下面的基本结构由Shor提出（Sho96），也已有其他制备和纠错方法（Ste97a; Ste02; DA07; Kni05）。图15a、15b用一个辅助比特控制四个CNOT来测量 $K_1=IIIXXXX$，不是容错的：辅助比特上的一个X能经CNOT复制到……

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="F015"></a>

### 图 015 · 从单辅助测量到猫态辅助

**Placed near:** p.26 S136

**Source:** p.28 F015 / C015

![图 015 · 从单辅助测量到猫态辅助](assets/F015.png)

<a id="C015"></a>

**Original caption:** FIG. 15 Three circuits which measure the stabilizer K 1. Subfigure a) represents a generic operator measurement where a multi-qubit controlled gate is available. Subfigure b) decomposes this into single- and two-qubit gates, but in a non-faulttolerant manner. Subfigure c) introduces four ancilla such that each CNOT is controlled via a separate qubit. This ensures fault-tolerance.

**中文图注:** 图15：测量K₁的三个电路。a假定可用多比特受控门；b分解成单、双比特门，但不容错；c使用四个辅助比特分别控制四个CNOT，以限制传播。

**Reading note:** c还需结合图16的猫态验证；未经验证的猫态制备也可能引入危险关联错误。


<a id="S137"></a>

**Source:** p.27 S137 · [原页](assets/pages/p27.jpg)

**Original:** multiple qubits in the data block. Instead, four ancilla qubits are used which are prepared in the state |A⟩ = (|0000⟩+|1111⟩)/ √ 2. This can be done by initializing four qubits in the|0⟩ state and applying a Hadamard, then a sequence of CNOT gates [Fig. 15c]. Each of these four ancilla are used to control a separate CNOT gate, after which the ancilla state is decoded and measured. By ensuring that each CNOT is controlled via a separate ancilla, any X error will only propagate to a single qubit in the data block. However, during the preparation of the ancilla state there is the possibility that a single X error can propagate to multiple ancilla, which are then fed forward into the data block. In order to combat this, the ancilla block needs to be verified against possible X errors. Tracking through all the possible locations where a single X error can occur during ancilla preparation leads to the following unique states. |A⟩1 = 1√ 2(|0000⟩ +|1111⟩), |A⟩2 = 1√ 2(|0100⟩ +|1011⟩), |A⟩3 = 1√ 2(|0010⟩ +|1101⟩), |A⟩4 = 1√ 2(|0001⟩ +|1110⟩), |A⟩5 = 1√ 2(|0111⟩ +|1000⟩), |A⟩6 = 1√ 2(|0011⟩ +|1100⟩), (84)

**中文:** ……数据块的多个比特。改为准备四比特猫态
$$|A\rangle=(|0000\rangle+|1111\rangle)/\sqrt2,$$
可从四个0出发，施H及一串CNOT得到（图15c）。四个辅助比特各控制一个数据CNOT，再解码、测量辅助块；这样辅助块中单个X只传到一个数据比特。然而猫态制备本身的单个故障可能扩散为多个辅助X，再传播到数据，所以必须验证辅助块。追踪制备电路中所有单X位置，会得到以下六种不同状态：
$$\begin{aligned}|A\rangle_1&=(|0000\rangle+|1111\rangle)/\sqrt2,\\|A\rangle_2&=(|0100\rangle+|1011\rangle)/\sqrt2,\\|A\rangle_3&=(|0010\rangle+|1101\rangle)/\sqrt2,\\|A\rangle_4&=(|0001\rangle+|1110\rangle)/\sqrt2,\\|A\rangle_5&=(|0111\rangle+|1000\rangle)/\sqrt2,\\|A\rangle_6&=(|0011\rangle+|1100\rangle)/\sqrt2.\end{aligned}\tag{84}$$

**解读（阅读者补充）:** 猫态中的XXXX是稳定子，因而三重X的作用可等价为剩余位置的单X；不能只数某个展开式看上去翻了几位。


<a id="S138"></a>

**Source:** p.27 S138 · [原页](assets/pages/p27.jpg)

**Original:** From these possibilities, the first four states correspond to no error or at most one bit flip and the last two states correspond to multiple errors cased by errors copied by the CNOT operations. In fact, only the last state, |A⟩6, needs to be identified since two bit flip errors exist on the ancilla state. To verify this ancilla state, a fifth ancilla is added, initialized and used to perform a parity check on the ancilla block. This fifth ancilla is then measured. If the result is |0⟩, the ancilla block can be coupled to the data. If the ancilla result is |1⟩, then either a single error has occurred on the verification qubit or the ancilla state has been prepared in either the |A⟩5 or|A⟩6 state. In either case, the entire ancilla block is reinitialized and prepared again. This is continued until the verification qubit is measured to be |0⟩ [Fig. 16]. The re-preparation of the ancilla block protects against multiple X errors, which can propagate forward through the CNOT gates. Z errors propagate in the other direction. Any Z error which occurs in the ancilla block will propagate straight through to the final measurement. This results in the measurement not corresponding to the actual errors which have occurred and can result in mis-correction once all stabilizers have been measured. To protect against this, each stabilizer is measured 2-3 times and a majority vote of the measurement results taken. As any additional error represents a second order process, if the first or second measurement has been corrupted by a Z error, then the third measurement will only contain additional errors if a higher order error process has occurred. Therefore, we are free to ignore this possibility and assume that the third measurement is error free. The full circuit for [[7 , 1, 3]] state preparation is shown in Fig. 17, where each stabilizer is measured 2-3 times. The total circuit requires a minimum of 12 qubits (7-data qubits and a 5-qubit ancilla block).

**中文:** 前四种对应无错误或至多一个X；后两种来自CNOT传播。真正必须辨别的是具有两个独立X错误的第六种。加入第五个验证辅助比特，检查猫态块的特定奇偶关系。验证结果0时允许与数据耦合；为1时，可能验证比特自己出错，也可能准备成第五或第六种态，无论哪种都丢弃并重做整个辅助块，直到通过（图16）。这防止多个X向数据传播。Z沿相反方向传播，辅助Z会影响最终读出并导致误纠正。为此每个稳定子测量2–3次，按多数结果判定；前两次不一致时才补第三次。在单故障分析里，额外错误属二阶，因此可用第三次解决歧义。图17给出完整制备电路，至少需要12个比特：7个数据和5个可复用辅助。

**解读（阅读者补充）:** 通过验证不代表辅助态绝对无错，而是在所分析的单故障模型下排除危险多错。多数表决也需要考虑测量间数据变化；更一般容错协议有专门时序规则。


<a id="F016"></a>

### 图 016 · 经验证猫态的容错检查

**Placed near:** p.27 S138

**Source:** p.29 F016 / C016

![图 016 · 经验证猫态的容错检查](assets/F016.png)

<a id="C016"></a>

**Original caption:** FIG. 16 Circuit required to measure the stabilizer K 1, fault-tolerantly. A four qubit GHZ state is used as ancilla with the state requiring verification against multiple X errors. After the state has passed verification it is coupled to the data block and a syndrome is extracted.

**中文图注:** 图16：容错测量K₁。先制备四比特GHZ辅助态，验证其是否有危险多X错误，通过后才耦合数据并提取综合征。

**Reading note:** 验证失败时重做辅助资源，不丢弃未知逻辑数据。


<a id="F017"></a>

### 图 017 · 完整容错逻辑0制备

**Placed near:** p.27 S138

**Source:** p.30 F017 / C017

![图 017 · 完整容错逻辑0制备](assets/F017.png)

<a id="C017"></a>

**Original caption:** FIG. 17 Circuit required to prepare the [[7, 1, 3]] logical |0⟩ state fault-tolerantly. Each of the X stabilizers are sequentially measured using the circuit in Fig. 16. To maintain fault-tolerance, each stabilizer is measured 2-3 times with a majority vote taken.

**中文图注:** 图17：容错制备[[7,1,3]]逻辑0。依次用图16测量各X稳定子；为保持容错，每项测量2–3次并多数表决。

**Reading note:** 虚线框仅当前两次结果不同时执行。7数据+5辅助是可复用辅助块的最低计数，不包含所有平台的路由和等待开销。


<a id="S139"></a>

**Source:** p.27 S139 · [原页](assets/pages/p27.jpg)

**Original:** As you can see, the circuit constructions for full faulttolerant state preparation (and error correction) are not simple circuits. However, they are easy to design in generic ways when employing stabilizer coding.

**中文:** 完整容错态制备和纠错电路并不简单，但利用稳定子结构，可以按通用方法设计。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


## XIII. 丢失保护 Loss protection


<a id="S140"></a>

**Source:** p.27 S140 · [原页](assets/pages/p27.jpg)

**Original:** XIII. LOSS PROTECTION So far we have focused the discussion on correction techniques which assume that error processes maintain a qubit structure to the Hilbert space. As we noted in section III.C, the loss of physical qubits within the computer violates this assumption and in general requires additional correction machinery beyond what we have already discussed. This section examines a basic correction techniques for qubit loss. Specifically, we detail one such scheme which was developed with single photon based architectures in mind.

**中文:** XIII. 丢失保护。前面主要假定错误不改变量子比特空间的结构。物理量子比特丢失违反此假设，通常需要额外处理。本节介绍一种基本丢失保护方案，特别针对单光子体系结构。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S141"></a>

**Source:** p.27 S141 · [原页](assets/pages/p27.jpg)

**Original:** Protecting against qubit loss requires a different approach than other general forms of quantum errors such as environmental decoherence or systematic control imperfections. The cumbersome aspect related to correcting qubit loss is detecting the presence of a qubit at the physical level. The specific machinery that is required for loss detection is dependent on the underlying physical architecture, but the basic principal is that the presence or absence of the physical qubit must be determined without discriminating the actual quantum state.

**中文:** 处理丢失不同于一般退相干和系统性控制误差，难点在于检测物理载体是否仍在。具体检测装置取决于平台，但共同要求是：判断有无载体，而不分辨它所承载的未知量子态。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S142"></a>

**Source:** p.27 S142 · [原页](assets/pages/p27.jpg)

**Original:** Certain systems allow for loss detection is a more convenient way than others. Electronic spin qubits, for example, can employ Single Electron Transistors (SET) to detect the presence or absence of the charge without performing measurement on the spin degree of freedom (DS00; CGJH05; AJW +01). Optics in contrast requires more complicated non-demolition measurement (MW84; IHY85; POW +04; MNBS05). This is due to the fact that typical photonic measurement is performed via photo-detectors which have the disadvantage of physically destroying the photon.

**中文:** 某些系统更容易实现。例如电子自旋量子比特可用单电子晶体管（SET）检测电荷是否存在，而不测量自旋自由度（DS00; CGJH05; AJW+01）。光学系统则需要更复杂的量子无损测量（MW84; IHY85; POW+04; MNBS05），因为普通光电探测器会毁掉被测光子。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S143"></a>

**Source:** p.27 S143 · [原页](assets/pages/p27.jpg)

**Original:** Once the detection of the presence of the physical qubit has been performed, a freshly initialized qubit can be injected to replace the lost qubit. Once this has been completed, the standard error correcting procedure can correct for the error. A freshly initialized qubit state, |0⟩ can be represented as projective collapse of a general

**中文:** 检测到丢失后，可补入一个新初始化的比特，再用标准纠错恢复信息。新比特 $|0\rangle$ 可理解为一般输入经过投影后得到的状态，具体见下页。

**解读（阅读者补充）:** 在纠错语言中，把丢失位置补成固定态，是把擦除转换为已知位置的有效错误，不是凭空恢复了该比特原来的局部量子态。


<a id="S144"></a>

**Source:** p.28 S144 · [原页](assets/pages/p28.jpg)

**Original:** qubit state,|ψ⟩̸ =|1⟩, as, |0⟩∝| ψ⟩ + Z|ψ⟩ . (85) If we consider this qubit as part of an encoded block, then the above corresponds to a 50% error probability of experiencing a phase error on this qubit. Therefore, a loss event that is corrected by non-demolition detection and standard QEC, 50% of the time, will result in a detection event in the QEC cycle and, in the absence of other errors, correction. The probability of loss needs to be at a comparable rate to standard errors as the correction cycle after a loss detection event will, with high probability, detect an error.

**中文:** 对一般 $|\psi\rangle\ne|1\rangle$，有
$$|0\rangle\propto|\psi\rangle+Z|\psi\rangle.\tag{85}$$
原文据此将编码块中这一过程联系到50%概率的相位错误，认为无损检测并补入比特后的标准纠错，会以50%概率检测到相位分支；因此丢失率应与一般错误率保持相当。

**解读（阅读者补充）:** 这一段是教学性简化，不能把“任意纠缠比特丢失并重置为0”一般地等同于50%的Z信道。完整复位为|0⟩⟨0|⊗Trᵢρ，Kraus算符含|0⟩⟨0|和|0⟩⟨1|，展开涉及I、X、Y、Z。式(85)只是条件投影恒等式；详见分析。


<a id="S145"></a>

**Source:** p.28 S145 · [原页](assets/pages/p28.jpg)

**Original:** If a loss event is detected and the qubit replaced, the error detection code shown in section VI becomes a single error correction code. This is due to the fact that via the identification of the loss event, these errors subsequently have known locations. Consequently error detection is sufficient to perform full correction, in contrast to the error channels we have already considered where in general the location is unknown.

**中文:** 若丢失被检测并替换，第VI节的检错码便可用于纠正一个已知位置的错误。因为丢失检测已经提供位置，原先不足以定位未知错误的综合征，现在可完成恢复。这与通常错误位置未知的情况不同。

**解读（阅读者补充）:** [[4,2,2]]检测一个未知Pauli错误，也能纠正一个擦除；“位置已知”是真正增加的信息。


<a id="S146"></a>

**Source:** p.28 S146 · [原页](assets/pages/p28.jpg)

**Original:** A second method for loss correction is related to systems that have high loss rates compared to systematic and environmental errors, for example in optical systems. Due to the high mobility of single photons and their relative immunity to environmental interactions, loss is a major error channel that generally dominates over other error sources. The use of error detection and correction codes for photon loss is undesirable due to the need for non-demolition detection of the lost qubit. While techniques for measuring the presence or absence of a photon without direct detection have been developed and implemented (POW +04), they require multiple ancilla photons and controlled interactions. Ultimately it is may be more desirable to redesign the loss correction code such that it can be employed directly with photodetection rather than more complicated non-demolition techniques (YNM06).

**中文:** 另一类丢失纠错适合丢失率远高于系统误差与环境噪声的平台，例如光学系统。单光子容易传输，且与环境相互作用相对弱，丢失常是主要错误。直接使用标准检错/纠错需要量子无损地检测光子存在；已有实验方法（POW+04），但需要多个辅助光子和受控相互作用。因而更理想的思路，是重新设计丢失码，让普通光子探测即可使用，避免复杂无损探测（YNM06）。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S147"></a>

**Source:** p.29 S147 · [原页](assets/pages/p29.jpg)

**Original:** One such scheme was developed by Ralph, Hayes and Gilchrist in 2005 (RHG05). This scheme was a more efficient extension of an original parity encoding method developed by Knill, Laflamme and Milburn (KLM01). The general parity encoding for a logical qubit is an N photon GHZ state in the conjugate basis, i.e, |0⟩N L = 1√ 2(|+⟩⊗N +|−⟩⊗N), |1⟩N L = 1√ 2(|+⟩⊗N−|−⟩⊗N), (86) where|±⟩ = (|0⟩±| 1⟩)/ √ 2. The motivation with this type of encoding is that measuring any qubit in the|0, 1⟩ basis simply removes it from the state, reducing the resulting state by one, P0,N|0⟩N L = (IN + ZN)|0⟩N L = 1√ 2(|+⟩N−1 +|−⟩N−1)|0⟩N =|0⟩N−1 L |0⟩N , P1,N|0⟩N L = (IN− ZN)|0⟩N L = 1√ 2(|+⟩N−1−|−⟩N−1)|1⟩N =|1⟩N−1 L |1⟩N , (87) where P(0,1),N are the projectors corresponding to measurement in the |0, 1⟩ basis on the N-th qubit (up to normalization). The effect for the |1⟩L state is similar. Measuring the N-th qubit in the|0⟩ state simply removes it from the encoded state, reducing the logical zero state by one, while measuring the N-th qubit as |1⟩ enacts a logical bit flip at the same time as reducing the size of the logical state.

**中文:** Ralph、Hayes和Gilchrist在2005年提出此类方案（RHG05），是KLM原始奇偶编码（KLM01）的更高效扩展。逻辑比特编码为共轭基中的N光子GHZ态：
$$|0\rangle_L^N=(|+\rangle^{\otimes N}+|-\rangle^{\otimes N})/\sqrt2,\quad|1\rangle_L^N=(|+\rangle^{\otimes N}-|-\rangle^{\otimes N})/\sqrt2,\tag{86}$$
其中 $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$。在计算基测量一个物理比特，会使编码长度减一：忽略归一化，
$$P_{0,N}|0\rangle_L^N\propto|0\rangle_L^{N-1}|0\rangle_N,\quad P_{1,N}|0\rangle_L^N\propto|1\rangle_L^{N-1}|1\rangle_N,\tag{87}$$
这里 $P_{0,N}=(I_N+Z_N)/2$、$P_{1,N}=(I_N-Z_N)/2$。对逻辑1同理：结果0仅缩短编码，结果1同时引起逻辑X。

**解读（阅读者补充）:** 奇偶码把测量或丢失的后果限制为“长度减少+可能逻辑X”，为外层保护创造更简单的错误模型。


<a id="S148"></a>

**Source:** p.29 S148 · [原页](assets/pages/p29.jpg)

**Original:** Instead of introducing the full scheme developed in (RHG05), we instead give the general idea of how such encoding allows for loss detection without non-demolition measurements. Photon loss in this model is assumed equivalent to measuring the photon in the |0⟩ ,|1⟩ basis, but not knowing the answer [Sec III.C]. Our ignorance of the measurement result could lead to a logical bit-flip error on the encoded state, therefore we require the ability to protect against logical bit-flip errors on the above states. As already shown, the 3-qubit code allows us to achieve such correction. Therefore the final step in this scheme is encoding the above states into a redundancy code (a generalized version of the 3-qubit code), where an arbitrary logical state, |ψ⟩L is now given by, |ψ⟩L = α|0⟩N 1 |0⟩N 2 ...|0⟩N q + β|1⟩N 1 |1⟩N 2 ...|1⟩N q (88) where|0⟩N ,|1⟩N are the parity encoded states shown in Eq. (87) and the fully encoded state is q-blocks of these parity states.

**中文:** 不展开RHG05的完整方案，只说明为什么它能避免无损检测。此模型中，光子丢失等效于在计算基测量该光子但不知道结果，因此剩余编码块可能发生逻辑X。再利用类似三比特重复码的外层冗余，就可保护这种错误。最终任意逻辑态为
$$|\psi\rangle_L=\alpha|0\rangle_1^N|0\rangle_2^N\cdots|0\rangle_q^N+\beta|1\rangle_1^N|1\rangle_2^N\cdots|1\rangle_q^N.\tag{88}$$
每个 $|0\rangle^N,|1\rangle^N$ 是式(86–87)的奇偶编码块，总共q块。

**解读（阅读者补充）:** 损失光子的探测记录与外层码恢复如何实现，仍依赖完整协议；本节不是可直接照做的光学电路全说明。


<a id="S149"></a>

**Source:** p.29 S149 · [原页](assets/pages/p29.jpg)

**Original:** This form of encoding protects against the loss of qubits by first encoding the system into a code structure that allows for the removal of qubits without destroying the computational state and then protecting against logical errors that are induced by loss events. In effect, it maps errors un-correctable by standard QEC to error channels that are correctable, in this case qubit loss → qubit bit-flip. Even though this code can be used to convert loss events into bit-flips, the size of the code will steadily decrease as qubits are lost.

**中文:** 该编码先让物理比特能够被移除而不彻底毁掉计算态，再保护移除所诱发的逻辑错误；它将标准纠错难直接处理的信道转化为可处理信道，本例即“丢失→比特翻转”。不过，随着光子丢失，码块长度持续缩短，仍需补充资源。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S150"></a>

**Source:** p.29 S150 · [原页](assets/pages/p29.jpg)

**Original:** This general technique is common with pathological error channels. If a specific type of error violates the standard “qubit” assumption of QEC, additional correction

**中文:** 对不满足标准量子比特假设的特殊错误信道，这种思路很常见：需要额外处理，将其映射为标准纠错可处理的形式……

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S151"></a>

**Source:** p.31 S151 · [原页](assets/pages/p31.jpg)

**Original:** techniques are always required to map this type of error to a correctable form, consequently additional physical resources are usually needed.

**中文:** ……因此通常也需要额外物理资源。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


## XIV. 子系统码与拓扑码


<a id="S152"></a>

**Source:** p.31 S152 · [原页](assets/pages/p31.jpg)

**Original:** XIV. SOME MODERN DEVELOPMENTS IN QUANTUM ERROR CORRECTION Up until this stage we have restricted our discussions on error correction to the most basic principals and codes. The ideas and methodologies we have detailed represent some of the introductory techniques that were developed when error correction was first proposed. For readers who are only looking for a basic introduction to the field, you can quite easily skip the remainder of this paper as we will now examine some of the more modern protocols that are utilized when considering the construction of a large scale quantum computer.

**中文:** XIV. 量子纠错的一些较新进展。前面主要讨论最基础的原理和早期编码。若只希望入门，可以跳过余下内容；下面转向设计大规模计算机时采用的更现代方案。

**解读（阅读者补充）:** “现代”按原稿时期理解；下述两类结构直到今天仍有基础性价值，但不是对当前全部研究的综述。


<a id="S153"></a>

**Source:** p.31 S153 · [原页](assets/pages/p31.jpg)

**Original:** Providing a fair and encompassing review of the more modern and advanced error correction techniques that have been developed is far outside our goal for this review. However, we would be remiss if we did not briefly examine some of the more advanced error correction techniques that have been proposed for large scale quantum information processing. For the remainder of this discussion we choose two closely related error correction techniques, subsystem coding and topological coding which have been receiving significant attention in the fields of architecture design and large scale quantum information processing. While some readers may disagree, we review these two modern error correction protocols because they are currently two of the most useful correction techniques when discussing the physical construction of a quantum computer.

**中文:** 全面综述现代高级纠错技术超出本文目标，但仍有必要简要介绍大规模量子信息处理中的重要方向。这里选取密切相关的子系统编码和拓扑编码，它们在体系结构与大规模计算研究中受到关注。作者认为，它们是讨论物理建造量子计算机时最有用的两类方案之一。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S154"></a>

**Source:** p.31 S154 · [原页](assets/pages/p31.jpg)

**Original:** We again attempt to keep the discussion of these techniques simple and provide specific examples when possible. However, it should be stressed that these error correcting protocols are far more complicated than the basic codes shown earlier. Topological error correction alone has, since its introduction, essentially become its own research topic within the broader error correction field. Hence we encourage the reader who is interested to refer to the cited articles below for more rigorous and detailed treatment of these techniques.

**中文:** 我们仍尽量通过具体实例保持讨论简单。但这些方案比前面的基础编码复杂得多，拓扑纠错甚至已成为纠错领域中的独立研究方向。更严格、更详细的论述应查阅相应引文。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S155"></a>

**Source:** p.31 S155 · [原页](assets/pages/p31.jpg)

**Original:** A. Subsystem codes: Bacon-Shor codes Quantum subsystem codes (KLP05; KLPL06; Bac06) are one of the newer and highly flexible techniques to implement quantum error correction. The traditional stabilizer codes that we have reviewed are more formally identified as subspace codes, where information is encoded in a relevant coding subspace of a larger multiqubit system. In contrast, subsystem coding identifies multiple subspaces of the multi-qubit system as equivalent. Specifically, multiple states are identified with the logical|0⟩L and|1⟩L states. Rather than review the subsystem codes in general, we will focus on a subset of these codes known as Bacon-Shor codes (Bac06).

**中文:** A. 子系统码：Bacon–Shor码。传统稳定子码更准确地称为子空间码，把信息编码在较大物理空间的某个子空间中。子系统编码则把多个物理状态或子空间视为同一逻辑信息的不同表示：同一个逻辑0或1可以对应不止一种物理状态。这里聚焦Bacon–Shor（BS）码（KLP05; KLPL06; Bac06）。

**解读（阅读者补充）:** 更严谨的结构是码空间分解为H_G⊗H_L：逻辑信息只在H_L，规范自由度H_G可变化。


<a id="S156"></a>

**Source:** p.31 S156 · [原页](assets/pages/p31.jpg)

**Original:** The primary benefit to utilizing Bacon-Shor (BS) codes is the general nature of their construction. The description of arbitrarily large error correcting codes is conceptually straightforward, error correction circuits are much simpler to construct (AC07), and the generality of their construction introduces the ability to perform dynamical code switching in a fault-tolerant manner (SEDH08). This final property gives BS coding significant flexibility as the strength of error correction within a quantum computer can be changed faulttolerantly during operation of the computer.

**中文:** Bacon–Shor码的主要优点是构造通用：任意大的码都容易描述，纠错电路更简单（AC07），并可容错地动态切换编码（SEDH08）。因此可在计算过程中改变纠错强度。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S157"></a>

**Source:** p.31 S157 · [原页](assets/pages/p31.jpg)

**Original:** As with the other codes presented in this review, BS codes are stabilizer codes but now defined over a square lattice. The lattice dimensions represent the X and Z error correction properties and the size of the lattice in either of these two dimensions dictates the total number of errors the code can correct. In general, a C(n1,n2) BS code is defined over a n1× n2 square lattice which encodes one logical qubit into n1n2 physical qubits with the ability to correct at least ⌊n1−1 2 ⌋ Z errors and at least⌊n2−1 2 ⌋ X errors. Again, keeping with the spirit of this review, we focus on a specific example, the C(3,3) BS code. This code, encoding one logical qubit with 9 physical qubits can correct for one X and one Z error.

**中文:** BS码可在方格上定义；两个方向控制X与Z保护能力。一般 $\mathcal C(n_1,n_2)$ 使用 $n_1n_2$ 个物理比特编码一个逻辑比特，能至少纠正 $\lfloor(n_1-1)/2\rfloor$ 个Z错误，以及 $\lfloor(n_2-1)/2\rfloor$ 个X错误。下面讨论 $\mathcal C(3,3)$，用9个物理比特保护一个逻辑比特，可处理一个X和一个Z错误。

**解读（阅读者补充）:** 这里的矩形可针对偏置噪声分配不同方向的距离；它的保护逻辑信息数并非由“独立稳定子余下多少维”单独决定，还要扣除规范比特。


<a id="S158"></a>

**Source:** p.31 S158 · [原页](assets/pages/p31.jpg)

**Original:** In order to define the code structure we begin with a 3× 3 lattice of qubits, where qubits are identified with the vertices of the lattice. Note that this 2D structure represents the structure of the code, it does not imply that a physical array of qubits must be arranged into a 2D lattice. Fig. 18 illustrate three sets of stabilizer operators which are defined over the lattice. The first group, illustrated in Fig. 18a. is the stabilizer group, S, which is generated by the operators, S =⟨Xi,∗Xi+1,∗; Z∗,jZ∗,j+1| i∈ Z2; j∈ Z2⟩, (89) where we retain the notation utilized in (AC07; SEDH08). Ui,∗ and U∗,j represent an operator, U, acting on all qubits in a given row, i, or column, j, respectively, and Z2 ={1, 2}. The second relevant subsystem is known as the gauge group [Fig. 18b.],T , and is described via the non-Abelian group generated by the pairwise operators T =⟨Xi,jXi+1,j; Zj,iZj,i+1| i∈ Z2; j∈ Z3⟩, (90) The third relevant subsystem is the logical space [Fig. 18c], L, which can be defined through the logical Pauli operators L =⟨Z∗,1; X1,∗⟩. (91) The stabilizer groupS, defines all relevant code states, i.e. every valid logical space is a +1 eigenvalue of this

**中文:** 从3×3比特方格开始，每个顶点对应一个比特。这是码的结构，不要求实际硬件必须二维排布。图18展示三组算符。稳定子群为
$$\mathcal S=\langle X_{i,*}X_{i+1,*};\ Z_{*,j}Z_{*,j+1}\mid i,j\in\{1,2\}\rangle.\tag{89}$$
$U_{i,*}$ 与 $U_{*,j}$ 分别表示对第i行或第j列全部比特作用U。非阿贝尔规范群由两比特算符生成：
$$\mathcal T=\langle X_{i,j}X_{i+1,j};\ Z_{j,i}Z_{j,i+1}\mid i\in\{1,2\},j\in\{1,2,3\}\rangle.\tag{90}$$
逻辑算符群可写为
$$\mathcal L=\langle Z_{*,1};\ X_{1,*}\rangle.\tag{91}$$
稳定子群指定所有合法码态：它们都是S中算符的+1本征态……

**解读（阅读者补充）:** X规范生成元沿相邻行的同一列，Z生成元沿同一行的相邻列；两类之间可反对易，所以不能同时固定全部规范本征值。


<a id="F018"></a>

### 图 018 · Bacon–Shor稳定子、规范与逻辑

**Placed near:** p.31 S158

**Source:** p.32 F018 / C018

![图 018 · Bacon–Shor稳定子、规范与逻辑](assets/F018.png)

<a id="C018"></a>

**Original caption:** FIG. 18 Stabilizer structure for the C(3,3) code. Subfigure a) gives two of the four stabilizers from the groupS. Subfigure b) illustrates one of the four encoded sets of Pauli operators from each subsystem defined with the Gauge group, T . Subfigure c) gives the two logical operators from the group L which enact valid operations on the encoded qubit.

**中文图注:** 图18：C(3,3)码结构。a展示S四个稳定子中的两个；b展示规范群T定义的规范Pauli结构；c给出L中的两个逻辑算符，用于对受保护比特施加合法操作。

**Reading note:** 稳定子确定扇区；规范比特允许变化；逻辑比特承载受保护信息。不要把三者混为一组检查。


<a id="S159"></a>

**Source:** p.32 S159 · [原页](assets/pages/p32.jpg)

**Original:** set. For the C(3,3) code, there are a total of nine physical qubits and a total of four independent stabilizers inS, hence there are five degrees of freedom left in the system which can house 25 logical states which are simultaneous eigenstates ofS. This is where the gauge group, T , becomes relevant. As the gauge group is non-Abelian, there is no valid code state which is a simultaneous eigenstate of all operators in T . However, if you examine closely there are a total of four encoded sets of Pauli operations within T . Fig 18b. illustrates two such sets. As all elements ofT commute with all elements ofS we can identify each of these four sets of valid “logical” qubits to be equivalent, i.e. we define {|0⟩L ,|1⟩L} pairs which are eigenstates ofS and one abelian subgroup ofT and then ignore exactly what gauge group we are in 10. Therefore, each of these gauge states represent a subsystem of the code, with each subsystem logically equivalent. 10 Provided we are in eigenstates of S we can, in principal, be in superpositions of eigenstates of the operators inT . However, the error correction procedure for the BS code projects us back to eigenstates of the gauge operators.

**中文:** ……对于 $\mathcal C(3,3)$，9个物理比特只有4个独立稳定子，剩下5个二进制自由度，故共同+1空间维数为 $2^5$。规范群T非阿贝尔，不存在所有规范生成元的共同本征态；其中包含四组可视为“规范比特”的编码Pauli。T中元素都与S对易，因此可把逻辑态与规范选择分开，不追踪具体规范状态。不同规范状态代表同一逻辑信息。脚注10：只要保持S的本征值，可以处于不同规范本征态的叠加；纠错测量会按测量顺序投影相关规范算符。

**解读（阅读者补充）:** 2⁵是码空间维数，不是该码保护5个逻辑比特：其中4个是可丢弃的规范比特，只有1个受保护逻辑比特。


<a id="S160"></a>

**Source:** p.32 S160 · [原页](assets/pages/p32.jpg)

**Original:** The final group we consider is the logical groupL. This is the set of two Pauli operators which enact a logical X or Z gate on the encoded qubit regardless of the gauge choice and consequently represent true logical operations to our encoded space.

**中文:** 最后的逻辑群L包含实现真正逻辑X和Z的算符，其作用与规范选择无关。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S161"></a>

**Source:** p.32 S161 · [原页](assets/pages/p32.jpg)

**Original:** In a more formal sense, the definition of these three group structures allows us to decompose the Hilbert space of the system. If we letH denote the Hilbert space of the physical system, S forms an Abelian group and hence can act as a stabilizer set defining subspaces of H. If we describe each of these subspaces by the binary vector, ⃗ e, formed from the eigenvalues of the stabilizers, S, then each subspace splits into a tensor product structure H = ⨁ ⃗ e HT⊗HL, (92) where elements ofT act only on the subsystem HT and the operators L act only on the subsystem HL. In the context of storing qubit information, a logical qubit is encoded into the two dimensional subsystemHL. As the system is already stabilized by operators in S and the operators inT act only on the spaceHT , qubit information is only altered when operators in the groupL act on the system.

**中文:** 形式上，可按稳定子本征值组成的二进制向量 $\mathbf e$ 分解物理希尔伯特空间：
$$\mathcal H=\bigoplus_{\mathbf e}(\mathcal H_{\mathcal T}\otimes\mathcal H_{\mathcal L})_{\mathbf e}.\tag{92}$$
规范算符只作用于 $\mathcal H_{\mathcal T}$，逻辑算符只作用于 $\mathcal H_{\mathcal L}$。量子比特信息存于二维逻辑子系统；在合法稳定子扇区内，改变规范自由度不改变逻辑信息，只有非平凡逻辑作用才会改变它。

**解读（阅读者补充）:** 不能把“任意物理误差”都归为规范算符；物理误差也可能改变综合征扇区，仍需检测与恢复。


<a id="S162"></a>

**Source:** p.32 S162 · [原页](assets/pages/p32.jpg)

**Original:** This formal definition of how BS coding works may be more complicated than the standard stabilizer codes shown earlier, but this slightly more complicated coding structure has significant benefits when we consider how error correction is performed.

**中文:** 虽然这一形式比普通稳定子码略复杂，但在实际纠错电路上带来显著好处。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S163"></a>

**Source:** p.32 S163 · [原页](assets/pages/p32.jpg)

**Original:** In general, to perform error correction, each of the stabilizers of the codespace must be checked to determine which eigenvalue changes have occurred due to errors. The stabilizer group, S, consist of qubit operators that scale with the size of the code. In general, for a n1× n2 lattice, the X stabilizers are 2 n1 dimensional and the Z stabilizers are 2 n2 dimensional. If techniques such as Shor’s method [Section XII] were used, we would need to prepare a large ancilla state to perform faulttolerant correction, this is clearly undesirable. This problem can be mitigated due to the gauge structure of these codes (AC07).

**中文:** 通常要测量稳定子以发现本征值变化。BS的稳定子作用范围随格子尺寸增大；原文以“X稳定子2n₁维、Z稳定子2n₂维”描述这种增长。若用第XII节的Shor方法，就需准备较大的辅助态，十分不便。利用规范结构可以避开这一点（AC07）。

**解读（阅读者补充）:** 原文“维数”实际多处指算符权重。按式(89)的行列约定，X型检查权重2n₂，Z型权重2n₁；正方形实例看不出这个方向互换。


<a id="S164"></a>

**Source:** p.32 S164 · [原页](assets/pages/p32.jpg)

**Original:** Each of the stabilizers in S are simply the product of certain elements fromT , for example, X1,1X1,2X1,3X2,1X2,2X2,3∈S =(X1,1X2,1).(X1,2X2,2).(X1,3X2,3)∈T . (93) Therefore if we check the eigenvalues of the three, 2-qubit operators fromT we are able to calculate what the eigenvalue is for the 6-dimensional stabilizer. This decomposition of the stabilizer set for the code can only occur since the decomposition is in terms of operators from T which, when measured, has no effect on the logical information encoded within the system. In fact, when error correction is performed, the gauge state of the system will almost always change based on the order in which the eigenvalues of the gauge operators are checked.

**中文:** 每个稳定子都是若干规范生成元的乘积，例如
$$X_{1,1}X_{1,2}X_{1,3}X_{2,1}X_{2,2}X_{2,3}=(X_{1,1}X_{2,1})(X_{1,2}X_{2,2})(X_{1,3}X_{2,3}).\tag{93}$$
因此测量右侧三个两比特算符，其本征值乘积就是六比特稳定子的本征值。能够这样分解，是因为这些规范测量不读取或破坏逻辑信息。纠错时规范态通常会随着测量顺序改变，但逻辑信息仍保留。

**解读（阅读者补充）:** 同一组可共同读取的规范算符需对易；交替测量X、Z规范时，要用合适时序和记录组合，不能把不同时间的任意符号直接相乘。


<a id="S165"></a>

**Source:** p.33 S165 · [原页](assets/pages/p33.jpg)

**Original:** This exploitation of the gauge properties of subsystem coding is extremely beneficial for the design of faulttolerant correction circuits. As the stabilizer operators can now be decomposed into multiple 2-dimensional operators, fault-tolerant circuits for error correction do not require any encoded ancilla states. Furthermore, even if we decide to scale the code-space to correct more errors (increasing the lattice size representing the code), we do not require measuring operators with higher dimensionality. Fig 19 taken from Ref. (AC07) illustrates the faulttolerant circuit constructions for Bacon-Shor subsystem codes. As each ancilla qubit is only coupled to two data qubits, no further circuit constructions are required to ensure fault-tolerance11. The measurement results from these 2-dimensional parity checks are then combined to calculate the parity of the higher dimensional stabilizer of the subsystem code.

**中文:** 利用规范自由度显著简化容错电路：高权重稳定子分解为两比特检查，不再需要编码辅助猫态；即使扩大码以纠正更多错误，单项测量权重仍为2。图19取自AC07，每个辅助比特只与两个数据比特耦合；这些两比特奇偶结果再组合成较高权重稳定子的结果。脚注11：较高距离BS码，尤其d≥5时，仍需要重复测量各综合征以保证容错。

**解读（阅读者补充）:** 原文用“2-dimensional”表示两比特支撑，此处统一译作“两比特”，避免误以为其矩阵维数是2。


<a id="F019"></a>

### 图 019 · 两比特规范测量

**Placed near:** p.33 S165

**Source:** p.33 F019 / C019

![图 019 · 两比特规范测量](assets/F019.png)

<a id="C019"></a>

**Original caption:** FIG. 19 (From Ref. (AC07)) Circuits for measuring the gauge operators and hence performing error correction for subsystem codes. Subfigure a) measures, fault-tolerantly, the operator Xj,kXj+1,k with only one ancilla. Subfigure b) measures Zk,j Zk,j+1. The results of these two qubit parity checks can be used to calculate the parity of the higher dimensional stabilizer operators of the code.

**中文图注:** 图19（来自AC07）：子系统码的规范算符测量。a用一个辅助比特容错测量Xⱼ,ₖXⱼ₊₁,ₖ；b测量Zₖ,ⱼZₖ,ⱼ₊₁。两比特奇偶结果可推算更高权重的稳定子奇偶。

**Reading note:** “高维”在原图注中指较大支撑权重；规范测量顺序及高距离时的重复仍需设计。


<a id="S166"></a>

**Source:** p.33 S166 · [原页](assets/pages/p33.jpg)

**Original:** A second benefit to utilizing subsystem codes is the ability to construct fault-tolerant circuits to perform dynamical code switching. Dynamical code switching is a technique that could be utilized when noise sources are highly biased. In many systems the physical mechanisms which lead to errors are not symmetric in X and Z. For example, simple Markovian dephasing introduces only Z errors into the system and in all circumstances is the more dominant error channel.

**中文:** 子系统码的另一优点是可构造容错的动态码切换。许多系统中X与Z噪声并不对称，因而可利用噪声偏置；例如理想Markov退相位只产生Z错误，某些平台中它可能更强。

**解读（阅读者补充）:** 原文说退相位“在所有情形都更占主导”过强；真实主导信道必须由平台测量确定，此处按噪声偏置例子理解。


<a id="S167"></a>

**Source:** p.33 S167 · [原页](assets/pages/p33.jpg)

**Original:** One technique is to use concatenation in a clever way. The QEC codes we have largely examined in this review are symmetric in the X and Z sector. The 5-, 7- and 9- qubit codes correct for one X error and one Z error. Aliferis and Preskill considered a concatenated code, where the lower level code is a simple n qubit repetition code [Section IV] that only corrected for Z errors (AP08). By utilizing this lower level code, they symmeterize the Z and X noise (the size of the n qubit code is determined by the level of asymmetry in the physical noise). The 11 It should be noted that for higher distance BS codes, specifically for d≥ 5, multiple measurements for each syndrome are required to ensure fault-tolerance subsequent levels are standard QEC codes, but it now operates at the next encoded level which will operate with symmetrical rates for logical X and Z errors. By utilising the simpler n-qubit repetition code at the lower level, qubit resources are reduced, compared to using a symmetric code at every level. This work was extended and adapted to a realistic model in superconducting systems (ABD+09).

**中文:** 一种方法是巧用级联。前述五、七、九比特码大体对称地处理X与Z。Aliferis和Preskill（AP08）在底层用仅纠正Z的n比特重复码，n由物理噪声不对称程度决定，使有效逻辑X和Z错误率接近；上层再使用标准量子码。相比每层都用对称码，这能减少资源。随后该思路被扩展到更现实的超导噪声模型（ABD+09）。

**解读（阅读者补充）:** 只纠正Z的重复码是在X基编码，和前面只纠正X的三比特码相差整体基变换；保护轴需明确。五比特码通常只保证任意单物理比特错误，不保证不同位置一X一Z均可纠正。


<a id="S168"></a>

**Source:** p.33 S168 · [原页](assets/pages/p33.jpg)

**Original:** Asymmetric coding may also be required if the noise acting on a quantum computer changes over the course of its operation. In this case it may be require to switch from a symmetric code to a asymmetric code, dynamically. Naively, this can be done be simply decoding all qubits and then re-encoding them with the new code. However, this procedure would not be fault-tolerant, as any error that occurs to the system when it is decoded will propagate through to the new encoded state. A second technique would be to encode the system with an asymmetric code at the next level of concatenation and then decode the lower level. However, when utilizing the BS codes, we can perform this code switching in a different way. As noted before, the C(n1, n2) code corrects for⌊n1−1 2 ⌋ X errors and⌊n1−1 2 ⌋ Z errors. The ability to convert between two codes,C(n1, n2) andC(n′ 1, n′ 2), in a fault-tolerant manner would allow for us to dynamically change the strength (or asymmetry) of the error correction whenever noise rates fluctuate in the computer. It was shown in Ref. (SEDH08) how such switching can be achieved, allowing for the fault-tolerant conversion between arbitrary sized QEC codes.

**中文:** 如果噪声在计算中随时间变化，也可能需要动态切换对称或非对称编码。直接全部解码后再编码不是容错的，因为暴露的未知逻辑态一旦出错，就会传播到新编码中；另一种方法是在更高一级先编码，再解码底层。BS码还能通过结构变化，在 $\mathcal C(n_1,n_2)$ 与 $\mathcal C(n'_1,n'_2)$ 之间容错切换，随噪声变化调整保护强度或不对称性。SEDH08给出了这种转换方法。

**解读（阅读者补充）:** 原文此段把两类纠错数都写成⌊(n₁−1)/2⌋，与p.31定义不一致；应分别由两个方向决定。这里只翻译其切换思想，明确指出下标笔误。


<a id="S169"></a>

**Source:** p.33 S169 · [原页](assets/pages/p33.jpg)

**Original:** B. Topological codes A conceptually similar (but technically distinct) coding technique to the Bacon-Shor subsystem codes is the idea of topological error correction, first introduced with the Toric code of Kitaev in 1997 (Kit97). Topological coding is similar to subsystem codes in that the code structure is defined on a lattice (which, in general, can be of dimension≥ 2) and the scaling of the code to correct more errors is conceptually straightforward. However, in topological coding schemes the protection afforded to logical information relies on the unlikely application of error chains which define non-trivial topological paths over the code surface.

**中文:** B. 拓扑码。与BS码在概念上相似但技术上不同，拓扑纠错最早以Kitaev的环面码引入（Kit97）。它也在二维或更高维格子上定义，扩大码以增强保护很直观。逻辑保护来自一个事实：形成穿越码面、具有非平凡拓扑的错误链，相对罕见。

**解读（阅读者补充）:** 真正的区别是逻辑等价类由链的拓扑决定；“放在格子上”本身并不意味着拓扑保护。


<a id="S170"></a>

**Source:** p.33 S170 · [原页](assets/pages/p33.jpg)

**Original:** Topological error correction is a complicated area of QEC and fault-tolerance and any attempt to fairly summarize the field is not possible within this review. In brief, there are two ways of approaching these schemes. The first is simply to treat topological codes as a class of stabilizer codes over a qubit system. This approach is more amenable to current information technologies and is being adapted to methods in cluster state computing (RHG07; FG09), optics (DFS +09; DMN11), iontraps (SJ09) and superconducting systems (IFI+02). The

**中文:** 拓扑纠错内容复杂，这里不能全面概述。大体有两种路线：第一，把拓扑码作为物理量子比特上的稳定子码，主动执行检查；这更贴近现有技术，已被用于簇态计算（RHG07; FG09）、光学（DFS+09; DMN11）、离子阱（SJ09）和超导方案（IFI+02）。第二种路线见下页。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S171"></a>

**Source:** p.34 S171 · [原页](assets/pages/p34.jpg)

**Original:** second approach is to construct a physical Hamiltonian model based on the structure of the topological code or choose systems which appear to exhibit topological order. This leads to the more complicated field on anyonic quantum computation (Kit97). For example, the coding structure of the Toric code (Kit97) can be treated as a physical Hamiltonian system, with the ground state corresponding to the logical states of the code (in the case of the Torus it is a 4-fold degenerate ground state corresponding to two encoded qubits). Excitations from the ground state of this Hamiltonian correspond to the creation of anyonic quasi-particles and are energetically unfavourable (since their physical Hamiltonian symmetries reflect the coding structure imposed).

**中文:** 第二种路线是按拓扑码结构构造物理哈密顿量，或使用表现出拓扑序的材料，进入任意子量子计算（Kit97）。例如把环面码看作哈密顿量系统，其基态对应逻辑空间；环面上四重简并基态编码两个逻辑比特。离开基态的激发对应任意子准粒子，需付出能量，因此受到能隙抑制。

**解读（阅读者补充）:** 主动表面码不需要真实材料中的任意子；用门与测量维护同样的代数结构即可。


<a id="S172"></a>

**Source:** p.34 S172 · [原页](assets/pages/p34.jpg)

**Original:** This and other models of anyonic computation utilise quasi-particles that exhibit fractional quantum statistics (they acquire fractional phase shifts when their positions are exchanged twice with other anyons, in contrast to Bosons or Fermions which always acquire ±1 phase shifts). The unique properties of anyonic systems therefore allow for natural, robust, error protection. However, the major issue with this model is that it relies on quasi-particle excitations that do not, in general, arise naturally. Although certain physical systems have been shown to exhibit anyonic properties, most notably in the fractional quantum hall effect (NSS +08). However, it is a daunting task to both manufacture a reliable anyonic system and to reliably design and construct a large scale computing system. Note: Recently it has been shown that anyonic models based on the 2D codes illustrated in this section do not exhibit self-correcting properties (KC08; BT09). Higher dimensional topological coding models, currently a minimum of 4D, are actually required to implement self-correcting quantum memories (AHHH10).

**中文:** 此类任意子方案利用分数量子统计的准粒子，交换或绕行时产生不同于普通玻色子、费米子的变换，从而提供天然鲁棒性。但所需准粒子通常并非容易获得；虽然分数量子霍尔等系统显示任意子性质（NSS+08），制造可靠任意子系统并扩展为大规模计算机仍很困难。原文还指出，所讨论的二维局域稳定子模型不具有自纠错量子存储性质（KC08; BT09），而当时已知相关自纠错模型需要更高维，例如四维模型（AHHH10）。

**解读（阅读者补充）:** “至少4D”不可脱离具体假设当作所有量子存储模型的普适定理；二维能隙也不自动带来热噪声下随尺寸增长的量子存储寿命。


<a id="S173"></a>

**Source:** p.34 S173 · [原页](assets/pages/p34.jpg)

**Original:** As there are several extremely good discussions of both anyonic (NSS+08) and non-anyonic topological computing (DKLP02; FSG09; FG09), we will not review any of the anyonic methods for topological computing and simply provide a brief example of one topological coding scheme, namely the surface code (BK01; DKLP02; FSG09). The surface code for QEC is a desirable error correction model for several reasons. As it is defined over a 2-dimensional lattice of qubits it can be implemented on architectures that only allow for the coupling of nearest neighbour qubits (rather than the arbitrary long distance coupling of qubits in separate regions of the computer). The surface code also exhibits one of the highest fault-tolerant thresholds of any QEC scheme, recent simulations estimate a threshold approaching 1% (RHG07; WFSH10). Finally, the surface code has been analysed with respect to loss errors, showing a high tolerance when such errors are heralded (SBD09). This subfield of error correction has been heavily researched in recent years. Methods in statistical physics are now routinely utilised to help calculate fault-tolerant thresholds (BMD08; KBMD09; BAO +12; ABKMD12), more advanced coding models and methods for computing with these models are under investigation (BMD07b; BMD07a; KBAMD10; Bom11; Fow12). This section will present a basic introduction, hopefully readers will feel more comfortable studying these advanced techniques afterwards.

**中文:** 已有良好的任意子（NSS+08）和非任意子拓扑计算综述（DKLP02; FSG09; FG09），这里仅介绍表面码（BK01; DKLP02; FSG09）。它定义在二维格子上，适合只允许最近邻耦合的体系结构；原文所述模拟显示，其容错阈值接近1%（RHG07; WFSH10）。对预告丢失的容忍度也较高（SBD09）。统计物理方法被用于计算阈值（BMD08; KBMD09; BAO+12; ABKMD12），并发展出更高级的拓扑编码与计算方法（BMD07b; BMD07a; KBAMD10; Bom11; Fow12）。以下只做基础介绍。

**解读（阅读者补充）:** 约1%是特定电路、噪声、调度和译码假设下的数量级；不能与表VIII中理想门下18%的码容量阈值直接比较。


<a id="S174"></a>

**Source:** p.34 S174 · [原页](assets/pages/p34.jpg)

**Original:** The surface code, as with subsystem codes, is a stabilizer code defined over a 2-dimensional qubit lattice, as Fig. 20 illustrates. We identify each edge of the 2D lattice with a physical qubit. The stabilizer set consists of two types of operators. The first is the set of Z⊗4 operators which circle every lattice face (or plaquette). The second is the set of X⊗4 operators which encircle every vertex of the lattice. The stabilizer set is consequently generated by the operators, Ap = ⨂ j∈b(p) Zj, B v = ⨂ j∈s(v) Xj, (94) where b(p) is the four qubits surrounding a plaquette and s(v) is the four qubits surrounding each vertex in the lattice and identity operators on the other qubits are implied. First note that all of these operators commute as any plaquette and vertex stabilizer will share either zero or two qubits. If the lattice is not periodic in either dimension, this stabilizer set completely specifies one unique state, i.e. for a N×N lattice there are 2N2 qubits and 2 N2 stabilizer generators. Hence this stabilizer set defines a unique multi-qubit entangled state which is generally referred to as a “clean” surface. Detailing exactly how this surface can be utilized to perform robust quantum computation is far outside the scope of this review and there are several papers to which such a discussion can be referred (RH07; RHG07; FSG09; FG09). Instead, we can quite adequately show how robust error correction is possible by simply examining how a “clean” surface can be maintained in the presence of errors. The X and Z stabilizer sets, Ap and Bv define two equivalent 2D lattices which are interlaced, as Fig. 21, illustrates. If the total 2D lattice is shifted along the diagonal by half a cell then the operators Bv are now arranged around a plaquette and the operators Ap are arranged around a lattice vertex. Since protection against X errors are achieved by detecting eigenvalue flips of Z stabilizers and visa-versa, these two interlaced lattices correspond to error correction against X and Z errors respectively. Therefore we can quite happily restrict our discussion to one possible error channel, for example correcting X errors (since the correction for Z errors proceeds identically when considering the stabilizers Bv instead of Ap).

**中文:** 表面码同样是二维格子上的稳定子码（图20）。每条边放一个物理比特，检查分两类：每个面周围四条边上的Z乘积，以及每个顶点相连四条边上的X乘积，
$$A_p=\bigotimes_{j\in b(p)}Z_j,\qquad B_v=\bigotimes_{j\in s(v)}X_j.\tag{94}$$
其他比特隐含单位算符。面与星检查共享0或2个比特，因此对易。原文以不编码逻辑信息的“干净表面”为教学起点，称所有检查共同指定唯一纠缠态，并用N×N格子的比特数、检查数均为2N²说明。这里不讨论如何在表面上进行完整计算，而先说明如何在噪声下维护检查。图21中两套格子互为原格与对偶格：沿对角线平移半格，可把顶点检查视为对偶格面检查。Z检查检出X，X检查检出Z，因此只需讲X纠错，Z部分对偶成立。

**解读（阅读者补充）:** “非周期边界就唯一态”并非一般成立；独立检查数、粗糙/光滑边界、洞和全局约束决定逻辑数。周期环面还存在检查乘积约束。本文的2N²计数是示意性简化，不应作通用参数公式。


<a id="F020"></a>

### 图 020 · 表面码面与星检查

**Placed near:** p.34 S174

**Source:** p.35 F020 / C020

![图 020 · 表面码面与星检查](assets/F020.png)

<a id="C020"></a>

**Original caption:** FIG. 20 General structure of the surface code. The edges of the lattice correspond to physical qubits. The four qubits surrounding each face (or plaquette) are +1 eigenstates of the operators Ap while the four qubits surrounding each vertex are +1 eigenstates of the operators Bv. If all eigenstate conditions are met, a unique multi-qubit state is defined as a “clean” surface.

**中文图注:** 图20：表面码结构。边对应物理比特；每个面周围四比特满足Aₚ=+1，每个顶点周围四比特满足Bᵥ=+1。原图注把满足全部检查的示例称为唯一的“干净表面”态。

**Reading note:** 是否唯一依边界和独立检查数而定；实际存储码有逻辑简并空间。


<a id="F021"></a>

### 图 021 · 原格与对偶格

**Placed near:** p.34 S174

**Source:** p.36 F021 / C021

![图 021 · 原格与对偶格](assets/F021.png)

<a id="C021"></a>

**Original caption:** FIG. 21 The surface code imbeds two self similar lattices that are interlaced, generally referred to as the primal and dual lattice. Subfigure a) illustrates one lattice where plaquettes are defined with the stabilizers Ap. Subfigure b) illustrates the dual structure where plaquettes are now defined by the stabilizer set Bv. The two lattice structures are interlaced and are related by shifting along the diagonal by half a lattice cell. Each of these equivalent lattices are independently responsible for X and Z error correction.

**中文图注:** 图21：表面码嵌入两套交错、自相似的格子，称原格与对偶格。a以Aₚ为面检查；b中Bᵥ成为对偶格的面检查。两套格子相差沿对角线半格平移，分别负责X与Z纠错。

**Reading note:** 这是X/Z对偶，不是两组完全独立的物理量子比特。


<a id="S175"></a>

**Source:** p.34 S175 · [原页](assets/pages/p34.jpg)

**Original:** Fig 22a. illustrates the effect a single X error has on a pair of adjacent plaquettes. Since X and Z anticommute, a single bit-flip error on one qubit in the surface will flip the eigenvalue of the Z⊗4 stabilizers on the two plaquettes adjacent to the respective qubit. As single

**中文:** 图22a展示单个X对相邻两面的作用。由于X和Z反对易，一条边上的X会使两侧面检查的本征值翻转。接下来把这一点推广到错误链。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="F022"></a>

### 图 022 · 综合征只显示错误链端点

**Placed near:** p.34 S175

**Source:** p.36 F022 / C022

![图 022 · 综合征只显示错误链端点](assets/F022.png)

<a id="C022"></a>

**Original caption:** FIG. 22 Examples of error chains and their effect on the eigenvalues for each plaquette stabilizer. Subfigure a). A single X error causes the parity of two adjacent cells to flip. Subfigures b) and c). Longer chains of errors only cause the end cells to flip eigenvalue as each intermediate cell will have two X errors and hence the eigenvalue for the stabilizer will flip twice.

**中文图注:** 图22：错误链对面检查本征值的影响。a中一个X翻转相邻两面的奇偶；b、c中长链只使端点变号，因为中间面有两个X，本征值翻转两次。

**Reading note:** 图中红色或变号的检查是缺陷/探测事件；真实错误路径一般不能直接由端点唯一确定。


<a id="S176"></a>

**Source:** p.35 S176 · [原页](assets/pages/p35.jpg)

**Original:** qubit errors act to flip the eigenvalue of adjacent plaquette stabilizers we examine how chains of errors affect the surface. Figs 22b. and Fig. 22c. examine two longer chains of errors. As you can see, if multiple errors occur, only the eigenvalues of the stabilizers associated with the ends of the error chains flip. Each plaquette along the chain will always have twoX errors occurring on different boundaries and consequently the eigenvalue of the Z⊗4 stabilizer around these plaquettes will flip twice.

**中文:** 单比特错误翻转相邻面检查；对图22b、22c中的长错误链，只有两个端点的检查变号。沿链内部的每个面都遇到两个X，因而本征值翻转两次，恢复原号。

**解读（阅读者补充）:** 综合征只指出端点，不指出链的完整路径。这种信息不完备由错误等价类和译码来解决。


<a id="S177"></a>

**Source:** p.35 S177 · [原页](assets/pages/p35.jpg)

**Original:** If we now consider an additional ancilla qubit which sits in the center of each plaquette and can couple to the four surrounding qubits, we can check the parity by running the simple circuit shown in Fig 23. If we assume that we initially prepare a perfect “clean” surface we then, at some later time, check the parity of every plaquette over the surface. If X errors have occurred on a certain subset of qubits, the parity associated with the endpoints of error chains will have flipped. We now take this 2-dimensional classical data tree of eigenvalue flips and pair them up into the most likely set of error chains. Since it is assumed that the probability of error on any individual qubit is low, the most likely set of errors which reflects the eigenvalue changes observed is the minimum weight set (i.e. connect up all plaquettes where eigenvalues have changed into pairs such that the total length of all connections is minimized). This classical data processing is quite common in computer science and minimum weight matching algorithms such as the Blossom package (CR99; Kol09) have a running time polynomial in the total number of data points in the classical set. Once this minimal matching is achieved, we can identify the likely error chains corresponding to the end points and correction can be applied accordingly.

**中文:** 在每个面中心加入一个辅助比特，与周围四个数据比特耦合，便可用图23测量奇偶。假定最初准备了理想干净表面，稍后测量全部面检查；某些边出现X时，错误链端点对应检查翻转。把这些二维经典数据中的端点配对，寻找最可能的错误链。在独立且相同低错误率的简化模型下，可用总长度最短的配对，即最小权重匹配。Blossom等算法（CR99; Kol09）的时间复杂度随数据规模多项式增长；匹配后沿相应候选链执行恢复。

**解读（阅读者补充）:** 精确最大似然应比较逻辑等价类的总概率，而不只是最短单路径；有测量噪声时还需时间方向，形成时空译码图。纠正不必重建真实链，只要残余为稳定子即可。


<a id="F023"></a>

### 图 023 · 表面码四体检查电路

**Placed near:** p.35 S177

**Source:** p.37 F023 / C023

![图 023 · 表面码四体检查电路](assets/F023.png)

<a id="C023"></a>

**Original caption:** FIG. 23 Subfigure a). Lattice structure to check the parity of a surface plaquette. An additional ancilla qubit is coupled to the four neighboring qubits that comprise each plaquette. Subfigure b). Quantum circuit to check the parity of the Z⊗4 stabilizer for each surface plaquette.

**中文图注:** 图23：a在每个面加入一个与四个邻近数据比特耦合的辅助比特；b用该辅助比特测量每个面上的Z⊗⁴奇偶。

**Reading note:** 实际硬件通常将受控多体作用分解成四个两比特门，并安排方向和次序限制钩形错误；本图是概念电路。


<a id="S178"></a>

**Source:** p.35 S178 · [原页](assets/pages/p35.jpg)

**Original:** The failure of this code is therefore dictated by error chains that cannot be detected through changes in plaquette eigenvalues. If you examine Fig 24, we consider an error chain that connects one edge of the surface lattice to another. In this case every plaquette has two associated qubits that have experienced a bit flip and no eigenvalues in the surface have changed. Since we have assumed that we are only wishing to maintain a “clean” surface, these error chains have no effect, but when one considers the case of storing information in the lattice, these types of error chains correspond to logical errors on the qubit (BK98; FSG09). Hence undetectable errors are chains which connect boundaries of the surface to other boundaries (in the case of information processing, qubits are artificial boundaries within the larger lattice surface). It should be stressed that this is a simplified description of the full protocol, but it does encapsulate the basic idea. The important thing to realize is that the failure rate of the error correction procedure is suppressed, exponentially with the size of the lattice. If we consider an error model where each qubit experiences a bit flip, independently, with probability p, then an error chain of one occurs with probability p, error chains of weight two occur with probability O(p2), chains of three O(p3) etc. If we have an N× N lattice and we extend the surface by one plaquette in each dimension, then the probability of having an error chain connecting two boundaries will drop by a factor of p (one extra qubit has to experience an error)12. Extending an N×N lattice by one plaquette in each dimension requires O(N) extra qubits, hence this type of error correcting code suppresses the probability of having undetectable errors exponentially with a qubit resource cost which grows linearly.

**中文:** 码失败与检查不可见的非平凡链有关。图24的跨边界错误链在每个相关面上贡献两个X，因此不改变面检查。对没有存储逻辑信息的“干净表面”示例，这可能只是保持该态不变的算符；一旦用边界或洞编码信息，同类链就可能成为逻辑错误（BK98; FSG09）。这只是完整协议的简化，但体现了随线性尺寸增大抑制逻辑错误的思想。若各比特独立以概率p发生X，固定权重为1、2、3的链概率分别为p、$O(p^2)$、$O(p^3)$。将N×N表面每方向扩大一格，最短跨界链需多一条边，其概率大致再乘p；新增比特为O(N)。脚注12：并非严格乘p，因为新增路径的组合数也要计算。

**解读（阅读者补充）:** 逻辑失败也可能由实际错误与译码恢复链合起来形成非平凡链，并非必须实际错误本身已跨越全码。码距d下主导失败通常从⌈d/2⌉个独立错误开始，而不是d个。


<a id="F024"></a>

### 图 024 · 不可见链与逻辑错误

**Placed near:** p.35 S178

**Source:** p.37 F024 / C024

![图 024 · 不可见链与逻辑错误](assets/F024.png)

<a id="C024"></a>

**Original caption:** FIG. 24 Example of a chain of errors which do not cause any eigenvalue changes in the surface. If errors connect boundaries to other boundaries, the error correction protocol will not detect them. In the case of a “clean” surface, these error chains are invariants of the surface code. When computation is considered, qubit information are artificial boundaries within the surface. Hence if error chains connect these information qubits to other boundaries, logical errors occur.

**中文图注:** 图24：某些错误链不改变任何面检查本征值。跨越相关边界的链不能由这些局部检查检出。对于原文无逻辑信息的“干净表面”可能是保持态不变的操作；用洞或边界存储逻辑信息时，连接相关边界的非平凡链可造成逻辑错误。

**Reading note:** 需要区分可收缩闭环、稳定子与非平凡逻辑链。译码恢复加上实际错误也可能组成这种链。


<a id="S179"></a>

**Source:** p.35 S179 · [原页](assets/pages/p35.jpg)

**Original:** As we showed in Section X, standard concatenated coding techniques allow for a error rate suppression which scales with the concatenation level as a double exponential while the resource increase scales exponentially. For the surface code, the error rate suppression scales exponentially while the resource increase scales linearly. While these scaling relations might be mathematically equivalent, the surface code offers much more flexibility at the architectural level. Being able to increase the error protection in the computer with only a linear change in the number of physical qubits is far more beneficial than using an exponential increase in resources when utilizing 12 The reduction is not exactly p as there is a combinatorial factor that accounts for all the possible extra error chains that are now possible.

**中文:** 第X节中级联码的错误率随级联层数双指数下降，资源随层数指数增长。表面码则可通过逐步增加格子尺寸来指数压低错误率，且每次扩边的资源增量线性增长。即使这些标度在换参数后可作数学比较，表面码在体系结构上更灵活：可以逐渐增加保护，而不必一次增加整个级联层。

**解读（阅读者补充）:** 必须区分总资源与增量：表面码单逻辑块总数据/辅助资源为O(d²)，距离增加一单位的增量为O(d)。不能把总开销写成对距离线性。


<a id="S180"></a>

**Source:** p.36 S180 · [原页](assets/pages/p36.jpg)

**Original:** concatenated correction. Specifically, consider the case where a error protected computer is operating at a logical error rate which is just above what is required for an algorithm. If concatenated error correction is employed, then adding another later of correction will not only increase the number of qubits by an exponential amount, but it will also drop the effective logical error rate far below what is actually required. In contrast, if surface codes are employed, we increase the qubit resources by a linear factor and drop the logical error rate sufficiently for successful application of the algorithm.

**中文:** 具体说，若当前逻辑错误率只略高于算法要求，级联码再添一层会大幅增加资源，并可能把错误率压到远低于所需；表面码可以较细粒度扩展，仅增加足以达到目标的资源。

**解读（阅读者补充）:** 固定每层7比特码再添一层，数据比特数乘7；所谓“指数增加”是相对于总层数g，而不是说单次加层带来的倍率本身随g指数增加。


<a id="S181"></a>

**Source:** p.36 S181 · [原页](assets/pages/p36.jpg)

**Original:** We now leave the discussion regarding topological correction models. We emphasize again that this was a very broad overview of the general concept of topological codes. There are many details and subtleties that we have deliberately left out of this discussion and we urge the reader, if interested, to refer to the referenced articles for a more thorough treatment of this topic.

**中文:** 拓扑纠错讨论到此为止。这只是非常概括的概念介绍，省略了许多重要细节与微妙之处；有兴趣者应进一步阅读引文。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


## XV. 结论与展望


<a id="S182"></a>

**Source:** p.36 S182 · [原页](assets/pages/p36.jpg)

**Original:** XV. CONCLUSIONS AND FUTURE OUTLOOK This review has hopefully provided a basic introduction to some of the most important theoretical aspects of QEC and fault-tolerant quantum computation. The ultimate goal of this discussion was not to provide a rigorous theoretical framework for QEC and fault-tolerance, but instead attempted to illustrate most of the important rules, results and techniques that have evolved out of this field. Hopefully this introduction will serve as a starting point for individuals introducing themselves to this topic. For those wishing to continue research into the QEC field, we highly recommend consulting the papers referenced throughout this review and especially

**中文:** XV. 结论与展望。本文希望对量子纠错和容错计算的重要理论内容提供基础入门。目标不是建立严格完整的理论框架，而是借助实例说明关键规则、结果与技术，作为初学者进入领域的起点。继续研究时，应查阅本文引文，尤其……

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S183"></a>

**Source:** p.37 S183 · [原页](assets/pages/p37.jpg)

**Original:** Refs. (Got97; NC00; Got02; KLA +02; Ste01; Got09) which provide a more mathematically rigorous review of QEC and fault-tolerance.

**中文:** ……Got97、NC00、Got02、KLA+02、Ste01及Got09，它们对量子纠错与容错提供更严格的数学论述。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S184"></a>

**Source:** p.37 S184 · [原页](assets/pages/p37.jpg)

**Original:** We not only covered the basic aspects of QEC through specific examples, but also we have briefly discussed how physical errors influence quantum computation and how these processes are interpreted within the context of QEC. One of the more important aspects of this review is the discussion related to the stabilizer formalism, circuit synthesis and fault-tolerant circuit construction. Stabilizers are arguably the most useful theoretical formalism in QEC as once it is sufficiently understood, most of the important properties of error correcting codes can be investigated and understood largely by inspection.

**中文:** 本文通过实例介绍基础纠错，也简要讨论物理错误如何影响计算，以及如何在纠错框架中理解这些过程。稳定子形式、电路合成和容错构造是重要重点。充分理解稳定子后，很多纠错码的重要性质可直接从结构中检查出来，因此它是最有用的理论工具之一。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S185"></a>

**Source:** p.37 S185 · [原页](assets/pages/p37.jpg)

**Original:** The study of QEC and fault-tolerance is still and active area of QIP research. Although the library of quantum codes and error correction techniques are vast there is still a significant disconnect between the abstract framework of quantum coding and the more physically realistic implementation of error correction for large-scale quantum information processing.

**中文:** 量子纠错与容错仍是活跃的量子信息研究方向。尽管编码和技术已经非常丰富，抽象编码框架与面向大规模量子信息处理的物理实现之间，仍存在明显距离。

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S186"></a>

**Source:** p.37 S186 · [原页](assets/pages/p37.jpg)

**Original:** There are several future possibilities for the direction of quantum information processing. Even with the development of many of these advanced techniques, the physical construction and accuracy of current qubit fabrication is still insufficient to obtain any benefit from QEC. Many in the field now acknowledge that the future development of quantum computation will most likely split into two broad categories. The first is arguably the more physically realistic, namely small qubit applications in quantum simulation. Beyond these smaller qubit applications, we move to truly large scale quantum computation, i.e. implementing large algorithms such as Shor on qubit arrays well beyond 1000 physical qubits. This would undoubtably require active techniques in error correction. Future work needs to focus on adapting the many codes and fault-tolerant techniques to the architectural level. As we noted in section X.D, the implementation of QEC at the design level largely influences the fault-tolerant threshold exhibited by the code itself. Being able to efficiently incorporate both the actual quantum code and the error correction procedures at the physical level is extremely important when developing an experimentally viable, large-scale quantum computer.

**中文:** 量子信息处理未来可能有多条路线。原文认为，当时器件制造和控制精度还不足以从量子纠错中获益，研究可能分成两大类：较小规模的量子模拟应用，以及真正大规模的量子计算，例如在远超1000个物理比特的阵列上运行Shor等算法，后者无疑需要主动纠错。未来应重点把编码与容错技术适配到实际体系结构。正如第X.D节指出的，设计层实现会显著影响阈值；高效结合编码、恢复电路和底层硬件，是实现可实验建造的大规模计算机的关键。

**解读（阅读者补充）:** “还不足以获益”是历史判断，不能沿用为当前事实。后续表面码实验已经展示特定量子存储任务中超越组成物理比特的表现；这仍不等于完整通用计算机已实现。


<a id="S187"></a>

**Source:** p.37 S187 · [原页](assets/pages/p37.jpg)

**Original:** There are many differing opinions within the quantum computing community as to the future prospects for quantum information processing. Many remain pessimistic regarding the development of a million qubit device and instead look towards quantum simulation in the absence of active error correction as the realistic goal of quantum information. However, in the past few years, the theoretical advances in error correction and the fantastic speed in the experimental development of few qubit devices continues to offer hope for the near-term construction of a large scale computer, incorporating many of the ideas presented within this review. While we could never foresee the possible successes or failures in quantum information science, we remain hopeful that a large scale quantum computer is still a goal worth pursuing.

**中文:** 学界对前景有不同观点：有人对百万比特器件仍悲观，更看好无需主动纠错的量子模拟。但纠错理论和少比特实验的快速发展，持续给采用本文这些思想建造大规模计算机带来希望。虽然无法预言量子信息科学的成功与失败，作者仍认为大规模量子计算机值得追求。

**解读（阅读者补充）:** 阅读综述结尾时应区分价值判断、当时的硬件观察和已证明的理论命题。


## XVI. 致谢 Acknowledgments


<a id="S188"></a>

**Source:** p.37 S188 · [原页](assets/pages/p37.jpg)

**Original:** XVI. ACKNOWLEDGMENTS The authors wish to thank A. M. Stephens, R. Van Meter, A.G. Fowler, L.C.L. Hollenberg, A. D. Greentree

**中文:** XVI. 致谢。作者感谢A. M. Stephens、R. Van Meter、A. G. Fowler、L. C. L. Hollenberg及A. D. Greentree……

**解读（阅读者补充）:** 本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。


<a id="S189"></a>

**Source:** p.38 S189 · [原页](assets/pages/p38.jpg)

**Original:** for helpful comments and acknowledge the support of MEXT, JST and FIRST projects.

**中文:** ……提出的有益意见，并感谢MEXT、JST和FIRST项目的支持。

**解读（阅读者补充）:** 正文结束。下接原文全部参考文献，按原始条目保留作者、出版信息和引文键；精选后续阅读另列并说明与本文的联系。


## 原参考文献 References

全部157条按原稿保留；中文对应题名，姓名、刊名、卷页以英文为准。原书目部分出版信息可能有误，不在这里静默更改；独立核实的精选工作见analysis.md。

<a id="R001"></a>

**Source:** p.38 R001

**Original:** [ABD+09] P. Aliferis, F. Brito, D.P. DiVincenzo, J. Preskill, M. Steffen, and B.M. Terhal. Fault-Tolerant Computing With Biased-Noise Superconducting Qubits. New. J. Phys., 11:013061, 2009.

**中文:** [ABD+09] 使用偏置噪声超导量子比特的容错计算。作者及出版信息见对应英文条目。

<a id="R002"></a>

**Source:** p.38 R002

**Original:** [ABKMD12] R.S. Andrist, H. Bombin, H.G. Katzgraber, and M.A. Martin-Delgato. Optimal error correction in topological subsystem codes. Phys. Rev. A. , 85:050302(R), 2012.

**中文:** [ABKMD12] 拓扑子系统码中的最优纠错。作者及出版信息见对应英文条目。

<a id="R003"></a>

**Source:** p.38 R003

**Original:** [ABO97] D. Aharonov and M. Ben-Or. Fault-tolerant Quantum Computation with constant error. Proceedings of 29th Annual ACM Symposium on Theory of Computing , page 46, 1997.

**中文:** [ABO97] 具有恒定错误率的容错量子计算。作者及出版信息见对应英文条目。

<a id="R004"></a>

**Source:** p.38 R004

**Original:** [ABO08] D. Aharonov and M. Ben-Or. Fault-tolerant Quantum Computation with constant error rate.SIAM J. Comput.,, 38:1207–1282, 2008.

**中文:** [ABO08] 具有恒定错误率的容错量子计算。作者及出版信息见对应英文条目。

<a id="R005"></a>

**Source:** p.38 R005

**Original:** [AC07] P. Aliferis and A.W. Cross. Subsystem fault tolerance with the Bacon-Shor code. Phys. Rev. Lett. , 98:220502, 2007.

**中文:** [AC07] Bacon–Shor码的子系统容错。作者及出版信息见对应英文条目。

<a id="R006"></a>

**Source:** p.38 R006

**Original:** [AG04] S. Aaronson and D. Gottesman. Improved Simulation of Stabilizer Circuits. Phys. Rev. A. , 70:052328, 2004.

**中文:** [AG04] 改进的稳定子电路模拟。作者及出版信息见对应英文条目。

<a id="R007"></a>

**Source:** p.38 R007

**Original:** [AGP08] P. Aliferis, D. Gottesman, and J. Preskill. Accuracy threshold for Quantum Computation. Quant. Inf. Proc. , 8:181–244, 2008.

**中文:** [AGP08] 量子计算的精度阈值。作者及出版信息见对应英文条目。

<a id="R008"></a>

**Source:** p.38 R008

**Original:** [AHHH10] R. Alicki, M. Horodecki, P. Horodecki, and R. Horodecki. On thermal Stability of topological qubit in Kitaev’s 4D Model. Open Syst. Inf. Dyn. , 17:1, 2010.

**中文:** [AHHH10] Kitaev四维模型中拓扑量子比特的热稳定性。作者及出版信息见对应英文条目。

<a id="R009"></a>

**Source:** p.38 R009

**Original:** [AJW+01] A. Aassime, G. Johansson, G. Wendin, R.J. Schoelkopf, and P. Delsing. Radio-Frequency Single- Electron Transistor as Readout Device for Qubits: Charge Sensitivity and Backaction. Phys. Rev. Lett. , 86:3376, 2001.

**中文:** [AJW+01] 作为量子比特读出器件的射频单电子晶体管：电荷灵敏度与反作用。作者及出版信息见对应英文条目。

<a id="R010"></a>

**Source:** p.38 R010

**Original:** [Ali07] P. Aliferis. PhD Thesis (Caltech), 2007.

**中文:** [Ali07] 博士论文，加州理工学院，2007年（原条目未列题名）。作者及出版信息见对应英文条目。

<a id="R011"></a>

**Source:** p.38 R011

**Original:** [ALKH02] D. Ahn, J. Lee, M.S. Kim, and S.W. Hwang. Self- Consistent non-Markovian theory of a quantum-state evolution for quantum-information-processing. Phys. Rev. A., 66:012302, 2002.

**中文:** [ALKH02] 量子信息处理中量子态演化的自洽非Markov理论。作者及出版信息见对应英文条目。

<a id="R012"></a>

**Source:** p.38 R012

**Original:** [AP08] P. Aliferis and J. Preskill. Fault-Tolerant quantum computation against biased noise. Phys. Rev. A. , 78:052331, 2008.

**中文:** [AP08] 对抗偏置噪声的容错量子计算。作者及出版信息见对应英文条目。

<a id="R013"></a>

**Source:** p.38 R013

**Original:** [APN+05] O. Astafiev, Yu. A. Pashkin, Y. Nakamura, T. Yamamoto, and J.S. Tsai. Quantum Noise in the Josephson Charge Qubit. Phys. Rev. Lett., 93:267007, 2005.

**中文:** [APN+05] Josephson电荷量子比特中的量子噪声。作者及出版信息见对应英文条目。

<a id="R014"></a>

**Source:** p.38 R014

**Original:** [ATK+09] T. Aoki, G. Takahashi, T. Kajiya, J. Yoshikawa, S.L. Braunstein, P. van Loock, and A. Furusawa. Quantum Error Correction Beyond Qubits. Nature Physics (London), 5:541, 2009.

**中文:** [ATK+09] 超越量子比特的量子纠错。作者及出版信息见对应英文条目。

<a id="R015"></a>

**Source:** p.38 R015

**Original:** [Avi87] A. Avizienis. The Evolution of Fault-Tolerant Computing. Springer -Verlag, New York, 1987.

**中文:** [Avi87] 容错计算的演变。作者及出版信息见对应英文条目。

<a id="R016"></a>

**Source:** p.38 R016

**Original:** [Bac06] D. Bacon. Operator Quantum Error-Correcting Subsystems for self-correcting quantum memories. Phys. Rev. A., 73:012340, 2006.

**中文:** [Bac06] 面向自纠错量子存储的算符量子纠错子系统。作者及出版信息见对应英文条目。

<a id="R017"></a>

**Source:** p.38 R017

**Original:** [BAO+12] H. Bombin, R.S. Andrist, M. Ohzeki, H.G. Katzgraber, and M.A. Martin-Delgato. Strong Resilience of Topological Codes to Depolarization. Phys. Rev. X. , 2:021004, 2012.

**中文:** [BAO+12] 拓扑码对退极化的强鲁棒性。作者及出版信息见对应英文条目。

<a id="R018"></a>

**Source:** p.38 R018

**Original:** [BBK03] A. Bririd, S.C. Benjamin, and A. Kay. Quantum error correction in globally controlled arrays. quantph/0308113, 2003.

**中文:** [BBK03] 全局控制阵列中的量子纠错。作者及出版信息见对应英文条目。

<a id="R019"></a>

**Source:** p.38 R019

**Original:** [BHC04] K. R. Brown, A.W. Harrow, and I.L. Chuang. Arbitrarily accurate composite pulse sequences. Phys. Rev. A., 70:052318, 2004.

**中文:** [BHC04] 任意精度的复合脉冲序列。作者及出版信息见对应英文条目。

<a id="R020"></a>

**Source:** p.38 R020

**Original:** [BHPC03] N. Boulant, T.F. Havel, M.A. Pravia, and D.G. Cory. Robust Method for Estimating the Lindblad operators of a dissipative quantum process from measurements of the density operator at multiple time points. Phys. Rev. A., 67:042322, 2003.

**中文:** [BHPC03] 从多时间点密度矩阵测量鲁棒估计耗散量子过程的Lindblad算符。作者及出版信息见对应英文条目。

<a id="R021"></a>

**Source:** p.38 R021

**Original:** [BK98] S. Bravyi and A. Kitaev. Quantum codes on a lattice with boundary. quant-ph/9811052, 1998.

**中文:** [BK98] 带边界格子上的量子码。作者及出版信息见对应英文条目。

<a id="R022"></a>

**Source:** p.38 R022

**Original:** [BK01] S.B. Bravyi and A.Y. Kitaev. Quantum codes on a lattice with boundary. Quant. Computers and Computing, 2:43, 2001.

**中文:** [BK01] 带边界格子上的量子码。作者及出版信息见对应英文条目。

<a id="R023"></a>

**Source:** p.38 R023

**Original:** [BKD04] G. Burkard, R.H. Koch, and D.P. DiVincenzo. Multilevel quntum description of decoherence in superconducting qubits. Phys. Rev. B. , 69:064503, 2004.

**中文:** [BKD04] 超导量子比特退相干的多能级量子描述。作者及出版信息见对应英文条目。

<a id="R024"></a>

**Source:** p.38 R024

**Original:** [BKSO05] S. Balensiefer, L. Kregor-Stickles, and M. Oskin. An Evaluation Framework and Instruction Set Architecture for Ion-Trap based Quantum Micro-architectures. SIGARCH Comput. Archit. News , 33:186, 2005.

**中文:** [BKSO05] 离子阱量子微体系结构的评估框架与指令集架构。作者及出版信息见对应英文条目。

<a id="R025"></a>

**Source:** p.38 R025

**Original:** [BLWZ05] M.S. Byrd, D.A. Lidar, L.-A. Wu, and P. Zanardi. Universal leakage elimination. Phys. Rev. A. , 71:052301, 2005.

**中文:** [BLWZ05] 通用泄漏消除。作者及出版信息见对应英文条目。

<a id="R026"></a>

**Source:** p.38 R026

**Original:** [BM03] S.D. Barrett and G.J. Milburn. Measuring the Decoherence rate in a semiconductor charge qubit. Phys. Rev. B., 68:155307, 2003.

**中文:** [BM03] 半导体电荷量子比特退相干速率的测量。作者及出版信息见对应英文条目。

<a id="R027"></a>

**Source:** p.38 R027

**Original:** [BMD06] H. Bombin and M.A. Martin-Delgato. Topological Quantum Distillation. Phys. Rev. Lett., 97:180501, 2006.

**中文:** [BMD06] 拓扑量子蒸馏。作者及出版信息见对应英文条目。

<a id="R028"></a>

**Source:** p.38 R028

**Original:** [BMD07a] H. Bombin and M.A. Martin-Delgato. Optimal Resources for Topological 2D Stabilizer Codes: Comparative Study. Phys. Rev. A. , 76:012305, 2007.

**中文:** [BMD07a] 二维拓扑稳定子码的最优资源：比较研究。作者及出版信息见对应英文条目。

<a id="R029"></a>

**Source:** p.38 R029

**Original:** [BMD07b] H. Bombin and M.A. Martin-Delgato. Topological Computation without Braiding. Phys. Rev. Lett. , 98:160502, 2007.

**中文:** [BMD07b] 无需编织的拓扑计算。作者及出版信息见对应英文条目。

<a id="R030"></a>

**Source:** p.38 R030

**Original:** [BMD08] H. Bombin and M.A. Martin-Delgato. Statistical Mechanical Models and Topological Color Codes. Phys. Rev. A., 77:042322, 2008.

**中文:** [BMD08] 统计力学模型与拓扑颜色码。作者及出版信息见对应英文条目。

<a id="R031"></a>

**Source:** p.38 R031

**Original:** [Bom11] H. Bombin. Clifford Gates by Code Deformation. New. J. Phys. , 13:043005, 2011.

**中文:** [Bom11] 通过码形变实现Clifford门。作者及出版信息见对应英文条目。

<a id="R032"></a>

**Source:** p.38 R032

**Original:** [BR01] H.-J. Briegel and R. Raussendorf. Persistent Entanglement in Arrays of Interacting Particles. Phys. Rev. Lett., 86:910, 2001.

**中文:** [BR01] 相互作用粒子阵列中的持久纠缠。作者及出版信息见对应英文条目。

<a id="R033"></a>

**Source:** p.38 R033

**Original:** [Bra98] S.L. Braunstein. Error Correction for continuous quantum variables. Phys. Rev. Lett., 80:4084, 1998.

**中文:** [Bra98] 连续量子变量的纠错。作者及出版信息见对应英文条目。

<a id="R034"></a>

**Source:** p.38 R034

**Original:** [BSW96] C.H. Bennett, D.P. DiVincenzo J.A. Smolin, and W.K. Wooters. Mixed State Entanglement and Quantum Error Correction. Phys. Rev. A. , 54:3824, 1996.

**中文:** [BSW96] 混合态纠缠与量子纠错。作者及出版信息见对应英文条目。

<a id="R035"></a>

**Source:** p.38 R035

**Original:** [BT09] S. Bravyi and B.M. Terhal. A no-go theorem for a two-dimensional self-correcting quantum memory based on stabilizer codes. New. J. Phys. , 11:043029, 2009.

**中文:** [BT09] 基于稳定子码的二维自纠错量子存储的不可能性定理。作者及出版信息见对应英文条目。

<a id="R036"></a>

**Source:** p.38 R036

**Original:** [CG97] R. Cleve and D. Gottesman. Efficient Computations of Encodings for Quantum Error Correction. Phys. Rev. A., 56:76, 1997.

**中文:** [CG97] 量子纠错编码的高效计算。作者及出版信息见对应英文条目。

<a id="R037"></a>

**Source:** p.38 R037

**Original:** [CGJH05] V.I. Conrad, A.D. Greentree, D.N. Jamieson, and L.C.L. Hollenberg. Analysis and Geometric Optimization of Single Electron Transistors for Read-Out in Solid-State Quantum Computing. Journal of Computational and Theoretical Nanoscience, 2:214, 2005.

**中文:** [CGJH05] 用于固态量子计算读出的单电子晶体管分析与几何优化。作者及出版信息见对应英文条目。

<a id="R038"></a>

**Source:** p.38 R038

**Original:** [CR99] W. Cook and A. Rohe. Computing minimum-weight perfect matchings. INFORMS Journal on Computing, , 11:138, 1999.

**中文:** [CR99] 最小权重完美匹配的计算。作者及出版信息见对应英文条目。

<a id="R039"></a>

**Source:** p.38 R039

**Original:** [CRSS98] A.R. Calderbank, E.M. Rains, P.W. Shor, and N.J.A. Sloane. Quantum Error Correction via Codes Over GF(4). IEEE Trans. Inform. Theory , 44:1369, 1998.

**中文:** [CRSS98] 通过GF(4)上的编码实现量子纠错。作者及出版信息见对应英文条目。

<a id="R040"></a>

**Source:** p.39 R040

**Original:** [CS96] A.R. Calderbank and P.W. Shor. Good Quantum Error-Correcting codes exist. Phys. Rev. A. , 54:1098, 1996.

**中文:** [CS96] 存在良好的量子纠错码。作者及出版信息见对应英文条目。

<a id="R041"></a>

**Source:** p.39 R041

**Original:** [CSG+05] J.H. Cole, S.G. Schirmer, A.D. Greentree, C.J. Wellard, D.K.L. Oi, and L.C.L. Hollenberg. Identifying an experimental two-state Hamiltonian to arbitrary accuracy. Phys. Rev. A. , 71:062312, 2005.

**中文:** [CSG+05] 任意精度辨识实验二能级哈密顿量。作者及出版信息见对应英文条目。

<a id="R042"></a>

**Source:** p.39 R042

**Original:** [DA07] D.P. DiVincenzo and P. Aliferis. Effective Fault- Tolerant Quantum Computation with slow measurement. Phys. Rev. Lett., 98:020501, 2007.

**中文:** [DA07] 慢测量条件下的有效容错量子计算。作者及出版信息见对应英文条目。

<a id="R043"></a>

**Source:** p.39 R043

**Original:** [DFS+09] S.J. Devitt, A.G. Fowler, A.M. Stephens, A.D. Greentree, L.C.L. Hollenberg, W.J. Munro, and K. Nemoto. Architectural design for a topological cluster state quantum computer. New. J. Phys. , 11:083032, 2009.

**中文:** [DFS+09] 拓扑簇态量子计算机的体系结构设计。作者及出版信息见对应英文条目。

<a id="R044"></a>

**Source:** p.39 R044

**Original:** [DG97] L.-M. Duan and G.-C. Guo. Preserving Coherence in Quantum Computation by Pairing quantum Bits. Phys. Rev. Lett., 79:1953, 1997.

**中文:** [DG97] 通过量子比特配对保持量子计算相干性。作者及出版信息见对应英文条目。

<a id="R045"></a>

**Source:** p.39 R045

**Original:** [DG98a] L.-M. Duan and G.-C. Guo. Prevention of dissipation with two particles. Phys. Rev. A. , 57:2399, 1998.

**中文:** [DG98a] 利用两个粒子防止耗散。作者及出版信息见对应英文条目。

<a id="R046"></a>

**Source:** p.39 R046

**Original:** [DG98b] L.-M. Duan and G.-C. Guo. Reducing decoherence in quantum computer-memory with all quantum bits coupling to the same environment. Phys. Rev. A. , 57:737, 1998.

**中文:** [DG98b] 全部量子比特耦合同一环境时减弱量子存储退相干。作者及出版信息见对应英文条目。

<a id="R047"></a>

**Source:** p.39 R047

**Original:** [DKLP02] E. Dennis, A. Kitaev, A. Landahl, and J. Preskill. Topological Quantum Memory. J. Math. Phys. , 43:4452, 2002.

**中文:** [DKLP02] 拓扑量子存储。作者及出版信息见对应英文条目。

<a id="R048"></a>

**Source:** p.39 R048

**Original:** [DMN11] S.J. Devitt, W.J. Munro, and K. Nemoto. High Performance Quantum Computing. Prog. Informatics, 8:1–7, 2011.

**中文:** [DMN11] 高性能量子计算。作者及出版信息见对应英文条目。

<a id="R049"></a>

**Source:** p.39 R049

**Original:** [DN06] C.M. Dawson and M.A. Nielsen. The Solovay-Kitaev Algorithm. Quant. Inf. Comp. , 6:81, 2006.

**中文:** [DN06] Solovay–Kitaev算法。作者及出版信息见对应英文条目。

<a id="R050"></a>

**Source:** p.39 R050

**Original:** [DS96] D.P. DiVincenzo and P.W. Shor. Fault-Tolerant error correction with efficient quantum codes. Phys. Rev. Lett., 77:3260, 1996.

**中文:** [DS96] 使用高效量子码的容错纠错。作者及出版信息见对应英文条目。

<a id="R051"></a>

**Source:** p.39 R051

**Original:** [DS00] M.H. Devoret and R.J. Schoelkopf. Amplifying Quantum Signals with the Single-Electron Transistor. Nature (London), 406:1039, 2000.

**中文:** [DS00] 用单电子晶体管放大量子信号。作者及出版信息见对应英文条目。

<a id="R052"></a>

**Source:** p.39 R052

**Original:** [DSO+07] S.J. Devitt, S.G. Schirmer, D.K.L. Oi, J.H. Cole, and L.C.L. Hollenberg. Subspace Confinement: How good is your Qubit? New. J. Phys. , 9:384, 2007.

**中文:** [DSO+07] 子空间限制：你的量子比特有多好？。作者及出版信息见对应英文条目。

<a id="R053"></a>

**Source:** p.39 R053

**Original:** [DWM03] S. Daffer, K. W´ odkiewicz, and J.K. McIver. Quantum Markov Channels for Qubits. Phys. Rev. A. , 67:062312, 2003.

**中文:** [DWM03] 量子比特的量子Markov信道。作者及出版信息见对应英文条目。

<a id="R054"></a>

**Source:** p.39 R054

**Original:** [EJ96] A. Ekert and R. Jozsa. Quantum Computation and Shor’s Factoring Algorithm. Rev. Mod. Phys. , 68:733, 1996.

**中文:** [EJ96] 量子计算与Shor因数分解算法。作者及出版信息见对应英文条目。

<a id="R055"></a>

**Source:** p.39 R055

**Original:** [EK09] B. Eastin and E. Knill. Restrictions on Transversal Encoded Quantum Gate Sets. Phys. Rev. Lett. , 102:110502, 2009.

**中文:** [EK09] 对横向编码量子门集的限制。作者及出版信息见对应英文条目。

<a id="R056"></a>

**Source:** p.39 R056

**Original:** [FG09] A.G. Fowler and K. Goyal. Topological cluster state quantum computing. Quant. Inf. Comp. , 9:721, 2009.

**中文:** [FG09] 拓扑簇态量子计算。作者及出版信息见对应英文条目。

<a id="R057"></a>

**Source:** p.39 R057

**Original:** [FLP04] P. Facchi, D.A. Lidar, and S. Pascazio. Unification of dynamical decoupling and the quantum Zeno effect. Phys. Rev. A., 69:032314, 2004.

**中文:** [FLP04] 动力学解耦与量子Zeno效应的统一。作者及出版信息见对应英文条目。

<a id="R058"></a>

**Source:** p.39 R058

**Original:** [Fow05] A.G. Fowler. PhD Thesis (Melbourne). quantph/0506126, 2005.

**中文:** [Fow05] 博士论文，墨尔本大学，2005年（原条目未列题名）。作者及出版信息见对应英文条目。

<a id="R059"></a>

**Source:** p.39 R059

**Original:** [Fow12] A.G. Fowler. Low Overhead surface code Logical H. Quant. Inf. Comp. , 12:970, 2012.

**中文:** [Fow12] 低开销的表面码逻辑H门。作者及出版信息见对应英文条目。

<a id="R060"></a>

**Source:** p.39 R060

**Original:** [FSG09] A.G. Fowler, A.M. Stephens, and P. Groszkowski. High threshold universal quantum computation on the surface code. Phys. Rev. A. , 80:052312, 2009.

**中文:** [FSG09] 表面码上的高阈值通用量子计算。作者及出版信息见对应英文条目。

<a id="R061"></a>

**Source:** p.39 R061

**Original:** [FTY+07] A.G. Fowler, W.F. Thompson, Z. Yan, A.M. Stephens, B.L.T Plourde, and F. K. Wilhelm. Longrange coupling and scalable architecture for superconducting flux qubits. Phys. Rev. B. , 76:174507, 2007.

**中文:** [FTY+07] 超导磁通量子比特的长程耦合与可扩展体系结构。作者及出版信息见对应英文条目。

<a id="R062"></a>

**Source:** p.39 R062

**Original:** [G´83] P. G´ acs. Reliable computation with cellular automata. Proc. ACM Symp. Th. Comput. , 15:32, 1983.

**中文:** [G´83] 使用元胞自动机实现可靠计算。作者及出版信息见对应英文条目。

<a id="R063"></a>

**Source:** p.39 R063

**Original:** [Gar91] C.W. Gardiner. Quantum Noise , volume 56 of Springer Series in Synergetics . Springer -Verlag, Berlin ; New York, 1991.

**中文:** [Gar91] 量子噪声。作者及出版信息见对应英文条目。

<a id="R064"></a>

**Source:** p.39 R064

**Original:** [GBP97] M. Grassl, Th. Beth, and T. Pellizzari. Codes for the quantum erasure channel. Phys. Rev. A., 56:33, 1997.

**中文:** [GBP97] 量子擦除信道的编码。作者及出版信息见对应英文条目。

<a id="R065"></a>

**Source:** p.39 R065

**Original:** [GC99] D. Gottesman and I.L. Chuang. Demonstrating the viability of Universal Quantum Computation using teleportation and single qubit operations. Nature (London), 402:390, 1999.

**中文:** [GC99] 通过量子隐形传态与单比特操作展示通用量子计算可行性。作者及出版信息见对应英文条目。

<a id="R066"></a>

**Source:** p.39 R066

**Original:** [GHSZ90] D.M. Greenberger, M.A. Horne, A. Shimony, and A. Zeilinger. Bell’s theorem without inequalities. Am. J. Physics, 58:1131, 1990.

**中文:** [GHSZ90] 无不等式的Bell定理。作者及出版信息见对应英文条目。

<a id="R067"></a>

**Source:** p.39 R067

**Original:** [GHZ89] D.M. Greenberger, M.A. Horne, and A. Zeilinger. Bell’s theorem, Quantum, and Conceptions of the Universe. Kluwer Academic, Dordrecht, 1989.

**中文:** [GHZ89] Bell定理、量子与宇宙观念（按原书目标题保留）。作者及出版信息见对应英文条目。

<a id="R068"></a>

**Source:** p.39 R068

**Original:** [Got96] D. Gottesman. A Class of Quantum Error-Correcting Codes Saturating the Quantum Hamming Bound. Phys. Rev. A., 54:1862, 1996.

**中文:** [Got96] 达到量子Hamming界的一类量子纠错码。作者及出版信息见对应英文条目。

<a id="R069"></a>

**Source:** p.39 R069

**Original:** [Got97] D. Gottesman. PhD Thesis (Caltech). quantph/9705052, 1997.

**中文:** [Got97] 博士论文，加州理工学院，1997年（正文精选延伸阅读补列正式题名）。作者及出版信息见对应英文条目。

<a id="R070"></a>

**Source:** p.39 R070

**Original:** [Got98] D. Gottesman. A theory of Fault-Tolerant quantum computation. Phys. Rev. A. , 57:127, 1998.

**中文:** [Got98] 容错量子计算理论。作者及出版信息见对应英文条目。

<a id="R071"></a>

**Source:** p.39 R071

**Original:** [Got00] D. Gottesman. Fault-Tolerant Quantum Computation with Local Gates. J. Mod. Opt. , 47:333, 2000.

**中文:** [Got00] 使用局域门的容错量子计算。作者及出版信息见对应英文条目。

<a id="R072"></a>

**Source:** p.39 R072

**Original:** [Got02] D. Gottesman. An Introduction to Quantum Error Correction. Quantum Computation: A Grand Mathematical Challenge for the Twenty-First Century and the Millennium, S. J. Lomonaco, Jr. ed, pp. 221-235 (American Mathematical Society, Providence, Rhode Island), quantph/0004072, 2002.

**中文:** [Got02] 量子纠错导论。作者及出版信息见对应英文条目。

<a id="R073"></a>

**Source:** p.39 R073

**Original:** [Got09] D. Gottesman. An Introduction to Quantum Error Correction and Fault-Tolerant Quantum Computation. arXiv:0904.2557, 2009.

**中文:** [Got09] 量子纠错与容错量子计算导论。作者及出版信息见对应英文条目。

<a id="R074"></a>

**Source:** p.39 R074

**Original:** [HMCS00] J.J. Hope, G.M. Moy, M.J. Collett, and C.M. Savage. Steady-State quantum statistics of a non-Markovian atom laser. Phys. Rev. A. , 61:023603, 2000.

**中文:** [HMCS00] 非Markov原子激光的稳态量子统计。作者及出版信息见对应英文条目。

<a id="R075"></a>

**Source:** p.39 R075

**Original:** [IFI+02] L.B. Ioffe, M.V. Feigel’man, A. Ioselevich, D. Ivanov, M. Troyer, and G. Blatter. Topologically protected quantum bits from Josephson junction arrays. Nature (London), 415:503, 2002.

**中文:** [IFI+02] 由Josephson结阵列实现拓扑保护的量子比特。作者及出版信息见对应英文条目。

<a id="R076"></a>

**Source:** p.39 R076

**Original:** [IHY85] N. Imoto, H.A. Haus, and Y. Yamamoto. Quantum nondemolition measurement of the photon number via the optical Kerr effect. Phys. Rev. A. , 32:2287, 1985.

**中文:** [IHY85] 通过光学Kerr效应实现光子数的量子无损测量。作者及出版信息见对应英文条目。

<a id="R077"></a>

**Source:** p.39 R077

**Original:** [JFS06] S.P. Jordan, E. Farhi, and P.W. Shor. Error correcting codes for adiabatic quantum computation. Phys. Rev. A., 74:052322, 2006.

**中文:** [JFS06] 绝热量子计算的纠错码。作者及出版信息见对应英文条目。

<a id="R078"></a>

**Source:** p.39 R078

**Original:** [JMF+12] N. Cody Jones, R. Van Meter, A.G. Fowler, P.L. McMahon, J. Kim, T.D. Ladd, and Y. Yamamoto. A Layered Architecture for Quantum Computing Using Quantum Dots. Phys. Rev. X. , 2:031007, 2012.

**中文:** [JMF+12] 使用量子点的分层量子计算体系结构。作者及出版信息见对应英文条目。

<a id="R079"></a>

**Source:** p.39 R079

**Original:** [Jon09] J. A. Jones. Composite pulses in NMR quantum computation. J. Ind. Inst. Sci. , 89:303, 2009.

**中文:** [Jon09] 核磁共振量子计算中的复合脉冲。作者及出版信息见对应英文条目。

<a id="R080"></a>

**Source:** p.39 R080

**Original:** [Kan98] B.E. Kane. A Silicon-Based nuclear spin Quantum Computer. Nature (London), 393:133, 1998.

**中文:** [Kan98] 基于硅的核自旋量子计算机。作者及出版信息见对应英文条目。

<a id="R081"></a>

**Source:** p.39 R081

**Original:** [KBAMD10] H.G. Katzgraber, H. Bombin, R.S. Andrist, and M.A. Martin-Delgato. Topological color codes on Union Jack Lattices: A Stable Implementation of the whole Clifford Group. Phys. Rev. A. , 81:012319, 2010.

**中文:** [KBAMD10] Union Jack格子上的拓扑颜色码：整个Clifford群的稳定实现。作者及出版信息见对应英文条目。

<a id="R082"></a>

**Source:** p.39 R082

**Original:** [KBMD09] H.G. Katzgraber, H. Bombin, and M.A. Martin- Delgato. Error Threshold for Color Codes and Random 3-Body Ising Models. Phys. Rev. Lett., 103:090501, 2009.

**中文:** [KBMD09] 颜色码的错误阈值与随机三体Ising模型。作者及出版信息见对应英文条目。

<a id="R083"></a>

**Source:** p.40 R083

**Original:** [KC08] A. Kay and R. Colbeck. Quantum Self-Correcting Stabilizer Codes. arxiv:0810.3557, 2008.

**中文:** [KC08] 量子自纠错稳定子码。作者及出版信息见对应英文条目。

<a id="R084"></a>

**Source:** p.40 R084

**Original:** [Kit97] A.Y. Kitaev. Quantum Computations: algorithms and error correction. Russ. Math. Serv. , 52:1191, 1997.

**中文:** [Kit97] 量子计算：算法与纠错。作者及出版信息见对应英文条目。

<a id="R085"></a>

**Source:** p.40 R085

**Original:** [KL97] E. Knill and R. Laflamme. Theory of quantum errorcorrecting codes. Phys. Lett. A , 55:900, 1997.

**中文:** [KL97] 量子纠错码理论。作者及出版信息见对应英文条目。

<a id="R086"></a>

**Source:** p.40 R086

**Original:** [KL00] E. Knill and R. Laflamme. A Theory of Quantum Error-Correcting Codes. Phys. Rev. Lett., 84:2525, 2000.

**中文:** [KL00] 量子纠错码理论（原条目如此；与KLV00的出版信息可能混淆）。作者及出版信息见对应英文条目。

<a id="R087"></a>

**Source:** p.40 R087

**Original:** [KL05] K. Khodjasteh and D.A. Lidar. Fault-Tolerant Quantum Dynamical Decoupling. Phys. Rev. Lett. , 95:180501, 2005.

**中文:** [KL05] 容错量子动力学解耦。作者及出版信息见对应英文条目。

<a id="R088"></a>

**Source:** p.40 R088

**Original:** [KLA+02] E. Knill, R. Laflamme, A. Ashikhmin, H. Barnum, L. Viola, and W.H. Zurek. Introduction To Quantum Error Correction. Los Alamos Science, 27:188, 2002.

**中文:** [KLA+02] 量子纠错导论。作者及出版信息见对应英文条目。

<a id="R089"></a>

**Source:** p.40 R089

**Original:** [KLM01] E. Knill, R. Laflamme, and G.J. Milburn. A Scheme for Efficient Quantum Computation with linear optics. Nature (London), 409:46, 2001.

**中文:** [KLM01] 用线性光学实现高效量子计算的方案。作者及出版信息见对应英文条目。

<a id="R090"></a>

**Source:** p.40 R090

**Original:** [KLP05] D. Kribs, R. Laflamme, and D. Poulin. Unified and Generalized Approach to Quantum Error Correction. Phys. Rev. Lett., 94:180501, 2005.

**中文:** [KLP05] 量子纠错的统一与推广方法。作者及出版信息见对应英文条目。

<a id="R091"></a>

**Source:** p.40 R091

**Original:** [KLPL06] D. Kribs, R. Laflamme, D. Poulin, and M. Lesosky. Operator Quantum Error Correction. Quant. Inf. Comp. , 6:383, 2006.

**中文:** [KLPL06] 算符量子纠错。作者及出版信息见对应英文条目。

<a id="R092"></a>

**Source:** p.40 R092

**Original:** [KLV00] E. Knill, R. Laflamme, and L. Viola. Theory of Quantum Error Correction for General Noise. Phys. Rev. Lett., 84:2525, 2000.

**中文:** [KLV00] 一般噪声下的量子纠错理论。作者及出版信息见对应英文条目。

<a id="R093"></a>

**Source:** p.40 R093

**Original:** [KLZ96] E. Knill, R. Laflamme, and W.H. Zurek. Accuracy threshold for Quantum Computation. quant-ph/9610011, 1996.

**中文:** [KLZ96] 量子计算的精度阈值。作者及出版信息见对应英文条目。

<a id="R094"></a>

**Source:** p.40 R094

**Original:** [KLZ98] E. Knill, R. Laflamme, and W.H. Zurek. Resilient Quantum Computation. Science, 279:342, 1998.

**中文:** [KLZ98] 鲁棒量子计算。作者及出版信息见对应英文条目。

<a id="R095"></a>

**Source:** p.40 R095

**Original:** [Kni96] E. Knill. Non-binary Unitary Error Bases and Quantum Codes. LANL report LAUR-96-2717, quantph/9608048, 1996.

**中文:** [Kni96] 非二元幺正错误基与量子码。作者及出版信息见对应英文条目。

<a id="R096"></a>

**Source:** p.40 R096

**Original:** [Kni05] E. Knill. Quantum computing with realistically noisy devices. Nature (London), 434:39, 2005.

**中文:** [Kni05] 使用现实带噪器件的量子计算。作者及出版信息见对应英文条目。

<a id="R097"></a>

**Source:** p.40 R097

**Original:** [Kol09] V. Kolmogorov. Blossom V: A new implementation of a minimum cost perfect matching algorithm. Math. Prog. Comp., 1:43, 2009.

**中文:** [Kol09] Blossom V：最小代价完美匹配算法的新实现。作者及出版信息见对应英文条目。

<a id="R098"></a>

**Source:** p.40 R098

**Original:** [LCW98] D.A. Lidar, I.L. Chuang, and K.B. Whaley. Decoherence-Free Subspaces for Quantum Computation. Phys. Rev. Lett., 81:2594, 1998.

**中文:** [LCW98] 用于量子计算的无退相干子空间。作者及出版信息见对应英文条目。

<a id="R099"></a>

**Source:** p.40 R099

**Original:** [Lev86] M.H. Levitt. Composite Pulses. Prog. NMR Spectroscopy, 18:61, 1986.

**中文:** [Lev86] 复合脉冲。作者及出版信息见对应英文条目。

<a id="R100"></a>

**Source:** p.40 R100

**Original:** [LF79] M.H. Levitt and R. Freeman. NMR Population Inversion Using a Composite Pulse. J. Magn. Reson. , 33(473), 1979.

**中文:** [LF79] 用复合脉冲实现核磁共振布居反转。作者及出版信息见对应英文条目。

<a id="R101"></a>

**Source:** p.40 R101

**Original:** [LMPZ96] R. Laflamme, C. Miquel, J.P. Paz, and W.H. Zurek. Perfect Quantum Error Correcting Code. Phys. Rev. Lett., 77:198, 1996.

**中文:** [LMPZ96] 完美量子纠错码。作者及出版信息见对应英文条目。

<a id="R102"></a>

**Source:** p.40 R102

**Original:** [LS98] S. Lloyd and J. E. Slotine. Analog Quantum Error Correction. Phys. Rev. Lett., 80:4088, 1998.

**中文:** [LS98] 模拟量子纠错。作者及出版信息见对应英文条目。

<a id="R103"></a>

**Source:** p.40 R103

**Original:** [LW03] D.A. Lidar and K.B. Whaley. Decoherence-Free Subspaces and Subsystems. Irreverible Quantum Dynamics, F. Benatti and R. Floreanini, eds, pp.83-120 (Springer Lecture notes in Physics vol 622, Berlin), quantph/0301032, 2003.

**中文:** [LW03] 无退相干子空间与子系统。作者及出版信息见对应英文条目。

<a id="R104"></a>

**Source:** p.40 R104

**Original:** [MCM+05] J.M. Martinis, K.B. Cooper, R. McDermott, M. Steffen, M. Ansmann, K.D. Osborn, K. Cicak, S. Oh, D.P. Pappas, R.W. Simmonds, and C.C. Yu. Decoherence in Josephson Qubits for Dielectric Loss. Phys. Rev. Lett., 95:210503, 2005.

**中文:** [MCM+05] 介质损耗引起的Josephson量子比特退相干。作者及出版信息见对应英文条目。

<a id="R105"></a>

**Source:** p.40 R105

**Original:** [MCT+04] T. Metodiev, A. Cross, D. Thaker, K. Brown, D. Copsey, F.T. Chong, and I.L. Chuang. Preliminary Results on Simulating a Scalable Fault-Tolerant Ion Trap system for quantum computation. In 3rd Workshop on Non-Silicon Computing (NSC-3), online:www.csif.cs.ucdavis.edu/ metodiev/papers/NSC3- setso.pdf, 2004.

**中文:** [MCT+04] 可扩展容错离子阱量子计算系统模拟的初步结果。作者及出版信息见对应英文条目。

<a id="R106"></a>

**Source:** p.40 R106

**Original:** [MLFY10] R. Van Meter, T.D. Ladd, A.G. Fowler, and Y. Yamamoto. Distributed Quantum Computation Architecture Using Semiconductor Nanophotonics. Int. J. Quant. Inf., 8:295, 2010.

**中文:** [MLFY10] 使用半导体纳米光子学的分布式量子计算体系结构。作者及出版信息见对应英文条目。

<a id="R107"></a>

**Source:** p.40 R107

**Original:** [MNBS05] W.J. Munro, K. Nemoto, R.G. Beausoleil, and T.P. Spiller. High-effciency quantum-nondemolition single-photon-number-resolving detector. Phys. Rev. A. , 71:033819, 2005.

**中文:** [MNBS05] 高效率量子无损单光子数分辨探测器。作者及出版信息见对应英文条目。

<a id="R108"></a>

**Source:** p.40 R108

**Original:** [MW84] G.J. Milburn and D.F. Walls. State reduction in quantum-counting quantum nondemolition measurements. Phys. Rev. A. , 30:56, 1984.

**中文:** [MW84] 量子计数无损测量中的状态约化。作者及出版信息见对应英文条目。

<a id="R109"></a>

**Source:** p.40 R109

**Original:** [NC00] M.A. Nielsen and I.L. Chuang. Quantum Computation and Information. Cambridge University Press, second edition, 2000.

**中文:** [NC00] 量子计算与量子信息（作者姓名及版本按原条目保留）。作者及出版信息见对应英文条目。

<a id="R110"></a>

**Source:** p.40 R110

**Original:** [Neu55] J. Von Neumann. Probabilistic logics and the synthesis of reliable organisms from unreliable components. Automata Studies, 43, 1955.

**中文:** [Neu55] 概率逻辑与用不可靠组件构造可靠系统。作者及出版信息见对应英文条目。

<a id="R111"></a>

**Source:** p.40 R111

**Original:** [NSS+08] C. Nayak, S.H. Simon, A. Stern, M. Freedman, and S. Das Sarma. Non-Abelian anyons and topological quantum computation. Rev. Mod. Phys., 80:1083, 2008.

**中文:** [NSS+08] 非阿贝尔任意子与拓扑量子计算。作者及出版信息见对应英文条目。

<a id="R112"></a>

**Source:** p.40 R112

**Original:** [PCZ97] J.F. Poyatos, J.I. Cirac, and P. Zoller. Complete Characterization of a quantum process; the two-bit quantum gate. Phys. Rev. Lett., 78:390, 1997.

**中文:** [PCZ97] 量子过程的完整表征：双比特量子门。作者及出版信息见对应英文条目。

<a id="R113"></a>

**Source:** p.40 R113

**Original:** [POW+04] G.J. Pryde, J.L. O’Brien, A.G. White, S.D. Bartlett, and T.C. Ralph. Measuring a photonic qubit without destroying it. Phys. Rev. Lett., 92:190402, 2004.

**中文:** [POW+04] 不破坏光子量子比特的测量。作者及出版信息见对应英文条目。

<a id="R114"></a>

**Source:** p.40 R114

**Original:** [PR12] A. Paetznick and B.W. Reichardt. Fault-tolerant ancilla preparation and noise threshold lower bound for the 23-qubit Golay code. Quant. Inf. Comp. , 12:1034, 2012.

**中文:** [PR12] 容错辅助态制备与23比特Golay码的噪声阈值下界。作者及出版信息见对应英文条目。

<a id="R115"></a>

**Source:** p.40 R115

**Original:** [Pre98] J. Preskill. Introduction To Quantum Computation. Introduction to Quantum Computation, H.-K. Lo, S. Popescu, T. Spiller eds, pp. 213-270, (World Scientific, Singapore), quant-ph/9712048, 1998.

**中文:** [Pre98] 量子计算导论。作者及出版信息见对应英文条目。

<a id="R116"></a>

**Source:** p.40 R116

**Original:** [PSE96] G. Massimo Palma, K-A. Suominen, and A.K. Ekert. Quantum Computers and Dissipation. Proc. Royal Society of London A. , 452:567–584, 1996.

**中文:** [PSE96] 量子计算机与耗散。作者及出版信息见对应英文条目。

<a id="R117"></a>

**Source:** p.40 R117

**Original:** [PVK97] M.B. Plenio, V. Vedral, and P.L. Knight. Quantum Error Correction in the Presence of Spontaneous Emission. Phys. Rev. A. , 55:67, 1997.

**中文:** [PVK97] 自发发射存在时的量子纠错。作者及出版信息见对应英文条目。

<a id="R118"></a>

**Source:** p.40 R118

**Original:** [RB01] R. Raussendorf and H.-J. Briegel. A One way Quantum Computer. Phys. Rev. Lett., 86:5188, 2001.

**中文:** [RB01] 单向量子计算机。作者及出版信息见对应英文条目。

<a id="R119"></a>

**Source:** p.40 R119

**Original:** [RH07] R. Raussendorf and J. Harrington. Fault-tolerant quantum computation with high threshold in two dimensions. Phys. Rev. Lett., 98:190504, 2007.

**中文:** [RH07] 二维高阈值容错量子计算。作者及出版信息见对应英文条目。

<a id="R120"></a>

**Source:** p.40 R120

**Original:** [RHG05] T.C. Ralph, A.J.F. Hayes, and A. Gilchrist. Loss Tolerant Optical Qubits. Phys. Rev. Lett. , 95:100501, 2005.

**中文:** [RHG05] 容忍丢失的光学量子比特。作者及出版信息见对应英文条目。

<a id="R121"></a>

**Source:** p.40 R121

**Original:** [RHG07] R. Raussendorf, J. Harrington, and K. Goyal. Topological fault-tolerance in cluster state quantum computation. New J. Phys. , 9:199, 2007.

**中文:** [RHG07] 簇态量子计算中的拓扑容错。作者及出版信息见对应英文条目。

<a id="R122"></a>

**Source:** p.40 R122

**Original:** [SBD09] T.M. Stace, S.D. Barrett, and A.C. Doherty. Thresholds for topological codes in the presence of loss. Phys. Rev. Lett., 102:200501, 2009.

**中文:** [SBD09] 存在丢失时拓扑码的阈值。作者及出版信息见对应英文条目。

<a id="R123"></a>

**Source:** p.40 R123

**Original:** [SBF+06] T. Szkopek, P.O. Boykin, H. Fan, V.P. Roychowdhury, E. Yablonovitch, G. Simms, M. Gyure, and B. Fong. Threshold Error Penalty for Fault-Tolerant Computation with Nearest Neighbour Communication. IEEE Trans. Nano., 5:42, 2006.

**中文:** [SBF+06] 最近邻通信对容错计算阈值的错误惩罚。作者及出版信息见对应英文条目。

<a id="R124"></a>

**Source:** p.41 R124

**Original:** [SDT07] K.M. Svore, D.P. DiVincenzo, and B.M. Terhal. Noise Threshold for a Fault-Tolerant Two-Dimensional Lattice Architecture. Quant. Inf. Comp. , 7:297, 2007.

**中文:** [SDT07] 二维格子容错体系结构的噪声阈值。作者及出版信息见对应英文条目。

<a id="R125"></a>

**Source:** p.41 R125

**Original:** [SEDH08] A. Stephens, Z. W. E. Evans, S. J. Devitt, and L.C.L. Hollenberg. Subsystem Code Conversion. Phys. Rev. A., 77:062335, 2008.

**中文:** [SEDH08] 子系统码转换。作者及出版信息见对应英文条目。

<a id="R126"></a>

**Source:** p.41 R126

**Original:** [SFH08] A. Stephens, A.G. Fowler, and L.C.L. Hollenberg. Universal Fault-Tolerant Computation on bilinear nearest neighbor arrays. Quant. Inf. Comp. , 8:330, 2008.

**中文:** [SFH08] 双线性最近邻阵列上的通用容错计算。作者及出版信息见对应英文条目。

<a id="R127"></a>

**Source:** p.41 R127

**Original:** [Sho95] P.W. Shor. Scheme for reducing decoherence in quantum computer memory. Phys. Rev. A. , 52:R2493, 1995.

**中文:** [Sho95] 减弱量子计算机存储退相干的方案。作者及出版信息见对应英文条目。

<a id="R128"></a>

**Source:** p.41 R128

**Original:** [Sho96] P.W. Shor. Fault-Tolerant quantum computation. Proc. 37th IEEE Symp. on Foundations of Computer Science., pages 56–65, 1996.

**中文:** [Sho96] 容错量子计算。作者及出版信息见对应英文条目。

<a id="R129"></a>

**Source:** p.41 R129

**Original:** [Sho97] P.W. Shor. Polynomial-Time algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer. SIAM Journal of Sci. Statist. Comput. , 26:1484, 1997.

**中文:** [Sho97] 量子计算机上素因数分解与离散对数的多项式时间算法。作者及出版信息见对应英文条目。

<a id="R130"></a>

**Source:** p.41 R130

**Original:** [SI05] A.M. Steane and B. Ibinson. Fault-Tolerant Logical Gate Networks for Calderbank-Shor-Steane codes. Phys. Rev. A., 72:052335, 2005.

**中文:** [SI05] Calderbank–Shor–Steane码的容错逻辑门网络。作者及出版信息见对应英文条目。

<a id="R131"></a>

**Source:** p.41 R131

**Original:** [SJ09] R. Stock and D.F.V. James. A Scalable, high-speed measurement based quantum computer using trapped ions. Phys. Rev. Lett., 102:170501, 2009.

**中文:** [SJ09] 使用囚禁离子的可扩展高速测量型量子计算机。作者及出版信息见对应英文条目。

<a id="R132"></a>

**Source:** p.41 R132

**Original:** [ST00] J. Steinbach and J. Twamley. Motional Quantum Error Correction. J. Mod. Opt. , 47:453, 2000.

**中文:** [ST00] 运动自由度的量子纠错。作者及出版信息见对应英文条目。

<a id="R133"></a>

**Source:** p.41 R133

**Original:** [Ste96a] A.M. Steane. Error Correcting Codes in Quantum Theory. Phys. Rev. Lett., 77:793, 1996.

**中文:** [Ste96a] 量子理论中的纠错码。作者及出版信息见对应英文条目。

<a id="R134"></a>

**Source:** p.41 R134

**Original:** [Ste96b] A.M. Steane. Multiple particle interference and quantum error correction. Proc. Royal Society of London A., 452:2551, 1996.

**中文:** [Ste96b] 多粒子干涉与量子纠错。作者及出版信息见对应英文条目。

<a id="R135"></a>

**Source:** p.41 R135

**Original:** [Ste96c] A.M. Steane. Simple quantum error-correcting codes. Phys. Rev. A. , 54:4741, 1996.

**中文:** [Ste96c] 简单量子纠错码。作者及出版信息见对应英文条目。

<a id="R136"></a>

**Source:** p.41 R136

**Original:** [Ste97a] A.M. Steane. Active Stabilization, Quantum Computation and Quantum State Synthesis. Phys. Rev. Lett., 78:2252, 1997.

**中文:** [Ste97a] 主动稳定、量子计算与量子态合成。作者及出版信息见对应英文条目。

<a id="R137"></a>

**Source:** p.41 R137

**Original:** [Ste97b] A.M. Steane. The Ion Trap Quantum Information Processor. Appl. Phys. B , 64:623, 1997.

**中文:** [Ste97b] 离子阱量子信息处理器。作者及出版信息见对应英文条目。

<a id="R138"></a>

**Source:** p.41 R138

**Original:** [Ste01] A.M. Steane. Quantum Computing and Error Correction. Decoherence and its implications in quantum computation and information transfer, Gonis and Turchi, eds, pp.284-298 (IOS Press, Amsterdam, 2001), quantph/0304016, 2001.

**中文:** [Ste01] 量子计算与纠错。作者及出版信息见对应英文条目。

<a id="R139"></a>

**Source:** p.41 R139

**Original:** [Ste02] A.M. Steane. Fast Fault-Tolerant filtering of quantum codewords. quant-ph/0202036, 2002.

**中文:** [Ste02] 量子码字的快速容错过滤。作者及出版信息见对应英文条目。

<a id="R140"></a>

**Source:** p.41 R140

**Original:** [Tof81] T. Toffoli. Bicontinuous extension of reversible combinatorial functions. Math. Syst. Theory , 14:13–23, 1981.

**中文:** [Tof81] 可逆组合函数的双连续扩展。作者及出版信息见对应英文条目。

<a id="R141"></a>

**Source:** p.41 R141

**Original:** [Uhr07] G.S. Uhrig. Keeping a Quantum Bit Alive by Optimized -Pulse Sequences. Phys. Rev. Lett. , 98:100504, 2007.

**中文:** [Uhr07] 通过优化的π脉冲序列维持量子比特。作者及出版信息见对应英文条目。

<a id="R142"></a>

**Source:** p.41 R142

**Original:** [Unr95] W.G. Unruh. Maintaining Coherence in Quantum Computers. Phys. Rev. A. , 51:992, 1995.

**中文:** [Unr95] 维持量子计算机的相干性。作者及出版信息见对应英文条目。

<a id="R143"></a>

**Source:** p.41 R143

**Original:** [VK03] L. Viola and E. Knill. Robust Dynamical Decoupling of Quantum Systems with Bounded Controls. Phys. Rev. Lett., 90:037901, 2003.

**中文:** [VK03] 有限幅度控制下的鲁棒量子系统动力学解耦。作者及出版信息见对应英文条目。

<a id="R144"></a>

**Source:** p.41 R144

**Original:** [VK05] L. Viola and E. Knill. Random Decoupling Schemes for Quantum Dynamical Control and Error Suppression. Phys. Rev. Lett., 94:060502, 2005.

**中文:** [VK05] 量子动力学控制与错误抑制的随机解耦方案。作者及出版信息见对应英文条目。

<a id="R145"></a>

**Source:** p.41 R145

**Original:** [VKL99] L. Viola, E. Knill, and S. Lloyd. Dynamical Decoupling of Open Quantum Systems. Phys. Rev. Lett. , 82:2417, 1999.

**中文:** [VKL99] 开放量子系统的动力学解耦。作者及出版信息见对应英文条目。

<a id="R146"></a>

**Source:** p.41 R146

**Original:** [VL98] L. Viola and S. Lloyd. Dynamical suppression of decoherence in two-state quantum systems. Phys. Rev. A. , 58:2733, 1998.

**中文:** [VL98] 二态量子系统退相干的动力学抑制。作者及出版信息见对应英文条目。

<a id="R147"></a>

**Source:** p.41 R147

**Original:** [vL08] P. van Loock. A Note on Quantum Error Correction with Continuous Variables. arxiv:0811.3616, 2008.

**中文:** [vL08] 关于连续变量量子纠错的注记。作者及出版信息见对应英文条目。

<a id="R148"></a>

**Source:** p.41 R148

**Original:** [VT99] D. Vitali and P. Tombesi. Using parity kicks for decoherence control. Phys. Rev. A. , 59:4178, 1999.

**中文:** [VT99] 用奇偶脉冲抑制退相干。作者及出版信息见对应英文条目。

<a id="R149"></a>

**Source:** p.41 R149

**Original:** [VWW05] J. Vala, K.B. Whaley, and D.S. Weiss. Quantum error correction of a qubit loss in an addressable atomic system. Phys. Rev. A. , 72:052318, 2005.

**中文:** [VWW05] 可寻址原子系统中量子比特丢失的量子纠错。作者及出版信息见对应英文条目。

<a id="R150"></a>

**Source:** p.41 R150

**Original:** [WBL02] L.-A. Wu, M.S. Byrd, and D.A. Lidar. Efficient Universal Leakage Elimination for Physical and Encoded Qubits. Phys. Rev. Lett., 89:127901, 2002.

**中文:** [WBL02] 物理与编码量子比特的高效通用泄漏消除。作者及出版信息见对应英文条目。

<a id="R151"></a>

**Source:** p.41 R151

**Original:** [WFSH10] D.S. Wang, A.G. Fowler, A.M. Stephens, and L.C.L. Hollenberg. Threshold Error rates for the toric and surface codes. Quant. Inf. Comp. , 10:456, 2010.

**中文:** [WFSH10] 环面码与表面码的阈值错误率。作者及出版信息见对应英文条目。

<a id="R152"></a>

**Source:** p.41 R152

**Original:** [WZ82] W.K. Wooters and W.H. Zurek. A Single Quantum Cannot be Cloned. Nature (London), 299:802, 1982.

**中文:** [WZ82] 单个未知量子不能被克隆。作者及出版信息见对应英文条目。

<a id="R153"></a>

**Source:** p.41 R153

**Original:** [YJG+12] N.Y. Yao, L. Jiang, A.V. Gorshkov, P.C. Maurer, G. Giedke, J.I. Cirac, and M.D. Lukin. Scalable Architecture for a Room Temperature Solid-State Quantum Information Processor. Nature Communications, 3:800, 2012.

**中文:** [YJG+12] 室温固态量子信息处理器的可扩展体系结构。作者及出版信息见对应英文条目。

<a id="R154"></a>

**Source:** p.41 R154

**Original:** [YNM06] F. Yamaguchi, K. Nemoto, and W.J. Munro. Quantum error correction via robust probe modes. Phys. Rev. A., 73:060302(R), 2006.

**中文:** [YNM06] 通过鲁棒探测模式实现量子纠错。作者及出版信息见对应英文条目。

<a id="R155"></a>

**Source:** p.41 R155

**Original:** [Zan99] P. Zanardi. Symmetrizing evolutions. Phys. Lett. A , 258:77, 1999.

**中文:** [Zan99] 使演化对称化。作者及出版信息见对应英文条目。

<a id="R156"></a>

**Source:** p.41 R156

**Original:** [ZR97a] P. Zanardi and M. Rasetti. Error Avoiding Quantum Codes. Mod. Phys. Lett. B. , 11:1085, 1997.

**中文:** [ZR97a] 避免错误的量子码。作者及出版信息见对应英文条目。

<a id="R157"></a>

**Source:** p.41 R157

**Original:** [ZR97b] P. Zanardi and M. Rasetti. Noisless Quantum Codes. Phys. Rev. Lett., 79:3306, 1997.

**中文:** [ZR97b] 无噪声量子码。作者及出版信息见对应英文条目。


## 术语表

| English / Symbol | 中文 | 阅读提醒 |
|---|---|---|
| quantum error correction / QEC | 量子纠错 | 通过编码、综合征和恢复保护未知态 |
| fault tolerance | 容错 | 针对码和故障模型限制错误传播 |
| physical / logical qubit | 物理 / 逻辑量子比特 | 载体自由度 / 编码后的受保护自由度 |
| code space / codeword | 码空间 / 码字 | 合法编码态空间 / 选定的编码基态 |
| syndrome | 综合征 | 检查本征值的经典记录；不是逻辑振幅 |
| stabilizer / generator | 稳定子 / 生成元 | 注意群元素与一组独立生成元的区别 |
| [[n,k,d]] | 物理数、逻辑数、码距 | 子系统码还需说明规范比特数 |
| weight | 权重 | Pauli串中非单位因子的个数 |
| distance d | 码距 | 最小非平凡逻辑Pauli的权重 |
| bit flip X / phase flip Z | 比特翻转 / 相位翻转 | Y=iXZ，两个扇区均会检出 |
| degeneracy | 简并性 | 不同错误对码空间可有等价作用 |
| coherent / stochastic error | 相干 / 随机错误 | 相同一次读出概率不代表相同累积效果 |
| dephasing / decoherence | 退相位 / 退相干 | 前者是后者的特定类型 |
| Kraus map / CPTP | Kraus映射 / 完全正保迹映射 | 注意算符左右顺序与保迹条件 |
| POVM / instrument | 正算符值测量 / 测量工具 | 效应给概率，工具还规定测后态 |
| loss / erasure / leakage | 丢失 / 擦除 / 泄漏 | 载体消失 / 位置已知的错误 / 离开计算子空间 |
| heralded | 预告的、带标记的 | 事件发生及位置可由记录得知 |
| post-selection | 后选择 | 只保留满足条件的结果；需计入成功率 |
| concatenation | 级联 | 以逻辑比特作为下一层物理输入 |
| transversal gate | 横向门 | 每个块内不耦合多个数据位置 |
| Clifford group | Clifford群 | 共轭保持Pauli群；不单独构成通用门集 |
| P / S / T gate | 相位门 / S门 / T门 | 本文P=diag(1,i)，T=diag(1,eⁱπ/⁴) |
| cat / GHZ state | 猫态 / GHZ态 | 容错辅助态通常需要验证 |
| gauge subsystem | 规范子系统 | 可以变化而不破坏受保护逻辑信息 |
| Bacon–Shor code | Bacon–Shor码 | 通过两比特规范检查简化高权重稳定子测量 |
| surface / toric code | 表面码 / 环面码 | 边界、拓扑与逻辑数必须一起说明 |
| plaquette / star | 面（胞元）/ 星（顶点） | 本文Aₚ是Z检查，Bᵥ是X检查 |
| primal / dual lattice | 原格 / 对偶格 | 对应X/Z纠错的两套交错结构 |
| MWPM / decoder | 最小权重完美匹配 / 译码器 | 恢复等价类，不必还原实际错误 |
| threshold / pseudo-threshold | 阈值 / 伪阈值 | 渐近可扩展边界 / 有限组件与物理性能交点 |
| code-capacity / circuit-level | 码容量级 / 电路级 | 是否把综合征测量电路的故障计入 |
| break-even | 盈亏平衡、纠错获益界 | 比较对象与具体性能指标要说明 |
| quantum LDPC / BB code | 量子低密度奇偶校验 / 二元多项式自行车码 | 低权重稀疏检查不自动保证二维局域 |


## 阅读提示

建议先读第IV、VII–X节，再研究图15–17的容错构造。本文论证条件、补充推导及后续文献比较，见[详细分析](analysis.md)。
