# Weighted normal quartic comparison

The complete frozen normal-fiber comparison can retain the actual inverse root gaps in its bosonic scalar error. On the same small operator-norm cone as before, the bound holds for every bosonic state and every auxiliary fermion value. Combining it with the [weighted Yukawa theorem](fermion-weighted-gap.md) gives a complete nonlinear fast-fiber heat bound whose scalar cost is \(O(N)+O(\log^2N)\) for ordered separated pairs at fixed internal gap and sufficiently large fixed interblock spacing.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [Gaussian quartic proof](gaussian-fast-quartic.md), [nonlinear normal-fiber completion](normal-fiber-completion.md), and [weighted Yukawa proof](fermion-weighted-gap.md) were read. The reference Gaussian moment is the exact formula in [adaptive Gaussian entropy](adaptive-gaussian-entropy.md#exact-quartic-expectation). That expectation enters a transport proof for arbitrary states; it is not substituted directly for an operator inequality.

The complete argument, including the all-state domain, nonlinear coefficients, heat product, and ordered-pair estimate, passed an [independent review](weighted-normal-quartic-review.md).

## Weighted scalar

Fix a regular commuting traceless Hermitian nine-tuple \(D\), with joint eigenvalues \(d_a\in\mathbb R^9\). For \(a\ne b\), put

\[
\omega_{ab}=|d_b-d_a|>0,
\qquad n_{ab}=(d_b-d_a)/\omega_{ab},
\qquad P_{ab}=1_9-n_{ab}n_{ab}^{\mathsf T},
\qquad \rho=\min_{a<b}\omega_{ab}.
\tag{1}
\]

The real normal fiber \(\mathcal S_D\) consists of off-diagonal Hermitian tuples with \(P_{ab}Y_{ab}=Y_{ab}\). All real coordinates are orthonormal for \(|Y|^2=\sum_I\operatorname{Tr}Y_I^2\); there are sixteen such coordinates per positive root. The operator \(\Omega\) acts by \(\omega_{ab}\) on each of these sixteen coordinates. Define

\[
N_{\rm b}=-\frac1{2N}\Delta_Y+\frac N2|\Omega Y|^2-E_{\rm B},
\qquad E_{\rm B}=8\sum_{a<b}\omega_{ab},
\]

\[
q(Y)^2=\sum_{I<J}\|[Y_I,Y_J]\|_{\rm HS}^2,
\qquad V_4(Y)=\frac N2q(Y)^2.
\tag{2}
\]

Let \(\mu_D\) be the probability density of the normalized scalar ground state of \(N_{\rm b}\). Its intrinsic covariance is \((2N\Omega)^{-1}\). Write

\[
r_{ab}=\omega_{ab}^{-1},\quad r_{aa}=0,
\qquad s_a=\sum_{b\ne a}r_{ab},
\qquad \mathcal B(D)=2\mathbb E_{\mu_D}V_4.
\tag{3}
\]

The exact root-dependent expression is

\[
\boxed{\begin{aligned}
\mathcal B(D)=\frac1{4N}\Bigg[
&\sum_c\sum_{\substack{a,b\ne c\\a\ne b}}
\bigl(64-\operatorname{Tr}(P_{ca}P_{cb})\bigr)r_{ca}r_{cb}\\
&+56\sum_c\sum_{a\ne c}r_{ca}^2
\Bigg]
\le\frac{57}{4N}\sum_a s_a^2.
\end{aligned}}
\tag{4}
\]

For completeness, the raw complex root entries have covariance \(P_{ab}/(2N\omega_{ab})\). An off-diagonal commutator entry is a sum of independent centered paths \(a\to c\to b\). Wick contraction of one path gives coefficient \(\operatorname{Tr}P_{ca}\operatorname{Tr}P_{cb}-\operatorname{Tr}(P_{ca}P_{cb})=64-\operatorname{Tr}(P_{ca}P_{cb})\). A diagonal backtracking path gives \((\operatorname{Tr}P)^2-\operatorname{Tr}P^2=56\). Distinct paths have zero cross expectation. Summing all ordered output entries and multiplying by \(2(N/2)(2N)^{-2}=1/(4N)\) gives (4). Finally, \(\operatorname{Tr}(P_{ca}P_{cb})=7+(n_{ca}\cdot n_{cb})^2\in[7,8]\), so every coefficient is at most \(57\).

No root-frequency ratio or spatial-direction restriction appears in (4). The expression is unchanged under simultaneous gauge conjugation or permutation of joint eigenvalues.

## All-state quartic bound

For \(\varepsilon>0\), use the invariant open normal cone

\[
\mathcal O_{\varepsilon,D}
=\{Y\in\mathcal S_D:\max_I\|Y_I\|_{\rm op}<\varepsilon\rho(D)\}.
\tag{5}
\]

For every finite-dimensional auxiliary Hilbert space, the Dirichlet quadratic forms on this cone obey

\[
\boxed{
V_4\le128\varepsilon^2N_{\rm b}+\mathcal B(D)\,1.
}
\tag{6}
\]

To prove it, take a normalized compactly supported smooth vector \(\psi\), write \(\psi=g_Df\), and let \(d\nu=\|f\|^2d\mu_D\). The exact ground-state transform gives

\[
\langle N_{\rm b}\rangle_\psi
=\frac1{2N}\int\|\nabla f\|^2d\mu_D.
\tag{7}
\]

Spectrally clip each \(Y_I\) to the interval \([-\varepsilon\rho,\varepsilon\rho]\), and evaluate \(q\) on the clipped tuple to obtain \(\widetilde q\). The [clipping argument](gaussian-fast-quartic.md#clipped-lipschitz-extension) proves three facts: \(\widetilde q=q\) on (5), \(0\le\widetilde q\le q\) everywhere, and \(\widetilde q\) is globally \(8\varepsilon\rho\)-Lipschitz in the ambient Hilbert norm, hence on \(\mathcal S_D\). The clipping is only a scalar extension; it need not preserve the normal constraint.

The Gaussian logarithmic Sobolev and transport inequalities, using covariance at most \((2N\rho)^{-1}1\), give

\[
W_2(\nu,\mu_D)^2
\le\frac{2}{N\rho^2}\langle N_{\rm b}\rangle_\psi.
\tag{8}
\]

The constants and the vector-valued reduction are proved in the [Gaussian transport step](gaussian-fast-quartic.md#excitation-controls-transport). Its primary source is [Ledoux–Nourdin–Peccati, equation (1.1) and the introductory Talagrand inequality](https://arxiv.org/pdf/1403.5855). The scalar density \(\|f\|^2\) is legitimate because \(|\nabla\|f\||\le\|\nabla f\|\); no auxiliary dimension enters.

For an optimal transport coupling, Minkowski's inequality yields

\[
\begin{aligned}
\sqrt{\langle q^2\rangle_\psi}
&\le\sqrt{\mathbb E_{\mu_D}q^2}
+8\varepsilon\rho\,W_2(\nu,\mu_D)\\
&\le\sqrt{\frac{\mathcal B(D)}N}
+8\sqrt2\,\varepsilon
\sqrt{\frac{\langle N_{\rm b}\rangle_\psi}N}.
\end{aligned}
\tag{9}
\]

Squaring with \((x+y)^2\le2x^2+2y^2\) and multiplying by \(N/2\) proves (6). Thus the weighted scalar remains valid for every state through the same transport estimate that controls non-Gaussian densities. It is not only a Gaussian mean-energy statement.

Homogeneity gives the unnormalized inequality. At fixed rank and fixed regular \(D\), the cone is bounded. Its compact smooth Dirichlet core is dense in the oscillator form norm, and \(V_4\) is bounded on its closure. Approximation therefore extends (6) to the full Dirichlet form domain. Summing it over a spectral decomposition also gives the same result for mixed densities of finite excitation energy. No occupation, fermion-state, or residual-torus restriction is used.

## Complete nonlinear fiber

Let \(H_{\rm B}(D)\) retain the exact normal kinetic energy and the full quadratic, cubic, and quartic potential. The [nonlinear square completion](normal-fiber-completion.md#exact-nonlinear-square) gives \(K=H_{\rm B}(D)-E_{\rm B}\ge0\) and

\[
N_{\rm b}\le2K+2V_4.
\]

Combining this with (6) proves

\[
\boxed{
H_{\rm B}(D)-E_{\rm B}
\ge\left(\frac12-128\varepsilon^2\right)N_{\rm b}
-\mathcal B(D)\,1.
}
\tag{10}
\]

The nonlinear completion is exact before the inequality. In particular, no cubic interaction is omitted and no bosonic zero-point energy is discarded.

Retain all fermions and write \(F_0(D)+E_{\rm B}=F_{\rm exc}\ge0\), \(F_1(Y)\) for the normal Yukawa term, and

\[
S_2(D)=\sum_{a<b}\omega_{ab}^{-2},
\qquad
\kappa(D)=\max_{p<q}\frac1{\omega_{pq}}
\sum_{c\ne p,q}(\omega_{pc}^{-2}+\omega_{qc}^{-2}).
\tag{11}
\]

The root-row scalar also admits a simpler inverse-square majorant. Cauchy–Schwarz gives \(s_a^2\le(N-1)\sum_{b\ne a}\omega_{ab}^{-2}\), and therefore

\[
\mathcal B(D)
\le\frac{57(N-1)}{2N}S_2(D)
\le\frac{57}{2}S_2(D).
\]

For every \(\delta>0\), inserting the [all-state weighted Yukawa inequality](fermion-weighted-gap.md#statement) into (10) gives

\[
\boxed{\begin{aligned}
H_{\rm B}(D)+F_0(D)+F_1(Y)
\ge{}&\left(\frac12-128\varepsilon^2-\delta\right)N_{\rm b}\\
&+\left(1-\frac{4096\kappa(D)}\delta\right)F_{\rm exc}
-\mathcal B(D)-\frac{4096}\delta S_2(D).
\end{aligned}}
\tag{12}
\]

In particular, if

\[
0<\varepsilon\le\frac1{32},
\qquad \kappa(D)\le2^{-18},
\tag{13}
\]

then \(\delta=1/8\) yields the complete form comparison

\[
\boxed{
H_{\rm B}(D)+F_0(D)+F_1(Y)
\ge\frac14N_{\rm b}+\frac78F_{\rm exc}
-\mathcal E_{\rm w}(D),
\qquad
\mathcal E_{\rm w}(D)=\mathcal B(D)+32768S_2(D).
}
\tag{14}
\]

This holds on every Dirichlet subdomain of (5), with the complete fermion factor. A positive scalar normal mass can be added without worsening the comparison.

In particular, \(\mathcal E_{\rm w}(D)\le(65593/2)S_2(D)\). Keeping the root-row expression in (4) gives the sharper logarithmic bosonic cost in the example below.

## Complete heat product

Let \(H^{D,\varepsilon}_{\rm fast}\) be the full frozen normal Hamiltonian on the cone, with Dirichlet form realization. Under (13), min–max followed by enlargement to the whole normal fiber gives, for every \(\beta>0\),

\[
\boxed{
\operatorname{Tr}e^{-\beta H^{D,\varepsilon}_{\rm fast}}
\le e^{\beta\mathcal E_{\rm w}(D)}
256^{N-1}
\prod_{a<b}
\left(
\frac{1+e^{-7\beta\omega_{ab}/8}}
{1-e^{-\beta\omega_{ab}/4}}
\right)^{16}.
}
\tag{15}
\]

The product is the exact trace of the retained comparison operator \(N_{\rm b}/4+7F_{\rm exc}/8\), not an asserted exact trace of the interacting Hamiltonian. Each root has sixteen real bosonic modes and sixteen complex fermionic excitation modes; the Cartan fermions contribute \(256^{N-1}\). In particular, (15) also implies

\[
\operatorname{Tr}e^{-\beta H^{D,\varepsilon}_{\rm fast}}
\le e^{\beta\mathcal E_{\rm w}(D)}
256^{N-1}\prod_{a<b}
\coth\!\left(\frac{\beta\omega_{ab}}8\right)^{16}.
\tag{16}
\]

There is no fast-vacuum selection, nonlinear-annihilator spectrum assumption, or operator-monotonicity claim for the exponential.

## Separated pair example

Use a collinear ordered background with \(\lambda_1<\cdots<\lambda_N\), divided into consecutive blocks of size one or two. Assume every two-point block gap is at least \(\rho>0\), and the gap between adjacent blocks is at least \(R\ge\rho\). Centering the eigenvalues preserves all gaps and imposes the trace constraint.

For a point in block \(j\), every point in block \(k\ne j\) is at distance at least \(R|j-k|\). There are at most two points in each such block. With \(H_{N-1}=\sum_{k=1}^{N-1}k^{-1}\),

\[
s_a\le\frac1\rho+\frac4R H_{N-1},
\qquad
\boxed{
\mathcal B(D)\le\frac{57}{4}
\left(\frac1\rho+\frac4R H_{N-1}\right)^2.
}
\tag{17}
\]

The weighted Yukawa source proves

\[
S_2(D)\le\frac{N}{2\rho^2}+\frac{\pi^2N}{3R^2},
\qquad
\kappa(D)\le
\max\left\{
\frac{4\pi^2}{3\rho R^2},
\frac2{R\rho^2}+\frac{4\pi^2}{3R^3}
\right\}.
\tag{18}
\]

For every fixed \(\rho>0\), choose \(R\) sufficiently large, independently of rank, that the last maximum is at most \(2^{-18}\). Equations (14) and (17)–(18) then have the explicit scalar majorant

\[
\boxed{
\mathcal E_{\rm w}(D)
\le\frac{57}{4}
\left(\frac1\rho+\frac4R H_{N-1}\right)^2
+32768N\left(\frac1{2\rho^2}+\frac{\pi^2}{3R^2}\right).
}
\tag{19}
\]

The bosonic contribution is \(O(\log^2N)\), and the Yukawa contribution is \(O(N)\), at these fixed parameters. Neither estimate replaces every root frequency by the close-pair gap.

The complete oscillator factor is also controlled on the linear rank scale. Put \(\ell_\beta(x)=\log\coth(\beta x/8)\). Summing separately over within-block roots and other blocks gives

\[
\sum_{a<b}\ell_\beta(\omega_{ab})
\le\frac N2\ell_\beta(\rho)
+2N\sum_{k\ge1}\ell_\beta(Rk).
\tag{20}
\]

For the second term, bound each point's sum over other blocks by \(4\sum_{k\ge1}\ell_\beta(Rk)\), sum over all points, and divide by two. The series converges exponentially for fixed \(\beta,R>0\). Consequently (16) and (19) imply

\[
\log\operatorname{Tr}e^{-\beta H^{D,\varepsilon}_{\rm fast}}
\le O_{\beta,\rho,R}(N)+O_{\beta,\rho,R}(\log^2N),
\qquad
\limsup_{N\to\infty}\frac1{N^2}
\log\operatorname{Tr}e^{-\beta H^{D,\varepsilon}_{\rm fast}}
\le0.
\tag{21}
\]

This is an upper bound, so no matching lower limit is implied for the Dirichlet cone.

## Scope

The weighted scalar theorem covers every fixed regular commuting background, with arbitrary root-vector directions and positive unequal gaps. The complete heat comparison additionally requires the explicit weighted-row condition (13). The cone still uses the minimum gap to control the non-Gaussian excitation coefficient; the improvement is in the scalar cost, not a proved enlargement of that cone. Taking \(\varepsilon\le2^{-17}\) makes it a subcone of the [globally injective normal region](normal-tube-injectivity.md), but the geometric scalar error is not replaced by this frozen-fiber argument.

The source therefore closes the weighted bosonic and complete fermionic comparison on the stated frozen cone. The separate [weighted geometry theorem](weighted-normal-geometry.md) supplies the physical Jacobian, horizontal-connection, and actual local heat comparison. A controlled cover of noncommuting collision blocks and a full singlet thermal upper bound remain necessary for the prescribed rank-first and mass-removal limits.
