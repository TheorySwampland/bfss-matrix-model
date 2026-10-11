# Exploration batch 003

Date: 2026-10-12. Original question: [Physics Atlas #69](../input/69-bfss-higher-rank-excited-states.md). **The assertion of unbounded positive point spectrum at every fixed rank $N\geq3$ remains unresolved.** No new-rank positive eigenvalue or counterexample has been established. This batch contains new research derivations, pending independent review; the supplied sources retain their stipulated authority.

## Sharp angular threshold

The leading ordinary SU(3) essential threshold is now explicit. For every sequence of dominant ordinary weights with $\lambda^{(k)}/k\to\Lambda$ and $\Lambda_3>0$,

$$
\boxed{
\lim_{k\to\infty}
k^{-4/3}\inf\sigma_{\rm ess}(h_{3,\lambda^{(k)}})
=F(\Lambda_2,\Lambda_3,\Lambda_4),
\qquad
F(u)=\inf_{q_i>0}
\left[\sum_{i=1}^3\frac{u_i^2}{2q_i}+\sum_{i<j}q_iq_j\right].
}
$$

The result combines an exact classical minimization, a quantum lower bound, an explicit physical trial, and the actual exterior equality from batch 002. It does not infer quantum energies from classical rotations alone.

For the classical step, diagonalize the SU(2) color Gram matrix $X^tX$ with ordered eigenvalues $q_i$. Gauss law is $X^tP=P^tX$. If the three spatial angular skew singular values are $l_i$, a weighted sum of best-rank-approximation inequalities gives

$$
\operatorname{Tr}(P^tP)\geq\sum_i\frac{l_i^2}{q_i}.
$$

An orthogonal paired rotator attains this bound and the potential is $\sum_{i<j}q_iq_j$, so $F$ is the global classical minimum at the full angular moment map. A simple relative orbital bivector can carry the largest total angular row freely at infinity. Interlacing forces the internal rows to be at least the remaining three. Hence the classical breakup infimum is exactly $F(\lambda_2,\lambda_3,\lambda_4)$, including nonorthogonal angular redistribution. See [su2-classical-minimum.md](../work/su2-classical-minimum.md).

For the quantum lower bound, put $X=k^{1/3}Y$ and $\hbar=k^{-1}$. The accepted SU(2) angular coercivity gives a uniform position first moment and semiclassical momentum second moment when $\mu_2/k$ stays positive. The Yukawa expectation is then $O(\hbar)$ in scaled energy. A highest-weight ground vector has a unit-mass semiclassical measure supported on the exact classical angular and gauge constraints. The classical inequality yields

$$
\liminf k^{-4/3}e_2(\mu^{(k)})\geq F(u_1,u_2,u_3).
$$

The finite fermionic angular shift disappears in this limit. The Casimir/coercivity estimate prevents internal channel labels from becoming arbitrarily larger than $k$ at bounded scaled energy, so the lower bound also survives minimization over all admissible channels. See [su2-semiclassical-lower.md](../work/su2-semiclassical-lower.md).

The matching upper bound uses a globally defined gauge-invariant highest-weight polynomial. For integral $m_1\geq m_2\geq m_3\geq0$ of matching parity, let

$$
P_m=\Delta_1^{(m_1-m_2)/2}
\Delta_2^{(m_2-m_3)/2}D^{m_3},
$$

where $\Delta_1,\Delta_2$ are holomorphic Gram minors and $D$ is the three-color determinant. Tensor with the known constant gauge/rotation fermion singlet. An invariant shape amplitude concentrates at any regular positive $q^*$, while the exact harmonic-polynomial identity

$$
\int|\nabla(AP_m)|^2=\int|P_m|^2|\nabla A|^2
$$

accounts for all kinetic energy. Optimizing $q^*$ gives the upper coefficient $F(u)$. The construction includes repeated or vanishing limiting third rows by a sublinear localization penalty and then regular approximation. Exact branching supplies admissible internal weights within a bounded distance of the three dropped target rows, including half-integral targets through the relative Clifford factor. This establishes the displayed ordinary SU(3) limit. See [su2-semiclassical-trial.md](../work/su2-semiclassical-trial.md).

For $(k,k,k,k)$ the coefficient is $9\,2^{-4/3}\simeq3.5716524$; for $(k,k,k,0)$ it is $3\,2^{-2/3}\simeq1.8898816$. The first total row does not enter because the asymptotic orbital motion can carry it. No error rate or upper bound in an additionally prescribed superspin/conjugation sector is claimed.

## Superspin exterior equality

For SU(3), superspin $\lambda_3>2$, and either outer color-conjugation sign $\chi$, the new argument gives

$$
\boxed{
\sigma_{\rm ess}(h^+_{3,\lambda,\chi})
=[\tau^{2+1,W}_{\lambda,\chi},\infty),
\qquad
0\notin\sigma(h^+_{3,\lambda,\chi}),
}
$$

where

$$
\tau^{2+1,W}_{\lambda,\chi}
=\inf\left\{
e_2(\mu):
V_\lambda\subset V_\mu\otimes V_\ell,\quad
\chi=(-1)^\ell,\quad
\mathcal H_{2,\mu}\ne0
\right\}.
$$

Here $V_\ell$ is the scalar degree-$\ell$ spherical-harmonic representation, and the conjugation formula uses the canonical fast-vacuum phase specified in the derivation. Exact Clifford recoupling leaves ordinary internal SU(2) states and scalar relative motion as the superspin multiplicity. Interlacing gives $\mu_2\geq\lambda_3>2$, so the complete internal high-sector gap makes the threshold positive. The threshold is finite and grows with $\lambda_3$.

The main new analytic issue is that superspin uses the nonlocal normalized charges $\operatorname{sgn}D_\alpha$. For self-adjoint charges $A,B$, an extraction $L$, and defect $F=BL-LA$ satisfying $\|Fu\|\leq\epsilon\|Au\|+\eta\|u\|$, the Sylvester identity yields

$$
\|(\operatorname{sgn}B\,L-L\operatorname{sgn}A)
\mathbf1_{[a,b]}(A^2)\|
\leq \frac{2(\epsilon\sqrt b+\eta)}{\sqrt a}.
$$

No target spectral gap is required. This transfers the exterior extraction through the exact superspin projector on fixed positive energy windows. The singleton channel is absent for $\lambda_3>2$; the surviving $2+1$ channel supplies the lower threshold, and lifted channel form-Weyl sequences supply the full interval above it. See [normalized-charge-transfer.md](../work/normalized-charge-transfer.md) and [superspin-exterior-threshold.md](../work/superspin-exterior-threshold.md).

The endpoint zero needs a separate argument. Hypothetical narrow positive spectral packets at energies $E_j\downarrow0$ have no nonzero profile at radius $O(E_j^{-1/2})$: paired-charge profile identities would produce a positive-energy square-integrable solution of a free cluster Hamiltonian. The accepted profile exhaustion also removes concentration at intermediate scales. The packets therefore escape beyond every fixed multiple of $E_j^{-1/2}$. Charge-dependent fast extraction kills the corresponding fast charge exactly; sign transfer then has errors controlled by $\delta$ and $(R\sqrt E)^{-1}$, without an invalid $\delta/\sqrt E$ term. This contradicts the positive internal channel gap. The derivation and its dependence on the supplied profile theorem are explicit in [zero-superspin-edge.md](../work/zero-superspin-edge.md).

This is a fixed-rank result. It supplies neither constants uniform in $N$ nor the finite-mass conclusion of partner problem #70.

## Binding comparison

Two candidate SU(3) families are now settled analytically for all angular anisotropies. The principal SU(2) embedding has energy $4^{-1/3}F(a,b,c)$, while its lowest breakup value is $F(b,c,0)$. For $a\geq b\geq c>0$,

$$
\frac{4^{-1/3}F(a,b,c)}{F(b,c,0)}
\geq\frac3{2^{4/3}}>1,
$$

with equality only for equal weights. Thus anisotropy cannot repair this candidate.

A broader four-color family uses two mixed adjacent-root generators and an arbitrary orthonormal Cartan pair. Radius elimination, a rearrangement argument for all weight assignments, and a concavity reduction to the two endpoint embeddings show that its infimum is exactly $F(b,c,d)$. Every interior mixing angle lies strictly above a positive threshold. This does not classify all SU(3) color frames or general position/momentum configurations. There is no uniform positive gap as the reducible escape endpoint is approached, so subleading quantum effects there remain open. See [anisotropic-binding.md](../work/anisotropic-binding.md). No new numerical scan was used.

## Exact protection and radiation

The exact gauge-reduced kinetic symbol contains an extra nonnegative term $\frac12|C(b,z)\xi|^2$ beyond the free cluster symbol. Comparing top derivative orders rules out every finite-order fiber-local differential intertwiner of an entire cluster core. An internal radial covector gives the same obstruction for a fixed SU(2) rotation sector. This permits arbitrary transverse profiles and Clifford coefficients but does not cover nonlocal constructions, infinite-order maps, or identities defined only on selected eigenstates.

A separate Lie-algebra calculation shows that the Yukawa coefficient matrices generate $\mathfrak{so}(16(N^2-1))$. Their constant fermionic commutant is exactly the span of identity and fermion parity. Thus constant fermionic projections supply no further protection. The domain and gauge-restriction scope, including the weaker conclusion for variable multipliers, is stated in [exact-intertwiner.md](../work/exact-intertwiner.md).

For the negative route, a fast-oscillator normal model already has neutral exterior states invisible to its vacuum channel. Actual BFSS quartic and Yukawa couplings break particular such dark modes. But even a two-level compression with derivative coupling has exact decaying exterior solutions whose open component is nonzero and whose outgoing radiation vanishes. A terminal Helmholtz integral coupled to the Airy-decaying closed mode constructs these solutions. They do not satisfy any claimed global interior matching, and the compression is not an invariant BFSS subspace.

This establishes a concrete limitation: pointwise observation of a ground component, or local channel coupling, cannot replace the global zero-radiation matching problem. See [radiation-observability.md](../work/radiation-observability.md). The partner's separate cyclic model with an embedded eigenvector, received through the [forum exchange](../work/forum-exchange.md), supports the same methodological warning; its local files were not used.

## Continuation

The main constructive target remains a strict SU(3) quantum form margin below an actual threshold. The sharp coefficient now identifies the correct classical comparator, and the superspin theorem provides a sharper finite-label option. Neither positive thresholds nor unsuccessful candidate trials produce an eigenvalue. An unbounded sequence would additionally need growing eigenvalue lower bounds.

For the all-rank assertion, $N\geq5$ still demands exact embedded-state protection or a genuine absence argument: every known joint symmetry sector already admits the full continuum. The new finite-order and constant-matrix obstructions narrow possible protection mechanisms, while the exterior radiation calculation identifies global interior/exterior matching as the unresolved dynamical step.

The task remains active. [STATUS.md](../STATUS.md) records the next actions and evidence boundaries.
