# Spectator selected return cone

Date: 2026-10-20. Batch: 065. Status: a strict cone for the actual full scalar flow, a quantitative selected-exit time, and an obstruction to selected outgoing-to-incoming matching through repeated thin normal flights; the new deductions await independent review. The unit [ENTRY](../ENTRY.md) was reread fully. Accepted inputs are the [open occupied region and its smooth complete perpendicular splitting](spectator-open-occupied-region.md), [independent scalar parities](spectator-hyperbolic-nonlinear-extension.md#exact-fixed-factor), [occupied invariant cutoff construction](spectator-open-occupied-region.md#invariant-parameter), [physical characteristic regularity](spectator-occupied-characteristic-geometry.md#regular-constraint), and [nonlinear fast-fiber expansion](spectator-fast-asymptotic-fiber.md). No unchanged coefficient, certificate, or diagnostic is rerun.

The point is a restriction on actual exterior matching, beyond the one-flight \(O(r^2)\) transfer comparison. While a trajectory remains in the stated full normal neighborhood and occupied region, a selected expanding perpendicular cone cannot become a selected contracting cone, regardless of how often its spin-three coordinates return.

## Result

Write the actual canonical variables as

$$
z=(s,p_s,w,p_w)\in\Sigma_0,\qquad
\zeta=(b,p_b)\in\mathbb R^{60},\qquad
\gamma=(c,p_c)\in\mathbb R^{14},\qquad
y=(\zeta,\gamma).
\tag{1}
$$

Fix a compact invariant occupied set \(K\) inside the accepted open region \(\mathscr U\), on a positive energy band. There are a larger compact occupied neighborhood \(K'\Subset\mathscr U\), a smooth symmetric form \(Q(z)\) on the complete perpendicular phase space, and constants \(r_0,\delta,\beta,M>0\) such that:

* \(Q\) has inertia \((18+,42-)\), is positive definite on the selected occupied \(E^u\), and negative definite on \(F=E^s\oplus E^0\).
* For every actual full ninety-dimensional scalar trajectory with \(z(t)\in K'\) and \(|y(t)|\le r_0\), the quantity \(q(t)=\zeta(t)^{\mathsf T}Q(z(t))\zeta(t)\) satisfies

$$
\boxed{
\dot q
\ge 2\sigma\Omega(z)q+\delta|\zeta|^2,
\qquad
\sigma=\frac1{200},
\qquad
\delta=\frac3{16},
\qquad
\Omega(z)=\sqrt\kappa
\left(\frac{4H_s(z)}{3\kappa}\right)^{1/4}.
}
\tag{2}
$$

* The nonzero cone \(q\ge0\) is strictly forward invariant. Hence a trajectory starting there cannot reach a selected incoming cone contained in \(q<0\), as long as the entire connecting trajectory stays in the stated region.
* If \(z(0)\in K\), \(|y|\le r\le r_0\), and \(r^2T\le c_K\), the occupied point remains in \(K'\) up to time \(T\). On such a residence interval, every initial condition with \(q(0)>0\) satisfies

$$
\boxed{
|\zeta(t)|
\ge \sqrt{\frac{q(0)}{M}}\,e^{\beta t},
\qquad
\beta=\sigma\Omega_-+\frac{\delta}{2M}>0,
\qquad
\Omega_-=\min_{K'}\Omega.
}
\tag{3}
$$

In particular, for an interior outgoing cone \(q(0)\ge\kappa_0|\zeta(0)|^2\),

$$
\boxed{
T_{\mathrm{res}}
\le\frac1\beta
\log\left(\sqrt{\frac M{\kappa_0}}\,
\frac r{|\zeta(0)|}\right),
}
\tag{4}
$$

provided the right side is below the occupied-retention time \(c_Kr^{-2}\). If a different normal component reaches the radius \(r\) earlier, that is already a full normal exit. No stability assumption on any of the fourteen spin-three phase variables is used in this alternative.

The thin tetrahedral returns with \(b=p_b=0\) remain possible: they lie exactly on the invariant set \(\zeta=0\), where \(q=0\). Thus (2) separates selected outgoing flux from those returning central trajectories; it does not exclude the latter.

## A smooth strict occupied form

Let \(\Phi_z(t)\) be the complete perpendicular cocycle over the occupied flow \(\phi_t(z)\). The accepted smooth splitting is

$$
\mathbb R^{60}=E^u_z\oplus F_z,
\qquad
F_z=E^s_z\oplus E^0_z,
\qquad
(\dim E^u,\dim F)=(18,42).
\tag{5}
$$

Its normalized rates satisfy

$$
a_+=\frac{1201}{240000},\qquad
a_0=\frac{1199}{240000},\qquad
a_0<\sigma<a_+.
\tag{6}
$$

The energy \(H_s\), and hence \(\Omega\), is conserved by the occupied flow. Define the shifted cocycle

$$
\widetilde\Phi_z(t)
=e^{-\sigma\Omega(z)t}\Phi_z(t).
\tag{7}
$$

On a compact invariant neighborhood of \(K\), it contracts \(E^u\) in negative time and \(F\) in positive time. There is therefore one finite \(T_*>0\) such that

$$
\|\widetilde\Phi_z(-T_*)|_{E^u_z}\|\le\frac12,
\qquad
\|\widetilde\Phi_z(T_*)|_{F_z}\|\le\frac12
\tag{8}
$$

uniformly there. No numerical value of \(T_*\) and no new cocycle integration are needed.

Let \(\Pi_u,\Pi_F\) denote the complementary invariant projections. Define

$$
\begin{aligned}
q_z(\xi)
:={}&
\int_{-T_*}^{0}
\left|\widetilde\Phi_z(t)\Pi_u(z)\xi\right|^2\,dt\\
&-\int_0^{T_*}
\left|\widetilde\Phi_z(t)\Pi_F(z)\xi\right|^2\,dt
=\xi^{\mathsf T}Q(z)\xi.
\end{aligned}
\tag{9}
$$

This is a finite-time construction. Smoothness follows from the already accepted smooth invariant projections and smooth finite-time flow; differentiating an infinite integral is unnecessary. The integrals are positive definite on their respective subspaces, so the inertia is exactly \((18+,42-)\).

Let \(A_b(z)\) be the occupied perpendicular generator. Invariance of the projections and the cocycle identity show that

$$
\begin{aligned}
&X_\Sigma Q
+(A_b-\sigma\Omega I)^{\mathsf T}Q
+Q(A_b-\sigma\Omega I)\\
&\quad=
\Pi_u^{\mathsf T}
\left[I-\widetilde\Phi_z(-T_*)^{\mathsf T}
\widetilde\Phi_z(-T_*)\right]\Pi_u\\
&\qquad+
\Pi_F^{\mathsf T}
\left[I-\widetilde\Phi_z(T_*)^{\mathsf T}
\widetilde\Phi_z(T_*)\right]\Pi_F.
\end{aligned}
\tag{10}
$$

Only the appropriate invariant subspace is used in each bracket. Equation (8) implies that the quadratic form on the right is at least

$$
\frac34\left(|\Pi_u\xi|^2+|\Pi_F\xi|^2\right)
\ge\frac38|\xi|^2.
\tag{11}
$$

Thus (10) is a strict smooth Lyapunov inequality in actual occupied Cartesian coordinates, including the circular-shear and radial-spin loci. It is equivariant under the inherited compact symmetries: the occupied cocycle, its intrinsic invariant projections, and the ambient Euclidean norm have that covariance.

On any compact occupied subregion under discussion there are finite constants \(M,D,m_Q>0\) such that

$$
\|Q\|\le M,\qquad \|DQ\|\le D,
$$

$$
q_z(\xi_u)\ge m_Q|\xi_u|^2,\qquad
q_z(\xi_F)\le-m_Q|\xi_F|^2.
\tag{12}
$$

The first two constants may be large; only their finiteness is used. The result does not assert a quantitatively large permissible tube radius.

## Actual nonlinear perturbation

The complete scalar Hamiltonian has diagonal constant kinetic matrix. Separate \(b\)- and \(c\)-parity, together with quartic degree, give the following exact local form:

$$
\begin{aligned}
\dot z&=X_\Sigma(z)+R_z(z,y),\\
\dot\zeta&=\bigl[A_b(z)+R_b(z,y)\bigr]\zeta,
\end{aligned}
\qquad
|R_z|\le C|y|^2,\quad
\|R_b\|\le C|y|^2.
\tag{13}
$$

These estimates hold on a fixed compact occupied neighborhood and for sufficiently small full normal \(y\). They include all six complementary spin-three coordinates, their momenta, and every perpendicular copy.

To see the homogeneous second equation, the \(b\) kinetic equation is exactly \(\dot b=p_b/2\). The \(b\)-momentum equation has a term linear in \(b\) depending on \(s,a\), together with terms cubic in \(b\) or linear in \(b\) and quadratic in \(c\). Thus its nonlinear remainder is a matrix of size \(O(|b|^2+|c|^2)\) multiplying \((b,p_b)\). There is no additive perpendicular source. The occupied force differs from its restriction to \(\Sigma_0\) first at normal degree two. Normal momenta are retained in the phase radius, even though these particular nonlinear forces depend only on positions.

Differentiate (9) along an actual trajectory. Relative to (10), the additional symmetric matrix is

$$
DQ[R_z]+R_b^{\mathsf T}Q+QR_b.
\tag{14}
$$

Its norm is bounded by \(C(D+2M)|y|^2\). Choose \(r_0>0\) so that this is at most \(3/16\) for \(|y|\le r_0\). Equations (10)–(11) then give (2).

In particular, at every point with \(q=0\) and \(\zeta\ne0\), one has \(\dot q>0\). Since the exact homogeneous equation in (13) preserves \(\zeta=0\), a nonzero perpendicular trajectory cannot reach that exceptional set in finite time. This proves strict forward invariance of the nonnegative cone.

For \(q\ge0\), (12) gives \(q\le M|\zeta|^2\). Hence (2) implies

$$
\dot q\ge
\left(2\sigma\Omega_-+\frac{\delta}{M}\right)q
=2\beta q.
\tag{15}
$$

Integration proves (3) and the residence bound (4).

## Occupied retention without phase synchronization

A naive comparison with one occupied orbit would introduce a long-time phase error. It is unnecessary here. The accepted construction gives a smooth occupied invariant cutoff \(\chi\), equal to one on \(K\), with compact support inside \(\mathscr U\). It is built from the conserved factor energies, squared normalized angular momenta, and the conserved shear plane, so

$$
X_\Sigma\chi=0.
\tag{16}
$$

Take \(K'=\{\chi\ge1/4\}\Subset\mathscr U\), and impose the uniform bounds in (8)–(14) there. This set is invariant under the occupied flow. The retained set \(\{\chi\ge1/2\}\) is compactly contained in its interior.

Along the full scalar flow, (13) and (16) give

$$
|\dot\chi|
=|D\chi[R_z]|
\le C_K|y|^2.
\tag{17}
$$

If \(|y|\le r\) and \(z(0)\in K\), then

$$
\chi(z(t))\ge1-C_Kr^2t.
\tag{18}
$$

A first-exit argument makes this valid up to \(t\le(2C_Kr^2)^{-1}\): the cutoff cannot reach \(1/2\) sooner while the full normal trajectory remains in the radius-\(r\) tube. This proves the stated retention time with \(c_K=1/(2C_K)\).

The argument includes energy transfer, angular-momentum transfer, and polarization drift. It controls their invariant neighborhood rather than requiring synchronization with one fixed phase trajectory. The particularly small numerical width of the accepted near-Cartan region only affects the finite constants and the eventual smallness threshold for \(r\).

## Actual multi-return perpendicular cocycle

The [thin channel action estimate](spectator-thin-channel-action.md) supplies an actual reference family to which this cone applies over many returns. Fix a diagonal shear circle of energy \(E>0\), and take an exact tetrahedral trajectory with \(b=p_b=0\), total negative-factor energy \(E\), and initial spin-three phase norm comparable to \(r\). For all sufficiently small \(r\), that estimate gives

$$
|\gamma(t)|\asymp r,\qquad
H_w(t)=E+O(r^2),\qquad
|t|\le c r^{-2},
\tag{19}
$$

and successive positive spin-three zero crossings have gaps in a fixed interval \([\tau_-,\tau_+]\). The occupied part stays inside \(K'\) on this whole interval: its shear orbit is unchanged, its spin is radial with a fixed axis, and its radial-spin energy stays \(O(r^2)\)-close to \(E\). A secular phase comparison with one occupied orbit is not required.

At \(b=p_b=0\), parity makes all sixty perpendicular variations an invariant block of the full ninety-dimensional variational equation. Its exact generator is \(A_b(z(t))+R_b(z(t),0,\gamma(t))\). Therefore the same strict inequality (2) holds for every perpendicular variational vector along this actual reference flight. In the tetrahedral family the direct \(c^2b^2\) Hessian vanishes exactly, as established in [tetrahedral feedback](spectator-tetrahedral-feedback.md); the change of the occupied trajectory is already included through \(DQ[R_z]\).

Let \(t_j\) be the successive positive crossings, and let \(\mathcal B_j\) be the perpendicular block of the derivative of the actual Poincaré map from \(t_j\) to \(t_{j+1}\). This block equals the perpendicular variational transfer. Indeed, the reference perpendicular vector field vanishes, so the usual return-time correction contributes zero to the perpendicular output. For

$$
\xi_N=\mathcal B_{N-1}\cdots\mathcal B_0\xi_0,
\qquad
q_{z(t_0)}(\xi_0)>0,
$$

one consequently has

$$
\boxed{
q_{z(t_N)}(\xi_N)
\ge e^{2\beta(t_N-t_0)}
q_{z(t_0)}(\xi_0),\qquad
|\xi_N|
\ge \sqrt{\frac{q_{z(t_0)}(\xi_0)}M}\,
e^{\beta\tau_-N}.
}
\tag{20}
$$

This controls a product of actual return derivatives through \(N\asymp T\) crossings, up to \(T\le c r^{-2}\). It does not rely on summing single-flight \(O(r^2)\) angle errors. Every factor preserves the positive cone because the continuous-time inequality holds between crossings. All perpendicular variations are tangent to the linearized physical constraints along the reference flight, since the perpendicular Hamiltonian and physical moments start at quadratic order in \(b,p_b\).

The reference has \(\zeta=0\), so its many returns do not contradict the nonlinear exit bound. A full trajectory with a nonzero outgoing perpendicular component can shadow it within radius \(Cr\) for time \(T\) only if its initial outgoing amplitude is at most \(C'r e^{-\beta T}\), whenever the interior-cone hypothesis holds. The sufficient shrinking shadow family in the action note is consistent with this necessary selected-direction restriction.

## Repeated return and selected matching

Suppose a trajectory starting in the interior positive cone has a sequence of returns

$$
0=t_0<t_1<\cdots<t_N,
$$

and that the **whole intervening trajectory**, not merely its endpoints, remains in the full normal radius-\(r\) tube and in \(K'\). If its return intervals are bounded below by \(\tau_->0\), then

$$
q(t_N)\ge e^{2\beta\tau_-N}q(0).
$$

Consequently

$$
\boxed{
N\le
\frac1{\beta\tau_-}
\log\left(\sqrt{\frac M{\kappa_0}}\,
\frac r{|\zeta(0)|}\right)
}
\tag{21}
$$

when \(q(0)\ge\kappa_0|\zeta(0)|^2\). A return upper bound is useful for counting existing crossings but is not needed for (21).

At every return the point remains in \(q>0\). Thus any return map defined by such trajectories has empty geometric matching from this outgoing cone to an incoming set contained in \(q<0\). In particular this holds for a sufficiently narrow cone about the occupied selected stable bundle, by (12). Many small coefficient changes do not accumulate into a stable/unstable exchange: the sign barrier (2) holds at every intermediate time.

The hypothesis about the whole intervening trajectory is essential. A path that leaves the fixed normal neighborhood or the certified occupied region can return from outside it; no claim about that exterior part is made.

For the semiclassical scales used in the quantum tube, the purely classical comparison \(r\asymp h^{1/6}\), \(|\zeta(0)|\asymp\sqrt h\) gives

$$
T_{\mathrm{res}}
\le\frac1{3\beta}\log(1/h)+O(1).
\tag{22}
$$

Meanwhile \(r^2T_{\mathrm{res}}=O(h^{1/3}\log(1/h))\to0\), so the occupied-retention condition is automatically satisfied for small \(h\). This is a classical residence bound at those amplitude scales. It is not by itself an Ehrenfest-time quantum propagation estimate.

## Physical constraint and fast fiber

The cone inequality is proved for the full scalar flow before imposing \(H=J=0\), and hence holds on that invariant constraint surface as well.

It is not vacuous on the physical surface. At an occupied characteristic point the accepted map \((H,J_{SO(3)})\) has differential rank four in occupied variables. Choose small normal data with \(J_{SO(6)}=0\), for example a single perpendicular polarization \(b=B\otimes u,\ p_b=P\otimes u\) for a fixed \(u\in\mathbb R^6\). Adding those data changes \(H,J_{SO(3)}\) at quadratic order. The implicit-function theorem restores these four constraints by an occupied displacement \(O(|y|^2)\), while \(J_{SO(6)}\) remains zero. A small nonzero vector in one copy of the selected unstable perpendicular bundle gives such data and remains in the interior positive cone after this correction. Arbitrary normal data with nonzero \(J_{SO(6)}\) cannot be corrected using occupied variables alone; this restriction is needed only for the stated construction of physical examples.

The exact nonlinear unstable fibers have perpendicular coordinate

$$
\zeta=\xi_u+O(|\xi_u|^3)
$$

and occupied displacement \(O(|\xi_u|^2)\); the stable fibers have the analogous expansion with \(\xi_s\). Therefore sufficiently small nonzero points of the unstable fibers lie in \(q>0\), and those of the stable fibers lie in \(q<0\). Formula (2) excludes a connection between these outgoing and incoming local fiber pieces through the stated neighborhood.

Both existing exact fast-fiber families lie in \(c=p_c=0\). A nontrivial tetrahedral spin-three flight is disjoint from them at finite time. The present result additionally controls nearby actual trajectories with all fourteen spin-three phase variables retained, provided they remain in the tube. It does not construct new invariant fibers over those spin-three trajectories.

## Scope

The new conclusion is a strict geometric obstruction to selected outgoing-to-incoming matching inside the certified occupied neighborhood, together with the logarithmic selected-exit bound. It is compatible with repeated thin tetrahedral returns at \(b=p_b=0\), and with small full-normal shadows whose unstable perpendicular width decreases exponentially as the prescribed shadowing time increases.

No control of the full exterior after a fixed normal or occupied boundary has been crossed is obtained. In particular the free-\(c\) exterior has the different perpendicular behavior proved in [tetrahedral perpendicular transport](spectator-tetrahedral-perpendicular-transport.md), and its six physical Gaussian hyperbolic pairs lie in other coordinates. An actual large exterior scattering map could still connect the selected cones; it has not been computed here.

Turning the empty local geometric matching into a quantitative full-fiber quantum estimate requires the actual selected boundary flux, microlocal cutoffs, propagation errors, and graph-domain control. No scalar invariant subspace is substituted for the complete operator, and the unrestricted normal approximate spectrum remains unresolved.
