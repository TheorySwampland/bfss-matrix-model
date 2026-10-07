# Quantum equilibrium probe

This bounded reassessment found no applicable existing theorem for the first full-rank BFSS energy limit. The prior [planar variational route](../work/planar-variational-route.md), [Euclidean sign certificate](../work/euclidean-sign.md), and [moment–entropy diagnostic](../work/singlet-moment-entropy.md) already cover the direct matrix-integral and microstate proposals; their conclusions are reused. No new BMN criterion or broad literature audit is proposed.

## Different theorem

[Fawzi–Fawzi–Scalet, 2311.18706v3](https://arxiv.org/html/2311.18706), Theorem 1.1 and §2, gives a convergent convex hierarchy for equilibrium observables of quantum systems with fixed finite-dimensional local sites, bounded interaction size and degree, and bounded interaction norm. In infinite systems its limits are the minimum and maximum over equilibrium states; these values need not coincide. Thus the theorem does not itself prove uniqueness. BFSS has unbounded bosons, interactions involving increasing numbers of color modes, rank-dependent coupling, and a singlet restriction without the required site tensor product. Applying the finite-dimensional theorem separately after each rank's Galerkin cutoff gives no uniform rank conclusion. These are exact missing hypotheses, not a claim that every quantum equilibrium method fails.

The useful finite-system ingredient is its matrix energy–entropy-balance constraint. It acts directly on ordinary Gibbs states and requires neither positive Euclidean weights nor large-rank factorization. This is a different possible route to the requested energy limit: constrain the energy of every actual rank subsequence without first identifying a pressure or entropy functional.

## Small physical test

The scalar energy–entropy-balance inequality can be derived directly for the present trace. For a bounded physical operator \(A\) with bounded \([H_{N,m},A]\), put

\[
x=\langle A^*A\rangle,\qquad y=\langle AA^*\rangle,
\qquad c=\langle A^*[H_{N,m},A]\rangle.
\]

Then

\[
x\log(x/y)\le\beta c.
\tag{1}
\]

In a singlet energy eigenbasis, normalize the nonnegative weights \(p_j|A_{ij}|^2\) by their sum \(x\). Their mean energy difference is \(c/x\), and their mean exponential \(e^{-\beta(E_i-E_j)}\) is \(y/x\). Scalar Jensen proves (1); zero values have their lower-semicontinuous interpretation. No positivity of a fermionic path integral is involved.

A first genuinely temperature-sensitive probe is the gauge-invariant pair-annihilation operator, rather than a Hermitian multiplier for which the left side vanishes. At oscillator frequency \(m\), define

\[
a_I^a=\sqrt{Nm/2}\,x_I^a+\frac{i}{\sqrt{2Nm}}P_I^a,
\qquad B_I=\sum_{a=1}^{N^2-1}(a_I^a)^2.
\]

On the oscillator core,

\[
[B_I,B_I^*]=4Q_I+2(N^2-1),
\qquad
[H_{N,m},B_I]=-2mB_I+[V+F,B_I],
\tag{2}
\]

where \(Q_I=\sum_a a_I^{a*}a_I^a\). Both operators preserve physical singlets. For immediate rigorous use, replace \(B_I\) by \(P_LB_IP_L\), where \(P_L\) is the physical finite total-occupation projection. This is finite rank, and the polynomial Hamiltonian's finite occupation bandwidth makes its commutator bounded. Equation (1) then applies exactly to the original full Gibbs state. Removing the cutoff in (2), or using the matrix constraint with a larger probe set, requires its actual moment and boundary-error estimates; it is not supplied merely by finite-rank analyticity.

The bounded next test would use the non-Hermitian pair probes and their adjoints, retaining the full Yukawa commutator, and ask whether their matrix energy–entropy-balance constraints improve a rank-uniform thermal energy interval at one fixed positive mass and temperature. All multi-trace variables remain independent subject to positivity and exact identities; no planar factorization is assumed. A useful outcome must be a certified narrower energy interval or a specific closing inequality. Writing down a formal hierarchy without either result is not progress toward the limit.

To prove the first required limit by this route, the exact outstanding condition is a sequence of valid bounds

\[
\ell_r(m,\beta)\le\liminf_NE_{N,m}(1/\beta)
\le\limsup_NE_{N,m}(1/\beta)\le u_r(m,\beta),
\qquad u_r-\ell_r\longrightarrow0.
\tag{3}
\]

Neither the cited theorem nor (1)–(2) proves that shrinking width. In particular, convergence to an interval of possible equilibrium values is insufficient. This route would still leave mass removal and the exact low-temperature coefficient.

## Priority

Do not open another general Trotter or free-entropy existence-theorem branch on the evidence found here. The verified quantum hierarchy theorem also falls short of a direct application. The proposed bounded ordinary-Gibbs energy–entropy-balance calculation has now been [completed](quantum-pair-probe20.md) and [checked](quantum-pair-review20.md). The scalar pair and adjoint constrain a fluctuation from below but leave the existing energy interval unchanged after their unresolved individual interaction work is retained and eliminated. Accordingly this probe stops without a broad hierarchy implementation or another abstract criterion. This note remains a scoped proposal and elementary check, not a new BFSS limit theorem.
