# Harmonic adaptive generator review

This independent review covers the complete [harmonic-adaptive-generator.md](harmonic-adaptive-generator.md), equations (1)–(22). The complete [entry](../ENTRY.md), [adaptive quadratic generator](adaptive-quadratic-generator.md), and [normal screen moment](normal-screen.md), together with the harmonic-carrier and Casimir construction in [radial-screen-control.md](radial-screen-control.md), were read. All twenty-two equations pass with the hypotheses in the source. The local gauge estimate uses the row range of source equation (10).

The substantive improvement is the removal of a separate directional bound for the flavor mean of the Hermitian coefficients. It does not remove their contribution to the exact vacuum term or the row/column square bound. The mean anti-Hermitian term remains necessary unless it is controlled or changed by a justified connection construction.

## Harmonic audit

The common flavor action sends the positive annihilators by a unitary flavor matrix and the negative annihilators by its conjugate, with inverse matrices if the opposite conjugation convention is used. In either convention,
\[
\sum_f a_{if}b_{jf}
\longmapsto
\sum_{h,k}\left(\sum_f g_{hf}\overline g_{kf}\right)a_{ih}b_{jk}
=\sum_h a_{ih}b_{jh}.
\]
Thus every color-pair contraction \(Q_{ij}\) is fixed. The common kernel is flavor invariant even if the chosen subspace \(\mathcal E\) itself is not. For every complex color matrix \(B\), the mean pair annihilator is the linear combination \(\sum_{i,j}B_{ij}Q_{ij}\), so it vanishes on the original harmonic carrier and all its flavor rotations. Transposition of \(B\) changes none of this.

For a Hermitian coefficient family \(H_j\), flavor expansion gives
\[
\sum_{j,v>0}C_{jv}^2
=\operatorname{Tr}_{\mathrm F}\sum_jH_j^2
-r\sum_jB_j^2
\le ra1.
\]
The mean pair term therefore vanishes without any estimate on the size or directional Gram matrix of \(B_j\). The traceless Haar covariance has the two terms shown in source equation (13). Its subtracted term is again a sum of squared mean pair annihilators and is exactly zero as a compressed form on the harmonic carrier.

For clarity, the surviving numerator is
\[
\mathcal A
=\sum_{\xi,i,j,k,l}
\overline{(C_\xi)_{ij}}(C_\xi)_{kl}
E^a_{ik}E^b_{jl},
\qquad
E^a_{ik}=\sum_fa_{if}^\dagger a_{kf},
\]
with the analogous definition for \(E^b\). Expanding the two color-generator matrices in a trace-orthonormal Hermitian basis gives the real coefficient matrix
\[
F_{uv}
=\operatorname{Tr}\left(t_u^{\mathsf T}
\sum_\xi C_\xi t_vC_\xi\right).
\]
The transpose on \(t_u\) is required. The map \(\Psi(X)=\sum_\xi C_\xi XC_\xi\) is completely positive and self-adjoint for the Hilbert–Schmidt inner product. Its Schatten-infinity norm is at most \(ra\), and duality gives the same Schatten-one norm. Interpolation gives \(\|\Psi\|_{2\to2}\le ra\). Transposition is a real Hilbert–Schmidt isometry, so \(\|F\|_{\mathrm op}\le ra\), without requiring positivity of the transposed coefficient matrix.

For any vector, including one entangled with an external space, Cauchy therefore gives
\[
\langle\mathcal A\rangle
\le ra
\left(\sum_u\|d\Gamma_a(t_u)\psi\|^2\right)^{1/2}
\left(\sum_v\|d\Gamma_b(t_v)\psi\|^2\right)^{1/2}
=ra\sqrt{c_\alpha c_\beta}\,\|\psi\|^2
\le\frac{raC}{2}\|\psi\|^2.
\]
This proves source equation (13) independently and uses no factorization of the positive, negative, or external state.

Direct bosonic normal ordering gives
\[
[\mathsf P(H),\mathsf P(H)^*]
=\operatorname{Tr}(HH^*)
+d\Gamma_a((HH^*)^{\mathsf T})
+d\Gamma_b(H^*H).
\]
The two one-body terms have square-sum bound \(a\ell\) for a Hermitian family. Creation and annihilation land in distinct bidegrees, so their sum of squared norms is twice the annihilation norm plus this commutator. Applying this to \(H_j=S_j^{\mathsf T}\) proves the exact vacuum term and coefficient in source equation (15). It would be incorrect to remove the creator merely because its mean annihilator vanishes.

## Number and constant audit

Put \(H_j=iK_j\). The mean of the number generator is
\[
i\left[d\Gamma_a(A_j\otimes1_r)
-d\Gamma_b(A_j^{\mathsf T}\otimes1_r)\right]
=i\mathsf T(A_j).
\]
The relative minus sign and the transpose identify the mixed color representation. The real Gram hypothesis on \(A_j\) implies a sum-of-squares bound by \(b_K\sum_u\mathsf T(t_u)^2\). On a fixed mixed color component this is \(b_Kc_\mu\), without the factor two incurred by estimating its orientations separately.

The flavor mean of the remaining number generator is zero. Consequently its mixed term with \(i\mathsf T(A_j)\) has zero flavor average even for a state correlated with an external system. Its squared norm is bounded by twice the sum of the two marginal squared norms, yielding exactly the non-\(b_K\) terms of source equation (17). The generic separate-orientation estimate gives \(2b_KC\); the joint estimate gives \(b_Kc_\mu\).

The number, pair annihilation, and pair creation terms land in three mutually orthogonal bidegrees. Their squared norms therefore add without another triangle factor. Equations (15) and (17) give
\[
D+3a\ell+2b_KC+
\frac{3raC+2ran\ell+2a\ell}{r^2-1},
\]
or the same expression with \(b_Kc_\mu\) in place of \(2b_KC\).

In the stated row range, \(C\ge n\ell/2\). The non-mean occupation and Casimir terms are at most
\[
aC\left[\frac6n+\frac{7r+4/n}{r^2-1}\right].
\]
After dividing by \(aC/r\), the first contribution is at most \(3/2\), the \(7r\) contribution is at most \(28/3\), and the last contribution is at most \(1/3\), using \(n\ge4r\) and \(r\ge2\). Their sum is \(67/6<12\). This proves source equations (10) and (18). For a signed Cartan weight with disjoint positive and negative ends, the signed Casimir formula gives exactly \(c_\mu=c_\alpha+c_\beta\). The replacement by \(C_\lambda\) then uses the already proved \(c_\mu\le C_\lambda\) and nonnegative coefficients.

## Gauge audit

For coordinate pullbacks \(U_O\phi(z)=\phi(Oz)\), applying the derivative and then substituting \(O^{-1}z\) gives
\[
U_O^*\mathsf D(J)U_O=\mathsf D(OJO^{-1}),
\qquad
U_O^*\partial_jU_O=\mathsf D((\partial_jO)O^{-1}).
\]
The order is consistent with the fact that coordinate pullbacks reverse matrix composition. This proves source equation (19).

The color action \(O=u\otimes1_r\) commutes with flavor, preserves each fixed Schur sector, and preserves the mixed color Casimir. It sends the family of harmonic contractions to linear combinations of that family and hence preserves its common kernel. At one point the explicitly available map
\[
u(x)=\exp\left[-\sum_j(x_j-x_{0,j})\overline K_j(x_0)\right]
\]
has precisely the prescribed anti-Hermitian first derivatives. The correction kills the mean skew part there and leaves every Hermitian part \(S_j\) unchanged.

The map \(r^{-1}\operatorname{Tr}_{\mathrm F}\) is a unital completely positive map. Its Schwarz inequality gives both square bounds for the mean skew family by applying source equation (16). The squared triangle inequality then bounds both square sums of \(J_j-\overline K_j\otimes1_r\) by \(4a1\). Applying source equation (10), with its row restriction, gives \(D+48aC/r\). No mixed color assumption is needed here because the new mean is zero.

The vacuum is invariant under every passive unitary \(U_O\), so placing it before the squeeze leaves the squeezed vacuum and its covariance unchanged. This does not imply invariance of excited states or their derivative energies.

To kill the mean on an open set, the equation is \(\partial_ju=-u\overline K_j\). Commuting its derivatives gives
\[
0=u\left([\overline K_j,\overline K_k]
-\partial_j\overline K_k+\partial_k\overline K_j\right),
\]
which is exactly the curvature sign in source equation (22). Only necessity is claimed in the source. The pointwise first-derivative choice does not supply a global solution, color equivariance, or a useful estimate on a nonflat connection.

The source correctly separates the corrected-generator estimate from the energy of a fixed physical section. Compensating a change of frame by the inverse change of input section transfers its connection term to the input derivative. Derivative components outside the image of an isometry require separate bounds. Neither issue is settled by equation (21).

## Equation audit

| Source equation | Result | Independent check |
| --- | --- | --- |
| (1) | Pass | The conjugate flavor action is unitary and fixes every color-pair contraction. |
| (2) | Pass | These are the standard fixed bidegree and \(U(n)\) Casimir values. |
| (3) | Pass | The common annihilation kernel is well defined, closed on a fixed finite sector, and flavor invariant. |
| (4) | Pass | The two square sums are the explicit one-body hypotheses. |
| (5) | Pass | The decomposition is Hermitian/skew-Hermitian and \(D\) is the exact vacuum sum. |
| (6) | Pass | This is the only additional mean-color coefficient hypothesis. |
| (7) | Pass | Direct normal ordering gives the scalar cancellation, number signs, and pair transpose. |
| (8) | Pass | Adding the orthogonal pair and number estimates gives every displayed coefficient. |
| (9) | Pass | The conjugate color orientation supplies the minus sign and transpose. |
| (10) | Pass | The row bound and the numerical estimate \(67/6<12\) give both inequalities. |
| (11) | Pass | The mean pair annihilator is a linear combination of the vanished \(Q_{ij}\). |
| (12) | Pass | Partial trace of the square gives the traceless coefficient bound. |
| (13) | Pass | Harmonicity removes both mean terms; Haar covariance and the transposed CP-map bound control the remainder. |
| (14) | Pass | Normal ordering gives the trace and both one-body matrices with the stated transposes. |
| (15) | Pass | Orthogonal pair output degrees give twice the annihilation term plus the exact commutator. |
| (16) | Pass | Expanding the Hermitian and skew squares gives the symmetrized row/column sum. |
| (17) | Pass | Separate number estimates and one squared triangle inequality give precisely these constants. |
| (18) | Pass | The three numerical contributions sum to \(67/6\), below the stated constant \(12\). |
| (19) | Pass | Direct pullback conjugation fixes the sign and order. |
| (20) | Pass | A smooth unitary realizes every finite prescribed anti-Hermitian first jet. |
| (21) | Pass | Under the row restriction of (10), the corrected square bound is \(4a\), the mean is zero, and \(D\) is unchanged. |
| (22) | Pass | Commuting the first-order equations gives the displayed necessary curvature condition. |

## Domain and scope audit

All estimates are compressed positive quadratic-form inequalities on the original fixed bidegree carrier. Tensoring the inequalities with an identity proves the assertions for arbitrary external correlations; no scalar product factorization is used. Mixtures follow by linearity, and the fixed bosonic sector is finite dimensional. The form statements therefore extend to the stated closures and integrate under the stated measurable finite-form hypotheses.

The source does not apply the original harmonic identities or Casimir values to a squeezed output. It estimates the pulled-back derivative on the original carrier. The exact vacuum term, row/column bound, nontrivial mean skew term, and the derivative of any varying input section remain distinct quantities. The complete algebraic improvement and local gauge corollary pass; neither supplies a global adaptive connection bound or a full physical BFSS recovery estimate.
