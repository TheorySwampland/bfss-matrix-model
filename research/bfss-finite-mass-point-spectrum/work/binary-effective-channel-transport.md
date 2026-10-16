# 二元有效通道传输

## 结论与范围

本批从[实际零模的十六行通道方程](binary-finite-momentum-return.md)出发，取得两个固定秩结果。

* 若实际 parent 物理共同零模具有某个 $p_0>4$ 阶矩，选定的实际 child 共同零模具有某个 $p_c>4$ 阶矩，则可以把已有局部 singleton 通道系数粘成全角向的完整 $256$ 维相对 Clifford 系数 $a(c)$。它具有每个 $p<\min(9,p_0+3)$ 阶矩。特别地，若 parent 的矩阶可任意接近 $5$，则该通道系数具有所有 $p<8$ 阶矩。
* 在固定秩、足够远的实际二元管域，物理 Hamiltonian 的法向 Dirichlet 压缩有 $c_kR$ 能隙。其逆具有慢变量 Agmon 衰减，因此完整 child Hilbert 空间上的精确 Schur 算符可以直接作用于实际零模方程；远离测试源的管域边界误差为 $e^{-c_kR^{3/2}}$。这个算符保留普通 child Hamiltonian、完整费米模块、Gauss 约束和嵌入度量。

第一项是实际投影振幅的矩增益，不是整个 parent 波函数的矩增益。第二项尚未把有效算符的 $R^{-3}$ 系数计算或界定为只作用于 $a$ 的封闭传输项。两项都不提供统一于秩的自然起始半径，也不证明自然壳容量下界、正点谱原子或零模存在性。

本文只使用本单元既有实际电荷接口及其明确的前提；没有把冻结正值当作实际能量障碍。

## 实际通道与尺度

固定 canonical rank $k\ge2$，记 $n=k-1$。假设存在归一化实际物理共同零模 $\Psi_k$ 与 $\Omega_n$，满足

\[
Q_{k,\alpha}\Psi_k=0,\qquad
Q_{n,\alpha}\Omega_n=0,\qquad
\int \rho^{p_0}|\Psi_k|^2<\infty,\qquad
\int |U|_{\rm HS}^{p_c}|\Omega_n|^2<\infty,
\quad p_0,p_c>4.
\tag{1}
\]

只需选取 $p_0,p_c<5$；更高矩不会被默默使用。$k=2$ 时 child 是平凡 rank-$1$ 模块。$c\in\mathbb R^9$ 是相对中心，$U$ 是全部 child 坐标，$z$ 是全部二元法向坐标；所有范数、积分和电荷都使用实际物理测度或其等价幺正坐标表达。

在 $|c|\asymp R$ 上取 child cutoff $L=R^{5/6}$，令 $v_L$ 为归一化的 $\Omega_n$ 截断。真实零模 cutoff 恒等式给

\[
\|Q_{n,\alpha}v_L\|
=o(L^{-(p_c+2)/2})=o(R^{-5/2}).
\tag{2}
\]

其四阶矩、动能和曲率范数保持固定秩一致有界。用 $\Gamma_n v_L$ 作测试 lift 的 child 初态，使 graded 电荷
$Q_n\otimes1+\Gamma_n\otimes D_\alpha$ 的目标恰为 $v_LD_\alpha$；不要求 $\Omega_n$ 有指定 parity。

相对中心电荷写成

\[
D_\alpha=-iM_{\alpha i}\partial_i,\qquad
M_{\alpha i}=\gamma^i_{\alpha\beta}\theta_\beta,\qquad
\{M_{\alpha i},M_{\alpha j}\}=\delta_{ij},\qquad
D_\alpha^2=-\tfrac12\Delta .
\tag{3}
\]

$\theta$ 作用于完整 $256$ 维模块，不截取 singlet、偶 parity 或某个特定角动量分量。

已有实际 lift 在一个固定角向 cell 上，对
$\varphi_R(c)=R^{-9/2}\varphi(c/R)$ 满足

\[
Q_{k,\alpha}\mathcal T_{\alpha,R}\varphi_R
=E_{\alpha,R}D_\alpha\varphi_R+\mathcal E_{\alpha,R}\varphi,
\qquad
\|\mathcal E_{\alpha,R}\varphi\|
\le C_kR^{-5/2}\|\varphi\|_{H^1}.
\tag{4}
\]

这是[第 70 批式 (34)–(39)](binary-finite-momentum-return.md)的实际一次法向修正接口，包含完整慢电荷、Gauss、物理 cutoff 和修正返回。不同 selected 真空在标量中心的一阶 child jet 相同，所以其目标嵌入差为 $O_k(R^{-2})$；乘一次中心导数后为 $O_k(R^{-3})$，可在 (4) 精度内统一目标。

取稍大的真实物理壳管质量

\[
M_R=\int_{\widetilde{\mathcal A}_R}|\Psi_k|^2,\qquad
\widetilde{\mathcal A}_R\subset\{c_kR\le\rho\le C_kR\}.
\tag{5}
\]

所有扩大壳在 dyadic $R$ 上有限重叠，因此
$\sum_R R^{p_0}M_R<\infty$。

## 全角向粘合

局部角锥方程本身不能删除侧向通量。本节在已有 $R^{-5/2}$ 精度上实际粘合，之后才使用全空间的 Dirac 逆。

取内禀规范切片 $c\cdot z=0$，其脱离块的规范矩阵为 $K_c=r^2I-c\cdot U$。在 $|U|\le2r^{5/6}$ 上，它在充分大的 $r$ 一致可逆。快坐标属于 $T_{c/r}S^8\otimes\mathbb C^{k-1}$；无需选择全局切向标架。

选取 $S^8$ 的有限个固定轴向 cell，每个 cell 上相对中心与轴 $e_\nu$ 的夹角有统一余量，child/center 谱间隙为 $c_kR$。使用对 $X\cdot e_\nu$ 的实际二元规范固定。轴向 chart 到上述内禀切片的规范变换，由隔离的矩阵谱子空间的解析投影构造；其偏离 block diagonal 的生成元满足

\[
h_{\nu\mu}=O_k(z/R),\qquad
\delta(c,U)=O_k(z^2/R).
\tag{6}
\]

后一式是慢坐标的改变量：一阶 off-diagonal 规范旋转不改变 diagonal block，首项为二阶。精确识别线性快坐标变化后，剩余 $\delta z=O_k(z^3/R^2)$；Jacobian 和密度共轭的相应余项更小。只对脱离块求逆，保留全部 child 矩阵坐标，因此不在 child 内部简并处求逆。所有界都在同一固定秩、带间隙余量的物理管域中成立。

标量中心的快基态是共同中央 oscillator 的唯一真空线。其 Spin(9) 轨道的 stabilizer 为 Spin(8)，而 Spin(8) 没有非平凡的一维连续酉表示；故真空线可取共同的全局相位。相对 Clifford 模块始终用固定实验室 gamma frame 表示，chart 变换不额外引入一个自由选择的慢 spin bundle。

在非零 $U$ 上，不同 selected Gaussian/sea 的首 jet 由 commuting 方向匹配，故

\[
\|(J_\nu-J_\mu)(c,U)\|
\le C_k|U|_{\rm HS}^2/R^2
\tag{7}
\]

适用于已把共同中央真空及线性 fast 坐标识别后的嵌入差。用 child 四阶矩积分后为 $O_k(R^{-2})$。规范旋转作用于 fast/slow fermion 的混合部分为 $O_k(z/R)$；Gaussian 宽度 $z=O_k(R^{-1/2})$ 使其嵌入范数为 $O_k(R^{-3/2})$。

慢坐标移动不能直接以二阶测试导数估计，因为 (4) 只给 $H^1$ 测试范数。这里把导数转移到实际 $\Psi_k$。令 $\chi_R$ 是扩大壳管上的物理 cutoff。零模 IMS 恒等式、$V_B\ge0$ 以及固定秩的 $Y_F\ge-C_k\rho$ 给

\[
\|p(\chi_R\Psi_k)\|
\le C_kR^{1/2}\sqrt{M_R}.
\tag{8}
\]

确切地，$q_k[\chi_R\Psi_k]=\frac12\||\nabla\chi_R|\Psi_k\|^2\le C_kR^{-2}M_R$，而其支撑上 $\rho\le C_kR$；将费米势移到右侧即得 (8)。在有间隙的 chart 中，原生物理梯度控制相应坐标的协变梯度，常数仅依赖固定秩和角度余量。

由 (6)，坐标移动作用于波函数的差可写成沿 chart 插值的 $\delta(c,U)\cdot p\Psi_k$ 积分。在投影到 Gaussian 时，$\|z^2J\|=O_k(R^{-1})$，故该差由
$R^{-2}\|p(\chi_R\Psi_k)\|$ 控制。Gaussian 尾与原生快 cutoff 的差指数小。因此两个实际局部投影 $a_\nu,a_\mu$ 在重叠壳满足

\[
\|a_\nu-a_\mu\|_{L^2(\mathcal A_R)}
\le C_kR^{-3/2}\sqrt{M_R}.
\tag{9}
\]

取角向 partition $\sum_\nu\eta_\nu=1$，在内禀切片上将局部快截面拼接并归一化，得到一个实际纤维投影 $a(c)$。式 (7) 支付归一化差，式 (9) 同样适用于 $a_\nu-a$。将各局部弱方程用于 $\eta_\nu\varphi_R$ 再求和；共同项的 partition 导数由 $\sum_\nu\nabla\eta_\nu=0$ 抵消。投影差与 $D_\alpha(\eta_\nu\varphi_R)$ 配对，仅使用一阶测试导数，新增误差为 $O_k(R^{-5/2})\sqrt{M_R}$。

再把 child cutoff 统一为 $L(c)=|c|^{5/6}$。它的导数以及固定壳/可变 cutoff 之差在电荷测试中为
$o(R^{-1-5p_c/12})\sqrt{M_R}=o(R^{-5/2})\sqrt{M_R}$。于是获得同一个全角向、完整模块值系数 $a(c)$，满足

\[
\begin{aligned}
\|a\|_{L^2(\mathcal A_R)}^2&\le C_kM_R,\\
\left|\langle a,D_\alpha\varphi_R\rangle\right|
&\le C_kR^{-5/2}\sqrt{M_R}\|\varphi\|_{H^1},
\qquad \alpha=1,\ldots,16 .
\end{aligned}
\tag{10}
\]

这是有限 chart 的实际投影构造。$k=2$ 的 Weyl 识别可在二重覆盖上完成后再施加物理对称性，不改变估计。这里的全角向粘合只证明到 $R^{-5/2}$，不能与某个单 chart 的更高精度修正直接拼接成更高精度的全局结论。

## 加权源与 Dirac 多极项

记 $f_\alpha=D_\alpha a$，以分布理解。令

\[
\delta_{\alpha,R}
=\|R^{11/2}f_\alpha(R\,\cdot)\|_{H^{-1}(\mathcal A_1)}.
\tag{11}
\]

式 (10) 给 $\delta_{\alpha,R}\le C_kR^{-3/2}\sqrt{M_R}$。因此对任意

\[
7<p<\min(9,p_0+3)
\tag{12}
\]

都有 $\sum_RR^p\delta_{\alpha,R}^2<\infty$。对 $a$ 乘一个固定内端 cutoff，仅新增紧支撑源；以下直接将其作为 $\mathbb R^9$ 上的 $L^2$ 函数。

固定一行 $D_1$。其基本解为

\[
G_1(x)=C\,\frac{M_{1i}x_i}{|x|^9},
\qquad D_1G_1=\delta_0,\qquad
|\nabla^jG_1(x)|\le C_j|x|^{-8-j}.
\tag{13}
\]

常数的相位不影响下述结论。对 dyadic 分解 $f_1=\sum_S f_{1,S}$，定义 monopole 系数
$b=\sum_S\langle f_{1,S},1\rangle$。$H^{-1}$ 与光滑 cutoff 对偶给
$|\langle f_{1,S},1\rangle|\le CS^{7/2}\delta_{1,S}$；由于 $p>7$，该和绝对收敛。

在目标壳 $|x|\asymp R$，减去总 monopole 后，内源 $S<R/4$ 的 Taylor 余项和外源 $S>4R$ 的两个项分别满足

\[
\begin{array}{ll}
S<R/4:
&\|G_1*f_{1,S}-G_1\langle f_{1,S},1\rangle\|_{L^2(\mathcal A_R)}
\le C(S/R)^{9/2}\delta_{1,S},\\[2mm]
S>4R:
&\|G_1*f_{1,S}\|_{L^2(\mathcal A_R)}
\le C(R/S)^{9/2}\delta_{1,S},\\
&\|G_1\langle f_{1,S},1\rangle\|_{L^2(\mathcal A_R)}
\le C(S/R)^{7/2}\delta_{1,S}.
\end{array}
\tag{14}
\]

同尺度项由局部 order $-1$ 算子 $G_1:H^{-1}\to L^2$ 控制。远距项对核用 $H^1$ 测试范数，所以这些估计不要求 $f_1$ 是 $L^2$ 函数。

乘 $R^{p/2}$ 后，第一和第三个卷积核的 dyadic 衰减指数为 $(9-p)/2$ 与 $(p-7)/2$，均为正；第二项衰减更快。离散 Young 不等式给

\[
a(c)=G_1(c)b+w(c),\qquad
\int_{|c|>1}|c|^p|w(c)|^2\,dc<\infty .
\tag{15}
\]

这里使用了全空间的 $L^2$ 恒等式 $a=G_1*(D_1a)$；可能的差是全空间 $L^2$ Dirac 零解，Fourier 变换表明它为零。式 (15) 中 $G_1b$ 只在外区使用，内区可作任意光滑截断。

## 十六行共同约束排除 monopole

因为 $D_\alpha w$ 保持 (11) 的同一加权 $H^{-1}$ 界，式 (15) 和所有 $f_\alpha$ 的界迫使

\[
D_\alpha(G_1b)=0\quad\text{于 }c\ne0,\qquad
\alpha=1,\ldots,16.
\tag{16}
\]

理由是非零 $D_\alpha(G_1b)$ 齐次次数为 $-9$，其壳源范数为常数乘 $R^{-7/2}$，与 $p>7$ 的加权可和性矛盾。

下面在完整 Clifford 模块内证明 (16) 只允许 $b=0$，无需预先取 Spin(9) singlet。一般的次数 $-8$、角动量 $1$ 项写成
$|c|^{-9}c_iv_i$。将 $D_\alpha$ 作用后比较 $c_ic_9$ 系数，利用 $M_{\alpha9}^2=\frac12$，得到

\[
v_i=2M_{\alpha i}M_{\alpha9}v_9,\qquad
\|v_i\|=\|v_9\|\quad(i<9).
\tag{17}
\]

在 $\{\theta_\beta,\theta_\gamma\}=\delta_{\beta\gamma}$ 约定下，定义

\[
J_{ij}=-\frac{i}{4}\theta_\beta
(\gamma^i\gamma^j)_{\beta\gamma}\theta_\gamma .
\tag{18}
\]

对 (17) 求和 $\alpha$，使用
$\sum_\alpha M_{\alpha i}M_{\alpha9}=4iJ_{i9}$，得到

\[
v_i=\frac{i}{2}J_{i9}v_9,\qquad
\sum_{i<9}\|J_{i9}v_9\|^2=32\|v_9\|^2 .
\tag{19}
\]

完整 $256$ 维模块的 Spin(9) 分解为 $44\oplus84\oplus128$，见 [Hoppe–Lundholm–Trzetrzelewski 的 Clifford 表示与式 (1)](https://arxiv.org/pdf/0809.5270v2)。三个表示的二次 Casimir 都是 $18$：在 $B_4$ 正交权坐标中
$\rho=(7/2,5/2,3/2,1/2)$，相应最高权为
$(2,0,0,0)$、$(1,1,1,0)$、$(3/2,1/2,1/2,1/2)$，直接计算
$(\lambda,\lambda+2\rho)=18$。故

\[
\sum_{i<9}\|J_{i9}v_9\|^2
\le\sum_{i<j}\|J_{ij}v_9\|^2
=18\|v_9\|^2 .
\tag{20}
\]

式 (19)–(20) 迫使所有 $v_i=0$，即 $b=0$。这也说明不能从一行 Dirac 方程留下的 $r^{-8}$ 分支推断真实十六行通道尾。

因此 (15) 直接给

\[
\boxed{\displaystyle
\int_{|c|>1}|c|^p|a(c)|^2\,dc<\infty
\quad\text{对每个 }p<\min(9,p_0+3).
}
\tag{21}
\]

证明先取 (12) 范围内的 $p$，其余较低阶由 $L^2$ 和单调性得到。$r^{-9}Y_2$ 的自由共同分支仍被允许；它的矩临界阶正是 $9$，与 (21) 一致。

## 幅度传输的实际收益与缺口

全角向构造使第 70 批局部角 cutoff 的侧向通量可以在全部 cell 之和中抵消；代价已经计入 (9)–(10)。对
$Z(c)=r^2Y_2(\omega)$ 的增长调和测试，若某个实际保留项确实封闭成
$W_3(c)a(c)$，且 $\|W_3(c)\|\le C_kr^{-3}$，则 dyadic 幅度源受控于

\[
C_kR^{5/2}\|a\|_{L^2(\mathcal A_R)}.
\tag{22}
\]

式 (21) 提供任意一个 $p>7$，故 (22) 在 dyadic 壳上绝对可和。更一般地，这个结论只需要该封闭振幅有某个 $p>5$ 阶矩。

但现有完整误差仍含 child 正交分量、frame/几何混合和随 $c$ 变化的 child cutoff。它们的 (10) 控制使用总真实质量 $M_R$，不能替换成 $\|a\|^2$。原来的壳幅度预算仍为

\[
|\langle\Delta a,\chi_RZ\rangle|
\le C_kR^3\sqrt{M_R},
\tag{23}
\]

仅由 $p_0<5$ 矩不足以求和。式 (21) 没有把这些不封闭源变成 (22)，也没有控制任意实际 child-orthogonal 通道的矩。

因此本批实际改进是：选定零模通道中封闭的 $R^{-3}$ 传输项已不再受原有矩阶不足的阻碍。仍需显式保留或消去不封闭耦合，或对其投影质量取得新估计，才能得到实际边界振幅极限。

## 实际法向 Hamiltonian 能隙

下面的消元保留整个 child Hilbert 空间，不先投到 $\Omega_n$。为表示秩损失，暂记总秩 $N$、二元颜色维数 $M$；singleton 时 $M=N-1$。所有结论最终只在固定 $N$ 使用。

在实际密度共轭的轴向 chart 上取

\[
R\le\Delta\le2R,\qquad |b_{\rm child}|\le\delta_NR .
\tag{24}
\]

只在慢变量的有余量管域边界施加 Dirichlet 条件，快变量先取全空间。轴向规范的隔离条件只涉及 $b_e$，不要求 $z$ 有界；原生重构和 Gauss 平方仍在此 chart 上精确成立。这一选择避免把一个 fast Dirichlet 解零延拓后遗漏其法向边界分布。

令 $J_b$ 为实际 selected moving Gaussian–sea 列，保留全部慢 Clifford 模块，$P=JJ^*$、$Q=1-P$。$J$ 可以先乘物理不变的原生快 cutoff $|z|\lesssim a_fR$ 并逐纤维归一化；Gaussian 尾及其所需导数为 $O_N(R^Ce^{-c_NR^3})$。无论是否给 $J$ 加这个 cutoff，法向逆都在整个快空间上定义。$P$ 逐慢纤维作用，保持残余 Gauss 等变性。

记中央快 Hamiltonian 为 $H_f^c=\Delta\mathcal N$，中央真空投影为 $P_c$。Gaussian 和 fermion polarization 的解析依赖给

\[
\|P-P_c\|\le C\sqrt M\,\delta_N+O_N(R^Ce^{-c_NR^3}).
\tag{25}
\]

因此在 $Qv=v$ 上，充分小的 $\delta_N$ 使

\[
q_f^c[v]\ge cR\|v\|^2,\qquad
q_{\rm osc}[v]\le CMq_f^c[v],
\tag{26}
\]

其中 $q_{\rm osc}$ 包含完整快动能与 $R^2|z|^2$，不减去真空常数。

实际物理动能具有原生重构形式

\[
q_K[v]=\tfrac12\|p_bv\|^2+\tfrac12\|p_zv\|^2
+\tfrac12\|A p_zv+Bp_{b_\perp}v-\mathcal J_bv\|^2.
\tag{27}
\]

这里 $A,B,\mathcal J_b$ 包含原生轨道、spin 和半密度项；它们与[联合正规图估计](binary-joint-regularity.md)使用同一物理共轭。下界中保留最后一项的非负性，不把 Gauss 约束替换成单独的 child singlet 条件。

保留完整普通 child 与中心形式 $q_s$。其非负性可由全部十六行慢电荷的平方平均得到；超代数中的 child Gauss 项在 gamma 迹中抵消。这对一般慢截面成立，未要求法向修正仍是 child singlet，也没有把 $q_s$ 换成纯慢动能。

其余相互作用的直接有限矩阵估计为

\[
\begin{aligned}
|\text{快二次势差}|&\le C(\delta_N+\delta_N^2)q_{\rm osc},\\
|\text{非中央快 Yukawa 差}|
&\le CM\delta_NR\|v\|^2,\\
\|Y_{\rm mix}(z)\|&\le C\sqrt{NM}\,|z|.
\end{aligned}
\tag{28}
\]

快四次势非负；child 曲率与快二次项的交叉由第一行支付。利用 (26)，混合 Yukawa 项满足

\[
|\langle v,Y_{\rm mix}v\rangle|
\le CM\sqrt{N/R^3}\,q_f^c[v].
\tag{29}
\]

例如，$\||z|v\|\le C\sqrt M\,R^{-1}q_f^c[v]^{1/2}$，
$\|v\|\le CR^{-1/2}q_f^c[v]^{1/2}$，代入即得。半密度表达中若另写出标量项，其固定秩 $O_N(R^{-2})$ 界也可由 (26) 吸收。

所以一组保守的充分条件是

\[
M\delta_N\le c,\qquad R^3\ge CNM^2.
\tag{30}
\]

在此条件下，实际完整形式压缩满足

\[
\boxed{
q_H[v]\ge\tfrac12q_f^c[v]+q_s[v]\quad(Qv=v),\qquad
D_R=QH_{\rm Dir}Q,\qquad
\|D_R^{-1}\|\le C_N/R .
}
\tag{31}
\]

$D_R$ 由闭的压缩形式定义；$Q$ 的慢导数始终包含在 $q_H[v]$ 中。由于固定秩 Yukawa 势在慢管域中至多为 $C_N(R+|z|)$，同一估计还控制全部正的原生动能与 oscillator 形式。它不需要慢动量 cutoff。

式 (30) 明确暴露了范围：本比较不能在固定 $N/R^3$ 的自然大秩尺度上闭合，不能将它表述成统一于秩的法向能隙定理。

## Agmon 逆与慢边界

令 $v=D_R^{-1}r$，$r\in QL^2$。对有界慢 Lipschitz 权 $f(b)$，$[Q,e^f]=0$；因而 $e^fv$ 仍属于同一个法向形式域。原生平方 (27) 给出精确加权恒等式

\[
q_H[e^fv]-\operatorname{Re}q_H(v,e^{2f}v)
=\frac12\int e^{2f}
\bigl(|\nabla f|^2+|B\nabla_\perp f|^2\bigr)|v|^2.
\tag{32}
\]

spin、半密度和 connection 项保留在原生一阶行中，只是它们与标量权交换，故不另外出现在右侧。形式证明先用有界光滑权与原生 core，再作 Lipschitz 逼近；没有假设法向逆保持一个额外的强二阶域。

由 $\|B\|\le C_N|z|/R$，选择 $|\nabla f|\le a_N\sqrt R$ 后，右侧受控于
$C_Na_N^2(R\|e^fv\|^2+R^{-1}\|ze^fv\|^2)$。式 (26)、(31) 在足够小的固定 $a_N$ 下吸收它，得到

\[
\boxed{
\|e^fD_R^{-1}e^{-f}\|\le C_N/R,
\qquad
\|e^fD_R^{-1}e^{-f}\|_{L^2\to\text{原生正形式}}
\le C_NR^{-1/2}.
}
\tag{33}
\]

这里第二项的目标范数是被 (31) 控制的动能/oscillator 形式范数；一阶行作用于权的交换项也已吸收。

若源支撑与慢边界 collar 的距离至少 $c_NR$，取
$f=a_N\sqrt R\,\operatorname{dist}(b,\operatorname{supp}r)$ 并截断，则 collar 上的 $L^2$ 与正形式范数分别为

\[
C_NR^{-1}e^{-c_NR^{3/2}}\|r\|,
\qquad
C_NR^{-1/2}e^{-c_NR^{3/2}}\|r\|.
\tag{34}
\]

快空间保持完整。实际测试截面可用物理不变的快 form-core cutoff 趋于 $1$ 来逼近；原生正形式控制保证这些逼近收敛。此步骤不把一个有限快边界的未知通量丢掉。

## 完整 child 的实际 Schur 方程

在慢变量内支撑的光滑测试 core 上定义实际块

\[
A_R=J^*HJ,\qquad B_R=QHJ,\qquad
F_R=A_R-B_R^*D_R^{-1}B_R .
\tag{35}
\]

这些都是原始物理算符或其闭形式的块；$B_R$ 包含移动投影导数、原生度量和全部普通 child 算符。测试 core 上 $B_Ru\in L^2$；最终的恒等式按形式对偶延拓，不把它假设成在整个慢 $L^2$ 上有界的乘子。

令

\[
v=D_R^{-1}B_Ru,\qquad \Gamma u=Ju-v.
\tag{36}
\]

块乘法给精确的内部弱恒等式 $H\Gamma u=JF_Ru$。为了与全局实际零模配对，选择慢 cutoff $\eta=1$ 于 $u$、$B_Ru$ 的支撑附近，其导数支撑距源 $c_NR$，且
$|\nabla\eta|\le C_N/R$、$|\nabla^2\eta|\le C_N/R^2$。实际物理测试截面
$\Gamma_{\rm loc}u=Ju-\eta v$ 满足

\[
\boxed{
H\Gamma_{\rm loc}u
=J\eta F_Ru-[H,\eta]D_R^{-1}B_Ru .
}
\tag{37}
\]

这是原生形式对偶恒等式。它不需要一个未经证明的 $zD_{\rm orbit}v$ 强范数界。

具体地，以

\[
\|w\|_{\mathfrak h_R}^2=q_H[w]+C_NR\|w\|^2
\tag{38}
\]

作局部移位形式范数。精确 commutator 形式只含一次 cutoff 梯度与一阶原生行；结合 (34) 得

\[
\boxed{
\|[H,\eta]D_R^{-1}B_Ru\|_{\mathfrak h_R^*}
\le C_NR^{-2}e^{-c_NR^{3/2}}\|B_Ru\|.
}
\tag{39}
\]

两个典型因子分别是
$R^{-1}(R^{-1}\|B_Ru\|)\|p w\|$ 与
$R^{-1}(R^{-1/2}\|B_Ru\|)\|w\|$；
$\|w\|\le C_NR^{-1/2}\|w\|_{\mathfrak h_R}$ 使两者都是 (39) 的阶数。原生 $B$ 行由同一正形式控制。

若 $H\Psi_k=0$，令完整 child 振幅 $h=J^*\Psi_k$，则以 $\Gamma_{\rm loc}u$ 作实际测试得到

\[
\boxed{
\langle\eta h,F_Ru\rangle
=\langle\Psi_k,[H,\eta]D_R^{-1}B_Ru\rangle .
}
\tag{40}
\]

在需要时先乘覆盖 commutator 支撑的外侧物理 cutoff，再取 form-core 极限。式 (1) 的位置矩、零模 IMS 与原生形式控制保证这些配对合法。右侧是明确的指数小边界泛函；这里没有从 Hamiltonian 误差反推更高精度 charge 误差。

式 (40) 中 $h$ 仍是完整 child Hilbert 空间值函数。进一步投到 $\Omega_n$ 会产生真正的 child-orthogonal 作用项；它们正是 (23) 尚未闭合的来源之一，不能用符号 $F_R$ 将其隐藏。

## 修正度量与后续精度

实际法向逆还给一个直接的事后修正规则。若某个图截面 $\Phi u$ 的法向 Hamiltonian 缺陷为 $r=QH\Phi u\in L^2$，则

\[
\Phi_{\rm corr}u=\Phi u-D_R^{-1}r,\qquad
\|\Phi_{\rm corr}u-\Phi u\|\le C_NR^{-1}\|r\|,
\tag{41}
\]

并且在同一实际 Dirichlet 形式域上

\[
\boxed{
q_H[\Phi_{\rm corr}u]-q_H[\Phi u]
=-\langle r,D_R^{-1}r\rangle .
}
\tag{42}
\]

这是精确完成平方；若 $r=o(R^{-1})$，修正的形式能量为 $o(R^{-3})$。因此计算实际有效 $R^{-3}$ 形式系数并不必先证明一个全局小的 Neumann 或 Duhamel 级数。慢边界局部化另由 (39) 支付。

精确图的 Gram 为

\[
G_R=\Gamma^*\Gamma
=I+B_R^*D_R^{-2}B_R .
\tag{43}
\]

在已控制的加权光滑 packet 类上，若 $\|B_Ru\|=O_N(R^{-1/2})$，则图修正为 $O_N(R^{-3/2})$，其 Gram 修正从 $R^{-3}$ 开始。这里是该 packet 类的图估计，不是整个慢 $L^2$ 上的统一小范数声明。

若改用等距通道，实际压缩必须是

\[
G_R^{-1/2}F_RG_R^{-1/2}.
\tag{44}
\]

其首个度量项形式上含
$-\frac12\{B_R^*D_R^{-2}B_R,H_s\}$，所以在完整 ordinary-child 空间不能因 $G_R-I$ 很小就直接删去。直接的零能弱方程 (40) 使用 $F_R$，无需先作这一步归一化。

当前尚未完成 $F_R$ 到 $R^{-3}$ 的实际展开及完整 child 加权域估计。式 (31)–(44) 提供了一个保留全部物理项、带明确边界成本的接口；它不是已经计算出的封闭 $256$ 维有效方程。

## 自然尺度仍缺的量

本批没有得到统一于秩的 $a(c)$ 加权常数、内端振幅或通道覆盖。即便以后证明某个实际全角向通道在自然壳上由 $A_kr^{-9}Y_2$ 主导，仍需此前识别的量级

\[
|A_k|^2\kappa_k^9\lesssim k^{8/3},
\qquad \kappa_k=\sqrt{(k-1)/k},
\tag{45}
\]

以及内部质量和多通道误差控制，才能推进相应容量下界。单靠归一化允许 $O(k^3)$，式 (21) 的固定秩有限矩没有提供所缺的 $k^{-1/3}$ 抑制。

因此可继续使用的新结果是实际投影通道的三阶矩增益，以及含完整 ordinary-child/Gauss/边界的实际 Schur 传输接口。未解问题仍是有效压缩的具体不封闭项、自然尺度上的统一控制与实际边界振幅；原题的存在性判定保持未解决。
