# Matched source energy loss

Date: 2026-10-23. Batch: 083. One energy factor in the ordinary physical current budget comes from graph localization; another comes from the exact matched source pair \((2qF,F)\). The latter cannot be deleted by an energy normalization of the existing current or by an energy-independent replacement of its dual estimate. A literal cutoff source in the complete fine row already forces a loss proportional to \(q^2\), even when the annulus radius is above every energy-dependent onset and the full charge orbit is retained.

The research [entry](../ENTRY.md) was read fully. The inputs are the [complete-product dual bound](degree-four-complete-product-dual-bound.md), the [physical radial source identity](physical-radial-cutoff-source-budget.md), the [dyadic extension](su2-numerical-dyadic-extension.md), and the [whole projection current](su3-numerical-projection-transition-current.md). Their coefficients and existing calculations are not audited or changed. The following is a new obstruction within their actual complete fine current, not a global BFSS eigenstate lower bound. It leaves open a sharper estimate specific to the structured extension and transition defects.

## Origin of the ordinary energy power

Write \(P_M=1+M\), with \(q^2=E\le M\). The dyadic extension has the accepted weighted defect estimate

\[
\|\rho_+^2\mathcal D_qv\|^2
\le\frac{C_D}{R}\|v\|_{\mathcal V_f}^2,
\qquad
\|v\|_{\mathcal V_f}^2=\|v\|^2+\|S_fv\|^2.
\tag{1}
\]

The complete matched source current satisfies

\[
|\mathfrak J(F,qF;u,qu)|
\le\nu\mathfrak C[u]
+\frac{C_J(4E+1)}\nu\|\rho_+^2F\|^2.
\tag{2}
\]

Combining (1)--(2), then using the physical graph-localization bound, gives the two separate factors

\[
\frac{4E+1}{R}\|v\|_{\mathcal V_f}^2
\lesssim\frac{P_M}{R}\,P_M\mathsf m
=\frac{P_M^2}{R}\mathsf m.
\tag{3}
\]

Here \(\mathsf m\) denotes the relevant summed physical orbit mass; fixed geometric constants are suppressed only in this power count. The actual constants remain those of the cited notes.

The whole nested/direct comparison has a second occurrence of the same energy power, not solely a matched-source term. With \(e=f_n-f_d\), its accepted equation is

\[
S_fe=q e+(N_n-N_d)-(r_n-r_d).
\tag{4}
\]

The resulting graph estimate and positive fine-current comparison give

\[
\|e\|_{\mathcal V_f}
\lesssim(1+\sqrt M)R^{-3/2}n_R+K_R,
\qquad
\mathfrak C[e]\lesssim R^2\|e\|_{\mathcal V_f}^2.
\tag{5}
\]

Thus the ordinary part in (5) also has size \(P_M R^{-1}n_R^2\), followed by the physical localization \(n_R^2\lesssim P_M\mathsf m\). Improving only one application of (2) would not automatically improve this separate whole-form comparison.

## Exact matched identity

Use the actual complete fine center charge

\[
S=\sum_{j=1}^{18}c_jp_j,
\qquad
\{c_i,c_j\}=\delta_{ij},\qquad
S^2=-\frac12\Delta_y.
\tag{6}
\]

This is the complete all-singleton row of the rank-three construction, with its full slow Clifford module. Equivalently, the following calculation can be tensored with a complete-child zero mode on a nine-dimensional coarse plateau; choosing one test vector does not replace the complete child operator by a spectral truncation. The eighteen-dimensional version needs no child spectral input.

Let \(U_N\) be the existing degree-four adaptive potential, and set

\[
A_N=\frac12\{\nabla U_N,p\},\qquad
D_N=i[S,A_N],\qquad
\mathfrak C_N[u]=\langle u,i[S^2,A_N]u\rangle.
\tag{7}
\]

For a compact smooth coefficient satisfying the actual first-order equation \((S-q)u=F\), the partner is \(v=qu\), with source \(G=qF\). Its exact identity is

\[
\begin{aligned}
\mathfrak C_N[u]
&=\mathfrak J(F,qF;u,qu)\\
&=2\operatorname{Re}i\bigl(
\langle qF,A_Nu\rangle-\langle A_Nqu,F\rangle\bigr)
+2\operatorname{Re}\langle F,D_Nu\rangle.
\end{aligned}
\tag{8}
\]

The first line follows either by substituting the two charge equations in the accepted weak identity or directly by writing \(S^2u=q^2u+(S+q)F\). Moving \(S\) onto \(A_Nu\) produces two copies of the \(qF\)-pairing. The term \(\langle F,A_NF\rangle\) is real and makes no contribution to the commutator. This is the structural reason for \((2qF,F)\), rather than \((qF,F)\).

## A literal cutoff source

Choose a compact center patch \(\mathcal O\subset\mathbb R^{18}\), disjoint from the collision sets and lying in the isotropic region of the adaptive radius. On this patch the homogeneous radius is \(\rho=|y|\), and the Hessian of \(U_1\) is positive definite. Such a patch is obtained from any regular configuration with three comparable nonzero pair distances, away from the binary tubes.

Take real \(\theta\in C_c^\infty(\mathcal O)\) with \(\|\theta\|=1\), and choose a fixed coordinate direction such that

\[
b_\theta:=\int (D^2U_1)_{11}(z)\theta(z)^2\,dz>0.
\tag{9}
\]

The existing degree-four family has the exact scaling

\[
U_R(Rz)=R^4U_1(z),\qquad
D^2U_R(Rz)=R^2D^2U_1(z),
\tag{10}
\]

because its radius is homogeneous of degree one and \(\Psi_N'(r)=r^3(1+r/N)^{-3}\). Choosing the bounded-current parameter \(N=R\) is allowed: the accepted source bounds are uniform in that parameter.

For \(R\ge1\), let

\[
\theta_R(y)=R^{-9}\theta(y/R),\qquad
u_{q,R}(y)=\theta_R(y)e^{i\sqrt2q y_1}v_+,
\qquad c_1v_+=\frac1{\sqrt2}v_+,\quad\|v_+\|=1.
\tag{11}
\]

Then \(\|u_{q,R}\|=1\). Its source is exactly the cutoff commutator applied to a free charge eigenfield:

\[
(S-q)u_{q,R}=F_{q,R},\qquad
F_{q,R}=-i\sum_jc_j(\partial_j\theta_R)
e^{i\sqrt2q y_1}v_+.
\tag{12}
\]

The Clifford relation gives the pointwise identity

\[
|F_{q,R}(y)|^2=\frac12|\nabla\theta_R(y)|^2.
\tag{13}
\]

In particular, define the finite constant

\[
K_\theta=\frac12\int(1+|z|^2)^2|\nabla\theta(z)|^2\,dz>0.
\]

Then

\[
\boxed{
\|\rho_+^2F_{q,R}\|^2
=\frac{R^2}{2}\int(|z|^2+R^{-2})^2|\nabla\theta(z)|^2\,dz
\le K_\theta R^2.
}
\tag{14}
\]

The weighted source norm contains no energy factor.

The complete current is, exactly,

\[
\mathfrak C_R[u]
=\int\langle\nabla u,D^2U_R\nabla u\rangle
-\frac14\int\Delta^2U_R|u|^2.
\tag{15}
\]

Because \(\theta_R\) is real and the Hessian is real symmetric, the mixed envelope/plane-wave terms vanish. Equation (10) gives

\[
\boxed{
\mathfrak C_R[u_{q,R}]
=2q^2R^2b_\theta+\mathfrak C_1[\theta v_+]
\ge2q^2R^2b_\theta.
}
\tag{16}
\]

The last inequality uses the accepted positive complete-current identity, valid for this compact collision-free coefficient. Combining (8), (14), and (16) yields

\[
\frac{|\mathfrak J(F_{q,R},qF_{q,R};u_{q,R},qu_{q,R})|}
{\|\rho_+^2F_{q,R}\|^2}
\ge\frac{2b_\theta}{K_\theta}q^2.
\tag{17}
\]

The construction is in one actual fine row, so it needs no comparison between different extractions. If a Weyl extension is required for the coefficient convention, take \(\mathcal O\) inside one disjoint regular cell and extend the coefficient and source by the genuine finite action. Normalization divides all expressions by the same finite factor, preserving (14)--(17).

The annulus may grow with energy. For example choose \(R(q)\) larger than every prescribed numerical onset at \(M=q^2\); the ratio in (17) is unchanged. Thus this obstruction is not caused by using a high-energy test below the domain of an available lift or inverse.

## Failure of an energy independent dual replacement

Suppose the matched estimate (2) could be replaced, on this same complete current and all its actual cutoff sources, by

\[
|\mathfrak J(F,qF;u,qu)|
\le\nu\mathfrak C_R[u]
+\frac{C_*}{\nu}\|\rho_+^2F\|^2,
\tag{18}
\]

with \(C_*\) independent of \(q\) and of admissible \(R\). Take \(\nu=1/2\) and the exact pair (12). Equations (8), (14), and (16) imply

\[
q^2b_\theta R^2
\le\frac12\mathfrak C_R[u_{q,R}]
\le2C_*K_\theta R^2.
\]

This is false as \(q\to\infty\). More generally, any coefficient in place of \(4E+1\) that is \(o(E)\) fails on this family. The obstruction uses the literal retained charge equation and its partner, not an arbitrarily chosen unrelated source.

Retaining the normalized charge orbit does not cancel it. At the fixed plane-wave momentum, the normalized free physical charges act by norm-preserving constant Clifford matrices. Form that orbit before multiplying by \(\theta_R\), just as the physical cutoff source construction forms its orbit before localization; the localized vector is not declared to be an eigenvector. Split each resulting coefficient into the two eigenspaces of the selected charge symbol. Formula (12) applies with \(q\) or \(-q\); (14) and (16) are multiplied by the component's squared norm. Summing over the complete orbit and both signs preserves their ratio because these squared norms sum to the original orbit norm. Every complete current in (16) is nonnegative. There is no signed cancellation and no artificial factor equal to the number of charge words.

## Why normalization does not help

Multiplying the current operator by \(P_M^{-1}\) replaces \(A\), \(D=i[S,A]\), \(\mathfrak C\), and the exact source current \(\mathfrak J\) by their values divided by \(P_M\). Applying Young's inequality relative to the new positive form gives

\[
\frac{|\mathfrak J|}{P_M}
\le\nu\frac{\mathfrak C}{P_M}
+\frac{C_J(4E+1)}{\nu P_M}\|\rho_+^2F\|^2.
\tag{19}
\]

The positive mass floor is simultaneously divided by \(P_M\). Multiplying back to compare with physical mass gives exactly (2). A factor has moved between the positive form and its dual coefficient; none has been removed.

Replacing \(S\) and \(q\) by \(S/\sqrt{P_M}\) and \(q/\sqrt{P_M}\) has the same effect. The source becomes \(F/\sqrt{P_M}\), the Hamiltonian current becomes \(\mathfrak C/P_M\), and the exact two-source identity becomes \(\mathfrak J/P_M\). The center-current dual norm relative to the rescaled positive form changes as well. Treating that dual norm as unchanged would be inconsistent with (16)--(18).

The complete child charge cannot supply a hidden compensating factor in this normalization: it commutes with the existing center current, and no positive child-energy term occurs in the current form. A different current or a source-specific structural cancellation would require a new estimate.

## Scope of a remaining improvement

Equations (17)--(19) rule out removing the matched-source energy loss by a universal normalized-current argument. They do not prove that the final ordinary coefficient \(P_M^2/R\) is optimal on actual global BFSS eigenfields. The defect \(F=\mathcal D_qv\), the actual bulk source, and a nested/direct difference are more restricted than the general literal cutoff source used here.

For example, a new estimate of the form

\[
\|\rho_+^2\mathcal D_qv\|^2
\le\frac{C}{P_MR}\|v\|_{\mathcal V_f}^2
\tag{20}
\]

on the actual energy-selected input, or an equally strong correlated bound on its complete current, would remove one factor from this particular extension contribution. No such gain follows from the accepted arbitrary-graph estimate (1). The separate positive fine-form mismatch in (5) would still need an improvement or a cancellation in the assembled identity. Neither is supplied by simply normalizing \(q\).

The core budget is a different bookkeeping issue. The displayed complete bounds in [inner core budget](su3-numerical-inner-core-budget.md), equations (16), (18)--(21), already include their source partner and state/graph comparison terms. When using those final whole-current estimates, an additional generic graph-comparison factor must not be multiplied into them again. This observation is consistent with sharpening an overestimated core energy power; it does not remove the genuine factor demonstrated by (17).

The full-child and charge-orbit scope has been preserved throughout. No point eigenvalue, lower bound on the actual global eigenstate source, or optimal global capture radius is proved here. The result identifies precisely why an energy-independent dual shortcut is unavailable and what genuinely new structured-source estimate would be needed beyond the improved current ledger.
