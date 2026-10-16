# 第 70 批：有限动量的完整源与正规返回

## 结论与边界

本批沿用[第 69 批](binary-full-momentum-source.md)的实际共轭次序，得到标量背景处完整纵向有限速度族的首阶列。这里先合并原生静态算符、Gaussian breathing 连接与第二 BF 速度交换子，再作用于真正的 $U_\parallel J$。结果对亚临界矩阵动量 $d$ 精确，保留 $[d,D_q]\ne0$ 的次序；其 $0B2F$ companion 恰为零。

在 $d=tI$ 的相对中心动量支上，完整 $2B0F$ 行有显式、对全部慢 Clifford 态成立的标量 Gram。进一步可以精确优化共同十六行的快正规修正：修正产生的 $0B2F$ 返回项不能丢弃，最优返回能量仍严格为正。把完整自由慢动能加入正规逆后，修正的范数可以变小，但有明确的非零返回下界。这些是冻结首阶族的结论；实际慢势、横向速度、非中心背景和完整 Duhamel 余项尚无联合大秩预算。

child 侧不再要求统一外区谱隙。由第 69 批真实远通道 lift 的伴随，可以从实际 parent 零模导出通道系数的共同十六行弱 Dirac 方程。其精度还不足以控制允许的衰减支在无穷远的振幅；后文给出保留角向侧边通量的恒等式及所缺的精度阈值。

本批未得到质量尺度的完整物理候选、自然壳层的容量下界或正点谱原子。以下新增推导尚待独立复核。

## 有限纵向输入

沿用

\[
N=m+\ell,\quad M=m\ell,\quad
\mu=\tau\Delta,\quad
\varepsilon=(\tau\Delta^3)^{-1/2},\quad
\lambda=\frac{N}{\tau\Delta^3},
\qquad
D_q=\mathsf D(q).
\tag{1}
\]

$q$ 遍历完整慢颜色基，包括相对中心，且
$\sum_qD_q^2=NI$。固定参考间隔 $\Delta$，取标量纵向背景、零横向慢背景及 $\pi_\perp=0$。下文提取实际 $Q/\sqrt\mu$ 的完整 $\varepsilon$ 阶系数，同时不展开

\[
d=\frac{\mathsf D(p_e)}{4\tau\Delta^2},\qquad
\|d\|\le\rho<1,\qquad
C=(1-d^2)^{-1/2}.
\tag{2}
\]

这不是一个严格局域且动量固定的正规化慢态。所有有限动量公式先是冻结符号族；实际 Fourier 算符与背景导数放回最后的精确接口。

记 $J_c=J_{\rm col}$、$J_F=\gamma^e\otimes J_c$，$x=\sqrt\mu z$、$k=p_z/\sqrt\mu$。采用[第 67 批](binary-velocity-resummation.md)的同一个纯玻色幺正，有

\[
U_\parallel^*aU_\parallel=Ca-iCd\,a^\dagger,\qquad
U_\parallel^*(E_v+V_{\parallel,v})U_\parallel=E_{v,r},
\quad r=\sqrt{1-d^2}.
\tag{3}
\]

$E_{v,r}J=0$，其共同快振子频率位于
$[\mu(1-\rho^2),\mu]$。以下不把全慢算符换成 child singlet 或选定慢自旋。

需要全 Hilbert 空间上的 Fourier 幺正时，使用第 67 批的全局光滑 clipping，使其在这里的亚临界动量窗口上等于 $d$。窗口外的 clip 源留在完整物理差算符中；下文的有限 $d$ 恒等式只声称于未触发 clipping 的窗口。

## 原生项在新输入上的返回

冻结 BF 生成元为 $S_0$。完整 CAR/CCR 计算给出

\[
\begin{aligned}
[E_v,S_0]_B=\frac1{4\Delta}\sum_{qrs}\Big[
&\theta_s^q(\gamma^s\gamma^rv)
(x_r^{\mathsf T}J_cD_qx_s-k_r^{\mathsf T}J_cD_qk_s)\\
&+\theta_s^q(\gamma^s\gamma^e\gamma^rv)
\operatorname{Weyl}
(k_r^{\mathsf T}D_qx_s+x_r^{\mathsf T}D_qk_s)
\Big].
\end{aligned}
\tag{4}
\]

第二行在交换两个空间 slot 后只剩对角项，它由完整中心 Gaussian breathing 连接

\[
\frac1{4\Delta}\sum_{qr}\theta_s^q(\gamma^ev)
(x_r^{\mathsf T}D_qk_r+k_r^{\mathsf T}D_qx_r)
\tag{5}
\]

恰好抵消。将第一行与原生 $[z,z]$ 顶点合并，得到

\[
\boxed{
K_{0,v}^{B}
=-\frac1{4\Delta}\sum_{qrs}
\theta_s^q(\gamma^{sr}v)
(x_r^{\mathsf T}J_cD_qx_s+k_r^{\mathsf T}J_cD_qk_s).
}
\tag{6}
\]

它保持玻色数，故 $K_{0,v}^{B}J=0$。令 $R_{0,v}$ 包含全部中心原生首阶项：Gaussian/sea 连接、spin Gauss 与半密度均包括在内。则
$K_{0,v}=R_{0,v}+[E_v,S_0]$。既有中心共同首列恒等式给
$K_{0,v}J=0$。式 (4)–(6) 之后的剩余部分仅是快费米二次式及其标量常数，因而分别湮灭费米真空。它与纯玻色 $U_\parallel$ 对易，也湮灭 $U_\parallel J$。

因此，式 (6) 在新输入上的使用保留了完整费米部分。重要变化是 $K_{0,v}^{B}$ 虽然湮灭 $J$，通常并不湮灭 $U_\parallel J$。

## 第二 BF 速度项

对快空间实矩阵 $A$ 定义

\[
\mathcal F(A)=\theta_f(Ax-J_FA k),\qquad
\mathcal C_{q\beta,r}
=\gamma^e\gamma^re_\beta\otimes D_q .
\tag{7}
\]

于是

\[
V_{\parallel,v}=\sqrt\mu\,\mathcal F(\mathsf L_vd),
\qquad
S_0=\frac1{4\sqrt\mu\Delta}
\sum_{q\beta}\mathcal F(\mathcal C_{q\beta})\theta_{s,\beta}^q,
\]

\[
\boxed{
\frac12[V_{\parallel,v},S_0]
=\frac1{8\Delta}\sum_{q\beta}
\{\mathcal F(\mathsf L_vd),\mathcal F(\mathcal C_{q\beta})\}
\theta_{s,\beta}^q .
}
\tag{8}
\]

式 (8) 是全算符恒等式，含费米 CCR/CAR 常数。每个 $\mathcal F$ 是 BF-pair 产生子与湮灭子的和。其反对易积中的两个产生子项和两个湮灭子项分别因费米反对易而消失；混合项只含 $a^\dagger a$、$f^\dagger f$ 与常数。因此它分别保持 $N_B,N_F$。在 $U_\parallel$ 前后都没有 $0B2F$ 输出。

其玻色部分为

\[
\begin{aligned}
\frac1{8\Delta}\sum_{qrs}\Big[
&\theta_s^q(\gamma^s\gamma^e\gamma^rv)
(x_r^{\mathsf T}dD_qx_s+k_r^{\mathsf T}dD_qk_s)\\
&+\theta_s^q(\gamma^s\gamma^rv)
\operatorname{Weyl}
(k_r^{\mathsf T}J_cdD_qx_s-x_r^{\mathsf T}J_cdD_qk_s)
\Big].
\end{aligned}
\tag{9}
\]

不能仅取 (8) 作用于真空；同阶的 (6) 在挤压输入上给出速度一次的 pair 源。

## 非交换矩阵动量

以下 spin 矩阵的行指标是慢 spin，列指标是 charge。令

\[
\begin{aligned}
(H_{0,q})_{rs}&=-\frac{\gamma^{sr}J_cD_q}{4\Delta},\\
(H_{1,q})_{rs}
&=\frac{-\delta_{rs}\gamma^e\{d,D_q\}
+\gamma^{ser}[d,D_q]}{16\Delta},\\
(L_{1,q})_{rs}
&=-\frac{\delta_{rs}J_c\{d,D_q\}
+\gamma^{sr}J_c[d,D_q]}{8\Delta},\\
H_q&=H_{0,q}+H_{1,q},\qquad
\mathcal A_q=2H_q-iL_{1,q}.
\end{aligned}
\tag{10}
\]

只在空间、颜色 slot 上取转置时，$H_0,H_1$ 对称，$L_1$ 反对称。由 (6)、(9) 得玻色算符
$a^\dagger\mathcal A_qa+\operatorname{Tr}_{\mathbb R}H_{1,q}$。
费米真空上的完整费米部分再给一个
$\operatorname{Tr}_{\mathbb R}H_{1,q}$，其正规排序后的剩余项为零。

按 (3) 真正共轭后，完整中心首阶列为

\[
\boxed{
U_\parallel^*
\left(K_{0,v}+\tfrac12[V_{\parallel,v},S_0]\right)
U_\parallel J
=r_{0,v}(d)J+r_{2,v}(d)J,
}
\tag{11}
\]

\[
\begin{aligned}
r_{2,v}(d)J
&=\sum_{q\beta}\theta_{s,\beta}^q
a^\dagger(P_q(d))_{\beta v}a^\dagger J,\\
P_q(d)
&=-iC\{H_q,d\}C-\tfrac12C[L_{1,q},d]C\\
&=-\tfrac i2C(\mathcal A_qd+d\mathcal A_q^{\mathsf T})C,\\
r_{0,v}(d)
&=-\frac4\Delta\sum_q\theta_s^q(\gamma^ev)
\operatorname{Tr}_{\mathbb C}
\left(\frac{d}{1-d^2}D_q\right).
\end{aligned}
\tag{12}
\]

没有 $0B2F$ companion。式 (10)–(12) 对有限 $d$ 精确，特别保留 $[d,D_q]$，不以标量交换近似替代矩阵动量。所有 pair 系数与 $J_c$ 对易，故该源在残余中心 $U(1)$ 下中性。

## 相对中心支的完整 Gram

取

\[
d=tI,\quad |t|<1,\qquad
t=\frac{\kappa p_{c,e}}{4\tau\Delta^2},
\quad \kappa=\sqrt{N/M},\qquad
\mu_t=\mu(1-t^2).
\tag{13}
\]

仍保留全部慢颜色与 Clifford 自由度。式 (12) 简化为

\[
\begin{aligned}
r_{2,v}(t)J={}&
\frac{it}{2\Delta(1-t^2)}
\sum_{qrs}\theta_s^q(\gamma^{sr}v)
a_r^\dagger J_cD_qa_s^\dagger J\\
&+\frac{it^2}{4\Delta(1-t^2)}
\sum_{qr}\theta_s^q(\gamma^ev)
a_r^\dagger D_qa_r^\dagger J,\\
r_{0,v}(t)
={}&-\frac{4t}{\Delta(1-t^2)}
\sum_q\operatorname{Tr}_{\mathbb C}(D_q)
\theta_s^q(\gamma^ev).
\end{aligned}
\tag{14}
\]

两个 pair 系数都是 $i$ 乘实矩阵。其快 Gram 实对称，慢 CAR 因而给出对整个慢模块成立的标量恒等式。$56$ 个有序非对角空间 slot、八个对角 slot 及 $\sum_qD_q^2=NI$ 给

\[
\boxed{
\begin{aligned}
\frac1{16}\sum_v(r_{2,v}J)^*(r_{2,v}J)
&=\mathcal E_2(t)I,\quad
\mathcal E_2(t)=
\frac{NM(28t^2+t^4)}{\Delta^2(1-t^2)^2},\\
\frac1{16}\sum_vr_{0,v}^*r_{0,v}
&=\frac{8NMt^2}{\Delta^2(1-t^2)^2}I .
\end{aligned}
}
\tag{15}
\]

两个快扇区正交，所以单独源项的完整平方是
$NM(36t^2+t^4)/[\Delta^2(1-t^2)^2]$。但真空行不能当独立正能量加入慢电荷：

\[
\boxed{
r_{0,v}(t)
=-\frac{\lambda}{1-t^2}\,
\theta_s^c(\gamma^ev)p_{c,e}.
}
\tag{16}
\]

它是中心动能系数的修正，会与原慢电荷干涉。pair 行则与慢真空列正交。

## 中性正规修正的两个输出

下面只分析已经完整给出的冻结首阶源，不假设实际高阶算符对修正的作用很小。采用快费米湮灭子
$f(w)=[\theta_f(w)+i\theta_f(J_Fw)]/\sqrt2$。在固定参考费米基中，可写

\[
E_v=\sqrt\mu(a^\dagger O_vf+f^\dagger O_v^\dagger a).
\tag{17}
\]

所选十六个 charge 各有酉 $O_v$。令 $\mathcal Y$ 为中性的 $1B1F$ 态，系数可以取值于整个慢 Hilbert 空间。无量纲 pair 行映射为

\[
(\mathcal C_B Y)_v
=a^\dagger\operatorname{Sym}(YO_v^{\mathsf T})a^\dagger J,
\qquad
\|\mathcal C_BY\|_{\rm row}^2
=\frac1{16}\sum_v\|(\mathcal C_BY)_v\|^2.
\tag{18}
\]

在该中性空间上，有

\[
\boxed{
\mathcal C_B^*\mathcal C_B=I,\qquad
\mathcal C_F^*\mathcal C_F=I,
}
\tag{19}
\]

其中 $\mathcal C_F$ 是同一个 $E_v/\sqrt\mu$ 的 $0B2F$ 输出。

可直接验证 (19)。取 $\gamma^e$ 对角基，快费米指标为 $(\sigma,c)$，$\sigma=1,\ldots,16$、$c=1,\ldots,M$；实玻色颜色分为两支 $A=0,1$。设 $\epsilon_\sigma=(\gamma^e)_{\sigma\sigma}$，则可选

\[
(O_v)_{(r,0,a),(\sigma,c)}
=i(\gamma^rv)_\sigma\delta_{ac},\qquad
(O_v)_{(r,1,a),(\sigma,c)}
=\epsilon_\sigma(\gamma^rv)_\sigma\delta_{ac}.
\tag{20}
\]

中性条件是 $Y_{r,1,a;\sigma c}
=i\epsilon_\sigma Y_{r,0,a;\sigma c}$。展开 pair 范数，直接项为 $\|Y\|^2$；交叉项是
$16^{-1}\sum_v O_vY^{\mathsf T}\overline O_v$。
两个颜色支求和使此项要求快 spin 指标的 $\gamma^e$ 符号相反，而
$\sum_v(\gamma^rv)_\sigma(\gamma^sv)_\tau
=(\gamma^r\gamma^s)_{\sigma\tau}$ 保持该符号，因此交叉为零。
第一式得证。又 $16^{-1}\sum_vE_v^2=2\mu$ 于总快激发数二的空间，且只有上述两个输出，遂得第二式。

这项恒等式解释了必须保留的返回：一个中性 $1B1F$ 修正产生的 pair 与 fermion-pair 平均平方相等。若给定源只有非零 $2B0F$ 行而其 $0B2F$ 行为零，则不能通过共同快正规修正把两者同时消去。

## 显式最优快返回

把 (14) 的 pair 行按 $\gamma^{sr}$ 与对角 $\gamma^e$ 分为 $r_{\rm off},r_{\rm diag}$，并用 row 范数。由 (19)，
$\Pi_B=\mathcal C_B\mathcal C_B^*$ 是真正的 pair 行空间正交投影。
Gamma trace 收缩给

\[
\boxed{
\begin{aligned}
\|\mathcal C_B^*r_{\rm off}\xi\|^2
&=\tfrac78\|r_{\rm off}\xi\|_{\rm row}^2,\\
\|\mathcal C_B^*r_{\rm diag}\xi\|^2
&=\tfrac18\|r_{\rm diag}\xi\|_{\rm row}^2,\\
\operatorname{Re}\langle\mathcal C_B^*r_{\rm off}\xi,
\mathcal C_B^*r_{\rm diag}\xi\rangle&=0 .
\end{aligned}
}
\tag{21}
\]

具体地，$\mathcal C_B^*R=2\cdot16^{-1}\sum_vR_v\overline O_v$。
设 $\alpha=t/[2\Delta(1-t^2)]$、$\beta=t^2/[4\Delta(1-t^2)]$，并令
$w_{\sigma c}=(-ie_c,\epsilon_\sigma e_c)$ 为两个实颜色支上的复向量。
定义中性系数

\[
Z_{r,a;\sigma c}\xi
=\sum_{q\beta'}(\gamma^r\gamma^e)_{\beta'\sigma}
(D_qw_{\sigma c})_a\theta_{s,\beta'}^q\xi.
\]

利用 $J_cw_{\sigma c}=-i\epsilon_\sigma w_{\sigma c}$ 及
$\sum_{s\ne r}\gamma^{sr}\gamma^s=-7\gamma^r$，直接得到
$\mathcal C_B^*r_{\rm off}=-7\alpha Z/8$、
$\mathcal C_B^*r_{\rm diag}=-i\beta Z/8$。
颜色迹 $\sum_{ac}(D_qw_{\sigma c})_a^*(D_{q'}w_{\sigma c})_a
=2\operatorname{Tr}_{\mathbb C}(D_qD_{q'})$ 为实数；
八个空间 slot、完整 spin 求和及慢 CAR 给
$Z^*Z=128NM\,I$。这证明 (21)，并显示混合内积可以纯虚而非零；它的实部恰为零。这里没有取慢自旋平均。

因此

\[
\|\mathcal C_B^*r_2(t)\xi\|^2
=\mathcal P(t)\|\xi\|^2,\qquad
\mathcal P(t)=
\frac{NM(196t^2+t^4)}
{8\Delta^2(1-t^2)^2}.
\tag{22}
\]

记 $T_E=(E_{v,t})_v/4$、$r=(r_{2,v}J\xi)_v/4$。在正规总快激发数二的空间，$T_E^*T_E=2\mu_t$。所有其它快激发数与此源正交，所以共同十六行最优解是

\[
\chi_{\rm fast}
=-\frac{T_E^*r}{2\mu_t},\qquad
\boxed{
\|\chi_{\rm fast}\|^2
=\frac{\mathcal P(t)}{4\mu_t}\|\xi\|^2 .
}
\tag{23}
\]

将它实际送回全部十六行，而非只看 pair 投影，得到

\[
\boxed{
\inf_{\chi\perp J}\|r+T_E\chi\|^2
=\left(\mathcal E_2(t)-\frac{\mathcal P(t)}2\right)\|\xi\|^2
=\frac{NM(252t^2+15t^4)}
{16\Delta^2(1-t^2)^2}\|\xi\|^2 .
}
\tag{24}
\]

其中剩余 pair 平方为 $\mathcal E_2-3\mathcal P/4$，新产生的 $0B2F$ 平方为 $\mathcal P/4$。后者正是忽略 companion 会漏掉的返回能量。

在平衡质量尺度 $\tau=1,\Delta=AN^{1/3}$，固定非零 $t$ 时，
$\|\chi_{\rm fast}\|^2\asymp\lambda M$，不能作为小范数的一次修正。式 (24) 是完整冻结驱动问题的最优值，尚不是实际候选的归一化能量；实际源算符作用于 $\chi_{\rm fast}$ 仍须另付预算。

## 包含自由慢动能的正规返回

有限慢动量不能在正规逆中随意丢弃。固定全部慢协向量 $p$，保留完整自由慢电荷
$a_v(p)=\sum_{iq}\theta_s^q(\gamma^iv)p_{i,q}$，则
$a_v(p)^2=h(p)=|p|^2/2$，并与纯快 $E_{v,t}$ 分次反对易。

在 $d=tI$ 支，定义

\[
T_{t,p}=\frac14(E_{v,t}+a_v(p))_v,\qquad
L_{t,p}=2\mu_t+h(p).
\tag{25}
\]

对 pair 源 $r$，最优正规修正与返回有精确公式

\[
\begin{aligned}
\chi_{t,p}
&=-L_{t,p}^{-1}T_{t,p}^*r,\\
\inf_{\chi\perp J}\|r+T_{t,p}\chi\|^2
&=\|r\|^2-L_{t,p}^{-1}
\left(\|T_E^*r\|^2+\|T_a^*r\|^2\right).
\end{aligned}
\tag{26}
\]

两个 adjoint 输出分别具有奇、偶快费米 parity，故没有交叉。由 (19)，
$\|T_E^*r\|^2\le\mu_t\|r\|^2$；完整自由慢 Clifford 关系给
$\|T_a^*r\|^2\le h(p)\|r\|^2$。所以对全部慢态

\[
\boxed{
\inf_{\chi\perp J}\|r+T_{t,p}\chi\|^2
\ge\frac{\mu_t}{2\mu_t+h(p)}\,
\mathcal E_2(t)\|\xi\|^2.
}
\tag{27}
\]

特别在 (13) 的纯相对中心动量下，
$h=8\tau^2\Delta^4Mt^2/N$。固定非零 $t$、固定大 $A$、
$\tau=1,\Delta=AN^{1/3}$ 时，(27) 的下界为

\[
\frac{28+t^2}{8(1-t^2)}
\frac{N^2}{\tau\Delta^5}(1+o(1))
\asymp A^{-5}N^{1/3},
\qquad
\|\chi_{t,p}\|^2
\le\frac{\mu_t+h}{(2\mu_t+h)^2}\mathcal E_2(t)
=O_t(\lambda^2).
\tag{28}
\]

这说明联合正规逆确实可以把修正范数降到秩一致的小量，但并未同时把返回压到 $O(N^{-1})$。这仍是固定动量首阶驱动模型；该中心动量本身带有大自由动能，不能据此排除低能物理态。

一般 $\|d\|\le\rho<1$ 时，令
$\mathbf r_d=(r_{2,v}(d)J\xi)_v/4$，同一中性论证给较粗而完整的冻结界

\[
\boxed{
\inf_{\chi\perp J}\|\mathbf r_d+T_{d,p}\chi\|^2
\ge
\frac{\mu(1-\rho^2)}{2\mu+h(p)}
\|\mathbf r_d\|^2.
}
\tag{29}
\]

证明可在 $d$ 的颜色本征基中逐 pair 进行：玻色颜色 $a$ 与费米颜色 $c$ 的正规态能量为
$\mu(r_a^2+r_c^2)+h$，pair 输出权重为 $\mu r_c^2$，companion 权重为 $\mu r_a^2$；(20) 的交叉消失仍成立。自由慢行最多补上 $h$，因此每块留下至少
$\mu\min(r_a^2,r_c^2)/[\mu(r_a^2+r_c^2)+h]$。取统一界即得 (29)。这里的 $T_{d,p}$ 包含冻结全部自由慢动能，未包含实际慢势。

## 完整物理接口

最后把上述系数放回实际算符，明确没有获得的预算。写

\[
A_v=F^*Q_vF=E_v+s_v+R_{0,v}+N_v,
\qquad
V_v=[a_{e,v},S_0],\quad
B_v=[s_v,S_0]-V_v.
\tag{30}
\]

$s_v$ 是完整 ordinary child 与相对中心电荷，含慢势；$N_v$ 保留非中心系数、原生横向速度及一切冻结差。实际生成元为 $S$。精确二阶 Duhamel 余项可写为

\[
\begin{aligned}
D_v={}&[A_v,S-S_0]\\
&+\tfrac12\left([[A_v,S],S]-[[A_v,S_0],S_0]\right)\\
&+\tfrac12\int_0^1(1-u)^2e^{-uS}
[[[A_v,S],S],S]e^{uS}\,du .
\end{aligned}
\tag{31}
\]

于是

\[
e^{-S}A_ve^S
=E_v+s_v+V_v+K_{0,v}
+\tfrac12[V_v,S_0]+\mathcal T_v,
\]

\[
\begin{aligned}
\mathcal T_v={}&N_v+[N_v,S_0]+[R_{0,v},S_0]+B_v\\
&+\tfrac12[[E_v+R_{0,v}+N_v,S_0],S_0]
+\tfrac12[B_v,S_0]+D_v .
\end{aligned}
\tag{32}
\]

再加入实际 $U_4,U_B$ 的精确共轭差，才是完整物理电荷。新输入上的余项是
$U_\parallel^*\mathcal T_vU_\parallel J$，不是旧 $J$ 列预算。对任何实际系数算符 $B$，保留

\[
U_\parallel^*BU_\parallel
=B+\int_0^1e^{-uT_\parallel}[B,T_\parallel]e^{uT_\parallel}\,du .
\tag{33}
\]

式 (33) 含全部动量次序与慢导数。完整慢电荷的共轭为
$Js_v+C_vJ$；本批标量横向背景处 $C_vJ=0$，离开该背景必须保留[第 68 批](binary-full-velocity-curvature.md)的完整连接和第 69 批的背景首源。

尤其，$E_{v,r(p)}$ 与实际慢势之间有动量交换子，所以不能把 (25)–(29) 的标量正规逆原样当作实际含势正规逆。若使用第 68 批的 unitary-transport 共同参考
$T_U=U_{\rm row}T_0U^*$、$T_0=(E_v+s_v)_v/4$，则完整 $s_v$ 与残余 Gauss 始终保留，但实际差
$\mathcal K=D_{\rm actual}-T_U$ 必须作用于新输入及修正。

对任一合法正规修正 $\chi$，实际返回还含 $\mathcal K\chi$；物理管域 cutoff 又增加 $[Q,\chi_{\rm tube}]$ 与归一化成本。它们都没有由 (24)、(27) 或 (29) 支付。本文因此只把有限动量完整源与共同正规返回作为新结果，不把冻结正值提升为完整物理能量障碍。

## 实际零模的通道方程

下面改用 canonical rank-$k$ 模型。明确假设存在实际物理共同零模
$\Psi_k$ 与 $\Omega_{k-1}$，均归一化，且对子零模有某个 $4<p<5$ 的矩

\[
\int |U|_{\rm HS}^{p}|\Omega_{k-1}(U)|^2\,dU<\infty.
\tag{34}
\]

所有常数在本节可以依赖固定秩 $k$ 和该零模；没有统一自然起始半径的结论。取第 69 批 singleton 角向 cell，将子 cutoff 改为
$L=R^{5/6}$，归一化截断态记作 $v_L$。零模的精确 cutoff 电荷恒等式给

\[
\|Q_{\rm child}v_L\|
=o(L^{-(p+2)/2})
=o(R^{-5(p+2)/12})
=o(R^{-5/2}).
\tag{35}
\]

初始动能、曲率范数及四阶矩仍有固定秩的一致界，因为 $p>4$；
$L=o(R)$ 保证仍在同一个真正物理管域。第 69 批实际联合正规修正的估计因此继续适用。

对完整 $256$ 维相对 Clifford 模块值测试函数
$\varphi_R(c)=R^{-9/2}\varphi(c/R)$，得到真实 lift
$\mathcal T_{\alpha,R}$，满足

\[
\begin{aligned}
Q_{v_\alpha}\mathcal T_{\alpha,R}\varphi_R
&=E_{\alpha,R}D_\alpha\varphi_R
+\mathcal E_{\alpha,R}\varphi,\\
\|\mathcal E_{\alpha,R}\varphi\|
&\le C_kR^{-5/2}\|\varphi\|_{H^1}.
\end{aligned}
\tag{36}
\]

$D_\alpha$ 是真实相对中心自由电荷。式 (36) 的余项含完整慢电荷、Gauss、实际管域 cutoff 及正规修正返回；不是形式 Born–Oppenheimer 余项。固定秩压缩差为 $O_k(R^{-3})$，小于这里的 $R^{-5/2}$ 精度。

还需处理 graded tensor 的 parity：慢电荷为
$Q_{\rm child}\otimes1+\Gamma_{\rm child}\otimes D_\alpha$。测试 lift 的初始子态取
$\Gamma_{\rm child}v_L$，中心项的目标通道恰为
$v_LD_\alpha\varphi_R$，而子电荷误差仅变号。这是幺正 parity 插入，没有把子零模投影到某个 parity 扇区。

## 同一个十六行投影

选择十六个正交 $v_\alpha$，满足
$v_\alpha^{\mathsf T}\gamma^ev_\alpha=0$。不同 selected 快真空在 commuting 背景上相同；标量中心的每个单独子坐标方向都是 commuting 方向。在共同 Kato 相位下，它们在 $U=0$ 的全部一阶 jet 因而相同，解析 Gaussian 估计给

\[
\|(J_\alpha-J_\beta)(c,U)\|
\le C_k\frac{|U|_{\rm HS}^2}{R^2}.
\tag{37}
\]

子四阶矩使目标嵌入之差为 $O_k(R^{-2})$；乘上
$D_\alpha\varphi_R$ 后只增加 $O_k(R^{-3})$ 电荷误差。因此 (36) 可以统一成同一个目标嵌入 $E_{0,R}$。定义实际通道系数

\[
a_R(c)=E_{0,R}(c)^*\Psi_k,\qquad
A_R(y)=R^{9/2}a_R(Ry).
\tag{38}
\]

令 $M_R$ 是包含 lift 及其全部余项支撑的稍大物理 cell/tube 中的真实 $\Psi_k$ 质量。该区域包含于 $c_0R\le\rho\le C_0R$，且 $E_{0,R}$ 为收缩。用实际方程 $Q_{v_\alpha}\Psi_k=0$ 与 (36) 配对，得到

\[
|\langle a_R,D_\alpha\varphi_R\rangle|
\le C_kR^{-5/2}\sqrt{M_R}\|\varphi\|_{H^1}.
\]

将导数缩放回 $y$ 后，

\[
\boxed{
\|A_R\|_{L^2}^2\le M_R,\qquad
\sum_{\alpha=1}^{16}\|D_\alpha A_R\|_{H^{-1}}^2
\le C_kR^{-3}M_R .
}
\tag{39}
\]

这是原始十六超荷对同一个实际通道系数的约束，没有先假设自由渐近展开。

在同一角锥中，可将子 cutoff 与快 cutoff 改成随 $|c|$ 变化，获得连贯的系数 $a(c)$。它与固定 $R$ 投影之差由子尾控制；在测试导数配对中只产生
$o(R^{-1-5p/12})\sqrt{M_R}$，仍小于 (36) 的精度。以后对 $a$ 的微分恒等式均可先按分布意义或光滑壳平均理解。

## 允许的衰减支

完整相对 Clifford 模块含一个 $44$ 维对称无迹张量表示，满足

\[
2\theta_\alpha|ij\rangle
=\gamma^i_{\alpha\beta}|j\beta\rangle
+\gamma^j_{\alpha\beta}|i\beta\rangle,\qquad
\gamma^i_{\alpha\beta}|i\beta\rangle=0.
\tag{40}
\]

这里只使用 [Hoppe–Lundholm–Trzetrzelewski 的 Clifford intertwiner，式 (1)](https://arxiv.org/pdf/0809.5270)，不使用该文对完整基态的任何存在性判断。

令 $h(c)=|c|^{-7}$。式 (40) 给出非零的完整自由共同解

\[
W(c)=\partial_i\partial_jh(c)|ij\rangle,\qquad
D_\alpha W=0\quad(\alpha=1,\ldots,16).
\tag{41}
\]

验证只需将对称三阶导数与 $\gamma^k\gamma^i$ 收缩，反对称 gamma 部分消失，剩下
$\partial_j\Delta h=0$。这个解是偶 parity、Spin(9) singlet，
$W=r^{-9}Y_2(\omega)$，其中 $-\Delta_{S^8}Y_2=18Y_2$。因此这些物理对称性与无穷远 $L^2$ 条件本身都不排除任意倍数的衰减支。

这不是实际 $\Psi_k$ 的渐近展开定理；本文尚未证明实际系数 $a$ 具有非零的该支。

## 边界幅度与侧向通量

取角锥内的光滑实角 cutoff $\eta$，定义

\[
\begin{aligned}
g_\eta(r)&=\int_{S^8}\eta\,Y_2^\dagger a(r\omega)\,d\omega,\\
h_\eta(r)&=\int_{S^8}\eta\,Y_2^\dagger\Delta a(r\omega)\,d\omega,\\
\ell_\eta(r)&=\int_{S^8}
([\Delta_{S^8},\eta]Y_2)^\dagger a(r\omega)\,d\omega .
\end{aligned}
\]

极坐标 Laplacian 及角向分部积分给出
$h_\eta=g_\eta''+8g_\eta'/r-18g_\eta/r^2+\ell_\eta/r^2$。因此真实系数的边界量满足

\[
\boxed{
\mathcal A_\eta(r)
=-\frac{r^{10}}{11}
\left(g_\eta'-\frac{2g_\eta}{r}\right),\qquad
\mathcal A_\eta'
=-\frac{r^{10}}{11}h_\eta
+\frac{r^8}{11}\ell_\eta .
}
\tag{42}
\]

最后一项是角锥侧向通量，不能在局部通道中删除。若全角向的实际系数恰为
$Ar^{-9}Y_2$ 且 $\|Y_2\|_{S^8}=1$，则 $\mathcal A=A$；局部 cutoff 会保留对应角向重叠因子。

对偶的增长调和解是 $Z(c)=r^2Y_2(\omega)$。取固定形状的光滑壳测试
$\chi_R(c)=\chi(c/R)$，有
$\|D_\alpha(\chi_RZ)\|_{L^2}\asymp R^{11/2}$。
将该测试代入 (36)–(39)，并使用 $D_\alpha^2=-\Delta/2$，得到

\[
\boxed{
|\langle\Delta a,\chi_RZ\rangle|
\le C_kR^3\sqrt{M_R}.
}
\tag{43}
\]

这只是光滑壳平均的幅度源估计。即使额外调用实际 parent 零模的某个
$p_0<5$ 矩界，$M_R=o(R^{-p_0})$，现有右侧仍不足以保证 dyadic 可求和。

一般而言，若完整实际电荷 intertwining 误差为 $O(R^{-s})$，
同一测试的右侧为 $O(R^{11/2-s})\sqrt{M_R}$。仅用该矩界保证无穷远幅度源可求和，充分条件为

\[
\boxed{s>\frac{11-p_0}{2}.}
\tag{44}
\]

$p_0$ 接近 $5$ 时仍需要严格超过 $R^{-3}$ 的精度。当前
$R^{-5/2}$ 的一次实际正规修正不够；既有 $R^{-3}$ 压缩项也需要作为有效传输项保留，或进一步受控。这是当前幅度法所缺的具体精度，不是否定更强的相消或新的边界估计。

## 幅度所需的秩尺度

只有在真实通道的余项已受控、并已证明其在目标壳上由
$Ar^{-9}Y_2$ 主导时，才能使用下面的量化。令
$\kappa_k=\sqrt{(k-1)/k}$、$\|Y_2\|_{S^8}=1$；在 singleton 极限
$\rho=\kappa_kr$，该支给

\[
\begin{aligned}
\operatorname{Tail}(r)&=\frac{|A|^2}{9r^9},\\
p_\rho(\rho)&=|A|^2\kappa_k^9\rho^{-10},\\
I(R_{\rm in},R_{\rm out})
&=\frac{R_{\rm out}^{11}-R_{\rm in}^{11}}
{11|A|^2\kappa_k^9}.
\end{aligned}
\tag{45}
\]

在固定比例自然壳 $R_{\rm in},R_{\rm out}\asymp k^{1/3}$ 上，如果内部质量有正下界，则容量目标 $FI\gtrsim k$ 需要
$|A_k|^2\kappa_k^9\lesssim k^{8/3}$。仅从自然起点处的归一化得到的允许量级是 $O(k^3)$，还缺 $k^{-1/3}$ 的幅度平方抑制。

式 (39) 尚未覆盖全部通道或总壳质量，也尚未控制 (42) 的内部边界幅度与侧向通量。它把下一步缩小到真实通道传输精度、边界振幅和多通道质量分布，而没有重新引入已被条件性远通道障碍排除的 $(\log k)^2$ 统一外区强度前提。

## Seventy-first-batch continuation

The seventy-first batch glues the conditional actual zero-mode channel globally and gains three moment orders using all sixteen free charges. It separately constructs a fixed-rank actual normal Hamiltonian inverse and full-child Schur transport with exponentially small slow-boundary functional. Actual cubic compression, child-orthogonal leakage and natural-rank uniformity remain. See [effective channel transport](binary-effective-channel-transport.md).
