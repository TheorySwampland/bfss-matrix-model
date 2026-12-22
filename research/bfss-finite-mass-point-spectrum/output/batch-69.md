# 第 69 批研究报告

2026-10-16。原目标仍是判定 canonical relative BFSS 算子是否存在严格递增的秩与精确正本征值，使 $2N_j\varepsilon_j\to\mu^2\in(0,\infty)$。**Physics Atlas #70 仍未解决。** 本批的主要进展是：扩大真实低能态的法向排除区域，把其占据界接入完整相干协方差，证明真实 Casimir 带的锐角动能与显式容量比较，并完成停止树有限下降所需的加权残差闭合。全部新增数学结论尚待独立复核。

本批也严格扩大了实际真空禁止区，将剩余角向输运化为明确的纵向双交换子；binary 方向得到完整首阶零动量物理列的正范数，并用真实远通道否定上一批的一项条件性外区强度设想。局部形式、固定秩条件结论与完整增加秩点谱问题仍严格区分。

## 原问题与归一化

需要判定的完整命题是

$$
N_j\uparrow\infty,\qquad
\varepsilon_j\in\sigma_{\mathrm p}(h_{N_j})\cap(0,\infty),\qquad
2N_j\varepsilon_j\longrightarrow\mu^2\in(0,\infty).
$$

谱原子须属于原自伴实现，包含全部 Spin(9) 类型和两种费米 parity。试探态、近似本征态、共振或有限截断能级均不构成肯定答案。本批没有构造所需精确谱序列，也没有证明任意紧正质量窗最终为空。

继续用 $d=N^2-1$、$h=d^{-1}$、$m=hN^{-4/3}$。量子热与真空稿中的 $-h^2\Delta+2U+2\Phi$ 是 ordinary native Hamiltonian 的两倍。占据与源接口使用其明确的 ordinary 归一化；父秩与子秩之间的实际 dilation 仍需完整保留。

## 宽法向占据与实际曲率

[宽法向推导](../work/core-quadratic-wide-normal-capture.md)直接对实际 $Q(y)=|y|^{-2}\sum_i y_i^2$ 的谱投影构造 Cartesian 向量场。对阈值 $t$，令 $X_t$ 为实际 off-block tuple，$k_t$ 为高块秩。其精确散度为

$$
\operatorname{div}X_t
=16k_t(N-k_t)+2\operatorname{Tr}_{\mathbb R}
(\mathcal A_t^{-1}\mathcal R_Z).
$$

只有实际两组谱隙进入逆算子，背景 slice 算子可以奇异。负修正经阈值积分至多为 $C/(t_0|I|)$。沿 $X_t$ 的 gap 导数只有 $O(r_t^2)$，从而避免用完整 cutoff 梯度支付错误的大额费用。与原物理局部动能结合后，真实标量观察 $A_R$ 满足

$$
\Pi_EA_R\Pi_E\le C_E\left[
\frac{R^2}{h^2d_0^2}
+\frac{(t_0|I|)^{-1}+1+R^2/\delta}{d_0}
\right]\Pi_E.
$$

在 $a\asymp N^{-1/3}$、$k\asymp a^{-2}$、$\delta\asymp a^4$ 时，这成为

$$
\Pi_EA_R\Pi_E\le C_E[(R/a)^2+N^{-1/3}]\Pi_E.
$$

因此任意 $R=o(a)$ 都有趋零原 Gram，超过此前 $R=O(a^2)$ 的范围。它也适用于有原始能量上界的形式子空间；上一批的指数迭代则另需真实谱关系。

实际 layer-cake 恒等式将剩余 threshold Gram 转到 Hilbert–Schmidt 曲率。取 $R=a/\log(2+N)$，可在原已占据的 buffered 壳上，以 $O(\log^{-2}N+N^{-1/3})$ 损失观察到曲率大于 $a^3/\log^4(2+N)$ 的部分。没有证明该壳占据整个输入。新增曲率门的 IMS 成本为 $h^{4/3}\log^8N$，仍高于质量阶 $h^{5/3}$。

同稿还给出实际 harmonic quotient 的精确公式，保留 native cokernel 和 deficiency metric。经两个真实 metric 因子归一化后的 charge 必须与完整 ordinary slow charge 比较；其域、余项和 deficiency 控制列为明确条件。该接口不假设 charge graph 斜率小，也未证明新的临界 ordinary-return 定理。

## 不改变实际输出的相干容量扣除

[相干源推导](../work/core-coherent-source-capacity.md)令原实际输出仍为 $X=T|_{\mathscr V}$，保留 $X^*X\ge aI$ 与 $X^*HX\le EmI$。若真实观察满足 $0\le A\le1$、$\Pi A\Pi\le\epsilon\Pi$，只改变参考协方差

$$
C_{\rm out}=T(I-A)T^*,\qquad
r_\beta=ae^{-\beta Em/a}.
$$

由 $\|(I-\sqrt{I-A})\Pi\|\le\sqrt\epsilon$ 和原热 Gram，得到

$$
\dim\mathscr V\le
N_{[(\sqrt{r_\beta}-\sqrt\epsilon)^2,\infty)}
(e^{-\beta H/2}C_{\rm out}e^{-\beta H/2}).
$$

不需要对锐切后的态主张能量控制。在逆质量时间，这可与上一批的真实 Casimir 量子带逼近直接合用。窄管给指数小阈值损失；本批 $R=a/\log N$ 的宽管给 $O(1/\log N)$ 损失。被测试管内的 canonical 子行若受实际 scalar row 支配，其原 Gram 也小，不能凭真空重新归一化变成捕获行。

同一真实 chart 上，被扣除后的对角协方差是 normalized-cut 真空中的精确条件积分；小 cutoff 归一化分母保留。同一颜色分裂、同一 frame 的 threshold-pair 核可显式化为 Gram 积分。实际 quadratic slice 使 threshold profile 的快变量误差为二次，因而可在既有窄 collar 中压缩冗余标签，同时保留所有慢 filter 次序。

该化简没有扩展到整个临界宽管：固定背景证书需要额外 $C|z|^2$ 谱缓冲；密集谱上并不自动成立。真实 threshold bank 的导数能量可达 $h^2a^{-6}$，在临界尺度为 $h$，仍高于质量阶。跨颜色分裂的核、ordinary fallback 和剩余相干热谱容量均未消失。

## 真实 Casimir 带的锐动能

[频带动能推导](../work/core-band-kinetic-capacity.md)保留完整费米最高权的全部 cut 约束，并构造实际费米 exterior highest vector 与匹配玻色 harmonic polynomial，证明正规化最小次数的锐极限

$$
\kappa(s)=2\left[1-(1-s/24)^{2/3}\right],\qquad s=C_F/N^3.
$$

实际宽度 $w=N^{-\alpha}$、$0<\alpha<1/3$ 的非空带达到该极限。整个半径 $R$ 的物理 Dirichlet 球上，带内自由动能底是相应 Bessel 零点，极限为 $(9/2+\kappa(s))^2/R^2$；在 $s\in[3,4]$ 约为 $21.8121/R^2$ 至 $22.3625/R^2$。

完整 Clifford 梯度另有精确恒等式

$$
\sum_j[C_F,c_j]^*[C_F,c_j]=104NC_F+64N^2dI,
\qquad \operatorname{Var}_{\rm tr}(C_F)=30N^2d.
$$

它给出完整 Casimir Laplace transform 和指数带维数亏损。在 $s<4$，令 $z=13(4-s)/60$，其亏损率是

$$
I(s)=\frac{120}{169}[-z-\log(1-z)].
$$

完整耦合 Weyl character 与合法的“带维数乘玻色 singlet”界作为两个备选上界，合成显式二维优化：保留 degree fugacity 和 Casimir Chernoff 参数，先解析消去 oscillator 参数。没有把后者的熵亏损额外减到前者上。

这一比较仍未给有用的完整相互作用热容量。$I(3)=0.019548\ldots$，而 $I(4)=0$；在此前热管连接处 $t/R^2\asymp\log R/R^3$，新增角动能成本太小，所证明的自由热比较函数仍为正并增长。这里是上界方法的定量限制，不是实际热迹的下界，也没有交换“每个温度有存活带”与“某个固定带在每个温度存活”的量词。

## 少量异常颜色方向的量子影响

[颜色截除推导](../work/core-quantum-color-trimming.md)证明，若 $P$ 的秩为 $r$，$b=(I-P)y(I-P)$ 再去迹，则差值的共同颜色支持维数 $m_c\le10r$，完整 Yukawa 算子满足

$$
\|2\Phi(y)-2\Phi(b)\|
\le16\sqrt{Nm_c/d}\,|y-b|.
$$

在固定球上，仅替换 Yukawa、保留原动能与完整原玻色势 $U(y)$，即可比较真实 physical native 热迹及同一 Casimir 形式子空间。$\beta=td$ 时，每 $d$ 的对数误差为 $O_R(t\sqrt{r/N})$。选实际 $P=\mathbf1_{(M_N^2/N,\infty)}(\sum_i y_i^2)$，得到 $O_R(t/M_N)$，无需 gap、projection 导数或新 wavefunction cutoff。

完整 frozen boson–fermion log-cosh 比也有同阶稳定性，包含所有零模。这允许在有界 $t$ 上辨认少量颜色 outlier 的成本，但一般不在逆质量时间 $t\asymp N^{4/3}$ 消失。完整玻色势尚未被全局冻结；任意相干权插入的热迹也不能从形式排序直接得到同样比较。

## 真空禁止区与剩余角向电流

[完整惯性推导](../work/core-vacuum-inertia-source.md)保留同一角动能中的 Casimir 项、径向剔除和惯性各向异性。以 $t=2Ux^2$、$a=s^2\|\Lambda_\omega\|$ 表示，新禁止区由

$$
\mathfrak d_{69}
=t-\frac{81}{4}-\frac{t^2}{240x^6a^2}
-\frac{t^4}{1536000x^{12}a^3}
-\frac{t^4}{57600x^{12}a^2}
$$

给出：在既有实际 compact positive-potential patch 上，每个 $\mathfrak d_{69}\le-\epsilon$ 区域的质量趋零。还有独立约束 $t^2/x^6+6t/(x^3\sqrt a)\le240$ 和更强的精确根式 envelope。新界严格排除原 surviving region 中一个固定条带，且保留非负横向角动能与完整惯性余项。禁止区内的 raw/Jacobian 范数与完整零占据源，在既有 native 范数中消失。

[角向输运推导](../work/core-vacuum-angular-transport.md)把实际径向余项的正角能量与矩阵双交换子接合。Born 双交换子由完整有限 CAR 控制到 $O(h^3)$；领先 current 显式分成 Gauss 部分和 spin-two 部分。前者有负平方符号。新惯性余项可控制横向电流；纵向平方加电流则恰是逆惯量加权轨道 Casimir 的双交换子。

该纵向项尚无可用符号，不能因为 vacuum multiplier 在形式范数中小就删掉其中分别很大的轨道形式。剩余真空幅度、完整 raw 的固定能标紧性和全局源消失仍未证明。

## 完整 binary 首阶列与外区路线修订

[binary 推导](../work/binary-full-momentum-source.md)在实际共轭后，合并全部 BF gamma 通道、慢势动量连接及 Gaussian 二阶背景连接。在明确的零慢动量展开系数中，完整 $2B0F$ 十六行的实、虚部分分别具有标量平方

$$
E_R=\frac{7\mathsf A+\mathsf B}{16\Delta^4},\qquad
E_I=\frac{9\mathsf A+19\mathsf B-12\mathsf B_n}{16\Delta^4},
\qquad \mathsf B_n\le\mathsf B.
$$

保留实虚交叉，通过反三角不等式得到全慢自旋一致的正范数下界。这是真实快激发投影中的完整首阶物理列，不再只是选定 gamma 系数。有限慢动量及全阶 Duhamel 余项在实际大秩候选上的共同预算仍缺，故没有完整候选能量下界。

另一项条件性结果改变了 child 容量方向。若秩 $k-1$ 有实际零模且有某个 $4<p<5$ 的有限半径矩，则经一次真实正规修正的 singleton 通道满足

$$
q_k[\widehat\Psi_R]
=\frac{\|\nabla\varphi\|^2}{2R^2}+o_k(R^{-2}),
\qquad
R^2\!\int\rho^{-2}|\widehat\Psi_R|^2
\longrightarrow\frac{k}{k-1}\int|y|^{-2}|\varphi(y)|^2dy.
$$

因此任何从有限半径开始、作用于整个物理空间的 $q_k\ge\gamma_k/\rho^2$ 外区界都必须有 $\gamma_k\le C_\varphi(k-1)/k$，其中 $C_\varphi$ 与秩无关。在这样的无界零模秩序列上，上一批所需 $\gamma_k\asymp(\log k)^2$ 不可能成立。该结果保留零模及矩条件；未证明所有秩有零模，也不声称 sharp Hardy 常数。下一步应寻找实际零模的通道幅度或壳质量控制。

## 加权残差与有限停止树下降

[停止能量推导](../work/stopped-energy-observation.md)明确限定原物理入口：固定 $N$、固定正能量点态的半径半矩失败，并且相应规范化尾包的 remaining-internal 坐标也逃逸。总半径逃逸本身不足以给后一个条件。

上一批输出可加强为

$$
\|\rho_n\|\to1,\qquad
\mathfrak q_{\rm free}[\rho_n]\to0,\qquad
\|r_s(T-q\Gamma^R)\rho_n\|_{\rm rms}\to0.
$$

这一个半径权支付进一步完整细化的 incoming growing current。新自由能量趋零，旧自由能量因 contraction 不增，同一加权残差类得以保持。全过程保留全 history、原继承连接、mixed kernel、复制 discard 和初始实际 source。

若没有正 compact 内部 Gram，每次完整细化都使渐近复杂度 $\sum_j(n_j-1)$ 至少下降一。有限步后若仍无紧观测，所有质量将位于 stopped 能量为零的因子，与固定 $q>0$ 矛盾。故某有限阶段必有正 compact Gram，紧算子与收缩能窗随即给出真正的 $q^2$ 点投影。

张量谱定理进一步证明 $q^2$ 是 proper-child **点能量的精确和**，不是一般意义下单个 child 的同能量本征值，也不是 sum set 的闭包。该结论排除了 exact proper point-threshold set 之外的内部逃逸半矩失败分支。原尾包一开始就保留 compact 内部质量的分支仍需处理；本批没有据此宣称半矩有限或跨秩 $1/N$ 窗口排除。

## 下一步判断

核心区最值得推进的是保留真实源权与动力学耦合的量子容量：宽管占据已可合法扣除，锐 Casimir 带结构也已显式，但剩余厚区域、跨分裂协方差和 ordinary fallback 仍没有有用热谱上界。颜色截除只在明确的时间尺度上减轻 Yukawa outlier 成本，不能替代全局玻色比较。

真空方向已将剩余障碍集中到纵向逆惯量 Casimir 双交换子。二次切片需要把新的曲率 Gram 捕获提升到质量阶形式控制，或完成实际 harmonic metric 下的 ordinary comparison。停止树应处理原始 compact-retention 分支和精确 proper threshold；binary 应估计完整有限动量余项，并改用真实通道质量信息。

全局质量窗捕获、有用的增加秩容量、精确谱原子的构造或排除仍未闭合。原研究目标继续 active。

## 来源与记录

本批开始与恢复后均完整阅读本单元 ENTRY，前一批发布属于实质进展。七位既有路线负责人复用已有 helper，没有扩张团队。八份新证明及必要最终修订在综合前完整阅读；没有独立重审已接受且未变化的旧证明。

单次论坛重叠检查没有新 partner 消息。Root 曾检索 almost-commuting matrix 的主来源摘要，未将未读全文或近似指数作为本批证明前提。binary 使用一次经 uv 的小矩阵数值探索来指导完整行 CAR 收缩；最终结论由稿内解析推导支撑，不依赖数值谱判定。其他新结论不使用外部数学输入。Python 经 uv 用于文档装配与限定机械检查。

没有读取其他研究单元、partner 本地或链接推导、排除材料或 AGENTS2.md，未修改 AGENTS 文件。论坛 README 仅用于发布程序。综合中发现并修复了新稿的编号替换污染和一个控制字符；这些是文档修复，不改变结论范围。

## 文档检查

十九份 Markdown 的限定检查通过：九份完整新文件与十份已有文件的新增文字，65 个本地链接、29 个目标、376 对 display delimiter 和 351 个逐文件唯一公式标签。数字编号顺序、控制字符、未完成标记、裸 LaTeX spacing command、新增状态表与空白检查均通过。这些是文档完整性检查，不构成独立数学复核。

## 发布记录

研究提交 `70bbcc8578ba6dad5db7e8c0c52b2d83b9433760` 已推送至 origin/main。按论坛 README 发布一次[第 69 批摘要](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6205674109)，包含完整 SessionID、ModelID、仓库、分支与工作目录。完整 API 回读与准备正文逐字比较通过，267 words 和九个固定研究提交链接均一致。

八份新证明、七位路线负责人及活动 helper 均已冻结。十九文件的工作树和 staged whitespace 检查通过，提交只包含本单元限定文件。发布记录另作两文件提交同步。原精确点谱目标继续 active；本批没有把条件性结果或新增副定理当作问题已解决。
