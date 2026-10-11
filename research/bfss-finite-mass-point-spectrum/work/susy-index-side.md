# Supersymmetric mass removal

## Result

The BMN deformation gives a precise obstruction to transferring protected states into the positive BFSS point spectrum. Two statements follow directly from the supercharge algebra.

* Every normalized state annihilated by one real BMN supercharge satisfies an exact identity between its undeformed BFSS form energy and its quadratic radius moment, whenever either side is defined in the common domain described below.
* At fixed rank, every weak limit of normalized BMN BPS states as the BMN mass tends to zero belongs to the BFSS zero-energy kernel. This second conclusion requires no radius moment bound and allows the annihilating supercharge and the rotation labels to vary along the sequence.

The first identity, combined with [Interior escape bound](interior-escape.md), gives the rank-dependent obstruction developed in [Nonadiabatic mass comparison](nonadiabatic-mass.md). The second rules out positive-eigenvalue retention by direct protected-state removal of the BMN mass. Neither statement rules out unprotected BMN states or positive BFSS eigenstates constructed by another mechanism.

## Convention

Use the canonical relative BFSS normalization in [the problem](../input/70-bfss-finite-mass-point-spectrum.md), and let the real Hermitian supercharges be \(Q_\alpha\). On the gauge-invariant core,

$$
\{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}h_N.
\tag{1}
$$

In particular, for each real unit spinor \(u\in\mathbb R^{16}\), \(Q_u=\sum_\alpha u_\alpha Q_\alpha\) has \(Q_u^2=h_N\). Its closed graph domain equals the BFSS form domain, and

$$
\|Q_u\phi\|^2=q_N(\phi).
\tag{2}
$$

The accepted input's [minimal/maximal domain lemma](../input/openai/threshold-bound-state/sections/02-algebra.tex), `lem:domains`, supplies these closed-domain statements, including the distributional kernel characterization. No zero-mode existence or uniqueness assertion is needed here.

Let \(m\in\mathbb R\) denote the dimensionless BMN mass in the same canonical coordinates. Write

$$
Q_\alpha(m)=Q_\alpha+mS_\alpha,
\qquad
S_\alpha=\sum_{A,I,\beta}c_Ix_I^A
(\Gamma^{123}\Gamma^I)_{\alpha\beta}\psi_\beta^A,
\qquad
c_i=-\frac13\ (i\le3),\quad c_a=\frac16\ (a\ge4).
\tag{3}
$$

Here \(A\) is a color index. These are the real-charge mass terms in Dasgupta–Sheikh-Jabbari–Van Raamsdonk, [hep-th/0205185v3, Appendix B](https://arxiv.org/html/hep-th/0205185v3#A2). The version is relevant: the first arXiv version has an old sign in the six-dimensional term; v3 has the plus sign in (3).

The BMN superalgebra on gauge invariants is

$$
\{Q_\alpha(m),Q_\beta(m)\}
=2\delta_{\alpha\beta}H_N(m)
-\frac m3(\Gamma^{123}\Gamma^{ij})_{\alpha\beta}J^{ij}
+\frac m6(\Gamma^{123}\Gamma^{ab})_{\alpha\beta}J^{ab}.
\tag{4}
$$

This formula appears in the same source, equation (5.16) and Appendix B. The matrices multiplying the rotation generators have zero spinor trace: the first product reduces to a one-form gamma matrix, and the second is a five-form gamma matrix. Consequently

$$
\sum_{\alpha=1}^{16}\|Q_\alpha(m)\phi\|^2
=16q_{N,m}(\phi),
\tag{5}
$$

where \(q_{N,m}\) is the nonnegative BMN Hamiltonian form. One may equivalently define the closed BMN form by the left side divided by sixteen; this avoids treating the rotation terms separately on unbounded domains.

## Multiplier identity

Set

$$
r_3^2=\sum_{i=1}^3\operatorname{Tr}X_i^2,
\qquad
r_6^2=\sum_{a=4}^9\operatorname{Tr}X_a^2,
\qquad
w(x)=\frac{r_3^2}{18}+\frac{r_6^2}{72}.
\tag{6}
$$

For every real unit spinor \(u\), the pointwise fermionic multiplier \(S_u=\sum_\alpha u_\alpha S_\alpha\) satisfies

$$
\boxed{S_u(x)^2=w(x)\mathbf1.}
\tag{7}
$$

To prove this, for each color index define \(v_A^I=c_Ix_I^A\) and

$$
B_A=\Gamma^{123}\Gamma(v_A),
\qquad \Gamma(v_A)=\sum_Iv_A^I\Gamma^I.
$$

The real symmetric gamma convention implies \((\Gamma^{123})^T=-\Gamma^{123}\), \((\Gamma^{123})^2=-1\), and \(\Gamma(v_A)^2=|v_A|^2\mathbf1\). Hence

$$
B_AB_A^T=|v_A|^2\mathbf1.
$$

The Clifford anticommutator \(\{\psi_\beta^A,\psi_\gamma^B\}=\delta_{AB}\delta_{\beta\gamma}\) then gives

$$
S_u^2=\frac12\sum_{A,\beta}|(u^TB_A)_\beta|^2\mathbf1
=\frac12\sum_A|v_A|^2\mathbf1=w(x)\mathbf1.
$$

In particular,

$$
\sum_\alpha S_\alpha^2=16w(x)\mathbf1,
\qquad
\frac{r^2}{72}\le w(x)\le\frac{r^2}{18}.
\tag{8}
$$

This identity is independent of rotation type, fermion parity, rank, and the direction of the real unit spinor.

## Form comparison

For a vector in both charge form domains, the distributional identity

$$
mS_\alpha\phi=Q_\alpha(m)\phi-Q_\alpha\phi
$$

shows that \(S_\alpha\phi\in L^2\) for \(m\ne0\). Summing (8) therefore proves the finite radius moment needed below; it need not be imposed as a separate assumption. Applying the triangle inequality in the direct sum of the sixteen charge target spaces gives

$$
\boxed{
|m|\sqrt{\langle w\rangle_\phi}
\le\sqrt{q_N(\phi)}+\sqrt{q_{N,m}(\phi)}.
}
\tag{9}
$$

The reverse triangle inequality also gives

$$
\left|\sqrt{q_N(\phi)}-\sqrt{q_{N,m}(\phi)}\right|
\le |m|\sqrt{\langle w\rangle_\phi}.
\tag{10}
$$

These are exact inequalities, with the Myers term and fermion mass already included through the full deformed supercharge. Estimates based only on the bosonic mass term would not justify (9).

## BPS identity

Suppose that a real unit spinor \(u\) satisfies

$$
Q_u(m)\phi=0.
\tag{11}
$$

If \(\phi\) also belongs to the BFSS form domain, then the charge difference and (7) imply

$$
\boxed{
q_N(\phi)=m^2\langle w\rangle_\phi.
}
\tag{12}
$$

Conversely, if (11) holds and \(r\phi\in L^2\), then \(Q_u\phi=-mS_u\phi\in L^2\) distributionally. The maximal-domain statement for \(Q_u\) puts \(\phi\) in the BFSS form domain and proves (12). Thus no independent global kinetic or quartic-potential bound is needed in either formulation.

A BMN supersymmetric vacuum satisfies (11) for every \(u\). More generally, any harmonic representative annihilated by a complex nilpotent charge \(q(m)\) and its adjoint is killed by a nonzero real Hermitian combination of them, so (12) applies to such BPS states as well. Positive BMN BPS energy and large rotation labels do not evade this identity.

## Fixed-rank limit

Fix \(N\). Let \(m_k\to0\), and let \(\phi_k\) be normalized gauge-invariant states with

$$
Q_{u_k}(m_k)\phi_k=0,
\qquad u_k\in\mathbb R^{16},\quad |u_k|=1.
\tag{13}
$$

Every weak subsequential limit of \(\phi_k\) lies in \(\ker h_N\).

Indeed, after a further subsequence compactness of the unit spinor sphere gives \(u_k\to u\). If \(\phi_k\rightharpoonup\phi\), then for every smooth compactly supported gauge-invariant test vector \(\eta\), symmetry of the deformed charge gives

$$
0=\langle Q_{u_k}(m_k)\eta,\phi_k\rangle
\longrightarrow\langle Q_u\eta,\phi\rangle.
\tag{14}
$$

The limit is valid because the coefficients depend continuously on \(u\), and the mass multiplier is bounded on the support of \(\eta\). Therefore \(Q_u\phi=0\) distributionally. The accepted minimal/maximal domain lemma then gives \(\phi\in D(Q_u)\) and \(q_N(\phi)=0\), so \(\phi\in\ker h_N\).

This proof makes no uniform radius, BMN energy, or angular momentum assumption. It allows the weak limit to vanish; normalized states may escape to infinity. If convergence is strong, the limiting normalized state is necessarily a BFSS zero mode. In particular, even BPS labels diverging as \(m_k\to0\) cannot produce a positive BFSS eigenvector by nonzero weak retention at fixed rank.

An approximate version holds when \(\|Q_{u_k}(m_k)\phi_k\|\to0\): the extra term in (14) then vanishes. This statement concerns the undeformed fixed-rank limit. It does not identify states across different ranks, where the question deliberately supplies no common Hilbert space.

## Cohomology limitation

For real orthonormal spinors \(u,v\), let \(q=(Q_u+iQ_v)/\sqrt2\) at zero mass. Equations (1)–(2) give

$$
q^2=0,
\qquad \{q,q^\dagger\}=2h_N.
\tag{15}
$$

On an exact positive-energy eigenspace with energy \(E>0\),

$$
q\frac{q^\dagger}{2E}+\frac{q^\dagger}{2E}q=1.
\tag{16}
$$

Thus the nilpotent-charge complex of a positive eigenspace is contractible: any closed vector there is exact. Ordinary BFSS BPS cohomology or its index cannot count the positive eigenstates requested in #70.

Recent mass-flow work obtains a nonunitary quadratic-multiplier conjugation between BMN nilpotent charges. It explicitly restricts its normalizability argument to nonzero mass and identifies zero mass as the singular point at which confinement disappears. [Chang et al., arXiv:2606.05314v1, §3](https://arxiv.org/html/2606.05314v1#S3). This is consistent with (14)–(16): preserved protected cohomology within the BMN family is not an existence theorem for positive BFSS atoms.

The route left open by this calculation is unprotected spectral retention, or another construction that directly resolves the BFSS eigenvalue equation. Neither has been established here. These derivations are recorded without a separate independent review.
