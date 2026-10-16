# 第 68 批：完整速度候选的静态响应与外区容量

## 结论与边界

本批继续[第 67 批的实际动量幺正](binary-velocity-resummation.md)，考察它作用后的完整普通电荷。新增结论分为实际局部系数计算、新输入的占据控制，以及从实际外区形式下界到 child 容量的定量桥。它们均保留完整慢 Clifford 模块；不以单个 selected 电荷或 child 的正动能替代普通电荷形式。

实际横向快行的首 jet 与完整 BF 生成元的交换子，确实参与第 67 批慢曲率源的抵消。在一个明确的算符系数分量中，零纵向动量时恰好抵消一半；有限未 clipping 动量下的剩余矩阵也可精确计算，且不为零。这是首 BF 系数结论，不是完整物理电荷的能量下界。child 侧则得到新的充分输入：若外区形式下界从固定自然半径开始，且强度达到约 $(\log k)^2/\rho^2$，便推出实际零模所需的 $FI\gtrsim k$ 容量和 $O(k^{-1})$ 紧支撑试探能量。该外区输入尚未证明。

完整质量尺度候选尚未得到。尤其第 65 批仅对 $U_BJ$ 成立的静态列预算，不能直接用于现在的 $U_BU_\parallel J$。本文在新输入上保留全部 Gauss、frame 连接和 Duhamel 项，不将局部系数的非零提升成完整能量下界。以下新增推导尚待独立复核。

## 实际横向首 jet

采用[第 60 批](binary-combined-charge-remainder.md)式 (36)–(37) 所固定的近恒等 polar Gaussian–Slater frame，以及后续三角延拓的同一中心首 jet。以下 $N=m+\ell$、$M=m\ell$，$\Delta$ 是固定参考间隔，$i,r,s\ne e$，$q$ 遍历完整慢色基，包括相对中心。对慢颜色三元组 $q=(q_m,q_\ell,q_c)$，定义 $\mathsf D(q)=q_m\otimes I-I\otimes q_\ell^{\mathsf T}+\sqrt{N/M}\,q_cI$。记

\[
\begin{gathered}
\mu=\tau\Delta,\qquad J_F=\gamma^e\otimes J_{\rm col},\qquad
D_i=\mathsf D(b_i),\quad D_q=\mathsf D(q),\\
X_{iq}=D_{[b_i,q]}=J_{\rm col}[D_i,D_q].
\end{gathered}
\tag{1}
\]

这里使用同一实化约定：$D_i,D_q$ 为实对称矩阵，与颜色复结构 $J_{\rm col}$ 对易，$X_{iq}$ 也为实对称矩阵。相对中心方向的 $X_{iq}$ 为零，但相对中心仍在其余完整行中保留。

横向 Gaussian 首 jet 为零。one-body sea 首 jet 为
$B_F=(2\Delta)^{-1}\sum_i\gamma^i\gamma^e\otimes D_i$。其 Spin lift 为 $K_F=\frac12\theta_f^{\mathsf T}B_F\theta_f$，采用 $[\theta_f(w),K_F]=-\theta_f(B_Fw)$ 的一致约定。原生横向快项、重构快动量与 sea 旋转合并后，完整快法向首 jet 是

\[
\boxed{
\begin{aligned}
E_{1,v}&=\theta_f\left(\sum_r A_{v,r}p_r+B_{v,r}z_r\right),\\
A_{v,r}&=-\frac1{2\Delta}\sum_i
\gamma^e\gamma^r\gamma^iv\otimes D_i,
\qquad B_{v,r}=-\mu J_FA_{v,r}.
\end{aligned}
}
\tag{2}
\]

于是 $E_{1,v}J=0$。式 (2) 仍保留整个 number-preserving 算符；不能只用其零真空列代替它再与 BF 变换取交换子。

中心完整 BF 生成元为

\[
\boxed{
S_0=\frac1{4\Delta}\sum_{r,q,\beta}
\left[
\theta_f(\gamma^e\gamma^re_\beta\otimes D_qz_r)
-\mu^{-1}\theta_f(\gamma^re_\beta\otimes J_{\rm col}D_qp_r)
\right]\theta_{s,\beta}^{q}.
}
\tag{3}
\]

它满足已接受的 $S_0J=-H_{\rm mix}J/(2\mu)$，包含全部慢 Clifford 生成元。

## 完整首 BF 静态响应

置 $C_{r,q\beta}=(4\Delta)^{-1}\gamma^e\gamma^re_\beta\otimes D_q$、$H_{r,q\beta}=-(4\mu\Delta)^{-1}\gamma^re_\beta\otimes J_{\rm col}D_q$。由于快、慢奇 Clifford 生成元反对易，完整交换子为

\[
\boxed{
\mathcal B_v:=[E_{1,v},S_0]
=\sum_{q,\beta}
\{\theta_f(A_vp+B_vz),
\theta_f(C_{q\beta}z+H_{q\beta}p)\}
\theta_{s,\beta}^{q}.
}
\tag{4}
\]

此式保留快费米二次部分和所有 CCR 常数。具体地，任意玻色线性坐标 $Y_a$ 满足
$\{\theta_f(u_a)Y_a,\theta_f(w_b)Y_b\}=\frac12\langle u_a,w_b\rangle\{Y_a,Y_b\}+\frac12[\theta_f(u_a),\theta_f(w_b)][Y_a,Y_b]$。

用 $x=\sqrt\mu z$、$k=p/\sqrt\mu$ 展开第一部分，得到完整玻色 Weyl 二次张量

\[
\begin{aligned}
\mathcal B_v^{\rm bos}
=\frac1{8\Delta^2}\sum_{i,r,s,q}\Big\{&
\theta_s^q(\gamma^s\gamma^e\gamma^r\gamma^iv)
\big(k_r^{\mathsf T}J_{\rm col}D_iD_qk_s
-x_r^{\mathsf T}J_{\rm col}D_iD_qx_s\big)\\
&-\theta_s^q(\gamma^s\gamma^r\gamma^iv)
\operatorname{Weyl}\big(k_r^{\mathsf T}D_iD_qx_s
+x_r^{\mathsf T}D_iD_qk_s\big)\Big\}.
\end{aligned}
\tag{5}
\]

(4) 的剩余部分不含玻色变量。这里没有将其他 gamma 通道或快费米部分删出完整算符。

现在提取慢 Clifford 一次、spinor 矩阵 $\gamma^{ei}$ 及空间 slot 迹 $\delta_{rs}$ 的系数。利用
$\gamma^r\gamma^e\gamma^r\gamma^i=-\gamma^{ei}$ 和
$\operatorname{Sym}(J_{\rm col}D_iD_q)=X_{iq}/2$，得到

\[
\boxed{
\mathcal B_v^{\rm sel}
=\frac1{16\Delta^2}\sum_{i,q,r}
\theta_s^q(\gamma^{ei}v)
\big(x_r^{\mathsf T}X_{iq}x_r-k_r^{\mathsf T}X_{iq}k_r\big).
}
\tag{6}
\]

这一提取是完整 Clifford 模块上的算符系数投影。它并不是对任意慢态的物理电荷列所施加的范数收缩投影，后面不能据此给完整电荷范数下界。

## 有限纵向动量下的剩余系数

在未 clipping 区令 $d=\mathsf D(p_e)/(4\tau\Delta^2)$、$C_d=(1-d^2)^{-1/2}$，并取 $\|d\|\le\rho_*<1$。这些颜色矩阵依赖纵向动量，与横向 $b_i$ 对易。使用同一个精确 metaplectic 变换，有

\[
\begin{aligned}
U_\parallel^*\mathcal B_v^{\rm sel}U_\parallel J
&=\frac1{16\Delta^2}\sum_{i,q,r}
\theta_s^q(\gamma^{ei}v)
a_r^\dagger C_d(X_{iq}-dX_{iq}d)C_da_r^\dagger J,\\
C_vJ
&=-\frac1{8\Delta^2}\sum_{i,q,r}
\theta_s^q(\gamma^{ei}v)
a_r^\dagger C_dX_{iq}C_da_r^\dagger J.
\end{aligned}
\tag{7}
\]

第一行中的混合 $xk$ 项是反对称旋转并湮灭 $J$。第二行是第 67 批完整慢势产生的动量连接。因此二者的精确和为

\[
\boxed{
\mathcal R_v^{\rm sel}J
=-\frac1{16\Delta^2}\sum_{i,q,r}
\theta_s^q(\gamma^{ei}v)
a_r^\dagger C_d(X_{iq}+dX_{iq}d)C_da_r^\dagger J.
}
\tag{8}
\]

特别地，在 $d=0$，$U_\parallel^*\mathcal B_v^{\rm sel}U_\parallel J=-C_vJ/2$，剩余为 $C_vJ/2$。这证明该实际首 BF 静态分量抵消模型曲率源的一半，尚未证明全阶完整行也仅抵消一半。

一般 clipping 下，令 $C_f=(1-f(d)^2)^{-1/2}$。式 (8) 的矩阵系数应替换为

\[
\boxed{
\frac1{16\Delta^2}C_f
\left[X_{iq}-f(d)X_{iq}f(d)-2\,Df_d[X_{iq}]\right]C_f.
}
\tag{9}
\]

这里 $Df_d$ 是矩阵函数的 Fréchet 微分，包含非对易方向的差商。不能将其替换成标量导数 $f'(d)X_{iq}$。大动量区还须同时保留第 67 批的 $R_{{\rm clip},v}$。

在未 clipping 区定义 $T_d(X)=C_d(X+dXd)C_d$。在 $d$ 的特征基中，其 Hilbert–Schmidt 乘子为

\[
(T_dX)_{ab}
=\frac{1+d_ad_b}{\sqrt{(1-d_a^2)(1-d_b^2)}}X_{ab},
\qquad
\boxed{
\|X\|_{\rm HS}\le\|T_dX\|_{\rm HS}
\le\frac{1+\rho_*^2}{1-\rho_*^2}\|X\|_{\rm HS}.
}
\tag{10}
\]

下界由 $(1+ab)^2-(1-a^2)(1-b^2)=(a+b)^2$ 得到。因此非零的这个张量系数不会被有限未 clipping 纵向动量消除。

对这个单独提取的源，快 pair 的 Gram 实对称，慢 CAR 与十六 spinor 平均给出

\[
\boxed{
\begin{aligned}
\frac1{16}\sum_\alpha
(\mathcal R_\alpha^{\rm sel}J)^*(\mathcal R_\alpha^{\rm sel}J)
&=\frac1{16\Delta^4}\sum_{i,q}
\operatorname{Tr}_{\mathbb C^M}T_d(X_{iq})^2\,I\\
&\ge\frac{M}{8\Delta^4}
|b_{\perp,\mathrm{child}}|^2I .
\end{aligned}
}
\tag{11}
\]

最后一步使用完整颜色 Casimir；相对中心项在此括号中为零。在 $d=0$，(11) 恰为第 67 批曲率源平方的四分之一。若横向 child 二阶矩处于 $N^{5/3}$ 量级，则这个源的平方仍处于 $A^{-4}N^{7/3}$ 量级。这里估计的是明确定义的提取源；其他算符系数作用到慢自旋后仍可能与它干涉，故 (11) 不是完整物理 $q$ 的下界。

## 完整新列的精确余项

为明确该计算保留了什么，写 $\mathcal Q_v^F=F^*Q_{\tau,v}F=E_v+s_v+E_{1,v}+N_v$，其中 $N_v$ 定义为精确差。它保留原生速度、frame 连接、非中心项与实际 $\Delta(b)$ 的全部变化。以 $S$ 表示实际 BF 生成元，$S_0$ 为 (3) 的冻结生成元。对完整微分算符定义

\[
\begin{aligned}
D_v={}&[\mathcal Q_v^F,S-S_0]
+\int_0^1(1-t)e^{-tS}[[\mathcal Q_v^F,S],S]e^{tS}\,dt,\\
Q_v^{(20)}:={}&e^{-S}\mathcal Q_v^Fe^S
=\mathcal Q_v^F+[\mathcal Q_v^F,S_0]+D_v,\\
\delta_{4,v}:={}&U_4^*Q_v^{(20)}U_4-Q_v^{(20)},\\
\delta_{B,v}:={}&U_B^*(U_4^*Q_v^{(20)}U_4)U_B-U_4^*Q_v^{(20)}U_4.
\end{aligned}
\tag{12}
\]

这里 $U_4=e^T$，故同一个完整 $FWU_B$ 对应
$\overline Q_v=U_B^*U_4^*e^{-S}\mathcal Q_v^Fe^SU_4U_B$。置
$V_{\parallel,v}=[a_v(p_e),S_0]$，则严格地
$\overline Q_v=E_v+s_v+V_{\parallel,v}+\mathcal B_v+\mathcal T_v$，其中

\[
\boxed{
\begin{aligned}
\mathcal T_v={}&E_{1,v}+N_v+[E_v,S_0]
+[s_v,S_0]-V_{\parallel,v}+[N_v,S_0]\\
&+D_v+\delta_{4,v}+\delta_{B,v}.
\end{aligned}
}
\tag{13}
\]

特别地，完整慢势 BF 交换子仍留在 $[s_v,S_0]$ 中；没有通过冻结慢 Clifford 模块删除它。所有微分交换子都保留系数导数，Gauss 重构也一直在完整 $\mathcal Q_v^F$ 内。

令 $\mathcal B_v^\perp=\mathcal B_v-\mathcal B_v^{\rm sel}$。在算符均有定义的共同核上，新输入的完整列满足

\[
\boxed{
U_\parallel^*\overline Q_vU_\parallel Ju
=Js_vu+\mathcal R_v^{\rm sel}Ju+R_{{\rm clip},v}Ju
+U_\parallel^*(\mathcal B_v^\perp+\mathcal T_v)U_\parallel Ju.
}
\tag{14}
\]

未 clipping 区使用 (8)，其余区域使用 (9)。最后一项通过真实 Fourier–metaplectic 共轭定义，不以经典符号替代算符次序。若写 $U_\parallel=e^{T_\parallel}$，则

\[
U_\parallel^*BU_\parallel
=B+\int_0^1e^{-tT_\parallel}[B,T_\parallel]e^{tT_\parallel}\,dt.
\tag{15}
\]

所以纵向坐标依赖系数产生的全部动量次序项仍在 (14) 中。简单坐标代入只用于已明确的慢二次势，那里它是精确的。

尚未证明 (14) 最后一项在 $U_\parallel J$ 上的完整秩一致范数界。它包含与 (11) 同阶并可能继续取消的项。因此当前实际答案是：一个必要静态分量的半抵消已闭合，而全阶完整取消尚未判定；原先的 $J$ 列预算仍不能迁移到新输入。

## 包含全部慢势的共轭正规参考

在实际动量幺正之后，不能把 $E_{\sqrt{1-d^2}}+s$ 当成一个仍可平方分离的共同参考：快系数依赖 $p_e$，而 $s$ 保留非交换的慢势。一个保持全部这些连接的精确参考，是把第 67 批的整个十六行参考一起共轭。

令 $\mathcal U=\operatorname{diag}_{16}(U_\parallel)$，并使用

\[
\begin{gathered}
\mathscr T_0=\tfrac14(E_\alpha+s_\alpha)_\alpha,
\qquad \mathscr T_0^*\mathscr T_0=\mu\mathcal N+h_s,
\qquad h_s=\tfrac1{16}\sum_\alpha s_\alpha^2,\\
\mathscr T_U=\mathcal U\mathscr T_0U_\parallel^*,
\qquad P_U=U_\parallel JJ^*U_\parallel^*,\qquad Q_U=1-P_U.
\end{gathered}
\tag{16}
\]

这些是冻结 $\Delta$ 的全 Hilbert 空间算符，域按幺正输运定义。$h_s$ 是完整 ordinary child 形式，包含慢势和相对中心；全局 clipping 使 $U_\parallel$ 作为幺正处处定义。因此

\[
\boxed{
L_U:=Q_U\mathscr T_U^*\mathscr T_UQ_U
=U_\parallel Q_0(\mu\mathcal N+h_s)Q_0U_\parallel^*
\ge\mu Q_U.
}
\tag{17}
\]

特别地，所有由慢势与 $U_\parallel(p_e)$ 不对易产生的项都在 $\mathscr T_U$ 中。它们在展开的平方中可以互相抵消；(17) 不能通过删除这些交叉来重得。

若 $B_0$、$\Pi_0$ 是第 67 批的共同正规右逆和闭像投影，则

\[
B_U=U_\parallel B_0\mathcal U^*,\qquad
\Pi_U=\mathcal U\Pi_0\mathcal U^*,\qquad
\|B_U\|\le\mu^{-1/2}.
\tag{18}
\]

它们给出精确的十六行最小解。记实际完整行
$\mathscr D=\frac14(U_B^*W^*F^*Q_{\tau,\alpha}FWU_B)_\alpha$，并在各项均有定义的共同核上置
$\mathscr K_U=\mathscr D-\mathscr T_U$、$g_0=U_\parallel Ju$、$r=\mathscr K_Ug_0$。若 $\chi=-B_Ur$ 还属于实际行的域，则

\[
\boxed{
\mathscr D(g_0+\chi)
=\mathcal U\tfrac14(Js_\alpha u)_\alpha
+(1-\Pi_U)r+\mathscr K_U\chi.
}
\tag{19}
\]

式 (19) 同时保留 slow、Gauss、静态以及 frame 连接。它给出所需下一步的实际两个量：共同源在正规像外的分量，以及完整差算符作用于修正的费用。单独的 selected 逆不能替代这两个量。

(17) 是这个明确定义的参考的谱隙，未被提升为 $\mathscr D$ 的真实 interacting 正规谱隙。$\chi$ 也未被证明具有可支付的实际管域支撑。动量幺正和该正规逆均不保持硬支撑，故物理候选仍需第 67 批的实际 cutoff、其归一化质量及完整交换子费用。

## 新输入的占据密度

沿用 $N=m+\ell$、$M=m\ell$、$\mu=\tau\Delta$ 和 $\lambda=N/(\tau\Delta^3)$。令

\[
\mathsf D(p_e)=p_{m,e}\otimes I-I\otimes p_{\ell,e}^{\mathsf T}
+\sqrt{N/M}\,p_{c,e}I,
\qquad d=\frac{\mathsf D(p_e)}{4\tau\Delta^2}.
\]

使用第 67 批同一个全局 clipping：$f$ 为奇函数、$0\le f'\le1$、$|f|\le\rho_*<1$，并在原点邻域等于恒等函数。$U_\parallel$ 是由 $B=\operatorname{artanh}f(d)$ 定义的真实快玻色 metaplectic 直接积分幺正。其精确占据式给出

\[
\begin{aligned}
\langle U_\parallel Ju,N_BU_\parallel Ju\rangle
&=16\int\operatorname{Tr}_{\mathbb C^M}
\frac{f(d)^2}{1-f(d)^2}|\widehat u|^2,\\
&\le\frac1{(1-\rho_*^2)\tau^2\Delta^4}
\int\operatorname{Tr}_{\mathbb C^M}\mathsf D(p_e)^2
|\widehat u|^2,\\
\operatorname{Tr}_{\mathbb C^M}\mathsf D(p_e)^2
&=\ell|p_{m,e}|^2+m|p_{\ell,e}|^2+N|p_{c,e}|^2
\le N|p_e|^2.
\end{aligned}
\tag{20}
\]

这里 $|f(t)|\le|t|$ 来自奇性和一阶 Lipschitz 界，矩阵函数演算逐特征值应用。等式包含相对中心动量。所有快费米子仍处于 sea，$N_FU_\parallel J=0$。

令 $q_s$ 为两个完整 ordinary child 电荷与相对中心自由电荷的十六行平均。沿用第 67 批的实际 Yukawa 界，不改变慢 Clifford 模块：

\[
\begin{aligned}
q_s[u]&=K_s[u]+\langle u,(V_s+Y_s)u\rangle,\qquad V_s\ge0,\\
|Y_s|&\le4\sqrt2\,\tau N^{3/2}|b_{\rm child}|,\\
K_s[u]&\le q_s[u]+4\sqrt2\,\tau N^{3/2}
\langle |b_{\rm child}|^2\rangle_u^{1/2}.
\end{aligned}
\tag{21}
\]

因为 $\int|p_e|^2|\widehat u|^2\le2K_s[u]$，(20) 和 (21) 是对新 squeezed 输入的直接控制，不借用旧真空列的预算。

特别地，在 canonical balanced 尺度 $\tau=1$、$\Delta=AN^{1/3}$ 上，若 $\|u\|=1$、$q_s[u]\le C/N$ 且 $\langle|b_{\rm child}|^2\rangle_u\le C L^2N^{5/3}$，则

\[
\boxed{
\langle U_\parallel Ju,N_BU_\parallel Ju\rangle
\le C_{\rho_*,L}A^{-4}N^2
\le C_{\rho_*,L,\kappa}\lambda^{4/3}M .
}
\tag{22}
\]

最后一步使用 $m,\ell\ge\kappa N$。因此固定大 $A$ 上，新输入可以有广延占据，同时仍有小占据密度。这不要求其与 $J$ 的范数距离小。

式 (22) 既不控制 $\|d(p_e)\|$ 的超临界概率，也不证明物理算子管域的硬支撑。它只给总占据均值。一个颜色特征值变大与平均占据密度变大不是同一条件，故仍须保留第 67 批的 clipping 行及实际 cutoff 费用。

## 实际外区形式到容量的桥

本节转到 canonical rank-$k$ child。令

\[
\rho(X)=\left(\sum_{i=1}^9\|X_i\|_{\rm op}^2\right)^{1/2},
\qquad c_k=1-\frac1k,
\qquad R_0=A_0k^{1/3},\quad R_1=2R_0.
\tag{23}
\]

沿用第 65 批的 $|\nabla\rho|^2=c_k$ 几乎处处恒等式。这里需要一个尚未证明的、明确针对实际算符的外区输入：

\[
\boxed{
q_k[v]\ge\gamma_k\int\rho^{-2}|v|^2,
\qquad \operatorname{supp}v\subset\{\rho>R_0\}.
}
\tag{24}
\]

(24) 须覆盖完整物理形式域，而非某个选定的 Spin 或 Clifford 子模块。$\rho$ cutoff 保持 Gauss 条件，但这个按空间分量取算子范数的 $\rho$ 不具有一般 Spin(9) 不变性；不能只在 Spin singlet 子空间中证明 (24) 后直接用于下面的加权态。

设 $u$ 是归一化的实际共同零模，$Q_\alpha^{(k)}u=0$ 对全部十六行成立。若
$1<a<\sqrt{2\gamma_k/c_k}$，则

\[
\boxed{
\int_{\rho\ge R_1}
\left(\frac\rho{R_1}\right)^{2a-2}|u|^2
\le
\frac{c_k(a+2)^2}{2\gamma_k-c_ka^2}
\Pr_u(R_0<\rho<R_1).
}
\tag{25}
\]

证明只使用实际电荷的一阶乘法公式。取 $\eta$ 在 $[R_0,R_1]$ 从零线性升到一，其外侧恒等于一，并令

\[
f_T(\rho)=\eta(\rho)R_1
\min\left\{(\rho/R_1)^a,(T/R_1)^a\right\},
\qquad T\ge R_1.
\tag{26}
\]

固定 $T$ 时，$f_T$ 有界且 Lipschitz。因此 $f_Tu$ 属于实际形式域；若 (24) 先在紧支撑核上给出，可额外加外 cutoff，再利用固定 $T$ 时的有界性取极限。支撑边界可由内侧平移 cutoff 逼近。

因为 $u$ 是实际共同零模，

\[
q_k[f_Tu]=\frac{c_k}{2}\int|f_T'|^2|u|^2.
\tag{27}
\]

在内过渡壳，$|f_T'|\le a+2$；在 $R_1<\rho<T$，$|f_T'|=a(\rho/R_1)^{a-1}$。把 (27) 代入 (24)，丢掉左侧其余非负区域，得到

\[
\left(\gamma_k-\frac{c_ka^2}{2}\right)
\int_{R_1<\rho<T}(\rho/R_1)^{2a-2}|u|^2
\le\frac{c_k}{2}(a+2)^2\Pr_u(R_0<\rho<R_1).
\tag{28}
\]

令 $T\to\infty$ 即得 (25)。证明没有微分 $\nabla\rho$，所以没有遗漏谱分支切换墙的通量，也不需要第 66 批尚未控制的角向 Ward 交换子。

取 $a=\sqrt{\gamma_k/c_k}>1$，(25) 的右侧系数为 $(a+2)^2/a^2\le9$。对任意固定 $t>1$，

\[
\Pr_u(\rho\ge tR_1)
\le9t^{-2(\sqrt{\gamma_k/c_k}-1)}.
\tag{29}
\]

因此如下强度足以产生目标的秩衰减：

\[
\boxed{
\gamma_k\ge c_k
\left[1+\frac{\log18+\frac13\log k}{2\log t}\right]^2
\quad\Longrightarrow\quad
\Pr_u(\rho\ge tR_1)\le\frac12k^{-1/3}.
}
\tag{30}
\]

这是本批新增的定量接口。仅有固定强度 $\gamma_k\ge\gamma>0$ 时，(29) 在固定半径倍率上只给秩无关的尾界。要从此机制获得 $k^{-1/3}$，需要 (30) 的约 $(\log k)^2$ 强度，或者 (25) 中的过渡壳质量本身已有相应秩抑制。

## 固定较大自然半径的实际 cutoff

设 $R_{\rm in}=tR_1$、$R_{\rm out}=(t+1)R_1$，取 $\chi$ 在 $\rho\le R_{\rm in}$ 等于一，在两个半径间线性降到零。若 (30) 成立，则

\[
E_\chi=q_k[\chi u]
\le\frac{c_k}{4R_1^2}k^{-1/3},
\qquad
\|\chi u\|^2\ge\frac12,
\qquad
\boxed{
q_k\left[\frac{\chi u}{\|\chi u\|}\right]
\le\frac{c_k}{8A_0^2k}.
}
\tag{31}
\]

该态支撑在固定倍数的自然算子半径中，并保留实际 Gauss 条件。没有把一般 near-zero 序列替换成具有紧性的真实零模。

写 $p_\rho$、$F_\rho$ 为实际零模的半径密度和分布函数，置

\[
I=\int_{R_{\rm in}}^{R_{\rm out}}\frac{dr}{p_\rho(r)},
\qquad F=F_\rho(R_{\rm in}).
\]

采用 $I=\infty$ 时最小容量为零的约定。第 65 批的最小 cutoff 能量为 $c_k/(2I)$，它不超过此处的线性 cutoff 能量。故

\[
\boxed{
I\ge2R_1^2k^{1/3},
\qquad FI\ge4A_0^2k.
}
\tag{32}
\]

这正是第 65 批所需的强容量尺度，而非仅为新的等价表述；其额外实际输入被明确固定为 (24) 和 (30)。目前尚未证明该输入，也未从已有固定秩外区估计推出统一的自然起始半径 $R_0$。

## 近零推广的实际误差

若 $u$ 不是共同零模，定义

\[
S_a=\frac{R_1^2}{16}\sum_\alpha
\int_{\rho>R_0}(\rho/R_1)^{2a}|Q_\alpha^{(k)}u|^2.
\tag{33}
\]

使用 $Q_\alpha(f_Tu)=f_TQ_\alpha u+[Q_\alpha,f_T]u$ 和加权平方不等式，对任意 $\delta>0$，当分母为正且 $S_a<\infty$ 时，同一极限给出

\[
\boxed{
\int_{\rho\ge R_1}(\rho/R_1)^{2a-2}|u|^2
\le
\frac{(1+\delta)c_k(a+2)^2\Pr_u(R_0<\rho<R_1)/2
+(1+\delta^{-1})S_a}
{\gamma_k-(1+\delta)c_ka^2/2}.
}
\tag{34}
\]

普通 $q_k[u]$ 小不能控制 (33) 的无界权重。因此本节不从一般 near-zero 状态推出自然半径紧性。也不主张实际 $\gamma_k$ 的上界，不将任何远通道的 $o(1)$ 误差提升成尚未证明的 $o(R^{-2})$ 展开。

## Forward interface

The sixty-ninth batch merges all same-order gamma channels and the Gaussian second jet into a genuine complete leading zero-momentum pair-row lower bound. A separate actual singleton-channel construction proves that the log-squared exterior strength proposed here is impossible along ranks with the stated proper-child zero mode and moment. Full finite-momentum control and actual channel mass remain open. See the [new derivation](binary-full-momentum-source.md).
