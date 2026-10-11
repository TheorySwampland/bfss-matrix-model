# Regularity of the actual projected state

## Result

This note removes the need to assume first and second slow derivatives merely because a state has small energy. It proves an energy-form estimate for the first derivative and an operator-graph estimate for the second derivative of the actual vacuum amplitude. The latter requires the equation, or a bounded spectral support, rather than form energy alone.

The setting is the exact scalar chart of [channel-coercivity.md](channel-coercivity.md): a bounded slow region $\Omega$ inside one labeled chamber, Dirichlet boundary only in the slow variable, and the entire neutral fast fiber. Uniformly on its closure assume

$$
\min_{a<b}|\delta_{ab}|\ge\rho\ge1,
\qquad \max_{a<b}r_{ab}\le\kappa\rho.
\tag{1}
$$

Put $d=N^2-1$, $m=N(N-1)$, $n_s=9(N-1)$, and let $H_\Omega$ be the exact Friedrichs Hamiltonian. For its normalized fast vacuum $\chi(c)$, define the actual amplitude

$$
a(c)=J_0^*\psi(c)=\langle\chi(c),\psi(c)\rangle_f.
$$

Under the explicit separation condition (3) below, every form-domain state obeys

$$
\|\nabla_ca\|^2
\le8q_\Omega[\psi]
+\frac{8\mathcal L+864\kappa^2m}{\rho^2}\|\psi\|^2.
\tag{2}
$$

For every operator-domain state, an interior cutoff $\theta(c)$ with $\ell=\|\nabla_c\theta\|_\infty$ gives the genuine second-derivative bound (14). Its leading coefficient is $C\kappa N^2\rho$, with the additional collar and source factors displayed explicitly. No finite fast-excitation restriction is imposed.

## A decaying full-form defect

Define

$$
A_m=196+16m,\qquad B=m+\kappa+\log(2+\rho).
$$

A sufficient hypothesis is

$$
\rho^3\ge\max\left\{
4096n_s^2\kappa^2(1+4m\kappa),
8192A_m\kappa B,
576Nd\right\}.
\tag{3}
$$

Then the entire chart form, without a $P/Q$ restriction, satisfies

$$
\boxed{\quad
H_\Omega\ge\frac12K_s+\frac{3\rho}{32}Q-\frac{\mathcal L}{\rho^2},
\quad
\mathcal L=
6144A_m m\kappa^2B+768mNd+6m^2
+1536n_s^2m\kappa^3+1.
\quad}
\tag{4}
$$

Here $K_s=\|p_c\cdot\|^2/2$. In particular the loss is $\rho^{-2}$ times an explicit polynomial in rank and shape, with one logarithm. Its leading size is
$O(\kappa^2N^6+\kappa^3N^4+\kappa^2N^4\log(2+\rho))$.

Here is a proof retaining the complete fast space. Use the exact charge decomposition $D=E+D_s+G+C$ from [channel-remainder.md](channel-remainder.md), initially on the smooth chart core. Put

$$
R^2=64\kappa B/\rho.
$$

On $|z|\le2R$, direct Cauchy–Schwarz in the exact coefficient formulas gives

$$
\begin{aligned}
\|G\psi\|^2&\le
A_m\frac{(2R)^2}{\rho^2}\langle H_f\rangle
+\left[4m\kappa A_m\frac{(2R)^2}{\rho}
+\frac{128mNd+m^2}{\rho^2}\right]\|\psi\|^2,\\
\|C\psi\|^2&\le
2m\frac{(2R)^2}{\rho^2}\|p_c\psi\|^2.
\end{aligned}
\tag{5}
$$

For example the orbital part costs $2m(2R)^2\rho^{-2}\|p_z\psi\|^2$, the quadratic multiplier costs $(49/2)(2R)^2\|z\psi\|^2$, orbit spin costs $32mNd/\rho^2$, and density costs $m^2/(4\rho^2)$. Summing their squares and using $\|p_z\psi\|^2+\rho^2\|z\psi\|^2\le2\langle H_{\rm osc}\rangle$, $H_{\rm osc}\le H_f+4m\kappa\rho$, proves (5).

The anticommutator $\mathcal A=\{E,D_s\}$ is a linear oscillator multiplier/derivative and has $P\mathcal A P=0$. Its full-space bound is
$\|\mathcal A u\|\le8n_s\kappa\rho^{-1}\langle H_{\rm osc}\rangle_u^{1/2}$.
Split $u=Pu+Qu$. The fast gap controls the $Q$ diagonal, and Cauchy–Schwarz controls the cross term. The first condition in (3) yields

$$
|\langle\mathcal A\rangle|
\le\frac14\langle H_f\rangle
+\frac{2048n_s^2m\kappa^3}{\rho^2}\|u\|^2.
\tag{6}
$$

Apply $\|D\psi\|^2\ge\frac34\|(E+D_s)\psi\|^2-6\|G\psi\|^2-6\|C\psi\|^2$. Equations (3), (5), and (6) give, on the near tube,

$$
H_\Omega\ge\frac12K_s+\frac14H_f
-\frac{\mathcal L-1}{\rho^2}.
\tag{7}
$$

To remove the fast support condition, take a radial IMS partition with near factor one on $|z|\le R$ and zero on $|z|\ge2R$, and angle derivative at most $2/R$. The exact kinetic identity in the coercivity note gives an IMS multiplier $W$ supported in the annulus with

$$
0\le W\le M_R:=2\kappa^2/R^2\le\rho/32.
$$

The Gaussian covariance is at most $\kappa/(2\rho)$. Exponential Markov gives the vacuum tail

$$
T_R\le\exp[-\rho R^2/(2\kappa)+4m\log2]
\le(2+\rho)^{-32}.
$$

For any neutral fast vector $u$, splitting into $P$ and $Q$ gives
$W[u]\le2M_R\rho^{-1}H_f[u]+2M_RT_R\|u\|^2$.
Apply this to the near-localized vector $\chi_0\psi$; its first term is absorbed by (7), leaving at least $3H_f/16$. On the far factor $\chi_1\psi$, the exact positive kinetic squares, $V\ge\rho^2|z|^2/2$, $F(c)\ge-4m\kappa\rho$, and $\|F(z)\|\le24\sqrt{Nd}|z|$ give $H\ge K_s+\rho$, leaving at least $31\rho/32$ after its IMS term. Finally $2M_RT_R\le\rho^{-2}$. The radial partition has no slow derivative, so its two slow kinetic forms sum exactly to $K_s$.

To retain the global fast-complement norm, use $0\le\chi_0\le1$, $(1-\chi_0)^2\le\chi_1^2$, and the fast gap:

$$
\begin{aligned}
\|Q\psi\|^2
&\le2\|Q\chi_0\psi\|^2+2\|\chi_1\psi\|^2,\\
\frac3{16}\langle\chi_0\psi,H_f\chi_0\psi\rangle
+\frac{31\rho}{32}\|\chi_1\psi\|^2
&\ge\frac{3\rho}{32}\|Q\psi\|^2.
\end{aligned}
$$

This proves (4) with its positive $Q$ term. A global rank-independent coefficient of the full unbounded $H_f$ is not needed here.

Closure of (4) proves slow $H^1$ regularity for every form-domain vector. Product differentiation and the established vacuum bound $\sum_\mu\|\partial_\mu\chi\|^2\le432\kappa^2m/\rho^2$ then prove (2). For an actual forced state

$$
(H_\Omega-\varepsilon)\psi=f\in L^2,
$$

the right side of (2) uses the exact identity
$q_\Omega[\psi]=\varepsilon\|\psi\|^2+\operatorname{Re}\langle\psi,f\rangle$.
For a spectral-band state it instead uses its actual spectral energy bound. Thus $\|\nabla a\|=O(N^{-1/2})$ follows, for normalized states, when the energy and source work are $O(N^{-1})$ and $(\mathcal L+\kappa^2m)/\rho^2=O(N^{-1})$. This is a conclusion from the state equation, not a condition imposed on test amplitudes.

The same hypotheses control the full norm outside the undressed vacuum:

$$
\|Q\psi\|^2\le\frac{32}{3\rho}
\left(q_\Omega[\psi]+\frac{\mathcal L}{\rho^2}\|\psi\|^2\right)
=O\!\left(\frac1{N\rho}\right).
\tag{7a}
$$

For normalized states this also gives $\|a\|^2=1-O((N\rho)^{-1})$. It concerns the original vacuum projection of the actual chart state; no prescribed amplitude normalization is required.

## Second-order graph estimate

Let $\Psi$ be the ambient physical representative of $\psi$ before density flattening. The chart norm and ambient gauge-integrated norm agree. Put

$$
R_c^2=\frac{N-1}{2}\kappa^2\rho^2,
\quad C_F=24\sqrt{Nd},
\quad A=2C_F^2+8N,
\quad M=A R_c^2+\frac{2A^2}{\rho^4}.
\tag{8}
$$

The exact canonical quartic potential satisfies

$$
\Delta V=16N|x|^2,
\qquad |x|^2\le R_c^2+|z|^2,
\qquad V\ge\frac12\rho^2|z|^2.
\tag{9}
$$

The first identity follows by differentiating each bracket square and using $\sum_A\|[t_A,X]\|^2=2N\|X\|^2$. Expanding the scalar Schrödinger graph norm and using $H=-\Delta/2+V+F$ gives

$$
\boxed{\quad
\frac14\|\Delta\Psi\|^2+\frac12\|V\Psi\|^2
+\int V|\nabla\Psi|^2
\le2\|H_\Omega\psi\|^2+M\|\psi\|^2.
\quad}
\tag{10}
$$

Indeed the cross term in $\|(-\Delta/2+V)\Psi\|^2$ is
$\int V|\nabla\Psi|^2-\frac12\int(\Delta V)|\Psi|^2$.
Also $\|(-\Delta/2+V)\Psi\|^2\le2\|H\Psi\|^2+2C_F^2\int|x|^2|\Psi|^2$.
Use (9), then absorb $(2A/\rho^2)\langle V\rangle$ into $\|V\Psi\|^2/2+2A^2\|\Psi\|^2/\rho^4$.

No global $H^2$ premise is hidden in this argument. For an operator-domain vector, first test its weak equation against $V_L\Psi$, where $V_L$ is a smooth increasing concave bounded truncation of $V$. Then $\Delta V_L\le\Delta V$ and $VV_L\ge V_L^2$. The form domain already controls $\||x|\Psi\|$ on this bounded slow chart. The test gives a uniform bound for $\|V_L\Psi\|$, so $V\Psi\in L^2$; the equation then gives $\Delta\Psi\in L^2$. Passing the graph identity through the truncation, using Fatou for the positive weighted gradient, proves (10). Dirichlet traces eliminate the boundary term in this scalar graph calculation. A global Hessian estimate at a curved Dirichlet boundary is not being asserted.

Define

$$
\mathcal G=\left(2\|H_\Omega\psi\|^2+M\|\psi\|^2\right)^{1/2}.
$$

Notice the explicit polynomial size

$$
\sqrt M\le C\left(\kappa N^2\rho+N^3\rho^{-2}\right).
\tag{11}
$$

## Interior projection estimate

Let $0\le\theta\le1$ be a smooth slow cutoff with compact support inside $\Omega$, and put $\ell=\|\nabla_c\theta\|_\infty$. Its ambient gauge-invariant extension obeys

$$
|\nabla_x\theta|^2
\le\ell^2(1+4|z|^2/\rho^2).
$$

The local Bochner identity, followed by Cauchy–Schwarz, gives

$$
\|\theta\nabla_x^2\Psi\|
\le\|\theta\Delta\Psi\|
+2\||\nabla_x\theta|\nabla_x\Psi\|.
\tag{12}
$$

Equation (10), $\|\nabla\Psi\|^2\le\|\Psi\|\|\Delta\Psi\|$, and (9) control the last term. Thus it is bounded by
$C\ell[\sqrt{\mathcal G\|\psi\|}+\rho^{-2}\mathcal G]$.
Fast cutoffs can first be inserted and then removed using these integrable weighted-gradient bounds.

To transfer to flat slice derivatives, write $\psi=j^{1/2}\Psi|_{\rm slice}$. The density satisfies
$|\nabla\log j|\le\sqrt2m/\rho$ and
$\|\nabla^2\log j\|_{\rm HS}\le2m/\rho^2$.
Its product rule therefore costs at most
$CN^2\rho^{-1}\|\nabla_c\psi\|+CN^4\rho^{-2}\|\psi\|$.
Finally differentiating $a=\chi^*\psi$ adds at most
$CN\rho^{-1}\|\nabla_c\psi\|+CN^2\rho^{-2}\|\psi\|$,
using the vacuum derivative estimates already established in the remainder note. The physical first-gradient bound and a scalar Young inequality absorb these gradient factors into $C\mathcal G+CN^4\rho^{-2}\|\psi\|$. Consequently

$$
\boxed{\quad
\|\theta\nabla_c^2a\|
\le C\left[
(1+\ell/\rho^2)\mathcal G
+(\ell^2+N^4/\rho^2)\|\psi\|\right].
\quad}
\tag{13}
$$

All tensor derivative norms are Hilbert–Schmidt sums in orthonormal trace-metric slow coordinates. The constant $C$ is independent of rank, the fermion-module dimension, and the shell location.

For $(H_\Omega-\varepsilon)\psi=f\in L^2$, equations (11)–(13) give the explicit actual-state estimate

$$
\boxed{\quad
\begin{aligned}
\|\theta\nabla_c^2a\|\le C\bigl[&
(1+\ell/\rho^2)
\{\|f\|+(|\varepsilon|+\kappa N^2\rho+N^3/\rho^2)\|\psi\|\}\\
&+(\ell^2+N^4/\rho^2)\|\psi\|\bigr].
\end{aligned}
\quad}
\tag{14}
$$

For an energy-band state, replace $|\varepsilon|\|\psi\|+\|f\|$ by its operator norm $\|H_\Omega\psi\|$, bounded by the top of its spectral support times its norm. A finite form expectation without this operator control is insufficient for (14).

Equation (14) estimates derivatives on the region where $\theta=1$. If the amplitude actually used in a Schur test is $b=\theta a$, also retain
$2\ell\|\nabla a\|+\|\nabla^2\theta\|_\infty\|a\|$
from its product rule. These are collar costs, not part of the energy window.

## Source and consequence

For a cutoff of a global physical eigenvector, $\psi=U(\eta\Psi)$, the exact source is $f=U[H,\eta]\Psi$. If $\eta$ has compact physical support inside the chart, local ellipticity makes this an $L^2$ source, and

$$
\|f\|\le
\||\nabla\eta|\,|\nabla\Psi|\|
+\tfrac12\|\Delta\eta\,\Psi\|.
\tag{15}
$$

It must remain in (14). The first-derivative estimate needs only source work. For a real cutoff of an exact eigenstate, its sharper value is the IMS identity
$q[\eta\Psi]=\varepsilon\|\eta\Psi\|^2+\frac12\int|\nabla\eta|^2|\Psi|^2$.
A source known only in the form dual is enough for the corresponding form estimate but does not automatically supply the $L^2$ graph input in (14).

These results make the regularity assumptions in [schur-column.md](schur-column.md) testable on actual states. For $\kappa=O(N^k)$ and $\rho=N^p$, the decaying defect in (2) supplies energy-scale first derivatives when
$p>\max\{k+7/2,\,3k/2+5/2\}$,
provided energy and cutoff work are $O(N^{-1})$ and (3) holds. The second derivative has the genuine coarse bound $O(\kappa N^2\rho)$ for normalized states with controlled source and collar, rather than an assumed $O(N^{-1})$ bound.

Inserting this coarse bound into the established residual coefficient $R_2=O(\kappa N^5\rho^{-3/2})$ gives
$R_2\|\nabla^2a\|=O(\kappa^2N^7\rho^{-1/2})$.
With an actual closed-block gap of order $\rho$, its squared inverse contribution is $O(\kappa^4N^{14}\rho^{-2})$. Thus $p>2k+15/2$ makes this contribution $o(N^{-1})$, subject to the stated source and collar terms and to the other Schur coefficients. For $k=1$ this sufficient power is $p>9.5$. Applying a compact slow amplitude cutoff also requires the product costs after (14); these cannot be silently omitted.

Sharp energy-scale second derivatives have not been proved. Nor do these local results establish that a physical eigenstate places sufficient norm in the controlled charts or that its cutoff source is small. The progress is the replacement of derivative hypotheses by genuine state-dependent inequalities, with explicit rank, separation, source, and collar dependence.
