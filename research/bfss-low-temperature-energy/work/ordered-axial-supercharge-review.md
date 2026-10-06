# Ordered axial supercharge review

This independent review covers the entire [ordered axial supercharge source](ordered-axial-supercharge.md), equations (1)–(27), its domain statement, external-representation extension, and scope. The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The ambient traced supersquare and harmonic kinetic density were used as the previously reviewed dependencies in the [operator audit](operator-audit.md) and [ordered kinetic source](ordered-oblique-block-kinetic.md). Their earlier full audits were not repeated. A separate [domain check](../msg/axial-domain-check18.md) independently examined equivariance, external coefficients, and the closure.

All twenty-seven equations pass. The source gives the actual first-order pullback with its live block derivative and Hermitian cubic term. It also correctly computes why the coordinate part alone has noncanonical Yukawa coefficients. No correction was required by this review. The source supplies no uniform estimate for those additional terms and no new thermal comparison.

## Coordinate and orbital audit

The ordering of the spectra of \(B_1^+\) and \(B_1^-\) determines a unique upper spectral subspace. A frame for that subspace and its complement determines the group element up to \(H=S(U(p)\times U(q))\). This associated-bundle coordinate description remains smooth when eigenvalues collide inside either block. The cross map \(L_1\) stays invertible because its singular values are cross spectral gaps. No amplitude bound on the other block matrices or on \(Y\) is used.

For body tangent variations, the orthogonal block, transverse, and distinguished cross components are

\[
u=H+C_YK,\qquad v=Z+DK,\qquad w=L_1K.
\]

Pairing the coordinate covector with the inverse tangent map gives

\[
\langle\xi,u\rangle+\langle\zeta,v\rangle
+\left\langle L_1^{-*}
\left(\ell-C_Y^*\xi-D^*\zeta\right),w\right\rangle.
\]

Thus the ambient momentum in the missing \(X_1^{\mathfrak m}\) direction is exactly

\[
M\left(\ell-C_Y^*P_B-D^*P_Y\right),
\qquad M=L_1^{-*}.
\]

This directly checks the matrix order in (9) and (12). In particular, the live block derivative is part of the missing ambient momentum. It cannot be dropped when the orbital derivative is replaced by a finite coefficient generator.

The signs follow without an orbital convention left implicit. For \(g(\theta)=e^{\theta it^a}\),

\[
\delta_a=-f^{abc}X_I^b\partial_{X_I^c}
=-iG_{\rm bos}^a,
\qquad
-i\delta_a=-G_{\rm bos}^a.
\]

The total Gauss condition therefore gives

\[
-i\delta_a=G_{\rm F}^a+G_{\rm ext}^a=\ell_a.
\]

To see the fermion-frame contribution explicitly, let \(\rho\) be the complete finite fermion and external coefficient representation. The reduced equivariance condition has the local form \(\Psi(gX)=\rho(g)\Psi(X)\). Differentiating the coefficient representation along the orbital direction gives \(i\ell_a\), and hence the displayed momentum \(\ell_a\). At fixed coset coordinate the frame is independent of \(B,Y\), so their derivatives introduce no additional frame connection. A horizontal local coset section may be chosen at a point; residual equivariance then transports the body-frame formula to every section.

Since the ambient supercharge is first order, this is a direct chain-rule substitution with the Clifford coefficient on the left. No adjoint or integration by parts is used in deriving (12), and no derivative of \(M\) belongs in that formula.

## Determinant and Clifford audit

The real slice density is \(J=\mathfrak p^2\). Scalar density conjugation gives

\[
\mathfrak pP_B\mathfrak p^{-1}
=P_B+i\nabla_B\log\mathfrak p.
\]

Only its \(B_1\) component is nonzero. The map \(C_Y\) has zero first component, while the cross-coordinate derivative annihilates \(\mathfrak p\). Consequently the angular expression has no density correction; only the block part of the coordinate supercharge produces the drift in (14).

With \(K_a=it^a\),

\[
(L_1)_{ua}=-f^{abu}B_1^b.
\]

The derivative of the real determinant is therefore

\[
\partial_b\log|\det_{\mathbb R}L_1|
=-\sum_{u,a}(L_1^{-1})_{au}f^{abu}
=-\sum_{u,a}M_{ua}f^{abu}.
\]

Using \(|\det_{\mathbb R}L_1|=\mathfrak p^2\) proves the exact factor of two in (15). This matrix-entry proof uses no internal eigenbasis.

The Clifford relation independently gives

\[
[\psi_\beta^u,G_{\rm F}^a]
=i\sum_bf^{abu}\psi_\beta^b.
\]

For cross \(a,u\), bracket parity restricts \(b\) to the block color space. External generators commute with all fermions. Hence

\[
\frac12\sum_{u,a}M_{ua}[c_{\alpha u},\ell_a]
=-i\sum_{b,\beta}\Gamma^1_{\alpha\beta}
\psi_\beta^b\,\partial_b\log\mathfrak p.
\]

This is precisely the negative of the density drift. Splitting \(c\ell\) into its half-anticommutator and half-commutator proves (17), including its sign and normalization.

The surviving multiplication term is Hermitian because \(M\) is real and each \(\{c_{\alpha u},\ell_a\}\) is Hermitian. Its fermionic part has Clifford degree three: contraction terms between a linear and a quadratic Clifford monomial cancel in their anticommutator. Its external part is the product of commuting Hermitian fermionic and external factors. All coefficients are smooth on the ordered region, including at internal collisions.

## Coordinate square audit

The multiplication \(W\) in the coordinate supercharge still contains all color components of the full commutator. Its traced square remains \(16V(B+Y)\). The retained kinetic derivative has constant Clifford coefficients and commuting momenta, so its traced square is \(16(T_B+T_Y)\). The only change from the ambient traced mixed term is the omitted derivative in \(X_1^{\mathfrak m}\).

For that derivative,

\[
\partial_{X_1^a}W_\alpha
=\sqrt N\sum_{j\ge2,b,c,\beta}
f^{bac}X_j^c\Gamma^{1j}_{\alpha\beta}\psi_\beta^b,
\qquad a\in\mathfrak m.
\]

The first-order coefficient in the summed missing anticommutator vanishes because \(\operatorname{tr}(\Gamma^1\Gamma^{IJ})=0\). The remaining derivative term uses

\[
(\Gamma^1)^T\Gamma^{1j}=\Gamma^j
\]

and is exactly

\[
S_{\rm miss}
=i\sum_{j\ge2,a\in\mathfrak m,b,c,\gamma,\beta}
f^{abc}X_j^c\Gamma^j_{\gamma\beta}
\psi_\gamma^a\psi_\beta^b.
\]

For a block coefficient \(c\in\mathfrak k\), parity forces \(b\in\mathfrak m\). Both fast fermion color orientations are present, and this part equals \(2F_{\rm f}(B_\perp)\). For a cross coefficient \(c\in\mathfrak m\), parity forces \(b\in\mathfrak k\). It contains one of the two equal ordered color contributions to \(F_Y\), so this part equals \(F_Y\). Equality of the two orientations follows from antisymmetry of \(f\), symmetry of \(\Gamma^j\), and the anticommutation of distinct block and cross fermions.

Consequently

\[
\frac1{16}S_{\rm miss}
=\frac18F_{\rm f}(B_\perp)+\frac1{16}F_Y.
\]

Subtracting this from the ambient Yukawa contribution proves (22). There is no missing slow Yukawa term, and no scalar contraction survives. The coefficients \(7/8\) for \(F_{\rm f}(B_\perp)\) and \(15/16\) for \(F_Y\) are a concrete obstruction to identifying the coordinate supercharge square with a canonical child-plus-fast Hamiltonian.

## Symmetry and equivariance audit

The live derivative correction in (17) has zero flat divergence. Its block coefficient has no \(B_1\) component. In every other block coordinate, \(M\) depends only on \(B_1\) and \(C_Y\) depends only on \(Y\), so differentiating that coefficient in its own block direction gives zero. The cross derivative coefficient \(MD^*\) is independent of \(Y\). Thus (23) proves formal symmetry of the derivative correction. Together with the Hermitian anticommutator, this separately checks the symmetry already implied by unitary pullback.

The residual group preserves the block and cross color spaces. Its adjoint action is orthogonal in their fixed Hilbert–Schmidt bases. The maps \(L_1,M,C_Y,D\), the derivatives, the Clifford coefficients, and the orbital generators transform with the corresponding color actions. Every slot in (17) is contracted, so the operator preserves residual equivariance. The density is invariant. A change of coset section depends only on the coset coordinate, making its residual transition function independent of the fixed-coset \(B,Y\) derivatives. No transition derivative is omitted.

For a finite unitary external representation \(E\), the ambient operators are \(Q_\alpha\otimes I_E\). They commute with the total gauge action. The traced identity already holds before gauge restriction, so it may be restricted to \([L^2\otimes\mathcal F_N\otimes E]^{SU(N)}\). This uses the ambient differential expression in that sector, not the physical Hamiltonian after it has already been restricted to singlets. No untraced supersymmetry identity with a discarded external Gauss term is used.

The charges may fail to commute with one another and may mix the block and cross fermion factors; neither behavior affects the proof. A representation with nontrivial central character can yield a zero invariant space, in which case the identity is vacuous. The source claims no uniform estimate in external dimension or Casimir.

## Form and domain audit

The coordinate, coefficient-frame, and density transformation \(U\) maps compact smooth equivariant cores bijectively. Compact supports are preserved because the gauge group is compact. The determinant and its inverse are smooth on each such support, including a support through internal collisions. The core supersquare identity therefore gives (24).

The kinetic expression in (25) is the previously established exact ordered form with the complete charge \(\ell\). Its scalar density term is \((\Delta_B\mathfrak p)/\mathfrak p=0\); its angular square has no density drift. Adding the unchanged full potential and Yukawa multiplication proves (25). The source correctly asserts this expanded expression only on the compact core. It does not assign separate values to potentially divergent kinetic, quartic, and indefinite Yukawa integrals on the full massless form domain.

For the finite column of symmetric core operators, closability is direct. If \(f_n\to0\) and \(\mathcal Q_{\min}f_n\to(v_\alpha)_\alpha\), then every core vector \(g\) satisfies

\[
\langle v_\alpha,g\rangle
=\lim_n\langle f_n,\widetilde Q_\alpha g\rangle=0.
\]

Density gives \(v_\alpha=0\). The closed-column graph norm is thus the completion of the compact core in its nonnegative energy norm. Equation (24) identifies it isometrically with the ambient Dirichlet Friedrichs form on the chosen open region. This is the Dirichlet boundary restriction defined by closure; no boundary regularity is needed. No essential self-adjointness of an individual supercharge is asserted. Nor does the source identify the closed-column domain with an intersection of separately closed minimal component domains.

The original regulator becomes the positive multiplication \(Nm^2(|B|^2+|Y|^2)/2\). Its closed form sum with (26) is densely defined because the domain intersection contains the compact core. It also equals the massive compact-core Dirichlet closure. To verify that last identification, gauge-invariant ambient radial cutoffs \(\chi_R\) have supercharge commutators bounded by \(O(R^{-1})\), so they approximate in the massless form norm as well as the regulator norm. At fixed radial support the regulator is bounded, and compact-core approximants may be multiplied by a second cutoff. This proves convergence in the combined norm without an additional boundary assumption.

## Equation audit

| Source equation | Result | Independent check |
| --- | --- | --- |
| (1)–(4) | Pass | The full color and Clifford normalization matches the ambient traced identity; the Gauss convention fixes the orbital sign. |
| (5)–(7) | Pass | The ordered cross map is invertible, \(M=L_1^{-*}\), and its real determinant is the square of the positive complex gap determinant. |
| (8)–(9) | Pass | Direct triangular transpose inversion gives the actual body momentum with both live derivatives. |
| (10) | Pass | Differentiating the conjugation orbit gives \(-i\delta=-G_{\rm bos}=G_{\rm F}+G_{\rm ext}\). |
| (11)–(12) | Pass | The first-order chain rule retains all ambient multiplication and the precise ordering of the missing momentum. |
| (13)–(14) | Pass | Only the \(B_1\) coordinate derivative acquires a scalar density drift. |
| (15) | Pass | The real determinant derivative gives the required minus sign and factor two. |
| (16)–(17) | Pass | The Clifford half-commutator cancels the drift, leaving the Hermitian anticommutator and live derivative. |
| (18)–(19) | Pass | Bracket parity gives the stated block, cross, and mixed Yukawa decomposition. |
| (20)–(21) | Pass | The omitted mixed derivative yields \(2F_{\rm f}(B_\perp)+F_Y\) before division by sixteen. |
| (22) | Pass | The coordinate square has the displayed noncanonical Yukawa coefficients and no scalar correction. |
| (23) | Pass | Each live derivative coefficient has zero divergence in its own derivative variable. |
| (24) | Pass | The full pulled-back column gives the actual compact-core Hamiltonian form. |
| (25) | Pass | The reviewed harmonic density identity supplies the exact expanded core form with full charge and multiplication. |
| (26) | Pass | The complete column is closable and its graph closure is exactly the corresponding Dirichlet energy closure. |
| (27) | Pass | The original positive scalar regulator is unchanged and defines the stated closed form sum. |

## Scope

The reviewed result is an exact live axial supercharge formula and its positive Dirichlet graph form. The coordinate part alone has the explicitly computed Yukawa defect. The cubic fermion term, external charge, live block derivative, full quartic multiplication, and full Yukawa multiplication all remain in the physical operator.

No bound uniform in rank or separation is obtained for the extra terms. No canonical child comparison, broad-block heat factorization, pressure bound, or assertion about the prescribed thermal limits follows from this review.
