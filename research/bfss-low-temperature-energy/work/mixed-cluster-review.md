# Mixed cluster review

The [mixed cluster entropy construction](mixed-cluster-entropy.md) passes independent review. Its entropy bound includes the mixed bosonic cluster entropy, the covariance argument allows anisotropy and complex entries, and the exceptional-root estimate is uniform under the stated \(o(N^3)\) incident-pair budget. The actual singlet support, fixed cluster density, and physical form-domain restrictions are essential. A separate reviewer independently checked the entropy weights, covariance lower bound, clean-path argument, graph deletion, and aggregate moment estimate.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and source note were inspected, together with the reviewed [slow comparison](slow-gaussian-review.md) and [pure cluster mechanism](root-cluster-review.md). No canonical source or theorem source was edited by this auditor.

## State and energy

Each cluster density is supported on its torus-fixed Hilbert subspace. This is stronger than commuting with the torus representation. With the separately torus-fixed fermion factor and the invariant pure Cartan Gaussian, the full spectral-coordinate map is therefore an exact singlet isometry on the indicated tensor-product Hilbert space. Coarea cancels the Vandermonde factor, and the ordered chamber fixes the Weyl multiplicity.

The isometry preserves the complete density spectrum. Product entropy is additive, and cluster entropy is bounded by the sum of its root marginal entropies. The root marginals need only be phase invariant as densities; their support need not be in a root charge-zero subspace. This weaker statement is sufficient for centering and for the covariance and oscillator entropy arguments.

The physical domain is the stated pulled-back form closure. Finite angular energy is not asserted for every abstract tensor-product density. Regular support and smooth torus-fixed core vectors justify the polynomial and orbital calculations; the hypotheses on moments and form approximation justify the stated passage to the closure. No new boundary condition at an eigenvalue collision is assumed.

Cluster densities and the Cartan factor are independent of the slow eigenvalues, so the flat radial derivative acts only on the slow–fermion factor. It retains the complete \(L_m\). The transverse Yukawa expectation is zero because the bosonic position means vanish and the bosonic state is independent of the fermions. Averaging the independent centered Cartan factor removes its interference with the off-diagonal commutator and leaves nonnegative variance.

The background fermion number operators are fixed in the ordered frame and commute with the slow gaps. The scalar root inequalities therefore hold pointwise as operator inequalities before taking the potentially entangled slow–fermion expectation. In particular, the unshifted root energies \(\varepsilon_e\) are nonnegative. Together with the full positive regulator, the exact comparison is

\[
E\ge E_s+\sum_e(\varepsilon_e+m^2s_e)+Q,
\qquad E_s,\ \varepsilon_e,\ Q\ge0.
\]

Here \(Q\) retains only the clean off-diagonal path contribution. The complete diagonal output and the squared sum of dirty paths are discarded as nonnegative quantities. Their individual cross terms are not assumed nonnegative or zero.

## Root entropy weight

In sixteen real coordinates, the uncertainty inequalities give

\[
t_es_e\ge16,\qquad
C_e\ge\frac1{8Nt_e}1_8,\qquad
\operatorname{Tr}C_e=\frac{s_e}{N}.
\]

These statements hold for arbitrary mixed root marginals. The complex covariance need not be isotropic or real.

For \(k=\sqrt{ts}/4\ge1\), \(r=k/t\), minimizing the unshifted quadratic root energy over the nonnegative gap gives

\[
\varepsilon r\ge k-\frac1k,
\qquad
\varepsilon r\ge\frac{kq^F}{16}.
\]

The second inequality remains valid with correlated slow gaps and fermion labels because it is applied before their joint expectation. The constants \(k,r,t,s\) are independent of the slow coordinate, as required by the state class.

An oscillator of frequency \(\sqrt{t/s}\) has expected energy \(2t\) in the root state. Its mean occupation per real mode is \((k-1)/2\), so Gibbs variation on the complete sixteen-mode oscillator gives

\[
S(\rho_e)\le16g((k-1)/2).
\]

This upper comparison does not impose a charge constraint on a root marginal. The bound \(g'(x)=\log(1+1/x)\le x^{-1/2}\) follows from \(\log(1+y^2)\le y\), so

\[
S(\rho_e)\le16\sqrt2\,\sqrt{k-1/k}.
\]

For the sixteen root fermion modes, subadditivity and concavity give \(S(\rho_{F,e})\le16h(q^F/16)\le8\sqrt{q^F}\). Combining the two inequalities yields exactly

\[
S(\rho_e)+S(\rho_{F,e})
\le16(2+\sqrt2)\sqrt{\varepsilon_e r_e}.
\]

The argument bounds marginal entropies; it does not assume that fermion roots or roots inside one bosonic cluster are independent.

## Anisotropic covariance and clean path

For independent roots in different clusters, the expected squared wedge is

\[
\mathcal W(C_e,C_f)
=\operatorname{Tr}C_e\operatorname{Tr}C_f-\operatorname{Tr}(C_eC_f).
\]

An isotropic claim such as \(C_e\ge r_e/(2N)\) would generally be false. The source instead uses two valid asymmetric bounds:

\[
\mathcal W(C_e,C_f)\ge\frac{7s_e}{8N^2t_f},
\qquad
\mathcal W(C_e,C_f)\ge\frac{7s_f}{8N^2t_e}.
\]

They follow from positivity of the linear functional \((\operatorname{Tr}C_e)1-C_e\) and the uncertainty lower bound on the other covariance. Averaging and applying the arithmetic–geometric mean inequality gives

\[
\mathcal W(C_e,C_f)\ge\frac{14}{N^2}r_er_f.
\]

Reverse orientation transposes a covariance and preserves its trace, positivity, and lower bound. Multiplication by the physical coefficient \(N/2\) therefore gives the claimed \(7/N\) weighted clean-path coefficient.

For two distinct paths with the same off-diagonal output, their cross term has the signed characters of a simple four-cycle on four distinct vertices. Every proper nonempty subset has nonzero torus weight. Independence of clusters and invariance of each mixed cluster expectation therefore annihilate the cross term unless all four edges lie in one cluster. A clean path excludes that possibility. The entire remaining dirty-path sum can be retained as a squared norm and then dropped. This proof works for mixed, complex cluster states; it needs neither real wavefunctions nor Wick contraction.

Consequently

\[
Q\ge\frac7N\sum_a\left[
R_a^2-\sum_{\mathcal C}R_{a,\mathcal C}^2
\right].
\]

## Deletion and bulk coefficient

At each vertex remove the incident edges of a cluster with maximum total incident weight. Let that maximum be \(M_a\). Since each cluster weight is at most \(M_a\),

\[
\sum_{\mathcal C}R_{a,\mathcal C}^2\le M_aR_a,
\qquad
R_a^2-\sum_{\mathcal C}R_{a,\mathcal C}^2
\ge(R_a-M_a)^2.
\]

After taking the union of the removed edge sets, every remaining weighted degree is at most \(R_a-M_a\). Cauchy–Schwarz gives

\[
\sum_{e\notin\mathcal E_*}r_e
\le\frac{N}{2\sqrt7}\sqrt Q.
\]

The selection uses weights, but its edge count is bounded by the maximum unweighted cluster degree at each vertex. Thus

\[
|\mathcal E_*|
\le\min\left\{\binom N2,\ N+\sqrt{NW_N}\right\}=A_N.
\]

This count is \(o(N^2)\) under \(W_N=o(N^3)\). The construction removes no more than \(N\) roots in the independent-root special case.

Cauchy–Schwarz on the nonexceptional entropy sum now gives

\[
\sum_{e\notin\mathcal E_*}
\bigl[S(\rho_e)+S(\rho_{F,e})\bigr]
\le\frac{16(2+\sqrt2)\sqrt N}{\sqrt2\,7^{1/4}}
X^{1/2}Q^{1/4}.
\]

With \(X+Q\le E\), the product is maximized at \(X=2E/3\), \(Q=E/3\). The resulting constant is

\[
C_M=\frac{16(2+\sqrt2)}{3^{3/4}7^{1/4}}
=\frac{16(2+\sqrt2)}{189^{1/4}},
\]

so the nonexceptional entropy is at most \(C_M\sqrt N\,E^{3/4}\).

## Exceptional entropy

The positive regulator in the energy comparison gives \(\sum_es_e\le E/m^2\). The distinguished-matrix mass term and the trace-free identity

\[
\sum_{a<b}(\lambda_b-\lambda_a)^2=N|\lambda|^2
\]

give \(\sum_e\langle\omega_e\rangle\le\sqrt{2ME/m^2}\), where \(M=\binom N2\). From the exact root energy formula, \(t_e\le\varepsilon_e+8\langle\omega_e\rangle\). Hence

\[
\sum_et_e\le E+8\sqrt{2ME/m^2},
\qquad
\sum_ek_e\le
\frac14\sqrt{\frac E{m^2}
\left(E+8\sqrt{\frac{2ME}{m^2}}\right)}
=K_{N,m}(E).
\]

For an exceptional set of size \(a\), entropy concavity gives

\[
\sum_{e\in\mathcal E_*}S(\rho_e)
\le16a\,g\!\left(\frac{K_{N,m}(E)/a-1}{2}\right).
\]

The argument of \(g\) is nonnegative because \(K_{N,m}(E)\ge\sum_ek_e\ge M\ge a\). Using \(g(x)\le1+\log(1+x)\), and adding at most \(16a\log2\) for the fermions, gives the displayed exceptional remainder. The function

\[
a\left[1+\log(1+K/a)+\log2\right]
\]

is increasing for positive \(a\), so replacing \(a\) by \(A_N\) is legitimate.

At fixed \(m,u>0\) and \(E\le N^2u\), one has \(K_{N,m}(E)=O_{m,u}(N^2)\). Therefore the exceptional entropy is \(o(N^2)\) whenever \(A_N=o(N^2)\), since \(x\log(1+C/x)\to0\) as \(x\downarrow0\). No extra logarithmic restriction on \(W_N\) is needed. In particular, the proof does not assume a uniformly bounded bosonic entropy per exceptional root.

## Total entropy and ordered limit

The retained slow oscillator yields the stated \(O_{m,u}(N\log N)\) entropy bound for the slow marginal. The Cartan fermions add at most \(8(N-1)\log2\). Subadditivity on the slow and fermion factors, and then on the fermion roots, combines these terms with the preceding root estimates.

All entropy manipulations are legitimate for the stated finite-moment, finite-energy class. A root's finite \(t_e,s_e\) gives finite oscillator comparison entropy; the finite number of roots then bounds every cluster entropy. The slow oscillator comparison gives finite slow entropy, and the full fermion space is finite dimensional. Product entropy and subadditivity therefore introduce no undefined difference of infinities. The exact spectral-coordinate isometry preserves the complete density entropy.

The resulting finite-rank bound is exactly equation (29) of the source, with the remainder in equation (30). Replacing \(W_N\) by a prescribed budget \(w_N=o(N^3)\) makes the remainder \(o(N^2)\) uniformly over the admissible densities at fixed mass and energy density. Since \(\sqrt N(N^2u)^{3/4}=N^2u^{3/4}\), division by \(N^2\), followed by rank first and then mass removal, gives \(C_Mu^{3/4}\).

The restrictions are explicit: cluster densities are independent of the slow coordinate and of the fermions, different clusters are independent, the density has genuine torus-fixed support before the lift, and the physical form-domain requirements remain in force. The result includes mixed bosonic entropy within this class. It supplies neither an adaptive mixed-field theorem nor an upper bound on the unrestricted BFSS spectrum.

No coefficient, normalization, graph-counting, or entropy defect was found in the complete source.
