# Fermion weighted-gap review

This is an independent full-file review of [fermion weighted-gap comparison](fermion-weighted-gap.md), including its extension to every fixed regular commuting background. The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [normal-fiber completion](normal-fiber-completion.md) were read. The extended statement passes: the product normal basis, root-dependent fermion polarization, normal-order scalar cancellation, all-state CAR bound, coefficient \(4096\), weighted reindexing, and form-domain extension are consistent.

The result is a comparison for the linear Yukawa term in a frozen normal fiber. The review does not infer an improved comparison for the complete interacting fiber or for the physical singlet heat trace.

## Statement checked

For a simultaneously diagonalized commuting background, write

\[
\Delta_{ab}=(\lambda_{I,b}-\lambda_{I,a})_{I=1}^9,
\qquad \omega_{ab}=|\Delta_{ab}|>0.
\]

Let \(n_{ab}\) count all sixteen complex positive-energy modes of the unordered root \(ab\), and set

\[
F_{\rm exc}=\sum_{a<b}\omega_{ab}n_{ab},
\qquad
S_2=\sum_{a<b}\omega_{ab}^{-2},
\]

\[
R_{pq}=\sum_{c\ne p,q}
\left(\omega_{pc}^{-2}+\omega_{qc}^{-2}\right),
\qquad
\kappa=\max_{p<q}\frac{R_{pq}}{\omega_{pq}}.
\]

The reviewed conclusion is the form inequality

\[
-F_1\le\delta N_{\rm b}
+\frac{4096\kappa}{\delta}F_{\rm exc}
+\frac{4096}{\delta}S_2\,1,
\qquad \delta>0.
\]

It holds with the complete fermion space, including all Cartan zero modes. If \(\kappa\le\delta^2/4096\), the excitation term on the right is bounded by \(\delta(N_{\rm b}+F_{\rm exc})\). No collinearity or upper bound on the largest frequency enters this statement.

## Normal coordinate and polarization

For each positive root, choose eight real orthonormal vectors \(u_{ab,k}\) spanning \(\Delta_{ab}^{\perp}\). Their products with the two orthonormal Hermitian color generators \(t_{ab}^{\rm R},t_{ab}^{\rm I}\) give sixteen orthonormal real coordinates. They impose the normal constraint on both real components of the complex off-diagonal entry. In this basis the coefficient of a normal coordinate is exactly

\[
B_j=\frac i2\psi^{\mathsf T}
\bigl(\Gamma(u_{ab,k})\otimes C_t\bigr)\psi,
\qquad C_t(Z)=i[t,Z].
\]

The Clifford relations imply \(\Gamma(u)^2=1\) for every unit \(u\), so replacing a coordinate gamma matrix by \(\Gamma(u)\) preserves every coefficient norm used in the proof.

A general orthonormal coordinate basis need not have this product form. Nevertheless, for a real orthogonal change \(B'_i=\sum_jO_{ij}B_j\),

\[
\sum_i(B'_i)^2
=\sum_{j,k}\left(\sum_iO_{ij}O_{ik}\right)B_jB_k
=\sum_jB_j^2.
\]

This identity does not require commuting coefficients. The same coordinate change preserves the ordinary oscillator excitation and \(\sum_jY_jB_j\), because all sixteen coordinates of one root have the same frequency. Choosing the product basis therefore loses no generality. The background is fixed, so no derivative of this basis occurs.

On each real root plane, the one-particle matrix of \(F_0(D)\) has square \(\omega_{ab}^2\) times the identity, by the Clifford relations. Its positive-frequency fermionic description has sixteen complex modes of frequency \(\omega_{ab}\), with vacuum energy \(-8\omega_{ab}\). The Cartan subspace contains \(16(N-1)\) Majoranas with zero energy. Rootwise diagonalization preserves each unordered root plane even when the root vectors have different directions. Thus one consistent choice of positive-energy modes can be made for all the occupations appearing in the proof without a common spin polarization.

## Coefficient normalization

With \(\{\psi_u,\psi_v\}=\delta_{uv}\), the convention

\[
c=\frac{\psi_1+i\psi_2}{\sqrt2}
\]

gives \(c^\dagger c=1/2+i\psi_1\psi_2\). A real skew block of entry \(\sigma\) in the coefficient matrix consequently contributes

\[
i\sigma\psi_1\psi_2
=\sigma(c^\dagger c-1/2).
\]

Its excitation frequency is \(|\sigma|\). Passing between normalized Majoranas and Nambu coordinates preserves the norm of the corresponding Hermitian one-particle matrix, so there is no extra factor of two in either the local norm or the Bogoliubov block bound.

The color generator \(t_{ab}^{\rm R}\) or \(t_{ab}^{\rm I}\) has eigenvalues \(1/\sqrt2,-1/\sqrt2,0,\ldots,0\). Hence \(\|C_t\|=\sqrt2\). Its color decomposition is

\[
\mathcal L_{ab}
=\operatorname{span}_{\mathbb R}
\{t_{ab}^{\rm R},t_{ab}^{\rm I},h_{ab}\},
\qquad
\mathcal V_{ab}
=\bigoplus_{c\ne a,b}
\bigl(\text{root plane }ac\oplus\text{root plane }bc\bigr),
\]

with all remaining color directions in its kernel. Direct matrix-unit commutators establish both invariance and the absence of any Cartan direction in \(\mathcal V_{ab}\).

On \(\mathcal L_{ab}\), the color skew matrix has one nonzero skew block of size \(\sqrt2\) and one zero direction. Tensoring with the sixteen-dimensional spin space produces sixteen nonzero skew blocks. The corresponding many-body local norm is therefore

\[
\|B_j^{\rm loc}\|\le\frac{16\sqrt2}{2}=8\sqrt2,
\qquad (B_j^{\rm loc})^2\le128\,1.
\]

The sixteen zero Majoranas in this local block, including the zero directions created by this particular coefficient, do not change the norm. The estimate applies to every state of the local and remaining fermion factors.

## Triangle support and scalar

The triangle term contains the unordered roots

\[
\mathcal S_{ab}
=\{ac,bc:c\ne a,b\}.
\]

They are all nonzero-frequency roots, and the support contains neither \(ab\) nor a Cartan mode. There are \(2(N-2)\) root planes and hence \(M=32(N-2)\) complex excitation modes. The same support remains invariant under the rootwise particle–hole and spin transformations used to diagonalize \(F_0(D)\).

The arbitrary-background extension needs the revised color argument for the normal-order scalar. On the nonzero-root space, the source now explicitly defines

\[
K_0=\sum_I\Gamma^I\otimes iC_{D_I},
\qquad
Q_0=-\operatorname{sgn}(K_0),
\qquad
(Q_0)_{uv}=-\langle[\psi_u,\psi_v]\rangle.
\]

This normalization gives \(\langle\psi_u\psi_v\rangle=(\delta_{uv}-(Q_0)_{uv})/2\). For a purely imaginary antisymmetric Hermitian coefficient \(K\), direct contraction of \(\tfrac12\psi^{\mathsf T}K\psi\) therefore yields \(\tfrac14\operatorname{Tr}(KQ_0)\). In particular, \(Q_0\) is the covariance \(2P_- -1\), where \(P_-\) is the negative spectral projector. The stated factor \(1/4\) is correct.

Since \(F_0(D)\) preserves each unordered root plane, \(Q_0\) is block diagonal in those planes. On \(\mathcal V_{ab}\), the coefficient \(C_t\) maps each plane \(ac\) into the distinct plane \(bc\), and conversely. Thus

\[
\Pi_{pq}K_j^{\rm tri}\Pi_{pq}=0
\quad\text{for every unordered root }pq,
\qquad
\operatorname{Tr}(K_j^{\rm tri}Q_0)=0.
\]

The triangle quadratic has no normal-order scalar even for nonparallel root vectors. This reasoning does not require a vanishing spin trace between two different root polarizations. It also does not specify a Cartan covariance: there is no Cartan mode in the triangle support.

The transformed Bogoliubov matrix has norm at most \(\sqrt2\). Its number-conserving and pairing blocks therefore satisfy

\[
\|A\|\le\sqrt2,
\qquad \|K\|\le\sqrt2,
\qquad \operatorname{Tr}(K^\dagger K)\le2M.
\]

These bounds are independent of the relative directions and sizes of the root vectors.

## All-state CAR estimate

After the preceding normal ordering, write

\[
B_j^{\rm tri}=d\Gamma(A)+P+P^\dagger,
\qquad
P=\frac12\sum_{u,v}K_{uv}c_vc_u,
\qquad n=\sum_uc_u^\dagger c_u.
\]

Diagonalizing \(A\) gives

\[
d\Gamma(A)^2\le\|A\|^2n^2\le2Mn.
\]

A unitary congruence puts the skew matrix \(K\) into pair blocks, so \(P=\sum_\ell\lambda_\ell c_{2\ell}c_{2\ell-1}\) and \(\operatorname{Tr}(K^\dagger K)=2\sum_\ell|\lambda_\ell|^2\). The total occupation \(n\) is unchanged. Cauchy–Schwarz and \(n_{2\ell-1}n_{2\ell}\le(n_{2\ell-1}+n_{2\ell})/2\) give the operator inequality

\[
P^\dagger P\le\frac14\operatorname{Tr}(K^\dagger K)n.
\]

Distinct even pair operators commute, and CAR gives

\[
[P,P^\dagger]
=\sum_\ell|\lambda_\ell|^2(1-n_{2\ell-1}-n_{2\ell})
\le\frac12\operatorname{Tr}(K^\dagger K)\,1.
\]

Consequently,

\[
(P+P^\dagger)^2
\le4P^\dagger P+2[P,P^\dagger]
\le2M(n+1).
\]

The diagonalization of \(A\) and the skew-block reduction of \(K\) need not use the same basis: both conclusions are inequalities in the same basis-invariant total occupation \(n\). The generic inequality \((X+Y)^2\le2X^2+2Y^2\) for self-adjoint operators now gives

\[
(B_j^{\rm tri})^2\le8Mn+4M\le8M(n+1).
\]

Combining the triangle and local bounds yields

\[
B_j^2
\le512(N-2)(1+n_{\mathcal S_{ab}})+256\,1
\le512N(1+n_{\mathcal S_{ab}}).
\]

These are inequalities on arbitrary Fock vectors. They neither project to the fast vacuum nor assume Wick factorization. For \(N=2\), the triangle term is absent and the local estimate suffices directly.

## Bosonic square and reindexing

The ordinary annihilator is \(a_j=\partial_{Y_j}+N\omega_jY_j\), with \(a_j+a_j^*=2N\omega_jY_j\). Because the finite fermion coefficients commute with bosonic operators, the cross term in

\[
\frac1{2N}\sum_j
\left\|\sqrt\delta\,a_j\Psi
+\frac{B_j}{\sqrt\delta\,\omega_j}\Psi\right\|^2
\]

is exactly \(\langle\Psi,F_1\Psi\rangle\). This proves the stated square identity with compensator \((2N\delta)^{-1}\sum_jB_j^2/\omega_j^2\). No nonlinear annihilator or omitted quadratic fermion term is involved.

There are sixteen bosonic coordinates per positive root. Thus the compensator is bounded by

\[
\frac{16\cdot512N}{2N\delta}
\sum_{a<b}\frac{1+n_{\mathcal S_{ab}}}{\omega_{ab}^2}
=\frac{4096}{\delta}
\left(S_2+\sum_{a<b}\frac{n_{\mathcal S_{ab}}}{\omega_{ab}^2}\right).
\]

For a fixed occupation \(n_{pq}\), the base roots whose triangle support contains \(pq\) are exactly \(pc\) and \(qc\), once each for every \(c\ne p,q\). The base root \(pq\) itself is absent. Therefore its coefficient is exactly \(R_{pq}\), and

\[
\sum_{a<b}\frac{n_{\mathcal S_{ab}}}{\omega_{ab}^2}
=\sum_{p<q}R_{pq}n_{pq}
\le\kappa\sum_{p<q}\omega_{pq}n_{pq}
=\kappa F_{\rm exc}.
\]

This proves the advertised comparison and its coefficient. Root-vector directions play no role in this combinatorial step.

## Form domain

For fixed regular \(D\), there are finitely many positive frequencies. The ordinary oscillator form domain controls \(\|Y_j\Psi\|_2\) for every coordinate. All fermion matrices, including \(F_{\rm exc}\), are bounded operators on a finite-dimensional factor at that fixed background. Thus the square identity and the resulting comparison extend from compactly supported smooth vectors to the oscillator form domain by approximation.

The same argument applies to the closure of compactly supported smooth vectors in any Dirichlet subdomain. It does not assume boundary regularity beyond this form-domain definition. Constants used merely to justify continuity may depend on the fixed background; the proved comparison coefficients retain precisely the displayed dependence on \(S_2\) and \(\kappa\). No uniform maximum-frequency hypothesis is needed.

## Separated pair check

For a matching of close pairs, at most \(N/2\) roots receive the bound \(\omega^{-2}\le\rho^{-2}\). A matching edge has no close edge in its weighted row. Any other edge has at most two such row entries, one incident to each endpoint. This proves the conservative bounds (24)–(25) of the source for arbitrary root-vector configurations satisfying their distance hypotheses.

The stronger ordered-block example is explicitly collinear. With nearest-endpoint separation at least \(R\) between adjacent blocks, points in blocks \(j\) and \(\ell\) have distance at least \(|j-\ell|R\). Since each block contains at most two points, the external inverse-square row of any point is bounded by

\[
\frac2{R^2}\sum_{\ell\ne j}|j-\ell|^{-2}
\le\frac{2\pi^2}{3R^2}.
\]

Summing these point rows and dividing by two gives

\[
S_2\le\frac{N}{2\rho^2}+\frac{\pi^2N}{3R^2}.
\]

For an internal block edge, both weighted rows are external and its own frequency is at least \(\rho\). For an edge between blocks, there are at most two internal partners and its frequency is at least \(R\). Hence

\[
\kappa\le\max\left\{
\frac{4\pi^2}{3\rho R^2},
\frac{2}{R\rho^2}+\frac{4\pi^2}{3R^3}
\right\}.
\]

For each fixed \(\rho,\delta>0\), the right side falls below \(\delta^2/4096\) for all sufficiently large \(R\), with a threshold independent of \(N\). The resulting scalar Yukawa cost is the stated \(O(N)\) bound. Neither this estimate nor its proof extends the ordered-block geometry to arbitrary noncollinear backgrounds. An additional independent combinatorial review checked the reindexing and these separated-pair constants.

## Verdict and limit

The complete extended argument passes. The root-dependent polarization introduces no missing scalar, zero-mode loss, normalization factor, or frame derivative in this frozen-background theorem. The all-state bound and coefficient \(4096\) hold for every fixed regular commuting background, with all Cartan states present.

The bosonic nonlinear comparison remains unchanged and still contains its global minimum-gap error. The reviewed Yukawa estimate therefore establishes no improved complete-fiber heat bound, physical singlet heat bound, global collision-stratum estimate, planar limit, or mass-removal limit. Validation here is analytic; no numerical test or spectral asymptotic is required for the finite-dimensional CAR and quadratic-form deductions.
