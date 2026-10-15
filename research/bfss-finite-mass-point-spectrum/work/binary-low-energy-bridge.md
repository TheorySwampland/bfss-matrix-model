# 第 57 批：低能桥接的完整电荷与高斯修正

## 结论与范围

实际低能输入来自[已支付的切口平均观察](binary-quantile-observation.md)，原算符与物理 Gauss 空间采用[题面中的规范定义](../input/70-bfss-finite-mass-point-spectrum.md)。以下完整推导保留这两个接口各自的适用范围。

本批沿用第 56 批已支付的实际态分割，不重新审查其积分切口估计。这里得到三个新的完整计算：轴向有谱隙时，保留 Gauss 重构动量的单个法向电荷具有只依赖横向幅度比的多项式谱隙；十六电荷平均中的额外曲率，被完整慢势电荷与 spin Gauss 项精确抵消；完整 native 电荷作用于中心高斯柱时，有一个不可由其余 native 项取消的二玻色子源，且其范数和第一次图修正范数可以精确计算。

这些结果尚未给出所需的实际低能桥接估计。第 56 批的保留态具有固定 diffuse cap、实际能量 $q_{\rm original}=O(N^{-1})$ 和已支付的积分占据截止，但没有获得一个已支付的宏观硬谱隙。下文涉及硬谱隙的估计均保留这一额外前提。高斯柱上的源也不是实际低能态的反例。

新信息是：单独估计 selected curvature 会把精确抵消的量误记为损失；把剩下的全部 native 源视为小扰动，则会漏掉一个真实的广延修正。实际态的源方程及正规排序估计明确保留了这个修正。

## 约定与实际电荷

写 $N=m+\ell$、$M=m\ell$，并取

\[
\mathfrak k=\mathfrak s(\mathfrak u(m)\oplus\mathfrak u(\ell)),
\qquad
\mathfrak n=\mathfrak k^\perp\subset\mathfrak{su}(N).
\tag{1}
\]

实色内积为 Hilbert–Schmidt 内积。用 Hermitian 矩阵表示色代数，取一致的实李括号 $[x,y]_{\mathfrak g}=-i[x,y]_{\rm mat}$。慢色空间 $\mathfrak k$ 包括相对 $U(1)$，其动量和 Clifford 生成元均不删除。令 $\gamma^i$ 为实对称九维 gamma 矩阵，$\gamma^{ij}=\gamma^i\gamma^j$，并采用

\[
\{\theta(\xi),\theta(\eta)\}=\langle\xi,\eta\rangle,
\qquad
\theta(\xi)^2=\tfrac12|\xi|^2.
\tag{2}
\]

选择轴 $e$。在正则二块物理图中写 $X_i=b_i+z_i$，其中 $b_i\in\mathfrak k$、$z_i\in\mathfrak n$，并以 $z_e=0$ 固定横切规范。在复 cross 空间 $W=\operatorname{Hom}(\mathbb C^\ell,\mathbb C^m)$ 上，定义

\[
L_iZ=B_iZ-ZD_i,\qquad
K_i=J_{\rm col}L_i,\qquad
J_{\rm col}^{\,2}=-I,\qquad K_i^{\mathsf T}=-K_i.
\tag{3}
\]

$J_{\rm col}$ 的方向与实李括号一致。$W$ 的实内积为 $2\operatorname{Re}\operatorname{Tr}(Z^*Y)$，与 Hermitian cross 矩阵的 Hilbert–Schmidt 范数一致。本节及后面谱隙估计的局部前提为

\[
L_e\ge\Delta I,\qquad
\max_i\|L_i\|\le\kappa\Delta,\qquad \kappa\ge1.
\tag{4}
\]

不要求 $[L_i,L_j]$ 为零或足够小。固定谱隙图的物理半密度为

\[
\rho^{1/2},\qquad
\rho=(\det_{\mathbb C}L_e)^2.
\tag{5}
\]

把轨道变量和半密度一并保留所得的局部幺正变换记作 $U$。它只改写原物理电荷，不产生附加 IMS 损失。若进入此图需要标量截止，其损失须另行支付。

取实单位 spinor $v$。在一致的电荷与 Gauss 约定下，完整 Gauss 方程含

\[
K_ep_e+\sum_{r\ne e}K_rp_r
+\sum_{r\ne e}\operatorname{ad}_{z_r}p_{b_r}
+G_F=0.
\tag{6}
\]

因而完整电荷可以精确写成

\[
\widehat Q_v=UQ_{v,\tau}U^{-1}=E_v+s_v+R_v.
\tag{7}
\]

$s_v$ 是保留相对中心的 canonical child 电荷；$E_v$ 包含全部线性法向项和线性重构动量：

\[
\begin{split}
E_v&=\theta_f\!\left(
 \sum_{r\ne e}\gamma^rv\,p_r+\gamma^ev\,p_e^{\rm rec}
 -\tau\sum_{i<j}\gamma^{ij}v(K_iz_j-K_jz_i)\right),\\
p_e^{\rm rec}&=-L_e^{-1}\sum_{r\ne e}L_rp_r,\qquad z_e=0.
\end{split}
\tag{8}
\]

$R_v$ 保留 $[z,z]$、$z\,p_b$、spin Gauss、半密度与对称排序等全部 native 项。沿 block diagonal 慢变量的变化不会改变该图的硬分块投影；跨块轨道连接仍由 (6) 与 $R_v$ 保留。这里不把 $E_v+s_v$ 当作完整电荷，也不把慢费米子替换为数值参数。

## 轴谱隙给出的 selected 法向谱隙

取 $u\perp e$ 并选择 $\gamma^uv=v$。对八个 $r\ne e$，十六个 spinor

\[
\alpha_r=\gamma^rv,\qquad
\beta_r=\gamma^{er}v
\tag{9}
\]

构成实正交基。对 $\beta$ 色坐标作 $J_{\rm col}$ 旋转，令 $z_u=u\cdot z$，并定义

\[
(Bz)_r=L_rz_u-L_uz_r,\qquad
Dz=L_ez+\sum_{a\perp e,u}\varphi_aL_az,
\quad
(\varphi_a)_{sr}=-v^{\mathsf T}\gamma^e\gamma^s\gamma^a\gamma^rv.
\tag{10}
\]

每个 $\varphi_a$ 都为实反对称矩阵，湮灭 $u$ 方向，范数由绝对常数控制。若

\[
y=\left(p/\sqrt{\tau\Delta},\,\sqrt{\tau\Delta}\,z\right),
\tag{11}
\]

则 (8) 的精确系数矩阵为

\[
E_v=\sqrt{\tau\Delta}\,\theta_f\cdot\mathsf M y,\qquad
\mathsf M=
\begin{pmatrix}
I&-J_{\rm col}B/\Delta\\
J_{\rm col}uL_e^{-1}L\!\cdot&-D/\Delta
\end{pmatrix}.
\tag{12}
\]

这里 $L\!\cdot p=\sum_{r\ne e}L_rp_r$，各色算符的次序不交换。消去第一块后，Schur 补为

\[
-\Delta^{-1}\bigl(D+uL_e^{-1}L\!\cdot B\bigr).
\tag{13}
\]

在与 $e,u$ 正交的七个方向上，先解

\[
D_7z_\perp=f_\perp,\qquad
D_7=L_eI_7+\sum_a\varphi_a\otimes L_a.
\tag{14}
\]

因为 $\varphi_a$ 反对称而 $L_a$ 自伴，

\[
\operatorname{Re}\langle z_\perp,D_7z_\perp\rangle
\ge\Delta\|z_\perp\|^2.
\tag{15}
\]

所以 $\|D_7^{-1}\|\le\Delta^{-1}$，无需横向交换性。余下的 $u$ 方程左乘 $L_e$ 后，其左侧为

\[
\left(L_e^2+\sum_aL_a^2\right)z_u
-\sum_aL_aL_uz_a.
\tag{16}
\]

对角系数至少为 $\Delta^2I$。由 (4)、(15) 和 (16)，无量纲 Schur 逆为 $O(\kappa^2)$；再作块逆得到

\[
\|\mathsf M\|\le C\kappa,\qquad
\|\mathsf M^{-1}\|\le C\kappa^4.
\tag{17}
\]

该推导同时保留 $p_e^{\rm rec}$ 和横向背景的全部非交换性。对正矩阵 $\mathsf M^{\mathsf T}\mathsf M$ 作辛对角化，并在 fast Clifford 空间作相应的正交极化，得到

\[
E_v^2=\tau\Delta\sum_{j=1}^{16M}
\nu_j(\mathcal N_{B,j}+\mathcal N_{F,j}),
\qquad
c\kappa^{-8}\le\nu_j\le C\kappa^2.
\tag{18}
\]

频率界由 $\mathsf M$ 的最大、最小奇异值给出；玻色子与费米子零点在同一 selected 电荷的平方内配对。因此存在唯一的 fast Gaussian–Slater 柱 $P_v(b)$，慢 Clifford 因子不受限制，并且

\[
E_v^2\ge c\kappa^{-8}\tau\Delta(1-P_v).
\tag{19}
\]

这是 selected fast 核，不是十六个电荷的共同核。

## 十六电荷平均中的曲率

令

\[
\begin{split}
a_i(v)&=\gamma^iv\otimes I,\\
F_i(v)&=-\sum_j\gamma^{ji}v\otimes K_j,\\
A_r(v)&=a_r(v)-a_e(v)K_e^{-1}K_r,\qquad r\ne e.
\end{split}
\tag{20}
\]

实转置包含色空间转置。$E_v^2$ 的反对称费米子矩阵为

\[
C_E(v)=\sum_{r\ne e}(A_rF_r^{\mathsf T}-F_rA_r^{\mathsf T}),
\qquad
(E_v^2)_{\rm fermion}
=-\frac{i\tau}{2}\theta_f^{\mathsf T}C_E(v)\theta_f.
\tag{21}
\]

记 $u_i(v)=v^{\mathsf T}\gamma^iv$、$C_{ij}=[K_i,K_j]$。将 (20) 代入并保留 $K_e^{-1}$ 的左右次序，可写成

\[
\begin{split}
C_E(v)&=\sum_i(\gamma^i-u_i(v)I)\otimes K_i
+V_va_e(v)^{\mathsf T}-a_e(v)V_v^{\mathsf T},\\
V_v&=-\left(\sum_{i<j}\gamma^{ij}v\otimes C_{ij}\right)K_e^{-1}.
\end{split}
\tag{22}
\]

取一个固定实正交 spinor 基，其中八个向量属于 $\gamma^u$ 的 $+1$ 本征空间、八个属于 $-1$ 本征空间。每个基向量都有 $v^{\mathsf T}\gamma^ev=0$，其相应 selected 谱隙由对称的选择给出。记该基上的平均为 $\operatorname{Av}_{16}$。利用 $\sum_\alpha v_\alpha v_\alpha^{\mathsf T}=I$，化学势项的平均为零。

曲率项的转置步骤是

\[
\begin{split}
&\operatorname{Av}_{16}
 (V_va_e(v)^{\mathsf T}-a_e(v)V_v^{\mathsf T})\\
&\quad=-\frac1{16}\sum_{i<j}
\left(
\gamma^{ij}\gamma^e\otimes C_{ij}K_e^{-1}
+\gamma^e\gamma^{ij}\otimes K_e^{-1}C_{ij}
\right).
\end{split}
\tag{23}
\]

这里用到 $K_i^{\mathsf T}=-K_i$、$C_{ij}^{\mathsf T}=-C_{ij}$，不能用复 Hermitian 转置替代实转置。由此得到

\[
\operatorname{Av}_{16}C_E
=\sum_i\gamma^i\otimes K_i+C_{\rm curv},
\tag{24}
\]

\[
C_{\rm curv}
=\frac1{16}\sum_{r\ne e}\gamma^r\otimes[[K_e,K_r],K_e^{-1}]
-\frac1{16}\sum_{\substack{i<j\\i,j\ne e}}
\gamma^{eij}\otimes\{[K_i,K_j],K_e^{-1}\}.
\tag{25}
\]

例如 $\|C_{\rm curv}\|\le C\Delta^{-1}\sum_{i<j}\|[L_i,L_j]\|$。这个上界本身不是实际 Hamiltonian 的损失；下一节显示其精确抵消。平均玻色子平方为

\[
\operatorname{Av}_{16}(E_v^2)_{\rm boson}
=\frac12(p_z^2+|p_e^{\rm rec}|^2)
+\frac{\tau^2}{2}\sum_{i<j}|K_iz_j-K_jz_i|^2.
\tag{26}
\]

式 (26) 尚未包含背景势与 $[z,z]$ 的物理二次配对，因此不能独立当作完整法向 Hamiltonian。

另一个需要区分的对象是物理 Dirac 质量 $\mathcal D=\sum_i\gamma^i\otimes L_i$。由

\[
\operatorname{Re}(\gamma^e\mathcal D)=L_e\ge\Delta I
\tag{27}
\]

可得 $\|\mathcal D^{-1}\|\le\Delta^{-1}$，即使 $L_i$ 不交换。这个界不等于 selected 全纤维谱隙。例如 $L_e=\Delta$、$L_u=B$、其余 $L_a=0$ 时，selected 频率为

\[
\sqrt{\Delta^2+B^2}+B,\qquad
\sqrt{\Delta^2+B^2}-B.
\tag{28}
\]

较小频率随 $B/\Delta$ 增大而下降。完整残余 Gauss 耦合仍须保留。

## 完整慢势与 Gauss 行的精确抵消

记 $c_{ij}=[b_i,b_j]_{\mathfrak g}$。慢势电荷和左序 spin Gauss 项为

\[
\begin{split}
s_{{\rm pot},v}
&=-\tau\sum_{i<j}\theta_s(\gamma^{ij}v\otimes c_{ij}),\\
R_{{\rm spin},v}
&=-\sum_a\theta_f(\gamma^ev\otimes K_e^{-1}e_a)G_F(e_a),
\end{split}
\tag{29}
\]

其中 $\{e_a\}$ 是 $\mathfrak n$ 的实正交基，采用 $[G_F(u),\theta(\xi)]=i\theta([u,\xi]_{\mathfrak g})$。由于 $[e_a,c_{ij}]_{\mathfrak g}=-C_{ij}e_a$，slow/fast CAR 给出

\[
\begin{split}
[G_F(e_a),s_{{\rm pot},v}]
&=i\tau\sum_{i<j}
\theta_f(\gamma^{ij}v\otimes C_{ij}e_a),\\
\{s_{{\rm pot},v},R_{{\rm spin},v}\}
&=-i\tau\sum_{i<j,a}
\theta_f(\gamma^ev\otimes K_e^{-1}e_a)
\theta_f(\gamma^{ij}v\otimes C_{ij}e_a).
\end{split}
\tag{30}
\]

平均 spinor 外积满足

\[
\operatorname{Av}_{16}
(\gamma^ev)(\gamma^{ij}v)^{\mathsf T}
=-\frac1{16}\gamma^e\gamma^{ij}.
\tag{31}
\]

因此 (30) 的平均为

\[
-\frac{i\tau}{16}\theta_f^{\mathsf T}
\left(\sum_{i<j}\gamma^e\gamma^{ij}
\otimes K_e^{-1}C_{ij}\right)\theta_f.
\tag{32}
\]

对包含 $e,r$ 的对取矩阵反对称部，得到 $-\tfrac12\gamma^r\otimes[[K_e,K_r],K_e^{-1}]$；对不含 $e$ 的对则得到 $\tfrac12\gamma^{eij}\otimes\{[K_i,K_j],K_e^{-1}\}$。代回 (32)：

\[
\boxed{
\operatorname{Av}_{16}\{s_{{\rm pot},v},R_{{\rm spin},v}\}
=+\frac{i\tau}{2}\theta_f^{\mathsf T}C_{\rm curv}\theta_f.
}
\tag{33}
\]

它恰好抵消 (21)、(24) 中的 $-\frac{i\tau}{2}\theta_f^{\mathsf T}C_{\rm curv}\theta_f$。可能的标量收缩为零：轴向项使用 $\operatorname{Tr}K_e^{-1}[K_e,K_r]=0$，其余项使用三 gamma 矩阵的零迹。半密度漂移不属于此 pure-fast 二次费米子 sector。

再令

\[
R_{2,v}=-\tau\sum_{i<j}
\theta_s(\gamma^{ij}v\otimes[z_i,z_j]_{\mathfrak k}).
\tag{34}
\]

同一 CAR 和 gamma 正交性给出

\[
\operatorname{Av}_{16}\{s_{{\rm pot},v},R_{2,v}\}
=\tau^2\sum_{i<j}
\langle[b_i,b_j]_{\mathfrak g},[z_i,z_j]_{\mathfrak g}\rangle.
\tag{35}
\]

完整慢势与 Gauss 行恢复的是物理 fast Yukawa 矩阵和物理二次势。式 (33) 不意味着 $R_v$ 很小；式 (35) 也不是可以丢掉的正项。此处不把这些抵消延伸成未经证明的完整桥接 coercivity。

## 中心高斯柱上的不可取消源

取正则中心背景

\[
b_e=bI_m\oplus dI_\ell,\qquad
\Delta=b-d>0,\qquad
b_r=0\quad(r\ne e),
\tag{36}
\]

并使总迹为零。此时 selected 柱为标准 Gaussian–Slater 柱 $\Omega$，频率 $\mu=\tau\Delta$。令 $u$ 为慢 Clifford 向量；在物理图中可取满足残余块规范条件的慢截面。以下等式保留完整相对 $U(1)$，并在完整 native 图内计算，而非另造自由快变量模型。

写

\[
Z_{r,ab}=(x_{r,ab}+iy_{r,ab})/\sqrt2.
\tag{37}
\]

高斯概率分布下，八个 $Z_r$ 相互独立，且

\[
\mathbb E|Z_{r,ab}|^2=\sigma^2=\frac1{2\tau\Delta}.
\tag{38}
\]

令 $\Pi_{\rm mix}$ 投影到 fast fermion vacuum，以及带两个不同横向空间指标的二阶 bosonic Hermite sector。完整电荷有纤维恒等式

\[
\boxed{
\Pi_{\rm mix}\widehat Q_v(\Omega u)=R_{2,v}\Omega u.
}
\tag{39}
\]

这里慢微分尚未被删去，逐项理由如下。

* $E_v\Omega=0$，$s_v$ 作用于 $u$ 的部分只在零玻色子 sector。
* 轴向背景的 Gaussian 导数只产生同一空间指标的二次式。中心点横向背景的一阶玻色子扰动为湮灭各向同性 Gaussian 的色旋转：一阶势与动能的对称变化为零，混合 $p,z$ 系数为反对称色矩阵。因此它没有不同空间指标的二玻色子部分。
* Slater 导数在零玻色子、非真空 fast-fermion sector。
* Spin Gauss 和半密度项没有玻色子坐标。
* $z\,p_b$ 项带一个 fast Clifford 因子；作用于柱及其慢导数后具有奇 fast-fermion parity，不能进入 $\Pi_{\rm mix}$。

所以其余 native 项不改变 (39)。对独立 $r\ne s$，cross 矩阵的括号为 block diagonal。其上、下块在忽略不影响范数的相位后分别是 $Z_rZ_s^*-Z_sZ_r^*$ 和 $Z_r^*Z_s-Z_s^*Z_r$。独立复高斯收缩给出

\[
\begin{split}
\mathbb E\|Z_rZ_s^*-Z_sZ_r^*\|_{\rm HS}^2
&=2m^2\ell\,\sigma^4,\\
\mathbb E\|Z_r^*Z_s-Z_s^*Z_r\|_{\rm HS}^2
&=2m\ell^2\,\sigma^4,\\
\mathbb E\|[z_r,z_s]_{\mathfrak k}\|_{\rm HS}^2
&=2m\ell N\,\sigma^4.
\end{split}
\tag{40}
\]

不同无序空间对的协方差为零。对固定空间对，色协方差为实对称矩阵，因此 Clifford 收缩只留下 CAR 的 $1/2$，结果对慢 spinor 一致。共有 $\binom82=28$ 对，故

\[
\boxed{
\|R_{2,v}\Omega u\|^2
=\frac{7m\ell N}{\Delta^2}\|u\|^2.
}
\tag{41}
\]

若只计算两个 traceless child 的色分量，右侧为 $7N(m\ell-1)/\Delta^2$；相对 $U(1)$ 补回 (41)。完整 native 电荷必须使用后者。

该源为纯二玻色子、零 fast-fermion 激发，因而在 $E_v^2$ 的 $2\tau\Delta$ 能级上。记 $E_{v,\perp}^{-1}$ 为核正交补上的逆，则

\[
\boxed{
\|E_{v,\perp}^{-1}R_{2,v}\Omega u\|^2
=\frac{7m\ell N}{2\tau\Delta^3}\|u\|^2.
}
\tag{42}
\]

其余 native 源在 (39) 的 sector 中为零。由于 $R_{2,v}\Omega u$ 是 $E_v^2$ 的本征向量，经过 $E_{v,\perp}^{-1}$ 后仍与其余源正交。因此完整第一次 Gaussian 图修正的范数平方至少为 (42)，不能靠重排慢导数或 spin Gauss 项消去。

定义

\[
\lambda=\frac{N}{\tau\Delta^3}.
\tag{43}
\]

则 (42) 为 $\frac72\lambda M\|u\|^2$。在 balanced 情形 $M\asymp N^2$、归一化自然尺度 $\Delta\asymp N^{-1/2}$、$\tau=A^3N^{5/2}$ 下，

\[
\lambda M\asymp \frac{N^2}{A^3}.
\tag{44}
\]

所以固定 $A$ 即使足够大，也不能使单高斯的第一次图修正具有小范数。这是完整 native 源的精确计算，不是把形式余项的粗上界当作实际下界。它仍不证明实际低能态不存在，也不排除非微扰求和后的修正投影。

## 慢投影导数与正规排序

本节给出实际源估计所需的秩计数。所有算符先在同一局部固定平凡化的紧支撑光滑核上计算。记 $g=\tau\Delta$、$P=P_v(b)$、$Q=1-P$，并写

\[
E=\theta_f(Ap+\tau Fz),\qquad
E^2=g\sum_j\nu_j(N_{B,j}+N_{F,j}),
\quad c_\kappa\le\nu_j\le C_\kappa.
\tag{45}
\]

慢坐标方向记为 $h$。由 $EP=0$ 和 $P(\partial_hP)P=0$，

\[
(\partial_hP)P=-E_{\perp}^{-1}(\partial_hE)P.
\tag{46}
\]

正规形的有界条件数给出真空协方差
$\langle pp^{\mathsf T}\rangle_P\le C_\kappa gI$、
$\langle zz^{\mathsf T}\rangle_P\le C_\kappa g^{-1}I$。分别处理 $p,z$ 两项，用 CAR 和实对称玻色子协方差得

\[
\|(\partial_hE)Pf\|^2
\le C_\kappa
\left(g\|\partial_hA\|_{\rm HS}^2
+\frac{\tau^2}{g}\|\partial_hF\|_{\rm HS}^2\right)\|Pf\|^2.
\tag{47}
\]

受限色 Casimir 的作用形式为

\[
\sum_h|(\partial_hA)p|^2
\le C_\kappa N\Delta^{-2}|p|^2,\qquad
\sum_h|(\partial_hF)z|^2\le CN|z|^2.
\tag{48}
\]

这是完整色 Casimir 的子和上界。具体地，$\partial L_i$ 是单个慢色生成元的左、右乘作用；其平方和至多 $CN$。对 $L_e^{-1}L_r$ 求导只产生
$L_e^{-1}\partial L_r-L_e^{-1}(\partial L_e)L_e^{-1}L_r$，由 (4) 得 (48)；空间与 spinor 指标只有固定个数。对 cross 系数空间取迹后，

\[
\sum_h\|\partial_hA\|_{\rm HS}^2
\le C_\kappa NM/\Delta^2,\qquad
\sum_h\|\partial_hF\|_{\rm HS}^2\le C NM.
\tag{49}
\]

因此由 (19)、(46)、(47) 得到包含 Gaussian 和 Slater 两部分的完整估计

\[
\boxed{
\sum_h\|(\partial_hP)Pf\|^2
\le C_\kappa\frac{NM}{\Delta^2}\|Pf\|^2.
}
\tag{50}
\]

现在保留慢电荷 $s$ 的完整势项。由于慢、快 Clifford 反对易，只有慢微分作用于 $E$ 的系数产生混合项：

\[
C_b=\{E,s\}=-i\sum_h a_h\partial_hE,\qquad
\{a_h,a_k\}=\delta_{hk}.
\tag{51}
\]

不能把这里的 Clifford 双线性算符范数直接换成系数的 HS 范数。正确步骤是先写
$C_b=i\sum_\alpha\theta_{f,\alpha}m_\alpha$，对 $p$ 部分和 $z$ 部分分别使用慢 Clifford CAR；各部分的玻色子系数彼此可交换。于是

\[
\sum_\alpha m_\alpha^*m_\alpha
\le C_\kappa N(\Delta^{-2}p^2+\tau^2z^2).
\tag{52}
\]

在瞬时 fast Slater 极化中正规排序：

\[
C_b=\sum_j(c_j^\dagger\ell_j+\ell_j^\dagger c_j),
\qquad
\sum_j\ell_j^*\ell_j
\le C_\kappa N(\Delta^{-2}p^2+\tau^2z^2).
\tag{53}
\]

从 $m_\alpha$ 到 $\ell_j$ 是 fast 系数空间中的有界正交极化，不产生额外 $\sqrt M$。所以

\[
|\langle f,C_bf\rangle|
\le2\left(\sum_j\|c_jf\|^2\right)^{1/2}
      \left(\sum_j\|\ell_jf\|^2\right)^{1/2}.
\tag{54}
\]

结合 $E^2\ge c_\kappa gN_F$ 和
$p^2+g^2z^2\le C_\kappa g(N_B+M)$，可得

\[
\boxed{
\pm C_b
\le\left(\varepsilon+\frac{C_\kappa\lambda}{\varepsilon}\right)E^2
+\frac{C_\kappa NM}{\varepsilon\Delta^2}.
}
\tag{55}
\]

第一项使用的是 annihilator 数 $N_F$，故不产生额外的 $\varepsilon\tau\Delta M$。又因 $c_jP=0$，不同单费米子激发正交，

\[
\|C_bPf\|^2\le C_\kappa\frac{\tau NM}{\Delta}\|Pf\|^2.
\tag{56}
\]

利用精确关系 $EQsP=C_bP$，由 (19) 得

\[
\boxed{
\|QsPf\|^2\le C_\kappa\frac{NM}{\Delta^2}\|Pf\|^2.
}
\tag{57}
\]

这里对慢方向的 Clifford 收缩已在 (52) 完成，不能再用粗略 Cauchy 引入慢方向总数。式 (50) 和 (57) 的广延尺度均被保留。

## 实际低能态的源方程

在满足 (4) 的图中，令 $T_v=s_v+R_v$。对实际物理 core 上的 $f$，由 $E_vP=0$，

\[
E_vf=Q(\widehat Q_v-T_v)f.
\tag{58}
\]

对任意 $\eta>0$，立即有

\[
c\kappa^{-8}\tau\Delta\,\|Qf\|^2
\le(1+\eta)\|\widehat Q_vf\|^2
+(1+\eta^{-1})\|QT_vf\|^2.
\tag{59}
\]

更适合后续修正投影的形式是精确方程

\[
\boxed{
Qf+E_{v,\perp}^{-1}QT_vf
=E_{v,\perp}^{-1}Q\widehat Q_vf,
}
\tag{60}
\]

从而

\[
\left\|Qf+E_{v,\perp}^{-1}QT_vf\right\|^2
\le\frac{C\kappa^8}{\tau\Delta}\|\widehat Q_vf\|^2.
\tag{61}
\]

这是对实际态的控制，但控制的是保留完整源的图残差。将左边替换为 $\|Qf\|^2$ 需要新估计，不能由低能直接推出。写 $f=Pf+\xi$ 后，

\[
\xi+E_{v,\perp}^{-1}QT_vQ\,\xi
=E_{v,\perp}^{-1}Q\widehat Q_vf
-E_{v,\perp}^{-1}QT_vPf.
\tag{62}
\]

其中 $T_vPf$ 包括投影的慢导数，$T_v\xi$ 包括全部未知桥接动力学。这里没有假定左侧算符可逆或其扰动范数小于一。

还可以使用上一节消去独立的慢电荷范数。对 $\xi=Qf$，精确平方恒等式为

\[
\|E_v\xi\|^2+\|Qs_v\xi\|^2+\langle\xi,C_b\xi\rangle
=\|Q\widehat Q_vf-QR_vf-Qs_vPf\|^2.
\tag{63}
\]

先固定小 $\varepsilon$，再要求 $\lambda\le c_\kappa$，可吸收 (55) 中的 $E_v^2$ 项。结合 (57) 和谱隙，

\[
\boxed{
\|Qf\|^2
\le\frac{C_\kappa}{\tau\Delta}
 \bigl(\|\widehat Q_vf\|^2+\|R_vf\|^2\bigr)
+C_\kappa\lambda M\|f\|^2.
}
\tag{64}
\]

式 (64) 没有吸收 $\lambda M$，也没有删掉 $R_v$。它控制了慢投影导数的收缩方式，但在 balanced 固定 $A$ 尺度上不推出裸 Gaussian 质量接近一。式 (42) 表明这里的广延尺度确实有完整 native 源支撑。

若实际态由标量 $\chi$ 进入此图，必须使用

\[
\widehat Q_v(U\chi\psi)
=U\bigl(\chi Q_{v,\tau}\psi+[Q_{v,\tau},\chi]\psi\bigr).
\tag{65}
\]

所以 (61)、(64) 不隐藏进入硬谱隙区的 IMS 损失。所有式子先在共同 core 上成立，再在相关 joint graph domain 中闭合，不凭形式分解扩大定义域。

取物理半径 $R_0=AN^{5/6}$，归一化后 $\tau=R_0^3$、$q_\tau=R_0^2q_{\rm original}$。如果某个实际图还满足 $\Delta\asymp\delta N^{-1/2}$ 和固定 $\kappa$，则 $q_{\rm original}=O(N^{-1})$ 给出

\[
\frac{q_\tau}{\tau\Delta}
=O\!\left(\frac1{A\delta}N^{-4/3}\right).
\tag{66}
\]

这使 (61) 的实际电荷残差很小；同时 $\lambda\asymp(A\delta)^{-3}$，高斯图源仍为 $\lambda M$。两者衡量不同对象，并不矛盾。第 56 批没有提供该宏观硬谱隙，故 (66) 不能直接套到其全部切口上。

## 后续接口

本批没有得到 $o(N^{-1})$ 的总桥接与平方连接预算，没有构造 canonical child 低能态，也没有判定正点谱的有限质量聚点问题。

可继续使用的精确接口是 (33)、(35)、(60) 和 (64)：先保留完整 child/Gauss 行完成曲率抵消，再在相容物理图中处理非线性 $R_2$ 源及慢投影连接。一个能用在第 56 批实际保留态上的后续结果，仍须同时解决硬切口进入成本或平滑相容替代，以及 (42) 量化的广延修正。不能只证明逐个快模的局部修正小，也不能把硬投影的几何小秩当作电荷误差小。

本批只新增本文件。推导使用本单元的规范算符定义和本批的代数、Gaussian 计算；未使用外部文献、数值实验或其他研究单元。

## Fifty-eighth-batch continuation

The [unitary normal-subspace continuation](binary-dressed-normal-band.md) constructs a common first-column correction with a small occupation density, gives an exact actual Yukawa binomial band and its extensive overlap loss, and controls one specified four-fermion connection normal form. These results do not make the complete dressed Hamiltonian band or the actual low-energy entry theorem unconditional. The hard axis gap, full conjugated remainders and growing total occupation remain explicit.
