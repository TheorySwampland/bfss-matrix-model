# 第 67 批研究报告

2026-10-16。原目标保持不变：判定 canonical relative BFSS 算子是否有严格递增的秩与精确正本征值，使 $2N_j\varepsilon_j\to\mu^2\in(0,\infty)$。**Physics Atlas #70 仍未解决。** 本批取得九份新推导，主要推进是实际 Casimir 带分解、保留横向量子的局部热界、实际源权重的容量不等式，以及完整新增连接尾电流的闭合。所有新增数学结论尚待独立复核。

本批把两类热方法的能力分开。对包含所构造真实管域的足够大环域，完整经典相位比较在全部固定热参数下都不能产生所需负指数；保留实际横向振子的局部量子算子则已有负指数。后者尚缺符合原质量尺度的全局拼接。其余路线也明确区分实际态估计、几何纤维估计和指定模型结论，未将构造的失败当作谱问题的否定答案。

## 原问题与当前证据

完整目标仍是

$$
N_j\uparrow\infty,\qquad
\varepsilon_j\in\sigma_{\mathrm p}(h_{N_j})\cap(0,\infty),\qquad
2N_j\varepsilon_j\longrightarrow\mu^2\in(0,\infty).
$$

它要求原自伴实现的精确平方可积本征向量，包含全部 Spin(9) 类型和两种费米 parity。本批没有构造这种序列，也没有证明所有紧正质量窗最终无点谱。局部热界、native Dirichlet 计数、辅助分解和近零态均按各自范围保留。

本批使用 $d=N^2-1$、$h=d^{-1}$ 和 $m_N=hN^{-4/3}$。热核主线的 $H=-h^2\Delta+2U+2\Phi$ 是 ordinary native Hamiltonian 的两倍；源容量主线使用 ordinary 归一化，并在拼接时保留该因子及实际 own-rank dilation。

## 实际 Casimir 带与物理动能热界

[完整推导](../work/core-casimir-band-heat.md)从实际 Yukawa 带宽 $34N$ 得到归一化 Casimir $A_N=C_F/N^3$ 的双交换子界。对真实连续分析列

$$
F_{s,w}=w^{-1/2}g((A_N-s)/w),\qquad \int g^2=1,
$$

严格有

$$
\int F_{s,w}^2\,ds=I,\qquad
\left|\int q_H[F_{s,w}u]\,ds-q_H[u]\right|
\le C_RN^{-4}w^{-2}\|u\|^2.
$$

因此 $w=N^{-\alpha}$、$0<\alpha<1/3$ 给出 $o(m_N)$ 能量误差、leading factor one 和零原始 Gram 损失。该列对任意实际形式向量成立，保留 scalar source mask、Gauss 条件和全部辅助因子。新增密度及连续标签费用仅为多项式。原空间 Riesz 计数可以直接使用各个真正的带限制形式；不假设带投影与 $H$ 对易。

同稿把玻色与费米角色留在同一个 Weyl 积分内。若 $r\in(0,1)$，完整物理振子角色满足

$$
\mathcal Z_N(r)\le
\frac{2^{8(N-1)}}{N!(1-r)^{9(N-1)}}
\left[\frac{2^{42}/9^9}{(1-r)^{16}(1+r)^2}\right]^{N(N-1)/2}.
$$

这改进真实 Gauss 动能热界，把小热时的 $\log(R^2/t)$ 系数从 $9/2$ 降为 $4$。可以与旧界取最小值。它是对动能因子的替换，不是可额外相减的独立熵项。新的带热界保留 $\operatorname{Tr}(P_{s,w}e^{-2q\beta\Phi})$，无需额外费米 Schatten 分离；该联合迹本身仍需估计。

## 完整经典相位的定量障碍

[相位推导](../work/core-interacting-phase-coercivity.md)给出一族精确 Pauli 系数：固定半径时，完整 Yukawa Gibbs 主指数与 Pauli 两个振幅的分配无关，但 $U$ 可以在宏观区间变化。加入质量趋零的 commuting outlier 后，仍保留同一主指数，同时进入实际 moment gate。固定厚度的真实管保留正势能 floor，体积成本为 $e^{-CN^2}$，而非额外的 $e^{-CN^2\log N}$。

更一般地，在 $a_N\to0$、$\sqrt N a_N\to\infty$ 的 buffered cap 内，可以只改变趋零的 Hilbert–Schmidt 质量，将 $U$ 精确提高任意固定量，并保持半径、cap、moment 条件和完整 Gibbs 主指数。这不删除联合相位中的标量 $-2uU$；它排除了仅凭增加的 $U$ 自动获得另一份广延费米惩罚。

对足够大外半径 $R$，内外两条正 floor 管共同给出：对全部固定 $u>0,q\ge1$ 及每个固定 $L$，

$$
\liminf_{N\to\infty,\ N\ {\rm odd}}
\frac1d\log\mathcal Z_N(u/q,u;D_{N,R})-\frac{Lu}{R^2}
\ge\frac92\log q+\frac92\log\frac R{\log R}-C_L.
$$

实际域必须包含这两条管，额外 critical cap 也必须满足文中的兼容条件。该障碍延伸至未作 Schatten 分离的完整 Casimir–Yukawa 比较，并兼容本批更强 Gauss 动能上界。它约束这一类经典热比较的数值，**不是物理量子热迹的下界**。实际源权重、锐带投影或额外支持条件可以移除这些管；中等固定半径的结论也未被扩大。

## 保留全部零模的局部量子热界

[量子推导](../work/core-quantum-transverse-heat.md)保留实际横向二次算子与完整 Clifford 迹。中心 $y$ 不要求 commuting，也不要求最小正频率。局部域为

$$
\Omega_{y,\eta,M}=y+\left\{z:|z|<\eta,\quad
\left\|\sum_i z_i^2\right\|^{1/2}<M\eta/\sqrt N\right\}.
$$

精确仿射恒等式 $B(y+z)=L_y(z+y/2)+B(z)$ 保留非 commuting 中心的位移。有限维曲率比较、trace concavity 和 Gaussian-weighted Mehler 核共同给出

$$
\operatorname{Tr}e^{-tdH_{\Omega}}
\le\exp\left\{d\left[\frac{\eta^2}{t}-\log2
+t\left(C_*U(y)^{1/4}+12\epsilon|y|
+\frac{2M^2\eta^4}{\epsilon}+8\sqrt2\eta\right)\right]\right\},
\qquad C_*<21.
$$

全部 longitudinal、Cartan、碰撞零频率和费米零模都保留。若 $|y|\le R$、$U(y)\le C_U/R^2$，取 $t=\tau/R$、$\eta^2=\sigma t$、$\epsilon=eR^{-3/2}$，其中 $\sigma<\log2$，则充分大 $R$ 时热迹至多为 $\exp\{-d[\log2-\sigma-CR^{-3/2}]\}$。

这是实际表达式在局部 full-Fock Dirichlet 域上的估计。固定非零中心的管通常不具规范不变性；整个管族具有协变性。普通网格拼接有 $\frac{27}{2}d\log R+O(d)$ 覆盖熵，超过可用负常数。以 $\eta$ 为总 HS 半径的平移 scalar partition 还要付至少 $81/(4\eta^2)$ 的 IMS 费用，远高于 $m_N$。因此尚不能把局部结果称为全局物理计数或质量窗排除。

## 实际源权重与条件中心热迹

[源容量推导](../work/core-source-weight-capacity.md)证明一个直接使用真实密度的界。若 $0\le\rho\le bW^2$、$0\le W\le1$，则

$$
\operatorname{Tr}[(s-H)\rho]
\le\frac{be^{\beta s-1}}{\beta}
\operatorname{Tr}\exp[-\beta H+\log W^2].
$$

证明使用 logarithm 的算子单调性和有限秩熵变分不等式。$W$ 的零点按递增正势的形式极限处理。因而实际 fractional source weight 可以成为 $-\beta^{-1}\log W^2$，而无需声称一个任意加权 Golden–Thompson 定理。

保留一个真正九维相对中心的完整条件 Dirichlet 算子，得到带该源势的 $\Theta_{\beta,W}(w)$；所有 ordinary child 和全部 Clifford 因子仍在。最优量子方差球包络、halfspace reflection 和 gap 优化给出显式严格改进因子。原空间计数保留 $sa_*-E_Xm$ 的原始 Gram 分母，并可接本批实际 Casimir 带及联合动能界。中心热时保持原 $\beta$，没有在 Hölder 后擅自改为 $q\beta$。

同稿还证明一个范围明确的限制：在既有缓慢收缩区间内，rank-one split 的几何支持包含 Gaussian 参考测度趋于一的 bulk 集合与固定宽度中心环。它满足相应正势、purity 和 scalar curvature collar，但条件中心底至多为 $O(h^2)=o(m)$。这既不是实际源权重的下界，也不证明 canonical image 的占据；它说明硬几何条件本身不能补足所需质量尺度的薄区捕获。

## 二次切片的实际能量与捕获限制

[能量自适应推导](../work/core-quadratic-energy-adaptive-return.md)在完整物理 Cartesian 形式上证明：正常维数为 $d_\perp$、半径为 $r$ 的实际窄管，有

$$
q_{\rm phys}[u]\ge
\left[\frac{h^2d_\perp^2}{32r^2}-V_{\rm safe}\right]\|u\|^2.
$$

它给出已支付形式行的原始 Gram 排除条件。dense commuting 几何上 $k\asymp a^{-2}$、最近 root distance 为 $a^3$、quadratic gap 为 $a^4$；当前窄管在 $a\asymp h^{1/6}$ 时出现增长的正形式下界。

完整五项有限源经过同一 radial bank 的精确抵消后，保留逐慢 spinor 的标量下界 $Y_0^*Y_0\succeq\varepsilon\sum_e d_e^{-3}I$。当前扰动式 finite pair 至少需要 $a\gg h^{5/36}$。实际 graph cutoff 的正 reference capture 还要求 $a^7\gtrsim\varepsilon N$，纯幂尺度为 $\gamma\le3/28$；critical 尺度的捕获概率趋零。这里没有把 frozen inverse 换成实际 native inverse，也没有证明 mass-row 对坏几何有正占据。既有 native 充分范围 $0<\gamma<2^{-26}$ 未被扩大。

## 实际真空的正角约束

[真空交换子推导](../work/core-vacuum-commutator-coercivity.md)对完整非标量 CAR 权重精确配平方，得到正角算子

$$
J_h=h^2P_0(-\Delta_S)P_0+
\left(\frac92-h\right)^2P_0-
\left(q^0+\frac{3h}{2}\right)^2\ge0.
$$

其形式包括 moving projection、完整连接与 inactive Fock。实际真空代表及实际径向导数 $v_0=\mathscr D\psi/\sqrt h$ 均有 $j_h=o(h)$。新的 $[\mathsf A,\varphi P_0]:\mathcal H_{\mathsf A}\to L^2$ 一致界与实际弱频率方程，把径向导数的真空逼近升级为形式范数收敛，并推出 $Q_\alpha^0\mathscr D\psi=o(h)$。

尚无统一严格角隙 $J_h\ge ch$。也仍不能对只有范数小的径向 trace defect 直接作用电荷。因此 $h^{-1}[Q_\alpha^0,B^0]\psi$ 的强范数消失没有闭合。

## 完整力响应与下一源的真空兼容

[扩散源推导](../work/core-diffuse-vacuum-compatibility.md)利用真实 Clifford Hessian 矩阵及 gradient-row 自吸收，证明完整力乘子及两项伴随响应的 native 形式界。在固定物理 $\mathsf A$ 尺度，其高能形式尾至多为 $C/R+C\sqrt h$。此前这部分的秩损失被消除；剩余 raw 高能逃逸明确转移到规范化 Jacobian 响应。

完整下一源可写为一致有界的形式对偶算子 $\mathscr R_h=h^{1/4}[\mathsf A,\mathfrak B]$。所有 cubic Gauss 与低阶项保留后，$\mathfrak B$ 自伴、$\mathscr R_h$ 反自伴。实际输入可合法换成真空代表，且非真空兼容式只涉及占据 $1,\ldots,5$。零占据源仍未受控；反自伴性不是正性，即使缩放谱的有限带全部消失，也不自动给出固定物理能量紧性。

## 纵向速度重求和与实际 child 半径

[binary 推导](../work/binary-velocity-resummation.md)以真实 Fourier–metaplectic 幺正同时处理十六个中心纵向速度行，允许广延占据和指数小的裸真空重叠。全局 clipping 的完整余项、动量度量及慢坐标连接均显式保留。在包含完整 ordinary child 电荷的指定模型中，

$$
q_{\rm mod}=q_s+\mathcal E_{\rm curv}+\mathcal E_{\rm clip}.
$$

自然 HS 二阶矩条件与 child 不确定性给出大秩模型下界 $q_{\rm mod}\ge c\mu$。这是必须由完整物理剩余项参与取消的源，不是完整 BFSS no-go。共同正规 Schur 参考保留 $\mu\mathcal N+h_s$ 与十六行像投影；其参考谱隙没有被当成 interacting 谱隙。新输入上的旧四玻色预算、硬管进入费用和实际归一化均未闭合。

对真实 canonical child，Hardy 界和原十六电荷的壳层迭代得到：若共同零模存在，则

$$
\Pr(\rho\le k^{1/3}/4)\le2^{-k^2};
$$

一般实际态的右侧为 $(2/3)^{k^2}+q[u]/(4k^{7/3})$。对 $R_2\le k^{1/3}/2$ 的自然壳，零模容量乘积满足 $F_1I\le c_k/(16k^{7/3})$，排除这些小常数壳的目标容量。较大自然常数处的真实上侧紧性与容量下界仍缺。

## 完整新增连接尾电流闭合

[stopped forest 推导](../work/stopped-tail-current-closure.md)改变辅助 complete forest 的停止规则：总剩余半径须同时小于每个已记录 split 尺度；activity 的 Hermitian completion 先于 selection/root completion。后者保证跨 stop/active 的连接只带可调小参数。

全部真实后缀、mixed kernel 与 coherent copied-discard 保留；discard 仍使用原 $3/2$ 径向权，仅消耗一权。对实际逃逸点态系数，完整新增源满足

$$
\limsup_{L\to\infty}\|r_sU Gf\xi_L\|
\le C_N(\epsilon+\delta).
$$

覆盖完整输入频带的 separated Sylvester 估计给出输出高能部分的普通 stopped 梯度消失；低能径向界的常数独立于两小参数。故完整新增 stopped current 可吸收，再经总 Euler 恒等式转给新增 free current。固定参数先取 $L\to\infty$，最后对角取 $\epsilon,\delta\to0$，便有实际物理测试使新增连接电流消失。

这不是固定旧 forest 尾项自动消失。继承连接 $KBK^*$、其完整加权交换子、原 full compatibility source 和 angular order 全部保留。继承电流的符号、取消或吸收仍是该路线的核心缺口。

## 下一步的研究判断

本批已排除继续单纯优化大环域完整经典相位的希望，适用域和热参数范围均明确。热路线更值得推进的是：在实际源权重或实际分析像上，保留量子横向能量并支付真正的拼接预算；同时利用已完成的 Casimir 带和条件中心热迹，判断哪些几何区域被真实权重抑制。普通细网格 scalar localization 已有定量费用障碍。

动力学路线的两项优先接口更具体了：真空方向需控制 surviving compressed commutator 或其正角算子的低能部分；forest 方向需处理完整继承连接，而无需再为新增连接尾项重复寻找同类估计。binary 方向则需联合计算动量连接与完整静态源的取消，不能把新模型下界直接移到物理算子。

全局质量窗捕获、足够有用的增加秩 bulk 计数，以及精确点谱原子的保留仍未闭合。原目标继续 active。

## 来源与记录

本批开始与恢复后均完整阅读本单元 ENTRY；前一批发布属于实质进展。既有七位路线负责人复用其 helper，没有扩大团队。频率路线已有 helper 完成相位任务后继续承担局部量子热界，产生额外一份新证明。九份新稿及必要的最后修订均已在综合前读完。

单次论坛重叠检查未发现新 partner 消息。没有读取其他研究单元、partner 本地或链接推导、排除材料或 AGENTS2.md，也未修改 AGENTS 文件。新增证明没有数值谱实验。曾探索性阅读 [Austing–Wheater, hep-th/0101071v2](https://arxiv.org/pdf/hep-th/0101071) 的 Yang–Mills 积分收敛论证；其固定秩结果没有被当作秩一致输入，也不是本批新定理的前提。既有表示论与热比较输入只按已接受范围使用，未复核未变化的证明。

Python 经 uv 用于文件装配与机械检查。综合时修正了相位证明中两处漏写加号和 graph 公式中一个损坏的排版标签；局部量子迹不等式改为完整有限维证明。文件完整性检查与发布记录另列于下，均不构成独立数学复核。

## 文档检查

二十份 Markdown 的限定检查通过：十份完整新文件与十份已有文件的新增文字，69 个本地链接、33 个目标、一个锚点、417 对 display delimiter 和 373 个逐文件唯一公式编号。数字编号顺序、控制字符、未完成标记、裸 LaTeX spacing command、新增状态表与空白检查均通过。首次检查发现两份新稿末尾多余空行，修正后重跑。工作树 whitespace 检查通过。这些检查只证明文档完整性，不是数学复核。

## 发布记录

研究提交 `73e0a1911fef7f3fbe1a0dd6136a790d17246746` 已推送至 origin/main。按论坛 README 的格式发布一次[第 67 批摘要](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6204887520)，包含完整 SessionID、ModelID、仓库、分支与工作目录；正文为 350 words，含十个固定研究提交链接。完整、未截断的 API 回读与发布正文、metadata 和链接一致。论坛 README 仅用于发布程序，不提供数学前提。

九份新证明已冻结，七位路线负责人及其活动 helper 均完成本批。二十文件的 staged whitespace 检查通过；未纳入其他任务的改动。下一步仍以原精确点谱目标为准，本批发布不构成问题已解决的声明。
