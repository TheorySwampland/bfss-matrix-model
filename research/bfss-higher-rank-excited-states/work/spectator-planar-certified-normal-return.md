# Spectator planar certified normal return

Date: 2026-10-22. Batch: 078. Status: a full normal canonical consequence of the new validated second-port itinerary, including its original constraint stratum and quantitative energy transfer. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the new [next-port certificate](spectator-planar-next-port-certificate.md), its archived [source](spectator-planar-next-port-078.cpp) and [output](spectator-planar-next-port-078.txt), the [finite canonical map](spectator-planar-finite-canonical-map.md), the [actual strong-exit connection](spectator-planar-strong-exit-gluing.md), and the accepted [constraint slice](spectator-planar-constraint-slice.md). This note performs no independent numerical integration, earlier certificate run, or review of those inputs.

The certified axial branch has two consecutive finite signed-profile ports. Its second crossing reverses the normal momentum and transfers about twenty-seven percent of the shear energy away from that factor. It nevertheless stays separated from the occupied normal-momentum tube. The itinerary extends to a full forty-four-pair canonical map, and finite nearby trajectories retain the original \(SO(5)\) constraint geometry.

## Certified datum

In the exact invariant sector, use

$$
s=x e_s,\qquad c=\sqrt\mu\,z e,\qquad a=b=0,
\qquad u=\dot x=p_x,\qquad v=\dot z,
\qquad p_c=-\frac{v}{\sqrt\mu}e.
\tag{1}
$$

The restricted Hamiltonian and equation are

$$
H=\frac12(u^2-v^2)+\frac\kappa4x^4
-\frac\beta2x^2z^2+\frac\alpha4z^4,
\qquad \alpha=3\mu^2,\quad\beta=18\mu^2,
$$

$$
\ddot x=-\kappa x^3+\beta xz^2,\qquad
\ddot z=\alpha z^3-\beta x^2z.
\tag{2}
$$

The certificate and its strong-unstable initial enclosure identify the actual zero-energy axial branch. It validates the first and second \(z=0\) events, checks the intermediate step enclosures for stray crossings, and proves that the second event is transverse. Its state boxes enclose the actual trajectory; the entire rectangular state boxes are not asserted to lie in \(H=0\).

The following intervals are outward coarsenings of the new output. They use its unscaled flight, whose initial condition has \(z=1\) and \(x=0.01\).

| Quantity | First port | Second port |
|---|---:|---:|
| \(x_j\) | \([14.4334087,14.4334113]\) | \([10.3004694,10.3005852]\) |
| \(p_{x,j}=u_j\) | \([56.4234892,56.4235774]\) | \([-98.6593462,-98.6562791]\) |
| \(v_j=\dot z_j\) | \([-137.6604179,-137.6603565]\) | \([117.5692052,117.5751669]\) |
| Signed \(p_{c,j}\) along \(e\) | \([203.64613,203.64623]\) | \([-173.93337,-173.92454]\) |
| \(H_{s,j}\) | \([9475.1857,9475.1963]\) | \([6911.3971,6911.7916]\) |

Here \(H_s=u^2/2+\kappa x^4/4\). In particular, both ports have \(x>0\); the second has \(\dot x<0\) and the opposite signed \(c\)-velocity. The first-to-second time is in \([0.11490239,0.11490248]\).

## Normalized canonical identity

At a zero-energy \(c\)-profile port with \(x>0\), define

$$
\eta=\frac{p_x}{x^2}.
$$

The incoming and outgoing normal roots specify separate branches of the same configuration section. On either branch the induced two-dimensional canonical form is \(dx\wedge dp_x\). Quartic homogeneity therefore writes the local first-to-second map as

$$
x_2=A(\eta_1)x_1,\qquad
\eta_2=f(\eta_1),\qquad A>0.
\tag{3}
$$

The zero-energy primitive from the finite-map note is

$$
\beta_0=\lambda-\frac13d(q\cdot p).
$$

On the invariant port it equals \(-x^3d\eta/3\). Its exact preservation gives

$$
\boxed{A^3f'=1.}
\tag{4}
$$

The prime in (4) is differentiation with respect to the first-port direction \(\eta_1\), at fixed \(\mu,\kappa\), on the local return branch. It is not differentiation with respect to the earlier unstable-tail parameter. An enclosure of \(A\) consequently determines this derivative without a separate variational integration.

For completeness, putting \(B=A^2f\), the unnormalized map is \((x,p)\mapsto(Ax,Bx^2)\), with \(\eta=p/x^2\). Its derivative is

$$
DP_{\mathrm{ax}}=
\begin{pmatrix}
A-2\eta A'&A'/x\\
2x(B-\eta B')&B'
\end{pmatrix},
\qquad
\det DP_{\mathrm{ax}}=AB'-2A'B=A^3f'=1.
\tag{5}
$$

The endpoint values do not separately determine \(A'\), so (4) is not an enclosure of every entry in (5).

The validated normalized output gives

| Quantity | Outward interval |
|---|---:|
| \(\eta_1\) | \([0.2708457,0.2708463]\) |
| \(\eta_2=f(\eta_1)\) | \([-0.9298742,-0.9298243]\) |
| \(A=x_2/x_1\) | \([0.7136545,0.7136627]\) |
| \(f'(\eta_1)=A^{-3}\) | \([2.75119,2.75129]\) |
| \(x_1(t_2-t_1)\) | \([1.6584331,1.6584347]\) |
| \(x_1^{-3}\int_{t_1}^{t_2}p\cdot\dot q\,dt\) | \([-0.2029428,-0.2029376]\) |

Thus the actual normalized direction changes sign and has a derivative strictly larger than one. This is a statement at the certified branch, not a global return map on all directions or a statement about subsequent iterations.

## Energy and normal momentum

At each port, \(z=0\) and \(H=0\), so

$$
H_{s,j}=\frac12p_{x,j}^2+\frac\kappa4x_j^4
=\frac12v_j^2=\frac\mu2|p_{c,j}|^2.
\tag{6}
$$

Consequently

$$
\frac{H_{s,2}}{H_{s,1}}
=A^4\frac{2f(\eta_1)^2+\kappa}{2\eta_1^2+\kappa},
\qquad
\frac{p_{c,2}}{p_{c,1}}
=-\sqrt{\frac{H_{s,2}}{H_{s,1}}}.
\tag{7}
$$

The sign in the second formula refers to components along the fixed profile \(e\); the validated crossings have \(v_1<0<v_2\). The new output gives the rigorous enclosures

$$
\boxed{
\frac{H_{s,2}}{H_{s,1}}\in[0.7294199,0.7294624],
\qquad
\frac{p_{c,2}}{p_{c,1}}\in[-0.8540961,-0.8540523].
}
\tag{8}
$$

This is a strict loss of shear-factor energy along this finite flight, accompanied by a reduction in the absolute normal momentum. It is not a loss of the conserved total energy. The exact transfer identity is

$$
\frac{dH_s}{dt}=\beta x p_x z^2,
\qquad
H_{s,2}-H_{s,1}
=\beta\int_{t_1}^{t_2}x p_x z^2\,dt
=\frac\mu2\bigl(|p_{c,2}|^2-|p_{c,1}|^2\bigr).
\tag{9}
$$

In the displayed unscaled boxes, \(H_{s,2}-H_{s,1}\) lies in \([-2563.7992,-2563.3941]\).

The decrease does not imply approach to an occupied tube. Relative to each port's own shear amplitude, (6) gives

$$
\frac{|p_{c,j}|}{x_j^2}
=\sqrt{\frac{\eta_j^2+\kappa/2}{\mu}}.
\tag{10}
$$

The certificate's parameter and direction intervals imply the conservative bounds

$$
0.97<\frac{p_{c,1}}{x_1^2}<0.99,
\qquad
1.63<\frac{|p_{c,2}|}{x_2^2}<1.65.
\tag{11}
$$

The normal momentum decreases in absolute size but increases relative to \(x^2\). The second port therefore remains uniformly separated from a shrinking occupied \((c,p_c)\) tube at its own scale. Since the occupied manifold has \(c=p_c=b=p_b=0\), the common configuration value \(c=0\) is not phase-space matching to it.

## Exact action and scaling

Let \(D=q\cdot p\). The quartic zero-energy identity is \(\dot D=6T\), whereas \(p\cdot\dot q=2T\). At either port, \(D=xp_x\). Thus

$$
W_{12}=\int_{t_1}^{t_2}p\cdot\dot q\,dt
=\frac{x_2p_{x,2}-x_1p_{x,1}}3
=\frac{x_1^3}{3}\bigl(A^3f-\eta_1\bigr).
\tag{12}
$$

The normalized negative action interval in the preceding table is an endpoint consequence of the actual finite branch. It does not require a type-I generating function to remain nonsingular along the whole trajectory.

Starting from the first-port normalization \(x_1=1\), a physical first-port amplitude \(R>0\) has

$$
(q,p)=\mathcal D_R(\bar q,\bar p):=(R\bar q,R^2\bar p),
\qquad
P_R=\mathcal D_RP_1\mathcal D_R^{-1},
$$

$$
t_2-t_1\in R^{-1}[1.6584331,1.6584347],
\qquad
W_{12}\in R^3[-0.2029428,-0.2029376].
\tag{13}
$$

The factor-energy ratio and signed normal-momentum ratio in (8) are unchanged. The full map and its inverse have bounds independent of \(R\) in the norm \(R^{-2}|\delta q|^2+R^{-4}|\delta p|^2\), by the compact-segment bounds of the finite-map note. The natural normalized semiclassical parameter is \(\hbar/R^3\). The full linear Clifford coefficient also obeys \(F(q_R(t))\,dt=F(q_1(\tau))\,d\tau\), \(\tau=Rt\), so its matrix transport has the same endpoint value after this time change.

## Full normal map

The validated invariant-sector solution is an exact full scalar solution. Along its finite first-to-second segment the full ninety-dimensional Jacobi matrix solves

$$
\dot M=
\begin{pmatrix}0&G\\-D^2V_4(q(t))&0\end{pmatrix}M,
\qquad M^{\mathsf T}\mathbb JM=\mathbb J.
\tag{14}
$$

At either endpoint take the signed section \(r=\langle e,c\rangle=0\). Its normal velocity is \(-\mu p_r\), which is nonzero with opposite signs at the two certified ports. At fixed energy, solving for the corresponding signed root \(p_r\) leaves the explicit forty-four canonical pairs

$$
(Y,\eta_{\mathrm{tan}})
=(s,c_\perp,a,b;\ p_s,p_{c,\perp},p_a,p_b).
\tag{15}
$$

The full hitting map preserves their symplectic form, and at zero energy preserves \(\lambda-dD/3\) exactly. Its derivative is obtained from (14) by the endpoint flow projection. The finite segment and nonzero endpoint velocities therefore give a smooth local symplectic map with bounded inverse on an open full section neighborhood.

The axial port itself is a two-dimensional invariant symplectic submanifold of this eighty-eight-dimensional section. The derivative preserves both its one canonical pair and its eighty-six-dimensional symplectic orthogonal complement. All other forty-three pairs remain in the transport. The two-coordinate validation establishes the actual finite base orbit; it does not numerically enclose every entry of the eighty-six-dimensional normal derivative. The latter exists exactly and has the analytic compact-tube bounds described in the finite-map note.

For an equivariant common section one can instead use the specified late event \(\langle c,p_c\rangle=0\). At each base port its derivative is \(-\mu|p_c|^2<0\). This section preserves full orientation variables and moment strata; a short local flow gives the coordinates (15). The chosen endpoint branch excludes the earlier zeros at radial turning points. Nearby full points on either section need not have all seven components of \(c\) zero.

## Original constraint stratum

The exact axial limit has \(B=\Pi=0\) in the perpendicular \(6\times5\) position and momentum matrices. Its spatial stabilizer is \(SO(6)\), and \(dJ_6=0\) there. The actual connected tail and its original rank-one perturbation instead have, at every finite nonzero perturbation parameter,

$$
B=n\beta^{\mathsf T},\qquad
\Pi=n\pi^{\mathsf T},\qquad
(\beta,\pi)\ne(0,0),
\tag{16}
$$

with spatial stabilizer \(SO(5)\) and \(\operatorname{rank}dJ_6=5\). The common spatial phase cannot reach \(B=\Pi=0\) at finite time: that set is invariant, and the full flow is uniquely invertible. Equivariance likewise preserves the point stabilizer and the rank of the full constraint differential along the finite itinerary.

Thus the original rank-one family retains the accepted seventy-two-dimensional linear symplectic slice after the linearized energy and moment constraints and their characteristic directions are removed. Its residual \(SO(5)\) moment condition is still quadratic. In the accepted local slice coordinates it is

$$
K N^{\mathsf T}-N K^{\mathsf T}=0,
\qquad N,K\in\mathbb R^{5\times4}.
\tag{17}
$$

There is also an exact finite linear transport statement for (17). The full Jacobi map along the original \(SO(5)\)-fixed orbit is equivariant and symplectic. It induces an equivariant symplectic map between the linear constraint slices. For every stabilizer generator \(\xi\), the quadratic slice moment has the intrinsic form

$$
\mu_5^\xi(w)=\frac12\omega(\xi w,w).
$$

If \(M_{\mathrm{sl}}\) denotes that induced map, equivariance and symplecticity give

$$
\mu_5^\xi(M_{\mathrm{sl}}w)=\mu_5^\xi(w).
\tag{18}
$$

The finite normal transport therefore preserves the actual residual quadratic condition, not only its zero differential at the rank-one point. Continuous metaplectic transport in compatible equivariant frames preserves stabilizer covariance as well. The full Clifford coefficient along the fixed orbit commutes with the inherited stabilizer representation, so its matrix transport is compatible with the same covariance.

As the normalized perturbation tends to the axial limit, the stabilizer enlarges from \(SO(5)\) to \(SO(6)\). The unreduced full map remains smooth in the normalized tube; slice charts that divide by the nonzero perpendicular phase need not be uniform in that limit. Equation (17) must not be discarded by replacing the original orbit with the symmetric limit. The scalar invariant plane likewise does not define a reducing quantum subspace.

## Actual nearby itinerary

The strong-exit connection supplies actual constrained perturbations of the attached tail whose normalized first-port data approach the axial data. The new certified second crossing is finite and transverse. The full local map just constructed therefore carries all sufficiently close such first-port data to a second port, with the same order of normalized error by its bounded derivative. If the first-port error is \(O(\varepsilon^\nu)\), the second-port error is \(O(\varepsilon^\nu)\); the original \(SO(5)\) orbit type and constraints remain intact for every finite \(\varepsilon>0\).

The strict energy reduction and nonzero normalized normal-momentum gap persist on a sufficiently small full constrained neighborhood. This gives a first actual full normal itinerary through two finite ports, with a canonical transfer relation, exact action, and quantified factor-energy transfer. It does not establish a third crossing, repeated return, occupied-tube reinjection, a quantum Fourier integral error estimate, or a domain statement for the full operator.
