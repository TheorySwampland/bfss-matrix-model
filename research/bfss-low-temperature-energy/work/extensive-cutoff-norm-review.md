# Extensive cutoff norm review

This canonical note preserves the mathematics of the [frozen source](../msg/rank-amplification19-review.md); promotion changes its title, links, and provenance only.

**Verdict: pass.** The full [entry](../ENTRY.md) and [problem](../input/problem.md) were read before independently auditing equations (1)–(17) of [rank amplification](extensive-cutoff-norm.md). The construction proves the stated physical-singlet lower bound \(\|H_{N,m}^{(K)}\|\ge K^2N^3/16\) for sufficiently large rank, for every fixed \(K,m>0\). No material gap was found. Continuity and scalar rank criteria are outside this review.

## Projection check

Take two independent complex Gaussian vectors with density \(\pi^{-N}e^{-\|g\|^2}\), restricted to balls of radius \(\delta=c/N\) about \(e_1,e_2\), with \(c=1/16\). After Gram–Schmidt, the first normalized vector differs from \(e_1\) by at most \(2\delta\). The second unnormalized vector differs from \(e_2\) by at most \(4\delta\), so its normalization differs by at most \(8\delta\). This produces the required Haar-column event. Each ball has probability at least \(e^{-2}\delta^{2N}/N!\).

On that event the two rank-two centers satisfy \(\|A-UAU^*\|\le4a/N\); hence the integrand in (7) is at least \(e^{-4\kappa}\). In particular,

\[
w_N\ge e^{-4\kappa-4}\frac{(c/N)^{4N}}{(N!)^2}
\ge\exp[-4\kappa-4+4N\log c-6N\log N].
\]

This proves (8) with rank-independent constants. Haar integration over \(U(N)\) gives the same projection as \(SU(N)\), because scalar matrices act trivially by conjugation.

## Quartic check

The BFSS normalization is \(V_N=(N/2)\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2\). The embedded Pauli pair therefore has \(V_N(A)=Na^4=\kappa^2N^3\), and its coherent-state occupation mean is \(\kappa N^2\).

The normalized product of two real coherent wavefunctions is exactly the Gaussian with mean \((A+B)/2\) and covariance \(1/(2N)\). For each distinct pair \(I,J\), the constant–linear and linear–quadratic cross terms vanish by parity, while the constant–quadratic term vanishes by \(\mathbb E[Z_I,Z_J]=0\). The remaining two random norm squares are nonnegative. Thus (9) holds without a convexity assumption on the quartic potential.

The perturbation constant also checks:

\[
\sqrt2-\sqrt2/4-1/64>1.
\]

Consequently (10) has the correct factor \(N/2\). Outside \(\|A-UAU^*\|\le a/4\), the overlap is at most \(e^{-\kappa N^2/64}\). Division by the above projection lower bound still gives a vanishing probability. Gauge invariance of \(V_N\) justifies collapsing the two projectors to one in its expectation, proving (12).

## Cutoff check

The operator \(Q_N\) in the [planar variational route](planar-variational-route.md) is bosonic and has no fermionic occupation restriction. Its gauge commutation permits contraction by \(P_s^{\rm b}\) after applying any occupation weight.

For \(J\sim\operatorname{Pois}(\kappa N^2)\), set \(\theta=\log(K/\kappa)>0\) and \(I=K\log(K/\kappa)-K+\kappa>0\). Exponential tilting gives

\[
\mathbb E[(J+D+4)^4\mathbf1_{\{J>KN^2\}}]
\le C_{K,\kappa}N^8e^{-IN^2}.
\]

Division by \(w_N\) preserves exponential decay. The full-vector bound (14) is valid with an absolute constant: \([B,B^\dagger]=4Q_N+2D\) gives, on occupation \(n\),

\[
\|B\Pi_n\|^2\le n(n+D-2),\qquad
\|B^\dagger\Pi_n\|^2\le(n+2)(n+D).
\]

Applying the three-block formula for \(r^2\) twice yields the stated weighted \(r^4\) bound. The multiplication inequality \(0\le V_N\le Nr^4\) then gives the vector bound on \(V_N\), without squaring a noncommuting form inequality. These estimates establish (15), justify the displayed expectation-difference estimate, and show that normalization after the exact cutoff cannot decrease its nonnegative quartic expectation. All vectors involved are in the polynomial-operator domain; the final cutoff vector has finite Hermite support.

## Physical support and constant

Pairing the Majoranas as \(c_r^a=(\psi_{2r-1}^a+i\psi_{2r}^a)/\sqrt2\) realizes the fermion space as \(\Lambda(\mathbb C^8\otimes\mathfrak{su}(N)_{\mathbb C})\). Its degree-zero vacuum is invariant. Its covariance is \(\delta_{ab}C_{\alpha\beta}\), so the Yukawa contraction vanishes pointwise through antisymmetry of the color structure constant. This support and covariance check received a separate narrow audit.

Tensoring this vacuum with the cutoff bosonic singlet therefore gives a full physical singlet in \(\operatorname{Ran}P_{N,K}\). Kinetic and regulator expectations are nonnegative. Taking \(\kappa=K/2\) in (16) gives \(K^2N^3(1-o(1))/8\), and the eventual factor-two allowance proves (1). The rescaling (17) also preserves every Hamiltonian coefficient.

## Scope

No repair is required for the norm theorem. The explicit probability and weighted-tail formulas above are optional expansions of already valid steps. The result excludes a uniformly bounded Hamiltonian-density realization of this entire compressed space of the stated type. It supplies no pressure nonexistence result, Gibbs-weight lower bound, or obstruction to the existing pressure approximation.

## Promotion manifest

All seventeen source equations (1)–(17), physical projection, mixed Gaussian quartic sign, exact cutoff, weighted Poisson tail, and scope statement. The author, independent reviewer, and root read the respective complete source and review. Promotion preserves every display and inline mathematical expression.

| Frozen input | SHA-256 |
| --- | --- |
| [rank-amplification19.md](../msg/rank-amplification19.md) | `15c32ad6cb272a29d54f5264450e5e27fbd3ee93d825c2ccc2e0e5fd90f0a86a` |
| [rank-amplification19-review.md](../msg/rank-amplification19-review.md) | `00e480df385f4ede600ec387d0e2427c18598acd70e560a37a1e3edae34080d3` |

Only canonical title, relative links, and provenance changed. Frozen message sources remain available. No status, journal, or commit was changed by this promotion.
