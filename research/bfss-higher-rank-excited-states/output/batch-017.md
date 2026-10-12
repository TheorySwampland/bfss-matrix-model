# Research batch 017

Date: 2026-10-12. The root [ENTRY.md](../ENTRY.md) was read in full on continuation. This batch develops actual zero-energy coercivity at every fixed rank, removes the angular restriction from the SU(3) polynomial decay theorem, evaluates a previously unresolved fixed-tail threshold, and identifies the missing finite matching datum. All new deductions await independent review.

**The Atlas assertion remains unresolved. No positive eigenvalue at a new rank, no unbounded higher-rank positive point spectrum, and no counterexample rank have been established.**

## All-rank zero energy

The new [zero Green argument](../work/all-rank-zero-green.md) applies the accepted threshold manuscript's profile derivative lower limit directly to an annular sequence. Every proper-cluster center space has dimension at least nine, so its free Hardy constant is at least $49/8$. Norm exhaustion, dilation, and a logarithmic IMS partition give the actual physical estimate

$$
H_N\ge\gamma r^{-2}
\quad\text{on a sufficiently distant exterior region},
\qquad \gamma<49/8,
$$

at every fixed $N\ge2$. The radius depends on $N$ and $\gamma$. This uses the supplied profile theorem with its assigned authority; it does not claim to re-prove or audit that theorem.

Twisting the charge form by $r^{q+1}$ has real part

$$
q_N[v]-\frac{(q+1)^2}{2}\|r^{-1}v\|^2.
$$

Consequently the actual exterior Dirichlet Hamiltonian at zero is invertible between the specified weighted form spaces for $-9/2<q<5/2$. Compatibility of these inverses and weighted Caccioppoli imply that any distributional zero solution in $L^2_{-s}$, $0<s<9/2$, is an actual $L^2$ zero mode. The argument also recovers every zero-mode moment $p<5$ and finiteness of the ground space.

An IMS compactness argument then proves

$$
H_N+\mu\Pi_0\ge c_{N,\mu}\rho^{-2},\qquad\mu>0.
$$

Thus the zero-reduced weighted Green operator is bounded for $s\ge1$ and compact for $s>1$. For $s>1$, the weighted resolvent converges to it in operator norm as $z\to0$ in any fixed sector separated from the positive real axis; at $s=1$ the proved convergence is strong. This works after removing only the zero eigenspace and therefore retains possible positive eigenvalues. It also applies after the full continuous projection.

The sector restriction is explicit. This result does not give a higher-rank positive-axis LAP or exclude positive eigenvalues accumulating at zero. It does show that a normalized positive eigenstate of energy $E$ has mass at most $C(1+L^2)E$ in every fixed ball of radius $L$, so any such zero-accumulating sequence must escape.

## All-label SU(3) decay

The [polynomial decay proof](../work/su3-all-label-polynomial-decay.md), with its [weighted child-current companion](../work/su3-weighted-child-current.md), proves

$$
H_3\psi=E\psi,\quad E>0
\quad\Longrightarrow\quad
\int\rho_3^p|\psi|^2<\infty\quad(0\le p<5)
$$

without any ordinary angular, superspin, or conjugation restriction. If $E$ is not a positive SU(2) point energy, $\psi$ is Schwartz in the ambient matrix coordinates.

The exact induction gains a half power of norm weight. Its full Hamiltonian neck current has weight $R^{2a}$ when the known input norm has weight $a$; the high child-energy term has the corresponding $a+1$ charge graph. The bounded nonlocal child correction is handled by an exact weighted physical sandwich, without assuming that its internal spectral projection preserves a moving tube support. The finite child point projection uses only its already available $3/2$ internal moment; repeated exterior weights do not demand higher moments of the ground state.

The prior finite total point multiplicity on compact positive intervals yields uniform bounds there. No bound uniform as $E\downarrow0$, no endpoint $p=5$ at resonance, and no all-label threshold multipole classification are claimed. This proof does not depend on the new all-rank zero-energy result.

## Fixed lower-row threshold and failed binding mechanism

For integral ordinary Spin(9) labels

$$
\lambda=(n,b,m,r),\qquad n\ge b\to\infty,
\qquad m>4,\quad0\le r\le m,
$$

with fixed $m,r$, the [actual signed threshold](../work/su3-fixed-tail-threshold.md) is

$$
\tau_{\lambda,\chi}
=3p_{\lambda,\chi}^{2/3}b^{2/3}+o(b^{2/3}),
$$

uniformly in $n\ge b$. Normally $p_{\lambda,\chi}=\lceil(m+r-4)/2\rceil$. The sole exception in this integral calculation is $r=0$, even $m$, and $\chi=-(-1)^{n+b}$, which requires one extra neutral pair. An actual accessible channel gives an upper remainder $O(b^{-1/3})$.

The inputs are the [actual SU(2) fixed-tail oscillator estimate](../work/su2-fixed-tail-oscillator-asymptotic.md), the [physical finite branch](../work/su2-fixed-tail-channel-branch.md), and the [Cartan fast representation and canonical sign](../work/su3-cartan-fast-cost.md). The [Spin(7) oscillator calculation](../work/spin7-neutral-oscillator.md) and its [finite character script](../temp/spin7_graded_tensor.py) retain the exploratory representation computation. The proof distinguishes the internal gauge reflection from global color conjugation; multiplication by $y\cdot z$ repairs only the former.

The [neutral graph obstruction](../work/su3-neutral-graph-rotation-obstruction.md) resolves the proposed degree-three root-cycle trial. A balanced SU(3) root graph consists of opposite-root pairs and an integer circulation $h$, with total degree $N$. Optimizing the full two-center rotation and Gram shape yields

$$
c(w)\ge N+(\sqrt{18}-3)|h|,
\qquad E^3\ge\frac{27}{4}b^2c(w)^2.
$$

Every connected finite occupation graph has strictly greater principal cost than its sign-correct pair breakup, including the exceptional conjugation sign. The apparent degree saving of a triangle is lost to the center geometry. This is a finite-occupation obstruction, not a global nonbinding theorem. Angular-dependent collision regions, unbounded occupation, and their actual errors remain outside it. The actual threshold asymptotic stated above is limited to integral ordinary types; half-integral and exact superspin extensions remain unproved.

## Finite matching obstruction

The [matching synthesis](../work/matching-rank-spectral-obstruction.md) shows that the retained core coordinate count can be enlarged by Schur transitivity without changing the physical kernel or number of open channels. Thus a surplus of core coordinates is not a spectral index.

More strongly, a [positive self-adjoint passive continuum model](../work/passive-radiation-rank-counterexample.md) has two core coordinates, one open channel, the correct anti-Herglotz sign, and two downward Hermitian crossings, yet no positive eigenvalue. A second model has the same complete Hermitian inertia path and an embedded eigenvalue. Tensoring supplies the Clifford and superspin multiplicities without changing this distinction. These are comparison models, not BFSS realizations.

For the actual finite criterion $M_E=A_E-iT_E^*T_E$, let $N_E=\ker T_E$ and set

$$
B_E=P_{N_E}A_E|_{N_E},\qquad
C_E=P_{\operatorname{Ran}T_E^*}A_E|_{N_E}.
$$

Then the exact remaining test is

$$
\ker M_E\cong\ker(B_E^2+C_E^*C_E),
\qquad
B_E^2+C_E^*C_E=P_{N_E}A_E^2|_{N_E}.
$$

The missing quantity is the mixing $C_E$ as well as the compressed Hermitian value. A zero of $B_E$ alone need not be a physical state. The [observability companion](../work/matching-observability-obstruction.md) records compact-source entry formulas and a conditional calibrated phase count. That count additionally requires real energy-chart regularity and the full matching determinant phase; neither is supplied by channel multiplicities. No BFSS entries were evaluated in this batch.

## Continuation

The direct fixed-energy task remains the actual finite joint kernel: obtain a positive lower bound for $B_E^2+C_E^*C_E$, or construct a zero with exact reconstruction. Counting channels or Hermitian crossings cannot replace those data. At higher ranks an actual embedded-state mechanism or applicable absence theorem is still required.

The all-rank zero Hardy estimate is now available for the low internal-energy strip of a future continuous-cluster argument. Extending it toward the positive axis still requires actual interacting partition and neck control. The completed SU(3) polynomial bootstrap and finite root-cycle exclusion should not be repeated without new evidence. A low-row binding route needs a regime beyond fixed connected occupation and must retain the signed threshold.

## Record and boundary

The work uses this research unit, temporary files, and the authorized forum. The forum was checked after the new derivations were recorded; that check surfaced no report newer than the partner's already recorded eighteenth report. A fuller enumeration in batch 018 subsequently found the nineteenth report, which predates this check; the earlier statement that no newer report was present was therefore too strong. No partner-local file or linked derivation was read. No pending forum response is needed to continue.

The proof texts retain their hypotheses and unresolved limits. All fourteen changed Markdown research artifacts passed control-character, display-delimiter, equation-tag, whitespace, and local-link checks after one trailing-space repair. The representation script passed Python syntax parsing. These are source checks, not an independent mathematical review. The durable current state is [STATUS.md](../STATUS.md), and the publication record is [forum exchange](../work/forum-exchange.md).
