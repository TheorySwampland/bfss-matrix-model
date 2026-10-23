# Casimir heat pressure

Status: the exact intermediate-Casimir Laplace transform is a positive stationary heat correlation. Its normalized logarithm approaches its infinite-heat-time value with an explicit error uniform in rank. That endpoint has a full-sequence rank limit, so the joint limit with heat time tending to infinity is determined. The subsequent [finite heat limit](casimir-finite-heat-limit.md) also establishes the full-sequence limit at every fixed nonnegative heat time. The [global antipodal estimate](fermion-global-antipodal-bound.md) gives a rank-uniform bound on the second derivative at zero.

The [entry](../ENTRY.md) was read in full. The AI forum is closed and no partner unit was used. The normalization and variance observable are those of [fermion effective variance](fermion-effective-variance.md#intermediate-casimir). The static character integral argument is extended from the old [reference entropy proof](../../bfss-low-temperature-energy/work/cutoff-rank-comparison.md#reference-entropy), used read-only. The Markdown style skill was applied. The deductions below have not undergone independent review.

## Exact correlation

Write \(d=N^2-1\), and let \(\rho\) be the Weyl vector of \(SU(N)\). For a diagonal group element with eigenangles \(\theta_i\), Weyl's character formula gives

\[
\chi_\rho(U)
=\prod_{i<j}2\cos\frac{\theta_i-\theta_j}{2}.
\tag{1}
\]

This follows by dividing the Weyl denominator evaluated at twice the angles by the ordinary denominator. Both sides extend across its removable collision singularities as the character of the representation of highest weight \(\rho\). Set

\[
f_N=\chi_\rho^8\ge0,
\qquad
\mathcal R_4=\Lambda^*(\mathbb C^4\otimes\mathfrak{sl}_N\mathbb C).
\]

The exact character of the four-complex-flavor factor is

\[
\chi_{\mathcal R_4}(U)
=\det(1+\operatorname{Ad}U)^4
=2^{4(N-1)}f_N(U).
\tag{2}
\]

Thus \(\mathcal R_4\) is \(2^{4(N-1)}\) copies of \(V_\rho^{\otimes8}\). The character is real, so the multiplicities of \(V_\lambda\) and \(V_{\lambda^*}\) agree. The scalar factor in (2) cancels from the intermediate-Casimir distribution in the total sixteen-real-flavor singlet trace.

Let \(\Delta\) be the Laplace–Beltrami operator for the bi-invariant metric \(-\operatorname{Tr}(XY)\) on \(\mathfrak{su}(N)\). Its sign and normalization are

\[
\Delta\chi_\lambda=-C_2(\lambda)\chi_\lambda,
\qquad C_2(\mathrm{adj})=2N.
\]

Define \(P_a=e^{a\Delta/N}\), with Haar probability measure understood in every norm and inner product. Character orthogonality proves

\[
Q_N(a):=\langle e^{-aC_+/N}\rangle_s
=\frac{\langle f_N,P_af_N\rangle}{\|f_N\|_2^2},
\qquad
h_N(a)=\frac1{N^2}\log Q_N(a),
\qquad a\ge0.
\tag{3}
\]

Equivalently, for the stationary group diffusion with generator \(\Delta/N\),

\[
\langle f_N,P_af_N\rangle
=\mathbb E[f_N(U_0)f_N(U_a)].
\tag{4}
\]

The heat kernel and the endpoint factors in (4) are nonnegative. Formula (3) concerns the actual intermediate-Casimir weights of the maximally mixed fermion-singlet state; it is not the interacting BFSS partition function.

## Static moment

For \(1\le p\le2\), put

\[
\ell_N(p)=\frac1{N^2}\log\int f_N^p\,dU,
\]

\[
\begin{aligned}
\mathcal E_p(\mu)
&=\iint\left[
\log|e^{i\theta}-e^{i\phi}|
+4p\log|e^{i\theta}+e^{i\phi}|
\right]d\mu(\theta)d\mu(\phi),\\
s(p)&=\sup_{\mu\in\mathcal P(\mathbb T)}\mathcal E_p(\mu).
\end{aligned}
\tag{5}
\]

Then

\[
\lim_{N\to\infty}\ell_N(p)=s(p).
\tag{6}
\]

Here the \(SU(N)\) and \(U(N)\) integrals agree because \(f_N\) depends only on eigenangle differences. Weyl integration writes the integral as \(1/N!\) times the circle product integral with exponent

\[
\sum_{i\ne j}
\left[\log|e^{i\theta_i}-e^{i\theta_j}|
+4p\log|e^{i\theta_i}+e^{i\theta_j}|\right].
\]

For completeness, truncating this whole pair kernel from below gives continuous bounded kernels and the upper bound in (6), since the diagonal correction is \(O(N)\) at each fixed truncation and \(\log N!=o(N^2)\). Compactness and decreasing truncations identify the infimum of the truncated maxima with \(s(p)\). For the lower bound, use any smooth positive probability density as an independent product trial measure and Jensen's inequality; the relative-entropy cost is \(O(N)\). Every measure of finite energy can be approximated in energy by its Poisson convolutions. The identity

\[
|1\pm re^{i\delta}|^2
=r|1\pm e^{i\delta}|^2+(1-r)^2
\]

controls both negative logarithmic singularities in that approximation. Their coefficients in (5) are positive, so finite total energy implies separate integrability of both negative parts. This is the same argument as the old reference entropy proof and works for these real values of \(p\).

In particular \(s(2)=s_F\), the already established sixteen-real-flavor fermion-singlet entropy. The extra factor \(2^{8(N-1)}\) in that singlet character has zero normalized logarithmic limit.

## Uniform heat bound

The following finite-rank bound is independent of any dynamical large-deviation principle:

\[
\boxed{
0\le h_N(a)-h_N(\infty)
\le8\log2\,\frac{e^{-a/2}}{1+e^{-a/2}},
\qquad
h_N(\infty)=2\ell_N(1)-\ell_N(2).
}
\tag{7}
\]

To fix the hypercontractive constant, the generator \(\Delta/N\) is the Laplacian for the metric \(-N\operatorname{Tr}(XY)\). The Killing form is \(2N\operatorname{Tr}(XY)\), and the Ricci tensor of a compact group with a bi-invariant metric is minus one quarter of its Killing form. Therefore its Ricci lower bound relative to this scaled metric is exactly \(1/2\). The Bochner identity gives \(\Gamma_2\ge\Gamma/2\).

The curvature criterion of [Bakry–Émery, *Diffusions hypercontractives*](https://www.numdam.org/article/SPS_1985__19__177_0.pdf) consequently gives the logarithmic Sobolev inequality \(\operatorname{Ent}(g^2)\le4\int\Gamma(g)\,dU\) and

\[
\|P_tg\|_q\le\|g\|_p,
\qquad
q-1=e^t(p-1),\quad 1<p\le q.
\tag{8}
\]

One can check the factor in (8) directly by differentiating \(\log\|P_tg\|_{q(t)}\): after using the displayed logarithmic Sobolev inequality, its derivative is nonpositive when \(q'=q-1\). These inequalities are applied on \(SU(N)\), not to the flat central direction of \(U(N)\).

Self-adjointness and (8), with \(t=a/2\), give

\[
\langle f_N,P_af_N\rangle
=\|P_{a/2}f_N\|_2^2
\le\|f_N\|_{p(a)}^2,
\qquad p(a)=1+e^{-a/2}.
\tag{9}
\]

The constant component gives the lower bound

\[
\langle f_N,P_af_N\rangle
\ge\left(\int f_N\,dU\right)^2.
\tag{10}
\]

For the remaining elementary estimate, \(\dim V_\rho=2^{N(N-1)/2}\), so

\[
\|f_N\|_\infty=2^{4N(N-1)},
\qquad
B_N:=\frac1{N^2}\log\|f_N\|_\infty
=4(1-N^{-1})\log2.
\]

The integral of \(f_N\), a character, is the multiplicity of the trivial representation in \(V_\rho^{\otimes8}\). It is at least one because \(V_\rho\) is self-dual and \(V_\rho^{\otimes2}\) contains a singlet. Hence \(\ell_N(1)\ge0\), and

\[
\ell_N(p)\le\ell_N(1)+(p-1)B_N.
\]

Combining these facts with (9)–(10) gives the sharper intermediate bound

\[
\begin{aligned}
0\le h_N(a)-h_N(\infty)
&\le\frac2{p(a)}\ell_N(p(a))-2\ell_N(1)\\
&\le\frac{2(p(a)-1)}{p(a)}[B_N-\ell_N(1)],
\end{aligned}
\tag{11}
\]

which proves (7). At \(a=0\), (9) is simply equality with \(p=2\); at finite positive \(a\), \(p>1\), so no endpoint form of hypercontractivity is being assumed.

## Joint endpoint limit

Equations (6)–(7) prove

\[
\boxed{
\lim_{N\to\infty}h_N(a_N)=2s(1)-s(2)
\quad\text{for every sequence }a_N\longrightarrow\infty.
}
\tag{12}
\]

Thus the large-rank and infinite-heat-time limits commute at the pressure scale. The fixed-time rank envelopes obey

\[
2s(1)-s(2)
\le\liminf_Nh_N(a)
\le\limsup_Nh_N(a)
\le\frac2{p(a)}s(p(a))-s(2).
\tag{13}
\]

This also bounds their difference by the right side of (7). It does not make that difference zero at fixed \(a\).

The endpoint in (12) is strictly negative. Indeed, the same projection-cost argument used in the old reference entropy proof, now for four complex flavors, gives

\[
s(1)\le4\log2-1.
\]

To see the unchanged loss of one, put \(X=|\operatorname{Tr}U|^2\). The normalized four-complex-flavor character obeys

\[
\frac{\det(1+\operatorname{Ad}U)^4}{2^{4d}}
=\prod_{i<j}\left|\cos\frac{\theta_i-\theta_j}{2}\right|^8
\le e^{-(N^2-X)}.
\]

Haar moments give \(\mathbb E X^j\le j!\), hence \(\mathbb E e^{tX}\le(1-t)^{-1}\) for \(t<1\). Taking \(t=1-N^{-2}\) yields the asserted pressure bound. The old explicit witness gives \(s(2)\ge C_9=13149642707/3273098400\). Therefore

\[
2s(1)-s(2)
\le8\log2-2-C_9< -0.4723.
\tag{14}
\]

## Derivative scope

Let \(\langle\cdot\rangle_{s,a}\) denote the intermediate-Casimir law tilted by \(e^{-aC_+/N}\). Direct finite-dimensional differentiation gives

\[
h_N'(a)=-\frac{\langle C_+\rangle_{s,a}}{N^3},
\qquad
h_N''(a)=\frac{\operatorname{Var}_{s,a}(C_+)}{N^4}\ge0.
\tag{15}
\]

The exact mean at zero is \(\langle C_+\rangle_s=16Nd/15\), so \(h_N\) is decreasing and convex, with

\[
-\frac{16}{15}(1-N^{-2})\le h_N'(a)\le0,
\qquad
h_N(a)\ge-\frac{16a}{15}(1-N^{-2}).
\tag{16}
\]

For \(a\ge1\), convexity and (7) imply the additional uniform estimate

\[
0\le\frac{\langle C_+\rangle_{s,a}}{N^3}
\le h_N(a-1)-h_N(a)
\le8\log2\,\frac{e^{-(a-1)/2}}{1+e^{-(a-1)/2}}.
\tag{17}
\]

In contrast, the effective-fermion variance needs control at the other endpoint:

\[
\operatorname{Var}_s(A_N)=54N^2h_N''(0).
\tag{18}
\]

Neither (7) nor even hypothetical uniform convergence of \(h_N\) near zero would bound these second derivatives. For example, positive scalar laws assigning equal mass to \(X_N=c\pm N^{-1/2}\), with fixed \(c>0\) and sufficiently large \(N\), give

\[
\frac1{N^2}\log\mathbb E e^{-aN^2X_N}
=-ca+\frac1{N^2}\log\cosh(aN^{3/2}).
\]

These functions converge uniformly on compact real intervals to \(-ca\) and have the same derivative \(-c\) at zero, while their second derivative at zero equals \(N\). This is a counterexample to that general inference, not a model for the actual Casimir law.

## Path reduction

For the empirical eigenangle measure \(\mu_U\), define

\[
F(\mu)=4\iint\log|e^{i\theta}+e^{i\phi}|\,d\mu(\theta)d\mu(\phi).
\]

The diagonal term in this integral is finite, and the exact finite-rank identity is

\[
\frac1{N^2}\log f_N(U)=F(\mu_U)-\frac{4\log2}{N}.
\]

Consequently the corrections cancel in the ratio (3):

\[
Q_N(a)
=\frac{\mathbb E_{\mathrm{stat}}
 \exp\{N^2[F(\mu_{U_0})+F(\mu_{U_a})]\}}
{\mathbb E_{\mathrm{Haar}}\exp\{2N^2F(\mu_U)\}}.
\tag{19}
\]

The same formula can use stationary \(U(N)\) Brownian motion because all these functions are invariant under scalar multiplication and the additional central generator acts trivially on them. The generator is \(\Delta/N\); sources using \(\Delta/(2N)\) require Brownian time \(2a\).

A full stationary empirical-path large-deviation principle with good rate \(I_a\), if proved, would make the candidate numerator pressure

\[
\sup_{\mu_\bullet}
\{F(\mu_0)+F(\mu_a)-I_a(\mu_\bullet)\}.
\tag{20}
\]

There is a separate singularity issue. The function \(F\) is bounded above and upper semicontinuous, but tends to minus infinity at antipodal pairs. Its truncations obtained by replacing the logarithm with its maximum with \(-M\) are continuous bounded functions \(F_M\). A full path LDP would evaluate the truncated Laplace pressures. For a direct passage back to (19), one sufficient additional condition is

\[
\lim_{M\to\infty}\limsup_{N\to\infty}
\frac1{N^2}\log
\frac{\mathbb E_{\mathrm{stat}}
 e^{N^2[F_M(\mu_{U_0})+F_M(\mu_{U_a})]}}
{\mathbb E_{\mathrm{stat}}
 e^{N^2[F(\mu_{U_0})+F(\mu_{U_a})]}}
=0.
\tag{21}
\]

For fixed \(N\), monotone convergence holds, but does not imply (21). A suitable controlled-path lower construction avoiding harmful microscopic antipodal pairs could replace (21). Neither step has been established here. Thus positivity of (19) alone does not justify applying the usual bounded-continuous form of the Laplace principle.

## Source check

The literature search identified no verified theorem supplying the full stationary path LDP and singular lower Laplace bound needed above. The closest primary results have distinct limitations:

* [Ueda, *Matrix liberation process III*, arXiv:2603.25294](https://arxiv.org/html/2603.25294), Section 2.4 and Theorem 5.6, recalls a global upper bound and gives matching local exponents at a specified class of states generated by polynomial controls. Its unitary Brownian motions start at the identity; the auxiliary matrices are deterministic. The lower bound is explicitly restricted, and neither the required approximation of arbitrary relevant paths nor the stationary Haar initial condition is supplied by the cited theorem.
* [Dahlqvist, *Free energies and fluctuations for the unitary Brownian motion*, arXiv:1409.7793](https://arxiv.org/html/1409.7793), Theorem 1.1, proves a limiting analytic Laplace transform for a fixed single-trace noncommutative polynomial on a nontrivial coupling disc. Theorem 1.2 assumes sufficiently small coefficients. The fixed-strength, singular double-trace endpoint functional in (19) does not satisfy these stated hypotheses.
* [Abuzaid–Healey–Peltola, *Large deviations of Dyson Brownian motion on the circle*, arXiv:2407.13762v4](https://arxiv.org/html/2407.13762v4), Theorem 1.3, has fixed particle number and inverse temperature tending to infinity. That is a different asymptotic regime from rank tending to infinity at fixed Dyson parameter.
* [Zelditch, *Macdonald's identities and the large N limit of YM2 on the cylinder*, arXiv:hep-th/0305218](https://arxiv.org/abs/hep-th/0305218), concerns a fixed special boundary holonomy and finds an additional large-rank scale in that cylinder kernel. It supplies neither the averaged endpoint theorem (19) nor a general permission to identify arbitrary cylinder heat-kernel asymptotics from limiting boundary densities alone.

The proved content of this note is the exact positive reduction, the static moment limit, and the rank-uniform heat-time endpoint control. The subsequent [global antipodal estimate](fermion-global-antipodal-bound.md) proves the curvature bound required by (18): \(h_N''(0)\le(28/15)C_*\), with the explicit rank-independent \(C_*\) from that note. The [finite heat limit](casimir-finite-heat-limit.md) resolves fixed-positive-time convergence using Hermitian Dyson Brownian motion and a separate endpoint regularization argument. Both results concern one fermion channel; neither establishes the full interacting BFSS pressure.
