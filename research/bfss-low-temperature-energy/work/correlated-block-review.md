# Correlated block review

The complete [momentum localization](momentum-localization.md) and [correlated block entropy](correlated-block-entropy.md) proofs pass independent review. The localized unitary family retains every initial fermion-singlet label, and the exact separated-block isometry accepts its boson–fermion correlations. The new angular estimate controls the terms that no longer have Gaussian factorization. The resulting mean-energy coefficient is

\[
c_{\rm corr}=\frac{27}{4}-\frac1{100}=\frac{337}{50}.
\]

The improved entropy and pressure lower bounds follow with the prescribed rank-first order. They do not prove existence of a full thermal limit, the target exponent, or its coefficient.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), both source notes, and the relevant previously reviewed [unitary trial](unitary-momentum-trial.md), [unitary quartic estimate](unitary-quartic-control.md), and [multi-block construction](multi-block-entropy.md) were inspected. A second independent reviewer checked the localization theorem, including its moment and derivative consequences. This review adds no numerical evidence or canonical edit; the claims below are algebraic and form-theoretic checks.

## Propagation and localization

For a traceless Hermitian color matrix \(t\) with eigenvalues \(\lambda_a\), diagonalizing one real gamma matrix and resolving the adjoint root planes gives

\[
\|B_I(t)\|=8\sum_{a<b}|\lambda_a-\lambda_b|.
\]

Each of the sixteen real flavors contributes root-plane eigenvalues \(\pm(\lambda_a-\lambda_b)/2\). The even bilinears commute across these planes and flavors, so the full Clifford space realizes the extremal sign choices. In particular, for \(t_v=vv^*-1/n\), the only nonzero eigenvalue differences have absolute value one and occur \(n-1\) times. Hence \(\|B_I(t_v)\|=8(n-1)\).

Every subgradient of either \(\|X_1\|_{\rm op}\) or \(\max_I\|X_I\|_{\rm op}\) is a convex combination of signed rank-one traceless projectors in the appropriate matrix slot. Consequently the symbol in the moving-cutoff calculation has norm at most \(8(n-1)\), and the speed is

\[
v_n=\frac{8(n-1)}{n\omega}\le\frac8\omega.
\]

This argument covers repeated extremal eigenvalues and the unavoidable absolute-eigenvalue tie at rank two. It needs no smooth eigenvector choice. The first-order system has the continuity equation used in the source, and integration by parts against an increasing function of \(f-r-v_n\tau\) gives a nonpositive derivative. Weak derivatives of the Lipschitz norm suffice. Schwartz approximation then proves the tail inequality for arbitrary square-integrable data. For the non-strict threshold version, the correct limit is \(r_k\uparrow r\).

The complex-sphere net has at most \(9^{2n}\) points, and the Gaussian scalar variance is at most \((2n\omega)^{-1}\). Applying the scalar tail at threshold \(r/2\) therefore gives exactly

\[
2L\exp\left[n\left(2\log9-\frac{\omega r^2}{4}\right)\right],
\qquad L=1\text{ or }9.
\]

At \(r=6/\sqrt\omega\), the decay exponent is \(9-2\log9>0\). The bound is uniform on the entire fermion-label unit sphere, which is necessary for the Gram estimate.

The invariant cosine/sine partition preserves the singlet sector. Interpret its localized Hamiltonian matrices as quadratic-form compressions when the cutoff is Lipschitz. Positivity on singlets and the IMS identity imply

\[
0\le A_n\le B_n+e_n1,
\qquad
(1-\delta_n)1\le G_n\le1,
\qquad
e_n=\frac{\pi^2(1-1/n)}{8n\ell^2}\delta_n.
\]

The polar map \(K_n=\eta J_nG_n^{-1/2}\) is an exact isometry. Since \(A_n\ge0\),

\[
\frac1{M_n}\operatorname{Tr}(A_nG_n^{-1})
\le\frac{M_n^{-1}\operatorname{Tr}B_n+e_n}{1-\delta_n}.
\]

This trace inequality does not require commuting \(A_n\) and \(G_n\). It preserves the mean-energy improvement with exponentially small overhead and requires no absolute bound on the discarded Yukawa energy.

The additional all-nine-matrix moment bound follows from stochastic tail domination. The derivative estimate also checks: position derivatives commute with the constant-coefficient propagator, and

\[
n^2\omega^2\sqrt{\mathbb E|X|^4}\,\delta_n^{1/2}
=\frac{n\omega}{2}\sqrt{D(D+2)}\,\delta_n^{1/2},
\qquad D=9(n^2-1).
\]

For the block argument, the weaker one-matrix cutoff suffices. It commutes with every transverse derivative and radius multiplication, so the required transverse kinetic and radius bounds survive polar normalization directly.

## Exact block embedding

For \(f=n/N\), the change \(A=f^{1/3}Y\) multiplies the internal kinetic, quartic, and Yukawa operators by the same factor. The exact relation is

\[
H^{\rm internal}_{n;N,m}\cong f^{1/3}H_{n,mf^{-1/3}}.
\]

The imported unitary energy estimate requires \(mf^{-1/3}\le1\). At each fixed finite partition with positive limiting fractions, this is ensured by taking a sufficiently small fixed mass before the rank limit. The resulting normalized internal energy is

\[
c_{\rm corr}\sum_i f_i^{7/3}
+\frac98m^2\sum_i f_i^{5/3}+o(1).
\]

Polar-normalized block vectors remain genuine block singlets. Relative central gauge transformations act trivially on their adjoint coordinates and internal fermions; the balanced cross sea has trivial character as in the original construction. Thus the full reduced vector has the required stabilizer invariance. The associated-bundle isometry applies to these vector-valued functions, including their internal boson–fermion correlations.

The partial-Vandermonde harmonicity and its integration-by-parts identity also apply to arbitrary vector-valued reduced functions. Longitudinal cutoffs separate the block spectra by a fixed gap, so extension by zero creates no collision-boundary term. The exact image dimension is \(\prod_iM_{n_i}\), and the uniform density has eigenvalues \((\prod_iM_{n_i})^{-1}\).

## Correlated angular term

The old Gaussian angular formula cannot be applied to the correlated internal vectors. The replacement split in the source is sufficient. Write the transverse coordinates as \(h+z\), with \(h\) block diagonal and the scalar cross Gaussian in \(z\) independent of the fermion-valued block function \(v(D,h)\). A cross color generator maps the block-diagonal color space into the cross space. Its orbital derivative therefore has exactly the three pieces listed in the source: internal coordinate against cross derivative, cross coordinate against internal derivative, and the cross-space orbital derivative.

For the first two pieces, independent centered cross covariances eliminate spatial cross terms even when \(v\) correlates all internal spatial directions. The full adjoint Casimir gives

\[
\sum_t\|A_tF\|^2\le N^2w^*\langle|h|^2\rangle,
\qquad
\sum_t\|B_tF\|^2\le R^{-1}\langle|\nabla_hv|^2\rangle.
\]

For the third piece, the compressed color map remains skew. The eight Gaussian derivative metrics add, giving at most \(2\kappa_{\mathfrak m}N(N^2-1)\). These estimates remain valid after integrating over longitudinal variables; no normalized conditional state is differentiated.

The boson–fermion orbital cross term need not vanish. Applying the two Hilbert-space norm inequalities stated in the source and the full fermion Casimir bound gives exactly

\[
\frac{\langle T_{\rm orbit}\rangle}{N^2}
\le\frac1{R^2}\left[
3w^*\frac{\langle|h|^2\rangle}{N}
+\frac3R\frac{\langle|\nabla_hv|^2\rangle}{N^3}
+6\kappa_{\mathfrak m}(1-N^{-2})+72
\right].
\]

The retained radius and kinetic bounds are respectively \(O(N)\) and \(O(N^2)\), so the squared gradient is \(O(N^3)\). With \(w^*=O_K(R)\) and bounded \(\kappa_{\mathfrak m}\), the angular contribution is \(O_{K,\boldsymbol f}(N^2/R)\). This argument controls the complete correlated orbital derivative.

## Interface term

The leading cross quadratic cancellation and its remainder depend on the internal longitudinal matrices only through their traces and squared radii. Tracelessness removes the linear shifts without a parity assumption. The exact remainder in the source is therefore unchanged.

For unequal transverse indices, condition on all internal variables and integrate the independent cross Gaussians. The internal quartic is retained exactly: its interference with the pure-cross commutator has zero expectation, and every odd-cross contribution vanishes. The two mixed commutator squares satisfy

\[
\mathbb E_z\|[h_I,z_J]\|^2\le R^{-1}\operatorname{Tr}h_I^2.
\]

Each internal transverse matrix occurs fourteen times in the ordered-pair sum. Multiplication by the physical coefficient \(N/4\) gives the stated bound \((7N/(2R))\langle|h|^2\rangle\). The squared bilinear-form expectation is increasing in each positive Gaussian covariance. Replacing the cross covariance by the larger full adjoint covariance \((2NR)^{-1}1\) gives the pure-cross bound \(7(N^2-1)/R^2\), including paths through three distinct blocks.

Every Yukawa term linear in a cross boson vanishes by cross Gaussian centering, even with correlated internal fermions. A transverse block matrix acting on the fixed cross sea has the spin factor \(\operatorname{Tr}(\Gamma^I\Gamma^1)=0\). The longitudinal sea contribution is already in the quadratic cancellation. The full internal correlated Yukawa gain is consequently retained. The remaining relative-center and regulator estimates coincide with those of the original embedding.

## Counting and coefficient

The improved internal energy is a mean bound for the uniform singlet mixture, not a uniform compression bound on every vector. The source correctly uses positivity and the density bound \(\rho\le1/M\): if \(\operatorname{Tr}\rho H\le EN^2\), then

\[
\operatorname{Tr}1_{[0,uN^2]}(H)\ge M(1-E/u),\qquad u>E.
\]

The constant retained fraction has no effect on normalized logarithmic rank. The exact fermion entropy limit and Gibbs variation therefore yield the stated entropy and pressure lower envelopes.

For equal fractions, the trial pair is \(s_F/K\) and \(c_{\rm corr}/K^{4/3}\). The choices

\[
K=\lfloor(c_{\rm corr}/u)^{3/4}\rfloor+1,
\qquad
K=\max\{1,\lceil(4c_{\rm corr}\beta/(3s_F))^3\rceil\}
\]

give the displayed rounded bounds and the pressure coefficient \(27s_F^4/(256c_{\rm corr}^3)\). The improvement factors \((675/674)^{3/4}\) and \((675/674)^3\) check. Every partition, cutoff, and separation remains fixed during the rank limit; separation is chosen first, and then mass is made small enough to control \(m^2R^2\).

During review the authors corrected a missing display delimiter, restored inline mathematical delimiters, specified form compressions for Lipschitz cutoffs, and corrected the direction of the non-strict threshold limit. These changes do not alter the theorem. No unresolved mathematical defect was found in the two reviewed constructions.
