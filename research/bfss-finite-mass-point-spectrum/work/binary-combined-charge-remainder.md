# 第 60 批：组合电荷的四阶匹配与非中心余项

## 结论与边界

本批继续[第 59 批](binary-extensive-dressing.md)，完成三个相互衔接的算子接口。

* 在中心背景的完整电荷直和中，原生四费米子列对应于二阶法向电荷列的一个正交分量。同一个 $U_4$ 恰好移除该分量；原 Hamiltonian 中的负标量等于电荷列平方的减少。慢电荷与三阶列的交叉仍保留。
* 对指定原生组合 $H_0+V_4$，全部高阶 Duhamel 项可以重新积分为一个精确连接算子，并满足整个 Fock 空间上的相对界及秩线性常数界。
* 共同首 jet 给出真实非中心小管域上的法向行比较。经过 $W=U_{\rm BF}U_4$ 后，差的积分平方仍只线性依赖 $M=m\ell$，允许典型总占据 $O(\lambda M)$。

完整 Hamiltonian 的其余原生项仍显式保留。本文没有证明它们的统一相对界，没有支付硬轴小管域的进入成本，也没有把中心 Gram 密度恒等式用作非中心积分能量恒等式。全阶相对界只适用于明确指定的 $H_0+V_4$ 组合；完整电荷余项另有精确公式，尚未全部估计。

## 记号与已接受接口

沿用

\[
N=m+\ell,\quad M=m\ell,\quad d_f=16M,\quad
\mu=\tau\Delta,\quad
\lambda=\frac{N}{\tau\Delta^3},\quad
\mathcal N=N_B+N_F,\quad H_0=\mu\mathcal N .
\tag{1}
\]

中心背景为 $b_e=bI_m\oplus dI_\ell$、$b_r=0$（$r\ne e$），$\Delta=b-d>0$。$\Pi=JJ^*$ 是固定 Gaussian–Slater frame 中的快真空投影，慢 Clifford 模块全部保留。

BF-pair 生成元记为 $S$，四费米子生成元记为 $T$：

\[
U_{\rm BF}=e^S,\qquad
B=\frac{A_4}{32\tau\Delta^3},\quad
T=B-B^\dagger,\quad U_4=e^T,\quad
W=U_{\rm BF}U_4 .
\tag{2}
\]

这里
$A_4=\sum_{r\ne e,q}[p^\dagger(\gamma_r\otimes\Delta_q)h^\dagger]^2$，
完整慢色基 $q$ 包含相对 $U(1)$。$S$ 的每一项有一个快玻色因子、一个快费米因子和一个慢 Clifford 因子；$T$ 是纯快费米的 $\pm4$ 次数算子。两者均保持残余 Gauss 等变性。

第 59 批已证明

\[
\begin{gathered}
[B,B^\dagger]=-b^2I+D,\qquad
b^2=\|B\Omega\|^2=\frac{7M(M+1)}{2\tau^2\Delta^6},\\
D=\Gamma_1-\Gamma_2+\Gamma_3,\qquad
\pm D\le C\lambda^2N_F,\qquad D\Pi=0,\\
e^{-sT}N_Fe^{sT}\le2N_F+C\lambda^2M s^2
\quad(|s|\le1),\\
W^*\mathcal NW\le C\mathcal N+C\lambda M
\quad(0<\lambda\le1).
\end{gathered}
\tag{3}
\]

这些都是全 Fock 空间上的二次型界，不要求 $\lambda M$ 小。以下使用其接受的定义与结论，不重审原证明。

## 完整四阶 Gram 中的正交匹配

### 同一外部参数

固定中心常数 $\mu_0=\tau\Delta_0$，以 $\sqrt{\mu_0}$ 归一化实际电荷。在同一物理半密度图中引入外部常数 $t$：

\[
\mathcal Q_\alpha(t)=E_\alpha+tV_{1,\alpha}+t^2W_{2,\alpha},
\qquad
W_t=e^{tS}e^{t^2T}.
\tag{4}
\]

$t=1$ 是实际完整电荷与实际组合 $W$。依赖慢坐标的 $\varepsilon=(\tau\Delta^3)^{-1/2}$ 仍留在 $V_1,W_2,S,T$ 中；不把它移过慢导数。

令 $\operatorname{ad}_S X=[X,S]$。先作 BF 共轭：

\[
e^{-tS}\mathcal Q_\alpha(t)e^{tS}
=E_\alpha+tD_{1,\alpha}+t^2C_{2,\alpha}
+t^3D_{3,\alpha}+\mathcal R^{\rm BF}_{4,\alpha}(t),
\tag{5}
\]

其中

\[
\begin{aligned}
D_{1,\alpha}&=V_{1,\alpha}+[E_\alpha,S],\\
C_{2,\alpha}&=W_{2,\alpha}+[V_{1,\alpha},S]
+\tfrac12\operatorname{ad}_S^2E_\alpha,\\
D_{3,\alpha}&=[W_{2,\alpha},S]
+\tfrac12\operatorname{ad}_S^2V_{1,\alpha}
+\tfrac16\operatorname{ad}_S^3E_\alpha .
\end{aligned}
\tag{6}
\]

中心点的已接受共同首 jet 给出
$E_\alpha J=0$、$D_{1,\alpha}J=JS_\alpha$。所用实正交 spinor 基为 $\gamma^u$ 的八个正、八个负本征向量，$u\perp e$，故中心 $E_\alpha^2=\mathcal N$。$S_\alpha$ 为包含相对中心的 canonical 慢电荷。

### 原生四费米子列保持不变

定义归一化 Gram Hamiltonian 的外部参数系数

\[
\frac1{16}\sum_\alpha\mathcal Q_\alpha(t)^2
=\mathcal N+tH_1+t^2H_2+\cdots .
\tag{7}
\]

令 $P_{04}$ 表示零快玻色子、四快费米子的投影。原生 sea pair connection
$iE_{r,q}/(2\Delta)$ 的慢动能平方给出

\[
P_{04}H_2J=-4BJ .
\tag{8}
\]

这是[第 58 批](binary-dressed-normal-band.md)式 (36)–(48) 的实际四费米子来源，除以了 $\mu_0$。在这一外部参数阶次，完整 Hamiltonian 中的势与 Yukawa 项至多含两个快费米因子；重构动量的 spin Gauss 项也至多贡献两个。含两个 sea connection 的重构 $z\,p_b$ 平方属于 $W_2^2$，位于 $t^4$，不在 $H_2$ 中。因而 (8) 不是只截取一个来源后忽略同阶四费米子列。

BF 共轭后的二阶 Hamiltonian 系数为

\[
H_2^{\rm BF}
=H_2+[H_1,S]+\tfrac12[[\mathcal N,S],S].
\tag{9}
\]

$H_1$ 是实际 mixed-Yukawa 行；$H_1$ 与 $S$ 都只含一个快费米因子。式 (9) 新增项至多含两个快费米因子。因此

\[
\boxed{\ P_{04}H_2^{\rm BF}J=-4BJ.\ }
\tag{10}
\]

这里没有把不同 $\varepsilon$ 阶次的标量相消。

### 慢微分与 Green current

固定 Gaussian–Slater frame 中，$D_{1,\alpha}$ 的慢微分 principal coefficient 只含慢 Clifford；其其余系数的快费米次数至多为二。这个次数性质包括原 Gaussian、sea、spin Gauss、半密度及 $[E_\alpha,S]$。

因为 $T$ 是纯 $\pm4$ 次数，

\[
\boxed{\ J^*[D_{1,\alpha},T]J=0.\ }
\tag{11}
\]

在中心 $D_{1,\alpha}J=JS_\alpha$，再作用一次 $D_{1,\alpha}$：乘法与快微分作用于该值至多产生两个快费米子；慢导数作用于中心消失的法向列，其后继仍至多含两个快费米子，因为慢 principal coefficient 没有快费米因子。故

\[
P_{04}D_{1,\alpha}^2J=0
\quad\text{在中心点成立。}
\tag{12}
\]

这包括任意允许的慢值及导数；四费米子投影不需要删去慢导数。

若改用 Hamiltonian 二次型来移动慢微分，一般须保留 Green current。对慢 principal coefficient $a_{\alpha,h}$，相关流为

\[
j_{\alpha,h}
=2\operatorname{Im}
\langle D_{1,\alpha}Ju,\,
a_{\alpha,h}TJu\rangle .
\tag{13}
\]

本接口中它恒为零：第一个向量最多含两个快费米子，第二个恰含四个。这个正交性是固定 frame 中的次数恒等式，故其慢导数也为零。不能把这一特殊结论替代其他完整原生行的边界项。

### 电荷直和中的正交分解

在十六电荷的 Hilbert 直和中定义列

\[
\mathscr L=\frac14(E_\alpha TJ)_\alpha,\qquad
\mathscr C=\frac14(C_{2,\alpha}J)_\alpha .
\tag{14}
\]

$E_\alpha$ 只作用于快纤维。由 $E_\alpha^2=\mathcal N$ 和 $TJ=BJ$，

\[
\mathscr L^*\mathscr L=4b^2I.
\tag{15}
\]

另一方面，(5) 的二阶平方系数为
$H_2^{\rm BF}=\frac1{16}\sum_\alpha
(D_{1,\alpha}^2+\{E_\alpha,C_{2,\alpha}\})$。
共同首 jet 使 $C_{2,\alpha}E_\alpha J$ 的相关中心列为零；(12) 排除 $D_1^2J$ 的四费米子列。结合 (10) 得

\[
\boxed{
\mathscr L^*\mathscr C=-4b^2I,\qquad
\mathscr C=-\mathscr L+\mathscr C_\perp,\qquad
\mathscr L^*\mathscr C_\perp=0 .
}
\tag{16}
\]

这是对整个慢 Clifford 空间及允许慢 jet 的列恒等式，不是只对某个慢态取迹。特别地，

\[
\|\mathscr C u\|^2
=4b^2\|u\|^2+\|\mathscr C_\perp u\|^2 .
\tag{17}
\]

再作同一个 $e^{t^2T}$ 共轭，二阶、三阶列分别变为

\[
C'_{2,\alpha}=C_{2,\alpha}+[E_\alpha,T],
\qquad
D'_{3,\alpha}=D_{3,\alpha}+[D_{1,\alpha},T].
\tag{18}
\]

所以 $(C'_{2,\alpha}J)_\alpha/4=\mathscr C_\perp$，而 (11) 给出
$J^*D'_{3,\alpha}J=J^*D_{3,\alpha}J$。

完整中心 Gram 密度的四阶系数因此为

\[
\boxed{
\mu_0\|\mathscr C_\perp u\|^2
+\frac{\mu_0}{8}\sum_\alpha
\operatorname{Re}
\langle S_\alpha u,J^*D_{3,\alpha}Ju\rangle .
}
\tag{19}
\]

与仅作 BF 共轭时相比，它减少了

\[
4\mu_0b^2\|u\|^2
=\frac{14M(M+1)}{\tau\Delta_0^5}\|u\|^2 .
\tag{20}
\]

这恰好定位了指定四费米子正规形的负标量：它来自二阶完整电荷列平方中一个正交分量的移除。没有证明 (19) 为零；$\mathscr C_\perp$ 与慢电荷—三阶列交叉都仍存在。全部结论仍限于中心背景的 Gram 密度，不是非中心邻域的积分等式。

## 组合电荷的完整有限耦合余项

为使上述四阶匹配与有限耦合相容，保留所有高阶项。式 (5) 的精确余项为

\[
\begin{aligned}
\mathcal R^{\rm BF}_{4,\alpha}(t)
=t^4\int_0^1e^{-stS}\bigl[
&\tfrac16(1-s)^3\operatorname{ad}_S^4E_\alpha\\
&+\tfrac12(1-s)^2\operatorname{ad}_S^3V_{1,\alpha}\\
&+(1-s)\operatorname{ad}_S^2W_{2,\alpha}
\bigr]e^{stS}\,ds .
\end{aligned}
\tag{21}
\]

令 $\operatorname{ad}_T X=[X,T]$。第二次共轭给出

\[
W_t^*\mathcal Q_\alpha(t)W_t
=E_\alpha+tD_{1,\alpha}
+t^2C'_{2,\alpha}+t^3D'_{3,\alpha}
+\mathcal R^W_{4,\alpha}(t),
\tag{22}
\]

其中

\[
\begin{aligned}
\mathcal R^W_{4,\alpha}(t)
={}&e^{-t^2T}\mathcal R^{\rm BF}_{4,\alpha}(t)e^{t^2T}\\
&+t^4\int_0^1e^{-st^2T}
\bigl[
(1-s)\operatorname{ad}_T^2E_\alpha
+\operatorname{ad}_T C_{2,\alpha}\\
&\hspace{45mm}
+t(1-s)\operatorname{ad}_T^2D_{1,\alpha}
+t\operatorname{ad}_T D_{3,\alpha}
\bigr]e^{st^2T}\,ds .
\end{aligned}
\tag{23}
\]

这些是严格 Duhamel 恒等式。对任意慢微分行 $D=\sum_hd_hp_h+d_0$，使用

\[
[D,T]
=\sum_h[d_h,T]p_h-i\sum_hd_h\partial_hT+[d_0,T],
\tag{24}
\]

对 $S$ 同样处理。因此 (21)–(24) 包含所有 $\partial_b\varepsilon$、$\partial_bT$、原 frame 连接和慢动量交叉。未给出 $\mathcal R^W_{4,\alpha}(1)$ 的完整秩一致界。

## 指定原生组合的全阶相对界

取

\[
V_4=-4\mu(B+B^\dagger),\qquad
[H_0,T]=-V_4,\qquad
[V_4,T]=8\mu(-b^2I+D).
\tag{25}
\]

第 59 批保留的精确式为

\[
e^{-T}(H_0+V_4)e^T
=H_0-4\mu b^2I+4\mu D
+4\mu\int_0^1(1-s^2)e^{-sT}[D,T]e^{sT}\,ds .
\tag{26}
\]

这里可直接积分分部。因为
$\frac d{ds}(e^{-sT}De^{sT})=e^{-sT}[D,T]e^{sT}$，
显示的 $4\mu D$ 恰与积分端点合并，得到

\[
\boxed{
e^{-T}(H_0+V_4)e^T
=H_0-4\mu b^2I+\mathcal Z_4,\qquad
\mathcal Z_4=8\mu\int_0^1s\,e^{-sT}De^{sT}\,ds .
}
\tag{27}
\]

这包含该组合的所有阶，没有对 $[D,T]$ 作固定占据截断。由 (3)，

\[
\boxed{
\pm\mathcal Z_4
\le C\mu\lambda^2N_F+C\mu\lambda^4M .
}
\tag{28}
\]

因此

\[
\begin{aligned}
(1-C\lambda^2)H_0-4\mu b^2-C\mu\lambda^4M
&\le e^{-T}(H_0+V_4)e^T\\
&\le(1+C\lambda^2)H_0-4\mu b^2+C\mu\lambda^4M .
\end{aligned}
\tag{29}
\]

这是真正的全 Fock 相对能量界。常数项仅线性依赖 $M$，但仍可远大于单个快能隙；不能据此声称完整 Hamiltonian 的谱隙已经证明。在 $N_F\asymp\lambda M$ 的态上，显示的连接项预算为 $C\mu\lambda^3M$；在真空列上为 $C\mu\lambda^4M$。

一个实际连接收缩说明了秩线性来源。令 $w=B\Omega$，则

\[
\begin{aligned}
d_{\rm conn}:=\langle w,Dw\rangle
&=2b^4-\|B^2\Omega\|^2\\
&=2\operatorname{Tr}(R_1^2)-\operatorname{Tr}(R_2^2),\\
|d_{\rm conn}|&\le C\lambda^2b^2\le C\lambda^4M .
\end{aligned}
\tag{30}
\]

第一式用 (3) 的 Wick 恒等式；第二式用
$\langle w,\Gamma_rw\rangle=\operatorname{Tr}(R_r^2)$
及 $R_1,R_3$ 的相同非零谱。原来各自可为 $O(\lambda^4M^2)$ 的两项，其差受真实算子界控制。这不需要形式图或全局小修正范数。

对完整物理 Hamiltonian，若在 BF 共轭后写
$H^{\rm BF}=H_0+V_4+H_{\rm rest}^{\rm BF}$，则精确地

\[
W^*HW
=H_0-4\mu b^2I+\mathcal Z_4
+U_4^*H_{\rm rest}^{\rm BF}U_4 .
\tag{31}
\]

最后一项包含全部其余原生行、BF 余项、慢动量和连接交叉；本文没有控制它的整体符号或大小。(31) 用于明确保留余项，不将 (29) 提升成完整 coercivity。

## 非中心的完整电荷比较

### 真实小管域与矩阵 frame

设 $L_e$ 为 bifundamental 色空间上的轴间隔算子，$L_r$ 为其他背景算子。定义

\[
\eta(b)
=\left\|\frac{L_e}{\Delta}-I\right\|
+\sum_{r\ne e}\left\|\frac{L_r}{\Delta}\right\|,
\qquad
\mathcal T_{\eta_0}
=\{b:\Delta(b)>0,\ \eta(b)<\eta_0\}.
\tag{32}
\]

$\eta_0$ 是充分小的绝对常数。特别地
$L_e\ge(1-\eta_0)\Delta I$；这是仍须另行支付进入成本的硬轴小管域。

选第 58 批使用的一个 selected 法向电荷，以其实际 Gaussian–Slater 柱构造 frame $\mathcal F_b$。在该 frame 中，所有十六法向电荷均精确写成

\[
\frac{\widetilde E_\alpha(b)}{\sqrt{\mu(b)}}
=q(A_\alpha(b))+p(B_\alpha(b)),
\tag{33}
\]

其中

\[
q(A)=f^\dagger Aa+a^\dagger A^\dagger f,\qquad
p(B)=f^\dagger Ba^\dagger+aB^\dagger f .
\tag{34}
\]

$q$ 保持总激发数；$p$ 改变两个激发。中心 $A_\alpha(0)$ 为幺正矩阵。这里 $B_\alpha$ 是异常配对的数值矩阵，与 (2) 的四费米子算符 $B$ 不同。

这些矩阵有维数一致的界

\[
\boxed{
\|A_\alpha(b)-A_\alpha(0)\|\le C\eta,\qquad
\|B_\alpha(b)\|\le C\eta^2 .
}
\tag{35}
\]

说明如下。归一化实 Dirac 系数矩阵 $\mathsf M_*(b)$ 在该算子范数球中解析，一、二阶导数由绝对常数控制；涉及 $L_e^{-1}$ 的部分由 Neumann 级数处理。先作固定正交识别使中心 $\mathsf M_*(0)=I$，置

\[
G=\mathsf M_*^{\mathsf T}\mathsf M_*,
\quad F=G^{1/2}\mathbb JG^{1/2},
\quad
g=G^{1/2}(-F^2)^{-1/2}G^{1/2}.
\tag{36}
\]

此处 $\mathbb J$ 是实快相空间的标准辛矩阵。$g$ 为正对称辛矩阵，$g^{-1/2}$ 给出 Gaussian 变换。Slater 变换由

\[
C=\mathsf M_*\mathbb J\mathsf M_*^{\mathsf T},\qquad
J_F=\pm C(-C^2)^{-1/2}
\tag{37}
\]

及近恒等正交极分解构造，符号固定为实际 sea。所有矩阵函数都在固定算子范数球中展开，Hessian 界不含 $M$；不要求整个 Gaussian 柱与中心柱的全局重叠接近一。

已接受的共同首 jet 正好给出
$B_\alpha(0)=0$、$DB_\alpha(0)=0$，因为该矩阵是
$\widetilde E_\alpha\Pi$ 的一玻色子、一快费米子系数。背景曲率在允许扰动空间中也从二阶开始：中心 $\Delta J_{\rm col}$ 与全部允许的 $\delta K_i$ 对易。由维数一致 Hessian 界得到 (35)。

### 全 Fock 法向行差

矩形 CAR 与 CCR 给出精确恒等式

\[
\begin{aligned}
q(A)^2&=a^\dagger A^\dagger Aa+f^\dagger AA^\dagger f,\\
p(B)^2&=aB^\dagger Ba^\dagger-f^\dagger BB^\dagger f
\le\|B\|^2N_B+\|B\|_{\rm HS}^2 .
\end{aligned}
\tag{38}
\]

定义 $E_\alpha^0(b)=\sqrt{\mu(b)}q(A_\alpha(0))$，
则 $(E_\alpha^0)^2=\mu(b)\mathcal N$。由 (35)、(38)，

\[
\boxed{
\|(\widetilde E_\alpha-E_\alpha^0)\psi\|^2
\le C\mu
\left(\eta^2\langle\psi,\mathcal N\psi\rangle
+\eta^4M\|\psi\|^2\right).
}
\tag{39}
\]

这里只在最后一步使用
$\|B_\alpha\|_{\rm HS}^2\le16M\|B_\alpha\|^2$，所以恰有一个 $M$，并没有将 HS 范数误用为矩阵算子范数。

### 保留全部其余原生行的积分比较

在同一实际 frame 中精确定义

\[
\widehat Q_\alpha^{\mathcal F}
=\widetilde E_\alpha+\mathcal T_\alpha,
\qquad
Q_\alpha^0=E_\alpha^0+\mathcal T_\alpha .
\tag{40}
\]

$\mathcal T_\alpha$ 保留全部实际非中心慢电荷、慢势、Gauss、相对 $U(1)$、半密度、排序和 $\mathcal F_b$ 的连接。$Q_\alpha^0$ 只是替换一个法向行的比较算符，不是已证明的中心模型，也不删除非中心连接。

在 $\mathcal F_b$ 中，将第 59 批的显式 $W$ 按 $\Delta(b)$ 逐点延拓。该构造的占据界 (3) 逐点成立。令

\[
Q_\alpha^W=W^*\widehat Q_\alpha^{\mathcal F}W,\qquad
Q_\alpha^{0,W}=W^*Q_\alpha^0W .
\]

于是差恰好为
$W^*(\widetilde E_\alpha-E_\alpha^0)W$。两个完整电荷中的 $\partial_bW$ 都保留；它们只在这个比较差中相消。

对管域内光滑紧支撑的物理等变截面 $g$，(39)、(3) 给出真正可积分的界

\[
\boxed{
\begin{aligned}
\mathcal E_{\rm tube}[g]
&:=\frac1{16}\sum_\alpha
\|(Q_\alpha^W-Q_\alpha^{0,W})g\|_{L^2}^2\\
&\le C\int_{\mathcal T_{\eta_0}}\mu(b)\Big[
\eta^2\langle g_b,\mathcal Ng_b\rangle
+M(\lambda\eta^2+\eta^4)\|g_b\|^2
\Big]\,db .
\end{aligned}
}
\tag{41}
\]

特别地，在整个 $P_{\le K}$ 输入子空间、$K\le C_0\lambda M$ 上，

\[
\mathcal E_{\rm tube}[g]
\le C_{C_0}\int\mu M(\lambda\eta^2+\eta^4)\|g_b\|^2\,db .
\tag{42}
\]

允许总占据广延增长。若 $\eta^2\le\lambda$，右侧为 $C\int\mu\lambda^2M\|g_b\|^2\,db$。

以 $q_W,q_{0,W}$ 表示两个完整电荷的平均平方，另有直接的有限误差接口

\[
|q_W[g]-q_{0,W}[g]|
\le2\sqrt{q_{0,W}[g]\mathcal E_{\rm tube}[g]}
+\mathcal E_{\rm tube}[g].
\tag{43}
\]

这没有控制共同保留的 $\mathcal T_\alpha$。尤其不能把 (19) 用来替换 $q_{0,W}$：中心 Gram 只在中心 jet 上成立，而 (40) 的比较算符仍含全部非中心慢行。

## 剩余实际低能问题

本批将原先分开的四费米子负标量与完整电荷列精确对齐，给出了指定原生组合的全阶相对界，并得到一个允许广延占据的非中心积分比较。三项均使用同一物理关联丛、完整十六电荷、残余 Gauss 和相对 $U(1)$。

尚未完成的是 (23)、(31)、(40) 中其余原生项及全部连接交叉的统一预算，以及进入硬轴窄管域的 cutoff 成本。所有方向的新增 sea 连接尚无本文所需的完整全阶界。自然物理尺度 $\Delta\asymp A N^{1/3}$ 上，即使秩线性预算也仍可能远大于 $N^{-1}$；本批没有推出质量尺度桥接或完整低带 coercivity。

本批只新增本文件，未修改旧稿或索引；未使用外部文献、数值实验或其他研究单元。

## Subsequent development

The sixty-first batch proves an all-direction, full-Fock sea-connection increment for the same four-fermion rotation, and a conditional complete frame-row budget on a specified triangular-frame extension. Full slow-Clifford contraction, remaining native charge cross terms and actual cutoff entry remain open. See the [native connection budget](binary-combined-native-budget.md).
