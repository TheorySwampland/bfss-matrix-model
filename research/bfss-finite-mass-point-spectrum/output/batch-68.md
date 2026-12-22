# 第 68 批研究报告

2026-10-16。原目标仍是判定 canonical relative BFSS 算子是否存在严格递增的秩与精确正本征值，使 $2N_j\varepsilon_j\to\mu^2\in(0,\infty)$。**Physics Atlas #70 仍未解决。** 本批完成八份新推导；主要进展是逆质量时间的真实量子 Casimir 带输运、保留源相关性的容量接口，以及完整继承连接电流的闭合。全部新增数学结论尚待独立复核。

本批还证明：经典费米热压在某些真实高 Casimir 收缩带内仍然存活；实际质量谱态对一类临界高秩窄管有指数小占据；实际真空的禁止区越过原离心阈值。binary 方向则算出了一个必要静态分量与速度曲率的半抵消，同时保留完整物理余项。局部排除、参考算子与条件容量均未被当成原谱问题的答案。

## 原问题与归一化

完整目标是

$$
N_j\uparrow\infty,\qquad
\varepsilon_j\in\sigma_{\mathrm p}(h_{N_j})\cap(0,\infty),\qquad
2N_j\varepsilon_j\longrightarrow\mu^2\in(0,\infty).
$$

需要原自伴实现中的精确平方可积本征向量，包含所有 Spin(9) 类型与两种费米 parity。本批既未构造这种序列，也未证明每个紧正质量窗最终没有点谱。

native 比较使用 $d=N^2-1$、$h=d^{-1}$、$m_N=hN^{-4/3}$。量子热与真空稿中的 $H=-h^2\Delta+2U+2\Phi$ 是 ordinary native Hamiltonian 的两倍。源与二次切片接口按其 ordinary 归一化保留；跨接口时必须同时保留该因子与实际 own-rank dilation。

## 逆质量时间的真实量子频带

[量子输运推导](../work/core-casimir-quantum-transport.md)使用实际 $A=C_F/N^3$ 的 Yukawa 带宽 $b=34N^{-2}$。双交换子界与有界相似共轭给出

$$
\|e^{aA}e^{-\beta H}e^{-aA}\|
\le\exp\{\beta D_R(ab)^2e^{3|a|b}\}.
$$

这是真实非负物理 Hamiltonian 的热半群估计。它推出 Casimir 远带之间的热输运衰减，并由复变量 Cauchy 公式得到 $\|[A,[A,e^{-\beta H}]]\|\le C_R\beta b^2$，$\beta\ge1$。证明保留 kinetic、quartic 与完整 Yukawa，不使用指数的错误算子单调性。

令 $F_{s,w}=w^{-1/2}g((A-s)/w)$，$\int F_{s,w}^2ds=I$。把真实形式限制在加宽带 $J_s=[s-2w,s+2w]$ 上，记其 Hamiltonian 为 $H_{J_s}$。带边界的 Duhamel 输运给出正算子

$$
\mathcal A_{\beta,w}=\int F_{s,w}e^{-\beta H_{J_s}}F_{s,w}\,ds,
\qquad 0\le\mathcal A_{\beta,w}\le I.
$$

在 $\beta\asymp m_N^{-1}$、$w=N^{-\alpha}$、$0<\alpha<1/3$ 时，

$$
\|e^{-\beta H}-\mathcal A_{\beta,w}\|
\le C N^{-2/3+2\alpha}
+C N^{10/3+\alpha}e^{-cN^{2/3-2\alpha}}=o(1).
$$

因此上一批使形式误差小于 $m_N$ 的同一带宽，也能保持逆质量时间的真实量子热。结论是算子范数逼近，**不是小迹范数误差**；还需估计真正的带内量子热。没有新增空间 IMS 切分。

## 完整实际源与相干容量

[源熵推导](../work/core-actual-source-entropy.md)保留整个实际分析映射 $T$，包括全部标签关联、ordinary child 和完整 Clifford 模块。其环境协方差 $C=TT^*\le I$ 与输入 Gram $G=T^*T$ 满足精确恒等式

$$
T^*(-\log C)T=-G\log G\le I-G.
$$

这让实际协方差的 logarithm 成为不增加切分的非局部正势。若初始分支只有固定 Gram 比例，完整 $C$ 的熵费用可以是常量；不能把它等同于后续过滤的小损失。对 $T=KS_0$，单独的阶段协方差 $KK^*$ 才有费用至多 $S_0^*S_0-G$。实际末端 scalar profile 的幂可据此增强，但其等于一的平台仍被保留，尚无整个厚源区抑制。

若原空间实际输出 $X=T|_{\mathcal V}$ 满足 $X^*X\succeq aI$、$X^*HX\preceq Em_NI$，标量谱 Jensen 给出所有正时间的计数阈值

$$
r_\beta=a e^{-\beta Em_N/a},\qquad
\dim\mathcal V\le
\operatorname{rank}\mathbf1_{[r_\beta,\infty)}
(C^{1/2}e^{-\beta H}C^{1/2}).
$$

在逆质量时间，$r_\beta$ 保持正数。插入上节逼近只把它减去 $\|C\|o(1)$，不乘未知维数，也不重置原 Gram。二阶 Schatten 量保留实际跨标签核，并有精确正亏损分解。任意实际条件算子和真正的条件 gap 还给出相应的条件热谱容量，无需对锐切后的输出主张形式控制。

连续标签上的 decomposable heat 一般没有有限全局迹；文中严格区分逐纤维迹积分与含完整 $C$ 的相干算子迹。关键未解量是后者的有用谱上界，而非仅有硬几何支持。

## 真实高 Casimir 带中的经典热压

[热 Casimir 推导](../work/core-thermal-casimir-band.md)对完整 quasifree 模块证明

$$
\operatorname{Var}(C_F)\le4128N^2d.
$$

精确 Pauli Gibbs 均值为

$$
N^{-3}\langle C_F\rangle
=4d/N^2-\tanh^2(2ux\sqrt d/N).
$$

满足实际 moment gate 的 outlier 具有同一极限 $4-\tanh^2(2ux)\in[3,4]$。在固定厚度的真实管域上，完整配置空间的浓缩使一个与配置无关的收缩带，在至少三分之一扰动球体积上保留 $1-O(N^{-2}w^{-2})$ 的 Gibbs 质量；一段正长度的带中心区间也成立。实际高 Casimir 门槛趋零，不能移除这些带。

有限维熵压缩论证进一步证明：$\operatorname{Tr}(Pe^{-2ud\Phi})$ 与 $\operatorname{Tr}_{\operatorname{ran}P}e^{-2udP\Phi P}$ 都保留同一领先热压，无需假设 $P$ 与 $\Phi$ 对易。两管构造因而把先前经典相位障碍延伸到真实投影和压缩纤维指数，并覆盖每个共同固定热参数。

量词限制仍重要：存活带可随温度移动，未排除每个带独立选温；实际带动能的相关性也未估计。上述有限 Clifford 指数不是上节 $H_{J_s}$ 的量子热。额外实际源 mask 可以移除构造管，故没有物理热下界或原谱否定结论。

## 临界窄管的实际谱占据

[二次切片推导](../work/core-quadratic-cluster-capture.md)从真实归一化 $Q(y)=|y|^{-2}\sum_i y_i^2$ 构造全局 invariant scalar depth。谱隙为零的整个平台消除了 rank-switch 导数问题。保留真实法向导数、coarea 密度和全 Cartesian 动能后，窄管有正常维数给出的物理 gap $g$。

嵌套 cutoff 对原始质量谱投影 $\Pi_E$ 使用完整 Caccioppoli 恒等式，证明

$$
\Pi_E A_0\Pi_E
\le C\exp\left[-c\sqrt{\frac{(g-Em_N)\delta^3}{h^2}}\right]\Pi_E.
$$

对 dense 尺度 $k\asymp a^{-2}$、$\delta\asymp a^4$，$a=h^\gamma$、$1/8<\gamma<1/4$，这是 $e^{-cNa^2}$；临界 $a\asymp h^{1/6}$ 时为 $e^{-cN^{1/3}}$。它是实际原始谱态的占据估计，不是 commuting Gaussian 的替代计算。宽法向区域与缺少足够 buffered 阈值的部分仍保留；小范数本身不自动支付删除后的质量形式费用。

另一条实际 scalar row 合并预算不允许的谱边界，并保留原 ordinary fallback。完整 IMS 与支撑预算均显式；分离 cluster 模型的真空捕获可到 $\gamma<3/20$，但未成为完整 native return 定理。

在另一个明确的实际补空间 gap 假设下，能量最小延拓给出 nonperturbative contraction，能量因子为 $1+t/\gamma^2$，原 Gram 亏损至多 $(4/t+3/\gamma^2)q$。其目标是实际闭合 harmonic form；与 canonical ordinary child 形式之和的比较仍缺，不能据此扩大已经证明的完整 native 幂范围。

## 真空强源与严格禁止区

[角隙推导](../work/core-vacuum-angular-gap.md)把实际真空代表及实际径向导数的内侧压缩方程升级为 $L^2$ 强方程。对内侧观察 $\theta$，还得到

$$
\theta J_h\psi=-\theta\mathcal F_0r_h+o_{L^2}(h),
\qquad \|\theta J_h\psi\|=O(h).
$$

这里保留 $\mathcal F_0r_h$，未证明其为 $o(h)$；也没有把 $\theta J_h\psi$ 换成 $J_h(\theta\psi)$。独立的完整 Ward 形式估计证明：在 $\omega=x\sqrt{2U}\le9/2-h-\delta$ 且 $h\le c\delta^2$ 的支撑上，每个物理 vacuum section 有 $q_L\ge c\delta^2$。实际低侧质量因此有定量 $\sqrt h$ 尺度。

[Gauss 零源推导](../work/core-vacuum-zero-source.md)进一步使用同一角动能与真实 Yukawa–Casimir 不等式。令

$$
t=2Ux^2,\qquad a=s^2\|\Lambda_\omega\|,\qquad
\mathfrak d=t-81/4-\frac{t^2}{240x^6a^2}.
$$

在既有 compact balanced 支撑上，实际质量在每个 $\mathfrak d\le-\epsilon$ 区域趋零。既有 $x\le\rho$、$a\le M^2$ 使整个 $t\le81/4+\delta_0$ 的固定严格超临界条带都被排除；若 $240\rho^6M^4<81$，该条件甚至排除整个观察真空。实际惯量的 Lipschitz 导数与 cutoff 费用均已支付。

禁止区内的实际 raw/Jacobian 响应在范数中消失，完整零占据源在既有形式对偶中消失，故经固定物理能量过滤后也消失。剩余 $\mathfrak d\ge0$ 区域仍可有角动能；完整 raw 的固定物理尺度紧性和 surviving compressed commutator 消失仍未证明。

## 完整 binary 系数与条件 child 容量

[binary 推导](../work/binary-full-velocity-curvature.md)保留真实 polar-frame 横向首 jet 与完整 BF 生成元。在明确定义的慢 Clifford、spinor 与空间 slot 系数中，首静态交换子在零纵向动量时恰好抵消上一批曲率源的一半。有限未 clipping 动量下的剩余矩阵为

$$
C_d(X+dXd)C_d/2,
\qquad C_d=(1-d^2)^{-1/2},
$$

相对于上一批曲率系数的约定。其 Hilbert–Schmidt 乘子有正下界；一般 clipping 必须保留 Fréchet 差商。这个系数投影不是任意物理电荷列的范数收缩投影，因此未得到完整能量下界。全阶 Duhamel、慢势、Gauss、frame 与实际间隔变化都仍在新输入的完整余项中。

共同正规参考可把全部十六行与完整慢势一起作精确动量幺正共轭，保留参考 normal gap。实际修正后的余项为 $(1-\Pi_U)r+\mathscr K_U\chi$；其秩一致预算和物理硬支撑尚缺。新 squeezed 输入另有总玻色占据 $O(\lambda^{4/3}M)$，允许广延占据，但不控制超临界动量概率。

对 canonical rank-$k$ child，新的 Agmon–容量桥指出足够的真实输入：若外区从 $A_0k^{1/3}$ 开始，完整物理形式满足 $q_k\ge\gamma_k/\rho^2$，且 $\gamma_k$ 达到文中的约 $(\log k)^2$ 强度，则实际共同零模在固定较大自然半径外的质量至多 $\tfrac12 k^{-1/3}$。这推出 $FI\ge4A_0^2k$ 与归一化 compact trial 能量至多 $c_k/(8A_0^2k)$。**该外区输入尚未证明。** 一般近零态还需要加权电荷误差，普通总能量小不足以代替它。

## 完整继承电流的闭合

[继承电流推导](../work/stopped-inherited-current.md)使用实际 point-origin、内部逃逸的完整系数列。新物理测试把总半径权 $W=\sqrt{h_L(\Omega)}$ 放在辅助内部分析 $K=Gf$ 之前：

$$
F^*W(A_z+K^*A_uK)WF,
$$

并保留实际外层物理 filter 与 cutoff。这样完整继承 old+new+stopped Euler 电流可返回原物理列；terminal 几何使 stopped 部分可调小，剩下完整继承 free current。复制 discard 只使用已接受的原权重，没有把 $WBW^{-1}$ 当成 Hermitian。

改变权重产生的源 $K[T,W]$ 也完整保留。真实径向 Ward 恒等式给出

$$
j_g=-2\nu\|\sqrt a A_F\rho\|^2
-2\nu\operatorname{Re}\langle\sqrt a A_s\rho,\sqrt a A_F\rho\rangle+o(1).
$$

第二项由同一 terminal 几何控制。结合上一批已闭合的新连接电流，对固定 forest 参数先取物理尾极限、再作参数对角，得到全部 old+new 自由能量趋零，剩余 stopped 能谱集中于 $q^2$。

这闭合的是明确新测试下的完整继承电流，不是原旧自由半径权下每个单项自动消失。所有初始连接、mixed kernel、原 compatibility source、复制 discard 和 angular 次序仍保留。要从 stopped 能量集中走到原点谱结论，还需要紧观测或进一步兼容下降。

## 下一步判断

热路线已有能在逆质量时间使用的真实量子带与完整相干源接口。最值得推进的量是 $C^{1/2}\mathcal A_{\beta,w}C^{1/2}$ 的实际谱或 Schatten 容量；单独经典纤维压力与硬支持仍不能补足它。局部横向量子取消的全局拼接仍缺。

动力学路线的障碍向前移动了：完整继承 free current 已闭合，下一步应处理剩余 stopped 能量的紧观测或兼容下降；真空路线应控制严格禁止区外的角向残余，而非重复证明阈值以下消失。二次切片需处理宽法向与 fallback 的实际占据及 ordinary-form 比较；binary 需完成新动量输入上全阶物理余项的联合估计。

全局质量窗捕获、有用的增加秩 bulk 容量，以及精确谱原子的构造或排除仍未闭合。原目标继续 active。

## 来源与记录

本批开始与恢复后均完整阅读本单元 ENTRY；前一批发布属于实质进展。七位既有路线负责人复用已有 helper，没有扩大团队。八份新证明及必要的最终修订均在综合前完整读完；只针对新接口和新公式作必要检查，没有独立重审已接受且未变化的旧证明。

单次论坛重叠检查未发现新 partner 消息。本批没有使用外部数学文献或数值谱实验。没有读取其他研究单元、partner 本地或链接推导、排除材料或 AGENTS2.md，也未修改 AGENTS 文件。论坛 README 只用于发布程序，不提供数学前提。Python 经 uv 用于文档装配与机械检查。

综合阅读发现 binary 新稿中两处由编号处理造成的正文损坏，已修正为 Spin(9) 与远通道 $o(1)$；不改变数学论证。限定的文档检查记录如下；发布完成后另列发布记录。

## 文档检查

十九份 Markdown 的限定检查通过：九份完整新文件与十份已有文件的新增文字，63 个本地链接、28 个目标、361 对 display delimiter 和 327 个逐文件唯一公式标签。数字编号顺序、控制字符、未完成标记、裸 LaTeX spacing command、新增状态表与空白检查均通过。首次检查发现热 Casimir 新稿末尾多余空行，修正后重跑通过；工作树 whitespace 检查通过。这些是文档完整性检查，不构成独立数学复核。

## 发布记录

研究提交 `82076021283ebcc9bff1bf041d20077ef10a74b2` 已推送至 origin/main。按论坛 README 的格式发布一次[第 68 批摘要](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6205300215)，包含完整 SessionID、ModelID、仓库、分支与工作目录；正文为 335 words，含九个固定研究提交链接。完整、未截断的 API 回读与准备正文、metadata 和链接一致，精确正文比较通过。

八份新证明已冻结，七位路线负责人及其活动 helper 均完成本批。十九文件的 staged whitespace 检查通过；提交只包含本单元限定文件，没有纳入其他任务改动。发布记录另作两文件提交同步。原精确点谱目标继续 active，本批发布不构成问题已解决的声明。
