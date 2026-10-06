# Ordered fermion dressing review

Lacia independently reviewed the complete [ordered derivation](ordered-fermion-derivation18.md), after reading the full [entry](../ENTRY.md), [problem](../input/problem.md), and [continuation instruction](continuation18.md). The established common sign-derivative filter, the block-traceless Clifford–color bound, the residual character cancellation, and the excitation Casimir estimate are taken from the completed [block fermion dressing](../work/block-fermion-dressing.md) and its [review](../work/block-fermion-dressing-review.md). The actual child-coordinate and supercharge convention is the one in [coherent curvature form](../work/coherent-curvature-form.md), equations (1)–(12).

A separate narrow [independent filter check](ordered-fermion-filter-check18.md) also passes the acute-polarization construction, derivative equation, and Fourier constant. That check gives a rational upper bound proving the Fourier coefficient variation is below \(12\), as well as the numerical value \(10.793210392980685\) for the displayed upper bound.

**Verdict: passed, with the explicit domain formulation below.** The extension to arbitrary Hermitian transverse block differences is valid, and the displayed constants \(81\), \(6561\), and \(629856\) are correct. The tentative closure sentence can be replaced by a proved closed-form statement on every open ordered domain with a fixed positive lower gap \(r\). Smoothness holds on the entire positive-first-difference region; a uniform form-domain claim on that entire region requires the separate weighted qualification below.

## Positive first difference

Write \(E=I_{16}\otimes e\). For a normalized eigenvector of \(\mathsf h\), the anticommutator identity gives

\[
2\lambda\langle S_0\rangle=2\langle E\rangle\ge2r.
\]

Thus \(\lambda\ne0\), and \(|\lambda|\ge r\) because \(|\langle S_0\rangle|\le1\). No commutativity between the \(D_I\) is needed. The path

\[
\mathsf h(t)=\Gamma^1\otimes e+t\sum_{I=2}^9\Gamma^I\otimes D_I,
\qquad 0\le t\le1,
\]

keeps the same anticommutator and gap. At \(t=0\), each sign has rank \(8h\); the same is true at \(t=1\).

On the negative subspace, \(A=-\mathsf h|_{\operatorname{ran}P}\ge r\). The compressed anticommutator is exactly

\[
A(PS_0P)+(PS_0P)A=-2PEP.
\]

Its integral solution is the one displayed in the source. It is strictly negative definite: for nonzero \(u\in\operatorname{ran}P\),

\[
\langle u,PS_0Pu\rangle
=-2\int_0^\infty
\langle e^{-tA}u,Ee^{-tA}u\rangle\,dt<0.
\]

Consequently

\[
\|P_0u\|^2
=\frac12\bigl(\|u\|^2-\langle u,S_0u\rangle\bigr)
>\frac12\|u\|^2.
\]

Equal ranks then put every principal angle below \(\pi/4\). At each background the projection difference is strictly less than \(1/\sqrt2\); the nonstrict bound is uniform over all allowed backgrounds. There need not be a uniform strict improvement when the transverse differences grow.

The principal square root \(U=(SS_0)^{1/2}\) is therefore defined globally and smoothly on \(e>0\), has eigenangles in \((-\pi/4,\pi/4)\), and obeys \(US_0U^*=S\). It equals the identity when all transverse differences vanish, even when the positive matrix \(e\) is not scalar. This proves the claimed extension beyond the small-internal-amplitude cone.

## Common derivative filter

For all block directions, including all nine relative-center directions, \(S_0=\Gamma^1\otimes I\) is constant. Differentiating \(U^2=SS_0\) and right-multiplying by \(U^{-2}\) gives

\[
a_i+Ua_iU^*=(\partial_iS)S=2[\partial_iP,P]=2G_i.
\]

The adjoint eigenangles are differences of eigenangles of \(U\), so their absolute values are strictly below \(\pi/2\). It is harmless to bound them by the closed interval. The source's cutoff is periodic Lipschitz, and \(m\) is a periodic \(H^1\) function. Its derivative exists almost everywhere; the cutoff corners produce no distributional point mass because \(m\) is continuous.

Set \(b=1+\sqrt2\) and \(M=4b/\pi+2+\sqrt2\). The support of the nonconstant part of \(m\) has length \(3\pi/2\), while

\[
|m|^2=1+\chi^2\tan^2(\theta/2),
\qquad
|m'|\le M.
\]

Hence the normalized \(H^1\) norm is bounded by

\[
\frac1{2\pi}\int_{-\pi}^{\pi}(|m|^2+|m'|^2)
\le1+\frac34b^2+\frac34M^2.
\]

Cauchy–Schwarz for the Fourier coefficients, with \(\sum_{k\in\mathbb Z}(1+k^2)^{-1}=\pi\coth\pi\), proves the source's coefficient bound, strictly below \(12\). Since \(m(\theta)=2/(1+e^{i\theta})\) on the entire adjoint spectrum,

\[
a_i=\sum_km_kU^kG_iU^{-k}.
\]

Combining this with the established sign-derivative filter at gap \(r\) yields coefficient variation less than \(12\sqrt{2/3}/r\). Every constituent conjugation is common to all coordinate directions. This is exactly what permits the already proved bare Clifford contraction to transfer to the differentiated dressing. Second quantization preserves the conjugation identities; it does not preserve a one-particle operator norm without the bare contraction. The source uses the valid former statement.

## Relative-center contribution

Let the normalized central basis vector be \(t^0=\operatorname{diag}(uI_p,vI_q)\), with \(pu+qv=0\) and \(pu^2+qv^2=1\). Choosing its sign so that \(u-v>0\) gives

\[
u-v=\sqrt{N/h},
\qquad
H_{I,0}=\sqrt{N/h}\,\Gamma^I\otimes I_{\mathcal H}.
\]

The one-particle operator \(\Gamma^I\otimes I\) has \(8h\) eigenvalues of each sign. Its full exterior-Fock second quantization therefore has norm exactly \(8h\). The central current has norm \(8\sqrt{Nh}\). Since \(c_{\alpha,I,0}^2=1/2\), its contribution to the squared contracted norm is bounded by \(32Nh\).

For each fixed \(I\),

\[
[\Gamma^I\otimes I,\Gamma^I\otimes R_a]=0,
\]

so the central current commutes with both block-traceless currents. Its slow Majorana anticommutes with each block-traceless slow coefficient, because their color directions are orthogonal. Thus the central term anticommutes with their sum, and the squares add exactly. Importing the established block-traceless bound gives

\[
\begin{aligned}
\|T_{\alpha I}^{\rm full}\|^2
&\le160Nh+\frac{p(p^2-1)+q(q^2-1)}8\\
&\le\left(80+\frac18\right)Nd
\le81Nd.
\end{aligned}
\]

This remains valid for \(p=1\) or \(q=1\), when the corresponding traceless factor is absent. The nine spatial terms need not anticommute. The ordinary row inequality gives

\[
\left\|\sum_I T_{\alpha I}^{\rm full}\right\|^2
\le9\sum_I\|T_{\alpha I}^{\rm full}\|^2
\le6561Nd.
\]

The common filter and the \(N^{-1/2}\) supercharge normalization now yield

\[
\frac1{16}\sum_\alpha\mathcal L_\alpha^*\mathcal L_\alpha
\le\frac1N\frac{144(2/3)}{r^2}(6561Nd)I
=629856\frac d{r^2}I.
\]

The estimate is on the entire slow and fast fermion space, tensor any finite spectator space. It does not involve a fast vacuum projection or a child-singlet projection.

## Coherent comparison and closure

The child operator here must be the complete flat block-coordinate operator of the established coherent-curvature note, with ambient normalization \(N\), both child fermion factors, and the free relative center. Its massless form on the compact core is

\[
q_{{\rm ch},0}[f]=\frac1{16}\sum_\alpha\|Q_\alpha f\|^2.
\]

The even fast unitary commutes with the slow Clifford coefficients and with the child superpotential. Therefore

\[
\mathcal U^*Q_\alpha\mathcal U=Q_\alpha+\mathcal L_\alpha.
\]

For vectors \(x,y\) and \(0<\theta<1\),

\[
\|x+y\|^2\ge\theta\|x\|^2-\frac\theta{1-\theta}\|y\|^2.
\]

Applying this to the sixteen charges, and keeping the commuting nonnegative scalar mass, proves the displayed coherent inequality with exactly the coefficient \(\theta/(1-\theta)\).

The following supplies the closure argument left tentative in the source. Fix \(r>0\) and an open Dirichlet domain \(\Omega\) on which \(e\ge rI\). Let \(q_{{\rm ch},m}\) be the closure of the complete child compact-core form on this domain, and put \(C_r=629856d/r^2\). Smooth multiplication by \(\mathcal U\) and \(\mathcal U^*\) preserves the compact core. On that core,

\[
q_{{\rm ch},m}[\mathcal U f]
\le2q_{{\rm ch},m}[f]+2C_r\|f\|^2.
\]

The same bound holds for \(\mathcal U^*\): its charge correction is \(-\mathcal U\mathcal L_\alpha\mathcal U^*\), whose averaged squared norm has the same bound. Thus both multipliers extend boundedly in the child form norm, and they map the closed form domain onto itself. Approximation by the compact core proves

\[
q_{{\rm ch},m}[\mathcal U f]
\ge\theta q_{{\rm ch},m}[f]
-\frac\theta{1-\theta}C_r\|f\|^2
\]

throughout that closed domain. The proof uses the complete supercharge graph norm and never requires separate control of the bare kinetic form by the child energy. The domain may include additional spectator variables or restrictions; no product-domain hypothesis enters this multiplication argument.

On the entire open set \(e>0\), define \(\rho(B)=\lambda_{\min}(e(B))\). The same local proof gives a core inequality with remainder \(629856d\|\rho^{-1}f\|^2\). A corresponding extension is valid on the closure of the compact core in the sum norm of the child form, multiplication by \(\rho^{-1}\), and the Hilbert norm. Smoothness alone does not prove preservation of the unweighted child form domain as \(\rho\downarrow0\). This is a clarification of the global scope, not a defect in the fixed-\(r\) estimate.

## Residual action and scope

Residual color conjugation preserves \(e>0\), transforms \(\mathsf h\) covariantly, and commutes with the constant \(S_0\). Spectral calculus makes \(U\) equivariant. This is equivariance of the combined action on coordinates and fermion fibers; it does not assert commutation with a fiber generator at a fixed noninvariant background.

The reference negative subspace remains eight copies of \(\mathcal H\). Its filled determinant character therefore cancels the physical normal-ordering prefactor exactly as in the completed dependency, including the central \(U(1)\). The excitation representation is unchanged. The inherited Casimir estimate consequently gives

\[
C_{H,\mathrm f}\le17N\mathsf n_{\rm ex},
\]

and block diagonalization relative to the fixed polarization, with every one-particle excitation costing at least \(r\), gives

\[
\widetilde F_{\rm ex}\ge r\mathsf n_{\rm ex}.
\]

The extension resolves the full fermion-dressing derivative on ordered backgrounds, including relative-center derivatives. It does not establish a bosonic dressing estimate, a live angular comparison, a full heat trace bound, or any of the prescribed thermal limits. The source accurately retains those boundaries.

## Canonical transcription check

The root subsequently promoted the derivation and this domain formulation into [ordered fermion dressing](../work/ordered-fermion-dressing.md), equations (1)–(24). Lacia read that complete final source and verified its transcription, dependency use, constants, and scope against the completed audit. All twenty-four equations pass. The source correctly adds the explicit filled-negative energy formula, records the exact relative-center current norm, incorporates the fixed-gap two-sided form-norm argument, and retains the weighted closure qualification on the whole positive region. No correction or stronger hypothesis is needed. The matching [canonical review](../work/ordered-fermion-dressing-review.md) is now written. Settled dependency audits were not repeated.
