# Spectator exterior collar alignment

Date: 2026-10-20. Batch: 061. Status: a new finite residence estimate and a second-order restriction on the fully trapped set; new results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the [full perpendicular splitting](spectator-full-polarization-neighborhood.md), the new [compact saturation and smooth intrinsic bundle](spectator-general-polarization-geometry.md), the [separate perpendicular parity](spectator-hyperbolic-nonlinear-extension.md#exact-fixed-factor), and the [complete scalar normal symbol](weighted-quartic-core-operator.md). No coefficient certificate or previous computation is rerun.

## Result

Let \(K\) be one fixed compact symmetry-saturated occupied base from the [general polarization geometry](spectator-general-polarization-geometry.md#result), with its actual smooth global perpendicular stable and unstable projections. The same theorem applies to a fixed invariant torus. Energy, polarization, and eccentricity are fixed parameters; no uniform tubular radius across degenerating strata is asserted. Work in the accepted normalized time

$$
\tau=\sqrt\kappa\,r_0t,\qquad
r_0=\left(\frac{4\mathcal E}{3\kappa}\right)^{1/4}.
\tag{1}
$$

Write \(z_b=(b,b')\) for all sixty perpendicular first-order coordinates. Their reference splitting over \(K\) has dimensions \(18+24+18\). Denote its stable and unstable projections by \(\Pi^s_m,\Pi^u_m\), and choose a smooth tubular retraction \(\pi\) onto \(K\). The norms and distances below are fixed smooth norms in these normalized coordinates.

For every

$$
0<\beta<a_+=\frac{1201}{240000},
\tag{2}
$$

there are \(r_*>0\) and \(C_\beta<\infty\) with the following property. Suppose an actual trajectory \(x(\tau)\) of the complete scalar normal Hamiltonian satisfies

$$
\operatorname{dist}(x(\tau),K)\le r<r_*
\quad\text{for }-T_-\le\tau\le T_+.
\tag{3}
$$

Put \(d(\tau)=\operatorname{dist}(x(\tau),K)\). Then

$$
\begin{aligned}
\|\Pi^u_{\pi x(0)}z_b(0)\|
&\le C_\beta e^{-\beta T_+}|z_b(T_+)|
+C_\beta\int_0^{T_+}e^{-\beta v}d(v)|z_b(v)|\,dv,\\
\|\Pi^s_{\pi x(0)}z_b(0)\|
&\le C_\beta e^{-\beta T_-}|z_b(-T_-)|
+C_\beta\int_0^{T_-}e^{-\beta v}d(-v)|z_b(-v)|\,dv.
\end{aligned}
\tag{4}
$$

In particular, if \(R_b=\sup_{[-T_-,T_+]}|z_b|\), then

$$
\boxed{\quad
\|\Pi^u_{\pi x(0)}z_b(0)\|
\le C_\beta R_b(e^{-\beta T_+}+r),\qquad
\|\Pi^s_{\pi x(0)}z_b(0)\|
\le C_\beta R_b(e^{-\beta T_-}+r).
\quad}
\tag{5}
$$

The unclassified spin-three coordinates and every occupied deviation are allowed in (3). No estimate on their relative growth or their size relative to \(z_b\) is assumed.

Because \(z_b=0\) on \(K\), condition (3) gives \(R_b\le Cr\). Every complete trajectory trapped in this collar therefore satisfies

$$
\boxed{\qquad
\|\Pi^u_{\pi x(\tau)}z_b(\tau)\|
+\|\Pi^s_{\pi x(\tau)}z_b(\tau)\|
\le C_\beta r^2
\quad\text{for every }\tau\in\mathbb R.
\qquad}
\tag{6}
$$

Thus the thirty-six hyperbolic perpendicular components of the entire trapped set fit inside a slab of thickness \(O(r^2)\). Equation (6) does not assert that this slab is an invariant center manifold. There is no domination hypothesis over the spin-three block.

For example, \(\beta=1/200\) is admissible in normalized time. In the original time, each exponent in (4)–(5) is multiplied by \(\sqrt\kappa r_0\). At \(r=h^{1/4}\), the thickness in (6) is \(O(\sqrt h)\); this is a classical scale statement only.

## Homogeneous perpendicular equation

The full scalar potential is even in \(b\). Consequently

$$
\partial_b\mathcal V_4(s,c,a,b)
=\mathsf B(s,c,a,b)b,\qquad
\mathsf B=\int_0^1D_b^2\mathcal V_4(s,c,a,\lambda b)\,d\lambda,
\tag{7}
$$

where \(\mathsf B\) is smooth and symmetric. The kinetic form has no mixed \(b\)-momentum term. Thus along every actual full trajectory, its exact perpendicular coordinate satisfies a homogeneous linear equation

$$
z_b'=A_b(x(\tau))z_b.
\tag{8}
$$

Here “linear” concerns the equation for \(z_b\) after its coefficients are evaluated on the given trajectory; those coefficients can depend on \(b\). Equation (8) is not a claim that the full nonlinear flow is linear. Its generator is Hamiltonian for the fixed constant symplectic form of the normalized perpendicular variables.

On \(K\), \(A_b\) is exactly the accepted variational generator \(A_0\). Smoothness, compactness, and tangency of the full vector field \(X_p\) to \(K\) give

$$
\begin{aligned}
A_b(x)-A_0(\pi x)&=O(d(x)),\\
D\pi_xX_p(x)-X_p(\pi x)&=O(d(x)),
\end{aligned}
\tag{9}
$$

uniformly in a sufficiently small collar. Hence the forcing of a projected hyperbolic coordinate is \(O(d(x)|z_b|)\). It is not merely \(O(d(x))\). This extra factor is the reason for the second-order conclusion (6).

## Adapted metric and finite residence

Here is a direct construction which does not require a splitting for the complete normal cocycle. Choose \(\gamma\) strictly between \(\beta\) and \(a_+\). Let \(\Phi(\tau,m)\) be the accepted perpendicular cocycle. Choose a fixed \(T_0\) large enough that its stable and backward unstable bounds imply

$$
C_0^2e^{-2(a_+-\gamma)T_0}<1.
\tag{10}
$$

Define smooth positive metrics on the two reference bundles by

$$
\begin{aligned}
g_s(m)[v,v]&=\int_0^{T_0}e^{2\gamma t}|\Phi(t,m)v|^2\,dt,
&&v\in E^s_m,\\
g_u(m)[v,v]&=\int_0^{T_0}e^{2\gamma t}|\Phi(-t,m)v|^2\,dt,
&&v\in E^u_m.
\end{aligned}
\tag{11}
$$

They are uniformly equivalent to the original fiber norms. These are finite integrals, so smoothness follows directly from the smooth reference bundles and finite-time flow. Differentiation after shifting the base point along its exact flow gives

$$
\frac d{d\tau}g_s(\Phi(\tau)v,\Phi(\tau)v)\le-2\gamma g_s(\Phi(\tau)v,\Phi(\tau)v),
\qquad
\frac d{d\tau}g_u(\Phi(\tau)v,\Phi(\tau)v)\ge2\gamma g_u(\Phi(\tau)v,\Phi(\tau)v).
\tag{12}
$$

For the first inequality, the exact derivative is
\(e^{2\gamma T_0}|\Phi(T_0)v|^2-|v|^2-2\gamma g_s[v,v]\); the unstable formula has the reversed signs and uses \(\Phi(-T_0)\). Equation (10) proves both claims.

Set \(m(\tau)=\pi x(\tau)\), and project \(z_b\) onto the smooth moving reference bundles. Their invariance along \(K\), together with (9), implies that the projected equations differ from the exact reference equations by \(O(d(\tau)|z_b(\tau)|)\). Metric derivatives caused by the base-velocity discrepancy in (9) have the same bound. After decreasing \(r_*\), the corresponding metric norms \(u(\tau),s(\tau)\) satisfy

$$
u'\ge\beta u-Cd(\tau)|z_b(\tau)|,\qquad
s'\le-\beta s+Cd(\tau)|z_b(\tau)|.
\tag{13}
$$

These inequalities hold in the usual one-sided norm sense at zeros; equivalently, one can first regularize the squared norms and pass to the limit. Integrating the first inequality backward from \(T_+\), and the second forward from \(-T_-\), proves (4). Uniform metric equivalence and \(\int_0^\infty e^{-\beta v}\,dv=\beta^{-1}\) give (5).

For a trajectory with forward unstable amplitude

$$
U_0=\|\Pi^u_{\pi x(0)}z_b(0)\|>2C_\beta rR_b,
\tag{14}
$$

equation (5) forces the residence bound

$$
T_+\le\beta^{-1}\log\frac{2C_\beta R_b}{U_0}.
\tag{15}
$$

There is an identical backward bound using the stable amplitude. These are one-sided statements. A point close to a stable direction can remain in the collar for all forward time while leaving it in backward time.

This result differs from the [previous outgoing wedge](recurrent-torus-outgoing-collar.md). That theorem reaches a fixed outer collar from a small inner scale under a power-small spectator hypothesis. Equations (4)–(6) impose no such spectator hypothesis, but are conditional on residence in the complete \(r\)-collar. They do not send arbitrarily small initial unstable data to a fixed exterior collar.

## Exterior trapping obstruction

There is already an actual obstruction to whole-exterior classical nontrapping. The complete scalar normal Hamiltonian has a constant quadratic kinetic form and a homogeneous quartic potential:

$$
p(Y,P)=\tfrac12P^{\mathsf T}GP+\mathcal V_4(Y).
\tag{16}
$$

If \((Y(\tau),P(\tau))\) is a solution, then for every \(R>0\)

$$
Y_R(\tau)=RY(R\tau),\qquad
P_R(\tau)=R^2P(R\tau)
\tag{17}
$$

is another solution, with energy multiplied by \(R^4\). The occupied \(sa\) tori have equal positive factor energies and hence scalar energy zero. Their shear radius is uniformly bounded away from zero in the accepted near-circular family. Formula (17) therefore produces compact zero-energy trapped tori contained entirely in \(|Y|\ge cR\), for arbitrarily large \(R\). Their physical zero charge is preserved, since the quadratic moment map scales by \(R^3\).

Thus a classical claim that every zero-energy trajectory outside one fixed compact region escapes is false for this scalar normal symbol. Any exterior argument must retain or separately treat these trapped neighborhoods. This does not settle the quantum minimal-domain approximate-point question.

The same dilation also puts an actual trapped family in a comparable-width collar of the fixed \(K\). Let \(D_\lambda(Y,P)=(\lambda Y,\lambda^2P)\) and \(K_\lambda=D_\lambda K\), with \(\lambda\) close to one. The positive occupied shear energy \(H_s\) equals \(\mathcal E\) on \(K\) and \(\lambda^4\mathcal E\) on \(K_\lambda\). A uniform Lipschitz bound for \(H_s\) near compact \(K\), together with direct comparison of \(D_\lambda m\) and \(m\), gives

$$
c|\lambda-1|
\le\operatorname{dist}(z,K)
\le C|\lambda-1|
\qquad(z\in K_\lambda),
$$

for fixed \(c,C>0\). Taking \(\lambda-1\) proportional to \(r\) therefore places all of \(K_\lambda\) in \(r/B<\operatorname{dist}(\,\cdot\,,K)<Br\), for one fixed sufficiently large \(B\) and all sufficiently small \(r>0\). This does not claim that every arbitrarily thin annulus contains such a family. Each \(K_\lambda\) is compact, invariant, characteristic, and has zero physical charge. A \(C^1\) scalar observable defined near it is bounded on \(K_\lambda\), so its Hamilton derivative cannot be bounded below by a positive constant throughout that entire collar: an orbit in \(K_\lambda\) would make the observable grow without bound.

Local hyperbolicity also supplies no no-return theorem after a trajectory leaves the collar. An elementary comparison illustrates the missing information:

$$
H=\omega\cdot I+
\sum_{j=1}^{18}\left(\frac{p_j^2}{2}-\frac{\lambda_j^2q_j^2}{2}+\frac{q_j^4}{4}\right)
+\sum_{k=1}^{12}\frac{P_k^2+\Omega_k^2Q_k^2}{2}.
\tag{18}
$$

Along the torus \(I=q=p=Q=P=0\), the \((q,p,Q,P)\) block has eighteen hyperbolic pairs and twenty-four bounded center directions. Nevertheless, one saddle factor has the zero-energy homoclinic solution

$$
q_1(\tau)=\sqrt2\lambda_1\operatorname{sech}(\lambda_1\tau),
\qquad p_1=q_1',
\tag{19}
$$

with all other normal coordinates zero. It leaves every sufficiently small torus collar and returns to the torus in both time directions. Taking nonzero small center oscillations instead gives trajectories trapped inside small collars. This comparison is an obstruction to inferring global dynamics from the splitting data; it is not a claim that the actual BFSS normal symbol has the homoclinic orbit (19).

The new conclusion is therefore the explicit residence estimate and the second-order hyperbolic alignment of every fully trapped trajectory. Excluding centered trapping, controlling possible exterior returns, and connecting such control to the full Clifford operator on its inherited minimal domain remain separate tasks.
