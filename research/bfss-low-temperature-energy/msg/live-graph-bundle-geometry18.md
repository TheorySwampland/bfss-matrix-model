# Moving normal bundle and density condition

This note answers the geometric-interface part of the [slice task](live-graph-slice-task18.md), with the [frozen heat theorem](../work/sparse-root-graph-frozen-heat.md) as fixed input. It does not establish injectivity of the partial orbit map, a physical quotient isometry, or the transported Gauss domain. It gives an exact induced-slice metric estimate, a unitary connection on the full fast Hilbert bundle, and sufficient density estimates for the desired form comparison. The scalar-density counterexample was independently checked by a separate agent.

## Normal connection

Let \(M\) be an open slow-coordinate chart, \(B=D+A\), with every fast gap \(\omega_{ij}=|d_i-d_j|\ge r\). Let \(E_D=\mathcal Y_D\) be the real diagonal-normal bundle of rank \(n=16f\). Its orthogonal projection \(P_D\) defines the metric connection \(P_Dd\). In a smooth local orthonormal frame \(R(D):\mathbb R^n\longrightarrow E_D\), write

\[
\omega_a=R^*\partial_aR,\qquad \omega_a^*=-\omega_a,
\qquad
\mathcal D_a=\partial_a-(\omega_a y)\cdot\nabla_y.
\tag{1}
\]

The notation \(\omega_a\) in this section denotes a connection matrix, while \(\omega_{ij}\) denotes a root gap. The vertical vector field in (1) has zero divergence. Parallel transport of \(P_Dd\) is orthogonal and induces unitary pullback on

\[
\mathcal H_B=L^2(E_D,dY)\otimes\mathcal F,
\tag{2}
\]

where \(\mathcal F\) is the complete, unchanged BFSS Clifford module. Its infinitesimal generators on \(L^2\) are generally unbounded angular-momentum operators. This causes no failure of unitarity: finite-dimensional orthogonal transport gives the strongly continuous unitaries directly, and (1) acts on the smooth compact core. Closability and norm domination can be established from that geometric transport or from the local differential form. A theorem restricted to bounded operator-valued connection coefficients would need an additional extension argument here.

No bosonic oscillator eigenvector or fast Clifford eigenvector is chosen. An additional genuine unitary orbital fermion connection can be included if a physical reduction supplies it; its existence and action cannot be inferred merely from the normal frame.

After the actual translation \(Y=Z-s(B)\), the horizontal derivative becomes the affine divergence-free lift

\[
\mathcal D_a^{\rm tr}
=\partial_a+\bigl(-\omega_a z+\nabla_a^E s\bigr)\cdot\nabla_z.
\tag{3}
\]

Its transport is again unitary on the complete fast fiber. Formula (3) does not remove or recalculate any translation penalty already used in the frozen theorem; a physical form comparison must identify exactly which connection and penalty survive.

## Exact induced metric

Consider the normal slice map \(X(B,y)=B+R(D)y\), before taking a gauge quotient. Its differential is an orthogonal sum of a slow vector, a normal fast vector, and a longitudinal fast vector:

\[
dX=H+R(dy+\omega_Hy)+\mathrm {II}_H(Y),
\qquad
\bigl(\mathrm {II}_H(Y)\bigr)_{ij}
=-\frac{d_{ij}}{\omega_{ij}^2}
\bigl((h_i-h_j)\cdot Y_{ij}\bigr).
\tag{4}
\]

Here \(h_i\) is the diagonal part of the slow tangent vector \(H\); slow off-diagonal variations do not move \(E_D\). The physical norm sums both orientations of each Hermitian root. The Gram cap gives \(\sum_{I,j}|(Y_I)_{ij}|^2\le\tau^2\). Therefore

\[
\begin{aligned}
|\mathrm {II}_H(Y)|^2
&\le\frac1{r^2}\sum_{i,j}|h_i-h_j|^2|Y_{ij}|^2\\
&\le\frac{4\tau^2}{r^2}\sum_i|h_i|^2
\le\frac{4\tau^2}{r^2}|H|^2.
\end{aligned}
\tag{5}
\]

With \(S_YH=\mathrm {II}_H(Y)\), the induced slice metric is exactly

\[
g_{\rm sl}=\langle dB,(I+S_Y^*S_Y)dB\rangle
             +|dy+\omega y\,dB|^2.
\tag{6}
\]

Its inverse, in the dual horizontal derivative (1) and vertical derivative, obeys

\[
g_{\rm sl}^{-1}[d u,d u]
\ge c\sum_a|\mathcal D_a u|^2+|\nabla_yu|^2,
\qquad c=\left(1+\frac{4\tau^2}{r^2}\right)^{-1}.
\tag{7}
\]

The fast kinetic coefficient remains exactly one. At \(\tau=L/\sqrt r\), only the slow coefficient changes by \(O(r^{-3})\). Translation replaces (1) by (3) and leaves (5) with the actual \(Y=Z-s\).

There is also a useful conditional relation to a full orbit chart. Write its coordinate metric in orbit and slice blocks. For fixed slice covector \(p\), minimizing the inverse-metric quadratic form over every orbit covector gives exactly \(g_{\rm sl}^{-1}[p,p]\). Equivalently, completing the positive orbit square yields

\[
g_{\rm full}^{-1}[(q,p),(q,p)]\ge g_{\rm sl}^{-1}[p,p].
\tag{8}
\]

The inequality holds for any prescribed orbit derivative \(q\), including a fermionic representation derivative, and componentwise for Clifford-valued functions. It applies pointwise because conjugation by a fixed orbit coordinate preserves the ambient Euclidean metric. To integrate (8), one still needs the actual physical measure isometry, a valid domain, and the correct identification of all multiplication terms after the orbit change. In particular, a graph-dependent retained operator is not automatically gauge-covariant in a fixed color frame. This note does not supply that missing identification.

## Moving cap

The full Gram cap need not be invariant under normal parallel transport. Distinct root frames can rotate their spatial components differently, changing cross terms such as \(\sum_I(Y_I)_{12}(Y_I)_{23}\) in the Gram matrix. Thus it is generally wrong to assume a unitary connection on the capped fibers whose transport is just (1).

Use the complete fibers (2), and regard the cap as a varying Dirichlet domain. The total cap is open; on its compactly supported smooth core, zero extension to the complete bundle is valid. The corresponding fiber heat operators are zero-extended semigroups, and become contractions after a controlled common lower-bound shift. A direct product-form proof can alternate connection heat transport with these fiber operators. Alternatively, finite outside barriers require a globally semibounded confining extension of the full fiber operator and a justified trace limit. The barrier \(M1_{\mathrm {outside}}\) alone on an otherwise uncontrolled infinite-dimensional complement does not ensure a finite heat trace.

The parent's direct heat argument treats this analytic step separately. The geometric connection does not require differentiating the cap boundary or diagonalizing the fiber Hamiltonian.

## Density comparison

Assume the missing physical isometry gives density \(J(B,y)>0\), relative to \(dB\,dy\), and that its kinetic form satisfies the integrated version of (7). Factor

\[
J(B,y)=j(B)e^{\phi(B,y)},\qquad
Uu=e^{\phi/2}u.
\tag{9}
\]

Then \(U\) maps the physical weighted space to \(L^2(M,j\,dB;\mathcal H_B)\). The original matrix multiplication terms commute with this scalar isometry. On the Dirichlet compact core, the transformed vertical form is the original flat vertical kinetic plus the exact scalar

\[
W_{\rm v}
=\frac{\Delta_y\phi}{4N}
 +\frac{|\nabla_y\phi|^2}{8N}.
\tag{10}
\]

Thus a lower bound on \(\Delta_y\phi\), rather than a value bound on \(J\), suffices at the original fast kinetic coefficient. If the surviving fast kinetic matrix is \(C(B)=I-\lambda\Omega^{-1}\), replace \(\Delta_y\phi\) by \(\operatorname{div}_y(C\nabla_y\phi)\) and the gradient square by \(\langle\nabla_y\phi,C\nabla_y\phi\rangle\).

The horizontal derivative transforms as \(U\mathcal D_aU^*=\mathcal D_a-(\mathcal D_a\phi)/2\). For \(0<\delta<1\), a first-derivative estimate yields

\[
\begin{aligned}
\frac{c}{2N}\sum_a
\left|\mathcal D_a u-\frac12(\mathcal D_a\phi)u\right|^2
\ge{}&\frac{c(1-\delta)}{2N}\sum_a|\mathcal D_a u|^2\\
&-\frac{c(\delta^{-1}-1)}{8N}|\mathcal D\phi|^2|u|^2.
\end{aligned}
\tag{11}
\]

This avoids second slow derivatives of \(\phi\). It also applies to the affine lift (3). A sufficient scalar allowance is consequently

\[
\mathcal E_{\rm geo}
=\operatorname*{ess\,sup}_{B,y}
\left\{
\left[-\frac{\Delta_y\phi}{4N}\right]_+
+\frac{c(\delta^{-1}-1)}{8N}|\mathcal D\phi|^2
\right\}.
\tag{12}
\]

Under these hypotheses, the target form has a positive unitary-connection base kinetic with coefficient \(c(1-\delta)\), the unchanged original frozen fiber operator, and scalar loss at most \(\mathcal E_{\rm geo}\). Already-budgeted kinetic penalties must be included exactly once. For example, the contracted bounds

\[
\Delta_y\phi\ge-\frac{C N^3}{r^2},
\qquad
|\mathcal D\phi|^2\le\frac{C N^3}{r^2}
\tag{13}
\]

give \(\mathcal E_{\rm geo}/N^2=O(r^{-2})\) at fixed \(\delta\), or \(O(r^{-1})\) with \(\delta=r^{-1}\). These are sufficient budgets, not established bounds on the actual BFSS chart density. If the surviving vertical matrix is \(C=I-\lambda\Omega^{-1}\), the replacement following (10) must also be made in (12) and (13): the required contracted lower bound is on \(\operatorname{div}_y(C\nabla_y\phi)\). A lower bound on the ordinary Laplacian alone does not control that anisotropic contraction.

## Leading base density

A useful factor in (9) is the leading fast orbit Jacobian

\[
j(D)=\prod_{ij\ {\mathrm{fast}},\ i<j}\omega_{ij}^2.
\tag{14}
\]

The physical Cartan metric is \(\sum_i|dd_i|^2\) on \(\sum_i d_i=0\). A root difference has gradient-square factor two, and the spatial difference is nine-dimensional. Hence, on a fixed graph chart,

\[
\Delta_B\log j
=28\sum_{ij\ {\mathrm{fast}},\ i<j}\omega_{ij}^{-2}\ge0.
\tag{15}
\]

For \(a>0\), the scalar weighted base kinetic \(-a(2N)^{-1}j^{-1}\operatorname{div}_B(j\nabla_B)\) becomes under multiplication by \(j^{1/2}\)

\[
-\frac a{2N}\Delta_B
+\frac a{4N}\Delta_B\log j
+\frac a{8N}|\nabla_B\log j|^2.
\tag{16}
\]

Its scalar potential is nonnegative. On a Dirichlet chart of base dimension \(m=9d_S\), the diagonal kernel with respect to \(j(B)dB\) consequently satisfies

\[
j(B)p_j(t,B,B)
\le\left(\frac{N}{2\pi a t}\right)^{m/2}.
\tag{17}
\]

Thus the leading orbit density cancels in the integrated diagonal heat estimate. Its potentially large value does not itself impose an extensive entropy factor. All residual density must still be controlled through \(\phi=\log(J/j)\). Formula (17) does not establish a global base volume bound or a summable chart cover.

## Density counterexample

Uniform closeness of the density to one cannot replace (10) or (12). Let

\[
h_\omega=-\frac1{2N}\partial_x^2
+\frac{N\omega^2x^2}{2}-\frac\omega2,
\qquad
J_\omega(x)=\exp\!\left[a\cos(\sqrt{N\omega}\,x)\right],
\quad 0<a\le1.
\tag{18}
\]

The unweighted oscillator ground energy is zero. Its normalized ground state \(\psi_\omega\) has the following expectation of the exact half-density correction:

\[
\langle\psi_\omega,W_{J_\omega}\psi_\omega\rangle
=\omega\left[
-\frac{a e^{-1/4}}4
+\frac{a^2(1-e^{-1})}{16}
\right]
\le-\frac{a\omega}{8}.
\tag{19}
\]

Thus the weighted oscillator has ground energy at most \(-a\omega/8\). Choosing \(a=\log(1+\varepsilon)\) gives \(1-\varepsilon\le J_\omega\le1+\varepsilon\), yet no frequency-uniform scalar lower comparison follows as \(\omega\ge r\) grows. A fixed compact cutoff of the Gaussian proves the same deficit on any fixed interval containing zero, up to \(o(\omega)\). This is a general weighted-operator counterexample, not a claim about the actual BFSS determinant.

The same fast-frequency issue explains why replacing (7) by a generic \((1-\epsilon)\) loss on every kinetic direction is inadequate. The shifted scalar oscillator with kinetic coefficient \(1-\epsilon\) has ground energy \((\sqrt{1-\epsilon}-1)\omega/2\), unbounded below with the fast frequency. Exact vertical retention, a frequency-weighted deficit already covered by the frozen theorem, or a separate compatible rescaling of the complete boson–fermion comparison is required.

## Remaining condition

The direct bundle route survives the moving normal frame and moving Gram cap. The necessary next physical input is a genuine norm and measure isometry for the singlet chart, with the retained multiplication operator identified on that chart; a quantitative bound such as (12) for its actual residual density; and compatible closed domains after all Gauss constraints and chart localization. The induced metric calculation supplies (7), conditionally usable through (8), without a fast kinetic loss. The parent heat argument must supply the infinite-fiber trace theorem and cap limit. Neither pointwise frozen traces nor density-value estimates alone establish the requested physical heat inequality.

An independent check passed the exact metric and density formulas (4)–(17), including the physical factor four in (5), the Cartan factor 28 in (15), and the scalar heat-kernel normalization. It also checked (18)–(19). The check prompted explicit wording about shifting a lower-bounded fiber semigroup before calling it a contraction, and about propagating the anisotropic kinetic matrix through the density allowance. Those clarifications are included above. All 19 equation tags are unique; local links, math delimiters, and whitespace passed the local validation.
