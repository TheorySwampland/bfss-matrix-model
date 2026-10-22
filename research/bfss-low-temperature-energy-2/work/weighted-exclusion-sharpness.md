# Sharpness of momentum weighted eigenvalue exclusion

The momentum-weighted extension of [eigenvalue crowding](eigenvalue-crowding.md) has an unavoidable kinetic-moment loss for general invariant states. Explicit Gaussian singlet densities attain its dependence on both the gap regulator and the kinetic scale. In particular, the bounds \(\tau(s)=O(s^{-1/2})\) and \(\kappa_2(s)=O(s^{-1})\) alone permit a weighted inverse-gap expectation of order \(s^{-5/4}\), which is not integrable at zero. That Gaussian family fails the actual Gibbs logarithmic mean-energy bound. A separate Gaussian mixture has bounded mean BFSS energy and a weighted inverse-gap expectation of order \(s^{-1}\), but violates the Gibbs bound on the second energy moment. These examples identify the limits of kinetic-moment and mean-energy arguments without giving a counterexample to the prescribed thermal limit.

## Weighted observable

Put \(D=N^2-1\), \(T=\sum_{I=1}^9T_I\), and

\[
R_a(X_1)=\sum_{i<j}\frac1{(\lambda_i-\lambda_j)^2+a},
\qquad r_N(a)=\frac{R_a}{N^2}.
\]

For a normalized singlet density matrix \(\rho\) with finite second kinetic moment, define the positive trace-class operator

\[
\sigma=\frac1{2N^3}\sum_{I,b}P_I^b\rho P_I^b,
\qquad
W_N(a;\rho)=\operatorname{Tr}\bigl(\sigma r_N(a)\bigr)
=\frac1{2N^5}\sum_{I,b}\langle P_I^bR_aP_I^b\rangle_\rho.
\tag{1}
\]

Although \(\sigma\) need not be supported on the singlet subspace, it is invariant under the gauge action. That invariance is sufficient for the scalar-marginal argument: after tracing the other variables and the fermions, the square root of the position density is conjugation invariant. Applying the unnormalized version of the exclusion estimate gives

\[
W_N(a;\rho)
\le2\sqrt3\,a^{-1/2}
\sqrt{\tau_N\frac{\langle TT_1\rangle_\rho}{N^4}},
\qquad
\tau_N=\frac{\langle T\rangle_\rho}{N^2}.
\tag{2}
\]

Indeed, commutation of all momentum components gives

\[
\operatorname{Tr}\sigma=\tau_N,
\qquad
\frac{\operatorname{Tr}(T_1\sigma)}{N^2}
=\frac{\langle TT_1\rangle_\rho}{N^4}.
\]

For a density invariant under spatial rotations, \(\langle TT_1\rangle=\langle T^2\rangle/9\). Thus, with \(\kappa_{2,N}=\langle T^2\rangle/N^4\),

\[
\boxed{
W_N(a;\rho)\le\frac2{\sqrt3}\,a^{-1/2}
\sqrt{\tau_N\kappa_{2,N}}.
}
\tag{3}
\]

This observable contains the scalar sum \(R_a\). It is not the momentum quadratic form with the matrix-valued inverse inertia operator inserted between momentum components; replacing that operator by its color trace can introduce an additional rank factor.

## Gaussian singlet family

Let \(w>0\), write \(S(X)=\sum_I\operatorname{Tr}X_I^2\), and set

\[
\phi_w(X)=\left(\frac{Nw}{\pi}\right)^{9D/4}
e^{-NwS(X)/2}.
\tag{4}
\]

This bosonic wavefunction is normalized, gauge invariant, and invariant under spatial rotations. A gauge-invariant fermion vector exists explicitly: combine the sixteen real adjoint fermions into eight complex adjoint species and take their Fock vacuum. Tensor its density with \(|\phi_w\rangle\langle\phi_w|\); averaging the fermion density over \(\operatorname{Spin}(9)\), if desired, gives a fully rotation-invariant singlet density \(\rho_w\) without changing any calculation below.

All coordinate components under \(|\phi_w|^2\) are independent centered Gaussians with variance \((2Nw)^{-1}\). The momentum components have variance \(Nw/2\). Therefore

\[
\begin{aligned}
\langle T\rangle_w&=\frac{9Dw}{4},
&\langle T_1\rangle_w&=\frac{Dw}{4},\\
\langle TT_1\rangle_w&=\frac{(9D^2+2D)w^2}{16},
&\langle T^2\rangle_w&=\frac{(81D^2+18D)w^2}{16}.
\end{aligned}
\tag{5}
\]

For example, \(\operatorname{Var}(T_1)=Dw^2/8\), and the nine kinetic blocks are independent in momentum space. These identities prove that \(\tau_N\asymp w\) and \(\kappa_{2,N}\asymp w^2\), with constants uniform for \(N\ge2\).

For each \(I\ne1\), multiplication by \(R_a(X_1)\) is independent of \(X_I\). Since \(P_I^b\phi_w=iNwx_I^b\phi_w\), its contribution in (1) factors exactly. Summing the eight such matrices and discarding the nonnegative \(I=1\) contribution gives

\[
\boxed{
W_N(a;\rho_w)\ge2\frac{D}{N^2}w\,
\frac{\langle R_a\rangle_w}{N^2}.
}
\tag{6}
\]

## Elementary lower bound from bins

Assume \(aw\le1\). Let \(n\) count the eigenvalues of \(X_1\) in \([-w^{-1/2},w^{-1/2}]\). The number outside this interval is at most \(w\operatorname{Tr}X_1^2\), and hence

\[
\mathbb E_w n\ge N-w\mathbb E_w\operatorname{Tr}X_1^2
=N-\frac{D}{2N}\ge\frac N2.
\tag{7}
\]

Partition the interval into \(K=\lceil2/\sqrt{aw}\rceil\) equal bins, each of length at most \(\sqrt a\), with occupancies \(n_j\). A pair in the same bin contributes at least \(1/(2a)\) to \(R_a\). Consequently,

\[
R_a\ge\frac1{4a}\left(\sum_jn_j^2-n\right)
\ge\frac1{4a}\left(\frac{n^2}K-n\right).
\]

Using \(\mathbb E n^2\ge(\mathbb E n)^2\), \(n\le N\), and \(K\le3/\sqrt{aw}\), we obtain

\[
\boxed{
\frac{\langle R_a\rangle_w}{N^2}
\ge\frac{\sqrt w}{48\sqrt a}-\frac1{4Na}
\qquad(aw\le1).
}
\tag{8}
\]

No random-matrix limit theorem is needed. Taking the rank liminf at fixed positive \(a,w\), then applying (6), proves

\[
\boxed{
\liminf_{N\to\infty}W_N(a;\rho_w)
\ge\frac1{24}\frac{w^{3/2}}{\sqrt a}
\qquad(aw\le1).
}
\tag{9}
\]

On the other hand, (3) and (5) give

\[
\limsup_{N\to\infty}W_N(a;\rho_w)
\le\frac{9\sqrt3}{4}\frac{w^{3/2}}{\sqrt a}.
\tag{10}
\]

Thus the dependence \(a^{-1/2}w^{3/2}\) in the general weighted exclusion estimate is sharp up to numerical constants in this regime. Any improvement that applies to every invariant density must use information beyond the orders of its first and second kinetic moments.

## Nonintegrable mass scaling

Take \(a=s\), \(w=s^{-1/2}\), and \(0<s\le1\). Equations (5) and (9) imply

\[
\tau_N(s)=O(s^{-1/2}),
\qquad \kappa_{2,N}(s)=O(s^{-1}),
\qquad
\liminf_{N\to\infty}W_N(s;\rho_{s^{-1/2}})
\ge\frac1{24}s^{-5/4}.
\tag{11}
\]

In particular, even omitting the logarithmic factor in the actual thermal kinetic bound does not make the general weighted estimate integrable. An argument that directly integrates this positive observable over mass squared cannot produce a finite bound from these moments alone.

A weaker bound is uniform at every rank and also proves divergence. Put \(M=N(N-1)/2\). The exact identity \(\sum_{i<j}(\lambda_i-\lambda_j)^2=N\operatorname{Tr}X_1^2\), followed by Cauchy–Schwarz and Jensen, yields

\[
\langle R_a\rangle_w
\ge\frac{M^2}{D/(2w)+Ma}
=\frac{M}{a+(N+1)/(Nw)}.
\tag{12}
\]

Because \(D/N^2\ge3/4\), \(M/N^2\ge1/4\), and \((N+1)/N\le3/2\), (6) and (12) give

\[
W_N(s;\rho_{s^{-1/2}})\ge\frac3{20s}
\qquad(N\ge2,\ 0<s\le1).
\tag{13}
\]

## First moment alone

For \(0<a<1\), consider the admissible singlet mixture

\[
\widetilde\rho_a=(1-a)\rho_1+a\rho_{1/a}.
\]

Its normalized first kinetic moment stays bounded:

\[
\widetilde\tau_N(a)=\frac{9D}{4N^2}(2-a)\le\frac92.
\tag{14}
\]

Linearity and positivity of \(W_N\), together with (6) and (12), imply

\[
\boxed{
W_N(a;\widetilde\rho_a)\ge\frac3{20a}
\qquad(N\ge2,\ 0<a<1).
}
\tag{15}
\]

Thus a bounded first kinetic moment alone cannot even give an \(a^{-1/2}\) bound on the weighted observable. The trivial estimate \(r_N(a)\le1/(2a)\), which gives \(W_N\le\tau_N/(2a)\), has the correct order under that sole assumption. The mixture's second normalized kinetic moment grows as \(a^{-1}\), consistent with (3).

## Scope for the thermal problem

These examples satisfy the singlet constraint, all finite kinetic-moment assumptions, and spatial rotation invariance. They are not canonical BFSS densities. Their centered bosonic Gaussian makes the expectation of the fermionic potential zero. The exact mean energy is

\[
\frac{\langle H_{N,\sqrt s}\rangle_{\rho_w}}{N^2}
=\frac{D}{N^2}\left[\frac94\left(w+\frac{s}{w}\right)+\frac9{w^2}\right]
\ge\tau_N=\frac{9D}{4N^2}w.
\tag{16}
\]

For the quartic contribution in (16), Gaussian contraction gives \(\mathbb E_w[-\operatorname{Tr}[X_I,X_J]^2]=D/(2Nw^2)\) when \(I\ne J\). Multiplication by \(N/4\) and summation over the 72 ordered pairs gives \(\langle V\rangle_w=9D/w^2\). The kinetic and mass terms follow directly from (5) and \(\langle S\rangle_w=9D/(2Nw)\).

At \(w=s^{-1/2}\), (16) contradicts the logarithmic upper mean-energy bound obeyed by the actual Gibbs state. The mixture has a different status. Set the physical mass squared to \(s=a\), and write \(h_a=H_{N,\sqrt a}/N^2\). Equation (16) yields

\[
\begin{aligned}
\langle h_a\rangle_{\widetilde\rho_a}
&=\frac{D}{N^2}\left[\frac{27}{2}-\frac94a(1-a)(5a+4)\right]\\
&\le\frac{27}{2}
\qquad(0<a<1).
\end{aligned}
\tag{17}
\]

Thus bounded first kinetic moment and bounded mean BFSS energy together still permit the nonintegrable lower bound (15). Mean-energy control alone does not remove this obstruction.

The mixture does fail the stronger [actual-Gibbs energy hierarchy](weighted-crowding.md#positive-energy-weight). By positivity of each mixture component and Jensen's inequality in the high-frequency Gaussian,

\[
\begin{aligned}
\langle h_a^2\rangle_{\widetilde\rho_a}
&\ge a\langle h_a^2\rangle_{\rho_{1/a}}
\ge a\langle h_a\rangle_{\rho_{1/a}}^2\\
&\ge\frac{81D^2}{16N^4a}
\ge\frac{729}{256a}.
\end{aligned}
\tag{18}
\]

This diverges faster than the actual Gibbs bound \(\langle h_a^2\rangle\le C_I[1+\log(1/a)]^2\). These witnesses leave open an estimate using the full energy hierarchy, Gibbs stationarity, or the correlation between fermionic cancellation and matrix geometry. They rule out obtaining an integrable bound merely by improving the exclusion constant, removing a rank remainder, exploiting the momentum-insertion construction for an arbitrary invariant state, or supplementing bounded first kinetic moment with bounded mean BFSS energy.
