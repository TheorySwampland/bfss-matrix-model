# One-loop radiation boundary

## Status

Batch 015 records a primary-source calculation and its normalization, together with the explicit residue derivation below. The exact result is a Gaussian in-out amplitude for the fast variables along a prescribed straight Cartan trajectory. It is not the stationary radiation map of the full BFSS Hamiltonian and does not prove either absence or existence of positive point spectrum.

The useful distinction is between cancellation in a local derivative expansion and an exponentially small nonadiabatic transition. The former does not eliminate the latter in this quadratic system. Conversely, a nonzero transition in this driven system does not establish a decay width for a full BFSS eigenstate.

## Convention

Use the unit's Hamiltonian normalization, with coupling $g=1$ and $\operatorname{Tr}(t^at^b)=\delta_{ab}$. On a regular commuting background write

$$
B_I(t)=\operatorname{diag}(x_{1I}(t),\ldots,x_{NI}(t)),
\qquad \sum_a x_a(t)=0.
$$

For one unordered root pair let $r(t)=x_a(t)-x_b(t)=b+vt$, choosing the time origin so $b\cdot v=0$, and write $b=|b|$, $v=|v|>0$ in scalar formulas. Thus $b$ and $v$ are eigenvalue separation and relative velocity, not a unit-length Cartan coordinate and its velocity. Slow fermion backgrounds are set to zero in the determinant calculation.

## Determinant

For real positive Euclidean velocity $v_E$, put

$$
H=-\partial_\tau^2+b^2+v_E^2\tau^2.
$$

Background-field gauge gives the root-pair Gaussian integral

$$
Z_{\mathrm{fast}}=
\det(H)^{-6}
\det(H+2v_E)^{-1}\det(H-2v_E)^{-1}
\det(H+v_E)^4\det(H-v_E)^4.
\tag{1}
$$

The unshifted bosonic exponent before ghosts is $-8$; the ghosts contribute $+2$. The two shifted bosonic operators include mixing between the gauge field and the fluctuation parallel to the background velocity. The fermionic first-order operator supplies the final two determinant factors. Background-independent Cartan factors are omitted. These ingredients are displayed in [Becker and Becker, *A Two-Loop Test of M(atrix) Theory*, §2–4](https://arxiv.org/html/hep-th/9705091).

Define $\Gamma_E=-\log Z_{\mathrm{fast}}$. Since

$$
\operatorname{Tr}e^{-sH}=\frac{e^{-sb^2}}{2\sinh(sv_E)},
$$

the combined proper-time expression is

$$
\Gamma_E=-\int_0^\infty\frac{ds}{s}e^{-sb^2}
\frac{\cosh(2sv_E)-4\cosh(sv_E)+3}{\sinh(sv_E)}.
\tag{2}
$$

The ordinary positive Euclidean Gaussian and its large-$s$ integral are well-defined for $b^2>v_E$: the lowest eigenvalue of $H-2v_E$ is $b^2-v_E$. Continuing beyond this domain requires a determinant prescription; it is not an ordinary convergent positive Gaussian integral.

Equation (1) treats the time-dependent quadratic fast system exactly. It does not integrate the interacting fast theory to all loop orders. Cubic and quartic fluctuation vertices, including higher-rank root coupling, remain outside this calculation.

## Local interaction

Writing $u=sv_E$, the numerator satisfies

$$
K_E(u)=\cosh(2u)-4\cosh u+3
=2(\cosh u-1)^2=\frac{u^4}{2}+O(u^6).
\tag{3}
$$

Both its constant and quadratic coefficients vanish. To recover a local leading density, use the diagonal heat kernel $(4\pi s)^{-1/2}e^{-sr(\tau)^2}$ to leading derivative order. The spin/ghost factor before the time trace is $2K_E(u)=u^4+O(u^6)$, giving

$$
\mathcal L_E^{(1)}
=-\frac{v_E^4}{2\sqrt\pi}\int_0^\infty ds\,s^{5/2}e^{-sr^2}
=-\frac{15}{16}\frac{v_E^4}{r^7}.
\tag{4}
$$

Continuation to Minkowski signature therefore gives the leading zero-fermion interaction

$$
\mathcal L_M^{(1)}
=\frac{15}{16}\sum_{a<b}
\frac{|\dot x_a-\dot x_b|^4}{|x_a-x_b|^7}.
\tag{5}
$$

The sum follows because distinct root pairs decouple in the quadratic action. Equation (5) is the leading local derivative term, with the usual freedom of acceleration terms and field redefinitions. In an isolated SU(2) block with $t^3=\operatorname{diag}(1,-1)/\sqrt2$ and $B_I=q_It^3$, the tree kinetic term is $\tfrac12|\dot q|^2$, while $r=\sqrt2|q|$. Thus (5) becomes

$$
\frac{15}{32\sqrt2}\frac{|\dot q|^4}{|q|^7}.
\tag{6}
$$

The cancellation of a static term refers to the zero-fermion component. The supersymmetric completion contains spin-dependent terms, including an eight-fermion component without velocities. A local quartic Lagrangian term alone is not an exact effective Hamiltonian, and it supplies no global operator inequality.

## Nonadiabatic transition

Continue $v_E=-iv$, with the vacuum prescription chosen so the survival probability is at most one. Equivalently, $i\delta=-\Gamma_E$ on the continued branch. Then

$$
\delta(b,v)=\int_0^\infty\frac{ds}{s}e^{-sb^2}
\frac{K_M(sv)}{\sin(sv)},
\qquad
K_M(x)=\cos(2x)-4\cos x+3.
\tag{7}
$$

This is the matrix-quantum-mechanics phase in [Douglas, Kabat, Pouliot and Shenker, *D-branes and Short Distances in String Theory*, §3.2, equation (3.3), printed p.18 / PDF p.19](https://arxiv.org/pdf/hep-th/9608024). Their construction uses a straight background, background-field gauge and integration over massive modes at one loop.

At $s_n=n\pi/v$,

$$
K_M(n\pi)=4(1-(-1)^n).
$$

Even poles cancel. At odd $n$, the residue of the integrand in (7) is

$$
-\frac{8}{n\pi}e^{-n\pi b^2/v}.
$$

The vacuum prescription therefore gives, with $q_{\mathrm{na}}=e^{-\pi b^2/v}$,

$$
\operatorname{Im}\delta
=8\sum_{\substack{n\ge1\\n\;\mathrm{odd}}}\frac{q_{\mathrm{na}}^n}{n}
=4\log\frac{1+q_{\mathrm{na}}}{1-q_{\mathrm{na}}}.
\tag{8}
$$

Consequently the exact vacuum persistence probability for this quadratic root system is

$$
P_{\mathrm{vac}}=|e^{i\delta}|^2
=\left(\frac{1-q_{\mathrm{na}}}{1+q_{\mathrm{na}}}\right)^8
=\tanh^8\left(\frac{\pi b^2}{2v}\right).
\tag{9}
$$

The exact amplitude immediately following DKPS equation (3.3) has modulus $\tanh^4(\pi b^2/(2v))$, independently confirming (9). In the quadratic higher-rank system, the corresponding probabilities multiply over unordered root pairs.

[Bachas, *D-brane Dynamics*, equation (14) and the paragraph “Absorptive part”](https://arxiv.org/html/hep-th/9511043) derives the string counterpart by pole residues and identifies absorption with stretched-string production. Its factor $Z_F-(-1)^nZ_B$ also cancels even poles. The displayed low-velocity equation (15) appears to omit the odd-index restriction; equation (14) and the DKPS exact amplitude avoid that ambiguity. Bachas uses string units, so its exponent should not be copied into (8) without conversion.

## Boundary of inference

The small derivative parameter is $v/r^2$, and the ordinary large-separation loop parameter is $r^{-3}$ at $g=1$. At fixed $b>0$, the loss $1-P_{\mathrm{vac}}=16e^{-\pi b^2/v}+O(e^{-2\pi b^2/v})$ is smaller than every power of $v/b^2$. No finite derivative expansion can see it. It is nonperturbative in the adiabatic parameter while remaining a one-loop result in the fluctuation expansion.

This does not contradict protection of selected local four-derivative terms. [Paban, Sethi and Stern, *Constraints From Extended Supersymmetry in Quantum Mechanics*, §4](https://arxiv.org/pdf/hep-th/9805018) constrain the two-body interaction; [Hyun, Kiem and Shin, *Supersymmetric completion of supersymmetric quantum mechanics*, §2](https://arxiv.org/html/hep-th/9903022) construct its full SU(2) completion. At higher rank, [Sethi and Stern, *Supersymmetry and the Yang-Mills Effective Action at Finite N*, introduction and §2](https://arxiv.org/pdf/hep-th/9903049) directly prove one-loop exactness of the eight-fermion terms and distinguish that statement from establishing the remaining completion. None of these protection statements makes (7) the exact full BFSS amplitude.

In particular, the prescribed trajectory can continue doing work on fast excitations. Their energy grows with separation; keeping that trajectory to infinite time is not an energy-conserving finite-energy BFSS scattering process. With dynamical slow coordinates, the same excitation can cause recoil, return motion or another encounter. It cannot simply be identified with an outgoing asymptotic radiation channel.

The unresolved task is to construct and control the actual energy-conserving stationary channel map, including dressing, nonlinear root coupling, recoil, cluster degeneration and possible interference between amplitudes. Equations (8)–(9) establish a concrete transition mechanism in a driven quadratic model. They neither prove its injectivity on a BFSS symmetry sector nor show that an exact normalizable state has nonzero radiation.
