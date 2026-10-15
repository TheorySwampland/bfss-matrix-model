# Global return of the central outgoing branch

Date: 2026-10-16. Batch: 050. Status: exact identification of the constrained global continuation, a new exact fixed-momentum obstruction in the companion reduction, and one focused floating-point continuation of the actual outgoing manifold. The numerical manifold point and return are not interval-certified. The unit [ENTRY](../ENTRY.md) was read in full.

The accepted [physical fixed-section detector](nonlinear-stationary-physical-detector.md) reaches a small fixed section of the [exact central outgoing Lagrangian](exact-periodic-outgoing-eikonal.md). Its continuation stays in the full scalar BFSS invariant subsystem below. It cannot scatter one way down a commuting channel. The new computation selects a point on that same manifold and follows its first excursion beyond $|d|=1$ back to the center; it does not seed a different small-action trajectory.

## Exact continuation and channel geometry

In the notation of [mixed polarization](nonlinear-mixed-polarization.md), the central branch has

$$
X_i=xT_i\quad(i=1,2,3),\qquad X_4=dD,\quad X_5=dE,
$$

$$
H=\frac{p_x^2}{12}+\frac{p_d^2}{8}+3x^4+12x^2d^2,
\qquad p_x=6\dot x,\quad p_d=4\dot d,
\tag{1}
$$

$$
\ddot x=-2x^3-4xd^2,\qquad \ddot d=-6x^2d.
\tag{2}
$$

These are the exact restricted equations of the nine-matrix principal Hamiltonian. All Gauss and ordinary angular momenta vanish identically. The smooth canonical changes in the local eikonal construction do not alter this invariant subset or its moment map. Thus the energy, constraints, and global flow in (1) are fixed before continuing the local branch.

Every trajectory of its nontrivial outgoing manifold has $x\not\equiv0$ and $d\not\equiv0$: its past limit is the nonzero breathing orbit, while its outgoing normal displacement is nonzero. The exact [turnaround theorem](nonlinear-valley-turnaround.md) therefore applies to every such trajectory. Each outward signed-$d$ excursion turns in finite time and subsequently crosses $d=0$. The crossings repeat indefinitely, with no finite-time accumulation. This statement applies to the true periodic outgoing graph, not only to the earlier finite-order seeds. It permits unbounded successive excursion heights; it excludes a trajectory with $d(t)\to\pm\infty$.

The channel reached by large $|d|$ in this slice is also specific. At $x=0$, the three color eigenvalue positions in the $(4,5)$ plane are

$$
\left(d,\frac d{\sqrt3}\right),\qquad
\left(-d,\frac d{\sqrt3}\right),\qquad
\left(0,-\frac{2d}{\sqrt3}\right).
\tag{3}
$$

All three pairwise distances equal $2|d|$. Bounded energy forces $|x|=O(|d|^{-1})$ along a hypothetical large excursion, so the same equilateral configuration controls its leading commuting geometry. A binary channel would require one pair distance small relative to the other two; (3) excludes that limit within this exact invariant family. A connection to a binary channel must leave this symmetry class.

The turning of $d$ does not alone prove a caustic of the full two-dimensional Lagrangian projection. At a turn, the determinant of its configuration projection also involves the derivative with respect to the orbit label. That Jacobi field has not been evaluated here. What fails at the turn is a global use of signed $d$ as an increasing propagation coordinate.

## Fixed original angular momentum

The new [equal-spin reduction](rotating-equal-spin-reduction.md) retains nonzero conserved ordinary momenta in an exact larger family. With $z=a+ib$, $w=c+ie$, set

$$
X_{2i-1}=aT_i,\quad X_{2i}=bT_i\quad(i=1,2,3),
\qquad X_7=cD-eE,\quad X_8=eD+cE.
\tag{4}
$$

Gauss still vanishes. The only angular components are $(L_{12},L_{34},L_{56},L_{78})=(\ell,\ell,\ell,m)$. Fixing these exact first integrals gives

$$
H_{\ell,m}=
\frac{p_x^2}{12}+\frac{p_d^2}{8}
+\frac{3\ell^2}{4x^2}+\frac{m^2}{8d^2}
+3x^4+12x^2d^2.
\tag{5}
$$

For $\ell\ne0$,

$$
H_{\ell,m}\ge
\frac{3\ell^2}{4x^2}+12x^2d^2
\ge6|\ell d|.
\tag{6}
$$

Thus this exact fixed-momentum family has a compact energy shell. For $m=0$, a positive outward leg also returns to $d=0$ within a time smaller than $\pi\sqrt{2H}/(3|\ell|)$. The companion proves the full matrix closure, all angular constraints, and these bounds.

The principal central graph is the $\ell=m=0$ member. The fixed quantum ordinary representation is not a classical orbit with an order-one scaled angular momentum: under $X=\mathcal E^{1/4}Y$, $P=\mathcal E^{1/2}\Pi$, $h=\mathcal E^{-3/4}$, the momentum relation is

$$
L_{\rm scaled}=hL_{\rm original}.
\tag{7}
$$

The representation and finite Clifford angular matrices remain in the subprincipal transport used by the detector. Even an auxiliary classical choice $\ell=h\ell_0\ne0$ gives only a separation bound of order $h^{-1}$ in scaled coordinates. In original units, at energy $\mathcal E$ and fixed $\ell_0$,

$$
|d_{\rm original}|\le\frac{\mathcal E}{6|\ell_0|},
\qquad
T_{\rm return}\le\frac{\pi\sqrt{2\mathcal E}}{3|\ell_0|}.
\tag{8}
$$

These are exact classical bounds for (4), not uniform confinement of the quantum state. The nonzero-$\ell$ active radius avoids its collapse, and its transverse variational equation differs from that of the zero-spin breathing orbit. No unchanged finite-$\ell$ outgoing manifold is presumed.

## Selecting the same outgoing manifold

For the new focused computation set $H=3$, so the breathing amplitude is one. Homogeneity transfers the calculation to any positive principal energy. The local exact graph has, with $r=2b$ and $p_r=p_b/2$,

$$
p_r=\frac{2r^2}{\sqrt{21}}+r^3W(\theta,r),
\qquad \dot r=\frac{r^2}{\sqrt{21}}(1+O(r)).
\tag{9}
$$

The graph is the locally unique smooth outgoing graph supplied by the parabolic invariant-manifold construction. The following pullback procedure identifies it without numerically inserting a higher Taylor series for $W$.

At a positive maximum of $x$, choose a small $b>0$ and the exact-energy physical seed

$$
d_0=\frac2{\sqrt{21}}b^2,\qquad \dot d_0=-2b,
\qquad \dot x_0=0,
$$

$$
x_0=
\left[-2d_0^2+
\sqrt{4d_0^4+1-\frac23\dot d_0^2}\right]^{1/2}.
\tag{10}
$$

Equation (10) imposes $H=3$ exactly. Its leading outgoing Floquet slope agrees with (9), while its bounded next coefficient need not equal the exact graph. Propagate the complete equations (2), and vary $b$ so that the $n$th downward crossing of $x=0$ has $d=-\delta_*$, with $\delta_*=0.08$. The other section conditions are $\dot x<0$ and $H=3$. This selects a fixed physical section point as $n$ increases, rather than comparing trajectories at different outgoing phases.

The local graph equation explains convergence to the same manifold. In its blown-up coordinate $w=(p_r-2r^2/\sqrt{21})/r^3$, let $\Delta=w-W(\theta,r)$. Subtracting the invariant graph equation from the exact system gives, for bounded $w$ in the local cone,

$$
\frac{d\Delta}{dt}
=\left(-\frac{5r}{\sqrt{21}}+O(r^2)\right)\Delta,
\qquad
\frac{d\log r}{dt}=\frac r{\sqrt{21}}+O(r^2).
\tag{11}
$$

Consequently, while the trajectory remains in that cone,

$$
|\Delta(r_*)|
\le C\left(\frac{r_{\rm initial}}{r_*}\right)^5
|\Delta(r_{\rm initial})|.
\tag{12}
$$

The constant is uniform as the initial radius tends to zero at fixed sufficiently small $r_*$. The physical seed has bounded $\Delta$, and its initial radius tends to zero in the shooting sequence. On a section inside that established local chart, the nonsingular projection transfers (12) to its remaining velocity coordinate. Subsequent finite flow preserves convergence wherever its section remains transverse. This is the limiting manifold construction underlying the numerical procedure. For the chosen numerical section $\delta_*=0.08$, the computation observes that convergence and transversality; it does not supply a certified chart radius, a numerical bound for the constant in (12), or interval enclosures of the shooting roots.

## Focused continuation

The consolidated reproducible source is [central-branch-continuation.py](central-branch-continuation.py), invoked with `uv run --with numpy --with scipy python research/bfss-higher-rank-excited-states/work/central-branch-continuation.py`. The [saved numerical output](central-branch-continuation.json) records the completed local shooting and continuation runs from which it was consolidated; the integration was not rerun during source formatting. The calculation uses DOP853 at relative tolerance $2\times10^{-13}$ and absolute tolerance $2\times10^{-15}$. The local maximum step is $0.10$; continuation beyond the fixed section uses $0.04$.

The local shooting data are:

| Number of downward crossings $n$ | Initial $b$ | $\dot d$ at $x=0$, $d=-0.08$ |
| --- | --- | --- |
| 8 | 0.0343867921664 | $-0.00557418577703$ |
| 16 | 0.0211036558846 | $-0.00557493158462$ |
| 32 | 0.0119046121756 | $-0.00557497230876$ |
| 64 | 0.00635978919847 | $-0.00557497363290$ |
| 128 | 0.00329256299856 | $-0.00557497366393$ |

The last two values differ by approximately $3.1\times10^{-11}$. Before the global continuation, impose $x=0$, $d=-0.08$ exactly and reset only $\dot x=-\sqrt{1-2\dot d^2/3}$ to remove accumulated energy drift. The departure of the $n=128$ local computation from energy three was $1.3\times10^{-11}$.

Measure time from this fixed section. Follow the first outward crossing of $|d|=1$, its next turn, and its next central crossing. This is one specified excursion, not a search over initial phases or later high excursions.

| Local approximation $n$ | Time at outward $d=-1$ | Turning height | Time at next $d=0$ |
| --- | --- | --- | --- |
| 32 | 26.863972465 | $-1.007517551$ | 28.816714981 |
| 64 | 26.863969190 | $-1.007518052$ | 28.816716395 |
| 128 | 26.863969113 | $-1.007518064$ | 28.816716428 |

The final continuation has turning time $26.968424472$. Its returning physical state is approximately

$$
(x,\dot x,d,\dot d)
=(0.755104927,\ 0.447619128,\ 0,\ 0.843677618).
\tag{13}
$$

The largest measured energy drift before that return is below $8\times10^{-13}$. These figures illustrate convergence and specify the computation; they are not certified decimal digits of the exact graph trajectory. The robust observed event is the finite return near the values in (13). The exact theorem already guarantees return for every nonaxial branch trajectory, independently of this calculation.

There is a useful branch-specific change in section geometry. In the fixed canonical Weber coordinate of [the unstable-section analysis](breathing-unstable-section.md),

$$
J_W(x,p_x)=A_3x^2-xp_x+\frac{p_x^2}{2A_3},
\qquad A_3=\frac{12}{\pi}\Gamma(3/4)^2(3/8)^{1/4}.
\tag{14}
$$

The return (13) gives

$$
J_W\simeq1.33479934,
\qquad \frac{4\sqrt2\,3^{3/2}}{3J_W^2}\simeq5.49925232.
\tag{15}
$$

The breathing endpoint has inverse-square coordinate $0.4863199145$, and its local outgoing germ initially moves to smaller values. Thus the exact finite intermediate dynamics can reverse that local tendency and move the same branch toward the small-action region. Equation (15) is a numerical finite bridge. It does not supply the sufficiently large inverse-action threshold, a spanning phase arc, or the uniform thin-curve bounds required to attach the [nested-return construction](mixed-polarization-nested-return.md) to this unstable manifold.

## Exact intermediate gate

The companion [diagonal hyperbolic gate](diagonal-hyperbolic-gate.md) identifies a second exact periodic orbit that a global continuation can test. Set $x=q+2y$, $d=q-3y$, $P_q=p_x+p_d$, $P_y=2p_x-3p_d$. Then the complete Hamiltonian is

$$
H=\frac{P_q^2}{20}+\frac{P_y^2}{120}
+15q^4-60q^2y^2+240qy^3+480y^4.
\tag{16}
$$

The diagonal $y=P_y=0$ is an exact periodic orbit, with $\ddot q=-6q^3$. Its transverse equation is $\ddot Y=2q(t)^2Y$. The companion solves that equation through a hypergeometric connection and obtains the exact full-period unstable multiplier

$$
\Lambda=(m+\sqrt{m^2-1})^2\simeq17.4018258914,
\qquad m=\sqrt2\cosh(\pi\sqrt{15}/12),
\tag{17}
$$

independent of energy. This supplies an actual hyperbolic object in the intermediate region, rather than an extrapolation of either the breathing or large-valley normal form.

On $q=0$, $P_q>0$, its local stable curve is $P_y=\sigma_H(y)$, with explicitly determined negative slope at zero. A finite image of an arc of the true breathing outgoing manifold that stays in this local box and changes the sign of

$$
2p_x-3p_d-\sigma_H((x-d)/5),
\qquad 3x+2d=0,
\tag{18}
$$

would contain a heteroclinic connection to the diagonal orbit. Its full stable graph, not only its tangent slope, is required for that test. Neither the computation above nor the companion asserts such an intersection. A connection would give another bounded forward alternative and a quantitative logarithmic residence time near the gate; it would not establish a radiation path.

## Consequence for the spectral task

The accepted bright-frame response has now reached a classically returning symmetric corridor. Its central trajectory does not itself supply a one-way radiation path or a binary channel. At fixed nonzero equal orbital spin, the exact invariant extension is even confined by (6), with the nonuniform original scales (8). The full transverse physical packet can leave this symmetry family, so these conclusions are not a quantum confinement theorem.

To convert the fixed-section response into global radiation one still needs a physical coupling out of this corridor, or a quantitative quantum return-and-channel calculation. Reflected amplitude can interfere with later outgoing amplitude; the nonzero local outgoing detector does not exclude that mechanism in an exact eigenstate. No positive point eigenvalue, resonance, real-boundary width, or exclusion of eigenstates follows from the present continuation.
