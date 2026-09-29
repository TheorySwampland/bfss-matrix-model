# 文献核对

核对日期：2026-09-29。上游 `main` 为 `d0c8131eb9f51453042d264498160cf9bb410486`，本地 reference `d7e9b6539ea2336cc65745ba58370b94bf3e43fd` 已包含它。采用 [完整题档](upstream/problem.md)，原始来源见 [清单](upstream/manifest.json)。

| 来源 | 已核对的内容 | 适用范围 |
| --- | --- | --- |
| [Catterall–Wiseman, 0909.4947v1](https://arxiv.org/abs/0909.4947v1)，2009-09-27，§3.3 | 正标量质量调节项、先大 N 后去调节的策略 | 与题目处方的动机一致；不提供所需三个极限的严格证明 |
| [Kadoh–Kamata, 1503.08499v1](https://arxiv.org/abs/1503.08499v1)，2015-03-29，§5 | TeX 中精确系数及低温能量预测 | 系数来自重力预测，不能用重算重力常数代替矩阵模型推导 |
| [Pateloudis et al., 2210.04881v2](https://arxiv.org/abs/2210.04881v2)，2023-03-13 | 使用 BMN 变形的精确数值检验；最新版 v2 | 调节与热力学 sector 的处理有差别；不证明这个全迹标量调节极限 |
| [Dias–Santos, 2510.07379v1](https://arxiv.org/abs/2510.07379v1)，2025-10-08；2026 年发表 | localized／nonuniform 相与 \(t\sim N^{-5/9}\) 温标 | 是不同的联合缩放问题，不能直接否定先固定正 t 再令 N 无限的命题 |

检索包括 `BFSS low temperature energy 7.407 scalar mass regulator 2026 proof`、`BFSS energy 2026 analytic` 与 `BFSS low-temperature coefficient 2026`，并阅读上表相应原文段落。本次未检出覆盖这一完整处方的证明或反例。它仍是需要验证的候选形式化，而不是因精确定义就已获得黑 D0 thermodynamics 的识别定理。

设计保留 \(g_N^2=1/N\)、指定自伴闭包与 Friedrichs form sum、全 singlet 普通迹、无加性减除，以及全部量词。固定 \(N,m,t>0\) 时热迹的有限性与调节移除后极限的存在不是同一个结论。不能由自由能逐点收敛直接推出能量收敛，也不能用 massless finite-N 热迹作为本题的起点。

固定版本 source 与完整下载记录见 [arXiv 索引](arxiv/README.md)。本轮仅建立输入与研究设计，没有计算热力学、进行拟合或启动模拟。
