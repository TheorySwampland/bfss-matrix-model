# Slow Gaussian review

The complete [slow Gaussian entropy theorem](slow-gaussian-entropy.md) passes independent review. Its actual singlet compression retains the distinguished-matrix oscillator, the comparison trace has the stated constant, and the entropy estimate applies to arbitrary finite-energy density matrices on the reduced Hilbert space. Slow–fermion entanglement and multiple slow envelopes cause no omitted entropy term. A second reviewer independently checked the heat-trace, infinite-dimensional entropy, and ordered-limit arguments.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), source note, and preceding [adaptive Gaussian review](adaptive-gaussian-review.md) were inspected. This result concerns one shared conditional pure Gaussian field and its stated form closure. It does not bound the full BFSS heat trace or spectral entropy.

## Isometry and form domain

The torus-fixed fermion space is constant in the ordered diagonal frame. The scalar transverse Gaussian is torus invariant, and multiplication by it followed by the Vandermonde and orbit factors therefore defines a single linear map on the whole reduced Hilbert space. The coarea formula and pointwise normalization give an exact isometry, including for off-diagonal slow-coordinate density kernels. The nonzero spectrum of an arbitrary density matrix is preserved.

On compact subsets of the regular chamber, positive smooth covariance fields have bounded covariance, inverse covariance, and all derivatives needed here. Their differentiated Gaussian factors have finite polynomial moments. Thus compactly supported smooth reduced vectors map into the physical quadratic-form domain, including the inverse-gap orbital terms. This gives a dense initial form domain.

The pulled-back physical form is closable. Indeed, a Cauchy sequence in its form norm maps under the isometry to a Cauchy sequence in the closed physical form norm. Its Hilbert-space limit remains in the closed isometric range. Restricting to the closure of the specified core is legitimate even if no larger characterization of collision-boundary behavior is known. The review makes no claim that every physically admissible boundary value belongs to that closure.

## Positive compression

The flattened radial kinetic form has no scalar Vandermonde potential. For any orthonormal direction on the trace-free eigenvalue hyperplane,

\[
\int b_\lambda\,\partial b_\lambda\,dY=0
\]

because the conditional Gaussian is real and normalized. Expanding the full vector-valued derivative therefore gives

\[
\int|\partial(b_\lambda f)|^2\,dY
=|\partial f|^2+\|\partial b_\lambda\|_{L^2(dY)}^2|f|^2
\ge|\partial f|^2.
\]

The fermion frame is fixed. All parameter dependence of its vector is part of \(f\), so this inequality does not discard an uncontrolled fermion connection. The remaining exact gauge-orbit kinetic terms are positive squares.

The ordered root gaps have a fixed sign. Hence the background fermion excitation polarization and the root number operators can be chosen independently of \(\lambda\). The root number operators commute with the torus and with one another. Their spectra lie in \(\{0,\ldots,16\}\), so the reviewed scalar inequality is also a fiber operator inequality:

\[
\frac{4(\sigma-\omega)^2}{\sigma}+\omega\widehat n
\ge\frac{\sigma}{4}\widehat n.
\]

The quartic expectation is a scalar on the fermion fiber and obeys \(28N^2A^2\). The independent centered Cartan Gaussian adds nonnegative quartic variance and kinetic energy. The transverse Yukawa compression is zero for each arbitrary vector \(f(\lambda)\), because that vector is independent of \(Y\) and the conditional Gaussian is centered. No independence between \(\lambda\) and the fermions is needed.

Retaining the full distinguished-matrix mass term gives

\[
H_b\ge\mathcal K_{b,m}
=L_m\otimes1+\frac14K_\sigma(\lambda)+28N^2A(\lambda)^2\,1,
\qquad
L_m=-\frac{\Delta_\lambda}{2N}+\frac{Nm^2}{2}|\lambda|^2.
\]

All right-hand terms are nonnegative. The inequality holds on the core and extends to the stated closure: a sequence Cauchy in the physical pulled-back form norm is Cauchy in the comparison form norm. The comparison oscillator consequently has its Dirichlet form realization on the chamber. This is an actual compression inequality, without a frozen-fiber scalar error.

## Fiber and complete trace

The full fermion mode count is

\[
16\binom N2+8(N-1)=8(N^2-1).
\]

Since every root number operator preserves the torus-fixed subspace, enlarging the comparison fiber trace to the complete fermion space is valid. The physical state itself is not replaced. With \(V=K_\sigma/4+28N^2A^2\), this gives

\[
\operatorname{tr}_{\mathcal F_N^T}e^{-\beta V}
\le256^{N-1}\exp\!\left[
N^2\left(-28\beta A^2+\frac{64A}{e\beta}\right)\right].
\]

The coefficient \(64\) includes both the sixteen fermion modes and the factor \(1/4\) in their effective frequencies. The scalar maximum is attained at \(A=8/(7e\beta^2)\), with value

\[
\max_{A\ge0}\left(-28\beta A^2+\frac{64A}{e\beta}\right)
=\frac{256}{7e^2\beta^3}.
\]

The complete comparison trace can be justified directly without any exponential operator-monotonicity claim. All number operators have a common occupation basis that also diagonalizes the torus action. The torus-fixed fiber is spanned by a subset of those occupation vectors. Each channel of the comparison operator is therefore a scalar Dirichlet oscillator plus a nonnegative locally bounded potential \(V_\eta(\lambda)\).

Along a scalar closed path, convexity gives

\[
\sum_\eta\exp\!\left(-\int_0^\beta V_\eta(\lambda_s)\,ds\right)
\le\frac1\beta\int_0^\beta
\sum_\eta e^{-\beta V_\eta(\lambda_s)}\,ds.
\]

The pointwise fiber bound controls the right side uniformly on the path. Multiplying by the positive oscillator path weight and integrating proves the required scalar-trace factor. The more precise integral form in the source is also the form Golden–Thompson inequality; in the scalar proof it follows by cyclic invariance of the integrated closed-path measure.

Nonnegative potential truncation and chamber exhaustion justify the construction for unbounded coefficients. The finite fermion dimension and scalar confining oscillator supply trace domination at fixed rank. Equivalently, comparison with that oscillator gives compactness of the form-domain embedding before using min–max. No finite-dimensional cutoff of the slow state is assumed.

Enlarging the scalar Dirichlet domain to the full trace-free hyperplane gives an oscillator of dimension \(N-1\), frequency \(m\), and trace \([2\sinh(\beta m/2)]^{-(N-1)}\). Consequently

\[
\operatorname{Tr}e^{-\beta H_b}
\le\operatorname{Tr}e^{-\beta\mathcal K_{b,m}}
\le256^{N-1}[2\sinh(\beta m/2)]^{-(N-1)}
\exp\!\left(\frac{256N^2}{7e^2\beta^3}\right).
\]

The first inequality follows from form ordering and min–max. This is the heat trace of the compressed trial Hamiltonian, not the unrestricted physical heat trace.

## Arbitrary-density entropy

If \(\rho\) has finite \(H_b\)-energy, positivity and form ordering give finite comparison energy. The Gibbs entropy inequality then applies even when \(\rho\) has infinite rank. One way to verify the domain point without presupposing finite entropy is to take its populations in an eigenbasis of \(\mathcal K_{b,m}\). Finite energy and finite Gibbs partition function bound the populations' Shannon entropy by their Gibbs cross-entropy. The von Neumann entropy cannot exceed that diagonal entropy, so it is finite and obeys the same bound.

The isometry preserves the density spectrum, and its pulled-back form preserves the physical energy on the stated closure. Thus, with \(u=N^{-2}\operatorname{Tr}(\rho H_b)\),

\[
\frac{S(\widehat\rho)}{N^2}
\le\beta u+\frac{256}{7e^2\beta^3}
+\frac{N-1}{N^2}
\left[8\log2-\log(2\sinh(\beta m/2))\right].
\]

This uses the entropy of the full quantum state. Neither a position-measurement entropy nor a conditional entropy is substituted for it.

Putting \(C_P=256/(7e^2)\), the optimum of \(\beta u+C_P\beta^{-3}\) is at \(\beta=(3C_P/u)^{1/4}\). Its value is

\[
C_Su^{3/4},
\qquad
C_S=\frac{4C_P^{1/4}}{3^{3/4}}
=\frac{16}{3^{3/4}7^{1/4}\sqrt e}.
\]

This equals the improved allocation constant in the adaptive Gaussian theorem. The finite-rank oscillator correction may have either sign; retaining its exact displayed value is valid.

## Slow marginal and ordered limit

The reduced slow marginal has \(L_m\)-energy \(E_s\le N^2u\). Zero extension from the chamber preserves its Hilbert-space spectrum and its Dirichlet quadratic form. The full-hyperplane oscillator entropy bound therefore yields

\[
S(\rho_s)\le\eta E_s-(N-1)\log(2\sinh(\eta m/2))
\le\eta E_s-(N-1)\log(\eta m).
\]

Taking \(\eta=(N-1)/E_s\) is legitimate because \(E_s\ge(N-1)m/2>0\). It gives exactly

\[
S(\rho_s)\le(N-1)\left[1+\log\frac{E_s}{(N-1)m}\right]
\le(N-1)\left[1+\log\frac{N^2u}{(N-1)m}\right].
\]

At fixed positive \(m\) and bounded energy density this is \(O(N\log N)\), irrespective of the number of slow envelopes or their entanglement with fermions. The observation about a hierarchy of block centers is correctly qualified: the tree identity \(\sum_v(c_v-1)=L-1\le N-1\) counts coordinates, but does not by itself prove a retained positive oscillator comparison for another interacting construction.

For fixed \(u,m>0\), the optimized inverse temperature is independent of rank. The oscillator correction divided by \(N^2\) tends to zero uniformly in the chosen Gaussian field and density. Taking the supremum over the stated class, then the rank upper limit, and finally the mass upper limit gives \(C_Su^{3/4}\). The slow marginal entropy density tends to zero in the same order. No thermal-limit existence or maximizing state is required.

The small-mass correction has size \(\log(1/m)/N\). It need not vanish on simultaneous sequences with \(\log(1/m_N)\) comparable to \(N\); the source correctly excludes that interchange. Its empty-class convention also makes the supremum statement well-defined when no state meets the energy constraint.

## Scope

The result removes the previous common-envelope and fixed conditional fermion-spectrum restrictions. Arbitrary slow-coordinate mixtures and slow–fermion entanglement are allowed within the fixed reduced Hilbert space. The remaining restriction is one shared pure conditional transverse Gaussian field. Different Gaussian labels at the same slow coordinate, normal-coordinate-dependent fermion factors, and non-Gaussian transverse states remain outside the comparison.

The proof and constants pass without correction. No upper bound for unrestricted BFSS entropy, pressure, or energy follows from the comparison alone.
