# Cutoff rank review

This independent audit read [cutoff-rank-comparison.md](cutoff-rank-comparison.md) in full, under the repository instruction, [entry](../ENTRY.md), and [complete problem](../input/problem.md). Its displayed mathematical conclusions pass. Separate delegated audits independently checked the reference-entropy limit and the Gram/restriction calculation. The result does not establish the rank limit for the interacting cutoff $Q_N\le KN^2$ required by the Galerkin route.

## Positive reference trace

The traceless adjoint has $N-1$ Cartan eigenvalues and the root pairs $e^{\pm i(\theta_i-\theta_j)}$. Consequently its Molien integral has precisely the prefactor

\[
\frac{2^{8(N-1)}}{N!(1-q)^{9(N-1)}}
\]

and ordered-pair kernel displayed in equation (5). The fermion character is nonnegative pointwise; the scalar-invariant integrand gives the same normalized $SU(N)$ and $U(N)$ integrals. No trace mode has inadvertently been restored.

The full-sequence variational limit in (6) is justified. Both singularities are negative logarithmic singularities, and $K_{q,A}=\max(K_q,-A)$ is continuous after extending it at those points. Compactness and comparison with every fixed truncation prove the decreasing-maxima identity in (7), including attainment of the limiting maximum. Jensen's lower bound costs only $O(N)$ relative entropy for each fixed smooth positive density.

The density approximation handles both singularities correctly. Double Poisson smoothing has parameter $r^2$, and

\[
\log|1\pm ae^{i\delta}|
\ge\log|1\pm e^{i\delta}|+\tfrac12\log a
\]

gives an integrable common bound on the negative parts as $a\uparrow1$. Finite energy forces the two negative parts to be separately integrable, because the other terms are bounded above. This licenses dominated convergence without overlooking the antipodal singularity. No uniform passage $q\uparrow1$ is claimed or proved.

At $q=0$, the density $1+\cos\theta$ gives $7/4$. For the upper bound, the normalized fermion character is bounded by $e^{-2(N^2-X)}$, where $X=|\operatorname{Tr}U|^2$. The Schur--Weyl inequality $\mathbb E X^j\le j!$ holds for every integer $j$, not merely stable degrees. With $a=1-N^{-2}$ this gives exactly $eN^2e^{-N^2}$. Thus the finite limit and bounds

\[
C_9\le s_F\le8\log2-1
\]

are established. Pointwise positivity of the fermion character also validates (12). Its bosonic binomial factor has logarithm $o(N^2)$ for every $L_N=o(N^2)$, proving the reference occupation-count limit (13). This remains an entropy statement, not an interacting pressure limit at all such cutoffs.

The subsequent explicit witness (8a)–(8b) strengthens the original $7/4$ lower bound to $C_9=13149642707/3273098400$. Its Fourier coefficients follow directly from the binomial identity, and the kernel coefficients are $7/k$ for odd $k$ and $-9/k$ for even $k$. An independent exact-rational calculation reproduced the nine-mode sum. Nonnegativity, normalization, finite energy, and applicability of the existing Poisson approximation all check. This verifies a chosen witness and makes no maximizer claim. The exact-label multi-block corollary was also independently checked, including the integer optimization and order of limits.

## Actual small-window Hamiltonian

The normal-ordering constants in (14)--(15) check. Each ordered unequal spatial pair has coefficient $1/(16N)$ after writing $x=z/\sqrt{2N}$. The two single contractions contribute $2N$ times the corresponding color delta, while the double contraction contributes $2Nd$. Summing the 72 ordered pairs gives

\[
V=9d+2\sum_A:z_A^2:+V_{4,\mathrm{normal}}.
\]

Together with the oscillator expansion of $T+M$, this gives the stated coefficients $(9+m^2)/2$ of $Q_N$, $(7+m^2)/4$ of $B+B^\dagger$, and the scalar $d(45+9m^2)/4$.

The dimension-independent Fock estimate (16) is legitimate. The collective $s$-fold annihilation map on occupation $n$ has norm $\sqrt{n!/(n-s)!}$, and the adjoint creation map has the corresponding factorial norm. The intervening tensor map is bounded by its Hilbert--Schmidt norm. No factor proportional to the number of oscillator modes is introduced.

For the quartic color tensor,

\[
\sum_{abde}\left|\sum_c f^{abc}f^{dec}\right|^2=(2N)^2d.
\]

The coefficient $1/(16N)$, 72 spatial pairs, and 16 creation/annihilation assignments therefore give the stated $144\sqrt d(L+4)^2$ bound. The pair tensor has norm $\sqrt{9d}=3\sqrt d$. Finally, $\sum_A B_A^2\le240Nd$ gives raising/lowering Yukawa norms at most $\sqrt{120d}\sqrt{L+1}$ and $\sqrt{120d}\sqrt L$. These checks establish

\[
\|P_LHP_L-dc_mP_L\|\le C_mN(L+4)^2,
\qquad c_m=(45+9m^2)/4.
\]

Hermite vectors and their singlet projections belong to the operator domain by Gaussian decay and invariant cutoff approximation. The estimates hold before singlet restriction and retain the complete fermion space. Bounding every compressed eigenvalue by this norm gives (20), with the correct sign of the scalar pressure term.

For $L_N=o(\sqrt N)$, the normalized error tends to zero, uniformly on compact inverse-temperature intervals. Combining it with (13) proves the actual BFSS small-window pressure limit (2). The full pressure's Gaussian-frequency-two subspace has the same fermion multiplicity $M_N$ and scalar energy $d(27/4+9m^2/8)$. The two constants differ by $9/2+9m^2/8$, proving the positive pressure gap (3) without assuming a full-pressure rank limit.

## Gram and restriction scope

The radial trace Gram identity (21) follows from $[S,S^\dagger]=4Q+2d$. Its Riemann-sum limit is (22), and relative norm convergence to one requires $k=o(N)$. It obstructs a uniform subexponential comparison with that fixed-degree planar trace normalization on the extensive window. It is not a state-count or pressure lower bound.

The [Corley--Jevicki--Ramgoolam Gaussian identities](https://arxiv.org/abs/hep-th/0111222) give the Schur norm with the physical factor $M^{-k}$, so (24) has the correct rank normalization. The matching witness is symmetric and nonzero for even $r$. Bounded individual-variable degree gives Schur support $\nu_1\le r$ by dominance triangularity. The content bound and the increasing, concave function $\phi$ therefore prove (27).

Removing the scalar coordinate does not invalidate that estimate. Gaussian factorization makes $A_M^*$ isometric, and the commuting diagram implies the exact identity

\[
\|R_{\mathrm{sl}}^*P\|=\|R_U^*A_n^*P\|.
\]

Translation invariance identifies the embedded polynomial with the same matching polynomial. Cauchy--Schwarz then proves (28) for every lift, rather than for a particular choice. Homogeneous restriction is surjective through trace generators. The independent radial direction gives the large-singular-value bound, and both witnesses occur at the same even degree $k=rh$. The constants $A_f$, $B_{f,\rho}$ and the two-cutoff condition $\rho<2Kf$ all check, proving (32).

These exceptional directions rule out a uniform near-isometry or uniformly subexponential lifting bound of the stated kind. They do not prove an extensive pressure error or forbid a comparison restricted to thermally relevant states. Orthogonal species and fermion multidegrees justify the stated limitation on repairing these witnesses by adding other input sectors.

## Scope clarification

The displayed pressure-gap theorem proves failure of windows $L_N=o(\sqrt N)$. It does not prove failure of every $L_N=o(N^2)$ window; the latter range is covered only by the reference entropy statement. The main note's conclusion now states that distinction explicitly and limits the requirement to address occupation of order $N^2$ to completing the existing uniform Galerkin route. This scope clarification changes no displayed formula. A final independent check found no further overreach and confirmed the $q=0$ and $L=0$ reference endpoints.

The exact reference limit, small-window pressure limit, and conditioning obstructions leave the fixed-$K$ interacting rank comparison, pressure differentiability, and thermal mass removal unresolved.
