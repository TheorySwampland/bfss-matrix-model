# Partial root Coulomb slice

A selected set of strong roots can be gauge fixed locally without requiring its retained color complement to be a Lie algebra. The resulting physical Hilbert space embeds into a direct sum of ordinary partial-slice spaces, including the weak gauge directions as coordinates. The exact density is an integral of chart Jacobians, rather than the partial Faddeev–Popov determinant alone. Its scalar kinetic correction has a rank-free coefficient multiplying the strong inverse-inertia trace.

The embedding retains the complete fermionic and auxiliary gauge representation before enlarging the slice domain. It gives an actual local physical heat comparison conditional on a quantitative product-chart cover. It does not provide that cover, an interacting oscillator comparison, or a recursive tensor decomposition. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The calculation develops the [Coulomb slice kinetic bound](coulomb-slice-kinetic.md) for a root set that is not a block complement. These deductions have not undergone independent review.

## Root selection

Let \(\mathfrak g=\mathfrak{su}(N)\), with the trace metric and the real compact bracket, and let \(V=\mathfrak g^9\). Write \(q=N^2-1\). Fix a commuting diagonal tuple \(C\), with vector eigenvalues \(c_a\in\mathbb R^9\). Select the real root spaces with

\[
r_{ab}=|c_a-c_b|\ge R>0,
\qquad
E=\bigoplus_{r_{ab}\ge R}\mathfrak g_{ab},
\qquad F=E^\perp.
\tag{1}
\]

No closure condition is imposed on \(E\) or \(F\). In particular, \(F\) includes the Cartan algebra and the weak root spaces, but need not generate a subgroup of its own dimension. Set

\[
I=\left.\mathcal G_C^*\mathcal G_C\right|_E,
\qquad U=\mathcal G_C|_E I^{-1/2},
\qquad S=(\operatorname{ran}U)^\perp.
\tag{2}
\]

Here \(\mathcal G_Xv=([v,X_I]_R)_I\), and \(U:E\to V\) is an isometry. If \(m=\dim E\) and \(d=\dim F\), then

\[
\dim S=9q-m=8q+d,
\qquad
\operatorname{tr}_E I^{-1}
=2\sum_{a<b:\,r_{ab}\ge R}r_{ab}^{-2}
\le mR^{-2}.
\tag{3}
\]

Thus retaining weak gauge coordinates costs precisely \(d\) dimensions relative to eliminating all \(q\) color directions. If a convention counts only weak off-diagonal colors, add the \(N-1\) Cartan dimensions to that count.

Since \(C\in S\), write points of the affine partial slice as \(X=C+Z\), \(Z\in S\). The slice condition is only \(P_E\mathcal G_C^*X=0\). It does not imply \(\mathcal G_C^*X=0\): weak longitudinal directions remain present.

## Exact chart density

Choose an injective product chart

\[
\Phi(w,X)=\operatorname{Ad}(e^w)X,
\qquad w\in W\subset E,
\quad X\in\mathcal U\subset C+S.
\tag{4}
\]

The parameter \(w\) is understood in the compact Lie algebra convention. In the body frame, the differential of the exponential is

\[
A_w=\int_0^1 e^{-t\operatorname{ad}w}\,dt,
\qquad
D\Phi=\operatorname{Ad}(e^w)
\big[\mathcal G_X A_w|_E,\,1_S\big].
\tag{5}
\]

Because the first factor is orthogonal, the orthogonal block determinant gives

\[
J(w,X)=\left|\det_E\big(U^*\mathcal G_X A_w|_E\big)\right|.
\tag{6}
\]

The exponential derivative generally mixes \(E\) with \(F\). Consequently, (6) need not factor into the determinant at \(w=0\) times a factor depending only on \(w\). A subgroup quotient argument would miss exactly this mixing.

A useful normalization acts on the output side:

\[
B_w(X)=I^{-1/2}U^*\mathcal G_X A_w|_E.
\tag{7}
\]

At the center, \(B_w(C)=P_EA_w|_E\). Suppose

\[
\|w\|_{\rm op}\le\delta,
\qquad
\max_I\|Z_I\|_{\rm op}\le K,
\qquad
\zeta:=\delta+6K/R<1.
\tag{8}
\]

Compactness of the adjoint action gives

\[
\|A_w\|\le1,
\qquad
\|A_w-1\|\le\tfrac12\|\operatorname{ad}w\|\le\delta.
\]

Also \(\|\mathcal G_Z\|\le6K\) and \(\|I^{-1/2}\|\le R^{-1}\). Therefore

\[
\boxed{\|B_w(X)-1_E\|\le\zeta,
\qquad \|B_w(X)^{-1}\|\le(1-\zeta)^{-1}.}
\tag{9}
\]

In particular, the determinant is positive, and

\[
J(w,X)=\det(I)^{1/2}\det B_w(X).
\tag{10}
\]

The matrix \(B_w\) need not be symmetric. None of the estimates below requires symmetry. More generally, (8) can be replaced by a direct uniform bound
\(\sup_{w,X}\|B_w(X)-1_E\|\le\zeta<1\).

Condition (9) proves local nonsingularity, not global injectivity of a prescribed product domain. Injectivity in (4) is a separate chart requirement; domains may be shrunk to obtain it.

For a smooth compactly supported group-coordinate cutoff \(a(w)\), define

\[
j(X)=\int_W a(w)^2J(w,X)\,dw,
\qquad W_j(X)=j(X)^{1/2}.
\tag{11}
\]

This is the density appropriate to a partial chart. Its normalization is immaterial, but its dependence on \(X\) is essential.

## Half-density bound

For each fixed \(w\), \(B_w(X)\) is affine in \(X\). For an orthonormal slice basis \((e_A)\), put

\[
B_{w,A}=I^{-1/2}U^*\mathcal G_{e_A}A_w|_E,
\qquad M_{w,A}=B_w^{-1}B_{w,A}.
\tag{12}
\]

Differentiation of the positive determinant gives the exact real identity

\[
\frac{\Delta_S\sqrt{J(w,\cdot)}}{\sqrt{J(w,\cdot)}}
=\frac14\sum_A(\operatorname{tr}M_{w,A})^2
-\frac12\sum_A\operatorname{tr}(M_{w,A}^2).
\tag{13}
\]

For an arbitrary real matrix \(M\), \(\operatorname{tr}(M^2)\le\|M\|_{\rm HS}^2\); its trace need not be positive. Thus nonsymmetry causes no loss beyond the inverse norm in (9).

The output-side normalization in (7) also improves the derivative estimate. The trace-metric Casimir identity implies

\[
\sum_{I,a}\mathcal G_{e_I\otimes t^a}
\mathcal G_{e_I\otimes t^a}^*
=2N\,1_V.
\tag{14}
\]

Indeed, each summand is supported in spatial component \(I\), and the sum over the color basis is \(2N\) times the identity in that component. Extend the slice basis to an ambient orthonormal basis. Since \(A_w|_E(A_w|_E)^*\preceq1_{\mathfrak g}\), (14) yields

\[
\boxed{\sum_A\|B_{w,A}\|_{\rm HS}^2
\le2N\operatorname{tr}_E I^{-1}.}
\tag{15}
\]

Equations (9), (13), and (15) give

\[
\frac{\Delta_S\sqrt{J(w,\cdot)}}{\sqrt{J(w,\cdot)}}
\ge-\frac{N}{(1-\zeta)^2}\operatorname{tr}_E I^{-1}.
\tag{16}
\]

Integration over \(w\) preserves this lower bound. For the probability measure
\(d\mu_X(w)=a(w)^2J(w,X)\,dw/j(X)\), direct differentiation shows

\[
\frac{\Delta_S\sqrt j}{\sqrt j}
=\mathbb E_{\mu_X}\!\left[
\frac{\Delta_S\sqrt J}{\sqrt J}\right]
+\frac14\left(
\mathbb E_{\mu_X}|\nabla_S\log J|^2
-\left|\mathbb E_{\mu_X}\nabla_S\log J\right|^2
\right).
\tag{17}
\]

The second term is nonnegative. Consequently

\[
\boxed{\frac1{2N}\frac{\Delta_SW_j}{W_j}
\ge-\frac{\operatorname{tr}_E I^{-1}}{2(1-\zeta)^2}.}
\tag{18}
\]

The constant has no extra rank or spatial-dimension factor. In particular, the cost is at most \(m/[2(1-\zeta)^2R^2]\).

## Complete gauge constraint

Let \(\mathcal R\) be the original fermion module tensored with any auxiliary unitary gauge representation. Write the total generator as
\(Q_v=Q_v^{\rm F}+Q_v^{\rm aux}\), with every generator acting in that full module. For a physical wavefunction restricted to the slice, let \(f(X)=\Psi(X)\). Decompose its ambient momentum into fixed orthogonal components,

\[
p_{\rm amb}f=p_Sf+U\xi_f.
\]

The strong component of Gauss' law is

\[
(P_E\mathcal G_X^*U)\xi_f
=-P_E\mathcal G_X^*p_Sf-Q_Ef.
\tag{19}
\]

Its coefficient is invertible under (9) at \(w=0\). Orthogonality gives

\[
|p_{\rm amb}f|^2=|p_Sf|^2+|\xi_f|^2.
\tag{20}
\]

The second square includes all strong projected fermion and auxiliary charges, together with their couplings to every retained momentum. No neutral fast sector or vanishing auxiliary charge is assumed.

The weak constraint also has an exact description without a weak subgroup. Define

\[
D_X=U^*\mathcal G_X|_E,
\qquad
\alpha_v(X)=D_X^{-1}U^*\mathcal G_Xv,
\qquad
T_v(X)=\mathcal G_X\big(v-\alpha_v(X)\big)\in S,
\quad v\in F.
\tag{21}
\]

Then the remaining Gauss equations are

\[
\langle T_v,p_S\rangle f
+Q_{v-\alpha_v(X)}f=0.
\tag{22}
\]

Variable coefficients are applied in their displayed order. These are compensated orbit directions and their representation connection. Their local compatibility comes from the original full group action, not from constant Lie brackets in \(F\). On a constant-rank orbit stratum, their span is the tangent distribution of the orbit's intersection with the slice. It is therefore integrable even when \(F\) itself is not a Lie algebra.

Equation (22) must not be replaced by a separate weak singlet condition or a tensor-product constraint. For an upper heat comparison it can instead be dropped after an isometric physical embedding has been established.

## Orbit averaging and localization

A norm obtained by integrating over one ambient chart is not automatically the norm on its gauge saturation. The following construction handles both that multiplicity and overlapping charts.

Take finitely many injective product charts \(\Phi_j:W_j\times\mathcal U_j\to V\), with smooth real cutoffs supported strictly inside their images and factoring as

\[
\chi_j(\Phi_j(w,X))=a_j(w)b_j(X).
\tag{23}
\]

Extend these cutoffs by zero outside their chart images. Normalize Haar measure on \(G=SU(N)\) to mass one, and put

\[
\mathcal A(Y)=\sum_j\int_G\chi_j(gY)^2\,dg,
\qquad
\mathcal B(Y)=\sum_j\int_G|\nabla[\chi_j\circ g](Y)|^2\,dg.
\tag{24}
\]

Assume \(\mathcal A>0\) on the physical region being compared. Both functions are gauge invariant. Since
\(\mathcal A(\Phi_j(w,X))=\mathcal A(X)\), dividing each \(\chi_j\) by \(\sqrt{\mathcal A}\) preserves its product form. Define

\[
f_j(X)=\frac{b_j(X)}{\sqrt{\mathcal A(X)}}\Psi(X),
\qquad
j_j(X)=\int_{W_j}a_j(w)^2J_j(w,X)\,dw.
\tag{25}
\]

Gauge covariance of \(\Psi\), unitarity of \(\mathcal R\), and change of variables in each injective chart give the exact isometry

\[
\boxed{\sum_j\|f_j\|_{L^2(j_j\,dX;\mathcal R)}^2
=\|\Psi\|_{L^2(V;\mathcal R)}^2.}
\tag{26}
\]

The equality applies to the chosen invariant region, with its norm and support conditions. It does not divide by a fictitious weak subgroup volume.

Use the continuous, orbit-averaged partition of unity
\(\{\chi_j\circ g/\sqrt{\mathcal A}\}_{j,g}\) in IMS. Its localization density is exactly

\[
\mathcal L(Y)
=\frac{\mathcal B(Y)}{\mathcal A(Y)}
-\frac{|\nabla\mathcal A(Y)|^2}{4\mathcal A(Y)^2}
\le\frac{\mathcal B(Y)}{\mathcal A(Y)}.
\tag{27}
\]

At fixed \(w\), differentiation in the orthonormal slice directions of a localized physical function gives

\[
\nabla_S\left[
\frac{\chi_j(\Phi_j(w,X))}{\sqrt{\mathcal A(X)}}
\Psi(\Phi_j(w,X))\right]
=a_j(w)\rho(e^w)\nabla_Sf_j(X).
\tag{28}
\]

The ambient gradient norm is at least the norm in (28). The omitted orthogonal square contains the full representation derivative of \(\rho(e^w)\), the remaining orbital momentum, and the derivative of \(a_j\). Thus the bound does not erase a connection term from an expanded operator: it drops one complete positive gradient square.

Let \(H\) have kinetic coefficient \(1/(2N)\) and the unchanged gauge-equivariant multiplication potential \(V_N+F_N\). Orbit-averaged IMS and (28) prove

\[
\begin{aligned}
q_H[\Psi]\ge\sum_j\int_{\mathcal U_j}j_j(X)\bigg[
\frac1{2N}|\nabla_Sf_j|^2
+\langle f_j,(V_N+F_N)f_j\rangle
\bigg]dX
-\frac1{2N}\int\mathcal L(Y)|\Psi(Y)|^2dY.
\end{aligned}
\tag{29}
\]

The factors \(\mathcal A^{-1/2}\) in (25) are part of the localized function. Their derivatives contribute to the explicit IMS term (27), not to an additional slice-density correction. This distinction permits use of (18) with the unnormalized base density \(j_j\).

After \(\psi_j=\sqrt{j_j}f_j\), (18) gives an isometry into ordinary flat slice spaces and the comparison operators

\[
H_j^{\rm slice}
=-\frac1{2N}\Delta_{S_j}
+V_N(X)+F_N(X)
-\frac{\operatorname{tr}_{E_j}I_j^{-1}}
{2(1-\zeta_j)^2}.
\tag{30}
\]

Each operator acts on the full module \(\mathcal R\), with Dirichlet boundary on its slice chart. The localized functions need not satisfy (22); their compatibility and all other restrictions can be discarded by enlarging the target form domain. This is a variational enlargement after the isometry, rather than an assumed physical factorization.

If \(\mathcal L\le\Lambda\), and the indicated semibounded slice realizations have finite heat trace, min–max yields

\[
\boxed{
\operatorname{Tr}_{\rm phys}e^{-\beta H}
\le e^{\beta\Lambda/(2N)}
\sum_j\operatorname{Tr}_{L^2(\mathcal U_j;\mathcal R)}
 e^{-\beta H_j^{\rm slice}}.}
\tag{31}
\]

For an invariant local region, \(H\) in (31) denotes its corresponding localized physical realization. A global claim additionally requires that the chart construction cover its entire intended physical domain, including every region not handled by a separate localization term.

## Angular version

The slice \(S\) is linear and contains the radial vector \(X\). Every orbit vector is perpendicular to \(X\). Restricting (4) to a fixed-radius sphere therefore leaves the Jacobian (6) unchanged relative to the sphere volume elements. Moreover, \(J(w,r\omega)=r^mJ(w,\omega)\), so \(j(r\omega)=r^mj(\omega)\).

Let \(L=\dim S\), \(n=9q=L+m\), and \(q_k=(k-1)(k-3)/4\). The radial half-density identity and the centrifugal difference from the [full slice calculation](coulomb-slice-kinetic.md) then apply with \(m\) in place of its rank defect. After radial subtraction, the local scalar term is

\[
\frac{-\Delta_{S^{L-1}}+q_L}{2Nr^2}
-\frac{\operatorname{tr}_E I^{-1}}{2(1-\zeta)^2}.
\tag{32}
\]

The unchanged angular potential and Yukawa term must be added. The orbit-averaged localization argument also restricts to the sphere, using its tangential gradient in (24) and (27). Omitting the centrifugal difference would not give (32).

## Remaining quantitative requirement

Nonclosure of the weak color set is not an obstruction to the local physical comparison. It changes the density and retained constraints, both of which are handled explicitly above. The unresolved requirements are quantitative geometry and interacting heat control:

* A uniform transversality bound such as (9) is still needed. Strong center gaps alone do not imply it for arbitrary retained coordinates. In particular, a bound of order \(NR^2\) on the squared Hilbert–Schmidt size of weak residual coordinates yields only an operator-norm bound of order \(\sqrt N R\); inserting that estimate into (8) does not close the criterion.
* Local nonsingularity does not provide a useful injective product-chart radius or a rank-controlled atlas. A finite product-chart frame exists qualitatively on a compact regular region, but its number of charts and the ratio \(\mathcal B/\mathcal A\) need separate bounds.
* A small weak dimension \(d\lesssim N^2/\log D\) controls the number of extra coordinates in (3). It does not itself bound the chart count, localization cost, or heat trace in (31).
* The slice operators in (30) retain the entire nonlinear potential and Yukawa coupling. Their comparison with frozen oscillators is a further task. No independent weak-block Hamiltonian or subgroup representation has been introduced.

The precise next input is a product-chart frame with an acceptable \(\mathcal B/\mathcal A\) budget and controlled transversality on the selected-root tube. Once such a frame exists, partial gauge fixing itself does not force a block partition or a recursive tensor claim.
