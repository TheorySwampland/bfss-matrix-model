# Zero-angular-momentum crossing geometry

Date: 2026-10-14. Status: exact finite-dimensional phase-space geometry and an operator estimate for fixed ordinary Spin(9) type in a fixed finite band. The conclusions concern principal three-center trajectories, not a full quantum transition or radiation theorem. The unit [ENTRY](../ENTRY.md) was read in full.

## Result

For two orthonormal Jacobi vectors $q,y\in\mathbb R^9$ and their conjugate momenta $p,v$, the condition

\[
J=q\wedge p+y\wedge v=0
\]

forces all four vectors to span a space of dimension at most two. Every collision-free trajectory of a smooth rotation-invariant scalar principal Hamiltonian therefore lies in one fixed spatial plane, or in one fixed line. This holds through a collinear contact with three distinct centers. A genuinely planar zero-$J$ trajectory crosses the collinear set with nonzero first bend derivative; a trajectory tangent to that set is instead a line trajectory throughout its connected regular existence interval.

In a parallel transported frame of the endpoint axis's normal space, the geometric bend consequently has only one fixed direction, up to sign. One principal trajectory cannot freely sample two or three independent physical bend directions. The different bends in [moving bend channel algebra](moving-bend-channel-algebra.md) remain an operator family; their common-kernel result is not automatically realized by following one principal trajectory.

For fixed ordinary Spin(9) type and fixed retained occupation, with $h=L^{-3/2}$, the slow angular-momentum operator satisfies $\|hL_{\rm slow}f_h\|=O(h)$ locally on a compact regular base. Semiclassical measures are therefore supported on $J_{\rm slow}=0$. This justifies applying the geometric result to their scalar principal trajectories. It does not imply that a quantum state is supported in one plane, or that its transverse fluctuations vanish.

## Phase-space classification

The wedge denotes the full antisymmetric tensor, not a selected Cartan component or a three-dimensional angular-momentum vector. There are three cases.

**Independent positions.** Suppose $q,y$ are linearly independent and put $P=\operatorname{span}(q,y)$. For every $n\perp P$, contraction of $J=0$ with $n$ gives

\[
(p\cdot n)q+(v\cdot n)y=0.
\]

Independence implies $p\cdot n=v\cdot n=0$, so $p,v\in P$. Write

\[
p=aq+by,\qquad v=cq+dy.
\]

The remaining wedge equation is $(b-c)q\wedge y=0$. Thus the exact classification is

\[
\boxed{p=aq+by,\qquad v=bq+dy.}
\]

The coefficient matrix is symmetric. Zero total angular momentum does not require either Jacobi angular tensor to vanish separately.

**Collinear nonzero positions.** Write $q=\alpha e$, $y=\beta e$, with $|e|=1$ and $(\alpha,\beta)\ne(0,0)$. Then

\[
\alpha p_\perp+\beta v_\perp=0,
\]

where perpendicular means perpendicular to $e$. Every solution has the form

\[
\boxed{p=Ae-\beta z,\qquad v=Be+\alpha z,\qquad z\perp e.}
\]

Its phase span is $\operatorname{span}(e,z)$ if $z\ne0$, and is the line $\mathbb Re$ if $z=0$. In particular, two unrelated transverse velocity vectors are not available at a zero-$J$ collinear contact.

**Both positions zero.** The equation imposes no condition on $p,v$, but their span already has dimension at most two. This completes the algebraic statement even at rank zero. Whether a trajectory continues through an actual collision is a separate dynamical question.

Equivalently, regard the four vectors as columns of a $9\times4$ matrix $Z$. The equation $J=0$ is $Z\mathbb JZ^t=0$ for the standard symplectic matrix $\mathbb J$ on $\mathbb R^4$. Its row space is isotropic and therefore has dimension at most two. The case analysis additionally identifies the plane at a collinear point.

## Invariance through contact

Consider a principal Hamiltonian

\[
H(q,y,p,v)=\frac12(|p|^2+|v|^2)+W(q,y)
\]

on a rotation-invariant regular domain, with $W$ smooth and SO(9)-invariant. The fixed-occupation graph potentials, which are sums of weighted center separations, have these properties wherever every relevant pair separation is positive.

Let $P$ be the phase span at one time. All rotations acting trivially on $P$ fix the initial datum. Hamiltonian equivariance and uniqueness imply that they fix the entire trajectory. The common fixed space of those rotations is exactly $P$, so

\[
q(t),y(t),p(t),v(t)\in P
\]

for the connected regular existence interval. The same argument works for a line or the zero space. Equivalently, rotational invariance forces both gradients of $W$ into the position span, and the equations preserve initial data in a fixed plane.

The uniqueness argument is useful at collinearity, where differentiating a moving position-plane basis would divide by a vanishing area. A noncollision collinear contact is a regular point of each separation potential, so no such division is needed. If the full phase datum there had rank one, uniqueness both forward and backward would force a line trajectory. A genuinely planar trajectory therefore has $z\ne0$ in the collinear classification above.

Indeed, at that contact,

\[
\left.\frac d{dt}(q\wedge y)\right|_{t_0}
=(\alpha^2+\beta^2)e\wedge z\ne0.
\]

Thus the signed area of the Jacobi triangle has a simple zero. There is no higher-order isolated collinear tangency on a genuinely planar zero-$J$ trajectory under these regularity assumptions.

This argument does not assert a unique continuation through a pair collision, where a potential such as $|c_a-c_b|$ is not smooth. A specified well-posed collision continuation would need its own check. The algebraic rank statement still holds at every phase point with $J=0$. A vanishing chosen Jacobi vector need not itself be a collision for another Jacobi convention; it only requires changing the endpoint-axis chart if the physical configuration is regular.

If a principal comparison path switches between smooth rotation-invariant graph Hamiltonians while keeping position and momentum continuous, each segment preserves the same phase plane. Such switching supplies no additional bend direction. This conditional observation is not a classical substitute for coherent quantum passage through a matrix crossing.

## Bend and transported frame

On an interval where $q\ne0$, write $q=re$, with $r>0$ and $|e|=1$. Fix an orientation of the constant phase plane $P$, let $\mathscr R_P$ be its quarter-turn, and put

\[
n(t)=\mathscr R_Pe(t),\qquad y(t)=c(t)e(t)+b(t)n(t).
\]

Here $b$ is a signed bend coordinate. If $\dot e=\dot\theta n$, then $\dot n=-\dot\theta e$, and consequently

\[
\boxed{(I-ee^t)\dot n=0.}
\]

The bend line is therefore constant under the natural normal parallel transport along $e(t)$ on the unit sphere. A basis of $P^\perp$ is constant as well. In this transported eight-dimensional normal frame, $y-(y\cdot e)e=b n$ has only one scalar component. At a collinear crossing its unit vector may flip sign, but the transported unoriented line extends without ambiguity.

The physical axis itself need not be fixed. Direct evaluation of total angular momentum in this plane gives

\[
0=(r^2+c^2+b^2)\dot\theta+c\dot b-b\dot c,
\qquad
\dot\theta=\frac{b\dot c-c\dot b}{r^2+c^2+b^2}.
\]

Changing shape can rotate the configuration within its fixed plane. Such rotation is not a new transverse bend direction. Nor does this normal-transport calculation claim that the complete internal Berry transport is trivial.

At a collinear contact $q=re$, $y=ce$, let $z=\zeta n$ in the phase-space classification. Since $p_\perp=-cz$ and $v_\perp=rz$,

\[
\left.\frac d{dt}\bigl[y-(y\cdot e)e\bigr]\right|_{t_0}
=\frac{r^2+c^2}{r}z.
\]

Hence $\dot b(t_0)\ne0$ for a non-line trajectory. At a regular Euler contact with the middle center strictly between the endpoints, a graph energy difference proportional to $b^2$ consequently has genuine quadratic time contact. The exact example in [collision-free pair geometry](collision-free-pair-geometry.md) illustrates this general mechanism; zero total momentum permits nonzero and canceling individual Jacobi angular tensors.

## Fixed ordinary type and the semiclassical limit

Use the equivariant fixed-occupation bundle and regular compact base of [regular band subprincipal form](regular-band-subprincipal.md). The occupation cutoff $M$ and ordinary Spin(9) type $\lambda$ are fixed as $h=L^{-3/2}\to0$. In physical variables, slow positions and momenta scale as $L$ and $L^{1/2}$, so

\[
J_{\rm slow}^{\rm physical}=L^{3/2}j(q,y,p,v)=h^{-1}j(q,y,p,v).
\]

On the finite-band section space, the total ordinary infinitesimal generator has the local form

\[
\mathcal J_A=L_A^{\rm slow}+S_A^M(q,y),
\qquad A\in\mathfrak{so}(9),
\]

where $L_A^{\rm slow}$ is the slow rotation vector field times $-i$. One may instead include the Berry covariant derivative in $L_A^{\rm slow}$ and change $S_A^M$ accordingly. On a compact regular chart the difference is a uniformly bounded matrix, so the principal symbol and estimate below are unchanged.

The finite-band endomorphism $S_A^M$ includes fast orbital action, fermionic spin, and the frame correction. Its norm is bounded by a constant depending on $M$, the fixed rank, and the regular chart. Finite occupation is essential here. An intrinsic smooth Cartesian band frame through collinear configurations avoids the spurious singularities of a frame obtained by dividing by triangle area.

Choose an orthonormal Lie-algebra basis $A_\nu$. On the ordinary isotypic space of type $\lambda$, the Casimir identity is

\[
\sum_\nu\|\mathcal J_{A_\nu}f_h\|^2
=C_2(\lambda)\|f_h\|^2.
\]

For normalized $f_h$ this yields

\[
\boxed{
\sum_\nu\|hL_{A_\nu}^{\rm slow}f_h\|^2
\le C_{M,\lambda}h^2.
}
\]

After multiplication by a fixed smooth local cutoff the same estimate holds, with another constant, because its angular commutators are bounded multipliers. Exact equivariant finite-band transfer preserves the type condition. Mere $L^2$ closeness to a fixed-type vector would not suffice to transfer this estimate for an unbounded generator.

For an energy-localized semiclassical sequence, the principal symbols of $hL_{A_\nu}^{\rm slow}$ are the components of

\[
j=q\wedge p+y\wedge v.
\]

The displayed norm bound implies that every local semiclassical measure is supported on $j=0$: the integral of each squared principal symbol vanishes. For a matrix-valued measure this applies to its positive trace measure and hence to its support. Each scalar principal graph trajectory carrying such a measure therefore has the planar geometry proved above, including its regular collinear passages.

This is a principal-limit statement on controlled regular time intervals. It is not the assertion that the exact slow angular momentum is zero at finite $h$: bounded internal spin can compensate an $O(1)$ unscaled slow angular generator. Growing rotation labels, growing occupation without the corresponding bounds, singular collision regions, or time intervals on which subprincipal effects accumulate require separate estimates.

## Consequence for the bend algebra

The frozen-family result in [moving bend channel algebra](moving-bend-channel-algebra.md) uses mutually independent physical bends $u,v,w$ in a common transverse fiber. The planar result prevents interpreting these as freely chosen successive bends of one zero-$j$ principal trajectory after compatible normal transport. A change of spatial frame can give the single bend line different coordinate components; that is not physical sampling of additional independent controls.

This restriction does not invalidate the algebraic common-kernel result, and does not produce a new protected quantum subspace. Several issues remain distinct:

* A fixed ordinary type may superpose or average trajectories in many differently oriented planes. The measure need not choose one plane globally.
* A wavepacket has transverse quantum variables and may contain virtual transitions involving several bend components. Planarity of a limiting ray does not set those operators to zero.
* Projection to an exact ordinary type can alter an orientation-localized packet. It requires its own construction and propagation estimate; the Casimir bound alone does not provide one.
* Aspect ratio, internal matrix transport, and higher-order coefficients can vary along a single planar history. The restriction to one transported geometric bend line does not freeze those coefficients.

Accordingly, realizing frozen-family observability in the physical problem requires an actual fixed-type wavepacket or transverse-fluctuation argument. It cannot be obtained by assigning several independent classical bend directions to a single principal zero-angular-momentum path. No exact BFSS point-spectrum conclusion follows from this geometric restriction.
