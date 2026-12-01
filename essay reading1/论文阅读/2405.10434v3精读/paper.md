# 中性原子量子处理器中的泄漏到擦除转换：全文中英对照与精读

Circuit-based leakage-to-erasure conversion in a neutral atom quantum processor

**来源：** 用户提供的 2405.10434v3.pdf，14 页；arXiv v3，2024-12-16；PRX Quantum 5, 040343 (2024)。译文以本地 PDF 为唯一逐段底本。整理日期：2026-10-22。

英文与中文按源段落对应；“解读”是另写的解释，不属于原文。原文中的指令式措辞均按论文材料处理。图表按讨论位置安排，保留原始页码。参考文献中姓名、期刊和书目字段不意译；其中说明性注释完整翻译。PDF 断行、连字符与数学排版做了有限整理，严格核对符号时请点开原 PDF。

另有 [三栏并排阅读版](reader.html)、[深度分析与相关工作](analysis.md)、[译注与质量说明](translation_notes.md) 及 [原始 PDF](original.pdf)。

## 目录


- [论文信息 / Paper information](#section-metadata)
- [摘要 / Abstract](#section-abstract)
- [I. 引言 / Introduction](#section-intro)
- [I A. 实验方法 / Methods](#section-methods)
- [II. 标准 LDU / Standard LDU](#section-standard)
- [II A. 原子丢失 / Atom loss](#section-atomloss)
- [II B. 里德伯泄漏 / Rydberg leakage](#section-rydberg)
- [II C. 超精细泄漏 / Hyperfine leakage](#section-hyperfine)
- [III. SWAP LDU](#section-swap)
- [III A. 传态式 SWAP LDU / Teleportation-based SWAP LDU](#section-teleport)
- [IV. 总结与展望 / Summary and outlook](#section-outlook)
- [致谢 / Acknowledgments](#section-ack)
- [附录 A1：里德伯反俘获测量](#section-appendix1)
- [附录 A2：标准 LDU 逐次实验数据](#section-appendix2)
- [附录 A3：纠缠门脉冲与酉变换](#section-appendix3)
- [附录 A4：Bell 态保真度测量](#section-appendix4)
- [附录 A5：辅助原子丢失导致的失败](#section-appendix5)
- [附录 A6：标准 LDU 的扩展矩阵](#section-appendix6)
- [附录 A7：低损耗态检测](#section-appendix7)
- [参考文献与注释 / References and notes](#section-references)
- [术语表](#glossary)
- [阅读提示与深度分析](#critical-reading)

## 原始 PDF 页码索引

[p.1](original.pdf#page=1) | [p.2](original.pdf#page=2) | [p.3](original.pdf#page=3) | [p.4](original.pdf#page=4) | [p.5](original.pdf#page=5) | [p.6](original.pdf#page=6) | [p.7](original.pdf#page=7) | [p.8](original.pdf#page=8) | [p.9](original.pdf#page=9) | [p.10](original.pdf#page=10) | [p.11](original.pdf#page=11) | [p.12](original.pdf#page=12) | [p.13](original.pdf#page=13) | [p.14](original.pdf#page=14)

<a id="section-metadata"></a>

## 论文信息 / Paper information


<a id="M001"></a>

### 论文信息

**Source:** p.1 M001 · [原 PDF](original.pdf#page=1)

**Original:** Circuit-based leakage-to-erasure conversion in a neutral atom quantum processor Matthew N. H. Chow, 1, 2, 3, ∗ Vikas Buchemmavari,2, 3, † Sivaprasad Omanakuttan, 2, 3 Bethany J. Little, 1 Saurabh Pandey, 1 Ivan H. Deutsch, 2, 3 and Yuan-Yu Jau 1, 2, 3 1Sandia National Laboratories, Albuquerque, New Mexico 87123, USA 2Center for Quantum Information and Control (CQuIC), University of New Mexico, Albuquerque, NM 87131, USA 3Department of Physics and Astronomy, University of New Mexico, Albuquerque, NM 87131, USA

**中文:** 题目：中性原子量子处理器中基于电路的泄漏到擦除转换。作者：Matthew N. H. Chow、Vikas Buchemmavari、Sivaprasad Omanakuttan、Bethany J. Little、Saurabh Pandey、Ivan H. Deutsch、Yuan-Yu Jau。单位：① 美国新墨西哥州阿尔伯克基市，桑迪亚国家实验室，邮编 87123；② 美国新墨西哥大学量子信息与控制中心（CQuIC），阿尔伯克基市，邮编 87131；③ 美国新墨西哥大学物理与天文学系，阿尔伯克基市，邮编 87131。

**解读（编者补充）：** 本文是实验方法与原理验证论文。所研究的是物理量子比特的泄漏处理模块，尚未在本文实验中完成逻辑纠错循环。


<a id="M002"></a>

**Source:** p.1 M002 · [原 PDF](original.pdf#page=1)

**Original:** mchow@unm.edu; bsdvikas@unm.edu. These authors contributed equally to this work.

**中文:** 联系邮箱：mchow@unm.edu；bsdvikas@unm.edu。这两位作者对本工作作出了同等贡献。


<a id="section-abstract"></a>

## 摘要 / Abstract


<a id="S001"></a>

**Source:** p.1 S001 · [原 PDF](original.pdf#page=1)

**Original:** Atom loss errors are a major limitation of current state-of-the-art neutral-atom quantum computers and pose a significant challenge for scalable systems. In a quantum processor with cesium atoms, we demonstrate proof-of-principle circuit-based conversion of this form of leakage error to erasure errors via Leakage Detection Units (LDUs), which nondestructively map information about the presence or absence of the qubit onto the state of an ancilla. We benchmark the performance of the LDU using a three-outcome low-loss state detection method and find that the LDU detects atom-loss errors with ≈ 93.4% accuracy, limited by technical imperfections of our apparatus. We further compile and execute a SWAP LDU, wherein the roles of the original data atom and ancilla atom are exchanged under the action of the LDU, providing “free refilling” of atoms in the case of atom loss. This circuit-based leakage-to-erasure error conversion is a critical component of a neutral-atom quantum processor where the quantum information may significantly outlive the lifetime of any individual atom in the quantum register. Finally, we demonstrate that LDUs may also be used to handle other forms of leakage errors where population moves to states outside of the computational subspace.

**中文:** 原子丢失误差是当前最先进中性原子量子计算机的主要限制之一，也给可扩展系统带来了重大挑战。我们在铯原子量子处理器中，通过泄漏检测单元（Leakage Detection Units，LDUs），对将这类泄漏误差转换为擦除误差进行了原理验证。LDU 以非破坏方式将量子比特存在与否的信息映射到辅助量子比特的状态上。我们采用一种具有三个测量结果的低损耗态检测方法，评估 LDU 的性能，发现它能够以约 93.4% 的准确率检测原子丢失误差，性能受限于实验装置的技术不完善。我们进一步编译并执行了 SWAP LDU，在其作用下，原始数据原子与辅助原子的角色互换，从而在发生原子丢失时提供“免费补充原子”的能力。对于量子信息寿命可能远长于量子寄存器内任一单个原子寿命的中性原子处理器，这种基于电路的泄漏到擦除转换是一项关键组成部分。最后，我们证明 LDU 还可以处理其他形式的泄漏，即布居转移到计算子空间之外的状态。

**解读（编者补充）：** 一句话抓主线：先把“量子比特是否还有效”这个问题变成可读出的经典标记，再让纠错码利用这个位置标记。检测不会读出 α、β；它只检测状态是否仍在二维计算子空间。93.4% 的分母和后选择条件见 S013、表 II。


<a id="section-intro"></a>

## I. 引言 / Introduction


<a id="S002"></a>

**Source:** p.1 S002 · [原 PDF](original.pdf#page=1)

**Original:** Neutral atoms have seen tremendous progress recently as a viable platform for quantum computation [1–13]. The ease with which the system can be scaled to many qubits, combined with parallel gate control and mid-circuit reconfigurability result in a flexible platform, with strong potential for realizing fault tolerant quantum computation [14–17]. Leakage out of the computational subspace, however, especially by loss of the constituent atoms, is currently a substantial limitation in state-ofthe-art systems [18, 19] and remains a significant obstacle to the long-term prospects. Some degree of atom loss is inevitable in any sufficiently long quantum circuit due to the shallow trap depth and finite vacuum lifetime. Transport of atoms for logic operations in the course of a circuit and trap shutoffs during entangling gates are also expected to result in atom heating and atom loss. Additionally, other forms of leakage to states outside of the computational subspace are expected from finite Rydberg state lifetime effects and off-resonant scattering from the trapping laser and possibly single-qubit lasers. Leakage errors are difficult to correct in a fault tolerant way and generally require significant overhead [20, 21]. Even if leakage errors only constitute a modest fraction of total errors, they can reduce fault-tolerance thresholds to zero unless leakage reduction techniques are employed [21].

**中文:** 近年来，中性原子作为一种可行的量子计算平台取得了巨大进展 [1–13]。系统易于扩展到大量量子比特，并兼具并行门控制与电路中途重构能力，因此形成了灵活的平台，具有实现容错量子计算的强大潜力 [14–17]。然而，离开计算子空间的泄漏，尤其是构成量子比特的原子丢失，目前是先进系统的一项重大限制 [18, 19]，也仍然是其长远发展的重要障碍。由于阱深较浅、真空条件下的俘获寿命有限，任何足够长的量子电路都不可避免地会出现一定程度的原子丢失。电路中为实现逻辑操作而进行的原子输运，以及纠缠门期间关闭俘获阱，也预计会导致原子加热和丢失。此外，有限的里德伯态寿命效应，以及来自俘获激光、也可能来自单比特激光的非共振散射，都会引发向计算子空间外状态的其他形式泄漏。泄漏误差难以用容错方式纠正，通常需要很大的额外开销 [20, 21]。即使泄漏只占总误差的一个较小比例，如果不采用泄漏抑制技术，也可能使容错阈值降为零 [21]。

**解读（编者补充）：** 普通比特翻转和相位翻转仍在 {|0⟩,|1⟩} 中，泄漏则离开了这个空间。持续泄漏可能连续污染后续门。这里的“阈值降为零”须放在所引文献的编码、门和持续泄漏模型下理解，不能推广成所有量子码的无条件定理。


<a id="S003"></a>

**Source:** p.1 S003 · [原 PDF](original.pdf#page=1)

**Original:** To deal with leakage errors in neutral-atom platforms, protocols have been proposed [15–17] using hardware- specific methods [16, 22] or circuit methods [15]. In alkaline-earth-like atom encodings, some pathways that lead to leakage errors have been successfully detected by leveraging the particular level structure of these atoms [19, 23]. Detecting leakage errors converts them into an erasure errors, which are easier to handle than generic unknown errors [16, 24]. However, no experiment to-date has demonstrated coherence-preserving detection of atom-loss type leakage errors.

**中文:** 为处理中性原子平台中的泄漏误差，已有方案 [15–17] 提出采用依赖硬件特性的技术 [16, 22] 或电路方法 [15]。在类碱土原子的编码中，人们已经利用其特定能级结构，成功检测了部分导致泄漏误差的通道 [19, 23]。检测泄漏误差会将它们转化为擦除误差，而擦除比一般位置未知的误差更容易处理 [16, 24]。不过，截至本文所述工作时，尚无实验展示在保持相干性的同时检测原子丢失型泄漏。

**解读（编者补充）：** “截至目前”指论文的历史语境，不能直接当作 2026 年的现状。本文相对以往工作的定位是：在碱金属铯的基态超精细编码中，验证基于辅助原子电路的、保持相干性的原子丢失检测。


<a id="S004"></a>

**Source:** p.1 S004 · [原 PDF](original.pdf#page=1)

**Original:** In the absence of such hardware-specific techniques, circuit-based methods, such as Leakage Detection Units (LDUs) and Leakage Reduction Units (LRUs), may be used to detect or reduce (without detecting) leakage errors [25, 26]. LDUs map the bit of information specifying whether a data atom is within the qubit subspace or not onto the 0/1 states of an ancilla qubit, and do so without disturbing the information in the data qubit in the case of no leakage. These circuit-based approaches to leakage errors have been previously demonstrated in other hardware such as trapped ions and superconducting qubits [27–31]. While thresholds for common codes (e.g., the toric code) drop to zero is the presence of uncorrected leakage, finite thresholds exist when LDUs or LRUs are inserted [20, 21, 32].

**中文:** 在没有这类硬件专用技术的情况下，可以使用泄漏检测单元（LDUs）和泄漏消减单元（Leakage Reduction Units，LRUs）等电路方法，来检测泄漏，或仅消减泄漏而不检测它 [25, 26]。LDU 将“数据原子是否位于量子比特子空间内”这一比特的信息，映射到辅助量子比特的 0/1 状态上；若未发生泄漏，则不扰动数据量子比特中的信息。此类基于电路的泄漏处理方法，已经在囚禁离子和超导量子比特等其他硬件上得到演示 [27–31]。对于常见量子码（例如环面码），未经处理的泄漏会使阈值降为零；插入 LDU 或 LRU 后，则存在非零阈值 [20, 21, 32]。

**解读（编者补充）：** LDU 提供“发现在哪儿出错”的标记；LRU 只把系统带回计算空间。后者也有用，但解码器少了位置情报。不要把“擦除”理解为把错误抹掉：它首先是一个带位置标记的错误模型。


<a id="S005"></a>

**Source:** p.1, 2 S005 · [原 PDF](original.pdf#page=1)

**Original:** In this work, we study the application of LDUs for neutral atoms and perform proof-of-principle demonstrations of their experimental implementation whereby we successfully detect leakage while preserving the coherence of the data qubit. The objectives of an LDU are twofold: 1) detect whether or not some data atom is present and in the computational subspace, and 2) do so in a way that preserves the information in that data atom. In this work, our qubit states are the “clock-state” Zeeman sublevels in the hyperfine ground-state manifold of cesium atoms in optical tweezers. For hyperfine ground state qubits in alkali atoms, there are three major pathways for the atom to leak out of the computational space (see Fig. 1). The first is atom loss from the trap due to background gas collisions, heating after many gates or movement operations, and failure of recapture after the traps are turned off during entangling operations. The second is Rydberg-leakage, where the population is unintentionally left behind in a Rydberg state after entangling operations, either due to coherent over-rotations or blackbody induced transitions to nearby Rydberg states. The third leakage mechanism is so-called hyperfine-leakage into non-qubit Zeeman sublevels of the hyperfine ground manifold due to decay from excited states. Our objective is to demonstrate the detection of leakage via these three pathways with a circuit that preserves the coherence of the data atom.

**中文:** 本工作研究 LDU 在中性原子中的应用，并通过实验实现的原理验证，成功展示了在保持数据量子比特相干性的同时检测泄漏。LDU 有两个目标：1）检测某个数据原子是否存在且位于计算子空间内；2）在检测时保留该数据原子中的信息。本文使用的量子比特态，是光镊中铯原子超精细基态流形内的“钟态”塞曼子能级。对于碱金属原子的超精细基态量子比特，原子主要通过三条途径离开计算空间（见图 1）。第一条是原子从阱中丢失，可能源于背景气体碰撞、多次门操作或移动操作后的加热，以及纠缠操作期间关阱后的重捕获失败。第二条是里德伯泄漏：纠缠操作后，由于相干过旋转或黑体辐射诱导向邻近里德伯态的跃迁，布居被非预期地留在里德伯态中。第三条是所谓超精细泄漏：由于激发态衰变，布居进入超精细基态流形中不属于量子比特的塞曼子能级。我们的目标是使用保持数据原子相干性的电路，演示对这三条通道泄漏的检测。

**解读（编者补充）：** 统一处理三类泄漏并非三类原子都有完全一样的物理行为。里德伯泄漏先被转换为原子丢失；超精细泄漏则依赖激光对不同塞曼态的选择性。图 1 的绿色小框才是编码空间。


<a id="F001"></a>

<a id="C001"></a>

### 图 1：三类泄漏通道

**Source:** p.3 F001 · [原 PDF](original.pdf#page=3)

![图 1：三类泄漏通道](assets/fig1.png)

**Placed near:** S005；图注 C001。

**Original:** FIG. 1: In addition to atom loss (a), we consider two other major leakage pathways (b, c) for Rydberg atoms considered in this work. (a) Atom loss from the tweezer may occur due to background gas collisions (as illustrated in the top pathway of (a)), heating (not shown), or imperfect recapture efficiency (as illustrated in the bottom pathway of (a)) after turning off the trap during Rydberg laser (green shaded region) operation. (b) During entangling gates, the population may be unintentionally left behind in the Rydberg state used for the gate ( |r⟩) and may decay to other Rydberg states ( |ri⟩). This is called Rydberg leakage. (c) Both Rydberg population decay and off-resonant scattering from Raman or trap lasers can cause so-called “hyperfine leakage” (depicted as red curved arrows) into non-clock ground hyperfine sublevels, either directly or through intermediate excited states. Decay into the qubit subspace denoted by the green rectangle is not leakage, but instead falls under depolarizing or dephasing errors.

**中文:** 图 1：除原子丢失（a）之外，本文还考虑里德伯原子的另外两条主要泄漏通道（b、c）。（a）光镊内的原子可能因背景气体碰撞（a 上方路径）、加热（未画出），或在里德伯激光工作期间（绿色阴影区域）关阱之后重捕获效率不完美（a 下方路径）而丢失。（b）在纠缠门期间，布居可能非预期地残留在用于实现门的里德伯态 |r⟩ 中，并可能衰变到其他里德伯态 |rᵢ⟩。这称为里德伯泄漏。（c）里德伯布居的衰变，以及拉曼激光或俘获激光的非共振散射，都可能直接或经由中间激发态，引起向非钟态基态超精细子能级的所谓“超精细泄漏”（红色弯箭头）。衰变到绿色矩形标出的量子比特子空间不属于泄漏，而归入退极化或退相位误差。

**解读（编者补充）：** 读图顺序：先看 (a) 的粒子消失，再看 (b) 的高能态残留，最后看 (c) 的原子还在但内态错误。原子仍在阱里，并不等价于量子比特仍然有效。


<a id="S006"></a>

**Source:** p.2 S006 · [原 PDF](original.pdf#page=2)

**Original:** In Sec. II we describe the major leakage pathways in detail and show how they can be accounted for and detected using LDUs. This is achieved by turning Rydberg leakage into atom loss via the repulsive force of the trap for population left behind in a Rydberg state (Rydberg anti-trapping) and by using two-qubit gates that are sensitive to the choice of Zeeman sublevel. We perform a proof-of-principle demonstration of the standard LDU, showing that the state of an ancilla atom correctly labels the presence or absence of a data atom within the qubit subspace without disturbing the information in the data atom. Then in Sec. III we discuss how this LDU can be modified for neutral-atom platforms to provide “free refilling” of atoms by performing a SWAP. We further implement a teleportation-based version of the SWAP LDU, which has only one entangling gate and free refilling capability.

**中文:** 第 II 节详细介绍主要泄漏通道，并说明如何用 LDU 处理和检测它们。具体做法是：利用俘获阱对残留里德伯态布居产生的排斥力（里德伯反俘获），将里德伯泄漏转化为原子丢失；同时采用对塞曼子能级选择敏感的双比特门。我们对标准 LDU 进行原理验证，展示辅助原子的状态可以正确标记数据原子是否存在于量子比特子空间内，同时不扰动数据原子中的信息。第 III 节讨论如何修改这种 LDU，通过执行 SWAP，在中性原子平台上实现“免费补充原子”。我们还实现了一种基于量子传态的 SWAP LDU，它只需一个纠缠门，同样具备免费补充能力。

**解读（编者补充）：** 论文有两层贡献：标准 LDU 解决“检测什么、能否保相干”；SWAP/传态版本解决“检测后如何继续运行”。只看 93.4% 会漏掉后半部分的体系结构价值。


<a id="S007"></a>

**Source:** p.2 S007 · [原 PDF](original.pdf#page=2)

**Original:** These demonstrations are made possible by a three-outcome measurement protocol (explained below in Sec. I A), which retains the atom in the trap after detection and can projectively detect atom loss by direct measurement, allowing us to benchmark the performance of the LDUs [33–35]. We also explore the benefits that three-outcome measurements confer upon LDUs. In the absence of the three-outcome measurement capability, the circuits presented here may still be used to mitigate leakage errors, although in some cases they work only as Leakage Reduction Units (LRUs), which reduce, but do not detect leakage errors.

**中文:** 这些演示依赖一种具有三个测量结果的测量协议（下文第 I A 节说明）。它能在检测后保留阱内原子，并通过直接测量对原子丢失作投影检测，因此可以用来评估 LDU 性能 [33–35]。我们还研究三结果测量为 LDU 带来的益处。即使不具备三结果测量能力，本文电路仍可用于缓解泄漏误差；不过在某些情况下，它们只能作为 LRU，即消减泄漏而不检测泄漏。

**解读（编者补充）：** 三个结果是 0、1、neither（无原子）。若“0”和“无原子”都被读成暗，传态电路无法区分一次正常测量与一次丢失；第三个结果提供了擦除标记。


<a id="S008"></a>

**Source:** p.2 S008 · [原 PDF](original.pdf#page=2)

**Original:** In addition to detecting leakage errors, we show that the SWAP LDU provides a potential strategy for mid-circuit mitigation of atom heating and its resulting deleterious effects on atom loss and gate fidelity. For long circuits on this platform, heating of atoms will generally result from repeated applications of entangling gates (during which the optical tweezer trap is typically turned off and then atoms are recaptured) and from transport to rearrange the atomic configuration [36, 37]. As the SWAP LDU replaces a data atom with a “fresh” cold ancilla atom, it is a powerful tool for maintaining a full, cold quantum register of data carriers by swapping in new atoms at a rate commensurate with atom loss and heating.

**中文:** 除检测泄漏误差外，我们还说明 SWAP LDU 有望在电路中途缓解原子加热，以及由此带来的原子丢失和门保真度恶化。对于该平台上的长电路，加热通常来自纠缠门的反复执行——期间一般需要关闭光镊阱后再捕获原子——以及为重排原子构型而进行的输运 [36, 37]。SWAP LDU 用一个“新鲜”的冷辅助原子替换数据原子，因此可以按与原子丢失及加热相匹配的速率换入新原子，成为维持一个填充完整、温度较低的数据载体量子寄存器的有力工具。

**解读（编者补充）：** 这里提出的是“换载体”的冷却思路：内部量子信息被转移，热的外部运动自由度随旧原子移走。本文没有测出重复替换后的温度曲线，也没有实证长期稳态冷却。


<a id="section-methods"></a>

## I A. 实验方法 / Methods


<a id="S009"></a>

**Source:** p.2 S009 · [原 PDF](original.pdf#page=2)

**Original:** The entangling gate that we use throughout this work is a ZZ rotation by angle θ via adiabatic Rydberg dressing [38]. In all cases, we echo the single-atom light shift as in Refs. [39, 40] with a global single-qubit π-pulse between two Rydberg laser pulses. However, we use only the single-qubit π-pulse that performs the echo from that protocol, (dropping the outer π/2 -pulses) so the three-pulse gate effectively performs the unitary Rzz(θ)Ry(π), see Fig. 6. The notation Ri(θ) is used throughout this work to represent rotations about Bloch-sphere axis i ∈ {x, y, z} by angle θ according to the unitary, exp[−iθσ̂ᵢ/2] , where ˆσi is a Pauli operator. Rzz(θ) is the two-qubit analog representing the unitary, exp[−iθ(σ̂z ⊗ σ̂z)/2] . From Bell state fidelity measurements [41–44] after 1, 5, and 9 applications of Rzz( π/2 )Ry(π), we estimate the two-qubit gate fidelity to be 0.967(+5, -7) (see Fig. 7 and Appendix A 4) [45]. Globally-addressed single-qubit Rϕ(θ) rotations by angle θ about equatorial axis ϕ are driven with a Raman beam as in Ref. [46] with short-timescale (not accounting for hours-scale experiment drift) fidelity ≈ 0.998(1) for a π-pulse, estimated from the ratio of the Rabi rate and exponential decay rate of the Rabi oscillations. Globally-addressed single-qubit Rz(θ) gates are performed virtually via a phase advance of the local oscillator and are assumed to be error free. Individually-addressed single-qubit Rz(θ) operations are performed by using the trapping beams to induce a differential light shift [47]. These rotations are slow (tens of µs) and the fidelity of these operations is poor compared to the global single-qubit rotations, so they are used only when necessary (for individual state preparation and the teleportation experiment).

**中文:** 本工作使用的纠缠门，是通过绝热里德伯缀饰实现角度为 θ 的 ZZ 旋转 [38]。所有情况下，我们都按照文献 [39, 40]，在两个里德伯激光脉冲之间插入一个全局单比特 π 脉冲，对单原子光移进行回波抵消。不过，我们只保留该方案中执行回波的单比特 π 脉冲，省去两侧的 π/2 脉冲，因此这个三脉冲门有效实现酉变换 Rzz(θ)Ry(π)，见图 6。本文用 Ri(θ) 表示绕布洛赫球 i∈{x,y,z} 轴旋转 θ，其酉算符为 exp[−iθσ̂ᵢ/2]，σ̂ᵢ 是泡利算符。双比特对应操作 Rzz(θ) 表示 exp[−iθ(σ̂z⊗σ̂z)/2]。在分别执行 1、5、9 次 Rzz(π/2)Ry(π) 后，通过 Bell 态保真度测量 [41–44]，我们估计双比特门保真度为 0.967（上误差 +0.005、下误差 −0.007）（见图 7 和附录 A4）[45]。全局寻址的单比特 Rϕ(θ)，即绕赤道面内方位角 ϕ 所对应的轴旋转 θ，采用文献 [46] 的拉曼光束驱动。由拉比频率与拉比振荡指数衰减率之比估算，π 脉冲在短时间尺度上的保真度约为 0.998(1)，这里不计数小时尺度的实验漂移。全局单比特 Rz(θ) 门通过本振相位前移虚拟实现，并假定无误差。单独寻址的 Rz(θ) 操作，利用俘获光束诱导差分光移实现 [47]。这些旋转较慢，耗时数十微秒，其保真度低于全局单比特旋转，因此只在必要时使用，即单独态制备和量子传态实验。

**解读（编者补充）：** 门记号必须连同回波 π 脉冲理解。0.967 是该装置估计的纠缠门保真度，且有原子保留后选择，见 S018、S046。它不是完整 LDU 准确率，也不是本文测得的逻辑门保真度。0.998(1) 表示 0.998±0.001。


<a id="S010"></a>

**Source:** p.2, 3 S010 · [原 PDF](original.pdf#page=2)

**Original:** Independent state detection of each atom is performed via a low-loss state detection (LLSD) technique [48] where (as in Fig. 2.8 of Ref. [34]) the fluorescence from each trap site is coupled into an optical fiber and sent to a detector [33–35]. Atoms are retained in the trap with high probability after state detection and we perform a second, state-insensitive detection stage to read out the final presence/absence of the atom in the trap. Therefore, LLSD is a three-outcome measurement revealing 0, 1, or “neither” (no atom), and we typically postselect against the neither condition. The neither outcome is able to projectively measure atom loss with high accuracy and is used as a benchmark to measure the performance of the LDUs in this work. The combined effects of state preparation and measurement (SPAM) errors and single-qubit gate errors from a π-pulse result in a measured single-atom SPAM fidelity of 0.990(7). Further details on the LLSD protocol are given in Appendix A 7. This ≈ 1% SPAM uncertainty applies to all following results reported in this work (reported numbers for LDU performance are not SPAM-corrected). Further details of the apparatus are described in previous work [35].

**中文:** 每个原子的独立态检测采用低损耗态检测（LLSD）技术 [48]：像文献 [34] 图 2.8 所示，将各阱位的荧光耦合进光纤并送至探测器 [33–35]。态检测后原子以很高概率留在阱中；随后进行第二阶段、与初始内态无关的检测，以读取阱中最终是否存在原子。因此，LLSD 是一种三个结果的测量，区分 0、1 或“neither”（无原子），我们通常通过后选择排除 neither 情况。neither 结果可以高准确率地投影测量原子丢失，本文以此为基准来衡量 LDU 性能。态制备和测量（SPAM）误差，加上一个 π 脉冲的单比特门误差，其综合影响对应实测单原子 SPAM 保真度 0.990(7)。LLSD 协议的进一步细节见附录 A7。此后本文所有结果都受到约 1% 的 SPAM 不确定度影响；所报告的 LDU 性能数值均未作 SPAM 校正。装置的其他细节见先前工作 [35]。

**解读（编者补充）：** “低损耗”说的是测量后原子还能保留；LLSD 对 0/1 依然是投影测量，会破坏任意叠加态。因此 LLSD 可在实验末尾做基准，却不能直接替代对未知数据态的保相干泄漏检测。


<a id="S011"></a>

**Source:** p.3 S011 · [原 PDF](original.pdf#page=3)

**Original:** Finally, we note that during the theoretical analyses of LDUs, we neglect the errors caused by the LDUs themselves. We only consider the effects of ancilla atom loss errors that occur before the LDUs.

**中文:** 最后说明，在 LDU 的理论分析中，我们忽略 LDU 自身引起的误差，只考虑 LDU 执行之前发生的辅助原子丢失误差。

**解读（编者补充）：** 后文理想电路的容错讨论具有这个边界条件。实验中确实存在门内丢失和门误差，不能把理想真值表直接当成完整硬件噪声模型。


<a id="section-standard"></a>

## II. 标准 LDU / Standard LDU


<a id="S012"></a>

**Source:** p.3 S012 · [原 PDF](original.pdf#page=3)

**Original:** We use an LDU adapted from [15, 27, 29] and originally proposed in [25, 26], to nondestructively map a variety of leakage errors (including atom loss) in a data atom onto the state of an ancilla atom (see Fig. 2). This “standard” LDU, using the equivalent of two fully-entangling gates, is compiled to produce the identity on both the data ( d) and ancilla ( a) qubits ( IdIa) in the case that no leakage occurred and to produce a bit flip on the ancilla ( Xa) if leakage had occurred on the data atom prior to the LDU [49]. In the following sections we show that all three major leakage pathways for alkali atoms (atom loss, Rydberg leakage, and hyperfine leakage) can be detected using this standard LDU while preserving the coherence of the data atom.

**中文:** 我们采用一种由文献 [15, 27, 29] 改编、最初在文献 [25, 26] 中提出的 LDU，将数据原子中的多种泄漏误差——包括原子丢失——以非破坏方式映射到辅助原子的状态上（见图 2）。这种“标准”LDU 使用相当于两个完全纠缠门的资源。其编译使得：若未发生泄漏，则对数据（d）与辅助（a）量子比特均执行恒等操作 IdIa；若数据原子在 LDU 之前已发生泄漏，则对辅助比特执行比特翻转 Xa [49]。以下各节表明，在保留数据原子相干性的同时，这个标准 LDU 能检测碱金属原子的三条主要泄漏通道：原子丢失、里德伯泄漏和超精细泄漏。

**解读（编者补充）：** 理想输入 α|0⟩+β|1⟩ 与辅助 |0⟩，无泄漏时输出仍为 (α|0⟩+β|1⟩)|0⟩；泄漏时辅助变为 |1⟩。辅助结果不携带 α、β，因此原则上不会“偷看”计算基态信息。


<a id="F002"></a>

<a id="C002"></a>

### 图 2：标准 LDU 与相干性检验

**Source:** p.4 F002 · [原 PDF](original.pdf#page=4)

![图 2：标准 LDU 与相干性检验](assets/fig2.png)

**Placed near:** S012；图注 C002。

**Original:** FIG. 2: Standard leakage detection units (LDUs) using two entangling gates are composed to produce the identity on both the data ( d) and ancilla ( a) qubits (IdIa) in the case that no leakage occurred and produce a bit flip on the ancilla ( Xa) if leakage had occurred prior to the LDU. (a) The standard LDU composed of CZ, X, and H gates (typical native gates for neutral atoms) performs IdIa in the case of no leakage and Xa in the case that the data atom has leaked out the qubit subspace (wherein CZ becomes an identity). (b) A standard LDU compiled for our native gates, using only globally-addressed single-qubit gates. The LDU implements IdIa in the ideal case where no leakage has occurred and XaZa in the case where leakage has occurred. As a pair, the Rx pulses on the data atom (enclosed in dashed boxes) are optional, and do not change the operation of the circuit. Similarly, as the final Z gate on the ancilla is immediately followed by measurement, it is also optional. (c) A Ramsey coherence measurement on the data atom with (blue circles) and without (teal squares) insertion of the LDU as written in (b) demonstrates preservation of the quantum state of the data atom after the LDU. Probability of measuring the atom to be in the |1⟩ state (P1) is shown as a function of the phase ( ϕ) of a final Rϕ( π/2 ) pulse. Uncertainty markers on datapoints are 68% Wilson score intervals.

**中文:** 图 2：使用两个纠缠门的标准泄漏检测单元（LDU）。若无泄漏，电路对数据（d）和辅助（a）量子比特执行恒等操作 IdIa；若在 LDU 之前已发生泄漏，则对辅助比特执行 Xa。（a）由 CZ、X、H 门——中性原子的典型原生门——构成的标准 LDU，无泄漏时执行 IdIa；当数据原子已离开量子比特子空间时，CZ 变为恒等操作，整个电路执行 Xa。（b）用我们原生门编译、仅采用全局寻址单比特门的标准 LDU。理想无泄漏时实现 IdIa，泄漏时实现 XaZa。数据原子上虚线框中的两个 Rx 脉冲可成对省略，不改变电路操作；辅助比特的最后一个 Z 门后面立即接测量，因此也可省略。（c）按（b）插入 LDU（蓝色圆点）和不插入 LDU（青绿色方块）的数据原子 Ramsey 相干测量，表明 LDU 后数据原子量子态得到保持。图中给出随最后一个 Rϕ(π/2) 脉冲相位 ϕ 变化的 |1⟩ 态测量概率 P₁。数据点的不确定度标记为 68% Wilson 得分区间。

**解读（编者补充）：** (a) 解释逻辑，(b) 对接硬件，(c) 检查相干性，三者缺一不可。Ramsey 条纹的振幅检验相干保留；它不是对任意纠缠输入的完整量子过程层析。辅助末端 Z 只影响相位，不改变 Z 基测量概率。


<a id="section-atomloss"></a>

## II A. 原子丢失 / Atom loss


<a id="S013"></a>

**Source:** p.3 S013 · [原 PDF](original.pdf#page=3)

**Original:** Since atom loss is the most dominant leakage channel in our system and is expected to be a critical challenge for neutral-atom experiments at scale, we begin by testing the LDU performance in detecting the presence of the data atom in the trap. We test the performance of the LDU against atom-loss errors by alternately preparing the data atom as being present or absent (in batches of 50). We directly verify the accuracy of the LDU against the final measurement of atom presence in the data atom site via LLSD. In the runs where LLSD reads out the data atom as present, the state of the ancilla atom correctly identifies atom presence in 765 /814 ≈ 94% shots where the ancilla atom is also retained. When the data atom is absent, the ancilla atom correctly identifies it in 919 /984 ≈ 93.4% shots where the ancilla atom is retained. Inaccuracy of the LDU result when the data atom is present is dominated by gate errors (primarily twoqubit gates), whereas atom-absent inaccuracy is a combination of gate errors and finite probability of losing the data atom during or after the LDU. The measured atomabsent accuracy of the LDU is slightly better (865/901 ≈ 96% of shots) in the case that the atom is intentionally prepared as absent, indicating better performance when a given atom-loss event is known to occur prior to the LDU (see appendix A 2 for full raw data). As made possible by a three-outcome LLSD, these results are post-selected for ancilla atom retention. Post-selection resulting in exclusion of a shot of the experiment due to loss of the ancilla occurred in 202 /2000 ≈ 10% of the total runs of the experiment.

**中文:** 原子丢失是本系统中最主要的泄漏通道，也预计会成为中性原子实验扩大规模时的重要挑战，因此我们首先测试 LDU 检测阱中数据原子是否存在的性能。实验以每批 50 次交替制备数据原子存在或不存在的情况，并用 LLSD 最终测得的数据阱位原子存在性，直接检验 LDU 准确率。在 LLSD 将数据原子读为存在、且辅助原子也被保留的实验中，辅助状态在 765/814≈94% 次实验中正确识别了原子存在。当数据原子不存在时，在辅助原子被保留的实验中，辅助状态在 919/984≈93.4% 次实验中正确识别这一点。数据原子存在时的误判主要来自门误差，尤其是双比特门误差；数据原子不存在时的误判，则兼有门误差及数据原子在 LDU 期间或之后丢失的有限概率。当原子被有意制备为不存在时，检测不存在的准确率略高，达到 865/901≈96%；这表明若某次丢失确定发生在 LDU 之前，检测效果更好，完整原始数据见附录 A2。利用三结果 LLSD，上述结果均以辅助原子保留为后选择条件。由于辅助原子丢失而被排除的实验，占总实验的 202/2000≈10%。

**解读（编者补充）：** 93.4% 实际是 P(辅助报丢失 | 末态数据原子缺失、辅助保留)，而不是所有实验无条件成功率。存在的正确率为 765/(765+49)，缺失的正确率为 919/(919+65)。相对末态标签，全 2,000 次中可确认且正确的比例是 (765+919)/2000=84.2%；它仍不是容错逻辑成功率。


<a id="S014"></a>

**Source:** p.3 S014 · [原 PDF](original.pdf#page=3)

**Original:** We also demonstrate that the coherence of the data atom is preserved after the LDU through a Ramsey experiment with the LDU inserted; see Fig. 2c. Without the LDU, contrast as determined by maximum likelihood estimation accounting for the underlying binomial distribution [23] in the Ramsey experiment is 99(-2, +1)%, and with the LDU inserted, the contrast is 93(3)% [50]. The contrast reduction is consistent with our single- and two-qubit gate fidelities. As the entangling gate infidelity is estimated at 3.3(+7, -5)% (see Fig. 7), the two entangling gates of the standard LDU constitute the majority of the error that leads to loss in contrast.

**中文:** 我们还通过在 Ramsey 实验中插入 LDU，证明数据原子的相干性在 LDU 后得到保留，见图 2c。按照文献 [23]，用考虑底层二项分布的最大似然估计确定条纹对比度：未插入 LDU 时为 99%（下误差 −2 个百分点、上误差 +1 个百分点），插入 LDU 后为 93(3)% [50]。对比度降低与本系统的单、双比特门保真度相符。纠缠门的不保真度估计为 3.3%（上误差 +0.7 个百分点、下误差 −0.5 个百分点），见图 7，因此标准 LDU 的两个纠缠门构成了对比度损失的主要来源。

**解读（编者补充）：** 保相干并不是零代价：实验条纹仍降低约 6 个百分点。简单独立误差估算 0.967²≈0.935 与其量级接近，但这只是解释性的近似，不能把门保真度平方严格等同于 Ramsey 对比度。


<a id="S015"></a>

**Source:** p.4 S015 · [原 PDF](original.pdf#page=4)

**Original:** To confirm that the LDU is independent of input state of the data atom, we prepare the data atom in six different input states. As our desired circuit begins with Rx( π/2 ) on the ancilla atom and we wish to prepare various input states of the data atom, |ψ⟩d, we prepare the data atom along the x-, y-, or z-axis of the Bloch sphere without impacting the state of the ancilla by following an initial global Rx( π/2 ) with a rotation by Rz(ξ) about the z-axis on just the data atom and then a rotation Ry(θ) about the y-axis globally. Results for all six input states are given in Table I and confirm that the protocol is agnostic to the input state on the data atom.

**中文:** 为确认 LDU 不依赖数据原子的输入态，我们制备了六种不同输入态。所需电路在辅助原子上以 Rx(π/2) 开始，而我们希望制备数据原子的多种 |ψ⟩d，因此先施加全局 Rx(π/2)，随后仅对数据原子绕 z 轴施加 Rz(ξ)，再全局施加绕 y 轴的 Ry(θ)，这样可以在不影响辅助状态的条件下，将数据原子制备到布洛赫球 x、y 或 z 轴方向。六种输入态的结果列于表 I，证实该协议不依赖于数据原子的输入态。

**解读（编者补充）：** ±x、±y、±z 六态覆盖不同的布居和相位方向，比只测 |0⟩、|1⟩ 更能排除明显输入态偏差。有限采样的六态检验仍有统计精度限制。


<a id="T001"></a>

<a id="C101"></a>

### 表 I：六种输入态的检测准确率

**Source:** p.4 T001 · [原 PDF](original.pdf#page=4)

![表 I：六种输入态的检测准确率](assets/table1.png)

**Original:** TABLE I: Standard leakage detection unit performance with varied input state shows that the LDU works for all data atom input states. The accuracy of the LDU in labelling the data atom presence is verified by the state-independent detection stage of the LLSD. When the data atom is present (absent) as read out by the LLSD, the atom present (absent) accuracy displayed in column 2 (column 3) is assessed as the ratio of shots where the ancilla state after the LDU correctly labels the data atom presence over the total number of shots where the ancilla is retained. Uncertainties reported are 68% Wilson score intervals, reported symmetrically in cases were upper and lower intervals have the same most-significant digit.

**中文:** 表 I：改变输入态时的标准泄漏检测单元性能，表明 LDU 对所有数据原子输入态均能工作。用 LLSD 的内态无关检测阶段，核验 LDU 标记数据原子存在性的准确率。若 LLSD 将数据原子读为存在（不存在），则第 2 列（第 3 列）的准确率为：在辅助原子被保留的相应实验中，辅助状态正确标记数据原子存在性的次数，占这类实验总次数的比例。报告的不确定度为 68% Wilson 得分区间；当上下区间的最高有效数字相同时，采用对称形式报告。


| 输入态 / Input | 存在准确率 / Present | 缺失准确率 / Absent |
| --- | --- | --- |
| −y | 0.940 (+0.007, −0.008) | 0.934 (+0.007, −0.008) |
| +y | 0.94(1) | 0.93(1) |
| +x | 0.95(1) | 0.92(1) |
| 0 | 0.94(1) | 0.95(1) |
| 1 | 0.92(1) | 0.94(1) |
| −x | 0.93(1) | 0.91(1) |
| Average / 平均 | 0.938(4) | 0.931(4) |

**解读（编者补充）：** 六态平均：存在准确率 0.938(4)，不存在准确率 0.931(4)。这里 0.938(4)=0.938±0.004。表格保留原始图像，同时在正文下方提供可复制数据。


<a id="section-rydberg"></a>

## II B. 里德伯泄漏 / Rydberg leakage


<a id="S016"></a>

**Source:** p.4, 5 S016 · [原 PDF](original.pdf#page=4)

**Original:** Having demonstrated detection of atom presence with the standard LDU, we now turn to Rydberg state population leakage. Data atom population remaining in Rydberg states can still participate in entangling interactions with the ancilla (unlike atom loss) and lead to undesired outcomes for the LDUs. For example, if the data atom starts off in the Rydberg state used for the entangling gate, |r⟩, during a CZ gate [38, 51–53], the ancilla atom ends up in |r⟩ with finite probability, propagating the leakage error. For the Levine-Pichler gate [51–53] and the adiabatic dressing CZ-gate [38], if the two-atom initial state is |r1⟩, the end state will be ≈ α |r1⟩ + β |1r⟩ in addition to a possible phase error. If the initial state is |r′1⟩, where |r′⟩ is a different nearby Rydberg state populated due to blackbody-radiation, then only a coherent phase error is added on the second atom [54] (also see concurrent work [55]). In our experiment, if we initialize one atom in the Rydberg state ( |r⟩), we measure with ≈ 10% probability that the other atom ends up in the Rydberg state after subsequent application of our Rzz Ry entangling gate. This interacting form of leakage [32] does not satisfy the “sealed two-qubit gate” requirement [21] and can propagate during entangling interactions.

**中文:** 在用标准 LDU 展示原子存在检测之后，我们转向里德伯态布居泄漏。与原子丢失不同，留在里德伯态中的数据原子布居仍能参与与辅助原子的纠缠相互作用，从而使 LDU 产生不希望的结果。例如，在 CZ 门 [38, 51–53] 执行前，如果数据原子起始于用于该门的里德伯态 |r⟩，则辅助原子有有限概率最终进入 |r⟩，导致泄漏误差传播。对于 Levine–Pichler 门 [51–53] 和绝热缀饰 CZ 门 [38]，若双原子初态为 |r1⟩，则末态近似为 α|r1⟩+β|1r⟩，且还可能出现相位误差。若初态为 |r′1⟩，其中 |r′⟩ 是黑体辐射产生的另一邻近里德伯态，则第二个原子仅被附加一个相干相位误差 [54]，亦见同期工作 [55]。在我们的实验中，将一个原子初始化于里德伯态 |r⟩ 后，再施加 RzzRy 纠缠门，测得另一个原子约有 10% 概率最终进入里德伯态。这种有相互作用的泄漏 [32] 不满足“封闭双比特门”的要求 [21]，能够在纠缠相互作用期间传播。

**解读（编者补充）：** “泄漏后就不再受控”并不总成立。残留里德伯激发会阻塞或转移邻居的激发，造成相关误差；这也是为何必须先做反俘获清除。关于 |r′⟩ 的结论依赖文末 [54] 的完全阻塞假设。


<a id="S017"></a>

**Source:** p.5 S017 · [原 PDF](original.pdf#page=5)

**Original:** Since the Rydberg 64 P3/2 state used in this work is anti-trapped for our trap wavelength (937 nm), Rydberg state population errors may be naturally converted to atom-loss errors simply by turning on the trap [15 ? ]. We thus convert interacting Rydberg leakage into noninteracting atom-loss leakage, which is detectable with the LDU. We measure the speed at which a Rydberg atom is ejected from the trap by promoting an atom to the Rydberg state with a π-pulse, holding it for a variable amount of time, de-exciting it with a second π-pulse, and measuring the probability that the atom remains in the trap afterwards (see Fig. 5). In our system, the survival drops by 1 /e in ≈ 23 µs, which is short compared to the Rydberg lifetime of ≈ 170 µs for the 64 P state at room temperature [40, 56]. Trap wavelength, strength, geometry, and chosen Rydberg level all make the anti-trapping speed system-specific [57]. Other, typically faster, methods of converting Rydberg population to atom loss utilize laser- or field-induced ionization [15, 19, 58]. Once converted to atom loss, Rydberg state population errors are detectable with the LDU as before. Alternate proposed methods provide for fast conversion of Rydberg leakage to Pauli errors [59] by pumping the population to a short-lived intermediate state [15, 60] or gate designs that prevent Rydberg leakage errors from spreading [55].

**中文:** 本工作所用的 64P₃/₂ 里德伯态，在 937 nm 的俘获阱波长下受到反俘获作用，因此只需打开俘获阱，就能自然地将里德伯态布居误差转换为原子丢失误差 [15 ?]。这样便把具有相互作用的里德伯泄漏，变为无相互作用且可由 LDU 检测的原子丢失型泄漏。为测量里德伯原子被逐出阱的速度，我们先用 π 脉冲将原子激发到里德伯态，在阱中保持可变时长，再用第二个 π 脉冲使其退激发，最后测量原子仍留在阱内的概率，见图 5。本系统的存活概率在约 23 μs 内降为原来的 1/e，短于室温下 64P 态约 170 μs 的里德伯寿命 [40, 56]。反俘获速度取决于具体系统的阱波长、强度、几何构型和所选里德伯能级 [57]。另一类通常更快的里德伯布居到原子丢失转换方法，是激光或电场诱导电离 [15, 19, 58]。完成原子丢失转换后，即可如前所述用 LDU 检测。其他已提出的方法包括：通过将布居泵浦到短寿命中间态 [15, 60]，快速将里德伯泄漏转换为泡利误差 [59]；或设计阻止里德伯泄漏误差传播的门 [55]。

**解读（编者补充）：** 原文 [15 ?] 含未解析引用，按本地 PDF 保留并标记。23 μs 是 1/e 时间尺度，绝不是“23 μs 后 100% 清除”。用指数衰减作粗略类比，清除大部分布居通常要数倍时间常数；实际曲线应以图 5 为准。


<a id="F005"></a>

<a id="C005"></a>

### 图 5：里德伯态反俘获

**Source:** p.9 F005 · [原 PDF](original.pdf#page=9)

![图 5：里德伯态反俘获](assets/fig5.png)

**Placed near:** S017；图注 C005。

**Original:** FIG. 5: Conversion of Rydberg state population errors to atom loss errors is done naturally by anti-trapping of atoms in the Rydberg state. Here we prepare the atom in the Rydberg state, hold the atom in the trap for a variable amount of time, and then de-excite the atom. Rydberg atoms are ejected from the trap after a few tens of µs. Uncertainty markers are 68% Wilson score intervals.

**中文:** 图 5：里德伯态原子的反俘获，会自然地将里德伯态布居误差转换为原子丢失误差。实验先把原子制备到里德伯态，在阱内保持可变时长，再使其退激发。里德伯原子在数十微秒后被逐出阱。误差标记为 68% Wilson 得分区间。

**解读（编者补充）：** 横轴是保持时间，不是 LDU 的总时长；纵轴是原子存活概率。该图验证转换机制和时间尺度，并未给出独立完整的“里德伯泄漏端到端检测保真度”。


<a id="S018"></a>

**Source:** p.5 S018 · [原 PDF](original.pdf#page=5)

**Original:** With LLSD capability we typically postselect against atom-loss errors (from Rydberg anti-trapping or otherwise). Postselection on atom retention has been used to improve effective entangling gate fidelity at the expense of postselection rate [61]. The entangling gate performance reported in this work similarly benefits from postselection against atom loss (and therefore Rydberg leakage converted to loss by anti-trapping), but we leave an in-depth study of this contribution to future work. Our techniques are also compatible with recent developments from complementary work considering and mitigating non-leakage errors induced by unwanted Rydberg population [55]. The degree to which remaining Rydberg population contributes to the overall infidelity of two-qubit gates depends on the particular gate protocol used and has been studied previously [13, 18, 62].

**中文:** 具备 LLSD 后，我们通常对原子保留作后选择，排除因里德伯反俘获或其他原因造成的原子丢失误差。已有工作通过对原子保留作后选择，以牺牲样本保留比例为代价提高有效纠缠门保真度 [61]。本文报告的纠缠门性能同样受益于排除原子丢失的后选择；其中也包括经反俘获转换为丢失的里德伯泄漏。我们将这一贡献的深入研究留给未来工作。本方法也与近期互补工作兼容，后者考虑并缓解非预期里德伯布居诱导的非泄漏误差 [55]。残余里德伯布居对双比特门总不保真度的贡献，取决于具体门协议，已有文献研究过这一问题 [13, 18, 62]。

**解读（编者补充）：** 后选择让“保留下来的实验有多准”和“每次尝试有多大成功概率”成为两个不同问题。设计容错架构时必须把丢失率、误标率和未标记门错误一起计入。


<a id="section-hyperfine"></a>

## II C. 超精细泄漏 / Hyperfine leakage


<a id="S019"></a>

**Source:** p.5 S019 · [原 PDF](original.pdf#page=5)

**Original:** Finally, we test the performance of this LDU against hyperfine-leakage (leakage errors to other Zeeman levels in the ground state). We operate our experiment at 3.89 G bias magnetic field such that neighboring sublevels in the ground (Rydberg) manifold are spectrally separated by 1 .36 MHz (7.2 MHz). Therefore, neighboring sublevels are not expected to couple strongly to either the single- or two-qubit drive lasers and will be detectable as leakage errors via the LDU.

**中文:** 最后，我们测试这种 LDU 对超精细泄漏——向基态中其他塞曼能级的泄漏——的性能。实验工作在 3.89 G 偏置磁场下，基态（里德伯态）流形内相邻子能级的频谱间隔为 1.36 MHz（7.2 MHz）。因此，相邻子能级预计不会与单比特或双比特驱动激光强耦合，能够由 LDU 作为泄漏误差检测。

**解读（编者补充）：** 核心条件是频谱选择性：非计算态对控制光近似“透明”，才会像缺失原子一样触发标记。提高门速度通常意味着增大拉比频率，这可能削弱选择性。


<a id="S020"></a>

**Source:** p.5 S020 · [原 PDF](original.pdf#page=5)

**Original:** Our qubit computational basis states are the |F = 4, mF = 0⟩ ≡ | 1⟩ and |F = 3, mF = 0⟩ ≡ | 0⟩ states in the 6 S1/2 electronic ground state manifold in Cs. By pulsing on an additional, partially-overlapped tweezer (generated with an additional radio-frequency tone applied to the acousto-optic modulator) at a frequency separation equal to the Zeeman splitting (1.36 MHz), we are able to locally induce coupling between neighboring Zeeman levels in the ground state manifold via stimulated Raman transitions. Although the trapping light is nominally π-polarized, which should not permit transitions to ∆mF ̸= 0 states, the offset in position in the trapping plane and polarization vortices on the sides of the tightlyfocused beams [63] provide sufficient polarization components to generate leakage to mF ̸= 0 levels. Using a 40 µs pulse of the additional tweezer, we drive leakage out of the qubit level with ≈ 95.5% (95.7%) probability after preparing in the |0⟩ (|1⟩) state. As the leakage-inducing pulse simply couples all neighboring Zeeman sublevels, the few percent remaining population in the clock state after the leakage pulse is expected.

**中文:** 我们的计算基态是铯 6S₁/₂ 电子基态流形中的 |F=4,mF=0⟩≡|1⟩ 和 |F=3,mF=0⟩≡|0⟩。给声光调制器施加额外射频音调，可产生一个与原阱部分重叠的额外光镊。将其以等于塞曼劈裂的 1.36 MHz 频率差脉冲开启，就能经由受激拉曼跃迁，在局部诱导基态流形中相邻塞曼能级的耦合。虽然俘获光名义上为 π 偏振，本不应允许到 ΔmF≠0 态的跃迁，但由于俘获平面中的位置偏移，以及紧聚焦光束侧面的偏振涡旋 [63]，仍有足够的偏振分量产生向 mF≠0 能级的泄漏。使用持续 40 μs 的额外光镊脉冲，在初始 |0⟩（|1⟩）制备后，以约 95.5%（95.7%）概率将布居驱动出量子比特能级。这个诱导泄漏脉冲仅仅耦合所有相邻塞曼子能级，因此脉冲后仍有几个百分点布居留在钟态，是预期之内的。

**解读（编者补充）：** 这是人为注入泄漏的校准实验。由于注入并非 100%，最终读到“未泄漏”有一部分来自真实的残留钟态，不能把所有这类结果都算成检测失败。


<a id="S021"></a>

**Source:** p.5 S021 · [原 PDF](original.pdf#page=5)

**Original:** When we use this post-leakage-inducing pulse state (a superposition of many mF levels within one F manifold) as the data atom input state to the LDU, the ancilla reads out that the atom has leaked in 371/415 ≈ 89% (355/407 ≈ 87%) shots of the experiment when preparing in a mixture of F = 3 ( F = 4) Zeeman sublevels. We emphasize that these outcomes are consistent with (within shot-noise uncertainty of) the ideal case where the LDU would behave the same for non-qubit Zeeman sublevels as it would for an absent atom. Given the probability of remaining within the qubit subspace after the leakage-inducing pulse and atom-present accuracy of the LDU for the qubit states, the expected outcomes in the ideal case would be 90% (88%) leakage identification for the F = 3 (F = 4) experiment. Any small remaining discrepancies in performance between LDU identification of Hyperfine leakage and atom-loss leakage (especially for the F = 4 non-qubit states) may be due to weak, offresonant coupling to the Rydberg state. We leave this topic as a subject of further study which may be experimentally probed using shelving schemes [64, 65]. We note that operation at stronger bias magnetic fields may be required to achieve better Zeeman-state selectivity if the Rabi rate of the Rydberg laser is increased (as would be desirable for better entangling gate performance).

**中文:** 把诱导泄漏脉冲后的状态——同一 F 流形中多个 mF 能级的叠加——作为 LDU 的数据原子输入，当制备于 F=3（F=4）塞曼子能级的混合布居时，辅助读出在 371/415≈89%（355/407≈87%）次实验中报告原子已泄漏。我们强调，这些结果在散粒噪声不确定度内，与理想情况一致：即 LDU 对非量子比特塞曼子能级的行为应与对缺失原子的行为相同。考虑诱导泄漏脉冲后仍留在计算子空间中的概率，以及 LDU 对计算态的原子存在检测准确率，F=3（F=4）实验理想情况下预期得到 90%（88%）的泄漏识别率。超精细泄漏与原子丢失型泄漏的 LDU 识别性能之间若仍有少量差异，尤其在 F=4 非计算态中，可能来自与里德伯态的弱非共振耦合。我们把这一问题留待进一步研究，可用搁置态方案进行实验探测 [64, 65]。还需指出，若为改善纠缠门性能而增大里德伯激光拉比频率，可能需要更强偏置磁场，才能保持更好的塞曼态选择性。

**解读（编者补充）：** 89%/87% 是在非完美泄漏制备下观察到的报告比例，不是剥离所有制备和门误差后的本征检测率。作者给出的 90%/88% 预期有助于解释它们；文中没有完整测出所有非计算塞曼态的独立响应矩阵。


<a id="section-swap"></a>

## III. SWAP LDU


<a id="S022"></a>

**Source:** p.5, 6 S022 · [原 PDF](original.pdf#page=5)

**Original:** For neutral-atom platforms, there may be further advantages of LDUs that are compiled to perform a SWAP where the original data atom is replaced with a “fresh” reservoir atom in which the quantum information is now stored, and thus serves as the new data atom. As depicted in Fig. 3, these SWAP LDUs reduce the need for an extra refilling step after an LDU is performed, automatically supplying a re-initialized qubit in case of an atom loss. In addition, this could also allow for effective cooling of the data carriers by replacement of atoms. Heating incurred by, for example, repeated entangling operations or non-adiabatic trap movements may then be effectively mitigated mid-circuit without disturbing the quantum information. In such a scheme, the fresh atoms would need to be swapped in sufficiently frequently to allow for high-fidelity operation of the entangling gates of the LDU before too much heat accumulates in any one atom. These LDUs could also be efficiently incorporated into measurement-free quantum error correction protocols [17]. SWAP LDUs of this nature have the potential to be a powerful tool for reaching a paradigm where the quantum information for a calculation significantly outlives the physical lifetime of any single atom.

**中文:** 对于中性原子平台，若把 LDU 编译为执行 SWAP 的形式，可能带来进一步优势：用一个来自储备区的“新鲜”原子替换原数据原子，量子信息现在存储于该新原子中，使其成为新的数据原子。如图 3 所示，这类 SWAP LDU 减少了执行 LDU 后再额外补充原子的需要；发生原子丢失时，电路会自动提供一个重新初始化的量子比特。此外，通过替换原子，还可能有效冷却数据载体。这样，在不扰动量子信息的情况下，可以在电路中途缓解反复纠缠操作或非绝热移阱等引起的加热。在这种方案中，必须足够频繁地换入新原子，避免单个原子积累过多热量，使 LDU 的纠缠门仍能高保真运行。这些 LDU 也可以高效地纳入无测量量子纠错协议 [17]。此类 SWAP LDU 有望使量子计算信息的寿命显著超过任何单个原子的物理寿命。

**解读（编者补充）：** 无泄漏时把未知态转移到冷载体；已丢失时只提供一个已知初态。所谓 free refilling 是省去“检测后再找一个替代原子”的独立步骤，仍需辅助原子、输运、门及读出资源。已丢失的 α、β 不能由这个模块单独恢复。


<a id="F003"></a>

<a id="C003"></a>

### 图 3：SWAP LDU 的补充与替换优势

**Source:** p.6 F003 · [原 PDF](original.pdf#page=6)

![图 3：SWAP LDU 的补充与替换优势](assets/fig3.png)

**Placed near:** S022；图注 C003。

**Original:** FIG. 3: Refilling advantages of SWAP LDUs. The data atom (red, no outline) carrying state |ψ⟩ is hot after going through many rounds of gates and rearrangement, and might have been lost or leaked. A fresh, cold ancilla atom (blue, dark outline) carrying |0⟩ is brought close to the data atom to apply an LDU. (a) In the standard LDU, the ancilla carries the information about the presence/absence of data atom and needs to moved away for measurement. If the measurement gives 1, the data atom would need to be replaced with another fresh ancilla. (b) In the SWAP LDU, the LDU transfers the data |ψ⟩ onto the cold ancilla atom. The old data atom is borne away for a measurement. If the data atom was lost, it has already been replaced by the cold ancilla, removing the need for the extra refilling step. In addition, the data is always transferred onto a fresh cold atom. This kind of cooling by replacement may reduce potential problems from increasing atom temperature in operations later in the circuit.

**中文:** 图 3：SWAP LDU 在补充原子方面的优势。承载 |ψ⟩ 的数据原子（红色、无轮廓）经历多轮门操作和重排后变热，也可能已经丢失或泄漏。把承载 |0⟩ 的新鲜冷辅助原子（蓝色、深色轮廓）带到数据原子附近以执行 LDU。（a）标准 LDU 中，辅助原子承载数据原子存在与否的信息，需被移走测量。若结果为 1，就需要再用另一个新鲜辅助原子替换数据原子。（b）SWAP LDU 将数据 |ψ⟩ 转移到冷辅助原子上，旧数据原子被移走测量。如果旧数据原子已经丢失，它的位置已由冷辅助原子接替，无须额外补充步骤。此外，数据总是被转移到一个新鲜冷原子上。这种通过替换实现的冷却，可能减轻后续电路操作中原子温度升高所造成的问题。

**解读（编者补充）：** 沿时间箭头看载体身份的改变。蓝色原子成为新数据载体，红色旧载体承担读出角色。其优势主要来自调度和载体更新，而不是凭空增加一个原子。


<a id="S023"></a>

**Source:** p.6 S023 · [原 PDF](original.pdf#page=6)

**Original:** In the near term, such a regime may be reached by loading significantly more reservoir atoms than necessary for a computation [66] and replacing the data-carrier atoms continuously. For longer-term applications, recent progress on continuous atom reloading strategies suggests a way to continuously replenish atoms in a quantum register for indefinite operation [4, 67–69].

**中文:** 近期可以通过预先装载远多于计算所需的储备原子 [66]，并持续替换数据载体原子，来进入这一运行区间。更长期地看，连续装载原子策略的近期进展，提示可以持续补充量子寄存器中的原子，从而实现无限期运行 [4, 67–69]。

**解读（编者补充）：** “无限期”是架构目标，依赖持续供给、可靠输运和足够低的每轮信息误差。本文没有演示无限时长运行，也没有证明逻辑信息可在该装置中无限保留。


<a id="S024"></a>

**Source:** p.6 S024 · [原 PDF](original.pdf#page=6)

**Original:** These prospects assume that the atom-loss probability increases as the data atom undergoes logic operations and that the ancilla atom presence probability is high after the LDU. While the SWAP LDU has the refilling advantages over the standard LDU, its failure rate increases with increasing ancilla atom-loss rate before the LDU. Even a single failed round of the SWAP LDU causes data information loss, since the original data atom is measured. In contrast, the standard LDU does not have this problem as the data atom is preserved at the end. Furthermore, using a three-outcome measurement with the standard LDU, ancilla losses can be efficiently detected allowing their deleterious effects to be suppressed by postselection or subsequent attempts at the LDU. In state-of-the-art experiments, the ancilla loading fraction is expected to approach unity such that ancilla losses are expected to be a minor problem. As long as the ancilla loss rate is small, this minor disadvantage of SWAP LDUs is expected to be far outweighed by the advantages of free refilling and cooling by replacement (see Appendix A 5 for details).

**中文:** 上述展望假设：数据原子随逻辑操作累积，其丢失概率增加，而辅助原子在 LDU 后存在的概率较高。SWAP LDU 虽比标准 LDU 更有利于补充原子，但其失败率会随 LDU 之前辅助原子的丢失率增加而升高。即使只失败一轮 SWAP LDU，也会导致数据信息丢失，因为原始数据原子会被测量。相比之下，标准 LDU 的数据原子在结束时得到保留，不存在这个问题。此外，标准 LDU 使用三结果测量时，可高效检测辅助原子丢失，并通过后选择或随后重试 LDU，抑制其不利影响。在先进实验中，辅助原子的装载比例预计接近 1，因此辅助原子丢失预计仅是小问题。只要辅助丢失率足够低，作者预计 SWAP LDU 在这一点上的轻微劣势，将远小于其免费补充和替换冷却的优势，细节见附录 A5。

**解读（编者补充）：** 可靠辅助载体是 SWAP 方案的前提。如果目的原子不存在却测量了源原子，未知信息就无法撤回。标准 LDU 则可以把缺少辅助原子的轮次识别为“未完成检测”，保留数据后重试。


<a id="section-teleport"></a>

## III A. 传态式 SWAP LDU / Teleportation-based SWAP LDU


<a id="S025"></a>

**Source:** p.6, 7 S025 · [原 PDF](original.pdf#page=6)

**Original:** In the SWAP LDU, we can combine the second entangling gate and the following measurement into a measurement feedback gate instead, as in a one-bit teleportation circuit [70, 71]. This circuit has previously been used as an LRU that re-initializes a qubit in the computational subspace in the case of a leakage error, but cannot reveal if the leakage error occurred [20, 71]. In a quantum error correction setting, LRUs replace a leakage error with a Pauli error (in contrast, LDUs replace leakage with erasure), which can then be corrected by further rounds of error correction.

**中文:** 对于 SWAP LDU，可以把第二个纠缠门及其后的测量，合并替换为一个基于测量反馈的门，类似单比特量子传态电路 [70, 71]。该电路此前曾被作为 LRU 使用：发生泄漏时，它会把量子比特重新初始化到计算子空间内，但不能揭示是否发生过泄漏 [20, 71]。在量子纠错情境中，LRU 把泄漏误差替换为泡利误差；相比之下，LDU 把泄漏替换为擦除。前者随后可由进一步的纠错轮次纠正。

**解读（编者补充）：** 这是一种 one-bit teleportation。纠缠门先建立数据与新载体的关联，测量旧载体，再按测量结果做相位修正；未知态只剩在新载体上，不涉及复制量子信息。


<a id="S026"></a>

**Source:** p.7 S026 · [原 PDF](original.pdf#page=7)

**Original:** We consider this same circuit but with a three-outcome measurement instead: a 0 outcome results in the conclusion that no local operation is needed and a 1 outcome results in a local Z operation to be applied on the new data atom for a successful SWAP. A “neither” measurement outcome reveals an atom loss, which has already been rectified with the new data atom carrying a |0⟩ state. Thus, a three-outcome measurement upgrades this LRU into an LDU, detecting the leakage error in addition to replacing it with a Pauli error. The main advantage of this “Z-teleportation” version of the LDU over the previously discussed circuit is that it requires only one entangling gate instead of two at the cost of a measurement feedback local gate.

**中文:** 现在考虑相同电路，但改用三结果测量：结果为 0 表示无须局部操作；结果为 1，则应对新数据原子施加局部 Z 操作，以成功完成 SWAP；结果为“neither”则揭示发生了原子丢失，此时新数据原子已经以 |0⟩ 态补上。因此，三结果测量将该 LRU 升级为 LDU：除了把泄漏替换为泡利误差之外，还能检测泄漏误差。相较于前面讨论的电路，这种“Z 传态”LDU 的主要优点，是只需要一个而不是两个纠缠门，代价是需要一个受测量反馈控制的局部门。

**解读（编者补充）：** 理想电路分支 m=0 输出 |ψ⟩，m=1 输出 Z|ψ⟩，执行 Z^m 即可统一。neither 分支只给一个已知替代态及丢失标记；它不恢复原始未知态。实验原生编译的替代态不同，见 S029。


<a id="F004"></a>

<a id="C004"></a>

### 图 4：单比特传态 LDU

**Source:** p.8 F004 · [原 PDF](original.pdf#page=8)

![图 4：单比特传态 LDU](assets/fig4.png)

**Placed near:** S026；图注 C004。

**Original:** FIG. 4: Single-qubit teleportation LDU circuits compiled with typical gates (a) and our native gates (b). (c) Probability of measuring the |1⟩ state as the phase (ϕ) of a final Rϕ( π/2 ) pulse is scanned on the ancilla qubit (a) after teleportation of the |−x⟩ and |+y⟩ states (circles), with the same scan on the data qubit (d) with no LDU for reference (squares). Uncertainty markers on datapoints are 68% Wilson score intervals.

**中文:** 图 4：分别使用典型门（a）和本实验原生门（b）编译的单比特量子传态 LDU 电路。（c）把 |−x⟩ 和 |+y⟩ 态传态到辅助量子比特 a 后，扫描作用于 a 的最后一个 Rϕ(π/2) 脉冲相位 ϕ，给出测得 |1⟩ 的概率（圆点）；同时给出不执行 LDU、直接对数据量子比特 d 作相同扫描的结果作参考（方块）。数据点的不确定度标记为 68% Wilson 得分区间。

**解读（编者补充）：** 两组不同相位条纹随态转移到辅助载体，支持量子相位被传递，而不只是传递了经典 0/1。条件相位修正在本实验中通过后处理完成，见 S028。


<a id="S027"></a>

**Source:** p.7 S027 · [原 PDF](original.pdf#page=7)

**Original:** In a similar vein, our LLSD is not specific to the Zeeman-sublevel, so hyperfine leakage errors are not detected by this version of the LDU in our experiment. Given the long measurement times for neutral atoms, this teleportation-based SWAP LDU is likely to be useful instead of the SWAP LDU with two entangling gates in cases where the conditional Z operator can be propagated into post-processing.

**中文:** 另一方面，本实验的 LLSD 不能分辨具体塞曼子能级，因此这种版本的 LDU 不能检测超精细泄漏。考虑到中性原子的测量时间较长，当条件 Z 算符可以传播到后处理阶段时，这种基于传态的 SWAP LDU 才更可能优于使用两个纠缠门的 SWAP LDU。

**解读（编者补充）：** 标准两门 LDU 与传态版本的覆盖范围不能混用：前者依靠门的态选择性检测超精细泄漏，后者依赖末态 LLSD 的三个结果，无法分辨所有 mF≠0 状态。一个纠缠门更少，也不自动意味着全流程更快。


<a id="S028"></a>

**Source:** p.7 S028 · [原 PDF](original.pdf#page=7)

**Original:** This teleportation-based SWAP LDU requires local single-qubit rotations, and as we do not currently have local measurement capabilities, we apply the measurementcontrolled Z gate in post processing. We test the performance of this circuit and find that state |0⟩ is transferred correctly to the ancilla atom in 597/624 = 95.7(8)% of experiments and the state |1⟩ is transferred correctly in 965/1007 = 95.8(7)% of shots in which the data and ancilla atoms are retained. As a baseline, when no LDU is performed, the data qubit reads out correctly as |0⟩ in 98.4(3)% of shots and is read out correctly as |1⟩ in 98.3(3)% of experiments after state preparation using the local z rotations, implying that only 2-3% of the error stems from the LDU itself for the computational basis states.

**中文:** 这种基于传态的 SWAP LDU 需要局部单比特旋转；由于我们目前没有局部测量能力，受测量控制的 Z 门是在后处理中施加的。性能测试显示，在数据原子和辅助原子均被保留的实验中，|0⟩ 在 597/624=95.7(8)% 次实验中被正确转移到辅助原子上，|1⟩ 则在 965/1007=95.8(7)% 次实验中被正确转移。作为基准，在不执行 LDU、但使用局部 z 旋转进行态制备时，数据量子比特读为 |0⟩ 的正确率为 98.4(3)%，读为 |1⟩ 的正确率为 98.3(3)%。这意味着对计算基态而言，只有约 2–3% 的误差来自 LDU 本身。

**解读（编者补充）：** 95.7%/95.8% 是双原子均保留条件下的计算基态转移成功率，不是任意输入态的完整平均量子过程保真度。后处理展示了反馈逻辑可行性，但不等价于实时测量、反馈并继续执行长电路的实验。


<a id="S029"></a>

**Source:** p.7 S029 · [原 PDF](original.pdf#page=7)

**Original:** Data atom loss errors are detected via LLSD in 929/7150 ≈ 13% shots of the experiment (aggregating all input states). In the case that the data atom is lost, we find that the remaining ancilla atom is measured to be in |0⟩ in 396/794 ≈ 50% shots, consistent with initialization of the ancilla in |−x⟩a after the LDU in the case of detected leakage. We initialize in |−x⟩a instead of |0⟩a on the ancilla in the case of a leakage error because our circuit (Fig. 4b) differs from the teleportation LDU compiled with CZ and H (Fig. 4a) by a local rotation that does not impact the logic operation of the LDU.

**中文:** 汇总所有输入态，在总计 7,150 次实验中，LLSD 在 929/7150≈13% 次检测到数据原子丢失。数据原子丢失时，剩余辅助原子在 396/794≈50% 次实验中被测为 |0⟩，这与检测到泄漏后、LDU 把辅助原子初始化为 |−x⟩a 一致。泄漏时辅助原子被初始化为 |−x⟩a 而非 |0⟩a，是因为我们的电路（图 4b）相较于使用 CZ、H 编译的传态 LDU（图 4a），相差一个不影响 LDU 逻辑操作的局部旋转。

**解读（编者补充）：** |−x⟩=(|0⟩−|1⟩)/√2 在 Z 基读出恰好给 50% 的 0 和 50% 的 1，所以这里的 50% 不是随机初始化失败的证据。它反映编译后选定的已知替代态。


<a id="S030"></a>

**Source:** p.7 S030 · [原 PDF](original.pdf#page=7)

**Original:** More importantly, the original ancilla atom (new data atom) is similarly missing at the end of the computation in 889/7150 ≈ 12.4% shots. Both atoms are lost in 135/7150 ≈ 1.9% shots, consistent with independent random loss of the two atoms. While in this experiment, loss of the ancilla atom is mitigated by postselection on ancilla atom retention, (as made possible by LLSD) this loss reveals a fundamental limitation of the SWAP LDU atom replacement method. This effect is exaggerated here by a technical limitation of high atom loss rate, specific to our system. This fundamental limit is set by the combined loading accuracy of the ancilla atom and its retention probability after the LDU. For state-of-the-art experiments, loading accuracy approaches unity [2, 72] and loss probability after a single entangling gate can be suppressed to a conservative estimate of ≤ 0.005 [18]. We note that initialization errors of this form have been studied in Ref. [32] in the context of embedding SWAP LRUs into a surface code, and appropriate scheduling of LRUs was shown to still produce a fault-tolerant implementation.

**中文:** 更重要的是，原始辅助原子——即新数据原子——也在 889/7150≈12.4% 次实验的计算结束时缺失。双原子同时丢失为 135/7150≈1.9% 次，与两个原子各自独立随机丢失相符。本实验利用 LLSD 对辅助原子保留作后选择，减轻辅助丢失影响；但这种丢失揭示了 SWAP LDU 原子替换方法的一个基本限制。本装置特有的高原子丢失率技术限制，放大了这一效应。这个基本限制由辅助原子的装载准确率与 LDU 后保留概率共同决定。先进实验的装载准确率可接近 1 [2, 72]，单个纠缠门后的丢失概率，保守估计可抑制至 ≤0.005 [18]。文献 [32] 已在把 SWAP LRU 嵌入表面码的情境中研究过这种初始化误差，并说明适当安排 LRU 的时序后，仍可得到容错实现。

**解读（编者补充）：** 实际装置中约 12.4% 的新载体丢失率不小，不能用其他装置可达 ≤0.005 替代本实验数据。两原子丢失率乘积约 1.6%，与实测 1.9% 的比较只能作统计相容性判断，不证明所有误差独立。


<a id="S031"></a>

**Source:** p.7 S031 · [原 PDF](original.pdf#page=7)

**Original:** To check the coherence of the quantum information after the teleportation-based LDU, we teleport a |+y⟩ and a |−x⟩ state and perform a phase scan of an effectivelylocal final Rϕ( π/2 ) pulse to reveal the phase of the resulting superposition state on the ancilla atom; see Fig. 4. As the physical local rotations can only perform Rz(θ), we split the global Rϕ( π/2 ) into two Rϕ( π/4 ) pulses and apply a local Rz(π) on the original data qubit in-between to effectively cancel its participation in the Rϕ gate [73] [74]. Compared to the direct data atom measurement in the case of no LDU, the contrast of the resulting teleported state is reduced from 96(1)% to 90(2)% for the |−x⟩ state and from 98(1)% to 92(2)% for the |+y⟩ state.

**中文:** 为检验量子信息经传态 LDU 后的相干性，我们分别传态 |+y⟩ 和 |−x⟩，并扫描作用于辅助原子的、等效局部的最后一个 Rϕ(π/2) 脉冲相位，从而读出所得叠加态的相位，见图 4。由于物理局部旋转只能实现 Rz(θ)，我们将全局 Rϕ(π/2) 拆为两个 Rϕ(π/4)，在中间对原始数据量子比特施加局部 Rz(π)，有效抵消它对 Rϕ 门的参与 [73, 74]。与无 LDU 时直接测量数据原子的结果相比，传态后 |−x⟩ 态的条纹对比度由 96(1)% 降为 90(2)%，|+y⟩ 态由 98(1)% 降为 92(2)%。

**解读（编者补充）：** 两种叠加态的对比度均降低约 6 个百分点，仍明显保有相位信息。比较标准和传态 LDU 时，还要计入后者额外局部寻址误差；少一个纠缠门不保证相干性损失恰好减半。


<a id="section-outlook"></a>

## IV. 总结与展望 / Summary and outlook


<a id="S032"></a>

**Source:** p.7 S032 · [原 PDF](original.pdf#page=7)

**Original:** The experiments in this work have demonstrated proof-of-principle nondestructive detection of atom loss errors and other major leakage channels in neutralatom quantum computing platforms via LDUs, converting leakage errors into erasure errors. Rydberg leakage is converted to atom loss via tweezer anti-trapping and we choose single- and two-qubit gates that are sensitive to Zeeman levels, which effectively makes hyperfine-leaked atoms transparent to the control lasers. The LDUs can then detect all three major leakage pathways (atom loss, Rydberg leakage, and hyperfine leakage) by imprinting the information of qubit presence/absence onto an ancilla atom.

**中文:** 本工作通过原理验证实验，展示了使用 LDU 在中性原子量子计算平台上非破坏地检测原子丢失及其他主要泄漏通道，并将泄漏误差转换为擦除误差。里德伯泄漏通过光镊反俘获转换为原子丢失；我们选择对塞曼能级敏感的单、双比特门，使发生超精细泄漏的原子对控制激光近似透明。随后，LDU 将量子比特存在与否的信息印记到辅助原子上，从而检测三条主要泄漏通道：原子丢失、里德伯泄漏与超精细泄漏。

**解读（编者补充）：** 这一总结适用于配合物理预处理的标准 LDU 方案，不应理解为本文每一个传态编译版本都同时检测了三类泄漏。


<a id="S033"></a>

**Source:** p.7 S033 · [原 PDF](original.pdf#page=7)

**Original:** We benchmarked the performance of these LDUs using our LLSD capability, which can detect atom loss projectively. We first explored the implementation of the standard LDU, which detects atom-loss errors with ≈ 93.4% accuracy. In the event of ancilla loss before the LDU, this LDU might give the wrong outcome but it does not destroy the encoded information. Furthermore, we note that the three-outcome measurement capability makes the implementation of this LDU robust against ancilla losses.

**中文:** 我们使用能对原子丢失作投影检测的 LLSD 能力，评估了这些 LDU 的性能。首先研究标准 LDU，其原子丢失检测准确率约为 93.4%。若辅助原子在 LDU 之前丢失，这种 LDU 可能给出错误结果，但不会破坏所编码的信息。此外，三结果测量能力，使这种 LDU 的实现对辅助原子丢失具有鲁棒性。

**解读（编者补充）：** 这里的鲁棒性是“能识别辅助缺失、保留数据并安排重试”，并不表示缺少辅助原子时仍能正常判断数据是否泄漏。


<a id="S034"></a>

**Source:** p.7, 8 S034 · [原 PDF](original.pdf#page=7)

**Original:** Next, we considered the implementation of a SWAP-style LDU, which maps the qubit information onto a new ancilla atom. This LDU might have compiling advantages in a reconfigurable atom array, in the form of free refilling in case of atom-loss and cooling by replacement since hot data atoms may be swapped out for cold ancilla atoms. However, SWAP LDUs can destroy data-qubit information when ancilla atoms are lost before the LDU (unlike the standard LDU). Fresh ancilla losses are only a minor problem in state-of-the-art systems so we expect this disadvantage to be a minor problem when compared with the advantages of refilling.

**中文:** 接着，我们考虑一种 SWAP 型 LDU，将量子比特信息映射到新的辅助原子上。在可重构原子阵列中，这类 LDU 可能具有编译方面的优势：原子丢失时能够免费补充；热数据原子可被冷辅助原子换出，因而能通过替换实现冷却。但是，与标准 LDU 不同，如果辅助原子在 LDU 前丢失，SWAP LDU 可能破坏数据量子比特信息。先进系统中新鲜辅助原子丢失仅是小问题，因此作者预计，相比补充原子的优势，这一缺点的影响较小。

**解读（编者补充）：** “预计”是作者对更好硬件条件的推断。是否净获益，仍需在同一误差模型下比较两种 LDU 的插入频率、载体供给、解码效果和每轮时长。


<a id="S035"></a>

**Source:** p.8 S035 · [原 PDF](original.pdf#page=8)

**Original:** We then considered a teleportation-based version of the SWAP LDU which only has one entangling gate followed by a measurement feedback gate. This works as an LDU due to our three-outcome measurement but can still work as an LRU for a two-outcome measurement. In a quantum error correction setting, this LRU would still be a sufficient gadget to convert leakage errors to Pauli errors but not into erasure errors. We implement this LDU with a ≈ 95.7% success rate, consistent with the reduced number of two-qubit gates.

**中文:** 随后，我们考虑一种基于传态的 SWAP LDU，只使用一个纠缠门，后接基于测量反馈的门。由于使用三结果测量，它可作为 LDU；若采用两结果测量，则仍可作为 LRU。在量子纠错中，这种 LRU 足以把泄漏误差转换成泡利误差，但不能转换为擦除误差。我们实现的 LDU 成功率约为 95.7%，与双比特门数量减少的预期一致。

**解读（编者补充）：** 这里的 95.7% 仍要带回 S028 的双原子保留、计算基态输入和后处理条件。作者在总结中用 success rate 简写，精读时应恢复其具体定义。


<a id="S036"></a>

**Source:** p.8 S036 · [原 PDF](original.pdf#page=8)

**Original:** The SWAP LDU is a promising approach to keeping a quantum register of atoms cold (and full) for long circuits without adding undue experimental burden. Similar to sympathetic cooling in trapped ions [75], alternate proposed approaches to cooling a quantum register of atoms without disrupting the internal state include immersion in a degenerate gas [76, 77], scattering light in a coherence-preserving subspace [17, 22], cavity-assisted cooling [78], and Rydberg-mediated phonon exchange [79]. These approaches may require additional complexity such as laser cooling of additional atomic species, presence of specific level structure, or trapping forces for atoms with Rydberg character. By contrast, the SWAP LDU is done by design with a single atomic species and only circuit-based control already required for a quantum processor. The only experimental overhead incurred is in the loading of additional atoms in the system, either by loading extra atoms before the circuit or continuously loading in a spatially-separated region [4]. This extra atom loading requirement is well within reach of current neutral-atom quantum processors, as repeated readout of a data atom using multiple ancillas (via extra atoms loaded before the circuit) has already been demonstrated in [66].

**中文:** SWAP LDU 是一种有前景的方法，可在不增加过多实验负担的情况下，使原子量子寄存器在长电路中保持较冷且填充完整。与囚禁离子中的协同冷却 [75] 类似，其他已提出、可在不扰动原子内态的情况下冷却寄存器的方法包括：浸入简并气体 [76, 77]；在保持相干的子空间中散射光 [17, 22]；腔辅助冷却 [78]；里德伯介导的声子交换 [79]。这些方法可能需要额外复杂条件，例如对另一原子种类进行激光冷却、特定能级结构，或能束缚具有里德伯成分原子的俘获力。相比之下，SWAP LDU 按设计仅采用单一原子种类，以及量子处理器本来就需要的电路控制。额外实验开销仅在于装载更多原子，可在电路之前预装，也可在空间分离区域连续装载 [4]。现有中性原子处理器已经能够满足这种额外原子装载要求；文献 [66] 已展示利用预先装载的多个辅助原子，对一个数据原子进行重复读出。

**解读（编者补充）：** 作者把硬件“种类”开销与资源“数量”开销区分开来。单原子种类、原有门集确实简化了扩展，但仍需额外载体、运输和测量调度；未来是否更省资源要量化比较。


<a id="S037"></a>

**Source:** p.8 S037 · [原 PDF](original.pdf#page=8)

**Original:** The majority of the errors in this work stem from the limited fidelity of entangling gates and local addressing operations in our apparatus. State-of-the-art neutralatom systems [18, 66, 80, 81] could realistically already implement these LDUs with > 97% success rate, limited by the combination of two-qubit gate and SPAM errors. With current state-of-the-art minimum SPAM and highfidelity entangling gate protocols [62], LDUs could be performed with ≥ 99.6% accuracy. This performance is near or beyond previously-calculated thresholds for various LRU embedding schemes in, e.g., the toric code [21]. More tailored schemes making full use of the erasure conversion of an LDU may have even higher thresholds [20].

**中文:** 本工作大部分误差来自装置中纠缠门与局部寻址操作的有限保真度。先进中性原子系统 [18, 66, 80, 81] 实际上可能已经能够以 >97% 的成功率实现这些 LDU，限制来自双比特门与 SPAM 误差的组合。采用当时最先进的低 SPAM 误差和高保真纠缠门协议 [62]，LDU 准确率有望达到 ≥99.6%。这样的性能接近或超过先前对某些 LRU 嵌入方案、例如环面码方案计算的阈值 [21]。如果采用充分利用 LDU 擦除转换特性的专门方案，阈值可能更高 [20]。

**解读（编者补充）：** >97% 和 ≥99.6% 都是向其他硬件条件外推的作者估计，不是本文测量值。容错阈值属于特定电路、噪声和解码模型，不能仅用单个检测准确率与之比较，就宣称已实现容错。


<a id="S038"></a>

**Source:** p.8 S038 · [原 PDF](original.pdf#page=8)

**Original:** The LDUs in this work are readily compiled using typical native gates of neutral-atom systems (e.g., CZ, H, X, Z) and can be composed using globally-addressed singlequbit rotations (as in Fig. 8a), facilitating implementation on other experiments. Additionally, the standard LDUs used in this work were compiled for IdIa in the case of no leakage and Xa in the case of leakage simply for the convenience of circuit and result interpretation. The number of single-qubit gates may be reduced in some cases if we relax the requirements on the LDU to simply preserve the state information up to a local unitary and/or allow for flipped interpretation of the ancilla readout results. Similarly, hardware-optimized versions of these LDUs may be compiled to combine two entangling gates into a single gate of larger rotation angle to reduce the number of Rydberg laser pulses as in Fig. 8b.

**中文:** 本文 LDU 容易用中性原子系统的典型原生门（如 CZ、H、X、Z）编译，也可用全局寻址单比特旋转组成（图 8a），因此便于其他实验实现。本文标准 LDU 被编译为：无泄漏时执行 IdIa，泄漏时执行 Xa，仅仅是为了便于理解电路和结果。在某些情况下，如果放宽要求，只需将量子态信息保留到一个已知局部酉变换的差别，和/或允许翻转辅助读出结果的解释，就可以减少单比特门数。类似地，硬件优化版本可将两个纠缠门合并为一个旋转角更大的门，减少里德伯激光脉冲数量，如图 8b。

**解读（编者补充）：** 图 8b 合并的是物理相位累积与回波序列。不能因为 Rzz(π)=−i Z⊗Z 在计算空间内是可分操作，就断言它失去泄漏检测能力：泄漏扇区中的光响应和回波作用也必须同时计算，详见补充分析。


<a id="F008"></a>

<a id="C008"></a>

### 图 8：全局寻址与硬件优化编译

**Source:** p.11 F008 · [原 PDF](original.pdf#page=11)

![图 8：全局寻址与硬件优化编译](assets/fig8.png)

**Placed near:** S038；图注 C008。

**Original:** FIG. 8: Alternate versions of the LDUs. (a) Global-addressing only version of the standard LDU, using gates native to typical neutral-atom hardware. (b) “Hardware optimized” version of the standard LDU that combines two fully-entangling Rzz( π/2 )Rϕ gates into a single Rzz(π)Rϕ gate to reduce the number of Rydberg laser pulses.

**中文:** 图 8：LDU 的其他版本。（a）仅使用全局寻址、由典型中性原子硬件原生门构成的标准 LDU。（b）“硬件优化”的标准 LDU：把两个完全纠缠的 Rzz(π/2)Rϕ 门合并为一个 Rzz(π)Rϕ 门，以减少里德伯激光脉冲数量。

**解读（编者补充）：** 这张图是替代编译方案，不能作为另一个独立高保真实验结果来引用。正文对主要实验电路、候选优化电路的证据强度不同。


<a id="S039"></a>

**Source:** p.8 S039 · [原 PDF](original.pdf#page=8)

**Original:** These proof-of-principle experiments demonstrate the potential benefits of LDUs for neutral-atom quantum processors. The fact that the LDU circuits presented here are essentially the same as LRUs that have been embedded in error correcting codes [30] shows great promise for the future implementation of the circuits studied here in such a fault-tolerant setting for neutral atoms. Future work includes analyzing the advantages of standard and SWAP LDUs under various strategies for insertion of LDUs, and their interplay with three-outcome measurements under realistic error models.

**中文:** 这些原理验证实验展示了 LDU 对中性原子量子处理器的潜在益处。本文 LDU 电路与已经嵌入纠错码中的 LRU [30] 本质上相同，这表明将本文电路未来用于中性原子的容错场景很有前景。未来工作包括：分析不同 LDU 插入策略下标准 LDU 与 SWAP LDU 的优势，以及在真实误差模型下，它们与三结果测量之间的相互作用。

**解读（编者补充）：** 论文留下的关键问题恰是系统级问题：多久插入一次、遇到标记后如何解码、错误能传播到哪里、反馈与补充耗时多少。本文展示必要模块，尚未给出完整容错系统的端到端验证。


<a id="section-ack"></a>

## 致谢 / Acknowledgments


<a id="S040"></a>

**Source:** p.9 S040 · [原 PDF](original.pdf#page=9)

**Original:** We thank Anupam Mitra for helpful discussions and feedback during the drafting of this manuscript. We thank Roger Ding for helpful discussions about sympathetic cooling. We thank Jacquilyn Weeks for assistance in technical writing. We also thank Andrew Landahl for helpful discussions on leakage errors in the context of error correction.

**中文:** 我们感谢 Anupam Mitra 在本文撰写过程中提出有益讨论和反馈，感谢 Roger Ding 就协同冷却提供有益讨论，感谢 Jacquilyn Weeks 协助技术写作，也感谢 Andrew Landahl 就纠错情境下的泄漏误差提供有益讨论。


<a id="S041"></a>

**Source:** p.9 S041 · [原 PDF](original.pdf#page=9)

**Original:** This work was supported by the Laboratory Directed Research and Development program at Sandia National Laboratories, a multimission laboratory managed and operated by National Technology and Engineering Solutions of Sandia LLC, a wholly owned subsidiary of Honeywell International Inc. for the U.S. Department of Energy’s National Nuclear Security Administration under contract DE-NA0003525. This written work is authored by an employee of NTESS. The employee, not NTESS, owns the right, title and interest in and to the written work and is responsible for its contents. Any subjective views or opinions that might be expressed in the written work do not necessarily represent the views of the U.S. Government. The publisher acknowledges that the U.S. Government retains a non-exclusive, paid-up, irrevocable, world-wide license to publish or reproduce the published form of this written work or allow others to do so, for U.S. Government purposes. The DOE will provide public access to results of federally sponsored research in accordance with the DOE Public Access Plan. SAND2024-05904O

**中文:** 本工作获得桑迪亚国家实验室实验室自主研究与发展（LDRD）项目支持。桑迪亚是一所多任务实验室，由 National Technology and Engineering Solutions of Sandia LLC（NTESS，Honeywell International Inc. 的全资子公司）管理并运营，依据合同 DE-NA0003525 为美国能源部国家核安全管理局服务。本文由 NTESS 的一名雇员撰写；该雇员而非 NTESS 拥有本文的权利、所有权及相关权益，并对内容负责。文中可能表达的主观观点或意见不一定代表美国政府立场。出版方确认，美国政府保留一项非排他、已付费、不可撤销、全球范围的许可，可为美国政府目的出版或复制本文出版形式，或允许他人这样做。美国能源部将依照 DOE Public Access Plan，为联邦资助研究结果提供公共获取。报告编号：SAND2024-05904O。


<a id="section-appendix1"></a>

## 附录 A1：里德伯反俘获测量


<a id="S042"></a>

**Source:** p.9 S042 · [原 PDF](original.pdf#page=9)

**Original:** Rydberg state anti-trapping speed measurement for the 64 P3/2 state of Cs in our tweezers is measured by promoting a single atom to the Rydberg state, holding it in the trap for a variable amount of time, de-exciting it, and measuring the probability that the atom is retained in the trap. See Fig. 5.

**中文:** 为测量本光镊中铯 64P₃/₂ 态的里德伯反俘获速度，我们先将单个原子激发到里德伯态，使它在阱中保持可变时长，再退激发，并测量原子仍被保留在阱中的概率，见图 5。

**解读（编者补充）：** 图 5 已移到正文 S017 之后，便于在首次实质讨论反俘获时直接读图。其原始位置为 PDF 第 9 页。


<a id="section-appendix2"></a>

## 附录 A2：标准 LDU 逐次实验数据


<a id="S043"></a>

**Source:** p.9 S043 · [原 PDF](original.pdf#page=9)

**Original:** For completion and clarity, we include a logic table with the results of the standard LDU experiment in Table II.

**中文:** 为求完整与清楚，我们在表 II 中给出包含标准 LDU 实验结果的逻辑表。


<a id="S044"></a>

**Source:** p.9, 10 S044 · [原 PDF](original.pdf#page=9)

**Original:** Additionally, we provide further details on the difference between atom loss identification accuracy of the standard LDU in the case of intentionally prepared absent atoms and accidentally lost atoms. When we analyze the atom absent case of the standard LDU in only the instances where the data atom was intentionally prepared as absent, we find that the ancilla correctly reports the data atom as absent in 865/901 ≈ 96% of shots, slightly better than the aggregate result of 919/984 ≈ 93.4%. This indicates that when the data atom is absent prior to the LDU, the resulting ancilla state accuracy is slightly better. On the other hand, the reduction in accuracy overall (from contribution of the accidental losses) is indicative of atom loss errors during or after the LDU, which could allow for unknown propagation of errors after the atom loss event. In the 83 cases where the data atom was initially loaded, but lost before the final readout, the ancilla result reported the data atom as absent in 54 cases and present in 29 cases. These values are an indicator of when accidental atom loss is likely to occur in our system (before vs during or after the LDU).

**中文:** 另外，我们进一步说明标准 LDU 在“有意制备为缺失的原子”和“意外丢失的原子”两种情况下，原子丢失识别准确率的区别。只分析数据原子被有意制备为不存在的实验时，辅助原子在 865/901≈96% 次实验中正确报告数据原子不存在，略优于汇总结果 919/984≈93.4%。这表明当数据原子在 LDU 之前就不存在时，辅助末态准确率略高。另一方面，意外丢失拉低了总体准确率，这提示部分丢失发生在 LDU 期间或之后，此时原子丢失后可能发生未知的误差传播。在 83 次数据原子起初装载、但在最终读出前丢失的实验中，辅助原子有 54 次报告数据不存在、29 次报告数据存在。这些数值可提示本系统意外丢失更可能发生的时段，即 LDU 之前，或 LDU 期间/之后。

**解读（编者补充）：** 这不是只靠末态就能精确确定丢失时刻的时间分辨实验。54/83≈65.1% 比 865/901≈96.0% 低，说明将所有缺失都视为“门前已丢失”会混淆时序和检测误差。


<a id="T002"></a>

<a id="C102"></a>

### 表 II：标准 LDU 的全部 2,000 次实验

**Source:** p.10 T002 · [原 PDF](original.pdf#page=10)

![表 II：标准 LDU 的全部 2,000 次实验](assets/table2.png)

**Original:** TABLE II: Logic table and results for standard LDU experiment. In a total of 1000 shots of the experiment each, we attempt to prepare the data atom as present or absent (ancilla atom always intended to be present). For each shot, the LLSD outcome for the data atom (first column) and ancilla atom (second column) determine the our interpretation of the result (third column). Total number of shots for each outcome (N) are tabulated in the fourth column.

**中文:** 表 II：标准 LDU 实验的逻辑表与结果。数据原子意图制备为存在、或不存在的两类实验，各执行 1,000 次；辅助原子始终意图制备为存在。每次实验中，数据原子的 LLSD 结果（第 1 列）和辅助原子的 LLSD 结果（第 2 列）决定如何解释结果（第 3 列），每种结果的总实验次数 N 列于第 4 列。


| 数据原子 / Data | 辅助原子 / Ancilla | 解释 / Result | N |
| --- | --- | --- | --- |
| 存在 / Present | 0 | 正确报存在 | 765 |
| 存在 / Present | 1 | 误报缺失 | 49 |
| 存在 / Present | neither | 后选择排除 | 84 |
| 缺失 / Absent | 0 | 误报存在 | 65 |
| 缺失 / Absent | 1 | 正确报缺失 | 919 |
| 缺失 / Absent | neither | 后选择排除 | 118 |

**解读（编者补充）：** 六行总和 2,000。辅助保留 1,798 次，排除 202 次。表中末态数据原子“存在”只有 898 次，尽管尝试装载了 1,000 次，说明实际丢失与制备意图应区分。


<a id="section-appendix3"></a>

## 附录 A3：纠缠门脉冲与酉变换


<a id="S045"></a>

**Source:** p.10 S045 · [原 PDF](original.pdf#page=10)

**Original:** The entangling gate throughout this work is the inner three pulses of Ref. [39, 40]. When possible, we choose the phase ( ϕ) of the spin echo pulse (global single-qubit π-pulse) such that the circuit is first-order robust to pulse area errors in the single-qubit laser [82].

**中文:** 本工作使用的纠缠门，是文献 [39, 40] 脉冲序列中间的三个脉冲。在可能时，我们选择自旋回波脉冲——全局单比特 π 脉冲——的相位 ϕ，使电路对单比特激光脉冲面积误差具有一阶鲁棒性 [82]。

**解读（编者补充）：** 回波的作用是抵消不需要的单粒子光移相位。选相位还可减弱单比特脉冲面积误差，但这并不自动消除所有双比特相位误差。


<a id="F006"></a>

<a id="C006"></a>

### 图 6：纠缠门的回波脉冲序列

**Source:** p.10 F006 · [原 PDF](original.pdf#page=10)

![图 6：纠缠门的回波脉冲序列](assets/fig6.png)

**Placed near:** S009；图注 C006。

**Original:** FIG. 6: The entangling gate used in this work is composed of two UV ramp pulses ( Rzz( θ/2)) with a global single-qubit π pulse between, implementing the unitary Rzz(θ)Rϕ(π). Note that during the Rzz( π/4 ) pulses, additional uncalibrated single-particle phases are accumulated, but their contributions are removed with the echo pulse.

**中文:** 图 6：本文纠缠门由两个紫外渐变脉冲 Rzz(θ/2) 与其间一个全局单比特 π 脉冲组成，实现酉变换 Rzz(θ)Rϕ(π)。注意 Rzz(π/4) 脉冲期间还积累了未标定的单粒子相位，但这些贡献被回波脉冲消除。

**解读（编者补充）：** 图中两条线上的 Rϕ(π) 表示两个原子均受同一全局脉冲。不能把这个全局 π 脉冲漏掉后再推导整个 LDU 的输出。


<a id="section-appendix4"></a>

## 附录 A4：Bell 态保真度测量


<a id="S046"></a>

**Source:** p.10 S046 · [原 PDF](original.pdf#page=10)

**Original:** Data used in determining the two-qubit gate fidelity reported in this work is included in Fig. 7. We note that the fit to the parity oscillation uses Gaussian-distributed errors (Wald intervals), and may slightly overestimate contrast [66]. As discussed in the main text, these results include “natural” postselection against Rydberg leakage errors via anti-trapping and postselection against atom loss errors with LLSD. Fidelity (F) is assessed using population measurements and parity contrast according to [41–44]

**中文:** 本文用来确定双比特门保真度的数据见图 7。需要指出，奇偶振荡拟合采用高斯分布误差（Wald 区间），可能略微高估对比度 [66]。正如正文所述，这些结果包含通过反俘获对里德伯泄漏误差的“自然”后选择，以及利用 LLSD 对原子丢失误差的后选择。保真度 F 按文献 [41–44]，利用布居测量和奇偶对比度来估算：

**解读（编者补充）：** 统计口径有两层：图上点的区间为 Wilson 区间，振幅拟合却用了高斯误差。作者主动提示可能的偏差，因此不要对小数点后的差异过度解读。


<a id="E001"></a>

### 式 A1：Bell 态保真度

**Source:** p.10 E001 · [原 PDF](original.pdf#page=10)

![式 A1：Bell 态保真度](assets/equation_A1.png)

**Original:** F = (ρ₀₀ + ρ₁₁)/2 + A/2. (A1)

**中文:** F = (ρ₀₀ + ρ₁₁)/2 + A/2。（A1）

**解读（编者补充）：** 前半项测量落在目标偶宇称子空间的权重，后半项通过相位扫描估计相干项。只有布居正确还不够；没有相干项的经典混合态不能冒充高保真 Bell 态。


<a id="S047"></a>

**Source:** p.10 S047 · [原 PDF](original.pdf#page=10)

**Original:** where A is the fitted parity contrast and ρii is the measured population in the |ii⟩ state.

**中文:** 其中 A 是拟合得到的奇偶对比度，ρᵢᵢ 是测得的 |ii⟩ 态布居。


<a id="F007"></a>

<a id="C007"></a>

### 图 7：用重复纠缠门估计保真度

**Source:** p.10 F007 · [原 PDF](original.pdf#page=10)

![图 7：用重复纠缠门估计保真度](assets/fig7.png)

**Placed near:** S009；图注 C007。

**Original:** FIG. 7: Bell state fidelity measurement via parity scan of a final Rϕ( π/2 ) pulse and population measurements for 1, 5, and 9 of the Rzz( π/2 )Ry(π) gate. (a) Parity scan example data for 1 entangling gate applied. Displayed errorbars are 68% Wilson score confidence intervals. (b) Fidelity as a function of the number of loops is fit to an exponential with a decay constant of 30(5) loops. Errorbars are derived from 68% Wilson score intervals on population measurements and fitting uncertainty on the parity contrast.

**中文:** 图 7：通过扫描最后一个 Rϕ(π/2) 脉冲的相位并测量布居，对分别施加 1、5、9 个 Rzz(π/2)Ry(π) 门后的 Bell 态保真度进行测量。（a）施加一个纠缠门时的奇偶扫描示例。图中误差条为 68% Wilson 得分置信区间。（b）将保真度随循环次数的变化拟合为指数衰减，得到衰减常数为 30(5) 个循环。误差条来自布居测量的 68% Wilson 得分区间，以及奇偶对比度的拟合不确定度。

**解读（编者补充）：** 粗略由 exp(−1/30)≈0.967 可理解文中门保真度估计的量级。该估计依赖重复门衰减模型和后选择，不应无条件等同于随机基准或完整过程层析所得的门误差。


<a id="section-appendix5"></a>

## 附录 A5：辅助原子丢失导致的失败


<a id="S048"></a>

**Source:** p.11 S048 · [原 PDF](original.pdf#page=11)

**Original:** Here we consider the failure rates of the LDUs due to ancilla atom loss before the LDU, ignoring the errors caused by the gates in the LDUs and measurements. A standard LDU cannot detect data qubit leakage in the event of ancilla loss. With a three-outcome measurement, ancilla loss can be detected, which means even though the LDU fails, the failure itself can be detected. With a two outcome measurement, we cannot detect when data leakage happens, but this can be circumvented by multiple rounds of LDUs. In either scenario, while the single round of LDU fails, the data qubit is preserved in the data atom, making repeated measurements possible.

**中文:** 这里分析 LDU 执行前辅助原子丢失导致的失败率，忽略 LDU 中的门和测量本身引起的误差。辅助原子丢失时，标准 LDU 无法检测数据量子比特泄漏。使用三结果测量可以检测辅助原子缺失，因此即便 LDU 失败，也能检测到这次失败。两结果测量不能判明数据泄漏何时发生，但可以通过多轮 LDU 绕开这一问题。两种情况下，虽然单轮 LDU 失败，数据量子比特仍保留在数据原子中，因此可以重复测量。

**解读（编者补充）：** 这段强调“失败可被标记”和“数据可保留”，不是检测成功。实际重试还要计算等待时的退相干、额外运输以及再次失败概率。


<a id="S049"></a>

**Source:** p.11 S049 · [原 PDF](original.pdf#page=11)

**Original:** For the SWAP LDU, if the ancilla atom is missing, the entangling gates do not work. When the data atom is measured, it results in irretrievable loss of encoded information, in addition to a new leaked data qubit. This could be catastrophic if ancilla loss rates are high. Since fresh ancilla loss rates are quite low in state-of-the-art systems, we expect this to be insignificant. A thorough analysis of this trade off in a fault-tolerance setting would be necessary before large scale implementations. In addition, three outcome measurement can actively measure the original data atom loss while it is only inferred in a two-outcome measurement. This extra information could be useful in designing error correction decoders.

**中文:** 对于 SWAP LDU，如果辅助原子缺失，纠缠门就无法正常工作。测量数据原子时，会造成编码信息不可恢复地丢失，而且新的数据量子比特也处于泄漏状态。若辅助原子丢失率较高，这可能是灾难性的。不过，由于先进系统中新鲜辅助原子的丢失率很低，作者预计其影响不显著。大规模实现之前，必须在容错场景中详细分析这一权衡。此外，三结果测量能主动测量原始数据原子的丢失，而两结果测量只能间接推断；这份额外信息可能有助于设计纠错解码器。

**解读（编者补充）：** “不可恢复”指单模块中未编码未知态的信息。若数据原本是某个纠错码的一部分，逻辑信息仍可能由其余物理比特和测量记录恢复；这需要完整编码和解码分析。


<a id="section-appendix6"></a>

## 附录 A6：标准 LDU 的扩展矩阵


<a id="S050"></a>

**Source:** p.11 S050 · [原 PDF](original.pdf#page=11)

**Original:** Here we provide the process matrix for the standard LDU. The data atom may be in states {0, 1, ℓ}, where |ℓ⟩ represents leakage out of the qubit subspace. In the case that the data atom has not leaked, the LDU performs the identity, and in the case that the data atom has leaked, the LDU performs a bit flip on the ancilla. An unimportant phase ( ϕ) may accompany the bit flip and has no logical consequence on the interpretation of the result. See Fig. 8 for compilations of LDUs using global rotations for neutral atom specific gates.

**中文:** 这里给出标准 LDU 的过程矩阵。数据原子可处于 {0,1,ℓ}，其中 |ℓ⟩ 表示泄漏出量子比特子空间。数据原子未泄漏时，LDU 执行恒等操作；数据原子泄漏时，对辅助原子执行比特翻转。该比特翻转可能伴随一个不重要的相位 ϕ，但不影响结果解释。图 8 给出了面向中性原子特定门、使用全局旋转的 LDU 编译方案。

**解读（编者补充）：** 原文称 process matrix；这里展示的是扩展希尔伯特空间中的作用矩阵，并非量子过程层析常用的 χ 矩阵。简化为单个 |ℓ⟩ 的模型隐含非计算态对控制的理想响应。


<a id="E002"></a>

### 式 A2：标准 LDU 在扩展空间中的矩阵

**Source:** p.11 E002 · [原 PDF](original.pdf#page=11)

![式 A2：标准 LDU 在扩展空间中的矩阵](assets/equation_A2.png)

**Original:** Basis: {00, 01, 10, 11, ℓ0, ℓ1}. The upper 4 × 4 block is I₄; the lower 2 × 2 block is [[0, exp(iϕ)], [exp(−iϕ), 0]]; all other entries are zero. (A2)

**中文:** 按基底 {00,01,10,11,ℓ0,ℓ1} 排列，左上 4×4 块为 I₄，右下 2×2 块为 [[0,e^(iϕ)],[e^(−iϕ),0]]，其余元素为零。（A2）

**解读（编者补充）：** 矩阵的计算空间块恒等，泄漏块翻转辅助态。对辅助 Z 基读出而言，翻转所伴随的相位不改变概率。矩阵不包括辅助原子自身缺失，也不包括 LDU 执行期间发生的新泄漏。


<a id="section-appendix7"></a>

## 附录 A7：低损耗态检测


<a id="S051"></a>

**Source:** p.11 S051 · [原 PDF](original.pdf#page=11)

**Original:** Low-loss state detection is performed as in the fiber-coupled version of Ref. [35]. Fluorescence from each trap site is individually fiber coupled (see Fig. 2.8 of Ref. [34]) and delivered to detectors. In the first stage of detection, a probe laser beam resonant with the 6 S1/2, F = 4 to 6P3/2, F ′ = 5 transition is turned on such that the |1⟩ qubit state scatters photons in a closed cycling transition while the |0⟩ qubit state remains dark. In the second stage, a repump beam (resonant with 6 S1/2, F = 3 to 6 P3/2, F ′ = 4) and 3D Doppler cooling beams are turned on alternating with the probe beam such that atoms that were initially in either qubit state are pumped into the bright manifold and scatter photons. During this stage, the detector is gated to be active only during the probe beam illumination times to avoid background scatter from the 3D cooling beams. In both stages, the bright and dark photon count distributions are separated by simple thresholding. If above threshold counts are detected in the first stage of detection, we infer the atom was in the |1⟩ state. If above threshold counts are detected in only the second stage, we infer the atom was in the |0⟩ state. If below threshold counts are detected in both stages, we infer the atom was absent.

**中文:** LLSD 按文献 [35] 的光纤耦合版本实施。各阱位荧光分别耦合进光纤（见文献 [34] 图 2.8）后送到探测器。第一阶段打开与 6S₁/₂,F=4→6P₃/₂,F′=5 跃迁共振的探测激光，使量子比特 |1⟩ 通过闭合循环跃迁散射光子，而 |0⟩ 保持暗。第二阶段，将与 6S₁/₂,F=3→6P₃/₂,F′=4 共振的再泵浦光，以及三维多普勒冷却光，与探测光交替开启，使最初处于任一计算态的原子都被泵浦到亮态流形并散射光子。该阶段对探测器作门控，仅在探测光照射时开启，以避免三维冷却光的背景散射。两个阶段都用简单阈值区分亮、暗光子计数分布。若第一阶段计数高于阈值，推断原子初态为 |1⟩；若仅第二阶段计数高于阈值，推断初态为 |0⟩；若两阶段计数都低于阈值，则推断原子不存在。

**解读（编者补充）：** 可记成“两次问答”：第一次问是不是亮的 |1⟩，第二次问原子到底还在不在。三结果是由两阶段探测联合推断得到，不是单次探测器天然输出三个内态标签。


<a id="section-references"></a>

## 参考文献与注释 / References and notes


<a id="R001"></a>

**Source:** p.12 R001 · [原 PDF](original.pdf#page=12)

**Original:** [1] I. H. Deutsch, G. K. Brennen, and P. S. Jessen, Fortschritte der Physik 48, 925–943 (2000).

**中文:** 文献 [1]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R002"></a>

**Source:** p.12 R002 · [原 PDF](original.pdf#page=12)

**Original:** [2] D. Bluvstein, H. Levine, G. Semeghini, T. T. Wang, S. Ebadi, M. Kalinowski, A. Keesling, N. Maskara, H. Pichler, M. Greiner, V. Vuleti´ c, and M. D. Lukin, Nature 604, 451 (2022).

**中文:** 文献 [2]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R003"></a>

**Source:** p.12 R003 · [原 PDF](original.pdf#page=12)

**Original:** [3] H. J. Manetsch, G. Nomura, E. Bataille, K. H. Leung, X. Lv, and M. Endres, “A tweezer array with 6100 highly coherent atomic qubits,” (2024), arXiv:2403.12021 [quant-ph].

**中文:** 文献 [3]：标题译为“包含 6,100 个高相干原子量子比特的光镊阵列”。作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R004"></a>

**Source:** p.12 R004 · [原 PDF](original.pdf#page=12)

**Original:** [4] M. A. Norcia, H. Kim, W. B. Cairncross, M. Stone, A. Ryou, M. Jaffe, M. O. Brown, K. Barnes, P. Battaglino, T. C. Bohdanowicz, A. Brown, K. Cassella, C.-A. Chen, R. Coxe, D. Crow, J. Epstein, C. Griger, E. Halperin, F. Hummel, A. M. W. Jones, J. M. Kindem, J. King, K. Kotru, J. Lauigan, M. Li, M. Lu, E. Megidish, J. Marjanovic, M. Mc- Donald, T. Mittiga, J. A. Muniz, S. Narayanaswami, C. Nishiguchi, T. Paule, K. A. Pawlak, L. S. Peng, K. L. Pudenz, D. Rodr´ ıguez P´ erez, A. Smull, D. Stack, M. Urbanek, R. J. M. van de Veerdonk, Z. Vendeiro, L. Wadleigh, T. Wilkason, T.-Y. Wu, X. Xie, E. Zalys- Geller, X. Zhang, and B. J. Bloom, PRX Quantum 5, 030316 (2024).

**中文:** 文献 [4]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R005"></a>

**Source:** p.12 R005 · [原 PDF](original.pdf#page=12)

**Original:** [5] S. Anand, C. E. Bradley, R. White, V. Ramesh, K. Singh, and H. Bernien, Nature Physics (2024), 10.1038/s41567- 024-02638-2.

**中文:** 文献 [5]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R006"></a>

**Source:** p.12 R006 · [原 PDF](original.pdf#page=12)

**Original:** [6] B. Zhang, P. Peng, A. Paul, and J. D. Thompson, Optica 11, 227 (2024).

**中文:** 文献 [6]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R007"></a>

**Source:** p.12 R007 · [原 PDF](original.pdf#page=12)

**Original:** [7] J. W. Lis, A. Senoo, W. F. McGrew, F. R¨ onchen, A. Jenkins, and A. M. Kaufman, Phys. Rev. X 13, 041035 (2023).

**中文:** 文献 [7]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R008"></a>

**Source:** p.12 R008 · [原 PDF](original.pdf#page=12)

**Original:** [8] S. Ma, A. P. Burgers, G. Liu, J. Wilson, B. Zhang, and J. D. Thompson, Physical Review X 12 (2022), 10.1103/physrevx.12.021028.

**中文:** 文献 [8]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R009"></a>

**Source:** p.12 R009 · [原 PDF](original.pdf#page=12)

**Original:** [9] B. Nikolov, E. Diamond-Hitchcock, J. Bass, N. L. R. Spong, and J. D. Pritchard, Phys. Rev. Lett. 131, 030602 (2023).

**中文:** 文献 [9]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R010"></a>

**Source:** p.12 R010 · [原 PDF](original.pdf#page=12)

**Original:** [10] L. Pause, L. Sturm, M. Mittenb¨ uhler, S. Amann, T. Preuschoff, D. Sch¨ affner, M. Schlosser, and G. Birkl, Optica 11, 222 (2024).

**中文:** 文献 [10]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R011"></a>

**Source:** p.12 R011 · [原 PDF](original.pdf#page=12)

**Original:** [11] A. Urech, I. H. A. Knottnerus, R. J. C. Spreeuw, and F. Schreck, Phys. Rev. Res. 4, 023245 (2022).

**中文:** 文献 [11]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R012"></a>

**Source:** p.12 R012 · [原 PDF](original.pdf#page=12)

**Original:** [12] R. Tao, M. Ammenwerth, F. Gyger, I. Bloch, and J. Zeiher, Phys. Rev. Lett. 133, 013401 (2024).

**中文:** 文献 [12]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R013"></a>

**Source:** p.12 R013 · [原 PDF](original.pdf#page=12)

**Original:** [13] A. G. Radnaev, W. C. Chung, D. C. Cole, D. Mason, T. G. Ballance, M. J. Bedalov, D. A. Belknap, M. R. Berman, M. Blakely, I. L. Bloomfield, P. D. Buttler, C. Campbell, A. Chopinaud, E. Copenhaver, M. K. Dawes, S. Y. Eubanks, A. J. Friss, D. M. Garcia, J. Gilbert, M. Gillette, P. Goiporia, P. Gokhale, J. Goldwin, D. Goodwin, T. M. Graham, C. Guttormsson, G. T. Hickman, L. Hurtley, M. Iliev, E. B. Jones, R. A. Jones, K. W. Kuper, T. B. Lewis, M. T. Lichtman, F. Majdeteimouri, J. J. Mason, J. K. McMaster, J. A. Miles, P. T. Mitchell, J. D. Murphree, N. A. Neff-Mallon, T. Oh, V. Omole, C. P. Simon, N. Pederson, M. A. Perlin, A. Reiter, R. Rines, P. Romlow, A. M. Scott, D. Stiefvater, J. R. Tanner, A. K. Tucker, I. V. Vinogradov, M. L. Warter, M. Yeo, M. Saffman, and T. W. Noel, “A universal neutral-atom quantum computer with individual optical addressing and non-destructive readout,” (2024), arXiv:2408.08288 [quant-ph].

**中文:** 文献 [13]：标题译为“具有单独光学寻址与非破坏读出的通用中性原子量子计算机”。作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R014"></a>

**Source:** p.12 R014 · [原 PDF](original.pdf#page=12)

**Original:** [14] D. Bluvstein, S. J. Evered, A. A. Geim, S. H. Li, H. Zhou, T. Manovitz, S. Ebadi, M. Cain, M. Kalinowski, D. Hangleiter, J. P. Bonilla Ataides, N. Maskara, I. Cong, X. Gao, P. Sales Rodriguez, T. Karolyshyn, G. Semeghini, M. J. Gullans, M. Greiner, V. Vuleti´ c, and M. D. Lukin, Nature 626, 58 (2024).

**中文:** 文献 [14]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R015"></a>

**Source:** p.12 R015 · [原 PDF](original.pdf#page=12)

**Original:** [15] I. Cong, H. Levine, A. Keesling, D. Bluvstein, S.-T. Wang, and M. D. Lukin, Phys. Rev. X12, 021049 (2022).

**中文:** 文献 [15]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R016"></a>

**Source:** p.12 R016 · [原 PDF](original.pdf#page=12)

**Original:** [16] Y. Wu, S. Kolkowitz, S. Puri, and J. D. Thompson, Nature communications 13, 4657 (2022).

**中文:** 文献 [16]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R017"></a>

**Source:** p.12 R017 · [原 PDF](original.pdf#page=12)

**Original:** [17] S. Omanakuttan, V. Buchemmavari, J. A. Gross, I. H. Deutsch, and M. Marvian, PRX Quantum 5, 020355 (2024).

**中文:** 文献 [17]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R018"></a>

**Source:** p.12 R018 · [原 PDF](original.pdf#page=12)

**Original:** [18] S. J. Evered, D. Bluvstein, M. Kalinowski, S. Ebadi, T. Manovitz, H. Zhou, S. H. Li, A. A. Geim, T. T. Wang, N. Maskara, H. Levine, G. Semeghini, M. Greiner, V. Vuleti´ c, and M. D. Lukin, Nature622, 268 (2023).

**中文:** 文献 [18]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R019"></a>

**Source:** p.12 R019 · [原 PDF](original.pdf#page=12)

**Original:** [19] S. Ma, G. Liu, P. Peng, B. Zhang, S. Jandura, J. Claes, A. P. Burgers, G. Pupillo, S. Puri, and J. D. Thompson, Nature 622, 279 (2023).

**中文:** 文献 [19]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R020"></a>

**Source:** p.12 R020 · [原 PDF](original.pdf#page=12)

**Original:** [20] P. Aliferis and B. M. Terhal, Quantum Info. Comput. 7, 139–156 (2007).

**中文:** 文献 [20]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R021"></a>

**Source:** p.12 R021 · [原 PDF](original.pdf#page=12)

**Original:** [21] M. Suchara, A. W. Cross, and J. M. Gambetta, in 2015 IEEE International Symposium on Information Theory (ISIT) (IEEE, 2015) pp. 1119–1123.

**中文:** 文献 [21]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R022"></a>

**Source:** p.12 R022 · [原 PDF](original.pdf#page=12)

**Original:** [22] S. Omanakuttan, V. Buchemmavari, M. J. Martin, and I. H. Deutsch, “Coherence preserving leakage detection and cooling in alkaline earth atoms,” (2024), arXiv:2410.23430 [quant-ph].

**中文:** 文献 [22]：标题译为“类碱土原子中保持相干性的泄漏检测与冷却”。作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R023"></a>

**Source:** p.12 R023 · [原 PDF](original.pdf#page=12)

**Original:** [23] P. Scholl, A. L. Shaw, R. B.-S. Tsai, R. Finkelstein, J. Choi, and M. Endres, Nature 622, 273 (2023).

**中文:** 文献 [23]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R024"></a>

**Source:** p.12 R024 · [原 PDF](original.pdf#page=12)

**Original:** [24] P. Niroula, J. Dolde, X. Zheng, J. Bringewatt, A. Ehrenberg, K. C. Cox, J. Thompson, M. J. Gullans, S. Kolkowitz, and A. V. Gorshkov, “Quantum sensing with erasure qubits,” (2023), arXiv:2310.01512 [quantph].

**中文:** 文献 [24]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R025"></a>

**Source:** p.12 R025 · [原 PDF](original.pdf#page=12)

**Original:** [25] J. Preskill, in Introduction to quantum computation and information (World Scientific, 1998) pp. 213–269.

**中文:** 文献 [25]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R026"></a>

**Source:** p.12 R026 · [原 PDF](original.pdf#page=12)

**Original:** [26] D. Gottesman, Stabilizer codes and quantum error correction (California Institute of Technology, 1997).

**中文:** 文献 [26]：标题译为“稳定子码与量子纠错”。作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R027"></a>

**Source:** p.12, 13 R027 · [原 PDF](original.pdf#page=12)

**Original:** [27] S. A. Moses, C. H. Baldwin, M. S. Allman, R. Ancona, L. Ascarrunz, C. Barnes, J. Bartolotta, B. Bjork, P. Blanchard, M. Bohn, J. G. Bohnet, N. C. Brown, N. Q. Burdick, W. C. Burton, S. L. Campbell, J. P. Campora, C. Carron, J. Chambers, J. W. Chan, Y. H. Chen, A. Chernoguzov, E. Chertkov, J. Colina, J. P. Curtis, R. Daniel, M. DeCross, D. Deen, C. Delaney, J. M. Dreiling, C. T. Ertsgaard, J. Esposito, B. Estey, M. Fabrikant, C. Figgatt, C. Foltz, M. Foss-Feig, D. Francois, J. P. Gaebler, T. M. Gatterman, C. N. Gilbreth, J. Giles, E. Glynn, A. Hall, A. M. Hankin, A. Hansen, D. Hayes, B. Higashi, I. M. Hoffman, B. Horning, J. J. Hout, R. Jacobs, J. Johansen, L. Jones, J. Karcz, T. Klein, P. Lauria, P. Lee, D. Liefer, S. T. Lu, D. Lucchetti, C. Lytle, A. Malm, M. Matheny, B. Mathewson, K. Mayer, D. B. Miller, M. Mills, B. Neyenhuis, L. Nugent, S. Olson, J. Parks, G. N. Price, Z. Price, M. Pugh, A. Ransford, A. P. Reed, C. Roman, M. Rowe, C. Ryan-Anderson, S. Sanders, J. Sedlacek, P. Shevchuk, P. Siegfried, T. Skripka, B. Spaun, R. T. Sprenkle, R. P. Stutz, M. Swallows, R. I. Tobey, A. Tran, T. Tran, E. Vogt, C. Volin, J. Walker, A. M. Zolot, and J. M. Pino, Phys. Rev. X 13, 041052 (2023).

**中文:** 文献 [27]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R028"></a>

**Source:** p.13 R028 · [原 PDF](original.pdf#page=13)

**Original:** [28] Z. Chen, J. Kelly, C. Quintana, R. Barends, B. Campbell, Y. Chen, B. Chiaro, A. Dunsworth, A. G. Fowler, E. Lucero, E. Jeffrey, A. Megrant, J. Mutus, M. Neeley, C. Neill, P. J. J. O’Malley, P. Roushan, D. Sank, A. Vainsencher, J. Wenner, T. C. White, A. N. Korotkov, and J. M. Martinis, Phys. Rev. Lett. 116, 020501 (2016).

**中文:** 文献 [28]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R029"></a>

**Source:** p.13 R029 · [原 PDF](original.pdf#page=13)

**Original:** [29] R. Stricker, D. Vodola, A. Erhard, L. Postler, M. Meth, M. Ringbauer, P. Schindler, T. Monz, M. M¨ uller, and R. Blatt, Nature 585, 207 (2020).

**中文:** 文献 [29]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R030"></a>

**Source:** p.13 R030 · [原 PDF](original.pdf#page=13)

**Original:** [30] M. McEwen, D. Kafri, Z. Chen, J. Atalaya, K. J. Satzinger, C. Quintana, P. V. Klimov, D. Sank, C. Gidney, A. G. Fowler, F. Arute, K. Arya, B. Buckley, B. Burkett, N. Bushnell, B. Chiaro, R. Collins, S. Demura, A. Dunsworth, C. Erickson, B. Foxen, M. Giustina, T. Huang, S. Hong, E. Jeffrey, S. Kim, K. Kechedzhi, F. Kostritsa, P. Laptev, A. Megrant, X. Mi, J. Mutus, O. Naaman, M. Neeley, C. Neill, M. Niu, A. Paler, N. Redd, P. Roushan, T. C. White, J. Yao, P. Yeh, A. Zalcman, Y. Chen, V. N. Smelyanskiy, J. M. Martinis, H. Neven, J. Kelly, A. N. Korotkov, A. G. Petukhov, and R. Barends, Nature Communications 12, 1761 (2021).

**中文:** 文献 [30]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R031"></a>

**Source:** p.13 R031 · [原 PDF](original.pdf#page=13)

**Original:** [31] K. C. Miao, M. McEwen, J. Atalaya, D. Kafri, L. P. Pryadko, A. Bengtsson, A. Opremcak, K. J. Satzinger, Z. Chen, P. V. Klimov, C. Quintana, R. Acharya, K. Anderson, M. Ansmann, F. Arute, K. Arya, A. Asfaw, J. C. Bardin, A. Bourassa, J. Bovaird, L. Brill, B. B. Buckley, D. A. Buell, T. Burger, B. Burkett, N. Bushnell, J. Campero, B. Chiaro, R. Collins, P. Conner, A. L. Crook, B. Curtin, D. M. Debroy, S. Demura, A. Dunsworth, C. Erickson, R. Fatemi, V. S. Ferreira, L. F. Burgos, E. Forati, A. G. Fowler, B. Foxen, G. Garcia, W. Giang, C. Gidney, M. Giustina, R. Gosula, A. G. Dau, J. A. Gross, M. C. Hamilton, S. D. Harrington, P. Heu, J. Hilton, M. R. Hoffmann, S. Hong, T. Huang, A. Huff, J. Iveland, E. Jeffrey, Z. Jiang, C. Jones, J. Kelly, S. Kim, F. Kostritsa, J. M. Kreikebaum, D. Landhuis, P. Laptev, L. Laws, K. Lee, B. J. Lester, A. T. Lill, W. Liu, A. Locharla, E. Lucero, S. Martin, A. Megrant, X. Mi, S. Montazeri, A. Morvan, O. Naaman, M. Neeley, C. Neill, A. Nersisyan, M. Newman, J. H. Ng, A. Nguyen, M. Nguyen, R. Potter, C. Rocque, P. Roushan, K. Sankaragomathi, H. F. Schurkus, C. Schuster, M. J. Shearn, A. Shorter, N. Shutty, V. Shvarts, J. Skruzny, W. C. Smith, G. Sterling, M. Szalay, D. Thor, A. Torres, T. White, B. W. K. Woo, Z. J. Yao, P. Yeh, J. Yoo, G. Young, A. Zalcman, N. Zhu, N. Zobrist, H. Neven, V. Smelyanskiy, A. Petukhov, A. N. Korotkov, D. Sank, and Y. Chen, Nature Physics 19, 1780 (2023).

**中文:** 文献 [31]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R032"></a>

**Source:** p.13 R032 · [原 PDF](original.pdf#page=13)

**Original:** [32] N. C. Brown, A. Cross, and K. R. Brown, in 2020 IEEE International Conference on Quantum Computing and Engineering (QCE) (IEEE Computer Society, Los Alamitos, CA, USA, 2020) pp. 286–294.

**中文:** 文献 [32]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R033"></a>

**Source:** p.13 R033 · [原 PDF](original.pdf#page=13)

**Original:** [33] A. Fuhrmanek, R. Bourgain, Y. R. P. Sortais, and A. Browaeys, Phys. Rev. Lett. 106, 133003 (2011).

**中文:** 文献 [33]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R034"></a>

**Source:** p.13 R034 · [原 PDF](original.pdf#page=13)

**Original:** [34] A. Hankin, Rydberg Excitation of Single Atoms for Applications in Quantum Information and Metrology, Ph.D. thesis, University of New Mexico (2015).

**中文:** 文献 [34]：标题译为“面向量子信息与计量应用的单原子里德伯激发（博士论文）”。作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R035"></a>

**Source:** p.13 R035 · [原 PDF](original.pdf#page=13)

**Original:** [35] M. N. H. Chow, B. J. Little, and Y.-Y. Jau, Phys. Rev. A 108, 032407 (2023).

**中文:** 文献 [35]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R036"></a>

**Source:** p.13 R036 · [原 PDF](original.pdf#page=13)

**Original:** [36] T. A. Savard, K. M. O’Hara, and J. E. Thomas, Phys. Rev. A 56, R1095 (1997).

**中文:** 文献 [36]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R037"></a>

**Source:** p.13 R037 · [原 PDF](original.pdf#page=13)

**Original:** [37] M. Schulz, Tightly confined atoms in optical dipole traps , Ph.D. thesis, University of Innsbruck (2002).

**中文:** 文献 [37]：标题译为“光学偶极阱中的紧束缚原子（博士论文）”。作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R038"></a>

**Source:** p.13 R038 · [原 PDF](original.pdf#page=13)

**Original:** [38] T. Keating, R. L. Cook, A. M. Hankin, Y.-Y. Jau, G. W. Biedermann, and I. H. Deutsch, Phys. Rev. A 91, 012337 (2015).

**中文:** 文献 [38]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R039"></a>

**Source:** p.13 R039 · [原 PDF](original.pdf#page=13)

**Original:** [39] A. Mitra, M. J. Martin, G. W. Biedermann, A. M. Marino, P. M. Poggi, and I. H. Deutsch, Phys. Rev. A 101, 030301 (2020).

**中文:** 文献 [39]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R040"></a>

**Source:** p.13 R040 · [原 PDF](original.pdf#page=13)

**Original:** [40] M. J. Martin, Y.-Y. Jau, J. Lee, A. Mitra, I. H. Deutsch, and G. W. Biedermann, “A Mølmer-Sørensen Gate with Rydberg-Dressed Atoms,” (2021), arXiv:2111.14677 [quant-ph].

**中文:** 文献 [40]：标题译为“里德伯缀饰原子的 Mølmer–Sørensen 门”。作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R041"></a>

**Source:** p.13 R041 · [原 PDF](original.pdf#page=13)

**Original:** [41] C. A. Sackett, D. Kielpinski, B. E. King, C. Langer, V. Meyer, C. J. Myatt, M. Rowe, Q. A. Turchette, W. M. Itano, D. J. Wineland, and C. Monroe, Nature 404, 256 (2000).

**中文:** 文献 [41]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R042"></a>

**Source:** p.13 R042 · [原 PDF](original.pdf#page=13)

**Original:** [42] K. Kim, M.-S. Chang, R. Islam, S. Korenblit, L.-M. Duan, and C. Monroe, Phys. Rev. Lett. 103, 120502 (2009).

**中文:** 文献 [42]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R043"></a>

**Source:** p.13 R043 · [原 PDF](original.pdf#page=13)

**Original:** [43] T. A. Manning, Quantum Information Processing with Trapped Ion Chains , Ph.D. thesis, University of Maryland, College Park (2014).

**中文:** 文献 [43]：标题译为“使用囚禁离子链进行量子信息处理（博士论文）”。作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R044"></a>

**Source:** p.13 R044 · [原 PDF](original.pdf#page=13)

**Original:** [44] C. Figgatt, A. Ostrander, N. M. Linke, K. A. Landsman, D. Zhu, D. Maslov, and C. Monroe, Nature 572, 368 (2019).

**中文:** 文献 [44]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R045"></a>

**Source:** p.13 R045 · [原 PDF](original.pdf#page=13)

**Original:** [45] For the spin echo of the entangling gate, we often choose to use a π-pulse about the y-axis to provide robustness to single-qubit pulse area errors when combined with preceding x-axis pulses [82].

**中文:** [45] 对纠缠门的自旋回波，我们常选择绕 y 轴的 π 脉冲，使其与前面的 x 轴脉冲组合时，对单比特脉冲面积误差具有鲁棒性 [82]。


<a id="R046"></a>

**Source:** p.13 R046 · [原 PDF](original.pdf#page=13)

**Original:** [46] H. Levine, D. Bluvstein, A. Keesling, T. T. Wang, S. Ebadi, G. Semeghini, A. Omran, M. Greiner, V. Vuleti´ c, and M. D. Lukin, Phys. Rev. A105, 032618 (2022).

**中文:** 文献 [46]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R047"></a>

**Source:** p.13 R047 · [原 PDF](original.pdf#page=13)

**Original:** [47] S. Kuhr, W. Alt, D. Schrader, I. Dotsenko, Y. Miroshnychenko, A. Rauschenbeutel, and D. Meschede, Phys. Rev. A 72, 023406 (2005).

**中文:** 文献 [47]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R048"></a>

**Source:** p.13 R048 · [原 PDF](original.pdf#page=13)

**Original:** [48] Sometimes LLSD is referred to as non-destructive readout (NDRO) in literature. We use LLSD to avoid confusion over the term “non-destructive”, which could accidentally imply non-projective measurements. LLSD is a projective measurement of both the atom state and the atom presence in the trap.

**中文:** [48] 文献有时将 LLSD 称为非破坏读出（NDRO）。本文使用 LLSD 一词，以免“非破坏”意外地被理解为“非投影”测量。LLSD 对原子内态及阱中原子是否存在都进行投影测量。


<a id="R049"></a>

**Source:** p.13 R049 · [原 PDF](original.pdf#page=13)

**Original:** [49] Alternate compilations of LDUs may instead choose to perform the opposite logic and flip the interpretation of the readout result on the ancilla. We consistently use identity for no leakage and bit flip on the ancilla for convenience.

**中文:** [49] LDU 的其他编译可以选择相反逻辑，并相应翻转辅助读出结果的解释。为方便起见，本文始终采用无泄漏对应恒等、泄漏对应辅助比特翻转。


<a id="R050"></a>

**Source:** p.13 R050 · [原 PDF](original.pdf#page=13)

**Original:** [50] Uncertainty reported here is where the likelihood drops by a factor of 2 relative to the maximum (i.e., half width half max) in a one-dimensional cut along the contrast parameter, holding the other fitting parameters fixed at the optimum.

**中文:** [50] 这里报告的不确定度，是在沿对比度参数的一维截面上、固定其他拟合参数为最优值时，似然相对最大值下降为一半所对应的范围，即半高半宽。

**解读（编者补充）：** 这一定义与标准差或统一的 68% 置信区间并不完全相同。原文在不同结果中使用了不同的不确定度构造。


<a id="R051"></a>

**Source:** p.13 R051 · [原 PDF](original.pdf#page=13)

**Original:** [51] H. Levine, A. Keesling, G. Semeghini, A. Omran, T. T. Wang, S. Ebadi, H. Bernien, M. Greiner, V. Vuleti´ c, H. Pichler, and M. D. Lukin, Phys. Rev. Lett. 123, 170503 (2019).

**中文:** 文献 [51]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R052"></a>

**Source:** p.13 R052 · [原 PDF](original.pdf#page=13)

**Original:** [52] S. Jandura and G. Pupillo, Quantum 6, 712 (2022).

**中文:** 文献 [52]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R053"></a>

**Source:** p.13 R053 · [原 PDF](original.pdf#page=13)

**Original:** [53] A. Pagano, S. Weber, D. Jaschke, T. Pfau, F. Meinert, S. Montangero, and H. P. B¨ uchler, Phys. Rev. Res. 4, 033019 (2022).

**中文:** 文献 [53]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R054"></a>

**Source:** p.13, 14 R054 · [原 PDF](original.pdf#page=13)

**Original:** [54] Here we assume that the state |r′⟩ is transparent to the Rydberg laser being used but still fully blockades the state |r⟩. In this case, the second atom does not undergo evolution during the entangling gate pulse due to the blockade, but the following one qubit phase cancellation introduces a phase error. If instead |r′⟩ does not interact at all with |r⟩, it falls in the category of less harmful leakage errors, like atom loss. In the intermediate case of imperfect blockade, the second atom can end in the Rydberg state, propagating the leakage error.

**中文:** [54] 这里假设 |r′⟩ 对所用里德伯激光透明，但仍能完全阻塞 |r⟩。此时，第二个原子在纠缠门脉冲期间因阻塞而不演化，但随后用于抵消单比特相位的操作会引入相位误差。若 |r′⟩ 与 |r⟩ 完全不相互作用，则属于类似原子丢失、危害较小的泄漏。若处于阻塞不完全的中间情况，第二个原子可能最终处于里德伯态，从而传播泄漏。


<a id="R055"></a>

**Source:** p.14 R055 · [原 PDF](original.pdf#page=14)

**Original:** [55] S. Jandura and G. Pupillo, “Surface code stabilizer measurements for rydberg atoms,” (2024), arXiv:2405.16621 [quant-ph].

**中文:** 文献 [55]：标题译为“里德伯原子的表面码稳定子测量”。作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R056"></a>

**Source:** p.14 R056 · [原 PDF](original.pdf#page=14)

**Original:** [56] S. de L´ es´ eleuc, D. Barredo, V. Lienhard, A. Browaeys, and T. Lahaye, Phys. Rev. A 97, 053803 (2018).

**中文:** 文献 [56]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R057"></a>

**Source:** p.14 R057 · [原 PDF](original.pdf#page=14)

**Original:** [57] R. J. P. T. de Keijzer, O. Tse, and S. J. J. M. F. Kokkelmans, Physical Review A 108 (2023), 10.1103/physreva.108.023122.

**中文:** 文献 [57]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R058"></a>

**Source:** p.14 R058 · [原 PDF](original.pdf#page=14)

**Original:** [58] I. S. Madjarov, J. P. Covey, A. L. Shaw, J. Choi, A. Kale, A. Cooper, H. Pichler, V. Schkolnik, J. R. Williams, and M. Endres, Nature Physics 16, 857 (2020).

**中文:** 文献 [58]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R059"></a>

**Source:** p.14 R059 · [原 PDF](original.pdf#page=14)

**Original:** [59] Any non-leakage error can be written as a linear combination of Paulis, which means all non-leakage errors are effectively Pauli errors for error correction purposes.

**中文:** [59] 任何非泄漏误差都可写为泡利算符的线性组合，因此在纠错意义上，所有非泄漏误差都可有效按泡利误差处理。

**解读（编者补充）：** 这是利用泡利算符基底展开和纠错条件的说法，不意味着任意物理噪声通道本身严格等于随机泡利通道；相干误差和相关误差仍需建模。


<a id="R060"></a>

**Source:** p.14 R060 · [原 PDF](original.pdf#page=14)

**Original:** [60] D. Hayes, D. Stack, B. Bjork, A. C. Potter, C. H. Baldwin, and R. P. Stutz, Phys. Rev. Lett. 124, 170501 (2020).

**中文:** 文献 [60]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R061"></a>

**Source:** p.14 R061 · [原 PDF](original.pdf#page=14)

**Original:** [61] T. Noel, VP for Quantum Computing, Infleqtion (private communication) (2024).

**中文:** [61] T. Noel，Infleqtion 量子计算副总裁，私人通信（2024）。


<a id="R062"></a>

**Source:** p.14 R062 · [原 PDF](original.pdf#page=14)

**Original:** [62] K. McInroy, N. Pearson, and J. D. Pritchard, “Benchmarking the algorithmic performance of near-term neutral atom processors,” (2024), arXiv:2402.02127 [quantph].

**中文:** 文献 [62]：标题译为“近期中性原子处理器算法性能的基准测试”。作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R063"></a>

**Source:** p.14 R063 · [原 PDF](original.pdf#page=14)

**Original:** [63] J. D. Thompson, T. G. Tiecke, A. S. Zibrov, V. Vuleti´ c, and M. D. Lukin, Phys. Rev. Lett. 110, 133001 (2013).

**中文:** 文献 [63]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R064"></a>

**Source:** p.14 R064 · [原 PDF](original.pdf#page=14)

**Original:** [64] T. M. Graham, L. Phuttitarn, R. Chinnarasu, Y. Song, C. Poole, K. Jooya, J. Scott, A. Scott, P. Eichler, and M. Saffman, Phys. Rev. X 13, 041051 (2023).

**中文:** 文献 [64]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R065"></a>

**Source:** p.14 R065 · [原 PDF](original.pdf#page=14)

**Original:** [65] V. Buchemmavari, S. Omanakuttan, Y.-Y. Jau, and I. Deutsch, Phys. Rev. A 109, 012615 (2024).

**中文:** 文献 [65]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R066"></a>

**Source:** p.14 R066 · [原 PDF](original.pdf#page=14)

**Original:** [66] R. Finkelstein, R. B.-S. Tsai, X. Sun, P. Scholl, S. Direkci, T. Gefen, J. Choi, A. L. Shaw, and M. Endres, Nature 634, 321 (2024).

**中文:** 文献 [66]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R067"></a>

**Source:** p.14 R067 · [原 PDF](original.pdf#page=14)

**Original:** [67] K. Singh, S. Anand, A. Pocklington, J. T. Kemp, and H. Bernien, Phys. Rev. X 12, 011040 (2022).

**中文:** 文献 [67]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R068"></a>

**Source:** p.14 R068 · [原 PDF](original.pdf#page=14)

**Original:** [68] C.-C. Chen, S. Bennetts, and F. Schreck, in Advances in Atomic, Molecular, and Optical Physics , Advances In Atomic, Molecular, and Optical Physics, Vol. 72, edited by L. F. DiMauro, H. Perrin, and S. F. Yelin (Academic Press, 2023) pp. 361–430.

**中文:** 文献 [68]：标题译为“《原子、分子与光学物理进展》卷 72 中的章节”。作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R069"></a>

**Source:** p.14 R069 · [原 PDF](original.pdf#page=14)

**Original:** [69] F. Gyger, M. Ammenwerth, R. Tao, H. Timme, S. Snigirev, I. Bloch, and J. Zeiher, Phys. Rev. Res. 6, 033104 (2024).

**中文:** 文献 [69]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R070"></a>

**Source:** p.14 R070 · [原 PDF](original.pdf#page=14)

**Original:** [70] X. Zhou, D. W. Leung, and I. L. Chuang, Phys. Rev. A 62, 052316 (2000).

**中文:** 文献 [70]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R071"></a>

**Source:** p.14 R071 · [原 PDF](original.pdf#page=14)

**Original:** [71] A. G. Fowler, Phys. Rev. A 88, 042308 (2013).

**中文:** 文献 [71]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R072"></a>

**Source:** p.14 R072 · [原 PDF](original.pdf#page=14)

**Original:** [72] A. L. Shaw, Z. Chen, J. Choi, D. K. Mark, P. Scholl, R. Finkelstein, A. Elben, S. Choi, and M. Endres, Nature 628, 71 (2024).

**中文:** 文献 [72]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R073"></a>

**Source:** p.14 R073 · [原 PDF](original.pdf#page=14)

**Original:** [73] A. L. Shaw, R. Finkelstein, R. B.-S. Tsai, P. Scholl, T. H. Yoon, J. Choi, and M. Endres, Nature Physics 20, 195 (2024).

**中文:** 文献 [73]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R074"></a>

**Source:** p.14 R074 · [原 PDF](original.pdf#page=14)

**Original:** [74] Note that a final, local Rz(π) pulse is generally needed, but omitted here as it is followed by a measurement.

**中文:** [74] 一般还需要最后一个局部 Rz(π) 脉冲；此处由于紧随其后的是测量，因此将其省略。


<a id="R075"></a>

**Source:** p.14 R075 · [原 PDF](original.pdf#page=14)

**Original:** [75] M. D. Barrett, B. DeMarco, T. Schaetz, V. Meyer, D. Leibfried, J. Britton, J. Chiaverini, W. M. Itano, B. Jelenkovi´ c, J. D. Jost, C. Langer, T. Rosenband, and D. J. Wineland, Phys. Rev. A 68, 042302 (2003).

**中文:** 文献 [75]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R076"></a>

**Source:** p.14 R076 · [原 PDF](original.pdf#page=14)

**Original:** [76] N. Spethmann, F. Kindermann, S. John, C. Weber, D. Meschede, and A. Widera, Phys. Rev. Lett. 109, 235301 (2012).

**中文:** 文献 [76]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R077"></a>

**Source:** p.14 R077 · [原 PDF](original.pdf#page=14)

**Original:** [77] A. J. Daley, P. O. Fedichev, and P. Zoller, Phys. Rev. A 69, 022306 (2004).

**中文:** 文献 [77]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R078"></a>

**Source:** p.14 R078 · [原 PDF](original.pdf#page=14)

**Original:** [78] A. Griessner, D. Jaksch, and P. Zoller, Journal of Physics B: Atomic, Molecular and Optical Physics 37, 1419 (2004).

**中文:** 文献 [78]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R079"></a>

**Source:** p.14 R079 · [原 PDF](original.pdf#page=14)

**Original:** [79] R. Belyansky, J. T. Young, P. Bienias, Z. Eldredge, A. M. Kaufman, P. Zoller, and A. V. Gorshkov, Phys. Rev. Lett. 123, 213603 (2019).

**中文:** 文献 [79]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R080"></a>

**Source:** p.14 R080 · [原 PDF](original.pdf#page=14)

**Original:** [80] A. Cao, W. J. Eckner, T. Lukin Yelin, A. W. Young, S. Jandura, L. Yan, K. Kim, G. Pupillo, J. Ye, N. Darkwah Oppong, and A. M. Kaufman, Nature 634, 315 (2024).

**中文:** 文献 [80]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R081"></a>

**Source:** p.14 R081 · [原 PDF](original.pdf#page=14)

**Original:** [81] M. Peper, Y. Li, D. Y. Knapp, M. Bileska, S. Ma, G. Liu, P. Peng, B. Zhang, S. P. Horvath, A. P. Burgers, and J. D. Thompson, “Spectroscopy and modeling of 171yb rydberg states for high-fidelity two-qubit gates,” (2024), arXiv:2406.01482 [physics.atom-ph].

**中文:** 文献 [81]：标题译为“用于高保真双比特门的 ¹⁷¹Yb 里德伯态光谱学与建模”。作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="R082"></a>

**Source:** p.14 R082 · [原 PDF](original.pdf#page=14)

**Original:** [82] S. Meiboom and D. Gill, Review of Scientific Instruments 29, 688 (1958), https://pubs.aip.org/aip/rsi/articlepdf/29/8/688/19287064/688 1 online.pdf.

**中文:** 文献 [82]：作者姓名、期刊名、卷页、年份和文献标识符保留原文。


<a id="glossary"></a>

## 术语表

| English | 中文 | 说明 |
| --- | --- | --- |
| computational subspace | 计算子空间 | 本实验为 Cs 的两种 mF=0 超精细钟态。 |
| leakage | 泄漏 | 状态离开编码空间；可以原子在，也可以不在。 |
| erasure | 擦除 | 附带可识别位置标记的错误。 |
| LDU | 泄漏检测单元 | 检测是否泄漏，正常时保留数据。 |
| LRU | 泄漏消减单元 | 将泄漏带回计算空间，不一定提供标记。 |
| ancilla | 辅助量子比特／辅助原子 | 承载标签或接替数据载体。 |
| data carrier | 数据载体 | 物理原子，区别于其承载的量子信息。 |
| Rydberg state | 里德伯态 | 高激发原子态，用来产生强相互作用。 |
| Rydberg dressing | 里德伯缀饰 | 通过耦合使态获得里德伯成分和有效相互作用。 |
| anti-trapping | 反俘获 | 阱对特定状态表现为排斥而非束缚。 |
| hyperfine leakage | 超精细泄漏 | 本文指向非计算塞曼子能级的泄漏。 |
| clock state | 钟态 | 本文为 mF=0 的超精细编码态。 |
| LLSD | 低损耗态检测 | 保留原子的投影读出，区分 0/1/缺失。 |
| SPAM | 态制备和测量 | 论文 LDU 结果未作 SPAM 校正。 |
| postselection | 后选择 | 按已测条件筛选实验样本。 |
| Ramsey contrast | Ramsey 条纹对比度 | 检验相干性的一种指标。 |
| sealed two-qubit gate | 封闭双比特门 | 对泄漏传播具有约束的门模型，见原文 [21]。 |
| feedforward | 前馈／测量反馈 | 用测量结果决定后续操作。 |
| free refilling | 免费补充原子 | 与 SWAP 共享步骤，仍有载体与控制成本。 |
| cooling by replacement | 通过替换实现冷却 | 换走热载体，同时转移内部量子信息。 |

<a id="critical-reading"></a>

## 阅读提示与深度分析

# 论文精读：从“原子是否还在”到可纠错的擦除标记

本文为解读者补充分析，不是论文译文。文内 S、F、T、E 编号对应 [全文对照稿](paper.md) 和 source_map.json；p. 表示原始 PDF 的物理页码。外部工作的事实来自下列作者预印本或期刊原始页面，核验日期为 **2026-10-22**。这里是有选择的相关工作对照，不是穷尽式文献综述。

## 1. 先把论文的贡献说准确

**这篇论文验证了一个量子处理器需要的维护模块：在不直接读取数据量子态的前提下，识别承载数据的原子是否丢失或离开编码空间，并探索用新原子接替旧载体。** 它把“状态离开计算空间、后续行为可能失控”的问题，转成“这个位置出了问题”的可用信息。[p.1–3 S001–S013；p.5–8 S022–S039]

创新不在于首次发明 LDU，而在于将已有电路思想移植到**铯原子超精细基态编码**，结合原子平台的物理特性，对原子丢失、里德伯残留、超精细泄漏三类机制做原理验证，并明确指出三结果测量与载体替换的价值。标准 LDU 的主要测量结果是条件检测准确率约 93.4%；传态 LDU 的计算基态转移正确率约 95.7%/95.8%。[p.3 S012–S014；p.5 S016–S021；p.7 S028]

本文没有在实验中展示多轮逻辑纠错、随码距增大而降低的逻辑误差，也没有展示长期重复替换后的稳态冷却。它提供的是进入这些系统实验前所需的模块证据。[p.8 S039]

## 2. 泄漏、泡利错误与擦除，究竟差在哪里

设编码空间为 Q=span{|0⟩,|1⟩}，待保护态是 |ψ⟩=α|0⟩+β|1⟩。

| 情形 | 物理上发生了什么 | 控制与纠错为什么不同 |
|---|---|---|
| X/Z 等计算空间内错误 | 态仍在 Q 内，但比特或相位出错 | 通常可由稳定子测量诊断；未知位置需要更多冗余 |
| 原子丢失 | 载体不存在，数据位成为空阱 | 未来应有的门不再按原计划发生；位置若未知，会干扰解码 |
| 里德伯泄漏 | 原子在，但残留于高激发态 | 仍可能阻塞邻居、转移激发，形成相关错误 |
| 超精细泄漏 | 原子在，但到了 mF≠0 等非编码能级 | 不能按正常二能级量子比特描述，且读出可能与计算态混淆 |
| 擦除 | 已知哪个数据位置发生不可用/错误事件 | 解码器获得额外位置情报，恢复任务通常更容易 |

“擦除转换”改变的是错误的**可知性**，不必让物理错误本身消失。理想擦除信道常写作 𝓔(ρ)=(1−p)ρ+p|e⟩⟨e|，其中 |e⟩ 是与编码空间正交、可识别的标记。本文使用辅助读出提供标记；若漏检、误报或标记时序不准，实际噪声就不是纯理想擦除信道。[p.1 S003–S004；p.3 S013；p.9–10 S044]

作为编码层面的补充直觉，距离为 d 的量子码，在理想已知位置及相应纠错条件下，可保证纠正满足 **2t+s<d** 的 t 个任意未知位置错误和 s 个擦除。于是 d=3 时可保证纠正一个任意错误，或两个已定位擦除。这不是本文装置的阈值计算；电路内传播、测量错误和时间不确定性会改变完整资源分析。基础背景可参阅本文参考文献 [26] Gottesman 的稳定子码论述。

## 3. 标准 LDU 为什么能检测存在性，却不测量 α、β

理想目标可以写成（忽略与辅助读出无关的泄漏分支相位）：

```text
|ψ⟩d |0⟩a  → |ψ⟩d |0⟩a       数据有效
|ℓ⟩d |0⟩a  → e^(iχ)|ℓ⟩d |1⟩a 数据泄漏
```

第一行对所有 α、β 给出同一个辅助结果 0，因此辅助测量没有区分 |0⟩d 与 |1⟩d，不会把正常数据的叠加态投影成计算基态。这相当于检测“是否属于 Q”，而不是“属于 Q 中哪个态”。原文扩展矩阵见 p.11 E002。

图 2a 可逐步理解。辅助先由 X、H 制备为 |−⟩。若数据在计算空间中，两个 CZ 之间的数据 X 使两次控制值互补：对每个数据基态，辅助恰好受到一次 Z。数据最后再 X，恢复原输入；辅助则经历 |−⟩→Z|−⟩=|+⟩→H|+⟩=|0⟩。若数据缺失、CZ 都不作用于辅助，辅助保持 |−⟩，末尾 H 将其变成 |1⟩。两个数据分量的辅助演化相同，因而不会泄露 α、β。[p.4 F002]

这套推理有一个关键物理假设：泄漏状态不能以意外方式继续参与纠缠作用。里德伯残留不满足它，因此要先清除；超精细泄漏近似满足它，依赖频谱选择性。[p.4–5 S016–S021]

## 4. 三类泄漏不是直接套同一张电路图

**原子丢失：** 原子不在时，原有的双原子相互作用缺失，检测电路利用这种差别产生辅助标记。实验用末态 LLSD 作基准，但末态缺失不代表 LDU 开始前就已缺失。[p.3 S013；p.9–10 S044]

**里德伯泄漏：** 初态 |r1⟩ 可演变出 |1r⟩ 分量，实验观察到另一原子约 10% 概率落入里德伯态。作者先用 937 nm 阱对 64P₃/₂ 态的排斥效应，将该有相互作用泄漏转成空阱，再交由 LDU 处理。约 23 μs 是存活降至 1/e 的尺度，相比约 170 μs 的里德伯寿命更短，但不是瞬时或必然清除。[p.4–5 S016–S017；p.9 F005]

**超精细泄漏：** 在 3.89 G 磁场下，基态相邻 mF 态相隔 1.36 MHz，里德伯态相隔 7.2 MHz，使非编码子能级对驱动近似失谐。作者用额外光镊诱导泄漏，得到 F=3 与 F=4 流形约 89%/87% 的泄漏报告比例；注入残留和门误差使它们不应直接与理想 100% 比较。[p.5 S019–S021]

这也说明一个工程权衡：加快门需要更强驱动，但强驱动会模糊能级选择性，可能要求更强磁场。泄漏消除、门速度和硬件选择性需要一起设计。

## 5. 把 93.4% 的分子、分母全部拆开

标准 LDU 的 2,000 次实验，按表 II 重排如下。标签均以最终 LLSD 为基准，不是实时获知的门前真实状态。

| 末态数据原子 | 辅助=0：报存在 | 辅助=1：报缺失 | 辅助缺失：不纳入条件准确率 | 合计 |
|---|---:|---:|---:|---:|
| 存在 | 765 | 49 | 84 | 898 |
| 缺失 | 65 | 919 | 118 | 1,102 |
| 合计 | 830 | 968 | 202 | 2,000 |

由此可复算：

- 辅助保留率：1798/2000=89.9%。
- 数据存在时正确标记率：765/814≈93.98%；相应误报缺失率约 6.02%。
- 数据缺失时正确标记率：919/984≈93.39%；相应漏报率约 6.61%。
- 在所有辅助保留样本中的正确分类比例：1684/1798≈93.66%。
- 相对全部尝试，“辅助保留且标签正确”占比：1684/2000=84.2%。

最后两项是本精读根据原始计数复算的统计量，不是论文另行测出的模块保真度，也不是可直接放入纠错阈值公式的错误率。它们用来说明条件准确率与每次尝试得到有效正确标签的比例不同。[p.10 T002]

若只考察人为先移除数据原子的样本，正确率为 865/901≈96.0%。另有 83 次在辅助仍保留时发现原先加载的数据原子意外丢失，其中 54 次报丢失、29 次报存在。这表明约 93.4% 汇总数字混合了门误差、真实丢失时序以及最终基准读出之间的差别。[p.9–10 S044]

还要区分本文的不确定度定义：计数结果多用 68% Wilson 区间；部分 Ramsey 对比度误差由似然半高定义；奇偶振荡拟合使用高斯/Wald 误差，并可能轻微高估对比度。所有 LDU 结果还未作 SPAM 校正。[p.2–3 S010；p.10 S046；p.13 R050]

## 6. 相干性证据说明到哪一步

| 实验 | 直接对照 | 加入 LDU 后 | 能支持的判断 |
|---|---|---|---|
| 标准 LDU Ramsey | 99%（−2,+1 个百分点） | 93(3)% | 不只是检测经典存在性，正常数据仍保有明显相干性 |
| 传态 −x 态 | 96(1)% | 90(2)% | 量子相位随数据转到另一载体 |
| 传态 +y 态 | 98(1)% | 92(2)% | 第二种相位方向也得到保留 |

以上是数据支持的量级。它们没有提供完整过程矩阵重建、任意纠缠输入的纠缠保真度，也没有单独验证重复许多轮后的误差累积规律。实验中仍有可观相干损失，不能把“保持相干性”读成“完全无损”。[p.3 S014；p.7 S031]

## 7. SWAP 的真实收益与代价

如果检测结束后数据还留在旧原子上，发现空位就得再调来新原子。SWAP 方案则让辅助原子从一开始就成为下一个数据载体，旧载体承担测量或移除角色。无泄漏时它承接未知态，有泄漏时它提供一个已知初态和可利用的错误位置记录。这使“补充”和“搬运量子信息”共享步骤。[p.5–6 S022；p.6 F003]

需要严格区分：**补齐物理载体 ≠ 恢复未知量子信息**。若一个未编码 |ψ⟩ 随原子一起消失，没有任何未知态复制备份可供直接恢复。要恢复逻辑信息，须将其预先编码在多个物理量子比特中，由其余比特及测量信息共同完成恢复。

换冷原子也有吸引力：热运动自由度跟旧原子离开，内部态信息换载体继续运行。但它没有消除热原子转移前对纠缠门的不利影响，所以必须在旧载体太热之前换。本文尚未实测一个最优替换周期。[p.6 S022]

最重要的代价是目的载体可靠性：若辅助原子缺失，转移未完成就测量旧数据原子，会丢掉原有信息。标准 LDU 的旧数据仍保留，可检测失败后重试。实验传态方案中新载体约 12.4% 的末态缺失率，以及对辅助保留的后选择，必须与约 95.7% 成功率一起读。[p.6 S024；p.7 S030；p.11 S048–S049]

## 8. 为什么传态版本能省一个纠缠门

按图 4a 的理想门集，辅助初态经 H 变为 |+⟩，施加 CZ 后为

```text
α|0⟩d|+⟩a + β|1⟩d|−⟩a。
```

在 X 基测量旧数据 d，结果记 m∈{0,1}；忽略归一化，辅助变为 α|+⟩+(−1)^mβ|−⟩。再对辅助施加 H，得到 Z^m|ψ⟩。依据结果施加 Z^m，便恢复 |ψ⟩。因此第二个量子纠缠作用可以由旧载体测量和经典条件修正代替。[p.8 F004；此处为按原图补充的理想电路推导]

若旧数据缺失，辅助不经历 CZ，两个 H 后回到 |0⟩；三结果测量的 neither 结果揭示了丢失。原生门编译不同，本文实际替代态为 |−x⟩，所以 Z 基测量约一半读到 0 完全符合预期。[p.7 S026、S029]

传态实验的三个限制同样重要：条件 Z 是后处理实现；正常转移成功率以两个原子均保留为条件；该版本的 LLSD 不分辨塞曼子能级，因而不能检测超精细泄漏。[p.7 S027–S030]

| 方案 | 双比特资源 | 数据最后在哪 | 是否自动提供新载体 | 本文必须注意的边界 |
|---|---|---|---|---|
| 标准 LDU | 两个完全纠缠门等价资源 | 原数据原子 | 否 | 辅助丢失可标记并重试；有额外门误差 |
| 电路式 SWAP LDU | 两个纠缠门的图 3 方案 | 原辅助原子 | 是 | 依赖新载体存在；测量旧数据使失败不可撤回 |
| 传态式 SWAP LDU | 一个纠缠门＋测量条件修正 | 原辅助原子 | 是 | 本实验修正为后处理；不检测超精细泄漏 |

## 9. 图 8b 一个容易误判的地方

在计算子空间内，Rzz(π)=−iZ⊗Z，本身确实可分解为单比特算符。但这个等式只描述计算空间里的作用。泄漏检测比较的是“计算态”和“缺失/泄漏态”两个扇区；真实物理脉冲在第二个扇区不一定具有同样的等价分解。若先把门简化为 Z⊗Z，再人为约定泄漏时两者都保留，便改变了物理模型。

因此分析图 8b 必须同时保留完整脉冲编译、全局回波、两侧旋转及泄漏扇区的控制响应。合并脉冲可减少开关与额外门开销，但不意味着相互作用时间为零，也不能从图中推断得到独立实验验证的更高准确率。[p.8 S038；p.11 F008；此处为解释性分析]

## 10. 相关工作的关系：哪些是前提，哪些是替代，哪些是后续

下表概述限于各原始来源所支持的内容；不同论文的检测率、门保真度、后选择保真度和纠错阈值不能直接排大小。

| 工作与年份 | 与本文的关系 | 读它时最值得比较的问题 |
|---|---|---|
| Cong et al., 2022，Hardware-Efficient, Fault-Tolerant Quantum Computation with Rydberg Atoms | 研究里德伯原子的实际误差通道和低开销容错方案，是本文引用的电路路线背景 | 本文检测模块放进稳定子测量后，相关误差和额外资源如何变化？[原文](https://doi.org/10.1103/PhysRevX.12.021049) |
| Wu et al., 2022，Erasure conversion for fault-tolerant quantum computing in alkaline earth Rydberg atom arrays | 利用 ¹⁷¹Yb 亚稳态编码和可监测衰变子空间，在理论模型中把主要错误变成擦除 | 能级结构提供的检测，如何与本文依赖额外辅助门的检测权衡？其约 98% 是预计可转换的错误比例，绝非本文 93.4% 检测准确率的同一指标。[原文](https://www.nature.com/articles/s41467-022-32094-6) |
| Ma et al., 2023，High-fidelity gates and mid-circuit erasure conversion in an atomic qubit | 在亚稳态 ¹⁷¹Yb 核自旋量子比特中实验演示中途擦除检测 | 它利用能级结构直接看泄漏，本文则用 Cs 的电路间接判断；原子种类与编码使两条路线的开销不同。[原文](https://arxiv.org/abs/2305.05493) |
| Scholl et al., 2023，Erasure conversion in a high-fidelity Rydberg quantum simulator | 通过检测泄漏位置并剔除有擦除的实验，提高条件制备质量 | 作者明确说明该实验不是保持 g/r 叠加时的中途检测；不要把 erasure excision 后的 Bell 态下界当成无条件通用门保真度。[原文](https://www.nature.com/articles/s41586-023-06516-4) |
| Stricker et al., 2020，Experimental deterministic correction of qubit loss | 其他物理平台上的量子比特丢失检测与纠正实验，为本文电路思路提供跨平台背景 | 对照“检测物理丢失”与“利用编码确定性恢复”的证据层次。[期刊记录](https://www.nature.com/articles/s41586-020-2667-0) |
| Jandura & Pupillo, 2024 v1，Surface Code Stabilizer Measurements for Rydberg Atoms | 从门脉冲层面抑制里德伯泄漏传播，与事后检测互补 | 最低物理门错误率的门，不一定给出最低逻辑错误率。这里固定引用本文写作时对应的 v1；2026 已有更新版本。[v1 原文](https://arxiv.org/abs/2405.16621v1) |
| Finkelstein et al., 2024，Universal quantum operations and ancilla-based readout for tweezer clocks | 展示光镊钟的辅助读出与可编程控制，支持利用额外原子的资源路线 | 能否将重复辅助读出、载体替换和冷却调度结合？它的主要任务是量子计量，并不是对本文 SWAP LDU 的直接复现实验。[原文](https://arxiv.org/abs/2402.16220) |
| Omanakuttan et al., 2024，Coherence Preserving Leakage Detection and Cooling in Alkaline Earth Atoms | 研究用荧光在保护核自旋信息时检测并冷却原子，是硬件物理路线的替代/互补方案 | 本文换走热载体，该方案设法对原载体散射冷却光而不破坏编码。二者依赖的能级结构及额外控制不同。[原文](https://arxiv.org/abs/2410.23430) |
| Yu et al., 2025 预印本 / 2026 PRA，Locating Rydberg Decay Error in SWAP-Leakage Reduction Circuit Protocol | 后续直接相关工作，把 SWAP 泄漏消减与位置解码结合 | Located Decoder 在其模型中得到每 CNOT 2.33% 阈值；Critical Decoder 处理仅一种错误可检测的情况。这是特定模型的解码结果，不是本文装置测得的容错阈值。[v3 原文](https://arxiv.org/abs/2503.01649v3) |
| Zhang et al., 2025 预印本 / 2026 Nature Physics，Logical qubits with erasure conversion using metastable neutral atoms | 将擦除信息进一步用到 ¹⁷¹Yb 逻辑编码、自适应电路和逻辑传态 | 采用 [[4,2,2]] 码，利用中途擦除信息在解码时纠错，并按擦除检查选择辅助码块；它直接展示位置情报如何进入逻辑任务，但不是对本文 Cs 模块的同硬件升级。[原文](https://arxiv.org/abs/2506.13724v2)；[期刊版](https://www.nature.com/articles/s41567-026-03309-0) |

推荐阅读路径：先读本文图 1、2 和表 II，明确错误与统计口径；再读 Wu/Ma，理解能级结构路线；然后读 Jandura 与 Yu，理解传播和解码；最后读 Zhang，观察从物理标记走向逻辑任务的证据。

## 11. 如果把它作为组会论文，应该追问什么

1. **位置标记有多精确？** 需要量化门前、门内、门后丢失，以及检测到标记之前能传播多少次，而不只报末态混淆矩阵。[S013、S016、S044]
2. **加一个 LDU 到底净赚还是净亏？** 在相同装置中比较新增门错误、未标记泄漏、测量等待和重试成本，优化插入间隔，而不是默认越频繁越好。[S011、S024、S039]
3. **是否完整保护纠缠信息？** 在数据与一个参考量子比特纠缠的条件下检验 LDU，并测多轮重复后的条件与无条件性能；这是对本文单比特 Ramsey 证据的自然拓展。[S014、S031]
4. **冷却是否真的成立？** 测替换前后的运动温度、门性能、载体寿命和长期重复效果；本文目前只有机制与架构理由。[S022–S024]
5. **解码器如何利用 neither？** 对辅助缺失、数据缺失和误标应分配不同的时空错误模型，比较标准、SWAP 和传态版本在逻辑任务中的净收益。[S027、S048–S049]
6. **全局控制的代价是什么？** 在多原子阵列中验证旁观比特是否被全局旋转或光照扰动，以及这些操作能否并行执行；两原子模块可编译不等于大阵列调度问题已解决。[S009、S038]

## 12. 对这篇论文的评价

最扎实的证据是：完整计数可复核；对六种输入态检查存在性标签；通过 Ramsey 条纹核验数据相干性；明确实验和理想分析的区别；也主动报告辅助原子丢失及后选择。这些使它成为理解“泄漏处理模块如何落地”的一篇清楚的原理验证论文。

主要局限是：该装置门误差与原子丢失较高；性能依赖后选择；传态反馈尚通过后处理完成；标准与传态版本检测通道不同；没有进行实际纠错码内的长期运行验证。其更深的价值，是把处理器维护问题从“每个物理原子必须永远可靠”推进为“信息可以跨载体延续，但错误必须被及时定位并交给编码处理”。这最后一步仍需要更完整的硬件、调度与解码证据。[p.3–8 S013–S039；p.11 S048–S049]
