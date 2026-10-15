# 第 58 批：修正法向子空间的幺正重求和

## 结论与边界

本批从[第 57 批的完整电荷计算](binary-low-energy-bridge.md)继续，研究 $\lambda=N/(\tau\Delta^3)$ 小而 $\lambda m\ell$ 大的区域。得到三项可以直接核对的新结果：

* 同一个实际、规范相容的 BF-pair 幺正变换消去中心背景上全部十六电荷的首阶二激发列，并使修正子空间具有 $O(\lambda)$ 激发密度及指数尾界。
* 实际 BFSS Yukawa 系数有一个精确可解族：费米子带保持谱隙，裸真空重叠却为 $\exp[-\Theta(\lambda m\ell)]$，占据分布严格为二项分布。
* 指定原生四费米子列的二阶正规形，其非标量连接部分在低占据层上有不含 $m\ell$ 的界；新增中心连接也可以精确计算。

这里的“修正子空间”首先是明确幺正变换的像。尚未证明它是完整玻色子—费米子 Hamiltonian 的统一低能谱带，也未证明实际低能态进入它。[第 56 批](binary-quantile-observation.md)的已支付积分切口并未提供本文所用的宏观硬轴谱隙。该进入成本、高阶 native 余项和完整连接预算仍须处理。本文不把广延高斯修正解释为低能态排除。

所有电荷均为[本单元规范算符](../input/70-bfss-finite-mass-point-spectrum.md)在物理图中的改写；相对 $U(1)$、Gauss 行和原半密度均保留，不增加独立 child-singlet 条件。

## 中心图与共同首阶列

令

\[
N=m+\ell,\qquad M=m\ell,\qquad d_f=16M,\qquad
\mu=\tau\Delta,\qquad
\varepsilon=(\tau\Delta^3)^{-1/2},\qquad
\lambda=N\varepsilon^2.
\tag{1}
\]

采用第 57 批的同一物理半密度图，取

\[
b_e=bI_m\oplus dI_\ell,\qquad
b_r=0\ (r\ne e),\qquad \Delta=b-d>0.
\tag{2}
\]

$d_f$ 同时是实快玻色模数和快费米准粒子模数。快 dilation 与 sea frame 后，中心点的法向 Hamiltonian 为
$H_0=\mu\mathcal N$，其中 $\mathcal N=N_B+N_F$。在固定中心参数的系数与实际慢微分 jet 中，把电荷除以常数 $\sqrt\mu$，记其分阶为

\[
\mathcal Q_\alpha=E_\alpha+V_{1,\alpha}+W_{2,\alpha},
\qquad
V_{1,\alpha}=\varepsilon V_\alpha,\quad
W_{2,\alpha}=\varepsilon^2W_\alpha.
\tag{3}
\]

$V_\alpha$ 保留 canonical 慢微分、moving Gaussian/Slater、quadratic fast curvature、spin Gauss 和半密度项；$W_\alpha$ 保留 $z\,p_b$ 等其余 native 项。分阶不授权删除慢微分作用于快列的部分。后面的精确共轭使用完整原电荷，不把依赖 $\Delta$ 的系数从慢微分中交换出去。

这里用到一个共同一阶 jet，而非非中心邻域中的共同核。其证明如下。在中心点，所有 selected $E_\alpha$ 有同一 Gaussian–Slater 核 $\Pi$。由于 $K_e=\Delta J_{\rm col}$，而所有 $\delta K_i$ 都与 $J_{\rm col}$ 对易，背景曲率的一阶变化为零。横向背景的一阶玻色子二次扰动为色旋转项，湮灭各向同性 Gaussian；轴变化只改变各空间 slot 的同一频率。费米子一阶 selected chemical 项与 $J_F=\gamma^e\otimes J_{\rm col}$ 对易，不改变 sea projector；非对角变化统一来自 $\sum_{r\ne e}\gamma^r\delta K_r$。因此任选一个 selected 柱的平滑延拓，都有

\[
(E_\alpha\Pi)(b_0)=0,\qquad
\partial_b(E_\alpha\Pi)(b_0)=0
\quad(\alpha=1,\ldots,16).
\tag{4}
\]

这正好保留了在慢微分中使用电荷 closure 所需的信息，不声称离开中心点后仍有共同核。

在实际 Gauss 子空间上，首阶 closure 给出
$\{E_\alpha,V_\alpha\}=H_1$。$H_1$ 是完整物理 Hamiltonian 的首阶 mixed-Yukawa 项；其真空列只产生一个玻色子和一个快费米准粒子。令 $P_2=1_{\{\mathcal N=2\}}$，则由 (4)

\[
K_\alpha=P_2V_\alpha\Pi,\qquad
E_\alpha K_\alpha=H_1\Pi,\qquad
\mathcal N H_1\Pi=2H_1\Pi.
\tag{5}
\]

本节固定由 $\gamma^u$ 的八个 $+1$ 与八个 $-1$ 本征向量组成的实正交 spinor 基，其中 $u\perp e$，故 $v_\alpha^{\mathsf T}\gamma^ev_\alpha=0$，结合中心点 $K_r=0$（$r\ne e$）得到归一化 $E_\alpha^2=\mathcal N$，再将其用于实际残余 Gauss 相容的列 $K_\alpha$，而不假定一般 selected 平方中没有化学势项。

所以同一个列

\[
Y=-\tfrac12H_1\Pi
\quad\Longrightarrow\quad
E_\alpha Y=-K_\alpha
\quad(\alpha=1,\ldots,16).
\tag{6}
\]

真空压缩的一阶项保留 canonical 慢电荷。Gaussian Berry 项为零，Slater 取平行相位；spin Gauss 的 CAR 对称收缩
$-\frac i2\theta_s(\gamma^ev)\operatorname{Tr}_{\mathfrak n}(K_e^{-1}D K_e)$
与半密度项抵消。相对 $U(1)$ 包含在该收缩中。

## BF-pair 幺正与占据浓缩

将 $\varepsilon Y$ 正规序延拓为

\[
A^\dagger=\sum_i a_i^\dagger T_i,\qquad
T_i=\sum_j B_{ij}f_j^\dagger,\qquad
A^\dagger\Pi=\varepsilon Y.
\tag{7}
\]

$a_i^\dagger$、$f_j^\dagger$ 分别为快玻色子、快费米准粒子产生算符。$B_{ij}$ 中的慢 Clifford 因子及其 graded 次序均保留。置

\[
T=A^\dagger-A,\qquad U=e^T.
\tag{8}
\]

关键是实际系数矩阵的算子范数界

\[
\|B\|\le C\sqrt\lambda=:\beta.
\tag{9}
\]

该界不使用 Hilbert–Schmidt 范数。对固定慢 spin 指标 $s$，mixed-Yukawa 的色矩阵为

\[
\mathscr D_s=
\sum_{a\in\mathfrak{su}(m)}\theta_{s,a}T_a\otimes I
-\sum_{b\in\mathfrak{su}(\ell)}\theta_{s,b}I\otimes T_b^{\mathsf T}
+\sqrt{\frac N{m\ell}}\,\theta_{s,0}I .
\tag{10}
\]

单块 CAR–色矩阵界 $\|D_k\|^2\le2k$ 给出左、右块的界；该引理及其 Casimir 计算见 [binary-collective-band.md 的式 (22)–(26)](binary-collective-band.md)。三部分的色作用彼此对易，慢 Clifford 因子彼此反对易，故交叉反对易子为零：

\[
\|\mathscr D_s\|^2
\le2m+2\ell+\frac N{2m\ell}\le3N.
\tag{11}
\]

完整 $B$ 是这些矩阵与固定个数 gamma、空间行的组合，再乘 $\varepsilon$；准粒子投影和实、复转换的范数为固定常数。这证明 (9)。

精确地，

\[
[N_B-N_F,T]=0.
\tag{12}
\]

固定 $N_B-N_F=k$ 后，$N_F\le d_f$，因而 $N_B\le d_f+k$。各扇区有限维，逐扇区指数化并取直和给出整个 Fock 空间上的严格幺正 $U$。有限粒子核保持不变，不需要 $\|T\|$ 小。

对任意允许的归一化慢态 $u$，令 $\psi_t=e^{tT}\Pi u$。真空生成扇区中 $N_B=N_F$。记 $n(t)=\langle N_B\rangle_{\psi_t}$。由 (9) 和 CAR，

\[
\sum_i\|T_i\psi_t\|^2
\le\beta^2\sum_j\|f_j^\dagger\psi_t\|^2
=\beta^2(d_f-n(t)).
\tag{13}
\]

于是

\[
|n'(t)|\le2\beta\sqrt{n(t)(d_f-n(t))},
\qquad
n(t)\le d_f\sin^2(\beta|t|)
\quad(\beta|t|\le\pi/2).
\tag{14}
\]

特别地，

\[
\boxed{
\langle\mathcal N\rangle_{U\Pi u}
\le2d_f\sin^2\beta\le C\lambda d_f.
}
\tag{15}
\]

这允许 $\lambda M$ 任意大。对 $P_{\le K}=1_{\{\mathcal N\le K\}}$，同样的数差守恒与微分不等式给出

\[
\boxed{
\|\mathcal N^{1/2}UP_{\le K}\|^2
\le(\sqrt K+2\beta\sqrt{d_f})^2
\le C(K+\lambda d_f).
}
\tag{16}
\]

还可以得到算子范数的指数尾。以 $P_n$ 表示数差为零且 $N_B=N_F=n$ 的层，

\[
\|P_{n+1}A^\dagger P_n\|
\le\beta\sqrt{(n+1)(d_f-n)}.
\tag{17}
\]

对 Dyson 路径逐项取范数，由具有这些非负邻接系数的 spin-$d_f/2$ 三对角矩阵支配。因此

\[
\|P_nU\Pi\|
\le\sqrt{\binom{d_f}{n}}\,
(\sinh\beta)^n(\cosh\beta)^{d_f-n}.
\tag{18}
\]

对任意 $s>0$，

\[
\boxed{
\|1_{\{N_B\ge L\}}U\Pi\|^2
\le e^{-sL}
\bigl(\cosh^2\beta+e^s\sinh^2\beta\bigr)^{d_f}.
}
\tag{19}
\]

例如 $\beta\le1/2$ 时取 $s=1$，右侧至多
$\exp(8\beta^2d_f-L)$。故在足够大的 $C\lambda d_f$ 阈值以上，尾为 $\exp(-c\lambda d_f)$。这是真实幺正列的浓缩，不依赖裸 Gaussian 的全局重叠接近一。

$H_1$、其能量升二部分与 $T$ 均为残余 Gauss 不变量，并保留相对 $U(1)$。因此 $U\Pi$ 和 $UP_{\le K}$ 是实际物理关联丛中的相容子空间。

## 全电荷余项与中心连接

式 (6) 给出共同首阶列消去：

\[
\Pi^\perp(V_\alpha+[E_\alpha,T_1])\Pi=0,
\qquad T=\varepsilon T_1,
\tag{20}
\]

其中首阶系数按中心 jet 理解。完整算符使用同一个 $U$ 精确共轭。为避免与慢微分错误交换 $\varepsilon(\Delta)$，保持 (3) 的未交换形式：

\[
U^*\mathcal Q_\alpha U
=E_\alpha+V_{1,\alpha}+[E_\alpha,T]+\mathcal R_\alpha,
\tag{21}
\]

\[
\begin{split}
\mathcal R_\alpha={}&
W_{2,\alpha}+[V_{1,\alpha}+W_{2,\alpha},T]\\
&+\int_0^1(1-t)e^{-tT}
[[\mathcal Q_\alpha,T],T]e^{tT}\,dt .
\end{split}
\tag{22}
\]

此式保留慢导数对 $\varepsilon$ 和 dressing 系数的作用。它是 Duhamel 恒等式，没有声称右侧在固定 $\lambda$、大 $N$ 时已足够小。对原未归一化电荷，完整 Gram 精确保留：

\[
\frac1{16}\sum_\alpha\|\widehat Q_\alpha Uf\|^2
=\frac1{16}\sum_\alpha
\|U^*\widehat Q_\alpha U f\|^2.
\tag{23}
\]

在固定 fast dilation 和 sea frame 中，$T(\Delta)=\Delta^{-3/2}T_*$。设标准相对中心坐标为 $c_e$，则
$\partial_{c_e}\Delta=\sqrt{N/M}$。因 $T$ 与其导数对易，

\[
\boxed{
U^*\partial_{c_e}U
=-\frac32\sqrt{\frac NM}\,\frac{T}{\Delta}.
}
\tag{24}
\]

这没有 BCH 余项。由 $\|T\Pi\|^2\le C\lambda M$ 及相应低数层列界，

\[
\boxed{
\|(U^*\partial_{c_e}U)P_{\le K}\|^2
\le C\frac{\lambda N}{\Delta^2}(K+1)
=C\mu\lambda^2(K+1).
}
\tag{25}
\]

这里只计算新增旋转行，原 dilation、半密度、sea connection 和 Gauss 重构行仍在 (21) 中。自然物理尺度 $\Delta\asymp AN^{1/3}$、$\tau=1$ 下，$\mu\lambda^2\asymp A^{-5}N^{1/3}$，本身尚未达到 $o(N^{-1})$。

## 实际 Yukawa 系数的精确二项带

下面给出一个不依赖小范数展开的实际系数例子。令 $N=2m$、$M=m^2$，

\[
X_e=\frac\Delta2\sigma_3\otimes I_m,\qquad
X_1=z\sigma_1\otimes I_m,\qquad
X_i=0\ (i\ne e,1).
\tag{26}
\]

取 $\operatorname{Herm}(m)$ 的实正交基 $E_A$，包含 $I_m/\sqrt m$。三个色组
$\sigma_j\otimes E_A/\sqrt2$，$j=1,2,3$，各有 $M$ 个实色方向；$\sigma_0$ 组只保留 $E_A$ 的 traceless 部分。后者不受下面变换影响。特别地，$\sigma_3\otimes I_m$ 的相对 $U(1)$ 没有删除。

实际 Yukawa 反对称矩阵
$C(X)=\sum_i\gamma^i\otimes\operatorname{ad}_{X_i}$
在每个 $E_A$ 上为

\[
C(z)=
\begin{pmatrix}
0&-\Delta\gamma^e&0\\
\Delta\gamma^e&0&-2z\gamma^1\\
0&2z\gamma^1&0
\end{pmatrix}.
\tag{27}
\]

令

\[
J=\gamma^e\gamma^1,\qquad
\vartheta=\arctan(2z/\Delta),\qquad
\Omega=\sqrt{\Delta^2+4z^2}.
\tag{28}
\]

$J$ 实反对称且 $J^2=-I$。在色 $1,3$ 子空间取

\[
O_\vartheta=
\begin{pmatrix}
\cos\vartheta\,I&\sin\vartheta\,J\\
\sin\vartheta\,J&\cos\vartheta\,I
\end{pmatrix},
\tag{29}
\]

色 $2$ 保持不变。直接相乘得

\[
C(z)=\Omega\,O_\vartheta C(0;\Delta=1)O_\vartheta^{\mathsf T}.
\tag{30}
\]

因此实际二次费米子算符的高频为 $\Omega$，中间零模保持。沿该族，所有高频模取基态、零模任意的费米子带具有激发间隔 $\tau\Omega\ge\tau\Delta$。这是实际 Yukawa 子带，尚不是完整含玻色子动能和势的谱带。离开该族，可继续定义高频占据投影；本文不由单粒子簇间隔推断任意慢 Fock 能宽下的总谱带间隔。

取实 spin 基 $v_i$。每个 $E_A$ 上，令快 Majorana $a_i$ 对应色 $1$ 的 $v_i$，其快伴随 $c_i$ 对应色 $2$ 的 $\gamma^ev_i$，慢 Majorana $b_i$ 对应色 $3$ 的 $Jv_i$。总共有 $d_f=16M$ 对 $(a_i,b_i)$。$O_\vartheta$ 将 $a_i$ 旋到 $\cos\vartheta\,a_i+\sin\vartheta\,b_i$，而 $c_i$ 不动。其 Spin lift 为

\[
U_\vartheta
=\exp\!\left(-\vartheta\sum_{i=1}^{d_f}a_ib_i\right)
=\prod_{i=1}^{d_f}
\left(\cos\frac\vartheta2-2a_ib_i\sin\frac\vartheta2\right).
\tag{31}
\]

设 $P_0$ 是原快费米子真空投影、慢 Clifford 因子任意，$P_\vartheta=U_\vartheta P_0U_\vartheta^*$。各高频 Fock 子集相互正交，而相应 $\sqrt2\,b_i$ 的乘积在慢 Clifford 空间为幺正。因此对所有 $t\ge0$，有精确算符恒等式

\[
\boxed{
P_0U_\vartheta^*t^{N_F}U_\vartheta P_0
=\left(\cos^2\frac\vartheta2+t\sin^2\frac\vartheta2\right)^{d_f}P_0.
}
\tag{32}
\]

所以对任意慢态，裸快占据严格服从
$\operatorname{Binomial}(d_f,p)$，其中 $p=\sin^2(\vartheta/2)$。特别地，

\[
\langle N_F\rangle=d_fp,\qquad
\boxed{P_0P_\vartheta P_0=(1-p)^{d_f}P_0.}
\tag{33}
\]

当 $(2z/\Delta)^2\asymp\lambda\ll1$ 时，$p\asymp\lambda$，故占据密度为 $O(\lambda)$，裸真空概率为 $\exp[-\Theta(\lambda M)]$，而实际 Yukawa 高频间隔保持。若玻色子因子仍取同一 Gaussian，整柱的重叠具有相同衰减。此例不假定实际低能态集中在 (26) 上。

同一个 Spin lift 可对所有十六原生电荷作精确共轭。若 $\mathcal A_\mu=U_\vartheta^*\partial_\mu U_\vartheta$，则每个动量行产生对应的 $-i\mathcal A_\mu$，旋转后的 Clifford 系数和全部势行同时保留。变换对共同 stabilizer 等变，并可在该物理图的轨道上等变延拓；相对 $U(1)$ 和原 Gauss 方程保持。这里没有把坐标依赖的费米子旋转视为免费固定基变换。

其连接可精确计算。令 $S=-\sum_i a_ib_i$，则
$P_0SP_0=0$、
$P_0S^*SP_0=d_fP_0/4$。因此

\[
\boxed{
P_\vartheta(dP_\vartheta)^2P_\vartheta
=4M(d\vartheta)^2P_\vartheta.
}
\tag{34}
\]

沿真正水平的 Hilbert–Schmidt 单位方向
$H_1=\sigma_1\otimes I_m/\sqrt N$，有 $\partial_Hz=1/\sqrt N$，从而

\[
\boxed{
P_\vartheta(\partial_HP_\vartheta)^2P_\vartheta
=\frac{4N}{\Delta^2(1+4z^2/\Delta^2)^2}P_\vartheta.
}
\tag{35}
\]

该方向与规范轨道正交。式 (35) 是带投影的第二基本形式，因而是限制在该带内的动能分解中的实际项；它不是整个 supersymmetric Hamiltonian 的独立下界。自然物理尺度上，其大小为 $A^{-2}N^{1/3}$，远未达到质量尺度的连接预算。完整电荷中的补偿仍不可省略。

## 原生四费米子列的连接正规形

下面是在固定 sea frame 中对指定原生行的另一个精确幺正改写。它没有未经计算就与前面的 BF-pair 消去串成一个完整两步谱带定理。

设 $P_\pm$ 为轴 spin 极化，$\gamma_r=P_+\gamma^rP_-$。$p^\dagger,h^\dagger$ 分别产生正能粒子和负能空穴。对完整慢色基 $q$，包括相对中心，写

\[
\Delta_q=q_m\otimes I-I\otimes q_\ell^{\mathsf T}
+\sqrt{\frac NM}\,q_cI,\qquad
E_{r,q}=p^\dagger(\gamma_r\otimes\Delta_q)h^\dagger,
\qquad
A_4=\sum_{r\ne e,q}E_{r,q}^{\,2}.
\tag{36}
\]

慢动量实际 sea connection 的 pair-creation 分量为
$iE_{r,q}/(2\Delta)$。先微分 sea 再取中心值，其动能平方的四费米子列为

\[
\mathcal C_{4F}P_0=-\frac{A_4}{8\Delta^2}P_0.
\tag{37}
\]

这不删除原慢微分行。其系数范数可直接计算。对 $E_D=p^\dagger D h^\dagger$，

\[
\langle E_D^2\Omega,E_E^2\Omega\rangle
=2\left[(\operatorname{Tr}D^*E)^2
-\operatorname{Tr}(D^*E D^*E)\right].
\tag{38}
\]

gamma 收缩给出
$\operatorname{Tr}\gamma_r^*\gamma_s=8\delta_{rs}$、
$\sum_{r,s}\operatorname{Tr}(\gamma_r^*\gamma_s)^2=-384$。
色 Gram 与交错四次收缩均为

\[
\sum_{q,p}(\operatorname{Tr}\Delta_q\Delta_p)^2
=\sum_{q,p}\operatorname{Tr}(\Delta_q\Delta_p\Delta_q\Delta_p)
=2M(M+1).
\tag{39}
\]

例如左、右、相对中心三部分分别贡献
$\ell^2(m^2-1)$、$m^2(\ell^2-1)$、$N^2$。由 (38) 得

\[
\|A_4\Omega\|^2=3584M(M+1).
\tag{40}
\]

定义整个有限费米子 Fock 空间上的严格幺正

\[
B_4=\frac{A_4}{32\tau\Delta^3},\qquad
T_4=B_4-B_4^\dagger,\qquad
U_4=e^{T_4}.
\tag{41}
\]

$A_4$ 残余色不变且相对 $U(1)$ 中性，因此 $U_4$ 保持物理等变空间。所有原生电荷与 Gauss 行使用同一个 $U_4$ 共轭。

为明确 Wick 归一化，对递增多指标 $I$，取
$c_I^\dagger=c_{i_1}^\dagger\cdots c_{i_r}^\dagger$、
$c_I=(c_I^\dagger)^\dagger$，并用正交 exterior basis 写

\[
w=B_4\Omega=\sum_{|I|=4}w_Ie_I,\qquad
B_4=\sum_{|I|=4}w_Ic_I^\dagger,\qquad
b_4^2=\|w\|^2=\frac{7M(M+1)}{2\tau^2\Delta^6}.
\tag{42}
\]

没有隐含的 $4!$。对 $r=1,2,3$，定义正核及其量子化

\[
(R_r)_{IJ}=\langle c_Jw,c_Iw\rangle,\qquad
\Gamma_r=\sum_{|I|=|J|=r}(R_r)_{IJ}c_I^\dagger c_J.
\tag{43}
\]

于是 $\operatorname{Tr}R_r=\binom4r b_4^2$，逐项正规排序给出

\[
\boxed{
[B_4,B_4^\dagger]
=-b_4^2I+\Gamma_1-\Gamma_2+\Gamma_3.
}
\tag{44}
\]

三个收缩核满足真正的算子范数界

\[
\|R_r\|\le C\lambda^2,\qquad r=1,2,3.
\tag{45}
\]

对 $1|3$ 收缩，残余色不变性使粒子、空穴块分别为 $I_{\mathbb C^M}$ 张量固定 spin 矩阵；每块迹为 $2b_4^2$，所以 $\|R_1\|\le2b_4^2/M\le C\lambda^2$。$3|1$ 收缩有相同奇异值。对 $2|2$ 收缩，重排只产生

\[
\sum_q\Delta_q\otimes\Delta_q,\quad
\sum_q\Delta_q\otimes\Delta_q^{\mathsf T},\quad
\sum_q|\operatorname{vec}\Delta_q\rangle
       \langle\operatorname{vec}\Delta_q|.
\tag{46}
\]

前两者由 $\sum_q\Delta_q^2=NI$ 和算子 Cauchy–Schwarz 控制；最后一个的非零谱为色 Gram 谱 $\ell,m,N$。范数均不超过 $N$，固定 spin 求和和反对称化只增加绝对常数。由 (41) 的系数得到 (45)，没有把 HS 范数当作算子范数。

令 $D_4=\Gamma_1-\Gamma_2+\Gamma_3$。$r$-body 量子化在 $n_f$ 层上的范数至多为 $\binom{n_f}{r}\|R_r\|$，故

\[
[D_4,N_F]=0,\qquad D_4P_0=0,\qquad
\boxed{\|D_4\Pi_{n_f}\|\le C\lambda^2 n_f(n_f+1)^2.}
\tag{47}
\]

取指定原生列及其伴随
$V_4=-(A_4+A_4^\dagger)/(8\Delta^2)=-4\mu(B_4+B_4^\dagger)$。
有 $[H_0,T_4]=-V_4$。完整二阶 BCH 组合为

\[
[V_4,T_4]+\tfrac12[[H_0,T_4],T_4]
=4\mu[B_4,B_4^\dagger]
=-\frac{14M(M+1)}{\tau\Delta^5}I+4\mu D_4.
\tag{48}
\]

因此非标量连接部分满足

\[
\boxed{
\|4\mu D_4\Pi_{\le K}\|
\le C\mu\lambda^2K(K+1)^2.
}
\tag{49}
\]

这里没有 $M$ 因子，也没有二阶真空法向列。负标量仅来自指定 $H_0+V_4$ 组合，尚未与完整 native 算子的其他共轭项合并，不宣称其在完整算符中已抵消。

在冻结系数的这一组合中，精确高阶余项可保留为

\[
e^{-T_4}(H_0+V_4)e^{T_4}
=H_0+\tfrac12[V_4,T_4]
+\int_0^1\frac{1-s^2}{2}
 e^{-sT_4}[[V_4,T_4],T_4]e^{sT_4}\,ds .
\tag{50}
\]

完整 native 的其他行还须逐行作同一共轭，本文不为它们补上未经证明的统一界。

中心方向则可以精确计算。因
$\partial_{c_e}\Delta=\sqrt{N/M}$ 且 $T_4\propto\Delta^{-3}$，

\[
\boxed{
U_4^{-1}p_{c_e}U_4
=p_{c_e}+\frac{3i}{\Delta}\sqrt{\frac NM}\,T_4.
}
\tag{51}
\]

导数与 $T_4$ 对易，没有高阶交换子余项。四 creator 列界给出
$\|T_4\Pi_{\le K}\|\le Cb_4(K+4)^2
\le C\lambda\sqrt M(K+4)^2$，所以

\[
\boxed{
\left\|\frac{3i}{\Delta}\sqrt{\frac NM}\,
T_4\Pi_{\le K}\right\|^2
\le C\mu\lambda^3(K+4)^4.
}
\tag{52}
\]

这是新增中心连接；原 dilation、半密度、sea connection 与重建 Gauss 行均保留。其低数层的 $K$ 也不能直接替换成“每模占据小”：BF-pair 的典型总占据为 $O(\lambda M)$，将这个大 $K$ 代入 (49)、(52) 尚不能闭合完整迭代。

## 实际低能接口

以上结果把“广延首修正”与“小密度修正”区分开来。式 (15)、(19) 给出实际相容幺正子空间的密度和尾；式 (32)、(33) 在真实 Yukawa 系数上展示指数小真空重叠与稳定高频间隔共存；式 (49)、(52) 给出一个指定 native 行的连接正规形预算。它们都没有要求全局幺正变换接近恒等。

对任意实际物理态 $f$，令 $g=U^*f$。完整电荷范数仍由 (23) 精确表示。要从 $q_{\rm original}=O(N^{-1})$ 推出 $g$ 集中于低激发层，仍须控制 (22) 的全部余项，并证明相应补空间 coercivity。不能从“$U\Pi$ 自身低占据”反推出任意实际低能态靠近 $U\Pi$；也不能忽略 (25)、(35) 所显示的连接项。

因此本批尚未得到实际态的完整修正法向谱带、未支付硬轴谱隙进入成本，也未达到 $o(N^{-1})$ 的总桥接预算。接下来需要的是在允许 $O(\lambda M)$ 总激发的子空间上控制连接项和所有 native 交叉项，而不是恢复一个全局小高斯修正假设。

本批只新增本文件，未使用外部文献、数值实验或其他研究单元。

## Fifty-ninth batch continuation

The fifty-ninth batch proves [full-Fock linear Wick bounds and a genuinely combined dressing](binary-extensive-dressing.md) at extensive occupation. Its new center-connection estimate has no independent multiplicity factor. The full-charge second-order central-jet cancellation does not cancel the fourth-order negative scalar above; the complete remainder, hard-axis entry and actual bridge remain open.
