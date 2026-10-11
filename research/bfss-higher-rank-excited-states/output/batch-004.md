# Exploration batch 004

Date: 2026-10-12. Original question: [Physics Atlas #69](../input/69-bfss-higher-rank-excited-states.md). **The assertion remains unresolved.** This batch establishes no positive eigenvalue at any new rank and no counterexample to unbounded positive point spectrum. New analytic deductions await independent review; the supplied sources retain their stipulated authority.

## Classical obstruction

The earlier family-specific comparison now extends to every paired, trace-orthogonal SU(3) color four-frame. If the squared color norms satisfy $q_0\geq q_1\geq q_2\geq q_3$, then

$$
V_4\geq q_2q_3+
\frac{q_0q_1}{q_0+q_1}(q_2+q_3).
$$

The proof uses the traceless $3\times3$ identity $\operatorname{Tr}A^4=(\operatorname{Tr}A^2)^2/2$. For orthogonal color matrices, put $D_i=A_i^2-q_iI/3$ and $Q=\sum q_i$. The exact quartic identity is

$$
V_4=\frac{Q^2}{4}-\frac12\sum_iq_i^2
+\frac32\left\|\sum_iD_i\right\|^2,
\qquad \|D_i\|=q_i/\sqrt6.
$$

The reverse triangle inequality handles a dominant largest radius; dropping the last square handles the complementary case. Rearrangement of the paired angular kinetic energy then gives

$$
H_{\mathrm{paired}}\geq F(\lambda_2,\lambda_3,\lambda_4),
$$

where the right side is the previously established sharp breakup coefficient. At positive threshold every finite paired configuration has strict excess, and escape approaches equality. See [four-color-obstruction.md](../work/four-color-obstruction.md).

The preceding focused searches are retained in [focused-anisotropic-search.md](../work/focused-anisotropic-search.md): five paired starts, three full-moment continuations, and two explicit in-plane-momentum starts found no binding configuration. The paired result is now analytic, independently of those search outcomes. The [channel color Hessian](../work/channel-color-hessian.md) identifies eight unstable directions when the finite relative radius enters the internal cluster size, but their potential gain does not overcome breakup in the entire paired class.

Gauss law does permit unpaired motion. Two orthogonal Cartan planes give exact [unpaired relative equilibria](../work/unpaired-relative-equilibrium.md), including four positive angular singular values. Their energy is $\frac32(S_AS_B)^{2/3}$ in terms of two pair sums and exceeds breakup by a ratio at least $2^{5/3}/3$. Thus stationarity alone cannot prove that a full minimizer is paired. The full classical constrained minimum remains unknown.

## Exact quantum comparison

An explicit gauge-invariant constant fermion highest vector has weight $(d,d,d,0)$, $d=N^2-1$. Its covariance is $(I+iJ)/2$, with

$$
J=\tfrac12(\gamma^{12}+\gamma^{34}+\gamma^{56}+\gamma^{123456}).
$$

The [Clifford calculation](../work/extremal-fermion-seed.md) proves its exact rotation type and the holomorphic Yukawa identity

$$
\|B(X)s_N\|^2=4N\sum_{I=1}^6\sum_a(X_I^a)^2.
$$

At SU(3), multiply this seed by $P_n=\det(ZZ^t)^n$, with three complex spatial rows. The result and its Yukawa image have exact type $\lambda_n=(2n+8,2n+8,2n+8,0)$. Their Gaussian form matrix and the complete two-channel radial compression are exact; the [Gaussian moment derivation](../work/gaussian-moment.md) supplies all required scalar integrals.

For every $n\geq0$, arbitrary radial profiles in these two channels obey

$$
\boxed{
\inf_{\mathscr R_n}\frac{q_3[\psi]}{\|\psi\|^2}
\geq\frac{11}{2}(n+6)^{4/3}
>\frac{41}{12}4^{1/3}(n+6)^{4/3}
\geq\tau_{\lambda_n}.
}
$$

The lower bound follows from the exact radial centrifugal term, a quartic coefficient bound, and a positive scalar polynomial certificate. The threshold upper bound comes from an explicitly admitted SU(2) channel. Thus no vector in this entire radial trial family binds below the actual threshold. This is not a lower bound on the full SU(3) sector. See [finite-quantum-trial.md](../work/finite-quantum-trial.md).

For $\lambda=(8,8,8,0)$, the radial trial lower bound is $64.29097342\ldots$, and its numerical Ritz value is about $69.05643$. A better internal type $(7,7,3,0)$ gives an exact channel certificate

$$
\boxed{
\tau_{(8,8,8,0)}\leq
\frac{29724-\sqrt{17744953}}{612}
=41.6854969358\ldots.
}
$$

Its two-state matrix has diagonal entries $43\omega/4+134/\omega^2$ and $45\omega/4+2486/(17\omega^2)$, and off-diagonal entry $\sqrt{136/\omega}$. Evaluation at $\omega=3$ gives the displayed certificate. This is an upper bound, so it cannot itself certify binding by a new trial below it.

## Explicit threshold estimate

The SU(2) Yukawa multiplier has exact norm

$$
\|B(X)\|=8\sqrt2\,t,
\qquad t^3-|X|^2t-2s_1s_2s_3=0,
$$

where $t$ is the largest root and $s_i$ are coordinate singular values. Its relation to the color sphere average, $\mathcal A(X)\geq t/2\geq |X|/2$, permits an explicit optimized energy allocation. Together with the exact spherical-degree cutoff, it yields a computable bound $e_2(\mu)\geq L(m)$ for $\mu_2\geq m$, positive for every integer $m\geq9$ and asymptotic to $1.560062867\ldots\,m^{4/3}$.

Consequently the ordinary SU(3) threshold is at least $L(\lambda_3-2)$, while the superspin threshold is at least $L(\lambda_3)$ in the respective sectors where exterior equality was established. The formulas and the exact finite-label channel upper bound appear in [su2-explicit-threshold.md](../work/su2-explicit-threshold.md); the norm and averaging proofs appear in [su2-fermion-constant.md](../work/su2-fermion-constant.md).

For the ordinary seed label $(8,8,8,0)$, this computable lower bound is zero because the necessary internal cutoff is only $\mu_2\geq6$. The established actual threshold remains positive. A [joint oscillator calculation](../work/su2-low-label-cancellation.md) improves local cancellation, but its residual inverse-square loss exceeds the available kinetic budget. Quantitative treatment of the off-diagonal fast/slow Yukawa coupling remains a specific missing estimate.

## Fermion seed space

The auxiliary SO($d$)-invariant constant fermion space satisfies the exact compressed identity

$$
P\sum_{a,I}(B_I^a)^2P
=\left[48Nd-\frac{8N}{d-1}(C_9-18d)\right]P.
$$

Its derivation uses the commuting Clifford Casimirs $C_{16}+C_d=2d(d+14)$ and a gamma contraction. It fixes the total squared Yukawa coupling for every seed in a given rotation type, including multiplicities; changing the constant seed within that type cannot change this scalar quantity. See [fermion-seed-casimir.md](../work/fermion-seed-casimir.md).

For SU(3), the SO(8)-invariant space is $V_{D_8}(8\omega_7)\oplus V_{D_8}(8\omega_8)$. Its Spin(9) types satisfy the sharp bound $\lambda_4\leq4$, while every $(k,k,k,0)$ for $0\leq k\leq8$ occurs. Exact degree-two branching and multiplication in the pure-spinor coordinate ring provide a finite occurrence certificate without expanding the full space. See [so8-fermion-branch.md](../work/so8-fermion-branch.md). These bounds concern SO(8)-invariant seeds, not all SU(3) gauge singlets.

## Further trial

The finite radial obstruction motivates a family retaining all Yukawa powers:

$$
\Psi_{\omega,t}(X)=e^{-\omega|X|^2/2}e^{-tB(X)}s_3.
$$

It is a normalizable physical vector of exact type $(8,8,8,0)$. The [finite-matrix functional](../work/yukawa-dressed-trial.md) evaluates its norm, kinetic form and Yukawa expectation using matrices of sizes 128 and 64, without storing the $2^{64}$-dimensional fermion vector. It includes the correct overlap branch, a positive first-derivative kinetic expression, and analytic optimization of the Gaussian width. A homogeneous invariant amplitude depending on $V_4/|X|^2$ extends the spatial shape without changing the exact type.

The focused statistical evaluation and its limitations are recorded separately in [yukawa-dressing-search.md](../work/yukawa-dressing-search.md). It is exploratory quadrature, not a certified variational energy or an eigenvalue proof. The exact finite-matrix formula remains available for controlled integration or further trial design.

The pure Gaussian amplitude gives numerical energy about $44.2$. A shape candidate initially estimated near $41.2$ was then evaluated at fixed parameters using 4096 new samples, giving $42.3585$ with bootstrap standard deviation $0.2808$ and effective sample size about 761. This remains above the explicit threshold upper certificate $41.6855$. Neither a statistically favorable scan point nor an upper bound on the threshold would prove binding. All 7424 sampled records, including weak-overlap and control-variate results, are retained; no computation remains running.

## Global identity and exact ansatz

For an actual positive BFSS eigenvector with finite separate kinetic, quartic and absolute Yukawa expectations, positivity at every real auxiliary coupling gives

$$
\langle V_4\rangle>E/9,\qquad \langle T\rangle>4E/9.
$$

The decisive identity is $h_{-2}=9V_4-H+i[H,D]$. Equality would force the wavefunction onto the zero set of a matrix-polynomial determinant that is nonzero at the origin, hence onto a set of measure zero. The finite-expectation hypothesis is not proved automatic. These lower shares give no upper energy bound.

The exact boundary Ward identity cancels across a matched interface. The negative energy derivative of the Dirichlet-to-Neumann form also gives no absence theorem: its interior poles reset the sign. See [global-matching-identity.md](../work/global-matching-identity.md).

A separate [polynomial-exponential obstruction](../work/polynomial-exponential-state.md) rules out an exact normalizable eigenfunction $P(X)e^{-W(X)}$ with vector polynomial $P$ and scalar complex polynomial $W$. Leading degree, harmonicity of a polynomial with null gradient, and integrability give the contradiction. It does not exclude general eigenfunctions or the matrix-exponential trial above.

## Continuation

The paired classical ansatz and the complete two-channel radial quantum family are now analytically exhausted. The new finite-matrix Yukawa family gives a concrete route beyond that truncation, but still needs a verified subthreshold margin. Its ordinary low-label threshold is positive but lacks a useful computable lower bound. The full unpaired classical minimization and quantum corrections near reducible escape remain separate possibilities.

At $N\geq5$, every known joint symmetry sector continues to admit the full continuum. The universal assertion still requires exact embedded eigenstates or an actual absence argument. The new global identities and restricted ansatz exclusions do not settle this issue. The task remains active; [STATUS.md](../STATUS.md) records the current evidence and next direction.
