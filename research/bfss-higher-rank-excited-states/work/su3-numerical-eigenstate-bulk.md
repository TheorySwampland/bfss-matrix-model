# SU(3) numerical eigenstate bulk

Date: 2026-10-23. Batch: 079. This note evaluates the actual binary complementary component of a localized eigenstate and the resulting retained charge source. The complete SU(2) child is retained. It uses the numerical graph and sharp diagonal inputs already proved, rather than replacing the eigenstate complement by a constructed correction. The research [entry](../ENTRY.md) was read fully.

The operator inputs are the [binary retained graph](su3-numerical-retained-graph.md), its minimal complementary charge inverse, and the [sharp retained cancellation](su3-numerical-retained-cancellation.md). The [physical cover](su3-numerical-physical-cover.md) supplies the actual cutoffs and the physical graph and exceptional-column budgets. The [complete-product dual bound](degree-four-complete-product-dual-bound.md) converts the resulting charge source into a current estimate.

## Local equation

Choose one physical unit real charge \(S_o\). For an energy eigenvector, first use its exact charge-sign decomposition, so that

\[
S_o\psi_q=q\psi_q,\qquad q^2=E\le M.
\tag{1}
\]

All estimates can subsequently be summed over signs and the complete normalized charge orbit. The exact sign-orbit mass identity in [physical core current](degree-four-physical-core-current.md), equation (22), introduces no orbit-count loss.

Use the actual binary normal chart and normalized compact embedding \(J\) on

\[
R<r<5R,\quad |B|<2^{-12}r,\quad |Y|<1,
\qquad R\ge\max\{2^{17},64M\}.
\tag{2}
\]

Let \(\tau\) be an actual real physical cutoff whose support and derivative support have interior padding in (2). Set

\[
u=\tau\psi_q,\quad f=J^*u,\quad g=(1-JJ^*)u,\quad k=[S_o,\tau]\psi_q.
\tag{3}
\]

The native physical multiplier remains to the right of \(J^*\). In particular, no commutation of \(\tau\) with \(JJ^*\) is assumed. Write

\[
B=QS_oJ,\quad U=J^*S_oQ,\quad C=QS_oQ,\quad
\Delta=J^*S_oJ-S_f,\quad Q=1-JJ^*.
\tag{4}
\]

The numerical extraction graph theorem gives \(f\in\mathcal V_f\), and therefore \(Jf,g\in\mathcal V_o\). Interior padding places \(g\) in the closed minimal complementary charge domain. On this domain the exact two-row equation is

\[
(S_f-q)f=J^*k-\Delta f-Ug,
\qquad
(C-q)g=-Bf+Qk.
\tag{5}
\]

The minimal inverse \(G_q\), extended by zero on the cokernel, is a left inverse on this domain. Consequently

\[
g=G_q(-Bf+Qk).
\tag{6}
\]

The total vector on the right of the second equation in (5) lies in the range. Its separate summands need not lie in that range; (6) only applies the already defined bounded extension of \(G_q\) to their sum. No surjectivity or self-adjoint boundary realization of \(C\) is used.

## Actual complement and retained source

The accepted numerical bounds are

\[
\|Bf\|\le2^{14}R^{-1}\|f\|_{\mathcal V_f},\quad
\|Uw\|\le18000R^{-3/2}\|S_ow\|,\quad
\|\Delta f\|\le2^{36}R^{-5/2}\|f\|_{\mathcal V_f},
\quad
\|G_q\|_{L^2\to\mathcal V_o}\le3,\quad
\|G_q\|\le4R^{-1/2}.
\tag{7}
\]

Equations (6)–(7) give the actual component bounds

\[
\boxed{
\begin{aligned}
\|g\|_{\mathcal V_o}&\le3\left(2^{14}R^{-1}\|f\|_{\mathcal V_f}+\|k\|\right),\\
\|g\|&\le4R^{-1/2}\left(2^{14}R^{-1}\|f\|_{\mathcal V_f}+\|k\|\right).
\end{aligned}}
\tag{8}
\]

Define the retained bulk source \(b=-\Delta f-Ug\), so that the literal incoming source is \(J^*k+b\). Then

\[
\boxed{
\|b\|\le2^{37}R^{-5/2}\|f\|_{\mathcal V_f}
+2^{16}R^{-3/2}\|k\|.
}
\tag{9}
\]

Indeed \(2^{36}+3\cdot18000\cdot2^{14}<2^{37}\) and \(3\cdot18000<2^{16}\). This estimate controls the entire actual complement response, including its incoming physical source. It is stronger than the bound for the isolated response to \(Bf\).

For a padded annulus define

\[
n_R^2=\|u\|_{\mathcal V_o}^2+
\|\mathbf1_{\mathcal A_R}\psi_q\|^2,
\qquad \mathcal A_R=\{R/2\le\bar\rho\le8R\}
\tag{10}
\]

with the harmless adjustment of fixed radius-comparison endpoints if the outer coordinate is used instead of \(\bar\rho\). The binary extraction theorem gives \(\|f\|_{\mathcal V_f}\le2n_R\).

On the protected refinement plateau the nonexceptional physical binary weight is identically one. Only the outer radial factor differentiates. If its actual gradient is at most \(64/R\), equation (9) implies the useful local specialization

\[
\|b\|\le2^{39}R^{-5/2}n_R
+2^{16}R^{-3/2}\|k_{\rm exc}\|.
\tag{11}
\]

Here and below \(k_{\rm exc}\) denotes restriction of the already formed multiplier column to the exceptional set; it is not the charge of a discontinuously cut form vector.

For arbitrary exterior binary shapes, the actual normalized shape-gradient bound from the physical cover and the radial derivative bound give instead

\[
\|k_{\rm ord}\|\le2^{41}R^{-1}n_R,
\qquad k=k_{\rm ord}+k_{\rm exc}+k_{\rm core}.
\tag{12}
\]

The core column is absent on annuli outside the radial gluing support. Equations (9) and (12), with this column temporarily omitted, give

\[
\|b\|^2\le
2^{116}R^{-5}\left(\|f\|_{\mathcal V_f}^2+n_R^2\right)
+2^{35}R^{-3}\|k_{\rm exc}\|^2.
\tag{13}
\]

The power \(2^{35}\) generously allows the three-term square inequality. The ordinary rounding also covers the smaller \(2^{37}\) term.

## Sum over physical annuli

Use the logarithmic partition of the [dyadic extension](su2-numerical-dyadic-extension.md), on outer scales \(R_j=2^{j/2}R_0\). Its support is \([2R_j,4R_j]\), overlap is two, and \(\sum_j|\beta_j'|^2\le576/r^2\). The actual binary radius has \(|\nabla_Xr|\le2\), so its physical gradient-square sum is at most \(2304/r^2\).

Combining the physical localization identity with the four-component normalized cover, and enlarging the radial annuli only by the fixed factors in (10), yields

\[
\sum_{j,I,\pm}n_{R_j}^2\le (M+2^{130})\mathsf G,
\qquad
\sum_{j,I,\pm}\|f_j\|_{\mathcal V_f}^2
\le4(M+2^{130})\mathsf G,
\quad \mathsf G=\sum_I\|\zeta_I\|^2.
\tag{14}
\]

There are at most nine enlarged annuli at any radius, bounded here by sixteen. The cover graph cost \(M+2^{128}\), the additional radial IMS term, and this enlarged mass overlap all fit the displayed rounding. The single binary flag bundle already includes its three possible incidences; no factor counting arbitrary coordinate patches occurs.

On an active annulus the complete center radius satisfies \(r_+\le6R_j\). Equations (13)–(14) therefore give

\[
\sum_j\|r_+^2b_j\|^2\le
\frac{2^{135}(M+2^{130})}{R_*}\mathsf G
+2^{46}\sum_jR_j\|k_{j,\rm exc}\|^2,
\qquad R_j\ge R_*.
\tag{15}
\]

The last sum is also numerical. On each such annulus, \(R_j\le\bar\rho\le6R_j\), so \(R_j\le\bar\rho^4\) for \(R_j\ge1\). The actual collective nonradial gradient is at most \(2^{60}\). The physical potential on its exceptional set obeys \(V\ge c\bar\rho^2\), with

\[
c=2^{-104},\quad C_M=(8(M+29)+2)e^{4(M+29)/5}.
\tag{16}
\]

The accepted transverse fourth-tail estimate, with the radial overlap two included, gives for \(R_*\ge20/c\)

\[
\sum_jR_j\|k_{j,\rm exc}\|^2
\le2^{120}C_MR_*^4e^{-cR_*/5}\mathsf G.
\tag{17}
\]

Hence the exceptional term in (15) is bounded by \(2^{166}C_MR_*^4e^{-cR_*/5}\mathsf G\). This argument uses the physical radius before extraction, so it does not require the retained center weight to be bounded below on an exceptional coefficient column.

For the matched current pair \((2qb_j,b_j)\), the complete-product dual constant is less than \(2^{31}\). For every \(\nu>0\), the whole binary bulk-current contribution is bounded by

\[
\boxed{
|\mathfrak R_{\rm bin,bulk}|
\le\nu\mathcal E_{\rm sum}
+\frac{2^{197}(4M+1)(M+2^{130})}{\nu R_*}\mathsf G
+\frac{2^{228}(4M+1)C_M}{\nu}
R_*^4e^{-cR_*/5}\mathsf G.
}
\tag{18}
\]

The leading ordinary source \(J^*k_{\rm ord}\) remains in the exact common-row matching. It is not charged separately in (18).

## Reconstruction

Since \(J\) is an exact isometry and \(g\perp\operatorname{ran}J\),

\[
\|u\|^2=\|f\|^2+\|g\|^2.
\tag{19}
\]

Equations (8), (12), and the same annular summation yield the convenient bound

\[
\sum_j\|g_j\|^2\le
2^{94}(M+2^{130})R_*^{-3}\mathsf G
+2^{126}C_MR_*^4e^{-cR_*/5}\mathsf G.
\tag{20}
\]

For example, the local ordinary square is at most \(2^{88}R_j^{-3}(\|f_j\|_{\mathcal V_f}^2+n_{R_j}^2)\), and the exceptional square is at most \(2^6R_j^{-1}\|k_{j,\rm exc}\|^2\). Equation (17) dominates the latter since \(R_j^{-1}\le R_j\). These generous constants preserve the exact mass identity (19).

A physical inner cutoff contributes a separate \(k_{\rm core}\) to (12), with the same coefficient \(2^{16}R^{-3/2}\) in (9). Its input is the physical compact annulus supporting that cutoff derivative. This note does not assign physical support to its later inverse output. The full local core budget and the comparison with the direct regular row are separate parts of the final assembly.
