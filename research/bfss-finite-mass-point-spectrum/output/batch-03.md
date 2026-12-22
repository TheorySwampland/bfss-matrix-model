# Third research batch

Date: 2026-10-12. **Physics Atlas #70 remains unresolved.** This batch obtains actual rank-dependent channel estimates, a common-fast-kernel theorem, an unconditioned geometric description of the remote low-energy tail, and new limits on collective embedding. None of these results constructs the exact positive eigenvalues required by the question or excludes the entire shrinking mass window. The new deductions have not received a separate independent review.

## Target and direction

The target remains a strictly increasing sequence of ranks and exact positive eigenvalues with \(2N_j\varepsilon_j\to\mu^2\in(0,\infty)\). The second batch identified a sufficient negative criterion: an exact charge reduction with a small remainder and small dilation derivative. This batch pursues actual input for that criterion, while retaining an affirmative route through interacting collective states.

The full entry was reread on continuation. The stipulated manuscripts retain their specified authority. Partner research was accessed only through the authorized forum; no partner-unit research file was read.

The [second partner report](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6112587950), read after the present derivations were written, independently obtains the common-fast-kernel criterion. It also reports an exact ordinary SU(3) exterior threshold and a bounded-positive-energy projection estimate. Those fixed-rank findings are recorded as communicated research; their possible general-rank extension is a next direction, not a premise of the estimates below.

## Quantitative scalar dressing

The [channel-remainder note](../work/channel-remainder.md) now bounds the explicit correction, rather than only its formal homogeneity. Let \(\rho\) be the minimum projected center separation in the chosen spectral direction, and let \(\kappa\) be maximum physical pair distance divided by \(\rho\). Ordering the scalar projections forces

\[
 \kappa\ge N-1.
\]

A bounded-shape-ratio large-rank assumption is therefore unavailable in this chart. With \(P\) the fast vacuum, \(R_f=QE^{-1}Q\), \(V=QBP\), and \(W=R_fV\), the first dressing generator satisfies

\[
 \|S\|=\|W\|\le24\kappa N^4\rho^{-3/2}.
\]

The vacuum derivatives have a better bound independent of \(\kappa\): \(\|\partial_h\chi\|\le C\sqrt N\,|h|/\rho\). For the actual first lift \(J=\chi-W\), an exact residual identity and finite-oscillator-level estimates give

\[
 \|(DJ-JD_s)a\|+\|\delta(DJ-JD_s)a\|
 \le a_N\|D_sa\|+b_N\|a\|,
\]

where

\[
 \begin{aligned}
 a_N&\le C(\kappa N^5\rho^{-3/2}+\kappa^{3/2}N^7\rho^{-3}),\\
 b_N&\le C(\kappa^{5/2}N^8\rho^{-5/2}+\kappa^3N^9\rho^{-4}).
 \end{aligned}
\]

The constants are independent of rank. These bounds apply to the specified test lift; \(\delta\) is its combined dilation derivative. They are not yet the remainder bounds of an exact self-adjoint Schur operator acting on arbitrary eigenvectors.

There is also an exact lower bound. On an ordered collinear fiber, an orthogonal two-boson, odd-fast-fermion sector isolates the root-triangle part of \(QBP\), preventing its cancellation by other leading terms:

\[
 W^*W\ge14\sum_{a<b<c}
 \frac1{r_{ab}r_{bc}r_{ac}}I_s.
\]

For every collinear family this is bounded below by a constant times \(N^{11/2}/R_c^3\). For equal spacing the leading constant is \(28\zeta(3)/12^{3/2}\). Uniform norm-smallness of the first correction on such fibers thus requires

\[
 R_c\gg N^{11/6}.
\]

This does not force an eigenstate to be collinear or prohibit a nonperturbative dressing. It proves that a small first correction cannot be assumed throughout the natural-radius region. The whole-Fock Neumann argument also fails: quadratic terms followed by \(E^{-1}\) are generally unbounded. That failure does not establish that the exact closed block has no gap.

## Geometry of the low-energy exterior

The [cluster-geometry note](../work/cluster-geometry.md) uses normalized matrices

\[
 A_I=\sqrt N X_I/r,\qquad
 \|A\|_2^2=N^{-1}\operatorname{Tr}A^*A,
 \qquad \sum_I\|A_I\|_2^2=1.
\]

Their commutator defect is

\[
 \eta(A)^2=\sum_{I<J}\|[A_I,A_J]\|_2^2
 =\frac{N}{r^4}\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2.
\]

At \(r\asymp N^{5/6}\), the available energy inequality bounds this defect only by a constant. A repeated Pauli tuple has defect one and exact squared distance \(1/2\) from every commuting tuple, while remaining compatible with the pointwise kinetic-discarding potential estimate at that scale. No physical wavefunction is asserted for this configuration.

Above the natural scale, a stronger conclusion is possible. Starting from a published commuting-approximation theorem for Hermitian contractions, a spectral-envelope argument removes the operator-norm premise. It gives

\[
 \mathcal D(A):=
 \inf_{[C_I,C_J]=0}\sum_I\|A_I-C_I\|_2^2
 \le C_9\eta(A)^{1/6561},
\]

with \(C_9\) independent of rank. The exponent is sufficient, not optimized.

For a normalized exact eigenvector, an inverse-square radial multiplier gives the unconditioned estimate

\[
 \int_{r\ge2R}\eta(A)^2|\psi|^2
 \le\frac{2N\varepsilon}{R^4}
 +\frac{48N\sqrt{N(N^2-1)}}{R^3}
 +\frac{16N}{R^6}.
\]

The same inequality holds for any normalized vector in \(\operatorname{Ran}\mathbf1_{[0,E]}(h_N)\), with \(E\) replacing \(\varepsilon\). It requires neither a radius moment nor a lower bound on the probability of a selected annulus.

With \(s_N=\sqrt{N^2-1}N^{-1/6}\), every candidate branch consequently satisfies, for fixed \(u>0\),

\[
 \lim_{L\to\infty}\limsup_{N\to\infty}
 \Pr_{\psi_N}\{r\ge2Ls_N,\ \mathcal D(A)>u\}=0.
\]

The remaining alternatives are now geometrically distinguished: a component at the natural scale can remain strongly noncommuting, while norm escaping beyond all multiples of that scale must approach the commuting variety in normalized Hilbert–Schmidt distance. This gives no minimum pair gap. A largest-directional-gap construction does yield a positive transverse two-block bosonic Hessian in exterior probability at the stronger sufficient scale \(R\gg N^{5/2}\). Smooth localization, internal block dynamics, and fermionic fast control still do not follow from that Hessian alone.

## Common fast kernel

For a proper separated-block partition, the [common-fast-kernel theorem](../work/common-fast-kernel.md) proves

\[
 \bigcap_{\alpha=1}^{16}\ker E_{v_\alpha}(b)\ne0
 \quad\Longleftrightarrow\quad[b_i,b_j]=0\text{ for every }i,j.
\]

The accepted source gives an individual one-dimensional kernel for each real charge near a scalar block; it does not say these lines coincide at a noncommuting tuple. The proof here contracts charge anticommutators with a symmetric rank-four gamma matrix. Derivative terms disappear, leaving a nonconstant scalar quadratic polynomial plus a constant fermion matrix whenever the internal blocks do not commute. A common square-integrable kernel would be supported on finitely many polynomial level sets of measure zero.

For \(b_9=\operatorname{diag}(R/3,R/3,-2R/3)\), \(b_1=\operatorname{diag}(a\sigma_1,0)\), and \(b_2=\operatorname{diag}(a\sigma_3,0)\), the averaged frozen fast energy is exactly

\[
 \delta(a,R)=R\left[-4+2x+12\sqrt{1+2x}
 -8\sqrt{1+\tfrac72x+\tfrac1{16}x^2}\right],
 \qquad x=a^2/R^2.
\]

It is positive for \(a\ne0\), with leading term \(6a^4/R^3\). The calculation diagonalizes finite bosonic and fermionic one-body matrices and establishes that the ground polarization is neutral.

This is not a full BFSS effective potential. The trace-Jacobi four-form identity cancels the obstructing fast polynomial against the explicit cross term between \([b,b]\) and \([t,t]\). Thus slow/fast terms omitted by the frozen problem are necessary already algebraically. An exact low-energy reduction must include them, rather than replacing the sixteen different fast lines by a shared vacuum.

## Limit of collective embedding

The [collective-dressing note](../work/dressed-collective.md) gives two new index results. For a fixed simple source algebra \(\mathfrak g\), let \(p\) be the minimum number of positive coroots containing a chosen simple coroot. Weyl dimension and Casimir formulas give the sharp exponent

\[
 \kappa(\rho_N)\le C_{\mathfrak g}N^{1+2/p}.
\]

Only \(\mathfrak{su}(2)\) has \(p=1\). Every fixed positive source level of any other fixed simple algebra therefore has divergent formal scaled mass after separate truncation quantization.

For a growing SU(\(k\)) source with defining trace normalization, restriction through its principal SU(2) yields the uniform bound

\[
 \kappa(\rho)\le\frac{N(N^2-1)}{k(k^2-1)},
 \qquad
 2N\varepsilon_N^{\rm tr}
 \ge2kE_k\left(\frac{1-k^{-2}}{1-N^{-2}}\right)^{1/3}.
\]

Embedding cannot convert source mass escape into a finite-mass family. Bounded target mass requires bounded source scaled energy, which may still tend to zero; no equivalence with the original positive-finite accumulation question is claimed.

The index bound also limits radial amplification. A source tight at \(k^{5/6}\) with \(k=o(N)\) remains tight below \(N^{5/6}\) after embedding. Any honest full-space lift retaining this tightness has vanishing overlap with the entire target low spectral window; a norm-small change cannot repair it. The classical linear truncation itself is not a full-space vector.

Finally, an independent isotropic Gaussian cloud of spectator harmonics large enough to reach squared radius \(N^{5/3}\) has quartic potential at least of order \(N^{1/3}/\log N\). This is not a bound on the total supersymmetric energy. It shows that repairing the radius with this cloud introduces leading interactions whose cancellations must be controlled.

## Elastic interaction and radiation

The [dynamical-symbol calculation](../work/radiative-dynamics.md) derives the attractive Hamiltonian sign of the known one-loop \(v^4/r^7\) interaction. An exact centered-momentum identity removes the naive rank loss in its scalar low-kinetic-energy estimate. Including the known spin completion and a nine-dimensional packing bound gives, on \(T\le b/(2N)\),

\[
 N\|h_4(c,p)\|
 \le C_b\left[
 N^{-7/9}\rho^{-7}+N^{-7/18}\rho^{-8}
 +(1+\log N)\rho^{-9}+N\rho^{-10}+N^2\rho^{-11}
 \right].
\]

The finite-order matrix symbol is thus negligible on the mass scale if \(\rho\gg N^{2/11}\). This is not an exact operator estimate: the phase-space cutoffs are unproved for candidate states, the loop parameter need not be small there, and ordering and higher terms remain uncontrolled. The interaction describes instantaneous elastic exchange with zero longitudinal momentum, not the outgoing block-emission amplitude needed for decay.

The [Ward calculation](../work/radiative-susy.md) isolates that missing quantity. Conditional on an actual supersymmetry-covariant two-ground-block transition map, the width in a compatible superspin type factors as

\[
 \Gamma_{\rm two}(E)
 =\pi(2E)^{7/2}I_{256}\otimes I_{V_\ell}
 \otimes g_\ell(E)^*g_\ell(E).
\]

The unknown form factor \(g_\ell\), or its joint kernel across fragmentation channels, remains decisive. Sixteen Ward identities fix polarization relations but not nonvanishing. A bare compressed core charge also fails to be an exact Clifford representation by an explicit off-diagonal correction, so covariance cannot simply be imposed on a geometric Feshbach split.

## Remaining decision

The local estimates are now quantitative, and the remote configuration geometry is controlled in a rank-independent norm. The unproved step is still an exact dynamical reduction of actual eigenvectors: it must treat the natural-scale noncommuting core, high fast occupation, smooth cluster overlaps, internal thresholds, and the necessary slow/fast cancellations.

For the negative route, either that reduction must meet the charge criterion of the second batch, or the reduced radiation maps must be injective on real coupled-channel solutions. For the affirmative route, embedding alone cannot supply the missing state; a dressing must change the leading radial and interaction structure and retain an exact finite-rank atom. These are the original spectral requirements, still unresolved.
