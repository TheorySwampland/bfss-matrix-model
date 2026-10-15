# 第 65 批：自然宽度管域与四玻色修正

## 结论与边界

本批从[第 64 批的实际窄管屏障](binary-mass-scale-entry.md)继续。该屏障要求质量尺度候选允许 child 的自然算子宽度；不能再通过 $\eta^2\lesssim\lambda$ 的窄慢支撑压低所有误差。

首先，利用已经接受的 selected 与 physical principal 真空共同首 jet，将第 63 批普通电荷图中的比较损失从 $\eta^2M$ 改进为 $\eta^4M$：

\[
\boxed{
\mu_0\langle g,\mathcal Ng\rangle
\le Cq_\tau[FWg]
+C\mu_0(\lambda_0+\eta_*^4)M\|g\|^2 .
}
\tag{1}
\]

在自然宽度 $\eta_*\le L\lambda_0^{1/3}$ 上，固定 $L$ 并取足够小的 $\lambda_0$，仍能恢复 $O(\lambda_0M)$ 的占据预算和已有组合 $W$ 的 $O(\mu_0\lambda_0^3M)$ 慢导数预算。这不需要第 64 批已经排除的更窄支撑。

该改进是完整物理能量到参考占据的单向控制，不是低能态的存在证明。非中心普通电荷的共同真空缺陷仍在二阶开始，其平方误差在自然宽度上可达 $\mu_0\lambda_0^{4/3}M$；不能由 (1) 删除。

其次，通过全局平滑的矩阵输运定义真正的四玻色幺正修正 $U_B$。它处理第 64 批的共同十六电荷源列，指定块在实际有限耦合下的残余平方为 $C\mu\lambda^4M$ 加指数尾。该修正保留规范相容性、实际振幅尾，并有显式的新增轴连接预算；完整其余电荷以同一个 $U_B$ 的精确共轭保留。

最后，给出实际 child 自然算子半径 cutoff 的归一化容量条件。它说明达到 $O(k^{-1})$ 需要半径之外的质量分布信息，并在这些尚未证明的输入成立时构造实际平衡二块慢 packet。本批没有把它当作已存在的完整质量尺度低能态。全部新增推导尚待独立复核。

## 物理管域与既有接口

沿用同一实际二块图和同一个三角 frame：

\[
\begin{gathered}
N=m+\ell,\qquad M=m\ell,\qquad
\mu=\tau\Delta,\qquad \lambda=\frac{N}{\tau\Delta^3},\\
\Delta_0\le\Delta\le2\Delta_0,\qquad
\mu_0=\tau\Delta_0,\qquad
\lambda_0=\frac{N}{\tau\Delta_0^3},\\
\eta(b)=\|L_e/\Delta-I\|
+\sum_{r\ne e}\|L_r/\Delta\|
\le\eta_*\le\eta_0,\\
F=F_BF_F,\qquad
W=e^{S^c(\Delta)}e^{T^c(\Delta)},\qquad
U=FW,\qquad \psi=Ug,\qquad
\mathcal N=N_B+N_F .
\end{gathered}
\tag{2}
\]

$\eta_0$ 是充分小的固定常数，$\lambda_0\le\lambda_*$。所有 Clifford 模块均完整保留。普通电荷图是 $q_\tau[\psi]=16^{-1}\sum_\alpha\|Q_{\tau,\alpha}\psi\|^2$；不以单个 frozen 电荷、正动能或未抵消的快零点替代它。

直接使用[第 63 批](binary-supersymmetric-connection-transfer.md)式 (6) 中已经保留 Gauss 重构与 supersymmetric 零点的实际形式界，以及同一组合的逆向数界：

\[
\begin{aligned}
\langle\psi,(H_B^{\rm pr}+H_F)\psi\rangle
&\le Cq_\tau[\psi]+C\mu_0\lambda_0M\|\psi\|^2,\\
W\mathcal NW^*&\le C\mathcal N+C\lambda M I .
\end{aligned}
\tag{3}
\]

这两个输入不限制实际法向振幅、慢动量或快占据。新的工作是改进 selected frame 与 physical principal band 之间的单粒子比较，而不重新审计 (3)。

## 共同首 jet 的二阶距离

写归一化背景变量为

\[
A_e=L_e/\Delta-I,\qquad T_r=L_r/\Delta\quad(r\ne e),
\qquad \|A_e\|+\sum_r\|T_r\|=\eta .
\tag{4}
\]

把实际 selected Gaussian 写成

\[
\Omega_{\rm sel}(z)
=\det(R_{\rm sel}/\pi)^{1/4}
\exp\left(-\frac12z^{\mathsf T}R_{\rm sel}z
+\frac i2z^{\mathsf T}P_{\rm sel}z\right).
\tag{5}
\]

这里 $R_{\rm sel}>0$，$P_{\rm sel}$ 为实对称矩阵。第 61 批已明确 $P_{\rm sel}/\mu=O(\eta^2)$。physical principal Gaussian 为实正 Gaussian，其精度满足

\[
R_{\rm pr}GR_{\rm pr}=O,
\qquad
R_{\rm pr}=G^{-1/2}(G^{1/2}OG^{1/2})^{1/2}G^{-1/2} .
\tag{6}
\]

这里 $G$ 是完整 frozen principal 快动能矩阵，$O$ 是实际玻色势 Hessian，采用[实际背景子空间](binary-background-band.md#absolute-width-complement)的定义；这只是定义比较 Gaussian，没有删除完整算符中的慢快交叉与 orbit spin。

中心附近，$G=I+O(\eta^2)$，而
$O/\mu^2=I_8\otimes(I+2A_e)+O(\eta^2)$。横向背景只在二阶进入这两个矩阵的一次 vacuum 变化，故

\[
R_{\rm pr}/\mu
=I_8\otimes(I+A_e)+O(\eta^2).
\tag{7}
\]

[第 58 批](binary-dressed-normal-band.md#中心图与共同首阶列)已经接受的共同首 jet 给 selected Gaussian 同样的一次项。因此

\[
\boxed{
\|R_{\rm sel}-R_{\rm pr}\|/\mu
+\|P_{\rm sel}\|/\mu
\le C\eta^2 .
}
\tag{8}
\]

此处的余项是单粒子算子范数余项。其维数一致性可直接从 (6) 的矩阵平方根展开与[第 60 批](binary-combined-charge-remainder.md) selected 相空间矩阵公式得到：所有归一化矩阵都位于固定半径的正定或 gapped 球中，解析函数的一、二阶差商受固定 contour 或收敛词级数控制，常数不含 $M$。并未从多体真空列的 Hilbert 范数推出 (8)。

费米子部分令 $\Pi_{\rm sel}^F,\Pi_{\rm pr}^F$ 为各自的单粒子 filled-sea projector。二者在中心相同。physical fermion 矩阵的一次变化来自轴 $A_e$ 及 $\sum_{r\ne e}\gamma^rT_r$；selected 的额外 chemical 一次项与中心 sea complex structure 对易，故不改变 projector 的一次变化。这正是第 58 批共同首 jet 的费米子内容。两条 gapped Riesz projector 的维数一致二阶差商给出

\[
\boxed{
\|\Pi_{\rm sel}^F-\Pi_{\rm pr}^F\|\le C\eta^2 .
}
\tag{9}
\]

sea 内部或其补空间内的基旋转不影响这一比较，也不影响占据数。这里没有要求两个多体 Slater 向量的重叠接近一。

## 改进的普通图

令 $b_{\rm sel},b_{\rm pr}$ 为分别由 (5)、(6) 定义的 canonical 玻色湮灭算符。两者通过 Bogoliubov 关系联系：

\[
b_{\rm sel}=A b_{\rm pr}+C b_{\rm pr}^\dagger,
\qquad \|A\|\le C_1,\qquad \|C\|\le C_1\eta^2 .
\tag{10}
\]

例如其 creation 系数由 $R_{\rm sel}^{\pm1/2}R_{\rm pr}^{\mp1/2}$ 的反对称组合及 $R_{\rm sel}^{-1/2}P_{\rm sel}R_{\rm pr}^{-1/2}$ 构成，(8) 正好给二阶界。由 (9)，费米子准粒子也有

\[
c_{\rm sel}=D c_{\rm pr}+E c_{\rm pr}^\dagger,
\qquad \|D\|\le C_1,\qquad \|E\|\le C_1\eta^2 .
\tag{11}
\]

逐行求平方和并使用 CCR/CAR，creation 项的常数由 $\|C\|_{\rm HS}^2+\|E\|_{\rm HS}^2\le CM\eta^4$ 控制。principal 激发频率与 $\mu$ 可比，于是

\[
\boxed{
\mu_0F\mathcal NF^*
\le C(H_B^{\rm pr}+H_F)+C\mu_0\eta(b)^4M I .
}
\tag{12}
\]

这是整个 Fock 空间上的形式界，允许快慢 Clifford 纠缠。将其用于 $Wg=F^*\psi$，再用 (3)，即得 (1)。

特别地，令自然慢宽度为

\[
\eta_*\le L\lambda_0^{1/3},\qquad L>0\ \text{固定} .
\tag{13}
\]

则 $\eta_*^4\le L^4\lambda_0^{4/3}$。只要 $\lambda_0$ 足够小，(1) 给出

\[
\mu_0\langle g,\mathcal Ng\rangle
\le C_Lq_\tau[FWg]+C_L\mu_0\lambda_0M\|g\|^2 .
\tag{14}
\]

这允许 $L$ 大于第 64 批小宽度屏障的常数。它不证明此支撑上的低能态存在，但消除了先前为取得同一占据预算而额外要求 $\eta_*^2\lesssim\lambda_0$ 的需要。

## 原组合慢导数的宽管预算

使用第 63 批式 (11) 的实际组合导数，得到

\[
\begin{aligned}
\mathfrak B_W[g]
&:=\int\sum_h\|W^*\partial_hWg_b\|^2\,db\\
&\le C\lambda_0^2q_\tau[FWg]
+C\mu_0\left[\lambda_0^2
+(\lambda_0^3+\lambda_0^2\eta_*^4)M\right]\|g\|^2 .
\end{aligned}
\tag{15}
\]

在 (13) 下，$\lambda_0^2\eta_*^4\le L^4\lambda_0^{10/3}$，所以

\[
\boxed{
\mathfrak B_W[g]
\le C_L\lambda_0^2q_\tau[FWg]
+C_L\mu_0(\lambda_0^2+\lambda_0^3M)\|g\|^2 .
}
\tag{16}
\]

$\mu_0\lambda_0^2$ 的非广延真空常数仍保留。该界控制的是原 $W=e^Se^T$ 的完整慢导数；没有把完整动能中的交叉项单独设为零。

与此同时，第 60 批普通法向行比较在 (1) 下只给

\[
\mathcal E_{\rm tube}[g]
\le C\eta_*^2q_\tau[FWg]
+C\mu_0M(\lambda_0\eta_*^2+\eta_*^4)\|g\|^2 .
\tag{17}
\]

自然宽度上，最后的常数可达 $C_L\mu_0\lambda_0^{4/3}M$。所以 (16) 不等于完整非中心电荷的低能正规形；共同保留的慢曲率、Gauss 与连接行仍须共同处理。

## 四玻色列的实际输运完成

在无量纲中心快坐标 $x=\sqrt\mu z$ 中，记 $Z_r$ 为对应的八个复矩形块，实度量为 $|x|^2=2\sum_r\operatorname{Tr}Z_rZ_r^\dagger$，$d_f=16M$。使用第 64 批已经接受的四阶 Hermite 多项式

\[
\begin{gathered}
H_4(x)=:\mathcal P_4(x):
=\mathcal P_4(x)+\frac N2|x|^2-2NM,\\
\mathcal P_4=-\sum_{r,s}\operatorname{Re}\operatorname{Tr}
\bigl[(Z_rZ_s^\dagger)^2\bigr],\\
(\Delta_x-2x\cdot\nabla)H_4=-8H_4,
\qquad \|H_4\Omega_B\|^2=8M(M+1).
\end{gathered}
\tag{18}
\]

不直接假定纯 $a^{\dagger4}-a^4$ 的指数在整个 Fock 空间上存在。先定义实际实向量场及输运微分算符

\[
\begin{aligned}
V^0&=\frac{\varepsilon^2}{16}\nabla H_4,
&T_B^0&=V^0\cdot\partial+\frac12\operatorname{div}V^0,\\
V_r^0(Z)
&=\frac{\varepsilon^2}{16}
\left(NZ_r-2\sum_s Z_sZ_r^\dagger Z_s\right),
&\varepsilon^2&=\frac1{\tau\Delta^3}=\frac\lambda N .
\end{aligned}
\tag{19}
\]

式 (18) 给出 $T_B^0\Omega_B=-\varepsilon^2H_4\Omega_B/4$。它正好是第 64 批四玻色 Hamiltonian 列的负四分之一，但未经截断的三次流可能在有限时间逃逸，因此还须完成其全局定义。

### 规范相容的全局流

取固定大 $K$，令 $a=K\sqrt N$。选择固定光滑奇函数 $h$，在 $|s|\le1$ 时等于 $s$，且 $|h(s)|\le\min(|s|,2)$。通过 Hermitian dilation 的函数演算，把每个 $Z_r$ 的奇异值替换成 $a h(\sigma/a)$，所得矩阵记为 $\widetilde Z_r$。定义

\[
V_r(Z)=\frac{\varepsilon^2}{16}
\left(N\widetilde Z_r-2\sum_s
\widetilde Z_s\widetilde Z_r^\dagger\widetilde Z_s\right),
\qquad
T_B=V\cdot\partial+\frac12\operatorname{div}V .
\tag{20}
\]

Hermitian 函数演算在左右酉变换下等变，因而 $V$ 与残余 Gauss 作用相容。它作用为慢 Clifford 和全部快费米子上的恒等算符。光滑 spectral clipping 的一阶 Hilbert–Schmidt 微分有固定界，两个未微分矩阵因子各有算子范数 $2a$，因此

\[
\|DV\|_{\rm op}\le C_K\lambda,
\qquad
\|V_r(Z)\|_{\rm op}\le C_K\lambda\|Z_r\|_{\rm op},
\qquad |V(x)|\le C_K\lambda|x| .
\tag{21}
\]

同理，对 $j=2,3$，固定阶 Fréchet 微分在一个输入取 Hilbert–Schmidt 范数、其余输入取算子范数时有 $C_K\lambda N^{(1-j)/2}$ 界。可对 $h'$ 作 Fourier 表示，再对矩阵指数使用 Duhamel 公式得到 clipping 的相应界；代入三次矩阵乘积即可。因而 $V$ 生成所有实时间上存在的光滑可逆流 $\Phi_t$，且保持 Schwartz 核。它给出真正的幺正群

\[
(U_B(t)f)(x)=\det(D\Phi_t(x))^{1/2}f(\Phi_t(x)),
\qquad U_B(t)=e^{tT_B},\qquad U_B=U_B(1).
\tag{22}
\]

该定义通过变量替换直接保持 $L^2$ 范数，生成元是 (20) 的闭包。特别地，不需要把 $T_B$ 的全局算子范数估成小量。

令 $\zeta(x)^2=\sum_r\|Z_r\|_{\rm op}^2$。式 (21) 对正负时间都给出

\[
\zeta(\Phi_t x)\le e^{C_K\lambda|t|}\zeta(x),
\qquad |t|\le1 .
\tag{23}
\]

当初始 $\zeta(x)\le a/2$ 且 $\lambda$ 足够小时，整个流段均位于未 clipping 区。Gaussian 矩阵网格估计给该事件补集的概率 $C_K e^{-c_KN}$。固定阶 clipping 微分的粗界至多为秩的固定次多项式；它们与 Gaussian 尾相乘后仍指数小。以下使用保守统一界 $\rho_N=N^6e^{-c_KN}$。

### 占据与精确有限耦合余项

在未 clipping 区，(18)、(19) 给出特别简单的实际散度：

\[
\operatorname{div}V^0
=-\frac\lambda8(|x|^2-8M),\qquad
\nabla\operatorname{div}V^0=-\frac\lambda4x,
\qquad
\nabla^2\operatorname{div}V^0=-\frac\lambda4I .
\tag{24}
\]

沿流对 (22) 的对数求导，$D\Phi_t-I=O_K(\lambda)$；Jacobian 对数的梯度是沿流积分的 $\nabla\operatorname{div}V$。因此在好事件上
$|(\nabla+x)U_B(t)\Omega_B|\le C_K\lambda|x|\,|U_B(t)\Omega_B|$。坏事件使用前述多项式尾界。由此得到真正的有限耦合占据界

\[
\boxed{
\langle U_B(t)\Omega_B,N_BU_B(t)\Omega_B\rangle
\le C_K\lambda^2M,\qquad |t|\le1 .
}
\tag{25}
\]

这里只需要指定真空列；不将 (25) 推广为尚未证明的全 Fock 数算符界。

令 $E_\alpha$ 为第 60、64 批的共同中心电荷，$E_\alpha\Omega=0$，$E_\alpha^2=\mathcal N$。在共同 Schwartz 核上定义对称的一阶完成

\[
\mathcal A_\alpha=[E_\alpha,T_B],\qquad
\mathcal A_\alpha^0=[E_\alpha,T_B^0],\qquad
F_\alpha(t)=U_B(t)^*E_\alpha U_B(t)\Omega .
\tag{26}
\]

这里 $\Omega=\Omega_B\otimes\Omega_F$，并可张量任意慢 Clifford 向量。由于 $T_B^0\Omega=-\varepsilon^2H_4\Omega/4$，第 64 批的四玻色源列满足
$-\tfrac14(\mathcal A_\alpha^0\Omega)_\alpha=\mathscr L_B$。所以 $E_\alpha-\mathcal A_\alpha^0$ 的真空二阶列正是需要处理的那个共同十六电荷分量。

下面的二阶导数界是对实际流的界，而不是 Taylor 截断假设：

\[
\frac1{16}\sum_\alpha\|F_\alpha''(t)\|^2
\le C_K\lambda^4M,\qquad |t|\le1 .
\tag{27}
\]

为看清其中的秩计数，写 $E_\alpha=\alpha_\alpha\cdot p+\beta_\alpha\cdot x$。其双交换子仍为一阶输运行。若 $W_i=[\partial_iV,V]$ 是动量行的向量场系数，则矩阵三次结构给 $\|(W_i)_i\|_{\rm op}=\|DV\,DV-D^2V[V]\|_{\rm op}\le C_K\lambda^2$；第二项使用 (21) 的逐块算子范数界，没有以总 Hilbert–Schmidt 幅度替换它。散度不用按坐标逐项作维数平方估计，而使用

\[
\operatorname{div}W_i
=(\partial_iV)\cdot\nabla\operatorname{div}V
-V\cdot\nabla\partial_i\operatorname{div}V .
\tag{28}
\]

代入 (24)，得到 $|(\operatorname{div}W_i)_i|\le C_K\lambda^2|x|$。位置行由 $DV\,V$ 控制，也为 $C_K\lambda^2|x|$。式 (22)、(24) 同时给流后 Gaussian 的对数梯度 $O_K(|x|)$。固定电荷 Clifford 收缩的平方由相应实向量平方控制，所以好事件上的行范数为 $C_K\lambda^2\||x|U_B(t)\Omega\|\le C_K\lambda^2\sqrt M$。坏事件上只使用 $|\nabla\operatorname{div}V|\le C_K\lambda M/\sqrt N$ 与 $\|\nabla^2\operatorname{div}V\|\le C_K\lambda M/N$ 等固定阶粗界；Gaussian 加权尾将这些多项式损失吸收进同一界。这证明 (27)，并给 (29) 所用的保守 $\rho_N$。

由于 $F_\alpha(0)=0$，精确积分恒等式给出
$F_\alpha(1)-F_\alpha'(1)=-\int_0^1sF_\alpha''(s)\,ds$。结合 (26)、(27) 及 clipping 尾，得到

\[
\boxed{
\frac1{16}\sum_\alpha
\|U_B^*(E_\alpha-\mathcal A_\alpha^0)U_B\Omega\|^2
\le C_K\lambda^4M
+C_K\lambda^2\rho_N .
}
\tag{29}
\]

这是指定共同源块在 $t=1$ 的实际全阶预算。它没有要求广延态向量与原真空接近，也没有省略指定块的 Duhamel 余项。

## 回到同一个完整物理候选

对可产生物理态的慢截面 $u$，定义

\[
\Psi=FWU_BJu,
\qquad
\overline Q_\alpha=W^*F^*Q_{\tau,\alpha}FW,
\qquad
\mathcal R_\alpha
=\overline Q_\alpha-\sqrt\mu
(E_\alpha-\mathcal A_\alpha^0) .
\tag{30}
\]

$\mathcal R_\alpha$ 是精确差，保留全部其他普通电荷行：非中心法向项、慢微分、child 曲率、Gauss、相对 $U(1)$、半密度、frame 连接及已有组合的所有余项。它的慢微分作用于 $U_B$ 时也必须保留。先在共同光滑物理核上使用这些恒等式，再在显示的行范数有限时按形式闭包延拓。

令

\[
\begin{aligned}
q_{\mathcal R}[u]
&=\frac1{16}\sum_\alpha
\|U_B^*\mathcal R_\alpha U_BJu\|^2,\\
\mathcal E_B[u]
&=C_K\int\mu\left[
\lambda^4M+\lambda^2\rho_N
\right]\|u_b\|^2\,db .
\end{aligned}
\tag{31}
\]

同一个实际电荷的平方与 (29) 给出

\[
\boxed{
|q_\tau[\Psi]-q_{\mathcal R}[u]|
\le2\sqrt{q_{\mathcal R}[u]\mathcal E_B[u]}
+\mathcal E_B[u] .
}
\tag{32}
\]

这不是 $q_{\mathcal R}$ 已等于低能 child Hamiltonian 的声明。它只把一个明确的实际四玻色源块付费移出，并留下同一候选、同一慢微分上的完整余项供继续处理。

### 新增连接与振幅 cutoff

clipping 尺度 $a=K\sqrt N$ 不依赖慢坐标，而 $T_B$ 只通过 $\varepsilon^2\propto\Delta^{-3}$ 依赖轴变量。令 $\kappa_c=\sqrt{N/M}$，则

\[
\begin{aligned}
U_B^*\partial_{c_e}U_B
&=-\frac{3\kappa_c}{\Delta}T_B,
\qquad \partial_{b_\perp}U_B=0,\\
\|U_B^*\partial_{c_e}U_B\Omega\|^2
&=\frac92\mu\lambda^3\frac{M+1}{N^2}
+O_K\left(
\frac{\kappa_c^2}{\Delta^2}
\lambda^2\rho_N\right).
\end{aligned}
\tag{33}
\]

主项使用 $\|T_B^0\Omega\|^2=\varepsilon^4M(M+1)/2$。这是精确的一参数导数；没有把 $\partial U_B$ 展开后截断。新增导数只有轴方向，而完整 Gauss 重构的慢系数没有该方向列，因此不会新增一个被遗漏的重构连接行。其他已有 frame 与 $W$ 连接仍在 (30) 中。

由 (25) 和已有 $W^*\mathcal NW\le C\mathcal N+C\lambda M$，该实际候选也满足 $\langle WU_BJu,\mathcal NWU_BJu\rangle\le C_K\lambda M\|u\|^2$。这里利用的是明确的真空输入；没有据此给任意输入补充全 Fock 输运数界。

式 (23) 保持初始 Gaussian 的矩阵算子范数指数尾。随后使用第 63 批已证明的 $e^S$ 有限传播；$e^T$ 不改变玻色坐标，三角 $F_B$ 的矩阵词界仍有效。因此同一实际法向 cutoff 可以用于新候选 $\Psi$：在半径 $D\sqrt{N/\mu}$ 上，取固定大 $D$，其漏失质量 $p$ 与完整十六电荷 IMS 费用满足

\[
p\le C_De^{-c_DN},\qquad
E_{\rm cut}\le C_D\frac{\mu_0}{N}e^{-c_DN},\qquad
q_\tau\!\left[\frac{\chi\Psi}{\|\chi\Psi\|}\right]
\le\frac{q_\tau[\Psi]+E_{\rm cut}}{1-p}
\tag{34}
\]

（此处 $\|\Psi\|=1$）。归一化产生的 $p\,q_\tau[\Psi]$ 影响没有删除。该截断只支付实际快振幅进入；宽慢管域中的输入 $u$ 仍须构造。

## 实际 child 的自然半径容量

本节给出构造慢输入的一项可检验条件，不假定实际 child 零模或其自然半径分布已经得到。取 canonical $SU(k)$ child，$k\ge2$，定义规范不变算子半径

\[
\rho_k(X)=\left(\sum_{i=1}^9\|X_i\|_{\rm op}^2\right)^{1/2},
\qquad c_k=1-\frac1k,
\qquad |\nabla\rho_k|^2=c_k\quad\text{几乎处处} .
\tag{35}
\]

最后一个等式使用 traceless Hermitian 坐标。一个简单极值特征值的梯度为 $\pm(P-I/k)$，其平方范数为 $1-1/k$；九个空间方向的 $\ell^2$ 权重平方和为一。重根及极值切换集合可按 Lipschitz 微分处理；$k=2$ 的正负极值梯度相同，仍给同一等式。

令 $v$ 是实际归一化物理 child 态，属于完整普通电荷形式域。把 $|v|^2dX$ 沿 $\rho_k$ 推前，记其密度为 $p(r)$，并定义

\[
\begin{aligned}
F(R)&=\int_0^R p(r)\,dr,\\
G(R)&=\frac1{16}\sum_\alpha
\|\mathbf1_{\{\rho_k\le R\}}Q_\alpha^{(k)}v\|^2,\\
E_\chi
&:=\frac1{16}\sum_\alpha\|[Q_\alpha^{(k)},\chi(\rho_k)]v\|^2
=\frac{c_k}{2}\int|\chi'(r)|^2p(r)\,dr .
\end{aligned}
\tag{36}
\]

该等式使用完整电荷与 CAR；所有势、费米乘法项都与 scalar cutoff 对易。$\rho_k$ 规范不变，因此 cutoff 保持物理空间。这里只需 Lipschitz cutoff 及形式闭包。

取 $0<R_1<R_2$，要求 $\chi=1$ 于 $[0,R_1]$、$\chi=0$ 于 $[R_2,\infty)$，且 $0\le\chi\le1$。令

\[
\begin{gathered}
F_i=F(R_i),\qquad
I=\int_{R_1}^{R_2}\frac{dr}{p(r)},\qquad
E_{\rm cap}=\frac{c_k}{2I},\\
\chi_*(r)=\frac{\displaystyle\int_r^{R_2}ds/p(s)}{I}
\quad(R_1<r<R_2),\qquad
F_1\le m_*:=\|\chi_*v\|^2\le F_2 .
\end{gathered}
\tag{37}
\]

加权 Cauchy–Schwarz 给 $E_\chi\ge E_{\rm cap}$，而 $\chi_*$ 达到未归一化的最小费用。若 $I=\infty$ 或 profile 不属于初始光滑核，按加权能量逼近解释相应极限或下确界；不要求存在一个光滑的精确极小元。

如果 $v$ 是实际零模，$Q_\alpha^{(k)}v=0$ 对全部 $\alpha$ 成立，所以

\[
\begin{gathered}
q_k\!\left[\frac{\chi_*v}{\sqrt{m_*}}\right]
=\frac{c_k}{2I m_*},\\
\boxed{
\frac{c_k}{2F_2I}
\le\inf_\chi q_k\!\left[\frac{\chi v}{\|\chi v\|}\right]
\le\frac{c_k}{2F_1I}
}
\qquad(F_1>0).
\end{gathered}
\tag{38}
\]

归一化质量不能省略。对于实际近零输入，完整电荷直和中的三角不等式则给

\[
\begin{aligned}
q_k\!\left[\frac{\chi_*v}{\|\chi_*v\|}\right]
&\le\frac{(\sqrt{G(R_2)}+\sqrt{E_{\rm cap}})^2}{F_1},\\
q_k\!\left[\frac{\chi v}{\|\chi v\|}\right]
&\ge\frac{(\sqrt{E_{\rm cap}}-\sqrt{G(R_2)})_+^2}{F_2}
\quad\text{对任意允许的 }\chi .
\end{aligned}
\tag{39}
\]

因此，构造能量 $O(\epsilon)$ 的实际 child 截断态的一组充分条件是

\[
F_1>0,\qquad
G(R_2)\lesssim\epsilon F_1,\qquad
F_1I\gtrsim\epsilon^{-1} .
\tag{40}
\]

它同时控制输入的局部普通电荷图、截断费用和保留质量。

### 自然宽度所需的额外质量信息

在 $R_i=A_i k^{1/3}$ 上写

\[
p(k^{1/3}s)=k^{-1/3}\varpi_k(s),\qquad
I=k^{2/3}J_k,\qquad
J_k=\int_{A_1}^{A_2}\frac{ds}{\varpi_k(s)} .
\tag{41}
\]

对零模的径向 cutoff，要达到 $O(k^{-1})$，$F_1J_k\gtrsim k^{1/3}$ 是充分容量条件，$F_2J_k\gtrsim k^{1/3}$ 是必要条件。若缩放壳层密度上下界均为正常数，则费用仅为 $k^{-2/3}$ 量级，不能自动达到目标。

使用固定形状 cutoff 可以得到更直接的充分条件：

\[
\begin{gathered}
q_k\!\left[\frac{\chi v}{\|\chi v\|}\right]
\le C\left[
\frac{G(R_2)}{F_1}
+k^{-2/3}\frac{F_2-F_1}{F_1}
\right],\\
\frac{G(R_2)}{F_1}\lesssim k^{-1},\qquad
\frac{F_2-F_1}{F_1}\lesssim k^{-1/3}
\quad\Longrightarrow\quad q_k[\chi v/\|\chi v\|]\lesssim k^{-1} .
\end{gathered}
\tag{42}
\]

精确容量条件比整个壳层质量小更灵活：壳层中的低密度间隔也可以使 $I$ 变大。但本文没有证明实际 child 态具有其中任何一种分布。

### 条件性的实际慢 packet

设 $m,\ell\asymp N$。若两个实际物理 child 输入满足 (40) 的 $\epsilon=1/k$ 条件，就得到归一化 $v_m,v_\ell$，使

\[
q_k[v_k]\le C/k,\qquad
\operatorname{supp}v_k\subset\{\rho_k\le Ck^{1/3}\} .
\tag{43}
\]

取一个固定归一化 $f\in C_c^\infty(\mathbb R^9)$，选轴中心 $c_0e$ 并定义

\[
\begin{gathered}
L_c=\sqrt{\frac MN}\,N^{1/3},\qquad
f_c(c)=L_c^{-9/2}f\!\left(\frac{c-c_0e}{L_c}\right),\\
u=v_m\otimes v_\ell\otimes f_c\otimes\xi,
\qquad \|\xi\|=1,\\
q_{\rm slow}[u]=O(N^{-1})+O(N^{-5/3}),\qquad
\eta\le C\frac{N^{1/3}}{\Delta}=C\lambda^{1/3}
\quad(\tau=1).
\end{gathered}
\tag{44}
\]

这里 $\xi$ 为相对中心 Clifford 向量；center packet 的动能为 $O(L_c^{-2})=O(N^{-5/3})$。把 $c_0$ 选在 $\Delta\gg N^{1/3}$ 的轴环带内部即可同时满足环带支撑与所述自然宽度。该 slow packet 是实际的物理乘积态，但其构造条件 (40) 尚未对真实 child 输入证明。

将 (44) 代入 (30) 得到明确的条件性完整候选；尚不能由 $q_{\rm slow}=O(N^{-1})$ 推出 $q_{\mathcal R}=O(N^{-1})$。第 63 批的实际 graph 与本批 (1) 也只给控制关系，不能补出缺失的 child 容量或完整 fast 余项。

## 当前有限耦合预算的范围

本批完成了三个可直接衔接的接口：自然慢宽度下的改进普通图、真正存在的四玻色输运修正及其共同十六电荷有限耦合源块预算、实际 child 自然半径截断的归一化容量条件。快振幅 cutoff 和新增轴连接对同一个新候选均已计入。

仍未控制的关键量是 (31) 中的 $q_{\mathcal R}$，以及 (40) 所要求的实际 child 输入及其半径分布。即使只看已支付源块，在平衡自然尺度 $\Delta=AN^{1/3}$、$\tau=1$ 上也有 $\mu\lambda^4M\asymp A^{-11}N^{7/3}$；固定分离常数下，这仍不是 $N^{-1}$ 小量。本批没有构造无条件的质量尺度低能态，也没有推出原问题的点谱结论。

## Sixty-sixth-batch continuation

The sixty-sixth-batch [complete dressed-source analysis](binary-complete-dressed-source.md) retains the full residual of this same candidate, derives the common sixteen-charge velocity correction and its natural-scale norm obstruction, and records the angular transport and spectral-wall terms in the actual child radial equation.
