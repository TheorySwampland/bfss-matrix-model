# 第 63 批：普通电荷图与实际振幅截断

## 结论与边界

本批从[第 62 批的完整物理平方](binary-native-clifford-return.md)继续，完成两个保留 supersymmetric 零点相消的接口。

首先，将已有实际湮灭算符分解迁移到当前三角 $FW$ frame，得到不预设快占据的普通电荷图界：

\[
\boxed{
\mu_0\langle g,\mathcal Ng\rangle
\le Cq_\tau[FWg]
+C\mu_0(\lambda_0+\eta_*^2)M\|g\|^2 .
}
\tag{1}
\]

它无需法向振幅条件。由此，组合 $W$ 的实际慢导数连接可以用完整原始电荷图控制，其广延区预算为
$C\lambda_0^2q_\tau+C\mu_0\lambda_0^3M$，并明确保留非广延区的 $\mu_0\lambda_0^2$ 真空常数。

其次，对明确的实际试探列
$\psi=F e^Se^T(\Omega_B\otimes v)$，证明自然矩阵振幅尺度上的指数尾。$S$ 在快位置表示中是一阶对称双曲生成元，其矩阵算子范数传播速度为 $C\sqrt{\lambda N}$。这将原 Gaussian 的矩阵尾传到实际 $FW$ 物理态，允许 $e^S$ 产生 $O(\lambda M)$ 个广延激发。

实际振幅 cutoff 的完整十六电荷 IMS 费用因此为
$C\mu_0N^{-1}e^{-cN}$。对这族已明确的试探列，振幅进入成本已支付；硬轴进入仍未支付。本文不证明任意低能物理态或任意既有截口平均态属于这族试探列，也不由占据均值推断矩阵振幅支撑。

所有全电荷、慢 Clifford、Gauss 重构和 Duhamel 项均使用同一个 $FW$。本批没有将正动能 $\mathcal K_0$ 换成小总能量，也没有把自然尺度上的 $\mu\lambda^3M$ 误差称作质量尺度小量。

## 物理图与尺度

令

\[
N=m+\ell,\quad M=m\ell,\quad
\mu(b)=\tau\Delta(b),\quad
\lambda(b)=\frac{N}{\tau\Delta(b)^3},\quad
\mathcal N=N_B+N_F .
\tag{2}
\]

在慢分离环带和固定小算子管域内工作：

\[
\begin{gathered}
\Delta_0\le\Delta(b)\le2\Delta_0,\qquad
\mu_0=\tau\Delta_0,\qquad
\lambda_0=\frac{N}{\tau\Delta_0^3}\le\lambda_*,\\
\eta(b)=
\left\|\frac{L_e}{\Delta}-I\right\|
+\sum_{r\ne e}\left\|\frac{L_r}{\Delta}\right\|
\le\eta_*,\qquad \eta_*\le\eta_0 .
\end{gathered}
\tag{3}
\]

$\eta_0,\lambda_*$ 为充分小的固定常数。该管域保留正的硬轴间隔、固定小的横向中心角及 child 算子管域；常数选得足够小时，它处于下面引用的实际湮灭算符分解的慢管域内。

沿用第 61、62 批明确选择的三角延拓

\[
F=F_BF_F,\qquad
W=e^{S^c(\Delta)}e^{T^c(\Delta)},\qquad
U=FW,\qquad \psi=Ug .
\tag{4}
\]

$W$ 只通过轴相对中心坐标依赖慢变量。完整物理电荷图为

\[
q_\tau[\psi]
=\frac1{16}\sum_{\alpha=1}^{16}
\|Q_{\tau,\alpha}\psi\|^2 .
\tag{5}
\]

题面 canonical 算符对应 $\tau=1$。一般 $\tau>0$ 只用于显示尺度，由 $Y=\tau^{1/3}X$ 的标准 dilation 恢复。先在慢管域内的共同物理核上推导，再按显示的正形式界闭包延拓。慢局部化的费用不包含在这些条件性估计中。

## 保留快零点的普通图

### 已有物理输入

使用[实际背景子空间](binary-background-band.md#absolute-width-complement)式 (56) 及 (57)–(59)，在施加任何裸真空补空间条件之前，得到

\[
\boxed{
\langle\psi,(H_B^{\rm pr}+H_F)\psi\rangle
\le Cq_\tau[\psi]
+C\mu_0\lambda_0M\|\psi\|^2 .
}
\tag{6}
\]

$H_B^{\rm pr}$ 是实际 principal Gaussian 的正玻色激发算符，$H_F$ 是实际 gapped sea 的正费米激发算符。两者的单粒子频率均与 $\mu_0$ 可比。

所用分解将原快势与完整重构动量共同配方，包含
$\mathsf A p_z+\mathsf Bp_{b_\perp}-\mathcal J_b$，
其中 $\mathcal J_b=K_e^{-1}G_{\rm off}^{\rm spin}$。child 曲率项由完整慢 Hamiltonian 吸收。完整慢 Hamiltonian 在整个慢 Clifford 模块上是十六条 canonical 慢电荷平方的平均，故非负；这里不另加 child-singlet 条件。

因此 (6) 的标量损失为
$CNM/\Delta_0^2=C\mu_0\lambda_0M$，没有未抵消的 $\mu_0M$ 快零点项。原稿的更强条件 $\Delta_0^3\gtrsim NM$ 属于裸二次真空补空间谱隙，不是 (6) 的前提。式 (6) 只要求 (3) 以及足够小的 $\lambda_0$，并允许任意快振幅、快占据和慢动量。

在一般 $\tau$ 下，child 曲率吸收系数为
$C\ell/(\tau\Delta_0^3)$、$Cm/(\tau\Delta_0^3)$。
它们与局部 child Yukawa 范数相乘后，附加误差仍是 $CNM/\Delta_0^2$。本批直接使用这一已接受的物理接口，不重新审计其湮灭分解。

### 迁移到三角 frame

令 $b_{\rm pr},c_{\rm pr}$ 为 (6) 中的玻色、费米 annihilator。当前 selected 三角 Gaussian 与 principal Gaussian 的精度都满足
$R/\mu=I+O(\eta)$，其相位也有同一固定管域内的解析控制。两组 annihilator 因而满足数值 Bogoliubov 关系

\[
\begin{aligned}
b_{\rm sel}&=A b_{\rm pr}+C b_{\rm pr}^\dagger,
&\|A\|&\le C_0,&\|C\|&\le C_0\eta,\\
c_{\rm sel}&=D c_{\rm pr}+E c_{\rm pr}^\dagger,
&\|D\|&\le C_0,&\|E\|&\le C_0\eta .
\end{aligned}
\tag{7}
\]

第二行使用两份 gapped sea projector 到共同中心值的算子范数距离均为 $O(\eta)$。不要求其多体真空重叠接近一。

对 (7) 逐行求平方和，CCR/CAR 给出

\[
\boxed{
\mu_0F\mathcal NF^*
\le C(H_B^{\rm pr}+H_F)+C\mu_0\eta(b)^2M I .
}
\tag{8}
\]

例如玻色 creation 项由
$\|C\|^2(N_B^{\rm pr}+d_f)$ 控制，其中 $d_f=16M$；费米 creation 项由
$\|E\|^2(d_f-N_F^{\rm pr})$ 控制。因此常数项只有一个 $M$，并有 $\eta^2$ 因子。这是全 Fock 二次型界，允许与慢 Clifford 任意纠缠。

第 59 批的数界对正、负演化时间均成立，故组合的逆向数界同样是

\[
W\mathcal NW^*\le C\mathcal N+C\lambda(b)M I .
\tag{9}
\]

把 (9) 用于 $Wg=F^*\psi$，再代入 (8)、(6)，即得 (1)。这一步始终使用实际态 $\psi=FWg$ 的完整普通电荷图，没有以慢动量、单个 selected 电荷或裸快 Hamiltonian 代替它。

## 组合慢导数的电荷相对界

当前延拓的精确导数为

\[
W^*\partial_{c_e}W
=-\frac{\kappa_c}{\Delta}
\left(\frac32U_4^*SU_4+3T\right),
\qquad
\kappa_c=\sqrt{\frac NM},
\tag{10}
\]

其他慢方向导数为零。第 61 批已证明

\[
\begin{aligned}
\mathfrak B_W[g]
&:=\int\sum_h\|W^*\partial_hWg_b\|^2\,db\\
&\le C\int\mu\left[
\lambda^2\langle g_b,(N_B+1)g_b\rangle
+\lambda^3\langle g_b,(N_F+1)g_b\rangle
\right]\,db .
\end{aligned}
\tag{11}
\]

利用环带上的尺度可比性及 (1)，得到本批新增的普通图界

\[
\boxed{
\begin{aligned}
\mathfrak B_W[g]\le{}&
C\lambda_0^2q_\tau[FWg]\\
&+C\mu_0\left[
\lambda_0^2+
(\lambda_0^3+\lambda_0^2\eta_*^2)M
\right]\|g\|^2 .
\end{aligned}
}
\tag{12}
\]

若 $\eta_*^2\lesssim\lambda_0$，误差为
$C\mu_0(\lambda_0^2+\lambda_0^3M)$。
只有在广延区 $\lambda_0M\ge1$，才可进一步写成

\[
\mathfrak B_W[g]
\le C\lambda_0^2q_\tau[FWg]
+C\mu_0\lambda_0^3M\|g\|^2 .
\tag{13}
\]

没有该广延条件时，$\mu_0\lambda_0^2$ 真空常数必须保留。

这一轴连接也直接是完整电荷中的可控列，而非尚待慢 Clifford 收缩的方向平方和。对每个 selected spinor $v$，同步共轭后的轴系数
$\widetilde a_{v,c_e}=U^*a_{v,c_e}U$
仍满足 $\widetilde a_{v,c_e}^{\,2}=1/2$。由于 (10) 是唯一非零慢导数，且重构动量没有轴慢列，
\[
\left\|\widetilde a_{v,c_e}
\bigl(-iW^*\partial_{c_e}W\bigr)g\right\|^2
=\frac12\mathfrak B_W[g].
\]
这里不需要把 $\widetilde a_{v,c_e}$ 与导数生成元交换。全部十六电荷使用同一个 $U$。

这里控制的是完整组合的慢导数，BF 轴项是其主项。原 frame 连接的 BF 共轭差仍精确保留为

\[
e^{-S}\Gamma_he^S-\Gamma_h
=\int_0^1e^{-sS}[\Gamma_h,S]e^{sS}\,ds ,
\tag{14}
\]

以及它在 $U_4$ 下的同步共轭。式 (12) 不声称已经给出 (14) 全部列的普通图界；第 62 批的完整 kinetic 恒等式与直接 $U_4$ sea 收缩界继续按其原范围使用。

## BF 演化的矩阵振幅传播

### 真实位置生成元

在中心参考快位置 $x$ 中，
$a_i=(x_i+\partial_{x_i})/\sqrt2$、
$a_i^\dagger=(x_i-\partial_{x_i})/\sqrt2$。
将实际 BF 生成元写成

\[
\begin{aligned}
S&=A^\dagger-A,\qquad A^\dagger=\sum_i a_i^\dagger T_i,\\
S&=-\sum_iV_i\partial_{x_i}
+\frac1{\sqrt2}\sum_ix_i(T_i-T_i^\dagger),\qquad
V_i=\frac{T_i+T_i^\dagger}{\sqrt2}=V_i^\dagger .
\end{aligned}
\tag{15}
\]

$T_i$ 含实际快、慢 Clifford 双线性系数。最后一项是反自伴乘法，不进入与标量 cutoff 的交换子。

把 $x$ 识别为八个复矩形矩阵 $X_r$，设

\[
\zeta_x=\left(\sum_{r\ne e}\|X_r\|_{\rm op}^2\right)^{1/2}.
\tag{16}
\]

在几乎处处的可微点，算子范数的梯度为最大奇异值方向的秩一矩阵，故其 nuclear norm 满足

\[
\left(\sum_r\|\nabla_r\zeta_x\|_*^2\right)^{1/2}\le C .
\tag{17}
\]

实坐标到复矩阵的固定归一化只改变绝对常数。

### 实际色映射的速度界

对于方向矩阵 $Z_r$，mixed-Yukawa 的慢到快一粒子映射由
$A\mapsto AZ_r$、$D\mapsto Z_rD$ 以及固定 gamma 矩阵和正交投影组成。两个矩形乘法映射的 trace norm 分别为
$m\|Z_r\|_*$、$\ell\|Z_r\|_*$。
限制到 traceless 块和实际相对中心组成的慢色空间不会增加 trace norm；相对 $U(1)$ 没有被删去。

快、慢 Clifford 双线性算子的范数至多为该一粒子映射 trace norm 的固定倍数。乘回实际 BF 系数
$\varepsilon=(\tau\Delta^3)^{-1/2}$，并用 (17)，得到

\[
\boxed{
\left\|\sum_iV_i\partial_i\zeta_x\right\|
\le C\varepsilon N
=C\sqrt{\lambda N}
=:v(b).
}
\tag{18}
\]

这个速度是在整个慢、快 Clifford 模块上的界，不需要费米占据截断。若改用全部系数的 Hilbert–Schmidt 范数，会失去这里的矩阵振幅尺度。

令 $h_t=e^{tS}h$，取递增平滑函数 $\rho$ 及移动 cutoff
$\rho_t(x)=\rho(\zeta_x-R-vt)$。
由 (15)、(18)，

\[
\frac d{dt}\langle h_t,\rho_t h_t\rangle
=\langle h_t,(\partial_t\rho_t+[\rho_t,S])h_t\rangle
\le0 .
\tag{19}
\]

Lipschitz 逼近后得到有限传播形式

\[
\boxed{
\|\mathbf1_{\{\zeta_x>R+v(b)\}}e^Sh\|
\le\|\mathbf1_{\{\zeta_x>R\}}h\| .
}
\tag{20}
\]

该式对任意允许的 fermion 输入及任意原始位置尾成立。反自伴线性乘法项没有造成额外增长；$e^S$ 的幺正性与其先前按数差扇区定义的实现一致。

## 实际修正试探列的指数尾

本节限定一个明确输入族：

\[
g_0(b,x)=\Omega_B(x)\otimes v_b,\qquad
\int\|v_b\|^2\,db=1,\qquad
\psi=F e^Se^Tg_0 .
\tag{21}
\]

$v_b$ 可以是任意快、慢费米向量及其纠缠；特别包括原快费米真空乘慢态的 dressed column。它须满足原物理等变性、慢管域支撑和相应电荷图域条件。$e^T$ 只作用于费米空间，所以不改变初始 Gaussian 位置密度。

对八个 Gaussian 矩形矩阵，分别对左右单位球取固定精度网，并使用每个矩阵元配对的标量 Gaussian 尾，得到

\[
\mathbb P_{\Omega_B}(\zeta_x>r)
\le C\exp(C_0N-c_0r^2).
\tag{22}
\]

网的对数大小为 $O(m+\ell)=O(N)$；这里没有以实快坐标总数 $O(M)$ 代替矩阵算子范数的有效网大小。

三角 Gaussian frame 满足
$(F_Bh)(z)=\det(L)^{1/2}e^{iz^{\mathsf T}Pz/2}h(Lz)$，
$L=R^{1/2}$。第 61 批的有界左、右乘 projective-word 展开给出

\[
\zeta(L^{-1}x)\le C\mu^{-1/2}\zeta_x .
\tag{23}
\]

它是矩阵算子范数空间上的界；单纯的快坐标 Euclidean 算子范数界不够替代此处。

选择充分大的固定 $D$，并将 $\lambda_*$ 减小到
$D^2\lambda_*\le\delta_0^2$。令

\[
R_{\rm amp}(b)=D\sqrt{\frac N{\mu(b)}},
\qquad
\delta(b)=\frac{R_{\rm amp}(b)}{\Delta(b)}
=D\sqrt{\lambda(b)}\le\delta_0 .
\tag{24}
\]

由 (18)，参考空间的传播距离至多为
$C\sqrt{\lambda_0N}$；
而 (23) 把物理阈值 $R_{\rm amp}/2$ 变为固定倍数的 $D\sqrt N$。取 $D$ 足够大后，将 (20)、(22) 合并，得到逐慢纤维的实际尾界

\[
\boxed{
\|\mathbf1_{\{\zeta(z)>R_{\rm amp}(b)/2\}}\psi_b\|^2
\le Ce^{-cD^2N}\|v_b\|^2 .
}
\tag{25}
\]

它适用于 $M\asymp N^2$、$\lambda M$ 很大的情形。该证明控制的是完整 $FWg_0$ 的位置尾，不使用裸真空重叠，也不把总占据均值当成矩阵支撑。

## 完整电荷的物理 cutoff 费用

取固定平滑函数 $\vartheta(s)$，在 $s\le1/2$ 时为零、$s\ge1$ 时为 $\pi/2$。定义残余规范不变的物理标量

\[
\theta(b,z)=\vartheta\!\left(\frac{\zeta(z)}{R_{\rm amp}(b)}\right),
\qquad
\chi=\cos\theta,\qquad \widehat\chi=\sin\theta .
\tag{26}
\]

算子范数的 Lipschitz 形式已足够用于普通电荷图。也可在物理图中以保持一致梯度界的规范不变光滑逼近取得同一形式极限。于是 $\chi\psi$ 支撑于实际
$\zeta\le\delta(b)\Delta$，并由 (25) 得

\[
\|\chi\psi\|^2\ge1-p_N,\qquad
p_N\le Ce^{-cD^2N}.
\tag{27}
\]

完整 Gauss 重构后的 principal cotangent map 是
$(\xi_b,\xi_z,\mathsf A\xi_z+\mathsf B\xi_{b,\perp})$。
因此对任意实标量 $f$，其完整电荷交换子费用精确为

\[
\begin{aligned}
\mathcal E_f[\psi]
&:=\frac1{16}\sum_\alpha\|[Q_{\tau,\alpha},f]\psi\|^2\\
&=\frac12\int
\left(
|\partial_bf|^2+|\partial_zf|^2
+|\mathsf A\partial_zf+\mathsf B\partial_{b,\perp}f|^2
\right)|\psi|^2 .
\end{aligned}
\tag{28}
\]

系数 $1/2$ 是题面 Clifford 归一化的直接结果。原势、半密度与 spin-Gauss 乘法项均与标量 $f$ 对易；重构主符号仍完整保留在第三项中。

本 cutoff 的慢导数只有轴相对中心方向：

\[
\partial_\Delta R_{\rm amp}=-\frac{R_{\rm amp}}{2\Delta},
\qquad
\partial_{c_e}\Delta=\kappa_c=\sqrt{\frac NM},
\qquad
\partial_{b,\perp}\theta=0 .
\tag{29}
\]

故 $\mathsf B\partial_{b,\perp}\theta=0$，并且在过渡环带上
$|\partial_z\theta|\le C/R_{\rm amp}$、
$|\partial_b\theta|\le C\kappa_c/\Delta$。
利用 $\|\mathsf A\|\le C\eta_*$、$M\ge N-1$ 及
$R_{\rm amp}/\Delta\le\delta_0$，

\[
\frac{1+\eta_*^2}{R_{\rm amp}^2}
+\frac{\kappa_c^2}{\Delta^2}
\le\frac C{R_{\rm amp}^2}.
\tag{30}
\]

将逐纤维尾界 (25) 代入 (28)，得到

\[
\boxed{
\mathcal E_\theta[\psi]
\le\frac{C}{D^2N}e^{-cD^2N}
\int\mu(b)\|v_b\|^2\,db
\le\frac{C\mu_0}{D^2N}e^{-cD^2N}.
}
\tag{31}
\]

同一上界适用于 $\mathcal E_\chi$。这是实际物理 cutoff 的费用，不是参考 Fock 截断的费用。

### 保留零点相消的 IMS 传递

因为 $\chi^2+\widehat\chi^2=1$，完整十六电荷的乘积法则给出精确恒等式

\[
\boxed{
q_\tau[\chi\psi]+q_\tau[\widehat\chi\psi]
=q_\tau[\psi]+\mathcal E_\theta[\psi].
}
\tag{32}
\]

连接、势与慢微分全部留在原来的 $q_\tau[\psi]$ 中；交叉项只因 partition 的导数恒等式而抵消。这个推导不需要估计无界向量 $(1-\chi)Q_\alpha\psi$ 的尾。

令 $\phi=\chi\psi/\|\chi\psi\|$。由第二个物理电荷形式非负，(27)、(31)、(32) 给出

\[
\boxed{
q_\tau[\phi]
\le
\frac{q_\tau[\psi]+
C\mu_0(D^2N)^{-1}e^{-cD^2N}}
{1-Ce^{-cD^2N}} .
}
\tag{33}
\]

更明确地，归一化引起的附加量由
$[\mathcal E_\theta+p_Nq_\tau[\psi]]/(1-p_N)$ 控制。
因此，当原电荷能量和 $\mu_0$ 均至多多项式增长时，能量增加小于任意固定逆幂；特别地，若原列已经满足
$q_\tau[\psi]=O(N^{-1})$，则
$q_\tau[\phi]\le q_\tau[\psi]+o(N^{-1})$。
这里是单侧能量传递，没有宣称双侧普通电荷图范数差指数小。

## 与实际逆 frame 占据的结合

对刚取得物理振幅支撑的归一化态 $\phi$，置

\[
g_\phi=(FW)^*\phi .
\tag{34}
\]

一般 $g_\phi$ 不是真空，也不等于 $\chi g_0$。无需使 cutoff 与 $FW$ 对易，直接应用 (1) 即得

\[
\boxed{
\langle g_\phi,\mathcal Ng_\phi\rangle
\le C\left(
\frac{q_\tau[\phi]}{\mu_0}
+(\lambda_0+\eta_*^2)M
\right).
}
\tag{35}
\]

若 $\eta_*^2\lesssim\lambda_0$ 且
$q_\tau[\phi]\lesssim\mu_0\lambda_0M$，
则实际逆 frame 的数均值为 $O(\lambda_0M)$。这一均值是普通电荷图的结论；物理振幅支撑则来自 (25)–(33) 的独立证明。两者现在可以同时用于第 61、62 批的条件预算，且振幅 cutoff 的费用已经计入 $q_\tau[\phi]$。

式 (35) 对任何满足慢管域条件的实际物理态成立，不要求它来自 (21)。但指数振幅进入证明只对 (21) 或另有受控参考位置尾的输入成立。因此没有从 (35) 推出任意实际低能态都具备 (25)。

## 尚余的质量尺度问题

本批新增了普通电荷相对的组合轴连接界，并支付明确 dressed column 的法向振幅 cutoff。其硬轴、慢管域支撑及相应范数可用性仍为外加条件。一般低能态到这族试探列的进入，或已有截口平均态到它的识别，均未证明。

原 frame 连接的全部 BF 共轭差 (14)、剩余快势与 Yukawa 的联合抵消、完整原生高阶 Duhamel 项仍须处理。同一 $FW$ 下的精确表达没有被替换或截断。

在 $\tau=1$、$\Delta_0\asymp AN^{1/3}$ 上，
$\mu_0\lambda_0^3M\asymp A^{-8}N^{1/3}M$。
平衡分块中它仍为 $N^{7/3}$ 量级的固定小系数，远大于 $N^{-1}$。虽然 (33) 可将一个已经达到质量能量尺度的候选列以 $o(N^{-1})$ 费用置入实际振幅管内，本文没有构造这样的候选列，更没有构造题面要求的精确正点谱原子。

本批只新增本文件，未修改旧稿或索引，未进行外部检索、数值实验或其他研究单元操作。上述新推导尚待独立复核。

## Sixty-fourth-batch continuation

The sixty-fourth-batch continuation proves a narrow-tube energy obstruction and identifies a four-boson Taylor residual for the specified dressing. It does not supply a mass-order candidate. See the [new derivation](binary-mass-scale-entry.md).
