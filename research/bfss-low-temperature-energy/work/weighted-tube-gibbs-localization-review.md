# Weighted tube Gibbs localization review

This independent audit read [weighted tube Gibbs localization](weighted-tube-gibbs-localization.md) in full, including the sharpened relative derivative of the fermionic row parameter and the separate mass comparison. The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The actual heat constant was checked against [weighted normal geometry](weighted-normal-geometry.md#actual-weighted-heat-bound), the pressure lower bound against [correlated block entropy](correlated-block-entropy.md#consequence), and the rank-uniform fixed-mass energy input against [pressure compactness](pressure-limit.md#consequence-for-compactness).

**Result: pass.** The source gives genuine position probabilities in the original singlet Gibbs state. Its cutoff, Dirichlet-domain, entropy, IMS, and limit arguments are valid. The final binary-entropy refinement also passes and improves the fixed-row-bound rate to \(O(N^{-3})\). No global thermal limit or canonical internal heat factorization is inferred.

## Relative derivative and cutoff

The supplied normal projection is 2-Lipschitz and its normal residual is 3-Lipschitz. The operator norm maximum is 1-Lipschitz in the ambient Hilbert–Schmidt norm. Together with the gap Lipschitz constant \(\sqrt2\), these give the source's bounds on \(\rho\) and \(a(Y)/\rho\).

For an inverse-square row \(r_a\), a unit Cartan derivative changes each gap by at most \(\sqrt2\). Hence

\[
|\nabla_Cr_a|\le2\sqrt2\sum_b\omega_{ab}^{-3}
\le2\sqrt2 r_a^{3/2}.
\]

Maximization and composition with the normal projection give \(|\nabla_Xr_*|\le4\sqrt2 r_*^{3/2}\). All derivatives are almost-everywhere derivatives of locally Lipschitz gauge-invariant functions; local eigenvalue labels cause no difficulty.

The positive-sum refinement for \(\kappa\) is correct. Each inverse gap is at most \(\sqrt{r_*}\), so

\[
|\nabla_CR_{pq}|\le2\sqrt2\sqrt{r_*}R_{pq},
\qquad
|\nabla_C\omega_{pq}^{-1}|
\le\sqrt2\sqrt{r_*}\omega_{pq}^{-1}.
\]

The product rule, maximization, and projection therefore give
\(|\nabla_X\kappa|\le6\sqrt2\sqrt{r_*}\kappa\), with no division by a possibly zero row sum. This also covers the empty row at \(N=2\).

On the nonzero derivative sets of the product cutoff, \(r_*\le2L\). The three derivative contributions are bounded respectively by

\[
\frac{16\sqrt2}{\varepsilon_*}\sqrt L,
\qquad16\sqrt L,
\qquad24\sqrt L.
\]

The last bound uses \(\kappa\le\kappa_0\) on its transition interval; replacing it by a rough absolute derivative would lose the improvement. Thus \(D_L=(16\sqrt2/\varepsilon_*+40)\sqrt L\) is correct.

The zero-extension argument also passes. A bounded sequence in the nonzero cutoff support has a positive lower root gap and a strict margin inside the injective normal cone. Orthogonality gives \(|X|^2=|C|^2+|Y|^2\), so its bases stay bounded. Compactness of the diagonalizing unitary group then puts every finite support limit inside the original open normal image. There is no jump at its boundary, and the uniform weak-gradient bound extends to the full ambient space.

## Actual form domain

The sine/cosine partition has \(\chi_0^2+\chi_1^2=1\) and

\[
\sum_j|\nabla\chi_j|^2=\frac{\pi^2}{4}|\nabla\sigma_L|^2.
\]

The physical kinetic coefficient \(1/(2N)\) consequently gives \(W_L\le\pi^2D_L^2/(8N)\). Every potential, including the matrix-valued Yukawa term, commutes with the scalar cutoffs. The compact-core IMS identity extends to the regulated form by the bounded Lipschitz multiplier argument; equivalently, the supercharge form controls the bounded cutoff commutators.

The source verifies the required mapping into the actual Dirichlet form domain instead of inferring it from a support picture. For a compact core vector, \((\chi_1-\eta)_+\) has compact support strictly inside the localized open region. The truncations converge in the kinetic form because the weak gradient of \(\chi_1\) vanishes almost everywhere on its zero set. The potentials are bounded on the original compact support. Smooth approximation and gauge averaging establish the Dirichlet property there; core approximation and bounded multiplier continuity extend it to the complete form domain. The moving support boundary introduces no unproved boundary regularity assumption.

## Entropy and IMS

The map \(V\psi=(\chi_0\psi,\chi_1\psi)\) is an isometry. Binary pinching of \(V\varrho V^*\) gives \(\tau_0\oplus\tau_1\), whose entropy is

\[
h(p)+\sum_jp_jS(\varrho_j).
\]

Pinching is the equal mixture of the identity and one unitary conjugation. Its entropy lies between \(S(\varrho)\) and \(S(\varrho)+\log2\). The Gibbs entropy is finite by the assumed finite heat and energy traces. Normalized spectral Gibbs truncation has convergent entropy; lower semicontinuity then supplies the finite upper entropy bound after pinching. Concavity gives the lower bound. Thus all nonzero-weight conditional entropies are finite, as the source claims.

The actual Dirichlet and global forms are nonnegative. Summing IMS over the Gibbs spectral decomposition gives finite conditional energies and

\[
\sum_jp_jE_j\le E+\delta.
\]

Gibbs variational applied separately to the two conditional states yields

\[
\log Z-\beta\delta
\le h(p)+(1-p)\log Z+p\log Z_\Omega.
\]

Consequently \(p(\log Z-\log Z_\Omega)\le h(p)+\beta\delta\). This is the necessary link from a local Dirichlet heat bound to a global Gibbs probability. It uses neither commutation of the cutoffs with the Gibbs density nor identification of a local trace with a probability. If the localized space is zero, the domain mapping forces \(p=0\), handling that endpoint correctly.

## Physical heat and pressure input

The localized region has row bound \(r_*<2L\) and fermion condition \(\kappa<2^{-18}\). Substitution into the actual weighted heat theorem gives exactly

\[
\log Z_\Omega
\le\left(32818\beta+\frac{1024}{\beta^2}\right)NL
+(N-1)\left[\log256-9\log\left(2\sinh\frac{\beta m}{4}\right)\right].
\]

This theorem includes the physical metric, connection, quotient, and all fast excitations, so it is the Dirichlet partition function appropriate to the entropy lemma.

The positive pressure lower envelope in the correlated-block source gives the stated \(p_*(\beta)>0\). Its nested lower-limit assertion implies an eventual bound \(\log Z\ge c_\beta N^2\) for each fixed sufficiently small positive mass, with \(c_\beta=p_*(\beta)/4\). No full-sequence pressure limit is needed. The rank threshold can depend on the fixed mass, while \(c_\beta\) does not.

For \(L_N=o(N)\), the local heat logarithm is \(o(N^2)\) at fixed mass. Thus \(G=\log Z-\log Z_\Omega\ge c_\beta N^2/2\) eventually. The direct \(h(p)\le\log2\) estimate would give \(2\log2/(c_\beta N^2)+\beta\pi^2d_*^2L/(4c_\beta N^3)\); the final source retains the binary entropy to improve this.

The final sharper entropy step is also valid. The binary variational identity gives

\[
h(p)-\frac G2p\le\log(1+e^{-G/2}).
\]

Combining this with \(pG\le h(p)+\beta\delta\) yields

\[
p\le\frac{2[\beta\delta+\log(1+e^{-G/2})]}G
\le\frac{\beta\pi^2d_*^2}{2c_\beta}\frac L{N^3}
+\frac{4e^{-c_\beta N^2/4}}{c_\beta N^2}.
\]

Here \(\delta=\pi^2d_*^2L/(8N)\). Thus fixed \(L\) gives \(O_\beta(N^{-3})\), and the same \(L_N=o(N)\) region is excluded. The displayed constants are independent of the small positive mass; the eventual rank threshold remains mass dependent. No simultaneous mass-rank statement follows.

## Larger-region mass comparison

For every row with \(r_a\le L\), Cauchy–Schwarz gives \(\sum_{b\ne a}\omega_{ab}^2\ge(N-1)^2/L\). Summing and using centered joint eigenvalues gives

\[
|X|^2\ge|C|^2\ge\frac{(N-1)^2}{2L}.
\]

The actual form inequality \(H_{N,m}\ge Nm^2|X|^2/2\) bounds the Gibbs radius moment by \(2N E_{N,m}(1/\beta)/m^2\). Markov's inequality therefore gives exactly

\[
\operatorname{Tr}(\varrho\mathbf1_{\mathcal R_{N,L}})
\le\frac{4N E_{N,m}(1/\beta)L}{m^2(N-1)^2}.
\]

The referenced fixed-mass energy bound is uniform in rank, so this is \(O_{\beta,m}(L/N)\). It excludes the larger region for every fixed positive mass and \(L=o(N)\), without the weighted fermion condition or the smaller cone margin. Its constant is not uniform as mass vanishes. The source correctly presents entropy localization as the sharper probability rate under stronger geometric hypotheses, rather than claiming a new qualitative exclusion supplied only by entropy.

## Scope

The observables are gauge-invariant multiplication indicators in the original full-singlet Gibbs state. Neither estimate asserts concentration near commuting configurations or identifies a unique complementary phase. The results preserve the prescribed rank-first order and do not establish a global heat upper bound, full-sequence energy limit, mass-uniform energy bound, or the target low-temperature law.
