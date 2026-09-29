# Spectator rotor review

This combined independent review passes equations (1)–(39) of [spectator-rotor.md](spectator-rotor.md). The geometric reviewer independently checked the expander input, global injection, metric, measure, and Jacobian derivative, then read the complete source through (34). The analytic review separately checked the Gaussian cutoff, normalization, kinetic form domain, representation, entropy, actual interaction estimates, and scaled-background corollary. The [entry](../ENTRY.md) was read in full.

The result is an equivariant isometry into the actual nine-boson spectator block. It completes the added \(SU(q)\) constraint for the preceding partial screen. The full enlarged \(SU(M)\) constraint remains open. The bosonic energy bound in source (5) and the separate Yukawa estimate in source (31) should retain their distinct meanings.

## Expander and geometry

The primary [Hastings paper, page 2](https://arxiv.org/pdf/0706.0556) explicitly includes Hermitian even degree \(D\ge4\) and gives limiting nontrivial spectral radius \(2\sqrt{D-1}/D\). Thus \(D=4\) provides a fixed gap below one. The source commutator identity for the four real and imaginary parts has factor four. Subtracting scalar traces preserves that gap and gives traceless Hermitian matrices of norm at most two. Choosing irreducible unitary pairs at the finitely many exceptional small ranks, then minimizing their positive finite-dimensional gaps, supplies constants uniform over every \(q\ge2\).

For \(d(U)=\min_{|\zeta|=1}\|U-\zeta1\|_{\rm HS}\), the complex-matrix gap gives

\[
\sum_I\|UA_IU^*-A_I\|_{\rm HS}^2
\ge\gamma\left(q-\frac{|\operatorname{Tr}U|^2}{q}\right)
\ge\frac\gamma2d(U)^2.
\]

Normality gives the exact cancellation \(\sum_I\operatorname{Tr}E_I[U,A_I]=0\). Subtracting the minimizing scalar phase from the remaining unitary factor and using Schatten Cauchy–Schwarz then gives

\[
\left|\sum_I\operatorname{Tr}E_I(UA_IU^*-A_I)\right|
\le18B_0\delta\,d(U)^2.
\]

The chosen width makes the squared distance to every other orbit point strictly larger. Hence the base point is the unique closest orbit point modulo scalars. This proves global injection, not only local invertibility.

The differential in the moving frame is \((L_A+L_E)K+V\). Normality and Jacobi imply that \(L_A^*L_E\) is self-adjoint. Its symmetric relative perturbation obeys

\[
\|I_A^{-1/2}L_A^*L_EI_A^{-1/2}\|
\le6\delta/\sqrt\gamma<1/4.
\]

The triangular tangent/normal block matrix therefore has uniformly bounded norm and inverse norm. Its normal-connection block does not affect its determinant. The volume formula

\[
dY=J(E)\,dU\,dE,
\qquad
J(E)=J_0\det(1+I_A^{-1}L_A^*L_E)>0
\]

is exact. The constant \(J_0\) includes the orbit metric determinant and the conversion from Riemannian Haar measure to probability Haar measure. It may depend strongly on \(q\); the isometry cancels it exactly, and its logarithmic derivative is zero.

The source double-commutator proof of \(\|\nabla\log J\|^2\le Cq^3\) passes, including its completely positive map estimate. There is also a short independent verification. Put \(T_E=(I_A+L_A^*L_E)^{-1}\). Jacobi's formula and Hilbert–Schmidt Cauchy–Schwarz give

\[
|D\log J(E)[V]|
=|\operatorname{Tr}(T_EL_A^*L_V)|
\le\|T_EL_A^*\|_{\rm HS}\|L_V\|_{\rm HS}.
\]

The relative perturbation bound implies \(\|T_EL_A^*\|_{\rm op}\le4/(3\sqrt\gamma)\). Its target dimension is \(q^2-1\), while the adjoint Casimir gives \(\|L_V\|_{\rm HS}^2=2q\|V\|_{\rm HS}^2\). Hence

\[
\|\nabla_{\mathcal N}\log J(E)\|^2
\le\frac{32}{9\gamma}q(q^2-1).
\]

Restricting the derivative to normal variations cannot increase this bound. The source frame terminology was corrected during review: the curve \(Ue^{itK}\) uses the left-translated frame. The trace metric is bi-invariant, so this correction changes no Casimir or kinetic formula.

## Normal Gaussian

The normal Gaussian has covariance \((2M)^{-1}\) times the orthogonal projection onto \(\mathcal N_q\). The linear functional \(E\mapsto v^*E_Iv\) has norm at most one. Its variance is consequently at most \(1/(2M)\), even though the nine matrix components are correlated.

A \(1/4\)-net of the complex unit sphere has at most \(9^{2q}\) points. For Hermitian matrices, the net controls the operator norm with factor two. A union bound over both signs and nine matrices gives, for example,

\[
\gamma_{q,M}\{\max_I\|E_I\|_{\rm op}>a\}
\le18\exp(2q\log9-Ma^2/4).
\]

This proves the source tail estimate with rank-independent constants. Since the cutoff equals one up to \(\delta/3\), choosing a fixed sufficiently large \(K_*\) makes its squared normalization at least \(1/2\) for every \(M\ge K_*q\), \(q\ge2\).

The maximum of the component operator norms is one-Lipschitz for the product Hilbert–Schmidt norm. Thus the scalar Lipschitz cutoff has weak gradient bounded by a fixed constant. With \(D=8(q^2-1)\), the Gaussian square root has gradient \(-ME\) times itself and

\[
\mathbb E_{\gamma_{q,M}}\|E\|^2=\frac{D}{2M}.
\]

The product derivative inequality and normalization lower bound yield

\[
\int\|\nabla\phi_{q,M}\|^2\,dE
\le C(MD+1)\le CMq^2.
\]

No differentiability of individual eigenvalues, independence of matrix components, or second derivative of the cutoff is needed. The cutoff vanishes for maximum operator norm at least \(\delta/2\), so its support stays strictly inside the chart of width \(\delta\).

## Kinetic form and representation

For \((\mathcal Vf)(F(U,E))=J(E)^{-1/2}f(U)\phi(E)\), change of variables cancels the complete Jacobian. The map is therefore exactly isometric with probability Haar measure. Physical conjugation acts by left translation of \(U\), leaving \(E\), \(J\), and \(\phi\) fixed. The center acts trivially, so the representation is precisely the regular representation of \(PU(q)\).

Uniform metric comparability gives the source kinetic integral with normal derivative

\[
\nabla\phi-\tfrac12\phi\nabla\log J.
\]

Combining the preceding bounds, integrating the group gradient, and dividing by the actual kinetic coefficient denominator \(2M\) gives

\[
\langle\mathcal Vf,T_Y\mathcal Vf\rangle
\le C\left[
\frac{\langle f,C_2f\rangle}{M}
+\left(q^2+\frac{q^3}{M}\right)\|f\|^2
\right].
\]

The normalization of \(C_2\) is the fundamental-trace metric, with adjoint eigenvalue \(2q\). No group-volume factor is left in this estimate.

At fixed rank the normal support is compact and lies strictly inside the tube; the group is compact as well. Smooth group functions and the Lipschitz normal cutoff therefore give compactly supported \(H^1\) functions inside the physical chart. Their zero extensions lie in the full Euclidean kinetic form domain. Smooth approximation of the normal cutoff and density of smooth functions in the group Casimir form domain complete the construction. Bounds on \(J_0^{-1}\), uniform across ranks, are unnecessary.

## Actual interaction

On the support, \(\|Y_I\|_{\rm op}\le B_*\). Thus \(\sum_I\operatorname{Tr}Y_I^2\le9B_*^2q\), and every squared commutator norm is at most \(4B_*^4q\). The coefficients \(81B_*^4\) and \((9/2)m^2B_*^2\) in source (4) follow with the prescribed ordered spatial sum and kinetic/mass normalization.

The added off-diagonal commutator has upper block \(Z_IY_J-Z_JY_I\), and its full Hilbert–Schmidt norm squared is twice the upper-block norm squared. Therefore

\[
\frac M4\sum_{I,J}\|D^Y_{IJ}\|_{\rm HS}^2
\le18MB_*^2\sum_I\|Z_I\|_{\rm HS}^2.
\]

The lower diagonal interference is controlled by \(\|[Y_I,Y_J]\|_{\rm op}\le2B_*^2\) and \(\|Z_I^*Z_J\|_1\le\|Z_I\|_{\rm HS}\|Z_J\|_{\rm HS}\). The interference with the existing off-diagonal corner-cross term requires the additional \(\eta V_{\mathrm{off},A}\) in source (30). That term is present and has the correct sign and coefficient; omitting it would not justify an additive spectator estimate. There is no new interference with the upper-left corner commutator.

These inequalities are pointwise and hence hold for arbitrary correlated states. The adaptive screen's second-moment bound gives \(\langle\mathcal R_Z\rangle=O(q+\langle L\rangle/M)\). The scalar mass addition is exact.

The sharpened Yukawa bound (31) also passes. In the source's CAR normalization, each skew block of the real one-particle matrix \(h\), with singular value \(s\), contributes a commuting Clifford operator of eigenvalues \(\pm s/2\). Thus \(\|F\|=\|h\|_1/4\). The sixteen-dimensional gamma matrices have trace norm sixteen, and diagonalizing a Hermitian matrix gives

\[
\|\operatorname{ad}_{X_I}\|_1
=\sum_{a,b}|x_a-x_b|
\le2M\|X_I\|_1.
\]

Consequently \(\|F_M(X)\|\le8M\sum_I\|X_I\|_1\). Each embedded spectator matrix has rank at most \(q\) and norm at most \(B_*\), giving exactly \(\|F_M(Y)\|\le72B_*Mq\). This bound acts on the full fermion Hilbert space; it assumes no cancellation or factorization of fermionic and bosonic states.

## Neutralization and entropy

Peter–Weyl gives one left carrier \(V_{\bar\mu}\) and its full right multiplicity \(V_\mu\) for every center-neutral charge. These are actual orthogonal subspaces after the physical isometry. The kinetic estimate is uniform on the whole Casimir block; right translations need not commute with the compressed physical Hamiltonian.

For an invariant input block \(p_\mu 1_{V_\mu}/d_\mu\otimes\sigma_\mu\), pair its carrier with the left rotor carrier into the normalized singlet and keep the right carrier maximally mixed. The old marginal is unchanged. The singlet pair has zero entropy while the right carrier contributes \(\log d_\mu\), exactly replacing the original carrier entropy. Orthogonality of charge blocks consequently gives exact equality of the total old and new entropies. The spectator kinetic estimate averages to source (33) with the mean Casimir, rather than its supremum.

In the adaptive-screen application, equality of fundamental and antifundamental degrees makes the added-color center act trivially. Its reviewed charge bound \(144\,\mathbb E C_\lambda\) is therefore admissible for \(PU(q)\). The left-index adaptive dilation commutes with the added-color action. Twirling that finite-charge-support input preserves invariant energy expectations and mean Casimir and cannot decrease entropy. For a general invariant input of finite mean Casimir and finite entropy, finite representation truncations and the isometry extend the construction as stated.

The spectator is neutral under the separate corner action and the relative block \(U(1)\), so this step preserves those previously imposed constraints. It adds the residual \(SU(q)\) constraint without introducing an auxiliary physical Hilbert space.

## Scaled background

The dilation \((\mathcal D_L\psi)(Y)=L^{-D_q/2}\psi(Y/L)\), with \(D_q=9(q^2-1)\), is unitary and commutes with conjugation. Its exact kinetic identity is

\[
\mathcal D_L^*T_M\mathcal D_L=T_{ML^2}.
\]

Applying the original construction with positive real parameter \(ML^2\) before this dilation therefore proves (36), with angular and Jacobian costs divided by \(L^2\) and the Gaussian kinetic cost still \(O(q^2)\). Indeed, physical normal coordinates satisfy \(E=LE'\), and the Gaussian amplitude becomes \(e^{-M\|E\|^2/2}\). Its physical covariance is unchanged, while its allowed normal width grows by \(L\). This verifies the exponent \(Cq-cML^2\delta^2\) in (37).

The physical support bound becomes \(B_*L\). Homogeneity then gives exactly \(L^2\) for the scalar mass, \(L^4\) for the spectator self-quartic, and \(L\) for the trace-norm Yukawa estimate. The mixed-cross term gains \(L^2\), as explicitly stated separately from (39). All these assertions use the same rank-\(M\) physical kinetic operator and introduce no new degrees of freedom.

The scaled theorem and the unscaled neutralization theorem are established within these scopes. Full \(SU(M)\) singlet recovery and the resulting rank comparison remain separate tasks.
