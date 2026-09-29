# Bounded charge-to-singlet review

The complete [bounded charge-to-singlet source](bounded-charge-singlet.md), all seventeen numbered equations and the unnumbered parity refinement, were independently checked against the [problem](../input/problem.md) and the [actual Gauss heat theorem](two-block-gauss-heat.md). The complete entry was read. A separate fermionic-operator reviewer independently rederived the character and parity mechanism.

**Verdict: passed.** This is a comparison of actual canonical BFSS multiplicity and singlet heat traces on the specified gauge-invariant, parity-invariant bounded domain. Its cost is \(72uM(n^2-1)\), with no additional fermionic entropy factor and no dependence on the mass or ambient kinetic coefficient. The actual local two-block consequence (17) contains interacting internal singlet traces and the additional scalar allowance \(9M d_{\rm int}\). It retains the amplitude restriction and does not supply a global recurrence.

## Operator and normalization

For one spatial direction, the sixteen cross fermion modes over each positive color root have normal-ordered eigenvalues \(\pm(a_a-a_b)/2\). The extremal total energy is therefore \(8|a_a-a_b|\). Summing positive roots and using \(|a_a-a_b|\le2M\) gives \(8n(n-1)M\le8d_nM\); summing nine directions gives the stated \(72Md_n\). The ambient coefficient \(N\) does not occur in the Yukawa term.

The complete fermion representation is the exterior algebra of eight complex adjoint copies. This does not select a fermion state. The Dirichlet scalar kinetic, nonnegative quartic, mass, and exact Yukawa terms have the prescribed coefficients. A bounded open domain, even without a smooth boundary, has finite Dirichlet heat and energy traces by comparison with the free killed heat kernel; all potential terms here are bounded on that domain. The bounded perturbation therefore preserves the required domains and trace properties.

## Reference character

The gauge action preserves the scalar Dirichlet domain and measure. Its twisted scalar heat trace is an integral of a nonnegative off-diagonal killed Schrödinger kernel. The complete reference fermion character is

\[
\det(1+\operatorname{Ad}_g)^8.
\]

The adjoint action is real orthogonal, so conjugate eigenvalue pairs contribute nonnegative factors \(4\cos^2(\theta/2)\), while a \(-1\) eigenvalue makes the determinant zero. No normal-ordering character survives because the adjoint generators are traceless. Thus the reference twisted trace is pointwise nonnegative.

For the multiplicity convention used in the source, Haar projection gives \(Z_{\lambda,0}=\int\overline{\chi_\lambda}\Theta_0\), without a dimension prefactor. Taking the absolute value and using \(|\chi_\lambda|\le d_\lambda\) proves \(Z_{\lambda,0}/d_\lambda\le Z_{s,0}\). The proof correctly allows complex irreducible characters. The full fermionic character has already been retained, so multiplying by the fermion-space dimension would be an unnecessary loss.

This argument applies only to the reference \(H_0\). It does not infer any sign for the actual interacting twisted trace or its path integrand.

## Parity and actual trace

Coordinate inversion preserves the gauge action, the Dirichlet domain, and \(H_0\), while sending \(F\) to \(-F\). The reference singlet Gibbs state is parity invariant and has exactly zero Yukawa expectation. The Gibbs variational principle therefore yields \(Z_s(H)\ge Z_s(H_0)\), with no second exponential perturbation factor.

The same argument works inside every isotypic multiplicity space because parity commutes with the gauge representation. Equivalently, an \(H_0\) energy basis can be chosen to diagonalize parity; each vector has zero diagonal Yukawa expectation, and spectral Jensen gives the lower trace bound.

The charged upper bound from \(h_\lambda\ge h_{\lambda,0}-L\) uses eigenvalue min–max. It does not use the false claim that the operator exponential is order monotone. Combining it with the reference comparison and the parity lower bound proves (4).

The unnumbered refinement also passes. Golden–Thompson on the fixed multiplicity space gives a trace involving \(e^{-u h_{\lambda,0}}e^{-uF_\lambda}\). Conjugating by parity and averaging removes the odd hyperbolic sine. Spectral calculus then gives

\[
Z_{\lambda,0}\le Z_\lambda
\le\operatorname{Tr}\!\left(e^{-u h_{\lambda,0}}\cosh(uF_\lambda)\right)
\le\cosh(uL)Z_{\lambda,0}.
\]

The product under the trace need not consist of commuting operators; positivity of the first factor and the operator bound on the second suffice.

## Actual two-block consequence

The internal amplitude domain is a product, and the residual types occurring internally have trivial relative central action. Their representation dimensions and multiplicity traces factor over the two blocks. Multiplying the single-block bounds gives exactly (15).

In the retained Gauss sum, multiplying by the nonnegative fast multiplicities and summing uses

\[
\sum_{\lambda\ {\rm internal}}d_\lambda w_{\lambda^*}(s)
\le\operatorname{Tr}_{\rm fast}e^{-sQ_{\rm ref}}
=\coth(s/2)^{16n_1n_2}.
\]

This is the complete fast factor, not its fast-singlet component. The source keeps that distinction explicit. Substituting \(u=\beta/8\) and \(s=\beta r/16\) gives \(72uM d_{\rm int}=9\beta M d_{\rm int}\) and the factor \(\coth(\beta r/32)^{16n_1n_2}\). The existing \(56000\beta d/r^2\), relative-center oscillator, and \(256\) center-fermion factors remain unchanged.

The internal traces on the right of (17) are the complete interacting singlet traces with ambient coefficient \(N\). Their equivariant Dirichlet enlargement is valid, but does not enlarge the scope of the charged-to-singlet comparison itself to an unbounded domain.

## Scope and document check

Gauge invariance, parity invariance, and a uniform amplitude cap are essential hypotheses. The error is of order \(MN^2\); it is not small as the separation increases at fixed \(M\). It provides a closed local singlet-product estimate, not the missing global decomposition or full prescribed thermal limits.

The final source has consecutive tags, balanced math delimiters, valid local links, and no forbidden control bytes. The raw carriage-return typo found during drafting was repaired before this final audit.
