# Global cluster localization review

This audit independently checks the constants, closed-form localization, bulk heat-trace comparison, and normalized valley characterization in [global cluster control](cluster-global-control.md). The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The proposed two-region decomposition passes. It covers the complete configuration space and gives a mass-independent planar upper bound on the bulk trace. It leaves the valley trace unbounded by a mass-uniform planar constant; no thermal limit follows from the decomposition alone.

## Gradient estimate

Write

\[
d=N^2-1,\qquad a=\sqrt{32Nd},\qquad
r^2=\sum_I\operatorname{Tr}X_I^2,\qquad
\rho=\sqrt{r^2+N},\qquad
u=\frac{V}{a\rho}.
\tag{1}
\]

Here \(r\) denotes the total Hilbert–Schmidt amplitude, not an interblock gap. The fermionic norm estimate is \(\|F(X)\|\le ar\), and \(V=(N/2)\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2\). For a perturbation \(Y=(Y_I)\), the commutator differential obeys

\[
\sum_{I<J}\|[Y_I,X_J]+[X_I,Y_J]\|_{\rm HS}^2
\le8r^2\sum_I\|Y_I\|_{\rm HS}^2.
\]

This uses \(\|[A,B]\|_{\rm HS}\le2\|A\|_{\rm HS}\|B\|_{\rm HS}\), followed by the two-term square bound and summation over unordered pairs. Cauchy–Schwarz in the commutator differential therefore gives

\[
\|\nabla V\|^2\le16Nr^2V.
\tag{2}
\]

Since \(\nabla\rho=X/\rho\),

\[
\begin{aligned}
\|\nabla u\|^2
&\le\frac{2\|\nabla V\|^2}{a^2\rho^2}
+\frac{2u^2r^2}{\rho^4}\\
&\le\frac{32NV}{a^2}+\frac{2u^2}{\rho^2}.
\end{aligned}
\]

On the transition region \(4<u<8\), this proves exactly

\[
\|\nabla u\|^2
\le256\frac Na\rho+\frac{128}{\rho^2}.
\tag{3}
\]

There is no singularity at the origin because \(\rho\ge\sqrt N\).

## IMS constant

Choose a smooth nondecreasing \(\theta\) that is zero for \(u\le4\), equals \(\pi/2\) for \(u\ge8\), and satisfies \(\|\theta'\|_\infty=C_\theta\). Set

\[
\chi_v=\cos\theta(u),\qquad \chi_b=\sin\theta(u).
\]

These smooth gauge-invariant multipliers satisfy \(\chi_v^2+\chi_b^2=1\), and their exact kinetic IMS error is

\[
W=\frac1{2N}\left(\|\nabla\chi_v\|^2+\|\nabla\chi_b\|^2\right)
=\frac{\theta'(u)^2}{2N}\|\nabla u\|^2.
\]

Using (3), \(\rho\le r+\sqrt N\), and \(\rho^2\ge N\) gives

\[
W\le br+\frac{16\sqrt2 C_\theta^2}{\sqrt d}
+\frac{64C_\theta^2}{N^2},
\qquad b=\frac{128C_\theta^2}{a}.
\tag{4}
\]

The scalar regulator is \(M_m=Nm^2r^2/2\). Completing its quadratic square yields

\[
br\le\frac{M_m}{2}+\frac{b^2}{Nm^2}.
\]

Consequently

\[
\boxed{
W\le\frac{M_m}{2}+\delta_{N,m},\qquad
\delta_{N,m}=
\frac{16\sqrt2 C_\theta^2}{\sqrt d}
+\frac{64C_\theta^2}{N^2}
+\frac{512C_\theta^4}{N^2d m^2}.
}
\tag{5}
\]

All constants agree with the proposal. At every fixed positive mass, \(\delta_{N,m}/N^2\to0\). Uniformity as \(m\to0\) at fixed rank is neither claimed nor needed for this particular rank-first consequence.

## Closed form and trace

Use the open gauge-invariant regions

\[
\Omega_v=\{u<16\},\qquad \Omega_b=\{u>2\}.
\tag{6}
\]

The support of \(\chi_v\) lies in \(u\le8\), and that of \(\chi_b\) lies in \(u\ge4\). Thus on any compactly supported smooth singlet core vector, each localized vector has compact support inside its assigned open region. A uniform Euclidean distance to the boundary over the whole noncompact region is unnecessary. The strict margin in the value of \(u\), combined with compact support, gives the required local Dirichlet core membership.

Let \(q_m\) be the original regulated singlet form, and let \(q_{v,m/\sqrt2}^D\), \(q_{b,m/\sqrt2}^D\) be its Dirichlet restrictions at the reduced mass. The exact IMS identity and (5) give on the core

\[
\begin{aligned}
q_{v,m/\sqrt2}^D[\chi_v\Psi]
+q_{b,m/\sqrt2}^D[\chi_b\Psi]
&=q_m[\Psi]-\langle M_m/2\rangle_\Psi
+\langle W\rangle_\Psi\\
&\le q_m[\Psi]+\delta_{N,m}\|\Psi\|^2.
\end{aligned}
\tag{7}
\]

Both local forms are nonnegative because they are restrictions of the nonnegative BFSS singlet form plus positive regulator. Equation (7) therefore extends the map \(\Psi\mapsto(\chi_v\Psi,\chi_b\Psi)\) continuously from the core to the closed source and target form domains. The map remains an isometry in Hilbert norm. This proves the required domain statement without assuming an a priori global bound on the individual multiplier derivatives.

Min–max applied to this form isometry, followed by integration of the resulting counting-function inequality, proves

\[
\boxed{
Z_{N,m}(\beta)
\le e^{\beta\delta_{N,m}}
\left[Z_{v,N,m/\sqrt2}^D(\beta)
+Z_{b,N,m/\sqrt2}^D(\beta)\right].
}
\tag{8}
\]

The local heat traces are finite at fixed positive mass because each is a form restriction of the corresponding confining singlet Hamiltonian. The argument uses a variational counting comparison, rather than operator monotonicity of the exponential.

## Bulk heat bound

On \(\Omega_b\), \(V>2a\rho\ge2ar\), so the pointwise matrix-potential comparison is

\[
V+F\ge V-ar\ge V/2.
\]

Dropping the nonnegative regulator gives the actual local form inequality

\[
H_{b,N,m/\sqrt2}^D\ge T+V/2.
\tag{9}
\]

For a trace comparison, enlarge the local singlet space to all scalar functions on the same Dirichlet region tensored with the full fermion space, and then enlarge the scalar Dirichlet domain to the complete configuration space. Min–max gives

\[
Z_{b,N,m/\sqrt2}^D(\beta)
\le2^{8d}\operatorname{Tr}_{\rm scalar}
e^{-\beta(T+V/2)}.
\tag{10}
\]

The homogeneous dilation \(X=2^{1/6}Y\) identifies \(T+V/2\) unitarily with \(2^{-1/3}H_b\), where \(H_b=T+V\) is the unregulated bosonic Hamiltonian. The reviewed [bosonic heat bound](bosonic-heat-bound.md) therefore proves, for its numerical rank-independent constant \(C\),

\[
Z_{b,N,m/\sqrt2}^D(\beta)
\le2^{8d}e^{CN^2}
\left(2^{-1/3}\beta\right)^{-\frac{27}{4}(N^2+N-2)}
\le e^{C_\beta N^2}.
\tag{11}
\]

For example one may take

\[
C_\beta=C+8\log2+\frac{243}{32}
\log_+\left(\frac{2^{1/3}}\beta\right),
\]

because \((N^2+N-2)/N^2\le9/8\) for every integer \(N\ge2\). This constant is independent of mass. The bulk comparison is valid for arbitrary fermion and boson states in the region; it imposes no fast-vacuum restriction.

## Normalized valley geometry

For a point of \(\Omega_v\) with \(r>0\), set

\[
L=\frac r{\sqrt N},\qquad Y_I=\frac{X_I}{L},\qquad
\|A\|_{2,N}^2=\frac1N\operatorname{Tr}(A^\dagger A).
\]

Then \(\sum_I\|Y_I\|_{2,N}^2=1\). With unordered pairs throughout, \(u<16\) gives

\[
\begin{aligned}
\sum_{I<J}\|[Y_I,Y_J]\|_{2,N}^2
&=\frac{2V}{N^2L^4}\\
&<128\sqrt2\,\frac{\sqrt d}{N}
\frac{\sqrt{1+L^2}}{L^4}\\
&\le128\sqrt2\,
\frac{\sqrt{1+L^2}}{L^4}.
\end{aligned}
\tag{12}
\]

The normalization and constants are correct. Hence the square root of the sum of normalized squared commutators is \(O(L^{-3/2})\) for \(L\to\infty\), uniformly in rank. If one instead sums ordered pairs \((I,J)\), the right side must be multiplied by two before taking its square root.

Equation (12) is a pointwise statement that large normalized amplitude in this valley entails small normalized commutators. It does not on its own give a rank-uniform distance to a commuting tuple, a spectral-gap cover, a quantum trace estimate for that region, or a Gibbs concentration theorem. The [directional cover obstruction](cluster-direction-cover.md) further shows why a fixed-gap cover cannot be inferred even on exactly commuting tuples.

## Low-temperature pressure envelope

The exact bulk exponent in (11) has a stronger consequence than its positive-part simplification. Define

\[
B_N(\beta)=2^{8d}e^{CN^2}
\left(2^{-1/3}\beta\right)^{-\frac{27}{4}(N^2+N-2)}.
\]

Then

\[
\lim_{N\to\infty}\frac1{N^2}\log B_N(\beta)
=b(\beta):=C+\frac{41}{4}\log2-\frac{27}{4}\log\beta.
\tag{13}
\]

In particular \(b(\beta)<0\) for every sufficiently large fixed inverse temperature. Let \(\overline g(m)\) be the reviewed rank-uniform ground energy density upper bound from [smooth frequency bound](smooth-frequency-bound.md), with \(\overline g(m)\to0\). The ground eigenvalue contribution gives

\[
Z_{N,m}(\beta)\ge e^{-\beta\overline g(m)N^2}.
\tag{14}
\]

Fix \(\beta\) with \(b(\beta)<0\), and then choose positive mass small enough that \(\beta\overline g(m)<-b(\beta)/2\). For

\[
R_N=\frac{B_N(\beta)}{e^{-\beta\delta_{N,m}}Z_{N,m}(\beta)},
\]

equations (5), (13), and (14) imply

\[
\limsup_{N\to\infty}\frac1{N^2}\log R_N
\le b(\beta)+\beta\overline g(m)<\frac{b(\beta)}2<0.
\tag{15}
\]

Subtracting the bulk bound from (8), which is legitimate for all sufficiently large ranks since \(R_N<1\), gives

\[
\frac1{N^2}\log Z_{v,N,m/\sqrt2}^D(\beta)
\ge\frac1{N^2}\log Z_{N,m}(\beta)
-\frac{\beta\delta_{N,m}}{N^2}
+\frac1{N^2}\log(1-R_N).
\tag{16}
\]

The last two terms tend to zero. Thus both the rank limsup and the rank liminf of the left side dominate the respective full-trace value at mass \(m\). In the opposite direction, the same-mass Dirichlet restriction gives

\[
Z_{v,N,m}^D(\beta)\le Z_{N,m}(\beta).
\tag{17}
\]

Define the two ordered mass-removal pressure envelopes by

\[
P_{\rm full}^+(\beta)=\lim_{m\downarrow0}\limsup_{N\to\infty}
\frac{\log Z_{N,m}(\beta)}{N^2},
\qquad
P_{\rm full}^-(\beta)=\lim_{m\downarrow0}\liminf_{N\to\infty}
\frac{\log Z_{N,m}(\beta)}{N^2},
\]

and use the analogous definitions for \(P_v^\pm\) with the valley Dirichlet trace. These outer limits exist as extended-real limits: the original mass forms are ordered, and the valley domain \(\Omega_v\) is independent of mass, so all four intermediate envelopes are monotone as mass decreases. Rescaling the mass by \(\sqrt2\) in (16) does not change an outer limit. Taking these limits in (16)–(17) proves

\[
\boxed{P_v^+(\beta)=P_{\rm full}^+(\beta),\qquad
P_v^-(\beta)=P_{\rm full}^-(\beta)}
\tag{18}
\]

for all sufficiently large \(\beta\). Infinite envelope values are allowed. This is an exact reduction of the ordered low-temperature pressure envelopes to the valley trace, not a proof that those envelopes are finite or equal to one another. It also does not establish a fixed-mass full-rank limit, an energy limit, or the target low-temperature exponent. The mass rescaling in the intermediate inequality must not be dropped before taking the outer limit.

At every positive inverse temperature, without the negativity hypothesis on \(b\), (8), (13), and (17) also give the upper-envelope comparison

\[
P_v^+(\beta)\le P_{\rm full}^+(\beta)
\le\max\{P_v^+(\beta),b(\beta)\}.
\tag{19}
\]

This verifies the broader reduction in the main note: finiteness from above of the ordered full-pressure upper envelope is equivalent to the same property for the valley upper envelope.

## Same-mass pressure comparison

A sharper allocation of the IMS error removes the mass shift from the final pressure comparison. Fix \(\beta\) with \(b(\beta)<0\), and write \(\kappa=-b(\beta)>0\). Choose \(m>0\) sufficiently small that

\[
2\beta\overline g(\sqrt2m)<\frac\kappa4.
\tag{20}
\]

All estimates below are at this fixed positive mass. Define

\[
\eta_N=N^{-2},\qquad
c_{0,N}=\frac{16\sqrt2 C_\theta^2}{\sqrt d}
+\frac{64C_\theta^2}{N^2}.
\]

Starting from (4) and maximizing \(br-\eta_NNm^2r^2/2\) gives

\[
\boxed{
W\le\eta_N M_m+\widetilde\delta_{N,m},\qquad
\widetilde\delta_{N,m}
=c_{0,N}+\frac{256C_\theta^4}{d m^2}.
}
\tag{21}
\]

The coefficient follows from \(b^2/(2\eta_NNm^2)=256C_\theta^4/(d m^2)\). The same closed-form argument used for (8) now proves

\[
Z_{N,m}(\beta)
\le e^{\beta\widetilde\delta_{N,m}}
\left[
Z_{v,N,m\sqrt{1-\eta_N}}^D(\beta)+B_N(\beta)
\right].
\tag{22}
\]

Here \(1-\eta_N\ge3/4\) for every \(N\ge2\), so the reduced mass is positive. The nonnegative unregulated singlet Dirichlet form \(H_{v,N,0}^D\) gives, on the common positive-mass form domain,

\[
H_{v,N,m\sqrt{1-\eta_N}}^D
\ge(1-\eta_N)H_{v,N,m}^D.
\]

Min–max therefore implies

\[
Z_{v,N,m\sqrt{1-\eta_N}}^D(\beta)
\le Z_{v,N,m}^D\bigl(\beta(1-\eta_N)\bigr).
\tag{23}
\]

It remains to control this temperature shift uniformly in rank. Apply the original half-mass inequality (8) at mass \(\sqrt2m\) and inverse temperature \(2\beta\). The complete ground-state lower bound and (20) give

\[
Z_{v,N,m}^D(2\beta)
\ge e^{-2\beta\delta_{N,\sqrt2m}}
e^{-2\beta\overline g(\sqrt2m)N^2}-B_N(2\beta).
\tag{24}
\]

Since \(b(2\beta)=b(\beta)-(27/4)\log2\le-\kappa\) and \(\delta_{N,\sqrt2m}/N^2\to0\), the subtracted term is exponentially smaller than the first. Thus for all sufficiently large \(N\),

\[
p_{v,N,m}^D(2\beta)\ge-\frac\kappa3,
\qquad
p_{v,N,m}^D(\beta)\ge-\frac\kappa3.
\tag{25}
\]

The second inequality uses nonnegativity of the valley Hamiltonian, so its pressure is nonincreasing in inverse temperature. Choose a finite \(U=U_{\beta,m}\ge0\) such that

\[
p_{N,m}(\beta/2)\le U\qquad\text{for every }N\ge2.
\tag{26}
\]

Such a constant is supplied by the existing positive-mass pressure bound. Dirichlet restriction gives the same upper bound for the valley pressure. For \(f_N(s)=p_{v,N,m}^D(s)\), convexity, monotonicity, (25), and (26) imply on \(3\beta/4\le s\le\beta\)

\[
0\ge f_N'(s)
\ge\frac{f_N(s)-f_N(\beta/2)}{s-\beta/2}
\ge-\frac{4(U+\kappa/3)}\beta.
\tag{27}
\]

The same argument may use one-sided convex derivatives; the finite positive-mass heat traces are in fact differentiable here. Since \(\beta(1-\eta_N)\ge3\beta/4\), integration proves

\[
0\le f_N\bigl(\beta(1-\eta_N)\bigr)-f_N(\beta)
\le\frac{4(U+\kappa/3)}{N^2}.
\tag{28}
\]

Finally, (13) gives \(B_N(\beta)\le e^{-\kappa N^2/2}\) for all sufficiently large ranks. Together with (25), this bounds its ratio to the same-mass valley trace by \(e^{-\kappa N^2/6}\). Let \(C_1=4(U+\kappa/3)\ge0\). Dividing (22) by \(Z_{v,N,m}^D(\beta)\), applying (23) and (28), and using \(\log(e^{C_1}+x)\le C_1+x\) for \(x\ge0\), yields the explicit bound

\[
\boxed{
0\le p_{N,m}(\beta)-p_{v,N,m}^D(\beta)
\le
\frac{\beta\widetilde\delta_{N,m}
+4(U+\kappa/3)+e^{-\kappa N^2/6}}{N^2}
=O_{\beta,m}(N^{-2}).
}
\tag{29}
\]

The lower inequality is the same-mass Dirichlet inclusion. Every preceding threshold is allowed to depend on \(\beta,m\), which are fixed before the rank limit. No rank limit was assumed anywhere in this derivation.

Equation (29) proves equality of the full and valley rank pressure limsup, and separately of their rank pressure liminf, at the same sufficiently low temperature and sufficiently small fixed positive mass. In particular, existence of a full-rank pressure limit at those parameters is equivalent to existence of the corresponding valley pressure limit. It proves neither one's existence and does not by itself permit differentiating into an energy limit. Its constants are not asserted to remain bounded under mass removal; the ordered envelope conclusion follows as before.

There is a stronger allocation of the same argument. For any \(0<\eta_N\le1/4\), completion of the linear IMS bound gives

\[
\delta_{N,m}^{(\eta)}
=c_{0,N}+\frac{256C_\theta^4}{\eta_NN^2d m^2}.
\]

The convex temperature shift costs at most \(C_1N^2\eta_N\) in the unnormalized logarithm, where \(C_1=4(U+\kappa/3)\). The proof above therefore establishes, for all sufficiently large ranks,

\[
0\le\log\frac{Z_{N,m}(\beta)}{Z_{v,N,m}^D(\beta)}
\le\beta\delta_{N,m}^{(\eta)}
+C_1N^2\eta_N+e^{-\kappa N^2/6}.
\tag{30}
\]

Choosing \(\eta_N=N^{-3}\) balances the two rank-dependent errors and gives

\[
\boxed{
\begin{aligned}
0\le\log\frac{Z_{N,m}(\beta)}{Z_{v,N,m}^D(\beta)}
&\le\beta\left(c_{0,N}+\frac{256C_\theta^4N}{d m^2}\right)
+\frac{4(U+\kappa/3)}N+e^{-\kappa N^2/6}\\
&=O_{\beta,m}(N^{-1}).
\end{aligned}
}
\tag{31}
\]

Thus the unnormalized same-mass trace ratio itself tends to one, and the normalized pressure difference is in fact \(O_{\beta,m}(N^{-3})\). The old \(N^{-2}\) comparison remains valid but is weaker. Equation (31) compares the full trace with a Dirichlet trace on the valley. The Gibbs spatial probability requires the additional scalar Jensen argument given below. The dependence on fixed \(\beta,m\) and the remaining unknown valley trace must remain explicit.

The same-mass argument, including (21), the domain comparison (23), the convex secant estimate, and the stronger choice \(\eta_N=N^{-3}\), received a second independent algebra and inequality audit. It required no correction.

## Same-mass energy comparison

The preceding trace ratio also transfers normalized thermal energies by a finite-rank counting argument. This does not differentiate a pressure limit. Keep the fixed parameters of (20), and abbreviate the full and valley traces by \(Z_f,Z_v\). Let

\[
n_f(s)=\operatorname{Tr}1_{[0,s]}(H_{N,m}),\qquad
n_v(s)=\operatorname{Tr}1_{[0,s]}(H_{v,N,m}^D),\qquad
A_N(s)=n_f(s)-n_v(s).
\]

Both operators are nonnegative and have compact resolvent. Same-mass Dirichlet inclusion gives \(A_N(s)\ge0\) for every \(s\ge0\). Integration of each eigenvalue contribution yields the exact identities

\[
\Delta Z:=Z_f-Z_v=\beta\int_0^\infty e^{-\beta s}A_N(s)\,ds,
\qquad
\Delta Y:=\operatorname{Tr}(H_f e^{-\beta H_f})
-\operatorname{Tr}(H_v e^{-\beta H_v})
=\int_0^\infty(\beta s-1)e^{-\beta s}A_N(s)\,ds.
\tag{32}
\]

These integrals converge absolutely after inserting \(\beta s+1\), because the two heat traces are finite at \(\beta/2\). Define

\[
\epsilon_N=\frac{\Delta Z}{Z_f}
=1-\frac{Z_v}{Z_f}
\le\log\frac{Z_f}{Z_v}
=O_{\beta,m}(N^{-1}).
\tag{33}
\]

Choose

\[
R_* =\frac{2(U+\beta\overline g(m)+1)}\beta>0,
\qquad S_N=R_*N^2.
\]

For \(s\ge0\), the elementary counting bound is

\[
A_N(s)\le n_f(s)\le e^{\beta s/2}Z_f(\beta/2).
\]

Split the second integral in (32) at \(S_N\), use \(|\beta s-1|\le\beta s+1\), and evaluate the exponential tail. This gives

\[
\begin{aligned}
\frac{|\Delta Y|}{Z_f(\beta)}
\le{}&(S_N+\beta^{-1})\epsilon_N\\
&+\frac{Z_f(\beta/2)}{Z_f(\beta)}
\left(2S_N+\frac6\beta\right)e^{-\beta S_N/2}\\
\le{}&(R_*N^2+\beta^{-1})\epsilon_N
+\left(2R_*N^2+\frac6\beta\right)e^{-N^2}.
\end{aligned}
\tag{34}
\]

In the last step, (14) and (26) bound the heat-trace ratio by \(e^{(U+\beta\overline g(m))N^2}\), and the choice of \(R_*\) supplies the remaining exponential decay. The coefficient \(2S_N+6/\beta\) is exactly the integral of \((\beta s+1)e^{-\beta s/2}\) above \(S_N\).

Let \(e_f\) and \(e_v\) denote the respective thermal mean energies divided by \(N^2\). Convexity between \(\beta/2\) and \(\beta\), together with (25)–(26), gives

\[
0\le e_v\le\frac{2(U+\kappa/3)}\beta.
\]

The exact normalization identity is

\[
e_f-e_v=\frac{\Delta Y}{N^2Z_f}-e_v\epsilon_N.
\]

Combining it with (34) proves

\[
\boxed{
\begin{aligned}
|e_f-e_v|
\le{}&\left[R_*+\frac1{\beta N^2}
+\frac{2(U+\kappa/3)}\beta\right]\epsilon_N\\
&+\left(2R_*+\frac6{\beta N^2}\right)e^{-N^2}
=O_{\beta,m}(N^{-1}).
\end{aligned}
}
\tag{35}
\]

Thus the full and valley thermal energies have the same rank limsup and the same rank liminf at these fixed \(\beta,m\). Existence of either full-rank energy limit is equivalent to existence of the other. The proof uses nonnegative Dirichlet counting order and a finite-temperature tail bound, rather than any unproved exchange of differentiation with a rank limit. The valley limit remains unknown, so (35) is a reduction of the target energy question and does not establish that limit or the \(14/5\) law.

The finite-rank counting formula, signed energy integral, tail coefficient, and normalization identity in (32)–(35) passed a second independent audit.

## Gibbs spatial probability

Let \(P_v\) be multiplication by the indicator of the gauge-invariant open valley \(\Omega_v\), as an orthogonal projector on the full singlet Hilbert space. The zero-extended Dirichlet eigenvectors \(\phi_j\), with eigenvalues \(\mu_j\), form an orthonormal basis of \(P_v\mathcal H_{\rm singlet}\). The Dirichlet form is densely defined in that subspace: compactly supported approximation on the invariant open region can be averaged over the compact gauge group. Each eigenvector belongs to the original form domain and satisfies

\[
q_{N,m}[\phi_j]=\mu_j.
\]

The spectral measure of the full Hamiltonian in \(\phi_j\) therefore has finite first moment \(\mu_j\). Applying scalar Jensen to the convex function \(s\mapsto e^{-\beta s}\) gives

\[
\langle\phi_j,e^{-\beta H_{N,m}}\phi_j\rangle
\ge e^{-\beta\mu_j}.
\]

Sum first over finitely many eigenvectors, then use monotone convergence for the positive trace-class heat operator. This proves the exact inequality

\[
\operatorname{Tr}\bigl(P_v e^{-\beta H_{N,m}}\bigr)
\ge Z_{v,N,m}^D(\beta).
\tag{36}
\]

No operator Jensen inequality, positivity-preserving fermion kernel, or operator-domain membership of the zero-extended eigenvectors is used. Form membership and the finite first spectral moment suffice.

For the complete Gibbs state \(\rho_f=e^{-\beta H_{N,m}}/Z_f\), equations (33) and (36) consequently give the genuine spatial probability estimate

\[
\boxed{
\operatorname{Tr}\bigl((1-P_v)\rho_f\bigr)
\le1-\frac{Z_v}{Z_f}
=\epsilon_N=O_{\beta,m}(N^{-1}).
}
\tag{37}
\]

This statement applies at the fixed low temperature and small positive mass of (20), and concerns the explicitly defined rank-dependent valley. It does not assert spatial concentration near a specific commuting configuration or a particular cluster partition. The Jensen step and its infinite-dimensional domain and summation justifications passed a second independent audit.

## Gibbs density comparison

There is also a comparison of the complete density operators. Let \(\rho_v=e^{-\beta H_{v,N,m}^D}/Z_v\), extended by zero from \(P_v\mathcal H_{\rm singlet}\) to the full singlet space. Its energy expectation under the full Hamiltonian, interpreted in the quadratic-form sense, is

\[
\operatorname{Tr}(H_{N,m}^{1/2}\rho_v H_{N,m}^{1/2})
=\sum_j\frac{e^{-\beta\mu_j}}{Z_v}q_{N,m}[\phi_j]
=\sum_j\frac{e^{-\beta\mu_j}}{Z_v}\mu_j<\infty.
\tag{38}
\]

The last finiteness follows from the local heat trace at \(\beta/2\). The full Gibbs density is faithful, and both

\[
S(\rho_v)=\beta\sum_j\frac{e^{-\beta\mu_j}}{Z_v}\mu_j+\log Z_v,
\qquad
\operatorname{Tr}\bigl(\rho_v(-\log\rho_f)\bigr)
=\beta\sum_j\frac{e^{-\beta\mu_j}}{Z_v}\mu_j+\log Z_f
\]

are finite. Thus the infinite-dimensional relative entropy has no undefined difference of infinities, and cancellation gives

\[
\boxed{D(\rho_v\Vert\rho_f)=\log\frac{Z_f}{Z_v}.}
\tag{39}
\]

With natural logarithms, quantum Pinsker yields

\[
\boxed{
\|\rho_v-\rho_f\|_1
\le\sqrt{2D(\rho_v\Vert\rho_f)}
=\sqrt{2\log(Z_f/Z_v)}
=O_{\beta,m}(N^{-1/2}).
}
\tag{40}
\]

The sharp finite-dimensional inequality is [Carlen, *A remainder term for Hölder's inequality for matrices and quantum entropy inequalities*, Corollary 3.3](https://arxiv.org/pdf/1605.04581). Its application here can be justified by finite-rank spectral truncations of \(H_{N,m}\). Normalize the compressions of both densities to these increasing subspaces. They converge in trace norm; their cross-entropies converge because the projections commute with \(-\log\rho_f\), whose expectation in \(\rho_v\) is finite by (38). The entropies of the normalized compressions converge by the truncation property in [Shirokov, *Measures of quantum correlations in infinite-dimensional systems*, Lemma 2](https://arxiv.org/pdf/1506.06377). Passing the finite-dimensional Pinsker inequality to the limit therefore gives (40) without a finite-dimensional assumption on the BFSS Hilbert space.

The density comparison controls every observable whose operator norm stays bounded, while the stronger energy comparison (35) treats the relevant unbounded Hamiltonian separately. The form-energy identity, entropy cancellation, and trace-norm consequence passed a second independent audit. None of these comparisons evaluates the remaining valley thermal limit.

## Verdict

The two-region IMS reduction, its scalar-error allocations, the bulk heat estimate, the normalized valley inequality, the ordered pressure-envelope reduction, the stronger same-mass trace ratio (31), the direct energy comparison (35), and the Gibbs comparisons (37)–(40) all pass the audit. This is a complete geometric cover with an uncontrolled valley trace. At sufficiently low temperature and small fixed mass, the complete heat trace is asymptotic to the valley Dirichlet trace, the normalized thermal energies differ by \(O(N^{-1})\), and the full Gibbs state is concentrated in the stated valley. A complete mass-uniform bound or a unique rank limit is still missing. That distinction must remain explicit when using the result in the canonical research status.
