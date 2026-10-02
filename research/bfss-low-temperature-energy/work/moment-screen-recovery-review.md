# Moment screen recovery review

The complete [Moment screen recovery](moment-screen-recovery.md), equations (1)–(23), passes independent whole-proof review. Its general occupation estimates are uniform without a hard charge cutoff. The stated first Casimir and second clipped-degree moments control the energy of the countable mixture, and the additional Shannon entropy loss accounts for the absence of a common isometry between distinct charge-dependent frequencies.

The complete [entry](../ENTRY.md), prescribed [problem](../input/problem.md), source, and [growing rank recovery](growing-rank-recovery.md) were read. The four underlying source–review pairs for the [cutoff](mesoscopic-screen-cutoff.md), [corner derivative](mesoscopic-corner-derivative.md), [orbit derivative](mesoscopic-orbit-kinetic.md), and [multiplication estimate](mesoscopic-screen-potential.md) were read in full, including their [cutoff review](mesoscopic-screen-cutoff-review.md), [corner review](mesoscopic-corner-derivative-review.md), [orbit review](mesoscopic-orbit-kinetic-review.md), and [multiplication review](mesoscopic-screen-potential-review.md). The general degree dependence was checked directly in those proofs and the [flavor estimate](normal-screen.md). The [clipping representation](radial-screen-control.md#representation), [localization](translated-expander-gap.md), and the previously reviewed geometric isometry and half-density bounds were also checked for compatibility with the present construction.

## Equation audit

| Source equation | Result and independent check |
| --- | --- |
| (1)–(4) | Pass. The ambient input form and complete corner fermion space are explicit. The shape inequalities give the required row bounds after clipping. Finite second degree moment implies finite first degree moment, and \(\mathfrak B\) contains each distinct energy scale. |
| (5)–(6) | Pass. The geometric and Young factors have the established placement. The subsequent estimates prove both lines of (6), with constants independent of the charge support and moment magnitudes. |
| (7) | Pass. The clipped weights are decreasing integral weights, their sum is \(\lambda\), and the selected conjugate carrier uses the available bosonic and fermionic flavors. Its bosonic degree is exactly \(L_\lambda\). |
| (8)–(10) | Pass. Both geometric gaps are imposed, and the radius is a fixed conservative choice for all charges. The per-charge frequency gives the same occupation-band tail and Gram lower bound at every finite degree. Every charge and flavor branch is normalized separately. |
| (11) | Pass. The oscillator energy retains \(D/2+L_\lambda\). Expansion before averaging gives exactly the terms \(n^2\), \((n+n/q)\overline L\), and \(\overline{L^2}/q\). |
| (12)–(13) | Pass. The flavor estimate needs the row condition and \(9q\le n\), not a degree cutoff. The worst derivative bound is quadratic in the actual degree, and the other two error constants are charge independent. |
| (14) | Pass. Averaging the degree-dependent Gram correction gives \(n\overline{L^2}e^{-4n}/(\Lambda^2q)\). Its normalized coefficient relative to the second-degree term in \(\mathfrak B\) is \(ne^{-4n}\), uniformly bounded. |
| (15) | Pass. The full angular term averages to at most \(C(\overline{L^2}+n\overline L)/(\Lambda^2q)\); the complete fermion and cutoff terms have the displayed charge-independent bounds. |
| (16)–(17) | Pass. Geometry and localization have no degree dependence. The original kinetic coefficient and all scalar allowances combine as stated after both charge and localization averages. |
| (18)–(19) | Pass. The radial Yukawa bound controls the original positive forms. The potential proof uses the exact marginal and deterministic support at every frequency, and no conditional branch is assigned the original uniform energy bound. |
| (20)–(21) | Pass. The invariant direct-sum entropy identity has nonnegative summands. Pairing removes the representation entropy, localization loses at most \(\log J\), and the final charge mixture retains the weighted branch entropy without assuming orthogonal ranges. |
| (22)–(23) | Pass. The parameters satisfy their permitted ranges. The coefficient loss, kinetic allowance, and potential allowance are all bounded by the stated multiple of \(n^2z_b^{1/7}\). The entropy terms remain explicit. |

## Carrier and normalization

The first condition in source (2) implies that at most \(4q\) positive entries exceed \(8q\); the second gives the corresponding assertion for negative entries. Therefore the positive and negative partitions of \(\mu\) fit in the two available groups of \(4q\) bosonic flavors. The clipped fermionic partitions have width at most \(8q\), so the exterior-algebra construction uses actual cross fermions. Conjugating the charge interchanges the positive and negative parts and preserves these conclusions, the Casimir, and the degree.

The selected bosonic polynomial is homogeneous of degree \(L_\lambda\) and harmonic. Tensoring with the spectator and relative Gaussian vacua places it in exact total normal occupation \(L_\lambda\). A common right coordinate rotation preserves harmonicity and occupation, and changing the scalar frequency preserves the representation. The total fundamental and antifundamental degrees, including the fermionic factors, are equal; the required relative phase charge is therefore zero.

The full cutoff theorem is a finite occupation-band theorem for arbitrary finite \(L_*\). It does not require \(L_*=O(n)\) for its Gram assertion. Inserting the frequency in (9) compensates for the factor \(3^{L_\lambda}\) in its charged tail estimate and gives the same \(e^{-2n}\) tail for every \(\lambda\). This estimate is uniform over vectors in the whole carrier, so no factor involving its dimension or the number of charges is introduced.

Each \(G_{\lambda,u}^{-1/2}\) acts on the entire selected carrier in that branch. It is not a scalar normalization of individual carrier vectors, and it is not the inverse of an averaged Gram matrix. The original corner fermion space is an external factor. Thus the original corner Yukawa operator, which is even in the Majoranas, retains its exact multiplication expectation also under the graded fermion factorization.

The frequency is fixed as a function of corner position within each charge branch. The common isotropic Gaussian on all normal coordinates is annihilated by every skew normal-coordinate generator at that frequency. Hence its growth with \(L_\lambda\) causes neither a new corner derivative nor a new orbit-vacuum derivative.

## General degree estimate

The full normal dimension obeys \(D/2\le Cnq\) under \(9q\le n\), while the oscillator excitation energy is \(\omega_\lambda L_\lambda\). Consequently the unspecialized vertical bound is

\[
\frac{C}{a^2}\left(1+\frac{L_\lambda}{n}\right)(nq+L_\lambda).
\]

Using \(a^{-2}=C n/(\kappa^2\Lambda^2q)\), its expansion is bounded by

\[
\frac{C}{\kappa^2\Lambda^2}
\left[n^2+(n+n/q)L_\lambda+\frac{L_\lambda^2}{q}\right].
\]

Taking the weighted sum proves (11). In particular, the degree term in the oscillator energy cannot be discarded for the present unbounded support, and the source retains it.

For the leading corner estimate, each positive or negative bosonic partition has at most \(4q\) rows. Its Casimir satisfies

\[
c_n(\alpha)\ge(n+1-8q)|\alpha|\ge\frac n9|\alpha|,
\]

and the sum of the two bosonic Casimirs is at most \(C_\lambda\). The operator flavor estimate therefore gives the same charge-dependent bound at every finite degree. The physical factor and rectangular gap give the averaged scale

\[
\frac{1}{2M}\,C\frac{n\overline C}{qc}
\le C\frac{n\overline C}{\Lambda^2q^2}.
\]

This is exactly the Casimir term in \(\mathfrak B n^2/\Lambda^2\).

The branch-dependent inverse Gram cannot be passed through the flavor average. The decomposition used in the source retains the leading averaged estimate on the unnormalized input and bounds the normalization correction by \(B_{*,\lambda}\). The resolvent derivative formula handles noncommuting Gram derivatives. After the physical factor,

\[
\frac{B_{*,\lambda}}M\le\frac{CnL_\lambda^2}{\Lambda^2q},
\qquad
\frac{B_0}M\le\frac{Cn}{\Lambda^2},
\qquad
\frac{B_h}M\le\frac{C}{\Lambda^2q}.
\]

The first two multiply \(e^{-4n}\), and the third multiplies \(e^{-2n}\). Thus the normalized degree-dependent average is

\[
\frac{\Lambda^2}{n^2}
\frac{n\overline{L^2}}{\Lambda^2q}e^{-4n}
=ne^{-4n}\frac{\overline{L^2}}{n^2q}.
\]

This proves the particular absorption in source (14) without taking an infinite-degree supremum. The later factor \(1+\eta^{-1}\) remains explicitly in \(\mathcal C\).

The unspecialized orbit estimate gives

\[
\frac{L_\lambda(L_\lambda+M-1)}{Mh}
\le\frac{C}{\Lambda^2q}
\left(L_\lambda^2+nL_\lambda\right).
\]

The complete fermion bounds are operator inequalities on the entire physical Fock space and are independent of this degree. The exact orbit derivative retains the full projected normal drift, including mixing with the spectator and relative coordinates. Angular generators preserve total degree at the common precision, so (15) follows after averaging. Its linear degree term is controlled by \(\overline L/n\) because \(q\ge1\).

The inverse-inertia trace, localization, and both geometric half-density estimates are independent of the charge. Their multipliers have the same placement as in the reviewed kinetic assembly. Since \(\mathfrak B\ge1\), the resulting geometric and localization costs are also absorbed in (17).

## Averaging and countable domain

An invariant corner state is block diagonal in its charge isotypic decomposition. The positive corner kinetic, quartic, and mass forms commute with this decomposition. The radial support bounds the original Yukawa operator, so finite input Hamiltonian expectation gives the finite positive-form expectation in (18). Consequently each normalized nonzero charge block has finite positive-form expectation, although no common bound for those normalized expectations is required.

The localization cutoffs commute with every charge isotypic projection, not merely with the Casimir. Applying them therefore preserves the averaged \(L_\lambda\), \(C_\lambda\), and \(L_\lambda^2\) exactly. Their multiplication averages also return the original corner multiplication expectations, while the kinetic sum has the stated IMS allowance. The rank-factor error in (19) is bounded only after these averages are taken. This avoids an erroneous use of the original \(E_0\) separately on every conditional state.

For each fixed charge, the carrier is finite dimensional, and the frequency and degree are finite. The reviewed cutoff, weak derivative, and geometric half-density arguments therefore put the individual branch in the actual physical form domain. Both positive gaps are present; the chosen cutoff radius is strictly inside the injective cone; and the full cutoff has zero trace. No global finite-dimensional carrier for all charges is required.

Every branch has the required \(U(n)\times U(1)\) equivariance. Right flavor rotation commutes with that residual action, and covariance of the Gram inverse preserves it. The exact geometric map, including both half-densities and the complete fermion orbit action, sends each branch to the full \(SU(M)\)-singlet space. The singlet condition is imposed branch by branch and is preserved by the final mixture.

The positive series \(\sum_\lambda p_\lambda\sigma_\lambda\) converges in trace norm, because each summand has trace \(p_\lambda\). To control its energy, first retain any finite set of charges with their original unnormalized weights. The kinetic upper bound is summable by \(\overline C\), \(\overline L\), and \(\overline{L^2}\). The separate positive quartic and mass bounds from the multiplication proof are summable by the original positive corner expectations and the fixed geometric allowance. This controls positive multiplication directly, not by treating the signed Yukawa comparison in (19) as a positive operator inequality.

At each fixed \(n,q,\Lambda,\kappa\), all charges also have the same bounded physical position support: the original corner has its radial support, the spectator and translation are fixed, and the full normal cutoff has fixed radius. Thus the output Yukawa operator is bounded uniformly over the charge labels at those fixed parameters. Positive-form summation and this bounded multiplication term give the asserted finite physical energy. Equivalently, monotone summation of the positive forms justifies the passage from finite charge sums without a renormalization of their weights.

The full singlet subspace is closed, so the mixture remains supported there. Its finite kinetic expectation and bounded position support give finite oscillator expectation; the finite physical fermion dimension then gives finite entropy by the oscillator entropy bound. This also ensures finite entropy for normalized remainder states used below. No entropy continuity assertion under trace-norm convergence is needed.

## Entropy and parameter

For the invariant input, the direct-sum identity (20) holds with nonnegative summands. Finite \(S(\rho)\) therefore implies

\[
H(p_\lambda)<\infty,
\qquad
\sum_\lambda p_\lambda\log d_\lambda<\infty,
\qquad
\sum_\lambda p_\lambda S(\rho_\lambda^{\rm mult})<\infty.
\]

Within each charge, the normalized singlet pairing has exactly the original corner marginal and entropy \(S(\rho_\lambda^{\rm mult})\). The finite localization partition costs at most \(\log J\), and each subsequent normal and geometric map is an exact isometry. Flavor averaging cannot decrease the entropy below the weighted branch entropy.

To establish countable concavity, fix a finite set of labels and group its complement into one normalized remainder state. Finite concavity gives a lower bound by the entropies of the retained labels plus the nonnegative remainder term. Discard the latter and increase the finite set; the retained nonnegative sum increases to \(\sum_\lambda p_\lambda S(\sigma_\lambda)\). This proves (21). Different charge outputs need not be orthogonal, so the source correctly subtracts the classical entropy \(H(p_\lambda)\) in (6). There is no claim of a coherent isometry across distinct charge-dependent Gaussian frequencies.

For the final parameters, put \(t=z_b^{1/7}/4\). Since \(0<z_b\le1\) and \(b\ge1\), one has \(0<t\le1/4\), \(\Lambda\ge1\),

\[
k-1=\frac{4t}{(1-t)^2}\le Cz_b^{1/7},
\qquad
\mathcal C\le Ct^{-2}.
\]

The assumption \(\mathfrak B\le C_0b\) then gives

\[
\frac{\mathfrak B\mathcal C}{\Lambda^2}
\le CC_0z_b^{3/7}z_b^{-2/7}
=CC_0z_b^{1/7},
\qquad
\Lambda^4\frac qn=b^2z_b^{-6/7}\frac qn=z_b^{1/7}.
\]

The original kinetic expectation is controlled by (18). Substitution proves every term of (23), with the stated dependence on the fixed comparison constant \(C_0\).

The theorem is a conditional recovery statement with explicit shape, moment, radial, and entropy assumptions. It supplies a physical state for a countable charge distribution under those assumptions. Their verification for an actual Gibbs corner, a pressure comparison, and any rank, mass-removal, or low-temperature limit remain separate assertions.
