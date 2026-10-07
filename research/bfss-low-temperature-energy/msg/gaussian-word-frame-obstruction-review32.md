# Gaussian word-frame obstruction review

Lacia read every paragraph, all 26 numbered displays, and the additional unnumbered displays of the final [Gaussian word-frame obstruction](gaussian-word-frame-obstruction32.md). The verdict is **PASS**. The actual finite-sample normal-trace lower bound, global cap assembly, physical second quantization, Gaussian contraction, bounded-energy mixture, and original-Hamiltonian conclusion are correct. No mathematical correction remains.

This is the sole consolidated full-source review. Its author checked the lower trace and Gaussian contraction during development; root checked the mixture and then read the entire source. The audit is shared development followed by full verification, not blind independent discovery. The [entry](../ENTRY.md), [problem](../input/problem.md), [charged carrier obstruction](charged-inertia-form28.md), and complete [gap-independent word frame](gap-independent-word-frame27.md) were read. The innovation projection in [normal word derivative](unitary-word-normal-derivative25.md), full-carrier construction in [radial charge transfer](radial-charge-transfer29.md), and fermion occurrence statement in [growing-charge Gibbs energy, (17)](growing-charge-gibbs-energy30.md) were also checked where used. The existing sampling and representation theorems are retained as established inputs.

The final provenance-only change was read and the source SHA256 verified:

    e5c706b52d59cddb63f40a7dd05ebb7b93a51262e9b3e501e0082df6aa60ab9f

## Display audit

| Display | Verification | Verdict |
| --- | --- | --- |
| (1) | The kinetic, ordered quartic, mass, and full signed Yukawa conventions agree with the prescribed problem. | Pass |
| (2) | The normalization gives variance \(a/N\) in each of the \(9d\) original real coordinates. The constant invariant fermion–carrier vector gives exact charged physical support. | Pass |
| (3) | Gaussian differentiation gives \(9d/(8a)\). The quartic mean is \(36da^2\), mass mean is \(9dm^2a/2\), and parity kills the signed Yukawa mean. The full-Fock norm estimate gives exactly \(12\sqrt2\,d\sqrt a\). | Pass |
| (4) | Translation at fixed \(Y\) and normalization of its density prove the Hilbert-space isometry and exact preservation of the \(Z\)-kinetic form before screening. The simultaneous gauge action is retained. | Pass |
| (5) | Each noise commutator contraction contributes \(2\gamma\) on the adjoint. Summing the two mixed terms over ordered flavor pairs gives \(8N\gamma r_X^2\); the pure-noise mean is \(36d\gamma^2\). Mass and signed Yukawa identities are exact. | Pass |
| (6) | The Gaussian derivative cancels the multiplication part of the noise annihilator, leaving the stated source derivative. Since \(\sigma^2=\gamma/N\), its squared norm is \(2\gamma T[\psi]\). | Pass |
| (7) | The inertia and matrix cap use the same normalization as the finite word-frame theorem, with no kinetic factor in the inertia. | Pass |
| (8) | The fixed cap parameters, word length, mixing accuracy, and sampling parameter agree with that theorem. Their dependence is frozen under physical differentiation. | Pass |
| (9) | The exponential derivative has the stated sinc lower bound for spectral differences of magnitude below \(2R\). The two letters of weight \(1/36\) give \(s^2/(18R^2)\) on every tangent direction. | Pass |
| (10) | Inverse pairing gives the orthogonal vertical projection, with both factors of two retained. The inverse acts only on the traceless Lie algebra. | Pass |
| (11) | The vertical image has real dimension at most \(d\). A subspace of at least \(8d\) tangent directions is killed by its projected map, leaving at least \(8d\) copies of the lower singular-value bound. | Pass |
| (12) | Centering makes distinct word-position cross terms vanish exactly. Tracing the remaining unitary transports gives exactly \(L\) times the letter trace. The covariance and mixed-Gram upper bounds are the stated established inputs. | Pass |
| (13) | The finite list is fixed uniformly on its cap and has the cited Gram, covariance, and mixed-row approximation bounds. Its polar normalization is an exact isometry. | Pass |
| (14) | Projection kills both the Lie rotation and inverse-Gram derivative. Substitution of the frame-range projection gives the displayed positive bracket and the order of both mixed-Gram factors. | Pass |
| (15) | The outer inverse Gram contributes at least \(N/2\). The covariance trace error is at most \(N^2P^{-98}\), and the mixed subtraction is at most \(3N^3(b_F+P^{-96})^2\). | Pass |
| (16) | The errors are uniformly negligible over nonempty caps. The removed normalized scalar column costs only the operator-row upper bound \(8NL/R^2\), leaving the claimed adjoint trace for sufficiently large rank. | Pass |
| (17) | The dyadic partition is locally finite on the regular set. Every active support has strict margins inside its fixed cap. The direct sum is a locally Lipschitz, gauge-covariant isometry into fixed countably many trivial labels. | Pass |
| (18) | Component normal projections are mutually orthogonal and orthogonal to the global image. The word-length lower bound cancels the cap radius. The trace identity for inertia gives the final \(N^4\log(100N)/r_Z^2\) lower bound. | Pass |
| (19) | Tensoring the carrier intertwiner and second quantizing the noise isometry gives genuine same-rank singlet support. Both frames preserve the complete original multiplication operators pointwise. | Pass |
| (20) | The noise-normal derivative has exactly one particle outside the one-particle frame range. Its squared norm is \(d\Gamma(1_9\otimes A)\). Inserting (6) gives the factor \(\gamma/(2N^2)\), with all color and fermion–carrier correlations retained. | Pass |
| (21) | Conditioning two independent Gaussians of equal variance gives mean \(Z/2\) and covariance \(\sigma^2I/2\). The noise annihilator equals multiplication by \(X/(2\sigma)\) on this compressed source. | Pass |
| (22) | The conditional covariance gives \(1/(16N)\) per flavor, hence \(9/(16N)\) in total. The remaining quadratic term has coefficient \(1/(32N\sigma^2)\) and is nonnegative. | Pass |
| (23) | The inverse-radius mean of a \(9d\)-dimensional Gaussian of variance \(2\gamma/N\) is \(N/[2\gamma(9d-2)]\). Combining it with (18) and (22) yields the stated kinetic order. | Pass |
| (24) | This is a density matrix without requiring orthogonality of its two vectors. The same linear map is used on both components. | Pass |
| (25) | All four source means have the stated uniform bounds. Positivity of target kinetic energy permits retaining only the compressed component; its weight cancels the inverse power of \(\gamma\). | Pass |
| (26) | The ambient all-fermion coercivity extends through scalar labels. Together with the bounded source energy, it gives the signed Hamiltonian lower bound, including its extended-form interpretation. | Pass |

## Lower trace and assembly

The rank argument in (11) does not require subtracting an upper estimate for the removed \(d\) singular directions. If \(P_{\mathrm{vert}}\) is the orthogonal vertical projection, then \(\ker(P_{\mathrm{vert}}\mathsf A)\) has dimension at least \(8d\). On an orthonormal basis of this kernel, \((I-P_{\mathrm{vert}})\mathsf A=\mathsf A\), so (9) gives the lower trace directly. Right multiplication by the letters is an isometry and does not change that argument.

In (14), the bracket is positive because it equals the innovation synthesis followed by projection off the frame range. Thus the lower bound for the inverse Gram can be applied inside its trace even though the two positive operators need not commute. The Hilbert–Schmidt-to-operator-norm conversion in the mixed subtraction uses the full complex matrix dimension \(N^2\). The restriction to traceless input is a compression of the positive form; no invariance of that subspace under the row operator is assumed.

The sampling errors are uniformly small relative to \(dL/R^2\): their ratios are bounded by the explicit powers of \(P\) and \(N^5\tau^2\) recorded after (15). The scalar-column loss is lower order by a factor comparable to \(d\). These conclusions hold with one absolute large-rank threshold for all nonempty caps, including arbitrarily small inertia thresholds.

The global normal projection in (18) is legitimate even though the local frames were originally defined on the full matrix space. In each direct-sum block, projection off the entire local full-matrix image annihilates both the cutoff derivative and every global-frame value in that block. It retains the local normal derivative restricted to the adjoint input. These retained pieces therefore cannot cancel.

The use of a Hilbert–Schmidt radius for the dyadic cap causes no loss of rank here. Indeed,
\[
\frac{L}{R^2}\ge\frac{576\log(100N)}{s^2g},
\qquad
g<\lambda(Z),
\qquad
\lambda(Z)\le\frac{2Nr_Z^2}{d}.
\]
This gives (18) without a Gaussian operator-norm event, a lower-gap event, or any conditional spectral estimate. The global countable frame remains defined almost everywhere because the nonregular locus is the zero set of a nonzero polynomial.

## Physical and form-domain audit

The noise oscillator identification respects the gauge action because its Gaussian vacuum is invariant. After displacement, the gauge action remains on the noise one-particle space and on \(E\). The two pointwise frame factors remove precisely these actions, leaving the original fermion-valued singlet equivariance. Strong measurability follows from local Lipschitz continuity of the frame and its finite-particle second quantizations. Arbitrary choices on the null nonregular set do not change the Hilbert-space map.

For a one-particle isometry \(W\), the normal derivative of its bosonic second quantization contains one particle in \(\operatorname{Ran}(W)^\perp\). Derivatives of the displaced input, derivatives of the external carrier frame, and the noise connection term keep every noise particle in \(\operatorname{Ran}(W)\). They are therefore orthogonal to the normal contribution. The bosonic symmetrization produces exactly the second-quantized positive row; it introduces no extra factorial or carrier-dimension factor.

On a compact subset of the regular set, the assembled frame has only finitely many active blocks and bounded weak derivatives. The fixed-\(Z\) Gaussian noise coefficient is a squeezed coherent Gaussian with locally uniform number moments of every order. Its finite-number truncations therefore justify differentiation and the exact normal identity there. Compact exhaustion and positivity establish the global extended lower bound. If the output fails the global kinetic form domain, assigning it infinite kinetic form is the appropriate interpretation; the proof does not assume a finite output energy to establish failure of a finite comparison.

The Gaussian contraction uses a constant normalized fermion–carrier vector. Its entanglement does not affect the scalar conditional covariance, while its invariance gives the exact physical source. The cited fermion-occurrence theorem supplies the stated family of carriers; the adjoint case already provides an admissible example. All original fermion modes remain in the operators and target Hilbert space.

## Mixture and scope

Linearity of the positive kinetic form on density matrices permits the same-map mixture in (24), including an infinite target kinetic mean. The source component of variance \(\gamma/N\) has kinetic mean proportional to \(\gamma^{-1}\); its weight \(\gamma\) keeps the source energy uniformly of order \(N^2\) and simultaneously preserves the order \(N^2\log N\) target lower bound. Orthogonality of the two Gaussian vectors is irrelevant.

The displacement identities imply finite target quartic and mass means of order \(N^2\). The full-Fock bound and the displaced second radius moment also give a finite absolute Yukawa mean of that order. Hence the signed target Hamiltonian is controlled through its positive shifted form even if its kinetic mean is infinite. For \(\gamma_N=N^{-1/2}\), the raw displacement multiplication cost is subquadratic and its mean noise occupation is small relative to \(N^2\), as stated.

The conclusion concerns the exact displacement, sampled-word assembly, and second-quantized physicalization specified in this source. It is not a no-go theorem for other covariant frames or recovery channels. No probability is assigned to the compressed component in an actual Gibbs state or conditional corner law. The statement that this proof assumes no conditional Gaussian inertia gap does not assert a failure of such a gap theorem. No charged heat comparison, complete rank-defect estimate, prescribed limit, or low-temperature coefficient is claimed.

The frozen source required no mathematical correction. Only this review file was added; no canonical source, status record, or commit was changed.
