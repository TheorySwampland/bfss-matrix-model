# Quartic-loss pressure review

## Scope and verdict

All thirty numbered displays and the complete prose of [Quartic loss in complete Gibbs heat](quartic-loss-gibbs19.md) pass this independent review. The physical two-block test proves a rank-first pressure obstruction for a fixed fractional loss of the scalar quartic potential. The leading energy coefficient is \(-2u^2/m^2\), and the leading pressure difference coefficient is \(2\beta u^2\). The source correctly restricts its pressure theorem to \(0<u<1\). The elementary physical trial also remains valid at \(u=1\), whereas for \(u>1\) the modified Hamiltonian is unbounded below.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [physical multiblock dressing](../work/physical-multiblock-dressing.md), its [full review](../work/physical-multiblock-dressing-review.md), and [thermal scaling](../work/thermal-scaling.md) were read. No additional agent was used for this bounded probe. This note checks the physical state, the exact scalar expectation, the mass coefficient, and the order of limits. It concerns the modified Hamiltonian and does not contradict the original BFSS candidate claim.

## Modified operator

Use the original physical decomposition \(H_N=T+V+F\) and set

\[
H_{u,N,m}=T+(1-u)V+F+M_m,
\qquad M_m=\frac{Nm^2}{2}|X|^2,
\qquad 0<u\le1.
\tag{1}
\]

The pointwise complete-Fock bound \(\|F(X)\|\le\sqrt{32N(N^2-1)}|X|\) gives

\[
H_{u,N,m}\ge T+(1-u)V+\frac12M_m
-\frac{32(N^2-1)}{m^2}.
\tag{2}
\]

Thus its Friedrichs form is semibounded and its full-singlet heat trace is finite at every positive mass and inverse temperature, including at \(u=1\). Its physical singlet domain uses the original gauge action. For \(u>1\), a compactly supported trial function dilated along any noncommuting matrix tuple makes the negative quartic dominate the quadratic mass and linear Yukawa terms; there is no finite canonical pressure of the same kind.

## Physical trial family

Take \(K=2\), \(w=1\), \(n=\lfloor N/2\rfloor\), \(\ell=N-n\), and \(q=n\ell\). The two block centers are

\[
D_0=\operatorname{diag}\!\left(-\frac{\ell R}{N}I_n,
\frac{nR}{N}I_\ell\right),
\qquad \operatorname{Tr}D_0^2=\frac{qR^2}{N}.
\tag{3}
\]

Choose any normalized invariant slow fermion label in the exact isometry of the dressing source. Its image \(\Psi_{N,R}\) is a normalized full \(SU(N)\) singlet, including the complete associated-bundle geometry. The physical scalar multiplication expectations are exactly those of the reduced scalar density \(b(A,Y)^2\). The inverse partial Vandermonde cancels its physical Jacobian, and the two fermion rotations are pointwise unitary. No approximate gauge projection is used.

For sufficiently large fixed \(R\), the source's energy bound specializes to

\[
\begin{split}
\langle H_N\rangle_{\Psi_{N,R}}
&\le E_G(N,n,\ell,1)+\frac{C N^2}{R^3}+o_R(N^2),\\
E_G&=\frac94(n^2+\ell^2-1)
+\frac9N\bigl[n(n^2-1)+\ell(\ell^2-1)\bigr],\\
\frac{E_G}{N^2}&\longrightarrow\frac{27}{8}.
\end{split}
\tag{4}
\]

Here and below \(R\) is fixed while \(N\to\infty\). The numerical constant \(C\) absorbs the fixed \(K=2,w=1\) factors. The source's gap cutoff, Gaussian moments, unitary derivative bounds, and compact approximations put this vector in the complete physical form domain. Its scalar \(V\) and \(|X|^2\) moments are separately finite, so it is also a valid form trial for (1).

## Exact axial quartic expectation

On the chart \(X_1=D_0+A_1=:D\) and \(X_\mu=A_\mu+Y_\mu\) for \(2\le\mu\le9\). The block-diagonal and cross commutators \([D,A_\mu]\) and \([D,Y_\mu]\) are Hilbert--Schmidt orthogonal. Since every other commutator square in the original scalar quartic is nonnegative,

\[
V(X)\ge V_{\mathrm{ax},f}(D,Y)
:=\frac N2\sum_{\mu=2}^9\|[D,Y_\mu]\|_{\rm HS}^2.
\tag{5}
\]

Let \(\Omega_{\mathbb C}=R I+\Lambda(A_1)\) act on \(\operatorname{Hom}(\mathbb C^n,\mathbb C^\ell)\), and write \(\Omega_{\mathbb R}\) for its realification. The conditional scalar Gaussian has covariance \((2N\Omega_{\mathbb R})^{-1}\) in each of the eight real cross matrices. Therefore

\[
\mathbb E\bigl(V_{\mathrm{ax},f}\mid A_1\bigr)
=2\operatorname{Tr}_{\mathbb R}\Omega_{\mathbb R}
=4\operatorname{Tr}_{\mathbb C}\Omega_{\mathbb C}.
\tag{6}
\]

The distinction between real and complex trace matters: the coefficient four belongs to the complex trace. The exact complex trace is

\[
\operatorname{Tr}_{\mathbb C}\Omega_{\mathbb C}
=qR+n\operatorname{Tr}A_1^{(\ell)}
-\ell\operatorname{Tr}A_1^{(n)}.
\tag{7}
\]

After the conditional \(Y\)-integration, its normalization is exactly one. The remaining normalized \(A_1\) law is the original slow Gaussian multiplied by the square of the even cutoff. Thus the two linear terms in (7) have zero expectation exactly. The scalar density is unchanged by the fermion rotations, so

\[
\boxed{\langle V\rangle_{\Psi_{N,R}}\ge4qR.}
\tag{8}
\]

No cutoff approximation or large-rank error appears in (8).

## Regulator expectation

Block orthogonality removes every slow/cross radius cross term pointwise. Evenness of the \(A_1\) cutoff removes the center/slow cross term in expectation. The slow Gaussian radius satisfies

\[
\mathbb E|A|^2=\frac{9d_s}{2N}+o_R(N),
\qquad d_s=n^2+\ell^2-1.
\tag{9}
\]

The error follows from the exponentially small omitted Gaussian operator-norm tail and the corresponding cutoff normalization; all transverse slow factors are unchanged exactly. On the cutoff support \(\Omega\ge3R/4\), whence

\[
\mathbb E\bigl(|Y|^2\mid A_1\bigr)
=\frac8N\operatorname{Tr}_{\mathbb C}\Omega_{\mathbb C}^{-1}
\le\frac{32q}{3NR}.
\tag{10}
\]

Equations (3), (9), and (10) give the sharper version of the proposed regulator bound:

\[
\frac{\langle M_m\rangle}{N^2}
\le\frac q{N^2}\frac{m^2R^2}{2}
+\frac{9m^2d_s}{4N^2}
+\frac{16m^2q}{3N^2R}+o_{R,m}(1).
\tag{11}
\]

In the balanced rank limit this is at most
\(m^2R^2/8+9m^2/8+4m^2/(3R)\). In particular the center coefficient is exactly the one used by the proposed optimization.

## Energy and pressure consequence

Combining (4), (8), and (11), for every sufficiently large fixed \(R\),

\[
\limsup_{N\to\infty}\frac{\inf\operatorname{spec}H_{u,N,m}}{N^2}
\le\frac{27}{8}+\frac C{R^3}-uR
+\frac{m^2R^2}{8}+\frac{9m^2}{8}+\frac{4m^2}{3R}.
\tag{12}
\]

For each fixed \(0<u\le1\), take \(R=4u/m^2\). This meets the source's large-gap condition for all sufficiently small \(m\). Since mass is fixed before taking the rank limit, the dependence of the source's \(o_R(N^2)\) remainder on this chosen radius causes no exchange of limits. Equation (12) becomes

\[
\limsup_{N\to\infty}\frac{\inf\operatorname{spec}H_{u,N,m}}{N^2}
\le-\frac{2u^2}{m^2}+\frac{27}{8}
+\frac{9m^2}{8}+\frac{m^4}{3u}
+\frac{Cm^6}{64u^3}.
\tag{13}
\]

Define \(p_{u,N,m}(\beta)=N^{-2}\log\operatorname{Tr}_{\rm singlet}e^{-\beta H_{u,N,m}}\). Jensen's inequality in the normalized physical trial state gives \(p_{u,N,m}\ge-\beta\langle H_{u,N,m}\rangle/N^2\). The original pressure bound from thermal scaling, equation (12), is uniform in rank and only logarithmic in \(1/m\). Consequently

\[
\boxed{
\liminf_{m\downarrow0}m^2
\liminf_{N\to\infty}
\left[p_{u,N,m}(\beta)-p_{0,N,m}(\beta)\right]
\ge2\beta u^2,
\qquad \beta>0,\quad0<u\le1.
}
\tag{14}
\]

No full-sequence pressure limit is assumed. The lower bound uses actual full-singlet states and actual regulated operators throughout. It rules out a rank-first, mass-uniform pressure allowance for a fixed fractional loss of the scalar quartic coefficient. It does not rule out comparisons that also modify the Yukawa or kinetic terms in a coordinated way, and it is not a counterexample to the original unmodified BFSS statement.

## Complete source audit

The preceding equations are an independent derivation of the physical countertest. The complete assembled source adds actual Gibbs interpolation, charged comparison, pressure upper control, and the critical ground-energy scale. These were also checked directly.

| Source display | Status | Check |
| --- | --- | --- |
| (1)--(3) | PASS | The fixed interval \(0\le u\le u_0<1\) has the stated common regulated form domain. The complete-Fock linear bound gives coercive control of all first form moments. The pressure derivative is the actual perturbed Gibbs expectation \(\beta\langle V\rangle/N^2\). |
| (4)--(5) | PASS | Dropping the remaining nonnegative quartic term in the scalar oscillator upper bound is valid for every loss in the interval. The original singlet Gaussian remains a valid lower pressure trial after weakening the quartic. Taking \(U_m=\max(0,B_m)\) handles either sign of the scalar bracket uniformly in rank. |
| (6)--(8) | PASS | The convex inverse-temperature secant does not require positivity of the modified Hamiltonian. Its energy upper bound and the form lower bound control the actual Gibbs quartic expectation. Integration in \(u\) gives the stated same-mass Lipschitz constant, including its denominator \(1-u_0\). |
| (9)--(10) | PASS | Applying the complete-state norm bound to each internal block gives \(\sqrt{32S_3}|B|\). Square completion with the full mass gives \(\Lambda=16S_3/(Nm^2)\). The exact decomposition proves the charged form inequality without assuming charged supersymmetric positivity. |
| (11)--(12) | PASS | The fixed actual nonnegative fast form contributes the additional positive remainder \(uM_b\). Form restriction and min--max occur on the same total residual invariant space. The time-rescaled comparison does not discard any child charge, Fock sector, or representation dimension. |
| (13)--(14) | PASS | The balanced two-block energy is exactly the specialization of the existing physical dressing theorem. Its normalized Gaussian energy tends to \(27/8\), with the source's \(R\)-dependent small-rank-error term used only after fixing the mass and radius. |
| (15)--(16) | PASS | The complex-frequency trace and realification factor are explicit. Conditional normalization preserves the even slow law, and unitary rotations preserve the scalar density. The quartic lower bound \(4qR\) is exact at finite rank. |
| (17)--(18) | PASS | Eight transverse realified complex Gaussian factors give \(8\operatorname{Tr}_{\mathbb C}\Omega^{-1}/N\). The frequency lower bound yields the coefficient \(32q/(3NR)\). The center, slow, and fast mass contributions have the displayed limiting constants. |
| (19)--(20) | PASS | The minimizing radius is \(4u/m^2\), and the leading quadratic minimum is \(-2u^2/m^2\). All displayed remainder powers and coefficients follow directly from the preceding scalar moments. |
| (21)--(23) | PASS | Spectral Jensen uses an actual normalized physical singlet vector. The original logarithmic pressure upper bound makes every other term vanish after multiplication by \(m^2\). Only rank envelopes occur; no full-sequence pressure limit is assumed. |
| (24)--(26) | PASS | Original singlet positivity gives the decomposition with residual \(uT+uF+M\). Its two square completions have constants sixteen and thirty-two. The oscillator frequency is \(m\sqrt{u/2}\), producing the stated pressure-gap upper coefficient \(32\beta u^2\). |
| (27)--(28) | PASS | Balanced rounded block ranks cover the full sequence at each fixed \(K\). The pair-distance sum is \(K(K^2-1)/6\), and the centered-position variance is \((K^2-1)/12\). The minimizing slow frequency is \(2K^{-1/3}\), giving \(27/(4K^{4/3})\). |
| (29) | PASS | At \(u/m\to c>0\), choosing \(R=8u/(m^2K)\) makes all fixed-\(K\) remainder terms vanish. The leading minimum is \(-(8/3)c^2(1-K^{-2})\). Taking the infimum over the resulting valid bounds for every fixed \(K\) proves the stated \(-8c^2/3\) upper envelope. |
| (30) and following prose | PASS | The uniform ground lower bound is \(-16(u/m)^2\); the upper bound is the original ground density by form order. The existing uniform vanishing original bound therefore proves convergence uniformly over all ranks when \(u=o(m)\). When \(u/m\to\infty\), the two-block upper bound tends to minus infinity while its error terms vanish. |

## Critical scale check

For completeness, the multiblock scalar minimum is

\[
-\frac{2uR(K^2-1)}{3K}
+\frac{m^2R^2(K^2-1)}{24}
\ge-\frac{8u^2}{3m^2}(1-K^{-2}),
\]

with equality at \(R=8u/(m^2K)\). This scalar minimization is used to choose a trial radius, so the resulting spectral conclusion is an upper bound. For each fixed \(K\), the source's remainder is \(O_K(R^{-3})\), and the remaining mass contribution is \(O_K(m^2+m^2/R)\). If \(u/m\to c>0\), then \(R\) tends to infinity, so both errors vanish. No uniformity in \(K\) is required because the rank and mass envelopes are taken with \(K\) fixed before the resulting inequalities are optimized over \(K\).

For \(u/m\to\infty\), the error terms in the two-block estimate are \(m^4/u=m^3(m/u)\) and \(m^6/u^3=m^3(m/u)^3\), and hence vanish. Its negative leading term diverges. For \(u=o(m)\), the original [uniform ground bound](../work/smooth-frequency-bound.md), equation (12), and the lower bound in source (24) give

\[
\sup_{N\ge2}|g_N^{(u(m))}(m)|
\le\max\left\{16\frac{u(m)^2}{m^2},
96m^{2/5}\log(1/m)\right\}\longrightarrow0.
\]

These are ground-energy statements. The source correctly declines to infer a thermal pressure gap at \(u=cm\), since the original finite-temperature mass-removal pressure is not controlled by these ground bounds.

## Final review status

The finite-pressure range and the real/complex trace normalization raised during the preliminary check are explicit in the assembled source. No mathematical correction remains. The source keeps the physical Gauss law, original operator normalization, full-singlet thermal trace, original mass, and rank-before-mass order throughout. It establishes a fixed-mass tolerance and a mass-uniform failure for the specified quartic-loss comparison, together with its critical ground-energy scale. It does not prove or disprove the original BFSS thermal claim.
