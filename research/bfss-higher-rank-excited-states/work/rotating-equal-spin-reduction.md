# Exact equal-spin reduction of the Cartan escape cone

Date: 2026-10-16. Batch: 050. Status: exact constrained classical reduction and a rigorous confinement bound at fixed nonzero equal spin. The unit [ENTRY](../ENTRY.md) was read in full. This note extends the scalar reduction in [nonlinear mixed polarization](nonlinear-mixed-polarization.md); it does not continue a quantum state or compute a decay rate.

## Result

The full scalar SU(3) BFSS equations admit an exact four-real-coordinate subsystem carrying the ordinary angular momentum

$$
(L_{12},L_{34},L_{56},L_{78})=(\ell,\ell,\ell,m),
\tag{1}
$$

with every other angular component and the full Gauss constraint zero. After fixing these conserved momenta, its two-coordinate Hamiltonian is

$$
\boxed{
H_{\ell,m}
=\frac{p_x^2}{12}+\frac{p_d^2}{8}
+\frac{3\ell^2}{4x^2}+\frac{m^2}{8d^2}
+3x^4+12x^2d^2.
}
\tag{2}
$$

At $\ell=m=0$, a constant spatial rotation identifies it with the exact $(x,d)$ subsystem containing the central periodic outgoing graph of [the exact periodic eikonal](exact-periodic-outgoing-eikonal.md). At every fixed $\ell\ne0$, the entire energy surface in this subsystem has bounded configuration:

$$
\boxed{
|d|\le\frac{H}{6|\ell|},\qquad
\frac{\sqrt3|\ell|}{2\sqrt H}\le |x|
\le\left(\frac H3\right)^{1/4}.
}
\tag{3}
$$

The momentum pattern $(\ell,\ell,\ell,0)$ has the same equal-row shape as the ordinary label $(10,10,10,0)$ used in the compact construction. That observation does not identify a classical orbital momentum with the full quantum angular label. For a fixed original quantum label, scaled classical angular momentum is of order $h$, and (3) is not uniform as $h\to0$.

## Cartesian ansatz and exact closure

Use the principal generators and commuting Cartan profiles

$$
(T_i)_{jk}=-i\epsilon_{ijk},\qquad
D=\operatorname{diag}(1,-1,0),\qquad
E=\frac1{\sqrt3}\operatorname{diag}(1,1,-2).
$$

Their normalization and double-commutator identities are those of [the scalar subsystem](nonlinear-mixed-polarization.md):

$$
\operatorname{Tr}(T_iT_j)=2\delta_{ij},\quad
\operatorname{Tr}D^2=\operatorname{Tr}E^2=2,\quad
\operatorname{Tr}DE=0,\quad [D,E]=0,
$$

$$
\sum_j[T_j,[T_j,T_i]]=2T_i,\quad
[D,[D,T_i]]+[E,[E,T_i]]=4T_i,
$$

$$
\sum_i[T_i,[T_i,D]]=6D,\qquad
\sum_i[T_i,[T_i,E]]=6E.
\tag{4}
$$

Let $a,b,c,e$ be real functions and set

$$
X_{2i-1}=aT_i,\quad X_{2i}=bT_i\quad(i=1,2,3),
$$

$$
X_7=cD-eE,\qquad X_8=eD+cE,\qquad X_9=0.
\tag{5}
$$

For a fixed active color generator, summing over the two spatial copies of each other generator gives the coefficient $a^2+b^2$. Summing over $X_7,X_8$ cancels the mixed Cartan terms and gives $(c^2+e^2)([D,[D,T_i]]+[E,[E,T_i]])$. Conversely, the active sum acting on either Cartan profile is $(a^2+b^2)\sum_i[T_i,[T_i,\cdot]]$. Thus the full equations, with no discarded source, are exactly

$$
\ddot z=-\bigl(2|z|^2+4|w|^2\bigr)z,
\qquad
\ddot w=-6|z|^2w,
\qquad z=a+ib,\quad w=c+ie.
\tag{6}
$$

The restricted kinetic and potential energies are

$$
T=3|\dot z|^2+2|\dot w|^2,
\qquad V=3|z|^4+12|z|^2|w|^2.
\tag{7}
$$

This also gives a direct independent check of every coefficient in (6).

## Gauss constraint and angular momentum

For each active spatial coordinate, its matrix and velocity are multiples of the same $T_i$. For each Cartan coordinate, both matrices belong to the abelian span of $D,E$. Consequently every summand of Gauss vanishes:

$$
\sum_I[X_I,\dot X_I]=0.
\tag{8}
$$

With the convention

$$
L_{IJ}=\operatorname{Tr}(X_I\dot X_J-X_J\dot X_I),
$$

trace orthogonality leaves exactly

$$
L_{12}=L_{34}=L_{56}
=2(a\dot b-b\dot a)
=2\operatorname{Im}(\overline z\dot z)=\ell,
$$

$$
L_{78}=4(c\dot e-e\dot c)
=4\operatorname{Im}(\overline w\dot w)=m.
\tag{9}
$$

All active-Cartan components vanish because the principal generators are imaginary antisymmetric while the Cartan profiles are real symmetric. Components between different active color pairs vanish by $\operatorname{Tr}T_iT_j=0$. Equation (6) conserves both quantities in (9) exactly. These are constraints on the complete angular momentum tensor, not merely its four chosen Cartan entries.

## Routh reduction

Write

$$
z=xe^{i\alpha},\qquad w=de^{i\beta}.
$$

Away from a zero radius, the exact kinetic energy is

$$
T=3\dot x^2+3x^2\dot\alpha^2
+2\dot d^2+2d^2\dot\beta^2.
$$

The canonical momenta are

$$
p_x=6\dot x,\quad p_d=4\dot d,\quad
p_\alpha=6x^2\dot\alpha=3\ell,\quad
p_\beta=4d^2\dot\beta=m.
\tag{10}
$$

Eliminating the two cyclic angles gives (2), with exact radial equations

$$
\ddot x=\frac{\ell^2}{4x^3}-2x^3-4xd^2,
\qquad
\ddot d=\frac{m^2}{16d^3}-6x^2d.
\tag{11}
$$

At a zero angular momentum one should use the corresponding Cartesian variable, or a signed radius with constant angle, through a radial zero. The apparent polar singularity then disappears. In particular, choosing $b=e=0$ with zero corresponding velocities and relabeling the active axes $(1,3,5)$ and Cartan axes $(7,8)$ gives exactly

$$
\ddot x=-2x^3-4xd^2,\qquad
\ddot d=-6x^2d,
\tag{12}
$$

the previously used zero-momentum subsystem.

For comparison, rotating only the Cartan pair while retaining the original three active axes gives the exact reduction

$$
H_{0,m}=\frac{p_x^2}{12}+\frac{p_d^2}{8}
+\frac{m^2}{8d^2}+3x^4+12x^2d^2.
\tag{13}
$$

Its momentum has only one nonzero plane. A fixed $m\ne0$ excludes $d=0$, so it cannot contain the central breathing orbit. The equal-spin extension (2) with $m=0$ permits $d=0$, but its active background rotates and differs from the exact zero-spin breathing solution.

## Fixed-spin confinement and turning

At energy $H>0$, all terms in (2) are nonnegative. The active centrifugal term and the mixed potential satisfy

$$
\frac{3\ell^2}{4x^2}+12x^2d^2
\ge 2\sqrt{\frac{3\ell^2}{4x^2}\,12x^2d^2}
=6|\ell d|.
\tag{14}
$$

This proves the first bound in (3). The other two follow from the centrifugal and quartic terms separately. Velocities are bounded by (7). Thus the energy surface at fixed $\ell\ne0$ is compact in the original Cartesian variables of (5), including their velocities; the exact flow is complete and cannot escape to arbitrarily large $|w|$ within this subsystem.

There is also an explicit turning bound for the relevant $m=0$ sector. While $d>0$, (3) and (11) imply

$$
\ddot d\le-\omega^2d,
\qquad \omega^2=\frac{9\ell^2}{2H}.
\tag{15}
$$

If $d(t_0)=d_0>0$ and $\dot d(t_0)=v_0>0$, set $u=\dot d/d$ until its first zero. Then

$$
\dot u\le-\omega^2-u^2,
$$

so the outward excursion turns by

$$
t_{\rm turn}-t_0
\le\frac1\omega\arctan\frac{v_0}{\omega d_0}
<\frac{\pi}{2\omega}
=\frac{\pi\sqrt{2H}}{6|\ell|}.
\tag{16}
$$

The same comparison makes the signed $d$ return to zero no later than

$$
t_{d=0}-t_0
\le\frac1\omega\left(\frac\pi2+
\arctan\frac{v_0}{\omega d_0}\right)
<\frac\pi\omega.
\tag{17}
$$

One way to justify (17) is the scalar Sturm comparison for $\ddot d+6x(t)^2d=0$ and the constant coefficient $\omega^2$, using the same initial logarithmic derivative. These estimates are particular to $m=0$; the positive Cartan centrifugal term in (11) changes that radial comparison when $m\ne0$.

## Relation to the outgoing graph and fixed quantum label

The outgoing graph already constructed is an exact local graph of (12), so it belongs precisely to $\ell=m=0$. It is also a trajectory in the full scalar BFSS principal system, by (5) and the constant spatial relabeling. No angular momentum is lost in making that identification.

At $\ell\ne0$, $x$ cannot pass through zero, whereas the old signed breathing coordinate does so every half-cycle. The replacement at $d=0$ is the rotating central solution of (11). Its radial derivative obeys

$$
(\dot x)''+
\left(6x^2+\frac{3\ell^2}{4x^4}\right)\dot x=0,
\tag{18}
$$

while the linear Cartan mode obeys $\ddot d+6x^2d=0$. Thus the zero-spin identity providing the periodic transverse mode $d\propto\dot x$ does not persist unchanged. The old parabolic graph is not an already constructed graph for the finite-spin reduction; that requires a new local analysis.

Under the standard high-energy scaling,

$$
X=\mathcal E^{1/4}Y,\qquad
P=\mathcal E^{1/2}\Pi,\qquad
h=\mathcal E^{-3/4},
$$

ordinary orbital momentum scales as

$$
L^{\rm original}_{IJ}
=\mathcal E^{3/4}L^{\rm scaled}_{IJ},
\qquad L^{\rm scaled}_{IJ}=hL^{\rm original}_{IJ}.
\tag{19}
$$

A fixed ordinary representation therefore imposes zero momentum on the scalar principal symbol and retains angular information at the next semiclassical scale. The finite fermion angular matrices also enter at that next scale. Equation (19) alone does not select an exact orbital pair $(\ell,m)$ for a quantum carrier. Even if an auxiliary classical comparison uses $\ell=h\ell_0\ne0$, its confinement radius and the turning bound above grow as $h^{-1}$. They cannot by themselves choose a boundary condition at infinity for the quartic normal operator or decide the physical quantum width.

Finally, the commuting Cartan configurations in (5) have three color eigenvalue positions forming an equilateral triangle: their pairwise separation is $2|w|$. This exact slice contains simultaneous separation of all three eigenvalues and excludes a general binary-cluster geometry. Its confinement result is therefore a result about this invariant branch, not a global assertion about every BFSS channel at fixed angular momentum.

## Verification

Direct symbolic multiplication of the nine $3\times3$ matrices in (5), using `uv run --with sympy`, verified every component of the full BFSS force, the identically zero Gauss matrix, all thirty-six ordinary angular components, and the kinetic and potential forms (7). The confinement and turning estimates are analytic consequences of the exact reduced equations; no trajectory integration is used here.
