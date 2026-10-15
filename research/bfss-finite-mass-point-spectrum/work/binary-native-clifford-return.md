# 第 62 批：连接行回到完整物理平方

## 结论与边界

本批接续[第 61 批的原生连接预算](binary-combined-native-budget.md)，将其用于同一个三角 frame 和同一个组合幺正下的完整物理动能，而不从方向平方和推断孤立的慢 Clifford 收缩界。

所得机制是精确的。慢动量与慢 Clifford 系数必须同步共轭；两者满足协变常数关系，完整 frame 的 Maurer–Cartan 曲率为零。因此完整 canonical 慢动能电荷的平方严格为协变动量平方和的一半。这个恒等式包含连接导数、连接交换子和旋转后的 Clifford 系数导数，不需要逐项将它们估成小量。

重构轨道动量也可纳入同一个预算。关键是其慢微分只含横向块方向，而本批指定的 $W_{\rm tri}$ 只依赖轴间隔 $\Delta$。相应新增连接返回物理空间后只剩三角 frame 的局部一阶生成元，保持实际法向振幅支撑。由此得到整个物理动能的条件比较，以及完整十六电荷平均平方与一个明确保留形式的比较；没有额外的慢 Clifford 维数因子。

此外，文末用实际五阶 Clifford 代数另行证明四费米子 sea 增量的直接收缩界。它在整个快、慢 Clifford 模块上保持第 61 批的 $O(\mu\lambda^3M)$ 中心预算；该证明不依赖前述完整动能恒等式。

比较形式保留全部快动量、Gauss 重构、势和 Yukawa 项。它的正动能部分仍可能很大，不能用可能发生大幅势能抵消的总能量替代。本批没有闭合完整低能正规形、硬轴与振幅 cutoff 的进入成本，也没有给出原问题所需的 $N^{-1}$ 能量或精确点谱原子。

## 同一物理变换

仍用

\[
N=m+\ell,\qquad M=m\ell,\qquad
\mu=\tau\Delta,\qquad
\lambda=\frac{N}{\tau\Delta^3},\qquad
\mathcal N=N_B+N_F .
\tag{1}
\]

令 $F=F_BF_F$ 为第 61 批的三角 Gaussian–Slater frame，取该批明确指定的非中心延拓

\[
W=W_{\rm tri}(b)
=e^{S^c(\Delta(b))}e^{T^c(\Delta(b))},
\qquad U=FW,\qquad \psi=Ug .
\tag{2}
\]

特别地，$W$ 只依赖轴相对中心坐标，所有横向慢方向均有 $\partial_{b_\perp}W=0$。这不是对另外一个正 frame 延拓作不带导数的替换。

在实际小管域

\[
\left\|\frac{L_e}{\Delta}-I\right\|
+\sum_{r\ne e}\left\|\frac{L_r}{\Delta}\right\|
\le\eta_0<1,\qquad 0<\lambda\le1
\tag{3}
\]

上工作。法向振幅条件始终施加于物理态：

\[
\operatorname{supp}\psi
\subset\{\zeta(z)\le\delta\Delta\},\qquad
\zeta(z)^2=\sum_{r\ne e}\|Z_r\|_{\rm op}^2 .
\tag{4}
\]

$U$ 是快纤维上的幺正，允许与完整慢 Clifford 模块纠缠。它一般不保持法向坐标支撑。以下恒等式先在相应共同光滑物理核上使用，再按显示的行范数闭包延拓；不另设 child-singlet 投影。

## Clifford 系数的同步变换

固定一个单位实 spinor $v$。以完整慢色基 $q$ 标记 $h=(r,q)$，包括相对 $U(1)$。定义 canonical 慢动能电荷及其系数

\[
s_v=\sum_h a_{v,h}p_h,\qquad
a_{v,(r,q)}=\theta_s^q(\gamma^rv),\qquad
p_h=-i\partial_h .
\tag{5}
\]

由 $\{\theta_\alpha^q,\theta_\beta^{q'}\}
=\delta_{\alpha\beta}\delta_{qq'}$ 和实对称 gamma 关系，

\[
\{a_{v,h},a_{v,k}\}=\delta_{hk}I,\qquad
[p_h,a_{v,k}]=0,\qquad [p_h,p_k]=0 .
\tag{6}
\]

其中 $r\ne s$ 时 $v^{\mathsf T}\gamma^r\gamma^sv=0$，所以 (6) 对每个 $v$ 分别成立。

同一个 $U$ 给出

\[
\begin{aligned}
\pi_h&=U^*p_hU=p_h+\mathcal A_h,\qquad
\mathcal A_h=-iU^*\partial_hU,\\
\widetilde a_{v,h}&=U^*a_{v,h}U,\qquad
\widetilde s_v=U^*s_vU
=\sum_h\widetilde a_{v,h}\pi_h .
\end{aligned}
\tag{7}
\]

$S$ 含慢 Clifford 因子，所以一般 $\widetilde a_{v,h}\ne a_{v,h}$。只在连接项中使用 $U$、却把 principal Clifford 系数固定，不能得到实际共轭电荷。

幺正共轭给出三个精确关系：

\[
\boxed{
[\pi_h,\pi_k]=0,\qquad
[\pi_h,\widetilde a_{v,k}]=0,\qquad
\{\widetilde a_{v,h},\widetilde a_{v,k}\}=\delta_{hk}I .
}
\tag{8}
\]

将前两式展开，正是

\[
\begin{aligned}
\partial_h\mathcal A_k-\partial_k\mathcal A_h
+i[\mathcal A_h,\mathcal A_k]&=0,\\
-i\partial_h\widetilde a_{v,k}
+[\mathcal A_h,\widetilde a_{v,k}]&=0 .
\end{aligned}
\tag{9}
\]

这些等式允许 $\mathcal A_h$ 是快变量上的无界微分算符；它们在共同核上由 $U^*p_hU$ 的乘法恒等式成立，不要求 $\mathcal A_h$ 彼此对易。

具体地，完整平方的展开为

\[
\begin{aligned}
\widetilde s_v^{\,2}
={}&\frac12\sum_h\pi_h^2
+\sum_{h<k}\widetilde a_{v,h}\widetilde a_{v,k}
[\pi_h,\pi_k]\\
&+\sum_{h,k}\widetilde a_{v,h}
[\pi_h,\widetilde a_{v,k}]\pi_k .
\end{aligned}
\tag{10}
\]

由 (8)，后两项严格为零。因此

\[
\boxed{
\widetilde s_v^{\,2}
=\frac12\sum_h\pi_h^2,\qquad
\|\widetilde s_vg\|^2
=\frac12\sum_h\|(p_h+\mathcal A_h)g\|^2 .
}
\tag{11}
\]

系数 $1/2$ 来自题面规范的 Clifford 归一化。式 (11) 对完整慢模块、任意快占据和全部十六个选定电荷分别成立，没有 $N$ 相关的 Clifford 收缩常数。

式 (9) 的零曲率属于完整快 Fock frame。它不把物理 Gauss 轨道连接或投影后带连接的曲率设为零；这些对象将在其原来所在的行内保留。

## 重构轨道动量

使用已接受的[完整物理动能形式](binary-sea-connection.md#reconstructed-momentum)，在原密度平坦化图中

\[
q_K[\psi]
=\frac12\|p_b\psi\|^2+\frac12\|p_z\psi\|^2
+\frac12\|\mathsf A p_z\psi
+\mathsf Bp_{b_\perp}\psi-\mathcal J_b\psi\|^2 .
\tag{12}
\]

这里 $\mathcal J_b=K_e^{-1}G_{\rm off}^{\rm spin}$，其符号采用 (12) 的约定。所有相对中心、轨道 spin、半密度与原排序均已包含在这个物理表达中。

慢系数 $\mathsf B$ 没有轴方向列。这可直接从 off-diagonal Gauss 方程看出：规范图固定 $z_e=0$，解出缺失的 $P_e^{\rm off}$ 时，慢微分部分只来自

\[
\mathsf Bp_{b_\perp}
=-K_e^{-1}\sum_{r\ne e}
[z_r,p_{b_r}]_{\mathfrak n} .
\tag{13}
\]

这里使用 (12) 的实 Lie 括号约定；整体相位不影响以下算子范数。由 $\|K_e^{-1}\|\le((1-\eta_0)\Delta)^{-1}$ 及
$\|[z_r,H]\|_{\rm HS}\le2\|Z_r\|_{\rm op}\|H\|_{\rm HS}$，

\[
\|\mathsf B(b,z)\|
\le\frac{2\zeta(z)}{(1-\eta_0)\Delta}.
\tag{14}
\]

这是完整慢 cotangent 空间到缺失动量行的算子范数，不是逐坐标求和后的 Hilbert–Schmidt 界。

定义同一 $U$ 下的完整系数

\[
P_z^U=U^*p_zU,\quad
\mathsf A^U=U^*\mathsf A U,\quad
\mathsf B^U=U^*\mathsf B U,\quad
\mathcal J_b^U=U^*\mathcal J_bU .
\tag{15}
\]

$\mathsf B^U$ 一般是快纤维上的非局部算符，不能直接对它套用物理振幅支撑。保持原左序，重构行精确写为

\[
\begin{aligned}
\mathcal R^U
&=\mathsf A^UP_z^U
+\mathsf B^U(p_b+\mathcal A)_{\perp}
-\mathcal J_b^U\\
&=\mathcal R_0^U+\mathcal C,\\
\mathcal R_0^U
&=\mathsf A^UP_z^U+\mathsf B^Up_{b_\perp}-\mathcal J_b^U,
\qquad
\mathcal C=\mathsf B^U\mathcal A_\perp .
\end{aligned}
\tag{16}
\]

这里没有将 $\mathsf B^U$ 移过慢微分；$\mathcal J_b^U$ 也保持完整，未把作用于中间态的 Gauss 算符换成零。

### 实际支撑的返回

记三角 frame 的物理左生成元为

\[
G_{F,h}=-i(\partial_hF)F^* .
\tag{17}
\]

其 Gaussian 部分严格只有 $zp$ 与 $zz$，Slater 部分在快坐标上是乘法算符。因此 $G_{F,h}$ 是局部一阶算符，保持 (4) 的支撑。由于 $\partial_\perp W=0$，

\[
U\mathcal A_\perp g=G_{F,\perp}\psi,\qquad
\boxed{\ \mathcal Cg=U^*\mathsf B G_{F,\perp}\psi.\ }
\tag{18}
\]

所以 (14) 可以用于 (18) 的实际物理向量：

\[
\boxed{
\|\mathcal Cg\|^2
\le\frac{4\delta^2}{(1-\eta_0)^2}
\sum_{h\perp e}\|G_{F,h}\psi\|^2 .
}
\tag{19}
\]

此处没有假设 $U$、$W$ 或任意新增连接保持法向 cutoff。被使用的支撑只属于 $\psi$ 及明确的局部向量 $G_{F,\perp}\psi$。轴方向上的 $\partial W$ 不进入 $\mathsf B$，是这一闭合所需的实际几何事实。

## 完整动能的条件预算

第 61 批的三角 frame 界与组合数界给出

\[
\begin{aligned}
\mathfrak B_F[g]
&:=\int\sum_h\|G_{F,h}\psi_b\|^2\,db\\
&\le C\int\mu\left[
\delta^2\langle g_b,\mathcal Ng_b\rangle
+(\delta^2+\lambda)M\|g_b\|^2\right]\,db,\\
\mathfrak B_W[g]
&:=\int\sum_h\|W^*\partial_hWg_b\|^2\,db\\
&\le C\int\mu\left[
\lambda^2\langle g_b,(N_B+1)g_b\rangle
+\lambda^3\langle g_b,(N_F+1)g_b\rangle\right]\,db .
\end{aligned}
\tag{20}
\]

定义实际新增动能行预算

\[
\mathfrak E[g]
=\int\left(\sum_h\|\mathcal A_hg_b\|^2
+\|\mathcal Cg_b\|^2\right)\,db .
\tag{21}
\]

由 $\sum_h\|\mathcal A_hg\|^2\le2\mathfrak B_F[g]+2\mathfrak B_W[g]$ 的积分版本及 (19)，对固定有界 $\delta$ 有

\[
\boxed{
\mathfrak E[g]
\le C\int\mu\left[
(\delta^2+\lambda^2)\langle g_b,\mathcal Ng_b\rangle
+(\delta^2+\lambda)M\|g_b\|^2
\right]\,db .
}
\tag{22}
\]

常数只依赖固定管域和固定 spin/spatial 维数。式 (22) 同时控制完整慢直接行及重构行新增连接，没有慢色方向的数量因子。

令

\[
\mathcal K_0[g]
=\frac12\left(
\|p_bg\|^2+\|P_z^Ug\|^2+\|\mathcal R_0^Ug\|^2
\right).
\tag{23}
\]

这是保留全部快动量和 Gauss 重构的正形式，不声称它是另一个 supersymmetric Hamiltonian。由 (12)、(16)，精确地

\[
\begin{aligned}
q_K[Ug]-\mathcal K_0[g]
={}&\operatorname{Re}\langle p_bg,\mathcal Ag\rangle
+\operatorname{Re}\langle\mathcal R_0^Ug,\mathcal Cg\rangle\\
&+\frac12\mathfrak E[g] .
\end{aligned}
\tag{24}
\]

因此

\[
\boxed{
\left|q_K[Ug]-\mathcal K_0[g]\right|
\le\sqrt{2\mathcal K_0[g]\mathfrak E[g]}
+\frac12\mathfrak E[g] .
}
\tag{25}
\]

对任意 $\epsilon>0$，还可写成
$\epsilon\mathcal K_0[g]
+\frac12(1+\epsilon^{-1})\mathfrak E[g]$。
式 (24) 保留了原重构平方中的全部混合项；(25) 仅对其精确差使用一次 Cauchy–Schwarz。

若另有实际输入条件

\[
\langle g_b,\mathcal Ng_b\rangle
\le C_0\lambda(b)M\|g_b\|^2,\qquad
\delta^2\le C_1\lambda(b)
\quad\text{在慢支撑上},
\tag{26}
\]

则
$\mathfrak E[g]\le C_{C_0,C_1}\int\mu\lambda M\|g_b\|^2\,db$。
占据条件与 (4) 的实际振幅条件分别列出，前者不推出后者。

重构新增列本身还有一个额外增益。由 (19)、(20)，
$\|\mathcal Cg\|^2\le C\int\mu[\delta^4\langle g_b,\mathcal Ng_b\rangle+(\delta^4+\delta^2\lambda)M\|g_b\|^2]\,db$；在 (26) 下为 $C\int\mu\lambda^2M\|g_b\|^2\,db$。完整预算仍由直接慢连接的 $O(\mu\lambda M)$ 项主导。

## 返回全部十六电荷的平方

设 $\widehat Q_\alpha$ 为同一物理图中的完整原生电荷，包含原势、全部重构动量、Gauss 和半密度项。令

\[
Q_\alpha^U=U^*\widehat Q_\alpha U,\qquad
\mathcal V^U=U^*\mathcal V_{\rm phys}U,\qquad
q_{\rm ret}^U[g]
=\mathcal K_0[g]+\langle g,\mathcal V^Ug\rangle .
\tag{27}
\]

$\mathcal V_{\rm phys}$ 是原 Hamiltonian 的完整势与 Yukawa 部分；在题面规范处取 $\tau=1$。两者均为同一个 $U$ 下的精确表达，没有另外改变真空、Gauss 子空间或相对中心。

实际物理闭合及 (12) 给出

\[
\frac1{16}\sum_{\alpha=1}^{16}\|Q_\alpha^Ug\|^2
=q_K[Ug]+\langle g,\mathcal V^Ug\rangle .
\tag{28}
\]

因此 (25) 直接成为完整 Gram 的比较：

\[
\boxed{
\left|
\frac1{16}\sum_\alpha\|Q_\alpha^Ug\|^2
-q_{\rm ret}^U[g]\right|
\le\sqrt{2\mathcal K_0[g]\mathfrak E[g]}
+\frac12\mathfrak E[g],
}
\tag{29}
\]

其中 $\mathfrak E$ 满足 (22)。这与将连接行孤立收缩后套用 Clifford 范数界不同：(29) 先保留实际平方、同步变换系数，并使用精确曲率抵消与完整重构动能，再对剩下的正动能行作比较。

### Duhamel 项的实际位置

对任何原生算符 $X$，同一个 $W=e^Se^T$ 满足精确恒等式

\[
\begin{aligned}
W^*XW
={}&X+\int_0^1e^{-sT}[X,T]e^{sT}\,ds\\
&+e^{-T}\left(
\int_0^1e^{-sS}[X,S]e^{sS}\,ds
\right)e^T .
\end{aligned}
\tag{30}
\]

若 $X=\sum_hd_hp_h+d_0$，则

\[
[X,S]
=\sum_h[d_h,S]p_h
-i\sum_hd_h\partial_hS+[d_0,S],
\tag{31}
\]

对 $T$ 同理。因此 $P_z^U$、$\mathcal R_0^U$、$\mathcal J_b^U$、$\mathcal V^U$ 及 $Q_\alpha^U$ 中的全部 Duhamel 项和它们的交叉仍在 (27)–(29) 内。本文没有把它们重新截为第 60 批的有限中心多项式，也没有由 (29) 推断那些独立余项都已估小。

## 投影与能量尺度

完整 frame 的零曲率不意味着带投影后的曲率为零。例如取一个固定快投影 $P$、$Q=1-P$，其压缩连接的曲率为

\[
\mathcal F^P_{hk}
=-iP\left(\mathcal A_hQ\mathcal A_k
-\mathcal A_kQ\mathcal A_h\right)P .
\tag{32}
\]

同时，对 $g=Pg$，

\[
\frac12\sum_h\|\pi_hg\|^2
=\frac12\sum_h\|(p_h+P\mathcal A_hP)g\|^2
+\frac12\sum_h\|Q\mathcal A_hPg\|^2 .
\tag{33}
\]

后项是实际带外泄漏，未被 (9) 删除。若进一步压缩完整电荷，还须保留旋转后 Clifford 系数的带间作用；本批不把 (33) 当作压缩电荷的独立平方公式。

式 (29) 的右边是正动能 $\mathcal K_0$ 与连接预算的交叉。$\mathcal V^U$ 含有符号不定的费米势，所以不能把 $\mathcal K_0$ 换成 $q_{\rm ret}^U$ 或完整小能值。即使 $\mathfrak E=O(\mu\lambda M)$，也仍需处理快零点动能与势、Yukawa 及剩余原生项之间的实际抵消。

在自然尺度 $\Delta\asymp AN^{1/3}$、固定 $\tau$ 上，
$\mu\lambda M\asymp A^{-2}N^{1/3}M$。平衡分块中它为 $N^{7/3}$ 量级的固定小系数，远未达到 $N^{-1}$。本批的新增结果是：完整 Clifford 与重构曲率不会迫使第 61 批预算再乘慢方向的维数；它没有将这个预算本身降到质量尺度。

硬轴条件 (3)、物理振幅支撑 (4) 及其 cutoff 导数成本仍是外加前提。特别地，物理振幅 cutoff 会进入 (20) 所使用的快动能；没有以占据浓缩代替该进入证明。下一节的孤立 sea 收缩另有 Clifford 代数证明，不由完整平方恒等式自动得到。

## 四费米子 sea 的直接收缩

### 固定奇次数的梯度

本节使用整个慢、快 Clifford 模块；玻色和其他自由度可作为任意纠缠的 spectator。将实 Clifford 生成元归一化为 $\xi_j^2=1$。令 $\mathsf L$ 在纯 Clifford 次数 $j$ 上等于 $j$，并设 $O=O^*$ 为纯奇次数 $k$ 的算符。定义

\[
\partial_j^{\rm Cl}O=\frac12\{\xi_j,O\},\qquad
\mathscr G(O)=\sum_j(\partial_j^{\rm Cl}O)^2 .
\tag{34}
\]

若总 Clifford 生成元数为 $d$，则
$\sum_j\xi_jO\xi_j=(2k-d)O$，
而对偶算符 $O^2$，
$\sum_j\xi_jO^2\xi_j=dO^2-2\mathsf L(O^2)$。
展开 (34)，得到精确恒等式

\[
\mathscr G(O)=kO^2-\frac12\mathsf L(O^2).
\tag{35}
\]

次数衰减映射 $\mathsf P_t=e^{-t\mathsf L}$ 是保持单位元的完全正收缩映射。一个显式实现是独立随机符号反射
$\xi_j\mapsto\epsilon_j\xi_j$，其中 $\mathbb E\epsilon_j=e^{-t}$：每个反射是 Clifford 代数的 $*$-自同构，平均后在次数 $j$ 上恰乘 $e^{-tj}$。

当 $k=5$ 时，$O^2$ 只含次数 $0,4,8$。取 $t=(\log2)/4$，由 (35) 在这三个次数上插值，得

\[
O^2=
\left(\frac{31}{15}I-\frac{76}{15}\mathsf P_t
+\frac{16}{5}\mathsf P_{2t}\right)\mathscr G(O),
\qquad
\boxed{\ \|O\|^2\le\frac{31}{3}\|\mathscr G(O)\|.\ }
\tag{36}
\]

例如在次数 $0,4,8$ 上，括号的值分别为 $1/5,1/3,1$。完全正映射的算子范数为一，所以 (36) 的常数不依赖 Clifford 维数。纯三阶的同一论证使用 $O^2$ 的次数 $0,4$，给出

\[
O^2=\left(\frac53I-\frac43\mathsf P_{(\log2)/4}\right)
\mathscr G(O),\qquad
\|O\|^2\le3\|\mathscr G(O)\| .
\tag{37}
\]

### 实际中心交换子

本节统一采用自伴动量连接约定 $\Gamma_{F,h}=-iF_F^*\partial_hF_F$，与第 61 批 $\mathcal K_{4,h}$ 中的 $-iU_4^*\partial_hU_4$ 一致；$\Gamma_{F,h}$ 不表示未乘 $-i$ 的反自伴 Maurer–Cartan 形式。记其中心值为 $\Gamma_{F,h}^c$，定义

\[
A_v^c=\sum_h a_{v,h}\Gamma_{F,h}^c,\qquad
O_v=[A_v^c,T].
\tag{38}
\]

sea 的 Spin 生成元是纯快 Clifford 二阶，故 $A_v^c$ 是一慢、二快的纯三阶。$T$ 是纯快四阶且反自伴，因此 $O_v$ 自伴。三阶与四阶的交换子只允许五阶和一阶；一阶需要三次 Clifford 收缩，但慢生成元与 $T$ 的全部快生成元正交，所以这一项严格为零。于是 $O_v$ 是纯五阶。

$O_v$ 的慢 Clifford 梯度就是固定 gamma 线性组合的 $[\Gamma_{F,h}^c,T]$。第 61 批的全方向交换子界因此给出

\[
\sum_{j\ {\rm slow}}
\|(\partial_j^{\rm Cl}O_v)\psi\|^2
\le C\frac{N^3M}{\tau^2\Delta^8}\|\psi\|^2 .
\tag{39}
\]

快梯度需要独立估计，不能由 (39) 推断。对实际 $A_4$ 的两个矩形 trace 作一次 fast CAR 收缩后，$O_v$ 的最高普通次数项是一个慢色 Dirac 矩阵与四个快矩形矩阵组成的有序闭链。它与第 61 批完整 CAR 表中的低阶后继之和，严格等于该最高项的纯五阶投影：两者具有同一最高 Clifford 符号，而 $O_v$ 已知纯五阶。这一说法保留了全部低阶 Wick 项。

再取一个快 Clifford 梯度，会打开其中一个快 slot。所得列是纯四阶投影作用于有限种开链

\[
DXYZ,\qquad XDYZ,\qquad XYDZ,\qquad XYZD .
\tag{40}
\]

$D$ 为左或右慢色 Dirac 矩阵，$X,Y,Z$ 为实际 canonical 快费米矩阵及其转置、伴随；spin 和空间选择只有固定有限种。原生系数来自
$\Gamma_F^c\sim(2\Delta)^{-1}$、
$T=(A_4-A_4^*)/(32\tau\Delta^3)$，故每项带有
$(64\tau\Delta^4)^{-1}$ 乘固定 spin 系数。

完整慢色基，包括相对中心，满足
$\|D\|+\|D^{\mathsf T}\|\le C\sqrt N$。
转置不带维数损失：$q\mapsto q^{\mathsf T}$ 在实 Hermitian 色空间中正交，由慢 Clifford 模块上的 Pin 变换实现。快矩形矩阵的范数均为 $C\sqrt N$，最后一个快矩阵的 Frobenius 平方和为 $CM$。因而 (40) 的前三种开链逐项有平方和 $CN^3M$。

对最后一种，令 $K=XYZ$。$K$ 的每个 entry 为奇快算符，与每个慢 $D$ entry 严格反对易，没有 CAR 收缩。因此
$(KD)_{ab}=-\sum_cD_{cb}K_{ac}$。
逐个 $a$ 使用 $\|D^{\mathsf T}\|$，再对 $K$ 使用两次矩阵算子范数，仍得到
$\sum_{ab}\|(KD)_{ab}\psi\|^2\le CN^3M\|\psi\|^2$。
这避免了将最后一个慢色矩阵作 Frobenius 求和而造成的不平衡分块损失。

(40) 的未投影开链只有 Clifford 次数 $2,4$。其纯四阶投影在这个有限次数空间上精确为
$\Pi_4=2I-4\mathsf P_{(\log2)/2}$。
由完全正 Schwarz 不等式，这个投影作用于任意整列时的列范数最多放大六倍。因此全部 Wick 后继保留后，快梯度满足

\[
\sum_{j\ {\rm fast}}
\|(\partial_j^{\rm Cl}O_v)\psi\|^2
\le C\frac{N^3M}{\tau^2\Delta^8}\|\psi\|^2 .
\tag{41}
\]

将 (39)、(41) 代入纯五阶引理 (36)，得到实际收缩交换子的全模块界

\[
\boxed{
\|[A_v^c,T]\|^2
\le C\frac{N^3M}{\tau^2\Delta^8}
=C\mu\lambda^3M .
}
\tag{42}
\]

$U_4=e^T$ 与全部慢 Clifford 系数对易，故精确 Duhamel 公式立即给出

\[
\boxed{
\left\|
\sum_h a_{v,h}
(U_4^*\Gamma_{F,h}^cU_4-\Gamma_{F,h}^c)
\right\|^2
\le C\mu\lambda^3M .
}
\tag{43}
\]

这里使用的是 (42) 的全空间算子范数，所以不要求 $\|T\|$ 小，也不要求总占据小。

### 非中心增量与慢导数

令 $\delta\Gamma_F=\Gamma_F(b)-\Gamma_F^c(\Delta)$，先去掉可能的标量相位项；标量相位与 $T$ 对易，不影响增量。实际 Spin 二次部分给出纯三阶
$A_v^\delta=\sum_h a_{v,h}\delta\Gamma_{F,h}$。
其慢梯度由第 61 批的中心差行界控制。其快梯度是一个快生成元与一个慢色 Dirac 插入的二阶列；非中心解析单插入级数的有界左右乘系数总量为 $C\eta/\Delta$。由
$\|D\|\le C\sqrt N$ 及快生成元列平方和 $CM$，两种梯度合计为
$C\eta^2NM/\Delta^2$。纯三阶引理 (37) 因而给出

\[
\|A_v^\delta\|^2
\le C\eta^2\frac{NM}{\Delta^2}
=C\mu\lambda\eta^2M .
\tag{44}
\]

将 (43) 与
$\|U_4^*A_v^\delta U_4-A_v^\delta\|\le2\|A_v^\delta\|$
合并，并计入实际慢导数
$U_4^*\partial_{c_e}U_4=-3\sqrt{N/M}\,T/\Delta$，
得到第 61 批 $\mathcal K_{4,h}$ 的直接 Clifford 收缩界：

\[
\boxed{
\left\|\sum_h a_{v,h}\mathcal K_{4,h}g\right\|^2
\le C\mu\lambda^3\langle g,(N_F+1)g\rangle
+C\mu M(\lambda^3+\lambda\eta^2)\|g\|^2 .
}
\tag{45}
\]

慢导数项仅有一个轴相对中心 Clifford 系数，其平方为 $1/2$；使用已接受的
$T^*T\le C\lambda^2M(N_F+1)$ 即得显示的第一项。因为 $N_F\le16M$，整个右边也可写成
$C\mu M(\lambda^3+\lambda\eta^2)\|g\|^2$。
在 $\eta\lesssim\lambda$ 时为 $C\mu\lambda^3M$，不需要法向振幅或总占据截断。

式 (45) 是原 $F$ frame 中固定 canonical 慢 Clifford 系数下，四费米子 sea 新增项的实际收缩。完整 $W=e^Se^T$ 还包含 BF 变换的 principal Clifford 旋转和全部 BF 连接；不能把 (45) 单独当作它们的预算。完整组合的物理平方由前面的 (8)–(29) 同步处理，仍保持同一 $U$ 与全部 Gauss、Duhamel 项。

本批只新增本文件，未修改旧稿或索引，未进行外部检索、数值实验或其他研究单元操作。

## Connection and entry continuation

The [supersymmetric connection transfer](binary-supersymmetric-connection-transfer.md) adds a full physical charge-relative occupation and axial-connection bound. It also pays the physical amplitude cutoff for a specified dressed family by matrix-amplitude finite propagation. General low-state entry, the hard-axis condition and a mass-order candidate remain unproved.
