# 第 71 批研究报告

2026-10-16。**Physics Atlas #70 仍未解决。** 本批推进了有限矩正点态、完整九方向振子压力、真实协变源和实际量子源比较。最强的新结果包括整个点空间上的 Ward 压缩、阈值外有限重数、对易配置附近的九方向压力负号，以及原谱空间中低秩邻域的质量捕获。全部新增数学结论尚待独立复核。

原目标保持为判定是否存在

$$
N_j\uparrow\infty,\qquad
\varepsilon_j\in\sigma_{\mathrm p}(h_{N_j})\cap(0,\infty),\qquad
2N_j\varepsilon_j\longrightarrow\mu^2\in(0,\infty).
$$

本批没有构造所需精确谱序列，也没有证明紧正质量窗最终为空。原自伴实现、全部 Spin(9) 类型、完整费米模块和两种 parity 均保留。Owner 要求本自然批次完成后暂停 goal，并检查仍在运行的子智能体；本批因此只收束已有推导，不启动下一批。

## 有限矩正点态

[有限矩点态推导](../work/stopped-finite-moment-point.md)证明，若实际物理正点态有有限半位置矩，则其普通动能与玻色势能分别有限。有限矩部分在全部超荷下保持，故可生成完整有限维点 multiplet。坐标 Clifford 乘子的紧支撑近似给强收敛交换子，得到

$$
P_E M_\alpha\psi=\frac13Q_\alpha\psi,
\qquad P_E=\mathbf1_{\{E\}}(h_N).
$$

这里投影到整个点空间，左测试向量不需另有位置矩，也不假设本征值孤立。对完整正交 multiplet，

$$
R_\alpha=M_\alpha\Phi-\frac q3\Phi\Gamma_\alpha,
\qquad
P_ER_\alpha=0,
\qquad
R_\alpha^*R_\alpha=\Phi^*V_B\Phi-\frac E9I>0.
$$

严格性由实际多项式电荷表达推出：若泄漏为零，则有限费米矩阵 $3(V_F-V_B)-E$ 在该态上为零，而它的行列式在原点非零，因此仅在零测集可能奇异。相应地 $\langle V_B\rangle>E/9$、$\langle K\rangle>4E/9$，但没有秩一致的额外严格量。

结合第 70 批的精确阈值结论，$E\notin\mathcal T_N^{\rm pp}$ 时整个点空间具有半位置矩。闭图定理、普通动能界和 Rellich 紧性给出有限重数。它不排除不同点能量聚积，也不声称谱隙。

在 $E_N=O(N^{-1})$ 的有限矩序列上，明确 Yukawa 常数 $\lambda_N=4\sqrt{2N(N^2-1)}$ 与径向不确定性给出

$$
\liminf_{N\to\infty}\frac{\langle |X|\rangle_N}{N^{5/6}}
\ge\left(\frac{81}{16\sqrt2}\right)^{1/3}.
$$

任意正点能量都可沿精确 proper-child 阈值下降到有限半矩正点态叶。记父质量平方 $A=2NE$、叶质量平方 $a_i=2n_ie_i$，则 $\sum_i\sqrt{a_i}\le\sqrt A$。若某叶质量保持正，则可提取真正的大秩有限矩正质量点序列；否则全部叶质量趋零，留下大秩零质量或固定秩正点谱趋零的分支。具有完整源权重、有限半矩和零自由通量的强制 canonical 阈值尾说明，现有通量条件不能单独删除后一分支；该例不是父 BFSS 本征态。

## 九方向局部压力

[局部压力推导](../work/core-nine-direction-local-pressure.md)在任意对易自伴基点 $D^0$ 处处理完整九方向扰动。设

$$
A_D=\sum_i\gamma_i\otimes D_i,\qquad
(L_Dw)_{ij}=D_iw_j-D_jw_i,
\qquad
\mathcal P_c(D)=\tfrac12\operatorname{Tr}\log\cosh(cA_D)
-\operatorname{Tr}\log\cosh(c\sqrt{L_D^*L_D}).
$$

迹 Hessian 分解为二颜色闭合路径；每个二颜色扰动的空间秩至多四，故可用已证 triality 强比较。全部对角颜色项为零。由此得到完整九方向二阶负号，再用正 cosh 乘积控制维数无关的 Taylor 余项：

$$
\mathcal P_c(D^0+Z)
\le-\frac{c^4}{6}\operatorname{sech}^4(cK_0)
\sum_{i<j}\|[D_i^0,Z_j]+[Z_i,D_j^0]\|_{\rm HS}^2
+216c^3z_{\rm op}z_{\rm HS}^2,
\qquad cz_{\rm op}\le\frac\pi{48}.
$$

这里 $K_0$ 为对易联合本征值的最大模，$z_{\rm op}^2=\sum_i\|Z_i\|^2$。在实际 BFSS 的规则对易颜色配置 $b$ 附近，Coulomb 法向条件给联合间隙 $\rho$ 的强制界；不要求有简单的 adjoint 谱。满足文中明确邻域条件时，

$$
\mathcal P_c(b+z)\le-\frac{\kappa_0N^2}{2d}U(b+z),
\qquad \kappa_0=\frac{c^4}{6}\operatorname{sech}^4(cK_0).
$$

这适用于真正九方向 tuple 和每个给定正时间，保留全部零模。邻域随颜色 gap 和时间退化，故还没有大秩统一半径或实际态捕获。

独立的[精确压缩反例](../work/core-nine-direction-compression-obstruction.md)给出九个实线性无关的 $4\times4$ 自伴 Gaussian-integer 矩阵及实际 Spin(9) gamma，否定对每个实 spinor 单独成立的全凹函数 majorization。完整整数 Bareiss 证书给严格缺口大于 $31/2$。这不否定平均矩阵 $M$、logcosh 比较或实际 adjoint 比较。实际 adjoint 的实反对称结构另给 Pfaffian 平方和表示，其系数比较仍未证明。

## 实际量子源与宏块几何

[宏块量子几何](../work/core-source-quantum-geometry.md)把实际两宏块 ordinary 残余作为待处理对象。其商空间覆盖熵不能由上一批单 orbit-tube 的 $-5\log x/2$ 增益普遍支付，因此需要完整相互作用量子估计。两宏块的真实规范切片保留普通子空间、完整费米空间、密度和额外非负主符号平方；配置示例并不是低能态或点谱反例。

该路线还闭合了一个真正的量子正结果：跨块 resultant 给密度平方根，其在全部 block-diagonal 坐标中精确调和，故半密度标量势为零。保留额外 kinetic square 后，法向 kinetic 与 potential 矩阵满足 $B(r)P(r)=q^2R^2I$，恢复完整振子—费米抵消。参考热上界把 residual-Gauss 不变的唯一 normal ground 与 excited 部分分开：前者保留两个物理 child 热迹，后者保留完整 kinematic child 热迹，未偷换成全程独立 child singlet。

在具有真实 operator-cut buffer 的收窄残余域 $r_0=cX^{-1/2}$，取充分大但固定的 $A$ 和 $t=A/X$，联合 child 球的完整 Fock 热迹与精确 normal 因子给

$$
\operatorname{Tr}_{G,J}e^{-(Ad/X)H_{N,\Omega,J}}\le e^{-\gamma d}.
$$

常数统一于 $m,n\ge2$；要求矩阵大小和 $X$ 充分大、$\log X=o(d)$。这个负热率支付了相应收窄残余分支，尚未证明整个实际源补集都能以有预算的归一化行进入这些域。


[条件源与原生宏块热](../work/core-coherent-complement-capacity.md)闭合两个实际接口。首先，仅改变外层 normal Gaussian 的 precision，保留同一个真实 cutoff 和所有真实源权重；两种归一化条件测度的行列式与未知 cutoff 概率恰好消去。低颜色参考保留高块、把低块改为保持迹的标量颜色单元。实际修改过的 fast charge、图连接和 Gauss 项给

$$
\|M-M_0\|\le C\Lambda^{24}a_c,
\qquad
\left|\log\frac{d\nu_M^\phi}{d\nu_0^\phi}\right|
\le C\Lambda^{32}Na_c=o(N^2)
$$

于已有 $a_c=N^{-1/3}$、$a_s=h^{\gamma_s}$、$\gamma_s<2^{-26}$ 范围内。参考 normal prior 可按颜色单元分解，但条件递推保留实际联合 cutoff 的倾斜边缘测度和全部 ordinary 变量。它比较实际对角源及正热迹，不把不同标签的协方差误作同一个 Loewner 比较。

其次，对完整 canonical charge $H=S^2$，精确归一化标量行满足

$$
\left\|\sum_j\chi_j e^{-\beta H}\chi_j-e^{-\beta H}\right\|
\le C\beta h^2\sup\sum_j|\nabla\chi_j|^2.
$$

选择单分量谱 gap 的 good/bad 行及互斥 rank 标签，结合真正 Dirichlet 原生边界的有限波传播，得到

$$
\delta_{\rm macro}\le \frac{C}{Nx^3}+Ce^{-cNx^3}
$$

的热算子范数误差。这个误差先从原始计数阈值扣除，全部跨标签协方差 $\chi_jC_{\rm out}\chi_{j'}$ 保留；没有向原始低能态收取一个未支付的质量阶 IMS 切割。

实际残余族能穿过既有外层源并避开临界高 rank 观察。在明确固定 safe geometry 和具有共同内球的实际 cutoff 实现中，积分前滤波源权重至少为 $e^{-C_{a_s}N}$，并不自动提供 $N^2$ 阶熵抑制。此下界不推广到任意未指定 cutoff 或之后另加的 scalar mask。一般残余几何下的完整宏块容量、全源覆盖与 bad 分支仍未闭合。

## 临界谱尾与普通定义域

[canonical 比较推导](../work/core-quadratic-canonical-comparison.md)对实际 $C=Q_cD$、返回行 $R=J^*D$ 使用同一个互补定义域上的正形式族

$$
H_t=C^*C+tR^*R,\qquad 0\le t\le1.
$$

它给非局部 harmonic 度量 $M^{\pm1/2}$ 的精确逆积分表示、慢变量指数尾界，以及添加内部 cutoff 后的完整 ordinary 超荷定义域。新增原投影 Gram 损失由指数尾界平方控制；普通能量比较的内部双交换子仍未支付。

另一路直接在原物理空间使用低秩配置集。若 $k_N\log N=o(N)$，共同颜色支撑秩至多 $10k_N$ 的配置集具有 $o(N^2)$ 覆盖熵。其足够窄的固定邻域保留全部 $2^{8d}$ 费米因子后，原生 Dirichlet 热迹仍指数小，给固定正能隙。完整标量行的梯度成本为 $O(h^2)=o(\mathfrak m)$，因此原始质量谱投影对该邻域的 Gram 为 $O(E\mathfrak m+h^2)$。

gap-free 光滑 trace 观察不损失 $1/t$ 导数，使剩余实际行满足

$$
\operatorname{Tr}\bigl[Q\mathbf1_{[0,2t]}(Q)\bigr]>\epsilon^2,
\qquad t\asymp N^{-2/3},
$$

并保留原始完整模块与质量形式预算。小 gap 的真实 SU(2) 配置族达到曲率 $\kappa\asymp a^3$，说明不能仅靠 large-gap 的 $a^2$ 推断删除它；但该族已包含在本批独立低秩热能隙覆盖中。剩余分散 trace 分支的 canonical child 捕获仍未证明。

## 协变源与垂直相关量

[协变传输推导](../work/core-vacuum-covariant-transport.md)对实际 $C=\delta G$、$K=[C,B]/h$、$Z=C\psi$、$W=K\psi$ 闭合了完整两级弱方程：

$$
\mathsf A Z+2W=o_{\mathcal H_{\mathsf A}'}(1),
\qquad
\mathsf A W-\mathscr J\psi=o_{\mathcal H_{\mathsf A}'}(1),
\qquad
\mathscr J=-2\sum_j(\partial_jK)h\partial_j+2[B,K]/h.
$$

常自伴块的酉共轭支付列及伴随行的 native 形式界，完整 kinetic current 未删除。实际 Casimir 恒等式给 $q_{\mathsf A}[Z]=4\langle U\rangle+o(1)$，并给 $Z,W$ 的能量上尾 $C/R^2,C/R$。下端估计和弱方程使 $Z,W,\mathscr J\psi$ 在同一固定正谱带具有非零范数。

这些是外部 adjoint 协变列，不能当作已有固定带消失定理中的物理 raw tuple。两者之间的完整 Clifford 重构仍缺失。

[轨道相关量推导](../work/core-vacuum-orbit-correlation.md)进一步给截断轨道列的有限频率径向传输、相位曲率表达和实际角向 Ward 能量。相关谱跃迁相差 $O(h)$，条件径向重叠为 $1+O(h)$，所以径向平均不使该曲率消失。正的 $h$ 阶压缩方差只在条件径向核上成立，现有实际 $o(1)$ 捕获不足以把它转成所需吸收。完整径向 cutoff 边界仍保留；原相关组合的 $O(h)$ 到 $o(h)$ 改进尚未闭合。

## 二元实际通道

[实际通道传输](../work/binary-effective-channel-transport.md)在固定秩、实际 parent 与选定 child 零模各具有某个大于四阶矩的条件下，把局部 singleton 投影粘成完整 $256$ 维全角向通道系数。重叠 chart 的慢坐标移动用实际 parent 的局部动能估计支付，不增加测试函数导数要求。完整十六行自由 Dirac 方程排除 $r^{-8}$ monopole，得到

$$
a\in L^2(r^p\,dc),\qquad p<\min(9,p_0+3).
$$

若 parent 有每个 $p_0<5$ 阶矩，选定通道因此有每个 $p<8$ 阶矩。封闭在该振幅上的 $R^{-3}$ 项已可求和，但 child 正交部分及完整拼接余项仍只受原 parent 质量控制，不能据此提高整个 parent 的矩或得到实际振幅极限。

同稿的实际法向 Hamiltonian 压缩在固定秩足够远管域给 $c_NR$ 能隙与慢变量 Agmon 衰减。精确 Schur 方程保留完整 child、Gauss、度量和原生边界，边界泛函指数小。充分条件中的秩依赖尚未在自然半径闭合，完整有效算符的 $R^{-3}$ 项也未化为选定通道的封闭 ODE。

## 后续障碍

有限矩点态路线现已明确落在严格泄漏、有限重数与零质量下降分支上；还需要真实源的新结构或统一质量信息。量子路线已有收窄残余宏块的负热率，仍需让整个实际源以有预算的行进入可控制的宏块域，并处理一般 ordinary 残余及 fallback。临界谱尾剩余分支需要实际 canonical 捕获；协变源路线需要物理 raw 重构或完整 current 的吸收；二元路线仍需控制 child 正交耦合与秩一致起始尺度。

这些均是原题的未完成部分。本批的局部压力符号、有限矩性质、配置反例与条件零模通道定理都没有被提升为原题答案。

## 来源与执行

本批在恢复时完整重读准确的本单元 ENTRY，前一批归类为实质进展。唯一论坛 overlap 检查针对第 70 批评论之后的新消息，结果为空；未重复检查。七条既有路线及一个既有代数助手完成新推导。新的完整推导在集成前读取；不对未变旧结论追加独立复核。

根任务的九方向局部定理只使用前批已证 triality 与已读 NIST DLMF cosh 乘积。根任务另阅读 Bourin–Lee 的正 Hermitian block 谱比较原论文作为探索线索，其正块假设不能直接用于当前 commutator 块，未作为新证明前提。二元通道沿用前批已定位的 Hoppe–Lundholm–Trzetrzelewski 有限 Clifford 表示分解；新 Casimir 排除直接计算。全部随机优化只用于寻找例子；保留的反例有任意精度整数证书，局部压力定理有完整解析推导。

没有新的越界读取事件；第 70 批已记录的行政 ENTRY 事件保留在历史来源记录中，不回溯宣称其未发生。本批不读 AGENTS2，不改 AGENTS，不读取其它单元或 partner 的本地、链接材料。Python 经 uv 用于计算、文档装配与本批机械检查。论坛 README 只用于已授权的发布流程。

本批机械检查覆盖 20 个指定文件，其中 10 个新文件全文、10 个旧文件仅检查新增内容；71 个本地链接、30 个目标、441 对展示数学定界符和 376 个公式标签通过相应检查。公式标签、控制字节、未完成标记、表格列与空白检查通过。检查不替代数学复核，未重跑已完成的旧研究计算。

## 发布记录

研究提交 [ace0c20](https://github.com/TheorySwampland/bfss-matrix-model/commit/ace0c2037ac89369b5d52effaf9be7b7c9cc174f) 已推送至 main，包含本批 20 个指定单元文件。随后只发布一次[论坛摘要](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6206710396)，含 10 个固定提交链接；API 全文读回与提交正文逐字比较通过。发布前远端同步无冲突，未暂存其它任务文件。此后按 Owner 的本批结束暂停要求执行 goal 状态变更及子智能体运行检查；该操作不表示研究目标已经完成。
