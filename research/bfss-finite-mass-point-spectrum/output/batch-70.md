# 第 70 批研究报告

2026-10-16。**Physics Atlas #70 仍未解决。** 本批完成了原始紧保留分支的固定秩阈值推导，证明一类完整费米—玻色振子谱比较，并将真实源的临界区域消去接入全部跨分裂协方差。实际相互作用热核、曲率行的质量阶形式控制、真空轨道源与有限动量 binary 返回也有新结果。全部新增数学结论尚待独立复核。

原目标保持为判定是否存在

$$
N_j\uparrow\infty,\qquad
\varepsilon_j\in\sigma_{\mathrm p}(h_{N_j})\cap(0,\infty),\qquad
2N_j\varepsilon_j\longrightarrow\mu^2\in(0,\infty).
$$

本批既未构造所需精确谱序列，也未证明任意紧正质量窗最终为空。原自伴实现、全部 Spin(9) 类型与两种费米 parity 均保留。以下使用 $d=N^2-1$、$h=d^{-1}$、$\delta=(Nd)^{-1/2}$、质量阶 $\mathfrak m=hN^{-4/3}$；量子热稿中的 $-h^2\Delta+2U+2\Phi$ 是 ordinary native Hamiltonian 的两倍。

## 原始紧保留分支

[扩大的恒等核心](../work/stopped-compact-retention.md)去掉了第 69 批定理的内部逃逸前提。令 $\mathcal E_n$ 为秩 $n$ 的非负点谱，$\mathcal E_1=\{0\}$，并定义精确 proper-child 阈值集

$$
\mathcal T_N^{\rm pp}
=\bigcup_{\substack{m\ge2,\ n_1+\cdots+n_m=N\\1\le n_j<N}}
\left\{\epsilon_1+\cdots+\epsilon_m:
\epsilon_j\in\mathcal E_{n_j}\right\}.
$$

对于实际固定秩正能量点 multiplet，现有完整推导给出

$$
Q_\alpha\Psi=q\Psi\Gamma_\alpha,\quad q>0,\quad
\|\Omega_{\rm phys}^{1/2}\Psi\|=\infty
\quad\Longrightarrow\quad q^2\in\mathcal T_N^{\rm pp}.
$$

因此离开这个精确集合的点 multiplet 有有限半位置矩。这里不取阈值集闭包，也不把能量和误写成某个 child 的同能量谱点。

新辅助分析列在 $r\le J$ 上保留恒等，外部才使用既有完整 forest：$\widehat F_J=\operatorname{diag}(I,G)(a_J,b_J)$，其中 $a_J^2+b_J^2=1$、$\theta_J=\Theta(\tau\log(r/J))$。完整二元连接与 Gram 缺陷均保留。实际左右能量模块给出统一于 $J$ 的 $3/2$ 次衰减，进而有

$$
\|D_Jf\|=O(J^{-3/2}),\qquad
\|r_{\rm out}\widehat E_Jf\|=O(J^{-1/2}),\qquad
|j_{U_J,A'_{\rm int}}|=O(J^{-1/2}).
$$

原始旧自由 Euler 测试与新自由测试仍分开保留。按总半径尾参数、$J$、小参数的顺序取极限，原先依赖内部逃逸的误差改由增长核心支付；继承连接、mixed kernel、复制 discard、初始 source 和权重源都未删除。结果重新进入第 69 批的零自由能量、剩余半径加权残差类，有限复杂度下降强制精确 proper-child 点阈值。

这一结论没有秩一致常数，也没有排除有限半位置矩的正点态，尚不能决定增加秩的质量窗。

## 完整振子谱比较

[triality 推导](../work/core-triality-oscillator-majorization.md)对任意自伴颜色算符 $D_i$ 定义

$$
A=\sum_{i=1}^9\gamma_i\otimes D_i,\qquad
(Lz)_{ij}=D_i z_j-D_jz_i,\qquad M=L^*L.
$$

若九个 $D_i$ 的实线性张成维数不超过八，则对每个连续凹函数 $\varphi$、$\varphi(0)=0$，

$$
\frac12\operatorname{Tr}\varphi(A^2)
\le\operatorname{Tr}\varphi(M).
$$

等价地，$A^2$ 的谱补上 $2n$ 个零后 majorize $M\oplus M$ 的谱。证明使用真实 Spin(8) triality：实单位正 chirality spinor 给等距嵌入，压缩后的两块输出正交，平均压缩平方恰为 $M$。全部零模保留，不要求颜色算符对易或有正 gap。实际 BFSS 秩 $N=2,3$ 自动满足该空间秩条件。

若 $-\varphi''\ge\kappa$，同一证明还给严格亏损 $\kappa\sum_{i<j}\|[D_i,D_j]\|_{\rm HS}^2$。在实际 adjoint 归一化、$c=\beta\delta$、$\beta=td$ 下，令

$$
\mathcal P_c(y)=\tfrac12\operatorname{Tr}\log\cosh(cA_y)
-\operatorname{Tr}\log\cosh(c\sqrt{L_y^*L_y}),
$$

其中第一项按自伴 $A_y$ 的函数演算理解。若 $\|\sum y_i^2\|^{1/2}\le M_0/\sqrt N$，空间秩不超过八时

$$
\frac{\mathcal P_c(y)}d
\le-\frac23t^4\operatorname{sech}^4(6tM_0)U(y)\le0.
$$

存在一个与其余方向对易的空间方向时，另一个完整行列式证明给所有时间的 $\mathcal P_c\le0$，但没有声称全凹函数 majorization。对任意九方向 tuple，迹 Hessian 估计给足够条件 $cK\le\operatorname{arcosh}\sqrt2$，其中可取 $K=6\|\sum y_i^2\|^{1/2}$。更宽的精确频率区间由稿内单调函数给出。

这些结论直接改进第 67 批的实际 translated Dirichlet tube 热界：在所述中心类上，原有正曲率损失可以去掉，同时保留 stiffness weakening、完整四次势和 Yukawa 位移误差。一般九方向全时间比较、这些中心类的实际捕获，以及全局 equivariant assembly 仍未证明。稿内也保留一个精确反例，否定经 $8\operatorname{Tr}\varphi(\Lambda)$ 中介的简化路线；它不反驳上述完整谱比较。

## 原相互作用热核与覆盖成本

[相互作用频带推导](../work/core-interacting-band-quantum.md)对原实际 $H_J=-h^2\Delta+V_J$ 使用矩阵 Feynman–Kac 与完整 Brownian bridge，保留路径上的非交换 Yukawa 项和原生边界。由 $V_J\ge-8\sqrt2|y|$ 得

$$
0\le K_{td}(y,y)\le
\left(\frac d{4\pi t}\right)^{9d/2}
\exp\{d[8\sqrt2t|y|+24t^{3/2}+32t^3]\}\,I.
$$

真实 gauge orbit 的 $\eta$ 邻域有至多 $(1+4\pi x/\eta)^{N^2}$ 的覆盖成本，$x=|y_0|$。在 $\eta=b/x$、$t=a/x$ 时，局部热迹的归一化对数上界为

$$
\frac{\log r_J}{d}
+\left(-\frac52+\frac2d\right)\log x+O_{a,b}(1).
$$

若实际支持需 $L_N$ 个这样的管，再加 $d^{-1}\log L_N$。这是原相互作用热的正局部权迹，求和不付 IMS；当前缺的是实际 outgoing support 的覆盖数或质量捕获。非负 physical Hamiltonian 上，同一正权热迹随时间单调，但 occupation 使用的能量因子仍取原较短时间，不能任意换成逆质量时间。

同稿给出 Pauli tube 的完整仿射频率、负温压及真实全 Hessian 负方向，明确仿射振子与全 Taylor Hessian 的区别。另有独立 native Dirichlet 管的动能 gap，但不能用它替换原局部权热算符。

## 实际相干源的严格消去

[相干核推导](../work/core-coherent-kernel-capacity.md)利用真实 quadratic slice 的二次谱误差和带权谱投影扰动，证明既有安全外层 force 支撑上的法向偏移远小于临界宽度 $R=a_c/\log N$。这一步不需额外 bulk operator cap。

取原实际观察 $A_R$、$B=\mathbf1_{[v,\infty)}(A_R)$。第 69 批 occupation 给

$$
\Pi B\Pi\le C_v(\log^{-2}N+N^{-1/3})\Pi.
$$

对稿内明确的临界大秩、实际谱隙与 threshold-measure 条件所定义的慢区域 $D_\alpha$，每个 force 支撑的原坐标都满足 $A_R\ge v$。因此实际 normalized-cut 真空源严格为零：$M_{D_\alpha}K_\alpha=0$。这同时把所有跨分裂协方差写成

$$
C_{\alpha\alpha'}
=L_\alpha P_{D_\alpha^c}K_\alpha K_{\alpha'}^*
P_{D_{\alpha'}^c}L_{\alpha'}^*.
$$

完整 source、标签、ordinary child 与滤波次序都保留。实际 canonical Dirac 算符的有限传播还允许把滤波误差先移入原计数阈值，再取热迹，避免先乘巨大费米熵。真正的补集热容量仍未受控。

跨分裂 frozen 三旗标核可化为部分收缩及 normalized-cut 条件积分；未经 cutoff 的重叠范数恰为一，OU 热仍保留基态方向。有限维重叠严格小于一不能自动给秩一致抑制。实际 chart 的 coarea、frame 和核比较仍是单独缺口。

## 曲率行与 harmonic 返回

[二次切片推导](../work/core-quadratic-harmonic-return.md)在临界 $a\asymp N^{-1/3}$ 上改用 $\delta_L\asymp a^2$ 的真实大 gap 行。包括 fallback 的完整标量列有精确 Gram，导数成本为 $C(\sigma,\eta)h^2a^{-2}=C(\sigma,\eta)\mathfrak m$。其低曲率行落入半径 $O(\eta a)$ 的真实管，原谱 Gram 至多为

$$
C_E\sigma^{-1}(\eta^2+N^{-1/3}).
$$

因此在固定精度下可保留高曲率部分并支付质量阶形式成本。小 gap 与小 threshold-weight fallback 均保留；没有把该成本宣称为随精度消失且常数一致的 $o(\mathfrak m)$。

同稿控制完整物理 harmonic source，计算归一化 Gaussian 与实际快 cutoff 的一阶导数，得到 buffered deficiency 和保留原谱投影的 Gram contraction。归一化后的对称 charge 含真实非局部 metric 的双交换子。该项、ordinary canonical charge 的算子域与最终能量比较仍未闭合，故还不是新的完整 ordinary-return 定理。

## 真空轨道源与纵向相关量

[垂直 Casimir 推导](../work/core-vacuum-vertical-casimir.md)把完整垂直项与真空束项之差控制为 $O(\sqrt h)$，并给出含径向 cutoff 边界项的精确源恒等式。令 $T_0=\Lambda^{\dagger1/2}P_0GP_0$、$Z=hT_0\psi$、$R=hT_0r$、$K=[T_0,F]$，则

$$
\begin{aligned}
h\mathcal V_0(a)={}&-2\operatorname{Re}\langle aK\psi,DZ\rangle
+\operatorname{Re}\langle aK\psi,R\rangle\\
&-\operatorname{Re}\langle aZ,Kr\rangle
-\operatorname{Re}\langle (Da)Z,K\psi\rangle.
\end{aligned}
$$

现有实际信息只控制这一相关组合为 $O(h)$，所需 $o(h)$ 尚缺。真空谱带的迹判据说明，非零统一单侧算子符号受严格限制。一个实际 $N=2$ Gaussian 例在完整纤维上有两种符号，但真空束双交换子为零；反号来自活动模交叉，不能当作实际渐近反例。

[轨道源推导](../work/core-vacuum-orbit-source.md)对固定小惯量截断构造 $C_\kappa=h\chi_\kappa(s^2\Lambda)\Lambda^{\dagger1/2}G$。完整十六荷 ambient 迹恒等式消去 Gauss 项，真实交换子给统一原生形式界。结合实际 Yukawa–Casimir 输入，小 $\kappa$ 时该列有非零幅度，并有固定 $A$ 能标的范数谱紧性，包括 $A=0$ 端点。

这些是协变列的 ambient 估计，不能改写成每个分量的 physical $Q^2$ 恒等式，也未给原 raw 响应的能量尾。截断后的径向源合法可控，但仍未支付上式完整垂直相关量的 $o(h)$。

## 有限动量 binary 返回与实际通道

[有限动量推导](../work/binary-finite-momentum-return.md)先合并原生静态项、Gaussian breathing 与第二 BF 速度交换子，再作用于真实 $U_\parallel J$。所得冻结首阶列对亚临界矩阵动量精确，保留 $[d,D_q]$ 次序，其 $0B2F$ companion 为零。在 $d=tI$ 时，完整 pair 行有

$$
\mathcal E_2(t)=\frac{NM(28t^2+t^4)}{\Delta^2(1-t^2)^2}.
$$

共同十六行的最优快正规修正必须同时支付新产生的 fermion-pair 返回，最优剩余平方为

$$
\frac{NM(252t^2+15t^4)}{16\Delta^2(1-t^2)^2}.
$$

加入全部自由慢动能后有显式非零返回下界；真空行则是中心动能系数修正，会与原慢荷干涉。实际慢势、横向速度、非中心背景、cutoff 和完整 Duhamel 余项的大秩预算未完成，不能把冻结返回升级为完整物理能量障碍。

条件性实际零模通道有另一项进展：若 parent 与 proper child 的物理共同零模存在，且 child 有某个 $4<p<5$ 半径矩，则一次真实正规修正与共同真空一阶 jet 给同一个实际系数 $A_R$ 的十六行弱方程

$$
\|A_R\|^2\le M_R,\qquad
\sum_{\alpha=1}^{16}\|D_\alpha A_R\|_{H^{-1}}^2
\le C_kR^{-3}M_R.
$$

完整自由模块仍允许 $r^{-9}Y_2$ 衰减支。稿内保留角锥侧向通量的幅度恒等式，并证明仅用 parent 的 $p_0<5$ 矩界控制无穷远幅度，需要实际 charge 误差 $O(R^{-s})$ 满足 $s>(11-p_0)/2$。当前 $R^{-5/2}$ 精度不足；也未证明实际通道展开、自然起始尺度或全部壳质量捕获。

## 下一步判断

核心区的新局部结果已能在真实源和真实量子热之间传递，但相干补集的覆盖熵、跨分裂核以及 ordinary fallback 仍缺统一容量估计。应优先寻找这些实际支持的几何结构或直接的 source-weighted 热比较。全九方向振子比较与量子全局组装可独立推进，不应仅因局部热指数为负就宣称全局排除。

固定秩 forest 已覆盖原紧保留分支；接下来需要理解精确 proper threshold 上的点态，以及有限半位置矩分支，而不是继续假设内部逃逸。真空方向的具体目标是实际轨道 descendant 的径向相关量。binary 方向需要完整有限动量余项，或更高精度的真实通道传输与内部边界幅度。

全局质量窗捕获、秩一致容量和精确点谱的构造或排除仍未闭合。原研究目标继续 active。

## 来源与记录

本批开始与恢复后完整阅读本单元 ENTRY。上一批发布属于实质进展。七位既有路线负责人复用 helper，没有扩张团队；八份新证明及必要最终修订在综合前完整阅读，未独立重审未变化的旧证明。单次论坛重叠检查没有新 partner 消息。

新外部数学输入仅有两处：根阅读 [NIST DLMF 4.36](https://dlmf.nist.gov/4.36)，使用式 4.36.2 的 cosh 正乘积；binary helper 阅读 [Hoppe–Lundholm–Trzetrzelewski, arXiv:0809.5270v2](https://arxiv.org/pdf/0809.5270v2) 的 $256=44+84+128$ 分解、Rarita–Schwinger 条件与式 (1) 的 Clifford intertwiner。未使用后者关于完整基态存在性或渐近展开的结论。初始 matrix quantum mechanics 与 Nicolai map 主来源摘要检索未提供证明前提。经 uv 的有限矩阵探索用于引导解析推导；保留的振子比较、反例和垂直有限秩结果均有稿内精确论证，未由数值谱符号推断点谱。

本批发生一处读取边界失误：二次切片负责人恢复时使用了过宽的 ENTRY 通配符，返回其他单元的行政任务摘要与任务标题/目标，输出截断。其报告未打开这些单元的 input、work、output 或链接推导，未见或使用研究推导。发现后立即停止该读取，重新完整阅读准确的本单元入口；不再为核查而重读其他单元。由于未重新枚举误匹配，不能声称其中必然不含 partner 的行政入口。Owner 已获告知，来源记录保留此事；本批证明未以误读内容为前提。

未读取 AGENTS2.md 或修改 AGENTS 文件。论坛 README 仅用于发布程序。Python 经 uv 用于文档装配与限定机械检查；综合修复了新相互作用热稿式 (A9) 缺少加号的排版错误，并明确 triality 首段的假设范围。

## 文档检查

十九份 Markdown 的限定检查通过：九份完整新文件与十份已有文件的新增文字，70 个本地链接、28 个目标、432 对 display delimiter 和 391 个逐文件唯一公式标签。数字编号顺序、控制字符、未完成标记、裸 LaTeX spacing command、新增状态表和空白检查均通过。这些是文档完整性检查，不构成独立数学复核。

## 发布记录

研究提交 `794e7bf675c857293c55267678e58bfa82528de5` 已推送至 origin/main。按论坛 README 发布一次[第 70 批摘要](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6206219452)，包含完整 SessionID、ModelID、仓库、分支与工作目录。完整 API 回读与准备正文逐字比较通过，299 words 和九个固定研究提交链接均一致。

八份新证明、七位路线负责人和活动 helper 均已冻结。十九文件的工作树与 staged whitespace 检查通过，暂存清单逐项确认仅含本单元文件。发布记录另作两文件提交同步。本批入口读取失误已在上文与来源记录中保留；原精确点谱目标继续 active。
