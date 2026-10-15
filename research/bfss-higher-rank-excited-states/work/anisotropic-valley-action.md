# Anisotropic valley action

Date: 2026-10-16. Batch: 053. Status: exact action identity and an obstruction to asymptotic escape in the actual four-coordinate constrained family. The unit [ENTRY](../ENTRY.md) was read in full. No bounded-child assumption, prescribed asymptotic speed, or quantum reduction to four coordinates enters the main estimate.

The [anisotropic corridor](anisotropic-corridor-channel.md) contains a physical transverse coupling from the returning central branch toward binary geometry. This note follows that coupling beyond a fixed flight. It proves that a nonzero transverse oscillator cannot approach any end whose inverse cubic radial scale is time integrable. In particular, a nonlinear departure within this family cannot lead to a ballistic binary end. Slow ends outside this integrability condition and repeated excursions through the central region are not decided.

## Exact action

Retain the exact full-matrix ansatz

$$
X_1=uT_1,\quad X_2=uT_2,\quad X_3=vT_3,
\quad X_4=dD,\quad X_5=eE,
\tag{1}
$$

with the trace normalization and profiles of the preceding note. Gauss and every ordinary angular momentum vanish identically. Its equations and conserved energy are

$$
\begin{aligned}
\ddot u&=-u(u^2+v^2+d^2+3e^2),\\
\ddot v&=-2u^2v-4d^2v,\\
\ddot d&=-2u^2d-4v^2d,\\
\ddot e&=-6u^2e,
\end{aligned}
\qquad
\begin{aligned}
\mathcal E={}&2\dot u^2+\dot v^2+\dot d^2+\dot e^2\\
&+u^4+2u^2(v^2+d^2+3e^2)+4v^2d^2.
\end{aligned}
\tag{2}
$$

Every finite-energy solution is complete: all velocities and $u$ are bounded, and the remaining coordinates grow at most linearly on finite time intervals. Define

$$
R=(3e^2+v^2+d^2)^{1/2},\qquad
A=\dot u^2+R^2u^2+\frac12u^4,
\qquad I=\frac A R
\tag{3}
$$

where $R>0$. The energy decomposes exactly as

$$
\mathcal E=2A+
\underbrace{\dot v^2+\dot d^2+4v^2d^2}_{H_{\rm child}}
+\dot e^2.
\tag{4}
$$

Thus $A\le\mathcal E/2$. If $u$ is not identically zero, then $A>0$ at every time: $A=0$ would give $u=\dot u=0$, and uniqueness in (2) would put the entire trajectory in that invariant subfamily.

The frequency in the $u$ equation is the complete $R$, including both child coordinates. Consequently

$$
\dot A=2R\dot R\,u^2,
\qquad
\dot I=\frac{\dot R}{R^2}
\left(R^2u^2-\dot u^2-\frac12u^4\right).
\tag{5}
$$

Introduce the corrected action

$$
\boxed{\quad
K=\frac A R+\frac{\dot R}{R^2}u\dot u.
\quad}
\tag{6}
$$

Differentiating $u\dot u$ and using its actual equation gives the exact identity

$$
\boxed{\quad
\dot K=
\left(\frac{\ddot R}{R^2}-\frac{2\dot R^2}{R^3}\right)u\dot u
-\frac32\frac{\dot R}{R^2}u^4.
\quad}
\tag{7}
$$

The leading oscillatory derivative of $I$ has canceled. Neither monotonicity of $R$ nor separation into a prescribed external orbit and a bounded child was used.

## Uniform distortion bound

The complete energy controls the radial derivatives. Cauchy--Schwarz gives

$$
\dot R^2\le 3\dot e^2+\dot v^2+\dot d^2
\le 3\mathcal E.
\tag{8}
$$

For $S=R^2$, the exact second derivative is

$$
\ddot S=
6\dot e^2+2\dot v^2+2\dot d^2
-36u^2e^2-4u^2(v^2+d^2)-16v^2d^2.
\tag{9}
$$

The positive and negative sums in (9) are each at most $6\mathcal E$, so $|\ddot S|\le6\mathcal E$. Since $\ddot R=(\ddot S-2\dot R^2)/(2R)$,

$$
|\ddot R|\le\frac{6\mathcal E}{R}.
\tag{10}
$$

Fix an interval on which

$$
R\ge R_*:=(3\mathcal E)^{1/4}>0.
\tag{11}
$$

The elementary energy inequalities

$$
|u\dot u|\le\frac I2,
\qquad
u^4\le\frac{\mathcal E I}{2R^3}
\tag{12}
$$

give

$$
\frac12 I\le K\le\frac32I.
\tag{13}
$$

Indeed the correction in (6) is at most $I|\dot R|/(2R^2)\le I/2$. For nonzero $u$, $K$ is therefore strictly positive. Equations (7)--(12) yield

$$
\begin{aligned}
|\dot K|
&\le I\left(
\frac{6\mathcal E}{R^3}
+\frac{3\sqrt3\mathcal E^{3/2}}{4R^5}
\right)\\
&\le\frac{27\mathcal E}{4R^3}I,
\end{aligned}
\qquad
\boxed{\quad
|\partial_t\log K|\le\frac{27\mathcal E}{2R^3}.
\quad}
\tag{14}
$$

In particular, for every such interval $[t_0,t]$,

$$
K(t_0)\exp\left(-\frac{27\mathcal E}{2}
\int_{t_0}^t\frac{ds}{R(s)^3}\right)
\le K(t)
\le
K(t_0)\exp\left(\frac{27\mathcal E}{2}
\int_{t_0}^t\frac{ds}{R(s)^3}\right).
\tag{15}
$$

Combining the lower bound with $K\le3\mathcal E/(4R)$ produces a quantitative bound for every excursion that stays in this region:

$$
\boxed{\quad
R(t)\le\frac{3\mathcal E}{4K(t_0)}
\exp\left(\frac{27\mathcal E}{2}
\int_{t_0}^t\frac{ds}{R(s)^3}\right).
\quad}
\tag{16}
$$

This estimate allows a varying child, arbitrary changes of sign of $\dot R$, and all nonlinear terms of the exact family.

## Consequence for an asymptotic end

Suppose $u$ is not identically zero and $R(t)\to\infty$. Then (11) holds eventually. Equation (16) implies the necessary condition

$$
\boxed{\qquad
\int^{\infty}\frac{dt}{R(t)^3}=\infty.
\qquad}
\tag{17}
$$

Otherwise $K$ would stay bounded below by a positive constant while energy forces $K\le3\mathcal E/(4R)\to0$. Thus, for example, there is no such trajectory with an eventual lower bound $R(t)\ge c(1+t)^\alpha$ for any $\alpha>1/3$. This includes ballistic growth and many zero-speed laws. It does not exclude all zero-speed ends: an inverse-cubic integral can diverge for a slowly growing radius.

With bounded child coordinates, the separate [bounded-child transfer identity](bounded-child-slow-escape.md) sharpens the necessary condition to $e'=O(e^{-3})$ and $e=O(t^{1/4})$. That note also constructs nonzero-$u$ trajectories approaching a finite-height periodic binary configuration without turning on their final outward leg. Thus neither the present large-radius estimate nor the bounded-child refinement supplies a general finite-turn theorem for this enlarged family.

For a $12|3$ end with bounded $v,d$ and $|e(t)|\sim c t$, $c>0$, one has $R(t)\sim\sqrt3c t$. Therefore every ballistic binary trajectory of this form in the exact family lies in

$$
u=\dot u=0.
\tag{18}
$$

This invariant subfamily has the genuinely decoupled equations

$$
\ddot e=0,\qquad
\ddot v=-4d^2v,\qquad
\ddot d=-4v^2d.
\tag{19}
$$

It contains actual binary motion when the child is bounded. The [full diagonal unstable manifold](full-diagonal-unstable-manifold.md) has three expanding directions in a fixed-energy section, including both genuine anisotropic directions. A trajectory on that manifold cannot be identically $u=0$, because its past approaches the nonzero diagonal orbit. Hence a nonlinear unstable departure inside this family has no ballistic binary end of the stated type. The same obstruction applies to any proposed end of that departure satisfying the integrability condition excluded by (17), even if the child coordinates are not bounded.

The statement does not assert that all trajectories are bounded. Repeated excursions may return below $R_*$, where the positive action chart (6) is not being used. Their successive entry actions are not bounded below uniformly by (15). Nor does the four-coordinate family exhaust all 45 scalar normal directions of the physical system. A trajectory leaving this invariant family can exchange energy and action with directions absent from (2).

## Scale needed to approach a vacuum tube

The result also supplies a precise necessary scale for a classical center to approach a binary vacuum tube while remaining in the large-$R$ chart. The harmonic part of the $u$ Hamiltonian is

$$
H_{u,2}=\frac{p_u^2}{8}+2R^2u^2,
\qquad p_u=4\dot u,
\qquad J_u=\frac{H_{u,2}}R
=\frac{2(\dot u^2+R^2u^2)}R.
\tag{20}
$$

Its frequency is $R$. A local oscillator vacuum at semiclassical parameter $h$ has $J_u=O(h)$, so its phase tube has $I=O(h)$ when $R$ is bounded away from zero. Here the quartic difference is controlled explicitly by

$$
0\le I-\frac{J_u}{2}=\frac{u^4}{2R}
\le\frac{J_u^2}{8R^3}.
\tag{21}
$$

For a fixed classical initial action $K(t_0)>0$, reaching $I(t)\le Ch$ therefore requires

$$
\int_{t_0}^t\frac{ds}{R(s)^3}
\ge\frac{2}{27\mathcal E}
\log\frac{2K(t_0)}{3Ch}.
\tag{22}
$$

If the whole intervening trajectory satisfies $R\ge R_*$, it in particular requires

$$
t-t_0\ge\frac{2R_*^3}{27\mathcal E}
\log\frac{2K(t_0)}{3Ch}.
\tag{23}
$$

These are necessary conditions for classical motion of the center. They are not estimates for a quantum transition amplitude. The four-coordinate scalar ansatz is not a quantum invariant subspace; a physical binary fast vacuum retains all fast bosons and its complete Clifford state, with the supersymmetric zero-point cancellation. The action inequality neither removes that cancellation nor estimates transfer through the omitted normal directions. It rules out the proposed fast asymptotic classical route and identifies the remaining slow or multi-excursion route that a source-specific quantum calculation would have to control.
