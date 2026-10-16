# 第 67 批：纵向速度重求和与实际小半径容量

## 结论与边界

本批继续[第 66 批的完整候选](binary-complete-dressed-source.md)。不把共同速度解 $Y=iC/(2\mu)$ 按小范数加到真空上，而是把纵向慢动量作为参数，构造真正的 Fourier–metaplectic 幺正变换。它在一个明确的冻结速度模型中同时处理全部十六行，并保留完整 ordinary child 电荷及其势能抵消。

该模型得到精确恒等式 $q_{\rm mod}=q_s+\mathcal E_{\rm curv}+\mathcal E_{\rm clip}$。后两项是不同快激发扇区中的非负量。由真实颜色 Casimir，可以证明：在自然 Hilbert–Schmidt 二阶矩类中，固定 $\Delta=AN^{1/3}$、$A$ 后，大秩时该模型的能量至少为 $c\mu$。这不是完整物理 Hamiltonian 的下界；它说明纵向重求和后留下的慢曲率源必须参与完整余项的取消。

此外，完整 ordinary child 电荷可以放入一个精确的共同正规 Schur 参考算符，其正规逆界为 $\mu^{-1/2}$，不要求慢动量小或 child singlet。但这一参考谱隙不等于完整 interacting 正规块已有谱隙。

child 侧本批得到实际分布输入：若零模存在，其算子半径 $\rho\le\frac14k^{1/3}$ 内的质量至多为 $2^{-k^2}$；一般 near-zero 态有明确的局部电荷误差版本。对 $R_2\le\frac12k^{1/3}$ 的壳层，实际零模的容量乘积满足 $F(R_1)I\le c_k/(16k^{7/3})$，严格排除了这些较小自然常数上的目标容量。

完整质量尺度候选、较大自然半径处的容量下界和正点谱原子均未得到。以下新增推导尚待独立复核。

## 同一个实际接口

沿用

\[
N=m+\ell,\qquad M=m\ell,\qquad
\mu=\tau\Delta,\qquad
\lambda=\frac{N}{\tau\Delta^3},\qquad
U_{\rm old}=FWU_B .
\tag{1}
\]

实际管域仍允许 $\eta\le L\lambda_0^{1/3}$。下面的 $\Delta$ 是一个固定参考间隔；实际 $F,W,U_B$ 中的 $\Delta(b)$ 及其所有慢导数保留在最终精确余项中。没有把中心模型的结论自动延拓到整个自然宽度管域。

取[第 58 批](binary-dressed-normal-band.md)的固定实 spinor 基：选择 $u\perp e$，用 $\gamma^u$ 的八个正、八个负本征向量，使每个 $v_\alpha^{\mathsf T}\gamma^ev_\alpha=0$。中心物理快电荷记作 $E_\alpha$，满足 $E_\alpha J=0$、$E_\alpha^2=\mu\mathcal N$。所有慢 Clifford 生成元、相对中心及残余 Gauss 条件均保留。

令 $p_e$ 是全部纵向慢协向量，定义复矩形颜色空间上的 Hermitian 矩阵

\[
\begin{aligned}
\mathsf D(p_e)
&=p_{m,e}\otimes I-I\otimes p_{\ell,e}^{\mathsf T}
+\sqrt{\frac NM}\,p_{c,e}I,\\
d(p_e)&=\frac{\mathsf D(p_e)}{4\tau\Delta^2}.
\end{aligned}
\tag{2}
\]

它按相同方式作用于八个横向快玻色 slot。$\mathsf D(p_e)$ 的实化与中心颜色复结构对易。

## 共同 metaplectic 变换

写无量纲快坐标与动量为 $x,k=-i\partial_x$。令 $\mathsf L_vx=\sum_{r\ne e}\gamma^rv\otimes x_r$，$J_F=\gamma^e\otimes J_{\rm col}$ 为中心 sea 复结构。采用第 66 批一致的 sea 方向，对整个 BF-pair 生成元使用 CAR 得

\[
\begin{aligned}
E_v&=\sqrt\mu\,\theta_f
\left[\mathsf L_vk-J_F\mathsf L_vx\right],\\
V_{\parallel,v}=[a_v(p_e),S]
&=\frac1{4\Delta}\theta_f(\mathsf L_v\mathsf D z)
-\frac1{4\mu\Delta}\theta_f(J_F\mathsf L_v\mathsf D p_z),\\
E_v+V_{\parallel,v}
&=\sqrt\mu\,\theta_f
\left[\mathsf L_v(k+dx)-J_F\mathsf L_v(x+dk)\right].
\end{aligned}
\tag{3}
\]

$V_{\parallel,v}$ 是整个算符，不仅是真空列；该方向的原生 $\mathsf Bp$ Gauss 列为零。第 66 批的全 Gauss–BCH 计算保证其真空首 jet 是同一个 $Y_\Delta(p_e)$。式 (3) 尚不包含全部 BCH 高阶项，它们将在完整接口中保留。

若 $\|d\|<1$，令 $B=\operatorname{artanh}d$。由实二次 Hamiltonian 定义

\[
U_\parallel(d)
=\exp\left\{\frac i2
\left(k^{\mathsf T}Bk-x^{\mathsf T}Bx\right)\right\}.
\tag{4}
\]

这是有限维快相空间的实际 metaplectic 幺正，不需要其真空列范数小。它满足

\[
U_\parallel^*xU_\parallel
=\frac{x-dk}{\sqrt{1-d^2}},
\qquad
U_\parallel^*kU_\parallel
=\frac{k-dx}{\sqrt{1-d^2}},
\tag{5}
\]

所以同一个变换对全部十六电荷同时给出

\[
U_\parallel^*(E_v+V_{\parallel,v})U_\parallel
=E_{v,r}
:=\sqrt\mu\,\theta_f
\left[\mathsf L_vrk-J_F\mathsf L_vrx\right],
\qquad r=\sqrt{1-d^2}.
\tag{6}
\]

$E_{v,r}J=0$。当 $\|d\|\le\rho<1$ 时，快激发频率至少为 $\mu(1-\rho^2)$；其真空可以与原真空有极小重叠，并不影响这一共同对角化。$d$ 的某个特征值到达 $\pm1$ 时，对应冻结快二次型失去一个恢复方向，快谱隙闭合，且该亚临界真空族不再正规化。这是 (3) 模型的谱隙闭合，不是完整 interacting $Q_\alpha$ 的谱隙闭合结论。

### 全局定义

为了在全部慢动量上定义真正幺正，取光滑奇函数 $f$，满足

\[
f(t)=t\quad(|t|\le\rho_0),\qquad
|f(t)|\le\rho<1,\qquad 0\le f'(t)\le1 .
\tag{7}
\]

后面还要求某个 $\rho_1>\rho_0$ 上有 $f'\ge c_0>0$ 于 $[-\rho_1,\rho_1]$，以及 $|t-f(t)|\ge c_1>0$ 于 $|t|\ge\rho_1$。这些条件相容：在 $\rho_0$ 之后先让斜率严格小于一，再逐渐降到零。

把 (4) 中的 $d$ 换成 $\widetilde d=f(d)$。对纵向慢变量作 Fourier 变换后，逐 $p_e$ 使用该 metaplectic 幺正，再取直接积分，得到整个慢、快 Hilbert 空间上的 $U_\parallel$。光滑有界矩阵函数及其差商保证它保持共同 Schwartz 核。

该变换纯属快玻色部分，与全部慢 Clifford 生成元及慢动量对易。颜色函数是共轭等变的，所以它保持完整残余 Gauss 物理空间与 parity。没有施加 child singlet 条件。

对原来未 clipping 的速度模型，精确变换为

\[
\begin{aligned}
U_\parallel^*(E_v+V_{\parallel,v})U_\parallel
&=E_{v,a_f}+R_{{\rm clip},v},\\
E_{v,a_f}
&=\sqrt\mu\,\theta_f
\left[\mathsf L_va_fk-J_F\mathsf L_va_fx\right],\\
R_{{\rm clip},v}
&=\sqrt\mu\,\theta_f
\left[\mathsf L_vb_fx-J_F\mathsf L_vb_fk\right],\\
a_f&=\frac{1-df(d)}{\sqrt{1-f(d)^2}},
\qquad b_f=\frac{d-f(d)}{\sqrt{1-f(d)^2}},
\qquad E_{v,a_f}J=0 .
\end{aligned}
\tag{8}
\]

所以 clipping 并未删除大动量速度源；它只是把该源保留为显式的有限耦合余项。相应 squeezed vacuum 满足

\[
\begin{aligned}
U_\parallel J
&=\det_{\mathbb C}(1-\widetilde d^2)^4
\exp\left(-\frac i2\sum_r
a_r^\dagger\widetilde d\,a_r^\dagger\right)J,\\
\langle N_B\rangle
&=16\operatorname{Tr}_{\mathbb C}
\frac{\widetilde d^2}{1-\widetilde d^2},
\qquad
|\langle J,U_\parallel J\rangle|^2
=\det_{\mathbb C}(1-\widetilde d^2)^8 .
\end{aligned}
\]

在原点求导给 $-\frac i2\sum_ra_r^\dagger d\,a_r^\dagger J=iC(p_e)/(2\mu)$，正是第 66 批的共同列。其有限耦合完成允许广延占据与指数小的裸真空重叠。

## 动量度量与坐标连接

由于 $U_\parallel$ 依赖纵向动量，它不保持慢坐标的硬支撑。完整坐标变换为

\[
U_\parallel^*b_{e,q}U_\parallel
=b_{e,q}+\mathcal A_q(p_e),
\qquad
\mathcal A_q=iU_\parallel^*\partial_{p_{e,q}}U_\parallel,
\qquad
U_\parallel^*b_rU_\parallel=b_r\quad(r\ne e).
\tag{9}
\]

这是精确的动量空间连接。它是快二次算符，不是标量位移。

在未 clipping 区，令 $R=(1-d^2)^{-1}$，并写 $\Delta_q=\partial_{p_{e,q}}\mathsf D$。squeezed vacuum 的 Berry 连接为零，完整 Hermitian Gram 为

\[
J^*\mathcal A_qJ=0,\qquad
g_{qq'}(p_e)
:=J^*\mathcal A_q\mathcal A_{q'}J
=\frac{\operatorname{Tr}_{\mathbb C^M}
(R\Delta_qR\Delta_{q'})}
{2\tau^2\Delta^4}\,I .
\tag{10}
\]

这是复 Gram 的完整等式，矩阵 $g$ 实对称。一般 clipping 时，令 $R=(1-\widetilde d^2)^{-1}$、
$B_q=R^{1/2}(\partial_q\widetilde d)R^{1/2}$，则
$\mathcal A_qJ=\frac12\sum_ra_r^\dagger B_qa_r^\dagger J$、
$g_{qq'}=8\operatorname{Tr}_{\mathbb C}(B_qB_{q'})$。这些式子直接由 Bargmann squeezed vacuum 的参数 $-i\widetilde d$ 求导得到，包含非对易方向的矩阵差商。在 $p_e=0$，(10) 正好回到第 66 批的一阶 Gram。

完整慢色 Casimir 给出 $\sum_q\Delta_q^2=NI_{\mathbb C^M}$。故在未 clipping 的 $\|d\|\le\rho<1$ 区域，

\[
\frac{NM}{2\tau^2\Delta^4}
\le\operatorname{tr}_qg(p_e)
\le\frac{NM}{2\tau^2\Delta^4(1-\rho^2)^2}.
\tag{11}
\]

对全局 clipping，Hilbert–Schmidt 差商界仍给出 $0\le\operatorname{tr}_qg\le C_fNM/(\tau^2\Delta^4)$。在 $\|d\|\le\rho_1$ 上，$f'\ge c_0$ 又给出 $g\ge c_0^2g(0)$。

对任意适当慢输入 $u$，(9)、(10) 的正交性给出真正的二阶矩恒等式

\[
\sum_q\|b_{e,q}U_\parallel Ju\|^2
=\sum_q\|b_{e,q}u\|^2
+\int\operatorname{tr}_qg(p_e)\,
|\widehat u(p_e,b_\perp)|^2\,dp_e\,db_\perp .
\tag{12}
\]

所有横向慢坐标的二阶矩不变。balanced canonical 尺度 $\Delta=AN^{1/3}$ 上，新增量为 $O_f(A^{-4}N^{5/3})$，与自然慢 Hilbert–Schmidt 二阶矩同阶。这证明巨大的第 66 批一阶列范数并不阻止一个真实幺正存在；但二阶矩界不等于自然算子管域的硬支撑或低成本 cutoff。

## 完整 ordinary child 电荷

令 $s_v$ 为两个 ordinary child 电荷与相对中心自由电荷的和，保持全部慢 Clifford 模块。定义

\[
q_s[u]=\frac1{16}\sum_\alpha\|s_\alpha u\|^2
=K_s[u]+\langle u,(V_s+Y_s)u\rangle .
\tag{13}
\]

十六电荷平均中的 Gauss 化学势项按实际 gamma trace 抵消；没有令中间态的各个 child Gauss 算符为零。$q_s$ 非负，$V_s\ge0$，而 $Y_s$ 的势能抵消仍完整保留。

由于 $U_\parallel$ 与慢动量、慢 Clifford 对易，$s_v$ 的动能部分严格不变。势电荷中的纵向坐标按 (9) 变换，故

\[
\begin{aligned}
U_\parallel^*s_vU_\parallel Ju
&=Js_vu+C_vJu,\\
C_vJ
&=-\tau\sum_{r\ne e,q}
\theta_s\!\left(\gamma^{er}v\otimes[q,b_r]\right)
\mathcal A_qJ .
\end{aligned}
\tag{14}
\]

此式在纵向部分 Fourier 表示中理解；$b_r$ 与 $\mathcal A_q(p_e)$ 对易。相对中心色方向的括号为零，但该方向仍保留在其它行与动量度量中。

利用 (10) 的实对称完整 Gram、慢 Clifford CAR 和十六 gamma 平均，得到精确曲率源平方

\[
\boxed{
\frac1{16}\sum_\alpha(C_\alpha J)^*(C_\alpha J)
=\frac{\tau^2}{2}
\sum_{r,q,q'}g_{qq'}(p_e)
\langle[q,b_r],[q',b_r]\rangle\,I .
}
\tag{15}
\]

这里没有 Clifford 维数因子。尤其 $\mathcal E_{\rm curv}\le C_fNM\langle\rho_{\perp,s}^2\rangle/\Delta^4$。在未 clipping 区，由 $\sum_{q\in\mathfrak{su}(m)}\|[q,b_m]\|^2=2m\|b_m\|^2$ 以及另一 child 的同一恒等式，可得

\[
\frac{M}{2\Delta^4}|b_{\perp,{\rm child}}|_{\rm HS}^2 I
\le\frac1{16}\sum_\alpha(C_\alpha J)^*(C_\alpha J)
\le
\frac{M}{2\Delta^4(1-\rho^2)^2}
|b_{\perp,{\rm child}}|_{\rm HS}^2 I .
\tag{16}
\]

在全局 clipping 的 $\|d\|\le\rho_1$ 区域，下界只额外乘固定的 $c_0^2$。

clipping 行的实际真空平方也可以直接计算：

\[
\boxed{
\frac1{16}\sum_\alpha
(R_{{\rm clip},\alpha}J)^*(R_{{\rm clip},\alpha}J)
=16\mu\,\operatorname{Tr}_{\mathbb C^M}b_f^2\,I .
}
\tag{17}
\]

现在定义明确的冻结速度模型 $Q_{{\rm mod},\alpha}=E_\alpha+V_{\parallel,\alpha}+s_\alpha$。由 (8)、(14)，

\[
U_\parallel^*Q_{{\rm mod},\alpha}U_\parallel Ju
=Js_\alpha u+C_\alpha Ju+R_{{\rm clip},\alpha}Ju .
\tag{18}
\]

三列分别位于快 $0B\,0F$、$2B\,0F$、$1B\,1F$ 扇区，严格正交。因此

\[
\boxed{
q_{\rm mod}[U_\parallel Ju]
=q_s[u]+\mathcal E_{\rm curv}[u]
+\mathcal E_{\rm clip}[u] .
}
\tag{19}
\]

式 (19) 是实际有限耦合模型的全阶恒等式，保留了完整 child 的 $K_s+V_s+Y_s$，没有将它替换成正动能。

## 自然二阶矩类中的模型屏障

取 balanced 分块、$\tau=1$、$\Delta=AN^{1/3}$，并假设 $\|u\|=1$、自然 child 二阶矩满足

\[
\langle u,|y_{\rm child}|^2u\rangle
\le C L^2N^{5/3}.
\tag{20}
\]

完整 Yukawa 的 trace-norm 界为 $|Y_s|\le CN^{3/2}|y_{\rm child}|$。由 $V_s\ge0$ 和 (13)，若记 $e=q_{\rm mod}[U_\parallel Ju]$，则

\[
K_{\rm child}[u]
\le q_s[u]+CN^{3/2}
\langle|y_{\rm child}|^2\rangle^{1/2}
\le e+CLN^{7/3}.
\tag{21}
\]

这使用了总 child 形式能量和实际矩假设，未假设 $K_{\rm child}$ 本来很小。

先看 Fourier 输入完全位于未 clipping 区的情形。横向 child 维数 $D_\perp=8(m^2+\ell^2-2)\asymp N^2$。Hilbert 空间值不确定性与 (16) 给出

\[
\mathcal E_{\rm curv}[u]
\ge\frac{cM D_\perp^2}
{\Delta^4(e+CLN^{7/3})}.
\tag{22}
\]

特别地，若还要求 $q_s[u]\le C/N$，则 $\mathcal E_{\rm curv}\ge cN^{7/3}/(A^4L)$。此处只有有限二阶矩与动量条件，没有同时要求互不相容的严格位置支撑和严格 Fourier 支撑，也没有使用 Spin singlet 条件。

全局 clipping 可以去掉额外动量支撑假设。令

\[
P_{\rm good}
=\mathbf1_{\{\|d(p_e)\|\le\rho_1\}},
\qquad u_{\rm good}=P_{\rm good}u .
\tag{23}
\]

在 bad 区域，至少一个特征值满足 $|t-f(t)|\ge c_1$，故 (17) 给出 $\mathcal E_{\rm clip}\ge16c_1^2\mu\|(1-P_{\rm good})u\|^2$。从而

\[
\|u_{\rm good}\|^2
\ge\left(1-\frac e{16c_1^2\mu}\right)_+ .
\tag{24}
\]

$P_{\rm good}$ 只依赖纵向动量，与所有横向 child 坐标、动量对易。因而可把横向不确定性直接用于 $u_{\rm good}$，并用全态的 (21) 控制其动能。在 good 区域又有 $g\ge c_0^2g(0)$，于是

\[
\boxed{
e\ge
\frac{c_f M D_\perp^2}
{\Delta^4(e+CLN^{7/3})}
\left(1-\frac e{16c_1^2\mu}\right)_+^2 .
}
\tag{25}
\]

固定 $A,L$ 后，若 $e\le8c_1^2\mu$，右侧在大 $N$ 时至少为 $c_fN^{7/3}/(A^4L)$，与 $e=O(\mu)=O(AN^{1/3})$ 矛盾。因此对充分大的 $N$，

\[
\boxed{
q_{\rm mod}[U_\parallel Ju]\ge c_f\mu
\quad\text{在自然二阶矩类 (20) 中}.
}
\tag{26}
\]

由 (12)，若把自然二阶矩条件施加在变换后的实际模型态 $U_\parallel Ju$ 上，也蕴含输入的 (20)，所以不是只限制一个任意的参考坐标量。

这是一个包含完整 ordinary child 电荷的明确模型屏障。它没有给完整物理 $Q_\alpha$ 的下界：尚未纳入模型的非中心行、高阶 BF 项及其他静态快源可能与 (14) 发生取消。式 (26) 说明这些取消不能再被一个低于该尺度的统一小误差预算替代。

## 共同正规 Schur 参考

除上述显式幺正外，还可以在不忽略 child 势的情况下定义一个精确参考逆。冻结 $\mu$，令

\[
\mathscr T_0=\frac14(E_\alpha+s_\alpha)_{\alpha=1}^{16},
\qquad
h_s=\frac1{16}\sum_\alpha s_\alpha^2,
\qquad
P_0=JJ^*,\qquad Q_0=1-P_0 .
\tag{27}
\]

快、慢奇 Clifford 算符相互反对易，冻结的 $E_\alpha$ 不依赖慢坐标，而 $s_\alpha$ 不改变快激发数。故在共同核上，继而按形式闭包，

\[
\boxed{
\mathscr T_0^*\mathscr T_0
=\mu\mathcal N+h_s,
\qquad
L_0:=Q_0(\mu\mathcal N+h_s)Q_0\ge\mu Q_0 .
}
\tag{28}
\]

$h_s$ 是完整 ordinary child 形式和相对中心动能，不是 $\frac12|p|^2$。这里没有对中间快激发态施加独立 child-singlet 投影。

在正规空间上定义

\[
B_0=L_0^{-1}Q_0\mathscr T_0^*,
\qquad
\Pi_0=\mathscr T_0Q_0L_0^{-1}Q_0\mathscr T_0^* .
\tag{29}
\]

$B_0$ 有界，$\|B_0\|\le\mu^{-1/2}$；$\Pi_0$ 是正规参考行的闭像投影。对于任意十六行源 $r$，

\[
\boxed{
\inf_{\chi\in Q_0\operatorname{Dom}\mathscr T_0}
\|\mathscr T_0\chi+r\|^2
=\|(1-\Pi_0)r\|^2,
\qquad \chi_{\min}=-B_0r .
}
\tag{30}
\]

因此可以同时保留所有慢动量和完整 child 势而求一个共同正规最小解，无需假定第 66 批的 $Y_\Delta(p)$ 小。该参考结果并不控制完整差算符作用于 $\chi_{\min}$ 的代价，也不证明完整 interacting 正规块有同样的谱隙。把 (28) 当成后者会遗漏恰好需要处理的慢曲率与静态源。

## 返回完整物理候选

必须重新纳入全部普通电荷。定义精确十六行

\[
\mathscr D
=\frac14\left(
U_B^*W^*F^*Q_{\tau,\alpha}FWU_B
\right)_\alpha,
\qquad
\mathscr K_Q=\mathscr D-\frac14(Q_{{\rm mod},\alpha})_\alpha .
\tag{31}
\]

$\mathscr K_Q$ 包含实际 $\Delta(b)$ 与冻结参考值的差、全部横向速度、非中心普通法向缺陷、Gauss 与 orbit-spin、慢 Clifford 的完整共轭、$F,W,U_B$ 连接及所有 BF Duhamel 余项。对未局部化的参考态，完整行恒等式为

\[
\mathscr D U_\parallel Ju
=\frac14(Q_{{\rm mod},\alpha}U_\parallel Ju)_\alpha
+\mathscr K_Q U_\parallel Ju .
\tag{32}
\]

两项之间允许实际取消；所以 (26) 不能单独转成完整物理能量下界。Schur 参考若要用于该完整行，也必须控制 $\mathscr K_Q$ 对正规修正的作用，以及 $(1-\Pi_0)$ 中尚未消去的共同源，不能只反演一个 selected 电荷后宣布完成。

动量幺正不保持硬慢支撑。对残余 Gauss 相容的慢输入 $u$，取残余规范不变的 scalar cutoff $\chi(b)$，支撑在实际物理管域内。真正可用的候选为

\[
\Psi_\chi=FWU_B\,\chi U_\parallel Ju,
\qquad
n_\chi=\|\chi U_\parallel Ju\|^2 .
\tag{33}
\]

当 $n_\chi>0$ 时可归一化。其精确能量行是

\[
\mathscr D\,\chi U_\parallel Ju
=\frac14\chi(Q_{{\rm mod},\alpha}U_\parallel Ju)_\alpha
+\chi\mathscr K_QU_\parallel Ju
+[\mathscr D,\chi]U_\parallel Ju .
\tag{34}
\]

只需在 $\operatorname{supp}\chi$ 的邻域定义实际 frame；没有假定物理图在整个 Fourier 变换后的慢空间有效。最后一行的完整物理费用为

\[
\|[\mathscr D,\chi]v\|^2
=\frac12\int
\left(|\nabla_b\chi|^2+
|\mathsf B(b,z)\nabla_b\chi|^2\right)
|FWU_Bv|^2\,db\,dz .
\tag{35}
\]

这是保留重构 Gauss 的实际电荷交换子，且最终能量还须除以 $n_\chi$。本批没有把该进入费用或归一化损失估成 $o(N^{-1})$。

还有一个输入边界必须明确：第 65 批的四玻色有限耦合预算只控制 $U_B^*(\widehat E-\widehat{\mathcal A}^0)U_BJ$ 这个真空输入列。加入 $U_\parallel$ 后，输入变为 $U_\parallel J$，旧预算不能直接搬用。式 (31) 已把这一整块重新纳入完整 $\mathscr K_Q$，没有沿用未经证明的新输入估计。

## 实际 child 的小半径能隙

下面转向 canonical $SU(k)$ child，$k\ge2$，不假定实际零模存在。令

\[
s^2=\sum_{i=1}^9\operatorname{Tr}X_i^2,\qquad
\rho^2=\sum_{i=1}^9\|X_i\|_{\rm op}^2,\qquad
D=9(k^2-1),\qquad s\le\sqrt k\,\rho .
\tag{36}
\]

使用完整 $H=-\frac12\Delta+V_B+Y$ 和 $q[u]=16^{-1}\sum_\alpha\|Q_\alpha u\|^2$。在 HS 正交色基中，$Y=\frac i2\theta^{\mathsf T}M_X\theta$，$M_X=\sum_i\Gamma^i\otimes\operatorname{ad}X_i$。其维数为 $16(k^2-1)$，实际 adjoint Casimir 给出 $\|M_X\|_{\rm HS}^2=32ks^2$。因此在完整费米模块上，

\[
\|Y\|\le\frac14\|M_X\|_1
\le4\sqrt{2k(k^2-1)}\,s
\le4\sqrt2\,k^{3/2}s .
\tag{37}
\]

逐 Clifford 分量使用 Hardy 不等式，$\frac12\|\nabla v\|^2\ge\frac{(D-2)^2}{8}\int s^{-2}|v|^2$。令

\[
L_k=\frac12k^{5/6},\qquad g_k=8k^{7/3}.
\tag{38}
\]

任何支撑在 $s\le L_k$ 的态满足

\[
\begin{aligned}
q[v]
&\ge\left[
\frac{(D-2)^2}{8L_k^2}
-4\sqrt2\,k^{3/2}L_k
\right]\|v\|^2\\
&\ge(18-2\sqrt2)k^{7/3}\|v\|^2
\ge g_k\|v\|^2 .
\end{aligned}
\tag{39}
\]

这里使用 $D-2=9k^2-11\ge6k^2$、$V_B\ge0$。该证明先在全 Clifford 模块成立，限制到 Gauss 物理空间仍成立。

## 全局加权恒等式与壳层迭代

对实际共同零模 $u$ 和任意实 Lipschitz cutoff $\chi$，原十六电荷的全局加权恒等式为

\[
q[\chi u]
=\frac1{16}\sum_\alpha\|[Q_\alpha,\chi]u\|^2
=\frac12\int|\nabla\chi|^2|u|^2 .
\tag{40}
\]

它不微分算子半径的法向量，也不需要第 66 批局部 Ward 方程的角向项有符号。对于一般近零输入，下述三角不等式版本直接成立。

对 $\|u\|=1$ 定义 $F_s(r)=\int_{s\le r}|u|^2$ 和 $\varepsilon_{L_k}=16^{-1}\sum_\alpha\|\mathbf1_{\{s\le L_k\}}Q_\alpha u\|^2$。取 $\chi=1$ 于 $s\le r$，在宽度 $w$ 的 HS 壳上下降到零，$r+w\le L_k$。完整电荷交换子给出

\[
E_\chi
\le\frac{F_s(r+w)-F_s(r)}{2w^2},
\qquad
\sqrt{q[\chi u]}
\le\sqrt{\varepsilon_{L_k}}+\sqrt{E_\chi}.
\tag{41}
\]

由 (39)，$q[\chi u]\ge g_kF_s(r)$。共同零模时，(40) 直接给出 $(1+2g_kw^2)F_s(r)\le F_s(r+w)$。一般输入则由平方三角不等式得到

\[
(1+g_kw^2)F_s(r)
\le F_s(r+w)+2w^2\varepsilon_{L_k}.
\tag{42}
\]

取 $w=\frac14k^{-7/6}$，则 $g_kw^2=\frac12$，从 $L_k/2$ 到 $L_k$ 恰好有 $k^2$ 层。逐层迭代得

\[
\begin{aligned}
F_s(L_k/2)&\le2^{-k^2}F_s(L_k)
&&\text{共同零模},\\
F_s(L_k/2)&\le(2/3)^{k^2}F_s(L_k)
+\frac{2\varepsilon_{L_k}}{g_k}
&&\text{一般实际态}.
\end{aligned}
\tag{43}
\]

因为 $\rho\le\frac14k^{1/3}$ 蕴含 $s\le L_k/2$，遂有实际分布估计

\[
\boxed{
\Pr_u\!\left(\rho\le\frac14k^{1/3}\right)
\le
\begin{cases}
2^{-k^2},&Q_\alpha u=0\ \forall\alpha,\\[1mm]
(2/3)^{k^2}+\dfrac{q[u]}{4k^{7/3}},
&\text{一般实际态}.
\end{cases}
}
\tag{44}
\]

若 $q[u]=O(k^{-1})$，第二行的电荷误差为 $O(k^{-10/3})$。这是真实态的下侧半径限制，不是一个假定的径向概率模型。

## 小自然壳的容量反向界

使用[第 65 批](binary-wide-tube-correction.md#实际-child-的自然半径容量)的实际算子半径密度 $p_\rho$、累计质量 $F_\rho$ 及容量公式。设

\[
0<R_1<R_2\le\frac12k^{1/3},\qquad
F_1=F_\rho(R_1)>0,\qquad
I=\int_{R_1}^{R_2}\frac{dr}{p_\rho(r)},
\qquad c_k=1-\frac1k .
\tag{45}
\]

所有相应径向 cutoff 都支撑在 $s\le L_k$，因而受 (39) 控制。对共同零模，最小 cutoff 能量为 $c_k/(2I)$，而保留质量至少为 $F_1$。所以

\[
\boxed{
F_1I\le\frac{c_k}{2g_k}
=\frac{c_k}{16k^{7/3}} .
}
\tag{46}
\]

极小器不够光滑时取原容量问题的近似极小序列；形式下界仍然成立。式 (46) 严格排除了这些较小自然常数壳层上的目标 $F_1I\gtrsim k$，并非仅说尚缺证明。

对 near-zero 输入，令 $G(R_2)=16^{-1}\sum_\alpha\|\mathbf1_{\{\rho\le R_2\}}Q_\alpha u\|^2$。若 $G(R_2)\le\eta g_kF_1$、$0\le\eta<1$，则完整电荷三角不等式和 (39) 给出 $E_\chi\ge g_kF_1(1-\sqrt\eta)^2$，从而

\[
\boxed{
F_1I\le
\frac{c_k}{2g_k(1-\sqrt\eta)^2}.
}
\tag{47}
\]

这些结论没有证明较大自然半径处的上侧质量紧性或容量下界。全十六电荷近零本身也不足以强迫这种上侧紧性：本单元已接受的[远分离物理 packet 机制](binary-retained-charge.md)允许 $q\to0$，同时把质量放到任意预定自然球之外。这是 near-zero 条件的限制，不是实际零模的反例。

## 继续所需的取消

本批给出真正的动量依赖幺正及其完整 child 模型恒等式，而不要求一阶修正的 Hilbert 范数小。它同时显示新结构的代价：纵向动量度量返回慢坐标连接，并生成显式正曲率源。模型屏障 (26) 要求完整 $\mathscr K_Q$ 参与取消；参考 Schur 逆 (28)–(30) 本身不能代替这项工作。

实际候选的硬慢管进入费用、归一化和新输入上的旧四玻色预算仍未支付。child 侧已经取得小自然半径的指数质量界及严格容量反向界，但较大自然常数上的真实容量输入仍缺。下一步应共同处理动量连接、非中心曲率与全部静态源，不能将本批模型下界升级为完整低能排除，也不能将参考正规谱隙当成完整谱隙。

## Sixty-eighth-batch continuation

The [sixty-eighth-batch full-velocity calculation](binary-full-velocity-curvature.md) identifies a first-BF static coefficient that cancels half of the zero-momentum slow curvature, derives its finite-momentum residual and preserves the entire physical remainder on the new input. A full conjugated normal reference and conditional natural-radius exterior-to-capacity theorem are also proved. Neither the complete cancellation nor the needed rank-uniform exterior strength is established.
