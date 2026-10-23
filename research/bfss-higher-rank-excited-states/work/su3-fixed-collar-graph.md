# SU(3) fixed collar graph bound

Date: 2026-10-23. Batch: 087. A smooth numerical cutoff around the original fixed-gradient support gives an inverse-radius graph bound for the actual partition connection. The estimate holds on every physical row form domain, including arbitrary retained and complementary vectors. A complete binary-child family identifies the limitation of this particular graph power. These deductions await independent review.

The research [entry](../ENTRY.md) was read fully. The inputs are the actual switch, gradient decomposition, and coercive support in [numerical physical cover](su3-numerical-physical-cover.md), together with the physical row domains and connection in [global fast return](su3-global-fast-return.md). The retained lift used only in the final limitation is [numerical retained graph](su3-numerical-retained-graph.md). No preceding coefficient or gap is recalculated.

## Original fixed support

Use the physical quantities and fixed potential parameter

\[
\rho=|X|,\qquad \bar\rho=(1+\rho^2)^{1/2},\qquad
\mathfrak q(X)=\frac{\kappa(X)^2}{\rho^2},\qquad
\kappa^2=2V,\qquad \zeta=2^{-100}.
\tag{1}
\]

The notation \(\mathfrak q\) distinguishes the scalar potential gate from a complementary projection. Let \(R_0\ge2^{120}\), and move the original radial core gluing to \(\bar\rho\sim R_0\), as in the global construction. Write its four physical weights as \(\chi=(\chi_c,\chi_b,\chi_r,\chi_e)\).

Before normalization, the exterior fixed derivative is exactly

\[
d\mathbf u_{\rm fix}
=(\phi_b\,d\beta(d_b),\ \phi_r\,d\beta(d_r),\ d\psi),
\qquad \psi=\theta(\mathfrak q/\zeta).
\tag{2}
\]

Apply the original normalization derivative \(D^{-1}(1-\chi_{\rm ext}\chi_{\rm ext}^t)\), then the unchanged exterior radial factor. Denote the resulting four-row derivative by \(g_{\rm fix}\), with zero core component. It obeys

\[
\|g_{\rm fix}\|_{\rm HS}\le2^{60},\qquad
\operatorname{supp}g_{\rm fix}
\subset\{\bar\rho\ge R_0,\ \mathfrak q\ge\zeta/4\}.
\tag{3}
\]

Both assertions are the literal support and derivative estimates of the cover. Radial gluing derivatives and homogeneous shape derivatives are assigned to the ordinary part. The normalization is kept in (2); no fast-dependent denominator is commuted through a projection.

In common physical coordinates the fixed part of the charge connection is

\[
\Gamma_{j,\rm fix}
=\chi g_{j,\rm fix}^t-g_{j,\rm fix}\chi^t,
\qquad
\Lambda_{\rm fix}=\sum_j\sigma_j\Gamma_{j,\rm fix},
\tag{4}
\]

where \(\|\sigma(\xi)\|=|\xi|/\sqrt2\) is the actual physical charge symbol. The two row rank-one terms give

\[
\boxed{\|\Lambda_{\rm fix}(X)\|\le\sqrt2\|g_{\rm fix}(X)\|_{\rm HS}\le2^{62}.}
\tag{5}
\]

This is a bounded coefficient with coercive support. It is not a pointwise inverse-radius coefficient.

## Smooth enlarged cutoff

Use the cover's smooth switch \(H\), with \(H(s)=0\) for \(s\le0\), \(H(s)=1\) for \(s\ge1\), and \(|H'|\le3\). Define

\[
\boxed{\eta(X)
=H(2\bar\rho/R_0-1)\,
H(8\mathfrak q(X)/\zeta-1).}
\tag{6}
\]

Set \(\eta=0\) near the origin. This defines a globally smooth invariant function: its radial factor is identically zero on an open neighborhood where the quotient in (1) would be singular. It satisfies

\[
0\le\eta\le1,\qquad
\eta=1\text{ on }\operatorname{supp}\Lambda_{\rm fix},\qquad
\operatorname{supp}\eta
\subset\{\bar\rho\ge R_0/2,\ \mathfrak q\ge\zeta/8\}.
\tag{7}
\]

The weak inequalities include the support closures; the nonzero set has strict inequalities.

For the commutator tuple \(\mathcal F(X)=([X_i,X_j])_{i<j}\), the accepted bound \(\|D\mathcal F\|\le2\rho\) gives

\[
|d\mathfrak q|
\le4\sqrt{\mathfrak q}+2\mathfrak q/\rho.
\tag{8}
\]

On the potential transition in (6), \(\zeta/8<\mathfrak q<\zeta/4\) and \(\rho\ge1\), so the right side is at most \(3\sqrt\zeta\). The potential factor therefore has gradient at most \(72\zeta^{-1/2}=72\cdot2^{50}\). The radial factor contributes at most \(6/R_0\). Consequently

\[
\boxed{|d\eta|\le2^{57}.}
\tag{9}
\]

Only first derivatives are used. No characteristic cutoff is differentiated.

## Full physical form estimate

Let \(v\) be an arbitrary physical row form vector, and first work on its compact smooth core. On the support in (7),

\[
V=\tfrac12\mathfrak q\rho^2\ge2^{-104}\rho^2.
\tag{10}
\]

Also \(\rho\ge R_0/3\). The full physical Yukawa estimate \(\|V_F(X)\|\le28\rho\), together with \(R_0\ge2^{120}\), implies

\[
V-28\rho\ge2^{-105}\rho^2
\qquad\text{on }\operatorname{supp}\eta.
\tag{11}
\]

Indeed it suffices that \(\rho\ge28\cdot2^{105}<2^{110}\), well below the stated radial lower bound. The physical kinetic form is nonnegative, so the actual localized charge form obeys

\[
\|S_3(\eta v)\|^2
=q_{H_3}[\eta v]
\ge2^{-105}\|\rho\eta v\|^2.
\tag{12}
\]

The charge product rule and (9) give

\[
\|S_3(\eta v)\|
\le\|S_3v\|+2^{57}\|v\|.
\tag{13}
\]

Combining (12)--(13) yields the useful numerical estimate

\[
\boxed{\|\rho\eta v\|
\le2^{53}\|S_3v\|+2^{110}\|v\|
\le2^{111}\bigl(\|v\|^2+\|S_3v\|^2\bigr)^{1/2}.}
\tag{14}
\]

This argument localizes before using \(V-28\rho\). It does not use a global inequality bounding the unweighted kinetic or potential form by \(H_3\).

Multiplication by \(\eta\) preserves every original minimal row domain because it is smooth with bounded value and first derivative. Apply (12)--(14) to differences of compact core approximants. Their weighted images \(\rho\eta v_n\) are Cauchy, which extends (14) to the full closed form domain and identifies the limit with \(\rho\eta v\). Thus no extra weighted-integrability hypothesis on \(v\) is introduced. The same proof preserves the gauge and finite permutation restrictions.

For a complete row vector put

\[
S_0=\operatorname{diag}(S_3),\qquad
N_0(v)^2=\|v\|^2+\|S_0v\|^2.
\tag{15}
\]

The componentwise estimate and the Hilbert direct-sum triangle inequality give (14) with \(S_0\) and \(N_0\), without a row-count factor. Retained or complementary projections are not required in this deduction.

## Connection map

On the actual fixed support, \(\eta=1\) and \(\rho\ge R_0/2\). Therefore (5) and (14) prove

\[
\boxed{\|\Lambda_{\rm fix}v\|
\le\frac{2^{174}}{R_0}N_0(v),
\qquad v\in\mathscr V.}
\tag{16}
\]

More generally the same proof gives

\[
\|\rho\Lambda_{\rm fix}v\|\le2^{173}N_0(v),
\qquad
\|\mathbf1_{\rho\ge R}\Lambda_{\rm fix}v\|
\le\frac{2^{173}}R N_0(v).
\tag{17}
\]

The indicator in (17) restricts the output norm only. No input cutoff or source derivative is taken. The order of every physical multiplier, chart map and projection is unchanged.

For the energy-normalized physical graph \(N_{0,p}(v)^2=\|v\|^2+p^{-1}\|S_0v\|^2\), \(p\ge1\), (16) gives \(2^{174}\sqrt p/R_0\). On a binary retained input \(v=J_bf\), the accepted full retained graph lift costs at most two, giving \(2^{175}\sqrt p/R_0\) from the complete child-plus-macro energy graph. Arbitrarily large child energy, angular type, and macro momentum remain allowed.

Together with an ordinary-connection coefficient bound \(2^{50}/R_0\), (16) gives the convenient complete estimate \(\|\Lambda v\|\le2^{175}N_0(v)/R_0\). This combines two different controls: a decaying ordinary coefficient and a fixed coefficient paid by localized physical form energy.

## Limitation on the complete child

The inverse-radius power in (17) cannot be improved using only the complete graph. This can be seen on the actual potential-gradient collar, without introducing a new spectral or resolvent assertion.

Choose a commuting binary/regular overlap shape with \(\phi_b>0\), and scale its outer center and commuting child by \(R\). Choose a nonzero inner normal displacement \(Z_0\), independent of \(R\), so small that both fast gates equal one on a neighborhood of it. Its size can be chosen so that the limiting scalar potential ratio \(\mathfrak q/\zeta\) lies strictly inside \((1,2)\), at a value where \(\theta'\ne0\). Indeed the child's leading commutator is linear in \(RZ_0\), while the squared physical radius is proportional to \(R^2\). This ratio is a positive quadratic function of \(Z_0\) in any nonzero inner normal direction.

Take a normalized smooth physical child coefficient \(f_R\), with fixed-width inner normal support around the residual-torus orbit of \(Z_0\), and a compact slow packet around the scaled shape. One may use an invariant radial shell near \(|Z_0|\) and the prescribed neutral inner fermion factor; the bosonic shell has fixed width and is not a fast Gaussian. Reconstruct its gauge and finite Weyl action, retaining its full slow Clifford fiber. Lift by the original outer vacuum \(J_b\). The outer fast norm tends to zero on that known vacuum; hence a fixed fraction of its mass remains on a region where the original potential gate has a nonzero normal derivative and the two fast gates are constant. No inner fast projection is imposed on this complete child coefficient.

On that region, far outside the core, write the three raw exterior weights as \(u_b,u_r,\psi\), with \(D^2=u_b^2+u_r^2+\psi^2\). The fixed derivative is solely the potential derivative. Applying the exact normalization and (4) to an input in the binary row gives the literal coercive output

\[
\bigl(\Lambda_{\rm fix}(e_bv)\bigr)_e
=-\frac{u_b}{D^2}\,\sigma(d\psi)v.
\tag{18}
\]

Here \(e_b\) denotes the binary row unit vector. The limiting coefficient in (18) is nonzero. The physical Clifford symbol satisfies \(\|\sigma(d\psi)\xi\|=|d\psi|\|\xi\|/\sqrt2\), so the conclusion does not require a selected spinor. Shrinking the fixed packet neighborhood if needed gives

\[
\|\Lambda_{\rm fix}e_bJ_bf_R\|\ge c>0,
\qquad \|f_R\|=1,\qquad
k_b[f_R]\asymp R^2.
\tag{19}
\]

The last statement follows from the actual child potential on this fixed normal collar: its leading term is a strictly positive constant times \(R^2\); the child Yukawa term is only \(O(R)\), and the fixed-width packet, orbit, density and slow derivative contributions are bounded by \(O(R^2)\). The accepted outer graph lift gives \(N_0(e_bJ_bf_R)\le CR\). All packets lie in the original minimal form cores after physical reconstruction.

Thus the ratio of the two sides before the constant in a graph-to-Hilbert connection estimate is bounded below by \(c'/R\). A uniform \(R^{-1-\varepsilon}\) replacement, for any \(\varepsilon>0\), fails on these complete binary-child inputs. This is a limitation of the multiplier estimate (16)--(17), not a lower bound for the complete Schur return: the latter also contains the global inverse, its support geometry, and signed cross terms.

The result supplies the actual fixed-gradient ingredient for a global charge-return estimate. It does not replace the coherent physical connection by independent local currents or assert a selected retained inverse.
