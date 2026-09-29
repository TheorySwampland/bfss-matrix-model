# Radial core reduction

At every fixed positive mass, the actual full-singlet BFSS Gibbs state has a Gaussian radial tail at speed \(N^2\). A radial IMS partition and entropy localization then reduce its full pressure and energy rank limits to an actual singlet Dirichlet Hamiltonian on a Hilbert–Schmidt ball of radius \(O(\sqrt N)\), with exponentially small errors. The logarithm of the full/core partition-function ratio is \(O(N^2e^{-\gamma N^2})\); both the trace-norm distance of the embedded Gibbs states and their normalized energy difference are \(O(Ne^{-\gamma N^2/2})\).

The ball coefficient depends on the fixed mass and temperature interval. This is a radial compact-core theorem, not an operator-norm cutoff or a proof of rank uniqueness. It gives no uniform core as \(m\downarrow0\). The conventions are those of the [complete problem](../input/problem.md); the [entry](../ENTRY.md) was read in full. The proof was independently checked in [radial-core-review.md](radial-core-review.md).

## Statement

Write

\[
d=N^2-1,\qquad D=9d,\qquad R^2=\sum_I\operatorname{Tr}X_I^2,
\qquad H=H_{N,m}=T+V+F+M,
\]

\[
T=-\frac{\Delta}{2N},\qquad
V=-\frac N4\sum_{I,J}\operatorname{Tr}[X_I,X_J]^2,\qquad
M=\frac{Nm^2}{2}R^2.
\]

All fermions are retained. Every physical trace below is the ordinary trace over full \(SU(N)\) singlets. For an invariant open set \(\mathcal O\), let \(H_{\mathcal O}^D\) be the Dirichlet form restriction of this same Hamiltonian, and put \(Z_{\mathcal O}=\operatorname{Tr}_{\mathrm{singlet}}e^{-\beta H_{\mathcal O}^D}\). Let \(Z=\operatorname{Tr}_{\mathrm{singlet}}e^{-\beta H}\) and \(\rho=e^{-\beta H}/Z\).

Fix \(m>0\). Define

\[
\Omega=\frac m{\sqrt2},\qquad
q_{\beta,m}=\Omega\tanh(\beta\Omega/2)>0,\qquad
e_0(m)=\frac{27}{4}+\frac{9m^2}{8},
\]

\[
C_0(\beta,m)
=8\log2+\frac{32\beta}{m^2}+\beta e_0(m)
+\frac92\log2-9\log\!\left(2\sinh(\beta\Omega/2)\right).
\tag{1}
\]

For every \(K>0\),

\[
\boxed{
\operatorname{Tr}\!\left(\rho\,\mathbf1_{\{R^2\ge KN\}}\right)
\le
\exp\!\left[dC_0(\beta,m)-\frac{q_{\beta,m}}2KN^2\right].
}
\tag{2}
\]

The right side can of course be replaced by its minimum with one. The same right side bounds \(Z_{\{R^2>KN\}}/Z\), with the numerator an actual exterior Dirichlet singlet trace.

Let \(I=[\beta_-,\beta_+]\Subset(0,\infty)\). Choose \(K\) sufficiently large, depending only on \(m\) and \(I\). Set

\[
\mathcal B_{N,K}=\{R^2<2KN\},\qquad
H_{\mathrm c}=H_{\mathcal B_{N,K}}^D,\qquad
Z_{\mathrm c}=\operatorname{Tr}_{\mathrm{singlet}}e^{-\beta H_{\mathrm c}}.
\]

Then, uniformly for \(\beta\in I\), as \(N\to\infty\),

\[
\boxed{
0\le\log\frac Z{Z_{\mathrm c}}
=O_{m,I,K,\gamma}(N^2e^{-\gamma N^2}),
\qquad
\|\rho-\rho_{\mathrm c}\|_1
=O_{m,I,K,\gamma}(Ne^{-\gamma N^2/2}),
}
\tag{3}
\]

where \(\gamma>0\) may be chosen in advance by increasing \(K\). Here \(\rho_{\mathrm c}=e^{-\beta H_{\mathrm c}}/Z_{\mathrm c}\) is embedded by zero extension in the full physical Hilbert space.

The normalized energy comparison is

\[
\boxed{
\sup_{\beta\in I}
\left|
\frac{\operatorname{Tr}(\rho H)}{N^2}
-\frac{\operatorname{Tr}(\rho_{\mathrm c}H_{\mathrm c})}{N^2}
\right|
=O_{m,I,K,\gamma}(Ne^{-\gamma N^2/2}).
}
\tag{4}
\]

Thus the full and core pressure and energy sequences have exactly the same rank upper and lower limits, at each fixed \(\beta\in I\). Existence of a full-sequence limit for one is equivalent to existence for the other.

## Matrix heat domination

The established [fermion norm bound](operator-audit.md) is

\[
\|F(X)\|\le\sqrt{32Nd}\,R.
\]

Since \(V\ge0\), completing the scalar square gives the pointwise matrix inequality

\[
V+M+F
\ge\frac{Nm^2}{4}R^2-\frac{32d}{m^2}.
\tag{5}
\]

Indeed, the minimum of \(Nm^2R^2/4-\sqrt{32Nd}\,R\) is \(-32d/m^2\).

The oscillator \(T+N\Omega^2R^2/2\) has diagonal kernel

\[
k_{\Omega,\beta}(X,X)=
\left[\frac{N\Omega}{2\pi\sinh(\beta\Omega)}\right]^{D/2}
\exp[-Nq_{\beta,m}R^2].
\tag{6}
\]

Matrix Feynman–Kac, using the norm of the time-ordered matrix product before any fermion trace, implies

\[
\|K_H(X,X)\|_{\mathrm{op}}
\le e^{32\beta d/m^2}k_{\Omega,\beta}(X,X).
\tag{7}
\]

The fermion Hilbert-space dimension is \(2^{8d}\). Consequently, for every measurable position set \(A\),

\[
\operatorname{Tr}_{\mathrm{ambient}}
\left(\mathbf1_Ae^{-\beta H}\right)
\le
2^{8d}e^{32\beta d/m^2}
\int_A k_{\Omega,\beta}(X,X)\,dX.
\tag{8}
\]

This does not use operator monotonicity of the exponential. One direct domain justification is to write the matrix potential as the scalar lower potential in (5) plus \(A(X)\ge0\), truncate \(A\) by its positive spectral truncation \(A_L=\min(A,L)\), and apply the matrix product formula with the oscillator measure. Each ordered matrix factor has norm at most one after removing the scalar lower potential. The scalar domination is independent of \(L\). Monotone convergence of closed forms and trace lower semicontinuity then preserve the integrated localized estimate (8). Equivalently, the continuous matrix-valued Feynman–Kac formula gives (7) directly. No limit in matrix rank or Trotter step is exchanged here.

Let \(P_s\) be the full singlet projector. Gauge invariance gives \([P_s,H]=0\), hence

\[
0\le P_se^{-\beta H}\le e^{-\beta H}.
\tag{9}
\]

Sandwiching (9) with \(\mathbf1_A\) and taking traces proves the corresponding upper bound for the physical localized trace. All sets used in the theorem are gauge invariant, so their indicators also act within the physical Hilbert space.

The same estimate applies to an invariant Dirichlet region \(\mathcal O\). The matrix Feynman–Kac expression is killed on leaving \(\mathcal O\); its norm is bounded by the corresponding scalar killed oscillator kernel, which is at most the full scalar oscillator kernel. The gauge projector commutes with this Dirichlet operator. Therefore

\[
Z_{\mathcal O}
\le2^{8d}e^{32\beta d/m^2}
\int_{\mathcal O}k_{\Omega,\beta}(X,X)\,dX.
\tag{10}
\]

## Radial tail

The invariant bosonic Gaussian of frequency \(2\), tensored with a fermion singlet vacuum, has

\[
\langle H\rangle=d\,e_0(m).
\]

Here \(\langle T\rangle=9d/2\), \(\langle V\rangle=9d/4\), \(\langle M\rangle=9dm^2/8\), and \(\langle F\rangle=0\) by bosonic parity. Scalar Jensen on its spectral measure gives

\[
Z\ge e^{-\beta d e_0(m)}.
\tag{11}
\]

For \(a=Nq_{\beta,m}\), a half-exponent Gaussian Chernoff bound gives

\[
\int_{R^2\ge KN}e^{-aR^2}\,dX
\le e^{-aKN/2}\,2^{D/2}\int_{\mathbb R^D}e^{-aR^2}\,dX.
\tag{12}
\]

The integral of (6) is \([2\sinh(\beta\Omega/2)]^{-D}\). Combining (8)–(12) gives (2) with exactly the constant (1), and using (10) gives the claimed exterior Dirichlet bound. In particular,

\[
\lim_{K\to\infty}\limsup_{N\to\infty}
\frac1{N^2}\log
\operatorname{Tr}\!\left(\rho\,\mathbf1_{\{R^2\ge KN\}}\right)
=-\infty.
\tag{13}
\]

The equality is understood in the extended-real sense, with \(\log0=-\infty\). This is radial exponential tightness; it does not bound each matrix's operator norm uniformly in rank or establish tightness of all higher trace moments.

## Radial IMS comparison

Let

\[
a_N=\sqrt{KN},\qquad b_N=\sqrt{2KN},\qquad
\theta(r)=
\begin{cases}
0,&r\le a_N,\\
\dfrac{\pi(r-a_N)}{2(b_N-a_N)},&a_N<r<b_N,\\
\pi/2,&r\ge b_N.
\end{cases}
\]

Put \(\chi_{\mathrm c}=\cos\theta(R)\), \(\chi_{\mathrm o}=\sin\theta(R)\). They are invariant Lipschitz functions with \(\chi_{\mathrm c}^2+\chi_{\mathrm o}^2=1\). Their nonzero regions lie in \(\mathcal B_{N,K}\) and \(\mathcal O_{N,K}=\{R^2>KN\}\), respectively, and

\[
\frac1{2N}\left(|\nabla\chi_{\mathrm c}|^2
+|\nabla\chi_{\mathrm o}|^2\right)
\le
\delta_{N,K}:=
\frac{\pi^2}{8(\sqrt2-1)^2KN^2}.
\tag{14}
\]

Bounded Lipschitz multiplication preserves the regulated form domain. The two products belong to the respective Dirichlet form domains: approximate their vanishing boundary values by truncating the cutoffs away from zero, then approximate compact form-core vectors and average over the gauge group. For the unbounded exterior region, the initial compact core already supplies the required cutoff at infinity. This uses the same kinetic form and the same multiplication potentials as the original Hamiltonian.

The IMS identity on the compact core, followed by form closure, gives the isometric form comparison

\[
q_{\mathrm c}[\chi_{\mathrm c}\psi]
+q_{\mathrm o}[\chi_{\mathrm o}\psi]
\le q_H[\psi]+\delta_{N,K}\|\psi\|^2.
\tag{15}
\]

Both Dirichlet operators have compact resolvent. Apply min–max to the isometry \(\psi\mapsto(\chi_{\mathrm c}\psi,\chi_{\mathrm o}\psi)\), viewed in the direct sum of the two physical Dirichlet spaces. This gives

\[
Z\le e^{\beta\delta_{N,K}}(Z_{\mathrm c}+Z_{\mathrm o}),
\qquad
Z_{\mathrm c}\le Z.
\tag{16}
\]

The second inequality is ordinary Dirichlet domain monotonicity by zero extension and min–max. Neither inequality moves a noncommuting position projection through a heat exponential.

For an explicit uniform choice, take any compact interval \(J\Subset(0,\infty)\) containing \(I\) in its interior. Write

\[
C_J=\max_{\beta\in J}\max\{C_0(\beta,m),0\},\qquad
q_J=\min_{\beta\in J}q_{\beta,m}>0.
\]

Given \(\gamma>0\), choose

\[
K>\frac{2(C_J+\gamma)}{q_J}.
\tag{17}
\]

Then \(r_N:=Z_{\mathrm o}/Z\le e^{-\gamma N^2}\), uniformly for \(\beta\in J\). For all sufficiently large \(N\), (16) therefore implies the exact bound

\[
\boxed{
0\le\log\frac Z{Z_{\mathrm c}}
\le
\beta\delta_{N,K}
-\log\!\left(1-e^{\beta\delta_{N,K}}r_N\right).
}
\tag{18}
\]

The argument of the logarithm is positive for those ranks. Equations (14) and (18) already give the coarse comparison \(\log(Z/Z_{\mathrm c})=O(N^{-2})\). Actual Gibbs localization improves it to the exponential bound in (3).

### Entropy improvement

Set \(t_N=e^{-\gamma N^2}\), and define

\[
\tau_j=\chi_j\rho\chi_j,\qquad
p_j=\operatorname{Tr}\tau_j,\qquad
\widehat\rho_j=\tau_j/p_j
\quad(j=\mathrm c,\mathrm o).
\]

Zero-weight terms are omitted. Put \(u=p_{\mathrm o}\), so \(p_{\mathrm c}=1-u\). The actual radial probability bound and the support of the IMS error give

\[
u\le t_N,\qquad
\langle W_{\mathrm{IMS}}\rangle_\rho
\le\delta_{N,K}t_N.
\tag{18a}
\]

The second estimate uses the fact that the weak gradients of both cutoffs vanish outside the transition annulus. It is stronger than the uniform operator bound \(W_{\mathrm{IMS}}\le\delta_{N,K}\).

The map \(\psi\mapsto(\chi_{\mathrm c}\psi,\chi_{\mathrm o}\psi)\) is an isometry. Pinching its image state into the two summands can only increase entropy, and binary pinching increases entropy by at most \(\log2\). Thus

\[
S(\rho)\le h(u)+(1-u)S(\widehat\rho_{\mathrm c})
+uS(\widehat\rho_{\mathrm o}),
\]

where \(h(u)=-u\log u-(1-u)\log(1-u)\). All these entropies are finite: \(S(\rho)=\beta\langle H\rangle+\log Z<\infty\), and the binary pinching bound gives finite conditional entropies. One may establish the statements first on normalized finite spectral truncations of \(\rho\), then use trace-norm convergence, entropy lower semicontinuity, and the entropy-of-mixture bound. This is the same infinite-dimensional entropy argument proved in [weighted-tube-gibbs-localization.md](weighted-tube-gibbs-localization.md#entropy-localization-lemma).

The IMS identity gives

\[
\sum_jp_j\operatorname{Tr}(\widehat\rho_jH_j^D)
=\langle H\rangle_\rho+\langle W_{\mathrm{IMS}}\rangle_\rho.
\]

Both conditional states are physical singlets in their actual Dirichlet form domains, and their energies are finite. Applying the Gibbs variational principle in the two Dirichlet spaces yields

\[
\log Z-\beta\langle W_{\mathrm{IMS}}\rangle_\rho
\le h(u)+(1-u)\log Z_{\mathrm c}+u\log Z_{\mathrm o}.
\]

Dirichlet min–max also gives \(Z_{\mathrm o}\le Z\). Therefore, for all large \(N\) with \(t_N\le1/2\),

\[
\begin{aligned}
(1-u)\log(Z/Z_{\mathrm c})
&\le h(u)+u\log(Z_{\mathrm o}/Z)
+\beta\delta_{N,K}t_N\\
&\le h(t_N)+\beta\delta_{N,K}t_N,
\end{aligned}
\]

using monotonicity of \(h\) on \([0,1/2]\). In particular,

\[
\boxed{
0\le\log\frac Z{Z_{\mathrm c}}
\le\frac{h(t_N)+\beta\delta_{N,K}t_N}{1-t_N}
=O_{m,J,K,\gamma}(N^2e^{-\gamma N^2}).
}
\tag{18b}
\]

This proves the strengthened logarithmic claim in (3). It uses the actual Gibbs tail, rather than applying the global IMS error bound without its support information.

## Gibbs-state and energy comparison

Let \(\rho_{\mathrm c}\) denote the zero extension of the Dirichlet Gibbs state. Its entropy and full-Hamiltonian form energy are finite. The form energy equals \(\operatorname{Tr}(\rho_{\mathrm c}H_{\mathrm c})\), because the Dirichlet form is the restriction of the same full form. Therefore the exact relative-entropy identity is

\[
D(\rho_{\mathrm c}\|\rho)
=\operatorname{Tr}\rho_{\mathrm c}
(\log\rho_{\mathrm c}-\log\rho)
=\log\frac Z{Z_{\mathrm c}}.
\tag{19}
\]

No commutation of \(\rho_{\mathrm c}\) with \(H\) is required. Quantum Pinsker's inequality and (18b) give

\[
\|\rho_{\mathrm c}-\rho\|_1
\le\sqrt{2\log(Z/Z_{\mathrm c})}
=O_{m,J,K,\gamma}(Ne^{-\gamma N^2/2}).
\tag{20}
\]

The energy conclusion requires a separate estimate, since energy is unbounded. The fixed-mass full heat bounds, or directly (8) integrated over the whole space together with (11), imply on every compact positive-temperature interval

\[
|\log Z|\le C N^2.
\tag{21}
\]

The full Hamiltonian is nonnegative. Comparing its Gibbs measure at \(\beta\) with its heat trace at \(\beta/2\) gives the spectral Chernoff bound

\[
\Pr_{\beta,H}\{H\ge uN^2\}
\le\min\{1,\exp[(C-\beta u/2)N^2]\}.
\tag{22}
\]

Integrating \(2u\,\Pr\{H/N^2\ge u\}\) gives

\[
\langle H^2\rangle_{\beta,H}\le C'N^4,
\qquad
0\le\frac{d^2}{d\beta^2}\log Z
=\operatorname{Var}_{\beta,H}(H)\le C'N^4.
\tag{23}
\]

These constants are uniform on \(J\), using full heat bounds also at the half-temperature arguments. The standard differentiation is justified by nearby-temperature trace finiteness.

Put \(f=\log Z\), \(g=\log Z_{\mathrm c}\). The single \(K\) chosen on \(J\) is independent of \(\beta\), so the core domain is fixed and \(g'=-\langle H_{\mathrm c}\rangle\). Equations (18b) and (23) give \(0\le f-g\le A_0N^2e^{-\gamma N^2}\) on \(J\) and \(\sup_J f''\le A_1N^4\). Both \(f\) and \(g\) are convex. For \(\beta\in I\), take \(h=N^{-1}e^{-\gamma N^2/2}\), which stays inside \(J\) at large rank. The forward and backward secants of \(g\), compared with those of \(f\), and Taylor's formula for \(f\) give

\[
|f'(\beta)-g'(\beta)|
\le\frac{A_0N^2e^{-\gamma N^2}}h+\frac{A_1N^4h}{2}
=O(N^3e^{-\gamma N^2/2}).
\tag{24}
\]

Since \(-f'=\langle H\rangle\) and \(-g'=\langle H_{\mathrm c}\rangle\), this proves (4). Only the full Hamiltonian's variance bound is used. The proof does not differentiate an asymptotic error without derivative control.

## Weighted row consequence

There is also a stronger fixed-mass probability estimate for the larger regular-tube region considered in [weighted-tube-gibbs-localization.md](weighted-tube-gibbs-localization.md#mass-comparison). In its globally injective normal cone, write \(X=C+Y\), with \(C\) commuting and \(Y\) normal, and let \(r_*(C)=\max_a\sum_{b\ne a}|d_a-d_b|^{-2}\). Cauchy–Schwarz and centered joint eigenvalues give

\[
r_*(C)\le L
\quad\Longrightarrow\quad
R^2=|C|^2+|Y|^2
\ge\frac{(N-1)^2}{2L}.
\]

Substitution into (2) yields the exact bound

\[
\boxed{
\Pr_\rho\{X\in\Omega_*:r_*(\pi(X))\le L\}
\le
\exp\!\left[dC_0(\beta,m)
-\frac{q_{\beta,m}N(N-1)^2}{4L}\right].
}
\tag{25}
\]

For \(L_N=o(N)\), this tends to zero faster than \(e^{-aN^2}\) for every fixed \(a>0\). It requires no small-mass condition and no weighted fermion row condition. Its constants depend on the fixed mass; it does not replace the earlier small-mass-uniform polynomial estimate on the narrower region.

## Remaining rank problem

The core is an actual Dirichlet restriction of the prescribed full-singlet BFSS Hamiltonian, with all interactions and fermions intact. Equations (3)–(4) remove radial infinity as an obstruction to fixed-mass pressure and energy rank convergence. They do not compare different ranks inside the ball, identify a unique limiting Gibbs variational value, or neutralize a corner's gauge charge.

In particular, a bounded normalized Hilbert–Schmidt radius still permits individual matrix operator norms of order \(\sqrt N\), and the dimension of the core grows with \(N\). Neither its finite volume nor its radial exponential tightness implies a full-sequence planar limit. The mass dependence in (1) and (17) also prevents inferring a mass-uniform core or the final low-temperature coefficient.
