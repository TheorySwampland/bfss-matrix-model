# Actual physical closure review

## Verdict

**PASS.** Lacia independently read the complete [actual physical domain closure](live-graph-closure-domain18.md), all 24 numbered displays, and the [normalized Haar IMS proof](live-graph-normalized-ims18.md). The actual physical domain inclusion, regulated coercivity, full fermion normalization, local heat bound, and far-out scope are correct. A second independent checker audited the same analytic and numerical constants and found no correction. The subsequent self-contained proof of the Yukawa bound after equation (17) was read and checked as well.

The review uses the [entry](../ENTRY.md), [problem](../input/problem.md), [physical closure task](live-graph-physical-closure-task18.md), and [axial scope instruction](live-axial-subfamily-root18.md). No frozen source, main proof, status, journal, or commit was changed by this review.

## Display check

| Display | Verdict and checked content |
| --- | --- |
| (1)–(2) | Pass. The nonempty invariant threshold domain and exact full-Haar weight retain the actual finite-angle Jacobian. The threshold factors cancel before differentiation. |
| (3)–(4) | Pass. Haar Cauchy–Schwarz proves nonnegative normalized IMS cost; singlet equivariance makes the integrated localized kinetic energy independent of the Haar label. |
| (5)–(6) | Pass. Normal-connection fields have zero product-measure divergence. Half-density conjugation has the stated positive square and Laplacian sign. The real unit angle vector has zero derivative pairing with itself, so contraction retains fast coefficient one. |
| (7)–(10) | Pass. The axial domain is a genuine nonempty invariant open set. Ordered simple spectral data yield the associated bundle with the actual torus, including stabilizer conditions. The fixed Gram cap is torus invariant. |
| (11)–(12) | Pass. The exact Weyl density is a constant times the squared positive Vandermonde. The normalization constant is retained in the isometry and cancels thereafter. |
| (13)–(14) | Pass. Orthogonal projection onto the linear axial slice retains every displayed derivative with coefficient one. Harmonicity of the Vandermonde cancels its full half-density correction on compact cores. |
| (15) | Pass. Half the positive regulator absorbs the linear Yukawa norm with scalar constant `c_F,N^2/(N m^2)`. This is sufficient for closure and is correctly absent from the final heat allowance. |
| (16) | Pass. Direction-one commutator squares give the stated positive axial oscillator potential in physical real coordinates. All remaining bosonic squares are discarded with the correct sign. |
| (17) | Pass. The full Clifford norm, rather than merely its one-particle counterpart, has the stated bound. The added derivation is correct. |
| (18) | Pass. The root gap estimate and the traceless pair-difference identity give `4 N^2 b^2/r`. |
| (19) | Pass. The actual physical image belongs to the closed comparator sum domain. The full residual-equivariant image is relaxed only after this form comparison. |
| (20) | Pass. Each unordered root pair contributes sixteen real oscillator modes and sixteen complex fermion modes. The Cartan factor is `2^(8n)`, the vacuum defect is included once, and the common occupation exponent is `8d_F`. |
| (21) | Pass. The direct bundle theorem applies to the fixed fiber. The free base diagonal and regulated Gaussian integrate to exactly `(beta^2 m^2)^(-9n/2)`. |
| (22) | Pass. The ordered-gap lower bound on the traceless axial radius has denominator twelve. |
| (23) | Pass. Keeping half the base regulator gives denominator forty-eight in the negative exponential and the stated factor of two in the remaining Gaussian. |
| (24) | Pass. The local scalar allowance divided by `N^2` vanishes for fixed `b,L` and `tau=L/sqrt(r)`. This does not remove the far-out restriction. |

## Domain check

The physical compact core pulls back to a compact smooth core in the true axial product domain. The ordered eigenvalue gap remains strictly above the boundary value on each compact physical support. Both the transverse diagonal cap and the fast Gram cap have the same property. Multiplication by the Vandermonde therefore gives an actual compactly supported Dirichlet section; it is not an unrestricted maximal weighted Sobolev section assigned an artificial boundary condition.

At positive mass, equation (15) controls physical kinetic energy, the positive original bosonic potential, and the quadratic radius moment. Equations (13)–(14) then control the flat image gradient. The axial oscillator potential is bounded above by the original bosonic potential, and `|F(D)|` is bounded by a finite constant times `|X|`, hence is also controlled by the regulated form norm. Applying these bounds to differences of physical core approximants gives convergence in all required positive form norms.

The fiber family has common lower bound `-C_b`. Thus its shifted direct-integral form, the base Dirichlet form, and the base regulator form are nonnegative closed forms with a closed intersection sum. The approximant bounds give membership in this actual intersection domain and identify its Hilbert-space limit with the exact Weyl isometry. This verifies the closed sum needed for the heat theorem without assuming that the Vandermonde or axial eigenvalues are bounded. There is no massless closure assertion in the source.

For the threshold construction, the physical compact core is separated from `a=delta`, while the projected compact cutoff support is separated from the artificial chart and actual cap boundary. The normalized IMS bound is uniform over core states and therefore passes this distinct boundary information to closure. Its scalar constants are finite at fixed rank but have no asserted useful rank scaling.

## Clifford and trace check

The simultaneous Gram cap gives `sum_j Y_j^2 <= tau^2 I`. On complex Hilbert–Schmidt color space,

\[
\sum_{j=2}^9\|[Y_j,A]\|_{\mathrm{HS}}^2
\le2\sum_{j=2}^9\bigl(\|Y_jA\|_{\mathrm{HS}}^2+\|AY_j\|_{\mathrm{HS}}^2\bigr)
\le4\tau^2\|A\|_{\mathrm{HS}}^2.
\]

The commutator column therefore has norm at most `2 tau`; the row of eight gamma matrices has norm `sqrt(8)`. Their product bounds the Hermitian one-particle matrix by `4 sqrt(2) tau`. Full Clifford quantization on its `16d` dimensional one-particle space has norm one quarter of its trace norm, giving exactly the claimed allowance `16 sqrt(2) d tau`.

For each unordered root pair, the full oscillator trace has ground factor `exp(-8 beta e_ij)` and denominator exponent sixteen. The diagonal Yukawa trace has ground factor `exp(8 beta omega_ij)` and fermionic numerator exponent sixteen. Their product produces the vacuum defect in equation (18), with no further vacuum subtraction.

Writing `d_B=9n`, the Gaussian check is

\[
\left(\frac{N}{2\pi\beta}\right)^{d_B/2}
\int_{\mathbb R^{d_B}}e^{-\beta Nm^2|B|^2/2}\,dB
=(\beta^2m^2)^{-d_B/2}.
\]

Replacing the integrand's regulator by half gives `(beta^2 m^2/2)^(-d_B/2)`. The held half contributes at least `m^2 r^2 N^2(N^2-1)/48`, exactly as in equation (23).

## Scope check

The axial comparator is derived directly from the original bosonic potential and full Yukawa operator. It is not identified with the earlier diagonal-normal frozen graph operator, whose fiber differs when the transverse diagonal entries vary. No coherent differential comparison is silently inserted as a pointwise potential bound, and no oscillator or Clifford eigenvector is differentiated in the heat argument.

The result establishes a finite physical local heat inequality with an explicit vanishing normalized allowance on the stated nonempty family. The fixed-mass radial cost is of order `m^2 r^2 N^4`, as the strengthened bound makes explicit. The source correctly leaves a planar cover, general sparse-graph closure, mass removal, full-sequence thermal limits, and the requested low-temperature coefficient unresolved.
