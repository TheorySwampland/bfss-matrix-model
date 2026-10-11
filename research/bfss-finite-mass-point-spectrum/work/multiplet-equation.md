# Positive-energy multiplet equation

## Result

For the exact, gauge-invariant BFSS Hamiltonian, the simultaneous first-order system

\[
Q_\alpha\Phi=\sqrt E\,\Phi\gamma_\alpha,
\qquad \alpha=1,\ldots,16,\qquad E>0,
\tag{1}
\]

is locally and globally an alternative formulation of the positive-energy eigenvalue problem. Every local scalar-column solution of \((h_N-E)\psi=0\) lifts to (1) through differential operators of order at most sixteen. A nonzero global \(L^2\) eigenvector yields a nonzero \(L^2\) multiplet with 256 columns. Consequently formal compatibility of the sixteen equations cannot impose an additional existence restriction absent from the original Hamiltonian and Gauss equations.

The first-order formulation does provide exact local identities. However:

* The trace of each supercharge current vanishes pointwise for a multiplet whose columns have definite fermion parity.
* The natural gamma-weighted sum of these currents is the usual Schrödinger probability current plus a curl.
* A constant matrix contraction cannot produce a strictly positive scalar-density source: its source matrix is traceless.
* The summed cutoff defect is exactly sixteen times the usual IMS boundary error.
* The summed supercharge virial identity is precisely the ordinary BFSS virial identity.

These statements hold at every positive energy, including \(E\asymp N^{-1}\). They do not exclude a new estimate using the actual coefficients or boundary conditions. They identify why the direct multiplet-current approach, by itself, gives no such estimate.

## Convention

Work on a gauge-invariant open subset of \(\mathfrak{su}(N)^9\), or globally on the physical Hilbert space. Write \(x^j\), \(j=1,\ldots,d\), for Cartesian coordinates, where \(d=9(N^2-1)\). The accepted [charge-algebra input](../input/openai/threshold-bound-state/sections/02-algebra.tex) proves on the invariant core

\[
\{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}h_N,
\qquad [h_N,Q_\alpha]=0,
\qquad
h_N=-\frac12\Delta+V+F.
\tag{2}
\]

Here \(V\) is the quartic bosonic potential and \(F\) is the linear Yukawa matrix. The supercharges are

\[
Q_\alpha=-iA_{\alpha j}\partial_j+B_\alpha(x),
\tag{3}
\]

with constant Hermitian matrices \(A_{\alpha j}\), quadratic Hermitian matrices \(B_\alpha\), and

\[
\{A_{\alpha j},A_{\alpha k}\}=\delta_{jk}I.
\tag{4}
\]

The right matrices \(\gamma_\alpha\) in (1) are 256-dimensional Hermitian generators of \(\mathrm{Cl}_{16}(\mathbb C)\): \(\{\gamma_\alpha,\gamma_\beta\}=2\delta_{\alpha\beta}I\). They are different from the 16-dimensional spatial Spin(9) gamma matrices appearing in the BFSS coefficients. \(\Phi(x)\) is a matrix with values in the physical fermion space as its columns. Traces below are over its right column space unless stated otherwise.

The possible four-form term in the full charge anticommutator is zero by the Jacobi identity:

\[
\operatorname{Alt}_{ijkl}\langle[X_i,X_j],[X_k,X_l]\rangle=0.
\]

The remaining non-scalar first-order term is a Gauss generator and vanishes on physical sections. This distinction matters: the nonzero four-form obstruction for the truncated frozen-fast system in [the common-fast-kernel calculation](common-fast-kernel.md) is not an obstruction for the full charges.

## Finite differential lift

Let \(\psi\) be a nonzero smooth physical solution of \((h_N-E)\psi=0\) on the chosen open subset, and set \(q_\alpha=E^{-1/2}Q_\alpha\) on its solution space. Equation (2) makes the \(q_\alpha\) exact Clifford generators there. Smoothness follows locally from ellipticity if the starting eigenfunction is distributional.

For each ordered subset \(A=\{a_1<\cdots<a_k\}\subseteq\{1,\ldots,16\}\), put

\[
\Phi_A=q_{a_1}\cdots q_{a_k}\psi,
\qquad \Phi_\varnothing=\psi.
\tag{5}
\]

Let \(L_\alpha\) be the matrix of left multiplication by the abstract Clifford generator \(e_\alpha\) in the ordered-word basis \(e_A\). Then

\[
Q_\alpha\Phi=\sqrt E\,\Phi L_\alpha,
\qquad
\Phi=(\Phi_A)_{A\subseteq\{1,\ldots,16\}}.
\tag{6}
\]

This has \(2^{16}\) columns, each a differential expression of order at most sixteen in \(\psi\). In this orthonormal word basis, \(L_\alpha\) are Hermitian signed permutation matrices. Since

\[
\mathrm{Cl}_{16}(\mathbb C)\simeq\operatorname{Mat}_{256}(\mathbb C),
\]

its regular representation is a direct sum of 256 copies of the irreducible 256-dimensional module. A constant unitary change of columns block-diagonalizes all \(L_\alpha\). At least one resulting block is nonzero, and that block solves (1).

Conversely, applying \(Q_\alpha\) twice to any column of (1) yields \(h_N\Phi=E\Phi\). Thus a nonzero multiplet gives a nonzero Hamiltonian eigenfunction. More precisely, the original \(\psi\) can be recovered as a constant linear combination of the columns of the blocks from (6); it need not belong to a particular selected block.

For an exact global \(L^2\) eigenvector, the closed charge algebra gives \(\|q_\alpha u\|=\|u\|\) on the energy eigenspace. Hence every word in (5) is well-defined and

\[
\|\Phi\|_{\mathrm{HS},L^2}^2=2^{16}\|\psi\|^2.
\tag{7}
\]

The finite-dimensional orbit of \(\psi\) under these words decomposes into irreducible multiplets; the columns of any such multiplet can be chosen orthonormal in the global Hilbert space. This is an exact lift, without an adiabatic expansion or an exterior approximation.

The normalization in (5) is energy-dependent and provides no uniform quantitative estimate as \(E\downarrow0\). In particular it creates no favorable factor of \(N\) at \(E\asymp N^{-1}\). Its role is to settle compatibility and existence equivalence, not to supply a new bound.

## Fiber compatibility

Existence equivalence does not say that the partner-column values \(\Phi(x)\) are unrestricted. The symbol of the simultaneous system has a cokernel and gives a concrete algebraic fiber constraint. Extend the original real spinor basis complex linearly. For a nonzero null spinor \(v\), \(v^tv=0\), let

\[
W_v=\operatorname{span}_{\mathbb C}\{\Gamma^iv:1\leq i\leq9\},
\qquad
\mathcal K_v=\bigcap_{i,A}\ker\theta^A(\Gamma^iv),
\]

and let \(P_v\) be the orthogonal projection onto \(\mathcal K_v\). The Clifford identity makes \(W_v\) isotropic, so \(\mathcal K_v\ne0\). Taking the \(\bar v\)-linear combination of (1) and projecting kills its derivative term:

\[
P_vB_{\bar v}(x)\Phi
=\sqrt E\,(P_v\Phi)\gamma(\bar v),
\qquad B_v=\sum_\alpha v_\alpha B_\alpha,
\quad\gamma(v)=\sum_\alpha v_\alpha\gamma_\alpha.
\tag{F1}
\]

For a Cartan-pure spinor, also satisfying \(v^t\Gamma^iv=0\), \(B_v\) preserves \(\mathcal K_v\). If \(b_v=B_v|_{\mathcal K_v}\), equation (F1) becomes

\[
b_v^\dagger P_v\Phi
=\sqrt E\,(P_v\Phi)\gamma(\bar v),
\qquad b_v^2=0.
\tag{F2}
\]

Preservation follows by anticommuting \(\theta(\Gamma^iv)\) with \(B_v\); the result contains only the vanishing vector bilinears \(v^t\Gamma^jv\). Nilpotency follows from the same Jacobi cancellation as the full potential square, together with \(v^tv=0\).

The surviving multiplier is not identically zero. In the complex Spin(9) realization \(S=\Lambda^\bullet\mathbb C^4\), use

\[
\Gamma^a=\varepsilon_a+\iota_a,
\quad \Gamma^{a+4}=i(\varepsilon_a-\iota_a),
\quad\Gamma^9=(-1)^{\deg},
\quad v=1,
\quad Z_a=X_a+iX_{a+4}.
\]

Here the invariant complex bilinear form is the one inherited from the original real spin basis, rather than the Hermitian inner product on the exterior algebra. Then \(W_v=\operatorname{span}\{1,e_1,\ldots,e_4\}\), and all terms with spinor coefficient in \(W_v\) vanish on \(\mathcal K_v\). Exactly,

\[
b_v=-\sum_{1\leq a<b\leq4}
\theta(e_a\wedge e_b)\cdot[Z_a,Z_b]
\quad\text{on }\mathcal K_v.
\tag{F3}
\]

Its square is the Jacobi-vanishing holomorphic Pfaffian of these commutators. Thus (F2) is an actual coefficient-dependent relation between two nilpotent maps. Nevertheless the right map is contractible:

\[
\left\{\gamma(\bar v),\frac{\gamma(v)}{2\|v\|^2}\right\}=I.
\tag{F4}
\]

At positive energy, therefore, this chain-map relation supplies no cohomological obstruction. At commuting configurations it reduces to \((P_v\Phi)\gamma(\bar v)=0\), a constraint on partner-column values, consistent with the finite differential lift. No positive norm or radiation estimate is obtained from (F2) here.

## Current

Define

\[
\rho=\Phi^\dagger\Phi,
\qquad n=\operatorname{tr}\rho,
\qquad J_{\alpha j}=\Phi^\dagger A_{\alpha j}\Phi.
\]

Equation (1) and its adjoint give the exact matrix continuity equation

\[
\partial_jJ_{\alpha j}
=i\sqrt E\,(\rho\gamma_\alpha-\gamma_\alpha\rho).
\tag{8}
\]

The potential \(B_\alpha\) cancels because it is Hermitian. For any constant Hermitian column-space matrix \(C\),

\[
\partial_j\operatorname{tr}(CJ_{\alpha j})
=i\sqrt E\,\operatorname{tr}([\gamma_\alpha,C]\rho).
\tag{9}
\]

In particular \(\operatorname{tr}J_\alpha\) is divergence-free. It vanishes identically when the columns have definite fermion parity: \(A_{\alpha j}\) is odd, so each diagonal matrix element \(\langle\phi_s(x),A_{\alpha j}\phi_s(x)\rangle\) is zero. Such a multiplet can always be selected for a positive-energy eigenstate. Indeed physical parity anticommutes with the charges and commutes with \(h_N\); on each irreducible graded Clifford multiplet it is, up to sign, the right Clifford volume grading.

A linear combination of (9), using constant \(C_\alpha\), has density-source matrix

\[
T=i\sum_\alpha[\gamma_\alpha,C_\alpha],
\qquad T=T^\dagger,
\qquad \operatorname{tr}T=0.
\tag{10}
\]

There is therefore no choice of these constants with \(T\geq cI\), \(c>0\), or even with nonzero \(T\geq0\). This rules out a positive-density continuity argument based solely on constant right-matrix contractions. A position-dependent contraction has additional derivative terms and is outside this limited obstruction.

## Flux reduction

The most natural contraction that survives parity is

\[
K_j=\sum_\alpha\operatorname{tr}(\gamma_\alpha J_{\alpha j}),
\qquad
j_j=\operatorname{Im}\operatorname{tr}(\Phi^\dagger\partial_j\Phi).
\tag{11}
\]

Set

\[
S_{lj}=\frac12\sum_\alpha[A_{\alpha l},A_{\alpha j}],
\qquad
M_{lj}=\operatorname{tr}(\Phi^\dagger iS_{lj}\Phi).
\]

Then \(M_{lj}=-M_{jl}\) is real, and the exact identity is

\[
\sqrt E\,K_j=8j_j+\frac12\partial_lM_{lj}.
\tag{12}
\]

To derive it, take the real part of \(\sum_\alpha\operatorname{tr}((Q_\alpha\Phi)^\dagger A_{\alpha j}\Phi)\). The derivative contribution uses

\[
\sum_\alpha A_{\alpha l}A_{\alpha j}=8\delta_{lj}I+S_{lj}.
\]

The multiplier contribution vanishes because the BFSS coefficients satisfy

\[
\sum_\alpha\{B_\alpha,A_{\alpha j}\}=0.
\tag{13}
\]

Equation (13) is the vanishing spin trace between a spatial rank-one gamma matrix and a rank-two gamma matrix; the CAR reduce the anticommutator to this trace. The antisymmetric term becomes the derivative of \(M\), giving (12).

Consequently \(\partial_jK_j=(8/\sqrt E)\partial_jj_j=0\), and for any closed surface bounding a regular region,

\[
\int K\cdot\nu=\frac8{\sqrt E}\int j\cdot\nu.
\tag{14}
\]

The curl term has zero integrated flux. Thus this current carries exactly the same net flux as the Hamiltonian probability current. At \(E\asymp N^{-1}\), its extra factor is only the scalar normalization \(E^{-1/2}\); it does not give a positive flux for a nonradiating eigenstate.

## Cutoff identity

For a real compactly supported scalar Lipschitz cutoff \(\chi\), use (1) to obtain

\[
Q_\alpha(\chi\Phi)-\sqrt E\,\chi\Phi\gamma_\alpha
=-iA_{\alpha j}(\partial_j\chi)\Phi.
\]

Equation (4) therefore gives

\[
\sum_{\alpha=1}^{16}
\|Q_\alpha(\chi\Phi)-\sqrt E\,\chi\Phi\gamma_\alpha\|_{\mathrm{HS},L^2}^2
=8\int|\nabla\chi|^2n.
\tag{15}
\]

If \(\chi\) is gauge-invariant, so multiplication preserves the physical space, this is exactly

\[
16\bigl\langle\chi\Phi,(h_N-E)\chi\Phi\bigr\rangle_{\mathrm{HS}}
=8\int|\nabla\chi|^2n.
\tag{16}
\]

No positive term proportional to \(E\int\chi^2n\) survives. The first-order localization defect is the ordinary second-order IMS error, multiplied by sixteen.

## Virial reduction

For an admissible gauge-preserving scalar differential multiplier \(A\), the charge algebra gives

\[
\sum_\alpha\{Q_\alpha,i[Q_\alpha,A]\}
=16i[h_N,A]
\tag{17}
\]

on the common core. This remains an exact localized identity when cutoffs are included consistently. Thus summing the natural first-order virial identity over all supercharges produces the Hamiltonian virial expression.

For dilation \(D=(x\cdot p+p\cdot x)/2\), homogeneity gives

\[
i[h_N,D]=2K-4V-F,
\qquad K=-\tfrac12\Delta.
\tag{18}
\]

The same expression follows by writing \(Q_\alpha=T_\alpha+B_\alpha\), so \(i[Q_\alpha,D]=T_\alpha-2B_\alpha\), and using

\[
\sum_\alpha T_\alpha^2=16K,
\qquad \sum_\alpha B_\alpha^2=16V,
\qquad \sum_\alpha\{T_\alpha,B_\alpha\}=16F.
\]

The right-hand side of (18) has no definite sign. Taking an unbounded dilation expectation requires the usual moment or cutoff control; equation (17) alone does not supply that control.

## Density obstruction

Tracing the Hamiltonian equation yields the local Bochner identity

\[
\Delta n
=2|\nabla\Phi|_{\mathrm{HS}}^2
 +4(V-E)n
 +4\operatorname{tr}(\Phi^\dagger F\Phi).
\tag{19}
\]

Completeness of the right Clifford multiplet does not turn the last term into a fermion-space trace, and it does not make that term zero. The columns span a 256-dimensional solution multiplet, whereas \(F(x)\) acts in the much larger physical fermion fiber.

The exact one-root frozen BFSS oscillator shows the relevant cancellation directly. The [neutral-fast-line lemma](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex) gives sixteen real transverse bosonic oscillators with zero-point energy \(+8r\), and the unique fast spin ground line satisfies

\[
F_{\mathrm{fast}}\eta_r=-8r\eta_r.
\tag{20}
\]

Tensoring \(\Omega_r\eta_r\) with all 256 relative slow-fermion polarizations still gives

\[
\operatorname{tr}(\Phi^\dagger F_{\mathrm{fast}}\Phi)=-8r\,n.
\tag{21}
\]

This is a statement about the actual frozen BFSS channel coefficient, not an assertion that this frozen family is an exact global positive-energy multiplet. It shows why an algebraic trace argument cannot remove the negative fast Yukawa contribution. The bosonic transverse zero-point energy and this negative contribution balance in the open channel.

## Remaining question

To obtain point-spectrum exclusion from (1), one must use information not contained in these formal compatibility and conservation identities: for example, a coefficient-sensitive estimate that controls closed-channel components by an open-channel radiation norm, or a new exterior uniqueness statement stable under the BFSS derivative couplings. A nonzero projection onto the fast ground space is insufficient on its own, and a conserved current may have zero radiation flux. The present calculation neither establishes such an estimate nor constructs a BFSS embedded eigenstate.

The detailed current derivation is also recorded in [the multiplet-current note](multiplet-current.md). All identities here concern the exact finite-rank model; no conclusion about existence or absence of \(E_N\asymp N^{-1}\) point eigenvalues follows from them alone.
