# Linear-graph choreography

Date: 2026-10-13. Status: an exact zero-angular-momentum reduction for the occupied-triangle model, a numerical collision-free figure-eight candidate with elliptic nontrivial planar multipliers, and an exact oscillator-band degeneracy along that candidate. The orbit calculation is a floating-point pilot, without an interval existence or stability certificate. It does not construct a BFSS quasimode or eigenvector. The analytic deductions await independent review.

## Physical model

In the regular SU(3) Cartan region write the three center positions as $c_a\in\mathbb R^9$, with $\sum_a c_a=0$. The physical fast fiber contains the neutral oriented triangle: one bosonic creation of charge $\alpha_{12}$, one of charge $\alpha_{23}$, and one of charge $\alpha_{31}$. Their total torus charge is zero. Its oscillator energy is

$$
W(c)=r_{12}+r_{23}+r_{31},\qquad r_{ab}=|c_a-c_b|.
\tag{1}
$$

This is the circulation-one sector of [Cartan fast cost](su3-cartan-fast-cost.md). It must not be discarded by imposing neutrality separately on each root. Its classical scalar graph Hamiltonian is

$$
\mathcal H_\triangle(c,p)=\frac12\sum_a|p_a|^2+W(c),
\qquad \sum_a p_a=0.
\tag{2}
$$

For the scaling $X_{\rm slow}=E c$, $X_{\rm fast}=E^{-1/2}t$, the slow semiclassical parameter is $h=E^{-3/2}$. The [actual occupation comparison](high-energy-occupation-comparison.md) treats a finite collection of oscillator levels, its Berry connection and its matrix couplings on compact regular color-gap regions. It supplies a local matrix model; it does not isolate (1) as a globally invariant scalar band.

A fixed finite ordinary Spin(9) label has total angular momentum of order one. With finitely many fast quanta the fast and fermion angular momenta are also of order one, so the leading slow classical angular moment map in this scaling is zero. This explains the zero-angular-momentum test below. It does not prove that a quantization of the triangle occurs in every prescribed fixed label. The growing opposite angular momenta in the child-channel tower are a different, compatible description near a pair channel.

The graph potential confines its own center coordinates: on the center-of-mass-free subspace $W(c)\ge c_0|c|$. This statement concerns (2), not the full BFSS Hamiltonian, which has lower oscillator branches and open channels.

## Zero-momentum reduction

Choose orthonormal Jacobi coordinates and collect their two spatial vectors as the columns of $Y\in\mathbb R^{9\times2}$. Let $P$ be their conjugate momentum matrix. At rank two, zero spatial angular momentum means

$$
YP^T-PY^T=0.
\tag{3}
$$

Projecting (3) against the orthogonal complement of the range of $Y$ shows that $P=YC$; substituting back shows $C=C^T$. Set $G=Y^TY>0$ and $P=2Y\Pi$, with $\Pi=\Pi^T$. The canonical one-form and kinetic energy become

$$
\operatorname{Tr}(P^T dY)=\operatorname{Tr}(\Pi\,dG),
\qquad \frac12\operatorname{Tr}(P^TP)=2\operatorname{Tr}(G\Pi^2).
\tag{4}
$$

The root vectors $\alpha_{ab}\in\mathbb R^2$ have squared length two in this normalization. Thus the zero-momentum shape Hamiltonian on the positive definite cone is

$$
\mathcal H_{\rm shape}(G,\Pi)
=2\operatorname{Tr}(G\Pi^2)
+\sum_{a<b}\sqrt{\alpha_{ab}^TG\alpha_{ab}}.
\tag{5}
$$

There is no stationary point there. The momentum equation first requires $G\Pi+\Pi G=0$, hence $\Pi=0$ because $G>0$. The remaining potential derivative is a positive definite sum of $\alpha_{ab}\alpha_{ab}^T/(2r_{ab})$ and cannot vanish. The same argument holds for any connected positive edge graph on the three centers. It excludes a static positive-energy shape equilibrium at zero momentum; it does not exclude a periodic shape orbit.

Spatial collinearity is the boundary of this Gram-coordinate chart, but need not be a color collision. The underlying center equations remain smooth whenever every $r_{ab}>0$. Calculations crossing collinearity must therefore use the center coordinates or compatible regular color-gap charts, rather than declare the Gram boundary a singularity of the Hamiltonian.

## Targeted numerical continuation

The [reproducible probe](linear-graph-choreography.py) continues one known orbit from the Newtonian force to the linear attractive force. The seed and its period are given in Figure 1 of Chenciner and Montgomery, [A remarkable periodic solution of the three-body problem in the case of equal masses](https://arxiv.org/abs/math/0011268), *Annals of Mathematics* **152** (2000), 881–901. That paper establishes the Newtonian zero-angular-momentum orbit; its existence theorem is not imported for the linear potential.

The continuation potential is $\sum r^\alpha/\alpha$, with $\sum\log r$ at $\alpha=0$, and with irrelevant additive constants suppressed. Its pair force is $-r^{\alpha-2}(c_a-c_b)$. At twenty-one equally spaced values $\alpha=-1,-0.9,\ldots,1$, the probe solves the cyclic return condition after one third of a period. The initial data are constrained exactly to

$$
\begin{aligned}
c_1&=(-1,0),&c_2&=(1,0),&c_3&=(0,0),\\
p_1&=(u,v),&p_2&=(u,v),&p_3&=(-2u,-2v).
\end{aligned}
\tag{6}
$$

They have zero total linear and angular momentum. There are three shooting parameters: $u$, $v$, and the third-period. The redundant twelve-component return residual is minimized with these three parameters. The [recorded result](linear-graph-choreography-result.json) retains every continuation step and its solver status.

The refined linear-potential endpoint is

$$
u=0.7552131860178269,\qquad
v=0.05898920827668946,\qquad
T=4.537563489839281.
\tag{7}
$$

Its energy is approximately $5.721480049084923$. The third-period residual is $2.79\times10^{-14}$ or smaller. Independent full-period variational integrations at relative tolerances $2\times10^{-11}$ and $2\times10^{-13}$ return within $3.58\times10^{-13}$ and $1.22\times10^{-13}$, respectively. The finer run has sampled energy drift below $1.96\times10^{-14}$ and angular-momentum error below $2.18\times10^{-15}$.

Among 6001 equally spaced samples the smallest pair separation is $0.0581455169911$. The energy speed bound $|d r_{ab}/dt|\le2\sqrt{2\mathcal H_\triangle}$ allows a mesh-to-curve loss of at most $0.002559$ at that mesh, if the numerical trajectory were exact. This provides a useful separation margin for the pilot, but no integration error enclosure or rigorous collision-free certificate has been supplied.

## Linearized return

The probe first removes center-of-mass position and momentum with an orthonormal Jacobi transformation. It integrates the exact Hessian of (1). For one pair, its position Hessian is

$$
\frac{I}{r}-\frac{dd^T}{r^3},\qquad d=c_a-c_b.
\tag{8}
$$

Imposing the linear angular-momentum constraint and quotienting the rotation tangent gives a six-dimensional planar symplectic quotient. Imposing the energy constraint and quotienting the flow tangent gives the four-dimensional transverse return map. Both quotients are formed on the initial phase-space slice, with their induced symplectic forms checked numerically. The autonomous unit pair in the six-dimensional map is therefore not used as a stability diagnostic.

The four nontrivial multipliers in the finer run are approximately

$$
-0.9874493420\ \pm\ 0.1579360534\,i,
\qquad
-0.0613369383\ \pm\ 0.9981171174\,i.
\tag{9}
$$

Both runs place these four multipliers on the unit circle to numerical precision. This is a candidate for elliptic transverse dynamics in the scalar model. It does not certify nonlinear stability, nonresonance to all orders, a nonzero twist, or the existence of an exact periodic orbit near the computed one.

No independent physical transverse degrees of freedom are omitted by considering the zero-momentum three-center shape in a plane: at a noncollinear configuration (3) places every momentum in the center plane, whose orientation is constant under the central force. The rank-two zero-momentum reduction has three shape coordinates in any ambient spatial dimension at least two. At collinearity the position-only Gram chart degenerates; the numerical phase-space quotient uses both positions and momenta and retains a nonzero rotation tangent. This observation concerns the center model only. All fast and Clifford degrees of freedom remain absent from its scalar variational equation.

## Exact band crossing

The scalar orbit cannot be lifted by simply invoking an isolated oscillator band. The same physical fast fiber contains the neutral pair with energy $2r_{ab}$. If the three centers are collinear and the remaining center lies between $a$ and $b$, then

$$
W=2r_{ab}.
\tag{10}
$$

Thus at each Euler collinearity of the candidate, the triangle meets a lower-occupation pair band while all pair distances remain positive. These are genuine degeneracies of the leading oscillator energy, not failures of the color-gap chart. Away from collinearity the triangle inequality gives $W>2r_{\max}$.

The contact is quadratic. With fixed endpoints $(-a,0),(b,0)$ and middle center $(0,z)$, where $a,b>0$, translation to the center of mass leaves distances unchanged, and

$$
W-2r_{\max}
=\sqrt{a^2+z^2}+\sqrt{b^2+z^2}-(a+b)
=\frac{z^2}{2}\left(\frac1a+\frac1b\right)+O(z^4).
\tag{11}
$$

At the initial data (6), $a=b=1$ and the relative transverse velocity of the middle center is $-3v\ne0$. The contact is therefore also quadratic in time. A uniform positive gap separating the scalar triangle from the pair is impossible on this orbit.

Nor does the degeneracy alone establish a nonzero transition. At exact collinearity choose the slice direction along the common center line. Every slow transverse diagonal component and the longitudinal fast component then vanish. The bosonic cubic cross term between $[c,Y]$ and $[Y,Y]$ is zero at that configuration. The full Clifford coupling, Berry connection, neighborhood dependence and degeneracy selection rules must be evaluated before asserting mixing or a width. This note makes no such assertion.

The resulting next problem is a matrix transport problem through the triangle/pair degeneracy, followed by its coupling to actual escape channels. The pilot supplies a concrete regular-color-gap trajectory on which to formulate that problem. It does not bypass the actual matching condition $\ker A_E\cap\ker T_E$ or decide unbounded positive point spectrum.

The subsequent [resonance classification](resonant-triangle-channel.md) shows that the double-short-pair band is always present at this contact, with two additional four-quantum bands at equal spacing. The [actual coupling derivative](triangle-pair-transition.md) and [controlled matrix ODE](quadratic-band-crossing-transport.md) now resolve its local selection rule and conditional conversion law. The passage from the full BFSS operator to that ODE, and then to actual radiation, remains open.
