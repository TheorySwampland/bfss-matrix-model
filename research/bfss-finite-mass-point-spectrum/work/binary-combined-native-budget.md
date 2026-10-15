# 第 61 批：完整原生连接的条件预算

## 结论与边界

本批继续[第 60 批](binary-combined-charge-remainder.md)，完成全方向 sea 连接在四费米子幺正下的全阶增量界：

\[
\boxed{
\sum_h\|(U_4^*\Gamma_{F,h}^{c}U_4-\Gamma_{F,h}^{c})\psi\|^2
\le C\mu\lambda^3M\|\psi\|^2 .
}
\tag{1}
\]

它在整个快费米 Fock 空间上成立，允许与玻色子和慢态任意纠缠，不需要总占据截断。实际非中心小管域中的对应预算为
$C\mu M(\lambda^3+\lambda\eta^2)$。

Gaussian 部分采用一个明确的三角 frame，连接严格只有 $zp$ 与 $zz$ 行。在实际法向振幅条件
$\zeta(z)\le\delta\Delta$ 下，可用快动能和快二次势控制所有这些行。结合完整组合的数界后，在本批明确选择的非中心延拓上，得到全部 frame connection row 的秩线性条件预算。

这些是连接行及其协变动能平方的界。方向平方和不自动控制慢 Clifford 收缩后的完整电荷；其曲率、Gauss、重构动量及高阶 Duhamel 交叉仍须保留。中心 Gram、指定 $H_0+V_4$ 组合的相对界，均未被提升为完整 Hamiltonian 的 coercivity。硬轴小管域与法向振幅 cutoff 的进入成本仍未支付。

## 记号与物理来源

沿用

\[
N=m+\ell,\quad M=m\ell,\quad d_f=16M,\quad
\mu=\tau\Delta,\quad
\lambda=\frac{N}{\tau\Delta^3},\quad
\mathcal N=N_B+N_F .
\tag{2}
\]

中心背景为 $b_e=bI_m\oplus dI_\ell$、$b_r=0$（$r\ne e$），$\Delta=b-d>0$。完整慢色基包含左、右 traceless 块和相对中心 $\sqrt{N/M}I$。全部十六电荷、残余 Gauss 和相对 $U(1)$ 均使用同一变换。

四费米子生成元为

\[
E_{r,q}=p^\dagger(\gamma_r\otimes\Delta_q)h^\dagger,\qquad
A_4=\sum_{r\ne e,q}E_{r,q}^{\,2},\qquad
B=\frac{A_4}{32\tau\Delta^3},\qquad
T=B-B^\dagger,\qquad U_4=e^T .
\tag{3}
\]

$p^\dagger,h^\dagger$ 是快粒子、空穴产生算符。真实 sea 连接在中心的 pair 行为
$\Gamma_{F,r,q}^{c}=(E_{r,q}\pm E_{r,q}^\dagger)/(2\Delta)$
及相应固定相位组合。以下范数估计同时适用于这些相位。

[第 59 批](binary-extensive-dressing.md)已证明矩形 canonical fermion 矩阵及其转置、entrywise creation 矩阵的范数均不超过 $\sqrt{2N}$，并证明

\[
T^*T\le C\lambda^2M(N_F+1),\qquad
W^*\mathcal NW\le C\mathcal N+C\lambda M
\quad(0<\lambda\le1),
\tag{4}
\]

其中 $W=e^Se^T$，$S$ 为实际 BF-pair 生成元。本批直接使用这些接受的结果。

## 全 Fock 的中心 sea 增量

### 外色平方和保留相对中心

对任何关于色矩阵线性的算子列 $\mathcal F$，有

\[
\begin{aligned}
\sum_{q\ {\rm actual}}\|\mathcal F(\Delta_q)\psi\|^2
={}&\sum_{q\in{\rm ONB\,Herm}(m)}
 \|\mathcal F(q\otimes I)\psi\|^2\\
&+\sum_{q\in{\rm ONB\,Herm}(\ell)}
 \|\mathcal F(I\otimes q^{\mathsf T})\psi\|^2 .
\end{aligned}
\tag{5}
\]

右块的整体负号不影响平方和。两个完整 Hermitian 基的恒等方向严格对应实际相对中心，因为
$1/m+1/\ell=N/M$。这也覆盖 $m=1$ 或 $\ell=1$，没有小分块分母的损失。

完整色收缩把 $A_4$ 写成固定个数 spin 系数乘以下有序 trace：

\[
\operatorname{Tr}_m(PH^{\mathsf T}RS^{\mathsf T}),
\qquad
\operatorname{Tr}_\ell(P^{\mathsf T}HR^{\mathsf T}S),
\tag{6}
\]

其中 $P,R$ 是粒子 creation 矩阵，$H,S$ 是空穴 creation 矩阵。矩阵乘积保持显示的费米次序。

### 显式 graded 收缩

对一个代表项
$A=\sum_{ijab}P_{ia}H_{ja}R_{jb}S_{ib}$，
$[E^\dagger,A]$ 按 Leibniz 法则逐 slot 替换。每项恰含一个 annihilator。将外色 $q$ 提到矩阵系数后，四矩形词具有下列形式；表中符号与转置配对不影响范数。

| 替换 slot | 左色词 | 右色词 |
| :--- | :--- | :--- |
| $P$ | $hH^{\mathsf T}RS^{\mathsf T}$ | $H^{\mathsf T}RS^{\mathsf T}h$ |
| $H$ | $RS^{\mathsf T}Pp^{\mathsf T}$ | $p^{\mathsf T}RS^{\mathsf T}P$ |
| $R$ | $hS^{\mathsf T}PH^{\mathsf T}$ | $S^{\mathsf T}PH^{\mathsf T}h$ |
| $S$ | $PH^{\mathsf T}Rp^{\mathsf T}$ | $p^{\mathsf T}PH^{\mathsf T}R$ |

这里不能使用普通 trace 的循环性。例如右色 $P$-slot 的完整 CAR 重排为

\[
\begin{aligned}
&\sum_{ijabc}q_{ac}h_{ic}H_{ja}R_{jb}S_{ib}\\
={}&-\sum_{ac}q_{ac}(H^{\mathsf T}RS^{\mathsf T}h)_{ac}\\
&+\delta_{hH}\operatorname{Tr}(q)\operatorname{Tr}(RS^{\mathsf T})\\
&+\delta_{hS}m\sum_{ab}q_{ab}(H^{\mathsf T}R)_{ab}.
\end{aligned}
\tag{7}
\]

$\delta_{hH},\delta_{hS}$ 是 spin CAR 因子。所有低阶收缩均为

\[
d\,\operatorname{Tr}(qXY),\qquad
\operatorname{Tr}(q)\operatorname{Tr}_{d'}(XY),
\qquad d,d'\le N .
\tag{8}
\]

每项只有一个 annihilator，最多发生一次收缩；第二种 trace 交换 $m,\ell$ 后给出同一分类。因而 (7)、(8) 保留了全部 graded 后继项。

### 全空间范数与全阶传递

矩形 CAR 算子范数界给出

\[
\begin{aligned}
\sum_{ij}\|(XYZW)_{ij}\psi\|^2
&\le(2N)^3\sum_{ij}\|W_{ij}\psi\|^2
\le CN^3M\|\psi\|^2,\\
\sum_{ij}\|(XY)_{ij}\psi\|^2
&\le CNM\|\psi\|^2 .
\end{aligned}
\tag{9}
\]

(5) 与完整 Hermitian 基的 Parseval 恒等式将外色平方和变为这些 Frobenius 平方和。对 (8)，分别使用
$d^2 CNM\le CN^3M$、
$\sum_q|\operatorname{Tr}q|^2=d$
以及 trace 的 Cauchy–Schwarz，仍得到 $CN^3M$。

伴随列逐项变成逆序、伴随的矩形词，再用 (9)；不从一个单侧 row bound 推断其伴随 row bound。固定 spin、空间和 slot 求和只增加绝对常数。因此

\[
\sum_{r,q}\|[E_{r,q}^\dagger,A_4]\psi\|^2
+\sum_{r,q}\|[E_{r,q},A_4^\dagger]\psi\|^2
\le CN^3M\|\psi\|^2 .
\tag{10}
\]

乘回 (3) 及 sea 连接的归一化，得到

\[
\boxed{
\sum_{r,q}\|[\Gamma_{F,r,q}^{c},T]\psi\|^2
\le C\frac{N^3M}{\tau^2\Delta^8}\|\psi\|^2
=C\mu\lambda^3M\|\psi\|^2 .
}
\tag{11}
\]

在有限快费米 Fock 空间中，

\[
[\Gamma_F^c,U_4]
=\int_0^1e^{(1-s)T}[\Gamma_F^c,T]e^{sT}\,ds .
\tag{12}
\]

由 Jensen、幺正性及 (11) 的全空间一致性得到 (1)。这包含所有阶，适用于 $N_F\asymp\lambda M$，不要求 $\|T\|$ 小。

## 非中心 Slater 连接

仍在第 60 批的真实小管域

\[
\eta(b)=
\left\|\frac{L_e}{\Delta}-I\right\|
+\sum_{r\ne e}\left\|\frac{L_r}{\Delta}\right\|
\le\eta_0,\qquad \Delta>0
\tag{13}
\]

中工作。特别地 $L_e\ge(1-\eta_0)\Delta I$，硬轴条件没有被移除。

### 色 Casimir 与单插入级数

对 $m\times F$ 个 canonical fermion，令
$J_{ab}=\sum_jc_{aj}^\dagger c_{bj}$、
$K_{ij}=\sum_ac_{ai}^\dagger c_{aj}$。
CAR 给出精确恒等式

\[
\sum_{ab}J_{ab}^\dagger J_{ab}
+\sum_{ij}K_{ij}^\dagger K_{ij}
=(m+F)N_{\rm phys}.
\tag{14}
\]

取 $F=16\ell$，再加入右块，即得完整色 current 的平方和界 $CNM I$。固定 spin 旋转、粒子—空穴转换与中心化 trace 只改变绝对常数，故也适用于实际 sea 二次费米行。

需要的有界左右乘版本为

\[
\sum_q\|d\Gamma(A\Delta_qB)\psi\|^2
\le CNM\|A\|^2\|B\|^2\|\psi\|^2 .
\tag{15}
\]

可用极化把 $A\Delta_qB$ 化为 $C\Delta_qC^*$。对 contraction $C$，将 $C^*c$ 扩张成带辅助 canonical 模的 CAR 数组，再压缩 (14)；这是原算子范数的证明，不在物理态中增加自由度。pair 行先作固定粒子—空穴转换，或在相应 Nambu 分块中作同一计算。Spin lift 的中心化 trace 由实际色 Gram 控制：

\[
\sum_q|\operatorname{Tr}(A\Delta_qB)|^2
\le CN\|BA\|_{\rm HS}^2
\le CNM\|A\|^2\|B\|^2 .
\tag{16}
\]

在解析 Slater frame 中，矩阵函数导数是绝对收敛的单外色插入级数，

\[
\omega_{i,q}
=\frac1\Delta\sum_\nu A_{i\nu}\Delta_qB_{i\nu},
\qquad
\sum_\nu\|A_{i\nu}\|\|B_{i\nu}\|\le C .
\tag{17}
\]

相对中心归一化的导数项同样保留，其系数为
$\sqrt{N/M}/\Delta$。逐项应用 (15)、(16)，得到整个快费米 Fock 空间上的

\[
\boxed{
\sum_h\Gamma_{F,h}(b)^*\Gamma_{F,h}(b)
\le C\frac{NM}{\Delta^2}I=C\mu\lambda M I .
}
\tag{18}
\]

它允许与所有其他自由度纠缠，因而任意同一幺正共轭后仍有相同预算。

### 中心差与实际新增连接

以当前 $\Delta(b)$ 的中心连接作比较，定义
$\delta\Gamma_{F,h}
=\Gamma_{F,h}(b)-\Gamma_{F,h}^{c}(\Delta(b))$。
在 (17) 中减去中心导数常数项后，每个词至少有一个 $O(\eta)$ 背景因子；相对中心归一化项也有同一性质。因此

\[
\sum_h\delta\Gamma_{F,h}^*\delta\Gamma_{F,h}
\le C\eta^2\frac{NM}{\Delta^2}I .
\tag{19}
\]

将实际增量分解为中心增量及
$U_4^*\delta\Gamma_FU_4-\delta\Gamma_F$，由 (1)、(19) 得

\[
\boxed{
\sum_h\|(U_4^*\Gamma_{F,h}(b)U_4-\Gamma_{F,h}(b))\psi\|^2
\le C\mu M(\lambda^3+\lambda\eta^2)\|\psi\|^2 .
}
\tag{20}
\]

若 $\eta\le C\lambda$，仍为 $C\mu\lambda^3M$。此处没有占据截断。它估计的是已有 sea 行的共轭差；慢微分产生的 $-iU_4^*\partial_hU_4$ 下一节单独计入。

## Gaussian 行与实际振幅条件

### 仅有占据数不够

中心轴 Gaussian dilation 行包含
$\Delta^{-1}(xp+px)/2$，乘一个非零的固定色矩阵元。对一个实际快实振子模的数态 $|n\rangle$，

\[
\left\|\frac{xp+px}{2}|n\rangle\right\|^2
=\frac{n^2+n+1}{2}.
\tag{21}
\]

因此某个真实轴连接行在该态上的平方至少为
$c(n^2+n+1)/\Delta^2$。其余模取真空，不会消去这一分量。取 $n\asymp\lambda M$，它与期望的秩线性预算
$NM/\Delta^2$ 的比值为 $\asymp\lambda^2M/N$，在平衡分块中随 $N$ 增长。

(21) 排除了只凭总占据截断就获得该全 Fock Gaussian row 界的做法。它不是实际小能物理态的反例，也不用于排除 Gauss 相容低能态。

### 明确的三角 frame

把实际 selected Gaussian 写成

\[
\Omega_b(z)=\det(R/\pi)^{1/4}
\exp\left(-\tfrac12z^{\mathsf T}Rz
+\tfrac i2z^{\mathsf T}Pz\right),
\qquad R>0,\quad P=P^{\mathsf T}.
\tag{22}
\]

令 $L=R^{1/2}$，取

\[
(F_B\phi)(z)
=\det(L)^{1/2}e^{iz^{\mathsf T}Pz/2}\phi(Lz).
\tag{23}
\]

其物理左连接严格为

\[
\begin{aligned}
(\partial_hF_B)F_B^*
={}&\frac i2
\left(p^{\mathsf T}C_hz+z^{\mathsf T}C_h^{\mathsf T}p\right)
+\frac i2z^{\mathsf T}D_hz,\\
C_h={}&L^{-1}\partial_hL,\qquad
D_h=\partial_hP-C_h^{\mathsf T}P-PC_h .
\end{aligned}
\tag{24}
\]

因此没有隐藏的 $pp$ 行。

实际 Gaussian 首 jet 给出 $R/\mu$ 解析、$P/\mu=O(\eta^2)$。在有界左、右乘词的 projective Banach 代数中展开矩阵函数，$C_h$ 的单外色插入系数总量为 $O(\Delta^{-1})$，$D_h$ 为 $O(\mu\eta/\Delta)$。维数一致性来自：归一化 cross 算子小，推出各去中心块的算子范数都为 $O(\eta)$；选择足够小的固定 $\eta_0$ 后，词级数绝对收敛。

### 全方向条件预算

令物理法向矩阵为 $Z_r$，定义

\[
\zeta(z)^2=\sum_{r\ne e}\|Z_r\|_{\rm op}^2 .
\tag{25}
\]

真实色完备性给出

\[
\sum_q|\langle U,\Delta_qV\rangle|^2
\le C\|U\|_{\rm op}^2\|V\|_{\rm HS}^2 .
\tag{26}
\]

相对中心满足
$(N/M)\|U\|_{\rm HS}^2\le2\|U\|_{\rm op}^2$，
因此不增加秩损失。将 (26) 用于 (24)，并保留对称排序的 trace 常数，在实际支撑
$\zeta(z)\le\delta\Delta$ 上得到

\[
\boxed{
\sum_h\|(\partial_hF_B)F_B^*\psi\|^2
\le C\delta^2
\left(\|p_z\psi\|^2+\eta^2\mu^2\|z\psi\|^2\right)
+C\frac{NM}{\Delta^2}\|\psi\|^2 .
}
\tag{27}
\]

trace 常数使用 (16) 的色 Gram 估计；没有用维数平方的粗界。式 (27) 包含全部慢方向，且可逐点在管域积分。振幅条件作用于实际物理波函数 $\psi$ 的坐标 $z$，不等同于参考 Fock 态的数截断。

## 同一个组合下的 frame 预算

### 非中心延拓的选择

三角 Gaussian frame 与第 60 批的正 frame 相差一个保持同一真空、保持 $N_B$ 的 metaplectic 旋转。若仅作坐标同步共轭，该旋转的导数必须保留，不能再称生成元只依赖 $\Delta$。

本批明确采取另一种合法延拓：在三角 frame 中，用相同中心色张量定义

\[
W_{\rm tri}(b)
=U_{\rm BF}^{c}(\Delta(b))U_4^{c}(\Delta(b)).
\tag{28}
\]

它在中心族上与已接受的 $W$ 一致；非中心部分是本批固定的新延拓，不将其与某个已固定正 frame 延拓视为同一物理投影。全部原生电荷和 Gauss 行在这个同一 frame、同一个 $W_{\rm tri}$ 下改写。数界 (4) 不变，亦不要求全局 Fock 重叠接近一。

以下简记 $W=W_{\rm tri}$。设
$F=F_BF_F$ 是从参考 Fock 空间到实际快纤维的 frame，实际态为

\[
\psi=FWg .
\tag{29}
\]

所有振幅支撑条件均施加于这个 $\psi$。

### 组合的慢导数

写 $S=A^\dagger-A$，
$A^\dagger=\sum_i a_i^\dagger T_i$，
实际系数矩阵满足 $\|\mathsf B\|\le C\sqrt\lambda$。按 $(N_B,N_F)$ 分层，

\[
\|A^\dagger P_{n_B,n_F}\|
\le C\sqrt{\lambda(n_B+1)(d_f-n_F)}.
\]

伴随列作同一估计，故全空间有

\[
S^*S\le C\lambda M(N_B+1).
\tag{30}
\]

在 (28) 的明确延拓中，生成元仅通过 $\Delta$ 依赖慢坐标，
$S\propto\Delta^{-3/2}$、$T\propto\Delta^{-3}$。
记 $\kappa_c=\sqrt{N/M}$，则

\[
W^*\partial_{c_e}W
=-\frac{\kappa_c}{\Delta}
\left(\tfrac32U_4^*SU_4+3T\right),
\tag{31}
\]

其他慢方向导数为零。利用 $U_4$ 保持 $N_B$、(4)、(30)，得到

\[
\boxed{
\sum_h\|W^*\partial_hWg\|^2
\le C\mu\left[
\lambda^2\langle g,(N_B+1)g\rangle
+\lambda^3\langle g,(N_F+1)g\rangle
\right].
}
\tag{32}
\]

这个界允许广延占据；没有独立的 $M$ 常数损失。

### 全方向四费米子新增连接

Gaussian 连接作用于玻色空间，半密度标量也与 $U_4$ 对易。加上单独保留的
$-iU_4^*\partial_{c_e}U_4$，(4)、(20) 给出在三角 frame 中所有方向的四费米子新增 frame 连接

\[
\begin{aligned}
\mathcal K_{4,h}
={}&U_4^*\Gamma_{F,h}U_4-\Gamma_{F,h}
-iU_4^*\partial_hU_4,\\
\sum_h\|\mathcal K_{4,h}g\|^2
\le{}&C\mu\lambda^3\langle g,(N_F+1)g\rangle\\
&+C\mu M(\lambda^3+\lambda\eta^2)\|g\|^2 .
\end{aligned}
\tag{33}
\]

因为 $N_F\le16M$，这也给出全空间的
$C\mu M(\lambda^3+\lambda\eta^2)$ 预算。

对组合 $W=e^Se^T$，原 frame 连接 $\Gamma_h$ 的精确分解是

\[
\Gamma_h^W
=\Gamma_h+\mathcal K_{4,h}
+U_4^*\mathcal K_{{\rm BF},h}U_4,\qquad
\mathcal K_{{\rm BF},h}
=U_{\rm BF}^*\Gamma_hU_{\rm BF}-\Gamma_h
-iU_{\rm BF}^*\partial_hU_{\rm BF}.
\tag{34}
\]

(34) 保留全部 BF 连接。没有把 (33) 当作整个组合的新增连接小量界。

### 实际振幅条件下的完整 frame 行

总 frame connection 为

\[
\mathcal A_h^{FW}
=-iW^*F^*(\partial_hF)W-iW^*\partial_hW .
\tag{35}
\]

若实际态 (29) 支持在 (25) 的振幅管域中，由 (18)、(27)、(32)，并利用
$R/\mu$ 一致正定、$P/\mu$ 有界，得到

\[
\|p_z\psi\|^2+\mu^2\|z\psi\|^2
\le C\mu\langle Wg,(N_B+M)Wg\rangle
\le C\mu\langle g,(\mathcal N+M)g\rangle .
\tag{36}
\]

于是

\[
\boxed{
\sum_h\|\mathcal A_h^{FW}g\|^2
\le C\mu\left[
(\delta^2+\lambda^2)\langle g,\mathcal Ng\rangle
+(\delta^2+\lambda)M\|g\|^2
\right].
}
\tag{37}
\]

这可在真实慢管域上积分。如果另有
$\langle\mathcal N\rangle_g\le C_0\lambda M\|g\|^2$
且 $\delta^2\le C_1\lambda$，右侧为
$C_{C_0,C_1}\mu\lambda M\|g\|^2$。这里没有假设 $W$ 保持法向坐标 cutoff；条件始终施加于实际态 $\psi=FWg$，占据条件另行施加于 $g$。

## 协变动能接口与未控制项

对明确的慢协变导数行 $\mathcal D_h$，若新增连接为 $\mathcal K_h$，设
$\mathcal B[g]=\sum_h\|\mathcal K_hg\|^2$，则精确的范数平方比较给出

\[
\begin{aligned}
\left|
\sum_h\|(\mathcal D_h+\mathcal K_h)g\|^2
-\sum_h\|\mathcal D_hg\|^2
\right|
\le
2\left(\sum_h\|\mathcal D_hg\|^2\right)^{1/2}
\mathcal B[g]^{1/2}+\mathcal B[g].
\end{aligned}
\tag{38}
\]

可将 (33) 或 (37) 用于其对应的明确行组。其他原生行仍须保持同一共轭，尤其不能把重构动量或 Gauss 行从完整动能中删除。

这些 row bound 不直接给出

\[
\left\|\sum_h\theta_{s,h}\gamma^v\mathcal K_hg\right\|^2
\le C\sum_h\|\mathcal K_hg\|^2
\tag{39}
\]

且 $C$ 与秩无关。连接系数彼此不对易，Clifford 收缩会产生曲率和其他交叉项；本文没有证明 (39)。所以第 60 批完整组合电荷的 Duhamel 余项仍完整保留，而不是由 (1) 或 (37) 自动闭合。

若通过实际 cutoff $\chi$ 取得振幅支撑，(27) 中的快微分还产生
$C\delta^2\|(\nabla_z\chi)\psi\|^2$。完整慢方向、轨道与硬轴 cutoff 成本也未支付。本文不由占据均值推断该支撑条件，更不推断实际小能态已经进入相应子空间。

自然物理尺度 $\Delta\asymp A N^{1/3}$、固定 $\tau$ 上，原 frame 的秩线性量级为
$\mu\lambda M\asymp A^{-2}N^{1/3}M$，四费米子新增 sea 的中心量级为
$\mu\lambda^3M\asymp A^{-8}N^{1/3}M$。平衡分块 $M\asymp N^2$ 中二者都远大于 $N^{-1}$。完整物理电荷中的进一步抵消仍是必要问题，而不是本批界的直接推论。

本批只新增本文件，未修改旧稿或索引，未进行外部检索、数值实验或其他研究单元操作。

## Sixty-second-batch continuation

The sixty-second-batch [native Clifford return](binary-native-clifford-return.md) inserts these rows into the complete physical kinetic square, including the transverse reconstructed momentum. A separate Clifford-degree argument gives the four-fermion sea increment a direct full-Fock contraction bound. Paid entry, remaining low-energy cancellation and mass-scale control are still needed.
