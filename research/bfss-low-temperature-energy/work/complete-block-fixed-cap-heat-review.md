# Complete block fixed cap review

Canonical copy of the fully reviewed [source](../msg/complete-block-fixed-cap-review18.md). Promotion changes only this provenance and relative links; the mathematical argument and review verdict are preserved.

## Verdict

**PASS.** All twenty-four numbered displays and the complete prose of [the fixed-cap heat-weight proof](complete-block-fixed-cap-heat.md) were read and checked. The theorem correctly excludes every background-independent nonnegative representation envelope with summable angular trace, already for the actual zero-fermion coefficient at fixed positive gap and fixed positive fast cap. Its exponential degree and Casimir-degree consequences have the stated normalization.

The spectral filter, positive partial-trace order, positive-volume angular compression, and finite-spin trace argument were derived independently before the main draft was read. A separate analytical check and its independent peer verified the measurable spectral family and the projected operator order. The [independent bosonic derivation](../msg/complete-block-fixed-cap-boson-check18.md), all twenty-four displays and complete prose, was also read and agrees with the main proof. Its conservative choice \(\Lambda=32(K+1)\) is compatible with the main proof's \(\Lambda=32K\), since the latter explicitly proves \(K>0\).

The complete [task](../msg/complete-block-fixed-cap-task18.md), [entry](../ENTRY.md), and [problem](../input/problem.md), the earlier [positive projected weight proof](../msg/complete-block-charge-gt-check18.md), and the actual [capped boson construction](../msg/complete-block-charge-boson18.md) supply the reviewed setting. The result is an operator-envelope obstruction. It is not a counterexample to the complete physical heat inequality or to an estimate using the actual slow Gibbs measure. No mathematical correction remains.

## Display audit

| Display | Result | Check |
| --- | --- | --- |
| (1) | PASS | The actual residual group, complete axial base, fixed Gram cap, and full slow and fast spaces are retained. At rank three the slow and fast color dimensions are both four, giving \(2^{32}\) fermion dimensions in each factor and 32 real fast bosons. |
| (2) | PASS | The zero-fermion coefficient is a positive contribution to the complete projected weight. Its bosonic heat bound uses the unrestricted zero point and 32 modes. The positive partial trace does not presume global trace class. |
| (3) | PASS | Angular summability implies that the representation envelope is bounded and positive. Infinite slow multiplicities prevent an unwarranted claim that it is globally trace class. |
| (4) | PASS | The theorem concerns one scalar constant valid on the entire unbounded axial base. Dependence on all fixed parameters and on the proposed sequence is allowed. |
| (5) | PASS | Each of the eight complex doublets has the normalized physical Gaussian with precision \(N\Omega\). The factor \(1/\sqrt2\) in the actual matrix entries matches the Hilbert–Schmidt coordinates. |
| (6) | PASS | The inner cutoff ball gives the stated positive chi-square probability, uniformly in the upper frequency. The exact oscillator ground-state identity gives \(K=C_\chi^2/(6\tau^2\delta)>0\). |
| (7) | PASS | The complete capped vector has the stated uniform low-spin bound on a genuine eigenvalue shell. The Haar integral, eight-species power, and two factors of representation dimension in this intermediate character bound are correct. |
| (8) | PASS | The common spectral cutoff has a nonzero normalization at every background. It makes no independent fast-group commutation assumption. |
| (9) | PASS | Spectral Markov gives \(\alpha_B\ge31/32\). The normalized projection has overlap \(\sqrt{\alpha_B}\) with the original vector, yielding the stated norm-distance bound. |
| (10) | PASS | Low-spin probability after filtering is controlled by norm proximity, without commuting the filter through the spin projection. The coefficient \(256/(7\delta\kappa)\) and additive \(1/8\) are correct. |
| (11) | PASS | Functional calculus gives the first heat order. The second uses only range inclusion of the normalized rank-one projection in the cutoff spectral projection. No operator monotonicity of the exponential is misused. |
| (12) | PASS | The rank-one field is strongly measurable, bounded, covariant, and carries the invariant fast sea. Its positive projected partial trace is well-defined. |
| (13) | PASS | Total covariance permits multiplication by the residual projection while preserving positivity. Partial-trace order gives the lower bound, and the fiber rank-one trace gives \(Q_w\le I_s\). |
| (14) | PASS | The physical axial measure includes the three traceless two-by-two directions and the relative-center direction. Its constant Jacobian can be absorbed in the radial normalization. |
| (15) | PASS | The radial profile, invariant transverse bump, and invariant vector in the complete slow Clifford module define a genuine isometric intertwiner with positive-volume support. |
| (16) | PASS | Only compression is used. The fixed radial-profile range is not claimed to be invariant under the projected weight. |
| (17) | PASS | The target measure of the feature map includes \(\lvert a_\kappa\rvert^2d\nu\). Its Hilbert–Schmidt norm is one, proving positivity and trace one of the compressed Gram operator. Reality resolves the kernel orientation. |
| (18) | PASS | Stabilizer invariance produces the magnetic-zero vector in each integer-spin component. The spherical eigenvalue is \(\overline p_{j,\kappa}/(2j+1)\), and its full angular trace is \(\overline p_{j,\kappa}\). |
| (19) | PASS | The threshold makes the first term in (10) at most \(1/8\). Together with the second \(1/8\), it leaves at least \(3/4\) probability above the chosen spin cutoff. |
| (20) | PASS | The escaping probability is exactly the high-spin trace of the compressed positive operator, with no missing angular dimension factor. |
| (21) | PASS | Compression preserves order, and representation intertwining transports the scalar isotypic envelope to the multiplicity-one spherical decomposition. |
| (22) | PASS | Tracing first over finite spin windows and then taking the increasing limit uses only positive sums. The left side stays positive while the assumed angular tail vanishes. |
| (23) | PASS | The inherited Casimir is \(2j(j+1)\), the highest-weight degree is \(2j\), and the stated Casimir-degree function is at least \(j\). |
| (24) | PASS | The geometric-series tail has the correct coefficients and begins at \(J+1\). It establishes angular summability for both specified exponential penalties. |

## Actual vector and energy filter

The bounded-energy input is genuinely pointwise in the axial background. The cutoff Gaussian's squared norm is bounded below by the same \(\delta>0\) whenever the minimum cross frequency exceeds \(r\), regardless of the maximum frequency. The ground-state transformation therefore bounds the shifted capped boson energy by \(K\) at every background. This is stronger than merely bounding an average over one slow shell.

The energy cutoff preserves a definite amount of the vector without a spectral gap at its threshold. On the fixed bounded fast cap, every axial oscillator potential and its zero-point subtraction are bounded multiplication perturbations of the same Dirichlet kinetic operator. Their differences converge in multiplication-operator norm when the background varies locally. Consequently the shifted operators are norm-resolvent continuous.

One may approximate the inclusive interval indicator \(1_{[0,\Lambda]}\), on the nonnegative spectrum, by bounded continuous functions that vanish at infinity and converge pointwise. Their functional calculus converges strongly. This gives a strongly Borel spectral projection even at a threshold crossing. Applying it to the continuous normalized cutoff Gaussian and dividing by a uniformly positive norm produces the required strongly measurable field.

Covariance holds exactly by functional calculus, and real wavefunctions are preserved because the scalar Dirichlet operators commute with complex conjugation. The axial stabilizer fixes both the original Gaussian and the cutoff and commutes with the frozen operator; it therefore fixes the filtered vector itself. The central residual torus also fixes it. No continuous eigenbasis or phase choice is needed.

The filter is not asserted to preserve slow differentiability. That is the correct domain distinction: the theorem uses a bounded operator on the slow \(L^2\) space, and the filtered section is only a measurable field defining a decomposable rank-one operator. It is not inserted into a physical slow kinetic form.

## Projected order and complete Fock space

The heat lower bound follows from two separate positive operator comparisons. The heat function on the cutoff spectral interval is at least \(e^{-\beta\Lambda}\), and the normalized filtered vector spans a subspace of that spectral interval. Its rank-one projection need not commute with the oscillator. Tensoring with the invariant fermion sea is legitimate inside the full fast Clifford module.

The two decomposable sides of the comparison commute with the total residual projection because they are covariant families. Their positive difference consequently remains positive after multiplying by that projection. Taking positive fast-basis diagonal sums preserves this order. The sums for the rank-one field are bounded by its fiber trace one; the actual heat sums have the established uniform bosonic trace bound. This proves the comparison without a global trace-class hypothesis.

The lower bound selects an invariant sea line but leaves the operator being bounded unchanged. Every other occupation remains a positive coefficient of the full projected fast weight. The slow space still contains the entire \(2^{32}\)-dimensional Clifford module, including the \(2^8\)-dimensional relative-center fermion factor. Choosing one normalized invariant slow vector to test an operator inequality introduces no multiplicity factor and does not replace a full thermal trace.

## Sphere and positive-volume compression

The actual slow action is central-neutral. In the \(2+1\) setting its effective group is \(SO(3)\), with integer-spin types. The filtered fast vector is likewise central-neutral and fixed by the axial orientation stabilizer. Full normalized residual Haar averaging therefore descends to probability measure on \(S^2\); no central or stabilizer volume remains.

The weak partial-trace kernel has coefficient
\(\langle w_{\mathbf n},V_b(h)w_{\mathbf n}\rangle\).
With \(\mathbf n'=h^{-1}\mathbf n\), covariance writes this as
\(\langle w_{\mathbf n'},w_{\mathbf n}\rangle\).
Because the vectors are real, it equals the usual symmetric Gram kernel in the feature-map factorization. This checks both the group-action orientation and the absence of an unintended squared overlap.

At a fixed radius, decompose the reference orientation vector under the fast \(SU(2)\) action. Stabilizer invariance leaves a magnetic-zero vector in each integer-spin factor, tensored with a possibly nontrivial multiplicity vector. The squared norm of that multiplicity vector is exactly \(p_j\). Its orbit coefficient is \(p_jP_j(\mathbf n\cdot\mathbf n')\). With probability sphere measure, the addition theorem gives eigenvalue \(p_j/(2j+1)\). Summing over the \(2j+1\) spherical harmonics yields trace \(p_j\), rather than \((2j+1)p_j\).

The axial shell has positive radial measure and stays away from an internal eigenvalue collision. Together with the transverse invariant bump, it occupies a positive-volume part of the complete slow base. Both the relative-center coordinate and every transverse slow coordinate remain. The resulting map from \(L^2(S^2)\) is an actual isometry; its individual spherical harmonics give compact smooth slow tests.

The filtered vector and its angular coefficients can vary with radial position. The proof correctly takes a compression and then a radial average. It does not identify the radial-profile range with a reducing subspace of \(Q_w\). The weighted target measure in the feature map accounts exactly for this average. The feature map is Hilbert–Schmidt with norm squared one, so the compressed Gram operator has trace one despite the infinite global radial multiplicity.

## Tail contradiction and scope

The order of choices is essential and is correct. The energy ceiling and its positive heat coefficient are fixed using only \(r,\tau\) and the cutoff. A hypothetical finite envelope constant and summable angular sequence then determine a sufficiently large spin cutoff. Only afterward is the axial anisotropy chosen large enough to move at least \(3/4\) of the filtered angular trace above that cutoff.

The trace comparison can be made entirely on finite sets of normalized slow test vectors obtained from spherical harmonics. Increasing the upper spin cutoff invokes positivity and monotone sums. It never requires a trace of the original slow operator or a trace on a measure-zero radial fiber. Angular summability makes the comparison impossible.

The general theorem assumes \(\sum_j(2j+1)a_j<\infty\). Its proof does not extend merely from \(a_j\to0\), and the main source states this limit explicitly. Both exponential penalties satisfy the stronger assumption with the physical degree normalization.

For fixed \(r,\ell>0\), setting \(\tau=\ell/\sqrt r\) still gives finite positive \(K\) and a strictly positive, possibly very small heat coefficient. The diverging parameter is the upper-to-lower axial frequency ratio. Thus this theorem covers that fixed-cap operator question without changing the earlier statement about a different large-gap limit at fixed anisotropy.

The required shells move to arbitrarily large axial radius. Nothing here bounds their complete slow kinetic or regulated energy uniformly. The theorem therefore rules out a particular uniform operator envelope while leaving actual slow Gibbs estimates, the established physical heat bound, and the prescribed thermal limits open. The unbounded axial base is essential; a constant allowed to depend on an axial upper cutoff is not excluded.

This review writes only this new review file. It does not modify any frozen proof, canonical source, status record, journal, or commit.
