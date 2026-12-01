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
