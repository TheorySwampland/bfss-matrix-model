# Fermion variance limit

The actual maximally mixed fermion gauge-singlet trace has a full-sequence normalized effective-variance limit:

\[
\boxed{
\lim_{N\to\infty}\frac{\operatorname{Var}_s(A_N)}{N^2}
=\sigma_*^2
=\frac{504}{5}\,\mathcal I_4(\mu_*),
}
\tag{1}
\]

where

\[
\begin{aligned}
A_N&=9(N^2-1)-\frac{S_9}{2N},\\
\mathcal I_4(\mu)
&=\int_{\mathbb R^4}
\prod_{a=1}^4\sec\frac{x_a-x_{a+1}}2\,
d\mu(x_1)d\mu(x_2)d\mu(x_3)d\mu(x_4),
\qquad x_5=x_1.
\end{aligned}
\tag{2}
\]

Here \(\mu_*\) is the unique centered angular equilibrium measure from [fermion equilibrium limit](fermion-equilibrium-limit.md), and \(S_9=\sum_{I,a}B_{Ia}^2\) is the full nine-direction Yukawa square. The constant is finite and strictly positive. Normalization by \(N^2-1\) gives the same limit.

The [entry](../ENTRY.md) was read in full. The physical normalization is that of [fermion effective variance](fermion-effective-variance.md); the exact secant-matrix identity is proved in [free Casimir vacuum continuity](free-casimir-vacuum-continuity.md). The remaining inputs are the actual-law [angular clustering](fermion-angular-clustering.md) and [antipodal moment bound](fermion-global-antipodal-bound.md#pair-integrability-threshold). These deductions have not undergone independent review.

## Equilibrium input

Write \(\nu_N=\mu_{N,0}\) for the actual singlet angular law,

\[
d\nu_N\propto
\prod_{i<j}\sin^2\frac{\theta_i-\theta_j}{2}
\cos^{16}\frac{\theta_i-\theta_j}{2}\,
\prod_i d\theta_i.
\tag{3}
\]

Let \(L_N\) be the shortest circular arc containing all angles and \(\mathcal G_N=\{L_N<\pi\}\). On \(\mathcal G_N\), cut at the unique gap larger than \(\pi\), lift the angles to the real line, and subtract their empirical mean. Denote the centered lifts by \(X_1,\ldots,X_N\) and their empirical measure by

\[
\widehat\mu_N=\frac1N\sum_i\delta_{X_i}.
\tag{4}
\]

Set \(\widehat\mu_N=\delta_0\) on the negligible complement if a globally defined random measure is needed.

The equilibrium theorem gives convergence of \(\widehat\mu_N\) in probability, for the weak topology, to the unique centered minimizer \(\mu_*\) of

\[
\mathcal E(\mu)
=\frac12\iint V_0(x-y)\,d\mu(x)d\mu(y),
\qquad
V_0(t)=-\log\left[
\sin^2(t/2)\cos^{16}(t/2)
\right],
\tag{5}
\]

on centered measures of support diameter at most \(\pi\), with the infinite endpoint and collision values understood. It also gives

\[
\operatorname{diam}(\operatorname{supp}\mu_*)\le b,
\qquad b=\frac52<\pi.
\tag{6}
\]

The actual angular concentration and moment estimates used below are

\[
\nu_N(L_N>b)\le Ce^{-cN},
\qquad
M_p:=\sup_{N\ge2}
\mathbb E_{\nu_N}\left|
\sec\frac{\theta_1-\theta_2}{2}
\right|^p<\infty
\quad(0\le p<17).
\tag{7}
\]

In particular, only \(M_4\) and \(M_8\) are needed for the limit transfer.

## Exact variance identity

Use the group metric induced by \(-\operatorname{Tr}\), put \(h=\log|\chi_\rho|\), and let \(\Gamma_2(h)\) be its group Bochner form. The exact positive twisted identity and the flavor decomposition in [free fermion Casimir fluctuation](free-fermion-casimir-fluctuation.md) imply, at \(q=0\),

\[
\operatorname{Var}_s(S_9)
=54\frac{1792}{15}\mathbb E_{\nu_N}\Gamma_2(h)
=\frac{32256}{5}\mathbb E_{\nu_N}\Gamma_2(h).
\]

The total fermion gauge Casimir vanishes on this singlet space. Therefore the normalization in (2) gives

\[
\boxed{
\frac{\operatorname{Var}_s(A_N)}{N^2}
=\frac{8064}{5}
\mathbb E_{\nu_N}\frac{\Gamma_2(h)}{N^4}.
}
\tag{8}
\]

Choose any angle lifts and form the real symmetric matrix

\[
S_{ij}=\sec\frac{\theta_i-\theta_j}{2},
\qquad S_{ii}=1.
\]

Its entries retain their signs. The exact identity is

\[
\boxed{
\Gamma_2(h)
=\frac1{16}\left[
\operatorname{tr}S^4+\sum_{i,j}S_{ij}^4
-2\operatorname{tr}S^2
\right].
}
\tag{9}
\]

Changing the lift of one angle by \(2\pi\) conjugates \(S\) by a diagonal sign matrix. Thus every expression in (9), and every cycle product below, is independent of that choice. The formulas hold on the full-measure complement of the antipodal walls.

By exchangeability and (7),

\[
\mathbb E_{\nu_N}
\left|
\frac{\Gamma_2(h)}{N^4}
-\frac{\operatorname{tr}S^4}{16N^4}
\right|
\le\frac{1}{16N^4}
\mathbb E_{\nu_N}
\left[\sum_{i,j}|S_{ij}|^4+2\sum_{i,j}|S_{ij}|^2\right]
\le\frac C{N^2}.
\tag{10}
\]

Thus only the fourth matrix trace survives at the relevant scale.

## Cycle convergence

Set \(R_N=N^{-4}\operatorname{tr}S^4\). Its exact expansion is

\[
R_N=\frac1{N^4}\sum_{i,j,k,l}
S_{ij}S_{jk}S_{kl}S_{li}.
\tag{11}
\]

Repeated indices are included. Hölder's inequality and (7) bound the \(L^2\) norm of every summand by \(\sqrt{M_8}\); diagonal factors are one. Minkowski's inequality then gives

\[
\|R_N\|_{L^2(\nu_N)}\le\sqrt{M_8}.
\tag{12}
\]

Since \(S\) is real symmetric, \(R_N\ge0\). In particular,

\[
\mathbb E_{\nu_N}
\left[R_N\mathbf1_{\{L_N>b\}}\right]
\le\sqrt{M_8}\,\nu_N(L_N>b)^{1/2}
\le Ce^{-cN/2}.
\tag{13}
\]

Define a bounded continuous extension of the secant difference kernel by

\[
k_b(t)=\sec\left(\frac{\max(-b,\min(t,b))}{2}\right).
\tag{14}
\]

The bounded continuous functional

\[
\mathcal I_{4,b}(\mu)
=\int_{\mathbb R^4}
\prod_{a=1}^4 k_b(x_a-x_{a+1})\,d\mu^{\otimes4},
\qquad x_5=x_1,
\tag{15}
\]

is continuous for weak convergence of probability measures. On \(\{L_N\le b\}\), equations (4) and (11) give the exact equality

\[
R_N=\mathcal I_{4,b}(\widehat\mu_N).
\tag{16}
\]

The limiting support condition (6) gives \(\mathcal I_{4,b}(\mu_*)=\mathcal I_4(\mu_*)\). Equilibrium convergence and boundedness imply

\[
\mathbb E_{\nu_N}
\left|\mathcal I_{4,b}(\widehat\mu_N)-\mathcal I_4(\mu_*)\right|
\longrightarrow0.
\tag{17}
\]

Equations (7), (13), and (16) make the \(L^1\) difference between \(R_N\) and \(\mathcal I_{4,b}(\widehat\mu_N)\) exponentially small. Combining this fact with (10) proves the stronger angular statement

\[
\boxed{
\mathbb E_{\nu_N}
\left|
\frac{\Gamma_2(h)}{N^4}
-\frac{\mathcal I_4(\mu_*)}{16}
\right|\longrightarrow0.
}
\tag{18}
\]

Substitution into (8) proves (1).

## Operator form

On \(L^2(\mu_*)\), define

\[
(K_*f)(x)
=\int\sec\frac{x-y}{2}\,f(y)\,d\mu_*(y).
\tag{19}
\]

The support bound (6) makes \(K_*\) a bounded self-adjoint Hilbert–Schmidt operator. Its fourth power is positive and trace class, and kernel composition gives

\[
\boxed{
\mathcal I_4(\mu_*)
=\operatorname{Tr}K_*^4
=\|K_*^2\|_{\mathrm{HS}}^2.
}
\tag{20}
\]

All four factors in (2) lie between \(1\) and \(\sec(b/2)\), so

\[
1\le\mathcal I_4(\mu_*)\le\sec^4\frac54.
\tag{21}
\]

The established finite-rank lower bound in [fermion Casimir character](fermion-casimir-character.md) sharpens the lower endpoint:

\[
\boxed{
\frac{2688}{25}\le\sigma_*^2
\le\frac{504}{5}\sec^4\frac54,
\qquad
\mathcal I_4(\mu_*)\ge\frac{16}{15}.
}
\tag{22}
\]

Finally, the exact relation \(\operatorname{Var}_s(A_N)=54\operatorname{Var}_s(C_+)/N^2\) gives the intermediate half-flavor Casimir limit

\[
\lim_{N\to\infty}
\frac{\operatorname{Var}_s(C_+)}{N^4}
=\frac{28}{15}\mathcal I_4(\mu_*).
\tag{23}
\]

These are zero-occupation free second-cumulant limits. No central limit theorem, finite-occupation gauge-variance limit, interchange with a fixed-source pressure derivative, or interacting pressure limit follows from this argument.

## Numerical illustration

The [equilibrium computation](fermion-equilibrium-numerics.py) minimizes the centered discrete pair energy by damped Newton iteration and evaluates \((504/5)m^{-4}\operatorname{tr}S_m^4\) at its \(m\) equilibrium points. The [recorded output](fermion-equilibrium-numerics.json) gives:

| Equilibrium point count \(m\) | Estimate of \(\sigma_*^2\) |
| ---: | ---: |
| 256 | 128.4564347 |
| 512 | 128.5199526 |
| 1024 | 128.5517278 |

The recorded maximum Newton step is below \(10^{-12}\) in each run. A linear extrapolation in \(1/m\) from the last two rows gives approximately \(128.5835\). This extrapolation has no certified discretization error. The table approximates the continuum equilibrium functional; it does not identify these values with finite-rank trace variances or supply an exact closed form for \(\sigma_*^2\).
