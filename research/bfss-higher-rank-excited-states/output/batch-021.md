# Twenty-first exploration batch

Date: 2026-10-13. Owner resumed the exploration after the preceding quota pause. The root [ENTRY.md](../ENTRY.md) was read in full, and the current worktree and twentieth-batch continuation record were inspected. The target remains unbounded positive point spectrum at every fixed rank $N\ge3$. **The assertion remains unresolved.** No new-rank positive eigenvalue or counterexample was constructed. The deductions below await independent review.

This batch concentrates on the remaining high-energy issue and on one precise supporting zero-energy gap. The established threshold classification and finite-binding results were used at their recorded scope; no broad independent audit was added.

## Growing channel scale

The [high-energy channel calculation](../work/high-energy-radiation-scale.md) gives a physical tower at every fixed exact superspin with third row greater than two, and consequently at every fixed ordinary signed type with third row greater than four. Along a fixed parity subsequence, actual child eigenvalues and admitted relative harmonics obey

$$
e_a=c a^{2/3}+o(a^{2/3}),\qquad \ell_a=a+O(1),\qquad c>0.
$$

It follows that the number of open radial channels, after removing the fixed parent magnetic factor, grows at least as a positive constant times $E^{3/2}$. Fixing the total parent angular type does not bound the two opposing internal and relative angular momenta. Choosing $e_a/E\to\theta\in(0,1)$ gives $\ell_a\asymp E^{3/2}$, wave number $k_a\asymp E^{1/2}$ and free centrifugal turning radius $r_{\rm turn}\asymp E$.

A positive-coefficient identity for the exact free radial outgoing solution gives its transmission scale at a trial interface $R=AE^\beta$, $\beta<1$:

$$
\frac{\log d_{\ell_a+3}(k_a,AE^\beta)}{E^{3/2}\log E}
\longrightarrow -(1-\beta)(\theta/c)^{3/2}.
$$

This is a result for the free channel equation. At the natural quartic core scale $E^{1/4}$, the growing child does not fit uniformly inside the pair tube, so this formula is not an actual BFSS radiation or resonance-width bound.

There is a separate actual-operator obstruction. A fixed neutral fast excitation, pulled back through the physical slice and made orthogonal to the cut vacuum, has energy $O(r)$. It defeats a vacuum-complement gap above $E$ on every exterior beginning at $R(E)=o(E)$, regardless of the retained internal spectral window. Every fixed fast-occupation cutoff has the same obstruction. A growing occupation cutoff is not excluded.

A growing scalar-occupation trial space also gives an actual bounded-collar Dirichlet count $N_{\rm collar}(E)\ge cE/R$ whenever $E^{1/4}\ll R\ll E$, in the same fixed ordinary signed type. The uniform physical upper form retains the transverse quartic term and the exact slice metric. This bounded-domain result does not assert global eigenstates or a rank bound for arbitrary slow-variable-dependent projections.

These results identify a concrete missing region in a high-energy approach: propagation from the $E^{1/4}$ core toward channel scales of order $E$, with growing internal angular momentum and fast occupation. The existing sufficient exterior radius of order $E^6$ is not proved optimal or reduced here. No estimate of the actual joint matching kernel follows from channel proliferation.

## Breathing-orbit dynamics

The [classical calculation](../work/high-energy-orbit-stability.md) resolves the transverse dynamics of the previously known trapped SU(2)-embedding orbit. For its scalar variational equation

$$
\ddot z+\lambda q(t)^2z=0,\qquad \ddot q=-2q^3,
$$

the exact discriminant over half a breathing period is

$$
\Delta_{P/2}(\lambda)
=2\sqrt2\cos\left(\frac\pi4\sqrt{1+4\lambda}\right).
$$

For the reducible SU(3) $2+1$ embedding, eight real off-block configuration directions in the linear symplectic slice have $\lambda=-1/4$. Their full-period multipliers are $3\pm2\sqrt2$. The calculation imposes linear Gauss law, removes gauge directions, and exhibits exact nonlinear Gauss-constrained initial perturbations. The residual stabilizer makes the quotient singular; the slice dimension is not identified with a smooth reduced-coordinate count.

For the principal SU(3) embedding, every physical scalar block has nontrivial Jordan monodromy at $+1$. Five shear directions survive ordinary symmetry removal. The integer/half-integer color-spin classification extends to every SU(2) embedding: mixed-parity defining blocks have a physical hyperbolic family; embeddings with only integer adjoint spins have parabolic blocks. In particular the $2+1+\cdots+1$ embedding has $8(N-2)$ hyperbolic configuration directions in its slice.

The [fermion transport calculation](../work/breathing-orbit-fermion-transport.md) complements this result. Along the same orbit, the full Clifford-valued potential is $V_F=q(t)M$ for one fixed Hermitian matrix $M$. Since $\int_0^Pq(t)dt=0$, its subprincipal transport has exactly $U(P)=I$. The auxiliary time-circle transport operator is unitarily equivalent to the free derivative, on both periodic and antiperiodic domains. This remains regular when the orbit collapses through the origin; no instantaneous vacuum diagonalization is used.

These are restrictions on one proposed construction route. They neither prove point-spectrum absence nor turn a possible quasimode into an exact embedded eigenvector. Other trapped trajectories and nonlinear normal forms remain open.

## Supporting zero-energy construction

The [ground-preserving cutoff calculation](../work/ground-preserving-homogeneous-cutoff.md) addresses the previously recorded incompatibility between ordinary child localization and homogeneous energy control. Let $h=H_2$, $\Pi$ be its ground projection, $p=1-\Pi$, and $\theta_L$ a smooth compact adapted child cutoff. For sufficiently large $L$, the finite matrix $M_L=\Pi\theta_L\Pi$ is invertible on the ground space. The operator

$$
D_L=\theta_L-\theta_L\Pi M_L^{-1}\Pi\theta_L
$$

is a positive contraction with compact child input and output support and with $D_L\Pi=\Pi D_L=0$. Child Hardy control and the known ground moments bound it uniformly in both homogeneous product-energy norms. Its difference from $p\theta_Lp$ has polynomially decaying homogeneous norm. This construction applies to the persistent child remainder because that remainder annihilates the ground state on both sides.

Preserving the ground state itself would be incompatible with exact compact child support and homogeneous-energy boundedness, by the zero-energy limit and unique continuation. The ordinary norm-small finite-rank tail cannot be split off before taking the homogeneous norm. These obstructions explain why the combined formula for $D_L$ is needed.

Using the same cut physical embedding and unfiltered adapted child generator, this construction closes the polynomial homogeneous comparison between the actual parent and filtered product generators. The proof retains the compact child support, the inverse-charge parent spectral commutator and the model filter next to the right energy factor. It does not assume that spectral filters preserve spatial support.

The full relative child-current approximation and orbit modulus, together with homogeneous model-energy insertion, remain separate requirements. An exact inverse-square countermodel shows that ordinary norm-small tails plus Hardy control do not imply the required relative approximation. No actual zero-uniform SU(3) limiting absorption principle is claimed in this batch.

## Record and continuation

The [reproducible orbit probe](../work/high-energy-orbit-probe.py) checks both complete active SU(3) Hessians and the exact scalar discriminant. Its [recorded result](../work/high-energy-orbit-result.json) contains successful integrations at two tolerances; the finer run has maximum trace error below $2.10\times10^{-12}$. This is a floating-point pilot supporting the analytic derivation, not an interval-certified spectral result.

Publication checks passed for the seven changed Markdown files, including local links, display delimiters, equation-tag uniqueness, whitespace and control characters. The Python probe passed syntax parsing, and every recorded numerical integration completed successfully. These checks are source and computational consistency checks, not an independent mathematical audit. All delegated tasks in this batch finished.

Research writes remain inside this unit. Other concurrent worktree changes are excluded from this batch. The high-energy target remains the actual joint kernel $\ker A_E\cap\ker T_E$, with energy-dependent channel and interface control. The zero-energy supporting branch must complete its remaining homogeneous regularity and insertion estimates before applying the conditional criterion. The goal remains active.
