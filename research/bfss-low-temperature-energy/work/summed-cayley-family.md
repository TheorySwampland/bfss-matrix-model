# Summed Cayley family derivative

On the zero-spectator radial family, the full sum over all nine corner directions admits a small normalized derivative cost after one smooth equivariant color correction. The proof keeps the Hilbert–Schmidt norm of a completely positive color map instead of replacing it by the larger row sum of its Kraus operators. The original harmonic carrier also permits a one-body estimate using its Casimir rather than its total degree.

The result is pointwise along the explicit radial family and its color orbits. The color correction is a single smooth map on a neighborhood of that entire family. No uniform bound on the width of that neighborhood, or derivative bound on a whole radial core, is asserted. The spectator here is zero; the positive-gap expander extension of the earlier one-direction calculation does not follow from this argument.

**Review status:** all twenty-three equations passed [independent review](summed-cayley-family-review.md), including complete checks of the CP and local-gauge dependencies. The complete [entry](../ENTRY.md), [problem](../input/problem.md), [normal frame](normal-screen-frame.md), [adaptive vacuum](adaptive-normal-vacuum.md), [quadratic generator](adaptive-quadratic-generator.md), [harmonic generator](harmonic-adaptive-generator.md), and [Cayley gauge](cayley-adaptive-gauge.md) were read. The new algebraic input is the [CP refinement](harmonic-cp-generator.md), and the geometric input is the [smooth local color gauge](summed-cayley-local-gauge.md).

## Statement

Let \(n\ge6\) be even, \(q\ge1\), \(r=8q\le n/4\), and \(R\ge2\). Take zero spectator, \(\omega=\kappa=1\), and the actual tuple

\[
A_1=\operatorname{diag}(R,0,-2R,R,1,-1,\ldots,1,-1),\qquad
A_2=E_{12}+E_{21},\qquad A_3=E_{23}+E_{32},
\qquad A_4=\cdots=A_9=0.
\tag{1}
\]

Use the exact Kato normal frame \(V\), its connection \(\alpha=V^*dV\), the compressed precision \(F=V^*PV\), and \(B=F^{1/4}\). Put \(y=3^{1/4}\) and \(C_0=O_y(B)B\), with the fixed Cayley function of the earlier source. The local-gauge source constructs one smooth residual-equivariant color unitary \(u(A)\), equal to \(1_n\) on every color conjugate of (1), for which

\[
C(A)=(u(A)\otimes1_r)C_0(A),\qquad
C(A)^*C(A)=B(A)^2.
\tag{2}
\]

Work on the original clipped harmonic carrier with bosonic Casimir \(C_{\rm b}=c_\alpha+c_\beta\le C_\lambda\). Hold its input vector fixed in the original coordinates when differentiating. There is an absolute constant \(C_*\), independent of \(n,q,R\), such that at every point of (1), and hence on its color orbit,

\[
\boxed{
\begin{aligned}
\mathbb E_{\rm flavor}\sum_a
\|\nabla_a(U_C\psi)\|^2
\le C_*\bigg[
&r(n^2+nR)
+\left(1+\frac{n+R\sqrt n}{r}\right)C_\lambda\\
&+(nR+n^{3/2})\sqrt{C_\lambda}
\bigg]\|\psi\|^2.
\end{aligned}
}
\tag{3}
\]

The sum includes all nine traceless Hermitian corner directions. In the proof it is bounded by the sum over all nine full Hermitian directions. The gauge is defined on that larger ambient base, so this restriction requires no separately chosen derivative.

At \(R=\sqrt n\), \(M=n+q\), and the original hard cutoff \(C_\lambda\le32nq^2\), equation (3) gives

\[
\boxed{
\frac1{2Mn^2}\,
\mathbb E_{\rm flavor}\sum_a
\|\nabla_a(U_C\psi)\|^2
\le C_*\frac qn\,\|\psi\|^2.
}
\tag{4}
\]

The estimate is uniform over the stated original carriers, mixtures, and arbitrary external correlations. It concerns the coordinate isometry derivative. A varying input section contributes its own derivative by the product rule.

## Actual spectral decomposition

Suppress the identity on the spectator index in this section. Let \(E\) be the retained-color span of \(1,2,3,4\), and let \(L_+,L_-\) be the appended positive and negative color spaces. The base operators preserve

\[
\mathbb C^n=E\oplus L_+\oplus L_-.
\tag{5}
\]

Put \(g_1=R^2+1\), \(g_2=2\), \(g_3=4R^2+1\), and use the three disjoint two-planes

\[
\begin{aligned}
u_1&=(R e_{1,1}+e_{2,2})/\sqrt{g_1},&
v_1&=(e_{1,1}-R e_{2,2})/\sqrt{g_1},\\
u_2&=(e_{2,1}+e_{3,3})/\sqrt2,&
v_2&=(e_{2,1}-e_{3,3})/\sqrt2,\\
u_3&=(-2R e_{1,3}+e_{3,2})/\sqrt{g_3},&
v_3&=(e_{1,3}+2R e_{3,2})/\sqrt{g_3}.
\end{aligned}
\tag{6}
\]

Here \(e_{I,i}\) denotes spatial flavor \(I\) and retained color \(i\). The actual endpoint frame is \(V=[1-UU^*;-iU^*]\), with \(U=LG^{-1/2}\) in the first eight spatial coordinates. It sends \(u_i\) to \(-ie_{9,i}\) and fixes \(v_i\). Consequently \(u_i\) has compressed eigenvalue \(p_i\), and \(v_i\) has eigenvalue \(f_i\), where

\[
\begin{gathered}
p_1=R^2+2,\quad p_2=3,\quad p_3=4R^2+2,\quad p_4=R^2+1,\\
f_1=4-\frac2{R^2+1},\qquad
f_2=\frac{5R^2+4}{2},\qquad
f_3=4-\frac2{4R^2+1}.
\end{gathered}
\tag{7}
\]

All other exceptional eigenvalues are among the \(p_i\). On every bulk color \(F=2\,1_r\). Thus the low spectral values lie in \([2,4]\), and the high values lie in \([R^2,5R^2]\). There are at most eight distinct values, regardless of their multiplicities.

For the covariant compression derivative define \(T=V^*PLG^{-1}\). A direct calculation on (6) gives

\[
Te_1=\frac{R(R^2-1)}{(R^2+1)^{3/2}}v_1,\qquad
Te_2=-\frac{3R^2}{2\sqrt2}v_2,\qquad
Te_3=-\frac{2R(4R^2-1)}{(4R^2+1)^{3/2}}v_3,
\tag{8}
\]

and every other column vanishes. The first and third coefficients have magnitude at most one. In particular the low spectral part of \(T\) is bounded, while its high part is \(O(R^2)\).

## Covariant coefficient

For a unit Hermitian variation \(H\) in spatial direction \(I\), let \(D\) insert \(H\otimes1_q\) in that spatial coordinate. The exact formula is

\[
\nabla F
=V^*(\partial P)V-TD^*V-V^*DT^*,
\qquad
\partial p=\{A_I,H\}.
\tag{9}
\]

Let \(P_{\rm lo},P_{\rm hi}\) be the spectral projections just described. Since \(P\ge A_I^2\) on each spatial copy and \(F\) is bounded on its low subspace, \(\|A_I V P_{\rm lo}\|\le2\). Together with \(\|A_I\|\le2R\), the intrinsic term in (9) has low–low, high–low, and high–high blocks bounded by \(C_*,C_*R,C_*R\), respectively. Equation (8) bounds the corresponding extrinsic blocks by \(C_*,C_*R^2,C_*R^2\). Hence

\[
\|P_{\rm lo}(\nabla F)P_{\rm lo}\|\le C_*,\qquad
\|P_{\rm hi}(\nabla F)P_{\rm lo}\|\le C_*R^2,\qquad
\|P_{\rm hi}(\nabla F)P_{\rm hi}\|\le C_*R^2.
\tag{10}
\]

Write \(J=(\nabla C_0)C_0^{-1}\). If \(h(x)=O_y(x^{1/4})x^{1/4}\), its spectral multiplier is \(h^{[1]}(x,z)/h(z)\). On the low–low, high–low in either order, and high–high spectral ranges this multiplier is bounded by \(C_*,C_*R^{-3/2},C_*R^{-2}\), respectively. The high–low estimate allows the larger of its two orders. The bounds follow either from the rational formula for \(h\) in the Cayley review or its divided difference. The finite number of spectral values permits summation of the spectral blocks without a dimension-dependent Schur-multiplier estimate. Therefore every unit direction satisfies

\[
\|J(H)\|\le C_*\sqrt R.
\tag{11}
\]

All matrix factors in (9) and its functional calculus preserve (5). Thus a derivative whose color support lies in \(E\times E\), \(E\times L\cup L\times E\), or \(L\times L\) has coefficient with precisely that block support, where \(L=L_+\oplus L_-\).

The bulk–bulk part is sharper than (11). The extrinsic terms vanish because \(T\) has no bulk column. For two bulk colors of the same sign \(s\), their endpoint frames agree, and \(\partial p=2sH\) only when \(I=1\). For opposite signs \(\partial p=0\). Consequently each nonzero bulk–bulk coefficient has the form

\[
J(H)=\left(\frac s4+i\vartheta_s\right)H\otimes1_r,
\qquad |\vartheta_s|\le C_*,
\tag{12}
\]

with a fixed real \(\vartheta_s\). In particular its traceless-flavor part is zero.

## Color CP norm

Put \(S_a=\operatorname{Herm}J_a\), \(H_a=i\operatorname{skew}J_a\). For either Hermitian family \(Z=S,H\), expand its traceless-flavor part as \(\sum_{v>0}C_{av}\otimes f_v\) in a trace-orthonormal Hermitian flavor basis, and define

\[
\Psi_Z(X)=\sum_{a,v>0}C_{av}XC_{av},\qquad
\lambda_Z=\|\Psi_Z\|_{{\rm HS}\to{\rm HS}},\qquad
B_Z=\Psi_Z(1),\qquad
E_Z=\sum_{a,v>0}\operatorname{Tr}(C_{av})C_{av}.
\tag{13}
\]

Choose the full Hermitian derivative basis consisting of exceptional directions, the real and imaginary exceptional–bulk roots, and bulk directions. There are only \(9\cdot4^2\) exceptional directions. Equations (11) and (13) give their square sum \(B_Z\le C_*rR P_E\), and hence their CP norm is at most \(C_*rR\).

Every root joining \(E\) to one bulk color has an off-diagonal coefficient for that split, of squared norm at most \(C_*R\). There are at most a fixed number per bulk color. Taking the flavor partial trace and discarding the positive mean square gives the Kraus square bounds

\[
P_E B_Z^{\rm star}P_E\le C_*rnR P_E,\qquad
P_L B_Z^{\rm star}P_L\le C_*rR P_L.
\tag{14}
\]

Each color Kraus operator is off-diagonal between \(E\) and \(L\). The off-diagonal CP lemma in the refinement source therefore bounds its Hilbert–Schmidt map norm by the geometric mean of the two constants in (14), giving

\[
\boxed{
\lambda_S+\lambda_H\le C_*rR\sqrt n.
}
\tag{15}
\]

Bulk–bulk derivatives contribute nothing to these CP maps by (12). This is the step at which the row-sum estimate \(rnR\) would lose a factor \(\sqrt n\).

For the pair commutator retain the actual averaged square

\[
T_S=\frac1r\operatorname{Tr}_{\rm flavor}\sum_aS_a^2.
\tag{16}
\]

The exceptional contribution is supported on four colors and bounded by \(C_*R\). The star contribution is at most \(C_*nR\) on those four colors and at most \(C_*R\) on the bulk. Finally (12), together with \(\sum t_b^2=m1_m\) on each full \(m\)-dimensional Hermitian bulk block, gives a bulk contribution at most \(C_*n1_n\). Therefore

\[
\boxed{
\|T_S\|_{\rm HS}\le C_*(nR+n^{3/2}),\qquad
D:=\sum_a\operatorname{Tr}S_a^2=r\operatorname{Tr}T_S
\le C_*r(nR+n^2).
}
\tag{17}
\]

For the passive one-body remainder, all star Kraus matrices have zero color trace. The exceptional Kraus matrices are supported on four colors, so Cauchy gives \(\|E_H\|_{\rm HS}\le4\operatorname{Tr}B_H^{\rm exc}\le C_*rR\). Equation (14) also gives \(\|B_H\|_{\rm HS}\le C_*rnR\). Consequently

\[
R_H=\frac{rB_H-E_H}{r^2-1},\qquad
\boxed{\ \|R_H\|_{\rm HS}\le C_*nR.\ }
\tag{18}
\]

These are estimates for the covariant coefficient \(J\), before including the normal connection or the color correction.

## Mean and normal connection

The actual coefficient of \(U_{C_0}\) is \(M=J-\alpha\). The smooth local color gauge has \(u=1\) on the radial orbit family, and its derivative there subtracts the mean skew coefficient in directions normal to that family. Its residual mean is the restriction to the family tangent, for which the local-gauge source proves

\[
\left\|\sum_ax_a\frac1r
\operatorname{Tr}_{\rm flavor}\bigl(i\operatorname{skew}M_a^{\rm new}\bigr)
\right\|_{\rm HS}^2
\le C_*\sum_ax_a^2.
\tag{19}
\]

That proof uses the actual orbit metric and the explicit high/low spectral subspaces. It does not kill arbitrary tangential derivatives by prescribing incompatible jets. The correction is a mean-color skew matrix, so it changes neither \(S_a\), its exact vacuum term, nor the traceless-flavor skew coefficient.

The latter coefficient is the difference of the traceless-flavor parts of \(\operatorname{skew}J\) and \(\alpha\). The frame source gives \(\sum_a\alpha_a^*\alpha_a\le C_*n1\). Removing its mean-color part raises this square bound by at most four, by the Schwarz inequality for normalized partial trace. Thus the already proved harmonic generator estimate, applied only to this mean-zero passive connection, gives

\[
\mathbb E_{\rm flavor}\sum_a
\|\mathsf D(\alpha_a-\overline\alpha_a\otimes1_r)\psi\|^2
\le C_*\frac nr C_{\rm b}\|\psi\|^2,
\qquad
\overline\alpha_a=\frac1r\operatorname{Tr}_{\rm flavor}\alpha_a.
\tag{20}
\]

Here \(r\le n/4\) and \(C_{\rm b}\ge n\ell/2\) are used only in invoking that established bound. The full Hermitian derivative sum of the frame source is available with \(h=n\).

## Harmonic estimate

After the common flavor average, the mean passive generator is orthogonal to the traceless-flavor passive generator. Pair annihilation, pair creation, and number-preserving output bidegrees are also orthogonal. Equation (19) bounds the mean part by \(C_*c_\mu\le C_*C_\lambda\).

For the covariant pair coefficient, the CP refinement gives

\[
\text{pair form}
\le D+\|T_S\|_{\rm HS}(\sqrt{c_\alpha}+\sqrt{c_\beta})
+\frac{\lambda_S}{r^2-1}C_{\rm b}.
\tag{21}
\]

For the traceless-flavor passive part of \(J\), that refinement gives

\[
\text{passive form}
\le \frac{\lambda_H}{r^2-1}C_{\rm b}
+\|R_H\|_{\rm HS}(\sqrt{c_\alpha}+\sqrt{c_\beta}).
\tag{22}
\]

Using \(\sqrt{c_\alpha}+\sqrt{c_\beta}\le\sqrt{2C_{\rm b}}\), applying the squared triangle inequality between this passive term and (20), and then substituting (15), (17), and (18), proves (3). This keeps the original harmonic carrier throughout; it never imposes a fixed degree on the squeezed output.

For completeness, at \(R=\sqrt n\) the three terms in (3), divided by \(Mn^2\), satisfy

\[
\frac{r(n^2+nR)}{Mn^2}\le C_*\frac qn,
\qquad
\frac{(1+n/r)C_\lambda}{Mn^2}
\le C_*\left(\frac qn+\frac{q^2}{n^2}\right),
\qquad
\frac{n^{3/2}\sqrt{C_\lambda}}{Mn^2}
\le C_*\frac qn.
\tag{23}
\]

Since \(q/n\le1/32\), these prove (4), with the physical coefficient \(1/(2M)\) retained.

## Finite check

The independent [summed matrix diagnostic](check-summed-cayley-gauge.py) computes the full covariant coefficient, its CP maps, and its one-body matrices. Its all-nine-direction runs include every full Hermitian color variation at \(n=6,10\), \(q=1\), and \(R=2,7,31\). The [review](summed-cayley-family-review.md#finite-diagnostic) records the exact commands, measured quantities, and successful checks of the flavor contractions. These finite matrix checks do not implement the normal connection or the local color gauge. Those terms, and the carrier estimate in the stated rank range, are controlled analytically above.

## Scope

The corrected coordinate maps are exact isometries and preserve the Gaussian covariance. At the radial family the color correction equals the identity, so the Cayley map's static oscillator expectation and quartic bound are unchanged there. The construction proves a summed derivative estimate at those family points, including derivatives transverse to the family, for one actual smooth equivariant map.

The local color extension may require a neighborhood whose width depends on rank and on \(R\); the proof gives no useful derivative bound away from the family. Zero spectator has no positive adjoint gap. In the expander family, high compressed modes can have an order-one component in a physical low retained color, so the bounded orbit-mean argument used in (19) does not apply. No normal cutoff, full tube measure, interacting energy, Gibbs weight, or thermal limit follows from (4).
