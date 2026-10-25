# Warm bosonic shell transfer

The actual BFSS heat trace on a gauge-invariant bounded shell has an upper bound by an explicit positive bosonic orbit integral. Positivity of the complete Hamiltonian allows that integral to be evaluated at inverse temperature of order \(y^{-1}\), paying only \(\exp(CN^2)\) for the full Yukawa term. The gauge projection remains inside the integral, and all fermions cost only their original finite dimension.

This is an exact transfer, not the required shell heat bound. The resulting global warmed integral has a large coincident-block region with an extensive power of \(y\); the [collision obstruction](warm-bosonic-collision-obstruction.md) shows why generic regular-stratum counting does not bound it by \(\exp(CN^2)y^{O(N)}\). Warming an already localized small-dimensional remainder remains a separate possibility.

The [entry](../ENTRY.md) was read in full. The Markdown style skill was applied. The positive-spectrum comparison is [partial fiber heat transfer](partial-fiber-heat-transfer.md#positive-spectrum-and-a-warmer-comparison); the shell is the actual Cartesian shell in [angular shell heat transfer](angular-shell-heat-transfer.md). The derivation below retains the original coupling, energy zero, trace and gauge group. It has not undergone an independent review.

## Shell and scalar comparison

Put

\[
d=N^2-1,\qquad n=9d,\qquad D_F=2^{8d},
\qquad h=\frac18.
\tag{1}
\]

Let \(\Omega\) be any gauge-invariant open subset of

\[
\left\{X:\ y-h<\frac{|X|}{\sqrt{2N}}<y+h\right\},
\qquad y\ge1.
\tag{2}
\]

The angular part may be the whole sphere or an actual invariant orbit neighborhood. All coordinates are the original trace-orthonormal traceless Hermitian coefficients. Haar measure on \(SU(N)\) is normalized to one.

On \(L^2(\Omega)\), define the scalar bosonic Dirichlet operator

\[
K_{B,N}^{\Omega,D}=T_N^{\Omega,D}+V_N,
\qquad
T_N^{\Omega,D}=-\frac{\Delta_{\Omega,D}}{2N},
\qquad
V_N(X)=\frac N2\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2.
\tag{3}
\]

Let \(K_N=K_{B,N}^{\Omega,D}\otimes1_{\mathcal F_N}\), and let \(H_N^{\Omega,D}\) be the actual original BFSS Dirichlet operator, restricted to simultaneous gauge singlets. Since this is a form restriction of the physical supercharge square,

\[
H_N^{\Omega,D}\succeq0.
\tag{4}
\]

The original Yukawa norm bound on (2) is

\[
\|F(X)\|\le8N\sqrt d\,(y+h)\le E_*,
\qquad E_*:=8N^2(y+h).
\tag{5}
\]

Thus, on the same physical form domain,
\(H_N^{\Omega,D}\succeq K_N-E_*\).
For \(0<\tau\le\beta\), combine this with (4):

\[
\beta H_N^{\Omega,D}-\tau K_N
=(\beta-\tau)H_N^{\Omega,D}
+\tau(H_N^{\Omega,D}-K_N)
\succeq-\tau E_*.
\]

Min-max gives

\[
\boxed{
Z_{H,\mathrm{phys}}^\Omega(\beta)
\le e^{\tau E_*}
\operatorname{Tr}_{\mathrm{phys}}e^{-\tau K_N}.
}
\tag{6}
\]

Every operator in (6) has compact resolvent and finite heat trace: the domain is bounded, all multiplication coefficients are bounded on it, and the kinetic operator is elliptic. No infrared limiting argument is needed for this step.

## Charged bosons and the fermion module

The scalar heat kernel \(k_{B,\tau}(X,X')\) of \(K_{B,N}^{\Omega,D}\) is real and nonnegative. This follows, for example, from the killed Brownian representation with the nonnegative scalar weight \(e^{-\int V_N}\). Because \(\Omega\) and \(V_N\) are invariant under conjugation, the operator commutes with the bosonic group representation
\((U_B(g)f)(X)=f(g^{-1}Xg)\).

Its twisted trace is therefore

\[
B_\tau(g):=\operatorname{Tr}\!\left(U_B(g)e^{-\tau K_{B,N}^{\Omega,D}}\right)
=\int_\Omega k_{B,\tau}(g^{-1}Xg,X)\,dX
\ge0.
\tag{7}
\]

All these traces are finite; the trace norm also bounds their absolute values uniformly in \(g\). Let \(\chi_F(g)\) be the character of the complete original fermion representation. The simultaneous singlet projector gives exactly

\[
\operatorname{Tr}_{\mathrm{phys}}e^{-\tau K_N}
=\int_{SU(N)}\chi_F(g)B_\tau(g)\,dg.
\tag{8}
\]

Using \(|\chi_F(g)|\le D_F\) and the pointwise positivity in (7) proves

\[
\boxed{
\operatorname{Tr}_{\mathrm{phys}}e^{-\tau K_N}
\le D_F\,\operatorname{Tr}_{\mathrm{boson\ singlet}}
e^{-\tau K_{B,N}^{\Omega,D}}.
}
\tag{9}
\]

Thus all charged bosonic sectors that can pair with the fermions are retained before the inequality is taken. They are not replaced by separately singlet states through an assumed tensor decomposition.

Equation (9) is special to a scalar positivity-preserving reference. It makes no assertion that the actual BFSS fermion-weighted twisted heat trace is pointwise nonnegative.

## Projected Golden–Thompson bound

The bosonic singlet projector commutes with \(T_N^{\Omega,D}\) and \(V_N\) separately. Golden–Thompson on its invariant Hilbert subspace gives

\[
\operatorname{Tr}_{\mathrm{boson\ singlet}}
e^{-\tau(T_N^{\Omega,D}+V_N)}
\le
\operatorname{Tr}_{\mathrm{boson\ singlet}}
\left(e^{-\tau T_N^{\Omega,D}}e^{-\tau V_N}\right).
\tag{10}
\]

Here \(V_N\) is bounded on \(\Omega\), so this is the usual semibounded trace inequality with no form-domain ambiguity. Inserting the normalized Haar projector, the right side equals

\[
\int_\Omega e^{-\tau V_N(X)}
\int_{SU(N)}
k_{T,\tau}(g^{-1}Xg,X)\,dg\,dX.
\tag{11}
\]

The Dirichlet scalar heat kernel is bounded by the free kernel at every pair of points:

\[
0\le k_{T,\tau}(X,X')
\le
\left(\frac N{2\pi\tau}\right)^{n/2}
\exp\!\left[-\frac N{2\tau}|X-X'|^2\right].
\tag{12}
\]

The killed Brownian representation establishes (12) by restricting free paths to those remaining in \(\Omega\). It is an off-diagonal bound, as required by the group insertion in (11).

Combining (6), (9)–(12) proves the explicit positive upper bound

\[
\boxed{
\begin{aligned}
Z_{H,\mathrm{phys}}^\Omega(\beta)
\le {}&D_F\,e^{8\tau N^2(y+h)}
\left(\frac N{2\pi\tau}\right)^{9d/2}\\
&\times\int_\Omega e^{-\tau V_N(X)}
\int_{SU(N)}
\exp\!\left[-\frac N{2\tau}|X-gXg^{-1}|^2\right]dg\,dX,
\qquad 0<\tau\le\beta.
\end{aligned}
}
\tag{13}
\]

No group-volume normalization is omitted. Both the Lebesgue measure and the Gaussian prefactor use the same original trace-orthonormal coordinates. The bound applies to arbitrary invariant Dirichlet subsets of the shell.

## Radius-dependent inverse temperature

Fix a compact interval \(I=[\beta_0,\beta_1]\subset(0,\infty)\), and choose a constant \(0<b\le\min\{1,\beta_0\}\). Set

\[
\tau=\frac by,\qquad \lambda=y^3,\qquad X=yZ.
\tag{14}
\]

Then \(0<\tau\le\beta\) for every \(\beta\in I\), and
\[
D_F e^{8\tau N^2(y+h)}
\le\exp\!\left[(8\log2+9b)N^2\right].
\tag{15}
\]

Let \(\Omega_y'=y^{-1}\Omega\). Its radial range is
\[
\sqrt{2N}(1-h/y)<|Z|<\sqrt{2N}(1+h/y).
\]
Homogeneity of the quartic and the ordinary coordinate Jacobian turn the last two factors in (13) into

\[
\begin{aligned}
\mathcal J_{N,b}(\Omega_y';y)
:={}&
\left(\frac N{2\pi b}\right)^{9d/2}
\lambda^{9d/2}\\
&\times
\int_{\Omega_y'}\int_{SU(N)}
\exp[-\lambda\Phi_{N,b}(Z,g)]\,dg\,dZ,
\end{aligned}
\tag{16}
\]

where the nonnegative action is

\[
\boxed{
\Phi_{N,b}(Z,g)
=bV_N(Z)+\frac N{2b}|Z-gZg^{-1}|^2.
}
\tag{17}
\]

In particular,

\[
\boxed{
Z_{H,\mathrm{phys}}^\Omega(\beta)
\le e^{(8\log2+9b)N^2}\,
\mathcal J_{N,b}(\Omega_y';y).
}
\tag{18}
\]

The integral is a commutator-quartic integral in nine Hermitian matrices coupled to one compact group variable. Its group factor retains the color-orbit constraint that would be lost by replacing it with one.

## Collision boundary

On a regular commuting configuration, the combined quadratic normal dimension of the nine matrix variables and the group variable is \(9[d-(N-1)]\). Formal Gaussian counting there would cancel the extensive power in the prefactor of (16), leaving only a rank-linear power of \(y\). That count is not uniform over the commuting cone.

A cluster of rank \(N-1\) separated from one color gives a different scale. In normalized variables, its nine internal traceless matrices and its internal Lie-algebra group coordinate can all vary on scale \(\lambda^{-1/4}\), with \(\lambda\Phi_{N,b}=O_N(1)\). The internal volume then has exponent \(10[(N-1)^2-1]/4\), rather than a regular Gaussian exponent. The shell thickness and the restricted cross coordinates change this exponent only by \(O(N)\).

The [constructive collision lower bound](warm-bosonic-collision-obstruction.md) makes that observation precise. For the whole shell, it gives a positive constant depending on fixed \(N,b\) and a lower bound for \(\mathcal J_{N,b}\) with a power of \(y\) growing quadratically in \(N\). Consequently this explicit global warmed integral cannot satisfy a bound \(e^{CN^2}(1+y)^{cN}\) with constants independent of rank and radius.

This does not refute an upper bound for the original physical trace: (18) is only an upper comparison, and its right side may overcount thermally irrelevant states. It identifies the loss in this particular global route. Warming the entire large internal block gives it a high-temperature bosonic entropy that the original fixed-temperature problem did not require.

The transfer (13) remains useful on regions where large unresolved internal blocks have already been retained at their original temperature, or where the warmed coordinate dimension is sufficiently small. Such a local use requires an actual decomposition establishing that separation. Neither the positive orbit integral nor its regular-stratum dimension count supplies it.
