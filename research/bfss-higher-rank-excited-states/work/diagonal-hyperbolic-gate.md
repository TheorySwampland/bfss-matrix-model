# Diagonal hyperbolic gate

Date: 2026-10-16. Batch: 050. Status: an exact diagonal periodic orbit, its explicit hyperbolic Floquet multiplier, and a concrete section test for a connection from the breathing outgoing manifold. No such connection is asserted. The unit [ENTRY](../ENTRY.md) was read in full for this batch. The calculation concerns the exact zero-principal-angular-momentum subsystem, with no trajectory integration.

The [breathing unstable section](breathing-unstable-section.md) places the actual outgoing germ outside the small-action regime of the [nested-return construction](mixed-polarization-nested-return.md). The [exact outgoing eikonal](exact-periodic-outgoing-eikonal.md) now supplies a smooth local outgoing manifold. The calculation here identifies a different exact target for its finite global continuation.

## Exact periodic orbit

Start from

$$
H=\frac{p_x^2}{12}+\frac{p_d^2}{8}+3x^4+12x^2d^2,
\qquad E>0.
\tag{1}
$$

The mass-orthogonal canonical change is

$$
x=q+2y,\qquad d=q-3y,\qquad
P_q=p_x+p_d,\qquad P_y=2p_x-3p_d.
$$

Direct substitution gives the exact Hamiltonian

$$
H=\frac{P_q^2}{20}+\frac{P_y^2}{120}
+15q^4-60q^2y^2+240qy^3+480y^4.
\tag{2}
$$

Thus $y=P_y=0$, equivalently $x=d$ and $p_x:p_d=3:2$, is invariant. Its positive-energy orbit $\mathcal O_E$ satisfies

$$
\ddot q=-6q^3,\qquad
5\dot q^2+15q^4=E.
\tag{3}
$$

Put $A=(E/15)^{1/4}$ and let $K=K(1/2)$ denote the complete elliptic integral of the first kind. With time zero at $q=0$, $\dot q>0$,

$$
q(t)=A\operatorname{cn}(\sqrt6 A t-K\mid1/2),
\qquad T_E=\frac{4K}{\sqrt6 A}.
\tag{4}
$$

The exact reflection $(d,p_d)\mapsto(-d,-p_d)$ supplies the second diagonal orbit $x=-d$.

## Exact transverse multiplier

The transverse variational equation on (3) is

$$
\ddot Y=2q(t)^2Y.
\tag{5}
$$

The coefficient has period $L=T_E/2$ and is nonnegative and nonzero. Its half-period monodromy has positive off-diagonal entries and equal diagonal entries. In particular it is hyperbolic. The following exact calculation supplies its multiplier rather than relying only on the sign of the coefficient.

On the increasing quarter orbit, set $\xi=q/A$. Equation (5) becomes

$$
(1-\xi^4)Y_{\xi\xi}-2\xi^3Y_\xi-\frac23\xi^2Y=0.
\tag{6}
$$

Define

$$
\alpha=\frac18+i\frac{\sqrt{15}}{24}.
$$

A real basis with value and derivative data $(1,0)$ and $(0,1)$ at $\xi=0$ is

$$
\begin{aligned}
U_0(\xi)&={}_2F_1(\alpha,\bar\alpha;3/4;\xi^4),\\
U_1(\xi)&=\xi\,{}_2F_1(\alpha+1/4,\bar\alpha+1/4;5/4;\xi^4).
\end{aligned}
$$

At the turn $\xi=1$, use a regular solution and a solution proportional to $\sqrt{1-\xi^4}$. The connection matrix from the coefficients of $(U_0,U_1)$ to these two turn coefficients is

$$
C=\begin{pmatrix}a_0&a_1\\b_0&b_1\end{pmatrix},
\qquad
\begin{aligned}
a_0&=\frac{\Gamma(3/4)\Gamma(1/2)}{|\Gamma(3/4-\alpha)|^2},&
b_0&=\frac{\Gamma(3/4)\Gamma(-1/2)}{|\Gamma(\alpha)|^2},\\
a_1&=\frac{\Gamma(5/4)\Gamma(1/2)}{|\Gamma(1-\alpha)|^2},&
b_1&=\frac{\Gamma(5/4)\Gamma(-1/2)}{|\Gamma(\alpha+1/4)|^2}.
\end{aligned}
\tag{7}
$$

All four quantities are real, with $a_j>0$ and $b_j<0$. Passing through the turn reverses the square-root coefficient. At the returning zero of $q$, the derivative with respect to $\xi$ has the opposite sign to the physical time derivative. Consequently, in the variables $(Y,\dot Y/(\sqrt3 A))$, the half-period matrix is

$$
M=R C^{-1}R C,
\qquad R=\operatorname{diag}(1,-1),
\qquad
M_{11}=M_{22}=\frac{a_0b_1+a_1b_0}{a_0b_1-a_1b_0}.
\tag{8}
$$

These two reflections are both needed. Their product has determinant one. The gamma reflection identity gives

$$
\rho:=\frac{a_1b_0}{a_0b_1}
=\frac{|\sin(\pi\alpha)|^2}{|\sin(\pi(\alpha+1/4))|^2}
=\frac{\cosh(\pi\sqrt{15}/12)-1/\sqrt2}
{\cosh(\pi\sqrt{15}/12)+1/\sqrt2}.
$$

It follows that

$$
\boxed{
m:=M_{11}=\sqrt2\cosh\!\left(\frac{\pi\sqrt{15}}{12}\right)>1,
\qquad
\Lambda=(m+\sqrt{m^2-1})^2
=17.4018258913774\ldots.
}
\tag{9}
$$

The transverse multipliers of the full periodic orbit are $\Lambda$ and $\Lambda^{-1}$. The square in (9) occurs because $q^2$ repeats after half the physical orbit period. Both multipliers are positive and independent of $E$. The corresponding physical-time exponent is $\log\Lambda/T_E$, hence scales as $E^{1/4}$.

There is also an elementary independent lower bound. The positive Volterra equations for the fundamental solutions of (5), together with the reflection symmetry of $q^2$ on $[0,L]$, give

$$
m>1+\frac L2\int_0^L2q(t)^2\,dt=1+\frac\pi3.
\tag{10}
$$

For the last equality, write $I_j=\int_0^1 s^j(1-s^4)^{-1/2}\,ds$. The energy equation gives $L\int_0^L2q^2dt=(8/3)I_0I_2$, while the beta integrals give $I_0I_2=\pi/4$. Thus (10) alone implies $\Lambda>14.6960$. The exact expression in (9) has the required sign and exceeds this bound.

## Stable section and connection test

Use the actual fixed-energy section

$$
\Sigma_E=\{q=0,\ P_q>0,\ H=E\},
\qquad
P_q=\sqrt{20(E-P_y^2/120-480y^4)}.
\tag{11}
$$

Its coordinates $(y,P_y)$ have symplectic form $dy\wedge dP_y$. The full-return map near $(0,0)$ is smooth and has the two multipliers (9). Therefore $\mathcal O_E$ has smooth local stable and unstable cylinders in the three-dimensional energy surface. Their section curves are graphs

$$
P_y=\sigma_E(y)=-\kappa_E y+O(y^2),
\qquad
P_y=\upsilon_E(y)=\kappa_E y+O(y^2),
$$

where

$$
\kappa_E=60\sqrt3 A\sqrt{\frac{M_{21}}{M_{12}}}>0.
\tag{12}
$$

Here $M$ is completely specified by (7)–(8); numerically $\kappa_E/A=51.4732945345\ldots$. The positive Floquet multipliers make the two local branches of each cylinder orientable and preserved by the full return. Each stable cylinder locally separates two sides of the section. This local separation does not make it a proved global confinement boundary.

Let $\gamma(s)$ be a continuous arc in a finite global image of the **actual** breathing outgoing manifold, intersected with (11). Suppose the arc stays in the local stable-graph box. Define

$$
G(s)=P_y(\gamma(s))-\sigma_E(y(\gamma(s))).
\tag{13}
$$

If $G$ has strictly opposite signs at the arc endpoints, continuity gives a trajectory asymptotic to the breathing orbit in backward time and to $\mathcal O_E$ in forward time. If also $G'(s_*)\ne0$ at a zero, the intersection is transverse within the section. In physical coordinates, the section and residual are explicitly

$$
3x+2d=0,\qquad p_x+p_d>0,
\qquad
G=2p_x-3p_d-\sigma_E((x-d)/5).
\tag{14}
$$

Thus a focused continuation has an exact target and a scalar sign test. A leading tangent line $-\kappa_E y$ is not a substitute for the full stable graph in a claimed intersection proof. It can be used with a quantified graph remainder, or the stable graph can be propagated backward from a validated local neighborhood. Likewise, the input arc must lie on the true breathing outgoing manifold or have a controlled enclosure around it.

A transverse crossing also has a measurable local consequence: nearby trajectories that enter the stable neighborhood and later leave it spend

$$
t_{\mathrm{near}}=\frac{T_E}{\log\Lambda}\log\frac1{|G|}+O(1)
\tag{15}
$$

near the diagonal orbit, with $E$ and the local entry and exit sections fixed. To see this, straighten the local stable and unstable curves. During the stay, the expanding coordinate multiplies by $\Lambda[1+O(|s|+|u|)]$ each return. The sum of $|s|+|u|$ over the stay is bounded by the geometric entry and exit tails, giving the logarithmic return count with an $O(1)$ error. The return-time correction has the same bounded sum. This consequence is conditional on reaching that neighborhood; it is not evidence that the breathing manifold does so.

## Scope

The exact diagonal orbit is a hyperbolic target in the intermediate region between the breathing germ and the large-valley asymptotic. Its multiplier and section test are new information about that region. The calculation proves neither an intersection nor its absence, and it does not connect the breathing outgoing manifold to the selected unbounded-return set. A trajectory satisfying the connection test would instead approach a bounded periodic orbit in forward time.

The calculation uses (1). An additional nonzero angular-momentum term changes the reduced Hamiltonian and must be retained in its own analysis. No conclusion about quantum scattering, a real-axis width, or positive point spectrum follows here.

The only new numerical calculation evaluated the explicit gamma expressions in (7)–(9) and the slope (12) with 30–40-digit arithmetic; it did not integrate a classical trajectory. The analytic formulas and positivity argument are the proofs.
