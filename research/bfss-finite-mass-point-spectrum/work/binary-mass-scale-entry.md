# 第 64 批：质量尺度进入的硬轴障碍

## 结论与边界

本批继续[第 63 批的实际振幅 cutoff 与普通电荷图](binary-supersymmetric-connection-transfer.md)，检验其中仍未支付的慢变量支撑条件能否承载质量尺度低能量。得到的主要结果是一个实际物理形式下界，适用于整个快、慢 Clifford 模块，不限制快占据或法向振幅：

\[
\boxed{
q_\tau[\psi]
\ge
\mu_0N^2
\left(
c\frac{\lambda_0}{\eta_*^2}
-C\eta_*-C\sqrt{\lambda_0}
\right)\|\psi\|^2 .
}
\tag{1}
\]

这里 $\psi$ 是支撑在下述分离环带与硬轴慢管域内的实际物理态。该估计保留全部 Gauss 重构，并在实际轴向快 Hamiltonian 内精确配对玻色、费米零点；它不是对某个变换后 Taylor 系数的估计。

因此，第 63 批中便于连接预算的条件 $\eta_*^2\lesssim\lambda_0$ 不能同时被当作免费可实现的质量尺度低能支撑。固定其隐含常数、再取足够小的 $\lambda_0$ 时，(1) 反而给出 $q_\tau\gtrsim\mu_0N^2$。更一般地，存在固定小 $a>0$，使

\[
\eta_*\le a\lambda_0^{1/3}
\quad\Longrightarrow\quad
q_\tau[\psi]\ge
c_a\tau^{2/3}N^{7/3}\|\psi\|^2 .
\tag{2}
\]

这识别出当前候选构造的一项实际进入障碍：要追求 $O(N^{-1})$ 能量，不能把 child 矩阵全部压在过小的 $N^{1/3}$ 算子半径内。第 63 批已支付的法向振幅 cutoff 不解决这一慢变量问题。

本文还记录固定 $e^Se^T$ 候选在中心、常慢 jet 上留下的四玻色实际源列。它说明已有纯四费米子修正没有消除全部四阶能量系数，但不将有限阶系数提升为固定非零耦合的能量下界。

本批没有构造 $O(N^{-1})$ 的质量尺度候选，没有证明更宽慢管域内不能存在这种候选，也没有解决原问题的正点谱原子问题。 新推导尚待独立复核。

## 实际管域与物理形式

令

\[
\begin{gathered}
N=m+\ell\ge3,\qquad M=m\ell,\qquad s=\min(m,\ell),\\
\mu_0=\tau\Delta_0,\qquad
\lambda_0=\frac{N}{\tau\Delta_0^3},\qquad
0<\lambda_0\le\lambda_* .
\end{gathered}
\tag{3}
\]

固定空间轴 $e$，在 $z_e=0$ 的物理二块图中写慢块矩阵为 $A_r\in\mathfrak{su}(m)$、$B_r\in\mathfrak{su}(\ell)$ 和相对中心差 $d_r$。这里用 Hermitian 实坐标表示 Lie 代数，$A_r,B_r$ 均无迹。实际跨块映射为

\[
L_rZ=d_rZ+A_rZ-ZB_r,\qquad
d_e=\Delta>0 .
\tag{4}
\]

支撑条件为

\[
\begin{gathered}
\Delta_0\le\Delta\le2\Delta_0,\\
\eta(b):=
\left\|\frac{L_e}{\Delta}-I\right\|
+\sum_{r\ne e}\left\|\frac{L_r}{\Delta}\right\|
\le\eta_*\le\eta_0<1 .
\end{gathered}
\tag{5}
\]

所有映射范数为矩形矩阵 Hilbert–Schmidt 空间上的算子范数。$\eta_0$ 是固定小常数。它同时控制 child 算子大小、横向相对中心及轴向正间隔；本文并不把“硬轴”仅理解为 $L_e>0$。如果只保留间隔而撤去慢管域上界，下面的 Heisenberg 障碍便不适用。

使用[第 62 批的完整物理动能](binary-native-clifford-return.md#重构轨道动量)：

\[
\begin{aligned}
q_\tau[\psi]
&=q_K[\psi]+\langle\psi,(V_\tau+Y_\tau)\psi\rangle,\\
q_K[\psi]
&=\frac12\|p_b\psi\|^2+\frac12\|p_z\psi\|^2
+\frac12\|\mathsf Ap_z\psi
+\mathsf Bp_{b_\perp}\psi-\mathcal J_b\psi\|^2 .
\end{aligned}
\tag{6}
\]

该等式在密度平坦化后的物理图中成立；$\mathcal J_b=K_e^{-1}G_{\rm off}^{\rm spin}$，原排序、轨道 spin 与半密度项均按已有表达保留。以下仅将最后一个完整平方作为非负项丢弃，没有删除其中某个交叉项，也没有另加 child-singlet 条件。

先对共同物理核上满足 (5) 的向量推导，再由形式闭包延拓。硬支撑允许 Hilbert 值的 Sobolev 向量，不要求在支撑边界上另有光滑性。

## 慢管域的实际动能费用

令 $y$ 收集九个方向的全部 child 无迹实坐标，维数为

\[
D_c=9(m^2+\ell^2-2)\ge c_DN^2,
\qquad N\ge3 .
\tag{7}
\]

由归一化偏迹的算子范数收缩性，(4)、(5) 给出

\[
\begin{aligned}
|d_r|&\le\|L_r\|,\qquad r\ne e,\\
\|A_r\|_{\rm op}+\|B_r\|_{\rm op}
&\le C\|L_r-\Delta\delta_{re}I\|,\\
|y|^2
=\sum_r(\|A_r\|_{\rm HS}^2+\|B_r\|_{\rm HS}^2)
&\le C N\eta_*^2\Delta^2 .
\end{aligned}
\tag{8}
\]

例如，对 $L_r=d_rI+A_r\otimes I-I\otimes B_r^{\mathsf T}$ 先在第二因子取归一化偏迹，得到 $d_rI+A_r$；再取全迹得到 $d_r$。相减便控制 $A_r$，$B_r$ 同理。因 (5) 使用各方向范数的和，方向平方和不会再产生秩因子。

固定相对中心坐标与所有其他变量，把 $\psi$ 看作 $y$ 的 Hilbert 值函数 $f$。对其零延拓使用分部积分，得到

\[
D_c\|f\|^2
=-2\operatorname{Re}\langle yf,\nabla_yf\rangle
\le2\||y|f\|\,\|\nabla_yf\| .
\tag{9}
\]

$\Delta$ 只依赖相对中心轴坐标，不依赖 $y$。代入 (8) 后再积分其余变量，得

\[
\begin{aligned}
\frac12\|p_y\psi\|^2
&\ge c\int
\frac{N^3}{\eta_*^2\Delta(b)^2}
\|\psi_b\|^2\,db\\
&\ge
c\mu_0N^2\frac{\lambda_0}{\eta_*^2}\|\psi\|^2 .
\end{aligned}
\tag{10}
\]

这里只使用支撑和实际 canonical 慢梯度。$f$ 可以在整个快 Fock 模块、慢 Clifford 模块和其他坐标上任意纠缠。$N=2$ 的 $(1,1)$ 分裂没有 child 坐标，故不在本结论范围内。

## 保留轴快零点

将实际玻色势中含轴 $e$ 的跨块部分记为 $V_{e,f}$。由于图中 $z_e=0$，它是精确的正二次势：

\[
V_{e,f}
=\frac{\tau^2}{2}\sum_{r\ne e}|L_ez_r|^2,
\qquad
V_{e,f}\ge c\tau^2\Delta^2|z|^2 .
\tag{11}
\]

这里 $z_r$ 是与 (6) 动能归一化一致的实坐标。轴交换子中 $[b_e,b_r]$ 为块对角、$[b_e,z_r]$ 为非对角，两者 Hilbert–Schmidt 正交。所以 $V_\tau-V_{e,f}$ 恰是含轴的 child 平方与所有非轴完整平方 $\|[b_r+z_r,b_s+z_s]\|^2$ 之和，均非负。没有把非轴平方先展开成不定号交叉项再逐项删除。

令 $Y_{e,f}$ 为由 $X_e$ 产生、作用在跨块快费米子上的完整轴 Yukawa。于是

\[
H_{e,f}
=\frac12p_z^2+V_{e,f}+Y_{e,f}
\ge0 .
\tag{12}
\]

这是对每个固定 $b$ 的全 Fock 纤维下界。由 (5)，$L_e$ 的本征值属于 $[(1-\eta_*)\Delta,(1+\eta_*)\Delta]$；八个横向玻色振子的频率与相应快费米子 sea 完全配对。因此 (12) 精确保留相反的零点常数。只在固定纤维上使用此下界，无需对角化 frame 的慢导数。

为吸收剩余线性 $z$ Yukawa，取 $0<t\le1/2$。把玻色弹簧常数乘 $1-t$ 后，其零点乘 $\sqrt{1-t}$，费米子 sea 不变，故

\[
\frac12p_z^2+(1-t)V_{e,f}+Y_{e,f}
\ge 8\tau\sum_{a,b}\omega_{ab}
\bigl(\sqrt{1-t}-1\bigr)
\ge-Ct\tau\Delta M .
\tag{13}
\]

这里 $\omega_{ab}>0$ 是 $L_e$ 的本征值，每个 gap 对应十六个实玻色坐标和十六个复费米模式。式 (13) 是实际振子的不等式，不需要快占据、真空重叠或 $tM\ll1$。

## 剩余 Yukawa 的统一控制

按矩阵块线性分解

\[
Y_\tau=Y_{e,f}+Y_{b,\mathrm{rem}}+Y_z .
\tag{14}
\]

$Y_{b,\mathrm{rem}}$ 包括全部 child Yukawa 以及所有非轴慢背景的快 Yukawa。相对中心轴 $d_e$ 对 child 的伴随作用为零；其余慢伴随矩阵由 (8) 及 (5) 控制。有限个 spin 方向的 Clifford 二次型范数受单粒子系数迹范数控制，故

\[
\|Y_{b,\mathrm{rem}}(b)\|
\le C\tau\eta_*\Delta N^2 .
\tag{15}
\]

此处控制的是完整 Clifford 二次型算子范数，没有选择慢 Clifford 极化或快 sea。

对 $Y_z$ 使用跨块矩阵的奇异值。矩阵 $Z_r$ 的伴随作用中，每个奇异值出现至多 $CN$ 次；固定 spin 维数仅改变常数。因此

\[
\begin{aligned}
\|Y_z(z)\|
&\le C\tau N\sum_{r\ne e}\|Z_r\|_*\\
&\le C\tau N\sqrt{s}\,|z|,
\qquad s=\min(m,\ell) .
\end{aligned}
\tag{16}
\]

具体地，对完整 Hermitian 非对角矩阵 $z_r^{\rm full}$，有 $\|\operatorname{ad}_{z_r^{\rm full}}\|_1\le2N\|z_r^{\rm full}\|_*=4N\|Z_r\|_*$。投影到实际无迹子空间及相对 $U(1)$ 不增加迹范数。式 (16) 保留了快、慢费米子的实际混合，并不把 $Y_z$ 当作快空间上的标量系数。

结合 (11) 和 Young 不等式，得全 Clifford 形式界

\[
Y_z\ge-tV_{e,f}
-C\frac{N^2s}{t\Delta^2}I
\ge-tV_{e,f}
-C\frac{NM}{t\Delta^2}I .
\tag{17}
\]

最后一步使用 $N^2s\le2NM$，对平衡与不平衡分裂均成立。这里没有法向振幅支撑条件。

将 (13)、(15)、(17) 放回 (6)，只丢弃完整的非负剩余项，得到

\[
q_\tau[\psi]
\ge\frac12\|p_y\psi\|^2
-C\mu_0
\left(\eta_*N^2+tM+\frac{\lambda_0M}{t}\right)
\|\psi\|^2 .
\tag{18}
\]

取 $t=\sqrt{\lambda_0}\le1/2$，代入 (10) 以及 $M\le N^2/4$，即得 (1)。整个论证从未单独用未抵消的负快 sea 下界 $-C\mu_0M$ 代替 (12)。

## 对实际进入条件的含义

若固定 $C_0>0$ 且 $\eta_*^2\le C_0\lambda_0$，则

\[
q_\tau[\psi]
\ge\mu_0N^2
\left[\frac c{C_0}
-C(\sqrt{C_0}+1)\sqrt{\lambda_0}\right]\|\psi\|^2 .
\tag{19}
\]

因此，存在只依赖 $C_0$ 的 $\lambda_*(C_0)>0$，使该支撑上的所有物理态满足

\[
q_\tau[\psi]
\ge\frac{c}{2C_0}\mu_0N^2\|\psi\|^2 .
\tag{20}
\]

特别地，第 63 批在这种管域内推出的良好连接预算仍是正确的条件估计，但不能据此宣称存在同时具有相应支撑与 $O(N^{-1})$ 能量的态。先支付法向 cutoff，再将实际态逆变换为 $g=U^*\psi$，也不会改变 (20)。

若 $\eta_*\le a\lambda_0^{1/3}$，则 (1) 的括号至少为

\[
\lambda_0^{1/3}
\left(\frac c{a^2}-Ca-C\lambda_0^{1/6}\right) .
\tag{21}
\]

先选固定小 $a$，再选固定小 $\lambda_*$，便得到 (2)，因为

\[
\mu_0\lambda_0^{1/3}N^2
=\tau^{2/3}N^{7/3} .
\tag{22}
\]

在 canonical 尺度 $\tau=1$、$\Delta_0=AN^{1/3}$ 下，条件 $\eta_*\le a\lambda_0^{1/3}$ 就是 $\eta_*\Delta_0\le aN^{1/3}$。所以即使增加分离常数 $A$，也不能在保持 child 实际算子半径过小的同时得到所需低能量。

式 (2) 只排除固定小常数乘 $N^{1/3}$ 的窄慢管域。它不排除较大的固定常数乘 $N^{1/3}$，不要求低能态的每一点都满足一个反向半径下界，也不提供该更宽区域中的低能态构造。

## 固定组合修正留下的四玻色源

这一节只考察中心背景的局部 jet，沿用[第 60 批](binary-combined-charge-remainder.md)的同一外部参数与同一完整电荷：

\[
\begin{gathered}
\mathcal Q_\alpha(t)=E_\alpha+tV_{1,\alpha}+t^2W_{2,\alpha},
\qquad W_t=e^{tS}e^{t^2T},\\
e^{-tS}\mathcal Q_\alpha(t)e^{tS}
=E_\alpha+tD_{1,\alpha}+t^2C_{2,\alpha}+\cdots,\\
\varepsilon=(\tau\Delta^3)^{-1/2},\qquad
\mathscr E f=\frac14(E_\alpha f)_\alpha,\qquad
\mathscr C=\frac14(C_{2,\alpha}J)_\alpha,\qquad
\mathscr E^*\mathscr E=\mathcal N .
\end{gathered}
\tag{23}
\]

归一化电荷为物理电荷除以 $\sqrt\mu$；$\varepsilon$ 仍留在原系数与其慢导数中。$J$ 是固定 Gaussian–Slater 真空嵌入，保留全部慢 Clifford。$t=1$ 才是实际组合；下面不对 $t=1$ 声称截断误差小。

令 $P_{jk}$ 投影到 $j$ 个快玻色子、$k$ 个快费米子的 sector。使用已接受的[原生四玻色列](binary-vacuum-correction.md#scalar-four-boson-column)式 (3)、(6)、(11)，在无量纲快坐标 $x=\sqrt\mu z$ 中有

\[
\begin{gathered}
\mathcal P_4(x)
=-\sum_{r,s}\operatorname{Re}\operatorname{Tr}
\bigl[(X_rX_s^\dagger)^2\bigr],\\
K_B:=P_{40}H_2^{\rm BF}J
=\varepsilon^2:\mathcal P_4(x):J,
\qquad
K_B^*K_B=8\varepsilon^4M(M+1)I .
\end{gathered}
\tag{24}
\]

$X_r$ 在本式仅表示归一化快矩形坐标，冒号按其中心 Gaussian 作 Wick 排序；其复坐标协方差为 $1/2$。右端的恒等算符作用于整个慢 Clifford 模块。原生结果中其他慢 Clifford 分量不含四玻色子列。

式 (24) 与当前 frame 的接口有两个要点。首先，BF 共轭增加的二阶 Hamiltonian 项为

\[
H_2^{\rm BF}-H_2
=[H_1,S]+\frac12[[\mathcal N,S],S] .
\tag{25}
\]

$H_1,S$ 各只含一个玻色因子，所以 (25) 至多含两个玻色因子，不能改变 $P_{40}$ 列。其次，Gaussian 慢动能的四玻色部分只来自第一对数导数的平方，第二对数导数至多二次。因此已有共同首 jet 足以把原 physical principal frame 的四次部分迁移到当前 selected frame；这里不假定两个 frame 的全部二阶导数相同。

完整平方的系数恒等式是

\[
H_2^{\rm BF}
=\frac1{16}\sum_\alpha
\left(D_{1,\alpha}^2+\{E_\alpha,C_{2,\alpha}\}\right) .
\tag{26}
\]

中心处 $D_{1,\alpha}J=JS_\alpha$。$D_{1,\alpha}$ 的慢微分 principal coefficient 只含慢 Clifford，其余系数至多二玻色子。再作用一次时，乘法或快微分作用于中心值至多产生二玻色子；慢微分作用于中心消失的法向首列，其后继仍至多二玻色子。因此

\[
P_{40}D_{1,\alpha}^2J=0 .
\tag{27}
\]

这一步没有把慢导数冻结。共同首 jet 还给出 $E_\alpha J$ 及其慢首 jet 为零，而 $C_{2,\alpha}$ 的慢微分阶数至多为一，故相关中心列满足 $C_{2,\alpha}E_\alpha J=0$。由 (26)、(27)，

\[
P_{40}\mathscr E^*\mathscr C=K_B .
\tag{28}
\]

定义电荷直和中的实际列

\[
\mathscr L_B=\frac14\mathscr E K_B .
\tag{29}
\]

$E_\alpha$ 保持总快占据数，并把纯四玻色子列送入 $P_{31}$。结合 $\mathcal NK_B=4K_B$、(24)、(28)，得到

\[
\boxed{
\mathscr L_B^*\mathscr L_B
=\mathscr L_B^*\mathscr C
=2\varepsilon^4M(M+1)I .
}
\tag{30}
\]

第 60 批已移除的四费米子源列为

\[
\mathscr L_F=\frac14(E_\alpha TJ)_\alpha,
\qquad
\mathscr L_F^*\mathscr L_F
=14\varepsilon^4M(M+1)I .
\tag{31}
\]

它位于 $P_{13}$，与 $\mathscr L_B$ 严格正交。因而第 60 批的列分解可以细化为

\[
\begin{gathered}
\mathscr C=-\mathscr L_F+\mathscr L_B+\mathscr C_{\rm rest},\\
\mathscr L_F^*\mathscr C_{\rm rest}
=\mathscr L_B^*\mathscr C_{\rm rest}=0,\\
\mathscr C_\perp
=\mathscr L_B+\mathscr C_{\rm rest},\qquad
\|\mathscr C_\perp u\|^2
\ge2\varepsilon^4M(M+1)\|u\|^2 .
\end{gathered}
\tag{32}
\]

这里 $\mathscr C_\perp$ 正是同一个 $e^{tS}e^{t^2T}$ 共轭后的二阶法向电荷列，不是另行优化过的列。

在常慢系数的中心 jet 上，canonical 慢电荷满足 $S_\alpha u=0$。第 60 批式 (19) 中的慢电荷与三阶列交叉于是严格为零，完整中心 Gram 的四阶系数满足

\[
\boxed{
g_4[u]=\mu\|\mathscr C_\perp u\|^2
\ge\frac{2M(M+1)}{\tau\Delta^5}\|u\|^2 .
}
\tag{33}
\]

在平衡分裂、$\tau=1$、$\Delta=AN^{1/3}$ 时，右端为 $cA^{-5}N^{7/3}\|u\|^2$。因此固定 $S+T$ 的中心四阶项不能全部归入仍可能由慢三阶交叉抵消的部分：常慢 jet 已留下明确的正交四玻色来源。

常慢 jet 不是归一化物理 packet。式 (33) 仅是固定秩的外部参数 Taylor 系数；第 60 批式 (21)–(24) 的完整 Duhamel 行在 $t=1$ 仍须保留，本批没有证明其秩一致的小性。非中心慢导数、宽慢管域中的 child 谱及实际有限耦合余项都可能影响最终能量，所以 (33) 不能用作另一条实际质量尺度排除定理。

## 下一项实际缺口

本批把两个层面分开了。实际支撑层面，(1) 已证明必须容纳至少自然 $N^{1/3}$ 尺度的 child 算子宽度，不能继续通过 $\eta^2\lesssim\lambda$ 压低所有慢连接误差。局部正规形层面，(32) 给出固定 $S+T$ 尚未移除的具体源列；仅有原生四费米子重求和不足以消除该列。

若继续这条候选路线，下一步需要在更宽慢区域中同时构造低能 child 数据和控制完整物理电荷，或者对 (32) 的实际四玻色源作能保留全阶余项的进一步处理。单独把分离常数选得更大、使用第 63 批的快振幅 cutoff，或只追加固定阶形式展开，都没有支付上述实际进入成本。

## Sixty-fifth-batch continuation

The sixty-fifth-batch continuation admits natural child width in the ordinary graph, constructs a genuine four-boson transport correction and identifies actual child cutoff capacity conditions. The full residual and unconditioned child input remain open. See the [new derivation](binary-wide-tube-correction.md).
