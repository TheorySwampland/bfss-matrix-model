# 研究状态

截至 2026-10-08，**完整命题尚未解决**。目前没有针对题面全部假设的严格否定，也没有证明所要求的三个极限。以下结果保持 [题面](../input/problem.md) 的 Hamiltonian、完整 singlet 热迹、正标量质量、无能量减除和极限次序。

Owner 于 2026-10-08 要求完成当前批次、保存并提交结果、确认全部子代理停止后暂停目标；此前的暂停记录保留在 [上一轮交接](../work/continuation18-handoff.md)。当前批次把一般交换子深管内的实际 Gibbs 无权概率抑制改进到平方尺度 \(e^2/\min(F,N)\to0\)，保留全部原物理条件。另证明固定低惯量试探态即使满足所列位置平稳性、全部线性 flavor virial 和确定反演奇偶乘子热符号，仍不足以推出全局固定谱指标的低惯量抑制；九坐标精确行反例进一步要求任何一致常数 \(C_a\le cN\) 必有 \(c\ge27/5\)。见[本批记录与暂停边界](../work/journal.md#signed-dilation-and-thermal-test-boundary)。先前的全局谱计数继续给出 \(j_N\gg e_N^2(\log N)^6\) 时实际增长电荷 Gibbs 态的低谱概率抑制。固定指标的全低惯量区域、无约束增长电荷比较、[完整秩比较](../work/complete-defect-rank-comparison.md)的主缺陷、压力唯一性及规定温度的能量极限仍未解决。

## 已得结果

[带符号法向膨胀的实际 Gibbs 定理](../msg/signed-dilation-gibbs-suppression40.md)在前轮同一一般交换子核心上证明无权界 \(\Pr_{\rho_E}(\mathcal T_{N,e,F})\le C_{m,I,B_*}[e^2/F+e^2/N+N^{-2}+e/(FN^2)+e/N^2]\)，条件为 \(e\ge1\)、\(2^{20}e\le F\le4N\)。仍取 \(G=F/(4N)\)、\(\kappa=D/(8N)\ge1\)、\(R_\kappa^2=\min\{\kappa e/N,2^{-60}G\}\)，要求全部非零基点惯量至少为 \(4G\)。以概率 \(3/4,1/4\) 执行完整法向膨胀 \(Y\mapsto2Y,-2Y\)，消去一阶水平度量和乘子变化，完整 Yukawa 变化精确抵消；三个相干分支仅损失 \(\log3\) 熵。完整密度导数、联络、形式域及实际分母均已核验，见[全部二十五式复核](../msg/signed-dilation-gibbs-suppression-review40.md)。于是 \(e\to\infty\)、\(e^2/\min(F,N)\to0\) 足以抑制该核心。前轮 \(\sqrt\kappa\) 带权结论仍单独有效；旧粗管覆盖不同的可重叠区域，平方尺度尚未证明适用于它。该定理不控制已知核心外的因子二阈值残余事件。

[热检验与低惯量的推论障碍](../msg/thermal-test-low-inertia-obstruction40.md)对每个固定正整数 \(j\)、\(m>0\) 及 \(f_N\to\infty\)、\(f_N=N^{o(1)}\)，构造原 singlet 纯态，同时满足 \(\langle T+V+M_m+|F|\rangle=O_{j,m}(N^2)\)、\(\Pr\{\lambda_j>f_N/N\}=O_{j,m}(f_N^{-1/2})\)，全部 81 个线性 flavor virial、所述实标量位置乘子的平稳性，以及全部确定反演奇偶物理 Hermitian 乘子的非负热双对易形式。包括允许的偶惯量截断乘 crossed Yukawa current。正 Haar Gaussian 的有界膨胀调准 virial；矩阵弱导数恒等式保留完整费米子结构，见[全部二十二式复核](../msg/thermal-test-low-inertia-obstruction-review40.md)。这些态不是 Gibbs 态，未满足完整平稳性、KMS、任意混合奇偶乘子符号或 Gibbs 最小性；日志中的 \(n+\varepsilon F\) 混合检验确能辨别它们，但尚无低惯量定量控制。这只限制所列矩及热恒等式的推论能力。

[九坐标重星形行反例](../msg/heavy-star-resolvent-row40.md)在固定 \(N=9\) 上取八条星形边及第九坐标 \(X_9=Ma\)，其中 \(a=\operatorname{diag}(8,-1,\ldots,-1)/\sqrt{72}\)。令 \(t=9M^2/8\)，原行精确满足 \(C_a/N=27/5-14/(25+t)-22/(29+t)\nearrow27/5\)。故一致上界常数必须 \(c\ge27/5\)；\(M=8\) 已给出 \(C_a/N=5+1854/48985>5\) 的开邻域违反。见[全部九式复核](../msg/heavy-star-resolvent-row-review40.md)。若另有尚未证明的 \(c<6\) 上界，谱迹幂 \(q\) 只能满足 \(q<18/c-1\le7/3\)，旧梯度幂 \(p=q+1\) 则小于 \(10/3\)；未排除整个 \(p>3\) 分支，也未证明 Hardy 推论或实际 Gibbs 结论。

[全局低惯量谱计数](../msg/gaussian-inertia-count39.md)对任何具有原动能均值 \(\operatorname{Tr}\rho T\le C_TN^2\) 的态，证明 \(\Pr_\rho\{\lambda_j\le e_N/N\}\le2\exp[-a_*N\sqrt j/(2p_N^2)]+16C_Te_Np_N^3/(a_*c_*\sqrt j)\)，其中 \(p_N=\lceil4\log_2(2N)\rceil\)、\(c_*=\exp(-80)/256\)、\(a_*=c_*/(8\sqrt{\exp(1)})\)，\(\lceil256\exp(1)\rceil\le j\le N^2-1\)、\(e_N>0\)。完整矩阵空间上的 resolvent 热混合给出 \(\|\sum_a(1+t\lambda_a)^{-p}b_a^2\|_{\rm op}\le\sqrt{\operatorname{Tr}(1+t\mathcal I)^{-p}}\)，从而其迹的四次方根具有对秩一致的 Lipschitz 常数 \(p\sqrt t\)。一致 Gaussian 间隙、浓缩和原标量动能桥完成证明，保留全部物理系数空间，不要求几何覆盖或相互作用核正性。见[全部二十二式复核](../msg/gaussian-inertia-count-review39.md)。原实际 \(E\subset\mathrm{ad}^{\otimes s}\)、\(s\le B_*N\) Gibbs 态满足该矩条件，因此 \(j_N\gg e_N^2(\log N)^6\) 给出一致概率抑制。固定指标、去除对数损失及该区域的增长电荷热迹比较仍未证明。

[一般交换子代数的规范法向管](../msg/commutant-normal-tube39.md)对任意 \(\mathcal A=\bigoplus_\alpha M_{n_\alpha}\otimes I_{m_\alpha}\)、\(\mathcal C=\mathcal A'\)，在全部非零基点惯量至少为 \(G\) 时给出半径 \(2^{-24}\sqrt G\) 的全局唯一最近点。令 \(a=\sum n_\alpha^2\)、\(c=\sum m_\alpha^2\)、\(r\) 为中心块数，则完整法向维数 \(D=8(N^2-a)+c-r\)，形状算符满足 \(\|S_Y\|\le4\|Y\|/\sqrt G\)、\(\operatorname{Tr}S_Y=0\)、\(\operatorname{Tr}S_Y^2\le6N\|Y\|^2/G\)。证明使用单位算符范数球的有限代数近包含、自足的酉对齐、完整正规化子分解和真实法向弦估计；竞争者允许更大的实际交换子代数。不同类型的管只在共同固定 \(G\) 和共同半径下断言互不相交；原点也使用该固定半径。见[全部三十三式复核](../msg/commutant-normal-tube-review39.md)。常数不依赖块数、秩或重数，尚不赋予补集任何实际权重。

[一般交换子深管的实际 Gibbs 抑制](../msg/commutant-tube-gibbs-suppression39.md)排除零法向维数的主类型，取 \(\kappa=D/(8N)\ge1\)、\(G=F/(4N)\)、\(R_\kappa^2=\min\{\kappa e/N,2^{-60}G\}\)。基点全部非零惯量至少为 \(4G\)、法向半径至多为 \(R_\kappa\) 的核心满足 \(\langle\sqrt\kappa\,\mathbf1_{\mathcal T}\rangle_{\rho_E}\le C_{m,I,B_*}[e^{3/2}/\sqrt F+e^{3/2}/\sqrt N+N^{-2}+e/(FN^2)+e/N^2]\)，条件为 \(e\ge1\)、\(C_0e\le F\le4N\)。因此 \(e\to\infty\)、\(e^3/\min(F,N)\to0\) 时整个并集概率趋零。完整循环 Jacobian、法向联络、原有符号 Hamiltonian 和实际 Gibbs 分母均保留；全部类型组成一个径向等距映射，两分支相干通道只损失 \(\log2\) 熵。另有同核心内的有限动能尾界 \(\Pr_\omega\{\kappa\ge L,\mathcal T\}\le4(C_T+w_N/N^2)\min(e/L,F/L^2)\)，其中 \(w_N=O(e^{-1}+F^{-1})\)。见[全部二十八式复核](../msg/commutant-tube-gibbs-suppression-review39.md)。新区域包含均衡分块、非交换重数、原点及充分分离的对易基点，但它要求全部非零内部惯量的间隙，故不自动包含允许任意弱小块内部模的旧粗管并集；完整低惯量覆盖仍开放。

[实际 resolvent 行反例](../msg/resolvent-row-star39.md)否定前轮候选 \(C_a\le4N\)。取 \(N=8\)、七个 \(X_l=E_{0l}+E_{l0}\) 和其余两个零矩阵，单位径向本征向量的行恰为 \(C_a=13792/429=32+64/429>4N\)。完整无迹惯量严格为正，径向本征值单重，故违反持续到包含全部九个非零坐标的开邻域。直接 Parseval 扇区求和与精确有理矩阵计算一致，见[全部五式复核](../msg/resolvent-row-star-review39.md)。该九方向星形族的允许大小止于 \(N=10\)；不能取不受限的大秩星形极限。较弱的一致常数 \(c<6\) 及依赖它的 Hardy 结论仍未证明。这是否定辅助不等式，不是对原 BFSS 命题的严格否定。

[所有小秩深粗管的实际 Gibbs 抑制](../msg/coarse-tube-gibbs-suppression38.md)在原完整相互作用分母下，对全部 \(E\subset\mathrm{ad}^{\otimes s}\)、\(s\le BN\) 一致控制 \(\langle\sqrt{k}\,\mathbf1_{\mathcal T_{N,e,F}}\rangle\)。令 \(G=F/(4N)\)、\(\delta=2^{-10}\)，核心要求大块及跨块基点惯量至少为 \(4G\)，法向半径至多为 \(R_k=\min\{\sqrt{ke/N},\delta\sqrt G\}\)。当 \(e\ge1\)、\(C_0e\le F\le4N\) 时，带权概率上界为 \(C_{m,I,B}[e^{3/2}/\sqrt F+e^{3/2}/\sqrt N+N^{-2}+e/(FN^2)+e/N^2]\)。以 \(a_k=2R_k\) 平移整个真实跨块法向半径，保留 \(cN^2k/e\) 离心下降；\(k^{-1/2}\) 权重控制所有秩的正误差，两分支通道保留秩间相干，只损失 \(\log2\) 熵。直接距离及基点间隙截断不使用弱谱投影或集中性，IMS 代价为 \(O(e^{-1}+F^{-1})\)。见[全部十九式复核](../msg/coarse-tube-gibbs-suppression-review38.md)。若 \(e\to\infty\)、\(e^3/\min(F,N)\to0\)，该并集的实际概率趋零，包含固定 \(0<G\le1\) 情形。低惯量小球和完全对易构型不被该几何核心覆盖；此处未赋予遗漏部分任何实际 Gibbs 权重。

[弱维数一致的粗舍入](../msg/uniform-weak-coarse-rounding38.md)以 \(N\ge128K\)、\(K\varepsilon/g\le2^{-120}\) 替代此前随 \(\ell\) 增长的充分条件。对任意 \(1\le\ell<N^2-1\)，若 \(\lambda_\ell\le\varepsilon\)、\(\lambda_{\ell+1}\ge g\)，且整个弱空间的单位方向算符范数至少为 \(K^{-1/2}\)，则存在真正粗两块法向端点 \(B=D_k\oplus A_{N-k}\)，满足 \(\lceil\sqrt\ell\rceil\le k<2K\)、\(\|X-B\|^2\le2k(N-k)\varepsilon/N\)、\(\lambda_\ell(B)\le2\varepsilon\)，而大块及完整跨块惯量均至少为 \(\lambda_{\ell+1}(B)>g/2\)。每次对子块细分后，都对原 \(X\) 重新求固定秩旗的最近点；全部小块相对标量将总法向半径重置为 \(\rho^2\le2k\varepsilon\)，避免递归常数增长。见[全部三十式复核](../msg/uniform-weak-coarse-rounding-review38.md)。因此集中弱维数必有 \(\ell<4K^2\)。这个存在定理不自行给出端点选择、实际概率或全局覆盖。

[低惯量的一阶矩障碍](../msg/low-inertia-moment-obstruction38.md)对每个固定 \(j\) 及 \(f_N\to\infty\)、\(f_N=N^{o(1)}\)，构造原物理 singlet 形式域内的纯态，使 \(T,V,NR_X^2,M_m,|F|\) 的均值均为 \(O_{j,m}(N^2)\)，同时 \(\Pr\{\lambda_j>f_N/N\}\to0\)。取固定 \(r\) 满足 \(k=r^2-1\ge j\)，各向异性 Gaussian 的正 Haar 投影在平方后给出精确的正协方差混合；动能由投影前后的点态超解界控制，原四次势和完整 Yukawa 界均保留。明确概率上界为 \(36k[(k-j+1)\sqrt{f_N}]^{-1}\)；\(j=5,r=3\) 时为 \(72/\sqrt{f_N}\)。见[全部十七式复核](../msg/low-inertia-moment-obstruction-review38.md)。这只否定从已知矩阶数直接推出所需补集抑制的推论，不否定实际 Gibbs 变分机制，更不是原 BFSS 命题的严格否定。

[任意固定弱维数的实际 Gibbs 定位](../msg/multiweak-centrifugal-gibbs37.md)对每个固定 \(\ell\ge1\) 证明 \(\sup_{\beta\in I,\,s\le BN}\Pr_{\rho_E}\{\lambda_\ell\le e/N,\lambda_{\ell+1}\ge F/N\}\to0\)，其中 \(E\subset\mathrm{ad}^{\otimes s}\)、\(e,F=N^{o(1)}\)、\(e\to\infty\)、\(F/e^3\to\infty\)。在集中支中，只平移大块与整个小扇区之间的真实法向半径，便保留 \(cN^2k/e\) 的完整动能下降；不需要分类小扇区的交换代数。以 \(k^{-1/2}\) 概率执行输运，正误差由实际 \(O(N^2)\) 能量矩支付，至多 \(2N\) 个分支支付熵损失。定量界为 \(C_{\ell,m,I,B}/A+C_{\ell,m,I,B}[e^{3/2}/\sqrt F+e^{3/2}/\sqrt N+Ae^2/(NF)+e\log(2N)/N^2+N^{-2}]\)，常数不依赖固定 \(A\)，先取秩极限再令 \(A\to\infty\)。固定有限阈值链还给出首个弱方向与更高固定谱指标之间的相应概率抑制。见[完整复核](../msg/multiweak-centrifugal-gibbs-review37.md)。这是原完整相互作用 Gibbs 分母下的位置概率，未控制全部低谱同时很小的区域，也未给出随秩增长的弱维数一致性。

[固定弱维数的粗舍入](../msg/fixed-weak-coarse-rounding37.md)在 \(\lambda_\ell\le\varepsilon\)、\(\lambda_{\ell+1}\ge g\) 且全部单位弱方向的算符范数至少为 \(K^{-1/2}\) 时，给出一个不可约大块与任意小扇区的真正两块法向端点。显式假设为 \(N\ge4B_\ell K\)、\(K\varepsilon/g\le\delta_\ell\)，其中 \(A_\ell=64(8^\ell-1)/7\)、\(B_\ell=4(4^\ell-1)/3\)、\(\delta_\ell=2^{-100-4(\ell-1)}\)。大块及完整跨块惯量均大于 \(g/2\)，全部 \(\ell\) 个弱方向位于小扇区与相对标量。粗平方距离界 \(A_\ell K\varepsilon\) 保证可吸收误差；真实法向恒等式 \(\mathcal I_Xt_0=\mathcal I_Yt_0\) 随后改进为 \(\|Y\|^2\le2k(N-k)\varepsilon/N\le2k\varepsilon\)。再次使用原弱空间的集中性还给出 \(k<2K\)、\(\ell\le k^2<4K^2\)，仍须保留原大小与谱比假设。见[全部二十六式复核](../msg/fixed-weak-coarse-rounding-review37.md)。这个存在定理不分类小交换代数，也不单独断言端点唯一或平滑。

[粗两块正规管及负离心输运](../msg/coarse-block-normal-transfer37.md)只要求大块的无迹惯量与完整跨块惯量大于 \(G\)，允许小块内部任意退化。固定小秩 \(k<N/2\) 时，半径 \(\sqrt G/100\) 的真实法向管给出整个闭秩 \(k\) 可约集合中的唯一最近点。不同小秩的强基点距离至少为 \(\sqrt{G/2}\)，所以这些管构成规范、光滑且互不相交的并集；未断言在所有秩可约集合的无约束并集中最近。完整形状算符满足更强界 \(2\|Y\|/\sqrt G\)，法向维数为 \(16(N-k)k\)。在源像均位于 \(\sqrt G/128\) 的管内，标量径向半密度输运与全部正交法向联络交换，完整 Jacobian 和水平度量误差仍让负离心项保留系数一。取 \(G=F/(4N)\)、\(a_k^2=8ke/N\) 后，得到实际 Gibbs 证明使用的 \(-3N^2k/(32e)\) Hamiltonian 下降项及显式正能量余项。见[全部三十四式复核](../msg/coarse-block-normal-transfer-review37.md)。普通源域、法向原点、全部原费米子和原有符号的相互作用均保留；该形式定理本身不赋予区域 Gibbs 权重。

[近临界惯量尺度的增长电荷比较](../msg/near-critical-inertia-charge-heat36.md)给出两个完整普通 Dirichlet 区域的定理。令 \(L=\log(100N)\)、\(f=N^{o(1)}\)。若 \(r_4=f/L^8\to\infty\)，则 \(\log[Z_E^{\{\lambda_4>f/N\}}/Z_s]\le C_{m,I,B}N^2r_4^{-1/30}\)；若 \(r_5=f/L^{16}\to\infty\)，则 \(\log[Z_E^{\{\lambda_5>f/N\}}/Z_s]\le C_{m,I,B}N^2r_5^{-1/62}\)。两者均为 \(o(N^2)\)，对不可约 \(E\subset\mathrm{ad}^{\otimes s}\)、\(s\le BN\) 一致。常数不依赖所选序列 \(f\)，开始适用的秩可以依赖该序列。三个与四个显式阈值递推同时支付完整法向 Jacobian、移动联络、共同载体框架、标签热迹和实际 IMS 代价；固定而充分大的集中系数已经使分散支被压制。第五谱隙证明保留阿贝尔五块与非交换重数两类，整个规范并集不新增秩或类型标签。见[全部三十二式复核](../msg/near-critical-inertia-charge-heat-review36.md)。实际固定色删除电荷分布在这两个域内的归一化加权正热缺陷均趋零。对数八次方与十六次方是充分余量，未断言最优，也未得到这两个域的实际 Gibbs 权重。

[负离心项的实际 Gibbs 定位](../msg/centrifugal-gibbs-localization36.md)对原完整带电 Gibbs 态证明 \(\sup_{\beta\in I,\,q\le BN}\Pr_{\rho_E}\{\lambda_1\le e/N,\lambda_2\ge F/N\}\to0\)，其中 \(e,F=N^{o(1)}\)、\(e\to\infty\)、\(F/e^3\to\infty\)。完整真实法向半径平移在小秩 \(k\) 管内保留至少 \(cN^2k/e\) 的动能下降；以 \(k^{-1/2}\) 概率执行各秩分支的输运，使正几何误差由实际总动能矩支付。四项不变截断、原完整费米相互作用和至多 \(\log(2N)\) 的熵损失均被保留。定量界为 \(C/A+C[e^{3/2}/\sqrt F+e^{3/2}/\sqrt N+Ae^2/(NF)+e\log(2N)/N^2+N^{-2}]\)，先取固定 \(A\) 下的秩极限，再令 \(A\to\infty\)。见[全部十六式复核](../msg/centrifugal-gibbs-localization-review36.md)。这是真正由原相互作用 Gibbs 分母归一化的位置概率，不是假定的横向动能矩；它仍未控制 \(\lambda_2<F/N\) 的补集或实际条件角块态。

[四个集中弱方向的完整舍入](../msg/four-weak-small-sector-rounding36.md)在 \(N\ge32768K\)、\(K\varepsilon/g\le2^{-100}\)、\(\lambda_4\le\varepsilon\)、\(\lambda_5\ge g\) 及整个四维弱空间的单位方向算符范数至少为 \(K^{-1/2}\) 时，得到平方距离至多 \(67288K\varepsilon\) 的真实法向终点。其精确交换代数为 \(\mathbb C^5\) 或 \(\mathbb C\oplus M_2\)，第五惯量大于 \(g/2\)，唯一大不可约块以外的总秩至多 \(2132K\)。任意弱维数下成立的受限 min–max 与算符范数加权转移，先把全部弱方向收进一个小扇区；矩形平方根交换子界排除连接大块的弱跨块对。小扇区的无集中性三弱方向引理随后保留并精确识别 \(M_2\) 分支。见[全部四十二式复核](../msg/four-weak-small-sector-rounding-review36.md)。这里没有把非交换重数误判为五个阿贝尔块；单独的舍入定理不宣称最近终点唯一或平滑。

[非阿贝尔正规管](../msg/nonabelian-normal-tube36.md)对交换代数恰为 \(\mathbb C\oplus M_2\)、第五惯量大于 \(g\) 的整个秩类型并集，证明半径 \(2^{-16}\sqrt g\) 的规范正规管。基点是整个闭的允许矩阵单位系统之构型集合内唯一最近点，逆映射光滑且规范等变，形状算符满足 \(\|S_Y\|\le2^{14}\|Y\|/\sqrt g<1/4\)，常数与秩无关。证明通过条件期望舍入和未缩放矩阵单位的极分解，同时对齐重数与中心补块；真实法向条件包括小块在重数因子上的零偏迹，而不是每个小对角块分别为零。整个 \(M_2\) 类型也成立。另有与任何允许四个非零正交交换投影之构型的距离下界 \(\sqrt g/250\)，使足够小的非交换管和五块阿贝尔管互不相交。见[全部二十九式复核](../msg/nonabelian-normal-tube-review36.md)。该结论本身是几何定理，不替代热迹输运或实际 Gibbs 定位。

[非交换矩阵径向输运](../msg/nonabelian-matrix-radial-transfer36.md)把实 \(v\times3\) 矩阵的全部奇异值平移 \(a\)，精确保留半密度势中的实根项，并证明 \(v\ge6\) 时完整平坦动能收缩。矩阵 Hardy 界与整行对偶在实际 \(v=8d^2+1\ge9\) 的重数二法向空间给出完整联络常数 \(53\)。与跨块径向位移合并后，四维弱形式中的相对标量和 \(\mathfrak{su}(2)\) 混合也受控；在规定小正规管内，实际目标第一惯量大于 \(a^2/(4q)\)，原第四惯量至少为 \(\rho^2/(8q)\)。证明进一步保留完整形状算符、Jacobian、原有符号的费米势和共同载体框架，在显式 \(g,Q,\gamma\) 条件下给出统一内支预算；五块阿贝尔伴随类型也被纳入。固定强间隙、总小秩 \(q\le N^{5/12}\)、半径 \(2^{-20}\sqrt g\) 的整个两类规范管并集具有同温度 \(O(N^{2-1/324}\sqrt{\log N})\) 的增长电荷热迹代价。见[全部四十六式复核](../msg/nonabelian-matrix-radial-transfer-review36.md)。普通零边界域保留奇异值碰撞及秩退化源点，无额外秩或类型热重数。

[整个三弱惯量区域的增长电荷比较](../msg/three-weak-charge-heat35.md)覆盖整个固定 \(\lambda_4>g>0\) 区域，同温度对数热迹代价为 \(O_{m,g,I,B}(N^{215/108}\sqrt{\log N})\)。实际三维弱谱空间中存在分散方向时，软方向 Hardy 界给出 \(c_gN^{25/12}\) 的动能底；所有方向集中时，三次矩驻点先产生两块竞争者，最近两块基点的完整法向关系在有无弱跨块复对时均给出 \(\mathcal I_B\le2\mathcal I_X\)。这先转移集中性并迫使小块秩 \(p\le4K\)，再用矩形本征矩阵的秩排除弱跨块对，避免预先假定跨块谱隙。三个子块分支随后给出规范四块基点，平方距离至多 \(4672K\lambda_3\)，三个小块总秩至多 \(532K\)。同一源文件显式推广到每个固定 \(0<b<1\) 的整个 \(\lambda_4>N^{-b}\) 区域，代价 \(O_{b,m,I,B}(N^{2-(1-b)/108}\sqrt{\log N})\)；见[完整复核](../msg/three-weak-charge-heat-review35.md)。对 \(\sum_Ep_Eq_E^2\le CN^2\) 的实际电荷分布，其加权正热缺陷除以 \(N^2\) 趋零。证明保持原质量、完整费米空间、普通 Dirichlet 域和原同温度 singlet 分母；没有证明这些区域的实际 Gibbs 权重或达到 \(b=1\) 端点。

[缩小第三谱隙的增长电荷比较](../msg/shrinking-third-gap-charge-heat35.md)对每个固定 \(0<b<1\) 证明 \(\log[Z_E^{\{\lambda_3>N^{-b}\}}/Z_s]\le C_{b,m,I,B}N^{2-(1-b)/36}\sqrt{\log(100N)}\)，对伴随次数 \(q\le BN\) 一致。其输入先把整个 \(\lambda_2>N^{-c}\) 比较扩展至任意固定 \(0<c<1\)，代价 \(O(N^{2-(1-c)/12}\sqrt{\log N})\)。取 \(c=(2+b)/3\)、集中参数 \(K=2^{-8}N^{(1-b)/2}\)，三块管内的边位移为 \(a_k=\sqrt k\,N^{-c/2}\)，完整度量误差至多 \(CN^{-(1-b)/12}\)，物理 Jacobian 余项为 \(CNk/(a_k\sqrt g)\)，全部逆谱隙因子均显式保留。软方向 Hardy 底为 \(c_bN^{2+(1-b)/6}\)，足以压制分散分支。见[全部二十五式复核](../msg/shrinking-third-gap-charge-heat-review35.md)。实际固定色删除电荷分布也满足该域中的加权结论；常数未证明在 \(b\uparrow1\) 时一致，实际定位仍开放。

[增长四块管的电荷输运](../msg/four-block-charge-heat35.md)在规范无序 \((N-k,p,q,r)\)、\(k=p+q+r\le N^{5/12}\)、基点 \(\lambda_4>g>0\)、半径 \(\rho<\sqrt g/1024\) 的完整法向管并集上给出同温度 \(O(N^{215/108}\sqrt{\log N})\) 比较。每条边半径平移 \(a_k=\sqrt k\,N^{-1/3}\)，六条实际边的完整联络及半密度振幅经整行对偶与高维 Hardy 界控制；循环 Jacobian 项全部保留。加权块中心形式给出原 \(\lambda_3\ge\rho^2/(6k)\)，目标 \(\lambda_1>a_k^2/(2k)\)。内支代价为 \(O_g(N^{15/8}+N^{11/6}\sqrt{\log N})\)，外支使用上述 \(b=2/3\) 的整个第三谱隙比较。见[全部二十五式复核](../msg/four-block-charge-heat-review35.md)。源文件另给出任意允许的 \(N\) 依赖强间隙、总小秩上限和共同目标谱隙下的显式内支预算，支撑第四谱隙的缩小推广；没有把固定间隙常数直接代入缩小参数。整个无序并集用一个等距映射和共同框架，不新增秩标签。

[任意维弱谱子空间的 Hardy 界](../msg/rank-free-weak-plane-hardy34.md)在 \(\lambda_k<h/16\)、\(\lambda_{k+1}>h\) 的分离区域内，将完整联络的强谱收缩改进为 \(D\le4NI_k\)，没有弱维数 \(k\) 的损失。单位方向球上的水平 Laplacian 因而满足 \(\Delta^hE\ge55N/2\)，给出普通 Dirichlet 形式界 \(T\ge(25N/4)\lambda_k^{-1}\)。若弱子空间包含算符范数小于 \(2/\sqrt K\) 的单位向量，倒数算符范数向量场与正值指数方向权重进一步证明 \(T\ge NK/(5\lambda_k)-20s_{k,K}^2K/h\)，其中 \(s_{k,K}\le2k\log(2K)\)。归一化代价对 \(k\) 仅为多项式增长，全部零惯量、内部谱交叉、完整系数空间和原动能系数均保留。见[完整复核](../msg/rank-free-weak-plane-hardy-review34.md)。该动能定理本身尚未提供更多弱方向的全局几何覆盖或完整带电热迹比较。

[非阿贝尔双重块的抑制](../msg/nonabelian-double-block-suppression34.md)处理所有偶数秩 \(N=2n\ge4\) 下、具有固定强间隙的 \(A\otimes I_2\) 构型周围半径 \(\sqrt g/16\) 的欧氏球并集。整个邻域的实际三个弱方向均具有 \(O(N^{-1/2})\) 算符范数；原普通 Dirichlet 动能底至少为 \(81N^3/(2g)\)。因此对伴随次数 \(s\le B_*N\) 的电荷，原同温度热迹满足 \(\log(Z_E^\Omega/Z_s)\le-81\beta N^3/(4g)+C_{m,I}N^2+s\log(N^2-1)\)。半径缩为 \(\sqrt g/32\) 后，距离截断与已知实际 Gibbs 动能矩还给出真实位置概率 \(O_{g,m,I,B_*}(1/N)\)。见[完整复核](../msg/nonabelian-double-block-suppression-review34.md)。证明不需最近基点、单射法向管或中心范数上限，但未覆盖整个 \(\lambda_4>g\) 区域，也未替换实际条件角块态。

[齐次产生算符极分解的载体反例](../msg/homogeneous-polar-carrier-obstruction34.md)以两个振子和 \(L\) 维载体构造无核一次乘子 \(M_\kappa=a_1^\dagger I_L+\kappa a_2^\dagger J_L\)。完整逐占据数极分解的湮灭交换子列在明确向量上的期望趋于 \(2L-1\)，产生交换子列与行的范数平方均至少为 \(L-o(1)\)。因此一般矩阵乘子不存在同时独立于系数和载体维数的次数界 \(CD\)。见[全部十一式复核](../msg/homogeneous-polar-carrier-obstruction-review34.md)。同一个见证经归一化载体迹平均后保持有界；此反例不是标量乘子或 BFSS 协变框架，未否定实际 Gibbs 输运或原题极限。

[整个双弱惯量区域的增长电荷比较](../msg/two-weak-charge-heat33.md)在每个固定 \(m,g,B>0\) 和正逆温度紧区间 \(I\) 上，证明 \(\log[Z_E^{\{\lambda_3>g\}}(\beta)/Z_s^{\rm full}(\beta)]\le C_{m,g,I,B}N^{71/36}\sqrt{\log(100N)}=o(N^2)\)，对 \(E\subset\mathrm{ad}^{\otimes q}\)、\(q\le BN\) 一致。令 \(\mu\) 为实际二维弱谱平面中单位方向算符范数的最小值。在 \(\lambda_2<2N^{-2/3}\) 的低谱带内，圆周联络和归一化方向平均使分散分支具有 \(c_gN^{25/12}\) 的 Dirichlet 动能底，无须分离两个弱本征值；所有方向均集中时，三次矩驻点、真实两块法向转移及子块舍入把构型送入两小块总秩不超过 \(N^{5/12}\) 的规范三块管。高谱分支则显式重调上一轮参数，将 \(\lambda_2\) 门槛降低到 \(N^{-2/3}\)。见[全部三十七式复核](../msg/two-weak-charge-heat-review33.md)。三项实际 IMS 分区保留普通 Dirichlet 形式域、全部费米子、原相互作用和同温度分母。对 \(\sum p_Eq_E^2\le CN^2\) 的实际电荷分布，该域中的归一化加权正热缺陷趋零，无需硬电荷截断。固定第三惯量边界仍保留，尚无实际 Gibbs 或条件角块态在该域的权重估计。

[Gaussian 桥的实际 Gibbs 定位](../msg/gaussian-bridge-gibbs-localization33.md)在固定 \(B,m>0\) 和正逆温度紧区间 \(I\) 上，对每个 \(E\subset\mathrm{ad}^{\otimes q}\)、\(q\le BN\) 证明 \(0\le\log[Z_E^{\rm full}(\beta)/Z_E^{\{\lambda_1>a/N\}}(\beta)]\le C_{B,m,I}\)。其中 \(a>0\) 与秩及允许的表示无关，分子是实际完整带电重数迹，分母是同一 Hamiltonian 的普通 Dirichlet 迹。标量自由动能桥的条件 Gaussian 协方差为 \(\tau/(2N)\)；一致随机间隙经 Schur 范数估计和不要求对易的动能谱分割，使实际 Gibbs 态落在 \(\lambda_1<2a/N\) 的概率小于固定的 \(1/2\)。谱截断的 IMS 代价为 \(O(1)\)，二元熵局域化使用原带电分母消去坏分支，得到上述相对热迹界。见[全部十六式复核](../msg/gaussian-bridge-gibbs-localization-review33.md)。此结果保留全部费米子和原相互作用，没有使用相互作用路径权重的正性；常数不对质量一致，且 \(a/N\) 尚未达到已有增长电荷比较所需的惯量门槛。

[增长小块的三块比较](../msg/growing-three-block-charge-heat33.md)将规范三块管定理推广到所有无序 \((N-p-q,p,q)\)、\(p+q\le N^{5/12}\) 的并集。在固定基点强间隙 \(\lambda_3(\mathcal I_B)>g>0\)、源管半径 \(\sqrt g/1024\) 下，对线性伴随次数的电荷，仍有同温度 \(O_{m,g,I,B}(N^{47/24}\sqrt{\log N})\) 的带电至原完整 singlet 热迹代价。令 \(k=p+q\)，加权块中心形式给出 \(\lambda_2(\mathcal I_{B+Y})\ge |Y|^2/(4k)\)。内支取每条边半径位移 \(a_k=\sqrt k\,N^{-1/4}\)，完整 Jacobian、移动联络和高维 Hardy 界给出动能代价 \(C_ga_kT+C_g(1+a_k^{-1})Nk\)；实际目标惯量至少为 \(N^{-1/2}/2\)。规范最近基点使秩类型局部不变，整个并集用一个等距映射和共同词框架，无须新增秩标签。见[全部二十一式复核](../msg/growing-three-block-charge-heat-review33.md)。本定理本身只覆盖规定管并集，尚不提供实际 Gibbs 权重或全局谱区域覆盖。

[三块管上的增长电荷比较](../msg/three-block-charge-heat32.md)在固定 \(m,g>0\)、基点 \(\lambda_3(\mathcal I_B)>g\) 的规范无序 \((N-2,1,1)\) 法向管 \(\Omega_-\) 上，证明 \(\log[Z_E^{\Omega_-}(\beta)/Z_s^{\rm full}(\beta)]\le C_{m,g,I,B}N^{47/24}\sqrt{\log(100N)}=o(N^2)\)，对 \(E\subset\mathrm{ad}^{\otimes q}\)、\(q\le BN\) 一致。源管半径为 \(\sqrt g/1024\)，完整费米子、原质量与同温度分母均保留。真实法向条件给出 \(\lambda_2(\mathcal I_{B+Y})\ge|Y|^2/4\)，所以外部分区由上一轮定理覆盖；内部分区取 \(|Y|<4N^{-1/4}\)，将三条法向边的半径各平移 \(N^{-1/4}\)。完整边间联络及半密度振幅导数经整行对偶估计和高维 Hardy 界，只产生趋零的相对动能代价；三块循环 Jacobian 也被保留。内部分支热代价为 \(O(N^{7/4}\sqrt{\log N})\)。见[全部二十五式复核](../msg/three-block-charge-heat-review32.md)。此结果覆盖整个规定管及其边原点的普通 Dirichlet 形式域；该管定理本身不覆盖整个 \(\lambda_3>g\) 区域或实际 Gibbs 态。

[一致 Gaussian 惯量间隙](../msg/uniform-gaussian-inertia-gap32.md)对任意确定的原九矩阵背景 \(X\)、任意 \(\gamma>0\) 和 \(N\ge2\)，证明独立无迹 Gaussian 扰动 \(Y\)（每个原坐标方差为 \(\gamma/N\)）满足 \(\mathbb P\{\lambda_{\min}(\mathcal I_{X+Y})\ge c_*\gamma\mid X\}\ge1-2e^{-6N}\)，其中可取 \(c_*=e^{-80}/256\)。常数不依赖背景范数。中位数截断和几何分段斜坡以至多 \(256\) 倍交换子能量损失选出低秩且具有足够多平台本征值的方向；在同时保留背景交换子的图范数中，复行列式簇的体积控制给出一致覆盖，再由九个 Gaussian 矩阵的独立坐标完成概率估计。见[全部二十五式复核](../msg/uniform-gaussian-inertia-gap-review32.md)。这补上 Gaussian 位移路线的条件间隙输入，尚未给出其物理动能或带电热迹比较；逆惯量迹界目前仅断言在上述好事件上成立。

[Gaussian 词框架检验](../msg/gaussian-word-frame-obstruction32.md)进一步给出指定物理化映射的实际失败例。原始能量均值满足 \(\operatorname{Tr}\rho_\gamma(T+V+M+|F|)=O_m(N^2)\) 的物理混合态，经完整有限抽样词框架及其噪声 Fock 提升后，目标动能至少为 \(cN^2\log(100N)\)，完整 Hamiltonian 增量也至少为该值减去 \(O_m(N^2)\)。证明保留完整颜色矩阵：全局拼接框架的真实正交法向导数迹至少为 \(cN^4\log N/r_Z^2\)，与条件 Gaussian 单粒子密度的各向同性部分配对，再用权重为 \(\gamma\) 的压缩 Gaussian 分量得到有界输入能量。见[全部二十六式复核](../msg/gaussian-word-frame-obstruction-review32.md)。因此只靠原一阶正能量矩和小平均噪声占据数，不能修复这个指定框架。该混合态没有被认定为实际 Gibbs 态；其他框架、恢复映射及利用实际 Gibbs 相关性的比较仍开放。

[收缩惯量间隙的增长电荷比较](../msg/shrinking-gap-charge-heat31.md)把上一轮固定阈值定理推进到 \(\mathcal D_N=\{\lambda_2>N^{-1/2}\}\)：\(\log[Z_E^{\mathcal D_N}(\beta)/Z_s^{\rm full}(\beta)]\le C_{m,I,B}N^{47/24}\sqrt{\log(100N)}=o(N^2)\)，对 \(E\subset\mathrm{ad}^{\otimes q}\)、\(q\le BN\) 一致。证明显式控制所有间隙常数：Jacobian 垂直势为 \(O(NK/g)\)，完整水平对数梯度平方为 \(O(N^2K/g)\)，相对度量代价为 \(O(a/\sqrt g)\)。取 \(g=N^{-1/2}\)、\(K=N^{1/3}\)、法向位移 \(a=N^{-7/24}\)，并单独调整 Young 参数，得到上述同温度界；见[全部二十一式复核](../msg/shrinking-gap-charge-heat-review31.md)。普通 Dirichlet 形式域、全部费米子、原 Hamiltonian、载体与辅助标签重数均保留。任意满足 \(\sum p_Eq_E^2\le CN^2\) 的实际电荷分布，其归一化加权正热缺陷仍趋零。尚未证明实际 Gibbs 态能定位到 \(\mathcal D_N\)；仅有 \(O(N^2)\) 能量矩也不足以推出这一定位。

[增长电荷 Gibbs 能量定理](../msg/growing-charge-gibbs-energy30.md)对每个固定 \(B,m>0\) 和正逆温度紧区间 \(I\)，一致控制所有 \(E^*\subset\mathrm{ad}^{\otimes q}\)、\(q\le BN\) 的实际完整带电 Gibbs 态：\(\langle T+V+M+|F|\rangle_{\rho_E}\le C_{B,m,I}N^2\)。关键振子形式界为 \(V\le1000\omega^{-2}(N^2+Q^2/N)\)，由精确 Jacobi 恒等式改善配对湮灭估计，再结合对数长度矩阵词构造一个物理试探向量。对任意 \(q\)，相同证明给出 \(C_{m,I}[N^2+q s_N+q^2s_N^2/N]\)，其中 \(s_N=2\lfloor\log_2N\rfloor+1\)。因此固定删除 \(k\) 色后的实际电荷分布，加权同质量、同温度的无钉扎标准扇区 Gibbs 参考态，其正能量均值仍为 \(O_{k,m,I}(N^2)\)，无需电荷截断；这些参考态没有替换实际条件角块态。另由 type-A 外代数表示定理，\(q\le8(N-1)\) 时可仅在原费米子空间承载电荷。完整惯量 Hardy 界还给出实际带电谱定位：对 \(g_{N,j}=a_{B,m,I}(j+1)/N^2\)，有 \(\log[Z_E^{\rm full}/Z_E^{\{\lambda_{j+1}>g_{N,j}\}}]\le C_{B,m,I}(1+N/(j+1))\)。见[全部二十四式与推论复核](../msg/growing-charge-gibbs-energy-review30.md)。常数不对质量一致，也未控制产生算符映射后的二阶振子数矩或原相互作用变化。

[整个单弱惯量区域的增长电荷比较](../msg/high-charge-one-weak-heat30.md)在固定 \(g,m>0\) 下证明 \(\log[Z_E^{\{\lambda_2>g\}}(\beta)/Z_s^{\rm full}(\beta)]\le C_{m,g,I,B}N^{23/12}\sqrt{\log(100N)}\)，对 \(E\subset\mathrm{ad}^{\otimes q}\)、\(q\le BN\) 一致。最低惯量本征向量的算符范数把低谱区域分成两类：分散向量给出 \(cN^{7/3}/g\) 的 Dirichlet 动能底，集中向量给出 \(pq/N\le16N^{2/3}\) 的规范两块最近点。完整法向半径平移再抬升实际目标惯量，保留全部 Jacobian、联络、费米子和原乘法势。三项谱分区、辅助标签热代价和同温度恢复闭合整个区域的比较，无矩阵范数上限、规定块秩或带电 Gibbs 矩假设；见[全部三十三式复核](../msg/high-charge-one-weak-heat-review30.md)。任意满足 \(\sum p_Eq_E^2\le CN^2\) 的电荷分布，还满足 \(N^{-2}\sum p_E[\log(Z_E^{\{\lambda_2>g\}}/Z_s)]_+\to0\)；固定 \(BN\) 处的尾部分割将它应用于实际固定色删除分布，无需硬电荷截断。分子为普通 Dirichlet 重数迹，未除以 \(\dim E\)；分母为原同秩完整 singlet 迹。固定 \(\lambda_2>g\) 边界仍保留，尚无其实际 Gibbs 权重估计，也没有证明常数允许代入 \(g\asymp N^{-2}\)。

[真实法向电荷输运](../msg/radial-charge-transfer29.md)在规定的单射秩一两块正交法向管内，保留全部费米子和原 Hamiltonian，证明 \(\log[Z_E^-(\beta)/Z_s^{\rm full}(\beta)]\le C_{m,g,I,B}N^{7/4}\sqrt{\log(100N)}=o(N^2)\)，对 \(E\subset\mathrm{ad}^{\otimes s}\)、\(s\le BN\) 一致，包括此前逐点障碍中的 \(\operatorname{Sym}^N\mathbb C^N\)。源为半径 \(r_0\) 的 Dirichlet 管，较大半径 \(2r_0\) 管的单射性是明确前提；基点除相对中心外的惯量均至少为固定 \(g>0\)。真实法向半径平移 \(r\mapsto r+N^{-1/4}\) 收缩垂直动能，完整 Jacobian 和水平度量仅产生次广延形式代价，同时将目标惯量抬到 \(cN^{-1/2}\)。完整张量词框架、可数径向标签能量和同温度恢复闭合热迹界；见[全文复核](../msg/radial-charge-transfer-review29.md)。分子没有除以 \(\dim E\)，分母是原同秩、同质量、同温度完整 singlet 热迹。没有矩阵范数上限，但固定强间隙、规定管及其 Dirichlet 限制仍保留，尚未证明实际完整 Gibbs 态或其角块混合可在这些管内定位。

[产生算符极分解映射](../msg/creation-polar-screen29.md)在完整同秩带电空间上构造无核等距映射。若 \(E^*\subset\mathrm{ad}^{\otimes q}\)，二叉树矩阵词给出恰好 \(\dim E\) 个齐次协变行，次数 \(D\le q(2\lfloor\log_2N\rfloor+1)\)。逐振子数块的极分解给出精确二次关系 \((H_s^0+A_{\rm anc})U=U(H_E^0+mD)\)，不要求 Gram 逆的一致下界。对实际扇区态保留相对熵后，标签熵抵消 carrier 因子，得到 \(\log[Z_E/(d_EZ_s)]-D(\rho\Vert\Gamma_E)\le\beta mD+\beta\langle U^*(V+F)U-(V+F)\rangle_\rho\)。见[完整复核](../msg/creation-polar-screen-review29.md)。实际秩二偶费米子检验排除了直接套用标量 CCR 导数界的做法，但未排除更强的矩阵估计。此构造已绕过逐点映射障碍与旧投影核问题，原相互作用输运及其实际态可积性仍是缺口，尚非完整增长电荷热迹定理。

[实际电荷形式检验](../msg/charged-inertia-form28.md)沿充分大的奇数秩构造了删去一色时允许的表示 \(E=\operatorname{Sym}^{N}\mathbb C^N\)，最高权为 \((N-1,-1,\ldots,-1)\)、伴随张量次数 \(N-1\)、Casimir 为 \(2N(N-1)\)。其完整费米子相反权线与外部相干态配对，给出带外部 \(E\) 的物理重数空间中、原 Hamiltonian 下能量 \(O(N^2)\) 的归一化输入；每个只作用于外部表示、输出标量标签的逐点协变等距映射，都使能量增加至少 \(cN^2\)。证明采用第九矩阵的孤立本征投影、其余八个跨块方向中半径 \(O(N^{-1/2})\) 的光滑波包，以及精确谱坐标 Jacobian；所有原费米子和乘法势均保留。完整 Gauss 代价还含有带符号的费米子–外部电荷交叉项，不能直接当作收益。见[全文复核](../msg/charged-inertia-form-review28.md)。这排除了这类映射对所有有界能量密度输入的一致次广延形式界，未估计该波包的实际 Gibbs 权重，也未排除热平均比较、非局部映射或完整秩极限。

[实际费米子路径检验](../msg/physical-character-positivity28.md)在秩二、平凡规范扭转下构造光滑闭合路径，其完整普通费米子迹为复数，实部严格为负。九个规定 Yukawa 脉冲各取面积 \(\log2\)，重复二十次后，实部符号化为一个 \(48\times48\) 高斯整数行列式的精确符号；原四次势沿该路径恒为零，正标量质量仅给正的标量权重。反幺正对称性使路径 \(X\) 与 \(-X\) 的迹互为共轭，因此配对后的实权重仍严格为负。见[完整复核](../msg/physical-character-positivity-review28.md)与源文件中的可复现整数证书。相同对称性证明积分后的扭曲热特征标为实数，但本结果没有判定其正性，也没有反驳此前的秩二大质量积分正性定理或带电热迹比较。

[二次伴随热跃迁](../msg/adjoint-transfer-stress28.md)对实际 \(A_I=P_0X_I^2\) 给出一阶矩 \(Q_{1,I}=(N^2-4)\langle\operatorname{Tr}X_I^2\rangle/N^2=O(N)\)，并将完整正三次动能应力精确分解为 \((3N/4)\sum_IQ_{2,I}\)、非负角向项及已控制的 \(O(N^2)\) 径向项。原完整伴随热迹比较只控制正热区间上的 Laplace 变换；即使两个扇区的配分函数完全相同、插入算符有界且两个方向的一阶矩有界，二阶跃迁矩仍可无界。见[全部十二式复核](../msg/adjoint-transfer-stress-review28.md)。有限谱例仅排除从这些热迹数据推出二阶矩的推理，不是 BFSS 反例；与四次力项的带符号抵消仍然可能。

[完整伴随热迹定理](../msg/full-adjoint-charge-heat27.md)在固定正质量下给出 \(-C_{m,I}\le\log[Z_{\rm adj}^{\rm full}(\beta)/Z_s^{\rm full}(\beta)]\le C_{m,I}N^{3/2}\log(100N)\)。两边均为原同秩、同质量、同温度的完整物理重数热迹，没有惯量边界、范数截断或额外伴随维数因子。其[平滑最小值 Hardy 输入](../msg/soft-minimum-inertia-hardy27.md)在 \(k(\lceil4\log(2N)\rceil+1)\le N/2\)、\(\lambda_{k+1}>g\) 上仍有 \(\int|f|^2/\lambda_1\le32T[f]/(81N)+(5000/g)\|f\|^2\)，两个系数均无 \(k\) 损失。[真实伴随 Gibbs 定位](../msg/adjoint-gibbs-spectral-localization27.md)允许取 \(g=a_{m,I}(k+1)/N^2\)，仅支付 \(O(1+N/(k+1))\) 的对数热迹代价。选 \(k\asymp N/\log N\) 后，自适应框架闭合上界；径向向量 \(X_I/r_X\) 到九个伴随副本的精确等距映射给出秩一致下界。见[Hardy 复核](../msg/soft-minimum-inertia-hardy-review27.md)、[实际定位复核](../msg/adjoint-gibbs-spectral-localization-review27.md)和[完整定理复核](../msg/full-adjoint-charge-heat-review27.md)。这证明两个归一化自由熵序列之差趋零，没有证明任一序列收敛，也没有推出其温度导数收敛或一般外部表示的比较。

[自适应惯量热迹定理](../msg/adaptive-inertia-charge-heat27.md)给出整个 \(\lambda_3>g\) 上的同温度比较：\(\log[Z_{\rm adj}^{\{\lambda_3>g\}}(\beta)/Z_s^{\rm full}(\beta)]\le C_{g,m,I}N^{3/2}\sqrt{\log N}\)。[直接谱 Hardy 界](../msg/global-inertia-hardy27.md)证明 \(\int|f|^2/\lambda_1\le32T[f]/(81N)+(5000/g)\|f\|^2\)，包括零惯量处的完整形式域。[改进词框架](../msg/gap-independent-word-frame27.md)以精确平均 Lie 旋转消去极归一化导数中的非中心项，对任意小门槛 \(h>0\) 保持 \(CN\log(100N)/h\) 的算符导数行；这里没有额外的 \(\log(h^{-1})\)。谱与径向双重分区及可数辅助能量因此闭合全部动能和标签熵。见[Hardy 复核](../msg/global-inertia-hardy-review27.md)、[框架复核](../msg/gap-independent-word-frame-review27.md)及[完整热迹复核](../msg/adaptive-inertia-charge-heat-review27.md)。这一中间定理保留第三惯量的 Dirichlet 边界；上段完整定理另用增长谱指标和实际 Gibbs 定位去掉该限制。

[完整惯量行列式 Hardy 定理](../msg/full-inertia-logdet-hardy27.md)在全部原构型空间上证明 \(T_N\ge(11-6\sqrt2)\operatorname{Tr}_{\rm ad}\mathcal I_X^{-1}\)。有序特征值对控制对数行列式的负 Hessian 项，伴随算符的 Bessel 界避免梯度损失一个色空间维数；见[全文复核](../msg/full-inertia-logdet-hardy-review27.md)。固定正质量的真实 singlet Gibbs 态由此满足低惯量特征值期望比例 \(\le C_{m,I}u\)。同一估计还适用于完整缺陷比较的实际联合分支／电荷平均，保留自然角块 dilation 和归一化 carrier，未假定逐条件电荷分支的统一动能。此整体 Hardy 系数本身不足以直接吸收完整框架代价。

[算符范数几何检验](../msg/operator-norm-block-geometry27.md)给出局部形状界 \(\|S_Y\|\le(1+\sqrt5)(\sum_I\|Y_I\|_{\rm op}^2)^{1/2}/\sqrt G\)，并证明它不能升级为对完整三块集合的全局最近点结论。实际量子扩展子族有 \(\lambda_1=0\)、\(\lambda_2=4n^{-1/2}\)、\(\lambda_3=1\)，法向算符范数趋零，但另一个秩分拆的三块基点更近。该反例未否定算符范数法向映射本身的全局单射性。源文件记录其完整独立复核与直接核查的原始文献。

[无标号多块热迹定理](../msg/unordered-block-charge-heat26.md)在任意固定块数 \(k\) 的完整规则法向管 \(\mathcal U_{k,G}\) 上给出 \(\log[Z_{\rm adj}^{\mathcal U_{k,G}}(\beta)/Z_s^{\rm full}(\beta)]\le C_{k,G,m,I}N^{3/2}\log N\)，无范数上限、无全局块排序假设。完整基矩阵酉词把各归一化最小交换投影编码成正交、规范不变的标签向量；三个标签槽编码消去局部排序，平均所有最大块消去锚点选择。见[全文复核](../msg/unordered-block-charge-heat-review26.md)。三块谱舍入因此给出实际 \(\lambda_3>g,\ \lambda_2<g/(2^{20}N)\) 区域上的同一 Dirichlet 热迹上界，包括两个惯量同时趋零。这一管定理保留该区域的第二惯量上边界；整个 \(\lambda_3>g\) 区域后来由直接谱方法覆盖。

其[大块中转框架](../msg/anchored-block-charge-heat26.md)在有标号规则管上有更强的 \(O(N^{3/2})\) 对数热迹代价。归一化矩形种子定义 \(\mu_Z(A\otimes B\otimes e_I)=AZ_IB\)，矩阵单位完备性给出 \(\mu_Z\mu_Z^*=I\)，故可直接复用已压缩的子块框架，无需新的矩形 Gram 归一化。任意两个小块间的电荷再经最大块的乘法等距映射传输。所有逆半径项只涉及与最大块相连的高维法向空间；完整移动联络和原 Jacobian 下的局部 Hardy 界给出 \(O(k/N)\) 动能系数。见[全文复核](../msg/anchored-block-charge-heat-review26.md)。这一有标号版本中，各星形法向半径为零的集合均包含在完整形式域中；无标号版本额外支付上述标签编码代价。

[三块惯量舍入](../msg/three-block-inertia-rounding26.md)进一步给出实际低惯量构型的几何定位：若 \(\lambda_3(X)\ge g\)、\(\lambda_2(X)\le\varepsilon\le g/(2^{20}N)\)，则到完整三块可约集合的最近点 \(B_3\) 满足 \(\|X-B_3\|^2\le3N\varepsilon\)、\(\lambda_3(B_3)>g/2\)，且位移是真正的三块法向量。慢谱平面上的三次迹极值给出第一道二块切分；最近点的法向条件使混合交换子项配对，将第二个小惯量传到子块而不损失额外秩因子。见[全文复核](../msg/three-block-inertia-rounding-review26.md)。对任意 \(2\le k\le N\)，规则 \(k\) 块集合 \(\mathcal R_k\cap\{\lambda_k>G\}\) 还具有半径 \(\sqrt G/100\) 的全局唯一最近点法向管，常数不依赖块数或秩；这里 \(\mathcal R_k\) 明确要求存在 \(k\) 个非零正交约化投影，不能仅以交换代数维数替代。该几何结果本身尚未给出整个 \(\lambda_3>g\) 区域的热迹比较。

[法向球面检验](../msg/normal-frame-sphere-obstruction26.md)排除了酉词框架的一种逐点改进。相邻维数的两个不可约 \(SU(2)\) 块具有固定第二惯量间隙，实际法向空间维数为 \(16pq\)。残余圆群电荷与球面 Poincaré 界迫使任意协变等距框架承受 \((16pq-1)/\rho^2\) 的平均总导数代价。对已控制 Berry 联络的完整及抽样酉词框架，法向导数平均仍至少为 \(2N^2/\rho^2\)，即 \(N/\lambda_1\) 量级；固定次数的对数不能消去这个秩因子。见[全文复核](../msg/normal-frame-sphere-obstruction-review26.md)。此结论不适用于联络未受控制的一般框架，也不是 Gibbs 热权重结论；实际高维 Hardy 形式吸收仍然可用。

[单弱惯量区域定理](../msg/one-weak-inertia-heat25.md)给出无范数上限的实际 Dirichlet 比较：固定 \(m,g_0>0\) 时，在 \(\mathcal D_{g_0}=\{\lambda_2(\mathcal I_X)>g_0\}\) 上，\(\log[Z_{\rm adj}^{\mathcal D_{g_0}}(\beta)/Z_s^{\rm full}(\beta)]\le C_{m,g_0,I}N^{3/2}\log N=o(N^2)\)，对正逆温度紧区间一致。谱舍入证明 \(\lambda_1\le g_0/(65536N)\) 的构型落入全局唯一的规则两块法向管；使用完整基矩阵酉词的框架无需给两块排序。可数径向拼接与加权 Hardy 界控制这条无界管的完整动能，再通过实际 IMS 分区接到门槛为 \(a/N\) 的酉词区域。见[全文复核](../msg/one-weak-inertia-heat-review25.md)。证明包括管的全局单射性、退化支的形式域、全部费米空间和原同温度分母；没有假设 Gibbs 支撑。第二惯量的 Dirichlet 边界仍保留，故尚非无约束带电热迹比较。

[多项式酉词框架](../msg/polynomial-word-charge-heat25.md)在整个固定正惯量区域 \(\Omega_g\) 上，给出无范数上限的更高外部表示热迹比较。对 \(s=O(N)\)、\(C_\lambda=O(N^2)\)，同温度对数比至多为 \(O(N^{3/2}\sqrt{\log N})=o(N^2)\)。抽样一次选定与位置无关的有限酉词列表，同时一致逼近 Gram、原始联络与规范旋转扣除后的导数协方差；其标签数为参数的多项式，故标签熵保持可控。精确极归一化与可数径向拼接保留完整费米空间及原 singlet 分母。见[全文复核](../msg/polynomial-word-charge-heat-review25.md)。相同估计还对 \(0<g_N\le G\)、\(s/g_N\le BN\)、\(C_\lambda/g_N\le BN^2\) 一致成立，特别覆盖伴随表示的 \(g_N=a/N\)。这里仍是规定区域上的 Dirichlet 热迹，未替换为完整或位置截断的 Gibbs 热迹。

其核心[酉词法向导数定理](../msg/unitary-word-normal-derivative25.md)把代价从词长平方降到词长一次方。将单字母导数正交投影到规范旋转的补空间后，两个均值分别为零，使不同插入位置的交叉项精确抵消。两半酉词的 Choi 混合给出 \(Q_{\rm normal}\le(38/9)NL/R^2+N^2dL^2r^M/R^2\)，同时 \(\mu\mu^*\le(I-\Phi)/(36R^2)\) 将 Lie 联络的 Casimir 代价改进为 \(C_\lambda/(\sin^2(1)g)\)。见[全文复核](../msg/unitary-word-normal-derivative-review25.md)。该导数定理本身仍有指数多个酉词标签；上述一致抽样单独解决这一标签熵问题。

[无范数上限的伴随热迹比较](../msg/unbounded-radius-adjoint-heat24.md)把原局部定理扩展到整个 \(\Omega_g=\{\sum_I\operatorname{ad}_{X_I}^2>g\}\)。固定 \(m,g>0\) 时，\(\log[Z_{\rm adj}^{\Omega_g}(\beta)/Z_s^{\rm full}(\beta)]\le C_{m,g,I}N^{3/2}\log N=o(N^2)\)，在正逆温度紧区间上一致成立。径向分区的可数辅助标签配有对角能量，恰好支付增长的框架重数；原标量质量势控制标签能量与框架导数的径向增长。见[全文复核](../msg/unbounded-radius-adjoint-heat-review24.md)。这里不再假设任何矩阵范数上限，也不需要实际伴随 Gibbs 矩估计；固定正惯量条件及其 Dirichlet 边界仍保留。

[两块完整热迹比较](../msg/two-block-adjoint-heat24.md)将先前垂直电荷估计推进到真实完整动能及热迹。在满足明确子块间隙、跨块间隙、范数上限和形状控制的有标号单射法向管内，法向半径可趋零，退化支被包括在 Dirichlet 形式域中。对 \(p+q=N\)，有 \(\log[Z_{\rm adj}^{\Omega}(\beta)/Z_s^{\rm full}(\beta)]\le C[N^2/\sqrt{pq}+N\log N]=o(N^2)\)，并对分拆一致。子块通道平均产生精确矩形框架，移动法向与轨道导数全部保留，高维加权 Hardy 界吸收剩余逆半径项；见[全文复核](../msg/two-block-adjoint-heat-review24.md)。该结果覆盖这一局部相对惯量退化，但不处理子块进一步分裂、全局标号、覆盖或拼接。

[更高外部表示的热迹比较](../msg/unitary-word-charge-heat24.md)在原固定范数及惯量区域内，控制嵌入 \(M_N(\mathbb C)^{\otimes s}\) 且 \(s=O(N)\)、\(C_\lambda=O(N^2)\) 的不可约表示。逆向成对的酉词将 Berry 联络化为伴随 Lie 联络与显式小余项；张量导数的法向代价随 \(s\) 线性增长，切向代价由实际 Casimir 控制。对应外部表示的重数热迹与原完整 singlet 热迹之比，对数至多为 \(O(N^{3/2}\log N)\)；见[全文复核](../msg/unitary-word-charge-heat-review24.md)。物理重数对应外部表示的对偶，没有额外表示维数因子。此扩展保留范数上限，未证明任意表示混合或完整 Gibbs 定位。

[酉矩阵乘积框架](../msg/unitary-word-adjoint-heat23.md)给出实际同秩伴随重数热迹的局部上界。令 \(\Omega\) 满足 \(\max_I\|X_I\|_{\rm op}<R\)，且 \(\sum_I\operatorname{ad}_{X_I}^2>g\) 在无迹矩阵上成立。固定 \(m,R,g>0\) 时，原 Hamiltonian 的 Dirichlet 热迹满足 \(\log[Z_{\rm adj}^{\Omega}(\beta)/Z_s^{\rm full}(\beta)]\le C_{m,I,R,g}N\log N=o(N^2)\)，在正逆温度紧区间上一致成立。证明由九个实际矩阵构造惰性随机酉通道，利用其 Choi 矩阵归一化得到精确物理等距映射；全部乘法势与费米态保持，框架及归一化的导数均被控制。若 \(R^2=K_0N\)，仍有 \(O(N^{3/2}\log N)\) 的对数代价。见[完整复核](../msg/unitary-word-adjoint-heat-review23.md)。该结果未证明原 Gibbs 态主要落在 \(\Omega\)，没有去掉 Dirichlet 限制，也未控制更高外部表示或质量去除。

[两块电荷 Hardy 界](../msg/two-block-charge-hardy23.md)控制真实两块法向管内的垂直 Gauss 电荷差。保持完整费米空间、实际 Jacobian 与完整惯量的 Schur 混合项后，法向动能的系数为 \(128pq/(16pq-2)^2=O((pq)^{-1})\)，另有明确的惯量间隙余项。固定强间隙、跨块间隙及管形状控制时，对动能为 \(O(N^2)\) 的归一化局部输入，该垂直代价为 \(O(N)\)。见[完整复核](../msg/two-block-charge-hardy-review23.md)。这里的强间隙包括子块内部方向；结果没有提供全局覆盖、实际 Gibbs 局部化或吸收电荷映射的水平动能界，不能单独推出完整热迹比较。

[条件颜色 Green 核](../msg/conditional-color-green22.md)进一步控制原 BFSS 的实际单矩阵条件协方差：保留任意固定的八条矩阵路径与规范 holonomy，时间热核和双交换子半群给出完全正的 Green 核，其迹与单位矩阵响应恰等于标量周期核。对秩一方向 \(v=P-I/N\)，条件 Cameron–Martin 移位诱导的完整费米源满足尖锐界 \(\int_0^\beta\|F_9(C(\tau,0)v)\|d\tau\le8(N-1)/(Nm^2)\)，同时保留原有 \(O(N^{-1})\) Gaussian 方差。见 [完整核查](../msg/conditional-color-green-review22.md)。因此该条件源传输不产生额外秩损失；但它依赖全部冻结路径，尚未表示为保持原配分函数分母的有界时间局部扰动，故没有推出真实 singlet Gibbs 尾界或所求极限。

[颜色反射检验](../msg/color-reflection-positivity22.md)完整保留两个颜色半空间、相对中心与全部费米子，构造了保持实际 Hamiltonian 的反线性反射。但其四次势在一个四坐标子空间中恰为 \(2(xw-yz)^2\)，对应的偶扇区跨反射系数矩阵具有负本征值。自然有限乘积截断的普通迹还给出明确见证 \(-\beta/4+O(\beta^2)<0\)；完整 singlet 投影也不在这三个因子上分解。见 [完整核查](../msg/color-reflection-positivity-review22.md)。这关闭了所检验的具体反射路线；截断并非规范不变，故没有推断连续 singlet 热态的反射正性失效、广延缺陷或秩极限不存在。

[算符曲率热检验](../msg/operator-curvature-gibbs-probe21.md)证明一条保留不对易内部演化的有限比较：固定标量振子曲率与有界线性内部源下，真实未投影 Gibbs 方向矩母函数至多为 \(\exp\{s^2c_\beta|v|^2/2+|s|\|J(v)\|/(Mm^2)\}\)，且分母保持原配分函数。Cameron–Martin 移位与 Dyson–Schatten 界不要求逐路径内部迹正性。与此同时，三维振子加正矩阵势 \(\kappa(|x|^2I-xx^{\mathsf T})\) 虽保持每个实方向的算符曲率下界，却在 \(\beta m>\log4\)、充分大有限 \(\kappa\) 时使真实热协方差超过该无源 Gaussian 界。见 [完整核查](../msg/operator-curvature-gibbs-review21.md)。反例来自跟随旋转核的动能，不适用于实际 BFSS 的可交换二次系数；正定 Hessian 全块条件与方向正性也已区分。未获得实际 singlet 热尾界。

[超荷平方耦合检验](../msg/supercharge-curvature-probe21.md)排除了一个无条件热曲率原则。保持完整物理空间的稳定族 \(T+M+gF+g^2V\)，其真实秩二完整 singlet 对数热迹满足 \(m^2f_2''(0)/\beta\sim-171/(\beta m)^2\) 当 \(\beta m\downarrow0\)，而在 \(\beta m\to\infty\) 时趋于 \(306/5\)。两端均保留所有 boson 占据和完整费米 singlet 模块；见 [逐式核查](../msg/supercharge-curvature-review21.md)。小固定 \(\beta m\) 下，整个正耦合轴上的凹性也与实际 Gaussian 压力下界矛盾，但没有证明其失效点在 \(g\le1\)。所以该检验不排除小质量物理区间或大秩专属的进一步比较，也没有提供秩极限。

[实际 Gibbs 四次势损失检验](../msg/quartic-loss-gibbs19.md)证明：固定正质量下，原完整 singlet 压力对损失比例 \(u\) 有与秩无关的 Lipschitz 界；但固定 \(u>0\) 后按规定先取秩再去质量，压力增量确为 \(u^2/m^2\) 量级。下界来自已有完整物理多块试探态，保留真实 Jacobian、轨道动能和费米 dressing；精确轴向四次势期望使人工负能井达到秩平方尺度。见 [完整独立复核](../msg/quartic-loss-gibbs-review19.md)。损失的基态临界尺度为 \(u\sim m\)：\(u=o(m)\) 时基态密度仍对所有秩一致趋零，\(u/m\to c>0\) 时平面基态上包络至多为 \(-8c^2/3\)。后者不是该尺度下的热压力差结论。完整残余 Gauss 比较仍保留所有带电子块，只能直接得到时间缩放的比较；未将它们替换为 singlet 子块。该结果允许修复固定质量的微小损失，却排除以固定损失比例穿过质量去除，未否定原题。

[普通热态成对振子检验](../msg/quantum-pair-probe20.md)完成一条独立的直接能量路线。物理成对湮灭算符及其伴随的能量—熵不等式，在保留并消去尚未控制的各自相互作用功后，精确变为涨落下界 \(x\ge\delta/(e^{\beta C/\delta}-1)\)。完整双交换子保留 Yukawa 项和加权动能；原 virial 恒等式已给出 \(C\ge m\delta\)。明确的标量可行性见证说明，这组约束与已知矩阶不能收紧现有能量区间。见 [完整核查](../msg/quantum-pair-review20.md)。该结论只针对所列标量矩松弛，不排除更多物理约束；因此本次有限检验收束，不展开一般数值层级。所查[平衡态算法定理](../msg/quantum-equilibrium-probe20.md)也缺少适用于 BFSS 的一致局部结构，并不提供本题的秩极限。

[连续子群参考态](../msg/regular-su2-reference21.md)给出实际热权重与相互作用的共同检验。辅助 boson 在同一占据数 \(Q=6J+6\) 上承载角动量至 \(J\) 的正则表示，完整辅助颜色 \(SU(2)\) 投影的缩放 Gram 恰为环境角动量截断的源压缩。真实乘积 Gibbs 态的缺陷为 \(O(n^2/J^2)\)，而归一化投影态的目标 Yukawa 期望为 \(\langle F_n\rangle/2+O(n^3/J)\)。所以 \(n\ll J\ll n^2\) 能以次广延辅助二次能去掉这个连续子群的热 Gram 缺陷，却仍保留相对于四个源副本的广延 Yukawa 缺失。见 [完整核查](../msg/regular-su2-reference-review21.md)。这里的态仅为子群 singlet，实际投影概率是 \(a_J/\mathcal D_J\)，不是趋于一；熵、四次势及随后完整 \(SU(2n)\) 投影尚未控制。

[辅助 boson 参考态](../msg/pauli-bosonic-frame20.md)已把 Pauli 约束的廉价修复写成具体映射：两个辅助振子量子承载全部四个离散字符，归一化子群投影在整个源空间上等距并保持量子相干。再作完整 singlet 投影后的全局极分解，仍精确传输动能与质量项之和，常数为 \(31m/2\)，除以 \(M^2=4n^2\) 后趋零；完整物理像也已证明非零。见 [逐式复核](../msg/pauli-bosonic-frame-review20.md)。随后完成的[残余规范约束检验](../msg/pauli-frame-stabilizer21.md)发现：这个固定实参考态还被旋转 \(-P_{23}\) 固定，它在源上实现为同时反转三个 Pauli 副本再交换其中两个。因此完整初始支撑上的三个 Yukawa 项之和仍为零，相对熵恒等式及广延下界重新成立，条件化常数改为 \(\log2\)；见 [独立复核](../msg/pauli-frame-stabilizer-review21.md)。改变参考态相位可以去掉这一特定对称性，所以该结果不否定一般辅助修复。完整相互作用仍可能补偿选择代价，尚无完整热压力结论。

[Pauli 极分解选择](../work/pauli-polar-selection.md)首次定量控制已有物理倍秩映射的源选择代价。辅助 boson 取真空时，两个离散目标规范约束强迫三个 Pauli 源副本的 Yukawa 压缩为零。对初始支撑上的任意有限能量态，真实乘积 Gibbs 参考有精确恒等式 \(D(\sigma\Vert\rho_H^{\otimes4})=D(\sigma\Vert\tau_\Pi)+3(\log Z_H-\log Z_B)+\log4\)，在已知小质量低温区间给出严格广延下界；加入全部辅助费米态仍成立。必要离散投影的实际存活概率至少为 \(1/4\)，但其条件 Gibbs 态上的交换子平方为 \(\Omega(n^4)\)，故常数存活概率并不代表小热扰动。见 [完整复核](../work/pauli-polar-selection-review.md)。目标端相互作用仍可能补偿这一代价；完整代价只在抹去相邻 boson 占据相干性的精确壳层上已证为正。这个障碍还依赖辅助 boson 真空：四个两量子辅助态的等叠加能使离散子群 Gram 恰为 \(I/4\)，只增加 \(2m\) 二次能量。因此下一步检验该廉价辅助改变后的完整规范投影，而不把真空版本的选择代价误作一般秩恢复不可能定理。

[一般非中央 curl 检验](../msg/zero-defect-curl-probe20.md)证明中间费米比较 \(\tfrac12\operatorname{Tr}|\mathscr D|\le\operatorname{Tr}\sqrt{K_0+DD^*}\)，允许正的第一差分与全部横向差分任意不对易。证明先对 \(\Gamma^1\) 作 pinching，再分别平均两个手征块，保留相同的交换子符号。两个明确的 \(2\times2\) 例子分别排除了更强的标量惯性行列式路线及直接丢去横向 curl 的迹范数路线；见 [解析复核](../msg/zero-defect-curl-review20.md)。它们没有否定原始零点能比较。有限数值搜索也未解决其符号，故停止扩大搜索；一般 boson 比较和真实移动 Hamiltonian 的热界仍未闭合。

[单本征值压缩检验](../msg/single-eigenvalue-probe20.md)给出保持完整 singlet 与熵的同秩局部酉传输。固定移动一个孤立的最大本征值时，Vandermonde 比值的调和性使标量 Jacobian 动能项精确抵消；剩余角向动能为正，不能因规范不变性而删去。原物理空间中的紧支撑相位态保持所有乘法项期望不变，却让这一动能代价无界增长，因此四次势下降不能作统一形式吸收。完整单色快模热参考在 boson 次数二已包含带电 adjoint 子块迹，也不能直接换成 singlet 子块配分函数。见 [完整复核](../msg/single-eigenvalue-probe20-review.md)。该有界检验没有改进真实 Gibbs 算符范数尾界；它区分了尚需的热角向应力估计与已经排除的逐态吸收做法。

[秩二扭曲热迹正性](../work/twisted-character-positivity.md)证明：对每个固定 \(\beta>0\)，存在有限阈值 \(M_\beta\)，使实际标量调节 Hamiltonian 的完整普通环境热迹 \(\operatorname{Tr}(U(g)e^{-\beta H_{2,m}})\) 在 \(m\ge M_\beta\) 时对所有 \(g\in SU(2)\) 严格为正。因此带电 multiplicity 热迹满足 \(Z_j/(2j+1)\le Z_{\rm singlet}\)。在自由费米特征标的零点，除去精确 oscillator 热迹后的首项为 \(771008958720\,\beta^8m^{-16}\)，余项为 \(O_\beta(m^{-18})\)。证明使用 Clifford 次数消失与对扭角一致的 Gaussian 积分 Dyson 界，不要求逐路径费米权重正性。另一个独立整数证书证明完整首阶有效费米特征标 \(\operatorname{Tr}(U(g)e^{aC})\) 对全部 \(a>0\) 为正，其中 \(C=720-6\mathbf J^2-8\mathbf K^2\)。见 [完整复核及计算记录](../work/twisted-character-positivity-review.md)。该结果排除了秩二大质量的负特征标机制；阈值未对秩或温度一致，也没有得到题面小质量区间的比较。此特例分支到此收束，主要投入回到物理秩映射的实际相互作用与 Gibbs 权重代价。

[非局部 singlet 投影](../work/nonlocal-singlet-projection.md)构造了具体的物理秩映射：将 \(k^2\) 个秩 \(n\) singlet 源嵌入完整秩 \(M=kn\) 颜色空间，作目标 singlet 投影，再取其极分解。映射在初始支撑上等距，精确传输动能与规定标量质量项之和，仅增加 \(9m(k^2-1)/2\) 的辅助真空能；除以 \(M^2\) 后为一致的 \(O(m/n^2)\)。它也能恢复完整目标 Yukawa 三次方向，因此先前保持精确源边缘分布的衰减结论不排除这个映射。实际两态压缩的收益却只有 \(O(M)\)，熵至多 \(\log2\)，尚无压力密度收益。对有限占据窗口内的真实源 Gibbs 压缩态，完整自由熵恒等式保留投影相对熵与极分解后相互作用差的合计代价；这一代价未控制，源核的存活概率本身也不足以控制它。见 [完整复核](../work/nonlocal-singlet-projection-review.md)。后续检验转向 \(M^2\) 级占据数的像空间及相互作用，不再扩大固定低次数的测试。

[极分解像空间检验](../work/polar-image.md)在真正大占据数下证明该映射既遗漏指数多个目标 singlet，也保留指数多个 singlet。半费米填充、任意固定正 boson 占据密度下，遗漏目标空间维数至少为 \(\exp\{\kappa M^2-O(M\log M)\}\)，其中 \(\kappa=6\log2-\log7-3/2>0\)。另一方面，混合 boson–fermion 迹不变量的精确提升证明：只激发单位颜色通道的一个源副本时，投影在每个次数上均单射，从而固定 \(k\) 时像空间至少有 \(\exp\{\kappa M^2/k^2-O(n\log n)\}\) 个态。见 [完整复核](../work/polar-image-review.md)。遗漏定理来自辅助费米真空；加入全部辅助费米态的对数容量除以 \(M^2\) 只有 \(8\log2(1-k^{-2})/n^2\)。因此既不能用该目标核否定压力恢复，也不能把单副本注入当成全部 \(k^2\) 副本的熵放大；实际 Gibbs 权重和传输相互作用仍未控制。

[标量–BMN 压力桥梁](../work/scalar-bmn-pressure-bridge.md)给出同温度、完整普通 singlet 热迹的严格比较

\[
p_{N,m}(\beta)\le b_N(\beta,\sqrt{18}\,m).
\]

证明利用 Spin(9) 平均：BMN 的 Myers 项及费米质量项平均为零，非各向同性质量平均恰为标量质量。反向比较由超荷三角不等式给出，误差只含完整 BMN Gibbs 能量及标量质量能 \(R_N=\mu^2\langle W\rangle_B/N^2\)。若完整 BMN 压力具有所需的有限秩极限与去质量极限，且 \(\lim_{\mu\downarrow0}\limsup_NR_N=0\)，则标量压力的嵌套上下极限相等；在极限压力可微处，能量上下极限也相等。这没有证明任何固定标量质量下的内层秩极限。见 [完整复核](../work/scalar-bmn-pressure-bridge-review.md)。所查原始 BMN 谱定理的常数随秩发散，扰动谱只覆盖大质量区间，引力热力学只计算指定相；不可把它们代入完整热迹的上界。不可约模糊球还排除了以秩平方加性误差修复原点全局二次势比较的做法。桥梁成立，但其 BMN 热假设及原题低温系数仍未证明，因此不据此整体切换主线。

[物理 singlet 秩连续性](../work/singlet-rank-continuity.md)给出真实完整 Gibbs 压力的直接前向比较。固定 \(m>0\) 和紧正逆温度区间，令 \(p_n=n^{-2}\log Z^s_{n,m}\)，则

\[
(p_n-p_{n+q})_+
\le C_{m,I}(q/n)^{1/7}
+\frac{\log(256n/q)}{(n+q)^2},
\qquad 1\le9q\le n.
\]

证明将已有物理恢复用于实际 singlet 源，使用平凡屏蔽表示而保留原角块全部费米子；以真实 Gibbs 的独立动能、势能和半径矩估计消去径向截断常数。每个试探态仍在有限支撑的物理形式域内，最后只在标量变分不等式中去除截断。见 [完整复核](../work/singlet-rank-continuity-review.md)。这证明相对秩增量趋零时的单侧连续性，并允许把 cofinal 秩放大任务缩至整数倍目标；固定倍数放大的可累积误差仍未控制，故尚无完整秩极限。

[谱秩压缩](../work/spectral-rank-compression.md)把整个实际低能谱子空间等距嵌入秩一致的有限 oscillator 窗口，保持其维数和任意源态熵，并控制能量增加。其有限 Gram 证书保留归一化平均能量 \(r^{-1}\operatorname{Tr}(G^{-1}D)\)，给出一个尚未实现的物理放大目标；见 [复核](../work/spectral-rank-compression-review.md)。同时，[完整截断范数](../work/extensive-cutoff-norm.md)在真正 singlet 态上证明固定 \(K>0\) 的窗口 \(Q_N\le KN^2\) 仍有 \(\|H_{N,m}^{(K)}\|\ge K^2N^3/16\)，排除将整个压缩 Hamiltonian 直接视作一致有界平均场密度的做法；见 [复核](../work/extensive-cutoff-norm-review.md)。这个高能试探态不反驳已得压力逼近，也不说明其 Gibbs 权重显著。

[平衡势能 pin](../work/balanced-potential-pin.md)用固定分拆权重和实际测量标签决定的偏移，把势能 pin 加入完整 canonical 角块参考。已有 \(O_k(N^3)\) Haar 方差已足够：真实分拆代价为 \(O_k(\sqrt N)\)，参考的完整相对熵、源变化及角块修正除以秩平方后仍为可求和的 \(O_k(N^{-3/2})\)。偏移不随源改变；平方先在环境空间形成，再限制于完整物理空间，保留角块方差。新增角块势能平方需要更大的形式域，原态八阶半径矩和真实标签矩保证所有试探及热对数可积。见 [完整复核](../work/balanced-potential-pin-review.md)。因此势能 pin 传输这一步不再依赖未证的更强力矩界；但互补平方仍含混合相互作用，真实边界模项、带电热迹、carrier 与完整一阶缺陷的组合仍需控制。零源下完整三重 pin 的修正也是 \(O_k(N^{-3/2})\)，不能沿用旧 Gram–Yukawa-only 的 \(O_k(N^{-2})\) 界。

[物理超荷能量传递](../work/physical-supercharge-transfer.md)证明真实 Gibbs 态中三次费米流的单侧下界。使用全部 81 个物理乘子 \(Y_{IJ}=x_J^a\partial_{Ia}F\)，普通热谱的双交换子正性与完整 Gauss 约束给出 \(\langle\mathcal C_G\rangle\ge-\eta\langle|\nabla V|^2\rangle-C_{\eta,m,I}N^3\)。这消除了一个独立的交叉项假设，并把力平方目标归结为原超荷的六阶能量传递矩 \(\mathcal P_6=O(N^2)\)；目前只证明零、二、四阶矩为 \(O(N^2)\)，六阶仍未控制。见 [完整复核](../work/physical-supercharge-transfer-review.md)。一个[实际普通 Gibbs 玩具模型](../msg/gibbs-transfer-diagnostic19.md)说明这些抽象低阶矩与质量交换子关系本身不足以控制六阶矩；它缺少 BFSS 的颜色及完整超荷结构，不是题面的反例。此分支没有得到更强力矩指数或任一所求极限。

[完整慢块电荷估计](../work/complete-block-slow-charge.md)在真实固定 Gram cap 上证明带轴向半径权重的指数表示界，并将其与系数为一、保留完整相互作用及费米子空间的慢块 Gibbs 算符配对。若 \(\rho=|B_1|\)、\(\mathcal D_s\) 是残余表示最高权的半个一范数，则实际投影快权重满足

\[
Q_\beta\le\mathfrak C_{\beta,s}e^{-s\mathcal D_s}
\exp\{\beta E_0(B)+2\beta\eta(s)N\tau^2\rho^2\},
\qquad
\eta(s)=2(\cosh s-1)+2(\cosh2s-1).
\]

证明先作匹配共轭表示的正压缩，再使用快势能在表示次数上的宽度二与加权 Trotter 公式；没有假设冻结快振子单独对称。在原质量 \(m>0\) 下，任取 \(0<\varepsilon<1\)、\(\omega=m\sqrt{1-\varepsilon}\)，条件 \(2\beta\eta(s)\tau^2<\omega\tanh(\beta\omega/2)\) 保证完整慢块加权电荷矩有限，并有与秩无关的正 \(s\) 选择。绝对尾界的前因子对数为 \(O(N^2)\)；归一化界保留同一个真实慢块配分函数，另有直接使用其 Gibbs 半径尾概率的界。见 [完整复核](../work/complete-block-slow-charge-review.md)。这不推出典型电荷规模、统一低质量控制或全空间定位递推，也不与无半径权重的固定-cap 不可能定理冲突。

[实际 Gibbs 介观恢复](../work/gibbs-mesoscopic-recovery.md)现已将完整物理恢复用于题面的真实热态，保留所有角块电荷。固定 \(m>0\) 和紧正逆温度区间，令 \(n=N-k\)、\(k=o(n^{1/4})\)、\(q=\lceil\sqrt n\rceil\)、\(M=n+q\)，并记 \(\theta_N=((1+k)^4/n)^{1/14}\)。存在同一个完整 \(SU(M)\)-singlet 态 \(\sigma\)，满足

\[
\operatorname{Tr}\sigma H_{M,m}
\le\operatorname{Tr}\rho_NH_{N,m}+C_{m,I}n^2\theta_N,
\qquad
S(\sigma)\ge S(\rho_N)-C_{m,I}kn,
\qquad
p_{M,m}(\beta)\ge p_{N,m}(\beta)-C_{m,I}\theta_N.
\]

这里 \(\rho_N\) 是完整 singlet Gibbs 态，\(p_{r,m}=r^{-2}\log Z^s_{r,m}\)。一色删除时压力误差为 \(O(n^{-1/14})\)，熵损失为 \(O(n)\)。证明先对实际 Gibbs 态作指数小误差的径向 IMS 定位，再利用真实边界表示的形状、Casimir 矩和次数矩，逐电荷构造并混合物理 singlet 分支。见 [完整独立复核](../work/gibbs-mesoscopic-recovery-review.md)。能量界针对变分态 \(\sigma\)，不是两个秩的 Gibbs 能量比较。输出秩 \(M>N\)；该单向局部比较尚不能控制多步累积误差或证明完整秩唯一性，所有常数仍依赖固定正质量。

其核心 [矩控制恢复定理](../work/moment-screen-recovery.md)取消硬 Casimir 截断。对满足明确表示形状、径向和能量条件的任意不变角块态，令

\[
\mathfrak B=1+\frac{\mathbb E L}{n}
+\frac{\mathbb E C_\lambda}{nq^2}
+\frac{\mathbb E L^2}{n^2q},
\qquad z=\frac qn\mathfrak B^2\le1.
\]

则同一完整 singlet 态的能量增加至多为 \(Cn^2z^{1/7}\)，熵损失至多为 \(H(p_\lambda)+\mathbb E\log d_\lambda+\log(256n/q)\)。每个电荷采用在角块位置上恒定的完整法向 Gaussian 频率与各自的算符 Gram 归一化；可数混合只需第一 Casimir 矩和第二次数矩。原角块费米子、完整轨道作用及所有相互作用均保留，条件分支的能量在平均后才使用统一界。见 [全部二十三式复核](../work/moment-screen-recovery-review.md)。实际 Gibbs 输入满足 \(\mathfrak B\le C_{m,I}(1+k+kn/q^2+k^2/q)\)，电荷 Shannon 熵与表示熵之和由 \(O(kn)\) 的真实边界熵控制，故得到上述无需电荷条件化的结论。

[介观带电恢复定理](../work/mesoscopic-normal-recovery.md)现已在同一个实际状态上闭合完整 \(SU(n+q)\) singlet 构造、法向支撑、全部动能、四次势、质量项和 Yukawa 项。固定 \(A_0,K,E_0,m>0\)，若 \(9q\le n\)、\(q^2\le A_0n\)，且 \(SU(n)\)-不变角块态 \(\rho\) 满足 \(R_A^2\le Kn\)、\(C_2\le32nq^2\)、有限熵及 \(\operatorname{Tr}\rho H_{n,m}\le E_0n^2\)，则存在完整物理 singlet 态 \(\sigma\)，使

\[
\operatorname{Tr}\sigma H_{n+q,m}
\le\operatorname{Tr}\rho H_{n,m}+O_{A_0,m,K,E_0}(n^{2-1/32}),
\qquad
S(\sigma)\ge S(\rho)-O_{A_0}(n\log n).
\]

输入可带非零颜色电荷；这里输入 \(H_{n,m}\) 是保留全部角块费米子的环境空间二次型，输出使用题面完整 singlet 限制，所有耦合和调节项均保持原约定。证明使用[共同 Gaussian 与完整法向截断](../work/mesoscopic-screen-cutoff.md)，对每个 flavor 分支分别作整个屏蔽空间的 Gram 归一化；[角块导数](../work/mesoscopic-corner-derivative.md)、[完整轨道与几何动能](../work/mesoscopic-orbit-kinetic.md)及[全部乘法项](../work/mesoscopic-screen-potential.md)都控制这一归一化状态。原角块费米子作为外部因子保持恒等作用，完整费米子轨道 Casimir 由算符界控制，裸输入动能系数可趋一。见 [独立装配复核](../work/mesoscopic-normal-recovery-review.md)。这项较早定理保留硬电荷输入条件，实际 Gibbs 应用由前述矩控制版本完成；本定理只覆盖 \(q=O(\sqrt n)\)，不覆盖固定正 \(q/n\)，也不证明完整秩序列唯一性、去质量极限或低温幂次。

[增长秩恢复定理](../work/growing-rank-recovery.md)保留同样的径向、能量和硬 Casimir 输入条件，将上述共同状态的估计推广到不预设 \(q^2/n\) 上界的情形。令 \(z=(q/n)(1+q^2/n)^2\)。在 \(9q\le n\)、\(0<z\le1\) 上，能量误差至多为 \(C_{m,K,E_0}n^2z^{1/7}\)，熵损失至多为 \(64q^2\log n+\log(256n/q)\)。因此 \(q=o(n^{3/5})\) 时二者均为 \(o(n^2)\)。见 [全部二十三式复核](../work/growing-rank-recovery-review.md)。证明逐项保留增长频率、整个次数带、非交换 Gram 导数和完整轨道项；没有把旧定理的常数直接允许随秩增长。这个范围是充分结论，不是端点不可能性定理，也尚未自动给出实际 Gibbs 输入或完整秩序列极限。

[实际删秩电荷形状](../work/deleted-corner-charge-shape.md)另给出不依赖 Casimir 截断的表示信息。删除 \(k\) 个颜色后，在 \(9k<n=N-k\) 时，每个实际角块最高权都满足 \(\lambda_{9k+1}\le8k\)、\(-\lambda_{n-9k}\le8k\)。取 \(q\ge\lceil9k/4\rceil\)，原有跨块 boson 和 fermion 就能承载其共轭表示，且所选 boson 次数逐扇区满足 \(L_q(\lambda)\le Q_{AB}\le Q_B\)。因此实际 Gibbs 分布有 \(\mathbb E L_q=O_{m,I}(kN)\)、\(\mathbb E L_q^2=O_{m,I}(k^2N^2)\)，这些矩也传到实际径向 IMS 态。见 [独立复核](../work/deleted-corner-charge-shape-review.md)。证明包括所有非 Cartan 张量分量；完整 singlet 的连续相对中心约束保证最高权严格零和，不能只用离散中心中性替代。这里的表示支撑和次数矩现已与前述矩控制恢复组合，闭合指定介观范围内的实际 Gibbs 物理恢复。

[固定质量径向核心定理](../work/radial-core-reduction.md)把**每个固定正质量下的完整 singlet Gibbs 态**限制到实际 Dirichlet 球 \(R^2<2KN\)。对任意紧正逆温度区间和预先指定的 \(\gamma>0\)，可选一个与秩、区间内温度无关的 \(K\)，使

\[
0\le\log(Z/Z_{\rm core})=O(N^2e^{-\gamma N^2}),\qquad
\|\rho-\rho_{\rm core}\|_1+
|E_{N,m}-E^{\rm core}_{N,m}|=O(Ne^{-\gamma N^2/2}).
\]

这里核心 Gibbs 态按零延拓嵌入完整 singlet 空间。证明先用矩阵热核范数控制得到实际位置的 Gaussian 尾界，再把 IMS 误差的支撑也限制到该尾部，利用熵定位得到指数小迹比。相对熵给出态距离；全系统能量方差与凸性割线单独给出能量比较，未对误差形式求导。见 [独立复核](../work/radial-core-review.md)。完整与核心的秩压力、能量上、下极限因此分别相同，但核心的秩唯一性尚未证明，且 \(K\) 未对去质量一致。该尾界还将固定质量下 \(r_*=o(N)\) 的正则小锥概率加强为快于任意 \(e^{-aN^2}\) 衰减；它不要求此前费米子行和条件。

[实际 Gibbs 块不可约性](../work/gibbs-block-irreducibility.md)还排除了所有宏观近约化子空间。固定 \(m>0\)、紧正逆温度区间、\(0<\eta<1/2\) 及 \(\gamma>0\) 后，可选与秩无关的 \(K,\varepsilon>0\)，使实际位置概率满足

\[
\Pr\!\left\{R^2>KN\ \text{或}\quad
\exists P:\eta N\le\operatorname{rank}P\le(1-\eta)N,\
\sum_I\|[P,X_I]\|_{\rm HS}^2\le\varepsilon^2N\right\}
\le2e^{-\gamma N^2}.
\]

这里允许所有色投影 \(P\)，包括依赖构型的投影，无需分块间距或法向管假设。Gaussian 热核控制与 Stiefel 算符范数网直接给出该界。谱投影 coarea 恒等式进一步证明：低轨道惯性生成元的主体本征值区间必须窄；在 \(\mathcal L_X=\sum_I[X_I,[X_I,\cdot]]\) 的伴随谱中，趋零本征值的实际 Gibbs 平均比例在先秩后阈值的上极限中趋零。见 [独立复核](../work/gibbs-block-irreducibility-review.md)。小秩尖峰仍可能存在，不同软生成元的例外子空间也未统一；该结果没有给出最小本征值下界、质量一致尺度或秩恢复定理。

[Gibbs 扩展子分离](../work/gibbs-expander-separation.md)把上述投影不可约性转化为新的实际跨块轨道间距。存在每个充分大秩 \(q\) 的有界、无迹 Hermitian 九元组 \(B^{(q)}\)，其伴随交换子平方在无迹方向至少为 \(2\)。若 \(q/n\) 位于固定的正区间内且不超过 \(1/2\)，则对实际秩 \(n\) Gibbs 构型 \(A\)，以至少 \(1-2e^{-\gamma n^2}\) 的概率，

\[
\sum_I\|A_IZ-ZB_I^{(q)}\|_{\rm HS}^2
\ge c\|Z\|_{\rm HS}^2
\quad\text{对所有 }Z\in M_{n,q}(\mathbb C),
\]

其中 \(c>0\) 与秩无关，但依赖固定质量、温度区间和块比例。证明先在矩形奇异值坐标中控制 \(|Z|\)、\(|Z^*|\) 的交换子，再以谱投影 coarea 找出秩介于 \(q/2\) 和 \(q\) 的低泄漏投影；这与已证明的实际 Gibbs 不可约性矛盾。所需有界九元组来自原始随机酉扩展子定理。Gaussian 控制在边缘化后仍成立，因此结论也适用于实际大秩 Gibbs 态的带电角块，见 [独立复核](../work/gibbs-expander-separation-review.md)。它控制的是块间 gauge 轨道 Gram 算符，不是势能 Hessian；常数在新增比例趋零时可能迅速退化，尚不提供物理 singlet 恢复的统一能量代价。

[平移扩展子间距定理](../work/translated-expander-gap.md)进一步取消了该分离问题的概率假设。给定伴随间距为 \(g>0\) 的秩 \(q\) 元组 \(B\) 与 \(q\le n\)，可预先选取 \(J\le256n/q\) 个有界三维中心平移 \(b_j\)，使对**任意** Hermitian 内部元组 \(A\)，至少一个平移满足

\[
\sum_I\|A_IZ-Z(B_I+b_{j,I})\|_{\rm HS}^2
\ge2^{-20}g(q/n)\|Z\|_{\rm HS}^2
\quad\text{对所有 }Z.
\]

证明将近交织矩阵的奇异值截断到 \(2/\sqrt q\)；自伴块矩阵的 Lipschitz 函数演算保证缺陷不增。不同平移间的重叠由精确交织恒等式控制，三维网格的逆距离平方行和与正 frame 算子的秩计数给出矛盾。缩放 \(B,b_j\) 后，间距平方按缩放量平方增长。平移选择还可用 gauge 不变的 Lipschitz IMS 分解实现：若保证的最小奇异值为 \(r\)，环境动能系数为 \(1/(2M)\)，总定位误差至多 \(2J/(Mr^2)\)，标签熵至多 \(\log J\)，平均 Casimir 代价精确保留。见 [独立复核](../work/translated-expander-gap-review.md)。该结果无需内部幅度、径向或 Gibbs 假设，但本身不提供全局法向坐标或完整 \(SU(M)\) 恢复的动能上界。

[固定 spectator 全局法向管](../work/fixed-spectator-tube.md)与新的 [改进管宽定理](../work/fixed-spectator-reach.md)补齐一个几何步骤。固定不可约新增块 \(B\)，允许角块 \(A\) 任意变化，令 \(\mathcal C_B=\{U(A\oplus B)U^*\}\)。当 \(B\) 伴随间距为 \(g>0\)、\(A\) 与 \(B\) 的矩形间距为 \(c>0\) 时，对每个法向 \(Y\) 及**任意**竞争基点 \(D'\in\mathcal C_B\)，

\[
\|D+Y-D'\|^2
\ge\|Y\|^2+
\left(1-\frac{24a(Y)}{\sqrt{\min(c,g)}}\right)\|D-D'\|^2.
\]

这里 \(a(Y)=\max_I\|Y_I\|_{\rm op}\)，没有角块幅度或 spectator 范数假设。新证明只保留弦的 spectator 列：法向条件精确消去线性项，剩余项由两个轨道间距控制。在 \(a(Y)<\sqrt{\min(c,g)}/48\) 上得到全局单射光滑法向坐标及二 Lipschitz 最近点投影。精确密度仍包含基流形因子 \(\det_{\mathbb C}(\mathcal L_{A,B}^*\mathcal L_{A,B})\) 和法向 Jacobian \(\det(1-S_Y)\)，从正确等变法向截面给出完整 singlet Hilbert 空间的等距映射，见 [原几何复核](../work/fixed-spectator-tube-review.md)与[新管宽复核](../work/fixed-spectator-reach-review.md)。对缩放平移扩展子，保证的管宽改善为 \(\Lambda\sqrt{q/n}\) 的常数倍；直接振子尺度代价 \(\Lambda^{-2}\) 与新增块四次势尺度 \((q/n)\Lambda^4\) 现可同时趋零。跨块法向仍只有 \(8nq\) 个复方向，完整带电法向态及其物理能量比较尚未由此得到。

已把**原完整热态的固定质量秩极限问题严格化归到一个明确谷区**。令 \(d=N^2-1\)、\(R^2=\sum_I\operatorname{Tr}X_I^2\)，取质量与温度无关的区域

\[
\mathcal V_N=\left\{V(X)<16\sqrt{32Nd}\sqrt{R^2+N}\right\}.
\]

对充分低的固定正温度和相应充分小的固定正质量，完整热迹与该区域的 singlet Dirichlet 热迹满足

\[
0\le\log\frac{Z_{N,m}}{Z^{{\rm v},D}_{N,m}}=O_{\beta,m}(N^{-1}),
\qquad
|E_{N,m}-E^{{\rm v},D}_{N,m}|=O_{\beta,m}(N^{-1}),
\qquad
\Pr_{\rho_{N,m}}(X\notin\mathcal V_N)=O_{\beta,m}(N^{-1}).
\]

全空间 IMS 分解的另一区域已有与质量无关的热迹上界。按秩调整定位误差所占的质量势份额，再用凸性控制温度偏移，得到同质量的迹比；正的 Dirichlet 谱计数差控制实际能量差，无需假定极限压力可微。因此完整与谷区的压力／能量秩上、下极限分别相同，一方完整序列收敛当且仅当另一方收敛。见 [全局谷区定理](../work/cluster-global-control.md)和[独立复核](../work/cluster-global-review.md)。谷区自身的秩极限及去质量上界仍未证明，常数也未对质量一致。这一结果没有建立题面所需的完整热极限。

[对数阈值定位](../work/logarithmic-valley-localization.md)另构造了无需消耗质量势的全局分区。记 \(u=V/(\sqrt{32N(N^2-1)}\sqrt{R^2+N})\)、\(y=\log(\sqrt{R^2+N}/\sqrt N)\)，阈值随 \(y/\log(8N(N^2-1))\) 增长。其完整 IMS 乘子在原物理闭二次型上满足

\[
W_N^{\log}\le\varepsilon_N H_{N,m}+C_N,
\qquad
\varepsilon_N=\frac{2}{8N(N^2-1)-1},
\qquad C_N=O(N^{-2}),\qquad m\ge0.
\]

这是对质量一致的全局形式界。辅助径向层只用于证明；最终只有谷区和体区两个标签。令 \(\beta_N=\beta/(1+\varepsilon_N)\)，得到同质量的真实 Dirichlet 热迹比较

\[
Z_{N,m}(\beta)
\le e^{\beta C_N/(1+\varepsilon_N)}
\left[Z_{N,m}^{\mathrm v,\log,D}(\beta_N)+B_N(\beta_N)\right],
\]

其中 \(B_N\) 是已有的质量一致 bosonic 体区上界。新的谷区仍满足归一化交换子平方和为 \(O((1+\log L)L^{-3})\)，\(L=R/\sqrt N\ge1\)。见 [二十八式独立复核](../work/logarithmic-valley-localization-review.md)。该定理没有控制谷区内部热迹，也不能仅凭 \(\beta_N\to\beta\) 推出质量一致的同温度比较；零质量陈述允许无穷热迹。

[固定阈值 IMS 障碍](../work/valley-ims-form-obstruction.md)说明为什么需要新分区：旧固定阈值的乘子在实际光滑 singlet 试探族上随逃逸半径线性增长，而原无质量能量保持有界，故不存在有限常数给出质量一致的 \(W_N\le\varepsilon H_{N,m}+C\)。在充分大固定秩的两个局部区域的形式中同时减去旧乘子，也会使谷区形式在零质量下无下界，且其正质量谱底至多为 \(K_N-c_N/m^2\)。见 [十八式复核](../work/valley-ims-form-obstruction-review.md)。这些结论针对旧分区及该减法；原 Hamiltonian 的非负性、固定正质量谷区等价和新的对数定位均不受影响。

[谱 coarea 分裂](../work/spectral-coarea-split.md)给出了适用于整个对数谷区的点态几何信息。若 \(R^2\ge N\)，令 \(\tau_N(R)\) 为该谷区的精确对数阈值，则某个最大 Hilbert–Schmidt 范数坐标存在谱投影 \(P\)，同时满足

\[
\text{分裂谱隙}\ge\Delta\ge\sqrt{\frac23}\frac{R}{\sqrt{N(N^2-1)}},
\qquad
2\sum_I\|PX_I(1-P)\|_{\rm HS}^2
\le48\sqrt6\,\tau_N(R)\frac{k(N-k)}{N\Delta},
\quad k=\operatorname{rank}P.
\]

横向总平方半径的上界是相应振子真空总平方宽度的明确倍数，精确保留阈值因子；压缩与有限树求和另有无深度因子的界。见 [二十八式复核](../work/spectral-coarea-split-review.md)。这仍是 Hilbert–Schmidt 总量，不能直接给出局部热定理所需的算符范数管宽。一族已在原固定阈值谷区内的余弦对角矩阵与路径矩阵，证明该坐标的每个合格谱切割都可违反任何固定管宽常数；它没有排除其他分块坐标。谱选择的平滑定位、真实法向条件和终端热迹仍未由此控制。

[有序谱隙惯性逆](../work/ordered-gap-inertia-inverse.md)则无需内部幅度上界：若两个块在一个空间方向的谱区间有序分离至少 \(r\)，令 \(D_IZ=A_IZ-ZB_I\)、\(G=\sum_ID_I^2\)，则 \(\|(G+z)^{-1}\|_{\rm cb}\le(r^2+\operatorname{Re}z)^{-1}\)、\(\|G^{-\alpha}\|_{\rm cb}\le r^{-2\alpha}\) 及 \(\|e^{-tG}\|_{\rm cb}\le e^{-tr^2}\)。这里 \(\operatorname{Re}z\ge0\)、\(\alpha,t\ge0\)；这些是矩形算符范数及全部矩阵放大上的尖锐界。反对易恒等式还直接给出完整快 fermion Dirac 谱隙 \(|\sum_I\Gamma^I\otimes D_I|\ge r\)，无须内部交换子上界，见 [独立复核](../work/ordered-gap-inertia-inverse-review.md)。惯性逆和 Dirac 谱隙本身仍不控制混合法向投影、移动度量或宽内部块的热迹。

[有序斜切片动能](../work/ordered-oblique-block-kinetic.md)现给出这个宽块区域的精确坐标：取 \(Y_1=0\)，由 \(X_1\) 的唯一有序谱投影选块，无须限制其余内部或横向幅度。记 \(L_IK=[K,B_I]\)、\(A=L_1^*L_1\)、\(D=(L_2,\ldots,L_9)\)、\((C_YK)_j=[K,Y_j]\)。切片密度为 \(\mathfrak p(B_1)^2\)，其中 \(\mathfrak p\) 是全部跨块谱差的乘积，且对完整块坐标 Laplacian 调和。乘以 \(\mathfrak p\) 消去密度后，真实动能形式精确成为

\[
\frac1{2N}\int\!\left[
\|P_Bf\|^2+\|P_Yf\|^2+
\left\|A^{-1/2}
(\boldsymbol\ell f-C_Y^*P_Bf-D^*P_Yf)\right\|^2
\right]\,dB\,dY.
\]

该恒等式保留任意外部表示、全部费米子及原正质量势，适用于任意不变开集的 Dirichlet 闭形式。对交换背景的系数冻结模型，完成角动量平方后，所有根的八个复横向频率仍为完整根长，故快 boson 与 fermion 零点能精确抵消。真实移动算符还含 \(C_Y^*P_B\)；湮灭算符恒等式将其交叉项化为明确的二次标量散度。见 [二十九式复核](../work/ordered-oblique-block-kinetic-review.md)。该散度和非交换非线性项已有下述部分控制，但一般宽块热迹比较仍未完成。

[完整轴向超荷](../work/ordered-axial-supercharge.md)进一步给出实际一阶算符：缺少的 \(X_1\) cross 动量精确变成 \(L_1^{-*}(\ell-C_Y^*P_B-D^*P_Y)\)。密度变换的漂移与 fermion 电荷交换子抵消，留下 Hermitian 三次 fermion 项；全部超荷的平方和仍是原 Hamiltonian。若只保留平坦坐标导数，则平方相对于原平坦动能加完整势和 Yukawa 项，少了 \(F_{\rm f}(B_\perp)/8+F_Y/16\)，不能将其识别为标准子块与快模之和。见 [二十七式及闭包复核](../work/ordered-axial-supercharge-review.md)。完整公式保留移动导数和有限外部表示，但尚未提供这些项的秩一致估计或新的热迹比较。

[有序标量分块能量](../work/ordered-scalar-block-energy.md)对任意内部幅度严格控制完整费米最低能：若 \(y^2=\sum_I\|Y_I\|_{\rm HS}^2\)，则 \(0\le\epsilon_{\rm f}(B)+\epsilon_{\rm s}(B)-\epsilon_F(B+Y)\le8Ny^2/r\)。精确势为 \(V_{\rm lin}+N\|\mathcal F_B+\mathcal Q_Y\|^2/2\)，而纯交叉势满足尖锐界 \(V_Y\le Ny^4/4\)。因此在 \(y^2\le\rho^2=Cpq/(Nr)\) 上，费米余项至多为 \(8Cpq/r^2\)，内部势可保留为 \((\sqrt{V_{\rm int}}-\sqrt N\rho^2/2)_+^2\)。这已给出保留全部混合动能的真实标量紧核心形式比较，见 [三十三式复核](../work/ordered-scalar-block-energy-review.md)。把曲率再换成标量余项仍会在宏观两块时产生 \(O(N^3/r^2)\) 代价，未得到所需广延上界。

[移动散度检验](../work/ordered-oblique-divergence-diagnostic.md)完整计算了 \(p=2,q=1\) 交换背景在非交换方向上的导数：一个内部幅度 \(R\) 会产生 \(-R/(2r^2)\) 级的负二次系数，但固定物理横向球上的各向异性不确定性可补偿该增长。在 \(\rho^2=2C/(3r)\)、\(r^3\ge C/12\) 下，所有冻结 Dirichlet 态满足

\[
H_{\rm exc}+V_{\rm move}
\ge\left(1-\frac{C}{24r^3}\right)H_{\rm exc}
-\frac{32C^2/3+C}{r^2}.
\]

由此得到该族的幅度一致冻结标量热迹上界；见 [二十式复核](../work/ordered-oblique-divergence-diagnostic-review.md)和 [可复现矩阵检查](../work/ordered-oblique-divergence-check.py)。无限制 Gaussian 检验不留在该球内，且大 \(R/r\) 时所选坐标并非最大坐标，故未成为 coarea 热反例。正面的球内界也尚未控制一般秩、实际含 \(P_B\) 的移动导数或递归子块热迹。

[中央谱隙快模热界](../work/central-gap-curl-heat.md)在 \(D_1=rI\)、其余八个 Hermitian 差分算子任意非交换时，已证明正线性交换子振子的零点能覆盖精确快 fermion 最低能。记 \(D=(D_2,\ldots,D_9)^{\mathsf T}\)、\(S=\sum_ID_I^2\)、\((K_0)_{ij}=\delta_{ij}S-D_jD_i\)、\(G=I+r^{-2}DD^*\)。八维实 Clifford 平均和一个迹伸缩不等式给出

\[
\frac12\operatorname{Tr}\left|\sum_I\Gamma^I\otimes D_I\right|
\le\operatorname{Tr}\sqrt{K_0+DD^*}
\le\operatorname{Tr}\sqrt{G^{1/2}K_0G^{1/2}}.
\]

所有 boson 与 fermion 激发频率均至少为 \(r\)，故冻结标量热迹至多为 \((1-e^{-\beta r})^{-16pq}\)；保留完整快 Fock 空间及任意有限外部电荷时，热迹至多为 \(\dim\mathcal A\,\coth(\beta r/2)^{16pq}\)，无外部 Casimir 或幅度代价。独立复核见 [完整证明审查](../work/central-gap-curl-heat-review.md)。这一步使用正线性交换子平方，尚未加入实际势中的有符号内部曲率配对，也未加入含 \(P_B\) 的移动动能。非中央第一差分与任意横向不对易并存的一般抵消、完整子块热比较和全局覆盖仍未解决。

[非中央谱隙与交换横向快模](../work/noncentral-commuting-curl-heat.md)证明了互补情形：允许 \(e=D_1\ge rI\) 任意非中央，要求八个横向差分算子彼此对易，但不要求 \([e,D_j]=0\)。令 \(G=I+De^{-2}D^*\)，正线性交换子矩阵满足 \(K_0=I_8\otimes S-DD^*\)。一个保单位、保迹的正平均给出对每个 \(z>0\) 的行列式比较，积分后得到更强的标量惯性界

\[
\det\!\left(zI+G^{1/2}K_0G^{1/2}\right)\ge\det(zI+S)^8,
\qquad
E_{\rm B}\ge8\operatorname{Tr}\sqrt S
\ge\frac12\operatorname{Tr}\left|\sum_I\Gamma^I\otimes D_I\right|.
\]

完整 boson、fermion 谱隙仍至少为 \(r\)，且保留任意有限电荷后的冻结热迹同样至多为 \(\dim\mathcal A\,\coth(\beta r/2)^{16pq}\)。对实际矩形块差分，横向差分对易等价于两块各自的横向矩阵对易；因此在 \(Y_1=0\) 上有符号曲率配对精确为零，\(K_0\) 就是实际冻结二次 Hessian。内部 \([B_1,B_j]\) 仍可任意。见 [二十八式独立复核](../work/noncentral-commuting-curl-heat-review.md)。这一精确对易背景集合未必是开域；实际块导数、cross Yukawa 混合和完整热迹仍需另行控制。

[一般有序谱隙曲率缺陷](../work/ordered-curl-curvature-defect.md)对任意 \(e=D_1\ge rI\) 和任意非交换横向差分证明

\[
E_B+\epsilon_f\ge-\Delta_{\rm curl},\qquad
\Delta_{\rm curl}=\operatorname{Tr}\sqrt{e^{-1}\sum_{I<J}[D_I,D_J]^*[D_I,D_J]e^{-1}}
\le\frac1r\sqrt{\frac{2pq\max(p,q)}N}\sqrt{V_{\rm int}}.
\]

证明先在全部九个平坦 cross 坐标上建立精确超荷平方，再以 curl 矩阵的迹范数三角不等式比较八坐标的实际倾斜振子。完整有限电荷冻结热迹至多为 \(\dim\mathcal A\,e^{\beta\Delta_{\rm curl}}\coth(\beta r/2)^{16pq}\)。Young 不等式可用 \(\delta V_{\rm int}\) 换取 \(pq\max(p,q)/(2N\delta r^2)\) 的标量代价，但不能将这一四次势损失替换成完整子块 Hamiltonian 损失。见 [三十二式独立复核](../work/ordered-curl-curvature-defect-review.md)。该背景曲率缺陷与实际势中依赖 \(Y\) 的有符号曲率配对不同；移动块导数、混合 Yukawa 项和完整 Hessian 仍未进入这个冻结热界。

[相干曲率形式](../work/coherent-curvature-form.md)直接用真实超荷平方族 \(H_{\rm ch}+\lambda\mathcal R_{\rm curv}+\lambda^2V_Y\ge0\) 证明 \(|\langle\mathcal R_{\rm curv}\rangle|\le2\sqrt{\langle H_{\rm ch}\rangle\langle V_Y\rangle}\)。因此可保留 \((1-\varepsilon)H_{\rm ch}\)，仅付 \((\varepsilon^{-1}-1)V_Y\)；这里保留完整子块 fermion 和相对中心，不需要用子块总能量控制裸动能。完整 Fock 空间上另有 \(F(Y)+\eta F_{\rm ex}\ge-8N|Y|^2/(\eta r)\)，不把慢 fermion 算符替换成标量。合并后得到保留完整移动角向动能平方的实际局部形式界，见 [三十四式复核](../work/coherent-curvature-form-review.md)。

[cross 算符截断](../work/cross-operator-cap.md)在同时假设 \(\|\sum_iZ_iZ_i^*\|_{\rm op},\|\sum_iZ_i^*Z_i\|_{\rm op}\le L^2/r\) 时证明 \(V_Y\le4pq(1-1/s)L^4/r^2\)，其中 \(s\le8\) 为横向矩阵数。这使上述相干形式的剩余标量代价为 \(O(pq/r^2)\)，并给出角向系数界 \(\|C_YA^{-1/2}\|^2\le4L^2/r^3\)。该截断比旧 Hilbert–Schmidt 截断强；一个交换背景上的精确 Gaussian 例子表明，即使第一坐标严格具有最大 Hilbert–Schmidt 范数，原始轴向冻结真空落在固定截断内的概率仍可趋零。见 [十七式复核](../work/cross-operator-cap-review.md)。它没有控制实际 Gibbs 的截断概率或补集。

[有序 Gaussian 导数界](../work/ordered-gaussian-fisher.md)对任意 \(e\ge rI\) 和任意横向非交换差分，直接微分实际正 curl 振子的精度方程 \(AGA=K\)。相对 Riccati 导数的 Hilbert–Schmidt 收缩给出平坦块动能代价至多 \(16pq/r^2\)，无需内部幅度或频率上界。归一化实正 Gaussian 使动能交叉项精确消失，故其乘积等距嵌入以系数一保留完整子块 Hamiltonian，并仅增加上述标量代价。见 [十七式及形式闭包复核](../work/ordered-gaussian-fisher-review.md)。这一嵌入使用完整未截断 cross 空间，尚未计入移动角向平方、fermion 基态导数及完整相互作用；不能据此将该真空直接插入算符截断上的相干形式界。

[有序完整 fermion dressing](../work/ordered-fermion-dressing.md)另对任意正第一差分 \(e\ge rI\) 和任意横向幅度、交换子证明全局光滑的完整 Fock 酉旋转。Dirac 负谱与固定参考负谱的所有主角小于 \(\pi/4\)，共同 Fourier 导数滤波与包含相对中心的 Clifford–颜色收缩给出 \(16^{-1}\sum_\alpha\mathcal L_\alpha^*\mathcal L_\alpha\le622080pq/r^2\)。完整子块形式因此以任意共同系数 \(0<\theta<1\) 保留，代价为 \(\theta\,622080pq/[(1-\theta)r^2]\)。这一界适用于全部 fermion 激发和任意慢快相关性，且固定正隙的 Dirichlet 形式域保持不变；参考海残余电荷为零，全部激发满足 \(C_{H,\rm f}\le17N\mathsf n_{\rm ex}\le17N\widetilde F_{\rm ex}/r\)。见 [二十四式复核](../work/ordered-fermion-dressing-review.md)及 [界面秩精化审计](../msg/interface-fermion-review18.md)。当谱隙趋零时仍需指定的逆隙加权闭包；这项费米结果本身不提供移动 boson 比较或全局热迹。

[实际移动 curl 比较](../work/ordered-live-curl-comparison.md)现已在 \(rI\le e\le arI\)、\(\|D\|\le br\) 的谱盒及上述双侧算符截断中，保留完整子块能量的共同系数、实际移动湮灭平方、正轨道余项、全部剩余快 fermion 激发和原质量项。物理导数列的 Casimir 恒等式与 Riccati 方程给出 \(|\mathcal V_{\rm move}|\le Nc_W(a,b)|Y|^2/(2r)\)，故标量损失为 \(C(a,b,L,\varepsilon,\eta)pq/r^2\)。背景曲率 \(\Delta_{\rm curl}\) 仍单独保留；只有再假设 \(\sum_{I<J}[D_I,D_J]^*[D_I,D_J]\le\rho^2r^{-2}I\) 时，它才至多为 \(\rho pq/r^2\)。见 [二十六式及实际 Dirichlet 闭包复核](../work/ordered-live-curl-comparison-review.md)。这是一条移动二次型界，快平方仍含子块导数，尚不提供乘积热迹或全局覆盖。

[完整 boson 压缩](../work/ordered-bosonic-squeeze.md)把实际正 curl 振子等变地变换到固定参考占据数 \(N_0\)，适用于整个快 Hilbert 空间。完整带电冻结激发在保留正轨道余项后至少控制 \(N_0/\sqrt{1+b^2}\)，无需外部电荷范数界。物理半密度导数通过完整子块超荷控制；任意固定谱盒的激发误差系数随较小块秩 \(q\) 增长，而在 \(b\le[32(a+1)]^{-1}\) 下，新的矩形行列范数 Riccati 与分数幂估计使该系数与两个块秩均无关。实际截断精确保留为 \(\rho(S(B)z)\le L/\sqrt r\)。见 [完整导数、形式闭包及行列范数复核](../work/ordered-bosonic-squeeze-review.md)。

[实际局部参考热迹比较](../work/ordered-live-reference-heat.md)进一步移除快平方中的子块导数：先把产生的裸子块动能损失精确补回完整子块系数，再顺次使用完整 fermion dressing 和 boson 压缩。在上述小横向条件、双侧 cross 截断及曲率列限制内，可取

\[
\widehat H_{N,m}\ge cH_{\rm ch}+\gamma_BN_0+\tfrac r2\mathsf n_{\rm ex}
+M_m(B)+\tfrac{Nm^2}{2}|S(B)z|^2-\mathcal R_{\rm ref},
\]
\[
c\ge1-2r^{-1/2}-4Lr^{-3/2},\qquad
\gamma_B\ge\frac1{4\sqrt{1+b^2}},\qquad
\mathcal R_{\rm ref}/N^2\le C(a,b,L,\rho)r^{-1/2}.
\]

这条实际 Dirichlet 形式界保留全部快激发、任意慢快相关性和有限外部表示。零延拓至包含真实支撑的乘积域后，min–max 给出残余群投影的局部热迹上界：子块使用原质量与逆温度 \(\beta c\)，相对中心因子为 \(256/[2\sinh(\beta m\sqrt c/2)]^9\)，快 boson、fermion 具有各自的完整占据权重。若完整带电子块有维数归一化包络 \(B_p,B_q\)，则其乘积再乘 \([(1+e^{-\beta r/2})/(1-e^{-\beta r\gamma_B})]^{16pq}\)、中心因子和 \(e^{\beta\mathcal R_{\rm ref}}\) 即为相应外部维数归一化上界。见 [三十五式及投影热迹复核](../work/ordered-live-reference-heat-review.md)。代价为 \(O(N^2/\sqrt r)\)，不能改称更强的 \(O(pq/r^2)\)；谱盒、曲率限制、真实截断、全局覆盖与完整子块包络仍需各自处理。

[曲率控制的宽横向压缩](../work/ordered-curvature-squeeze.md)现已去掉上述附加的小横向条件和较小块秩因子。对任意固定有限 \(a,b\)，精确 Hodge 乘积恒等式把 \(KG\) 与 \(GK\) 化为标量惯性加曲率扰动；一个保持乘法次序的逆算符构造直接给出实际精度 \((A+u)^{-1}\) 的秩一致行列范数界。微分原始 Riccati 积分后，所有物理块方向均受控，包括离开曲率限制集的方向。完整参考热迹定理因此可使用新的 \(\beta_{\rm broad}(a,b,L)\)，无需重新限制快占据数或外部电荷。

更一般地，若实际曲率列范数至多为 \(c_{\rm curv}\) 且 \(r^2\ge2C_1(a,b)c_{\rm curv}\)，则在其余明确尺度条件下，原有趋一子块系数与正参考谱隙不变，而

\[
\mathcal R_{\rm ref}/N^2\le C(a,b,L)r^{-1/2}+c_{\rm curv}/(4r).
\]

固定有界曲率，乃至 \(c_{\rm curv}=o(r)\)，均允许归一化余量趋零。见 [三十八式完整复核](../work/ordered-curvature-squeeze-review.md)。曲率现在也用于压缩导数本身，不能只增大标量余项便删去其假设；谱盒、真实 cross 截断与全局覆盖仍未由该定理提供。

[不平衡分块树热预算](../work/ordered-imbalance-tree-heat.md)用两个独立 Young 参数，把实际导数解耦的主余量改善为 \(C_{\rm imb}(p+q)\sqrt{pq}/\sqrt r\)。在总环境系数为 \(N\) 的任意二叉秩树上，令 \(\gamma_v=(n_v/N)^{1/3}\)、\(z_v=n_v/\sqrt{p_vq_v}\)，并要求实际间距 \(r_v\ge R\max(1,\gamma_vz_v^2)\)。随较大子块的立方根秩差选择两次完整 dressing 的损失后，每条路径保留至少 \(b_*\beta\ge\beta/2\) 的逆温度，两种完整快激发均保留正谱隙。全部标量代价至多为 \(A_RN^2\)，其中 \(A_R\to0\)；固定有界终端的完整带电包络给出与质量无关的平面阶递归上界，另有至多 \(N-1\) 个明确的中心振子因子。见 [二十三式及质量、树预算复核](../work/ordered-imbalance-tree-heat-review.md)。最低间距处的定位代价可条件性地为 \(O(RN)\)，但所需真实梯度界、相容覆盖、全部补集及标签求和尚未构造；该递归乘积尚不是完整 BFSS 热迹的全局上界。

[稀疏根图形式比较](../work/sparse-root-graph-form.md)另沿非分块方向保留完整变量。固定慢边图即使不闭合为 Lie 子代数，按快颜色数的奇偶拆分原结构张量，仍能得到精确正超荷平方。将慢慢交换子漏入快根的项保留在正参考 \(H_{\rm r}\) 中后，最大图度 \(\Delta\)、逐顶点慢幅度 \(\sigma\) 及完整快 Gram 截断 \(\tau\) 给出

\[
H_{N,m}\ge\theta H_{\rm r}+M_m
-\frac{\theta}{1-\theta}N^2(2\Delta\sigma^2\tau^2+\tau^4).
\]

误差不含对角坐标的总跨度；固定 \(\Delta,\sigma,L\)，取 \(\tau^2=L^2/R\)、\(\theta=1-R^{-1/2}\)，即可使归一化误差趋零。见 [二十六式完整复核](../work/sparse-root-graph-form-review.md)。参考算符仍保留四次慢快源项及配对的半份混合 Yukawa；尚无它的快谱隙、热迹界或物理移动图坐标。真实三色 singlet 例子还排除了无幅度截断、仅依赖图与间距的加性慢势比较，故不能直接丢掉这些相互作用。

[稀疏根图平移](../work/sparse-root-graph-shift.md)将上述泄漏在对角快 curl 值域内的分量精确吸收入快坐标。逐路径估计控制平移的真实矩阵 Gram 范数及全部慢导数；频率加权导数界还保留了无对角间距上界时所需的逆频率动能。完整平移超荷给出带该动能惩罚的全态形式比较，并精确保留输运后的截断与质量项。见 [二十五式完整复核](../work/sparse-root-graph-shift-review.md)。新参考仍包含垂直于对角 curl 的泄漏、慢幅度依赖的快 curl、慢输出二次曲率、原半份 Yukawa 和链式求导产生的费米子项；真实小截断矩阵例子证实它们不能由这次平移直接删去。现有结论尚不提供其热迹、纵向 Gauss 约束消去或非空规范不变图域；条件振子估计不能替代这些缺口。

[稀疏根图冻结热界](../work/sparse-root-graph-frozen-heat.md)现已在固定慢背景的对角法向空间中控制这个完整耦合参考。真实耦合 boson 振子的零点下界与真实压缩 fast Dirac 算符的真空下界抵消同一个对角能量；完整慢快费米子项和链式求导项由实际快激发吸收，平移的逆频率动能也由同一个振子占据数控制。固定有界图度和慢幅度、取快截断 \(\tau=L/\sqrt r\)，所得完整 Dirichlet 热界的标量误差除以 \(N^2\) 为 \(O(r^{-1/2})+O((N\sqrt r)^{-1})\)，无需快间距的上界。若慢边间距至多为 \(ar\)，剩余慢 Clifford 因子在先秩后间距的次序下也是次平面的。见 [二十三式完整复核](../work/sparse-root-graph-frozen-heat-review.md)。这仍是冻结法向纤维定理；实际物理切片、完整 Gauss 约束、度量测度和移动法向联络尚未接入该热界。

[稀疏根图物理切片](../work/sparse-root-graph-slice.md)现已给出保留全部慢坐标的定量单射局部图。采用按根频率加权的轨道坐标，整个逐行慢幅度截断与完整快 Gram 截断上的度量和体积界均不依赖最大快间距。完整 Gauss 生成元、轨道费米子联络和所有稳定子条件被精确输运；对完整群作 Haar 平均后，非空规范不变局部域的 singlet 空间等距嵌入一个带明确权重的法向切片空间。物理动能至少保留完整快系数一，慢系数为 \((1+4\tau^2/r^2)^{-1}\)。零轨道角处的普通 Jacobian 还具有精确的二次 Schur 修正；其快 Hessian 与慢梯度的完整收缩给出 \(O(N^2/r^2)\) 动能标量预算。见 [二十五式完整复核](../work/sparse-root-graph-slice-review.md)。

同批的无限维纤维热迹定理，将实际酉联络的热迹直接界为标量基底热核对角乘以完整相互作用纤维热迹，允许移动 Dirichlet 截断，无需微分振子或 Clifford 本征基。一般物理图切片的权重包含全群 Haar 平均的分母，不能用普通 Jacobian 的导数界替代。下面的新结果完成一个明确子族的实际有限热界；一般图所需的真实权重预算和完整相干形式比较仍未同时闭合。

[实际轴向热迹与图闭包](../work/sparse-root-graph-physical-closure.md)现对空慢图的一个非空规范不变域及其递增穷竭证明有限物理 singlet 热界。精确对角化第一矩阵后，完整 Haar 分母与有限角分子化为 Vandermonde 平方，其调和半密度使标量修正严格为零。所有快动能系数均为一，完整快费米子与 Cartan 费米子均保留；实际形式域先嵌入零延拓的 Dirichlet 比较域，再应用热迹定理。标量代价除以 \(N^2\) 至多为 \(4b^2/r+16\sqrt2L/\sqrt r\)，基底因子为精确振子热迹 \([2\sinh(\beta m/2)]^{-9(N-1)}\)。见 [二十七式完整复核](../work/sparse-root-graph-physical-closure-review.md)。该全分离轴向域的原质量能量同时至少为 \(m^2r^2N^2(N^2-1)/24\)，所以它在题面的先秩后去质量次序下处于远谱尾部；此局部闭包不构成平面热区域的覆盖。

同一结果还保存三个已复核接口：在较小的空图移动法向管中，真实 Haar 权重精确等于 \(C_Nj_0\det V\)，给出 \(20N^2/r_{\rm a}^2\) 密度代价；一般允许图的阈值定位给出实际 Dirichlet 像域包含，但其常数尚无有效秩尺度；完整 Gauss 方程以正确次序给出纵向动量，完整费米子 Casimir 为 \(24N(N^2-1)\)，并得到真实闭合的相干图形式。其微分轨道项仍含慢、法向动量，不能仅以电荷 Casimir 代替。一般图的相互作用纤维比较和全局覆盖仍需完成。

[完整块轴向热迹](../work/complete-block-axial-heat.md)将实际轴向定理推广到完整相互作用内部块，允许第一矩阵的块内碰撞和无界轴向谱。真实关联丛的完整 Haar 因子等于跨块 Vandermonde 平方；其调和半密度与正轨道动能使全部慢、快切片动能系数保持一。在内部横向 Gram 半径 \(L\)、跨块横向半径 \(\tau\) 和轴向间距 \(r\) 下，完整四次势只损失 \(N^2L^2\tau^2\)，完整跨块费米子真空缺陷至多为 \(4N^2L^2/r\)，剩余 Yukawa 代价至多为 \(16\sqrt2(N^2-1)\tau\)。闭合形式 Golden–Thompson 与正对角核比较遂给出实际 singlet Dirichlet 热迹上界，保留全部快占据数、相对中心以及系数一的慢 BFSS Hamiltonian；见 [二十六式复核](../work/complete-block-axial-heat-review.md)。固定 \(L\)、取 \(\tau=\ell/\sqrt r\) 时归一化标量误差一致趋零，无需曲率列条件、最大谱宽或质量相关间距。

该上界的子块因子是包含全部内部表示的普通热迹，原生参数为 \(\beta_a=\beta(n_a/N)^{1/3}\)、\(m_a=m(N/n_a)^{1/3}\)，相对中心因子只计一次。固定块数的非空域可具有平方半径 \(O(Nr^2)\)，因此避开单点全分离所强制的 \(N^4\) 调节能量；这不证明它们覆盖实际热态。带电子块控制、横向截断外区域及全局定位仍未完成，完整热极限判断不变。

[完整块带荷热迹](../work/complete-block-charge-heat.md)进一步在普通迹放宽之前保留精确残余投影。固定轴向费米子海给出完整 Fock 空间不等式 \(F_f+E_0\ge\theta rN_F^0-\min(8d_f,4N^2)L^2/[(1-\theta)r]\)，其中 \(0<\theta<1\)。真实物理闭包与投影 Golden–Thompson 随后给出 \(Z_{\rm phys}\le e^{\beta R_\theta}\operatorname{Tr}(e^{-\beta A/2}Q_\beta e^{-\beta A/2})\)，完整慢 BFSS 算符 \(A\) 的系数仍为一。正算符权重有精确有限展开 \(Q_\beta=\sum_{q=0}^{8d_f}e^{-\beta\theta rq}Q_{\beta,q}\)，每个系数非负；表示分解保留相应重数空间算符及表示维数，不能直接换成冻结纤维的标量重数。相对中心费米子可精确抽出一次，中心玻色子仍与权重耦合。见 [十六式及完整域复核](../work/complete-block-charge-heat-review.md)。

实际 \(2+1\) 块的各向异性玻色真空使零费米子占据项仍有正的慢 adjoint 权重。正体积轴向壳及真实 Dirichlet 截断的热算符收敛证明，这个权重在固定截断或 \(\tau=r^{-a}\)、\(0<a<1/2\) 时不随间距增大而消失；因此排除了相应统一指数荷抑制的算符准则。该结论未覆盖固定 \(\tau\sqrt r\) 的大间距极限，也不排除实际慢 Gibbs 加权后的热估计。另一个 [完整物理核心反例](../msg/complete-block-charge-boson18.md)在固定间距与截断、轴向展宽趋于无穷时保持快能量有界而使慢表示荷逃逸，排除仅从快形式抽取统一无界荷罚项。

同批 [等变振子伸缩](../msg/complete-block-charge-squeeze18.md)无须轴向最大频率即把真空送到固定各向同性真空，并证明完整 Fock 联络界 \(\sum_h\|\mathcal A_h\psi\|^2\le27N\langle Q_b^2\rangle/(4r^2)+3N(8d_f)\|\psi\|^2/(8r^2)\)。但变换后的截断随慢坐标移动，联络估计需要二次占据数域；实际 compact singlet 相位族排除了保留平坦慢动能系数一、只付标量或占据数误差来删去混合导数的直接形式比较。精确投影热核仍保留可继续研究的耦合权重；上述局部结果和反例均未完成带电子块到 singlet 的比较、全局覆盖或原热极限。

[固定截面的完整块荷权重](../work/complete-block-fixed-cap-heat.md)现排除了更一般的统一算符包络：在实际 \(N=3\)、\(2+1\) 块、每个固定正间距与快截面上，若 \(a_j\ge0\) 且 \(\sum_j(2j+1)a_j<\infty\)，不存在有限常数使零费米子占据项满足 \(Q_{\beta,0}\le C\sum_ja_jP_j^s\)。完整快 Fock 权重也因此不满足该上界。证明用固定能量谱截断保留各向异性截断 Gaussian 的高自旋概率，再在正体积慢壳上压缩成迹一的球面 Gram 算符；其高自旋迹与假定的可求和尾矛盾。谱截面只需强可测，不假定慢变量可微性。见 [二十四式完整复核](../work/complete-block-fixed-cap-heat-review.md)。

此结果包含任意固定 \(r,\ell>0\) 下的 \(\tau=\ell/\sqrt r\)，从而补齐固定振子宽度截面的统一算符准则问题；变大的参数是轴向频率比，不是间距。慢壳的完整动能、质量势及相互作用代价仍保留，因此它不否定实际慢 Gibbs 加权估计、完整物理热界或题面热极限。仅有 \(a_j\to0\) 也不足以应用此证明；所需前提是明确的角向可求和尾。


[有界剪切 Gaussian 截断](../work/bounded-shear-gaussian-cap.md)另证明：只要 \(e\ge rI\) 且 \(\|De^{-1}\|\le S\)，选取依赖 \(S\) 的固定内外算符半径，实际 curl Gaussian 落在内截断的概率至少为 \(1-2e^{-aN}\)。同一个正规化截断真空以系数一保留完整平坦子块形式，导数代价至多为 \(16pq/[(1-2e^{-aN})r^2]\)；实际标量截断梯度含必要的 \(1+S^2\) 因子，冻结振子 IMS 代价指数小。相关 Gaussian 的 Wick 恒等式还给出未截断 cross 四次势期望至多为 \((s^2-1)(1+S^2)pq/(4r^2)\)，截断后除以保留概率。见 [独立复核](../work/bounded-shear-gaussian-cap-review.md)。剪切条件解决该真空与截断的相容性，但完整移动形式域和热激发比较仍需另行证明。

[交换背景法向投影](../work/commuting-normal-schatten-four.md)另证明，对各自两两交换的两个内部九元组，精确 Hilbert–Schmidt 法向投影 \(P=1-D(D^*D)^{-1}D^*\)（此处 \(D\) 是全部九个跨块差分算子的列）满足 \(\|P\|_{\ell^2(S_4)}\le28+18\sqrt2\)，行、列 Schatten 四范数上的范数均小于 \(79\)。常数独立于秩、幅度、谱宽和最小正间隙，并保留有限 Schatten 放大。有限矩阵符号乘子恒等式与球面平均给出完整证明，相应横向四次矩无秩损失，见 [十八式复核](../work/commuting-normal-schatten-four-review.md)。这不是算符范数端点界，也未推广到非交换背景或背景导数。

原固定阈值谷区还有**无算符范数截断的对秩一致交换矩阵逼近**。对总归一化 Hilbert–Schmidt 范数为一的九矩阵组 \(Y\)，记有序交换子总范数为 \(\varepsilon\)，则存在同迹、范数不增的两两交换组 \(C\)，满足 \(\|Y-C\|_2\le64\varepsilon^{1/13122}\)。证明对 \(T=(\sum_IY_I^2)^{1/2}\) 作随机谱分箱，保留全部高幅度尾部，再按各箱实际权重拼合有限深度的交换逼近。故在谷区半径 \(L=R/\sqrt N\ge1\) 处，距离至交换单位球至多为 \(h_L=\min\{1,65L^{-1/8748}\}\)，并有至多 \((27/h_L)^{N^2+9N}\) 个半径 \(2h_L\) 球的完整覆盖。见 [构造证明](../work/valley-commuting-approximation.md)和[覆盖定理](../work/valley-commuting-cover.md)。原坐标中的逼近误差仍可随半径增长。

在此基础上，[完整量子定位](../work/valley-quantum-localization.md)已构造覆盖全部谷区的平滑 gauge 不变 IMS 分解，动能误差由与秩、质量无关的常数控制。按 gauge 轨道计数后，每个径向层只需 \((5/h)^{9N}\) 个标签；保留半份质量势即可求和全部层，标签因子至多为 \(\exp[O_\beta(N(1+\log_+(1/m)))]\)。若 \(\mathcal T_N\) 为明确定义的局部轨道管 singlet Dirichlet 热迹的上确界，则谷区去质量后的秩上压力包络严格等于核心区域和 \(\mathcal T_N\) 两者包络的最大值，且核心已有质量一致上界。见 [独立复核](../work/valley-ims-review.md)。这一步保留全部原相互作用；未证明管内热迹的质量一致上界。

[冻结振子反例](../work/valley-frozen-oscillator-obstruction.md)进一步用实际 singlet Dirichlet 态证明：仅凭上述相对 Hilbert–Schmidt 管宽，不能保留管中心横向二次势的固定正份额，同时只付出 \(O_m(N^2R^2)\) 标量误差。管内近碰撞可以使真实势远小于该冻结二次势。该结论只排除指定的中心冻结比较，不排除适应实际构型的快慢分解；见 [复核](../work/valley-frozen-oscillator-review.md)。

对正则交换背景的法向快变量，现已建立**保留全部非线性相互作用的质量、秩一致纤维比较**。记最小根向量间距为 \(\rho>0\)，在 \(\max_I\|Y_I\|_{\rm op}<\rho/32\) 的 Dirichlet 纤维上，

\[
H_{\rm normal}(D)\ge\frac14H_{\rm fast}^{(0)}(D)-\frac{978(N^2-1)}{\rho^2},
\qquad
\operatorname{Tr}e^{-\beta H_{\rm normal}^{D,\mathrm{cone}}}
\le e^{978\beta(N^2-1)/\rho^2}256^{N-1}
\prod_{a<b}\coth(\beta\omega_{ab}/8)^{16}.
\]

这里 \(H_{\rm fast}^{(0)}\) 是零点能已被完整背景费米子抵消的参考激发算符；原 Hamiltonian 未作额外能量减除。证明用散度严格为零的二次法向向量场完成非线性平方，再以 Gaussian 运输和谱截断控制真实交换子四次项，最后吸收全部剩余 Yukawa 项。标量误差为 \(O(N^2/\rho^2)\)，不要求根频率比有界，也不限制费米子态。见 [Gaussian 估计](../work/gaussian-fast-quartic.md)、[非线性完成与热迹](../work/normal-fiber-completion.md)及各自的[复核](../work/gaussian-fast-quartic-review.md)、[复核](../work/normal-fiber-completion-review.md)。该热迹是冻结纤维热迹，不能直接代替完整系统的热迹。

[按根间距加权的费米子比较](../work/fermion-weighted-gap.md)进一步单独改进 Yukawa 误差。对任意正则交换背景，令 \(S_2=\sum_{a<b}\omega_{ab}^{-2}\)、\(\kappa=\max_{p<q}\omega_{pq}^{-1}\sum_{c\ne p,q}(\omega_{pc}^{-2}+\omega_{qc}^{-2})\)，则全态二次型满足 \(-F_1\le\delta N_b+(4096\kappa/\delta)F_{\rm exc}+(4096/\delta)S_2\)。当 \(\kappa\le\delta^2/4096\) 时，可吸收到 \(\delta(N_b+F_{\rm exc})\)。证明保留三角根路径的真空涨落与全部 Cartan 态，并允许根向量方向不同。对沿直线有序、相邻簇充分分离的单点或双点簇，所需条件可与秩无关，且标量代价仅为 \(O(N)\)。见 [独立复核](../work/fermion-weighted-gap-review.md)。

新的 [加权四次势比较](../work/weighted-normal-quartic.md)与[加权真实几何](../work/weighted-normal-geometry.md)已补齐相应的 bosonic、Jacobian 和水平联络估计。令 \(r_*=\max_a\sum_{b\ne a}\omega_{ab}^{-2}\)，在单射法向锥 \(a(Y)<\rho/32\)、\(r_*\le R_2\)、\(\kappa\le2^{-18}\) 上，实际完整 singlet Dirichlet 热迹满足

\[
Z^D_{\Omega,N,m}(\beta)
\le e^{16409\beta NR_2+512NR_2/\beta^2}
256^{N-1}[2\sinh(\beta m/4)]^{-9(N-1)}.
\]

四次势的全态运输比较保留精确加权 Gaussian 矩；形算符与水平漂移由加权图 Laplacian 控制。所有快 boson、fermion 激发均在迹内，见 [四次势复核](../work/weighted-normal-quartic-review.md)与[几何复核](../work/weighted-normal-geometry-review.md)。取较小的全局单射锥后无需额外单射假设。存在满足条件的全维开区域：沿固定方向排序的单点或双点簇保持固定内部间距，簇间距足够大，其余八个方向不受限制。固定 \(R_2\) 时局部热迹对数上界仅为 \(O(N)\)；更一般地，\(R_2=o(N)\) 时归一化上界趋于零。这仍是指定区域的 Dirichlet 热迹上界；完整覆盖、碰撞块与全局热极限需另行控制。

后续 [真实法向管比较](../work/normal-tube-lift.md)已将上述估计提升到原 Hamiltonian 的实际局部二次型。在明确假设法向加法坐标单射、\(\rho(C)\ge\rho_0>0\) 及相同算符范数管宽的 gauge 不变区域内，精确度量保留全部法向动能。正则交换流形的曲率满足 \(\|\mathrm{II}\|^2\le2N(N-1)(N+18)/\rho^2\)，故纤维 Jacobian 只再产生至多 \(8(N^2-1)/\rho^2\) 的负误差，得到

\[
\widetilde H^D_{N,m}\ge K_{\rm hor}^{J}
+\tfrac14H_{\rm fast}^{(0)}(C)+M_m(C)+M_m(Y)
-\frac{986(N^2-1)}{\rho_0^2}.
\]

这里 \(K_{\rm hor}^{J}\ge0\) 保留完整法向联络及 Jacobian 的实水平漂移，后者不能直接当作酉联络使用热核控制。见 [完整度量推导与复核](../work/normal-tube-metric-review.md)。

新的 [水平 Jacobian 控制](../work/horizontal-jacobian-bound.md)进一步证明 \(|\nabla^h\log J|^2\le N^3/(10\rho^2)\)，并把实漂移以秩一致代价吸收。关键是形算符映射满足 \(\|S_Z\|_{\rm HS}^2\le4N\|Z\|^2/\rho^2\)，轨道方向使用 gauge 等变性，Cartan 方向则保留正规化根标架和法向平行输运的全部导数。因此真实局部 Hamiltonian 至少保留标准酉联络水平动能的四分之一，以及快激发的四分之一；总标量误差可取 \(987(N^2-1)/\rho_0^2\)。见 [独立复核](../work/horizontal-jacobian-review.md)。

这些估计现已组成**实际正则法向管的完整 singlet 热迹上界**。在上述单射、正间距和管宽假设下，对每个 \(m,\beta,\rho_0>0\)，

\[
Z_{\Omega,N,m}^{D}(\beta)\le
e^{987\beta(N^2-1)/\rho_0^2}
256^{N-1}\coth(\beta\rho_0/8)^{8N(N-1)}
[2\sinh(\beta m/4)]^{-9(N-1)}.
\]

证明在 singlet 商空间保留酉联络；轨道体积 \(J_0=\prod_{a<b}\omega_{ab}^2\) 的测度变换只产生非负势。固定各向同性 Hermite 截断与联络相容，有限秩向量丛的 Feynman–Kac 公式和 Schatten Hölder 不等式控制完整纤维迹，再由二次型逼近恢复无限维纤维。质量相关的慢坐标因子仅有 \(9(N-1)\) 个维度，不贡献先取秩极限的压力密度。见 [热迹定理](../work/regular-tube-heat.md)和[独立复核](../work/regular-tube-heat-review.md)。

同一记录的九维填充估计进一步给出 \(\sum_a|D_a|^2\ge(9\rho_0^2/44)N(N^{2/9}-1)\)。保留半份慢质量势后，热迹多出 \(\exp[-9\beta m^2\rho_0^2N^2(N^{2/9}-1)/176]\) 的抑制因子。因此每个固定正质量、固定正根间距下，这些局部 Dirichlet 热迹的归一化对数趋于 \(-\infty\)。这也明确了适用范围：完整热迹仍需要随秩缩小的根间距或碰撞簇控制，且局部 Dirichlet 迹本身不等于原 Gibbs 态的区域概率。尚未得到完整谷区上界或题面的热极限。

[全局法向管单射定理](../work/normal-tube-injectivity.md)现消除了一个明确小锥内的额外单射假设：若 \(a(Y)<2^{-17}\rho(C)\)，则 \(C\) 是 \(C+Y\) 在全部交换矩阵组中的唯一全局最近点，包括与碰撞组比较。恢复映射为全局 \(2\)-Lipschitz，法向加法映射是到其开像的微分同胚。证明以对秩一致的 Schur 乘子界控制任意交换弦，未从局部曲率推断全局唯一性。另有 \(\operatorname{dist}(C,\mathcal K_N^{\rm sing})=\rho(C)/\sqrt2\) 的精确公式，给出 gauge 不变的两项 IMS 分解，误差为显式 \(O((N\rho_0^2)^{-1})\)。上述完整热迹与填充界因此适用于整个较小锥，无需再作单射片求和；其补集仍未受控。见 [独立复核](../work/normal-tube-injectivity-review.md)。

[加权管 Gibbs 定位](../work/weighted-tube-gibbs-localization.md)进一步给出原完整 singlet Gibbs 态中的实际位置概率。记上述全局小锥为 \(\Omega_*\)、\(C=\pi(X)\)，并取 \(L_N=o(N)\)。仅用质量正性与 Cauchy–Schwarz 即得

\[
\mathbb P_{\beta,N,m}\{X\in\Omega_*:r_*(C)\le L_N\}
\le\frac{4N E_{N,m}(1/\beta)L_N}{m^2(N-1)^2}
=O_{\beta,m}(L_N/N)\longrightarrow0.
\]

该较大区域结论对每个固定正质量成立，无需费米子行和条件。在更小的 \(a(Y)/\rho\le2^{-18}\)、\(r_*\le L_N\)、\(\kappa\le2^{-19}\) 区域，显式 IMS 截断结合加权实际热迹和正压力下界，把充分小固定质量下的概率进一步压至 \(O_\beta(L_N/N^3)\)；常数可与小质量无关，但起效的秩依赖质量。关键熵不等式为 \(p(\log Z-\log Z_\Omega)\le h(p)+\beta\delta_{\rm IMS}\)，其中 \(\delta_{\rm IMS}=O(L_N/N)\)。见 [独立复核](../work/weighted-tube-gibbs-localization-review.md)。这一步严格连接了局部 Dirichlet 迹与全局 Gibbs 概率；它没有证明 Gibbs 态接近交换组，也没有识别其补集中的主导区域或完整热极限。

针对非交换内部块，[真实块法向二次比较](../work/block-normal-quadratic.md)证明：令 \(D_I Z=B_I^pZ-ZB_I^s\)、\(S=\sum_I D_I^2\ge r^2\)，若曲率矩阵满足 \(\|2([D_I,D_J])_{IJ}\|\le r^2/2\)，则在真实法向空间 \(\ker D^*\) 上，完整 boson／fermion 真空缺陷至少为 \(-(1+2\sqrt2)\sum_{I<J}\|[D_I,D_J]\|_{\rm HS}^2/r^3\)。该界无需最大频率或频率比限制。二块情形的法向三次项严格消失，剩余四次项非负，因此全态非线性比较保留 \(N_b/2+F_{\rm exc}\)，另付 \(480d/r^2\)，无需法向幅度截断。[块法向几何](../work/block-normal-geometry.md)再将其提升到选定单射分支的实际局部二次型：保留完整水平动能，几何误差至多增加 \(11d/r^2\)。该记录将内部矩阵保留为水平坐标，本身尚不比较标准内部 BFSS Hamiltonian；下述两块标准内部定理进一步完成了这一步。见 [独立复核](../work/block-normal-review.md)。

[多块非线性完成](../work/block-normal-completion.md)将真实背景法向估计扩展到任意块数，保留全部三次、四次和 Yukawa 项。若交织算符平方至少为 \(g^2\)、曲率满足所述小量条件，记 \(\rho_f=g/\sqrt2\)，则在 \(a_Y<\rho_f/64\) 上，冻结快变量至少保留 \(5N_b/16+F_{\rm exc}\)，付出 \(1032d/\rho_f^2\) 和 \(2(1+2\sqrt2)V_{\rm int}/g^3\)。证明单独控制任意 Gaussian 协方差的非零交换子均值，并保留非线性完成后的有符号余项，见 [复核](../work/block-normal-completion-review.md)。[内部稳定性定理](../work/coherent-block-stability.md)再对明确定义的**标准内部动能联合模型**证明：在内部幅度 \(a_A<g/32\) 和足够大间距下，保留 \(\theta H_{{\rm int},m}\)、\(\theta=1-2(1+2\sqrt2)/g^3\)，总误差至多 \(2082d/g^2\)；二块情形可取 \(498d/g^2\) 且不限制快幅度。有限 Hermite 截断和热迹 Golden–Thompson 给出完整内部普通热迹乘积与全部快激发的上界，见 [独立复核](../work/coherent-block-stability-review.md)。该联合模型使用指定平凡化中的标准内部导数，本身不包含实际水平联络、度量及 Jacobian 的比较；下述两块定理独立补齐了相应局部比较，多块情形仍需处理。

[实际块法向热迹定理](../work/block-normal-heat.md)现以较粗的内部能量代价控制了**内部幅度有界的真实局部区域**。在选定嵌入分支及单射法向域上，若跨块交织算符平方至少为 \(r^2\)、\(r\ge2\)、九个方向的内部幅度均小于 \(M\le r/100\)，且法向幅度小于 \(r/(64\sqrt2)\)，则完整 singlet Dirichlet 热迹有显式上界。其标量误差为 \(d(72M+2076/r^2)\)，保留全部内部费米子和快激发；唯一依赖质量的因子为 \([2\sinh(\beta m/4)]^{-9(k-1)}\)。内部体积与所有块秩因子均控制为 \(e^{O_{\beta,M,r}(N^2)}\)，故先取秩极限后的局部压力上界与质量无关。证明控制非交换块分支的水平 Jacobian，并用 Hilbert–Schmidt 正的偏迹映射证明轨道密度 \(J_0=\prod_{p<s}\det_{\mathbb C}S_{ps}\) 满足 \(\Delta\log J_0>0\)。该结果取消了此前此类有界内部区域中的质量相关间距要求，见 [独立复核](../work/block-normal-heat-review.md)。它支付 \(O(N^2M)\) 代价，未保留精确内部超对称抵消；大内部幅度、全局分支选择、单射覆盖与 IMS 代价仍需控制。

[两块协变动能比较](../work/two-block-covariant-kinetic.md)另在真实局部 singlet 管上保留了内部动能的原系数。两块形算符只有混合块，且轨道法向联络为零；矩阵不等式 \((1-S_Y)^{-2}\ge\operatorname{diag}(1,-1/2)\) 结合完整 fermion Casimir，使轨道代价仅为 \(6d/r^2\)。水平 Jacobian 的 Laplacian 下界通过分部积分消去实漂移，实际二次型由 \(H_{\rm int}^{\nabla}+N_b/2+F_{\rm exc}\)、中心动能与质量势控制，损失 \(2(1+2\sqrt2)V_{\rm int}/r^3+500d/r^2\)。若快频率满足明确的对内可比条件，内部超对称曲率另给出 \(H_{\rm int}^{\nabla}\ge-36\sqrt2\,N_b/r^3-288d/r^2\)。见 [独立复核](../work/two-block-covariant-review.md)。这份协变记录本身尚不推导标准内部热迹乘积，其闭包范围是相对紧的基底子片；下述新定理完成了标准内部比较和无界中心穷尽。

[两块标准内部比较](../work/two-block-canonical-connection.md)现进一步补齐该局部协变与标准内部 Hamiltonian 的差异。沿内部幅度的径向 Kato 标架，联络角动量通过快振子的湮灭算符完成平方；完整内部超荷整体比较保留 \(H_{{\rm int},m}^{\rm can}/4\)，另付快激发小份额和 \(O(d/r^2)\) 标量误差。中心距至少 \(R\)、内部幅度小于 \(M\le R/64\)、\(r=R-6M\ge8\)、法向幅度小于 \(r/32\) 时，[实际两块热迹定理](../work/two-block-canonical-heat.md)给出

\[
Z^D_{\Omega,N,m}(\beta)\le
e^{802\beta d/r^2}\,
\frac{256}{[2\sinh(\beta m/2)]^9}
\left(\frac{1+e^{-\beta r/\sqrt2}}
{1-e^{-\beta r/(4\sqrt2)}}\right)^{16n_1n_2}
\prod_{s=1}^2 Z_{n_s,m}^{(N),{\rm all}}(\beta/4).
\]

右侧内部普通热迹保留全部带电态和环境耦合 \(1/N\)。两次 Golden–Thompson 比较使用互补变量的正热核对角及快变量偏迹，未假定 fermion 路径权重逐点为正。有限 Hermite 截断和基底穷尽完成无界中心域闭包，见 [联络复核](../work/two-block-canonical-connection-review.md)与[热迹复核](../work/two-block-canonical-heat-review.md)。所需间距与质量无关，也不再支付此前的 \(O(N^2M)\) 内部损失。该结果仍要求选定单射两块分支；下述有界内部 singlet 比较另付 \(O(MN^2)\) 代价。内部 singlet 乘积的无幅度损失比较、三块以上的相容估计和全局覆盖仍未完成。

新的 [两块 Gauss 热迹比较](../work/two-block-gauss-heat.md)已在更窄的法向域中保留残余 \(H=S(U(n_1)\times U(n_2))\) 投影。设同样的 \(M\le R/64\)，但要求 \(r=R-6M\ge16\)、\(a_Y<r/4096\)。[真实 Hessian 导数](../work/two-block-squeeze-derivative.md)、[boson 压缩](../work/two-block-bosonic-squeeze.md)与[fermion 谱旋转](../work/block-fermion-dressing.md)把快真空等变地变换到残余群作用平凡的参考线，并控制全部内部导数代价。实际完整二次型保留 \(H_{{\rm int},m}^{\rm can}/8+(r/16)Q_{\rm ref}\)、中心酉联络动能和质量势，标量损失至多 \(56000d/r^2\)。相应热迹满足

\[
Z_{\Omega,N,m}^{D,{\rm singlet}}(\beta)
\le e^{56000\beta d/r^2}
\frac{256}{[2\sinh(\beta m/2)]^9}
\sum_{\lambda}Z_\lambda(\beta/8)\,
w_{\lambda^*}(\beta r/16).
\]

\(Z_\lambda\) 是标准内部 Hamiltonian 在表示 \(\lambda\) 的 multiplicity 空间中的 Dirichlet 热迹，不含 \(\dim V_\lambda\)；\(w_\mu(s)=\sum_jm_{\mu,j}e^{-sj}\) 是参考快激发的表示重数生成函数。零次项恰为两个内部 singlet 迹的乘积，但二次项已包含 \(256(1\oplus{\rm adj}_{n_1})\otimes(1\oplus{\rm adj}_{n_2})\)。最高权与 Casimir 给出显式激发惩罚及额外维数分母。热核证明只使用残余投影后正算符的内部对角核；非局域投影不被替换为逐点纤维投影。随中心移动的 Hermite 截断保留完整 Galerkin 二次型及正的法向导数平方，再取闭包。见 [完整复核](../work/two-block-gauss-heat-review.md)及各输入的独立复核。

[外部电荷两块比较](../work/two-block-external-charge-heat.md)现将局部定理推广到任意有限维外部表示 \(R\)，常数不依赖最高权。在同样的选定单射两块分支上，取 \(r\ge256\)、\(a_Y<r^{-1/2}\)、\(c=1-36/r^3\)。对完整轨道协向量作 Schur 优化后，块动能至少保留系数 \(c\)，无需估计外部 Casimir；内部 Yukawa 的相应小损失仍为 \(O(d/r^2)\)。若各内部 multiplicity 迹满足 \(Z_{i,\lambda_i}(u)\le d_{\lambda_i}B_i(u)\)，则真实局部迹满足

\[
\frac{Z_{\Omega,R}(\beta)}{\dim R}
\le e^{56000\beta d/r^2}
\frac{256\,\coth(\beta r/32)^{16n_1n_2}}
{[2\sinh(\beta m\sqrt c/2)]^9}
B_1(\beta/8)B_2(\beta/8).
\]

这里 \(Z_{\Omega,R}\) 本身是不含 isotypic 维数的 multiplicity 迹；完整 isotypic 迹还有一个 \(\dim R\)。精确残余表示求和给出上式唯一的外部维数因子，允许外部电荷在快真空中由内部表示承载。见 [全部二十八式复核](../work/two-block-external-charge-heat-review.md)。一般环境系数 \(K\ge n\) 的伸缩版本也保留全部归一化，但法向锥必须相应缩小到 \(a_Y<(n/K)^{1/2}/\sqrt r\)。该结果对维数归一化带电迹的局部递推闭合；全局包络、覆盖和定位仍未证明，\(B_i\) 未被认作物理 singlet 迹。

[趋一内部系数的两块比较](../work/near-unit-two-block-heat.md)将该实际局部定理加强为可调形式：在原有单射分支、内部幅度上界和窄法向锥内，若 \(0<\delta\le1/6\)、\(\delta r^3\ge2^{24}\)，则

\[
\widehat H_{\Omega,R}\ge
(1-36/r^3)T_C^{\rm dressed}+M_m(C)
+(1-3\delta)H_{{\rm int},m}^{\rm can}
+\frac r{16}Q_{\rm ref}
-\frac{222000(N^2-1)}{\delta r^2}.
\]

因此内部热迹使用 \(\beta(1-3\delta)\)。证明对完整超荷作两次可调平方比较，保留所有内部电荷、快模激发与外部表示；允许保留任意满足条件的固定不变子域乘积，避免递推时丢失后代域约束。一般环境系数的伸缩同时改变标量代价、间距条件与法向锥，见 [三十三式复核](../work/near-unit-two-block-heat-review.md)。

[带电簇树误差预算](../work/charged-cluster-tree-budget.md)进一步对任意有限二叉秩树，包括深度为 \(N-1\) 的树，给出统一参数。记 \(\gamma_v=(n_v/N)^{1/3}\)、\(a_v=n_v/\min(n_{v,1},n_{v,2})\)，取 \(\delta_v=\delta_0[\gamma_v-(\max(n_{v,1},n_{v,2})/N)^{1/3}]\) 和 \(r_v\ge L\max\{1,\gamma_va_v\}\)，其中 \(0<\delta_0\le1/6\)、\(L^3\ge3\cdot2^{24}/\delta_0\)。则每条路径上的逆温度至少为 \((1-3\delta_0)\beta\)，标量与完整快模代价均为 \(O_\beta(N^2)\)。固定算符幅度上界内的所有叶块，在继承的环境系数 \(N\) 下也有质量一致的 \(O_\beta(N^2)\) 总热迹对数上界；全部质量依赖只剩至多 \(N-1\) 个九维相对中心因子。见 [二十八式复核](../work/charged-cluster-tree-budget-review.md)。这是局部递推乘积的无条件预算；将其用于原完整热迹仍以真实覆盖、后代域相容、标签数和完整物理梯度界为条件。

[分离簇树几何](../work/lacunary-tree-geometry.md)已为一类明确构型补齐分支单射与后代域相容。对每次最小生成树分裂均满足被删边长至少为两侧直径的 \(256\) 倍、中心距离足够大的交换点云，构造一个显式绝对算符范数邻域。固定空间方向的谱投影选定两个宏观块；算符范数 Newton 估计证明真实法向加法单射，并使压缩后的子域误差只增加 \(O(\epsilon^2/R_v)\)。按公共标量平移取商的距离避免随树深度反复损失倍数，实际 Hamiltonian 坐标仍逐块按原处方去中心。见 [二十五式复核](../work/lacunary-tree-geometry-review.md)。每个获此认证的邻域都有相容的物理递归域和有界叶块，但现有 Hilbert–Schmidt 交换逼近不保证该分离条件或所需绝对管宽；整个谷区的覆盖及定位尚未建立。

[有界带电迹比较](../work/bounded-charge-singlet.md)已在 gauge 与反演不变的内部 Dirichlet 区域 \(\max_I\|A_I\|_{\rm op}<M\) 上证明

\[
\frac{Z_\lambda(u)}{\dim V_\lambda}
\le e^{72uM(n^2-1)}Z_{\rm singlet}(u).
\]

证明使用去 Yukawa 参考算符的非负完整 fermion 特征标、标量核正性及反演对称；不假定相互作用 fermion 路径权重为正。因此上述两块区域的实际 singlet 热迹可由两个内部 singlet 迹乘积控制，新增因子为 \(e^{9\beta M d_{\rm int}}\)，并保留完整快迹 \(\coth(\beta r/32)^{16n_1n_2}\)。见 [复核](../work/bounded-charge-singlet-review.md)。这闭合了有界局部的内部 singlet 比较，但重新付出 \(O(MN^2)\) 标量代价，尚无适用于无界内部幅度的质量一致递推。

[伴随 CAR 比较](../work/adjoint-car-comparison.md)还给出实际 multiplicity 热迹的反向界 \(Z_{\rm adj}(u)\ge e^{-18uM}Z_{\rm singlet}(u)/16\)。十六个 Majorana 交织映射组成精确等距嵌入，压缩 Hamiltonian 恰为 \(H_{\rm singlet}-F/[4(n^2-1)]\)。相反方向的全部常数 fermion 收缩有共同非零核，不能用此法获得带电上界；见 [复核](../work/adjoint-car-comparison-review.md)。

[平衡快模特征标](../work/balanced-fast-character.md)进一步精确计算参考 Fock 空间的稳定 singlet 因子。令 \(q=e^{-s}\)，则

\[
\frac{w_\lambda(q)}{\dim V_\lambda}\le w_0(q)
\le G(q):=\prod_{\substack{j\ge1\\j\ {\rm odd}}}(1-256q^{2j})^{-1},
\qquad q<1/16.
\]

两个块秩的上确界恰为 \(G(q)\)；当 \(1/16\le q<1\) 时该上确界无穷大。相对中心中性、块根格表示上的 \(\sum_\lambda w_\lambda(e^{-s})/\dim V_\lambda\) 也有严格阈值 \(s>\log16\) 的秩一致有限上界。证明使用有限阶对称群角色正交与完整平衡角色的模平方，见 [复核](../work/balanced-fast-character-review.md)。这些维数归一化估计不能直接替换实际 \(\sum_\lambda Z_\lambda w_{\lambda^*}\) 中的内部迹；仅用前述有界比较仍产生完整未投影快因子。

[一般块水平代数](../work/block-horizontal-fermion.md)还给出任意块数的精确 Schur 度量与 Yukawa 修正：若正 coframe 为 \(R=(1+BB^*)^{-1/2}\)，则 \(\|F_R-F\|\le72Na_A|Y|^2/r^2\)，可用快振子吸收而不依赖最大快频率。该记录同时保留变量 coframe 与法向曲率的完整余项；三块以上的轨道法向导数含 bosonic 角动量，尚不能只以费米子电荷替代。其作用及限制已在同一复核中逐项核查。

[碎片化块 Gibbs 定理](../work/fragmented-block-gibbs.md)现把有界内部热迹用于一族真实局部区域的排除。固定内部幅度 \(M\) 后，可选与质量、秩无关的足够大间距 \(r\) 和一个固定正块比例 \(\eta\)，使所有块秩均不超过 \(\eta N\) 的管具有严格压力缺口。对任何满足上述分支、单射及幅度条件的有限族，若标签数的对数为 \(O(N\log N)\)，则其固定普通 Hilbert–Schmidt 内领圈并集在实际 Gibbs 态中的概率为 \(O(\log^2N/N)\)，适用于充分小的每个固定正质量。距离截断允许管重叠，保留局部标签间相干，IMS 代价仅为 \(o(N^2)\)。删去这个闭并集后，实际 Dirichlet 补集与完整系统具有相同的秩压力上、下包络，见 [独立复核](../work/fragmented-block-gibbs-review.md)。该结论没有预先假定管族覆盖完整热态，也没有把补集等同于一个大块相；能量比较和全局覆盖仍需另证。

[谱桥补集定理](../work/bridged-complement-pressure.md)证明，当前适应构型的分块管仍遗漏具有正平面压力的实际区域。取 \(X_1\) 的每个相邻本征值间距小于 \(1\)、其余八个矩阵的算符范数小于 \(1/8\) 的开集 \(\mathcal U_N\)。块压缩与 Weyl 不等式证明，它与任何交织间距 \(r\ge2\)、法向分量满足所述小幅度条件的至少两块管均不相交，允许任意块子空间和空间旋转。在 \(\mathcal U_N\) 中再限制 \(R^2>NL_0^2\)，对每个固定 \(L_0,\beta>0\)，原 singlet Dirichlet 热迹仍满足

\[
\liminf_{m\downarrow0}\liminf_{N\to\infty}
\frac{\log Z^D_{\mathcal U_N\cap\{R^2>NL_0^2\},N,m}(\beta)}{N^2}
\ge\sup_{\substack{K\in\mathbb N\\K\ge K_0}}
\left\{\frac{s_F}{K}-\frac{27\beta}{4K^{4/3}}\right\}>0.
\]

这里 \(K_0\ge2\) 为一个绝对有限整数。构造在有限个宏观块间插入有限个秩一谱桥，填平所有大的相邻谱隙；桥相关的完整动能、四次势、Yukawa 与 Gauss 角动量只增加 \(O(N)\) 能量，宏观块的指数 singlet 标签完整保留。统一横向 gauge 不变截断保证真实支撑，见 [独立复核](../work/bridged-complement-review.md)。因此不能把这些管遗漏的整个外部区域当作零压力余项。该正下界不等于完整压力，也不证明其 Gibbs 概率有正极限；质量门槛依赖固定的 \(L_0\)，与上述固定质量径向尾定理相容。

[有界横向热迹定理](../work/bridge-trace-control.md)现直接控制上述稠密谱区域及其更大邻域。令 \(\mathcal C_{N,L}=\{\sum_{I=2}^9\operatorname{Tr}X_I^2<NL^2\}\)，则原完整 singlet Dirichlet 热迹满足

\[
Z^D_{\mathcal C_{N,L},N,m}(\beta)
\le2^{8(N^2-1)}
e^{(4\sqrt2\beta L+L^2/\beta)N^2}
\frac{e^{-\beta m(N^2-1)/2}}
{\prod_{j=2}^N(1-e^{-j\beta m})}.
\]

\(X_1\) 的幅度、全部谱隙和碰撞均不受限制。证明在原二次型核上去除余维三的碰撞集，使用精确单矩阵谱坐标，保留完整角动量平方后才丢弃其正项。纵向 fermion 下端点抵消八个横向矩阵的振子零点能；有界域 Mehler 积分对包括零频率在内的所有频率一致。固定 Dirichlet 纤维投影完成无限维热迹比较，见 [独立复核](../work/bridge-trace-control-review.md)。在 \(\max_{I>1}\|X_I\|_{\rm op}<1/8\) 的柱域内，谱桥压力下界再结合凸性给出实际 Dirichlet 能量的先秩后质量上包络 \(2+16\log2/\beta+1/(2\beta^2)\)。这是该柱域的全态上界，尚不是完整空间的能量界；在每个可选纵向方向之外都具有无界归一化横向半径的构型仍需控制。

[谱滤波热迹定理](../work/spectral-filter-heat.md)进一步允许高频横向矩阵分量有任意幅度。取偶光滑 \(\phi=1\) 于 \([-2,2]\)、\(\phi=0\) 于 \(\mathbb R\setminus(-3,3)\)，对固定 \(L,r,\beta>0\)，区域

\[
\mathcal B_{N,L,r}=\left\{\sum_{I=2}^9
\|\phi(\operatorname{ad}_{X_1}/r)X_I\|_{\rm HS}^2<NL^2\right\}
\]

的完整 singlet Dirichlet 热迹有质量无关的先秩后质量压力上包络。显式界只保留 \(N-1\) 个纵向坐标的红外因子，允许全部碰撞与稠密谱桥。证明对任意根子集使用普通湮灭算符吸收完整高频 Yukawa 项，保留精确零点能抵消，再对所有根掩码作 gauge 不变 IMS 定位。其 \(2^{N(N-1)/2}\) 个标签有明确的 \(O(N^2)\) 代价，只有 IMS 误差是次广延；见 [独立复核](../work/spectral-filter-heat-review.md)。该区域严格包含有界横向柱域，仍未覆盖低频横向半径任意大的补集，也未构成全空间的受控覆盖。

[全方向横向补集定理](../work/global-transverse-control.md)已证明有界横向柱域遗漏的区域具有正的实际 singlet Dirichlet 压力。令 \(G_{IJ}(X)=N^{-1}\operatorname{Tr}(X_IX_J)\)，对任意固定 \(L,\beta>0\)，

\[
\liminf_{m\downarrow0}\liminf_{N\to\infty}
N^{-2}\log Z^D_{\{\lambda_{\min}(G)>L^2\},N,m}(\beta)
\ge\sup_{M\in\mathbb Z,\ M\ge2}
\left[\frac{s_F}{M^9}-\frac{27\beta}{4M^{12}}\right]>0.
\]

九维网格上的有限个宏观块通过真实全局法向等距映射实现；整个指数内部 fermion singlet 标签空间均被保留。新的角动量算符压缩界对任意内部标签成立，补齐旧纯 Gaussian fermion 假设之外的几何能量。支撑条件包括全部量子涨落，极限依次为完整秩序列下极限、去质量下极限。见 [独立复核](../work/global-transverse-control-review.md)。这甚至排除了把允许自适应选取八个纵向空间方向后的整个补集当作零压力余项；尚未证明其完整 Gibbs 概率、匹配上界或全局热极限。

[全局标量比较障碍](../work/global-scalar-comparison-obstruction.md)还确定了直接延伸柱域比较的失败机制。若舍去横向四次势与完整正角动量平方，并把横向 Yukawa 换成已知线性范数下界，所得明确标量比较算符 \(L_{N,m}\) 满足

\[
\frac{m^2}{N^2}\log\operatorname{Tr}e^{-\beta L_{N,m}}
=16\beta(1-N^{-2})+O_\beta(m^2\log(1/m)),
\]

误差对全部 \(N\ge2\) 一致。保留完整 Yukawa、仍舍去这两项 bosonic 项的比较算符也有至少 \(32\beta/(3m^2)+O_\beta(1)\) 的秩压力下界。大幅度交换横向中心与被保留的正质量势产生了该人工负能井；精确计算比较迹或仅恢复 fermion 算符不能消除它。见 [复核](../work/global-scalar-comparison-review.md)。这些是**上比较算符自身**的发散，不推出原 BFSS 热迹发散，也不否定保留遗漏项的其他上界。

[全局精确标量化简](../work/scalar-fermion-heat-reduction.md)保留原来的全部动能与四次势，并对每个正质量证明

\[
Z_{N,m}(\beta)\le
\operatorname{Tr}_{\rm bos,sing}e^{-\beta\mathcal A_{\beta,N,m}}
\le2^{8d}\operatorname{Tr}_{\rm bos,sing}e^{-\beta\mathcal H^{\min}_{N,m}},
\quad
\mathcal A_{\beta,N,m}=T+V+M_m-\beta^{-1}\log\operatorname{Tr}_{\mathcal F_N}e^{-\beta F(X)},
\quad
\mathcal H^{\min}_{N,m}=T+V+M_m+\lambda_{\min}F(X).
\]

带 gauge 插入的 Schatten Hölder 估计保留标量 singlet 投影，无需 fermion 路径权重为正。利用完整环境超荷正性与平滑 Gibbs 纯化，另证明 \(\mathcal H^{\min}_{N,m}\ge-C_*d\) 对全部 \(m\ge0\) 成立，其中 \(C_*=90(2\log2/15)^{2/3}\)；\(\beta\ge(2\log2/15)^{1/3}\) 时 \(\mathcal A_{\beta,N,m}\) 也有同一下界。关键纯化导数平方和至多为 \(30s^2d\)，不需要 fermion 谱隙。见 [完整复核](../work/scalar-fermion-heat-reduction-review.md)。这个稳定性结论针对精确 fermion 势；另给出的更低惯性替代势未由此获得质量无关下界。

该标量化简也对任意外部表示给出 \(Z_R\le(\dim R)\operatorname{Tr}_{\rm bos,sing}e^{-\beta\mathcal A_\beta}\)。若指定 gauge 不变区域中整个伴随惯性 \(S(X)=\sum_I\operatorname{ad}_{X_I}^2\ge r^2I\)，则 \(V\ge Nr^2|X|^2/4\)，进一步得到 \(Z_R^D\le(\dim R)e^{C_{\beta,r}N^2}\)，对所有 \(m\ge0\) 一致，且不限制矩阵幅度。这里使用的是全伴随谱隙，不能由单矩阵根间距或小本征值比例界代替。精确标量算符的全局低能态计数、低惯性补集和质量一致的完整热迹上界仍未解决；也不能对依赖 \(\beta\) 的比较算符求导来识别原 Gibbs 能量。

[精确标量的对数定位](../work/scalar-logarithmic-localization.md)现把前述分区用于 \(\mathcal H^{\min}_{N,m}\) 与精确软势 \(\mathcal A_{b,N,m}\)。使用稳定性平移仅为证明非负形式，最终保持所有物理算符不变。令 \(d=N^2-1\)，则

\[
W_N^{\log}\le\varepsilon_N\mathcal H^{\min}_{N,m}
+B_N^{\min},\qquad
B_N^{\min}=C_N+\varepsilon_N C_*d=O(N^{-1}),
\qquad m\ge0.
\]

对固定软势参数 \(b>0\)，同一估计的加性项为 \(C_N+\varepsilon_N(C_*+8\log2/b)d\)。证明区分软势参数与热时间；取原热时间为 \(\beta\) 后，谷区软势参数可改为 \(\beta_N=\beta/(1+\varepsilon_N)\)，其势差一致为 \(O_\beta(N^{-1})\)。体区标量迹无额外 fermion Hilbert 因子，但软势的熵偏移必须保留；与外部定位前因子相乘后，体区系数精确等于 \(2^{8d}e^{\beta_NB_N^{\min}}\)。见 [二十式复核](../work/scalar-logarithmic-localization-review.md)。同质量的全局上比较现在只剩同一个对数谷区中的标量 singlet 热迹；该迹尚未受控，软势参数比较也没有消去热时间的改变量。零质量结论仍允许无穷热迹。

[秩二精确标量热迹](../work/su2-scalar-heat.md)给出一个完整的固定秩结果：对每个 \(\beta>0\)，

\[
\lim_{m\downarrow0}m^9
\operatorname{Tr}_{\rm bos,sing}e^{-\beta\mathcal H^{\min}_{2,m}}
=\frac12\beta^{-9}.
\]

新的矩阵迹范数引理把真实 fermion 最小值的横向偏移控制为二次项，使全部快振子只付出 \(O(r^{-2})\) 的零点能余量。完整物理坐标、Weyl 投影、所有快模及全空间覆盖给出上界；实际标量 singlet 等距试探空间和方盒计数给出匹配下界，允许标量算符存在负本征值。见 [三十四式复核](../work/su2-scalar-heat-review.md)。同一构造证明 \(\mathcal H^{\min}_{2,0}-\delta H_b\) 对每个 \(\delta>0\) 均在紧支撑标量 singlet 核心上无下界，故不能由标量稳定性直接保留固定正份额的 confining bosonic Hamiltonian。该固定秩结论没有建立对秩一致的热上界或题面的极限。

另有两项针对全局比较路线的精确限制。[方向超荷恒等式](../work/directional-supercharge-comparison.md)在原完整算符上给出 \(T_\perp+V+F_1+\frac78F_\perp\ge0\)。但对所定义的常系数加权超荷正组合，即使混合空间旋转，若动能与四次势的系数不超过原预算，同时完整保留 Yukawa 系数，迹不等式的等号条件迫使回到原超荷平方和，不能留下额外动能预算；见 [复核](../work/directional-supercharge-review.md)。该限制仅针对这类正组合，并非一般热迹比较的不可能性定理。

[全幅度冻结纤维反例](../work/normal-fiber-cone-obstruction.md)则给出显式 \(SU(3)\) 背景，所有原根频率均为 \(2R\)，但固定仿射法向纤维含有第二个交换构型。完整四次势与 fermion 项保留后，该纤维上仍有紧支撑试探态满足能量 \(\le-38R+201\)。新构型的 fermion 能量为 \(-144R\)，而原固定纤维限制的 boson Hessian 零点能仅为 \(106R\)。见 [独立复核](../work/normal-fiber-cone-review.md)与[精确矩阵证书](../work/check-normal-fiber-cone.py)。这排除局部法向纤维定理向全部幅度的直接推广；它没有包含完整物理慢动能和轨道几何，不是原非负 BFSS 的反例，也不决定该区域的 Gibbs 权重。

现在已确定**固定秩 \(N=2\) 的完整红外热迹、谱计数和热能量极限**。对每个固定 \(\beta,u>0\)，

\[
\lim_{m\downarrow0}m^9Z_{2,m}(\beta)=128\beta^{-9},
\qquad
\lim_{m\downarrow0}m^9\operatorname{Tr}_{\rm singlet}\mathbf1_{[0,u]}(H_{2,m})=\frac{128u^9}{9!},
\qquad
\lim_{m\downarrow0}E_{2,m}(t)=\frac94t.
\]

这些结论针对原完整 singlet Hamiltonian，未作能量减除。下界保留九维慢变量和全部 \(256\) 个 Cartan fermion 态；上界用自适应主色轴、完整快变量热迹及全空间 IMS 覆盖，并保留 Weyl 投影的 \(1/2\) 因子。热迹收敛通过正谱测度和凸性分别推出谱计数与能量收敛；相对热迹和相对谱计数也有精确极限。见 [谱与热极限定理](../work/relative-spectral-bound.md)、[全局上界](../work/su2-global-heat-upper.md)、[匹配下界](../work/su2-infrared-count.md)和[独立复核](../work/su2-global-heat-review.md)。**这里先固定 \(N=2\) 再去质量，尚不控制题面要求的先取大 \(N\) 极限，也不构成对题面的否定。**

新的 [带电 \(SU(2)\) 红外定理](../work/su2-charged-infrared.md)把上述完整空间结果扩展到实际规范表示重数迹。每个固定整数自旋 \(\ell\) 都满足 \(m^9Z_\ell(\beta,m)\to128\beta^{-9}\)，并有对 \(\ell\) 和 \(0<m\le1\) 一致的 \(Z_\ell/[(2\ell+1)Z_0]\) 上界。因此当非负权重满足 \(\sum_\ell(2\ell+1)a_\ell<\infty\) 时，可交换极限与表示求和；例如归一化的 \(\sum_\ell e^{-2s\ell}Z_\ell/(2\ell+1)\) 趋于 \(e^s\operatorname{arctanh}(e^{-s})\)。实际秩二内部块与 \(2+1\) 参考快模精确配对后，去质量领先因子是完整快模的最大环面不变量计数，起始项为 \(1+512q^2\)，而仅取快模 singlet 的因子为 \(1+256q^2\)。见 [完整复核](../work/su2-charged-infrared-review.md)。这保留了真正带电内部扇区，但仍是固定秩结论；参考配对并非相互作用秩三物理管的精确热迹。

对每个一般固定秩，新的 [全 Cartan 红外下界](../work/fixed-rank-cartesian-infrared.md)已保留全部九个空间方向。令 \(k=9(N-1)\)，则

\[
\liminf_{m\downarrow0}m^k\operatorname{Tr}_{\rm singlet}\mathbf1_{[0,u]}(H_{N,m})
\ge\frac{256^{N-1}u^k}{N!\,k!},
\qquad
\liminf_{m\downarrow0}m^kZ_{N,m}(\beta)
\ge\frac{256^{N-1}}{N!\,\beta^k}.
\]

证明在正则交换流形的真实法向管内构造精确 singlet 等距嵌入；缩小快变量管径后，完整度量误差仍不破坏横向零点能抵消。有限 Dirichlet 方盒计数再给出全部 Cartan fermion 重数和 Weyl 因子。见 [独立复核](../work/fixed-rank-cartesian-review.md)。\(N>2\) 时匹配上界仍未建立，常数未对秩一致。同一记录还证明带任意有限外部表示的 \(SU(2)\) 内部球热迹至多为 \(C_\beta\dim(\mathcal R_+)(1+L)^9\)，但它尚不控制与其他块的相互作用。

新的 [动量空间酉变换试探态](../work/unitary-momentum-trial.md)在保留完整 fermion singlet 熵的同时，给出了严格的混合态能量改善。令 \(M_N\) 为完整 fermion singlet 维数；在频率二的 Gaussian 动量波函数上施加 \(U_\tau(P)=e^{i\tau F(P)/(2N)}\)，取固定 \(\tau=10^{-3}\)，则对每个 \(N\ge2\)、\(0<m\le1\)，

\[
S(\rho_\tau)=\log M_N,
\qquad
\langle H_{N,m}\rangle_{\rho_\tau}
\le(N^2-1)\left(\frac{27}{4}+\frac{9m^2}{8}-\frac1{100}\right).
\]

该变换保持正交性、熵和动能不变；精确 singlet 二阶矩给出线性 Yukawa 增益，酉 Duhamel 展开控制质量势及四次势的高阶误差。它改善了实际压力和谱计数下界，但平均能量界并不等于整个试探空间的一致能量界，且阈值仍为正。见 [四次势证明](../work/unitary-quartic-control.md)和[独立复核](../work/unitary-momentum-review.md)。

此前已补齐**完整九矩阵 Yukawa 指数相关态的归一化四次势估计**。对任意初始 fermion singlet 密度矩阵，令 \(\rho_\tau\) 为以频率 \(\omega\) 的 Gaussian 波函数和 \(e^{-\tau F/2}\) 构造的正规化相关态。现在已证明

\[
\left|\langle V_B\rangle_{\rho_\tau}-\frac{9(N^2-1)}{\omega^2}\right|
\le\frac{2\cdot10^{11}}{\omega^3}(N^2-1)\tau^2,
\qquad |\tau|\le\frac{\sqrt\omega}{144}.
\]

这是真正对秩一致的固定参数区间，保留了 singlet 投影和实际归一化分母。证明先用单粒子 Clifford 比较、Lipschitz 延拓和带有界漂移的 Gaussian 耦合控制本征值尾部，再用 singlet Ward 恒等式及 Gaussian Poisson 恒等式控制四次势增量。见 [归一化尾部定理](../work/quartic-transport-bound.md)、[四次势增量](../work/normalized-quartic-control.md)和[独立复核](../work/quartic-transport-review.md)。结合此前的熵、动能、质量势及 Yukawa 界，完整混合相关态已有完整能量／熵估计。指定纯 Gaussian fermion 真空的常数可降为 \(2\cdot10^8\)，并可证明固定小正相关参数下总能量严格降低；这个数值很弱的变分改善没有建立目标低能熵或任何完整热极限。

固定正质量的压力方面，已证明**完整 singlet 热压力的有限振子截断误差对所有秩一致趋零**。令 \(Q_N=P^2/(2N)+Nr^2/2-9(N^2-1)/2\)，把原 Hamiltonian 压缩到 \(Q_N\le KN^2\) 的完整 singlet 子空间，并保留所有相容的 fermion 态。其归一化压力 \(p_{N,m}^{(K)}\) 满足

\[
0\le p_{N,m}(\beta)-p_{N,m}^{(K)}(\beta)
\le C_{m,I}\frac{1+\log K}{K},
\qquad N\ge2,\quad\beta\in I\Subset(0,\infty),
\]

其中 \(m>0\) 固定、\(K\) 充分大，常数与秩无关。因此，若每个固定截断下的秩极限存在，就能推出原连续 Hilbert 空间的压力极限；更弱地，只需截断压力的秩上、下包络之差随 \(K\) 趋零。证明控制了振子截断边界的量子误差和被舍弃分支的熵，见 [有限截断定理](../work/planar-variational-route.md)和[独立复核](../work/galerkin-review.md)。**截断模型的秩极限仍未证明**，质量趋零时常数可能发散，且每个温度的能量极限仍需可微性或独立论证。

[颜色维数加权秩比较](../work/degree-weighted-rank-comparison.md)给出适用于全部 \(N\ge n\ge2\) 的全局关系。记 \(\Pi_N=(N^2-1)^{-1}\log Z^s_{N,m}\)、\(x=n/N\)，则固定质量和紧逆温度区间上，

\[
\Pi_N\le\Pi_n+B_{N,n}+\frac{\Lambda_{m,I}}n,
\qquad
B_{N,n}=\frac{\sum_\lambda p_\lambda a_\lambda+\chi_A}{n^2-1}
+\frac{\beta(1-x)}{N^2-1}\langle D_{N,x}\rangle_{\rho_N}.
\]

缺陷公式用于 \(N>n\)，并规定 \(B_{n,n}=0\)。这里 \(p_\lambda\) 是实际 Gibbs 角块电荷分布，\(a_\lambda=\log[Z^{\rm mult}_{n,m,\lambda}/(d_\lambda Z^s_{n,m})]\)、\(\chi_A=H(p)+2\mathbb E\log d_\lambda\)，而 \(D_{N,x}=W_N-V_N-F_N/(1+\sqrt x)\) 中的非负四次项 \(W_N\) 有明确表达。所有温度和质量保持原值，表示维数分母也保留。熵证明对重叠颜色角块使用条件强次可加性，并用仅供证明的纯中心因子控制 Cartan 余项；完整 CAR 边缘态和可数电荷求和均已复核。若能证明 \(\sup_{N\ge n}(B_{N,n})_+\to0\)，就可推出完整压力序列收敛；该联合缺陷界仍未证明。颜色维数与题面 \(N^2\) 归一化的差仅为 \(O(N^{-2})\)。见 [独立复核](../work/degree-weighted-rank-comparison-review.md)。

[实际 Gibbs 熵缺口](../work/gibbs-corner-entropy-gap.md)进一步证明，对所有 \(N>n\ge2\)，电荷标签熵和电荷退相干的熵增均为 \(O_{m,I}(n\sqrt{1-n/N})\)。证明使用精确平均 Casimir 与最高权配分和，因此归一化后的误差对全部较大秩一致为 \(O(1/n)\)。颜色覆盖的熵余量精确分解成七项非负量，其中五项归一化总和至多为 \(2\Lambda/n\)。保留扇区相对熵 \(R_{\rm sec}\)、表示载体熵 \(L_A=\mathbb E\log d_\lambda\) 和两个重叠角块条件熵缺口 \(J=J_E+J_C\)，得到

\[
\Pi_N-\Pi_n=\mathcal K_{N,n}+e_{N,n},
\qquad |e_{N,n}|\le\frac{C_{m,I}}n,
\qquad
\mathcal K_{N,n}
=\frac{\sum_\lambda p_\lambda a_\lambda+2L_A-R_{\rm sec}}{n^2-1}
+\frac{\beta(1-x)}{N^2-1}\langle D_{N,x}\rangle
-\frac{J}{\gamma(N^2-1)},
\quad \gamma=\frac{n(n-1)}{N(N-1)}.
\]

因此 \(\sup_{N\ge n}(\mathcal K_{N,n})_+\to0\) 与完整压力序列收敛等价；这里规定 \(\mathcal K_{n,n}=0\)。该判据保留了尚未控制的载体熵、重叠相关和相互作用补偿，不是收敛证明。见 [全部二十八式复核](../work/gibbs-corner-entropy-gap-review.md)。

[实际电荷尾界](../work/charge-carrier-tail.md)现对所有较大原始秩一致控制这个组合中的高 Casimir 部分。中心中性表示满足 \(\log d_\lambda\le n^2g(C_\lambda/n^3)\)，其中 \(g(v)=(1+v)\log(1+v)-v\log v\)。实际角块的 \(\mathbb E C_\lambda\le cn^3\) 因而给出

\[
\frac1{n^2}\mathbb E\!\left[\mathbf1_{\{C_\lambda>rn^3\}}\log d_\lambda\right]
\le\frac cr g(r),\qquad r\ge c.
\]

将维数保留在 \(a_\lambda+2\log d_\lambda=\log(d_\lambda Z_\lambda^{\rm mult}/Z_n^s)\) 内，其完整带权电荷项的单侧截断误差进一步降为 \(Bn^2c/r\)。所有实际概率均保留，没有对带电扇区取上确界。见 [十七式复核](../work/charge-carrier-tail-review.md)。这把尾部误差控制在自然 \(n^3\) Casimir 尺度以上，尚未控制留下的主体与相互作用、重叠熵之间的补偿。同一完整 Gaussian 参考的精确电荷分布具有 \(O(n)\) 标签熵和正的 \(n^2\) 级载体熵；对该参考，优化 soft Casimir 惩罚并支付其精确一阶矩仍保留完整投影代价。这是参考算符的结论，未下传为相互作用 BFSS 的下界。

[相对熵整理](../work/gibbs-corner-relative-entropy.md)还把保留标签项后的组合精确写成 \(\sum_\lambda p_\lambda a_\lambda+\chi_A-R_{\rm sec}=\log(Z_n^a/Z_n^s)-D(\widehat\rho_A\Vert\gamma_n^a)\)，其中 \(a\) 表示完整环境空间，\(\widehat\rho_A\) 是实际伸缩角块态。数据处理、完整投影向子群投影的松弛和边界参考态比较均未给出所需方向的额外补偿，见 [独立复核](../work/gibbs-corner-relative-entropy-review.md)。[实际 Gibbs 插值](../work/gibbs-corner-interpolation.md)构造了稳定的正向耦合路径，但其相对熵恒等式给出的是相互作用缺陷的下界；反向路径含负四次项并无下界。一个有限维 Gibbs 例子说明现有一般信息论条件不能保证所需抵消，未被用作 BFSS 反例。见 [十八式复核](../work/gibbs-corner-interpolation-review.md)。

[精确角块耦合流](../work/corner-coupling-flow.md)给出了上述相互作用项的来源。对 \(T+M+vV+\xi F+uW\)，自然角块伸缩的可观测量流为 \((v,\xi,u)\mapsto(xv,\sqrt x\,\xi,u+(1-x)v)\)，并满足半群律。实际 Gibbs 的伸缩变分恒等式保留 \(W\)，未使联合缺陷自动消失。逆向匹配物理点需要 \(u=-(1-x)/x<0\)，对应形式在真实光滑 singlet 上无下界。另一族能量为 \(O(N^2)\) 的物理 singlet 给出精确压缩能量超额 \((1-x)(n^2-1)\)，排除仅由不变性与现有矩界推出普适次广延误差；它没有确定实际 Gibbs 的误差。见 [完整复核](../work/corner-coupling-flow-review.md)。

[角块伸缩余量](../work/corner-dilation-slack.md)精确优化实际 Gibbs 角块的单参数 boson 伸缩，保留有符号 Yukawa 项、所有电荷概率和熵。得到的功提取量由伸缩导数的平方上下控制，固定质量下为 \(O((1-n/N)^2N^2)\)；它给出扇区相对熵的下界。完整组合缺陷在精确改写后不变，故不能把这一功量重复计为新的独立抵消。见 [二十二式复核](../work/corner-dilation-slack-review.md)。

[Gram 分区比较](../work/gram-cell-coupling-reduction.md)将实际空间 Gram 矩阵按 \(1/n\) 网格分区，保留外部分支，定位动能为 \(O_K(1)\)、标签熵为 \(O_K(\log n)\)。实际角块的逐分支优化伸缩从原扇区相对熵提取完整功量，同时保留输出相对熵。在精确有界 Dirichlet 径向域内，同一分区将 \(W_n\) 替换为各向异性二次势和修正四次势，未丢弃分区边界；归一化压力误差为 \(O((1+\log n)/n^2)\)。直接作用于原始完整 singlet Gibbs 态时，变分最优性给出平均提取功 \(O(\log N)\)，进而内部活跃分支的平均绝对 virial 余量至多为 \(C_{m,I,K}N\sqrt{1+\log N}\)。此结论无需 Gram 集中，却不能直接转移到带电角块。见 [二十六式复核](../work/gram-cell-coupling-reduction-review.md)。

[实际 Gaussian Gram 条件化](../work/gaussian-gram-conditioning.md)进一步用连续高斯乘子及可数箱保留全部物理分支，无需外部截断。分辨率 \(\epsilon\) 下，精确 IMS 代价为 \(e_\epsilon=5\langle R^2\rangle/(2N^3\epsilon^2)\)，平均 Gram 平方误差至多为 \(225\epsilon^2/2\)；同一遗忘通道在每个颜色切割上都是乘积酉混合，其熵增至多为 \(\beta e_\epsilon\)。取 \(\epsilon=1/n\)，原完整秩比较表达式的平均改变量统一为 \(O_{m,I}((1+\log n)/n^2)\)，对全部 \(N>n\) 成立。联合相对熵逐支使用自己的实际条件边界参考；完整物理反演与伸缩共用一个 \(O_{m,I}(1+\log n)\) 功预算，平均绝对 virial 余量为 \(O_{m,I}(N\sqrt{1+\log n})\)。见 [四十五式完整复核](../work/gaussian-gram-conditioning-review.md)。装配后的角块上比较保留输出相对熵、载体、电荷热项、重叠相关与剩余能量，其组合仍未获得趋零的上界。

[加钉 Gibbs 比较](../work/gaussian-pinned-gibbs.md)把完整 Gaussian 分支与真正的物理 Gibbs 族联系起来。取 \(U_j=\kappa N^2\|Q-\epsilon j\|_{\mathrm F}^2\)、\(r_j=Z_j^{\rm pin}/\sum_k Z_k^{\rm pin}\)，则实际分支满足

\[
D(p\Vert r)+\sum_jp_jD(\rho_j\Vert\Gamma_j^{\rm pin})
\le45\log\!\left(1+\frac{\sqrt\pi}{\epsilon N\sqrt{\beta\kappa}}\right)
+\beta e_\epsilon+\frac{225}{2}\beta\kappa N^2\epsilon^2.
\]

在 \(\epsilon=1/n\) 时，右侧除以 \(N^2\) 对全部 \(N>n\) 一致为 \(O_{m,I,\kappa}(n^{-2})\)；同一加钉配分函数之和与原压力也有这个精度。标签相对熵保留在左侧，记录熵在上界中精确消去。取足够强的固定钉势还使原本无下界的负 \(W\) 反向耦合稳定，从而将实际相互作用缺陷上界化为按原分支概率加权的反向热自由能差及上述次广延误差。见 [十二式完整复核](../work/gaussian-pinned-gibbs-review.md)。这些加权热差尚未估计；真实加钉全秩态的角块边际也未被证明接近低秩 Gibbs 态，故尚未得到跨秩压力比较。

[角块 Gram 钉扎传递](../work/corner-gram-pin-transport.md)给出精确四阶 Haar 估计：令 \(\alpha=(n^2-1)/(N^2-1)\)、\(x=n/N\)，则 \(\mathbb E_U\|Q_A-\alpha Q\|_{\mathrm F}^2\le32\alpha^2(1-x)(\operatorname{tr}Q)^2/n\)。由此，把原钉势分成角块与边界钉势，在实际完整分支上的平均附加代价为 \(O(n)\)。取 \(\epsilon=1/N\)，原加钉记录相对熵为 \(O(1)\)，分离后的真实物理 Gibbs 参考因此满足对全部 \(N>n\) 一致的角块归一化 \(O(1/n)\) 数据处理界，并保留新的标签相对熵。完整带电热项与相对熵组合还可在同一精度替换为真正的低秩规范钉扎参考；热对数与两类余项必须一起替换。见 [二十七式完整复核](../work/corner-gram-pin-transport-review.md)。分离的完整物理参考与规范低秩参考仍是不同对象，原四次势、Yukawa 耦合及 Gauss 约束尚未因此分解。

[物理分离钉势](../work/physical-separated-pin.md)进一步计算混合四阶 Haar 矩，证明分离钉势在完整 singlet 形式域上精确等于一个规范不变四次多项式。其非负附加势满足更具体的点态界

\[
\mathcal W_{N,n}\le\kappa\left[15(\operatorname{tr}Q)^2+
\frac{13n}{N^2}\operatorname{Tr}\left(\sum_I X_I^2\right)^2\right].
\]

若能将实际 Gibbs 的最后一个单迹矩改善到 \(O(N)\)，分离代价、完整记录散度便都是 \(O(1)\)，角块归一化误差为 \(O(n^{-2})\)。这个新矩界尚未证明；[十三式完整复核](../work/physical-separated-pin-review.md)还给出真实 singlet 的非 Gibbs 例子，说明已有半径矩和 \(O(N^2)\) 能量界本身不足以推出它。[实际 Gibbs 三次 Ward 推导](../msg/single-trace-moment-response18.md)已用单调谱正则化严格保留量子修正、完整费米子力与加权动能应力；新的精确电流界可吸收进质量项，但所需的应力上界或同秩谱尾概率仍未获得，见 [独立复核](../msg/single-trace-moment-review18.md)。精确规范平均仍保留原相互作用，未把物理参考分解为张量积。

[细分辨率加钉秩比较](../work/fine-pinned-rank-comparison.md)进一步证明，\(\epsilon=1/N\) 下原完整秩表达式具有对所有 \(N>n\) 一致的单向 \(O(1/n)\) 条件化上界；\(O(\log N)\) 标签熵仅除以全秩维数，实际电荷信息项保持负号。完整记录的 \(O(1)\) 散度预算又把扇区和联合相对熵余项精确分解为真实加钉边际的模期望与非负余量，该余量除以 \(n^2-1\) 为 \(O(n^{-2})\)。装配式保留全部载体、电荷热项、实际条件边界、重叠相关和有符号相互作用；同步输运实际态与参考态时，角块提取功与模期望变化精确抵消。见 [二十七式完整复核](../work/fine-pinned-rank-comparison-review.md)。尚未控制的是这些真实模期望与原相互作用的完整组合，不能由小的参考余量推出跨秩压力唯一性。

[加钉响应控制](../work/pinned-susceptibility-control.md)通过两个正钉扎强度的比较，在原实际标签律下证明真实加钉参考的平均钉势为 \(O(1)\)。将 Gram 二次源吸收到平移后的正钉势，并保留其标量热对数修正，得到宽度 \(O(N^{-1})\) 的源区间上 \(O(N^2)\) Kubo–Mori 协方差及 \(O(N^2|h_1-h_0|^2)\) 双向相对熵界；相邻秩的角块归一化误差可求和。Yukawa 耦合的对应二阶余项目前只在系数积分后满足广延界，由此获得同一几乎处处系数上的整条链可求和性，不能排除物理系数一为例外。返回系数一的现有连接公式仍付出一阶代价；完整 CAR 展开把缺少的上界具体化为一个分支内中心化四费米子项。见 [二十五式完整复核](../work/pinned-susceptibility-control-review.md)。这控制了指定参考余项，未控制完整热差、模期望与相互作用的组合，也未证明压力或能量极限。

[物理 Yukawa 条件化](../work/pinned-yukawa-instrument.md)另以宽度 \(N\) 的谱 Gaussian 直接记录完整 Yukawa 算符。其矩阵 Kraus 算符的反 Hermitian 联络一般非零；精确动能公式保留该项。电流 Casimir 界与二次 Clifford 共轭的单粒子频率界将实际 Gibbs 测量功控制到 \(O(\sqrt N)\)。由此，完整输入记录散度和宽度 \(O(N^{-1})\) 的有限 Yukawa 源余项分别为 \(O(\sqrt N)\)，相邻秩归一化后均为可求和的 \(O(N^{-3/2})\)，并覆盖物理系数一处的实际删除步长。见 [十八式完整复核](../work/pinned-yukawa-instrument-review.md)。新参考有额外 Yukawa 二次钉势，不能把这个结论称为原未加钉系统的广延响应界。该通道也未被证明跨颜色切割分解，故原角块电荷与熵传递不能直接沿用；下述联合定理另行处理删秩接口，热差和四次相互作用仍须控制。

[联合加钉秩比较](../work/joint-pinned-rank-comparison.md)现将 Gram 与完整 Yukawa 的联合测量直接接入原压力恒等式。两通道精确可交换，总测量功为原 Yukawa 功加 \(5\langle R^2\rangle/(2N)\)，仍为 \(O(\sqrt N)\)。新分支无需保持原角块电荷律：实际删去 \(k=N-n\) 个颜色的表示支撑，连同新分支的占据数矩，直接给出平均电荷 Shannon 熵至多 \((34k+1)\log(N+1)+2q_*k\)。保留原负 Cartan 项后，完整有符号熵修正的上界为

\[
\overline e_{N,n}\le
\frac{(34k+1)\log(N+1)+2q_*k}{n^2-1}
+\frac{\Lambda k}{n(N+1)}+\frac{\Lambda k}{N^2-1}.
\]

固定 \(k\) 时，该上界与原态条件化误差合为可求和的 \(O(N^{-3/2}+\log N/N^2)\)；一个真实联合钉扎记录预算还将模期望替换余量控制为可求和的 \(O(N^{-3/2})\)。新的带电热对数和条件边界项均从新分支重新证明可积，未沿用旧电荷概率。见 [三十式完整复核](../work/joint-pinned-rank-comparison-review.md)。有限 Gram–Yukawa 源步保留完成平方的全部标量及一阶热对数变化；只证明二阶余量小，不能据此消去一阶项。完整上比较仍保留带电热迹、表示载体、真实边界模期望、相互作用和重叠相关的主组合，尚无其充分符号或趋零上界。因此这里得到的是若干误差的可求和控制，不是压力极限或低温定律。

[联合 Yukawa 角块输运](../work/joint-yukawa-corner-transport.md)又将完整带电热迹和相对熵组合替换为标准低秩的联合加钉版本。实际角块钉势的平均成本仅为 \(O_k(1)\)，故归一化后的单向替换代价为可求和的 \(O_k(N^{-2})\)；非正的 singlet 热差仍保留。证明给出未伸缩 Yukawa 角块的精确 twirl 系数 \(a=n(n^2-1)/[N(N^2-1)]\)，并将平方偏差分解为标量项和明确的四费米收缩。联合测量对此分离成本的改变量仅为 \(O_k(1)\)。见 [十六式完整复核](../work/joint-yukawa-corner-transport-review.md)。所有平方先在环境空间形成再限制到 singlet，保留中间非 singlet 分量。此结果没有把真实参考边际等同于标准角块 Gibbs 态，也尚未估计加钉后的主比较组合。

新的 [一致 Yukawa 角块方差界](../work/uniform-yukawa-corner-variance.md)补齐了上述四费米上界，而且对全部 \(N>n\ge2\) 成立。相邻秩的纯投影协方差分成两个正交正分量；在完整 Fock 空间先对响应求和，再用加权 CAR 电流估计，可得环境算符方差上界。Haar 嵌套旗的矩阵鞅把它推广为

\[
\mathcal V_{N,n}(X)\le\frac{16C_*}{9}Na(1-a)R^2I,
\qquad
\mathcal B_F(N,n)\le\frac{16C_*\kappa_F}{9N}\langle R^2\rangle_\rho,
\qquad C_*=213888.
\]

实际联合通道保持半径均值，故固定正质量下的真实 Yukawa 分离代价为对两秩一致的 \(O(1)\)，除以 \(n^2-1\) 后为 \(O(n^{-2})\)。这里无需假定实际通道保持方差，也无需额外的原 Gibbs 四费米矩条件。见 [三十四式完整复核](../work/uniform-yukawa-corner-variance-review.md)。固定 Gram 强度下，完整分离仍受标量 Gram 的 \(O_k(N)\) 代价限制；真实分离边际的识别、一阶热差和主秩比较组合仍未闭合。

[弱 Gram 联合输运](../work/weak-gram-joint-transport.md)进一步取辅助参考强度 \(\kappa_G(N)=\kappa_0/\sqrt N\)，同时保持实际测量、全部标签与分支不变。原四阶半径矩足以使 Gram 分离成本变为 \(O(\sqrt N)\)；正钉势的晶格热和只新增 \(O(\log N)\) 对数成本。完整物理分离记录因此为 \(O(\sqrt N)\)，不再需要额外的单迹矩条件。直接积分中心化的一阶源插入，还给出原参考和分离参考各自的双向有限源散度 \(O(\sqrt N)\)，而粗 Hessian 估计对后者只给出 \(O(N)\)。源完成平方的标量项与一阶热差始终保留，未在两种参考间转移协方差界。

固定删除 \(k=N-n\) 后，完整分离记录、有限源步和源带内标准角块替换的归一化上界均为可求和的 \(O_k(N^{-3/2})\)；零源标准角块替换仍为 \(O_k(N^{-2})\)。可选的秩强度匹配也保留精确热差及其最终有利符号。另一个精确恒等式将源热差写为原 Gibbs 态的显式线性项，加两个实际条件散度之差；其余量由较大的端点预算控制。见 [二十二式完整复核](../work/weak-gram-joint-transport-review.md)。这些是已选参考的完整替换预算，不能重复相加；实际边界模期望、带电热迹与载体项、原相互作用、重叠及一阶压力项的主组合仍需估计，尚未证明压力或能量极限。

[依赖标签的 Gram 源](../work/label-dependent-gram-source.md)进一步允许源系数线性依赖无界的实际 Gram 中心。取 \(w(C)=[(\operatorname{tr}C)^2-\operatorname{tr}(C^2)]/2\)、\(\mathsf LC=(\operatorname{tr}C)I-C\)，源 \(hN[\langle\mathsf LC_j,Q\rangle-w(C_j)]\) 把中心变为 \((I-h\mathsf L/(2\kappa_GN))C_j\)。在明确的固定源带秩尾上，共同线性变换可逆，变形晶格仍只有对数热和成本。只用中心二阶矩和已选参考自身的钉势均值，就能证明 \(O(\sqrt N)\) 完整记录及双向有限源散度，无需标签四阶矩或可数二阶求导。

精确源 \(hNw(Q)\) 与上述源相差 \(hNw(Q-C_j)\)，可由相对钉势夹逼控制。其实际概率加权的绝对热对数差为 \(O(1)\)，精确 Gibbs 家族自身的钉势均值、完整记录和有限源散度仍为 \(O(\sqrt N)\)。精确记录继续使用正线性化钉势的标签分布，不归一化可能发散的完整精确源热和；全部源标量均保留。实际输入恒等式精确保留一阶项 \(N\langle w(Q)\rangle_\rho\)，仅把其余量控制为可求和的归一化预算。见 [三十三式完整复核](../work/label-dependent-gram-source-review.md)。原交换子势、Yukawa 项及完整主秩比较仍需联合估计。

[四次势测量](../work/quartic-potential-instrument.md)现把完整正交换子势 \(V\) 纳入实际物理条件化。径向截断的精确 IMS 恒等式先证明 \(R\psi\) 属于本征态的形式域，再由固定质量谱尾推出 \(\langle R^2V\rangle=O(N^3)\) 与 \(\langle\|\nabla V\|^2\rangle=O(N^4)\)。原始势宽 \(w_N=N^{5/4}\) 因而只增加 \(O(\sqrt N)\) 测量功。三个点态可交换通道保留全部真实标签和 singlet 支持；先实施 Yukawa 通道再实施两个标量通道，给出严格相加的工作量。新势标签只需一阶绝对矩，完整标签熵至多为 \((187/4)\log N+O(1)\)。见 [二十六式复核](../work/quartic-potential-instrument-review.md)。

新的正参考形式域为 \(\mathcal Q(H)\cap\mathcal Q(R^4)\cap\mathcal Q(V^2)\)。实际分支的中心化势平方控制了每个占据标签的形式域，但推导从未求和裸 \(V^2\) 或势标签二阶矩。正晶格热和、同一参考内的强度比较以及可数一阶求导给出 \(O(\sqrt N)\) 完整记录与 \(O(N^{-1})\) 势源步的双向有限散度；固定删除后的归一化预算可求和。全部完成平方标量和原态的一阶 \(V\) 热响应仍保留。新的全局势通道不保持角块独立旋转，故旧角块电荷概率不能直接沿用；此定理尚未提供新系综的完整秩接口或热极限。

[四次势角块方差](../work/quartic-corner-variance.md)现给出完整角块势的有限秩展开。记 \(P\) 为 Haar 秩 \(n=N-k\) 投影、\(Q=I-P\)，原系数为 \(N/4\) 的角块势满足 \(V_A=V-\operatorname{Tr}(QK)+\mathcal E_Q\)，其中 \(K=\frac12\sum_I\{X_I,\nabla_I V\}\)、\(\operatorname{Tr}K=4V\)，且 \(\|\mathcal E_Q\|_{L^2(P)}\le Ck^2R^4/N\)。完整均值仍为 \(\mathbb E_PV_A=\alpha x[xV+(1-x)W_N]\)，保留 Gram 项。精确投影协方差与余项的双向三角不等式给出实际原 Gibbs 方差 \(O_k(N^3)\)；在每个固定正删除数下，所需的 \(O_k(N^2)\) 界等价于尚未证明的 \(\langle\operatorname{Tr}(K-4VI/N)^2\rangle_\rho=O(N^4)\)。见 [完整推导与独立复核](../work/quartic-corner-variance-review.md)。

同批的 [实际 Gibbs 混合矩证明](../msg/quartic-corner-moment18.md)以径向截断和本征态 IMS 恒等式严格建立全部固定阶 \(\langle R^{2p}V^q\rangle_\rho=O(N^{p+2q})\)，包括 \(\langle V^2\rangle,\langle R^8\rangle=O(N^4)\)。它也补出原势标签二阶矩和已选参考的平均裸势平方矩；这些加强不是此前测量或可数一阶求导的前提。现有矩层级只能将响应矩阵平方界为 \(O(N^5)\)。显式 [尖峰与物理 singlet 构造](../msg/quartic-corner-spike18.md)具有相同的 \(H^2,V^2,R^8\) 阶数，而相邻角块方差为 \(\Theta(N^3)\)，故这些标量矩阶本身不足以闭合目标。该态不是规定的 Gibbs 态；它不否定实际热关联目标。新的势钉扎输运、完整主秩比较及热极限仍需证明。

[四次势力响应](../work/quartic-response-force.md)进一步在实际原 Gibbs 态中证明梯度与径向加权梯度的量子 Ward 恒等式，保留完整 Yukawa 导数、动能应力和量子散度修正。Gauss 只控制混合位置—动量阵列的电荷迹；精确空间分解为 \(\mathcal S_0=3\mathfrak a_0-\mathfrak s_0+\tfrac89\langle C_F\rangle\)，其中 \(C_F\le24N(N^2-1)\)，正反对称部分仍需控制。\(\mathcal S_0=O(N^3)\) 与未加权力平方 \(\langle|\nabla V|^2\rangle=O(N^3)\) 等价；现有标量混合矩与 Gauss 尚未证明这个改进。见 [二十式完整复核](../work/quartic-response-force-review.md)。

同一结果使用实际原热态的 Gaussian 径向尾，严格证明 \(\langle|\nabla V|^2\rangle=O(N^3)\) 足以推出 \(\langle R^2|\nabla V|^2\rangle=O(N^4)\)，进而得到目标角块方差 \(O_k(N^2)\)。径向外部余项指数小，固定正质量及紧正温度区间上的常数明确；没有声称去质量一致性。额外径向动能交叉项与 Yukawa 吸收余项均可按所需尺度处理。实际标量双交换子与 Kubo–Mori 恒等式提供等价表达，却未给出缺失的力平方上界；力判据只是响应目标的充分条件。

[四次势谱响应](../work/quartic-spectral-response.md)给出逐点最优常数的估计 \(\operatorname{Tr}K_0^2\le\operatorname{Tr}K^2\le288NB_5\le9216N^2A_8\)，其中 \(B_5\ge0\) 是沿 \(\delta X_I=P_0(X_I^5)\) 的完整四次势变分，\(A_8=\sum_I\operatorname{Tr}X_I^8\)。非交换矩阵证明保留全部三十六个无序方向对；固定 Clifford 块证明两个常数在全秩范围内最优。完整等变正则化流严格建立五次与七次物理 Gibbs Ward 恒等式，给出精确正量子修正和 \(O(N^2)\) Yukawa 吸收余项。见 [三十二式与完整域复核](../work/quartic-spectral-response-review.md)。

因此实际 \(\langle B_5\rangle=O(N^3)\)、更强的五次动能应力界 \(\langle\mathcal T_5\rangle=O(N^3)\)，或 \(\langle A_8\rangle=O(N^2)\)，各自足以改进角块方差；这些输入均未证明。七次应力减去正势响应后的上界与相应八次矩界等价，但五次差值只控制六次矩，不能恢复已减掉的 \(B_5\)。一般物理 singlet 的径向相位族保留 \(H^2,V^2\) 的 \(O(N^4)\) 阶数及所有固定径向矩，却使非线性动能应力变大，排除仅靠这些矩阶闭合应力层级。该族不是 Gibbs 反例。现有实际响应矩界仍为 \(O(N^5)\)，角块方差仍为 \(O_k(N^3)\)。

[完整缺陷秩比较](../work/complete-defect-rank-comparison.md)现将上述三通道与依赖标签的 Gram 源合并，给出原完整缺陷 \(K_{N,n}=(1-x)(W_N-V_N)-(1-\sqrt x)F_N\) 的实际记录与双向有限源定理。在固定删除的明确秩尾上，完整精确参考记录和源散度均为 \(O_k(\sqrt N)\)，精确源与线性化源的实际概率加权热差为 \(O_k(1)\)。实际输入恒等式为 \(\Theta(\lambda_1)-\Theta(\lambda_0)=-\beta\Delta\lambda\langle K_{N,n}\rangle_\rho+A(\lambda_1)-A(\lambda_0)\)，其中每个 \(A\) 非负并受完整记录预算控制。该式保留全部原缺陷及源标量，不为一阶压力差赋予符号。

同一定理对新三标签分支重新证明了占据数、颜色切割熵、对数级电荷熵、带电热对数和真实边界交叉熵的可积性。逐态的删除边界表示支持替代了任何旧电荷概率假设；带符号 Cartan 抵消仍给出 \(O_k(\log N/N^2)\) 上允许量。标准角块继续只加入 Gram 和 Yukawa 钉势，完整势钉扎保留在真实全秩参考中。联动替换角块热迹和相对熵后，所有辅助上允许量为可求和的 \(O_k(N^{-3/2}+\log N/N^2)\)，且只使用一次选定参考预算；见 [二十四式完整复核](../work/complete-defect-rank-comparison-review.md)。主比较仍显式含带电热迹与载体、真实角块及边界模期望、完整相互作用或其压力增量、重叠相关和带符号熵项。它们的联合上界尚未建立，故仍不能推出完整序列压力或能量极限。

[矩阵 Gram Hardy 界](../work/matrix-gram-hardy.md)通过正则化 \(\det(X^{\mathsf T}X+\epsilon I)^{-(d-10)/4}\) 直接在完整环境动能形式域证明 \(T_N\ge(N^2-11)^2\operatorname{tr}(Q^{-1})/(8N^2)\)，其中 \(Q_{IJ}=\operatorname{Tr}(X_IX_J)/N\)、\(d=N^2-1\)、\(N\ge4\)。结合 Gram 本征值不等式和原 bracket 四次势的点态界，任意有限 \(T_N,W_N\) 期望的态均满足

\[
\left(\frac{\langle T_N\rangle}{N^2}\right)^2
\frac{\langle W_N\rangle}{N^2}
\ge\frac{729}{16}\frac{N}{N+2}
\left(1-\frac{11}{N^2}\right)^4.
\]

该界无需 Gibbs 性、条件化或半径矩条件，并在逐分支任意标量伸缩后保持成立。物理 singlet Gaussian 序列使左侧趋于 \(729/16\)，故领先普适常数渐近尖锐；有限秩常数未声称最优。见 [十五式及完整形式域复核](../work/matrix-gram-hardy-review.md)。它不以原相互作用总能量控制动能；固定质量下可用的动能界仍未证明对去质量一致，正的 bracket 下界本身也没有确定完整秩比较的符号。

[条件角块能量下界](../work/conditional-corner-energy-floor.md)把这一伸缩不变乘积用于任意可数物理态系综，允许逐分支反演及完整标量伸缩。先优化原完整分支以获得精确 virial 后，其平均动能至多为 \(C_*=\bar t+2\sqrt{\bar t\bar e}+5\bar e/3\)。令 \(x=n/N\)、\(\bar b\) 为完整分支提取功除以 \(N^2\)，则优化后角块能量除以 \(\alpha N^2\) 相对于原完整能量的平均余量满足 \(\overline{\mathcal R}\ge(1-x)[\Phi_c(C_*)-\bar e]-x\bar b\)，其中 \(\Phi_c\) 是明确的正递减凸函数，普适分支常数可取 \(c\to729/16\)。Gaussian 系综有 \(\bar b/(1-x)=O_{m,I}((1+\log n)/n)\)，对全部较大秩一致。见 [二十六式、反演及常数代入复核](../work/conditional-corner-energy-floor-review.md)。正余量仍要求验证 \(\bar e<\Phi_c(C_*)\) 的实际定量间隔；该条件未在题面去质量、低温极限中建立，且正能量余量仍可能被完整带电熵项补偿。

[重叠载体补偿](../work/overlap-carrier-compensation.md)用保留有符号条件熵的偏置覆盖证明 \(J/[\gamma(N^2-1)]\ge\vartheta(2L_A+I_{\rm mult})/(n^2-1)-2\vartheta\Lambda/(n+1)\)。每个固定非平凡秩比例都有正的 \(\vartheta\)；保留嵌套覆盖余量后，\(n\ge N-n\) 时可取 \(\vartheta=\alpha\min\{1,(N-n)/(n-1)\}\)，等半分时趋于 \(1/4\)。保留实际条件边界态的联合相对熵满足 \(R_{\rm joint}=R_{\rm sec}+I_{\rm mult}+C_{\rm ch}\)。上述 Gram 通道保持该联合参考，因此从 \((1-\vartheta)R_{\rm sec}+\vartheta R_{\rm joint}\) 中提取功的系数仍为一，仅付对数定位与熵代价。见 [二十九式及嵌套覆盖复核](../work/overlap-carrier-compensation-review.md)。剩余载体项、带电热迹超额与相互作用缺陷尚无趋零的组合上界；三项新结果均未证明完整压力或能量极限。

[张量颜色放大](../work/tensor-color-amplification.md)另构造保留所有目标模式的环境态，使 \(n\mapsto kn\)、熵精确乘 \(k^2\)，并可精确保留 \(Q_n\le Kn^2\) 到 \(Q_{kn}\le K(kn)^2\) 的占据窗口。但相对于所需的 \(k^2\) 因子，原四次势的非 Gaussian 部分至多保留 \(1/k\)，Yukawa 期望至多保留 \(1/\sqrt k\)。固定占据窗口内的实际源 singlet 例子给出正、负两种广延能量误差；输出仍非完整目标 singlet。见 [全部二十八式复核](../work/tensor-color-amplification-review.md)。这些结果约束指定放大方法，没有排除相关放大、实际热态中的补偿或题面极限。

[实际 Gibbs 相关放大](../work/correlated-color-amplification.md)进一步证明：存在与秩无关的 \(c_b,m_0,\beta_0>0\)，使所有 \(n\ge2\)、\(0<m\le m_0\)、\(\beta\ge\beta_0\) 的完整物理 Gibbs 态满足

\[
-\langle F_n\rangle_\rho\ge\frac{c_b}{2}n^2.
\]

证明结合纯玻色谱下界、实际 singlet 低能试探态与精确相对熵恒等式；近 Gibbs 态另支付 \(D(\sigma\Vert\rho)/\beta\)，有限占据版本在每个固定 \((m,\beta)\) 上对秩一致。任意联合态若具有精确物理源边际，就必然支撑于各副本 singlet 子空间的张量积，故跨副本相关性本身不能恢复混合 Yukawa 单项。对使用固定独立中心 Gaussian 辅助态及不变费米真空的 Pauli 倍增，Yukawa 差至少为 \(7c_bn^2/4\)。

同一记录也构造了严格改善四次能的实际 Gibbs 边际耦合。令 \(d=n^2-1\)、\(C_{\rm rad}=\sum_I\operatorname{Tr}A_I^2/(9d)\)、\(\eta_n=\tfrac12\|\sqrt\rho(C_{\rm rad}-\langle C_{\rm rad}\rangle)\sqrt\rho\|_1>0\)。保持同一纯辅助态后，相关倍增的完整能量相对独立乘积降低 \(36d^2\eta_n^2\)，熵损失至多为 \(\log(8/3)\)。进一步把径向与全部四十四个无迹空间协方差通道共同条件中心化，得到保持每个精确边际的量子耦合；其能量收益为 \(\|\sqrt{\rho^{\otimes k^2}}U\sqrt{\rho^{\otimes k^2}}\|_1/(2k^2)>0\)，熵损失至多 \(\log2\)。有限占据实际 Gibbs 态的夹心易感性给出明确收益下界，但尚未证明这些收益达到 \(n^2\) 级。

完整能量差现可在另一个明确区域确定符号。对任意 \(k,n\ge2\)，设所有源边际为未截断的实际 \(\rho_{n,m,\beta}\)，辅助态为独立纯实中心各向同性 Gaussian 及不变费米真空。实际 Gibbs 伸缩维里恒等式、纯玻色谱下界和交叉四次项非负性共同给出

\[
\langle H_{kn,m}\rangle_\Sigma-k^2\langle H_{n,m}\rangle_\rho
\ge\frac{c_b}{64}(kn)^2,
\qquad
S(\Sigma)-\beta\langle H_{kn,m}\rangle_\Sigma
\le k^2\log Z_{n,m}(\beta)-\frac{\beta c_b}{64}(kn)^2.
\]

这里 \(0<m\le e^{-1}\)、\(96m^{2/5}\log(1/m)\le c_b/64\)，且 \(\beta\ge\max\{2,64P_m/c_b\}\)；\(P_m\) 是原文明确的固定质量振子压力上界。结论对放大倍数、张量颜色基、任意源相关性和正辅助方差一致，温度阈值依赖质量。Pauli 倍增还有较宽参数区间上的 \(c_bn^2/2\) 缺口。见 [三十五式及相对熵扩展复核](../work/correlated-color-amplification-review.md)。因此上述相关改善在该区域不能弥补指定构造的完整亏损；结论限于目标 singlet 恢复之前的环境输出，不约束后续恢复、其他放大映射或题面的逐次极限，也未对有限占据 Gibbs 态使用未截断维里恒等式。

[实际 Gibbs 态秩比较](../work/interacting-rank-control.md)还证明：在固定正质量和紧温度区间上，\(\langle r^4\rangle=O(N^2)\)、\(\langle Q_N^2\rangle=O(N^4)\)；删去 \(k\) 个颜色后的角块能量增加与边界熵均为 \(O(kN)\)。精确 Haar 平均控制角块四次势，Gauss 约束的纠缠结构给出

\[
\log Z^s_{N,m}(\beta)
\le\sup_\lambda\log\frac{Z^{\rm mult}_{N-k,m,\lambda}(\beta)}{\dim V_\lambda}
+C_{m,I}kN.
\]

这里右侧保留了角块的实际带电表示及其 multiplicity 热迹；角块约化态并非 singlet。其平均 Casimir 还满足 \(O(kN^2)\) 界，足以在附加 \(L^2(SU(N-k))\) 转子后以 \(O(kN)\) 能量精确保留熵并中和电荷。该角块大小的抽象转子尚无兼具所需代价与完整 Gauss 约束的 BFSS 实现；下述实际 \(PU(q)\) 转子承载的是部分屏蔽后较小新增块的残余电荷。等价的一个充分控制量是完整量子热特征标的积分绝对值与 singlet 热迹之比；尚未证明它的对数为 \(o(N^2)\)。即便解决这一带电比较，仍需更强的秩关系才能推出唯一极限。

后续 [屏蔽估计](../work/screening-control.md)还证明，当 \(N-k\ge N/2\) 时，实际边界占据数满足 \(\langle Q_B^2\rangle=O(k^2N^2)\)，角块电荷的张量长度满足 \(\mathbb E\ell=O(kN)\)、\(\mathbb E\ell^2=O(k^2N^2)\)。证明保留量子压缩误差并控制 Haar 平均中的纠缠投影。一个指定复向量屏蔽通道的精确计算同时表明：即使上述电荷和半径矩尺度都成立，形成 singlet 后的方向相关性仍可使该通道的动能与混合四次势代价至少为 \(cN^{3/2}\)，其中 \(c>0\)，而辅助转子只需 \(O(N)\)。该计算限于指定轨道角通道，没有声称它具有实际 Gibbs 权重或排除其他 BFSS 中和构造。

[自适应部分屏蔽](../work/radial-screen-control.md)利用秩 \(n+q\) 中真实的跨块 boson 与 fermion 模式，中和角块 \(SU(n)\) 与相对 \(U(1)\) 电荷。对最高权 Casimir \(C_\lambda\le R\)，只需 \(q\ge\lceil\sqrt{R/(32n)}\rceil\)、\(9q\le n\)；不相交空间种类与混合 Schur 无迹载体同时消去两类配对湮灭项。频率矩阵 \(W(A)=(\omega_0^2+c\sum_I A_I^2)^{1/2}\) 在实际径向核心中给出跨块振子能量 \(O(qn+\sqrt{nC_\lambda})\)、自身四次势 \(O(qn+C_\lambda/n)\)，以及对秩一致的内部导数界。屏蔽前的角块边缘态精确保留，熵损失仅为 \(\mathbb E\log\dim V_\lambda\)；受控伸缩保留熵和角块乘法能量，动能损失另行估计。实际 Gibbs 角块可先作径向 IMS 与 Casimir 条件化；若删去比例 \(k/n=\epsilon\to0\)，取 \(R=n^3\sqrt\epsilon\) 得 \(q/n=O(\epsilon^{1/4}+n^{-1})\)。残余 \(SU(q)\) Casimir 至多为 \(144C_\lambda\)，见 [独立复核](../work/radial-screen-review.md)。

新的 [物理 spectator 转子](../work/spectator-rotor.md)已在原九个 \(q\times q\) bosonic 矩阵内实现 \(L^2(PU(q))\)，保留全部左、右表示重数。围绕有界扩展子轨道的全局单射法向管、精确 Jacobian 与 Gaussian 截断给出实际等距嵌入；幅度为 \(L\ge1\)、环境秩为 \(M=n+q\)，且 \(ML^2\ge K_*q\) 时，动能代价至多 \(C[C_2/(ML^2)+q^2+q^3/(ML^2)]\)。保留右重数的 singlet 配对精确保留旧边缘态和熵。见 [转子复核](../work/spectator-rotor-review.md)。

由此得到 [完整分块子群恢复](../work/block-charge-recovery.md)：对上述角块输入，构造实际秩 \(M\) 态 \(\widehat\rho\)，其支撑满足 \(S(U(n)\times U(q))\) 的全部 Gauss 约束，并且

\[
S(\widehat\rho)\ge S(\rho_A)-\mathbb E\log\dim V_\lambda,\qquad
\operatorname{Tr}\widehat\rho H_{M,m}
\le\operatorname{Tr}\rho_AH_{n,m}
+C_{m,K,E_0}\!\left[
\eta n^2+\frac{1+\eta^{-1}}{L^2}
\left(qn+\frac{\bar C}{n}\right)
+L\sqrt{n\bar C}+MqL^4\right].
\]

这里 \(\bar C=\mathbb E C_\lambda\)，输入满足径向、能量和电荷截断条件。估计保留完整跨块 Yukawa、所有四次势、相对中心与新增块能量；不要求跨块和新增块解纠缠。固定中心平移也已计入。在每个固定正质量与紧正逆温度区间，实际删去 \(k=o(n)\) 个颜色的 Gibbs 角块给出 \(o(n^2)\) 的总变分损失；若 \(\zeta=q/n\)、\(\bar C/n^3=O(\zeta^4)\)，取 \(L=\zeta^{-1/6}\) 可得 \(O(\zeta^{1/3}n^2)\) 能量代价。见 [完整复核](../work/block-charge-recovery-review.md)。**这个子群构造尚未恢复完整 \(SU(M)\) singlet 约束**，所以该子群态不能直接代入完整物理热迹的 Gibbs 变分原理。前述介观恢复定理通过另一套完整法向构造补齐完整约束；矩控制版本进一步给出保留全部角块电荷的实际 Gibbs 恢复。

[条件秩恢复](../work/conditional-rank-recovery.md)现给出保留**完整秩 \(N\) Gauss 约束**的比较：令 \(n=N-k\ge N/2\)，将 \(H_{n,m}\otimes1+sQ_B\) 以闭二次型压缩到秩 \(N\) singlet 空间，所得 \(K_s\) 满足 \(|\log Z(K_s)-\log Z_{N,m}|=O(kN)\)，实际 Gibbs 态到其热态的相对熵也为 \(O(kN)\)。精确 Haar 系数和已有实际四阶半径矩证明该结论。以标准振子态替换边界后，还能用完整 \(H_{N,m}\) 的能量退相干及状态相关滤波，以 \(e^{-O(kN)}\) 成功概率恢复一个 Gibbs 变分值损失至多 \(\log2\) 的状态。后者依赖完整秩 \(N\) Hamiltonian，并非局部边界操作或低秩 singlet 映射。完整投影压缩与子群投影之间仍有未受控的正热迹差；角块条件热化相对熵以正号出现，不能由熵记账消除。见 [独立复核](../work/conditional-rank-review.md)。完整秩极限仍未由这些比较推出。

[截断秩比较](../work/cutoff-rank-comparison.md)证明：精确 fermion singlet 维数 \(M_N\) 的完整熵极限 \(s_F=\lim_NN^{-2}\log M_N\) 存在，且 \(C_9\le s_F\le8\log2-1\)，其中显式下界 \(C_9=13149642707/3273098400=4.017490799\ldots\) 来自一个正的九次圆周密度。实际 BFSS 在 \(Q_N\le L_N=o(\sqrt N)\) 内的截断压力也有完整极限 \(s_F-\beta(45+9m^2)/4\)，但它低于完整压力的差值下极限至少为 \(\beta(9/2+9m^2/8)>0\)。因此这些小窗口不能完成上面的逼近路线。所有 \(L_N=o(N^2)\) 的参考态数熵均收敛，但压力差定理仅在较小范围成立。显式 Gram 矩阵和秩限制映射仍排除了把固定次数的近等距比较直接推广到 \(N^2\) 阶占据数，见 [复核](../work/cutoff-rank-review.md)。新的 [热态删除定理](../work/interacting-rank-control.md#complete-witness-deletion)则证明：在充分小的固定质量下，包含这些反例的整个单矩阵、固定 fermion 真空不变子空间具有趋零的实际 Gibbs 权重，删去它的压力密度代价也趋零。因此这些最坏方向本身不构成热态秩比较的障碍；所有坏方向的总热权重仍未受控。

[singlet 矩与熵](../work/singlet-moment-entropy.md)进一步明确了矩变分路线需要保留的信息。在精确 bosonic 真空 singlet 子空间中，存在偶宇称纯态序列，与保留两种宇称的最大混合参考态对每个固定有序多项式颜色迹具有指数精度的相同期望，但熵密度分别为零和 \(s_F>4.017\)。两者的题定 \(H_{N,m}\) 能量在每个秩上都精确等于 \((N^2-1)(45+9m^2)/4\)。这说明普通状态熵不能仅由该渐近矩等价类确定；它没有排除对所有相容逼近取熵上包络的变分法，也未把参考态结论用于实际 Gibbs 熵。

同一来源还证明，在物理动量标度 \(\Pi=P/N\) 下，\(\tau_{N,\rho}=N^{-1}\operatorname{Tr}_{\mathcal H}(\rho\operatorname{Tr}_{\rm color})\) 满足 \(\tau_{N,\rho}([X_I,\Pi_J])=i\delta_{IJ}(1-N^{-2})\)。该二次型恒等式适用于有有限动能和半径矩的态，因而包含实际正质量 Gibbs 态；若这两个有序二阶矩有有限极限，联合位置–动量极限就不可能是 tracial law。位置矩本身仍可成迹，但径向相位 \(e^{icNR^2/2}\) 已给出保持全部位置矩、同时使真空态实际能量增加 \(9c^2(N^2-1)/4\) 的精确 singlet 例子。见 [十七式独立复核](../work/singlet-moment-entropy-review.md)。因此替代变分路线需另行保留量子动能和熵信息，并证明完整秩恢复；经典自由压力的 limsup 定义没有提供这个缺失的完整序列极限。

目前最强的低能谱下界通过保持全部正交标签的精确 singlet 相关块嵌入，证明了 **\(u^{3/4}\) 阶的低能累计熵下界和 \(\beta^{-3}\) 阶的压力下界**。记改进后的内部能量常数 \(c_{\rm corr}=337/50=27/4-1/100\)。这里 \(\beta=1/t\)，且只使用题面次序下的下极限，未假定完整序列收敛：

\[
\begin{aligned}
s_-(u)&:=\liminf_{m\downarrow0}\liminf_{N\to\infty}
\frac1{N^2}\log\operatorname{Tr}_{\rm singlet}
\mathbf1_{[0,uN^2]}(H_{N,m})
\ge\frac{s_F}{1+(c_{\rm corr}/u)^{3/4}},\\
P_-(\beta)&:=\liminf_{m\downarrow0}\liminf_{N\to\infty}
\frac1{N^2}\log Z_{N,m}(\beta)
\ge\frac{s_F}{4[1+(4c_{\rm corr}\beta/(3s_F))^3]}>0.
\end{aligned}
\]

对每个固定有限分块比例 \(f_i>0\)、\(\sum_i f_i=1\)，构造保留 \(\exp[(s_F\sum_i f_i^2+o(1))N^2]\) 个精确正交标签，其均匀混合态的平均能量密度可任意接近 \(c_{\rm corr}\sum_i f_i^{7/3}\)。[动量定位定理](../work/momentum-localization.md)用一阶传播方程证明矩阵算符范数的传播速度与秩无关，故固定幅度截断仅损失指数小的范数；IMS 正性和 Gram 归一化保留全部熵。新的 [相关块定理](../work/correlated-block-entropy.md)进一步控制内部 boson–fermion 相关态的完整 gauge 轨道动能、跨块相互作用和调节势，见 [独立复核](../work/correlated-block-review.md)。该改善是平均能量界，谱计数使用密度矩阵的秩界与 Markov 不等式，并未声称整个试探空间都有同一能量上界。此前 [Gaussian 多块定理](../work/multi-block-entropy.md#exact-fermion-entropy-corollary)在旧常数 \(27/4\) 下确有一致子空间界。等比例优化给出上述改进，\(s_F\) 可替换为显式 \(C_9\)；指数仍与目标 \(u^{9/14}\) 熵及 \(\beta^{-9/5}\) 压力相容，没有匹配上界或完整序列收敛结论。

[自适应 Gaussian 熵定理](../work/adaptive-gaussian-entropy.md)还给出一个严格的试探族范围结论：纯 Gaussian 快坐标可逐根选取任意精度，费米子密度矩阵可任意跨根纠缠，但与快坐标独立时，完整四次势满足 \(\langle V_4\rangle/N^2\ge28A^2\)，其中 \(A=N^{-2}\sum_{a<b}\sigma_{ab}^{-1}\)。结合振子频率失配及熵不等式，得到 \(S/N^2\le8(N-1)\log2/N^2+[16/(\sqrt e\,28^{1/4})]u^{3/4}\)，并有更小的显式常数。单矩阵谱坐标中的精确 singlet 等距构造把同一结论提升到原 Hamiltonian 上的指定试探族：共用一个慢变量包络、条件 boson Gaussian 为纯态、费米子标签逐点等距且与横向坐标独立。此前 Gaussian 分块族属于其二次型闭包；新的动量相关块族超出了该独立性假设。见 [独立复核](../work/adaptive-gaussian-review.md)。这说明仅调整该 Gaussian 族的根间距或精度无法产生目标 \(u^{9/14}\) 熵尺度；它不是完整 BFSS 谱熵的上界。含热 boson 激发的扩展仍仅在冻结纤维层面成立。

[慢变量 Gaussian 定理](../work/slow-gaussian-entropy.md)现允许任意慢坐标密度矩阵及慢变量–fermion 纠缠，取消共用慢包络和固定条件费米子谱的限制。横向纯 Gaussian 场仍由全部密度矩阵共用。其实际压缩 Hamiltonian 保留 \(N-1\) 维慢振子，并满足完整比较热迹上界，领先压力常数为 \(256/(7e^2)\)。因此在先秩后质量的次序下，能量密度至多 \(u\) 的该族熵密度至多

\[
\frac{16}{3^{3/4}7^{1/4}\sqrt e}\,u^{3/4}.
\]

慢坐标边缘熵在每个固定正质量下仅为 \(O(N\log N)\)，见 [独立复核](../work/slow-gaussian-review.md)。这控制了该族的完整量子慢变量熵，而非只对位置分布逐点计数。

[根簇熵定理](../work/root-cluster-entropy.md)进一步取消 Gaussian 假设，允许每个独立根簇内任意实、torus 不变纯态及根间纠缠。全部密度矩阵仍共用这个条件 boson 场，fermion 不依赖横向 boson。令 \(d_{\mathcal C}(a)\) 为色指标 \(a\) 在根簇 \(\mathcal C\) 中的度，\(W_N=\sum_{\mathcal C,a}d_{\mathcal C}(a)(d_{\mathcal C}(a)-1)\)。若预先规定 \(W_N\le w_N=o(N^3)\)，完整实际试探态的熵上界仍为 \(C_Su^{3/4}\)，其中 \(C_S=64/(3^{3/4}7^{1/4}\sqrt e)\)。不确定性控制每根协方差，torus 权重使跨簇四次路径与其余路径正交，无需 Wick 公式。更一般地，\(\limsup w_N/N^3\le w\) 时上界为 \(C_Su^{3/4}+8\log2\sqrt w\)，见 [独立复核](../work/root-cluster-review.md)。这些结论约束指定试探机制，仍不是完整 BFSS 谱熵上界。

[混合根簇定理](../work/mixed-cluster-entropy.md)在一个互补的实际 singlet 类中计入了完整 boson 混合熵：各簇密度矩阵可任意非 Gaussian、簇内相关且支撑于 torus 固定子空间，但须与慢坐标和 fermion 独立；慢变量–fermion 密度仍可任意纠缠。在同一 \(W_N\le w_N=o(N^3)\) 预算下，先秩后质量的总熵密度至多为 \([16(2+\sqrt2)/189^{1/4}]u^{3/4}\)。证明通过加权路径删去至多 \(N+\sqrt{NW_N}=o(N^2)\) 条例外根，再用保留的正质量势和总矩界控制其 boson 熵，因此无需更强的对数预算。见 [独立复核](../work/mixed-cluster-review.md)。支撑于固定子空间强于密度矩阵仅与 torus 对易；任意自适应混合场、boson–fermion 相关态和完整谱仍不在定理范围内。

[实际 Gibbs 相关定理](../work/gibbs-correlation-bound.md)另给出对所有有限能量 singlet 密度矩阵成立的 boson–fermion 互信息下界。令 \(u=\langle H\rangle/N^2\)、\(R=\langle\sum_I\operatorname{Tr}X_I^2\rangle/N\)、\(y=|\langle F\rangle|/N^2\)，则

\[
\frac{I(B:F)}{N^2}\ge\frac{\log17}{259200}\frac{y^2}{R}.
\]

证明结合完整色 Ward 恒等式、费米子 Casimir 和 \(\log\dim V_\lambda\ge(\log17)C_2(\lambda)/(144N)\)；熵论证保留不同色表示之间的相干。Bosonic 热迹定理还给出绝对常数 \(b>0\) 使 \(H_b\ge bN^2\)。因此 \(u<b\) 时，互信息密度至少为 \((\log17)m^2(b-u)^2/(518400u)\)。对充分小的每个固定正质量，已有真空上界与压力割线保证充分低温的**原 Gibbs 态**满足 \(I(B:F)\ge(\log17)m^2bN^2/1036800\)，对所有秩成立，见 [独立复核](../work/gibbs-correlation-review.md)。这里使用环境 boson–fermion 张量分解中的普通互信息；常数与温度门槛依赖质量，故尚不控制题面的固定温度去质量次序，也没有改进低能谱熵幂次。

另一条独立构造给出了显式的质量范围：对 \(0<u\le e^{-2}\) 和 \(0<m<u/[512\log(1/u)]\)，

\[
\liminf_{N\to\infty}\frac1{N^2}\log
\operatorname{Tr}_{\rm singlet}\mathbf1_{[0,uN^2]}(H_{N,m})
\ge\frac7{16384}\frac{u^{3/2}}{\log(1/u)}>0.
\]

证明以一个全局、保持 gauge 协变性的 Bogoliubov 酉变换修饰低占据数 fermion singlet 空间，保持正交性与熵，并用 CAR 与色表示分解控制全部导数能量。平均能量估计再给出原 Hamiltonian 的谱计数。见 [低能态数](../work/smooth-multiplicity.md)、[独立复核](../work/fermion-dressing-review.md)。

此前已证明**调节后的基态能量密度随质量趋零，且对所有矩阵秩一致**。记

\[
g_N(m)=N^{-2}\inf\sigma(H_{N,m}|_{\mathrm{singlet}}).
\]

已建立

\[
0\leq\sup_{N\geq2}g_N(m)
\leq O\!\left(m^{2/5}\log(1/m)\right)
\longrightarrow0.
\]

此前平滑频率构造在先取秩极限上包络时还给出

\[
\limsup_{N\to\infty}g_N(m)
\leq\left(\frac6\pi+o(1)\right)m\log(1/m).
\]

证明构造了完整、正规化的 singlet 试探态，按 \(\sqrt{(\lambda_i-\lambda_j)^2+a^2}\) 调整横向振子频率，并匹配平滑的 fermion 协方差。完整能量精确化为两个 Gaussian 矩阵平均；导数能量、小本征值间距和全部四次相互作用均已计入。见 [试探态代数](../work/smooth-frequency-trial.md)、[间距估计](../work/inverse-gap-bound.md)、[趋零真空界](../work/smooth-frequency-bound.md)、[代数复核](../work/smooth-frequency-algebra-review.md)和[极限复核](../work/smooth-frequency-review.md)。该结果排除了去质量后遗留正真空能量密度的障碍，并为新的低能态数构造提供了基础；仍未证明固定正质量下基态完整秩序列收敛或正温热能量极限。

新的 [九维宏观块云](../work/macrocloud-vacuum.md)已把秩上包络改善为

\[
c_*m^2\le\liminf_{N\to\infty}g_N(m)
\le g_+(m):=\limsup_{N\to\infty}g_N(m)\le Cm
\]

（充分小的 \(m>0\)）。取 \(K=M^9\) 个近等秩块，中心位于间距 \(M^5\) 的九维网格，内部 Gaussian 精度为 \(2M^{-3}\)。[固定轨道法向管](../work/fixed-orbit-tube.md)证明全局单射和精确 singlet 等距嵌入；[完整纤维能量](../work/normal-cloud-energy.md)计入所有块间三角路径与正质量势；[加权几何](../work/normal-cloud-geometry.md)保留非零平均曲率、Jacobian 的水平导数和完整轨道动能。逆距离行和分别为 \(O(M^{-6})\)、\(O(M^{-12})\)，从而对每个固定整数 \(M\ge7\) 有 \(g_+(m)\le C_0M^{-12}+C_1m^2M^{12}\)。先取完整秩序列上极限，再选 \(M=\lceil m^{-1/12}\rceil\)，即得线性质量界。见 [能量复核](../work/normal-cloud-energy-review.md)和[完整复核](../work/macrocloud-review.md)。这是一条实际 singlet 变分上界，不要求秩为块数的倍数；它没有把对所有有限秩一致的旧界改善为 \(O(m)\)，也没有证明基态秩极限或正温熵幂次。

对每个固定 \(t>0\)，在充分小的正质量下，**完整 singlet 热能量具有对 \(N\) 一致的上下界**。记 \(\ell=\log(1/m)\)，则

\[
c_*\left(1-\frac1{N^2}\right)m^2
\leq E_{N,m}(t)
\leq\frac{27}{4}\left(1+\frac1N-\frac2{N^2}\right)
t\left[\ell+\frac12\log\ell\right]+O_t(1),
\qquad
c_*=16\sqrt{30}-\frac{173}{2}=1.1356092008\ldots.
\]

下界对所有 \(N\geq2\)、\(0<m\leq1\)、\(t>0\) 成立，且同样约束调节后的基态能量密度，见 [真空能量下界](../work/vacuum-floor.md)和[下界复核](../work/vacuum-review.md)。上界的余项与 \(N,m\) 无关；可取 \(\ell\ge2\) 且 \(m\le8/(3\sqrt{t\ell})\)。其主对数系数对所有秩至多为 \(243/32\)，而先取秩极限上包络后为 \(27/4\)。这改善了此前 [热缩放分析](../work/thermal-scaling.md) 的 \(27t\log(1/m)+O_t(1)\) 界，仍不能证明去质量极限有限。

新上界来自无标量调节的 bosonic Hamiltonian 的一致热迹估计：\(\operatorname{Tr}e^{-sH_b}\le e^{CN^2}s^{-\frac{27}{4}(N^2+N-2)}\)。横向振子的量子零点能给出线性束缚；两个矩阵的积分精确消去 Weyl 因子，再用九个矩阵的循环积分控制其余自由度。该证明绕过了纯四次零维积分前因子的一致性缺口，见 [bosonic 热迹界](../work/bosonic-heat-bound.md)和[独立复核](../work/bosonic-heat-review.md)。没有对压力上界作形式求导；上面的 \(\frac12\log\ell\) 项来自随质量调整的凸性割线。

固定正质量下，归一化压力仍有局部一致收敛的子序列；在其极限压力的每个可微点，相应能量子序列收敛。完整推导见 [压力记录](../work/pressure-limit.md)与[压力复核](../work/pressure-review.md)。这些结果不证明完整序列的唯一极限。

新的 [酉快模修正](../work/unitary-fast-correction.md)已在**冻结的两块平坦法向纤维**中给出对秩一致的完整指数余项。令 \(h=n_1n_2\)、\(r\) 为两块间距，\(F_0,F_1\) 分别为中心和线性扰动 Yukawa 项；逐点旋转 \(e^S\)、\(S=-[F_0,F_1]/(2r^2)\) 保持 Gaussian 标量密度与全部慢 fermion 标签的等距性，并满足

\[
\left\|\mathcal J^*H_{\rm fr}\mathcal J
+\frac{9h}{r^2}\,1\right\|
\le\frac{2\cdot10^9(N^2-1)}{r^5}.
\]

四次势、酉导数动能与 fermion 修正的领先系数为 \(7+8-24=-9\)。证明在二次 Clifford 算符族上使用仅依赖单粒子范数的交换子界，避免指数大的 Fock 范数误差，见 [复核](../work/unitary-fast-correction-review.md)。此前 [加性一阶修正的精确压缩](../work/fast-first-correction.md)则证明：即使优化整个真空与一阶修正的双副本空间，固定间距的能量收益也仅为 \(O(N)\)，不能改变 Gaussian 的平面四次势系数；见 [复核](../work/fast-first-correction-review.md)。

[共同超荷修正判据](../work/supercharge-corrector.md)另给出十六个超荷同时消去非真空一阶余项的精确条件及不相容时的正缺陷。当完整物理分级超对称恒等式成立时，二阶 Schur 形式恰为 \((Pr_\alpha P)^2\)，保留实际慢超荷能量；单独投影 Cartesian 导数到冻结法向纤维时，会缺失明确的 Clifford 乘法项。见 [复核](../work/supercharge-corrector-review.md)。因此上面的负冻结系数不能作为原非负 BFSS Hamiltonian 的负能量或真空改善。

新的 [物理两块修正](../work/physical-block-dressing.md)已在实际谱块坐标中计算完整界面贡献。对任意 \(N=n_1+n_2\)、固定慢 Gaussian 频率 \(w>0\) 和充分大的固定间距 \(R\)，存在保留全部 \(K=S(U(n_1)\times U(n_2))\) 不变慢 fermion 标签的完整 singlet 等距映射，满足

\[
\|\mathcal I^*H_N\mathcal I-E_{\rm G}(N,w)1\|
\le C(1+w^2+w^{-4})N^2/R^3+o_{R,w}(N^2).
\]

这里 \(E_{\rm G}\) 是保留九个内部与相对慢 boson 的 Gaussian 能量。条件快 Gaussian 与两次 fermion 酉旋转消去半径除以 \(R\) 的项；四次势、条件 Gaussian 导数、两次旋转导数、fermion 修正和两个轨道项的静态系数为 \(7+1+8+8-24-4+4=0\)。完整角动量与谐和 Jacobian 均已计入，余项对块分割和标签一致；质量另增加至多 \(CN^2m^2(R^2+w^{-1}+R^{-1})+o(N^2)\)。见 [完整复核](../work/physical-block-dressing-review.md)。独立的 [实际 \(SU(2)\) 修正](../work/physical-two-block-correction.md)还对固定正则角向片 \(K\subset\mathbb R^9\setminus\{0\}\)、\(K\cap(-K)=\varnothing\) 内的任意紧支撑、伸缩到间距 \(L\) 的慢包络保留自由慢动能，并给出 \(O_K(L^{-5})\|f\|_{H^1}^2\) 余项；见 [复核](../work/physical-two-block-correction-review.md)。前一结论仅适用于指定慢 Gaussian 族，后一结论仅在固定秩二成立。

新的 [直接多块修正](../work/physical-multiblock-dressing.md)在同一个实际谱坐标图内处理任意固定块数 \(K\)、固定 \(w>0\) 和充分大的固定 \(R\ge R_0(w)\)，没有递归套用两块定理。对任意正整数块秩之和 \(N\)，完整 singlet 等距嵌入保留全部不变慢 fermion 标签，满足

\[
\|\mathcal I^*H_N\mathcal I-E_{\rm G}I\|
\le CK^2N^2(1+w^2+w^{-4})R^{-3}+o_{K,R,w}(N^2).
\]

新增三角项对 \(\gamma=\alpha+\beta\) 的系数为 \(28/(\alpha\beta)-32/(\alpha\beta)+[4/(\alpha\beta)-8/\gamma^2]+8/\gamma^2=0\)，共同因子为 \(n_an_bn_c/N\)。前两个非零 Yukawa 激发的分母均为完整 boson 加 fermion 能量 \(2\gamma\)；见 [三角审计](../work/multiblock-triangle-audit.md)与[精确证书](../work/check-multiblock-triangle.py)。[旋转引理](../work/multiblock-rotation-bound.md)通过共同 Clifford 通道控制完整导数列范数，其常数无需随块数增长；见 [旋转复核](../work/multiblock-rotation-bound-review.md)。完整物理余项保留中心直径和条件轨道协方差，明确产生上述 \(K^2\)；正质量代价另为 \(CN^2m^2(K^2R^2+w^{-1}+R^{-1})+o(N^2)\)，见 [完整复核](../work/physical-multiblock-dressing-review.md)。小余项只在固定 \(K,R,w\) 后取 \(N\) 极限时一致，尚不控制任意相关内部态或同时增长的 \(K(N)\)。等比例慢 Gaussian 的最优内部能量仍为 \(27K^{-4/3}/4\)，故当前实际 \(O(m)\) 真空包络和 \(u^{3/4}\) 熵指数均未改善。

其他可复用结果如下。

* [算符核查](../work/operator-audit.md)直接验证 \(H_N=\frac1{16}\sum_\alpha Q_\alpha^2\geq0\)，并核对了 gauge action、定义域与调节后的热迹有限性。[独立复核](../work/operator-review.md)检查了代数和形式定义域。
* [Euclidean 符号核查](../work/euclidean-sign.md)给出原完整 singlet 热迹的精确 holonomy/Brownian 表示，并构造 \(N=5\) 的非实 fermion 权重。两种独立整数证书均给出 \(\mathcal O_{10}=-2000\)，连同严格余项界证明这一现象属于连续模型。它排除了直接假定通常路径积分逐点为正，未证明相位损失具有 \(N^2\) 量级，也未排除其他正表示。
* [内部 fermion 路径核查](../work/internal-fermion-path-obstruction.md)另在实际 \(SU(2)\) Yukawa 系统构造有界光滑周期路径，使普通有序 fermion 热权重的实部严格为负。证明实际 Clifford 控制生成作为实 Lie 代数的 \(\mathfrak{so}(48,\mathbb C)\)，其有限指数乘积可到达完整 spin 空间上的 \(-I\)；周期光滑逼近保留负实部。路径可嵌入真正分离的 \(2+1\) 块内部基底，见 [独立复核](../work/internal-fermion-path-review.md)。该结论只排除内部路径权重非负的假设，未指定法向 holonomy，也不反驳已经证明的正对角热核比较。
* [积分后自旋映射核查](../work/integrated-spin-map-obstruction.md)排除了另一项具体正性假设：在自然的 \(\Gamma^9\) 分裂中，对全部 boson 作部分热迹得到的真实映射，其归一化 Choi 矩阵有见证值 \(-2\beta/m^2+O_{N,\beta}(m^{-3})\)。因此在每个固定 \(N,\beta\) 下、充分大质量时，该映射不是完全正映射，见 [独立复核](../work/integrated-spin-map-review.md)。这是积分后算符的结果，但仅适用于所述分裂与大质量范围；它没有证明标量 gauge 热特征标为负，也不约束题面的小质量极限。
* [红外分析](../work/infrared-limit.md)精确计算了带 Weyl 投影的辅助 Cartan 振子热迹，证明该辅助模型在固定正质量时的压力和能量密度均趋零。该模型不是 BFSS 的不变子空间，不能据此给 BFSS 热迹作上下界。
* [热红外估计](../work/thermal-infrared-bound.md)通过真正的 singlet 等距嵌入证明原热迹在固定秩下红外发散。[任意正阈值计数](../work/zero-threshold-count.md)进一步证明：对每个固定 \(N\) 和物理能量 \(u>0\)，\(\liminf_{m\downarrow0}m^{N-1}\operatorname{Tr}_{\rm singlet}\mathbf1_{[0,u]}(H_{N,m})\ge u^{N-1}/((N-1)!N!)\)，从而 \(\liminf_{m\downarrow0}m^{N-1}Z_{N,m}(\beta)\ge1/(N!\beta^{N-1})\)。这些一般秩下界未确定完整领先极点；上述 \(N=2\) 定理已独立给出该秩的精确领先项及相对极限，仍不控制先取秩极限。原记录还证明：完整静态 Golden–Thompson 积分上界在先取秩极限后仍随去质量发散，保留四次势不能修复这条特定上界路线。见 [热红外复核](../work/thermal-infrared-review.md)。
* [分块热迹上界路线](../work/cluster-trace-upper.md)证明了精确 singlet IMS 定位和任意态上的跨块 Yukawa 控制。[局部热迹定理](../work/cluster-local-trace.md)进一步控制实际 Dirichlet singlet 热迹：当所有九个方向的内部无迹块矩阵范数小于固定 \(M\)、跨块谱间距 \(r\ge16/(\varepsilon m^2)\) 时，\(K\) 块区域的热迹至多为 \(e^{C_{\beta,M,r,\varepsilon}N^2}[2\sinh(\beta m/(2\sqrt2))]^{-9(K-1)}\)。相对中心及全部跨块激发均保留；常数对秩和分块一致，取上述质量相关间距后仍对小质量有界，中心因子在先取秩极限后没有压力密度贡献。[热迹复核](../work/cluster-compact-trace-review.md)验证了无限维快变量和体积归一化。[幅度复核](../work/cluster-amplitude-review.md)还证明内部幅度 IMS 误差可吸收到快变量中，并在 \(28M^2<\sigma r^2\) 下以 \(O(N^2M^4/r^3)\) 误差恢复完整内部四次势。新的全局分解已控制四次势占优的补集，有界横向柱域定理现已覆盖全部稠密谱与碰撞；新的谱滤波定理还允许高频横向分量有任意幅度，但**低频横向半径大的补集及其全局定位仍未受控**。[方向覆盖分析](../work/cluster-direction-cover.md)证明，任意方向的固定间隙递归配合固定幅度叶块不能覆盖该谷区；这些是配置空间障碍，没有推断其 Gibbs 权重。
* [完整冻结二次模型](../work/full-fast-cancellation.md)在跨块算符 \(D_1=R1+A_1,D_i=A_i\)、\(\max_I\|A_I\|\le R/20\) 下，将完整 boson／fermion 真空缺陷控制为 \(11\,000\,000\sum_{I<J}\|[A_I,A_J]\|_{\rm HS}^2/R^3\)，并得到全部快激发的热迹界。证明保留轴向规范中轨道诱导的快动量度量；交换背景严格抵消，非交换修正用实迹中的双交换子展开控制。该模型仍冻结了内部背景，真实慢快混合动量需另行控制；上述新的实际块法向热迹定理已独立消除了有界内部区域中的质量相关间距条件。
* [带电内部块估计](../work/cluster-charge-control.md)在局部区域保留了实际非平凡 gauge 表示。块对参考振子的数算符满足 \(Q_{\rm ref}\ge\phi_N(C_{\rm int})\)，其中 \(\phi_N(s)=(\sqrt{(N-2)^2+8s}-(N-2))/4\)，另有更强的最高权次数惩罚。振子替换误差可由既有间距条件下的纵向质量势吸收，得到包含完整内部 Hamiltonian 和表示惩罚的热迹上界，并可精确分解为带惩罚的内部块热迹乘积。见 [独立复核](../work/cluster-charge-review.md)。有界反演不变区域内现可用 [带电 singlet 比较](../work/bounded-charge-singlet.md)控制每个因子，但需保留表示维数与 \(O(MN^2)\) 代价；无界内部幅度下所需的一般秩完整表示和仍未受控。
* [电荷振幅控制](../work/charge-amplitude-control.md)在实际秩 \(n\) 内部块的带电重数空间证明 \(H_m\ge\frac12|A_I^aT_a|-c_\lambda\)，其中 \(c_\lambda=[351\pi(C_\lambda+\sqrt{n(n^2-1)C_\lambda})/(1024N)]^{1/3}\)，环境动能系数为 \(N\ge n\)。完整超荷与外部表示的平滑谱定位保留 boson–fermion 抵消，估计对全部幅度及 \(m\ge0\) 成立。当 \(C_\lambda\le2p_\lambda^2+(N-2)p_\lambda\) 时，固定正激发惩罚可吸收系数 \(0<a\le1/2\) 的该线性项，保留一半惩罚，仅付出 \(O(N^{2/5})\) 标量代价；\(a<1/2\) 时所得型闭合，端点仅断言原型域上的不等式。见 [独立复核](../work/charge-amplitude-control-review.md)。这不提供其他物理比较中所需的线性项，也不把带电热迹变成 singlet 热迹；零权谷道仍存在。
* [相对热迹分析](../work/relative-heat-control.md)证明：在实际 BFSS 的每个固定秩上，存在能量趋零而 \(\langle T+V\rangle\to\infty\) 的正规化 singlet 态，任意固定非平凡标量伸缩都会使其能量发散。新的 [条件酉变换比较](../work/dressed-heat-comparison.md)证明，由单矩阵条件 boson 压缩和 fermion 旋转修饰该矩阵的伸缩后，相应算符比较仍不能对小质量一致成立；反例已在 \(SU(2)\) 的另一个矩阵方向上实现，允许任意随质量变化的平滑频率。它只排除这个指定变换，不决定 Gibbs 权重，也不排除其他变换或直接热迹比较。另一个明确区分于 BFSS 的齐次模型反例表明，仅靠正性与齐次次数不能推出质量一致的谱倍增界。
* 压力有限去质量极限若成立，凸性就能推出调节势能的密度在规定次序下消失。另有直接控制半径与能量混合响应的充分条件，可在已知固定质量能量极限时证明去质量极限。
* 低温压力若满足 \(p_0(\beta)=s_*+(5A/9)\beta^{-9/5}+o(\beta^{-9/5})\)，凸性足以严格推出相应能量导数的 \(A t^{14/5}\) 渐近，无需形式求导余项。但该压力渐近尚未从 BFSS 证明。
* [谱计数分析](../work/spectral-route.md)已由现有界控制固定质量下的高能尾部，并证明了条件 Laplace 原理。所需低能累计熵的精确目标是 \(s_0(u)=s_*+\frac{14}{9}A^{5/14}u^{9/14}+o(u^{9/14})\)；在相关压力表示成立时，它与上述压力渐近等价。这个低能态数估计仍未建立。
* [singlet 变分构造](../work/gibbs-trial.md)通过 min–max 原理证明：能量不超过 \((N^2-1)(27/4+9m^2/8)\) 的本征态至少有 \(M_N=\exp[(s_F+o(1))N^2]\) 个，其中新的熵估计给出 \(s_F\ge C_9\)。这是上述多块构造的内部块输入；单独使用该原始试探族时，其能量阈值不能降到零。独立复核见 [变分复核](../work/gibbs-review.md)。
* 同一分析证明了所定义的完整投影各向同性振子试探族的局限：其能量始终至少为 \(5.896668\ldots(N^2-1)\)。[单矩阵相关态](../work/single-matrix-bound.md)超出了该试探族，并把原 Gaussian 基态上界严格改善为 \((1-N^{-2})(6169/972+2285m^2/1944)\)。这一步的精确动能抵消为上述平滑频率构造提供了基础；[相关态复核](../work/correlated-review.md)检查了其全部常数。
* [Gram 熵估计](../work/gram-entropy.md)结合参考熵极限，证明完整 Yukawa 指数相关 singlet 混合态满足 \(\liminf_N S/N^2\geq s_F-60\tau^2/\omega\ge C_9-60\tau^2/\omega\)。归一化四次势定理已补齐其能量上界；原完整九矩阵指数混合态的固定参数 Yukawa 增益仍未证明。新的 [混合态 Yukawa 分析](../work/mixed-yukawa-gain.md)精确给出 \(L_N''(0)=96(N^2-1)/(5\omega)\)，并通过轨道特征标公式证明单矩阵指数混合态的有限参数增益。因此该单矩阵族在 \(\omega=2,\tau=1/64,0\le m\le1\) 时满足 \(\langle H\rangle\le(N^2-1)(27/4+9m^2/8-1/256)\)、\(S\ge\log M_N-5(N^2-1)/6144\)。它与新的动量酉变换族都提供严格混合态改善，但均未把能量阈值降至零。见 [独立复核](../work/mixed-yukawa-review.md)。
* [四次势插入界](../work/quartic-tilt-bound.md)证明，对任意有界 fermion 算符 \(M\)，若 \(C_c(M)=\sum_{a,b}f^{abc}B_{Ia}MB_{Jb}\)，则 \(\|\sum_cC_c(M)^*C_c(M)\|\le4N[10(N-1)]^4\|M\|^2\)。其基本与反基本表示界直接用于新的 Ward 证明。正四次源积分发散和纯 Gaussian fermion 的复零点反例仍排除了特定解析性捷径，但不妨碍现在已证的实参数归一化估计；[原插入复核](../work/quartic-tilt-review.md)保留了这些区别。
* [完整相关态分析](../work/correlated-control.md)证明归一化、所有径向矩和有限参数 Yukawa 增益的一致界，并给出 \(SU(2)\) 显式反例：完整相关态的空间对数归一化 Hessian 无一致上界。因此不能把单矩阵的凸性证明直接用于完整九矩阵态。
* [BMN 变分路线](../work/deformation-bound.md)将其真空上界归结为选定 BPS 态的总半径上界，这条路线本身的半径缺口仍在。上述平滑频率构造独立解决了真空能量趋零的问题，保持原标量调节 Hamiltonian 与完整 singlet 空间。
* [来源核查](../work/source-audit.md)从一致的黑 D0 公式化简出 \(A=7.4071661487682\ldots\)，确认了耦合约定；这仍是重力侧结果。相同记录明确区分了标量质量、BMN、亚稳态模拟和联合温标极限的适用范围。

## 完成审计

| 题面要求 | 当前可核对证据 | 判定 |
| --- | --- | --- |
| 存在 \(t_0>0\)，且每个 \(0<t<t_0\) 都有相应 \(m_0(t)>0\) | 已建立谷区等价所需的低温、小固定质量区间，尚未在该区间证明题面要求的完整极限 | 未完成 |
| 所有指定固定正质量下，\(E_m(t)=\lim_{N\to\infty}E_{N,m}(t)\) 完整序列存在且有限 | 一致界、径向核心等价与实际介观 singlet 恢复；完整伴随热迹比较；增长电荷的实际 Gibbs 能量、\(\lambda_1>a/N\) 的秩一致相对热迹定位、近临界第四与第五谱隙比较、任意固定弱维数的分离相邻谱隙实际概率抑制、弱维数一致的粗舍入及所有小秩深粗管的实际带权概率抑制；物理一阶矩不足以抑制固定谱指标低惯量事件的明确试探态；整个固定 \(\lambda_4>g\) 及每个固定 \(0<b<1\) 的 \(\lambda_4>N^{-b}\)、\(\lambda_3>N^{-b}\) 区域与增长四块管并集比较；任意维弱谱 Hardy 界、非阿贝尔双重块局部热迹与实际概率抑制；一致 Gaussian 惯量间隙；一般交换子代数的规范管与实际深管抑制及平方尺度无权改进；无需管覆盖的全局增长低谱计数；加入所列热检验仍有固定指标推论障碍；实际 resolvent 行常数至少为 27/5；完整秩缺陷恒等式 | 证据不足；增长电荷比较仍有惯量边界，全局组合缺陷未控制，完整秩唯一性及 Gibbs 能量极限未证明 |
| \(e(t)=\lim_{m\downarrow0}E_m(t)\) 存在且有限 | 精确标量稳定性、质量一致全局定位；指定局部域的热上界；带任意外部表示的趋一系数簇树预算与明确分离邻域的相容递归域 | 未完成；全局低惯性与低频补集、归一化带电迹包络及去质量能量极限仍未受控 |
| \(e(t)/t^{14/5}\) 的极限等于指定精确系数 | 重力系数核对、条件压力路线、\(u^{3/4}\) 熵下界及 \(\beta^{-3}\) 压力下界 | 未完成；没有目标幂次、精确系数及匹配上界 |
| 若命题不成立，给出针对全部处方与假设的严格否定 | 已检查的若干可能反例均不能适用于规定次序 | 未获得严格否定 |

此前的 [独立范围审计](../work/continuation16-audit.md)逐项核对了上述要求与证据，上一轮九组证明见 [前次交接](../work/continuation17-handoff.md)。本轮 [暂停交接](../work/continuation18-handoff.md)保存了实际条件化、完整块物理热界、四次势响应与固定截面反例的进展及范围。可求和的辅助预算不等于完整主缺陷受控，局部热界与统一算符准则的反例也不替代题面极限。完成审计的判定未改变。

## 后续方向

恢复研究后，增长电荷路线仍需把实际定位与已有热迹比较区域接合。全局计数控制 \(j_N\gg e_N^2(\log N)^6\) 的谱指标；一般交换子深管已改进到平方尺度，旧粗管仍保留立方尺度且允许任意小块内部退化。两种区域均未控制无共同强基点间隙、超出深半径或未分辨碰撞的实际权重。前轮充分目标仍开放：在已知核心外，对 \(\{\lambda_j\le e/N,\lambda_{8j}>2e/N\}\) 沿指定阈值链取得可求和 Gibbs 概率界。本轮带符号抵消不提供该残余估计；一阶正矩连同所列全部热检验也不足以单独推出全局固定指标抑制。该试探态尚未被证明集中于去掉已知核心后的残余事件，故这不是对特定残余估计的否定。混合奇偶探针辨别了固定真空试探态，但对应未截断 Gibbs 交叉均值因 Spin(9) 对称性为零。已检查的完全单调滤波梯度证书保留 \(e(\log N)^3/\sqrt j\) 误差预算，限制该证书而非真实概率；单个集中弱方向虽可无间隙地给出 \(16K^2\varepsilon\) 粗切割，仍无强剩余块或因子二/八传播。较弱行上界 \(27/5\le c<6\) 尚未建立。见[本批完整推导与未解范围](../work/journal.md#signed-dilation-and-thermal-test-boundary)。完整秩缺陷、压力唯一性及能量极限仍需独立完成。

[量子矩阵来源核查](../msg/quantum-planar-source21.md)没有找到可直接代入的完整秩存在定理。近期强凸 Gibbs type 结果固定超滤子并使用经典标量矩阵测度；直接 Hamiltonian 文献处理 boson 集体基态变分，所查构造性定理则限于小耦合的单矩阵积分。已逐项核对原始定理的假设和结论，这不是对全部文献的不存在断言。完整空间矩阵的二次结构仍需保留量子、费米及 singlet 条件，不能直接套用经典条件 Gaussian 论证。

完整序列的唯一性仍需独立解决。[径向核心定理](../work/radial-core-reduction.md)允许在每个固定质量下，直接比较一个实际空间球中的不同秩 singlet Gibbs 变分值，完整系统的压力、态和能量误差均已指数控制。另一条 [有限截断定理](../work/planar-variational-route.md#planar-consequence)则把任务放在 \(Q_N\le KN^2\) 的有限空间内，要求秩上、下包络差随 \(K\) 趋零。两种截断本身都不保证秩极限。[分块路线](../work/planar-existence.md)检查直接次可加论证的障碍；精确嵌入克服了所选低能试探态的 singlet 构造与界面控制问题，但尚不比较任意块的完整热迹。[谱计数路线](../work/spectral-route.md)将目标改写为累计态数估计，并明确其充分条件。

物理恢复已在前述硬截断 \(q=o(n^{3/5})\) 范围内闭合，并已通过矩控制推广到删除 \(k=o(n^{1/4})\) 色的实际 Gibbs 角块，无需电荷条件化。全局颜色维数比较已把压力唯一性归结到保留全部相对熵和重叠熵余量的等价判据；电荷标签和五项熵余量归一化后统一为 \(O(1/n)\)，实际带权电荷尾也已控制，下一步需控制留下的载体熵、重叠相关与相互作用的联合符号。[恢复链预算](../work/recovery-chain-cost.md)证明，当前估计中的正误差预算即使优化全部中间整数秩、几何参数和保留自由熵下界的截断，也不能在固定秩比上趋零。其未特化预算至少为 \(c(q/n)^{1/7}\)；若每步预算均至多为 \(\varepsilon\)，固定倍增的总预算至少为 \(c'\varepsilon^{-6}\)。见 [十七式复核](../work/recovery-chain-cost-review.md)。这是现有上界预算的限制，不是实际压力损失下界；保留先前舍去的有利动能系数或证明新的相互作用抵消仍可能改进比较。更一般的秩比例仍需统一控制带电载体的支撑、导数与相互作用。其几何基础为：[分块子群态](../work/block-charge-recovery.md)控制了完整 Hamiltonian 与熵，但未满足完整 Gauss 约束；[固定 spectator 坐标](../work/fixed-spectator-tube.md)保证全局唯一性与正确 singlet 测度，新的 [管宽改进](../work/fixed-spectator-reach.md)已消除此前的直接尺度冲突。[体积代价估计](../work/spectator-volume-control.md)证明，基体积行列式的半密度代价至多为 \(5\operatorname{Tr}G^{-1}\)，法向 Jacobian 的垂直半密度代价至多为 \(72\mathcal R(D)\)，其中 \(\mathcal R(D)=2\operatorname{Tr}_{\mathbb C}G^{-1}+\operatorname{Tr}_{\mathfrak{su}(q)}\Gamma_B^{-1}\)。两项均为 \(O(n^2/\Lambda^2)\)，与 spectator 四次势兼容；见 [独立复核](../work/spectator-volume-control-review.md)。

[水平 Jacobian 估计](../work/spectator-horizontal-jacobian.md)还证明 \(|\nabla^h\log J|^2\le2304M\mathcal R(D)\)，其动能比较为 \(q_h^J\le8q_h^0+2304\int\mathcal R(D)|u|^2\)。这里 \(q_h^0\) 保留完整裸联络；因子八不是已受控的小损失。更一般地，在 \(\|S_Y\|\le\kappa\le1/2\) 的支撑上，可取裸动能系数 \((1+\delta)/(1-\kappa)^2\)，对应标量系数 \(288(1+\delta^{-1})/(1-\kappa)^2\)。其证明保留移动块坐标中的法向漂移；见 [复核](../work/spectator-horizontal-jacobian-review.md)与[有限几何检查](../work/check-spectator-horizontal.py)。前述介观构造已给出使裸动能系数趋一、同时使这些标量代价次平面的兼容参数选择；一般秩比例下尚缺这样的共同状态控制。

[八方向法向标架](../work/normal-screen-frame.md)已用 \(L_t=L+itJ_9\)、\(L_t^*L_t=L^*L+t^2\) 的全局 Kato 输运构造残余群等变的精确等距映射到 \(\ker L^*\)，无需角块范数上界。其方向导数范数至多 \(12\pi\|DL\|/\sqrt c\)，所有无迹 Hermitian 角块导数的行、列平方和均至多 \(1296\pi^2(n-n^{-1})/c\)。见 [完整复核](../work/normal-screen-frame-review.md)。直接 Fock 提升仍需二阶占据数矩；该线性标架与上述标量几何估计本身不控制完整带电试探态、法向支撑和相互作用；介观恢复另用共同 Gaussian、整个有限次数带的截断和逐分支 Gram 估计补齐这些环节。

[矩形 Riesz 估计](../work/ab-riesz-control.md)还对实际 \(\delta_I X=A_IX-XB_I\)、\(G=\delta^*\delta\ge c\) 证明 \(\|\delta G^{-1/2}\|_{S_p\to S_p^{\rm col}}\le2\sqrt{1+128b^2/c}\)，其中 \(p=4,4/3\)、\(b^2=\sum_I\|B_I\|_{\rm op}^2\)。因此法向正交投影在列 Schatten 四范数上的范数至多为 \(1+4(1+128b^2/c)\)，无需角块幅度上界；见 [独立复核](../work/ab-riesz-review.md)。证明使用正移位 resolvent 与矩阵共轭热半群；没有假设 BFSS fermion 路径正性。在扩展子尺度上，投影常数仍增长如 \(n/q\)，且点态投影界不自动控制 Kato 输运、自适应态导数或法向截断。

[标架端点反例](../work/tree-normal-frame-obstruction.md)与[有限扩展子实现](../work/expander-free-approximation.md)进一步排除了指定 Kato 标架及其自适应坐标映射的一致矩阵算符范数界。六正则树上，有限秩输入的行、列算符范数均至多为 \(\sqrt3\)，而第九输出分量至少增长如 \(2\sqrt{R/(3\pi)}-9/(4\sqrt\pi)\)。局部 Haar 词轨道近似、迹平衡填充及完整矩形谱隙把此结论转移到有限矩阵，同时保持任意预定径向常数、固定正 \(q/n\)、有界角块与 spectator，以及两个一致正谱隙；完整压缩四次根也被保留。见 [树模型复核](../work/tree-normal-frame-review.md)和[有限实现复核](../work/expander-free-review.md)。因此紧支撑参考源不能仅凭这些确定性条件，通过该指定映射保持一致的算符范数半径。该结果不排除其他标架、flavor 平均的支撑估计、原生载体或实际 Gibbs 加权估计，也不否定内部 Schatten 界。

[宏观不可约版本](../work/macroscopic-frame-obstruction.md)把有限实现中的大标量填充块替换为小幅扩展子，仍逐点精确保留低行空间上的整个 Kato 路径及压缩四次根。对任意固定 \(0<\eta<1/2\)，所有秩在 \([\eta n,(1-\eta)n]\) 内的投影同时满足 \(\sum_I\|[A_I,P]\|_2^2\ge K_0\eta n/30\)，而前述行、列端点发散不变；见 [完整复核](../work/macroscopic-frame-review.md)。这些基点属于适当放宽径向常数、缩小泄漏阈值后的合法 Gibbs 好事件，因此仅加入该宏观不可约条件仍不足以证明逐点端点界。这里没有证明基点邻域具有任何正的 Gibbs 概率下界。

[法向载体矩估计](../work/normal-screen.md)通过只平均新增 flavor、保留任意角块相关性，进一步绕开了直接二阶占据数损失。在 \(8q\le n/4\)、\(n\le M\le2n\) 的所述有限次数载体上，固定 Gaussian 尺度的标架导数动能至多为 \(CC_\lambda/(qc)\)，实际法向坐标的自四次势至多为 \(C(qn+\ell+C_\lambda/q)\)。四次势证明不要求搬运后的载体仍满足原来的湮灭恒等式；该四次势界对任意单粒子压缩映射也成立。另在径向核心上，压缩二次矩阵 \(F_A=V_A^*W_A^2V_A\) 给出等距的自适应 Gaussian，其静态振子能量至多为 \(C(qn+\sqrt{nC_\lambda})\)，并保留上述四次势尺度。见 [完整复核](../work/normal-screen-review.md)。**固定尺度的导数定理不能直接用于这个自适应压缩态**：后者改变参考占据数与 Schur 分解。自适应压缩及其标架的导数、管内支撑、完整物理相互作用和接近一的动能系数仍需在同一个试探态上控制。

变分路线已建立任意小正能量密度下的指数态数下界，相关块构造已严格改善其系数。当前下界的幂次和常数均不能识别目标方程。新的试探族熵上界已包括完整慢变量熵、非 Gaussian 根分布和满足所述路径预算的簇内相关，但仍不是完整 BFSS 谱熵上界。[物理多块修正](../work/physical-multiblock-dressing.md)现已保留全部慢坐标、三角项和轨道项，给出指定 Gaussian 族的 \(CK^2N^2/R^3\) 界面余项。下一步需处理相关内部态的导数和轨道响应，或其他能改变内部能量与熵关系的构造；Gaussian 界面抵消本身尚未改善实际低能计数。完整热态的混合响应与秩序列唯一性仍需独立推进。

[自适应真空导数](../work/adaptive-normal-vacuum.md)已控制实际法向空间变化：对 \(p=\omega^2+\kappa\sum_I A_I^2\)、\(F=V^*(1_9\otimes p\otimes1_q)V\)，有 \(\sum_a\|\nabla_a\phi_{\sqrt F}\|^2\le64\kappa hq\operatorname{Tr}p^{-1}+32hq\operatorname{Tr}p/(\omega^2c)\)，其中 \(h=n-n^{-1}\)。在径向核心和 \(c\gtrsim\Lambda^2q/n\) 上，物理真空导数代价为 \(O(nq+n^2/\Lambda^2)\)；见 [复核](../work/adaptive-normal-vacuum-review.md)。另一方面，[固定谱隙反例](../work/adaptive-normal-derivative-obstruction.md)在固定 \(n=4,q=1,c=2\) 下证明单位方向的真空导数平方随角块幅度线性增长；[完整复核](../work/adaptive-normal-derivative-obstruction-review.md)给出精确渐近系数 \(3\sqrt{30}/400\)。该反例离开固定径向核心，因而不否定前一估计。

[挤压生成元估计](../work/adaptive-quadratic-generator.md)则在原始固定 Schur 载体上保留数目保持、配对创造和湮灭的全部项。若其实际单粒子导数具有行、列平方和界 \(a\)，两组平均颜色矩阵具有 Gram 界 \(b\)，则 flavor 平均后的导数至多为 \(D+4a\ell+4(b+a/r)(C+n\ell)\)；分区行数不超过 \(r\le n/4\) 时可取 \(D+14(b+a/r)C\)。这里 \(D\) 是精确真空项，\(C\) 是原始两组颜色 Casimir 之和；见 [独立复核](../work/adaptive-quadratic-generator-review.md)。该代数定理不提供指定自适应矩阵的 \(a,b\) 界，不能与真空结论合并宣称带电导数已受控。完整支撑、物理度量与相互作用仍需在同一个态上闭合。

[Harmonic 载体改进](../work/harmonic-adaptive-generator.md)进一步使用原始载体的全部颜色配对湮灭恒等式：平均 Hermitian 系数对应的湮灭项为零，创造项仍贡献真空和一次占据数代价。因此只需平均反 Hermitian 系数的方向 Gram 界 \(b_K\)，在 \(r\le n/4\) 及所述分区行数条件下，实际截断 Cartan 分量的估计改进为 \(D+(b_K+12a/r)C_\lambda\)，保留任意外部相关性；见 [完整复核](../work/harmonic-adaptive-generator-review.md)。一个基点上的颜色酉规约可令该平均系数为零，代价为 \(D+48aC/r\)，但它不提供全局等变规约，也不降低固定物理截面在同时变换输入后的能量。

[颜色 CP 范数精化](../work/harmonic-cp-generator.md)还保留两组完全正映射的实际 Hilbert–Schmidt 算符范数 \(\lambda_S,\lambda_K\)，以及精确的单粒子颜色矩阵 \(R\)。在原始 harmonic 载体上，完整导数形式至多为 \(D+\mathcal M_K+[\lambda_K C+2\lambda_S\sqrt{c_\alpha c_\beta}]/(r^2-1)+\mathfrak h_{\alpha,\beta}(R)\)，其中 \(\mathcal M_K\) 是仍需单独控制的平均被动项，\(\mathfrak h\) 可取次数界与 Casimir 平方根乘矩阵 Hilbert–Schmidt 范数界的较小者。若 Hermitian Kraus 系数仅连接两个颜色子空间，CP 范数至多为两侧平方和界的几何平均，可严格小于其最大值；见 [全部三十一式复核](../work/harmonic-cp-generator-review.md)及[精确检查](../work/check-harmonic-cp-generator.py)。这是保留任意相关性的代数估计，尚未自动给出实际 BFSS 导数族的这些矩阵范数。

[挤压联络分析](../work/dilation-connection-obstruction.md)精确保留输入导数：对 \(B=\Omega^{1/2}\)，实际系数为 \(J=dB\,B^{-1}-B\alpha B^{-1}\)。协方差不变的左酉因子把其反 Hermitian 部分 \(K\) 作为联络变换；真实法向束存在非零曲率，故一般不能在邻域中完全消去 \(K\)。另在 \(q=1\) 的平坦法向子流形上，等变规约若消去所有轨道方向的 flavor 平均，须把严格正定核 \(2b_ib_j/(b_i^2+b_j^2)\) 表为秩至多 \(r^2\) 的酉矩阵 Gram；当 \(n>r^2\) 时不可能。见 [完整复核](../work/dilation-connection-obstruction-review.md)。这两个精确消去障碍不排除足够小的余项；后一秩条件也不覆盖 \(q\) 与 \(n\) 成比例的屏蔽尺度。

[带电导数反例](../work/adaptive-charged-derivative-obstruction.md)已进一步检验指定 Kato 标架和正四次根挤压在原始截断载体上的实际作用。在 \(B=0\)、\(q=\zeta n\)、\(\sum_I\operatorname{Tr}A_I^2=7n\)、跨块谱隙至少为一和 \(C_\lambda/n^3\to2\zeta^4\) 下，flavor 平均后的一个单位方向物理导数动能除以 \(n^2\) 仍至少增长如 \(c_\zeta\sqrt n\)。精确色旋转均值保留了这一项；实际法向联络以未放大的项出现，不能抵消其增长，见 [完整复核](../work/adaptive-charged-derivative-review.md)。后续 [扩展子版本](../work/adaptive-expander-derivative-obstruction.md)取分居不同空间方向的角块与 spectator，利用 \(\sum_I B_I^2=dI\) 得到精确二维块约化，在跨块谱隙至少 \(1+d\)、spectator 伴随谱隙至少 \(2d(1-\rho)>0\) 时保留相同的 \(\sqrt n\) 增长；见 [完整复核](../work/adaptive-expander-derivative-review.md)与[有限矩阵检查](../work/check-adaptive-expander-derivative.py)。它精确处理总迹去除并保持径向核心。因此这两个谱隙和输入 Casimir 也不足以证明该指定未截断挤压的统一导数误差界；补偿性的输入导数、协方差不变的酉规范、不同载体和实际输入相关性仍未被排除。

[Cayley 酉规约](../work/cayley-adaptive-gauge.md)给出了一个明确修复及其边界：在 \(B=F^{1/4}\) 左侧乘 \(O_y(B)=i(B-iy)(B+iy)^{-1}\)，保留真空和振子期望，并保留既有四次势上界。取 \(y=3^{1/4}\) 时，上述两个反例族的增长项变为 flavor 平均为零的反对称项；指定单位方向的完整导数至多为 \(C_d[qR+(1+R/q)C_\lambda]\)，在原秩序列上不再发散。见 [完整复核](../work/cayley-adaptive-gauge-review.md)与 [30 例矩阵检查](../work/check-cayley-adaptive-gauge.py)。但把两条角块边的幅度由一改为固定 \(\sigma\)，低频变为 \((1+2\sigma^2)^{1/4}\)：任何固定 \(y\) 都在 \(\sigma\in\{1,2\}\) 中至少一个族上留下正的 \(\sqrt n\) 物理导数增长，且两个族共用径向与双谱隙常数。因此固定标量参数的这类规约仍不能完成统一恢复；自适应参数、flavor 混合和整个径向核心上的完整方向求和尚待研究。

[全部方向修复](../work/summed-cayley-family.md)现已在明确的零 spectator 径向族及其颜色轨道上得到进一步结果。一个[实际平滑等变颜色规约](../work/summed-cayley-local-gauge.md)在整个族上等于恒等，仅消去法向方向的平均被动系数；切向系数由实际轨道度量及高、低颜色分量独立控制。颜色 CP 范数与精确单粒子矩阵随后控制全部九组角块导数。在 \(R=\sqrt n\)、偶数秩及 \(r=8q\le n/4\)、\(C_\lambda\le32nq^2\) 上，其物理导数代价除以 \(n^2\) 至多为 \(Cq/n\)，适用于整个原始截断载体和任意外部相关性。见 [全方向复核](../work/summed-cayley-family-review.md)、[规约复核](../work/summed-cayley-local-gauge-review.md)及[矩阵检查](../work/check-summed-cayley-gauge.py)。这一映射保留 Gaussian 协方差，但导数界仅在该族上成立；未控制秩一致宽度的邻域、正谱隙 spectator、法向截断或完整物理恢复。

[法向截断反例](../work/normal-screen-cutoff-obstruction.md)进一步说明现有 Gaussian 载体不能直接作一致管内截断。在合法的 \(A=0\) 扩展子基点，真实标架保持每个颜色行的长度，自适应精度为标量。允许的权重 \(\lambda=(L,0,\ldots,-L)\)、\(L\sim q\sqrt n\)、\(C_\lambda\le32nq^2\) 使两个极端行的平方半径服从 Gamma 律；固定频率、固定管宽下，截断 Gram 范数至多为 \(\exp[-L\log n+O(L)]\)。该上界对每个 flavor 旋转均成立；见 [复核](../work/normal-screen-cutoff-obstruction-review.md)。标量升频会使这一个未截断 Gaussian 构造的动能超出 \(n^2\) 尺度，但所证明的一般紧支撑角动量下界仅为 \(O(\zeta n^2/\Lambda^2)\)，并不排除重建载体。反例未估计实际 Gibbs 态在相应表示或基点邻域中的权重。

[截断 Gram 定理](../work/normal-cutoff-gram.md)对一个另行给定的紧矩阵支撑源证明真正的算符下界 \((1-\varepsilon)I\le G\le I\)。逐 Kraus 归一化得到保持残余等变性的物理量子通道，熵损失至多为 \(-\log(1-\varepsilon)\)；Gram 逆平方根的导数平方和至多为 \(B_A\varepsilon^2/(1-\varepsilon)^3\)。证明还纳入其余 spectator 法向和相对中心坐标；见 [完整复核](../work/normal-cutoff-gram-review.md)。但通用 Haar 支撑估计要求源半径 \(b\) 满足 \(b^2t^2\lesssim\kappa^2\Lambda^2\zeta^2\)，比物理管宽平方多损失一个 \(\zeta\)。配合通常的定位动能尺度，这仍与 spectator 势能的小代价要求冲突；实际源的导数和完整相互作用也未由 Gram 定理控制。

[紧支撑载体](../work/compact-screen-source.md)已在八方向参考空间提供一个替代 Gaussian 的精确构造：将正、负多项式分别乘以矩阵球行列式权重并在整个 Schur 因子上作标量归一化，保留原有颜色表示、相对 \(U(1)\) 电荷、fermion 标签及所有内积。其支撑满足 \(\|[Z_+,Z_-]\|_{\rm op}\le a\)，物理平直动能至多为 \(C(nq+C_\lambda/n)/a^2\)。两次矩阵分部积分给出线性 Casimir 界，避免用小 Gaussian 截断质量作分母；见 [独立复核](../work/compact-screen-source-review.md)。在输运前，取半径为物理管宽可得到兼容的小代价，但真实法向输运的支撑和该新权重的完整导数仍未受控；既有固定 Gaussian 占据数定理不能直接用于它。

[原生权重反例](../work/native-normal-frame-obstruction.md)还排除了一种仅依赖 Hilbert–Schmidt 等距性的推广：存在一个坐标标架把两个行列式载体的活跃模式集中到输出的两个矩阵行，使直接乘以输出矩阵球权重后的动能超出 \(a^{-2}(nq+C_\lambda/q)\) 任意固定倍数，即使标签满足 \(C_\lambda<32nq^2\)。精确 Gram 归一化不修复该失效，因为所需上界等价于未归一化能量与 Gram 的算符比较；见 [复核](../work/native-normal-frame-obstruction-review.md)。此例没有实现为实际 Sylvester 法向标架，且只针对固定未旋转载体；flavor 平均后的原生 Gram 通道及实际矩形结构仍未被排除。

[原生紧支撑真空](../work/native-screen-energy.md)直接在实际复法向空间上取矩阵球行列式权重，不依赖标架保持参考矩阵球。新的[环境逆矩估计](../work/native-screen-inverse-moment.md)利用偶对数凹密度的 Prékopa 边缘定理，恢复子空间分部积分缺少的环境梯度，证明 \(\mathbb E\operatorname{Tr}(R^2-R)\le13n^2/(81q)\)。由此，[同一真空的角块导数](../work/native-screen-corner-derivative.md)在 \(9q\le n\)、跨块谱隙 \(G\ge c\) 上同时满足 \(T_{\rm cross}\le13nq/a^2\) 与物理协变角块导数代价至多 \(234nq/c\)，完整包括标量 Gram 的导数；见 [逆矩复核](../work/native-screen-inverse-moment-review.md)和[导数复核](../work/native-screen-corner-derivative-review.md)。真空为实函数，因而与任意输入张量相乘时裸联络动能的交叉项精确为零，输入系数保持一。在固定 spectator 另满足正伴随谱隙的正则管上，加入其法向因子和相对标量因子后，完整法向真空仍有支撑半径 \(a\)、垂直代价 \(Cnq/a^2\) 及相同角块导数界；这尚未计入管度量、轨道和完整相互作用。

对原始 harmonic 带电载体，[原生能量推导](../work/native-screen-energy.md#harmonic-charged-reduction)把 flavor 平均后的问题化为加权多项式梯度与其 Gram 的算符比较；在 \(C_\lambda\le32nq^2\) 上，尚缺 \(\mathsf D\le Cn^2q\,a^{-2}\mathsf G\)，见 [完整复核](../work/native-screen-energy-review.md)。多项式插入会破坏上述真空证明使用的对数凹性；带电算符 Gram 的导数也不能用标量归一化的均值消去公式替代。

[原生径向吸收](../work/native-radial-absorption.md)把同次数 harmonic 载体的径向多项式梯度吸收到完整动能中，在硬截断范围上留下完整球面角向梯度问题。另一次精确径向分部积分给出 \(p\mathbb ET=N\)、\(\mathbb EU=p\,\operatorname{Var}(T)\)，从而对任意复 Hilbert–Schmidt 等距标架证明完整相对算符界 \(\mathsf K\le81nq^2a^{-2}\mathsf G\)；见 [全部十五式复核](../work/native-radial-absorption-review.md)。该界保留 flavor 平均、外部相关性和精确 Gram 归一化，但比目标仍多一个 \(q\)，且没有自动推广到不同次数间存在 Gram 交叉项的直和。

[原生混合载体](../work/native-mixed-screen.md)则在实际 \(A=0\) 的颜色分离法向标架上闭合带电竖直估计。此处输出矩阵球权重精确等于完整 \(n\times8q\) 参考矩阵球权重。混合 trace-free 系数载体有标量 Gram，且加权多项式梯度满足 \(\mathsf D\le8C_\lambda a^{-2}\mathsf G\)，归一化竖直动能至多为 \(a^{-2}(11nq+5C_\lambda/n)\)。见 [完整复核](../work/native-mixed-screen-review.md)。短证明使用一个最高权系数的模与梯度恒等式及联合酉不变性；独立的 Haar 块范数和导数分支计算进一步改善电荷常数。该结论保留原始混合 boson 与 fermion 耦合，但仅在固定标量角块成立，未控制正测度邻域、移动 Gram 或完整物理态。

[完整 flavor 平均检验](../work/flavor-native-charge-cost.md)把整个输入颜色行空间装入两个输出列，因而在每个 \(U(8q)\) 旋转下保留相位动量下界。共同平均 Gram 的逆平方根也不消去这个下界；见 [复核](../work/flavor-native-charge-cost-review.md)。对不限标签的任意等距标架，统一电荷项一般需要从 \(C_\lambda/n\) 放宽到至少 \(C_\lambda/q\) 的量级。在实际 Casimir 截断内，所构造序列的下界仅达到 \(nq/a^2\) 量级，而两个完整候选上界均与该真空量级相差至多常数，因此它不否定上述待证平均梯度估计。此坐标标架仍未实现为实际 Sylvester 法向空间。

[原生 Ward 恒等式](../work/native-screen-ward.md)在保留完整 flavor 平均、fermion 和算符 Gram 后，精确给出共同颜色协变性及归一化导数。对固定参考坐标中的实权重映射 \(\mathsf B\)，写 \(\mathsf G=\mathsf B^*\mathsf B=\mathsf H^2\)、\(\mathsf J=\mathsf B\mathsf H^{-1}\)，则诱导联络为 \(\alpha=\frac12[\mathsf H^{-1},d\mathsf H]\)，导数还含一个非负的正交余项；见 [完整复核](../work/native-screen-ward-review.md)。颜色 Ward 方程既不控制这些 Gram 项，也不覆盖全部多项式梯度方向。[共同协变反例](../work/covariant-native-obstruction.md)把一般未旋转标架反例延拓为真正的角块 singlet 配对，证明仅有协变性仍不足以推出对秩和所有支撑半径统一的动能比较；见 [复核](../work/covariant-native-review.md)。它未实现实际 Sylvester 标架，未加入右 flavor 平均，也未给出秩一致的输入动能或 Gibbs 权重，因而不排除实际相关态上的更强估计。

[热红外估计](../work/thermal-infrared-bound.md#relative-counting-criterion-for-energy)给出一个更具体的充分条件：相对于基态的累计态数若满足秩与质量一致的倍增界 \(\mathcal N(2u)\le e^{DN^2}\mathcal N(u)\)，则原热能量满足 \(E_{N,m}(t)\le g_N(m)+2Dt\)。这个倍增界尚未证明；它允许相消不影响能量的红外体积因子。冻结横向量子振子能消除静态负能井，但其零质量碰撞区域仍需完整相互作用控制。新的 bosonic 热迹证明已无条件改善热上界的对数系数；纯四次零维积分的一致前因子本身仍未证明，且系数改善没有消除剩余发散。

全局谷区定理已把所述低温、小固定质量下的实际热极限问题化归到 \(\mathcal V_N\)，完整交换覆盖及平滑量子定位控制了其全部径向层和标签代价。新的对数阈值分区还给出同质量、逆温度改变量为 \(O(N^{-3})\) 的全局热迹比较，其定位误差已对质量一致；扩大的谷区热迹仍需控制；若要求同温度精确比较，还需质量一致的温度估计。精确标量化简现给出另一个全局热迹上比较，其质量一致下界尚不能替代低能态计数。全伴随谱隙域与谱滤波区域已有质量一致局部上界，低惯性和大低频横向半径区域仍需控制。趋一系数的外部电荷两块定理已控制任意秩树的累计温度、标量和快模代价，并在明确分离的构型邻域内具有相容递归域；仍需覆盖其余谷区、控制完整定位梯度与标签数。参考快模的稳定 singlet 因子不能直接替代实际内部带电迹包络。相对度量覆盖本身仍不保证所需管宽、单射性或正间距。全方向横向补集已有正压力下界，故需要保留该区域；同时舍去横向四次势和角动量的直接比较会产生人工 \(m^{-2}\) 负能井。可继续研究保留这些项的多方向量子比较及其相容定位。实际低能态的非强制性仍排除用总能量一致控制 \(T+V\)；这些具体障碍没有否定题面命题。

调节真空下界还证明：若同时取 \(m/t^{7/5}\to\infty\)，目标归一化能量必发散；特别是固定 \(m/t>0\) 后降温不能替代规定的逐次极限。这个结论不否定题面，因为题面先在每个固定正温度去质量。任何分块、低温展开或 bootstrap 论证仍需说明对完整 singlet 热迹及所有相关块尺度的控制，不能预先假定黑洞态占优。

入口阅读、路线安排、复现命令与判断依据见 [研究日志](../work/journal.md)。
