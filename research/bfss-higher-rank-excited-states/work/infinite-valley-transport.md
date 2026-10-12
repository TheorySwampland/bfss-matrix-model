# Infinite valley transport

Date: 2026-10-12. Status: exact infinite-dimensional identities, a conditional-on-being-an-eigenfunction coercive estimate with an unconditional cutoff proof, and exact exterior solution constructions for the specified polynomial toy. The derivation has not been independently reviewed. No all-energy positive-point-spectrum absence theorem for this toy or for BFSS is claimed.

## Result

For the exact operator

\[
Q=i\sigma_3\partial_x+i\sigma_1\partial_y-xy\sigma_2,
\qquad H=Q^2=-\Delta+x^2y^2+x\sigma_3-y\sigma_1,
\tag{1}
\]

the complete moving-oscillator expansion yields more than the [finite-closure obstruction](polynomial-valley-closure.md):

* Every square-integrable solution of $Q\psi=\lambda\psi$ on a half-plane $x>R>0$, with real $\lambda$, has zero integrated Dirac current in that end. Applying this separately in the two exact reflection sectors gives a solution-specific transverse lower bound $2x$, despite the instantaneous oscillator's zero mode.
* Consequently every such solution satisfies $e^{a x^{3/2}}\psi\in L^2(x>R+1)$ for $a<2\sqrt2/3$. In the reflection sector containing the instantaneous $+x$ vacuum, the exact ground-to-second-level transport equation improves the rate to every $a<4/3$.
* A global $H$ eigenfunction at $E>0$ therefore has Airy-type decay in all four ends and finite polynomial moments of every order. Its fermionic expectation vanishes. This gives an explicit interval without point spectrum, $0<E<(3\zeta'_1+\zeta_1)/4$, in the normalization (1), where $\operatorname{Ai}'(-\zeta'_1)=0$ and $\operatorname{Ai}(-\zeta_1)=0$ are the first positive roots.
* Nevertheless, at every $\lambda\ne0$ and for sufficiently large $R$, the full polynomial operator has nonzero exact $L^2$ solutions of $Q\psi=\lambda\psi$ on $x>R$ with an identically zero $+x$ vacuum component and an infinite Hermite expansion. Their inner boundary data are free. Thus the first-order chiral structure does not supply a one-ended Rellich theorem.

The energy interval is a necessary-condition result, not an exclusion of every positive embedded eigenvalue. The four-end matching question remains open in the checked sources. The new estimates concern the actual two-dimensional polynomial operator, not a finite compression or a BFSS normal-model replacement.

## Source boundary

[Graf–Hasler–Hoppe, *No zero energy states for the supersymmetric $x^2y^2$ potential*, arXiv:math-ph/0109032](https://arxiv.org/pdf/math-ph/0109032), Theorem 1, proves absence at zero energy. Proposition 2 gives self-adjointness, the maximal distributional domain characterization, the core statement, and $H=Q^2$. Their displayed supercharge differs from (1) by a constant unitary conjugation and an overall sign. Their reflection algebra already contains $P_y\sigma_3$, and their zero-mode proof uses a truncated version of the fermionic-current commutator discussed below.

The recurrence, exterior coercivity, weighted decay, and positive-eigenfunction consequence below are derived here. No assertion of priority over the entire literature is made. The bounded source check and the distinction between positive resonances and proved eigenfunctions remain those of [polynomial valley closure](polynomial-valley-closure.md).

## Exact moving-oscillator equation

On $x>0$ set $t=\sqrt{x}\,y$ and write

\[
\psi(x,y)=x^{1/4}f(x,t),\qquad
f(x,t)=\begin{pmatrix}u(x,t)\\v(x,t)\end{pmatrix}.
\]

This is unitary in each transverse fiber. Let $\{\phi_n\}_{n\ge0}$ be the normalized frequency-one Hermite basis, and let

\[
a=\frac{t+\partial_t}{\sqrt2},\qquad
a^*=\frac{t-\partial_t}{\sqrt2},\qquad
D_x=\frac{a^2-(a^*)^2}{4x}.
\]

The exact transformed charge is

\[
\widetilde Q=
\begin{pmatrix}
i(\partial_x+D_x)&i\sqrt{2x}\,a\\
-i\sqrt{2x}\,a^*&-i(\partial_x+D_x)
\end{pmatrix}.
\tag{2}
\]

In particular, $D_x$ is not an optional Born–Oppenheimer correction: it is the full derivative of the changing oscillator scale. Expand $u=\sum u_n\phi_n$ and $v=\sum v_n\phi_n$. With negative subscripts interpreted as zero, $Q\psi=\lambda\psi$ is exactly the coordinatewise system

\[
\begin{aligned}
u_n'&=-i\lambda u_n
-\frac{\sqrt{(n+1)(n+2)}\,u_{n+2}-\sqrt{n(n-1)}\,u_{n-2}}{4x}
-\sqrt{2x(n+1)}\,v_{n+1},\\
v_n'&=i\lambda v_n
-\frac{\sqrt{(n+1)(n+2)}\,v_{n+2}-\sqrt{n(n-1)}\,v_{n-2}}{4x}
-\sqrt{2xn}\,u_{n-1}.
\end{aligned}
\tag{3}
\]

These equations hold distributionally on compact $x$ intervals; the fixed coefficients are locally absolutely continuous. Each coordinate equation has only finitely many terms, so stating (3) requires no unjustified interchange of infinite sums. The full solution still has its square-summable infinite coefficient sequence and the differential operator's graph-domain condition.

Freezing $x$ in a massive doublet $(u_{n-1},v_n)$ gives longitudinal exponents $\pm\sqrt{2nx-\lambda^2}$ for $n\ge1$. This observation alone is not an infinite-dimensional diagonalization: the squeeze entries in (3) grow like $n/x$, while the frozen mass grows like $\sqrt{nx}$. Their ratio grows like $\sqrt n/x^{3/2}$. Thus a perturbation argument treating squeeze as uniformly small relative to the frozen mass already fails at $n$ of order $x^3$. The estimate below does not make that approximation.

## Terminal ground transport

The normalized $+x$ fast vacuum is the lower spinor component at $n=0$. Its exact equation is particularly simple:

\[
v_0'=i\lambda v_0-\frac{\sqrt2}{4x}v_2.
\tag{4}
\]

If $v_0,v_2\in L^2(R,\infty)$, then $v_2/x\in L^1(R,\infty)$. Hence $e^{-i\lambda x}v_0(x)$ has a limit at infinity. That limit must be zero, since otherwise $v_0$ is not square integrable. Therefore

\[
v_0(x)=\frac{\sqrt2}{4}e^{i\lambda x}
\int_x^\infty e^{-i\lambda t}\frac{v_2(t)}t\,dt.
\tag{5}
\]

This is an exact zero-radiation condition. It does not say that $v_0$ vanishes: it is a terminal response to the entire solution's second Hermite coefficient.

The terminal Hardy operator $Tf(x)=\int_x^\infty f(t)\,dt/t$ has norm $2/(2s+1)$ in $L^2((R,\infty),x^{2s}dx)$ for $s>-1/2$. The upper bound follows by integration by parts and Cauchy–Schwarz; its constant is sharp by functions supported on increasingly long logarithmic intervals. If $m$ is nonnegative and nondecreasing, the same upper bound holds with the extra weight $m^2$, because $m(x)/m(t)\le1$ for $t\ge x$. Thus (5) gives

\[
\|x^s m v_0\|^2
\le\frac{1}{2(2s+1)^2}\|x^s m v_2\|^2.
\tag{6}
\]

Sharpness here refers to the scalar Hardy map, not to an asserted saturating solution of the entire system (3).

In particular,

\[
\|v_0\|^2_{x>R}\le\frac12\|v_2\|^2_{x>R},
\qquad
|v_0(x)|^2\le\frac1{8x}\int_x^\infty|v_2(t)|^2dt.
\tag{7}
\]

The Volterra formula is a control of the full infinite tail's ground projection. It gives no injectivity of the radiation map on all solutions.

## Current and parity coercivity

For real $\lambda$, the equation implies

\[
\partial_x j_x+\partial_y j_y=0,
\qquad j_x=\psi^*\sigma_3\psi,
\quad j_y=\psi^*\sigma_1\psi.
\tag{8}
\]

For an $L^2$ solution on $x>R$, test (8) with $\varphi(x)\chi(y/L)$. The transverse cutoff error is bounded by $C/L$ times the $L^2$ mass on the compact $x$ support. Letting $L\to\infty$ proves, without derivative or moment assumptions,

\[
J_x(x):=\int_{\mathbb R}j_x(x,y)dy
\text{ is constant in }x.
\]

Since $J_x\in L^1(R,\infty)$, the constant is zero. Consequently the upper and lower transverse masses agree almost everywhere:

\[
U(x):=\sum_n|u_n(x)|^2
=\sum_n|v_n(x)|^2=:V(x).
\tag{9}
\]

There is an exact reflection

\[
S=P_y\sigma_3,\qquad S^2=1,\qquad[Q,S]=0.
\tag{10}
\]

Apply (9) separately to $\psi_+=(1+S)\psi/2$ and $\psi_-=(1-S)\psi/2$. The $S=+1$ sector has upper even and lower odd Hermite coefficients; the $S=-1$ sector has upper odd and lower even coefficients. Define the nonnegative transverse operator

\[
A_x=-\partial_y^2+x^2y^2+x\sigma_3,
\qquad
\langle A_x\rangle_x=
2x\sum_{n\ge0}\bigl[(n+1)|u_n|^2+n|v_n|^2\bigr].
\tag{11}
\]

In $S=+1$, both permitted lowest levels have energy $2x$, so $A_x\ge2x$ in that fiber. In $S=-1$, every upper level has energy at least $4x$, and (9) gives

\[
\langle A_x\rangle_x\ge4xU(x)
=2x\|\psi_-(x,\cdot)\|^2.
\]

The sectors are orthogonal for $A_x$. Therefore every full $L^2$ charge-eigenfunction in the half-plane obeys

\[
\boxed{\quad
\langle\psi(x,\cdot),A_x\psi(x,\cdot)\rangle
\ge2x\|\psi(x,\cdot)\|^2
\quad}\qquad\text{for almost every }x>R.
\tag{12}
\]

Equation (12) is not an operator inequality on arbitrary half-plane wavefunctions: the fast Gaussian violates it. Its additional hypothesis is the exact charge equation plus square integrability at the end. Multiplication by any scalar function of $x$ preserves the pointwise zero-current equalities used to prove it.

Combining (7) and (9), without a symmetry restriction, also yields

\[
\|P_0\psi\|^2_{x>R}
\le\frac16\|\psi\|^2_{x>R}.
\tag{13}
\]

Here $P_0$ is the instantaneous lower-component vacuum projector. The constant in (13) is a proved upper bound; optimality over solutions is not asserted.

## Cutoff and Airy decay

The remaining term in $H$ is $W=-y\sigma_1$. For an arbitrary transverse vector $z$, writing $A=\langle z,A_xz\rangle$ and $n=\|z\|^2$ gives

\[
\begin{aligned}
|\langle z,Wz\rangle|
&\le\|yz\|\|z\|
\le x^{-1}(A+xn)^{1/2}n^{1/2}\\
&\le\varepsilon A+
\left(\frac1{4\varepsilon x^2}+x^{-1/2}\right)n.
\end{aligned}
\tag{14}
\]

This bound also supplies the initially needed domain control. For a bounded smooth $\eta(x)$ vanishing near $x=R$, with bounded derivative,

\[
Q(\eta\psi)=\lambda\eta\psi+i\sigma_3\eta'\psi\in L^2.
\]

Cut off additionally in a large compact disk. The commutator of $Q$ with that cutoff is bounded by its gradient and tends to zero in $L^2$. On compactly supported vectors, (14) and the exact square identity give

\[
\|Qz\|^2\ge\|\partial_xz\|^2
+(1-\varepsilon)\int\langle z,A_xz\rangle dx
-C_{R,\varepsilon}\|z\|^2.
\tag{15}
\]

Taking the cutoff limit proves that $\partial_x(\eta\psi)$ and $A_x^{1/2}\eta\psi$ are in $L^2$, and that the form identity passes to the limit. There is no circular assumption of a radial moment. Local elliptic regularity and the maximal-domain characterization cited above justify the compact approximants.

For every such real multiplier, the first-order equation gives the localization identity directly:

\[
\|Q(\eta\psi)\|^2
=\lambda^2\|\eta\psi\|^2+\|\eta'\psi\|^2.
\tag{16}
\]

The cross term is purely imaginary before taking its real part. Insert (12) and (14) in (16). Choose a nondecreasing cutoff $\chi$ vanishing near $R$, equal to one for $x\ge R+1$, and put

\[
F_T(x)=a\min(x^{3/2},T^{3/2}),\qquad
\eta_T=\chi e^{F_T}.
\]

At each finite $T$, (15) applies. For any $\delta>0$, the cutoff derivative is bounded by a term supported on $[R,R+1]$ plus $(1+\delta)(F_T')^2\eta_T^2$, and

\[
(F_T')^2\le\frac{9a^2}{4}x.
\]

Choose $\varepsilon,\delta>0$ sufficiently small that

\[
2(1-\varepsilon)-(1+\delta)\frac{9a^2}{4}>0.
\]

The resulting inequality bounds $\int x\eta_T^2|\psi|^2$ independently of $T$. The finite region on which its coefficient may be negative contributes a bounded amount independent of $T$. Monotone convergence proves

\[
e^{a x^{3/2}}\psi\in L^2(x>R+1),
\qquad a<\frac{2\sqrt2}{3}.
\tag{17}
\]

The argument retains all high oscillator levels. It uses their nonnegative contribution instead of estimating the unbounded squeeze matrix relative to a finite low-level system.

### Improved rate in the vacuum sector

For $S=-1$, the lower nonvacuum levels and all upper levels cost at least $4x$, so

\[
\langle A_x\rangle_x\ge4x\bigl(\rho(x)-|v_0(x)|^2\bigr),
\qquad \rho(x)=\|\psi(x,\cdot)\|^2.
\tag{18}
\]

Use $\eta_T=\chi x^s e^{F_T}$, $s\ge0$. The already proved (17) supplies every polynomial moment, so these weights at fixed $T$ are justified by the same cutoff procedure. Apply (6) with exponent $s+1/2$ and nondecreasing multiplier $\chi e^{F_T}$. Equation (9) then gives

\[
\begin{aligned}
\int x\eta_T^2|v_0|^2dx
&\le\frac1{8(s+1)^2}\int x\eta_T^2|v_2|^2dx,\\
\int x\eta_T^2|v_0|^2dx
&\le\theta_s\int x\eta_T^2\rho\,dx,
\qquad \theta_s=\frac1{2+16(s+1)^2}.
\end{aligned}
\tag{19}
\]

Thus the integrated version of (18) has coefficient $4(1-\theta_s)$. The derivative of $x^s$ adds only $O_s(x^{-2})$ to the Agmon inequality after a Cauchy–Schwarz estimate. Taking $s$ large, then $\varepsilon,\delta$ small, proves

\[
e^{a x^{3/2}}\psi_-\in L^2(x>R+1),
\qquad a<\frac43.
\tag{20}
\]

This is the rate corresponding to the first massive doublet in the same reflection sector as the vacuum. It is an upper bound on permitted tails, not a construction or an assertion that the endpoint rate is attained.

## Global eigenfunction consequence

If $H\Psi=E\Psi$ with $E>0$, set $\lambda=\sqrt E$. Since $H=Q^2$, at least one of

\[
\Psi_\pm=\frac12\left(1\pm\frac Q\lambda\right)\Psi
\]

is nonzero and satisfies $Q\Psi_\pm=\pm\lambda\Psi_\pm$. The same argument applies to each nonzero component. Coordinate reflections and quarter rotations carry the estimate (17) to the other three axial ends; a symmetry that changes the sign of $Q$ merely changes the real parameter $\lambda$.

Consequently every global $H$ eigenfunction at positive energy satisfies

\[
e^{a\max(|x|,|y|)^{3/2}}\Psi\in L^2,
\qquad a<\frac{2\sqrt2}{3}.
\tag{21}
\]

In terms of $r=\sqrt{x^2+y^2}$, a slightly weaker convenient statement is

\[
e^{b r^{3/2}}\Psi\in L^2,
\qquad b<\frac{2^{3/4}}3.
\tag{22}
\]

To see (21), partition the exterior according to which of $|x|,|y|$ is largest and use the corresponding half-plane estimate. Equation (22) follows from $r\le\sqrt2\max(|x|,|y|)$.

For a charge eigenfunction, zero current on all complete slices now gives absolutely convergent identities

\[
\langle x\sigma_3\rangle=0,
\qquad \langle y\sigma_1\rangle=0,
\qquad
\langle B\rangle=E\|\psi\|^2,
\quad B=-\Delta+x^2y^2.
\tag{23}
\]

The separate scalar kinetic and quartic form terms are finite: this follows from (15), (21), and a compact interior cutoff, or directly from the $H$ form identity once the linear fermionic moment is finite.

Let $e_{\rm ev}$ and $e_{\rm od}$ be the bottom energies of the scalar $B$ in its $y$-even and $y$-odd subspaces. These are positive discrete eigenvalues. Indeed, oscillator lower bounds give $B\ge(|x|+|y|)/\sqrt2$, while its form controls the full gradient; this implies compact form embedding, and positivity excludes a zero eigenfunction.

Project a nonzero charge eigenfunction to one nonzero $S$ sector. Its two components have opposite $y$ parity and equal norms by (9). Equation (23) proves the stronger necessary condition

\[
\boxed{\quad E\ge\frac{e_{\rm ev}+e_{\rm od}}2.\quad}
\tag{24}
\]

There is also a fully explicit lower bound. The elementary operator inequality

\[
B\ge\frac12\left(-\Delta+|x|+|y|\right)
\tag{25}
\]

follows by applying the one-dimensional oscillator bound to $\frac12(-\Delta)+x^2y^2$. The even and odd lowest eigenvalues of $-d^2/dt^2+|t|$ are respectively $\zeta'_1$ and $\zeta_1$, defined by the Airy roots in the result statement. Thus

\[
e_{\rm ev}\ge\zeta'_1,
\qquad e_{\rm od}\ge\frac{\zeta'_1+\zeta_1}{2},
\qquad
E\ge\frac{3\zeta'_1+\zeta_1}{4}.
\tag{26}
\]

The essential spectrum remains $[0,\infty)$ in both projective dihedral types, as already proved in [polynomial valley closure](polynomial-valley-closure.md). Equations (24)–(26) restrict its possible embedded point spectrum. They leave every sufficiently large positive energy eligible and do not settle its existence or absence.

As an additional consistency identity, cutoff virials, now justified by these moments, give $\|\partial_x\psi\|^2=\|\partial_y\psi\|^2=\|xy\psi\|^2=E\|\psi\|^2/3$. These equalities are compatible with positive energy; they do not improve (24) to absence.

## Exact nonradiating exterior solution

The preceding coercivity cannot be changed into a claim that an $L^2$ solution on one end must vanish. Here is a construction in the full polynomial operator, retaining its entire Hermite tail.

Use $S=+1$, the sector without the $+x$ instantaneous vacuum. Its fiber inequality $A_x\ge2x$ holds for arbitrary vectors in that sector, without imposing the charge equation. Let $H_{D,+}$ be the second-order Dirichlet realization of $H$ on $x>R$ in this sector. Equation (14), with $\varepsilon=1/2$, gives

\[
H_{D,+}\ge R-1\qquad(R\ge2).
\tag{27}
\]

Fix $E=\lambda^2>0$ and choose $R>\max(2,E+1)$. For any nonzero smooth rapidly decreasing transverse boundary datum $h$ with $S=+1$, choose a smooth compact-in-$x$ extension $\phi_0$ with $\phi_0(R,\cdot)=h$ and with $(H-E)\phi_0\in L^2$. Then

\[
\phi=\phi_0-(H_{D,+}-E)^{-1}(H-E)\phi_0
\tag{28}
\]

is a nonzero $L^2$ solution of $(H-E)\phi=0$ on $x>R$ with boundary trace $h$. The inverse is bounded by (27). The coercive Dirichlet form and the chosen extension give $Q\phi\in L^2$.

Now

\[
\psi_+=(Q+\lambda)\phi,
\qquad \psi_-=(Q-\lambda)\phi
\tag{29}
\]

solve $Q\psi_+=\lambda\psi_+$ and $Q\psi_-=-\lambda\psi_-$, respectively. At least one is nonzero since $\psi_+-\psi_-=2\lambda\phi$. Complex conjugation anticommutes with (1) and preserves $S$; if necessary it turns the nonzero solution into one with the prescribed sign of $\lambda$.

The resulting solution has no lower even coefficient, so its $+x$ vacuum component vanishes identically. It has an infinite Hermite expansion: any finite expansion would solve the exact $H$ equation and contradict the already established [finite-closure theorem](polynomial-valley-closure.md). Equation (17) gives its Airy decay. No approximation or oscillator truncation occurs in (28)–(29).

This is an exterior boundary-value construction. It is not an eigenfunction for a prescribed self-adjoint first-order boundary condition at $R$, and it is not a global eigenfunction on $\mathbb R^2$. The symmetry $S=+1$ does not remove all global scattering channels; for example, the $-x$ fast vacuum belongs to this sector. Matching the supplied boundary data through the core and to every other end is precisely the missing condition.

## BFSS boundary and next step

The useful transferable structure is explicit: derive a first-order continuity identity, identify the exact finite symmetry or Clifford decomposition respected by that charge, and prove that zero current removes the fast kernel strongly enough to yield a coercive estimate on actual solutions. This produces radial information that an arbitrary fast-gap estimate or finite Hermite truncation cannot supply.

For this toy the decisive special facts are the two-component current, the one-dimensional longitudinal coordinate, the exact $S=P_y\sigma_3$ parity rule, and the single vacuum source $v_2$ in (4). They are not established in an exact BFSS gauge-slice or cluster-face equation. In particular, a BFSS fast-vacuum slow Clifford fiber can itself support several eigenvalues of the longitudinal current matrix; zero total current need not remove the entire vacuum fiber. Shape derivatives and different cluster ends must also be included. No BFSS radial decay or positive-point-spectrum conclusion follows from (12) by analogy.

The [BFSS transverse localization estimate](transverse-eigenfunction-localization.md) supplies exponential suppression away from the commuting locus but does not give the longitudinal estimate proved here for the toy. The [radiation observability note](radiation-observability.md) already warns that closed-channel decay and zero radiation can coexist. Equations (28)–(29) strengthen that warning to an exact first-order polynomial operator on one end.

The next concrete toy question is therefore global: can the interior Cauchy data intersect the four exterior $L^2$ data spaces at an energy satisfying (24)? The Airy bounds and full recurrence give controlled necessary conditions on those spaces. They do not show that the intersection is zero. For BFSS, the immediate structural test is whether a charge and a symmetry decomposition produce an analogue of (12) on the full infinite fast fiber; without that, importing the toy's estimate would be unjustified.
