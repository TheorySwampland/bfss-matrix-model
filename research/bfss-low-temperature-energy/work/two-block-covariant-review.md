# Two-block covariant kinetic review

The complete [two-block covariant kinetic source](two-block-covariant-kinetic.md), [entry](../ENTRY.md), and [problem](../input/problem.md) were read. The audit also checked the geometric and frozen-fiber inputs in [block normal geometry](block-normal-geometry.md), [block normal quadratic comparison](block-normal-quadratic.md), and [block-normal nonlinear completion](block-normal-completion.md), together with the scope of [coherent block stability](coherent-block-stability.md).

**Verdict: passed after a quadratic-form notation clarification.** The source proves the actual local singlet form comparison (25), with geometric cost \(20d/r^2\) and total scalar cost \(500d/r^2\). Under the separate frequency assumptions (22), its covariant internal Hamiltonian has the curvature lower bound (24). These statements retain the internal covariant kinetic coefficient exactly; they do not establish a canonical internal heat-trace product or a global collision cover.

The geometry and full measure were checked independently from the source derivation. A separate fermion specialist audited the exact supercharge normalization, the Clifford and Casimir estimate, and the real-versus-complex normal-coordinate factors. Both audits pass.

## Metric and singlet reduction

For two blocks, the internal–internal second fundamental form vanishes because the block-diagonal slice is affine. The orbit–orbit second fundamental form also vanishes: the double commutator of two cross generators with a block-diagonal background is block diagonal and hence tangent. Therefore the shape matrix has exactly the off-diagonal form in (3), with \(B=-C_YG^{-1/2}\).

The bound \(\|C_Y\|\le6a_Y\) follows by summing the nine inequalities \(\|[K,Y_I]\|_{\rm HS}\le2a_Y\|K\|_{\rm HS}\). Hence \(\|B\|\le3/16\) on the prescribed cone.

The strengthened metric inequality (6) is correct. On a singular-value plane, subtracting \(\operatorname{diag}(1,-1/2)\) from \(R^{-2}\) gives Schur complement

\[
\frac12-\frac1{3-b^2}\ge0,\qquad 0<b<1.
\]

The zero singular value is handled directly. This is stronger than the estimate with orbital coefficient \(-1\), and accounts for the stated \(6d/r^2\) cost.

For cross \(K,Y\), the commutator \([K,Y]\) is block diagonal, so its normal projection vanishes. Orbital horizontal derivatives of the scalar Jacobians consequently vanish, and singlet equivariance leaves only the fermionic color generator. The full eight-complex-species Casimir bound \(24Nd\), the inverse gap \(r^{-2}\), the metric coefficient \(1/2\), and the kinetic coefficient \(1/(2N)\) give exactly \(6d/r^2\). No fermion vacuum or internal singlet projection was inserted.

## Full measure

The volume factor \(w=\sqrt{\det_{\mathbb R}G}\) is the correct real determinant. A local gauge section parametrizes the associated bundle over \(SU(N)/S(U(n_1)\times U(n_2))\). Its block differential changes by a triangular section-connection term, while the cross-orbit differential has Gram matrix \(G\). Thus the base measure is \(w\,dX_{\rm block}\,dg\), up to a fixed Haar normalization.

All internal block coordinates remain present. Residual block conjugation imposes equivariance in those coordinates; it does not produce a further quotient measure. There is therefore no missing internal orbit determinant in (5).

The normal vertical part of a horizontal derivative annihilates \(\log w\), since \(w\) is independent of \(Y\). After flattening \(wJ\), the internal horizontal vector fields have zero divergence in the flat block and normal measure: their base coefficients are constant and their normal rotation matrices are skew. The integration by parts in (17) is consequently exact.

The gradient square in (17) must remain the complete square for \(\log(wJ)\). The source does so; no indefinite mixed gradient term is dropped.

## Jacobian derivative

The orbit-frame and normal-parallel identities (10) are consistent with differentiating \(L_X^*Y=0\). In particular the ambient normal-vector derivative is \(-UT_H^*Y\), rather than a derivative at fixed ambient \(Y\). Differentiation gives

\[
Y''_H=-T_HT_H^*Y+2UD_H^*T_H^*Y.
\]

The two color-completeness sums in (11) imply the \(7N/r^2\) bound on the summed second derivative. They also give the stronger first-derivative estimate

\[
\sum_H\|Y'_H\|^2\le\frac{N}{r^2}|Y|^2.
\]

This last bound justifies the coefficient used in the mixed term of the weighted second-derivative estimate.

The matrix order in that estimate is valid without assuming that \(P\) commutes with \(D_H\). It only uses the actual commutation of \(P=(1-W^*W)^{-1}\) with \(W^*W\):

\[
\|WP D_H^*\|_{\rm HS}^2
\le(1-\kappa^2)^{-2}\|WD_H^*\|_{\rm HS}^2.
\]

For the \(D_H^2\) term, setting \(K=PW^*W\ge0\) gives

\[
\left|\sum_H\operatorname{Tr}KD_H^2\right|
\le
\sqrt{\operatorname{Tr}K\sum_HD_HD_H^*}
\sqrt{\operatorname{Tr}K\sum_HD_H^*D_H}.
\]

The final \(-WT_H^*T_H\) contribution is favorable because the trace of a product of two positive matrices is nonnegative. These observations verify the three constants \(14,12,12\), and hence (15).

At \(\kappa=3/16\), multiplying the coefficient in (15) by \(9/1024\) gives approximately \(0.928\), strictly below \(0.929\). Thus the rounded lower bound \(\Delta_{\rm block}^h\log J\ge-N^3/r^2\) is valid.

For the orbit weight, \(\|D_H+D_H^*\|_{\rm HS}^2\le4\|R_H\|_{\rm HS}^2\) gives (16). Combining the two Laplacian bounds inside (17), and retaining the positive whole gradient square, yields cost \((9q+N^2)/(4r^2)\le3d/r^2\). Together with the vertical \(11q/r^2\) cost and the orbital \(6d/r^2\) cost, this proves the claimed \(20d/r^2\) geometric allowance.

## Supercharge curvature

For each fixed supercharge index, the operators \(c_{\alpha i}\) satisfy the stated Clifford relations. With \(\pi_i=-i\nabla_i\), the ordered kinetic commutator is \([\pi_i,\pi_j]=-\mathcal R_{ij}\). Averaging the sixteen supercharge squares therefore gives exactly the minus sign and coefficient \(1/(32N)\) in (19).

The contracted normal-index matrix has the orientation

\[
Z=2\sum_\alpha M_\alpha M_\alpha^*-16\sum_iT_iT_i^*.
\]

Both summands before subtraction are positive. The fundamental Clifford estimate follows from the adjoint-spin highest-weight bound \(\lambda\le\rho\) and the Casimir coupling to the defining representation. The dual defining factor has the same estimate. The source's conservative bound \(36(n_1+n_2)/g_{\rm pair}^2\) for each \(M_\alpha\) is valid. Real cross coordinates introduce no further factor: complexification separates conjugate rectangular orientations, and both input and output Hilbert–Schmidt norms acquire the same factor.

These facts give \(1152N/g_{\rm pair}^2\) in (21). Matrix-valued Cauchy–Schwarz applies on the tensor product of the normal-index space and the full fermion space. With (22), the factor \(1/(32N)\) then gives exactly \(36\sqrt2/r^3\) multiplying \(N_{\rm b}\) and \(288d/r^2\) as scalar cost.

The audit requested that (23) express the proved two-sided quadratic-form bound, rather than leave ambiguous whether an operator-modulus inequality was intended. The source now writes the two signs explicitly and explains the absolute form-expectation interpretation. This correction changes neither the constant nor any consequence.

## Physical consequence and boundary

The complete two-block frozen theorem contributes \(480d/r^2\) and the internal-potential loss \(2(1+2\sqrt2)V_{\rm int}/r^3\). Adding the independently checked geometric allowance gives the actual \(500d/r^2\) constant in (25). The scalar mass splits between block and cross-normal coordinates because those spaces are orthogonal. No subtraction of the physical energy zero occurs.

The statement is conditional on a chosen injective normal patch, a uniform intertwiner gap, the normal amplitude cone, and the quoted quadratic Hessian assumptions. Applying the curvature lower bound additionally requires (22); the final scope paragraph now says this explicitly.

Compact-core calculations and Dirichlet closure on relatively compact base subpatches are justified by the bounded internal multiplication coefficients and uniform local gap. The source does not claim an unbounded-base closure theorem, canonical internal heat-trace factorization, global branch selection, collision coverage, or any prescribed large-rank and mass-removal limit. These limitations are substantive and correctly retained.

## Generic block-horizontal audit

This distinct audit read [block horizontal fermion correction](block-horizontal-fermion.md) in full, including all sixteen equations. The original algebra reviewer, `/root/cluster_trace_upper/gauge_penalty_trace/commuting_shape_audit/curvature_count`, independently passed the complete source. `/root/relative_heat_control` then checked the Schur minimization, indefinite metric inequality, mixed supercharge normalization, nuclear-norm constant, oscillator absorption, and the variable-frame and curvature formulas. The root research agent independently rederived those identities as well. **The generic source passes**, with its physical remainder restrictions retained.

For the shape matrix \(S=\bigl(\begin{smallmatrix}0&B\\B^*&C\end{smallmatrix}\bigr)\), minimizing \(\|(1-S)^{-1}(h,k)\|^2\) over \(k\) is exactly the minimum-norm problem with constraint \([I,-B]v=h\). Its Gram matrix is \(I+BB^*\), giving the stated Schur metric and minimizing orbit covector. The current representation of \(B^*\) and its adjoint have the indicated signs under the anti-Hermitian orbit inner product.

The stronger generic comparison \((1-S)^{-2}\ge\operatorname{diag}(I,-I)\) also passes. Congruence reduces it to the positive matrix displayed in the source; its remaining lower diagonal block is positive by the Schur complement \(I-C-B^*B>0\). This does not require the two-block identity \(C=0\). Its orbital cost is a complete covector norm, which need not be a bounded fermionic charge for three or more blocks.

The mixed supercharge calculation has no hidden derivative of the coframe \(R\). The traced momentum coefficient vanishes by the odd Clifford trace, while \([\{R,p\},W]=-2iR\partial W\). Differentiating the ordered spatial sum in the superpotential and using \(\sum_I\Gamma^I\Gamma^{IK}=8\Gamma^K\) gives the original Yukawa term at \(R=I\), including its factor and sign.

For the nuclear estimate, the adjoint coefficient satisfies \(\|J_K\|\le2a_A\), every spin matrix in the sum has nuclear norm \(16\), and the block nuclear-norm sum is at most nine times the nuclear norm of the full coframe difference. Antisymmetrization does not increase that norm. The prescribed Majorana normalization contributes the remaining factor \(1/32\), giving exactly

\[
\|F_R-F_{R'}\|\le72a_A\|R-R'\|_1.
\]

For the positive Schur coframe, \(1-(1+t)^{-1/2}\le t/2\), combined with the full-color Casimir trace, gives \(\|I-R\|_1\le N|Y|^2/r^2\). Thus the source's sharp Hilbert–Schmidt-radius correction follows. The ordinary annihilator identity then bounds \(|Y|^2\) by \(2N_b/(Nr_f^2)+\operatorname{Tr}(\Omega_f^{-1})/N\), proving the coefficients \(144\) and \(72\) in the displayed absorption estimate. No largest-frequency bound, Gaussian restriction, or fast-vacuum selection is used.

The variable-frame identity was checked by expanding \(L_\alpha=\chi_{j\alpha}\partial_j+d_\alpha/2\). The principal and symmetric first-order terms give \(8\partial_j(G_{jk}\partial_k)\), while the antisymmetric coefficient gives \(\mathcal C_k^{\rm fr}\partial_k\). Its differentiated term combines with the remaining scalar contribution into \(\{\mathcal C_k^{\rm fr},\partial_k\}/2\). The two scalar coefficients in equation (15) are consequently \(-1/(4N)\) and \(-1/(8N)\), as written. The coframe derivative terms vanish for constant \(R\), but not for the physical variable coframe.

For unitary covariant derivatives commuting with fixed internal Clifford coefficients, antisymmetrizing both the Clifford product and the derivative product gives the coefficient \(-1/(64N)\) in equation (16). It agrees with the ordered-product curvature convention in the two-block source. A moving fermion frame that fails to commute with the fixed coefficients requires additional terms, which the generic source explicitly excludes from that formula.

The generic note therefore proves a useful rank-uniform Yukawa correction and exact kinetic remainder formulas. It does not assert that these alone bound the complete physical multiblock horizontal operator. In particular, the unresolved bosonic orbital current, variable-frame terms, and normal-connection curvature are not silently dropped, and no canonical internal heat-trace product follows.
