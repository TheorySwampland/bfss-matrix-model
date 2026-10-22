# Spectator planar canonical indicial geometry

Date: 2026-10-22. Batch: 073. Status: analytic consequences of the accepted full Hessian and the validated actual coupled tail; the new deductions await independent review. No CAPD flight, coefficient enclosure, or earlier spectrum calculation is rerun. The unit [ENTRY](../ENTRY.md) was reread fully.

The complete principal Hessian was already computed in [planar-c escape](spectator-planar-c-escape.md). The new point is its interpretation along the [actual zero-energy, zero-charge connection](spectator-planar-finite-flight.md), with all forty-five positions and momenta retained. The full projective equation has three genuine shear instabilities after the clock is adjusted. In canonical balanced coordinates the same equation has twenty-nine hyperbolic pairs and sixteen elliptic pairs. Projective attraction therefore cannot be substituted for an elliptic transverse quantum Hamiltonian.

## Complete operator and actual tail

Use the accepted [quartic core operator](weighted-quartic-core-operator.md), on its full equivariant Clifford module,

$$
\mathcal K_4=\frac12D^{\mathsf T}GD+V_4(q)+\mathcal F_1(s)+\mathcal F_r(b),
\qquad q=(s,c,a,b),
$$

$$
G=\operatorname{diag}\left(I_5,-\mu I_7,-\frac{3\mu}{2}I_3,\frac12I_{30}\right).
\tag{1}
$$

Thus the scalar kinetic signature is \((35,10)\). No coordinate derivative or momentum has been dropped. The matrix terms are linear in \(s,b\); they have no \(a,c\) term. Their full module is retained. The classical variational equation below is that of the complete scalar symbol \(H=\tfrac12p^{\mathsf T}Gp+V_4\), rather than a compression of the matrix operator to a fermion eigenvector.

Let \((q_0(t),p_0(t))\) be any of the actual attached tails established in batch 069. Fix its true endpoint \(T\), and write

$$
u=T-t,\qquad \tau=-\log(u/u_1),\qquad
Q_0=uq_0,\qquad P_0=u^2Gp_0,
\qquad A=\sqrt{\frac2{3\mu}}.
\tag{2}
$$

Here \(u_1>0\) is a fixed late entry value, so \(\tau=0\) there. The quantified graph construction gives, in all ninety coordinates,

$$
(Q_0,P_0)=(-Ae_c,-Ae_c)+O(u^{1/2}).
\tag{3}
$$

The components outside the twelve-dimensional fixed system are zero on the base solution; they are all allowed in its variational equation. Quartic homogeneity gives the exact full Hessian coefficient

$$
H_\tau:=u^2D^2V_4(q_0(t))=D^2V_4(Q_0(\tau))
=H_*+O(u^{1/2}),\qquad H_*=D^2V_4(Ae_c).
\tag{4}
$$

The sign of the planar ray does not change this Hessian. All mixed Hessian blocks along the actual coupled tail are included in the last term. It is exponentially integrable in \(\tau\).

For physical variations \((y,\pi)=(\delta q,\delta p)\), the complete equation is

$$
\dot y=G\pi,\qquad \dot\pi=-D^2V_4(q_0)y.
\tag{5}
$$

In projective variables \(X=(uy,u^2G\pi)\), it is

$$
X'=\left[
\begin{pmatrix}-I&I\\-GH_*&-2I\end{pmatrix}
+O(e^{-\tau/2})\right]X.
\tag{6}
$$

The [actual-tail indicial note](spectator-planar-tail-indicial.md) supplies a complete leading power basis for (6), including the physical momenta, by a near-identity left conjugacy. For every \(\gamma<1/2\), a suitable late frame satisfies
\(P(\tau)=I+O(e^{-\gamma\tau})\) and \(\Phi(\tau)=P(\tau)e^{\mathcal A_*\tau}C\). The principal matrix is semisimple. Repeated roots and equal-real-part oscillatory groups do not introduce leading Jordan logarithms; subleading resonance terms are permitted.

## Canonical balance

The projective change is not symplectic: at each fixed \(u\), its pulled-back phase form is \(u^3\) times the physical form. Use instead

$$
\xi=u^{-1/2}y,\qquad \eta=u^{1/2}\pi,
\qquad \zeta=\eta+\frac12G^{-1}\xi.
\tag{7}
$$

Both transformations in (7) are symplectic at each fixed time. Direct differentiation of (5) gives

$$
\xi'=G\zeta,\qquad
\zeta'=\left(\frac14G^{-1}-H_\tau\right)\xi.
\tag{8}
$$

Equivalently, the exact time-dependent quadratic generator in \(\tau\) is

$$
K_2(\tau)=\frac12\zeta^{\mathsf T}G\zeta
+\frac12\xi^{\mathsf T}\left(H_\tau-\frac14G^{-1}\right)\xi.
\tag{9}
$$

The term \(-G^{-1}/4\) is essential. It comes from the canonical time-dependent balance and is absent from a configuration-only Hessian test.

If \(g\) is a kinetic eigenvalue and \(h\) the corresponding eigenvalue of \(H_*\), put

$$
\nu^2=\frac14-gh=\ell+\frac94,
\qquad \ell=-gh-2.
\tag{10}
$$

The constant mass normalization \(x=\xi/\sqrt{|g|}\), \(\varpi=\sqrt{|g|}\,\zeta\) gives the principal one-pair generator

$$
K_{2,*}=\frac{\operatorname{sgn}(g)}2
\left(\varpi^2-\nu^2x^2\right).
\tag{11}
$$

This yields the following complete table directly from the accepted Hessian. Every multiplicity is a number of configuration coordinates, hence of canonical pairs.

| Sector | Multiplicity | Kinetic sign | \(\nu^2\) | Canonical type |
| --- | ---: | ---: | ---: | --- |
| Radial \(c\) | 1 | \(-\) | \(25/4\) | Hyperbolic |
| Rotation \(c\) | 3 | \(-\) | \(9/4\) | Hyperbolic |
| Shape \(c\) | 2 | \(-\) | \(-3/20\) | Elliptic |
| Shape \(c\) | 1 | \(-\) | \(-27/20\) | Elliptic |
| Axial shear \(s\) | 1 | \(+\) | \(49/4\) | Hyperbolic |
| Off-axis shear \(s\) | 2 | \(+\) | \(25/4\) | Hyperbolic |
| Planar shear \(s\) | 2 | \(+\) | \(1/4\) | Hyperbolic |
| Planar \(a\) | 2 | \(-\) | \(19/140\) | Hyperbolic |
| Axial \(a\) | 1 | \(-\) | \(-29/140\) | Elliptic |
| Perpendicular \(b\) | 6 | \(+\) | \(21/20\) | Hyperbolic |
| Perpendicular \(b\) | 12 | \(+\) | \(13/20\) | Hyperbolic |
| Perpendicular \(b\) | 12 | \(+\) | \(-11/20\) | Elliptic |

There are twenty-three positive-kinetic and six negative-kinetic hyperbolic pairs. The elliptic pairs are twelve positive-kinetic \(b\) pairs and four negative-kinetic \(c,a\) pairs. In particular,

$$
\boxed{29\text{ hyperbolic pairs}+16\text{ elliptic pairs}=45\text{ pairs}.}
\tag{12}
$$

For the pure principal equation, the projective exponent, physical coordinate exponent, and balanced exponent are related by

$$
\lambda=-\frac32\pm\nu,\qquad
\beta=-1-\lambda=\frac12\mp\nu,\qquad
\lambda_{\rm bal}=\lambda+\frac32=\pm\nu.
\tag{13}
$$

The same leading indices hold along the actual tail, in the asymptotic frames furnished by (6). For example, the six perpendicular pairs with \(\nu=\sqrt{105}/10\) have two negative projective exponents, but one positive balanced exponent. Their more slowly decaying projective mode has physical position of order \(u^{1/2-\sqrt{105}/10}\), which diverges. A projectively stable pair is therefore not necessarily an elliptic pair, or even a bounded physical position pair. The planar-shear index \(\beta=0\) has a vanishing leading momentum coefficient; only the full phase asymptotic in the companion note is asserted for that case.

## Three-dimensional expansion

Let \(S(\tau,0)\) be the exact symplectic fundamental matrix of (8), with any fixed finite entry frame. The scalar factor relating (7) to (6), followed by the constant momentum shear, shifts every exponent by \(3/2\) and preserves the near-identity left-conjugacy statement. Consequently

$$
S(\tau,0)=P_{\rm bal}(\tau)e^{\mathcal B_*\tau}C_{\rm bal},
\qquad
\sup_{\tau\ge0}\left(\|P_{\rm bal}\|+\|P_{\rm bal}^{-1}\|\right)<\infty.
\tag{14}
$$

The fixed matrix \(\mathcal B_*\) is semisimple and has real hyperbolic rates \(\pm\nu\), and imaginary elliptic rates. Its largest rate is \(7/2\); there are at least two independent rates \(5/2\) in the off-axis shear sector. Therefore constants \(c,C>0\), depending on the chosen actual tail and finite entry but not on \(\tau\), satisfy

$$
\|S(\tau,0)\|\le Ce^{7\tau/2},
\qquad
ce^{17\tau/2}\le
\|\Lambda^3S(\tau,0)\|
\le Ce^{17\tau/2}.
\tag{15}
$$

For the Euclidean singular values, \(\|\Lambda^3S\|=s_1s_2s_3\). These bounds follow by taking exterior powers in (14); they do not require a convergent interaction-picture matrix \(e^{-\mathcal B_*\tau}S\). That latter matrix can fail to converge because hyperbolic conjugation amplifies decaying off-diagonal corrections.

The three directions needed for the lower bound can be chosen in axial and off-axis shear. They survive the time/energy and rotational reductions described below. Thus their rates are not artifacts of the radial clock or a choice of physical orientation. Equation (15) is a statement about the exact quadratic classical propagator. It does not itself provide a nonlinear quantum approximation over an arbitrarily long \(\tau\) interval.

## Constraint and projective scope

The complete [constraint-slice calculation](spectator-planar-constraint-slice.md) makes the distinction between the full phase space, a linear symplectic slice, and a singular reduced space precise. In projective variables the accepted principal count is \(83\) stable, \(3\) rotational center, and \(4\) unstable real dimensions. The unstable roots are the radial clock \(+1\), two off-axis shear roots \(+1\), and the axial shear root \(+2\).

On \(\delta H=\delta J_{SO(3)}=0\), quotienting by physical time translation and the three rotations removes the radial pair and the three rotational pairs. Along the coupled tail these are transported, slaved directions, not coordinate entries set to zero. The resulting eighty-two-dimensional symplectic variation has \(79\) projectively stable and \(3\) unstable directions. In canonical terms it has twenty-five hyperbolic and sixteen elliptic pairs.

The actual 069 trajectory has only one spatial perpendicular row. Its \(SO(6)\) stabilizer is \(SO(5)\), and \(dJ_{SO(6)}\) has rank five, not fifteen. The joint physical moment differential has rank eight, and adding energy raises the rank to nine. These ranks hold along the entire finite connected orbit: equivariant flow preserves the point stabilizer, and a Hamilton field tangent to a compact group orbit would generate a relative equilibrium rather than the proved escape. The five effective charge/rotation pairs are the active \(O_{12}\) oscillators in the other spatial rows. Their removal leaves a seventy-two-dimensional linear symplectic slice, with \(69\) projectively stable and \(3\) unstable directions, or twenty-five hyperbolic and eleven elliptic canonical pairs.

This seventy-two-dimensional slice is not the full smooth reduced phase space. A residual \(SO(5)\) acts on a forty-dimensional symplectic normal space and still has a quadratic zero-moment constraint. The fixed-isotropy rank-one stratum has dimension thirty-two after energy/time and rotation reduction, with ten hyperbolic and six elliptic pairs. Nearby generic points have a fifty-two-dimensional principal reduced space. The singular cone between them cannot be replaced by an unconstrained seventy-two-dimensional scalar quantum channel.

In particular, after the clock and rotations have been dealt with, the three shear departures remain real physical instabilities. The attached planar tail and its escape manifold are not an open attracting projective channel. These classical constraint statements also do not replace the inherited equivariance and full Clifford module of (1) by a different quantum domain.

A fixed late section \(|c|=R\) is transverse to Hamiltonian time and implements that time reduction on \(H=0\). Homogeneous dilation is a different operation on a coupled trajectory and rescales the symplectic form; it must not be removed again as an additional canonical gauge direction. Since \(|c|=A/u+O(u^{-1/2})\), using \(\log |c|\) instead of \(\tau\) does not alter the leading indicial powers in the resulting transported normal frame.

## Regular finite cap

There are nevertheless generic regular \(H=J=0\) points arbitrarily close to the validated trajectory at its finite common cap \(t_*=54.1323\). This fact is useful for a finite quantum localization and does not assert that those nearby trajectories remain attached at infinity.

The accepted [whole-family interval output](spectator-capd-small-parameter-box-069.txt) gives at this cap

$$
b<-0.221,\qquad \dot z>40,\qquad
r<-317.60,\qquad \dot r<-8.35\times10^4,\qquad
|h|<0.067,\qquad |\dot h|<10.
\tag{16}
$$

The spin-three profile has the harmonic polynomial

$$
f=x_1\bigl[\alpha x_1^2+3d x_2^2-3(\alpha+d)x_3^2\bigr],
\quad
\alpha=\frac r2+\frac{3h}{\sqrt{60}},
\quad
 d=-\frac r2+\frac h{\sqrt{60}}.
\tag{17}
$$

The three infinitesimal rotation polynomials have distinct parity characters. The first is \(-6(\alpha+2d)x_1x_2x_3\); the other two are nonzero whenever \((\alpha,d)\ne0\). Since (16) implies
\(\alpha+2d=-r/2+5h/\sqrt{60}>158.7\), these generators are independent. Thus the spin-three configuration has no infinitesimal rotational stabilizer at this actual finite cap.

Write the perpendicular position and momentum matrices as
\(B_0=\beta n\otimes E_1\),
\(P_{B,0}=\pi n\otimes E_1\), where \(E_1=O_{12}\), \(\beta\ne0\), and \(\pi=2\dot\beta\). Put \(\lambda=\pi/\beta\). Choose orthonormal spatial vectors \(n,n_2,\ldots,n_5\) and an orthonormal color basis \(E_1,\ldots,E_5\), and prescribe

$$
B_\varepsilon=\beta n\otimes E_1
+\varepsilon\sum_{j=2}^5n_j\otimes E_j,
\qquad P_{B,\varepsilon}=\lambda B_\varepsilon.
\tag{18}
$$

For every nonzero sufficiently small \(\varepsilon\), the position matrix has rank five. Both its \(SO(6)\) moment and its contribution to the \(SO(3)\) moment vanish exactly: the spatial moment matrix is symmetric, and each color momentum is proportional to its position. Keep the other positions fixed. Correct the small energy change by varying \(p_z\) along the existing spin-one axis. This leaves all moments zero, while
\(\partial H/\partial p_z=\dot z>40\) at the unperturbed point. The implicit-function theorem gives an exact small energy correction.

At these perturbed points the joint \(SO(3)\times SO(6)\) configuration action is locally free: the cubic first forces the infinitesimal \(SO(3)\) generator to vanish, then the rank-five matrix forces the \(SO(6)\) generator to vanish. Hence the moment differential has rank eighteen. Moreover (16) gives \(\dot{|c|}>0\); every rotation tangent preserves \(|c|\). Thus the Hamilton vector field is not a rotation tangent and

$$
\operatorname{rank}d(H,J_{SO(3)},J_{SO(6)})=19.
\tag{19}
$$

Finite-time continuous dependence and the inverse finite flow transport these points to arbitrarily close regular initial data, with trajectories remaining close on the fixed compact flight interval. If a neighboring exterior radius is used as a cap, its crossing is transverse. None of these finite statements asserts membership in the codimension-three escape manifold, an open basin at the infinite endpoint, or a quantum boundary condition there.
