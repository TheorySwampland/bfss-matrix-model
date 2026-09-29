# Two-block canonical heat review

The complete [heat source](two-block-canonical-heat.md), [entry](../ENTRY.md), [problem](../input/problem.md), [canonical connection source](two-block-canonical-connection.md), its [review](two-block-canonical-connection-review.md), [covariant kinetic source](two-block-covariant-kinetic.md), and [canonical joint-model source](coherent-block-stability.md) were read. The review checks all eighteen numbered equations of the heat source and the passage from its actual compact-core form input to its local physical Dirichlet trace conclusion.

**Verdict: passed.** The two-stage heat argument proves the stated local two-block bound, with the scalar allowance \(802(N^2-1)/r^2\), the complete fast excitation factor, and full ordinary canonical internal block traces. The actual form inequality is a separately established input; this review does not replace the geometric, radial-frame, and supercharge audit of that input.

The positive-kernel step was independently reviewed by the separate `trace_kernel_audit` agent, including a second kernel subreview. That reviewer read the completed source and confirmed the positive sandwich, complementary direct-integral kernel identity, compressed partial trace, and joint-form limit. No mathematical correction to the completed heat argument was required. Inline mathematical delimiters, the bracket command in equation (14), and the canonical joint-model section link were corrected during review without changing a mathematical statement.

## Actual form input

The uniform patch consequence (20) of the canonical connection source gives exactly equation (4) of the heat source after dropping the nonnegative normal mass. At each center the amplitude cap is the common constant \(M\), while the local gap parameter is \(\rho(C)=|c_1-c_2|-6M\ge r\). The internal coefficient can be reduced to \(1/4\) because the complete canonical internal BFSS Hamiltonian is nonnegative on its full Hilbert space. This uses the coherent Hamiltonian, including its internal kinetic, quartic, Yukawa, and positive mass terms.

The actual physical tube retains its injective branch hypothesis and normal cutoff. Kato transport can turn the latter into an internal-coordinate-dependent fast domain. The source first applies the compact-core form comparison on that actual domain. Only the comparison form is then enlarged by zero extension to the complete fast bundle over \(\mathcal C_R\times\mathcal A_M\). Thus no injectivity statement on the enlarged product is needed or inferred.

Residual block equivariance is removed only for the upper bound. In particular, the ensuing internal traces include charged internal sectors. Replacing them with singlet traces would require an additional argument and is not part of this theorem.

## Excitation and multiplicity

The parameter conditions give \(M/r\le1/58\). The bosonic gap is supplied by the actual normal Hessian estimate in the connection source. The fermionic square estimate uses the thirty-six unordered spatial pairs and gives a curvature norm at most \(144M^2<r^2/2\). Therefore both excitation gaps are at least \(r/\sqrt2\).

There are \(16n_1n_2\) real normal bosons and the same number of complex cross-fermion modes. Retaining \(N_{\rm b}/4\) and the whole \(F_{\rm exc}\) gives precisely

\[
\mathfrak F_{\beta,r}
=\left(\frac{1+e^{-\beta r/\sqrt2}}{1-e^{-\beta r/(4\sqrt2)}}\right)^{16n_1n_2}.
\]

This counts all excitations. The remaining sixteen real relative-center fermions contribute \(256\). Internal fermion multiplicities remain inside the internal traces and are not counted again in this factor.

## Positive diagonal kernel

At finite fast Hermite rank, \(\mathscr A\) differentiates only the center variable and is a direct integral in the internal coordinate. Conversely, \(\mathscr B\) differentiates only the internal variable and is a direct integral in the center. This structure requires the product comparison domain introduced before equation (9).

Neither separate heat operator is required to be trace class on the joint Hilbert space. The correct Golden–Thompson quantity is the positive sandwich

\[
\operatorname{Tr}\bigl(e^{-\beta\mathscr A/2}e^{-\beta\mathscr B}e^{-\beta\mathscr A/2}\bigr)
=\|e^{-\beta\mathscr B/2}e^{-\beta\mathscr A/2}\|_{\rm HS}^2.
\]

Writing the half-time product kernel and using its squared Hilbert–Schmidt norm permits Tonelli before either semigroup composition. Integration in the two complementary variables then gives the diagonal expression (11). This does not assume trace-class cyclicity for the unsymmetrized product.

For each fixed internal coordinate, unitary center transport and the scalar center mass imply operator-norm domination by the scalar center Dirichlet kernel. The source's citation to [Güneysu, Theorem 2.11](https://arxiv.org/pdf/1109.0151) supports the vector-bundle Feynman–Kac formula; Theorem 2.13 in the same paper states the corresponding semigroup domination. A self-adjoint heat kernel has a positive semidefinite diagonal: its half-time factorization is an integral of \(K K^*\). Consequently the norm estimate implies the operator order in (12).

The internal diagonal kernel is also positive semidefinite, although its individual matrix entries need not be positive. For finite positive matrices \(0\le P\le kI\) and \(Q\ge0\),

\[
\operatorname{tr}(PQ)=\operatorname{tr}(Q^{1/2}PQ^{1/2})\le k\operatorname{tr}Q.
\]

Applying this inequality to the two diagonal kernels proves (13). No positivity of a fermionic time-ordered path weight or commutation of the two diagonal matrices is used.

## Internal trace and oscillator

At each fixed center, the second Golden–Thompson step splits the canonical internal Hamiltonian from the positive fast multiplication operator. The latter acts only on normal bosons and cross fermions, and as the identity on internal fermions. The partial fast trace therefore produces the scalar multiplication factor in (14), while leaving the complete internal matrix heat operator intact.

The same statement holds after every chosen Hermite compression. Fiber min–max bounds the finite compressed heat trace by the full fast heat trace, uniformly in the compression. An uncompressed partial-trace estimate for a general operator mixing internal and fast fermions would not suffice for this step; the exact tensor-factor separation present here is essential.

The internal Dirichlet trace can first be kept on \(\mathcal A_M\). Enlarging to the complete internal coordinates then gives equation (16), since the canonical internal Hamiltonian is a sum of independent block Hamiltonians. These are ordinary full block traces with ambient coupling \(1/N\), not coupling \(1/n_s\), and inverse temperature \(\beta/4\). At positive mass they are finite. A rank-one internal block contributes one.

In the nine orthonormal relative-center coordinates, the kinetic and mass coefficients are \(1/(2N)\) and \(Nm^2/2\). Their oscillator frequency is consequently \(m\), yielding \([2\sinh(\beta m/2)]^{-9}\). Scalar Dirichlet enlargement proves (17). Combining the factors gives equation (18) with no additional label factorial or internal fermion dimension.

## Joint closure

The fixed isotropic total-Hermite projections are intrinsic to the Euclidean reference fast fibers. Orthogonal center transport preserves them, and the canonical internal derivatives commute with them because the reference fiber is independent of the internal coordinate. Local bundle transitions may depend on the center, but preserve these same projections.

On compact center and internal parameter patches, the actual fast quadratic form is uniformly equivalent, up to an additive constant, to a fixed isotropic oscillator form. Hermite convergence therefore holds in that fast form norm as well as in the center and internal derivative norms. Finite Hermite sums with compact smooth base coefficients exhaust the combined comparison form, not merely its separate pointwise fibers. Radial fast cutoffs and base partitions of unity give the corresponding compact-core approximation.

The source first uses relatively compact Dirichlet base exhaustions, so no uniform upper bound on the oscillator frequencies at unbounded center separation is required. The compression-independent heat estimate passes to the full fast space through strong convergence of the embedded Galerkin semigroups and lower semicontinuity of the positive trace. Increasing the base exhaustions then gives the stated product-domain Friedrichs realization.

The comparison is a densely defined sum of nonnegative closed forms. Its relation to the physical Dirichlet closure also follows directly from the uniform compact-core inequality: a sequence Cauchy in the shifted physical form norm is Cauchy in the comparison form norm after the coordinate isometry and zero extension. Closedness places its limit in the comparison domain and preserves the inequality. This justifies min–max and the physical heat bound beyond relatively compact tube cores, without assuming a new geometric estimate at infinity.

## Scope

The resulting theorem applies for positive \(m\) and \(\beta\) to the stated chosen injective two-block normal tube. Its separation requirement and scalar error are independent of the regulator mass. The physical internal amplitude bound and normal cutoff remain hypotheses even though the comparison trace uses complete internal and fast spaces.

The theorem supplies neither a comparison between full and singlet internal traces nor control of the mass dependence of the full internal traces on its right side. It also supplies no injective collision cover, multiblock recurrence, localization sum, multiplication-weighted full Gibbs estimate, mass-uniform physical energy bound, or prescribed rank-first limit. These limitations agree with the source and with the fixed regulator and limit order in the problem.
