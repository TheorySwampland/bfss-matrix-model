# Spectator fixed-section outgoing map

Date: 2026-10-20. Batch: 067. Status: an actual outgoing map from arbitrarily thin selected sections to a fixed small nonlinear section, an open full-normal input branch, and an exact nonattachment result for the constructed free-c family; the new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the [smooth occupied splitting](spectator-open-occupied-region.md), [strict full-system cone construction](spectator-selected-return-cone.md), [physical occupied constraint rank](spectator-occupied-characteristic-geometry.md), and the frozen [free-c nonlinear family](spectator-free-c-nonlinear-escape.md) and [planar-c escape family](spectator-planar-c-escape.md). No old certificate or diagnostic is rerun.

The new map reaches a fixed section beyond the shrinking mesoscopic radius. Its existence includes occupied feedback and all perpendicular components. It does not attach that section to the planar-c blowup manifold. The previously constructed free-c family is, in fact, exactly disjoint from the positive-energy occupied tube.

## Actual outgoing branch

Write

$$
z=(s,p_s,a,p_a),\qquad
\zeta=(b,p_b)\in\mathbb R^{60},\qquad
\gamma=(c,p_c)\in\mathbb R^{14}.
\tag{1}
$$

Choose a smooth occupied invariant cutoff \(\chi\), supported inside the accepted positive-energy occupied region \(\mathscr U\), with a nonempty plateau. Put \(K'=\{\chi\ge1/4\}\Subset\mathscr U\). The constants below are uniform on this fixed compact invariant set.

There are smooth quadratic forms \(\mathcal U(z,\zeta)\ge0\) and \(\mathcal F(z,\zeta)\ge0\), a fixed radius \(r_*>0\), and constants \(\beta,\Lambda,L>0\), such that the following assertion holds. Define

$$
q_1=\mathcal U-\mathcal F,\qquad
q_2=\mathcal U-2\mathcal F,\qquad
p=1+\frac L\beta.
\tag{2}
$$

For every \(0<r<r_*\), take initial data in

$$
\boxed{
q_1=r^2,\qquad q_2>0,\qquad \chi(z)>3/4,\qquad
|\gamma|<\epsilon r_*
\left(\frac r{r_*}\right)^p,
}
\tag{3}
$$

where \(\epsilon>0\) is a fixed sufficiently small constant. The actual complete scalar flow has a unique first arrival at

$$
q_1=r_*^2.
\tag{4}
$$

Until that arrival,

$$
q_2>0,\qquad
\chi(z)\ge\frac12,\qquad
|\gamma(t)|\le\epsilon r,
\tag{5}
$$

and all sixty perpendicular phase variables satisfy the bounds implicit in the cone below. In particular, no premise of prior residence in the occupied region is needed: the proof closes that residence as part of the assertion.

The arrival time satisfies

$$
\boxed{
\frac2\Lambda\log\frac{r_*}{r}
\le T(r)
\le\frac1\beta\log\frac{r_*}{r}.
}
\tag{6}
$$

The flow defines a smooth map from the open subset (3) of the initial section to the fixed final section (4). The fourteen c variables are free in the indicated ball; they are not set to zero. The cone is open in the entire sixty-dimensional perpendicular phase space. Thus this is an open branch of full scalar data, with a width that depends on \(r\).

The exponent \(p\) may be large because it uses only uniform compact-region derivative bounds. The statement does not cover all initial c data of size \(O(r)\).

## Two occupied forms

Let \(\Phi_z(t)\) be the accepted occupied perpendicular cocycle. Use the intrinsic splitting

$$
\mathbb R^{60}=E^u_z\oplus F_z,\qquad
F_z=E^s_z\oplus E^0_z,
\qquad (\dim E^u,\dim F)=(18,42),
$$

and its projections \(\Pi_u,\Pi_F\). With the accepted rate gap
\(a_0<\sigma<a_+\), where \(\sigma=1/200\), put

$$
\widetilde\Phi_z(t)=e^{-\sigma\Omega(z)t}\Phi_z(t).
$$

Choose one finite \(T_*\) so that the shifted unstable backward transfer and shifted \(F\) forward transfer both have norm at most \(1/2\), uniformly on \(K'\). Define

$$
\begin{aligned}
\mathcal U(z,\zeta)
&=\int_{-T_*}^{0}
|\widetilde\Phi_z(t)\Pi_u(z)\zeta|^2\,dt,\\
\mathcal F(z,\zeta)
&=\int_0^{T_*}
|\widetilde\Phi_z(t)\Pi_F(z)\zeta|^2\,dt.
\end{aligned}
\tag{7}
$$

These are finite smooth integrals, as in the accepted cone construction. Their sum

$$
h=\mathcal U+\mathcal F
$$

is positive definite on the complete perpendicular space. On \(K'\), fix

$$
m_h|\zeta|^2\le h(z,\zeta)\le M_h|\zeta|^2,
\qquad 0<m_h\le M_h<\infty.
\tag{8}
$$

For \(\theta=1,2\), write \(q_\theta=\mathcal U-\theta\mathcal F\). The same endpoint differentiation used for the accepted form gives

$$
\dot q_\theta-2\sigma\Omega q_\theta
\ge\frac34\left(
|\Pi_u\zeta|^2+\theta|\Pi_F\zeta|^2
\right)
\ge\frac38|\zeta|^2
\tag{9}
$$

along the occupied perpendicular equation. No new cocycle calculation is required: multiplying the negative integral by \(\theta\) multiplies its positive endpoint difference by the same number.

The exact full scalar equation has the accepted form

$$
\dot z=X_\Sigma(z)+O(|\zeta|^2+|\gamma|^2),
\qquad
\dot\zeta=
[A_b(z)+O(|\zeta|^2+|\gamma|^2)]\zeta.
\tag{10}
$$

Smoothness of both forms on \(K'\) therefore gives, for one fixed sufficiently small full normal radius \(r_0\),

$$
\boxed{
\dot q_\theta
\ge2\sigma\Omega q_\theta+\delta|\zeta|^2,
\qquad \theta=1,2,\qquad \delta=\frac3{16},
}
\tag{11}
$$

whenever \(z\in K'\) and \(|(\zeta,\gamma)|\le r_0\). All quartic feedback is retained in (10).

The nonnegative \(q_2\) cone is strictly forward invariant for a nonzero perpendicular trajectory. Within it,

$$
\mathcal U\ge2\mathcal F,\qquad
q_1\ge\frac13h.
$$

Consequently

$$
\boxed{
\frac{m_h}{3}|\zeta|^2
\le q_1\le M_h|\zeta|^2.
}
\tag{12}
$$

This comparison is the reason for using two forms. Positivity of \(q_1\) alone would allow cancellation between its positive and negative terms and would not give its lower bound in (12).

Equations (11)–(12) imply

$$
2\beta q_1\le\dot q_1\le\Lambda q_1,
\qquad
\beta=\sigma\Omega_-+\frac{\delta}{2M_h}>0,
\qquad
\Omega_-=\min_{K'}\Omega.
\tag{13}
$$

The upper bound follows from smooth bounded coefficients on the compact region and (12); enlarge a finite \(\Lambda\) if necessary. In particular, \(q_1\) itself is a strictly increasing section coordinate while these bounds apply.

There is also a weighted version for a prescribed wider outgoing aperture. For any fixed \(\rho>0\), replace the pair by
\(q_1=\mathcal U-\rho\mathcal F\), \(q_2=\mathcal U-2\rho\mathcal F\), and use \(h=\mathcal U+\rho\mathcal F\). All subsequent arguments hold with the resulting \(m_h,M_h\) and with \(\delta=(3/16)\min(1,\rho)\). In particular, an outgoing face with \(\mathcal U\ge c r^2\) and \(\mathcal F\le C r^2\) is contained in \(q_2>0\) whenever \(2\rho C<c\). This extends the perpendicular aperture while keeping \(\rho\) fixed independently of the shrinking scale. It does not enlarge the c-width ball in (3) without changing its constants and exponent.

## Integrated feedback bound

The invariant cutoff satisfies \(X_\Sigma\chi=0\), so its derivative along the full flow is bounded by

$$
|\dot\chi|
\le C_\chi(|\zeta|^2+|\gamma|^2).
\tag{14}
$$

The pointwise normal radius bound used in the earlier logarithmic argument would give an unnecessary time factor. Instead integrate (11) for \(q_1>0\):

$$
\delta\int_0^t|\zeta(v)|^2\,dv
\le q_1(t)-q_1(0).
$$

As long as \(q_1(t)\le r_*^2\),

$$
\boxed{
\int_0^t|\zeta(v)|^2\,dv
\le\frac{r_*^2-r^2}{\delta}.
}
\tag{15}
$$

Thus the accumulated occupied force caused by the complete perpendicular block is bounded by the final selected radius squared, independently of the length of the flight.

Exact c parity makes \(\gamma=0\) invariant and gives a homogeneous phase equation

$$
\dot\gamma=A_c(z,\zeta,\gamma)\gamma.
\tag{16}
$$

For example, its force matrix can be written using the integral of the c-Hessian between \(0\) and \(c\); the c kinetic equation is already linear in \(p_c\). The matrix in (16) is smooth and has a finite bound

$$
\|A_c\|\le L,\qquad L\ge1,
\tag{17}
$$

on the compact region used above. No ellipticity or positive action for the full seven-coordinate c block is assumed.

Set \(T_{\max}=\beta^{-1}\log(r_*/r)\). From (3), (16), and (17), for every \(t\le T_{\max}\),

$$
\begin{aligned}
|\gamma(t)|
&\le|\gamma(0)|e^{Lt}
\le\epsilon r,\\
\int_0^t|\gamma(v)|^2\,dv
&\le\frac{|\gamma(0)|^2}{2L}(e^{2Lt}-1)
\le\frac{\epsilon^2r^2}{2L}.
\end{aligned}
\tag{18}
$$

The choice \(p=1+L/\beta\) gives exactly the extra power of \(r/r_*\) in these inequalities.

Combining (14)–(18) gives

$$
|\chi(z(t))-\chi(z(0))|
\le C_\chi
\left(\frac{r_*^2}{\delta}
+\frac{\epsilon^2r^2}{2L}\right).
\tag{19}
$$

Choose the fixed \(r_*\) so small that the right side is at most \(1/4\), and also so that

$$
\left(\frac3{m_h}+\epsilon^2\right)r_*^2<\frac{r_0^2}{4}.
\tag{20}
$$

The constants are fixed before \(r\) is varied.

Here is the bootstrap in full. Stop at the first occurrence of the target \(q_1=r_*^2\), the time \(T_{\max}\), an occupied cutoff exit, or a full normal radius exit. Before that stop, \(q_2\) remains positive by (11). Equations (12), (18), and (20) keep the full normal phase norm strictly inside \(r_0\). Equation (19) keeps \(\chi\ge1/2\), strictly inside \(K'\). Thus neither unwanted exit can be first. If the target had not been reached at \(T_{\max}\), (13) would give

$$
q_1(T_{\max})\ge r^2e^{2\beta T_{\max}}=r_*^2,
$$

a contradiction. This proves actual arrival, all of (5), and the upper time bound in (6). The upper differential bound in (13) gives the lower time bound there.

## Section map and physical data

Define

$$
\mathcal S_r^+
=\{q_1=r^2,\ q_2>0,\ \chi>3/4,\
|\gamma|<\epsilon r_*(r/r_*)^p\}.
\tag{21}
$$

The preceding proof gives an actual map

$$
\mathcal P_{r_*,r}(x)=\Phi_{T(x)}(x),
\qquad
\mathcal P_{r_*,r}:\mathcal S_r^+\longrightarrow\{q_1=r_*^2\}.
\tag{22}
$$

Smooth dependence on the initial data and the strictly positive crossing derivative in (13) imply that \(T\) and this map are smooth on the open input branch. Local backward uniqueness gives its inverse on its image. Along every such flight there is no second crossing of an earlier \(q_1\)-section while the controlled region is retained.

A useful section function is

$$
\ell=\frac12\log q_1.
$$

It obeys the uniform speed bounds

$$
\boxed{
\beta\le H_H\ell\le\frac\Lambda2.
}
\tag{23}
$$

Here \(H_H\) is the Hamilton vector field of the complete scalar Hamiltonian. The input and output sections are \(\ell=\log r\) and \(\ell=\log r_*\). This removes the artificial vanishing crossing speed that would arise from using \(q_1\) itself at shrinking \(r\). It does not by itself provide a long-time quantum Fourier integral estimate.

The map was proved before imposing physical constraints. The exact flow preserves them, so it restricts to \(H=J_{SO(3)}=J_{SO(6)}=0\). There are regular physical points in the stated branch, not only singular zero-perpendicular points.

One explicit local construction uses an exact Cartan occupied reference at a phase where the three selected scalar unstable lines have nonzero position projection. Such phases exist: whenever a nonzero scalar unstable solution has zero position, its momentum is nonzero, so its position zero is isolated in time; the three lines can therefore be simultaneously nonvertical. In the three off-diagonal color directions the unstable bundle is then

$$
p_b=bK_u,
$$

with real diagonal \(K_u\) in those color coordinates. Extend it to any symmetric operator \(K\) on all five color coordinates. Choose a small \(6\times5\) position matrix \(b\) whose off-diagonal columns dominate and whose two additional columns are small enough that \((b,bK)\) remains in \(q_2>0\). The five columns can be independent, giving rank five. Set

$$
p_b=bK.
\tag{24}
$$

The perpendicular spatial moment is exactly zero:

$$
J_{SO(6)}\ \propto\
bp_b^{\mathsf T}-p_bb^{\mathsf T}
=b(K^{\mathsf T}-K)b^{\mathsf T}=0.
\tag{25}
$$

Arbitrary sufficiently small c data in the ball in (21) also have no \(SO(6)\) moment. Their \(SO(3)\) moment and energy changes, together with those of b, are quadratic at the occupied point. The accepted occupied rank-four map \((H,J_{SO(3)})\) corrects them by an occupied displacement \(O(|\zeta|^2+|\gamma|^2)\), leaving (25) unchanged. A small adjustment of the overall perpendicular amplitude restores \(q_1=r^2\); the strict cone margin survives.

At such rank-five points the \(SO(6)\) configuration action is free. The occupied moment rank and positive crossing speed show that the physical constraint surface and the section are regular locally. Hence (22) gives an open branch relative to the physical characteristic section. All fourteen c variables and all sixty perpendicular variables remain part of its local dynamics; the rank-five example is used to establish nonemptiness and regularity, not to impose (24) throughout the trajectory.

## Reach beyond the mesoscopic boundary

At the final section, (12) gives

$$
\frac{r_*}{\sqrt{M_h}}
\le|\zeta(T)|
\le\sqrt{\frac3{m_h}}\,r_*,
\qquad
|\gamma(T)|\le\epsilon r.
\tag{26}
$$

The final selected phase radius is therefore fixed independently of the initial thin scale. If \(r\asymp h^{1/6}\), the flight takes order \(\log(1/h)\). For every shrinking intermediate radius, including

$$
R_h=\frac{\eta}{\sqrt{\log(1/h)}},
$$

the actual path has reached beyond that radius before its final arrival, for sufficiently small \(h\). It passes through every intermediate \(q_1\)-level exactly once.

The occupied parameter drift over this entire extension remains \(O(r_*^2)\), not \(O(r_*^2\log(1/h))\). The c-width requirement becomes

$$
|\gamma(0)|=O(h^{p/6}),
\tag{27}
$$

up to fixed factors involving \(r_*\). This can be much smaller than either \(h^{1/6}\) or \(\sqrt h\). No claim is made that a normalized quantum packet can occupy all the required phase widths, or that an unrestricted rest-incoming trace satisfies (27).

## Exact nonattachment of the constructed free-c family

The frozen twenty-three-dimensional free-c family has

$$
a=p_a=0
\tag{28}
$$

identically, including its nonlinear Gaussian stable fibers. This was a consequence of exact spin-one parity and uniqueness in its construction. The set (28) is invariant under the complete scalar flow. By uniqueness, a trajectory in that family also satisfies (28) at every earlier finite time for which it exists.

The positive spin-one factor energy used by the occupied tube is

$$
H_a(a,p_a)
=\frac{3\mu}{4}|p_a|^2+\frac4{75}|a|^4.
\tag{29}
$$

The certified occupied region has \(H_a\) bounded below by a positive constant. Thus the entire constructed free-c family is disjoint from that occupied region, at every finite time. This is an exact obstruction to attaching the constructed family to the selected outgoing tube; it is stronger than the absence of a calculated connecting map.

There is also a fixed gap in normalized phase distance. For a reference energy \(E>0\), suppose the occupied spin energy satisfies \(H_a\ge\eta E\), with fixed \(\eta>0\), and put

$$
d_a^2=E^{-1/2}|a|^2+E^{-1}|p_a|^2.
$$

Then

$$
\eta
\le\frac{H_a}{E}
\le\frac{3\mu}{4}d_a^2+\frac4{75}d_a^4.
\tag{30}
$$

If \(d_0>0\) is the unique positive solution of

$$
\frac{3\mu}{4}d_0^2+\frac4{75}d_0^4=\eta,
\tag{31}
$$

every such occupied point is at least \(d_0\) away from (28) in these normalized a-phase coordinates. The gap is independent of the shrinking normal tube radius.

This argument concerns the exact constructed free-c family. It does not rule out other free-c scattering solutions carrying nonzero spin-one center data. Nor does the lower-dimensional invariant set (28) define a quantum reducing subspace.

## Concrete reduced attachment system

There is a single exact scalar subsystem containing both a certified occupied reference with a selected perpendicular direction and the planar-c blowup ray. It reduces the remaining escape matching condition to one shear condition.

Fix one perpendicular spatial copy and impose

$$
S=\operatorname{diag}(x,y,-x-y),\qquad
a=z e_3,\qquad
b=\beta O_{12},
\tag{32}
$$

where \(O_{12}\) is trace unit. Let the c profile have polynomial

$$
C_{ijk}X_iX_jX_k
=\alpha X_1^3+3dX_1X_2^2-3(\alpha+d)X_1X_3^2.
\tag{33}
$$

The momenta lie in the same linear spaces. This is a twelve-dimensional symplectic fixed space: its configuration dimensions are \(2+1+1+2=6\).

Here is an exact symmetry proof, which also establishes invariance of the reciprocal forces. Write \(P_a,P_b,P_c\) for the accepted independent scalar sign changes of the indicated positions and momenta. Fix the unused perpendicular directions by \(SO(5)\). The two commuting involutions

$$
g_x=R_x(\pi)P_aP_b,\qquad
g_y=R_y(\pi)P_aP_bP_c
\tag{34}
$$

then have precisely (32)–(33) as their common configuration fixed space. The shear fixed space is diagonal. The spin-one fixed space is its third axis. The perpendicular color fixed space is \(O_{12}\). The cubic fixed space is the two-dimensional harmonic character that is even under \(R_x(\pi)\) and odd under \(R_y(\pi)\). A fixed space of these canonical Hamiltonian symmetries, with the corresponding momenta, is invariant under the actual equations.

All physical moments vanish on this subsystem. The single perpendicular spatial polarization has zero \(SO(6)\) moment. Each scalar sign change preserves the \(SO(3)\) moment, so the common fixed points have a moment vector fixed by both physical half-turns. The only such vector is zero. These statements do not impose a collinearity restriction on the two c coordinates and their momenta.

For a direct coefficient description, the c tensor in (33) has diagonal \(Q_c\), with

$$
\begin{aligned}
Q_1&=\alpha^2+d^2+(\alpha+d)^2,\\
Q_2&=2d^2,\qquad
Q_3=2(\alpha+d)^2,\\
n&=Q_1+Q_2+Q_3
=4\alpha^2+6\alpha d+6d^2.
\end{aligned}
\tag{35}
$$

The c-coordinate Gram matrix is
\(\begin{pmatrix}4&3\\3&6\end{pmatrix}\). In addition to the accepted occupied-perpendicular restriction \(V_4(s,0,a,b)\), all new c-dependent terms of this subsystem are explicitly

$$
\begin{aligned}
V_c={}&\frac92\left(Q_1^2+Q_2^2+Q_3^2-\frac{n^2}{3}\right),\\
V_{ac}={}&\frac{4z^2}{35}(3Q_3-2n),\\
V_{bc}={}&\frac{18\mu}{5}\beta^2\left(\frac n3-Q_3\right),\\
V_{sc}={}&36\mu\Bigl[
-n\bigl(x^2+y^2+(x+y)^2\bigr)\\
&\qquad+3\bigl(x^2Q_1+y^2Q_2+(x+y)^2Q_3\bigr)\\
&\qquad-\bigl((2x+y)\alpha+(x+2y)d\bigr)^2
\Bigr].
\end{aligned}
\tag{36}
$$

These follow by substitution into the accepted tensors. In particular the shape response to nonzero perpendicular motion is retained through \(V_{bc}\); the planar c line is not assumed to remain invariant after arbitrary subsystem data are added.

At \(c=b=0\), this subsystem contains the Cartan shear circle and radial spin-one reference of the certified selected splitting. Its \(O_{12}\) perpendicular pair is one of the selected hyperbolic pairs. It therefore contains an actual restriction of the outgoing branch (22), with all four c phase variables in (33) allowed in the stated small ball.

It also contains the planar-c ray, at \((\alpha,d)=(1/2,-1/2)\), \(s=a=b=0\). Restricting the frozen complete rescaled spectrum to this exact fixed space gives

$$
\begin{array}{c|c}
\text{configuration block}&\text{rescaled first-order roots}\\ \hline
c\text{ radial}&1,-4\\
c\text{ remaining shape}&-3/2\pm i\sqrt{15}/10\\
s\text{ axial}&2,-5\\
s\text{ planar}&-1,-2\\
a_3&-3/2\pm i\sqrt{1015}/70\\
b_{12}&-3/2\pm i\sqrt{55}/10
\end{array}
\tag{37}
$$

Thus this twelve-dimensional system has ten stable roots and two positive roots, with no rotation center. One positive root changes the blowup time. After that time is varied, the local nonlinear planar escape family has dimension eleven and codimension one in the subsystem. On a regular zero-energy exterior section it still has codimension one.

The two other unstable shear conditions of the full ninety-dimensional problem vanish by the exact symmetry (34). The remaining axial-shear condition is genuine. A finite connecting flight from (22) into the planar exterior, satisfying this one condition, has not been constructed. Equations (32)–(37) specify an actual low-dimensional shooting problem with the correct selected outgoing pair, both c shape coordinates, perpendicular feedback, and exact physical charges. They are a reduction of the unresolved attachment, not an existence assertion for its zero.

## Remaining attachment

The actual map (22) supplies a fixed small outgoing section with full nonlinear feedback and physical charges. Its target is still a bounded part of the certified local region. No statement after that target section is included in the proof.

The eighty-seven-dimensional planar-c escape manifold allows nonzero spin-one data, so the obstruction (28) does not apply to it. It remains a codimension-three set in the full phase space. An attachment from (22) would need an actual subsequent flight to the planar-c exterior section and satisfaction of its shear graph conditions, reduced to one condition in (32)–(33). Neither the intervening flight nor the remaining matching zero has been established here.

Accordingly, the new map improves the classical factorization before the genuinely remote exterior stage. It supplies no full exterior return map, no open basin of eventual escape, and no unrestricted quantum \(d_{\mathrm{other}}\) estimate. The finite-time blowup of the separate planar-c family remains a scalar characteristic statement and does not choose a quantum boundary condition at infinity.
