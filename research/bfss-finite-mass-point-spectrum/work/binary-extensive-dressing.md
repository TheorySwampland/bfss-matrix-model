# 第 59 批：广延占据下的幺正修正接口

## 结论与适用范围

本批继续[第 58 批](binary-dressed-normal-band.md)，解决其中一个具体跨机制障碍：BF-pair 修正产生 $O(\lambda M)$ 总占据后，原四费米子连接界中的 $K^3,K^4$ 不能再作为小量使用。新增结果为

\[
\boxed{
\Gamma_1+\Gamma_2+\Gamma_3\le C\lambda^2N_F,
\qquad
\pm D_4\le C\lambda^2N_F
}
\tag{1}
\]

在整个快费米 Fock 空间上成立。没有固定占据截断，也不要求 $\lambda M$ 小。由此得到四费米子幺正 $U_4$ 的实际广延占据界和全空间中心连接界。进一步，真正的组合 $W=U_{\rm BF}U_4$ 满足

\[
\boxed{
W^*\mathcal NW\le C\mathcal N+C(\lambda+\lambda^2)M,
\qquad
\|(W^*\partial_{c_e}W)\Pi\|^2
\le C\mu(\lambda^2+\lambda^3).
}
\tag{2}
\]

第二个界没有独立的 $M$ 因子，是整个候选子空间上的新增中心连接界，而不是把 $K=O(\lambda M)$ 代入固定 $K$ 的估计。

另一个完成的接口来自同一完整电荷共轭。全部原生行的双奇偶性使压缩电荷成为外部记账参数的奇函数；在中心背景及全部允许慢一阶 jet 上，二阶 Gram 系数严格只有 canonical 慢电荷平方，三阶系数为零。这里的二阶抵消不取消第 58 批四费米子正规形中的四阶负标量。本文给出完整有限耦合 Duhamel 余项，未证明其秩一致预算。

本文仍以宏观硬轴间隔 $\Delta>0$ 为条件。[第 56 批](binary-quantile-observation.md)的已支付积分切口没有支付该硬轴条件。所构造子空间尚未被识别为完整物理 Hamiltonian 的统一低能谱带，也未证明实际低能态进入它。全部相对 $U(1)$、Gauss、原半密度和慢动量行均保留。

## 记号与原生来源

沿用

\[
N=m+\ell,\quad M=m\ell,\quad d_f=16M,\quad
\mu=\tau\Delta,\quad
\lambda=\frac{N}{\tau\Delta^3},\quad
\mathcal N=N_B+N_F,\quad H_0=\mu\mathcal N .
\tag{3}
\]

中心背景为 $b_e=bI_m\oplus dI_\ell$、$b_r=0$（$r\ne e$），$\Delta=b-d>0$。$\Pi=JJ^*$ 为固定 Gaussian–Slater frame 中的快真空投影；其值域包含整个允许慢 Clifford 模块。所有算子不等式均为该物理 frame 中的二次型不等式，并可逐纤维积分。有限快粒子、光滑紧支撑慢函数给出共同计算核。

第 58 批的实际 BF-pair 生成元记为

\[
S=A^\dagger-A,\qquad
A^\dagger=\sum_i a_i^\dagger T_i,\qquad
T_i=\sum_j\mathsf B_{ij}f_j^\dagger,\qquad
\|\mathsf B\|\le\beta\le C\sqrt\lambda,\qquad
U_{\rm BF}=e^S .
\tag{4}
\]

$\mathsf B$ 包含真实慢 Clifford 系数；这是算子范数界。$S$ 保持 $N_B-N_F$，所以其指数在每个数差扇区中有限维，随后取直和得到严格幺正。

四费米子生成元为

\[
\begin{aligned}
E_{r,q}&=p^\dagger(\gamma_r\otimes\Delta_q)h^\dagger,
& A_4&=\sum_{r\ne e,q}E_{r,q}^{\,2},\\
B&=\frac{A_4}{32\tau\Delta^3},
& T&=B-B^\dagger,\qquad U_4=e^T .
\end{aligned}
\tag{5}
\]

$\gamma_r=P_+\gamma^rP_-$；$p^\dagger,h^\dagger$ 是粒子和空穴产生算符。完整慢色基中的 $\Delta_q$ 包含左块、右块和相对中心 $\sqrt{N/M}I$。原慢动量的 sea pair-creation connection 为 $iE_{r,q}/(2\Delta)$，其实际四费米子列是 $-A_4\Pi/(8\Delta^2)$。因此 (5) 来自完整物理算子的原生行，不是另设的冻结 Yukawa 模型。

沿用第 58 批已得到的正交 exterior 归一化

\[
w=B\Omega=\sum_{|L|=4}w_Le_L,\qquad
b^2=\|w\|^2=\frac{7M(M+1)}{2\tau^2\Delta^6}
\le C\lambda^2M .
\tag{6}
\]

令 $c_I^\dagger$ 按递增指标排列，$c_I=(c_I^\dagger)^*$。正 Wick 项可以等价写成

\[
\Gamma_r=\sum_{|K|=4-r}F_K^*F_K,\qquad
F_K=\sum_{\substack{|I|=r\\I\cap K=\varnothing}}
\operatorname{sgn}(I,K)\,
\overline{w_{I\cup K}}\,c_I,\qquad r=1,2,3 .
\tag{7}
\]

没有额外 factorial。已接受的精确 Wick 恒等式为

\[
[B,B^\dagger]=-b^2I+D_4,\qquad
D_4=\Gamma_1-\Gamma_2+\Gamma_3,\qquad
[D_4,N_F]=0,\qquad D_4\Pi=0 .
\tag{8}
\]

## 全空间的线性 Wick 界

### 完整色收缩

慢色完备性给出

\[
\begin{aligned}
\sum_q(\Delta_q)_{ia,jb}(\Delta_q)_{kc,ld}
={}&\delta_{ab}\delta_{cd}\delta_{il}\delta_{jk}\\
&+\delta_{ij}\delta_{kl}\delta_{ad}\delta_{bc}.
\end{aligned}
\tag{9}
\]

被消去的恒等张量系数严格为
$-1/m-1/\ell+N/M=0$。因此保留相对 $U(1)$ 对本证明是必要的。

令 $P_\alpha,H_\beta$ 为 $m\times\ell$ 矩阵，矩阵元分别为相应 spin 的粒子、空穴产生算符。于是

\[
\begin{aligned}
A_4=\sum_{r,\alpha\beta\gamma\delta}
(\gamma_r)_{\alpha\beta}(\gamma_r)_{\gamma\delta}
\bigl[
&\operatorname{Tr}_m
(P_\alpha H_\beta^{\mathsf T}P_\gamma H_\delta^{\mathsf T})\\
+&\operatorname{Tr}_\ell
(P_\alpha^{\mathsf T}H_\beta P_\gamma^{\mathsf T}H_\delta)
\bigr].
\end{aligned}
\tag{10}
\]

矩阵乘积始终保持显示的费米次序，没有使用普通 trace 的循环性。spin 和 slot 的选择数与秩无关。

### 矩形 CAR 矩阵界

若 $C=(c_{ia})$ 为 $m\times\ell$ canonical annihilation 矩阵，则在整个费米 Fock 空间上

\[
\|C\|,\ \|C^{\mathsf T}\|,\
\|(c_{ia}^\dagger)\|,\
\|(c_{ia}^\dagger)^{\mathsf T}\|
\le\sqrt{2N}.
\tag{11}
\]

这里的范数同时包括矩形色空间与 Fock 空间；允许与其他费米自由度任意纠缠。

证明只需[已接受的单块色 Dirac 引理](binary-collective-band.md)，其式 (22)–(26) 给出
$\|\mathscr D_N\|^2\le2N$。增加辅助 Clifford 生成元以补齐一份 $\mathfrak{su}(N)$ adjoint Clifford，取

\[
t^x_{ia}=\frac{E_{ia}+E_{ai}}{\sqrt2},\qquad
t^y_{ia}=\frac{-i(E_{ia}-E_{ai})}{\sqrt2},\qquad
\theta^x_{ia}=\frac{c_{ia}+c_{ia}^\dagger}{\sqrt2},\qquad
\theta^y_{ia}=\frac{c_{ia}-c_{ia}^\dagger}{i\sqrt2}.
\tag{12}
\]

$\mathscr D_N=\sum_at_a\theta_a$ 的相应 off-block 恰为 entrywise creation 矩阵。翻转全部 $\theta^y$ 的符号得到 annihilation 矩阵，取另一 off-block 得到转置。辅助生成元在该压缩中消失。这只是原 CAR 算子范数的证明，不在物理态中增加自由度。

### 三种收缩

第 58 批的一体核界已给出

\[
\Gamma_1\le C\lambda^2N_F .
\tag{13}
\]

它来自残余色不变性和一体核的迹；无需对高粒子层乘额外组合数。

对 $\Gamma_3$，从 (10) 的 quartic trace 删除一个 slot，剩余项是三个矩形 annihilation 矩阵乘积的矩阵元。对每种乘积，(11) 给出

\[
\begin{aligned}
\sum_{i,a}\|(XYZ)_{ia}\psi\|^2
&\le\|X\|^2\|Y\|^2
       \sum_{j,a}\|Z_{ja}\psi\|^2\\
&\le CN^2\langle\psi,N_F\psi\rangle .
\end{aligned}
\tag{14}
\]

将固定个数的 spin 和 slot 选择作 Cauchy–Schwarz，并乘回 $(32\tau\Delta^3)^{-2}$，得到
$\Gamma_3\le C\lambda^2N_F$。

对 $\Gamma_2$，考虑一个代表性的有序 trace
$\sum_{ijab}P_{ia}H_{ja}R_{jb}S_{ib}$。删除两个相对 slot，留下直接的 two-annihilator 数组。其平方和至多为

\[
N_F(N_F-1)\le d_fN_F=16M N_F\le CN^2N_F .
\tag{15}
\]

删除两个相邻 slot，则留下例如
$\delta_{bc}\sum_aP_{ia}H_{ja}$。对被删除的自由指标求和只产生 $\ell$；随后

\[
\begin{aligned}
\ell\sum_{ij}\left\|\sum_aP_{ia}H_{ja}\psi\right\|^2
&\le\ell\|P\|^2\sum_{ja}\|H_{ja}\psi\|^2\\
&\le CN^2\langle\psi,N_F\psi\rangle .
\end{aligned}
\tag{16}
\]

其他相邻情形交换行列，给出 $m$。两种 trace、所有 slot 选择和 spin 求和仍只增加绝对常数。乘回同一归一化后，
$\Gamma_2\le C\lambda^2N_F$。这穷尽 (7) 的收缩，因而证明 (1)。

特别地，四费米子二阶正规形中的非标量部分现在满足真正的全空间相对界

\[
\boxed{\ \pm4\mu D_4\le C\lambda^2H_0.\ }
\tag{17}
\]

它适用于 $N_F\asymp\lambda M$，没有固定 $K$ 的多项式损失。

## 四费米子幺正的广延占据

令 $\Pi_n=1_{\{N_F=n\}}$，$F_n=\|B\Pi_n\|^2$，并在 $n<0$ 时置 $F_n=0$。由 (8)、(1)，

\[
F_n\le F_{n-4}+b^2+a n,\qquad a=C\lambda^2 .
\tag{18}
\]

迭代并使用 $N_F\le d_f=16M$，得到

\[
\begin{aligned}
F_n&\le Cb^2(n+1)+Ca n(n+1)
\le C\lambda^2M(n+1),\\
B^\dagger B&\le C\lambda^2M(N_F+1),\qquad
BB^\dagger\le C\lambda^2M N_F,\\
T^*T&\le C\lambda^2M(N_F+1).
\end{aligned}
\tag{19}
\]

第二行的 $BB^\dagger$ 在 $n<4$ 层为零；在其他层使用 $F_{n-4}$，因此没有独立的常数项。

对任意归一化态 $\psi$，令
$n(t)=\langle e^{tT}\psi,N_Fe^{tT}\psi\rangle$。因为
$[N_F,T]=4(B+B^\dagger)$，

\[
|n'(t)|\le8\|B^\dagger e^{tT}\psi\|
\le C\lambda\sqrt M\,\sqrt{n(t)} .
\tag{20}
\]

以正则化 $\sqrt{n+\delta}$ 并令 $\delta\downarrow0$，得

\[
\sqrt{n(t)}
\le\sqrt{n(0)}+C\lambda\sqrt M\,|t|,
\qquad
U_4^*N_FU_4\le2N_F+C\lambda^2M .
\tag{21}
\]

这是真正的有限费米幺正演化界。它没有假定总修正范数小。

真空列还给出实际广延占据的大小。此时 $n(0)=n'(0)=0$，而

\[
n''(t)=8b^2-8\langle D_4\rangle_{e^{tT}\Omega},
\qquad
|n''(t)-8b^2|\le8a\,n(t).
\tag{22}
\]

Volterra 比较先给出
$n(t)\le(b^2/a)(\cosh(\sqrt{8a}|t|)-1)$。代回 (22) 并积分两次，在 $|t|\le1$、$\lambda$ 足够小时，

\[
n(t)=4b^2t^2+O(\lambda^2b^2t^4).
\tag{23}
\]

特别地，在平衡分块 $M\asymp N^2$ 中，
$\langle N_F\rangle_{U_4\Pi u}\asymp\lambda^2M$，对全部归一化慢态 $u$ 一致。所构造子空间确实可能具有广延总占据；(1)、(19) 仍适用。

## 新增中心连接

写 $\kappa_c=\sqrt{N/M}$。沿相对中心有
$\partial_{c_e}\Delta=\kappa_c$，且固定 frame 中 $T\propto\Delta^{-3}$。因此

\[
U_4^*p_{c_e}U_4=p_{c_e}+K_4,\qquad
K_4=\frac{3i\kappa_c}{\Delta}T,\qquad
\boxed{\ K_4^2\le C\mu\lambda^3(N_F+1).\ }
\tag{24}
\]

前一个恒等式没有高阶交换子余项；后一个界由 (19) 得到。故新增连接的平方仅有相对 $H_0$ 的 $C\lambda^3$ 系数，以及不带 $M$ 的 $C\mu\lambda^3$ 常数。

若 $D_c^{U_4}$ 表示同一共轭下原中心行，包含原 dilation、半密度和 sea connection，则对任意 $\eta>0$，

\[
2|\operatorname{Re}\langle D_c^{U_4}\psi,K_4\psi\rangle|
\le\eta\|D_c^{U_4}\psi\|^2+
C\eta^{-1}\mu\lambda^3
\langle\psi,(N_F+1)\psi\rangle .
\tag{25}
\]

这是范数平方中的逐点 Cauchy–Schwarz，没有把慢导数移过变系数，也没有删去原中心行。其他方向仍须作完整共轭。

## 真正组合后的接口

现在明确取次序

\[
W=U_{\rm BF}U_4,\qquad P_W=W\Pi W^* .
\tag{26}
\]

这是同一物理 Fock 丛上的幺正组合。两个生成元均为残余 Gauss 不变量，并保留相对 $U(1)$；全部十六电荷使用同一个 $W$。

首先，对任意态的 BF 演化，由 (4)，

\[
\sum_i\|T_i\psi\|^2
\le\beta^2(d_f\|\psi\|^2-\langle N_F\rangle_\psi),
\qquad
\left|\frac d{dt}\langle\mathcal N\rangle_{e^{tS}\psi}\right|
\le4\beta\sqrt{d_f}\,
       \sqrt{\langle\mathcal N\rangle_{e^{tS}\psi}} .
\tag{27}
\]

因此
$\sqrt{\langle\mathcal N\rangle_{e^{tS}\psi}}
\le\sqrt{\langle\mathcal N\rangle_\psi}
+2\beta\sqrt{d_f}|t|$。$U_4$ 保持 $N_B$；结合 (21)，得到 (2) 的占据界，并且

\[
\boxed{\ \|\mathcal N^{1/2}W\Pi\|^2\le C\lambda M
\quad(0<\lambda\le1).\ }
\tag{28}
\]

其次，在中心方向，固定 dilation 与 sea frame 中
$S\propto\Delta^{-3/2}$、$T\propto\Delta^{-3}$，所以

\[
W^*\partial_{c_e}W
=-\frac{\kappa_c}{\Delta}
\left(\frac32U_4^*SU_4+3T\right).
\tag{29}
\]

作用于 $\Pi$ 时，两个向量恰好正交。事实上 $U_4\Pi$ 仍在玻色真空中，故
$SU_4\Pi=A^\dagger U_4\Pi$ 恰有一个玻色子；$U_4^*$ 不改变玻色数。另一方面 $T\Pi$ 恰有四个费米子和零个玻色子。于是

\[
\begin{aligned}
\|(W^*\partial_{c_e}W)\Pi u\|^2
=\frac{\kappa_c^2}{\Delta^2}\left(
\frac94\|SU_4\Pi u\|^2+9b^2\|u\|^2\right),\\
\|SU_4\Pi u\|^2
=\sum_i\|T_iU_4\Pi u\|^2
\le\beta^2d_f\|u\|^2 .
\end{aligned}
\tag{30}
\]

这证明 (2) 的连接界，并且
$\Pi W^*(\partial_{c_e}W)\Pi=0$。所估计的是相对于既有物理 frame 的新增连接；原 frame 的 dilation、半密度、sea 和 Gauss 项仍须与它合并。对原中心行的交叉可用与 (25) 相同的范数不等式处理。

(30) 直接作用于整个候选子空间；其真实总占据可达 $O(\lambda M)$，却没有由该总占据引入额外 $M$。它只证明一个跨机制接口，不意味着两种正规形的全部消去已自动兼容。自然物理尺度 $\Delta\asymp A N^{1/3}$、固定 $\tau$ 上，$\mu\lambda^2\asymp A^{-5}N^{1/3}$，$\mu\lambda^3\asymp A^{-8}N^{1/3}$。这些预算仍远大于 $N^{-1}$。

## 完整电荷中的二阶抵消

### 外部参数与双奇偶性

为避免与慢微分交换变系数，在指定中心 $b_0$ 固定常数
$\mu_0=\tau\Delta_0$，以下 $\mathcal Q_\alpha$ 均为实际电荷除以 $\sqrt{\mu_0}$。使用第 58 批同一完整分解

\[
\mathcal Q_\alpha(t)=E_\alpha+tV_{1,\alpha}+t^2W_{2,\alpha},
\qquad U_t=e^{tS}.
\tag{31}
\]

$t$ 是外部常数，$t=1$ 为实际完整电荷。依赖慢坐标的 $\varepsilon=(\tau\Delta^3)^{-1/2}$ 始终留在 $V_1,W_2,S$ 内。

设 $P_B=(-1)^{N_B}$、$P_F=(-1)^{N_F}$。完整原生行具有下表的双奇偶性。

| 原生行 | $(P_B,P_F)$ |
| :--- | :--- |
| $E_\alpha$：线性 $z,p_z$ 与重构线性动量，乘快 Clifford | $(-,-)$ |
| canonical 慢电荷、原 Gaussian 与 Slater connection | $(+,+)$ |
| $\theta_s[z,z]$、spin Gauss、无 $z$ 的半密度及排序项 | $(+,+)$ |
| $-\theta_fK_e^{-1}\sum_r\operatorname{ad}_{z_r}p_{b_r}$ 及其原 connection、半密度、排序后继项 | $(-,-)$ |
| BF-pair 生成元 $S$ | $(-,-)$ |

Gaussian dilation 与 Slater frame 的生成元均为二次式，保持两个奇偶。奇偶也保持残余 Gauss 空间。故
$E_\alpha,W_{2,\alpha},S$ 为 $(-,-)$，$V_{1,\alpha}$ 为 $(+,+)$，没有删除相对中心或重构动量行。

### 有限耦合恒等式

记 $\operatorname{ad}_S X=[X,S]$，置

\[
D_{1,\alpha}=V_{1,\alpha}+[E_\alpha,S],\qquad
C_{2,\alpha}=W_{2,\alpha}+[V_{1,\alpha},S]
+\tfrac12[[E_\alpha,S],S].
\tag{32}
\]

分别对 $E,tV_1,t^2W_2$ 使用 Duhamel 公式，得到严格恒等式

\[
U_t^*\mathcal Q_\alpha(t)U_t
=E_\alpha+tD_{1,\alpha}+t^2C_{2,\alpha}
+\mathcal R_\alpha(t),
\tag{33}
\]

其中全部余项为

\[
\boxed{
\begin{aligned}
\mathcal R_\alpha(t)=t^3\int_0^1e^{-stS}
\bigl[
&\tfrac12(1-s)^2\operatorname{ad}_S^3E_\alpha\\
&+(1-s)\operatorname{ad}_S^2V_{1,\alpha}
+\operatorname{ad}_S W_{2,\alpha}
\bigr]e^{stS}\,ds .
\end{aligned}
}
\tag{34}
\]

对于任何一阶慢微分行 $D=\sum_hd_hp_h+d_0$，这里始终使用

\[
[D,S]=\sum_h[d_h,S]p_h
-i\sum_hd_h\partial_hS+[d_0,S],\qquad
\partial_hS=(\partial_h\varepsilon)S_1+
\varepsilon\partial_hS_1 .
\tag{35}
\]

所以 (34) 保留全部 $\partial_h\varepsilon$、慢动量和 connection 交叉。它不是只含冻结乘法系数的 BCH 级数。

由奇偶性，$C_{2,\alpha}$ 为 $(-,-)$，故

\[
\boxed{\ \Pi C_{2,\alpha}\Pi=0.\ }
\tag{36}
\]

这是整个慢 Clifford 空间上的算子恒等式。更强地，取 $G=P_B$，则
$G\mathcal Q_\alpha(t)G=-\mathcal Q_\alpha(-t)$、
$GU_tG=U_{-t}$，从而
$\Pi U_t^*\mathcal Q_\alpha(t)U_t\Pi$ 为 $t$ 的奇函数。所有偶数阶压缩电荷均为零。

### 中心一阶 jet 的完整 Gram

第 58 批的共同一阶 jet 给出，在中心点对全部允许慢值与慢一阶导数，

\[
E_\alpha J=0,\qquad
D_{1,\alpha}J=JS_\alpha .
\tag{37}
\]

$S_\alpha$ 是保留相对中心的 canonical 慢电荷，包含 (31) 的固定归一化。使用的实正交 spinor 基由 $\gamma^u$ 的八个正、八个负本征向量组成，$u\perp e$；故中心归一化 $E_\alpha^2=\mathcal N$。共同首阶列来自实际 closure
$Y=-H_1\Pi/2$、$E_\alpha Y=-P_2V_\alpha\Pi$，不是把一般 selected 化学势项删去。本文不把 (37) 延伸为非中心邻域的共同核结论。

完整二阶法向列还可写成

\[
C_{2,\alpha}J
=W_{2,\alpha}J+V_{1,\alpha}SJ
-SJS_\alpha+\tfrac12E_\alpha S^2J .
\tag{38}
\]

这里 $V_{1,\alpha}SJ$ 中的慢导数实际作用于 $S$。

令
$P_{++}=(1+P_B)(1+P_F)/4$、
$P_{--}=(1-P_B)(1-P_F)/4$，并定义

\[
b_\alpha(t)=J^*\mathcal R_\alpha(t)J,\qquad
c_\alpha(t)=P_{--}\mathcal R_\alpha(t)J,\qquad
d_\alpha(t)=(P_{++}-\Pi)\mathcal R_\alpha(t)J .
\tag{39}
\]

记 $\mathfrak g_t[u](b_0)$ 为完整物理电荷在 $U_tJu$ 上的中心点 Gram 密度，包括 $u$ 的全部慢一阶 jet。三个输出空间正交，因此

\[
\boxed{
\begin{aligned}
\mathfrak g_t[u](b_0)=\frac{\mu_0}{16}\sum_\alpha\bigl(
&\|(tS_\alpha+b_\alpha(t))u\|^2\\
+&\|(t^2C_{2,\alpha}J+c_\alpha(t))u\|^2\\
+&\|d_\alpha(t)u\|^2\bigr).
\end{aligned}
}
\tag{40}
\]

所有范数均在中心快纤维上取值。(40) 是中心密度恒等式，不直接替代非中心慢邻域中的积分能量。

$b_\alpha,d_\alpha$ 为从 $t^3$ 开始的奇函数；$c_\alpha$ 为从 $t^4$ 开始的偶函数。因此二阶 Gram 系数恰为
$\mu_0\sum_\alpha\|S_\alpha u\|^2/16$，没有额外广延静态标量，三阶系数为零。四阶仍包含

\[
\frac{\mu_0}{16}\sum_\alpha
\left(
\|C_{2,\alpha}Ju\|^2+
2\operatorname{Re}\langle
S_\alpha u,J^*D_{3,\alpha}Ju\rangle
\right),
\quad
D_{3,\alpha}=[W_{2,\alpha},S]
+\tfrac12\operatorname{ad}_S^2V_{1,\alpha}
+\tfrac16\operatorname{ad}_S^3E_\alpha .
\tag{41}
\]

尚未证明该四阶组合抵消。

在有限耦合 $t=1$，令

\[
\mathcal E_R[u]=\frac{\mu_0}{16}\sum_\alpha
\|\mathcal R_\alpha(1)Ju\|^2,\qquad
g_{\rm lead}[u]=\frac{\mu_0}{16}\sum_\alpha
\bigl(\|S_\alpha u\|^2+\|C_{2,\alpha}Ju\|^2\bigr).
\]

由 (33) 及首两列的正交性，

\[
|\mathfrak g_1[u](b_0)-g_{\rm lead}[u]|
\le2\sqrt{g_{\rm lead}[u]\mathcal E_R[u]}+\mathcal E_R[u].
\tag{42}
\]

这明确指定了尚未闭合的实际量；不能将 $\mathcal E_R$ 设为零或仅凭 $\lambda\ll1$ 视为质量尺度小量。

## 保留的四阶标量与完整余项

对于指定原生列及其伴随
$V_4=-4\mu(B+B^\dagger)$，第 58 批精确恒等式仍为

\[
\begin{aligned}
U_4^*(H_0+V_4)U_4
={}&H_0-\frac{14M(M+1)}{\tau\Delta^5}I
+4\mu D_4+\mathcal R_4,\\
\mathcal R_4
={}&\int_0^1\frac{1-s^2}{2}
e^{-sT}[[V_4,T],T]e^{sT}\,ds .
\end{aligned}
\tag{43}
\]

(17) 控制了显示的非标量二阶项；没有丢弃负标量和 $\mathcal R_4$。$T$ 是 $\varepsilon^2$ 阶，而 BF 生成元 $S$ 是 $\varepsilon$ 阶。因此 (40) 的二阶标量抵消不涉及 (43) 的 $\varepsilon^4$ 标量。后者必须与同阶的全部原生项和 (41) 一起计算。

组合 (26) 对完整电荷给出的精确接口是

\[
\boxed{
W^*\mathcal Q_\alpha(1)W
=U_4^*
\bigl(E_\alpha+D_{1,\alpha}+C_{2,\alpha}
+\mathcal R_\alpha(1)\bigr)U_4 .
}
\tag{44}
\]

右侧所有慢微分继续作用于 $U_4$。这保留了 BF、四费米子、原 sea 及 Gauss 的全部交叉；不把两项分别证明的消去直接相加。若单独对完整 Hamiltonian 使用 (43)，其余原生行还必须整体保留为 $U_4^*H_{\rm rest}U_4$。同样没有得到补空间谱隙。

BF 幺正还具有任意固定阶数的全占据矩界。由
$\|P_{n+2}A^\dagger P_n\|\le h\sqrt{n+1}$、
$h=\beta\sqrt{d_f}$，对
$F_r(t)=\langle(\mathcal N+2)^r\rangle_{e^{tS}\psi}$
分层求导与 Cauchy–Schwarz 给出
$|F_r'|\le C_rhF_r^{1-1/(2r)}$。因此

\[
\|(\mathcal N+2)^{r/2}e^{tS}P_{\le K}\|^2
\le C_r(K+1+\lambda M t^2)^r,\qquad |t|\le1 .
\tag{45}
\]

这允许 $K\asymp\lambda M$，可保证固定阶余项的定义与矩控制；它不把一般高次 $(\lambda M)^r$ 自动变为秩线性预算。(1) 的改进依赖实际色 trace 的收缩结构，不能由 (45) 替代。

## 实际低能接口仍需完成的部分

本批完成了三个明确接口：四费米子 Wick 项的全空间线性相对界；真正组合 $W$ 后的广延占据和无额外 $M$ 的新增中心连接界；同一完整电荷在中心一阶 jet 上的二阶标量抵消及有限耦合余项。它们均保留完整物理来源，没有独立 child-singlet 假设。

对任意实际态 $f$，仍只能先置 $g=W^*f$，用 (44) 保持所有电荷范数。要从实际小能量推出 $g$ 靠近裸真空或适当低占据子空间，还缺少完整余项的秩一致界、非中心方向与原连接的合并，以及相应补空间 coercivity。还须支付宏观硬轴进入成本，并将全部连接和 cutoff 误差降至质量尺度。当前没有 $o(N^{-1})$ 的总预算，也没有由此得到正本征值或有限质量原子。

本批只新增本文件。推导使用第 58 批接受的算子定义、Wick 恒等式与单块色 Dirac 引理；未重审旧证明，未使用外部文献、数值实验或其他研究单元。

## Sixtieth-batch continuation

The [sixtieth-batch complete matching](binary-combined-charge-remainder.md) identifies the fourth-order negative scalar with a removed positive charge-column component. The remaining orthogonal column and slow/third-order cross term stay. The specified native combination has an all-order full-Fock bound, and a genuine noncentral tube has an integrated charge comparison. The other complete native terms, connections and hard-axis entry remain unproved.
