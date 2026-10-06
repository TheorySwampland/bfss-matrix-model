# Pinned Yukawa susceptibility response

Lacia read the complete [task](pinned-susceptibility-task18.md), [entry](../ENTRY.md), [problem](../input/problem.md), completed [Yukawa deletion calculation](pinned-cross-operator-response18.md), and completed [thermal fluctuation calculation](pinned-yukawa-fluctuation-subcheck18.md). All earlier frozen sources remain unchanged. The decisive claims in this response and the complete assembled durable source have passed independent full reads.

The available bounds give a genuine parameter-integrated second-order deletion estimate, and hence a summable reference-divergence cost along a near-full-rank chain for almost every common nearby Yukawa coefficient. They do not presently give that estimate at the prescribed coefficient one. A separate pin-strength argument improves the true pinned-reference pin energy to order one and controls every quadratic Gram-source susceptibility at order \(N^2\). The Yukawa covariance still contains an uncontrolled centered four-fermion term.

## Fixed law and coefficient domain

Fix \(m>0\), \(\beta\in I\Subset(0,\infty)\), \(\kappa>0\), and \(N>n\ge2\). Put
\[
d=N^2-1,\qquad d_n=n^2-1,\qquad
c=\frac{3(N-n)d_n}{Nd}\in(0,4/9].
\tag{1}
\]
Use the complete original physical Gaussian instrument at resolution \(1/N\), with its actual law \(p_j\), raw centers \(C_j\), and original branches \(\rho_j\). These objects remain fixed while the Yukawa coefficient varies. On the same full-singlet Hilbert space, retaining every original fermion, define
\[
\begin{gathered}
U_j=\kappa N^2\|Q-C_j\|_{\mathrm F}^2,\qquad
H_{j,\lambda}=T+V+M+\lambda F+U_j,\\
f_j(\lambda)=\log\operatorname{Tr}_{\rm phys}e^{-\beta H_{j,\lambda}},\qquad
\Gamma_{j,\lambda}=e^{-\beta H_{j,\lambda}-f_j(\lambda)},\qquad
g_N(\lambda)=\sum_jp_j f_j(\lambda).
\end{gathered}
\tag{2}
\]
The function \(g_N\) is a weighted sum of log partition functions, not the logarithm of a partition sum and not a reference-label average.

For every fixed compact interval \(|\lambda|\le L\), the common-domain coercive estimate is
\[
H_{j,\lambda}+\frac{32L^2d}{m^2}
\ge T+V+\frac12M+U_j.
\tag{3}
\]
It applies also for \(L>1\), where massless supersymmetric positivity is not invoked. The ambient oscillator heat bound at \(\beta/2\), followed by the Gibbs trial \(\rho_j\) at \(\beta\), gives an integrable upper envelope for the shifted reference energy. Explicitly, with
\(E_j^0=\operatorname{Tr}\rho_j(H_{N,m}+U_j)\ge0\) and
\(a_j=\operatorname{Tr}\rho_j|F|\ge0\), that envelope has the form
\(C_{m,I,L}d+2E_j^0+2(L+1)a_j\).
The completed instrument and CAR estimate give
\(\sum p_jE_j^0=O_{m,I,\kappa}(d)\) and
\(\sum p_ja_j=O_{m,I}(d)\).

Consequently the actual fixed law satisfies
\[
\sup_{|\lambda|\le L}
\sum_jp_j\langle T+V+M/2+U_j\rangle_{\Gamma_{j,\lambda}}
\le C_{m,I,\kappa,L}d.
\tag{4}
\]
The same trial and heat upper bound make \(\sum p_j|f_j(\lambda)|\) finite, with an integrable envelope on this whole interval. The fixed-rank Duhamel formula is justified by the completed common-form argument. Moreover
\(F^2\le32NdR^2=64dM/m^2\), so (3) and the preceding envelope dominate the first and second derivatives by summable branch bounds. Thus differentiation of the weighted series is justified, and
\[
\begin{gathered}
g_N'(\lambda)=-\beta\sum_jp_j\langle F\rangle_{\Gamma_{j,\lambda}},\\
g_N''(\lambda)=\beta^2\sum_jp_j
\operatorname{Cov}_{{\rm KM},\Gamma_{j,\lambda}}(F,F)\ge0,\\
|g_N'(\lambda)|\le A_Ld,\qquad
0\le g_N''(\lambda)\le B_Ld^2.
\end{gathered}
\tag{5}
\]
Here \(A_L,B_L\) depend on \(m,I,\kappa,L\), not on the rank or label. Their proof uses inverse powers of \(m\), including the explicit factor in (3); no mass-uniform conclusion is asserted. Bosonic inversion makes every \(f_j\), and hence \(g_N\), even.

## Integrated deletion estimate

For an additive coefficient step \(h>0\), define the actual-law reference remainder
\[
\begin{aligned}
\mathcal R_h(\lambda)
&=\sum_jp_jD(\Gamma_{j,\lambda}\Vert\Gamma_{j,\lambda-h})\\
&=g_N(\lambda-h)-g_N(\lambda)+h g_N'(\lambda)\\
&=\int_{\lambda-h}^{\lambda}(t-\lambda+h)g_N''(t)\,dt.
\end{aligned}
\tag{6}
\]
Every logarithmic expectation and countable sum is finite by (3)–(5) before subtraction. Fubini applies to the final nonnegative integrand. On any interval \([a,b]\) whose enlarged interval \([a-h,b]\) lies in \([-L,L]\), its triangular kernel has total weight at most \(h^2/2\). Therefore
\[
\boxed{
\int_a^b\mathcal R_h(\lambda)\,d\lambda
\le\frac{h^2}{2}\bigl[g_N'(b)-g_N'(a-h)\bigr]
\le A_Lh^2d.
}
\tag{7}
\]
The reverse relative entropy has the complementary triangular kernel and satisfies the same bound. Their sum is bounded by \(2A_Lh^2d\). In particular, for \(K>0\), the measure of coefficients where \(\mathcal R_h(\lambda)>K h^2d\) is at most \(A_L/K\). On any fixed window of width \(\delta\), there is a coefficient whose remainder is at most \(A_Lh^2d/\delta\).

At coefficient \(\lambda>0\), deleting the actual cross-cut Yukawa term removes \(\lambda\mathcal C_Y\), not \(\mathcal C_Y\) alone. The completed singlet compression therefore changes \(\lambda\) to \((1-c)\lambda\). Its correct remainder is
\[
\mathcal R_c^{\rm mult}(\lambda)
=g_N((1-c)\lambda)-g_N(\lambda)+c\lambda g_N'(\lambda).
\tag{8}
\]
For \(0<a\le\lambda\le b\), positivity of the kernel in (6) gives
\(0\le\mathcal R_c^{\rm mult}(\lambda)\le\mathcal R_{bc}(\lambda)\).
Choose a fixed \(L\) containing \([a-bc,b]\). Equation (7) then proves
\[
\boxed{
\int_a^b\frac{\mathcal R_c^{\rm mult}(\lambda)}{d_n}\,d\lambda
\le A_Lb^2c^2\frac d{d_n}
=9A_Lb^2\frac{(N-n)^2d_n}{N^2d}.
}
\tag{9}
\]
No comparable-rank hypothesis is needed. In particular the last side is at most \(9A_Lb^2((N-n)/N)^2\).

For any countable rank chain with
\(\sum_\ell c_\ell^2d_{N_\ell}/d_{n_\ell}<\infty\), Tonelli gives
\[
\boxed{
\sum_\ell
\frac{\mathcal R_{c_\ell}^{\rm mult}(\lambda)}{d_{n_\ell}}
<\infty
\quad\text{for almost every common }\lambda\in[a,b].
}
\tag{10}
\]
Each rank has its own original coefficient-one instrument, but its law is fixed throughout this integral. The adjacent-rank chain \(n=N-1\) satisfies the hypothesis because the upper bound in (9) is \(O(N^{-2})\). The statement remains true after any prescribed rank-dependent physical corner-plus-boundary channel by data processing. It concerns true reference states, not Gaussian branches that have been declared thermal.

## Return to the physical coefficient

At \(\lambda=1\), the exact shared identity is
\[
\mathcal R_c(1)+g_N(1)-g_N(1-c)=c g_N'(1).
\tag{11}
\]
The integrated estimate controls the relative-entropy remainder separately. It does not remove the first-order heat term in this identity or show that either term is small at the prescribed point beyond the existing \(O(cd)\) bound.

For a selected coefficient \(s\) near one, the two reference connectors obey
\[
\begin{aligned}
&\sum_jp_j\bigl[D(\Gamma_{j,1}\Vert\Gamma_{j,s})
+D(\Gamma_{j,s}\Vert\Gamma_{j,1})\bigr]\\
&\qquad=(s-1)\bigl[g_N'(s)-g_N'(1)\bigr]
\le\min\{2A_Ld|s-1|,\ B_Ld^2|s-1|^2\}.
\end{aligned}
\tag{12}
\]
The corresponding absolute heat-logarithm change is at most \(A_Ld|s-1|\). Thus selection of a good nearby coefficient does not return the reference comparison to one at zero cost. Relative entropy has no triangle inequality that could omit this connection or the accompanying cross term. Concentration of the susceptibility between the two coefficients is precisely what has not been ruled out.

The available convexity estimates alone cannot improve this conclusion. For example, the even analytic functions
\(q_d(\lambda)=\log\cosh(d(\lambda-1))+\log\cosh(d(\lambda+1))\)
obey slope \(O(d)\), curvature \(O(d^2)\), and bounded-interval pressure \(O(d)\), while their remainder at one is asymptotic to \(cd\) when \(c\to0\) and \(cd\to\infty\). This example only checks the boundary of the convex inference; it is not a BFSS counterexample and does not establish an actual phase transition.

There is a distinct possible use for a future complete pressure theorem. Uniform Lipschitz normalized pressure bounds would extend full-sequence pressure convergence from a dense good coefficient set to coefficient one: compare only the two endpoint pressures at distance \(\delta\), then send \(\delta\) to zero. That would spend an \(O(\delta)\) endpoint allowance, not one such allowance at each rank step. Equations (7)–(10) prove only one summable reference component and do not yet supply the complete pressure convergence needed for this extension.

## What the pin does control

Two independent derivations in the [mechanism response](pinned-susceptibility-mechanism18.md) and [pointwise response](pinned-susceptibility-pointwise18.md) compare pin strengths \(\kappa/2\) and \(\kappa\), with the same actual law. They give at coefficient one
\[
\boxed{
\sum_jp_j\langle U_j\rangle_{\Gamma_{j,1}}
\le\frac2\beta\log C_{\rm lat}(\kappa/2)
+2e_{1/N}+2\overline U
=O_{m,I,\kappa}(1).
}
\tag{13}
\]
Here \(C_{\rm lat}(a)=(1+\sqrt{\pi/(\beta a)})^{45}\) and \(\overline U\le225\kappa/2\). This transfers narrow Gram localization to the genuine references without an unsupported transfer of an unbounded moment from one relative-entropy estimate. For every symmetric flavor matrix \(A\),
\[
\sum_jp_j\operatorname{Cov}_{{\rm KM},\Gamma_{j,1}}
\bigl(N^2\operatorname{tr}(AQ),N^2\operatorname{tr}(AQ)\bigr)
\le\frac{N^2\|A\|_{\mathrm F}^2}{\kappa}
\sum_jp_j\langle U_j\rangle_{\Gamma_{j,1}}
=O(N^2)\|A\|_{\mathrm F}^2.
\tag{14}
\]
Variance is bounded by the mean square deviation from the bin's own scalar \(N^2\operatorname{tr}(AC_j)\), which proves this bound directly.

For the actual Yukawa operator, exact Clifford multiplication instead gives
\(F^2=4NR^2I+\mathcal F_4(X)\), with \(\mathcal F_4\) the explicit degree-four Clifford term in the pointwise response. Its scalar contraction is extensive, but the centered term
\(\langle\mathcal F_4\rangle-\langle F\rangle^2\)
is not determined by the Gram pin. An extensive upper bound for its actual-label average would suffice to bound the ordinary variance, hence the Kubo–Mori covariance; it is not necessary because the latter covariance can be smaller. The squared mean in this connected term is taken separately in each reference before averaging, so no additional classical label variance is inserted.

The pointwise response also supplies an exact coefficient-change cost for this new pin control. Let \(\rho_\lambda\) be the unpinned full physical Gibbs state with Yukawa coefficient \(\lambda\), and keep the original law from \(\rho_1\). Repeating the two-strength proof with that law gives
\[
\boxed{
\sum_jp_j\langle U_j\rangle_{\Gamma_{j,\lambda}}
\le\frac2\beta\left[\log C_{\rm lat}(\kappa/2)
+D(\rho_1\Vert\rho_\lambda)\right]
+2e_{1/N}+2\overline U.
}
\tag{15}
\]
Indeed the sole new term in the difference of the lattice upper bound and original-branch trial lower bound is
\(\log Z_N(\lambda)-\log Z_N(1)+\beta(\lambda-1)\langle F\rangle_{\rho_1}
=D(\rho_1\Vert\rho_\lambda)\).
The unpinned version of (3)–(5) bounds it by \(O_{m,I,L}(d|\lambda-1|)\). Thus the fine reference squared Gram error is controlled by \(O(N^{-2}+|\lambda-1|)\); its order \(N^{-2}\) localization has not been proved throughout a fixed coefficient interval. This gives a further actual-model reason that selecting a nearby coefficient cannot preserve all physical-point estimates at no cost.

The bound established here for the full Yukawa susceptibility remains \(O(N^4)\) pointwise and \(O(N^2)\) after integration over a fixed coefficient interval. Establishing an extensive pointwise upper bound at coefficient one, or another estimate that controls the complete physical rank defect there, remains open.

## Finite Gram band and source assembly

The root's finite-band proposal is now proved in [the Gram-source response](pinned-gram-source-band18.md), with a complete [independent check](pinned-gram-source-band-check18.md). Lacia has read all twenty source equations and all thirteen check equations in full; both pass. The fixed-label source \(H+U_j+hN^2\operatorname{tr}(AQ)\) has translated center \(C_j-hA/(2\kappa)\) and the exact scalar \(N^2[h\operatorname{tr}(AC_j)-h^2\|A\|^2/(4\kappa)]\). Keeping that scalar in the source pressure gives a uniform extensive covariance on \(|h|\le b/N\), and hence
\[
\sum_jp_jD(\Gamma_j(h_0)\Vert\Gamma_j(h_1))
\le C_{m,I,\kappa,b,A}N^2(h_1-h_0)^2,
\qquad h_0,h_1\in[-b/N,b/N].
\tag{16}
\]
The reverse direction obeys the same bound. The proof normalizes only the positive translated-pin heat sum; it needs no unrestricted sum of the scalar-weighted source heat traces. The compared records have the original fixed probabilities \(p_j\). One-color-sized source steps therefore have summable adjacent-rank normalized allowances at the prescribed reference, without selecting a nearby Yukawa coefficient.

At root's request, the complete results have been assembled in [pinned susceptibility control](../work/pinned-susceptibility-control.md), with 25 numbered equations. The complete author readback and the sole [durable independent review](../work/pinned-susceptibility-control-review.md) pass. Lacia has read that review in full, including its 25-equation audit and fourteen displayed check equations. Three narrow prose precisions followed its first complete source read: the band constants have rank-independent upper bounds; the compact heat envelope constant is nonnegative; and additive coefficient comparisons explicitly keep both endpoints in the controlled compact interval. No displayed source formula changed.

The [separate fermion-rotation response](pinned-yukawa-angular-susceptibility18.md) has also been read in full through equation (16) and passes here. It proves extensive transverse upper susceptibility and a finite quadratic fermion-orbit cost, while the radial Yukawa source is exactly orthogonal to those tangent directions in the Kubo–Mori metric. That result remains a separate message and is not added to the focused durable source's scope.

## Final freeze

The source and sole durable review are frozen after complete final author and reviewer readbacks. The source backlink resolves to the completed review. Targeted final validation covers exactly this changed response and the two new work files: three Markdown files, 27 local links, paired mathematical delimiters, unique equation tags, controls, whitespace, and the path-specific diff check all pass. No earlier completed proof, status, journal, or commit was changed here. The new pair is ready for root's canonical integration; the physical-point Yukawa and complete thermal claims remain open as stated in its scope.
