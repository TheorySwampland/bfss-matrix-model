# Low inertia moment obstruction review

Lacia read every paragraph, all 17 numbered displays, and every remaining inline identity in the complete [low inertia moment obstruction](low-inertia-moment-obstruction38.md). The verdict is **PASS**. For every fixed inertia index \(j\) and every \(f_N\to\infty\), \(f_N=N^{o(1)}\), the construction gives a state in the original physical singlet form domain with \(T,V,M_m,|F|\) means bounded by \(O_{j,m}(N^2)\), while \(\Pr(\lambda_j>f_N/N)\to0\). It is a counterexample to an inference from those moment orders alone, with no assertion about the actual Gibbs weight.

The reviewer derived the positive gauge projection and Gaussian-mixture construction during shared development. The author separately checked the mechanism, extended the statement to every fixed index, assembled the proof, and freshly read the entire source. This review follows a separate complete-source audit, not blind independent discovery. The [entry](../ENTRY.md) and [complete problem](../input/problem.md) were reread, together with the relevant normalization and statement in [growing-charge Gibbs energy](growing-charge-gibbs-energy30.md) and the full-fiber Yukawa derivation in [bridge trace control](../work/bridge-trace-control.md).

No mathematical correction was needed. The author replaced “covariance matrices” by “precision operators” after (11), and updated the verification paragraph. Both final prose changes were read. The frozen source SHA256 is

    e37828ed2fe390e93e8a6ee1a211bf433c3ad8eeae2b994ebcfeb6531aef1c18

## Display audit

| Display | Verification | Verdict |
| --- | --- | --- |
| (1) | The hypotheses imply eventual \(1\le h=\sqrt{f_N}\le N\). No monotonicity or uniform eventual threshold is needed. | Pass |
| (2) | The state space, full fermion fiber, trace-orthonormal inertia, ordered quartic sum, kinetic coefficient \(1/(2N)\), and scalar mass are the original ones. | Pass |
| (3) | Every stated moment constant follows from the subsequent proof. For \(j=5,r=3,k=8\), the probability constant is exactly \(36\cdot8/4=72\). | Pass |
| (4) | The complement consists precisely of a scalar small block and an arbitrary Hermitian large block subject to the single trace constraint. The real dimension is \(w=2rN-r^2-1\). | Pass |
| (5) | The precision is \(N^2/h\) on \(W\) and \(N\) on its complement, so it is positive and at least \(NI_d\). | Pass |
| (6) | Positive normalized Haar projection gives a nonzero, even, gauge-invariant Schwartz function. Tensoring the invariant fermion vacuum produces a unit physical singlet after normalization. | Pass |
| (7) | Differentiating the nine Gaussian factors gives \(9\operatorname{Tr}A/2\) and the negative quadratic term with coefficient \(1/4\). | Pass |
| (8) | The pointwise supersolution survives gauge projection and normalization. Using \(h\ge1\), \(w\le2rN\), and \(d\le N^2\) gives the displayed constant. | Pass |
| (9) | The product precision is \((A_g+A_{g'})/2\); hence the covariance and the determinant power \(9/2\) are exact. | Pass |
| (10) | Positivity and Tonelli give the normalized double-Haar probability measure, including its overlap weights. | Pass |
| (11) | Inversion reverses the positive-operator inequalities. Neither comparison assumes commuting precision operators. | Pass |
| (12) | Each flavor covariance has trace at most \(d/N\), giving the original nine-flavor radius bound. | Pass |
| (13) | Distinct flavors are independent inside each component. Color completeness gives \(\operatorname{Tr}\mathcal B^*\mathcal B=2Nd\); the 72 ordered pairs and original factor \(N/4\) give \(36d\). | Pass |
| (14) | The complete fermion operator bound and Cauchy–Schwarz yield \(\sqrt{32Nd}\sqrt{9d/N}=12\sqrt2\,d\). | Pass |
| (15) | The commutator vanishes on \(W_g^\perp\); the second covariance bound therefore uses only \(h/N^2\). The adjoint Casimir is \(2N\), with no additional real-dimension factor. | Pass |
| (16) | The compression trace dominates the sum of the lowest \(k\) eigenvalues. Positivity and ordering give the factor \(k-j+1\). | Pass |
| (17) | Summing over an orthonormal basis, integrating the probability mixture, and applying Markov's inequality give the stated fixed-index bound and limit. | Pass |

## Projection and physical domain

The proof handles the norm of the gauge projection correctly. At fixed \(N\), the Laplacian commutes with conjugation and differentiation passes through the compact Haar integral. Thus \(-\Delta\phi\le(9/2)\operatorname{Tr}A\,\phi\) pointwise. Multiplication by the positive \(\phi\) and integration by parts give the kinetic bound with the same \(\|\phi\|_2^2\) on both sides. No lower bound on that norm is required.

Every derivative of the projected function is bounded by a polynomial times \(\exp(-NR_X^2/4)\), with constants allowed to depend on the fixed rank. Consequently it is Schwartz. Invariant smooth radial cutoffs give the prescribed invariant compactly supported approximation in the kinetic, quartic, mass, and absolute Yukawa forms. The construction uses the original ambient coordinates and requires no gauge quotient, deleted singular stratum, or modified boundary condition.

The double-Haar mixture is an identity for the position density of this single projected pure state. It is used only for multiplication moments and inertia probabilities. The kinetic estimate is proved separately by the supersolution. Within every mixture component, all nine flavors are independent with the same covariance, although the covariance depends on the pair of group labels. Uniform component bounds survive the nonuniform positive overlap weights.

For the Yukawa dependency, the original color Casimir and gamma trace give \(\|\mathsf A_X\|_{\mathrm{HS}}^2=32NR_X^2\) on the \(16d\)-dimensional real one-particle space. The Majorana normal form and trace-norm bound give \(\|F(X)\|\le\sqrt{32Nd}\,R_X\) for all nine flavors. The original fermion space and operator remain intact. Evenness of the bosonic density makes the signed expectation of the linear multiplier zero; selecting a vacuum vector does not restrict the Hamiltonian to a vacuum sector.

## Probability and scope

For each pair of group labels, the auxiliary \(k\)-dimensional space \(S_g\) is a legitimate trial subspace for the actual inertia at every \(X\). Its commutator form is supported in \(W_g\), so the covariance comparison gives \(36h/N\) per unit vector independently of the other label. The variational trace inequality is pointwise and does not require a measurable eigenbasis, an inertia gap, or control of eigenvector derivatives. The resulting scalar probability is gauge invariant.

The state construction is in degree zero, which suffices to refute any inference based solely on the stated uniform moment class, even when that class is embedded in a larger charged family. The constants may depend on the fixed index through \(r\), and the result makes no claim uniform in a growing index.

The source correctly leaves actual interacting Gibbs localization unresolved. It neither contradicts separated-event estimates obtained using Gibbs minimality nor excludes a new entropy, variational, or thermal argument. It implies none of the prescribed full-sequence rank, mass-removal, or low-temperature conclusions, and is not a strict negation of the original BFSS claim. The frozen source requires no further correction.
