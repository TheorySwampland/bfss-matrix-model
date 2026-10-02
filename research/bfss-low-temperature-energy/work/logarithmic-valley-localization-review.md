# Logarithmic valley localization review

Independent full review of [logarithmic valley localization](logarithmic-valley-localization.md). All 28 numbered equations, the radial iteration, singlet form-domain extension, and same-mass trace comparison pass. The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The review also checked the original [global partition and gradient proof](cluster-global-control.md), the [fermion estimate](pressure-limit.md#fermion-estimate), [nonnegative Hamiltonian form](operator-audit.md#positivity), and the statement and normalization of the [bosonic heat theorem](bosonic-heat-bound.md#statement).

The result is a mass-independent two-domain localization with \(W_N\le\varepsilon_NH_{N,m}+C_N\), \(\varepsilon_N=2/(8N(N^2-1)-1)\), and \(C_N=O(N^{-2})\). Its heat comparison preserves the physical mass and evaluates the two local traces at \(\beta/(1+\varepsilon_N)\). It does not establish a mass-uniform comparison at the same inverse temperature, or control the remaining valley trace.

## Definition and gradient

Equations (1)–(5) use smooth invariant functions everywhere, including the origin, because \(\rho^2=R^2+N>0\). The cutoff profile is flat at its endpoints. The final two supports have strict scalar margins in their respective enlarged open domains, and those domains cover every configuration. The cutoff derivative formula in (5) includes the derivative of the moving threshold.

The improved gradient bound (9) was recomputed directly:

\[
\nabla(V/\rho)=\rho^{-1}\nabla V-V\rho^{-3}X,
\qquad X\cdot\nabla V=4V.
\]

Thus the cross term is negative, and its sum with the positive denominator-derivative square is

\[
\frac{V^2}{a^2\rho^6}(R^2-8\rho^2)\le0.
\]

The established bound \(|\nabla V|^2\le16NR^2V\), followed by \(a^2=32Nd\), gives exactly \(|\nabla u|^2/(2N)\le V/(4Nd)\). No division at \(V=0\) is needed. Separately, maximizing \(R^2/(R^2+N)^2\) gives the factor \(1/(4N)\) in (10).

In (11), the factor two multiplying \(\eta V\) comes from squaring the difference of the two gradients. Since \(\nabla t_N=(\Delta/\ell)\nabla y\), its contribution is at most \(K^2/(4N^2\ell^2)=D_N\). The estimate therefore accounts for the complete radius dependence, not only the variation of \(u\).

## Iteration

The proof of (12)–(16) keeps the full nonnegative physical form. On the support of \(g_j\), \(V\ge2a\rho\ge2aR\), so \(V+F\ge V/2\). This justifies \(E_j\le2q_m[g_j\psi]\). The complementary localized vector \(h_j\psi\) remains a physical singlet, and its full energy is nonnegative. The two-cutoff IMS identity therefore gives the required upper estimate on \(q_m[g_j\psi]\).

For \(j\ge2\), the current transition starts at \(u=2+(j-1)\Delta\), exactly where \(g_{j-1}\) has already reached one. The preceding cutoff hence controls the whole transition integral. At \(j=1\), the proof uses the unrestricted \(E_0\) directly. Both cases give the coefficient

\[
2\frac{K^2}{\Delta^2}\frac1{4Nd}
=2\eta=\lambda.
\]

The terminal input \(E_0\le q_m+aR_{\max}\|\psi\|^2\) follows from \(F\ge-aR\), together with nonnegative kinetic and mass terms. It is valid on compact core vectors and does not assume a global bound \(V\lesssim H_{N,m}\).

Iteration gives a coefficient of \(q_m\) equal to

\[
\frac{2(1-\lambda^j)}{1-\lambda}+\lambda^j
=\frac2{1-\lambda}
-\frac{1+\lambda}{1-\lambda}\lambda^j
\le\frac2{1-\lambda}.
\]

The simplification in (16) is therefore valid, including the contribution from the terminal \(E_0\). Nonnegativity of \(q_m\) is the correct justification.

## Shell and constant

Equations (17)–(19) form a smooth locally finite radial partition with two nonzero factors on each interval. Its squared derivatives sum to \(\theta'^2/h^2\) times \(|\nabla y|^2\); there is no additional factor from the two overlapping factors. Thus its exact IMS cost is at most \(K^2/(8N^2(\log2)^2)=A_N\). Every compact core vector meets finitely many shells.

On shell \(s\ge1\), one has \(y\ge(s-1)\log2\), while \(u\ge t_N\) on the final transition. The integer \(j_s\) in (20) is consequently small enough that \(g_{j_s}=1\) throughout this intersection. The rounding also gives \(j_s\ge3+(s-1)\log2/\ell\), hence

\[
\lambda^{j_s}\sqrt N\,2^{s+1}
\le4\sqrt N\,\lambda^3.
\]

The separately defined \(j_0=4\) obeys the same estimate. This verifies every shell index and the terminal factor in (21). Summing the individual estimates with \(\sum_s\|\varphi_s\Psi\|^2=\|\Psi\|^2\) and the radial IMS identity proves (22).

Multiplying (22) by \(2\eta\) and adding \(D_N\|\Psi\|^2\) reproduces all three terms of \(C_N\) in (6), without an extra shell number or shell entropy. With \(\Delta=2K\),

\[
\eta=\frac1{16Nd},\quad
\lambda=\frac1{8Nd},\quad
\varepsilon_N=\frac{4\eta}{1-\lambda}
=\frac2{8Nd-1}.
\]

The terminal term \(8\eta a\sqrt N\,\lambda^3\) is \(O(N^{-10})\); the radial-threshold term is \(O(N^{-2}\ell^{-2})\); the remaining term is \(O(N^{-5})\). Equations (6)–(8) and their rank orders are therefore correct. All estimates are independent of mass.

## Closed form

The added core justification also passes: bounded radial cutoff maps converge on the original compact core and hence on its closure; dominated convergence handles the mass norm. After radial localization, the mass potential is bounded on the enlarged compact support, so compact-core approximation proves density for the sum form at positive mass as well.

The proof first establishes the bound for compact invariant smooth vectors. Applying it to differences of core approximants makes multiplication by \(W_N^{1/2}\) continuous from the physical form norm to \(L^2\). Closedness of this multiplication operator identifies the limit with the actual product. This proves (7) on the complete closed domain, including at zero mass.

For each compact support, the strict scalar margins in (4) imply a positive Euclidean margin from the corresponding complement. Thus the localized core vectors belong to the actual Dirichlet cores. Their zero extensions remain physical singlets. Both local forms are nonnegative, and the inequality in (23), applied to differences, extends the localization map to their closed form domains. The \(L^2\) partition identity makes this map an isometry.

This argument neither assumes nor needs separate kinetic, quartic, and absolute Yukawa finiteness for arbitrary zero-mass form vectors. It uses those separate expressions only on the smooth core, followed by completion in the nonnegative full form. The caveat in the source is appropriate.

## Trace

For positive mass, the existing oscillator comparison supplies compact resolvent and finite heat trace of the full operator. Dirichlet restriction gives the corresponding local properties. The isometric form comparison in (23) implies

\[
\mu_k\le(1+\varepsilon_N)E_k+C_N,
\]

with the full direct-sum spectrum on the left. Rearranging this inequality gives the prefactor and inverse temperature in (24)–(25), with the correct direction. This uses min–max and scalar exponentials of ordered eigenvalues.

The extended-real zero-mass statement is also sound. If the direct-sum heat trace on the right is finite, its form embedding is compact. The bounded localization map and its \(L^2\) isometry then imply compactness of the full form embedding, after which the same min–max argument applies. If that right side is infinite, the inequality requires no spectral finiteness assertion.

The bulk domain lies strictly inside \(u>2\), so its full Hamiltonian dominates \(T+V/2\). Enlarging the scalar domain and retaining the entire fermion dimension \(2^{8d}\) proves (26). Quartic dilation changes the bosonic inverse temperature by \(2^{-1/3}\), as displayed. These statements hold uniformly in mass and also prove zero-mass bulk heat finiteness. Equations (25)–(27) therefore preserve the original physical mass and all coefficients of both local Hamiltonians.

The source correctly stops at a trace evaluated at \(\beta_N\). The estimates \(\beta-\beta_N=O_\beta(N^{-3})\) and \(e^{\beta C_N/(1+\varepsilon_N)}=1+O_\beta(N^{-2})\) are uniform in mass, but alone do not bound the change of the valley trace when its temperature is moved back to \(\beta\). No uniform thermal slope is inferred.

## Remaining valley

Equation (28) follows from \(V<a\rho(t_N+2\Delta)\), \(\rho=\sqrt N\sqrt{1+L^2}\), and \(y=\tfrac12\log(1+L^2)\). The coefficient is

\[
\frac{2a\sqrt N}{N^2}
=8\sqrt2\,\frac{\sqrt d}{N},
\]

and \(t_N+2\Delta=2+6\Delta+\Delta\log(1+L^2)/(2\ell)\). Both factors match the source. Since \(\sqrt d/N\le1\) and \(\ell\ge\log48\), the \(O((1+\log L)L^{-3})\) commutator estimate is uniform in rank.

This construction is compatible with the separate [fixed-partition obstruction](valley-ims-form-obstruction.md). In that counterexample \(u\) has a finite nonzero limit along an escape family; the new transition threshold instead tends to infinity with radius. The new estimate therefore does not contradict the failure of the old fixed cutoff.

The proof supplies the stated global localization and its own IMS control. It does not supply a heat bound inside the valley, eliminate the temperature change with a mass-uniform error, prove convergence of the rank or mass limits, or identify a low-temperature coefficient. Within this scope, no correction is required.
