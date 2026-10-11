# Exploration batch 002

Date: 2026-10-12. Original question: [Physics Atlas #69](../input/69-bfss-higher-rank-excited-states.md). **The all-rank unbounded positive-point-spectrum assertion remains unresolved.** No positive eigenvalue of a new rank has been constructed. New mathematical deductions below have research derivations and remain subject to review; the supplied papers retain their stipulated authority.

## Main advance

For the ordinary Spin(9) restriction of SU(3), the previously missing exterior lower bound is now derived. If $\lambda_3>4$, then

$$
\inf\sigma_{\mathrm{ess}}(h_{3,\lambda})
=\tau^{2+1}_\lambda>0,
\qquad
\tau^{2+1}_\lambda\geq c(\lambda_3-C)_+^{4/3},
$$

where

$$
\tau^{2+1}_\lambda
=\inf_{\mu\in\mathcal A_\lambda}\inf\sigma(h_{2,\mu}),
\qquad
\mathcal A_\lambda
=\left\{\mu:
V_\lambda\subset V_\mu\otimes F_{16}\otimes L^2(S^8),
\ \mathcal H_{2,\mu}\ne0
\right\}.
$$

The threshold is finite, so these sectors still have noncompact resolvent. A trial state with energy strictly below this threshold would give a positive eigenvalue, because the accepted SU(3) zero state is a rotation singlet. That trial is not supplied here. In particular, the threshold theorem alone does not establish either one positive eigenvalue or an unbounded sequence of them.

## Exterior argument

The new ingredient is a quantitative fast-vacuum projection at bounded physical energy. On an annulus $X=Rx$, with $h=R^3$, the supplied exact supercharge formula gives

$$
D_v=\sqrt h\,E_v(b)+D_v^s+\mathcal R_v.
$$

For the individual fast kernel $P_v(b)$, the fast gap and a controlled oscillator cutoff give

$$
\|(1-P_v(b))\psi\|
\leq CR^{-1/2}\bigl(q_3(\Psi)^{1/2}+\|\Psi\|\bigr).
$$

Near the scalar $2+1$ stratum, $b=c+w$ with $|w|\leq\delta$. Contract instead with the common scalar-center vacuum $\chi_0(c)$. Its fast leakage is $O(\delta)$, and the identity $E_v(b)P_v(b)=0$ converts the apparently growing physical fast term into $O(\delta)$ times the form norm. The extracted slow state obeys a norm-retention estimate and a form comparison whose errors tend to zero as $R\to\infty$, then $\delta\to0$.

Exact angular covariance is essential. The slice is defined intrinsically by the unique rank-one projector maximizing $\sum_I(\operatorname{Tr}(p x_I))^2$ near the scalar stratum. Stationarity puts the off-block variables perpendicular to the relative center vector. The resulting scalar extraction intertwines Spin(9) exactly; its coordinate and density corrections satisfy the same estimates. Thus localization does not replace an exact rotation type by an angularly truncated state.

An invariant annular partition then separates the $2+1$ tube, the regular singleton region, and the region away from commuting matrices. Bounded energy removes the last region. The singleton extraction vanishes for $\lambda_3>4$, so that region also loses its norm. The retained slow form contains the **entire** internal SU(2) Hamiltonian, which controls nested internal scales without assuming that the block size stays bounded. Min–max and local compactness give the claimed lower bound; the earlier escape construction gives the upper bound.

The complete proofs are [positive-energy-projection.md](../work/positive-energy-projection.md) and [su3-exterior-threshold.md](../work/su3-exterior-threshold.md). Applying the same projection estimate to the complete SU(2) sum with $\mu_2>2$ gives compact form inclusion on that sum. Its kernel is absent by the accepted threshold theorem, yielding a positive uniform gap. Together with $\mu_2\geq\lambda_3-2$, this gives strict positivity throughout $\lambda_3>4$, not only for sufficiently large labels.

## Low-rank superspin

The low-rank symmetry analysis also closes the remaining compactness possibility. [low-rank-superspin-channel.md](../work/low-rank-superspin-channel.md) derives noncompact resolvent in every joint superspin/color-conjugation sector at SU(3) and SU(4), using fixed large relative momentum and exact normalized-charge projection. Together with batch 001, this covers every $N\geq3$ for these known labels.

An exact Clifford rotation identifies the SU(3) $2+1$ superspin multiplicity with the **ordinary** SU(2) physical representation tensored with scalar relative motion. Thus admissible internal types satisfy $\mu_2\geq\lambda_3$, without the ordinary channel's $-2$ fermionic shift. Both color-conjugation signs occur. This gives a growing positive channel-model threshold. The new ordinary exterior theorem also gives a non-sharp positive actual superspin threshold for $\lambda_3>6$: ordinary constituents in $F_{16}\otimes V_\lambda$ have third coordinate at least $\lambda_3-2$. Equality with the exact superspin channel threshold remains unproved.

At SU(4), the $2+1+1$ channel satisfies $\mu_2\geq\lambda_4-2$, but the $3+1$ and $2+2$ partitions must still be compared. No complete SU(4) threshold formula is asserted.

## Exact fast-kernel obstruction

A separate algebraic calculation answers whether an internal excited block can be lifted by an exact common fast-vacuum factor. For the frozen fast charges in the supplied separated slice,

$$
\bigcap_{\alpha=1}^{16}\ker E_\alpha(b)\ne\{0\}
\quad\Longleftrightarrow\quad
[b_i,b_j]=0\quad\text{for all }i,j.
$$

Necessity uses the gamma-four-form coefficient of the fast anticommutator. It is a quadratic polynomial in the fast coordinates plus a constant finite fermion matrix, with no differential term. A nonzero square-integrable common-kernel vector forces each such polynomial to vanish identically. Those identities imply that the block commutators act trivially on every off-block representation, hence that the block commutators themselves vanish. No Gaussian ansatz is assumed.

The simultaneous commuting internal locus has measure zero for a nonabelian block, so no nonzero square-integrable internal state can be lifted by a factor annihilated fiberwise by all fast charges. Even the scalar-center vacuum bundle is not an exact reducing subspace: its radial derivative has a nonzero orthogonal component. These are obstructions to specific factorizations, not absence of full eigenstates with coupled slow and fast components. See [common-fast-kernel.md](../work/common-fast-kernel.md).

## Variational evidence

The [full moment-constraint calculation](../work/moment-map-search.md) removes the previous four-position-matrix restriction. It varies all $9\times8$ SU(3) position coefficients and eliminates all momenta exactly under the full spatial angular two-form and Gauss constraint:

$$
T_L(X)=\tfrac12 b^t(M_XM_X^t)^+b.
$$

Uniform scale is also minimized analytically. Eight retained generic starts at equal four-plane charges approach energies between $3.7797676$ and $3.7807647$, above the SU(2)+1 escape comparator $3.5716524$. Their extra singular values contract toward the earlier four-position family. Five runs hit the iteration limit; the other three still have appreciable gradient norm. All coordinates, momenta, optimizer failures, and constraint residuals are retained. This is a broader unsuccessful local search, not a global classical lower bound or a quantum calculation.

The [excited-cluster binding calculation](../work/excited-cluster-binding.md) addresses a different route. The finite-rank classical bosonic SU(2) one-loop monopole coefficient obeys

$$
0\leq C_b\leq\frac{15}{8}H_b^2.
$$

The derivation uses the symmetrized Pauli trace and the fact that each color-projected magnetic two-form is decomposable. It does not prove positivity of the full fermionic quantum coefficient on an exact excited state.

For the exact exterior scalar model with tail $-C/r^7$ on $r>R$ and Dirichlet boundary, the first binding threshold in orbital degree $\ell$ is

$$
\frac{2\mu C}{R^5}
>\frac{25}{4}j_{(2\ell+7)/5,1}^2.
$$

In the semiclassical family $E_J\asymp J^{4/3}$, size $a_J\asymp J^{1/3}$, and $C_J=O(E_J^2)$, a fourth total angular row of size $J$ requires $\ell\geq J-O(1)$. At $R=\kappa a_J$, the attraction-to-critical-coupling ratio is $O(J^{-1}\kappa^{-5})$. Thus the controlled far-separated tail cannot bind this high-orbital family. The omitted core can still bind.

Low orbital degree admits binding in the scalar model, but raising the internal radial excitation in a fixed symmetry type leaves lower channels open. The tail shift is too small to put that sequence below the lowest threshold. Exact quantum coefficient control, all-channel comparison, and possible radiation cancellation remain separate requirements.

## Research decision

The next concrete SU(3) constructive task is a small, symmetry-projected trial space evaluated with the exact BFSS quadratic form in the overlapping-cluster region. If a two-dimensional orthonormal trial has form matrix $\left(\begin{smallmatrix}a&b\\\bar b&d\end{smallmatrix}\right)$ with $a,d\geq\tau$, then $|b|^2>(a-\tau)(d-\tau)$ would supply a strict subthreshold margin. No such matrix-element estimate has yet been obtained. Establishing unbounded eigenvalues would additionally require a sequence of sectors and lower bounds on the resulting eigenvalues.

The universal rank quantifier still demands a different step at $N\geq5$: every known joint rotation, superspin, and color-conjugation sector already has zero essential threshold. Exact embedded-state protection or an applicable absence argument is therefore indispensable there. Neither noncompactness, the failed classical search, nor the fast-kernel obstruction decides the original assertion.

See [STATUS.md](../STATUS.md) for the continuation point. The task remains active.
