# Global valley reduction

This note gives a complete gauge-invariant localization of the original BFSS configuration space into a classically controlled region and a quantitative valley region. The complete Dirichlet heat trace on the former has a mass-independent \(e^{O_\beta(N^2)}\) upper bound. The localization error has vanishing normalized cost when rank is taken first at fixed positive mass. Thus the outstanding upper-trace problem is confined to the valley region, without imposing any internal-amplitude cutoff or assuming a fast vacuum.

At sufficiently low temperature and sufficiently small fixed positive mass, the full trace divided by the valley Dirichlet trace equals \(1+O_{\beta,m}(N^{-1})\). Their normalized pressures differ by \(O_{\beta,m}(N^{-3})\), their normalized thermal energies differ by \(O_{\beta,m}(N^{-1})\), and the full Gibbs probability outside the valley is \(O_{\beta,m}(N^{-1})\). Thus the fixed-mass rank-limit questions reduce to the valley operator at the same mass. This does not prove that either reduced sequence converges or establish the target low-temperature law.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. Inputs are the [pointwise fermion bound](pressure-limit.md#fermion-estimate), [bosonic heat theorem](bosonic-heat-bound.md), and [uniformly vanishing regulated ground density](smooth-frequency-bound.md). An [independent audit](cluster-global-review.md) checks the gradient constants, singlet form domains, trace comparison, pressure envelope, counting argument, and spatial Gibbs bound.

## Complete partition

Write

\[
d=N^2-1,\qquad
a_N=\sqrt{32Nd},\qquad
R(X)^2=\sum_{I=1}^9\operatorname{Tr}X_I^2,\qquad
\rho_N(X)=\sqrt{R(X)^2+N}.
\]

The smooth positive denominator regularizes the origin at the natural Hilbert–Schmidt scale \(\sqrt N\). Define

\[
u_N(X)=\frac{V(X)}{a_N\rho_N(X)}.
\tag{1}
\]

Choose a smooth nondecreasing function \(\theta:[0,\infty)\to[0,\pi/2]\) that is zero below four, equals \(\pi/2\) above eight, and satisfies \(\|\theta'\|_\infty=C_\theta<\infty\). Put

\[
\chi_{\rm v}=\cos\theta(u_N),\qquad
\chi_{\rm b}=\sin\theta(u_N).
\tag{2}
\]

These gauge-invariant scalar functions obey \(\chi_{\rm v}^2+\chi_{\rm b}^2=1\). Their supports lie respectively in \(u_N\le8\) and \(u_N\ge4\). Use the enlarged open regions

\[
\mathcal V_N=\{u_N<16\},\qquad
\mathcal B_N=\{u_N>2\}.
\tag{3}
\]

They cover the complete configuration space. The labels denote the valley and the classically controlled bulk; they do not designate thermodynamic phases.

Let \(H^{{\rm v},D}_{N,m}\) and \(H^{{\rm b},D}_{N,m}\) be the singlet Dirichlet form restrictions of the original Hamiltonian to these regions, and write their ordinary heat traces as \(Z^{{\rm v},D}_{N,m}\) and \(Z^{{\rm b},D}_{N,m}\). The regions depend on rank but not on mass or temperature.

## Localization error

The quartic gradient has the global bound

\[
|\nabla V|^2\le16NR^2V.
\tag{4}
\]

Indeed,

\[
\|\nabla_{X_I}V\|_{\rm HS}
\le2N\sum_{J\ne I}\|X_J\|_{\rm op}
\|[X_I,X_J]\|_{\rm HS}.
\]

Cauchy–Schwarz bounds the square by
\(4N^2R^2\sum_{J\ne I}\|[X_I,X_J]\|_{\rm HS}^2\).
Summing \(I\) and using
\(V=(N/2)\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2\)
proves (4).

On the transition region, where \(4\le u_N\le8\),

\[
\begin{aligned}
|\nabla u_N|^2
&\le
\frac{2|\nabla V|^2}{a_N^2\rho_N^2}
+\frac{2u_N^2R^2}{\rho_N^4}\\
&\le256\frac{N}{a_N}\rho_N+\frac{128}{\rho_N^2}.
\end{aligned}
\tag{5}
\]

The exact IMS multiplier is therefore bounded by

\[
\begin{aligned}
W_N&:=\frac1{2N}
\left(|\nabla\chi_{\rm v}|^2+|\nabla\chi_{\rm b}|^2\right)\\
&\le\frac{128C_\theta^2}{a_N}\rho_N
+\frac{64C_\theta^2}{N\rho_N^2}.
\end{aligned}
\tag{6}
\]

Use \(\rho_N\le R+\sqrt N\), \(\rho_N^2\ge N\), and the scalar regulator \(M_m=Nm^2R^2/2\). Completing the remaining linear term gives

\[
\boxed{
W_N\le\frac12M_m+\delta_{N,m},
\qquad
\delta_{N,m}
=\frac{16\sqrt2\,C_\theta^2}{\sqrt d}
+\frac{64C_\theta^2}{N^2}
+\frac{512C_\theta^4}{N^2d\,m^2}.
}
\tag{7}
\]

For the last coefficient, the maximum of
\((128C_\theta^2/a_N)R-Nm^2R^2/4\)
is \(512C_\theta^4/(N^2d\,m^2)\).
In particular,

\[
\frac{\delta_{N,m}}{N^2}\longrightarrow0
\quad(N\to\infty)
\tag{8}
\]

at every fixed positive mass. No estimate uniform in both rank and mass is claimed for this particular error.

## Singlet form and trace

Let \(q_{N,m}\) denote the prescribed singlet form. The kinetic IMS identity and (7) give

\[
\begin{aligned}
&q_{N,m/\sqrt2}[\chi_{\rm v}\Psi]
+q_{N,m/\sqrt2}[\chi_{\rm b}\Psi]\\
&\qquad=q_{N,m}[\Psi]
-\frac12\langle M_m\rangle_\Psi
+\langle W_N\rangle_\Psi\\
&\qquad\le q_{N,m}[\Psi]
+\delta_{N,m}\|\Psi\|^2.
\end{aligned}
\tag{9}
\]

The mass changes to \(m/\sqrt2\), not \(m/2\). Every other term retains its original coefficient and energy zero.

For the domain justification, first take a compactly supported invariant smooth core vector. On its compact support, the cutoff supports have positive distance from the complements of the open regions in (3), because their values of \(u_N\) have strict margins. A uniform Euclidean margin at infinity is unnecessary. The localized vectors are in the corresponding Dirichlet form cores. The two local singlet forms are nonnegative. Equation (9) therefore extends the localization map continuously to the full closed form domain and maps it into the direct sum of the local closed domains.

The map \(\Psi\mapsto(\chi_{\rm v}\Psi,\chi_{\rm b}\Psi)\) is an isometry. Min–max applied to (9), followed by summing eigenvalue exponentials, gives the complete-space trace bound

\[
\boxed{
Z_{N,m}(\beta)\le e^{\beta\delta_{N,m}}
\left[
Z^{{\rm v},D}_{N,m/\sqrt2}(\beta)
+Z^{{\rm b},D}_{N,m/\sqrt2}(\beta)
\right].
}
\tag{10}
\]

All operators here have compact resolvent at positive mass. The trace argument uses eigenvalue ordering, not operator monotonicity of the exponential.

## Controlled bulk

On \(\mathcal B_N\), the pointwise fermion estimate gives

\[
F(X)\ge-a_NR(X)\ge-\frac12V(X).
\]

Thus the complete local singlet Hamiltonian, at any positive mass, satisfies

\[
H^{{\rm b},D}_{N,m}\ge T^D+\frac12V.
\]

Enlarging the scalar Dirichlet domain to the complete configuration space and retaining the complete fermion dimension yields

\[
Z^{{\rm b},D}_{N,m}(\beta)
\le2^{8d}\operatorname{Tr}_{\rm scalar}
e^{-\beta(T+V/2)}.
\tag{11}
\]

Quartic dilation makes \(T+V/2\) unitarily equivalent to \(2^{-1/3}H_b\). The reviewed bosonic heat theorem consequently proves

\[
\boxed{
Z^{{\rm b},D}_{N,m}(\beta)
\le B_N(\beta):=
2^{8d}e^{C_bN^2}
(\beta2^{-1/3})^{-\kappa_N},
\qquad
\kappa_N=\frac{27}{4}(N^2+N-2).
}
\tag{12}
\]

Here \(C_b\) is the universal constant in that theorem. The bound is uniform in positive mass and rank. Its planar logarithmic upper bound is

\[
b(\beta)=C_b+\frac{41}{4}\log2-\frac{27}{4}\log\beta,
\qquad
\limsup_N\frac{\log B_N(\beta)}{N^2}\le b(\beta).
\tag{13}
\]

This controls genuinely high-amplitude configurations whenever their quartic potential dominates the possible negative fermionic energy. No bound on individual matrix operator norms is used.

## Pressure envelope

Write \(p_{N,m}=N^{-2}\log Z_{N,m}\), and \(p^{{\rm v},D}_{N,m}\) for the analogous valley pressure. Define the ordered envelopes

\[
\begin{aligned}
P^+(\beta)&=\limsup_{m\downarrow0}\limsup_{N\to\infty}p_{N,m}(\beta),&
P^-(\beta)&=\liminf_{m\downarrow0}\liminf_{N\to\infty}p_{N,m}(\beta),\\
P_{\rm v}^+(\beta)&=\limsup_{m\downarrow0}\limsup_{N\to\infty}p^{{\rm v},D}_{N,m}(\beta),&
P_{\rm v}^-(\beta)&=\liminf_{m\downarrow0}\liminf_{N\to\infty}p^{{\rm v},D}_{N,m}(\beta).
\end{aligned}
\]

Dirichlet restriction gives \(p^{{\rm v},D}_{N,m}\le p_{N,m}\). Combining this with (8), (10), and (12), and observing that replacing \(m\) by \(m/\sqrt2\) does not change a mass envelope, proves

\[
\boxed{
P_{\rm v}^+(\beta)\le P^+(\beta)
\le\max\{P_{\rm v}^+(\beta),b(\beta)\}.
}
\tag{14}
\]

In particular, finiteness from above of the ordered full-pressure envelope is equivalent to finiteness from above of its valley counterpart. This is a reduction of the global trace problem to one explicitly defined Dirichlet region.

For all sufficiently large \(\beta\), equation (13) has \(b(\beta)<0\). At such a fixed inverse temperature, let
\(\overline g(m)=\sup_{N\ge2}N^{-2}\inf\sigma H_{N,m}\).
The proved ground bound gives \(\overline g(m)\to0\), and hence

\[
Z_{N,m}(\beta)\ge e^{-\beta N^2\overline g(m)}.
\]

For every sufficiently small fixed \(m\), the bulk upper bound is exponentially smaller in \(N^2\) than \(e^{-\beta\delta_{N,m}}Z_{N,m}\). Rearranging (10) gives

\[
Z^{{\rm v},D}_{N,m/\sqrt2}
\ge e^{-\beta\delta_{N,m}}Z_{N,m}-B_N,
\]

whose subtraction has vanishing logarithmic effect after division by \(N^2\). Thus both the rank upper and rank lower pressure envelopes of the valley at \(m/\sqrt2\) dominate their full-space counterparts at \(m\). Taking the subsequent upper and lower mass envelopes and using the reverse same-mass Dirichlet inequality proves

\[
\boxed{
P^+(\beta)=P_{\rm v}^+(\beta),\qquad
P^-(\beta)=P_{\rm v}^-(\beta)
\quad\text{for all sufficiently large }\beta.
}
\tag{15}
\]

These equalities allow extended-real values. They neither assert \(P^+=P^-\) nor establish the full rank limit at any fixed positive mass. They do not identify Gibbs spatial probabilities or permit differentiation into the required energy law.

## Same-mass trace comparison

The mass shift in (10) can be made rank dependent and removed at the level of the ordinary trace. The result is

\[
\boxed{
0\le \log\frac{Z_{N,m}(\beta)}{Z^{{\rm v},D}_{N,m}(\beta)}
\le \frac{C_{\beta,m}}{N}
\quad(N\ge N_0(\beta,m)),
}
\tag{16}
\]

whenever \(b(\beta)<0\) and \(m>0\) is sufficiently small for that fixed \(\beta\). The constants are finite; their mass dependence is not claimed to be uniform.

To prove this, retain \(\eta_N=N^{-3}\) of the original mass potential for the IMS error, instead of one half. The same square completion as in (7) gives

\[
W_N\le\eta_N M_m+\widetilde\delta_{N,m},
\qquad
\widetilde\delta_{N,m}
=\frac{16\sqrt2\,C_\theta^2}{\sqrt d}
+\frac{64C_\theta^2}{N^2}
+\frac{256C_\theta^4N}{d\,m^2}.
\tag{17}
\]

Consequently,

\[
Z_{N,m}(\beta)\le e^{\beta\widetilde\delta_{N,m}}
\left[
Z^{{\rm v},D}_{N,m\sqrt{1-\eta_N}}(\beta)
+B_N(\beta)
\right].
\tag{18}
\]

The unregulated Dirichlet singlet form remains nonnegative. Thus, on the common positive-mass form domain,

\[
H^{{\rm v},D}_{N,m\sqrt{1-\eta_N}}
\ge(1-\eta_N)H^{{\rm v},D}_{N,m},
\]

and min–max gives

\[
p^{{\rm v},D}_{N,m\sqrt{1-\eta_N}}(\beta)
\le p^{{\rm v},D}_{N,m}(\beta(1-\eta_N)).
\tag{19}
\]

Only a uniform temperature Lipschitz bound for this local pressure is now needed. Put \(k=-b(\beta)>0\). Choose \(m\) so small that

\[
2\beta\,\overline g(\sqrt2m)<k/4.
\tag{20}
\]

Apply the already proved half-mass split (10) at full mass \(\sqrt2m\) and inverse temperature \(2\beta\). Since \(b(2\beta)\le-k\), subtraction of the exponentially smaller bulk term and (8) give, for all sufficiently large \(N\),

\[
p^{{\rm v},D}_{N,m}(2\beta)\ge-k/3.
\tag{21}
\]

Meanwhile, the existing global fixed-mass pressure bound supplies a finite \(U_{\beta,m}\ge0\) such that

\[
p^{{\rm v},D}_{N,m}(\beta/2)
\le p_{N,m}(\beta/2)\le U_{\beta,m}
\quad\text{for every }N.
\tag{22}
\]

The local Hamiltonian is nonnegative, so its pressure is decreasing and convex in inverse temperature. Equations (21)–(22) bound its slope on \([3\beta/4,\beta]\) by

\[
\left|\partial_s p^{{\rm v},D}_{N,m}(s)\right|
\le\frac{4(U_{\beta,m}+k/3)}{\beta}.
\]

Because \(1-\eta_N\ge3/4\), equation (19) therefore costs at most

\[
p^{{\rm v},D}_{N,m}(\beta(1-\eta_N))
-p^{{\rm v},D}_{N,m}(\beta)
\le\frac{4(U_{\beta,m}+k/3)}{N^3}.
\tag{23}
\]

Also \(p^{{\rm v},D}_{N,m}(\beta)\ge-k/3\), while
\(N^{-2}\log B_N(\beta)\le-k/2\) for large \(N\).
Combining (18)–(23) gives the explicit upper difference

\[
\begin{aligned}
\log\frac{Z_{N,m}(\beta)}{Z^{{\rm v},D}_{N,m}(\beta)}
\le{}&
\frac{4(U_{\beta,m}+k/3)}N+\beta\widetilde\delta_{N,m}\\
&+\log(1+e^{-kN^2/6}).
\end{aligned}
\tag{24}
\]

The right side is \(O_{\beta,m}(N^{-1})\). The reverse inequality is the same-mass Dirichlet restriction. This proves (16), and division by \(N^2\) gives the normalized pressure difference \(O_{\beta,m}(N^{-3})\).

In this temperature and mass range, the full and valley pressure sequences have exactly the same rank upper and rank lower limits. Hence a full-sequence pressure limit exists for one precisely when it exists for the other. This reduction still does not prove that either sequence converges. The energy comparison below uses finite-rank spectral counting rather than differentiation of a limiting pressure.

## Thermal energy comparison

Retain the temperature and mass assumptions of (16). Suppress \(N,m\) temporarily and put

\[
\varepsilon_N
=\frac{Z_{\rm full}(\beta)-Z_{\rm v}(\beta)}{Z_{\rm full}(\beta)}
=1-\frac{Z_{\rm v}(\beta)}{Z_{\rm full}(\beta)}
=O_{\beta,m}(N^{-1}).
\tag{25}
\]

Let \(n_{\rm full}(E)\) and \(n_{\rm v}(E)\) count eigenvalues at most \(E\), with multiplicity. The Dirichlet min–max principle gives the pointwise nonnegative difference
\(A(E)=n_{\rm full}(E)-n_{\rm v}(E)\ge0\).
For the unnormalized energy traces
\(Y_{\rm full}=\operatorname{Tr}(H_{\rm full}e^{-\beta H_{\rm full}})\) and \(Y_{\rm v}\), Stieltjes integration by parts gives

\[
\begin{aligned}
\Delta Z&:=Z_{\rm full}-Z_{\rm v}
=\beta\int_0^\infty e^{-\beta E}A(E)\,dE,\\
\Delta Y&:=Y_{\rm full}-Y_{\rm v}
=\int_0^\infty(\beta E-1)e^{-\beta E}A(E)\,dE.
\end{aligned}
\tag{26}
\]

The integrals converge because the heat traces at \(\beta/2\) are finite. Let \(U=U_{\beta,m}\) be as in (22), and choose

\[
\Lambda=\frac{2(U+\beta\overline g(m)+1)}{\beta},
\qquad S=\Lambda N^2.
\]

On \(E\le S\), use \(|\beta E-1|\le\beta S+1\). On \(E>S\), use
\(A(E)\le n_{\rm full}(E)\le e^{\beta E/2}Z_{\rm full}(\beta/2)\).
The ground bound and (22) then yield

\[
\boxed{
\frac{|\Delta Y|}{N^2Z_{\rm full}}
\le
\left(\Lambda+\frac1{\beta N^2}\right)\varepsilon_N
+\left(2\Lambda+\frac6{\beta N^2}\right)e^{-N^2}.
}
\tag{27}
\]

Indeed, the tail integral equals
\((2S+6/\beta)e^{-\beta S/2}Z_{\rm full}(\beta/2)\)
after replacing its integrand by \((\beta E+1)e^{-\beta E/2}Z_{\rm full}(\beta/2)\).

Write
\(\mathcal E_{\rm full}=Y_{\rm full}/(N^2Z_{\rm full})\)
and \(\mathcal E_{\rm v}=Y_{\rm v}/(N^2Z_{\rm v})\).
The convex slope bound preceding (23) gives
\(0\le\mathcal E_{\rm v}\le4(U+k/3)/\beta\).
Since
\(\mathcal E_{\rm full}-\mathcal E_{\rm v}
=\Delta Y/(N^2Z_{\rm full})-\varepsilon_N\mathcal E_{\rm v}\),
equations (25) and (27) prove

\[
\boxed{
|\mathcal E_{N,m}(\beta)-\mathcal E^{{\rm v},D}_{N,m}(\beta)|
=O_{\beta,m}(N^{-1}).
}
\tag{28}
\]

Thus the two energy sequences have equal rank upper and rank lower limits, and one converges precisely when the other does. This is a statement about the actual thermal energies at fixed positive mass, including any temperature where an eventual limiting pressure might fail to be differentiable. It does not assert convergence of either sequence. Whenever those rank limits exist in the required small-mass interval, the subsequent mass-limit question is identical for the full and valley Hamiltonians.

## Spatial Gibbs probability

Let \(P_{\rm v}\) be multiplication by the indicator of \(\mathcal V_N\) on the full singlet Hilbert space. Let \(\varphi_j\) be an orthonormal Dirichlet eigenbasis in that region, extended by zero, with energies \(\mu_j\). Its span is dense in \(P_{\rm v}\mathcal H_{\rm sing}\), and the global form satisfies \(q_{N,m}[\varphi_j]=\mu_j\).

Scalar Jensen applied to the global spectral measure of \(\varphi_j\) gives
\(\langle\varphi_j,e^{-\beta H_{N,m}}\varphi_j\rangle
\ge e^{-\beta\mu_j}\).
The finite first spectral moment required for this step follows from form-domain membership. Summing nonnegative diagonal matrix elements proves
\(\operatorname{Tr}(P_{\rm v}e^{-\beta H_{N,m}})\ge Z^{{\rm v},D}_{N,m}\).
Consequently the actual full Gibbs state obeys

\[
\boxed{
\frac{\operatorname{Tr}((1-P_{\rm v})e^{-\beta H_{N,m}})}
{Z_{N,m}}
\le1-\frac{Z^{{\rm v},D}_{N,m}}{Z_{N,m}}
=O_{\beta,m}(N^{-1}).
}
\tag{29}
\]

This uses the genuine Dirichlet form restriction and scalar spectral Jensen; it needs no positivity-preserving fermionic heat kernel. It gives concentration in the explicitly defined valley region, not concentration in any particular block channel, fermionic vacuum, or thermodynamic phase.

## Quantitative valley

The remaining region has a rank-uniform geometric property at large normalized radius. Put

\[
L=\frac{R}{\sqrt N},\qquad Y_I=\frac{X_I}{L}\quad(L>0),
\qquad
\|A\|_{2,N}^2=\frac1N\operatorname{Tr}(A^\dagger A).
\]

Then \(\sum_I\|Y_I\|_{2,N}^2=1\). On \(\mathcal V_N\), its defining inequality and the exact quartic normalization imply

\[
\boxed{
\begin{aligned}
\sum_{I<J}\|[Y_I,Y_J]\|_{2,N}^2
&=\frac{2V(X)}{N^2L^4}\\
&<128\sqrt2\,\frac{\sqrt d}{N}
\frac{\sqrt{1+L^2}}{L^4}
\le128\sqrt2\,\frac{\sqrt{1+L^2}}{L^4}.
\end{aligned}}
\tag{30}
\]

The aggregate normalized commutator norm is therefore \(O(L^{-3/2})\), uniformly in rank. This is an exact pointwise description of the remaining high-radius region. It does not by itself give a nearby commuting configuration, a separated spectral-block chart, or a quantum trace estimate.

The subsequent [commuting approximation](valley-commuting-approximation.md) supplies the first of those additional steps without any operator-norm cutoff. Applied to (30), it gives distance at most \(h_L=\min\{1,65L^{-1/8748}\}\) from the normalized tuple to the commuting traceless unit ball. The [uniform covering theorem](valley-commuting-cover.md) then covers the complete normalized valley section by at most \((27/h_L)^{N^2+9N}\) balls of radius \(2h_L\). The construction retains all Hilbert–Schmidt mass and gives an angular-volume estimate. It does not yet provide smooth gauge-compatible IMS localization, separated clusters, or the required quantum trace comparison.

The [bounded-internal-amplitude local trace theorem](cluster-local-trace.md) remains applicable wherever its additional amplitude and gap hypotheses hold. It does not cover all of (30). The [directional-cover obstruction](cluster-direction-cover.md) shows why fixed-gap recursion with fixed operator-norm leaves cannot cover the residual valley, even after restricting to bounded regulator density. The [charged local trace estimate](cluster-charge-control.md#regulator-absorption) retains an explicit representation penalty from the cross energy, but still requires rank-uniform control of the charged internal block traces.

The outstanding problem is to control the valley trace with its complete internal and cross dynamics and gauge constraint. The complete split above removes the complementary noncommuting bulk from that problem. At the stated low temperatures and fixed small masses, it also transfers trace, pressure, and energy asymptotics to the valley, while preserving every state of the prescribed ordinary singlet ensemble.
