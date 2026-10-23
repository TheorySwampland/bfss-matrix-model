# Single-spinor normal mass

A single original BFSS supercharge has an exact Spin(7) decomposition into eight gauge-connection components and seven Higgs components. Its linear mass map at every commuting stratum has a gap-free Gram identity. The physical Gauss constraint, rather than an extra rootwise neutrality assumption, removes the mixed kinetic–mass term. The associated quadratic normal ground line has zero Berry curvature and an explicit additive derivative metric.

These are local algebraic and geometric inputs for an ordinary angular heat estimate. They do not control the nonlinear chart remainder, moving gauge-slice Jacobian, or all excited normal levels uniformly across collisions. The [entry](../ENTRY.md) was read in full. Conventions are those of [normalization](normalization.md), [polar supercharge form](polar-supercharge-form.md), and the accepted [charge-square calculation](../input/openai/threshold-bound-state/sections/02-algebra.tex). The Markdown style skill is applied. This deduction has not undergone independent review.

## Spinor decomposition

Use the Hermitian Lie bracket \([X,Y]_R=-i[X,Y]\), the Hilbert–Schmidt color scalar product, and real symmetric \(16\)-dimensional gamma matrices. Choose one real unit spinor \(\varepsilon\) with \(\Gamma^9\varepsilon=\varepsilon\). This selects one physical supercharge; no spinor average is used below.

The vectors

\[
\varepsilon,\qquad \Gamma^a\varepsilon\ (1\le a\le8),
\qquad e_A=\Gamma^{A8}\varepsilon\ (1\le A\le7)
\]

form an orthonormal spinor basis. Denote the corresponding Majoranas by \(\psi_0,\psi_a,\psi_A\), with the color index implicit. Define

\[
\Omega^A_{ab}=e_A^{\mathsf T}\Gamma^{ab}\varepsilon,
\qquad
\Phi_{abcd}=-\varepsilon^{\mathsf T}\Gamma^{abcd}\varepsilon,
\qquad 1\le a,b,c,d\le8.
\]

Clifford multiplication gives

\[
\boxed{
\sum_A\Omega^A_{ab}\Omega^A_{cd}
=\delta_{ac}\delta_{bd}-\delta_{ad}\delta_{bc}+\Phi_{abcd}.}
\tag{1}
\]

Indeed, \(\Gamma^{ab}\varepsilon\) lies in the seven-dimensional positive-chirality complement of \(\varepsilon\); its Gram matrix is the scalar plus four-form part of \(-\Gamma^{ab}\Gamma^{cd}\).

Set

\[
\mu_A(X)=\frac12\sum_{a,b=1}^8
\Omega^A_{ab}[X_a,X_b]_R.
\]

The transpose sign in the original supercharge fixes the exact decomposition

\[
\boxed{
Q_\varepsilon
=\frac1{\sqrt N}\left(p_9\cdot\psi_0+
\sum_{a=1}^8p_a\cdot\psi_a\right)
+\sqrt N\sum_{a=1}^8[X_9,X_a]_R\cdot\psi_a
-\sqrt N\sum_{A=1}^7\mu_A\cdot\psi_A.}
\tag{2}
\]

Thus the first eight potential components share the kinetic Clifford generators. They cannot be treated as eight independent anticommuting Higgs fields.

## Exact zero set

The four-form contribution in (1) vanishes after the color inner product:

\[
\sum_{a,b,c,d}\Phi_{abcd}
\langle[X_a,X_b]_R,[X_c,X_d]_R\rangle=0.
\]

This follows from invariance of the color scalar product and Jacobi. Hence

\[
\boxed{
\sum_A\|\mu_A\|_{\rm HS}^2
=\sum_{a<b\le8}\|[X_a,X_b]_R\|_{\rm HS}^2.}
\tag{3}
\]

Equation (3) is a trace/inner-product identity, not an equality of noncommutative matrix squares. Together with the eight brackets \([X_9,X_a]_R\), it proves that the full multiplier in (2) vanishes precisely on the commuting cone. Its Clifford square is the original potential

\[
L_\varepsilon^2
=\frac N2\sum_{i<j}\|[X_i,X_j]_R\|_{\rm HS}^2=V.
\tag{4}
\]

The magnetic first-order term in the square of (2) is \(X_9\cdot G_B\), with the sign convention \(G_B(w)=p\cdot\operatorname{ad}_R(w)X\). The differentiated Clifford term contains the matching \(X_9\cdot G_F\). Their sum vanishes on the original singlet space, where \(G_B+G_F=0\). This is the physical gauge cancellation in the accepted charge-square calculation.

## Linear mass without gap division

Let \(D_i\) be a commuting diagonal background, with diagonal vectors \(d_p\in\mathbb R^9\). For an unordered root \(p<q\), put \(d=d_p-d_q\). The linear spinor mass map is

\[
m_\varepsilon(d,v)
=\varepsilon^{\mathsf T}
\bigl(\Gamma(d)\Gamma(v)-d\cdot v\bigr).
\]

The simple-bivector Clifford identity gives

\[
\boxed{
m_\varepsilon(d,u)\cdot m_\varepsilon(d,v)
=|d|^2u\cdot v-(d\cdot u)(d\cdot v).}
\tag{5}
\]

The possible four-form has two copies of \(d\) and vanishes. For \(d\ne0\), the map on \(d^\perp\) is \(|d|\) times an isometry of eight real spatial directions. The two real root-color components therefore give sixteen massive real normal directions. At \(d=0\), the map vanishes without requiring a singular normalized frame.

Define

\[
\mathcal G_D\xi=([D_i,\xi]_R)_i,
\qquad \mathcal I_D=\mathcal G_D^*\mathcal G_D,
\]

and let \(T_{\varepsilon,D}\) be the derivative of the quadratic multiplier map in (2), before its factor \(\sqrt N\). Summing (5) over root spaces gives the invariant identity

\[
\boxed{
T_{\varepsilon,D}^*T_{\varepsilon,D}
=I_9\otimes\mathcal I_D-\mathcal G_D\mathcal G_D^*,
\qquad
T^*T|_{\ker\mathcal G_D^*}
\text{ has quadratic form }I_9\otimes\mathcal I_D.}
\tag{6}
\]

Suppose the coincident joint blocks have sizes \(n_A\), and put

\[
d_{\mathfrak g}=N^2-1,\qquad
h=\sum_A n_A^2-1.
\]

Then

\[
\boxed{
\operatorname{rank}T=8(d_{\mathfrak g}-h),\qquad
\ker(T|_{\ker\mathcal G_D^*})=\mathfrak z(D)^9,
\qquad \dim\ker=9h.}
\tag{7}
\]

On a nonzero fixed-radius sphere the radial direction lies in that kernel and removes one dimension. The internal coincident-block directions remain interacting; their zero linear mass does not make them free.

Mixed kinetic–mass Clifford anticommutators generally remain nonzero after linear horizontalization. If \(n_i=\varepsilon^{\mathsf T}\Gamma^i\varepsilon\), their spinor contraction is

\[
k_\varepsilon(u)\cdot m_\varepsilon(d,v)
=(u\cdot v)(n\cdot d)-(u\cdot d)(n\cdot v).
\tag{8}
\]

The real root-color rotation turns this into the residual orbital and fermionic Gauss term. Across roots it is one residual Cartan gauge generator, with parameter \(\sum_i n_iD_i\). It vanishes on the joint residual-singlet space. Imposing separate neutrality on every root would be an additional restriction and is not used here.

## Quadratic normal ground line

For one separated root, write \(r_d=|d|\) and \(n=d/r_d\). The sixteen-complex-fermion normal Hamiltonian has eight negative one-particle eigenstates, with projector

\[
P_-(d)=\frac{1-\Gamma(n)}2.
\]

Their filled Slater line has quantum metric and Berry curvature

\[
\boxed{
g^{F}_{ij}=\frac12\operatorname{Tr}(\partial_iP_-\partial_jP_-)
=\frac{2}{r_d^2}(\delta_{ij}-n_in_j),
\qquad
i\operatorname{Tr}P_-[\partial_iP_-,\partial_jP_-]=0.}
\tag{9}
\]

The curvature vanishes because the relevant three-gamma trace is zero. The normalized sixteen-real-coordinate bosonic vacuum is

\[
\phi_d(q)=\left(\frac{Nr_d}{\pi}\right)^4
e^{-Nr_d|q|^2/2}.
\]

Under the intrinsic metric-compatible normal-bundle connection, rotations of \(d^\perp\) annihilate this isotropic vacuum. Its width derivative contributes \(g^B_{ij}=2n_in_j/r_d^2\). Thus the product ground line has

\[
\boxed{g_{ij}=\frac{2\delta_{ij}}{r_d^2},
\qquad \operatorname{tr}g=\frac{18}{r_d^2},
\qquad \mathcal F_{\rm Berry}=0.}
\tag{10}
\]

The fast ground energy remains exactly zero: the bosonic \(+8r_d\) and fermionic \(-8r_d\) cancel. With normal-ordered root charge \(n_f-8\), the filled eight-fermion state is neutral. For a block color representation, the occupied determinant character cancels the empty-vacuum character, giving connected stabilizer neutrality. A discrete Weyl character on the unordered quotient is not determined by the local curvature calculation.

For block centers \(c_A\), the product-line metric is additive:

\[
\boxed{
g(\delta c,\delta c)
=2\sum_{A<B}n_An_B
\frac{|\delta c_A-\delta c_B|^2}{|c_A-c_B|^2}.}
\tag{11}
\]

Contracting it with the actual center kinetic metric \((2N)^{-1}\sum_A n_A^{-1}(-\Delta_{c_A})\) gives the Born–Huang scalar

\[
\boxed{\frac9N\sum_{A<B}
\frac{n_A+n_B}{|c_A-c_B|^2}.}
\tag{12}
\]

This is distinct from the raw Euclidean coordinate trace \(36\sum_{A<B}n_An_B/|c_A-c_B|^2\). On a separated chart these are inverse-gap costs, with no additive fast-frequency times rank-defect loss.

## Remaining heat comparison

The algebra (1)–(8) covers every commuting collision stratum without dividing by its smallest gap. The ground-line formulas (9)–(12) apply only to the separated normal sector and retain the gap denominators explicitly.

They do not include the moving gauge-slice or orbit-volume half-density contribution. At the commuting locus the latter has factor proportional to \(\prod_{A<B}|c_A-c_B|^{2n_An_B}\); its derivatives contain cross-root terms. Nor do the ground-line formulas bound the full excited Fock space or the nonlinear normal remainder.

The required ordinary heat estimate must still preserve normal zero-point cancellation while controlling these terms uniformly through singular block induction. No bound of the form \(e^{CN^2}y^{cN}\) is asserted here.
