# 第 69 批：完整首阶动量源与实际通道障碍

## 结论与边界

本批继续[第 68 批的完整新列](binary-full-velocity-curvature.md)。首个新增结果是完整首阶 $2B0F$ 物理列的正范数：合并所有 BF gamma 通道、动量连接和 Gaussian 二阶背景连接后，这一列在慢动量零点仍不能取消。下界对整个慢 Clifford 模块成立，使用真正的快激发投影，不再只是算符系数投影。

第二个结果改变了 child 容量路线的下一步。在秩 $k-1$ 的实际零模存在且具有所述矩条件时，可以构造误差为 $o_k(R^{-2})$ 的真实 singleton 远通道。它使秩 $k$ 的任何全物理外区 inverse-square 形式下界都满足 $\gamma_k\le C_\varphi(k-1)/k$，其中 $C_\varphi$ 与秩无关。因此，在这些子零模存在的无界秩序列上，第 68 批所需的 $\gamma_k\asymp(\log k)^2$ 前提不可能成立，无论将外区起始半径移到多远。

第一项仍是精确局部展开系数的完整行结论。它不是对有限动量、有限耦合实际候选的能量下界；同阶速度与更高阶项在自然大秩尺度上的共同预算仍未完成。第二项明确保留子零模存在性条件。本文没有得到质量尺度二进制候选或正点谱原子。以下新增推导尚待独立复核。

## 首阶物理列的范围

沿用 $N=m+\ell$、$M=m\ell$、$\mu=\tau\Delta$，以及完整慢色表示

\[
\mathsf D(q)=q_m\otimes I-I\otimes q_\ell^{\mathsf T}
+\sqrt{N/M}\,q_cI,
\qquad D_i=\mathsf D(b_i),\quad D_q=\mathsf D(q).
\tag{1}
\]

所有 $i,j,r,s$ 均为八个横向方向，$q$ 包括相对中心。采用第 68 批的实化约定，$D_i,D_q$ 实对称且与 $J_{\rm col}$ 对易。

为避免把局部系数误当实际态，明确采用

\[
\varepsilon=(\tau\Delta^3)^{-1/2},
\qquad y=b/\Delta,\qquad
\pi=p/(\tau\Delta^2).
\tag{2}
\]

先作实际算符共轭并保留动量次序，再在标量纵向背景、$\pi=0$ 提取 $Q/\sqrt\mu$ 中 $\varepsilon y_\perp$ 的系数。恢复物理单位后，其大小为 $b_\perp/\Delta^2$。以下 $\mathcal R_v^{(2)}J$ 指该系数的完整 $2B0F$ 物理投影，不代表存在一个严格零动量的正规化慢态。

## Gaussian 二阶背景连接

令 $v_*$ 为定义 Gaussian frame 的选定 charge。既有基满足 $\gamma^uv_*=\pm v_*$、$u\perp e$。置

\[
n_i=v_*^{\mathsf T}\gamma^iv_*=\pm\delta_{iu},
\qquad h_{irjs}=v_*^{\mathsf T}\gamma^{irjs}v_*.
\tag{3}
\]

在本节矩阵公式中写 $y_i=D_i/\Delta$。由实际 selected 法向电荷直接得到

\[
\begin{aligned}
(G_{pp})_{rs}&=\delta_{rs}+y_ry_s,\\
(G_{xx})_{rs}&=\delta_{rs}+\delta_{rs}\sum_i y_i^2-y_sy_r
-\sum_{ij}h_{irjs}y_iy_j,\\
(G_{px}^{(1)})_{rs}&=\delta_{rs}J_{\rm col}\sum_i n_i y_i.
\end{aligned}
\tag{4}
\]

最后一行是反对称颜色旋转，湮灭各向同性 Gaussian。因此横向 Gaussian 首 jet 为零，其二阶精度与相位 jet 为 $R_2=(G_{xx}-G_{pp})/2$、$P_2=0$。

对三角 Gaussian frame 求导，其连接的 pair 部分为

\[
\begin{aligned}
(\Gamma_{B,jq}J)_{2B}
&=\frac{i}{4\Delta^2}\sum_{rs}
a_r^\dagger H_{jq;rs}a_s^\dagger J,\\
H_{jq;rs}
&=\frac12\delta_{rs}\{D_j,D_q\}
-\frac12\delta_{sj}\{D_q,D_r\}
-\frac12\delta_{rj}\{D_q,D_s\}
+\frac12\sum_i h_{jris}[D_i,D_q].
\end{aligned}
\tag{5}
\]

这里已在微分后才取背景 jet。它给出的完整 vector-gamma 行为
$i(4\Delta^2)^{-1}\sum_{jqrs}\theta_s^q(\gamma^jv)a_r^\dagger H_{jq;rs}a_s^\dagger J$。遗漏此连接会改变第 68 批首 BF 张量与动量连接相加后的完整行。

## 合并后的完整 pair 行

定义

\[
A_{iq}=\{D_i,D_q\},\qquad
K_{iq}=[D_i,D_q],\qquad X_{iq}=J_{\rm col}K_{iq}.
\tag{6}
\]

$A_{iq},X_{iq}$ 实对称，$K_{iq},J_{\rm col}A_{iq}$ 实反对称。将第 67 批慢势的动量连接、第 68 批完整 BF 玻色二次张量和 (5) 合并，写成

\[
\begin{aligned}
\mathcal R_v^{(2)}J&=(R_v+iI_v)J,\\
R_vJ&=\frac1{16\Delta^2}\sum_{qrs\beta}
\theta_{s,\beta}^q a_r^\dagger
(\mathsf R_{q;rs})_{\beta v}a_s^\dagger J,\\
I_vJ&=\frac1{16\Delta^2}\sum_{qrs\beta}
\theta_{s,\beta}^q a_r^\dagger
(\mathsf I_{q;rs})_{\beta v}a_s^\dagger J.
\end{aligned}
\tag{7}
\]

这里的完整 spinor–颜色矩阵为

\[
\boxed{
\mathsf R_{q;rs}
=\gamma^e\left(
\sum_i\gamma^{sr}\gamma^iJ_{\rm col}A_{iq}
-\delta_{rs}\sum_i\gamma^iX_{iq}\right),
}
\tag{8}
\]

\[
\boxed{
\begin{aligned}
\mathsf I_{q;rs}={}&
\delta_{rs}\sum_i\gamma^iA_{iq}
-2\gamma^sA_{rq}-2\gamma^rA_{sq}\\
&-\sum_i\gamma^{sr}\gamma^iK_{iq}
+2\sum_{ij}\gamma^j h_{jris}K_{iq}.
\end{aligned}
}
\tag{9}
\]

张量积符号在此省略，$\gamma^{sr}=\frac12[\gamma^s,\gamma^r]$。两个矩阵都在同时交换空间与颜色 pair 指标时对称。式 (8)、(9) 保留所有 gamma 分量，不对慢自旋选择态或取迹。

## 完整十六行的范数

设

\[
\begin{aligned}
\mathsf A&=\sum_{iq}\operatorname{Tr}_{\mathbb C}(A_{iq}^2),\\
\mathsf B&=\sum_{iq}\operatorname{Tr}_{\mathbb C}(K_{iq}^*K_{iq}),\\
\mathsf B_n&=\sum_q\operatorname{Tr}_{\mathbb C}
([D_n,D_q]^*[D_n,D_q]),\qquad D_n=\sum_i n_iD_i.
\end{aligned}
\tag{10}
\]

每个单独的实行有实对称快 Gram，因此慢 CAR 使其完整十六行平方恰为标量：

\[
\boxed{
\begin{aligned}
\frac1{16}\sum_v(R_vJ)^*(R_vJ)
&=\frac{7\mathsf A+\mathsf B}{16\Delta^4}I=:E_RI,\\
\frac1{16}\sum_v(I_vJ)^*(I_vJ)
&=\frac{9\mathsf A+19\mathsf B-12\mathsf B_n}{16\Delta^4}I=:E_II.
\end{aligned}
}
\tag{11}
\]

这些常数可不对角化慢 Clifford 模块而直接收缩。$\mathsf R$ 的 $56$ 个有序非对角空间 slot 给出 $56\mathsf A$，八个对角 slot 给出 $8\mathsf B$。$\mathsf I$ 的对称颜色部分给出 $72\mathsf A$，反对称颜色部分给出 $56\mathsf B+96(\mathsf B-\mathsf B_n)$。对称与反对称实颜色矩阵的 Hilbert–Schmidt 内积为零；快 pair 范数为 $2\operatorname{Tr}_{\mathbb R}L^*L$，而 $\operatorname{Tr}_{\mathbb R}=2\operatorname{Tr}_{\mathbb C}$。连同 (7) 的系数、慢 CAR 和十六行平均即得 (11)。

其中使用的 spinor 恒等式是

\[
\boxed{
\sum_{jrs}h_{jris}h_{jri's}
=24(\delta_{ii'}-n_in_{i'}).
}
\tag{12}
\]

可内在地证明它：在所选 $\gamma^u$ 本征空间内，七个 $\Gamma_i=\gamma^{ei}$、$i\perp e,u$ 满足实 $\mathrm{Cl}(0,7)$ 关系，$v_*,\Gamma_iv_*$ 是正交基。令 $\phi_{ijk}=v_*^{\mathsf T}\Gamma_i\Gamma_j\Gamma_kv_*$，完备性给 $\sum_{ab}\phi_{iab}\phi_{jab}=6\delta_{ij}$。七维 Clifford volume 恒等式将 $h$ 的限制识别为 $\pm *\phi$，故其三指标收缩为 $24\delta_{ij}$；含 $u$ 的分量为零。这证明 (12)，不需要新增自旋限制。

实、虚行之间的交叉不必为零。由 $\mathsf B_n\le\mathsf B$ 得
$E_I\ge(9\mathsf A+7\mathsf B)/(16\Delta^4)>E_R$，只要背景不为零。十六行 Hilbert 空间中的反三角不等式因而对每个慢 Clifford 向量 $\xi$ 给出

\[
\boxed{
\begin{aligned}
\frac1{16}\sum_v\|\mathcal R_v^{(2)}J\xi\|^2
&\ge\frac{
\left[\sqrt{9\mathsf A+19\mathsf B-12\mathsf B_n}
-\sqrt{7\mathsf A+\mathsf B}\right]^2}
{16\Delta^4}\|\xi\|^2\\
&\ge\frac{\mathsf A+\mathsf B}
{4(3+\sqrt7)^2\Delta^4}\|\xi\|^2.
\end{aligned}
}
\tag{13}
\]

第二行先用 $E_I\ge(9\mathsf A+7\mathsf B)/(16\Delta^4)$ 下替换第一平方根，再将所得两平方根之差有理化：分子差为 $2\mathsf A+6\mathsf B\ge2(\mathsf A+\mathsf B)$，分母至多为 $(3+\sqrt7)\sqrt{\mathsf A+\mathsf B}$。

完整慢颜色基满足 $\sum_qD_q^2=NI$，因此

\[
\begin{gathered}
\mathsf B=2M|b_{\perp,\mathrm{child}}|^2,
\qquad
\mathsf A+\mathsf B=4N\sum_i\operatorname{Tr}_{\mathbb C}D_i^2,\\
\boxed{
\frac1{16}\sum_v\|\mathcal R_v^{(2)}J\xi\|^2
\ge\frac{M|b_{\perp,\mathrm{child}}|^2}
{(3+\sqrt7)^2\Delta^4}\|\xi\|^2.
}
\end{gathered}
\tag{14}
\]

最后一个系数还使用了 $N\sum_i\operatorname{Tr}_{\mathbb C}D_i^2=N\sum_i(\ell|b_{m,i}|^2+m|b_{\ell,i}|^2+N|b_{c,i}|^2)\ge M|b_{\perp,\mathrm{child}}|^2$。这是真正的完整首阶物理行范数结论。相对中心一直保留在 $\mathsf A$ 和颜色 Casimir 中；未通过选择慢自旋消去它。

## 同阶项与有限动量缺口

下面的次数排除仅适用于 (2) 所指定的 $\varepsilon y_\perp$、$\pi=0$ 系数，均在实际共轭后进行。

* $[E_1,S]$ 的快费米二次部分没有玻色变量，真实 $2B0F$ 投影为零。法向电荷具有奇快费米 parity，其第二个 BF 交换子仍为奇 parity；下一个可贡献项是 $\varepsilon^3y_\perp$ 阶的第三交换子。
* $[s_{\rm pot},S]$ 具有奇快费米 parity。第二交换子首先含二次慢背景，在标量纵向背景没有横向一次项；其后的动量坐标平移首次产生 $\varepsilon^3y_\perp$ 阶项。
* 慢动能的第二 BF 交换子有 $\varepsilon\pi$ 阶 principal 项，因此在本次 $\pi=0$ 系数中为零。生成元导数进入更高的 semiclassical 阶。横向原生速度项及其相关 BF 项同样保留慢动量因子。
* 原生 $[z,z]$ 顶点没有横向首 jet：Gaussian 首 jet 为零，sea frame 仅作用于快费米子。sea 连接及 spin-Gauss 项在进一步 dressing 前无玻色变量，其首 BF 交换子为奇快费米 parity，pair 贡献从更高阶开始。
* $U_4,U_B$ 从 $\varepsilon^2$ 阶开始，并与未微分慢势对易，没有额外的 $\varepsilon y_\perp$ pair 项。慢势的动量坐标平移已经给出 (7) 中所含的第 67 批连接；其余背景系数的动量次序项在本次展开中属于更高阶。

因此 (14) 判定了完整首阶零动量 pair 行的不取消，而非仅重述第 68 批的孤立张量分量。

实际有限动量下，第二 BF 速度项、横向速度、更高 BF 交换子、动量次序和后续 dressing 仍完整留在第 68 批式 (14) 的精确余项中。形式上的高阶不自动成为自然大秩尺度的小范数：它们作用于 $U_\parallel J$ 的联合估计仍未完成。本文不据 (14) 推断完整物理候选的能量下界，也不排除进一步的共同正规修正。

## 实际远通道的条件性定理

现在转到 canonical rank-$k$ 物理模型。令 $n=k-1$、$\kappa_k=\sqrt{(k-1)/k}$，并假设存在归一化的实际物理共同零模 $\Omega_n$，满足某个 $4<p<5$ 的矩条件

\[
\int |U|_{\rm HS}^{p}|\Omega_n(U)|^2\,dU<\infty.
\tag{15}
\]

这里明确保留零模存在性及矩条件；不将固定秩结论提升成零模对全部秩存在。$k=2$ 时，rank-one 子簇没有内部变量，(15) 是平凡输入。

固定一个足够小的绝对角向区域，并选择对所有秩相同的
$\varphi\in C_c^\infty(B(e,a_*))$、$\|\varphi\|=1$。定义

\[
C_\varphi=
\frac{\frac12\|\nabla\varphi\|^2}
{\displaystyle\int |y|^{-2}|\varphi(y)|^2\,dy}.
\tag{16}
\]

这是包含全部角向导数成本的有限绝对常数。若完整物理形式满足

\[
q_k[v]\ge\gamma_k\int\rho^{-2}|v|^2,
\qquad \operatorname{supp}v\subset\{\rho>R_{\rm start}(k)\},
\qquad R_{\rm start}(k)<\infty,
\tag{17}
\]

则本节将证明

\[
\boxed{\gamma_k\le\frac{k-1}{k}\,C_\varphi.}
\tag{18}
\]

不要求起始半径对秩一致。整个证明先固定 $k$，再令距离趋于无穷；允许余项常数依赖 $k$，但它们不进入 (18)。

## 真实 child 截口与慢荷

令规范化相对中心尺度 $R\to\infty$，参考实际间距 $d=R/\kappa_k\asymp R$。在 child Hilbert–Schmidt 半径 $L=\sqrt R$ 处截断 $\Omega_n$ 并归一化，记作 $v_L$。实际零荷的 cutoff 恒等式与 (15) 给出

\[
q_n[v_L]=o(L^{-p-2})
=o\!\left(R^{-(p+2)/2}\right).
\tag{19}
\]

这是 shell tail 的小 $o$：由有限 $p$ 阶矩有
$L^p\Pr(|U|>L)\to0$，再乘 cutoff 梯度的 $L^{-2}$。实际 child 平方与 $Y_n\ge-C_n|U|$ 还给出

\[
\|p_Uv_L\|+\|[U,U]v_L\|+\||U|_{\rm HS}^2v_L\|=O_k(1).
\tag{20}
\]

前两项由完整 child 形式、非负玻色势和有限一阶矩控制；最后一项使用四阶矩。令

\[
u_R(U,c)=v_L(U)R^{-9/2}\varphi(c/R)\xi,
\qquad
\|s_{\rm can}u_R\|^2
=q_n[v_L]+\frac1{2R^2}\|\nabla\varphi\|^2,
\tag{21}
\]

其中 $\xi$ 是完整 $256$ 维相对中心 Clifford 纤维中的任意单位向量。初始态满足实际慢 Gauss 条件；中间正规响应仍保留完整 Gauss 作用。

## 一次实际正规修正的远区精度

使用已接受的实际移动真空 $J$、正规投影 $Q$ 及联合逆
$B^{-1}=(Q(E+s)Q)^{-1}$。本节只使用[实际移动混合图估计](binary-joint-regularity.md)的一般参数形式，而非把自然尺度的 $N$ 次幂结果直接推广到远区。置

\[
f_R=Ju_R,\qquad r_R=Q\mathcal Q f_R,
\qquad \eta_R=B^{-1}r_R.
\tag{22}
\]

真空连接与两个乘法余项在初始态上为 $O_k(R^{-1})$；重构导数为
$O_k(R^{-3/2}(\|p_bu_R\|+R^{-1}))$。由 (20) 和实际正规逆，

\[
\|r_R\|=O_k(R^{-1}),\qquad
\|\eta_R\|=O_k(R^{-3/2}).
\tag{23}
\]

取慢 cutoff $\chi$，在源支撑上等于一，其边界距离源为 $cR$，并有 $|\nabla\chi|=O(R^{-1})$。在其支撑上，混合图估计的参数可取 $\beta=O(R)$、$\Lambda=O_k(R)$。该估计式 (24)、(25) 于是直接给出

\[
\||z|p_b(\chi\eta_R)\|
\le C_kR^{-1/2}\|r_R\|,
\qquad
\|R_\partial(\chi\eta_R)\|
\le C_kR^{-3/2}\|r_R\|.
\tag{24}
\]

两个乘法余项及返回列 $T^*\chi\eta_R$ 具有同一后一界。联合逆及慢平方没有对中间态增加 child-singlet 限制。

只作一次正规修正 $\Psi_R=f_R-\chi\eta_R$。它的精确输出为

\[
\mathcal Q\Psi_R
=A f_R-T^*\chi\eta_R-\mathcal R(\chi\eta_R)
-[s,\chi]\eta_R.
\tag{25}
\]

这里的 $A$ 为物理压缩，$\mathcal R$ 是原联合逆之外的实际余项；均采用原 cutoff 和逆的次序。由源到 cutoff 边界的 $cR$ 距离，最后一项指数小。已接受的[完整实际压缩公式](binary-effective-charge.md)给出
$\|A f_R-Js_{\rm can}u_R\|\le CR^{-3}\||U|_{\rm HS}^2v_L\|=O_k(R^{-3})$。因此

\[
\boxed{
\|\mathcal Q\Psi_R-Js_{\rm can}u_R\|
=O_k(R^{-5/2}),\qquad
\|\Psi_R\|^2=1+O_k(R^{-3}).
}
\tag{26}
\]

再在 $|z|\asymp R$ 处施加实际快 cutoff。同一正规图的快权重界给 $\||z|^2\chi\eta_R\|=O_k(R^{-5/2})$；cutoff 壳上的范数因而为 $O_k(R^{-9/2})$，再乘 $O(R^{-1})$ 的完整电荷交换子系数，新增误差为 $O_k(R^{-11/2})$。真空部分误差指数小。归一化后得到真实紧支撑物理态 $\widehat\Psi_R$。对物理态，固定 selected 普通超荷平方等于完整 Hamiltonian 形式，故无需声称十六个正规修正相同，即有

\[
\boxed{
q_k[\widehat\Psi_R]
=\frac1{2R^2}\|\nabla\varphi\|^2+o_k(R^{-2}).
}
\tag{27}
\]

式 (27) 使用了 (19) 中 $p>4$，并将电荷误差与 $O(R^{-1})$ 慢荷共同平方。这里确已得到所需的 $o_k(R^{-2})$，而非把一个 $o(1)$ Weyl 误差重新命名。

## 实际算子半径的加权分母

规范化相对中心色矩阵为

\[
T=\operatorname{diag}
\left(\kappa_k,-\frac1{\sqrt{k(k-1)}}I_{k-1}\right).
\tag{28}
\]

对任意内部背景及快坐标，singleton 对角元的 Rayleigh 下界逐空间分量给出
$\rho(X)\ge\kappa_k|c|$。慢 cutoff 保持 $|c|\ge c_0R$，所以整个修正态的支撑都有 $\rho\ge cR$，并最终落在任意给定的外区 (17) 内。

在初始态上，$|\rho-\kappa_k|c||\le C(|U|_{\rm HS}+|z|)$。child 支撑 $L=o(R)$，快真空宽度为 $O_k(R^{-1/2})$，因而

\[
R^2\int\rho^{-2}|f_R|^2
\longrightarrow
\kappa_k^{-2}\int|y|^{-2}|\varphi(y)|^2\,dy.
\tag{29}
\]

整个支撑上的 $\rho^{-2}\le C R^{-2}$，连同
$\|\widehat\Psi_R-f_R\|=O_k(R^{-3/2})$，控制了正规修正和 cutoff 引起的加权分母差。因此同一极限对 $\widehat\Psi_R$ 成立。将其与 (27) 代入 (17)，令 $R\to\infty$ 即得 (18)。

这一结果不需要跨角向区域拼接，也不声称自由九维径向 Hardy 的 sharp 常数。固定 $C_\varphi$ 已足够说明：在满足 (15) 的子零模存在的无界秩序列上，第 68 批约 $(\log k)^2$ 的全物理外区强度不可能成立。下一步需要实际零模在各通道的幅度或壳质量控制；该统一外区形式下界不能提供所需秩衰减。零模不存在或不满足 (15) 的秩仍不在此条件性结论内。

## Seventieth-batch continuation

The seventieth batch derives the complete finite longitudinal momentum source on the squeezed input, including its vanishing fermion-pair companion and explicit common normal return. It also derives a conditional common weak Dirac equation for actual zero-mode channel coefficients and quantifies the missing amplitude precision. Full physical remainders and natural-shell mass capture remain. See the [finite-momentum return](binary-finite-momentum-return.md).
