# Collision-free pair geometry

Date: 2026-10-14. Status: an exact outgoing trajectory in the scalar long-pair graph, at zero total angular momentum, with a uniform positive lower bound on every color separation. It begins at a generic unequal-spacing Euler contact of the triangle graph. This removes the internal collision of the symmetric pilot from this particular comparison geometry; it does not replace the actual SU(2) Hamiltonian by the scalar graph or prove a BFSS radiation theorem. The deductions await independent review.

The unit [ENTRY](../ENTRY.md) was read in full on continuing the exploration. This is a new construction from the [resonant channel geometry](resonant-triangle-channel.md). It uses no numerical periodic-orbit premise and no imported classical existence result beyond the elementary local ODE theorem for smooth forces away from collisions.

## Jacobi datum

For three center-of-mass-free centers with endpoints labeled 1 and 3, use orthonormal Jacobi coordinates

$$
q=\frac{c_1-c_3}{\sqrt2},\qquad
y=\sqrt6\,\frac{c_1+c_3}{2},
$$

so

$$
c_1=\frac y{\sqrt6}+\frac q{\sqrt2},\qquad
c_3=\frac y{\sqrt6}-\frac q{\sqrt2},\qquad
c_2=-\frac{2y}{\sqrt6}.
\tag{1}
$$

Choose orthonormal spatial vectors $e,\eta\in\mathbb R^9$. At normalized graph time zero, set

$$
\boxed{
q_0=-e,\quad p_{q,0}=\frac14\eta,
\qquad y_0=\frac14e,\quad p_{y,0}=3e+\eta.
}
\tag{2}
$$

All omitted spatial components vanish. The total angular tensor is exactly

$$
J=q_0\wedge p_{q,0}+y_0\wedge p_{y,0}
=-\frac14e\wedge\eta+\frac14e\wedge\eta=0.
\tag{3}
$$

Each Jacobi component separately has nonzero angular momentum, and those tensors cancel. Zero total angular momentum therefore does not force a radial internal pair orbit.

The middle center lies strictly between the endpoints. Its two short separations and the long separation are

$$
a=\frac{1-\sqrt3/4}{\sqrt2},\qquad
b=\frac{1+\sqrt3/4}{\sqrt2},\qquad
s=a+b=\sqrt2.
\tag{4}
$$

Both $a/b$ and $b/a$ are irrational. The complete neutral oscillator eigenspace at energy $2s$ therefore has exactly the three always-resonant occupations described in the [classification](resonant-triangle-channel.md#exact-resonant-occupation), without an exceptional single-short-edge component.

## Exact pair evolution

The long-pair graph Hamiltonian is

$$
\mathcal H_{\rm pair}
=\frac12|p_q|^2+2\sqrt2|q|+\frac12|p_y|^2.
\tag{5}
$$

Thus

$$
\ddot q=-2\sqrt2\frac q{|q|},\qquad
y(t)=\left(\frac14+3t\right)e+t\eta.
\tag{6}
$$

The conserved internal and external energies are

$$
E_q=2\sqrt2+\frac1{32},\qquad E_y=5,
\qquad \mathcal E_0=2\sqrt2+\frac{161}{32}.
\tag{7}
$$

The internal angular momentum has magnitude $\ell=1/4$. Since the effective radial energy contains $\ell^2/(2|q|^2)$, conservation gives the explicit bounds

$$
\boxed{
\frac1{4\sqrt{2E_q}}\le |q(t)|
\le R_*:=\frac{E_q}{2\sqrt2}
=1+\frac1{64\sqrt2}.
}
\tag{8}
$$

The central force is smooth on this compact annulus, so the solution exists for all time and never has an internal color collision. The lower bound uses nonzero internal angular momentum; it would fail for the symmetric endpoint-velocity datum of the numerical choreography.

## Other color separation

It remains to exclude a collision between the spectator and either member of the pair. By (1), either collision would require

$$
q(t)=\sqrt3\,y(t)\quad\text{or}\quad
q(t)=-\sqrt3\,y(t).
\tag{9}
$$

Put $T=1/8$. The force bound $|\ddot q|=2\sqrt2$ and the initial data imply, for $0<t\le T$,

$$
q(t)\cdot e\le-1+\sqrt2t^2<0,
\qquad
q(t)\cdot\eta\ge\frac t4-\sqrt2t^2>0.
\tag{10}
$$

Meanwhile both $y(t)\cdot e$ and $y(t)\cdot\eta$ are positive. Positive proportionality in (9) is excluded by the $e$ components, and negative proportionality by the $\eta$ components. There is no spectator collision on this interval, and (4) excludes a collision at zero.

For $t\ge T$,

$$
\sqrt3|y(t)|\ge\sqrt3\left(\frac14+3t\right)
\ge\frac{5\sqrt3}{8}>R_*\ge|q(t)|.
\tag{11}
$$

This again excludes both possibilities in (9). More quantitatively, each spectator separation satisfies

$$
|c_1-c_2|,\ |c_3-c_2|
\ge\frac{\sqrt3|y(t)|-|q(t)|}{\sqrt2}
\ge\frac{\sqrt3(1/4+3t)-R_*}{\sqrt2},
\qquad t\ge T.
\tag{12}
$$

The internal separation is $\sqrt2|q(t)|$ and is bounded below by (8). On $[0,T]$, the other two continuous distances are nonzero and hence have a positive minimum. Equations (8), (10), and (12) therefore prove a global positive lower bound on all three pair distances for $t\ge0$. The proof uses exact inequalities, not sampled separation data.

The internal pair remains bounded while its center and the spectator separate linearly. For every fixed cone ratio $\epsilon>0$, a finite time $T_\epsilon$ puts the trajectory in $|q|\le\epsilon|y|$ permanently. Thus the outgoing graph reaches an arbitrarily thin $2+1$ configuration without encountering any color collision.

## Triangle contact

There is an exact local triangle-graph solution through the same phase point (2), because every distance in (4) is positive. Its total angular tensor remains zero. At this collinear point the two principal graph energies agree by the triangle equality. Their spatial gradients also agree: their difference is quadratic in the transverse displacement of the middle center from the endpoint line.

Let $z\eta$ denote that displacement in a moving endpoint-line frame, as in the [coupling calculation](triangle-pair-transition.md). The endpoint axis is initially $-q/|q|=e$ and has derivative $-\eta/4$. Since $c_2-(c_1+c_3)/2=-\sqrt{3/2}\,y$, differentiation gives

$$
\dot z(0)=-\sqrt{\frac32}\left(1+\frac1{16}\right)
=-\frac{17}{16}\sqrt{\frac32}\ne0.
\tag{13}
$$

The longitudinal velocity $3e$ does not change this first transverse derivative. Along the exact incoming local triangle trajectory,

$$
W_\triangle-W_{\rm pair}
=\kappa t^2+O(t^3),\qquad
\kappa=\frac12\left(\frac1a+\frac1b\right)\dot z(0)^2
=\frac{867\sqrt2}{416}>0.
\tag{14}
$$

This is a genuine quadratic contact with a nonzero actual transverse coupling derivative. For example, the polarizations in equation (2) of the coupling note give

$$
\left|\frac{d}{dt}V_{{\rm pair},\triangle}(0)\right|
=\frac{|\dot z(0)|}{\sqrt{2abs}}>0.
\tag{15}
$$

This construction does not assert that the incoming triangle solution is periodic, trapped, or related by a perturbation theorem to the numerical figure eight. It supplies exact local incoming data and an exact outgoing graph branch with compatible energy and all conserved center/angular momenta. A quantum passage between them still uses the matrix wavepacket theorem and the complete decorated resonant fiber, not an instantaneous classical switching rule.

## Physical scope

Under the physical scaling $c=L b$, center momenta scale as $L^{1/2}$, physical energy is $E=L\mathcal E_0$, and normalized time is $t=L^{-1/2}t_{\rm phys}$. Every fixed segment of the outgoing trajectory is contained in a compact regular commuting region. The [regular tube comparison](regular-band-dressed-dynamics.md) therefore has an applicable geometric region along any prescribed finite segment, once the packet and interior-boundary hypotheses are supplied.

For this datum the internal color collision of the symmetric graph pilot is not a necessary step on the route to a thin pair channel. That does not prove that the scalar internal graph is the actual interacting binary Hamiltonian. The latter must still be retained when comparing with a proper BFSS cluster channel. Possible further band contacts, Clifford evolution, internal quantum spreading and the full outgoing radiation condition remain part of that comparison.

The main spectral question concerns all exact eigenstates, not the existence of a single outgoing packet. This collision-free comparison geometry supplies neither injectivity nor a nonzero vector of the finite matching kernel $\ker A_E\cap\ker T_E$.
