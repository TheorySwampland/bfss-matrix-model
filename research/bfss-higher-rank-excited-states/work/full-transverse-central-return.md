# Full transverse central return

Date: 2026-10-16. Batch: 052. Status: an exact constant phase-space stabilizer, a smooth full 32-mode constrained variational bundle through every finite nonaxial central excursion, its invariant 22-even/10-odd splitting, and a unitary complete quadratic and Clifford return cocycle. This supplies a global transverse input for finite-time physical return propagation. It does not identify the returned packet with a prescribed incoming breathing port. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full; no numerical continuation or unchanged certificate was rerun.

The central trajectory and its finite return are those of [central branch global return](central-branch-global-return.md) and the exact [turnaround theorem](nonlinear-valley-turnaround.md). The matrix convention is that of [mixed polarization](nonlinear-mixed-polarization.md). The initial packet widths and complete finite fiber are those of [nonlinear transverse transport](nonlinear-transverse-flux-transport.md).

## Constant phase stabilizer

Use the physical Hermitian configuration and momentum pairs

$$
X_i=xT_i,\quad P_i=\dot xT_i\quad(1\le i\le3),\qquad
X_4=dD,\quad X_5=dE,\quad
P_4=\dot dD,\quad P_5=\dot dE,
\tag{1}
$$

with the other four pairs zero. Here $(T_i)_{jk}=-i\epsilon_{ijk}$, $D=\operatorname{diag}(1,-1,0)$, and $E=\operatorname{diag}(1,1,-2)/\sqrt3$. The reduced central momenta are $p_x=6\dot x$, $p_d=4\dot d$. The exact central equations are

$$
\ddot x=-(2x^2+4d^2)x,\qquad
\ddot d=-6x^2d.
\tag{2}
$$

For a nonaxial trajectory, neither $(x,\dot x)$ nor $(d,\dot d)$ ever vanishes simultaneously. Otherwise uniqueness for the corresponding linear homogeneous equation, with the other coefficient supplied by the solution, would make that coordinate identically zero. Thus the collective color span of all positions and momenta is always

$$
W=\operatorname{span}_{\mathbb R}\{T_1,T_2,T_3,D,E\}.
\tag{3}
$$

The Lie normalizer of this five-dimensional space in $\mathfrak{su}(3)$ is zero. Here is a direct proof. Its orthogonal complement is the span of the three real symmetric off-diagonal matrices $S_{12},S_{13},S_{23}$. If a Hermitian traceless $\xi$ infinitesimally preserves $W$, it also preserves this complement under $-i[\xi,\cdot]$. The diagonal entries of $-i[\xi,S_{jk}]$ first force every imaginary antisymmetric off-diagonal coefficient of $\xi$ to vanish. The remaining $\xi$ is real symmetric. Its commutator with each $S_{jk}$ is imaginary antisymmetric, so membership in the real symmetric complement forces that commutator to vanish. A matrix commuting with all three $S_{jk}$ is scalar. Tracelessness gives $\xi=0$.

An infinitesimal stabilizer $(\xi,\omega)$ for the combined color and spatial action must preserve the collective span (3), so the preceding argument gives $\xi=0$. The independence of the five color matrices and the two nonvanishing coefficient pairs then forces every spatial rotation involving one of directions $1,\ldots,5$ to vanish. Only rotations among directions $6,\ldots,9$ remain. Consequently

$$
\operatorname{Lie}\operatorname{Stab}_{SU(3)\times SO(9)}(X,P)
=\mathfrak{so}(4),\qquad
\dim (G\cdot(X,P))=(8+36)-6=38.
\tag{4}
$$

Finite stabilizer elements and the color center do not change this dimension and retain their prescribed quantum lifts.

This statement uses phase space. At $x=0$ the configuration is commuting and its color stabilizer enlarges, but $\dot x\ne0$ and the momentum still contains the principal irreducible color triple. A configuration-only diagonal or Coulomb slice can therefore become singular while the phase-space color reduction stays regular. On each compact finite segment, $\min(x^2+\dot x^2)>0$ and $\min(d^2+\dot d^2)>0$. Phase-space slice charts have bounded coefficients on a finite cover of that segment.

## Actual constrained normal bundle

The unreduced bosonic phase space has dimension $2(9\cdot8)=144$ and symplectic form $\sum_I\operatorname{Tr}(dP_I\wedge dX_I)$. The color Gauss and ordinary angular moment maps vanish identically on (1). Let $\mathcal O_t$ be the 38-dimensional tangent to the combined group orbit at the central point. At zero momentum it is isotropic. The linear constrained slice is

$$
\mathcal E_t
 =\ker d\mu_{\gamma(t)}/\mathcal O_t
 =\mathcal O_t^\omega/\mathcal O_t,
\qquad
\dim\mathcal E_t=144-2\cdot38=68.
\tag{5}
$$

The constant rank in (4) makes this a smooth symplectic vector bundle along the trajectory. This is the full symplectic slice, with its residual $SO(4)$ action retained. It is not a claim that the nonlinear zero-angular-momentum quotient is a smooth manifold after quotienting this slice by $SO(4)$.

The exact four-dimensional central family has symplectic form

$$
dp_x\wedge dx+dp_d\wedge dd.
\tag{6}
$$

Its tangent lies in $\ker d\mu$, has zero intersection with $\mathcal O_t$, and embeds symplectically in $\mathcal E_t$. For the intersection assertion, a group tangent lying in the central amplitude directions would again preserve $W$; the proof of (4) then forces it to vanish. Taking its symplectic complement in (5) gives

$$
\mathcal N_t=(T_{\gamma(t)}\mathcal C)^\omega
\subset\mathcal E_t,\qquad \dim\mathcal N_t=64.
\tag{7}
$$

Thus precisely 32 canonical transverse modes remain. The full flow is equivariant, preserves the moment maps and the central family, and is symplectic. Its differential therefore induces an exact symplectic map $\Phi_{\mathcal N}(t,s):\mathcal N_s\to\mathcal N_t$. Nothing is divided by $x$, $d$, $\dot d$, or a projected Hessian eigenvalue in this construction.

For reference, the ambient linearized constraints on $(Y,Q)$ are

$$
\sum_I([Y_I,P_I]+[X_I,Q_I])=0,
\tag{8}
$$

together with the linearizations of $\operatorname{Tr}(X_IP_J-X_JP_I)=0$. These are preserved by the variational equation. The quotient in (5) removes only the corresponding infinitesimal group directions.

## Global parity and Hessian

The following constant orthogonal symplectic involution fixes the entire central family:

$$
\mathscr R Y_i=-Y_i^{\mathsf T}\quad(i\le3),\qquad
\mathscr R Y_a=Y_a^{\mathsf T}\quad(a\ge4),
\tag{9}
$$

and the same formula for momenta. It is canonical color conjugation followed by the central $-I_6$ spatial rotation. The scalar BFSS Hamiltonian is exactly invariant under it. Hence its full Hessian and the actual variational flow commute with $\mathscr R$ at every central point.

The ambient configuration dimensions are $39$ even and $33$ odd: $3\cdot3+6\cdot5$ and $3\cdot5+6\cdot3$, respectively. On the group Lie algebra, color conjugation has dimensions $3$ even and $5$ odd, while the spatial involution has dimensions $18$ even and $18$ odd. The stabilizer $\mathfrak{so}(4)$ lies in the even part. The orbit dimensions are therefore $15$ even and $23$ odd. Applying (5) separately to these symplectically orthogonal parity spaces gives slice dimensions $48$ even and $20$ odd. The central tangent is four-dimensional and even. Consequently

$$
\mathcal N=\mathcal N_+\oplus\mathcal N_-,
\qquad \dim\mathcal N_+=44,\quad \dim\mathcal N_-=20.
\tag{10}
$$

This is the global continuation of the 22-even/10-odd split. The three odd massive modes and seven formerly flat modes may mix within $\mathcal N_-$. No global massive/flat frequency separation or positivity of the Hessian is asserted.

The exact ambient variational equation can be used without a reduced coordinate singularity:

$$
\ddot Y_I=-\sum_J\left(
[Y_J,[X_J,X_I]]+[X_J,[Y_J,X_I]]
+[X_J,[X_J,Y_I]]\right).
\tag{11}
$$

Its configuration Hessian is a real self-adjoint polynomial

$$
H_{\mathrm{conf}}(x,d)=x^2H_{TT}+xdH_{TC}+d^2H_{CC}
\tag{12}
$$

with fixed finite matrices. Equivalently, if $C_{IJ}=[X_I,X_J]$ and $\delta C_{IJ}=[Y_I,X_J]+[X_I,Y_J]$, its potential Hessian is

$$
D^2V(X)[Y,Y]=-\sum_{I<J}
\operatorname{Tr}\left((\delta C_{IJ})^2+2C_{IJ}[Y_I,Y_J]\right).
\tag{13}
$$

These formulas remain smooth at a $d$ turn, an $x$ crossing, and even a simultaneous configuration collapse. The constrained slice construction transports them to (7) with smooth connection terms. On a fixed compact finite segment, the resulting real Hamilton matrix has a bounded fundamental solution and bounded inverse. It need not be elliptic; a local negative Hessian direction does not invalidate its finite-time symplectic transport.

## Full quadratic and Clifford transport

Choose smooth symplectic frames on a finite cover of the segment, preserving (10), and retain their endpoint metaplectic transition factors. The exact real quadratic normal Hamiltonian has propagator equal to the metaplectic lift of $\Phi_{\mathcal N}(t,s)$. This is unitary on the full normal $L^2$ space even when the quadratic form is indefinite. Caustics change the available configuration phase chart, not that unitarity.

The complete physical Clifford coefficient along the central trajectory is

$$
F_{\mathrm{phys}}(t)=x(t)F_T+d(t)F_C,
\tag{14}
$$

with the fixed Hermitian BFSS Yukawa matrices. Add the Hermitian connection in the actual ordinary representation and the full Clifford frame when a moving slice is used. The resulting $F_{\mathrm{tot}}(t)$ gives

$$
i\partial_t C_\gamma(t,s)=F_{\mathrm{tot}}(t)C_\gamma(t,s),
\qquad C_\gamma(s,s)=I,\qquad C_\gamma(t,s)^*C_\gamma(t,s)=I.
\tag{15}
$$

Every Clifford component is retained. The two matrices in (14) generally do not commute. At the one-particle level the relevant commutator contains
$\gamma^i\gamma^a\otimes\{\operatorname{ad}T_i,\operatorname{ad}D_a\}$.
For example $i=1$, $a=4$, acting on $E$, gives a nonzero color factor because the $23$ differences of $D$ and $E$ are both nonzero. Thus neither a scalar phase nor a fixed simultaneous eigenbasis replaces (15).

The leading complete normal transport, including its scalar action and Maslov phase, is

$$
\mathcal U_{\gamma,2}
=e^{i\mathcal S_\gamma/h+i\vartheta_\gamma}
\operatorname{Mp}(\Phi_{\mathcal N})\otimes C_\gamma.
\tag{16}
$$

It preserves the full coefficient inner product and the residual stabilizer covariance. The scalar quadratic and central matrix factors act on different fibers. The group lifts in the moving frame are retained, rather than reset at the endpoint.

There is an additional quantitative consequence of (10). At the fixed small departure section the even physical position and momentum widths are $O(\sqrt h)$ and the odd widths are $O(\varepsilon)$, where $\varepsilon=h^{1/3}$. Exact finite-time metaplectic transport preserves these respective moment orders, with segment-dependent constants. In an equivariant symplectic normal chart the scalar normal Hamiltonian is even in the odd variables, so every cubic normal monomial contains an even factor. Therefore

$$
\frac{\|R_3v\|}{h}
\le C\frac{h^{3/2}+\sqrt h\,\varepsilon^2}{h}
=O(h^{1/6}),\qquad
\frac{\|R_{\ge4}v\|}{h}=O(h^{1/3}).
\tag{17}
$$

The complete linear Clifford fluctuation contributes $O(\varepsilon+\sqrt h)$ to the transport generator. These bounds hold in each prescribed fixed polynomial moment norm and after finite products by enlarging the initial finite moment requirement. Thus a generic $\varepsilon^3/h=1$ cubic obstruction is absent on this parity-preserving normal family. Equation (17) concerns the normal cocycle; the full physical stationary return and its current use a finite-time Poisson FIO construction.

In particular no finite excursion forces a packet of these shrinking widths to acquire order-one transverse width as $h\to0$. Large finite hyperbolic constants are compatible with this statement. Repeated excursions on a time increasing with $h^{-1}$ require separate estimates.

## Return section and pairing

Every nonaxial central trajectory has a finite future crossing of $d=0$ and that crossing is simple, since $d=\dot d=0$ would imply $d\equiv0$. Choose one post-departure crossing for each local arc of the outgoing phase family. The implicit function theorem makes its time and section map smooth on a sufficiently small arc. Compactness supplies a finite cover by such arcs, with bounded times and a compact union of propagation segments. A single globally smooth choice of a first-return time is unnecessary.

On each segment the nonvanishing pair $(d,p_d)$ has a positive minimum norm. Thus both the segment and its returned section are separated in phase space from the breathing core locus $d=p_d=0$. In particular crossing $d=0$ is not a return to the small incoming quartic port: its momentum $p_d$ is nonzero.

In positive unit-flux normalization at the departure and arrival sections, (16) gives

$$
\langle\mathcal U_{\gamma,2}a,\mathcal U_{\gamma,2}b\rangle
=\langle a,b\rangle.
\tag{18}
$$

For the signed boundary form, the inward and outward orientation signs must also be included. Equation (18) is the complete quadratic and finite-fiber return pairing; a physical Poisson FIO preserves it to the finite accuracy of its construction. It neither asserts that the return operator is the identity nor gives a lower bound after projection onto a chosen endpoint component.

Classical time reversal only relates the cocycle of a reversed path to the inverse cocycle with the anti-symplectic endpoint identifications. The physical full-fiber reciprocity can also be stated without guessing a fermion time-reversal matrix. The accepted [Clifford real structure](quartic-domain-conjugation-and-escape.md#clifford-real-structure) fixes all Majoranas and reverses the Yukawa matrix. Combining it with full configuration inversion $X\mapsto-X$ gives an antiunitary symmetry of the full Hamiltonian, with phase-space action $(X,P)\mapsto(-X,P)$. It relates $\gamma$ to its inverted reversed companion. It does not identify the actual returning trajectory with its initial state or remove the Clifford holonomy in (15).

Finally, the equilateral geometry at $x=0$ does not by itself identify the propagated normal coefficient with the input of [complete equilateral transfer](complete-equilateral-transfer.md). That selected pair-transfer row was computed in a specified commuting-channel frame and on a specified decorated input. An actual matching map, its coherent phase, and the full incoming decoration would be required before inserting that row into this return transport.

The concrete global result is a regular full 32-mode return bundle and a flux-isometric full quadratic/Clifford cocycle, with a favorable parity bound for finite higher corrections. The remaining physical question is the actual returned coefficient in the relevant incoming or channel decomposition, including any later coherent return and departure. Unitarity of the complete finite return alone supplies no positive radiation loss and no conclusion about the target point spectrum.
