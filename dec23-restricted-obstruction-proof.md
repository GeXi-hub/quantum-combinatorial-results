> gexi · 23 December 2026. Restricted construction obstacles, not general nonexistence. The supplied original-code verifier was adapted to require a separately obtained Appendix B input; no external matrices are redistributed. See [English scope and input specification](dec23-ame-structure-increment.md).

# 两个首选目标的构造限制

以下结果只限制明示的编码方案，没有证明任一目标参数一般不存在。

## 1　AME(11,6) 的三元层

**命题**　逐方固定 $\mathbb C^6=\mathbb C^2\otimes\mathbb C^3$。若三元层的支撑包含于某一由 $\mathbb F_9$ 线性、维数为 5 的 Hermitian 自正交码定义的稳定子码空间，则不能得到 AME(11,6)。允许二元层任意及两层间任意相干耦合。

**证明**　设 $C$ 为上述码，其物理三元空间编码一个逻辑 qutrit，维数为 3。若 $C$ 有重量至多 5 的非零字，则一个非恒等低重量稳定子的期望模为 1，与五均匀性矛盾。因此可设 $C$ 的最小距离至少为 6。

Hermitian 对偶 $C^\perp$ 必有非零字支撑在至多五个位置上。若没有，则在 $\mathbb F_3$ 上把 $C$ 的十维各向同性空间扩张为十一维极大各向同性空间。扩张包含在迹辛正交补中，而 $C$ 的 $\mathbb F_9$ 线性保证此补空间就是 $C^\perp$。这样将给出长度 11、大小 $3^{11}$、距离至少 6 的 Hermitian 迹自对偶加性码。距离至多 6 由 Singleton 界得出，而等号已被 Danielsen [1] 第 VI 节的分类排除。

取含该非零字支撑的五元集 $T$。此字不在 $C$ 内，其全部 $\mathbb F_9$ 倍数给出 $C^\perp/C$ 中全部九个逻辑标签，仍支撑于 $T$。因此三元 $T$ 上的物理算子压缩后能张成逻辑空间的全部矩阵。五均匀性要求二元 $T$ 和整个三元逻辑系统的联合态为
$$
 I_{32}/32\otimes I_3/3 .
$$
确实，对任意二元 Pauli 与九个逻辑 Pauli 的组合，用上述支撑在 $T$ 内的代表计算期望即可，除双恒等项外全为零。将三元层解码后的整体仍为纯态。该联合态秩为 96，其补系统只剩六个二元位置，维数为 64，矛盾。证毕。

这不排除三元层使用非线性加性码、较大的逻辑空间或非稳定子支撑。

## 2　AME(13,42) 的位置配对与纯度界

**命题**　固定 Pandya [2] 附录 B 的十三体二元和三元码。以其中的配对 $\pi$ 为起点，在二元位置上做至多两次任意对换。对所得 2796 种配对中的每一种，任意支撑在两码空间张量积上的六均匀混态都满足
$$
 \operatorname{Tr}(\rho^2)\le 13/96<1/7 .
$$
因而其秩至少为 8。这里不限制逻辑混态的谱和基底。结合 [2] 的秩八实例，这个配对集合内能达到的最小秩为 8。

**证明**　附件 verify13.py 读取由 Pandya [2] 附录 B 所给固定编码及配对导出的外部输入文件 pandya-input.json（本仓库不重新分发该输入矩阵），并检验其 SHA-256 与原始复验输入一致。逻辑空间 $A,B$ 维数分别为 16、3。按二进制系数异或逻辑基得到标签 $v_j$，$0\le j<256$。以 $P_j$ 表示对应的 Hermitian Pauli。取物理坐标位置 $0,\ldots,12$，二元标签编码为 $x+2^{13}z$，辛积为 $[v,w]=x\cdot z'+z\cdot x'$。记 $\epsilon_j=(-1)^{x_j\cdot z_j}$，这里 $x_j,z_j$ 为标签 $v_j$ 的两段。

枚举三元位置全部 1716 个六元集 $T$。三元生成矩阵在补集上秩均为 6，在 $T$ 上有 120 次为 5，其他为 6。在 120 个秩为 5 的集合上，支撑于 $T$ 的对偶码字为一维 $\mathbb F_9$ 空间，因没有支撑于 $T$ 的非零稳定子，其逻辑像为全部三元逻辑标签。对对应的二元位置，解局部二元标签与九个稳定子对易的线性方程，模掉稳定子，得到可在该位置集上实现的逻辑标签集。取 120 个这样的集合的并集，其补集中的非零标签组成 $J$。所有 1716 个集合的二元逻辑像之并为全体 256 个标签。由于置换不改变全体六元集，后一个结论无需对不同配对重新核验。

因此二元边缘 $\rho_A=I_{16}/16$，三元边缘 $\rho_B=I_3/3$。在逻辑空间上有
$$
 \rho=\frac1{16}\left(I_{16}\otimes I_3/3+
 \sum_{j\in J}P_j\otimes B_j\right),\qquad
 B_j=\operatorname{Tr}_A((P_j\otimes I)\rho).
$$
这是因为若 $j$ 出现在上述并集中，该二元逻辑算子与任一三元逻辑算子的乘积均可在同一六方内实现。令 $u_j=3\operatorname{Tr}(B_j^2)\ge0$，则
$$
48\operatorname{Tr}(\rho^2)=1+\sum_{j\in J}u_j .
$$

令 $s_{kj}=(-1)^{[v_k,v_j]}$。由 $\rho$ 与其经 $P_k\otimes I$ 共轭后的态内积非负，得到
$$
 -\sum_j s_{kj}u_j\le1 .
$$
再在 $B$ 上使用完全正映射 $F_\pm(X)=\operatorname{Tr}(X)I\pm X^\mathsf T$，其 Choi 矩阵为单位阵加减交换算子。对全转置 $\rho^\mathsf T$ 施加 $\operatorname{id}\otimes F_\pm$，得到正算子 $\rho_A^\mathsf T\otimes I\pm\rho^{\mathsf T_A}$。在 $A$ 上进行转置时 $P_j$ 的符号为一个二次型，它与 $\epsilon_j$ 的比值是线性特征标。理由是这两个二次型的极化均为逻辑辛积，因此差为线性函数。实际计算可直接用 $\epsilon_j$，因为遍历全部 $k$ 的共轭会吸收这个特征标。再分别共轭并与 $\rho$ 取内积，得
$$
 -4\le \sum_j s_{kj}\epsilon_j u_j\le2 .
$$
这里常数来自 $48\operatorname{Tr}(\rho_A^2)=3$，故有 $|1+\sum_j s_{kj}\epsilon_j u_j|\le3$。

以上三组不等式按顺序写为 $Mu\le b$，行号 0 至 767，右端依次为 256 个 1、256 个 2、256 个 4。对每个配对，duals.json 存储非负有理向量 $y$ 的非零分量，其位置依照置换字典序排列。verify13.py 逐项验证
$$
 y^\mathsf T M\ge\mathbf1^\mathsf T,\qquad
 y^\mathsf T b\le 11/2 .
$$
于是 $\sum_j u_j\le11/2$，得所述纯度上界。由 $\operatorname{rank}\rho\ge1/\operatorname{Tr}(\rho^2)$，秩至少为 8。配对数为 $1+\binom{13}2+2\binom{13}3+3\binom{13}4=2796$。证毕。

若将局部维数 42 分解为 $6\times7$，七维层的整体支撑限制在七维子空间内，例如只用一份 AME(14,7) 的七个分支，则六维层的秩至多为 7，与命题冲突。未检查所有 $13!$ 种配对，该结论不排除更换码或扩大七维层支撑的方案。

**复核**　提供与原始复验证书基底顺序一致的外部 pandya-input.json 后，进入本目录运行 python3 verify13.py。只需 Python 3.10 或更新版本及标准库。脚本默认使用有理数检验证书，无须安装优化软件。可选的 --generate 使用 SciPy 重新寻找对偶向量，会覆盖此目录中的证书。上界的证明只使用检验后的有理系数。

[1] L. E. Danielsen, [On the Classification of Hermitian Self-Dual Additive Codes over GF(9)](https://arxiv.org/pdf/1106.2428)，第 VI 节。

[2] P. Pandya, [Absolutely maximally entangled states in composite dimensions beyond product constructions](https://arxiv.org/pdf/2612.00509v2)，第 III E 节、附录 B，二元和三元码及秩八构造来源。

[3] [Open Quantum Problems E14](https://openquantumproblems.com/p/E14)。两项范围限制均不构成一般不存在性证明。
