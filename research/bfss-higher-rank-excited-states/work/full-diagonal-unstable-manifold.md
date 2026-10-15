# Full diagonal unstable manifold

Date: 2026-10-16. Batch: 053. Status: all three transverse Floquet pairs of the diagonal periodic orbit in the exact four-coordinate family are hyperbolic, with explicit multipliers. Its nonlinear unstable manifold therefore contains actual anisotropic departing trajectories. An exact phase-space distance estimate excludes finite-time entry into a binary fast-vacuum phase bundle for every trajectory with nonzero $u$. No asymptotic channel connection is asserted. The unit [ENTRY](../ENTRY.md) was read in full for this batch.

The input is the exact constrained family in [anisotropic corridor and channel separation](anisotropic-corridor-channel.md). The two negative-stiffness modes recover the multiplier from the [diagonal gate](diagonal-hyperbolic-gate.md). The additional positive-stiffness mode is also parametrically unstable; the exact discriminant below proves this without freezing the time-dependent coefficient or using a numerical trajectory.

## Exact canonical mode

The physical scalar Hamiltonian has

$$
T=2\dot u^2+\dot v^2+\dot d^2+\dot e^2,
\qquad
V=u^4+2u^2v^2+2u^2(d^2+3e^2)+4v^2d^2.
\tag{1}
$$

On the diagonal $u=v=d=e=q$, its periodic orbit $\mathcal O_E$ obeys

$$
\ddot q=-6q^3,\qquad E=5\dot q^2+15q^4,
\qquad A=(E/15)^{1/4},\quad T_E=\frac{4K(1/2)}{\sqrt6 A}.
\tag{2}
$$

The coefficient matrix of the complete linearized coordinate equation is

$$
\delta\ddot z=-q(t)^2 C\delta z,
\qquad
C=\begin{pmatrix}
8&2&2&6\\
4&6&8&0\\
4&8&6&0\\
12&0&0&6
\end{pmatrix},\qquad z=(u,v,d,e).
\tag{3}
$$

Use the following exact linear coordinates:

$$
\begin{aligned}
u&=q+2a+2b+c,&v&=q+2a-4b-2c,\\
d&=q-3a+3b-2c,&e&=q-3a-3b+2c.
\end{aligned}
\tag{4}
$$

Their column vectors and squared masses are

$$
\begin{array}{c|c|c|c}
\text{coordinate}&\text{column vector}&\text{squared mass}&C\text{ eigenvalue}\\ \hline
q&(1,1,1,1)&10&18\\
a&(2,2,-3,-3)&60&-2\\
b&(2,-4,3,-3)&84&-2\\
c&(1,-2,-2,2)&28&12.
\end{array}
\tag{5}
$$

The mass metric is $M=\operatorname{diag}(4,2,2,2)$, and the columns in (5) are mutually $M$-orthogonal. In particular the exact kinetic energy is

$$
T=5\dot q^2+30\dot a^2+42\dot b^2+14\dot c^2.
$$

Take the canonical momenta induced by (4), and set $Y_1=\sqrt{60}a$, $Y_2=\sqrt{84}b$, $Y_3=\sqrt{28}c$, with their canonical momenta $\Pi_j=\dot Y_j$. The quadratic transverse Hamiltonian is exactly

$$
H_\perp(t)=\frac12\sum_{j=1}^3\Pi_j^2
+\frac{q(t)^2}{2}\left(-2Y_1^2-2Y_2^2+12Y_3^2\right).
\tag{6}
$$

The central two-coordinate corridor is precisely $b=c=\dot b=\dot c=0$. Thus $Y_1$ is its scalar transverse direction, whereas $Y_2$ and $Y_3$ are genuine departures from that corridor. They remain inside the exact constrained four-coordinate family.

## Exact discriminant

Consider the scalar equation

$$
\ddot Y=-\alpha q(t)^2Y.
\tag{7}
$$

The coefficient repeats after $L=T_E/2$. Choose time zero at $q=0$, $\dot q=\sqrt3A^2>0$. On the increasing quarter orbit put $\xi=q/A$. The energy equation transforms (7) into

$$
(1-\xi^4)Y_{\xi\xi}-2\xi^3Y_\xi
+\frac\alpha3\xi^2Y=0.
\tag{8}
$$

Define

$$
\sigma=\sqrt{1+4\alpha/3},\qquad
\mu=\frac{1+\sigma}{8},\qquad \nu=\frac{1-\sigma}{8}.
$$

Complex conjugate parameters are used when $1+4\alpha/3<0$. A real initial basis is

$$
U_0={}_2F_1(\mu,\nu;3/4;\xi^4),\qquad
U_1=\xi\,{}_2F_1(\mu+1/4,\nu+1/4;5/4;\xi^4).
$$

It has initial value-derivative data $(1,0)$ and $(0,1)$ at $\xi=0$. The connection matrix to the regular and square-root solutions at the turn is $C_\alpha=\left(\begin{smallmatrix}a_0&a_1\\b_0&b_1\end{smallmatrix}\right)$, with

$$
\begin{aligned}
a_0&=\frac{\Gamma(3/4)\Gamma(1/2)}{\Gamma(3/4-\mu)\Gamma(3/4-\nu)},&
b_0&=\frac{\Gamma(3/4)\Gamma(-1/2)}{\Gamma(\mu)\Gamma(\nu)},\\
a_1&=\frac{\Gamma(5/4)\Gamma(1/2)}{\Gamma(1-\mu)\Gamma(1-\nu)},&
b_1&=\frac{\Gamma(5/4)\Gamma(-1/2)}{\Gamma(\mu+1/4)\Gamma(\nu+1/4)}.
\end{aligned}
\tag{9}
$$

Crossing the turn reverses the square-root coefficient. At the next zero of $q$, conversion from the returning $\xi$ derivative to the time derivative introduces a second reversal. Therefore the half-period monodromy in $(Y,\dot Y/(\sqrt3 A))$ is

$$
M_\alpha=R C_\alpha^{-1}R C_\alpha,
\qquad R=\operatorname{diag}(1,-1),
\qquad \det M_\alpha=1.
\tag{10}
$$

Its two diagonal entries are equal. To evaluate them, use $\mu+\nu=1/4$ and the gamma reflection identity:

$$
\rho_\alpha:=\frac{a_1b_0}{a_0b_1}
=\frac{\sin(\pi\mu)\sin(\pi\nu)}
{\sin(\pi(\mu+1/4))\sin(\pi(\nu+1/4))}
=\frac{\cos(\pi\sigma/4)-1/\sqrt2}
{\cos(\pi\sigma/4)+1/\sqrt2}.
$$

Consequently the exact half-period discriminant is

$$
\boxed{
\frac12\operatorname{tr}M_\alpha
=m_\alpha=\frac{1+\rho_\alpha}{1-\rho_\alpha}
=\sqrt2\cos\!\left(\frac\pi4\sqrt{1+4\alpha/3}\right).
}
\tag{11}
$$

All denominators in (9)–(11) are regular at the two values $\alpha=-2,12$ needed here. The formula also extends through removable exceptional parameter values by continuity, but such an extension is unnecessary for the present hyperbolicity proof.

For $\alpha=-2$,

$$
m_{-2}=\sqrt2\cosh(\pi\sqrt{15}/12)>1,
\qquad
\Lambda_{-2}=(m_{-2}+\sqrt{m_{-2}^2-1})^2
=17.4018258913774\ldots.
\tag{12}
$$

For $\alpha=12$,

$$
m_{12}=\sqrt2\cos(\pi\sqrt{17}/4)<-1,
\qquad
\Lambda_{12}=(|m_{12}|+\sqrt{m_{12}^2-1})^2
=5.75158060164690\ldots.
\tag{13}
$$

The strict inequality in (13) is analytic: $4<\sqrt{17}<5$, so $\pi<\pi\sqrt{17}/4<5\pi/4$, where $\cos$ is strictly less than $-1/\sqrt2$. The decimal evaluations are only illustrations. The half-period multipliers for this mode are both negative; their full-period squares are positive and reciprocal. Positive instantaneous stiffness has therefore produced an actual parametric instability, not just a possible one.

The full-period transverse multipliers of $\mathcal O_E$ are

$$
\boxed{
\Lambda_{-2},\ \Lambda_{-2},\ \Lambda_{12},\
\Lambda_{-2}^{-1},\ \Lambda_{-2}^{-1},\ \Lambda_{12}^{-1}.
}
\tag{14}
$$

They are independent of $E$. Their physical-time exponents are $T_E^{-1}\log\Lambda_\alpha$, which scale as $E^{1/4}$. The longitudinal flow and energy directions are removed by restricting to a fixed-energy Poincaré section; they are not additional transverse neutral modes.

## Actual nonlinear departure

Take the fixed-energy section $q=0$, $P_q>0$, where $P_q=10\dot q$. Near the periodic orbit the energy equation solves for $P_q$ smoothly, leaving the six canonical coordinates $(Y_j,\Pi_j)$. The exact first-return map is smooth and has precisely the derivative spectrum (14). Its fixed point is hyperbolic.

The stable-manifold theorem therefore supplies actual three-dimensional local stable and unstable manifolds in this section. Flowing them gives four-dimensional stable and unstable manifolds in the seven-dimensional energy surface. The full-period multipliers are positive, so their local normal bundles are orientable. These are manifolds for the exact polynomial Hamiltonian (1), with its higher nonlinear terms retained.

The section unstable tangent space has one expanding direction from each of (6). Its projection onto the three position coordinates $Y_j$ is nonsingular: the matrices (10) have nonzero off-diagonal entries, and each expanding eigenvector has nonzero $Y_j$ component. Thus the local unstable manifold is a smooth graph over $(Y_1,Y_2,Y_3)$. Choosing a small point with $Y_2\ne0$ or $Y_3\ne0$ gives an exact trajectory asymptotic to $\mathcal O_E$ in backward time and outside the central corridor. One can choose such a point on a fixed small local exit section. This is an existence statement for genuine anisotropic departing trajectories, not a linear perturbation substituted into the nonlinear equation.

For comparison, the pure positive-stiffness plane $a=b=0$ in (4) is not itself invariant. Direct substitution gives

$$
V(q,0,0,c)=15q^4+168q^2c^2-36qc^3+105c^4,
\qquad
\left.\partial_aV\right|_{a=b=0}
=\left.\partial_bV\right|_{a=b=0}
=24c^2(7c-2q).
\tag{15}
$$

The exact unstable manifold includes the nonlinear corrections generated by these forces. The exact fixed plane $v=d$, $\dot v=\dot d$, equivalently $5a=7b$, $5\dot a=7\dot b$, is invariant by the exchange symmetry of (1); within it the diagonal orbit still has two unstable pairs, one of each multiplier in (12)–(13).

The central unstable curve is contained in the full three-dimensional unstable section manifold, but no claim is made that the previously prepared outgoing manifold of the breathing orbit reaches this diagonal orbit or its local unstable manifold.

## Finite binary phase gap

There is an exact channel obstruction valid throughout the four-coordinate family. Use the ambient matrix phase norm

$$
\|\mathsf Z\|^2=\sum_I\bigl(\operatorname{Tr}X_I^2+
\operatorname{Tr}P_I^2\bigr),\qquad P_I=\dot X_I.
$$

Thus the two principal components are $(X_1,X_2)=(uT_1,uT_2)$ and $(P_1,P_2)=(\dot uT_1,\dot uT_2)$. These are ambient momenta, not the coefficient momentum $p_u=4\dot u$.

A proposed binary fast-vacuum phase point lies in the block-diagonal color algebra associated with some rank-one orthogonal projector $P=|n\rangle\langle n|$, $\|n\|=1$. The orthogonal off-block part of a Hermitian matrix $A$ has squared trace norm

$$
\|PA(1-P)+(1-P)AP\|_{\rm HS}^2
=2\left(\langle n,A^2n\rangle-\langle n,An\rangle^2\right).
\tag{16}
$$

This is also the squared distance to that block-diagonal algebra. For the Cartesian generators $T_i$ of the input note, $T_1^2+T_2^2=\operatorname{diag}(1,1,2)$. Put $z=|n_3|^2$ and $t_i=\langle n,T_i n\rangle$. Then

$$
t_1^2+t_2^2
\le4|n_3|^2(|n_1|^2+|n_2|^2)=4z(1-z),
$$

and the sum of the two squared off-block norms is at least

$$
2[1+z-4z(1-z)]
=8(z-3/8)^2+7/8\ge7/8.
\tag{17}
$$

The constant for this generator pair is sharp: take $n=(i\sqrt{5/8},0,\sqrt{3/8})$. Other matrix components can only add to the full distance. Minimizing over all binary orientations and unrestricted child phase points therefore proves

$$
\boxed{
\operatorname{dist}(\mathsf Z,\mathcal V_{\rm bin})
\ge\sqrt{7/8}\,\sqrt{u^2+\dot u^2}.
}
\tag{18}
$$

This convention uses squared trace norm two for each $T_i$, as in the exact family. Compact spatial rotations preserve the sum in the phase norm and do not change the estimate. A common Cartan phase point also belongs to a binary block-diagonal color algebra, so (18) is a lower bound for distance to the three-body fast-vacuum phase set as well.

If $u$ and $\dot u$ vanish simultaneously at one finite time, uniqueness in the exact equations forces $u\equiv0$. Hence every other trajectory, including every trajectory asymptotic to the diagonal orbit, has a strictly positive lower bound in (18) on each compact time interval. It cannot enter an exact binary or Cartan fast-vacuum phase set in finite time. The bound may still tend to zero along an infinite-time sequence; equation (18) alone excludes no such limit.

## Global boundary

The [anisotropic valley action](anisotropic-valley-action.md) supplies a separate obstruction to ballistic channel ends for nonzero-$u$ trajectories in this same exact family. Accordingly the local unstable trajectories established here do not acquire a ballistic binary end merely because all three Floquet pairs are hyperbolic. No zero-speed escape, global return itinerary, or heteroclinic connection to the breathing orbit is determined by the present local manifold calculation.

The new symbolic calculation checked the mass Gram matrix, the exact linearized coefficient matrix, and the polynomial identities (15). A 40-digit evaluation checked the gamma expressions against (11) and illustrated (12)–(13). No numerical trajectory was integrated. All hyperbolicity and distance claims above have analytic proofs. The calculation is classical and makes no quantum-radiation, width, or point-spectrum inference.
