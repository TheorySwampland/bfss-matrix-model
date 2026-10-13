# Resonant triangle channel

Date: 2026-10-13. Status: an exact classification of the torus-neutral oscillator eigenspace at the collinear triangle energy, and an exactly separable outgoing pair-graph model reached by a classical branch switch. These calculations identify the required resonant block and an escape geometry. They do not prove a BFSS transition probability or an eigenvalue exclusion. The deductions await independent review.

The root [ENTRY.md](../ENTRY.md) was read in full. The starting point is the [actual local occupation comparison](high-energy-occupation-comparison.md) and the [linear-graph choreography](linear-graph-choreography.md). The physical Fock counting below uses [Cartan fast cost](su3-cartan-fast-cost.md), equations (1)--(2), with every bosonic and fermionic excitation and the complete Cartan Clifford spectator.

## Exact resonant occupation

Place the three distinct centers on a line, with center 2 between centers 1 and 3. Write

$$
r_{12}=a>0,\qquad r_{23}=b>0,\qquad
r_{13}=s=a+b.
\tag{1}
$$

The triangle energy and the two-quantum long-pair energy coincide at $\mathcal E_*=2s$. Choose cyclic root orientations $12,23,31$. Total torus neutrality, including the fermionic particle/hole charges, has the parametrization

$$
n_i^+=p_i+\ell_+,\qquad n_i^-=p_i+\ell_-,
\qquad p_i\in\mathbb N_0,\quad \ell\in\mathbb Z.
\tag{2}
$$

Here $\ell$ denotes circulation, not angular momentum. The fast oscillator energy is exactly

$$
E_f=2\bigl[(p_{12}+p_{31}+|\ell|)a
+(p_{23}+p_{31}+|\ell|)b\bigr].
\tag{3}
$$

Set $q=p_{31}+|\ell|$. At $E_f=\mathcal E_*$, equation (3) becomes

$$
a p_{12}+b p_{23}+(a+b)q=a+b.
\tag{4}
$$

Positivity gives $q\in\{0,1\}$. If $q=1$, then $p_{12}=p_{23}=0$ and the only possibilities are the long pair or one of the two triangle orientations. If $q=0$ and both short-edge pair counts are positive, their only values are $p_{12}=p_{23}=1$. If one is zero, the other is fixed by a ratio of the lengths. Thus the complete classification is:

| Fast occupation $(n_{12},n_{23},n_{31})$ | Circulation | Condition |
| --- | ---: | --- |
| $(1,1,1)$ | $+1$ or $-1$ | Always |
| $(0,0,2)$ | $0$ | Always |
| $(2,2,0)$ | $0$ | Always |
| $(2(k+1),0,0)$ | $0$ | $b/a=k\in\mathbb N$ |
| $(0,2(k+1),0)$ | $0$ | $a/b=k\in\mathbb N$ |

The first three lines are the complete answer whenever neither short-length ratio is an integer. No irrationality assumption is necessary. At $a=b$, both exceptional lines occur with $k=1$. At other integer ratios only the line occupying the shorter edge is added. This is an exact statement about the entire neutral oscillator eigenspace, rather than only its purely bosonic subspace.

For a compact set with all color gaps bounded below and center size bounded above, only finitely many exceptional integers can occur. An energy neighborhood isolating this complete resonant cluster exists locally away from additional collisions of distinct oscillator energies. A gap isolating just the triangle from the first two other lines does not exist at any collinearity.

## Fiber dimension

For one root orientation, let $H_m$ be the graded-symmetric occupation-$m$ space with eight bosonic and eight fermionic creators. Its ordinary dimension is

$$
d_m=\sum_{j=0}^{\min(m,8)}
\binom8j\binom{m-j+7}{7},
\qquad
\sum_{m\ge0}d_m t^m=\frac{(1+t)^8}{(1-t)^8}.
\tag{5}
$$

In particular $d_0=1$, $d_1=16$, and $d_2=128$. Opposite orientations are distinct charged creator spaces. A neutral two-quantum pair therefore has dimension $d_1^2=256$, while a neutral four-quantum occupation on one edge has dimension $d_2^2=16384$. Replacing $H_2$ by an unrestricted tensor square would give the wrong count.

The generic resonant fast space has the following dimensions, before tensoring the Cartan Clifford module:

| Component | Dimension |
| --- | ---: |
| Both oriented triangles | $2d_1^3=8192$ |
| Long pair | $d_1^2=256$ |
| Two short pairs | $d_1^4=65536$ |
| Total | $73984$ |

At equal spacing the two additional four-quantum components increase the total to $106752$. For an exceptional ratio $k>1$, the additional component has dimension $d_{k+1}^2$. The complete physical local fiber also includes the $2^{16}$-dimensional Cartan Clifford module. These are torus-neutral fiber counts; no fixed ordinary Spin(9) type, conjugation sign or spatial orbit quotient has been taken. They are not radiation-channel counts.

The dimensions explain why a two-level truncation cannot be justified from the triangle/pair equality alone. They do not determine the rank of any actual coupling map. In particular the Cartan fermions are a spectator only for the principal oscillator energy; the lower-order Yukawa operator acts on them.

## Geometry near the symmetric crossing

Let the endpoints be $(-a,0)$ and $(b,0)$ and the middle center $(0,z)$. Define the triangle excess

$$
\Delta=\sqrt{a^2+z^2}+\sqrt{b^2+z^2}-(a+b).
\tag{6}
$$

The three always-resonant principal potentials have the exact relative spacing

$$
W_{\rm long}=2(a+b),\qquad
W_\triangle=W_{\rm long}+\Delta,\qquad
W_{\rm two\ short}=W_{\rm long}+2\Delta,
\tag{7}
$$

and

$$
\Delta=\frac{z^2}{2}\left(\frac1a+\frac1b\right)+O(z^4).
\tag{8}
$$

Thus the primary contact is at least a three-band quadratic contact, with an internal polarization and Clifford multiplicity in each band. The two triangle orientations also belong to its middle energy block.

At the initial Euler data of the numerical choreography, use endpoint positions $(-1,0),(1,0)$, middle position zero, endpoint velocities $(u,v)$ and middle velocity $(-2u,-2v)$. The root labels in this note are endpoint, middle, endpoint; this is a relabeling of the numerical file's endpoint, endpoint, middle order. With the recorded $u,v>0$,

$$
\dot a(0)=-3u,\qquad \dot b(0)=3u,\qquad
\dot s(0)=0,\qquad \dot z(0)=-3v.
\tag{9}
$$

Consequently $\Delta(t)=9v^2t^2+O(t^3)$ in the normalized graph time. The exceptional four-quanta-on-one-short-edge energies satisfy

$$
4r_{12}(t)-2r_{13}(t)=-12u\,t+O(t^2),
\qquad
4r_{23}(t)-2r_{13}(t)=12u\,t+O(t^2).
\tag{10}
$$

They meet the quadratic cluster with simple energy contact. The full transport problem at the candidate's symmetric event therefore contains both simple and quadratic contacts. Its coupling and transport estimates are separate from this exact principal-energy classification.

## Separable outgoing branch

Consider an idealized instantaneous branch switch at this Euler point from $W_\triangle$ to the long-pair potential $2|c_1-c_3|$, preserving all center positions and momenta. Equality of the two potentials makes the total graph energy continuous. This is a classical comparison trajectory, not a rule asserted for the quantum dynamics.

For general center-of-mass-free data define

$$
x=c_1-c_3,\qquad C=\frac{c_1+c_3}{2},\qquad c_2=-2C,
\qquad q=\frac{x}{\sqrt2},\qquad y=\sqrt6\,C.
\tag{11}
$$

These are orthonormal Jacobi coordinates. The pair Hamiltonian separates exactly:

$$
\mathcal H_{\rm pair}
=\frac12|p_q|^2+2\sqrt2|q|+\frac12|p_y|^2.
\tag{12}
$$

At the symmetric Euler data, $x(0)=(-2,0)$, $\dot x(0)=0$, $C(0)=0$, and $\dot C(0)=(u,v)$. Hence

$$
C(t)=t(u,v),\qquad c_2(t)=-2t(u,v),
\qquad\ddot x=-4\frac{x}{|x|}.
\tag{13}
$$

Until its first collision, $x(t)=(-2+2t^2,0)$ for $0\le t\le1$. Its piecewise continuation in the linear potential is bounded and periodic, with period four. The pair center and spectator separate at nonzero constant speed. The internal and free energies are respectively

$$
E_q=4,\qquad E_y=3(u^2+v^2)>0,
\tag{14}
$$

whose sum agrees with the recorded triangle energy. The total angular tensor remains zero. This supplies a concrete outgoing geometry compatible with the same conserved center momentum and angular momentum as the triangle candidate.

The scaled scalar quantum pair operator also separates:

$$
\mathcal P_{{\rm pair},h}
=\left(-\frac{h^2}{2}\Delta_q+2\sqrt2|q|\right)
\otimes1
+1\otimes\left(-\frac{h^2}{2}\Delta_y\right).
\tag{15}
$$

The internal factor has compact resolvent: its potential tends to infinity, its form controls the mass outside a large ball, and local Rellich compactness handles that ball. Decomposing in its discrete eigenbasis and Fourier transforming $y$ gives a direct sum of multiplication operators $e_j(h)+|\xi|^2/2$. Every level set of these functions has Lebesgue measure zero, so (15) has no point spectrum. The pushforward radial measures are absolutely continuous, giving purely absolutely continuous spectrum above its lowest threshold. Restriction to a reducing rotation subspace cannot create a point eigenvector absent from the full operator.

This spectral statement is only for (15). The branch reaches an internal color collision at $t=1$, precisely where the regular Cartan oscillator approximation ceases to be uniform. The corresponding BFSS proper channel contains the actual SU(2) internal Hamiltonian, not the confining scalar factor in (15). Propagation through that collision, coupling to its internal spectrum and the full outgoing radiation condition remain necessary. A nonzero local transition coefficient into this graph alone would not complete those steps.

The [dressed regular-tube comparison](regular-band-dressed-dynamics.md) now supplies actual propagation accuracy of order $h$ on a fixed energy window. The subsequent [wavepacket theorem](quadratic-crossing-wavepacket.md) and [interior propagation theorem](regular-tube-interior-propagation.md) establish that local full-space passage. A separate [exact pair trajectory](collision-free-pair-geometry.md) has zero total angular momentum and avoids every color collision while reaching a thin pair cone. That unequal-spacing datum is distinct from this symmetric pilot and does not certify its periodicity. Matching the actual interacting binary channel remains necessary for either route. The exact finite matching kernel remains the criterion for point spectrum; the model escape calculation does not prove its injectivity.
