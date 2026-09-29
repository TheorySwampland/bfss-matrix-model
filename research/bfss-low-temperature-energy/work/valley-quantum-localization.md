# Valley quantum localization

This note constructs a complete smooth gauge-invariant partition of the global valley into bounded radial regions and neighborhoods of commuting gauge orbits. Its total kinetic IMS error is bounded by a constant independent of rank and regulator mass. The resulting exact Dirichlet trace comparison keeps the complete bosonic and fermionic Hamiltonian on every region. The orbit-label factor costs only \(\exp[O_\beta(N(1+\log_+(1/m)))]\).

This is a quantum localization result, rather than only a metric net. It does not yet bound the remaining orbit-tube traces uniformly under mass removal. In particular, the tube geometry does not supply a justified replacement of the full Yukawa operator by a frozen transverse oscillator.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. Inputs are the [commuting approximation](valley-commuting-approximation.md), [global valley reduction](cluster-global-control.md), and positivity of the unregulated singlet form. The [IMS review](valley-ims-review.md) independently checks the smooth partition, global Dirichlet trace comparison, infinite label sum, core bound, and pressure envelope.

## Valley and orbit cover

Write \(d=N^2-1\), \(D=9d\), and

\[
L(X)=\left(\frac1N\sum_I\operatorname{Tr}X_I^2\right)^{1/2},
\qquad
\alpha=\frac1{8748},
\qquad
h_\ell=\min\{1,65\ell^{-\alpha}\}\quad(\ell\ge1).
\]

Let \(\mathcal V_N\) be the mass-independent open valley in the global reduction. For \(X\in\mathcal V_N\) with \(L(X)\ge1\), its distance in joint normalized Hilbert–Schmidt norm from a commuting tuple of norm at most \(L(X)\) is at most \(L(X)h_{L(X)}\). For \(L(X)<1\), the zero tuple supplies the bound \(L(X)\).

For \(s\ge1\), put

\[
R_s=2^s,\qquad h_s=h_{\max\{1,R_s/2\}}.
\tag{1}
\]

Consider the closed radial band \(R_s/2\le L(X)\le2R_s\). Diagonal traceless tuples in the normalized ball of radius \(2R_s\) have an \(R_sh_s\)-net with at most

\[
K_s\le(1+4/h_s)^{9N}\le(5/h_s)^{9N}
\tag{2}
\]

points \(D_{s,j}\). Simultaneous diagonalization and the preceding approximation show that every valley point in this band is within normalized distance \(3R_sh_s\) of one of the gauge orbits \(SU(N)\cdot D_{s,j}\). Unitary and special-unitary conjugation orbits coincide, because a scalar phase corrects the determinant without changing conjugation.

In the ordinary Euclidean metric of the Hamiltonian, define

\[
d_{s,j}(X)=\operatorname{dist}_{\rm HS}
(X,SU(N)\cdot D_{s,j}),\qquad
r_s=3\sqrt N\,R_sh_s.
\tag{3}
\]

Each \(d_{s,j}\) is gauge invariant and \(1\)-Lipschitz. On the stated valley band, \(\min_jd_{s,j}(X)\le r_s\). Passing to orbit distances removes the \(N^2\) unitary-net exponent from the number of labels; only the diagonal parameters in (2) are needed.

## Smooth partition

The following finite-cover construction is used with \(K=K_s\) and \(r=r_s\). Start from

\[
f_j^0(X)=\left(1-\frac{2d_j(X)}{3r}\right)_+.
\]

Convolve with a nonnegative smooth radial probability kernel supported in the Euclidean ball of radius \(r/4\), obtaining \(f_j\). The convolution is gauge invariant, smooth, and takes values in \([0,1]\). Its Lipschitz constant remains at most \(2/(3r)\), independently of the ambient dimension. Its support lies in \(d_j\le7r/4\), and \(f_j\ge1/6\) whenever \(d_j\le r\).

Let

\[
p=\max\{1,\lceil(\log K)/2\rceil\},\qquad
\chi_j=\frac{f_j^p}{(\sum_\ell f_\ell^{2p})^{1/2}}.
\tag{4}
\]

The denominator is positive on an open neighborhood of the covered region. On that neighborhood the functions are smooth, gauge invariant, and obey \(\sum_j\chi_j^2=1\). Differentiating the normalized vector and then applying Hölder gives

\[
\begin{aligned}
\sum_j|\nabla\chi_j|^2
&\le p^2\left(\frac{2}{3r}\right)^2
\frac{\sum_jf_j^{2p-2}}{\sum_jf_j^{2p}}\\
&\le\frac{16p^2K^{1/p}}{r^2}
\le\frac{16e^2p^2}{r^2}.
\end{aligned}
\tag{5}
\]

The lower bound \(\max_j f_j\ge1/6\) is used in the second line. For \(p=1\), zero-valued terms can be omitted or bounded by continuity. This construction has a logarithmic squared dependence on the number of regions, instead of a factor proportional to \(K\). Compact support is retained.

## Radial partition

Fix a smooth nondecreasing \(\theta:[0,1]\to[0,\pi/2]\), flat at both endpoints, with \(\theta(0)=0\), \(\theta(1)=\pi/2\), and \(\|\theta'\|_\infty=C_\theta\). For \(2^s\le L\le2^{s+1}\), \(s\ge0\), set the only nonzero radial factors there to

\[
\varphi_s=\cos\theta(\log_2L-s),\qquad
\varphi_{s+1}=\sin\theta(\log_2L-s).
\]

For \(L\le1\), set \(\varphi_0=1\) and all other factors to zero. These definitions join smoothly, including at the origin. They satisfy

\[
\sum_{s\ge0}\varphi_s^2=1,\qquad
\sum_{s\ge0}|\nabla\varphi_s|^2
\le\frac{C_\theta^2}{N(\log2)^2L^2}
\quad(L\ge1),
\tag{6}
\]

and the derivatives vanish for \(L<1\). The support of \(\varphi_0\) lies in \(L\le2\); for \(s\ge1\), the support of \(\varphi_s\) lies in \(R_s/2\le L\le2R_s\).

For each \(s\ge1\), use (4) on its orbit cover and put

\[
\xi_0=\varphi_0,\qquad
\xi_{s,j}=\varphi_s\chi_{s,j}.
\tag{7}
\]

These are smooth gauge-invariant functions on \(\mathcal V_N\). To justify their definition where a shell denominator vanishes, first define the product on the open set where that denominator is positive, and extend it by zero elsewhere in the valley. Every valley point in the closed radial support has the uniform positive-denominator bound. At any other point where the denominator vanishes, the radial factor vanishes on a neighborhood. Thus the extension is smooth; no globally positive shell denominator is asserted.

The partition is locally finite and satisfies
\(\xi_0^2+\sum_{s,j}\xi_{s,j}^2=1\).
The mixed gradient terms vanish after summing the orbit labels. Hence its exact kinetic IMS multiplier obeys

\[
W_N=\frac1{2N}\left(|\nabla\xi_0|^2+
\sum_{s,j}|\nabla\xi_{s,j}|^2\right)
\le\mathfrak D,
\tag{8}
\]

where one explicit rank- and mass-independent constant is

\[
\boxed{
\mathfrak D=
\frac{C_\theta^2}{8(\log2)^2}
+\frac{200e^2}{9}(\log5)^2.
}
\tag{9}
\]

Indeed, \(p_s/N\le1/2+(9/2)\log(5/h_s)\le5\log(5/h_s)\). Equations (3) and (5) bound each angular IMS contribution by
\((200e^2/9)\log^2(5/h_s)/(R_s^2h_s^2)\).
Since \(h_s\ge R_s^{-\alpha}\), the latter ratio is at most
\((\log5+\alpha\log R_s)^2R_s^{-2+2\alpha}\le(\log5)^2\).
The last inequality follows by differentiating in \(\log R_s\); the expression is decreasing for \(R_s\ge1\) at the stated value of \(\alpha\). Equation (6), \(N\ge2\), and \(L\ge1\) give the first term of (9).

## Dirichlet form and trace

Use the open gauge-invariant regions

\[
\begin{aligned}
\Omega_0&=\mathcal V_N\cap\{L<3\},\\
\Omega_{s,j}
&=\mathcal V_N
\cap\{R_s/3<L<3R_s\}
\cap\{d_{s,j}<2r_s\}.
\end{aligned}
\tag{10}
\]

The support conditions above give strict radial and orbit-distance margins inside these regions. For every compactly supported smooth valley singlet vector, multiplication by its corresponding \(\xi\) gives a local Dirichlet core vector. The compact support also supplies the margin from the original valley boundary.

Let \(q^{\rm v}_{N,m}\) be the exact singlet Dirichlet form on the valley, and let \(q_{a,N,m}^D\) denote its restrictions to the regions in (10). The kinetic IMS identity is

\[
q_{0,N,m}^D[\xi_0\Psi]
+\sum_{s,j}q_{s,j,N,m}^D[\xi_{s,j}\Psi]
=q^{\rm v}_{N,m}[\Psi]+\langle W_N\rangle_\Psi
\le q^{\rm v}_{N,m}[\Psi]+\mathfrak D\|\Psi\|^2.
\tag{11}
\]

All bosonic multiplication terms, the complete Yukawa matrix, and the regulator retain their original coefficients. Every local form is nonnegative because it is a singlet Dirichlet restriction of \(H_N+M_m\), with \(H_N\ge0\). Equation (11) consequently extends the localization isometry continuously to the full closed form domains.

Min–max then gives the actual ordinary-trace comparison

\[
\boxed{
Z^{\rm v,D}_{N,m}(\beta)
\le e^{\beta\mathfrak D}
\left[
Z^D_{0,N,m}(\beta)+
\sum_{s\ge1}\sum_{j=1}^{K_s}Z^D_{s,j,N,m}(\beta)
\right].
}
\tag{12}
\]

Each local operator has compact resolvent. On a shell,
\(H^D_{s,j,N,m}\ge N^2m^2R_s^2/18\),
so the direct sum also has compact resolvent. Its heat trace is finite by the weighted estimate below. The argument uses eigenvalue ordering, not operator monotonicity of the exponential.

## Radial weight and label entropy

The region (10) has \(L>R_s/3\). Retaining half the mass potential and using the other half as a scalar floor yields

\[
H^D_{s,j,N,m}
\ge H^D_{s,j,N,m/\sqrt2}
+\frac{N^2m^2R_s^2}{36}.
\]

Therefore

\[
Z^D_{s,j,N,m}(\beta)
\le e^{-\beta N^2m^2R_s^2/36}
Z^D_{s,j,N,m/\sqrt2}(\beta).
\tag{13}
\]

Put

\[
\mathcal T_N(\beta,m)
=\sup_{s\ge1,\ 1\le j\le K_s}
Z^D_{s,j,N,m}(\beta),\qquad
S_N(\beta,m)=\sum_{s\ge1}K_s
e^{-\beta N^2m^2R_s^2/36}.
\]

The supremum is finite at fixed rank and positive mass, since each local trace is bounded by the complete trace. Equations (12)–(13) give

\[
\boxed{
Z^{\rm v,D}_{N,m}(\beta)
\le e^{\beta\mathfrak D}
\left[
Z^D_{0,N,m}(\beta)
+S_N(\beta,m)\mathcal T_N(\beta,m/\sqrt2)
\right].
}
\tag{14}
\]

An explicit bound for the entire infinite label sum is

\[
\boxed{
S_N(\beta,m)\le
5^{9N}
\max\!\left\{1,\frac{18c}{e\beta m^2}\right\}^{cN/2}
\max\!\left\{1,\frac{18}{\beta m^2}\right\},
\qquad c=9\alpha=\frac1{972}.
}
\tag{15}
\]

To verify it, (2) and \(h_s\ge R_s^{-\alpha}\) give
\(K_s\le5^{9N}R_s^{cN}\).
Write \(q=cN\) and \(a=\beta N^2m^2/36\). For \(R\ge1\),

\[
R^qe^{-aR^2}
\le\max\{1,(q/(ae))^{q/2}\}e^{-aR^2/2}.
\]

Also
\(\sum_{s\ge1}e^{-a4^s/2}\le\sum_{s\ge1}e^{-as/2}
\le2/a\).
Finally, \(q/(ae)\le18c/(e\beta m^2)\) and \(2/a\le18/(\beta m^2)\), because \(N\ge2\). This proves (15), with the harmless maxima enlarging the last factors.

Thus

\[
\log S_N(\beta,m)
\le O_\beta\!\left(N(1+\log_+(1/m))\right),
\qquad
\limsup_{N\to\infty}N^{-2}\log S_N(\beta,m)\le0
\tag{16}
\]

at every fixed positive mass. The infinitely many radial bands and all orbit labels have no positive planar entropy cost in the prescribed order of limits.

## Controlled core

The core trace in (14) already has a uniform mass-independent planar bound. On \(L<3\), the pointwise fermion estimate gives
\(\|F(X)\|\le12\sqrt2\,N^2\).
Drop the positive potentials, enlarge to the Euclidean ball of radius \(3\sqrt N\), and include the full fermion dimension. The free Dirichlet heat-kernel bound gives

\[
Z^D_{0,N,m}(\beta)
\le e^{12\sqrt2\beta N^2}2^{8d}
\frac{(9N^2/(2\beta))^{D/2}}{\Gamma(1+D/2)}
\le e^{C_0(\beta)N^2},
\tag{17}
\]

where one choice is

\[
C_0(\beta)=12\sqrt2\,\beta+8\log2+
\frac92\log_+\!\left(\frac{4e}{3\beta}\right).
\]

Here \(d\ge3N^2/4\) and
\(\Gamma(1+D/2)\ge(D/(2e))^{D/2}\).
No factor of \(N^2\log N\) remains.

## Remaining local trace

Equations (14)–(17) reduce a finite ordered upper-pressure bound for the complete valley to the corresponding bound for the largest actual orbit-tube Dirichlet trace. More precisely, for \(A_N=Z^{\rm v,D}_{N,m}\), \(Z^D_{0,N,m}\), or \(\mathcal T_N(\beta,m)\), define

\[
P_A^+(\beta)=\lim_{m\downarrow0}\limsup_{N\to\infty}
\frac1{N^2}\log A_N(\beta,m).
\]

The outer limits exist as extended-real limits because the domains are independent of mass and all three traces are monotone under mass removal. Then

\[
\boxed{
P_{\rm v}^+(\beta)
=\max\{P_0^+(\beta),P_{\mathcal T}^+(\beta)\},
\qquad
P_0^+(\beta)\le C_0(\beta).
}
\tag{18}
\]

The upper inequality follows from (14), (16), and invariance of the outer mass envelope under \(m\mapsto m/\sqrt2\). The reverse inequality is the same-mass Dirichlet inclusion for the core and every tube. This statement allows extended-real envelopes and asserts neither rank convergence nor an energy limit.

At the sufficiently low temperatures covered by the global reduction, \(P_{\rm full}^+=P_{\rm v}^+\). Thus (18) also reduces the original ordinary full-singlet upper-pressure problem to this family of actual local tube operators.

The unresolved object is now an explicitly defined family of genuine singlet Dirichlet operators, with a complete smooth localization and controlled label cost. The construction preserves every transverse boson and fermion and makes no fast-vacuum assumption. It also does not prove that a frozen oscillator comparison is valid on the tubes: their normalized Hilbert–Schmidt radius does not bound internal operator norms, and all eigenvalue collisions remain present. A local operator comparison retaining the physical cancellation, followed by a mass-uniform bound for \(\mathcal T_N\), remains necessary before this reduction can prove a full thermal upper bound or the target energy law.

The [frozen-oscillator obstruction](valley-frozen-oscillator-obstruction.md) makes one limitation precise. Genuine singlet states in valley tubes at this relative width exclude a uniform fixed positive fraction of the specified center-frozen quadratic potential with only an \(O_m(N^2R^2)\) scalar repair. This rules out that comparison based only on the general tube hypotheses; it does not rule out a more selective or adaptive physical fast-mode decomposition.
