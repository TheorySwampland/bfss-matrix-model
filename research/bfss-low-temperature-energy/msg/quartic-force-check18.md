# Quartic force check

Status: the proposed gradient, force bound, radial IMS identity, mixed moment, and spectral second-moment bound pass an independent derivation. This note uses the exact Hamiltonian and complete physical singlet heat state from the [problem](../input/problem.md), after reading the [entry](../ENTRY.md) in full. All rank estimates hold at fixed positive mass on compact positive inverse-temperature intervals; no mass-uniform or thermal-limit conclusion is asserted.

## Convention

Put \(d=N^2-1\), \(R^2=\sum_I\operatorname{Tr}X_I^2\), and

\[
H=H_{N,m}=T+V+F+M,
\quad T=-\frac1{2N}\Delta,
\quad V=\frac N4\sum_{I,J}\|[X_I,X_J]\|_{\rm HS}^2,
\quad M=\frac{Nm^2}{2}R^2.
\tag{1}
\]

All coordinate gradients use the Euclidean structure induced by \(\operatorname{Tr}(t^at^b)=\delta_{ab}\). All sums over \(I,J\) in (1) are ordered. Write \(\langle A\rangle_\psi=\int\psi(X)^*A(X)\psi(X)\,dX\) for a multiplication observable, summing every fermion component.

The [operator positivity proof](../work/operator-audit.md#positivity) gives \(H_N\ge0\), hence \(H\ge M\) as forms on the physical space. The [fermion estimate](../work/pressure-limit.md#fermion-estimate) gives

\[
\|F(X)\|\le\sqrt{32Nd}\,R.
\]

The scalar inequality

\[
\sqrt{32Nd}\,R\le\frac{Nm^2}{4}R^2+\frac{32d}{m^2}
\]

therefore proves

\[
H\ge T+V+\frac12M-C_N,
\qquad C_N=\frac{32d}{m^2}.
\tag{2}
\]

This is also recorded as equation (7) of the [Gibbs correlation bound](../work/gibbs-correlation-bound.md#bosonic-floor). Retaining \(V\) in the square completion is essential here.

At fixed \(m>0\), the linear matrix potential is infinitesimally form bounded relative to \(M\). Thus the regulated physical form domain is the singlet subspace of

\[
\mathcal Q_0=H^1(\mathbb R^{9d};\mathcal F_N)
\cap D(V^{1/2})\cap D(R),
\tag{3}
\]

with equivalent shifted form norms. This is the closed form of \(T+V+F+M\) on the invariant core, and agrees with the prescribed Friedrichs form sum. In particular a bounded scalar Lipschitz multiplier with bounded gradient preserves this domain; a gauge-invariant such multiplier preserves its singlet part.

## Gradient

For traceless Hermitian \(Y\), vary only \(X_I\) by \(X_I+\varepsilon Y\). Since \([X_I,X_J]\) is anti-Hermitian,

\[
V=-\frac N4\sum_{K,J}\operatorname{Tr}[X_K,X_J]^2.
\]

The two ordered appearances of \(X_I\) contribute equally, so

\[
\begin{aligned}
D_IV[Y]
&=-N\sum_J\operatorname{Tr}\bigl([Y,X_J][X_I,X_J]\bigr)\\
&=-N\sum_J\operatorname{Tr}\bigl(Y[X_J,[X_I,X_J]]\bigr)\\
&=N\sum_J\operatorname{Tr}\bigl(Y[X_J,[X_J,X_I]]\bigr).
\end{aligned}
\]

The final coefficient is already traceless Hermitian. Consequently

\[
\boxed{\nabla_I V=N\sum_J[X_J,[X_J,X_I]].}
\tag{4}
\]

The sign is positive in this double-adjoint ordering. Euler's check gives \(\sum_I\operatorname{Tr}(X_I\nabla_I V)=4V\), consistently with quartic homogeneity.

For any matrix \(A\), \(\|[X_J,A]\|_{\rm HS}\le2\|X_J\|_{\rm op}\|A\|_{\rm HS}\). Triangle inequality followed by scalar Cauchy–Schwarz gives

\[
\begin{aligned}
\|\nabla_I V\|_{\rm HS}^2
&\le4N^2\left(\sum_J\|X_J\|_{\rm op}^2\right)
\left(\sum_J\|[X_J,X_I]\|_{\rm HS}^2\right)\\
&\le4N^2R^2\sum_J\|[X_J,X_I]\|_{\rm HS}^2.
\end{aligned}
\]

Summing over \(I\) and using (1) proves

\[
\boxed{\|\nabla V\|^2\le16NR^2V.}
\tag{5}
\]

## Bounded radial multiplier

Let \(\psi\) be a normalized physical eigenvector, \(H\psi=E\psi\). In particular \(E\ge0\). The form inequality \(H\ge M\) gives, before using any unbounded multiplier,

\[
\langle R^2\rangle_\psi\le\frac{2E}{Nm^2}<\infty.
\tag{6}
\]

For every bounded real gauge-invariant Lipschitz \(f\) with bounded gradient, both \(f\psi\) and \(f^2\psi\) lie in the form domain (3). Expanding the kinetic form, while every multiplication potential commutes with \(f\), gives the exact form identity

\[
q_H[f\psi]
=\operatorname{Re}q_H(\psi,f^2\psi)
+\frac1{2N}\int|\nabla f|^2|\psi|^2
=E\|f\psi\|^2+\frac1{2N}\int|\nabla f|^2|\psi|^2.
\tag{7}
\]

The eigenvalue equation is used only against the valid form-domain test vector \(f^2\psi\). This proves (7) directly by weak differentiation, or by smooth approximation of the bounded Lipschitz multiplier.

Choose

\[
f_L(X)=\min\{R(X),L\},\qquad L>0.
\tag{8}
\]

It is bounded, gauge invariant, and one-Lipschitz. Its weak gradient has norm \(1_{\{R<L\}}\) almost everywhere. Equation (6) yields \(f_L\psi\to R\psi\) in \(L^2\), and (7) gives

\[
q_H[f_L\psi]=E\langle f_L^2\rangle_\psi
+\frac1{2N}\int_{R<L}|\psi|^2.
\tag{9}
\]

There is no assumption here that \(R\psi\) is already in the form domain. To establish that fact and the exact limiting identity, take \(L\ge K\) and apply (7) to the bounded Lipschitz difference \(g_{L,K}=f_L-f_K\). Then

\[
\|g_{L,K}\psi\|^2\le\int_{R>K}R^2|\psi|^2\longrightarrow0,
\qquad
|\nabla g_{L,K}|^2=1_{\{K<R<L\}}\quad\text{a.e.}
\]

Consequently

\[
q_H[(f_L-f_K)\psi]
\le E\int_{R>K}R^2|\psi|^2
+\frac1{2N}\int_{R>K}|\psi|^2\longrightarrow0.
\tag{10}
\]

Since \(H\ge0\), its form norm is \((q_H[u]+\|u\|^2)^{1/2}\). Equations (6) and (10) prove that \(f_L\psi\) is Cauchy in this norm. Closedness identifies its limit as \(R\psi\), so \(R\psi\in\mathcal Q(H)\). Passing to the limit in (9), including the bounded gradient integral, gives

\[
\boxed{q_H[R\psi]=E\langle R^2\rangle_\psi+\frac1{2N}.}
\tag{11}
\]

This form convergence argument proves equality; weak lower semicontinuity alone would only give the sufficient upper inequality.

## Mixed moment

There are two equivalent ways to finish. One may apply (2) directly to the now justified \(R\psi\). To display the noncircular monotone-limit route, apply (2) first to \(f_L\psi\), discard its nonnegative kinetic and half-mass terms, and use (9):

\[
\langle f_L^2V\rangle_\psi
\le(E+C_N)\langle f_L^2\rangle_\psi
+\frac1{2N}\int_{R<L}|\psi|^2.
\]

Monotone convergence on the nonnegative left side, with (6), proves both its finiteness and

\[
\begin{aligned}
\langle R^2V\rangle_\psi
&\le(E+C_N)\langle R^2\rangle_\psi+\frac1{2N}\\
&\le\frac{2E^2}{Nm^2}+C_N\langle R^2\rangle_\psi+\frac1{2N}.
\end{aligned}
\tag{12}
\]

No sixth-radius moment, mixed moment, or unbounded commutator has entered its proof.

The positive-mass operator has compact resolvent by the [oscillator comparison](../work/pressure-limit.md#fermion-estimate). Average (12) over its complete physical eigenbasis with Gibbs weights, using Tonelli on the nonnegative multiplication moments. For \(\rho=Z(\beta)^{-1}e^{-\beta H}\),

\[
\boxed{
\langle R^2V\rangle_\rho
\le\frac{2\langle H^2\rangle_\rho}{Nm^2}
+C_N\langle R^2\rangle_\rho+\frac1{2N}.}
\tag{13}
\]

This is a Gibbs-state consequence of eigenstate estimates, not an asserted operator inequality involving the square of \(H\).

## Spectral moment

Assume \(Z(\beta/2)<\infty\), as supplied here by the fixed-mass heat comparison. Define

\[
A=\log Z(\beta/2)-\log Z(\beta)\ge0,
\qquad c=\frac\beta2.
\]

The inequality \(A\ge0\) follows from \(H\ge0\). For every \(x\ge0\), spectral calculus gives

\[
\Pr_\rho\{H>x\}
\le\min\{1,e^{A-cx}\}.
\tag{14}
\]

Integrate the nonnegative tail, splitting at \(x_0=A/c\):

\[
\begin{aligned}
\langle H^2\rangle_\rho
&=2\int_0^\infty x\Pr_\rho\{H>x\}\,dx\\
&\le x_0^2+2e^A\int_{x_0}^\infty xe^{-cx}\,dx\\
&=\frac{A^2+2A+2}{c^2}
=\boxed{\frac4{\beta^2}(A^2+2A+2).}
\end{aligned}
\tag{15}
\]

Trace class only at \(\beta\) would not suffice for the input \(Z(\beta/2)<\infty\). This input is established in the present model at every positive inverse temperature.

For explicit rank control, equation (4) of the [pressure bound](../work/pressure-limit.md#singlet-trial-state) gives

\[
-\beta dc_m\le\log Z(\beta)\le dB_m(\beta),
\quad c_m=\frac{27}{4}+\frac{9m^2}{8},
\]

\[
B_m(s)=\frac{32s}{m^2}+8\log2
-9\log\!\left[2\sinh\!\left(\frac{sm}{2\sqrt2}\right)\right].
\tag{16}
\]

If \(I=[a,b]\Subset(0,\infty)\) is an inverse-temperature interval, then \(\beta/2\in[a/2,b/2]\). It is enough to use (16) on \([a/2,b]\); no further neighborhood is needed for this spectral moment. In physical temperature coordinates, the extra arguments are twice the original temperature. Set

\[
a_{m,I}=\max\left\{0,\sup_{\beta\in I}
\bigl[B_m(\beta/2)+\beta c_m\bigr]\right\}<\infty.
\]

Then \(0\le A\le a_{m,I}N^2\), and (15) implies, for instance,

\[
\langle H^2\rangle_\rho
\le K_{m,I}N^4,
\qquad
K_{m,I}=\frac4{a^2}(a_{m,I}^2+2a_{m,I}+2).
\tag{17}
\]

Cauchy–Schwarz and \(H\ge M\) now give

\[
\langle H\rangle_\rho\le\sqrt{K_{m,I}}N^2,
\qquad
\langle R^2\rangle_\rho\le\frac{2\sqrt{K_{m,I}}}{m^2}N.
\tag{18}
\]

Substituting (17)–(18) into (13), using \(d\le N^2\), gives

\[
\langle R^2V\rangle_\rho
\le\left(\frac{2K_{m,I}}{m^2}
+\frac{64\sqrt{K_{m,I}}}{m^4}\right)N^3+\frac1{2N}.
\tag{19}
\]

Finally (5) proves

\[
\boxed{
\langle\|\nabla V\|^2\rangle_\rho
\le\left(\frac{32K_{m,I}}{m^2}
+\frac{1024\sqrt{K_{m,I}}}{m^4}\right)N^4+8
=O_{m,I}(N^4).}
\tag{20}
\]

Thus, if the scalar Gaussian channel has the stated exact kinetic-work formula, width \(w_N=N^{5/4}\) gives \(\langle\|\nabla V\|^2\rangle/(8Nw_N^2)=O_{m,I}(N^{1/2})\). The channel formula itself, its combination with the matrix Yukawa channel, and the new reference domain are separate checks outside this note.

## Existing source and independent check

* [Operator audit, “Positivity”](../work/operator-audit.md#positivity) supplies \(H_N\ge0\). Its “Confinement estimate” also records heat finiteness and all polynomial spectral moments.
* [Pressure limit, “Bound at fixed mass”](../work/pressure-limit.md#bound-at-fixed-mass), equations (2)–(4), supplies the exact finite-mass heat upper bound, a physical singlet trial lower bound, and rank-uniform two-sided pressure bounds. Its paragraph after (2) explicitly states finiteness of all energy moments.
* [Gibbs correlation bound, “Bosonic floor”](../work/gibbs-correlation-bound.md#bosonic-floor), equation (7), records the retained-quartic lower form bound (2).
* [Radial core reduction, “Gibbs-state and energy comparison”](../work/radial-core-reduction.md#gibbs-state-and-energy-comparison), equations (21)–(23), already proves the normalized spectral-tail consequence \(\langle H^2\rangle=O(N^4)\), and explicitly requires heat bounds at the half-inverse-temperature arguments. The [independent radial core review](../work/radial-core-review.md#energy), equation (R16), uses the resulting variance bound.
* A separate delegated derivation checked (14)–(17), including the exact polynomial \(A^2+2A+2\), the necessary \(\beta/2\) trace, and the interval \([a/2,b]\). The new radial multiplier proof above is independent of an assumed mixed moment.

The result establishes the proposed finite-mass force moment with the required rank exponent. Its constants may diverge as \(m\downarrow0\); it does not settle a rank limit or the low-temperature coefficient.
