# 第 66 批：完整候选的慢度量与共同速度修正

## 结论与边界

本批继续[第 65 批的实际候选](binary-wide-tube-correction.md)，始终考察同一个 $FWU_BJu$，保留非中心慢曲率、Gauss 重构、全部慢连接和有限耦合余项。新增结果有三项。

* 完整剩余形式 $q_{\mathcal R}$ 的慢二阶主符号严格含有正矩阵 $\mathsf G_d$。在自然宽度管域上，$0\le\mathsf G_d\le C\lambda I$，而其坐标迹与 $\lambda M I$ 可比。这是实际有限耦合结论；减去一个纯快静态源不会改变它。
* 中心处，实际 Gauss 速度列与 BF 变换后的慢 Clifford 速度列相加，确实属于同一个快超荷像。全部十六电荷共享一个正规修正 $Y_\Delta(p)$。其完整 Hermitian Gram 给出精确范数；在 balanced 自然 child 支撑上，$\|Y_\Delta(-i\partial)u\|^2\ge cN^2/(A^4L^2)$。因此该一阶图列不能按小范数加法使用。
* 实际 child 算子半径的径向 Ward 方程含有角向输运交换子，并存在谱分支切换墙的通量。角向交换子的主符号在物理 Clifford 模块上不定号，不能从此前的径向单调性论证推出第 65 批所需的容量条件。

第二项只排除指定的一阶小范数叠加；它不排除含慢动量的真正重求和，也不排除全阶低能候选。第三项不是实际零模反例。完整 $q_{\mathcal R}=O(N^{-1})$ 仍未证明，更未得到正点谱原子。以下新增推导尚待独立复核。

## 实际候选与完整剩余行

沿用同一物理图、三角 frame 和原生 Clifford 规范：

\[
\begin{gathered}
N=m+\ell,\qquad M=m\ell,\qquad
\mu=\tau\Delta,\qquad
\lambda=\frac{N}{\tau\Delta^3},\\
\Delta_0\le\Delta\le2\Delta_0,\qquad
\eta(b)=\|L_e/\Delta-I\|
+\sum_{r\ne e}\|L_r/\Delta\|
\le L\lambda_0^{1/3}\le\eta_0,\\
F=F_BF_F,\qquad W=e^Se^T,\qquad
\mathcal J_d(b)=F(b)W(b)U_B(b)J .
\end{gathered}
\tag{1}
\]

$L$ 是固定常数，$\eta_0$、$\lambda_0=N/(\tau\Delta_0^3)$ 充分小。$\mathcal J_d$ 是从完整慢 Clifford 模块到完整快、慢纤维的等距嵌入；并未选择慢自旋向量。第 65 批的自然宽度比较允许这一支撑，不能再改成第 64 批排除的 $\eta^2\lesssim\lambda$ 窄管。

为避免物理超荷与无量纲超荷混淆，本节把第 65 批的中心无量纲电荷写作 $\widehat E_\alpha$，四玻色源写作 $\widehat{\mathcal A}_\alpha^0$。定义

\[
\begin{aligned}
\mathcal Z_\alpha
&=FW\sqrt\mu\,
(\widehat E_\alpha-\widehat{\mathcal A}_\alpha^0)U_BJ,\\
\Psi&=\mathcal J_du,\\
q_{\mathcal R}[u]
&=\frac1{16}\sum_\alpha
\|Q_{\tau,\alpha}\mathcal J_du-\mathcal Z_\alpha u\|^2 .
\end{aligned}
\tag{2}
\]

这与第 65 批的定义完全相同，只把左侧幺正移回物理空间。$\mathcal Z_\alpha$ 不含慢微分。它虽然经过快微分和快输运，仍然是依赖 $b$ 的纤维映射。

把实际电荷按左序写成
$Q_{\tau,\alpha}=\sum_h P_{\alpha h}(b,z)p_h+Q_{\alpha,0}(b)$，其中 $h$ 遍历两个 child 与相对中心的全部九维慢坐标。$Q_{\alpha,0}$ 保留全部快微分和乘法项。则

\[
\begin{aligned}
\mathcal L_{\alpha h}&=P_{\alpha h}\mathcal J_d,\\
\mathcal D_\alpha
&=\sum_hP_{\alpha h}(-i\partial_h\mathcal J_d)
+Q_{\alpha,0}\mathcal J_d-\mathcal Z_\alpha,\\
q_{\mathcal R}[u]
&=\frac1{16}\sum_\alpha
\left\|\sum_h\mathcal L_{\alpha h}p_hu+\mathcal D_\alpha u\right\|^2 .
\end{aligned}
\tag{3}
\]

式 (3) 是完整有限耦合行，不是截断展开。特别地，$\partial_h\mathcal J_d$ 同时微分 $F,W,U_B$；$\mathcal D_\alpha$ 包含非中心普通法向缺陷、child 曲率、慢势、轨道 spin、密度项及所有既有 Duhamel 余项。以下提取慢主符号时没有删除这些零阶行。

还可以直接用[第 62 批的完整物理动能](binary-native-clifford-return.md#重构轨道动量)看见同一结构。令

\[
\begin{aligned}
D_h&=-i\partial_h\mathcal J_d,\\
\mathcal C_d
&=\mathsf A p_z\mathcal J_d
+\sum_h\mathsf B_hD_h-\mathcal J_{\rm spin}\mathcal J_d .
\end{aligned}
\tag{4}
\]

在原密度平坦化物理图上，有精确形式

\[
\begin{aligned}
q_\tau[\mathcal J_du]
={}&\frac12\sum_h\|\mathcal J_dp_hu+D_hu\|^2
+\frac12\|(p_z\mathcal J_d)u\|^2\\
&+\frac12\left\|\sum_h\mathsf B_h\mathcal J_dp_hu
+\mathcal C_du\right\|^2
+\langle u,\mathcal J_d^*(V_B+Y)\mathcal J_du\rangle .
\end{aligned}
\tag{5}
\]

$\mathcal J_{\rm spin}=K_e^{-1}G_{\rm off}^{\rm spin}$，与第 62 批的左序约定一致。全部 Gauss 重构先进入完整平方，再使用 (5)；没有将作用于中间态的 Gauss 算符设为零。式 (5) 的势及 Yukawa 可能与正动能发生大幅抵消，故不能从其正动能部分推断总能量下界。

## 有限耦合慢度量

慢重构系数的实际表达为

\[
\mathsf B_{(r,q)}
=-K_e^{-1}[z_r,q]_{\mathfrak n}\quad(r\ne e),
\qquad
\mathsf B_{(e,q)}=0,
\qquad
\|\mathsf B(b,z)\|
\le\frac{C\zeta(z)}{\Delta},
\tag{6}
\]

其中 $\zeta^2=\sum_{r\ne e}\|Z_r\|_{\rm op}^2$，$q$ 是完整慢色空间的 trace-orthonormal 基，包括相对 $U(1)$。定义坐标与慢 Clifford 模块上的正矩阵

\[
(\mathsf G_d)_{hk}
=\mathcal J_d^*\mathsf B_h^*\mathsf B_k\mathcal J_d .
\tag{7}
\]

由 (5)，且 (2) 减去的源不含慢微分，$q_\tau[\mathcal J_du]$ 和 $q_{\mathcal R}[u]$ 具有相同的慢二阶主符号：

\[
\boxed{
\sigma_2(q_{\mathcal R})(b,p)
=\frac12|p|^2I
+\frac12\mathcal J_d^*|\mathsf B(b,z)p|^2\mathcal J_d .
}
\tag{8}
\]

这是对实际有限耦合候选的恒等式。坐标形式矩阵为 $(I+\mathsf G_d)/2$；若从超荷行逐项展开，反对称导数项会返回连接及零阶行，不能额外算入二阶符号。

第 65 批的具体候选满足对任意慢 Clifford 向量 $\xi$ 一致的占据界

\[
\langle WU_BJ\xi,\mathcal N WU_BJ\xi\rangle
\le C\lambda M\|\xi\|^2 .
\tag{9}
\]

在参考实坐标 $x$ 中，快玻色维数为 $d_f=16M$。若 $n=\langle N_B\rangle$，CCR 给出

\[
\langle|x|^2\rangle=n+\frac{d_f}{2}
+\operatorname{Re}\sum_a\langle a_a^2\rangle,
\qquad
\left|\sum_a\langle a_a^2\rangle\right|
\le\sqrt{n(n+d_f)} .
\tag{10}
\]

由 (9)，对充分小的固定 $\lambda$，(10) 上下都与 $M\|\xi\|^2$ 可比。三角 Gaussian frame 的坐标变换与 $\mu^{-1/2}I$ 一致可比，故

\[
c\frac M\mu I
\le\mathcal J_d^*|z|^2\mathcal J_d
\le C\frac M\mu I .
\tag{11}
\]

这里的下界不要求多体态与参考真空接近。第 65 批输运的矩阵范数增长界、第 63 批 $e^S$ 的有限传播以及三角 frame 的矩阵词界还给出

\[
\mathcal J_d^*\zeta^2\mathcal J_d
\le C\frac N\mu I .
\tag{12}
\]

具体地，初始 Gaussian 在 $C\sqrt N$ 以上的矩阵范数尾有 Gaussian 衰减；输运只乘固定因子，$e^S$ 只加入已有有限传播半径。对完整尾积分即得 (12)，而不是仅从一个固定阈值的漏失概率推断二阶矩。常数对全部慢自旋一致。

对任意慢自旋向量组 $(\xi_h)$，先在物理 $z$ 上使用 (6)，再用 (12)，得到

\[
\left\|\sum_h\mathsf B_h\mathcal J_d\xi_h\right\|^2
\le\frac C{\Delta^2}\sum_h
\langle\xi_h,\mathcal J_d^*\zeta^2\mathcal J_d\xi_h\rangle
\le C\lambda\sum_h\|\xi_h\|^2 .
\tag{13}
\]

因此这里没有逐坐标求和所造成的额外 $M$ 因子。

另一方面，完整慢色 Casimir 为

\[
\sum_q\|[z_r,q]\|_{\rm HS}^2=N|z_r|^2 .
\tag{14}
\]

两个 child 的贡献系数是 $m-1/m$ 与 $\ell-1/\ell$，相对 $U(1)$ 的贡献是 $N/M$，三者之和恰为 $N$。在管域上，$K_e^*K_e$ 与 $\Delta^2I$ 一致可比。将 (14) 用于 (7)，再用 (11)，可得本节的实际度量界：

\[
\boxed{
0\le\mathsf G_d\le C\lambda I,
\qquad
c\lambda M I
\le\operatorname{tr}_{h}\mathsf G_d
\le C\lambda M I .
}
\tag{15}
\]

在 balanced 分块中，慢坐标维数与 $M$ 同阶，所以该非零度量的平均大小与 $\lambda$ 同阶。改变纤维相位只会共轭其慢自旋矩阵；减去任何纯快静态列也不会改变 (8)。更换纤维态可以改变度量，但对满足 (9) 的本候选不能将其压成零。

式 (15) 不是质量尺度低能的障碍：若其余项能完成相应 supersymmetric 有效算符，$O(\lambda)$ 的相对慢动能修正仍可能相容于低能。它要求后续共同正规形保留该度量及其连接，或用真正含慢动量的变换处理；仅再次消去静态快列不足以完成这一工作。

## 中心共同速度方程

本节只取中心的一阶普通速度列，不把它等同于 (3) 的完整有限耦合系数。记物理归一化中心快超荷为
$E_\alpha=\sqrt\mu\,\widehat E_\alpha$。在共同正规列及物理 oscillator 核上使用

\[
E_\alpha J=0,\qquad
\frac1{16}\sum_\alpha E_\alpha^2=\mu\mathcal N .
\tag{16}
\]

取单位实 spinor $v$，写 $K_e=\Delta J_{\rm col}$、$K_r=0$。慢协向量 $p=(p_i)_{i=1}^9$ 包括全部 child 与相对中心方向。完整 Gauss 重构与慢 principal 列分别是

\[
\begin{aligned}
a_v(p)&=\theta_s\!\left(\sum_i\gamma^iv\otimes p_i\right),\\
R_v^\partial(p)
&=-\theta_f\!\left(
\gamma^ev\otimes K_e^{-1}
\sum_{r\ne e}[z_r,p_r]\right).
\end{aligned}
\tag{17}
\]

采用与 $E_vJ=0$ 一致的 sea 方向，
$\theta_f((\gamma^e\otimes J_{\rm col})w)J=i\theta_f(w)J$，于是

\[
R_v^\partial(p)J
=\frac{i}{\Delta}\theta_f\!\left(
v\otimes\sum_r[z_r,p_r]\right)J .
\tag{18}
\]

已接受的 BF 生成元满足
$SJ=-H_{\rm mix}J/(2\mu)$，其中
$H_{\rm mix}=-i\tau\sum_r\theta_f^{\mathsf T}
(\gamma^r\otimes\operatorname{ad}_{z_r})\theta_s$。完整慢 Clifford CAR 给出

\[
[a_v(p),S]J
=-\frac{i}{2\Delta}\theta_f\!\left(
\sum_{i,r}\gamma^r\gamma^iv\otimes[z_r,p_i]\right)J .
\tag{19}
\]

这里不投影慢 Clifford 模块。将 (18)、(19) 相加，使用
$2\delta_{ir}-\gamma^r\gamma^i=\gamma^i\gamma^r$，便得到实际首阶速度列

\[
\boxed{
V_v(p)J
:=(R_v^\partial(p)+[a_v(p),S])J
=\frac{i}{2\Delta}\theta_f\!\left(
\sum_{i,r}\gamma^i\gamma^rv\otimes[z_r,p_i]\right)J .
}
\tag{20}
\]

式 (20) 包括 $i=e$ 的慢轴方向。仅保留原生 Gauss 行或仅保留慢 Clifford 的 BCH 行，都不会得到这一共同表达式。

令 $J_b$ 为已接受的共同首 jet 真空嵌入，在计算点取平行 Berry 规范，定义

\[
C_h=(1-JJ^*)\partial_hJ_b|_{\rm axis},
\qquad C(p)=\sum_hp_hC_h,\qquad
J^*C_h=0,\qquad \mathcal NC_h=2C_h .
\tag{21}
\]

纵向 $C_h$ 是 $2B\,0F$ 列，横向是 $0B\,2F$ 列。必须微分包含重构 $p_e$ 的完整线性快超荷。写
$T_{p_i}z=[p_i,z]=-[z,p_i]$，利用 $p_zJ=i\mu zJ$，得到

\[
\begin{aligned}
(\partial_pE_v)J
&=\theta_f\!\left[
-\gamma^evK_e^{-1}\sum_rT_{p_r}(i\mu z_r)
-\tau\sum_{i,r}\gamma^{ir}v\,T_{p_i}z_r
\right]J\\
&=\tau\theta_f\!\left(
\sum_{i,r}\gamma^i\gamma^rv\otimes[z_r,p_i]\right)J .
\end{aligned}
\tag{22}
\]

这里第二行再次使用 sea 关系及
$\gamma^{ir}+\delta_{ir}=\gamma^i\gamma^r$。共同首 jet 恒等式
$(\partial_pE_v)J+E_vC(p)=0$ 与 (20)–(22) 给出

\[
\boxed{
V_v(p)J=-\frac{i}{2\mu}E_vC(p),
\qquad
Y_\Delta(p):=\frac{i}{2\mu}C(p),
\qquad E_vY_\Delta(p)=-V_v(p)J .
}
\tag{23}
\]

同一个 $Y_\Delta(p)$ 同时解全部十六方程。它是正规解：$J^*Y_\Delta=0$。在物理 oscillator 形式域内，该正规解唯一，因为两个解之差落在全部 $E_\alpha$ 的共同核中，而 (16) 将共同核限制为 $J$。

使用[已接受的完整速度 Gram](binary-vacuum-correction.md)，有

\[
C_{i,q}^*C_{j,q'}
=\delta_{ij}\frac2{\Delta^2}
\operatorname{Tr}_{\mathbb C^M}(\Delta_q\Delta_{q'})I .
\tag{24}
\]

这是完整 Hermitian Gram，不仅是实协向量上的二次型。颜色二次型在两 child 及相对中心上的特征值依次为 $\ell,m,N$。因此定义

\[
\mathcal G(p)=
\ell\sum_i\|p_{m,i}\|_{\rm HS}^2
+m\sum_i\|p_{\ell,i}\|_{\rm HS}^2
+N\sum_ip_{c,i}^2 ,
\tag{25}
\]

便有

\[
\boxed{
\begin{aligned}
C(p)^*C(p)&=\frac{2\mathcal G(p)}{\Delta^2}I,\\
Y_\Delta(p)^*Y_\Delta(p)
&=\frac{\mathcal G(p)}{2\tau^2\Delta^4}I,\\
\frac1{16}\sum_\alpha
(V_\alpha(p)J)^*(V_\alpha(p)J)
&=\frac{\mathcal G(p)}{\tau\Delta^3}I
\le\lambda|p|^2I .
\end{aligned}
}
\tag{26}
\]

最后一式使用 $\mathcal NC(p)=2C(p)$ 及 (16)。式 (26) 的速度预算相对于正慢动量平方，不能直接把右端替换成含势抵消的完整 $q_{\rm slow}$。

## 自然尺度的一阶范数屏障

固定 $\Delta$，定义左序冻结算子

\[
Y_\Delta(-i\partial)u
=\frac{i}{2\mu}\sum_h C_h(-i\partial_hu).
\tag{27}
\]

由 (24) 的完整复 Gram，即使各 $\partial_hu$ 是不同的慢自旋向量，仍有精确恒等式

\[
\boxed{
\|Y_\Delta(-i\partial)u\|^2
=\frac1{2\tau^2\Delta^4}
\left[
\ell\sum_i\|\partial_{m,i}u\|^2
+m\sum_i\|\partial_{\ell,i}u\|^2
+N\sum_i\|\partial_{c,i}u\|^2
\right].
}
\tag{28}
\]

现在取 $m,\ell\asymp N$、$\|u\|=1$。实际自然算子半径支撑
$\rho_m,\rho_\ell\le L N^{1/3}$ 蕴含
$|y_{\rm child}|^2\le CL^2N^{5/3}$。child 实维数为
$D_{\rm child}=9(m^2+\ell^2-2)\asymp N^2$。对完整 Hilbert 空间值 $u$ 积分分部并使用 Cauchy–Schwarz，

\[
\left(\sum_h\|\partial_hu\|^2\right)
\left(\sum_h\|y_hu\|^2\right)
\ge\frac{D_{\rm child}^2}{4},
\qquad
K_{\rm child}[u]\ge cL^{-2}N^{7/3}.
\tag{29}
\]

只在 child 坐标中求和即可；相对中心及 Clifford 变量可作为值空间。因而在 canonical $\tau=1$、$\Delta=AN^{1/3}$ 上，(28) 给出

\[
\boxed{
\|Y_\Delta(-i\partial)u\|^2
\ge\frac{cN^2}{A^4L^2}.
}
\tag{30}
\]

所以固定 $A,L$ 时，这个唯一中心一阶正规列在真实自然支撑上随秩增长，不能把 $(J+Y_\Delta(-i\partial))u$ 作为接近 $Ju$ 的小范数图列。即使另行归一化该和，慢导数再次作用于 $Y_\Delta u$ 的项也不能按小误差丢弃。

这是对指定构造的严格限制。它没有排除动量依赖的幺正重求和、非小图列或其他完整物理态，也没有把 child 正动能下界改写成总能量下界。它与 (15) 相容：$O(\lambda)$ 的速度符号系数乘在自然尺度上很大的正动量上，不能仅凭 $\lambda$ 小断言态向量修正小。

## 保留有限耦合与非中心项

中心同解 (23) 不是当前完整 $W,U_B$ 的首阶截断替代品。令 $A_v(p)=a_v(p)+R_v^\partial(p)$，则完整 Duhamel 恒等式为

\[
\begin{aligned}
e^{-S}A_v(p)e^S
&=a_v(p)+R_v^\partial(p)+[a_v(p),S]
+\mathcal V_v(p),\\
\mathcal V_v(p)
&=\int_0^1e^{-tS}
\left(
[R_v^\partial(p),S]
+(1-t)[[a_v(p),S],S]
\right)e^{tS}\,dt .
\end{aligned}
\tag{31}
\]

故完整中心速度系数还包含
$U_B^*e^{-T}(a_v+R_v^\partial+[a_v,S]+\mathcal V_v)e^TU_B$。不能把 $e^T,U_B$ 对速度列的作用或 (31) 的积分改成零。

将 $p$ 换成慢微分后，还会出现 $\partial C_h$、非中心普通电荷的共同真空缺陷、慢势交换子及全部 frame 连接。尤其，第 65 批给出的新增连接精确为

\[
U_B^*\partial_{c_e}U_B
=-\frac{3\kappa}{\Delta}T_B,
\qquad \kappa^2=\frac NM,
\qquad \partial_{b_\perp}U_B=0 .
\tag{32}
\]

这些项全部仍在 (3) 的 $\mathcal D_\alpha$ 中。在 $\eta\asymp\lambda^{1/3}$ 上，其共同 supersymmetric 闭合尚未建立。第 65 批的实际比较
$|q_\tau[\Psi]-q_{\mathcal R}[u]|
\le2\sqrt{q_{\mathcal R}[u]\mathcal E_B[u]}+\mathcal E_B[u]$
继续成立，但没有因此得到 $q_{\mathcal R}$ 的质量尺度估计。

## 实际算子半径的径向方程

本节考察 canonical $SU(k)$ child，$k\ge2$。不假定实际共同零模已经证明存在。若给定这样的物理输入，考察它能否提供第 65 批的自然半径容量条件。

令

\[
\rho(X)=\left(\sum_i\|X_i\|_{\rm op}^2\right)^{1/2},
\qquad c=1-\frac1k,\qquad D=9(k^2-1).
\tag{33}
\]

在正则谱片上，$|\nabla\rho|^2=c$。写

\[
X=r\omega,\quad \rho(\omega)=1,\quad
n=\nabla\rho,\quad
v=n-c\omega,\quad
\Sigma=\{\rho=1\}.
\tag{34}
\]

由 $\omega\cdot n=1$，$v$ 是 $\Sigma$ 的切向量。$k\ge3$ 时它一般不为零。与 Hilbert–Schmidt 球面不同，算子半径的法向流与伸缩流并不一致；不能把两种径向分解互换。

将完整实际电荷写成

\[
Q_\alpha=-i\sum_A C_{\alpha A}\partial_A+V_\alpha(X),
\qquad
\{C_{\alpha A},C_{\alpha B}\}=\delta_{AB},
\tag{35}
\]

其中 $V_\alpha$ 保留完整二次势电荷。使用半密度
$w(r,\omega)=r^{(D-1)/2}u(r\omega)$ 和
$d\nu_\Sigma=dS/\sqrt c$，实际推前密度为
$p(r)=\|w(r)\|_\Sigma^2$。

定义切向微分及角向电荷

\[
\begin{aligned}
T_A&=(e_A-\omega n_A)\cdot\nabla_\Sigma,\\
L_\alpha
&=-i\sum_A C_{\alpha A}T_A
+\frac{i(D-1)}2C_\alpha(n).
\end{aligned}
\tag{36}
\]

由于 $\operatorname{div}_\Sigma T_A=-(D-1)n_A$，$L_\alpha$ 在正则片的紧支撑核上形式自伴。完整半密度电荷是

\[
Q_\alpha^{\rm hd}
=-iC_\alpha(n)\partial_r+r^{-1}L_\alpha+r^2V_\alpha(\omega).
\tag{37}
\]

直接用 CAR 和 Hessian 的对称性计算，可得

\[
\boxed{
\{C_\alpha(n),L_\alpha\}
=T_v:=-i\left(v\cdot\nabla_\Sigma
+\frac12\operatorname{div}_\Sigma v\right),
\qquad
\operatorname{div}_\Sigma v=\Delta\rho-c(D-1).
}
\tag{38}
\]

例如，反对易子的微分主部是 $-i\sum_A n_AT_A=-iv\cdot\nabla_\Sigma$；零阶项是
$-\frac i2\Delta\rho+\frac i2c(D-1)$。同一个 $T_v$ 出现在每个超荷中，所以十六电荷平均不会消去它。

令

\[
A_\rho=\frac1{16}\sum_\alpha\frac i c[C_\alpha(n),L_\alpha],
\qquad
B_\rho=\frac1{16}\sum_\alpha\frac{2i}{c}C_\alpha(n)V_\alpha .
\tag{39}
\]

二者在同一局部核上形式自伴。$B_\rho$ 的自伴性来自实际 gamma trace：
$\sum_\alpha\{C_\alpha(n),V_\alpha\}=0$，即
$\operatorname{Tr}(\Gamma^i\Gamma^{jk})=0$。

若 $u$ 是实际共同零模，乘 (37) 以 $2iC_\alpha(n)/c$ 并平均，得到正则片内的实际微分方程

\[
\boxed{
\partial_{\log r}w
=-\left(A_\rho+\frac i cT_v+r^3B_\rho\right)w .
}
\tag{40}
\]

没有在这里用标量径向模型替代原方程。设 $\mathcal H(r)=A_\rho+r^3B_\rho$。在角向分部积分无边界项的域上，令
$\beta=\langle\mathcal H\rangle_w$，有

\[
\begin{aligned}
\frac{d\log p}{d\log r}&=-2\beta,\\
\frac{d\beta}{d\log r}
&=3r^3\langle B_\rho\rangle_w
-2\operatorname{Var}_w(\mathcal H)
+\frac i c\langle[T_v,\mathcal H]\rangle_w .
\end{aligned}
\tag{41}
\]

式 (41) 是对应无边界计算的 Ward 公式；实际全局算子半径有谱墙，不能直接把它宣布为全球无边界恒等式。若只积分一个正则片，第一行还含输运通量
$-c^{-1}\int_{\partial\Sigma_{\rm patch}}(v\cdot\nu)|w|^2\,dS$
（未除以片内 $p$ 前），第二行也必须保留相应 Green 边界项。下节给出包含墙贡献的全球分布表达。

## 角向符号与谱墙

新增交换子的符号不是纯粹的抽象可能性。取 $k\ge3$，
$X_i=a_iH$、$\sum_i a_i^2=1$、$a_i>0$，其中 $H$ 是 traceless diagonal，最大特征值 $1$ 唯一，其他特征值绝对值小于一。取 Cartan 形状方向
$\delta X_i=a_iZ$，满足
$\operatorname{Tr}Z=0$、$Z_{11}=0$、$\|Z\|_{\rm HS}=1$。

此时 $n_i=a_i(P_1-I/k)$ 沿该形状方向保持不变，而 $v$ 的形状作用是 $-c$ 倍伸缩。相应主符号为

\[
\begin{aligned}
\sigma(i[T_v,A_\rho])(Z)&=c\,\sigma(A_\rho)(Z),\\
\sigma(A_\rho)(Z)
&=\frac{i}{8c}\sum_{\beta=1}^{16}
\theta_\beta(P_1-I/k)\theta_\beta(Z)
=\frac{\mathcal N_{\rm Cartan}-8}{8\sqrt c}.
\end{aligned}
\tag{42}
\]

这里 $P_1-I/k$ 与 $Z$ 正交，前者范数为 $\sqrt c$。将这两组实际 Cartan Clifford 生成元配成十六个复模，就得到最后一式。vacuum 与 top 极化分别给负、正特征值；两者均为偶 parity、Spin(9) singlet 的 Cartan 极化，且 Cartan 色荷为零。因此这些物理对称性不提供所需的固定符号。该计算是局部物理算子的符号障碍，不声称这些局部极化本身构成全局零模。

此外，在 $\lambda_{\max}(X_i)=-\lambda_{\min}(X_i)$ 的简单端点切换墙上，$n$ 发生跳跃。例如 $k=3$、$H=\operatorname{diag}(a,0,-a)$ 时，两侧端点法向分别为
$n_+=P_1-I/3$、$n_-=-P_3+I/3$。物理 Gauss 条件不要求态在这种墙上消失。

半径 $\rho$ 是凸函数，故其分布 Laplacian 是正 Radon 测度。上述简单切换墙在 $\Delta\rho$ 中的表面系数为

\[
\frac{\|X_i\|_{\rm op}}{\rho}\sqrt{2-\frac4k}.
\tag{43}
\]

这是两个梯度分支之差的法向跳跃；不能在微分径向 Ward 方程时删除。第 65 批的一阶 Lipschitz cutoff 恒等式并不微分 $n$，因此不受该问题影响。

对足够正则的实际态，定义包含全部角向积分与墙 trace 的推前分布

\[
a=\rho_*(|u|^2\,d\Delta\rho),\qquad
b=\rho_*\!\left(
\operatorname{Re}\langle u,\nabla\rho\cdot\nabla u\rangle\,dX
\right).
\tag{44}
\]

对 $\operatorname{div}(|u|^2\nabla\rho)$ 使用分布分部积分，得到不遗漏谱墙的全球表达

\[
\boxed{c\,p'=a+2b.}
\tag{45}
\]

若 $u$ 是实际零模，则 $H_ku=0$，其中
$H_k=-\frac12\Delta+V_B+Y$；椭圆正则性允许在紧集内使用上述 trace。再对 $b$ 求分布导数，得到

\[
\boxed{
c\,p''-a'
=2\rho_*(|\nabla u|^2\,dX)
+4\rho_*(\langle u,(V_B+Y)u\rangle\,dX).
}
\tag{46}
\]

式 (46) 的右侧仍包含实际条件角向分布和费米矩阵，不能闭成仅依赖 $p$ 的已知符号函数。对于一般形式域 near-zero 输入，(45) 可先在光滑近似上使用；涉及 $d\Delta\rho$ 的 trace 必须有相应局部控制，不能从总形式能量小自动推出。

若给定 near-zero 输入，局部方程 (40) 带有源 $\mathcal R$。令
$g_Q(r)=16^{-1}\sum_\alpha\|Q_\alpha^{\rm hd}w(r)\|_\Sigma^2$，则

\[
\|\mathcal R(r)\|_\Sigma^2
\le\frac{2r^2}{c}g_Q(r),
\qquad
\int g_Q(r)\,dr=q_k[u].
\tag{47}
\]

这是由 $\|C_\alpha(n)\|^2=c/2$ 与平均的 Cauchy–Schwarz 不等式直接得到的实际源预算。它可接第 65 批的局部电荷质量条件，却不控制 (41) 的角向交换子，也不代替谱墙 trace。

## 继续所需的输入

本批没有再引入一个仅消指定快 Taylor 列的构造。式 (3)、(5)、(15) 明确给出同一实际候选完整剩余形式必须处理的慢度量与连接。式 (23) 证明中心速度源具有共同十六电荷解，式 (30) 则说明该解必须进入真正的慢动量重求和或其他非小范数机制，不能在自然质量尺度按一次小图列使用。

对 child 输入，第 65 批的容量标准仍然精确：自然壳层上的 $F(R_1)\int_{R_1}^{R_2}p(r)^{-1}\,dr$ 需要达到 $k$ 的量级，并同时控制壳内电荷质量。式 (38)–(47) 指明原方程尚缺的实际信息是角向输运交换子和谱墙条件 trace；既没有证明这些信息足够，也没有证明容量标准不成立。

因此当前最具体的下一步是含慢动量、保留完整度量和非中心曲率的共同正规形，以及真实 child 的上述条件角向控制。此前所有有限耦合源余项仍保留，完整质量尺度候选与原点谱存在性问题均未闭合。

## Sixty-seventh-batch continuation

The [sixty-seventh-batch velocity resummation](binary-velocity-resummation.md) completes the longitudinal correction by a genuine Fourier--metaplectic unitary and retains the full ordinary-child model. Its new curvature cost, clipping source and exact full physical remainder remain visible. The actual child small-radius mass and capacity bounds also identify a lower-side natural-radius restriction.
