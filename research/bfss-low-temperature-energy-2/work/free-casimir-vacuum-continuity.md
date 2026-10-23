# Free Casimir vacuum continuity

The non-scalar fermion Casimir fluctuation approaches its boson-vacuum value uniformly in rank:

\[
\boxed{
\left|
\mathbb E_{\mu_{N,q}}\Gamma_2(h)
-\mathbb E_{\mu_{N,0}}\Gamma_2(h)
\right|\le CqN^4,
\qquad N\ge2,\quad 0\le q\le\frac1{32}.
}
\tag{1}
\]

Here \(h=\log|\chi_\rho|\), the group metric is induced by \(-\operatorname{Tr}\), and \(\mu_{N,q}\) is the actual positive free singlet holonomy law. The constant is independent of rank and occupation. The proof also gives \(\operatorname{Var}_{\mu_{N,q}}\Gamma_2(h)\le CN^6\).

The [entry](../ENTRY.md) was read in full. The argument uses the exact root identity in [free fermion Casimir fluctuation](free-fermion-casimir-fluctuation.md#root-geometry-and-physical-bound), the uniform inverse moments in [free holonomy antipodal moment](free-holonomy-antipodal-moment.md), and [free angular clustering](free-angular-clustering.md). These deductions have not undergone independent review.

## Collision cancellation

Put \(x_{ij}=(\theta_i-\theta_j)/2\), \(s_{ij}=\sec x_{ij}\), and \(s_{ii}=1\). The secants retain their signs. With \(\alpha_{ij}=e_i-e_j\), the established root formula is

\[
\begin{aligned}
g_i&=-\frac12\sum_k\tan x_{ik},\\
H_0&=\frac14\sum_{i<j}s_{ij}^2
\alpha_{ij}\alpha_{ij}^{\mathsf T},\\
\Gamma_2(h)&=\operatorname{tr}H_0^2
+\frac12\sum_{i<j}\csc^2x_{ij}(g_i-g_j)^2.
\end{aligned}
\tag{2}
\]

The terms with equal indices in the first line are zero. The identity

\[
\tan x_{ik}-\tan x_{jk}
=\sin x_{ij}\,s_{ik}s_{jk}
\]

therefore gives

\[
g_i-g_j=-\frac12\sin x_{ij}\sum_k s_{ik}s_{jk}.
\]

All collision denominators in (2) cancel exactly:

\[
\boxed{
\Gamma_2(h)
=\operatorname{tr}H_0^2
+\frac18\sum_{i<j}\sum_{k,l=1}^N
s_{ik}s_{jk}s_{il}s_{jl}.
}
\tag{3}
\]

This formula extends through eigenvalue collisions and has poles only at antipodal pairs. Although an individual signed secant depends on the chosen angle lift, each four-factor product in (3) is periodic: every index has even incidence, so shifting any one angle by \(2\pi\) changes an even number of signs. The observable is symmetric and invariant under common shifts, as required by the cluster variance inequality.

## Moment and gradient bound

Write

\[
M_p=\sup_{N\ge2}\sup_{0\le q\le1/4}
\mathbb E_{\mu_{N,q}}|s_{12}|^p<\infty,
\qquad p<17.
\tag{4}
\]

Hölder's inequality gives an \(L^r\) bound \(M_{rD}^{1/r}\) for the absolute value of any product of \(D\) secant factors, including repeated edges; factors with equal indices are constant one. Only \(M_{10}\) and \(M_{16}\) will be needed.

For a compact gradient formula, let \(S=(s_{ij})\) and \(r_i=\sum_j s_{ij}^2\). Since \(4H_0=\operatorname{diag}(r_i)-(s_{ij}^2)_{ij}\), equation (3) simplifies further to

\[
\boxed{
\Gamma_2(h)
=\frac1{16}\left[
\operatorname{tr}S^4+\sum_{i,j}s_{ij}^4
-2\operatorname{tr}S^2
\right].
}
\tag{5}
\]

Indeed, the two contributions in (3) contain opposite terms \(\pm\sum_i r_i^2/16\), which cancel. Formula (5) contains \(O(N^4)\) monomials of degree at most four. Minkowski's inequality and (4) imply

\[
\|\Gamma_2(h)\|_{L^4(\mu_{N,q})}\le CN^4.
\tag{6}
\]

Direct differentiation of (5) gives the exact expression

\[
\partial_{\theta_i}\Gamma_2(h)
=\frac14\sum_j s_{ij}\tan x_{ij}(S^3)_{ij}
+\frac14\sum_j s_{ij}^2\tan^3x_{ij}.
\]

Its expansion has at most \(N^3+N\) monomials of degree at most five in secants and tangents. Since \(|\tan x|\le|\sec x|\), (4), now with \(p=10\), gives

\[
\|\partial_i\Gamma_2(h)\|_{L^2(\mu_{N,q})}
\le\frac{N^3+N}{4}\sqrt{M_{10}}\le CN^3,
\qquad
\boxed{
\mathbb E_{\mu_{N,q}}|\nabla_\theta\Gamma_2(h)|^2
\le CN^7.
}
\tag{7}
\]

The common-shift component of this gradient is zero, so the same norm is the tracezero Cartan gradient norm.

## Unbounded cluster transfer

Let \(\mathcal G_N\) be the event that all angles fit in an open semicircle, and set

\[
p=\mu_{N,q}(\mathcal G_N),
\qquad \epsilon=1-p.
\]

The free clustering theorem supplies \(\epsilon\le C e^{-cN}\), after absorbing its polynomial prefactor into a smaller positive exponent, and the conditional inequality

\[
\operatorname{Var}(F\mid\mathcal G_N)
\le\frac1{\kappa N}
\mathbb E(|\nabla F|^2\mid\mathcal G_N),
\qquad \kappa=\frac{420}{121}.
\tag{8}
\]

These constants are uniform for \(q\le1/32\). There is also a uniform \(p_*>0\) such that \(p\ge p_*\): the exponential estimate handles all sufficiently large ranks, and at each remaining rank the probability of the nonempty open clustered set is positive and continuous on the compact \(q\)-interval.

For an unbounded real observable \(F\in L^4\), take \(m=\mathbb E(F\mid\mathcal G_N)\) as a trial centering constant. Cauchy–Schwarz gives

\[
\begin{aligned}
\operatorname{Var}_{\mu_{N,q}}F
&\le p\operatorname{Var}(F\mid\mathcal G_N)
+2\mathbb E(F^2\mathbf1_{\mathcal G_N^c})+2\epsilon m^2\\
&\le\frac1{\kappa N}
\mathbb E(|\nabla F|^2\mathbf1_{\mathcal G_N})
+2\|F\|_4^2
\left(\sqrt\epsilon+\frac\epsilon p\right).
\end{aligned}
\tag{9}
\]

The inequality (8) applies to \(F=\Gamma_2(h)\) by (6)–(7); equivalently, apply it first to smooth truncations and pass to the weighted Sobolev limit. Using (6)–(7) in (9) proves

\[
\boxed{
\operatorname{Var}_{\mu_{N,q}}\Gamma_2(h)
\le CN^6+CN^8e^{-cN/2}
\le CN^6.
}
\tag{10}
\]

In particular, no global boundedness of \(\Gamma_2(h)\) is assumed.

## Boson score

The boson character and its occupation score are

\[
\begin{aligned}
\chi_{\mathrm B}(U;q)
&=(1-q)^{-9(N-1)}
\prod_{i<j}D_q(\theta_i-\theta_j)^{-9},\\
D_q(t)&=1-2q\cos t+q^2,\\
A_q=\partial_q\log\chi_{\mathrm B}
&=\frac{9(N-1)}{1-q}
+18\sum_{i<j}\frac{\cos(\theta_i-\theta_j)-q}
{D_q(\theta_i-\theta_j)}.
\end{aligned}
\tag{11}
\]

For \(q\le1/32\), all denominators are bounded below uniformly. The derivative of each pair score is

\[
\frac{d}{dt}\left[18\frac{\cos t-q}{D_q(t)}\right]
=-18\frac{(1-q^2)\sin t}{D_q(t)^2}.
\tag{12}
\]

Consequently,

\[
\|A_q\|_\infty\le CN^2,
\qquad |\nabla_\theta A_q|^2\le CN^3.
\tag{13}
\]

Applying (8) and transferring across the exceptional event with the bounded version of (9) yields

\[
\boxed{
\operatorname{Var}_{\mu_{N,q}}A_q\le CN^2.
}
\tag{14}
\]

The neutral term in (11) is constant in the angles and has no effect on this variance or on the covariance below.

## Occupation integration

At each fixed rank, differentiation under the group integral is justified on the full closed interval: the boson character and its \(q\)-derivative are uniformly bounded relative to the \(q=0\) density by rank-dependent constants, while \(\Gamma_2(h)\) is integrable by (6). Hence, including the right derivative at zero,

\[
\frac{d}{dq}\mathbb E_{\mu_{N,q}}\Gamma_2(h)
=\operatorname{Cov}_{\mu_{N,q}}(\Gamma_2(h),A_q).
\tag{15}
\]

The covariance bound from (10) and (14) is uniform in both parameters:

\[
\left|\frac{d}{dq}\mathbb E_{\mu_{N,q}}\Gamma_2(h)\right|
\le
\sqrt{CN^6}\sqrt{CN^2}
\le CN^4.
\tag{16}
\]

Integration from zero to \(q\) proves (1).

## Physical consequence

In the notation of [free fermion Casimir fluctuation](free-fermion-casimir-fluctuation.md), the exact positive twisted identity gives

\[
\langle Z^2\rangle_{\rho_q}
=\frac{1792}{15}\mathbb E_{\mu_{N,q}}\Gamma_2(h).
\]

Thus

\[
\left|\langle Z^2\rangle_{\rho_q}
-\langle Z^2\rangle_{\rho_0}\right|
\le CqN^4.
\tag{17}
\]

Combining the exact decomposition

\[
\operatorname{Var}_{\rho_q}(S_9-C_{\mathrm F})
=54\langle Z^2\rangle_{\rho_q}
+\frac{64}{25}\operatorname{Var}_{\rho_q}(C_{\mathrm F})
\]

with the bound \(\operatorname{Var}_{\rho_q}(C_{\mathrm F})\le CqN^4\) from [free gauge Casimir variance](free-gauge-casimir-variance.md) gives

\[
\boxed{
\left|
\operatorname{Var}_{\rho_q}(S_9-C_{\mathrm F})
-\operatorname{Var}_{\rho_0}(S_9)
\right|\le CqN^4.
}
\tag{18}
\]

Here \(C_{\mathrm F}=0\) on the physical boson-vacuum sector. This is a uniform vacuum comparison for a free physical fluctuation. It does not establish a nonzero-source remainder or a fixed-mass planar pressure limit.
