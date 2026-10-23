# BFSS axial port flight

Date: 2026-10-23. Batch: 085. Status: one bounded unaveraged BFSS flight from a nonlinear canonically matched representative of an already constructed axial source port. The unit [ENTRY](../ENTRY.md) was reread in full. Inputs are the accepted [physical source family](spectator-planar-logarithmic-quantum-itinerary.md), [oscillatory normal port](spectator-planar-oscillatory-channel.md), and [exact positive-kinetic factor](bfss-axial-cubic-factor.md). The new [canonical launch derivation](bfss-axial-port-canonical-lift.md) fixes the section map and its omitted orders. No previous flight, return certificate, or sixth-cell computation is repeated.

The specified representative makes a finite excursion close to the commuting line \(c=0,\ b=\sqrt2a\), then returns. In the single floating-point run it crosses matrix radius three outward at time \(52.95218425\), attains radius \(5.64197957\) at time \(58.44424403\), and crosses radius three inward at time \(63.87605532\). This observation concerns a finite-amplitude BFSS representative. It is not an interval-certified conclusion, an asymptotic boundedness assertion, or a conclusion for the unknown canonical launch correction.

## Specified source and unit

The accepted physical source construction allows an exact direction \(\eta_0\) anywhere in

$$
I=[-24/25,-37/40].
\tag{1}
$$

Choose the exact member \(\eta_0=-93/100\). This specifies a member of that existing source family; it is not identified with the distinguished batch-078 direction, which is known through an enclosing interval. In the mass-one shear/cubic coordinates, the chosen zero-energy outgoing normal port is

$$
Q_s=\delta,\quad Q_c=0,\qquad
P_s=\eta_0\delta^2,\qquad
P_c=-\frac{\sqrt{\eta_0^2+\kappa/2}}{\sqrt\mu}\,\delta^2.
\tag{2}
$$

Its cubic slow velocity is \(-\mu P_c>0\). The negative physical cubic momentum at the fast turning phase is intentional: instantaneous Cartesian velocity differs from averaged cubic velocity. The exact relation

$$
\frac12P_s^2-\frac\mu2P_c^2+\frac\kappa4Q_s^4=0
\tag{3}
$$

fixes the port energy; the cubic momentum is not independently tuned for the BFSS run.

Use principal BFSS energy one and fast turning phase zero. Thus

$$
A=3^{-1/4},\qquad \delta=1/16.
\tag{4}
$$

Time below is the time of the unaveraged bosonic BFSS Hamiltonian \(\tfrac12\sum_I\operatorname{Tr}\Pi_I^2+V(X)\) at that energy. Radius is the original matrix norm in those energy-one variables,

$$
\mathcal R=\left(\sum_I\operatorname{Tr}X_I^2\right)^{1/2}
=\sqrt{4a^2+b^2+2c^2}=\sqrt{6r^2+s^2+b^2}.
\tag{5}
$$

It is not the radius \(L\) in the homogeneous normal coordinate. The principal breathing orbit has \(\mathcal R\le\sqrt6A\simeq1.86121\). At original energy \(E\), the same scalar trajectory has

$$
X_{\rm phys}=E^{1/4}X,\qquad
\Pi_{\rm phys}=E^{1/2}\Pi,\qquad
t_{\rm phys}=E^{-1/4}t,\qquad
\mathcal R_{\rm phys}=E^{1/4}\mathcal R.
\tag{6}
$$

## Exact representative of the canonical launch

Define \(U=(-\partial_t^2)^\dagger q\) at unit breathing amplitude and

$$
\alpha=\frac{\sqrt3}{2}U(0)\simeq0.5790627782706609,
\qquad \beta=\frac5{\sqrt3}.
\tag{7}
$$

The nonlinear canonical calculation gives the second-order turning-section position map

$$
s=x+\frac\alpha A x^2-\frac5{2\sqrt3A}y^2,\qquad
b=\left(1+\frac\beta A x\right)y.
\tag{8}
$$

Use this polynomial map exactly to define the representative. Its cotangent lift is canonical on the section. At \(y=0\), its momenta are

$$
p_s=\frac{P_s}{1+2\alpha x/A},\qquad
p_b=\frac{P_c}{1+\beta x/A}.
\tag{9}
$$

These corrections follow from the full cubic homological generator, including its momentum terms. Taking \(p_s=P_s\) and \(p_b=P_c\) would omit required terms of weighted order three.

Set \(p_r=0\), \(x=\delta\), and choose the unique positive solution of

$$
3r^4+\frac{rs^3}{2\sqrt3}+\frac{s^4}{16}
+\frac12p_s^2+\frac12p_b^2=1.
\tag{10}
$$

For this positive \(s\), the left side is strictly increasing in \(r>0\). Equation (10) defines an exactly energy-one point before numerical representation. Although the cubic Floquet section matrix is identity at phase zero, its time derivative is not; its fixed-action radial lift contains \(-(1+\mu)P_c^2/(24A^3)\). An arbitrary substitution \(r=A\) would omit that incidence and the cubic radial correction. The energy solve retains their effect in combination with the remaining section terms.

The resulting section data are

$$
\begin{aligned}
r&\simeq0.7598201819566733,&
s&\simeq0.06547691200918003,& b&=0,\\
p_r&=0,&
p_s&\simeq-0.0033168458374086235,&
p_b&\simeq-0.0051752924157613634.
\end{aligned}
\tag{11}
$$

The original exact-factor coordinates and velocities follow from

$$
a=r+s/\sqrt{12},\quad c=r-2s/\sqrt{12},\qquad
\dot a=p_s/\sqrt{12},\quad
\dot c=-2p_s/\sqrt{12},\quad \dot b=p_b.
\tag{12}
$$

In the order \((a,b,c,\dot a,\dot b,\dot c)\), they are approximately

$$
\bigl(0.7787217383437761,\ 0,\ 0.7220170691824678,
-0.0009574909185441793,\ -0.0051752924157613634,\
0.0019149818370883585\bigr).
\tag{13}
$$

The companion derivation gives the matching orders

$$
\Delta Q=O(\delta^3),\qquad
\Delta P=O(\delta^4),\qquad
\Delta I=O(\delta^6),\qquad
\Delta\theta=O(\delta^4).
\tag{14}
$$

The action estimate uses the accepted full averaged scalar form \(H=h_0(I)+H_4+O_{\rm w}(6)\), the absence of weight-five scalar terms, and the displayed chart matching. Exact total energy alone would not prove it. Prescription (8)–(10) fixes a choice of higher terms instead of claiming those terms have been computed. The constants and leading omitted coefficients in (14) are not numerically bounded; the run does not identify the entire physical Poisson germ with one exact Cartesian point.

## One bounded flight

Integrate the original factor equations

$$
\ddot a=-a(a^2+c^2-b^2/2),\qquad
\ddot b=b(2a^2-b^2-4c^2),\qquad
\ddot c=-2c(a^2+b^2)
\tag{15}
$$

on the predetermined horizon \(0\le t\le8/\delta=128\). The [executed source](bfss-axial-port-flight.py) uses DOP853, relative tolerance \(2\cdot10^{-12}\), absolute tolerance \(2\cdot10^{-14}\), and maximum step \(0.025\). It took 5,121 accepted steps. No second trajectory, coefficient scan, different launch direction, or repeated earlier certificate was used.

The [complete record](bfss-axial-port-flight.json) contains the launch, event states, final state, 129 coarsened trajectory samples, and numerical diagnostics. Dense output at 12,801 times gives

$$
\max_{\rm sampled}|H-1|<3.40\cdot10^{-13}.
\tag{16}
$$

The original matrix Gauss and spatial charge formulas evaluate to zero on 101 sampled states. They vanish identically on this exact factor by the established algebraic result, independently of the numerical check. Small sampled energy error is a conservation diagnostic, not a validated trajectory-error bound.

The first excursion beyond matrix radius three has the following event data. Here \(d_+\) is the mass-metric distance to \(c=0,b=\sqrt2a\).

| Event | BFSS time | \(\mathcal R\) | \(\dot{\mathcal R}\) | \(d_+/\mathcal R\) |
| --- | ---: | ---: | ---: | ---: |
| Outward radius-three crossing | 52.95218425 | 3 | 1.00137478 | 0.06906072 |
| Radius maximum | 58.44424403 | 5.64197957 | 0 | 0.03949491 |
| Inward radius-three crossing | 63.87605532 | 3 | −1.01052761 | 0.09323300 |

The largest observed radius on the entire horizon is this first maximum. Later excursions cross radius three outward/inward at approximately \((97.59643,100.65671)\) and \((109.60194,113.17001)\), near the other commuting line \(a=b=0\). At terminal time \(128\), \(\mathcal R\simeq2.76582656\) and \(\dot{\mathcal R}\simeq1.15114148\). The fixed horizon ends during outward motion; it is not a stopping rule chosen at a favorable return and does not establish eventual confinement.

## Exact valley coordinate

The finite return has a concrete transverse mechanism in the original positive-kinetic polynomial. Near \(c=0,b=\sqrt2a\), introduce mass-orthonormal coordinates

$$
u=\frac{4a+\sqrt2b}{\sqrt6},\qquad
v=\frac{-2a+\sqrt2b}{\sqrt3},\qquad
w=\sqrt2c.
\tag{17}
$$

The kinetic energy is \((\dot u^2+\dot v^2+\dot w^2)/2\), \(\mathcal R^2=u^2+v^2+w^2\), and \(d_+^2=v^2+w^2\). Substitution in the exact potential gives

$$
\boxed{
V=\frac{u^2}{2}(v^2+w^2)
+\frac{u}{2\sqrt2}v(v^2+2w^2)
+\frac{v^4}{16}+\frac34v^2w^2.
}
\tag{18}
$$

In particular, the exact longitudinal acceleration is

$$
\ddot u=-\left(u+\frac{v}{2\sqrt2}\right)v^2
-\left(u+\frac{v}{\sqrt2}\right)w^2.
\tag{19}
$$

For \(u<0\) and \(|v|<\sqrt2|u|\), it points inward whenever the transverse displacement is nonzero. This sign alone does not prove a future turn: it supplies no positive lower bound on the integrated transverse force.

The harmonic transverse action diagnostic is

$$
\mathcal I_\perp^{(2)}
=\frac{\dot v^2+\dot w^2+u^2(v^2+w^2)}{2|u|}.
\tag{20}
$$

Applying (17)–(20) to the three archived event states gives approximately \(0.17650344\), \(0.17986576\), and \(0.17180661\), respectively. Their longitudinal coordinates are \(-2.99283738\), \(-5.63757753\), and \(-2.98693295\); their longitudinal velocities are \(-0.98133861\), \(0.00428285\), and \(0.98779311\). The radius maximum and longitudinal turning time need not coincide. These values use the one recorded flight, without another integration.

The excursion is consistent with nonzero transverse oscillator action transferring energy into the \(|u|\)-dependent transverse frequency. No conservation or adiabatic bound for (20) is asserted. This finite-amplitude mechanism is separate from the sign of the configuration-only sixth normal coefficient.

## Launch error and quantum scope

The relative error in balanced normal port coordinates is \(O(\delta^2)\): divide the first two errors in (14) by \(\delta\) and \(\delta^2\), respectively. For core parameter \(\hbar\), normal radius \(L\), and native normal-annulus parameter \(L^{-3}\),

$$
\delta=\hbar^{1/3}L,\qquad
\frac{\text{center error}}{\text{coherent width}}
=O(\delta^2L^{3/2}),\qquad
\frac{\Delta I}{\hbar}=O(\delta^6/\hbar).
\tag{21}
$$

Both expressions tend to zero inside the previously established sufficient window \(L=o(\hbar^{-2/15})\). This matches the representative to the normal source center at the stated local orders. It does not control those errors after the trajectory reaches finite BFSS displacement. Even on a fixed finite horizon, continuous dependence supplies a useful comparison only after the omitted launch error and a suitable variational bound are known. Neither numerical bound is computed here, so the observed return is not transferred to all canonical representatives or to the distinguished direction.

The source field retains its full rest output, all forty-five normal variables, physical orbit covariance, and complete Clifford transport. The three-amplitude bosonic factor supplies a central scalar characteristic, not a reducing quantum Hilbert subspace. A returned central trajectory does not determine the complete returning Poisson amplitude, remove independent side input, or cancel endpoint current. Continuation of the actual physical germ still requires its higher canonical lift, transverse propagation, matrix transport, and complete source matching.

The new result is an explicit constrained launch and a bounded finite-return probe in the unaveraged BFSS equations. Asymptotic valley escape, asymptotic boundedness, stability under the unresolved launch correction, and the original positive-point-spectrum question remain open.
