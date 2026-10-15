# Recurrent torus cubic normal form

Date: 2026-10-16. Batch: 051. Status: a finite cubic normal form that retains every unclassified resonance and leaves a quartic remainder near the actual recurrent torus; pending independent review. The unit [ENTRY](../ENTRY.md) was reread fully. Inputs are the [complete quartic operator](weighted-quartic-core-operator.md), [exact scalar subsystem](active-spin-one-quartic.md), [recurrent torus](zero-charge-recurrent-torus.md), [analytic physical hyperbolic pair](recurrent-torus-instability.md), and [existing quantum tube](recurrent-torus-quantum-gap.md). No coefficient certificate or Floquet calculation is rerun.

## Result

The cubic remainder near the recurrent torus can be put into the form

$$
P_3=P_{3,\mathrm{rest}}
+\sum_{i,j}U_i\cdot S_j\,c_{ij}(\vartheta,Z_0),
\tag{1}
$$

up to a remainder of degree at least four in all phase-space variables transverse to the torus saturation. Here:

* $U,S$ comprise all actual unstable and stable modes of the finite periodic unused-spatial variational equation.
* $Z_0$ comprises the occupied scalar center variables, including the relevant longitudinal actions.
* Each $c_{ij}$ is linear in $Z_0$ with smooth base-dependent coefficients.
* $P_{3,\mathrm{rest}}$ is independent of $U,S$ and retains the remaining cubic terms.

The stable/unstable selection uses actual off-unit-circle spectral projectors. It does not assume that the other unused modes have a particular multiplier type, or that their rates differ from the previously certified rate. All unit-circle modes, including any Jordan blocks, remain in the center. No spectral classification of the $s,c$ blocks is needed.

Every balanced term in (1) is retained, whether resonant or not. Only cubic terms with two unstable factors, two stable factors, or one hyperbolic factor and one unused center factor are removed. Their homological equations have convergent exponential integral inverses because their third factor belongs to a polynomially bounded occupied center system.

This is the finite normal form needed for a wider quantum tube: balanced terms have a logarithmic commutator of relative size $O(\rho)$, while the generic quartic remainder has commutator size $O(\sqrt h\,\rho^3/\log(1/h))$. The separate quantum argument can therefore use $\rho=\varepsilon h^{1/6}$. No higher normal form, KAM statement, or nonresonance condition is asserted.

## Actual cubic coupling

The ambient phase space splits symplectically into the $(s,c)$ factor and the $(a,b)$ factor, including their momenta. Write

$$
W_{sc}=(s,c,p_s,p_c).
$$

The accepted full-gradient calculation gives the exact invariant submanifold $W_{sc}=0$. Since the kinetic form is block diagonal, the complete scalar Hamiltonian satisfies

$$
p=H_{ab}+O(|W_{sc}|^2)
\tag{2}
$$

for every $(a,b,p_a,p_b)$. This is a statement about the full normal gradient, not only a restricted potential value.

There is also a direct expression for the relevant Cartesian cubic. At a torus point write the occupied perpendicular column as $B+\delta B$, the active spin-one coordinate as $a+\delta a$, and the five unused columns as $Z_\alpha\in W=\operatorname{Sym}_0(3)$. With $L$ the accepted Gram operator, the cubic terms containing two unused columns are exactly

$$
\begin{aligned}
P^{\mathrm{Cart}}_{3,\mathrm{unused}}
={}&2\sum_{\alpha=1}^5
\left\langle Z_\alpha,
L\bigl(|B\rangle\langle\delta B|
+|\delta B\rangle\langle B|\bigr)Z_\alpha\right\rangle\\
&-\frac{16\mu}{25}(a\cdot\delta a)
\sum_{\alpha=1}^5|Z_\alpha|^2.
\end{aligned}
\tag{3}
$$

Indeed, an unused column contributes $|Z_\alpha\rangle\langle Z_\alpha|$ to the Gram matrix, and the perpendicular potential is $\langle M,LM\rangle$. The second line is the cubic expansion of $-(8\mu/25)|a|^2\|b\|^2$. The Cartesian kinetic energy has no cubic term. In particular, (3) has no linear $s$ or $c$ factor.

Canonical tube and moving-frame changes generate additional cubic terms. The next two sections control their representation type and preserve the absence of the dangerous $s,c$ factors; formula (3) alone would not justify a statement about the transformed cubic.

## Product tube and invariant cubic type

Carry out the torus, group-orbit, and Floquet canonical coordinate changes in the $(a,b)$ symplectic factor. Extend the $(s,c)$ factor unchanged, or by its actual linear orthogonal color-frame action. The cotangent correction of the latter action is quadratic in $W_{sc}$. An equivariant relative tube construction can be made in the $(a,b)$ factor and then extended in this way. Consequently (2) is preserved:

$$
\widetilde p=\widetilde H_{ab}+O(|W_{sc}|^2).
\tag{4}
$$

This choice places no condition on the quadratic dynamics inside $W_{sc}$.

The continuous stabilizer of a point of the phase-space torus saturation is the unused spatial $\operatorname{Spin}(5)$, acting through its standard real vector representation $V_5$. The occupied variables and $W_{sc}$ are scalar under this group. The unused normal variables, and the longitudinal momenta dual to the unused spatial orbit, are copies of $V_5$.

For clarity, the transverse variables in the $(a,b)$ factor have representation type

$$
w_{ab}\simeq\mathbb R^{11}\oplus V_5^{\oplus9}.
\tag{5}
$$

The eleven scalar variables consist of five scalar longitudinal actions and six scalar symplectic-normal variables. The nine vector copies consist of one vector longitudinal action and eight vector symplectic-normal variables. Adding $W_{sc}$ contributes 24 scalar variables. Thus all 80 variables transverse to the ten-dimensional isotropic saturation in the full 90-dimensional phase space are retained.

An invariant tensor with one or three $V_5$ factors vanishes. One elementary way to see this is to use diagonal sign changes with product one: invariance forces all five coordinate-index multiplicities to have the same parity. At total degree one or three they cannot all be odd, and their total degree prevents them all being even. A tensor with two vector factors is a multiple of their Euclidean pairing. Therefore every invariant cubic has one of the types

$$
\text{three scalar factors},
\qquad
\text{one scalar factor}\times
\text{the pairing of two }V_5\text{ factors}.
\tag{6}
$$

By (4), a cubic of the second type cannot have a single $W_{sc}$ factor. A cubic with two $W_{sc}$ factors and one hyperbolic vector factor is excluded by (6). It follows that every cubic term involving the hyperbolic variables is independent of $W_{sc}$. This remains true for the tube and frame contributions, since the construction preserves both (4) and the stabilizer action.

## Complete unused hyperbolic bundle

Use the actual finite-dimensional periodic unused-spatial variational equation, before discarding any of its spectral subspaces. Its stable, unstable, and center subspaces are defined by the conditions

$$
|\zeta|<1,\qquad |\zeta|>1,\qquad |\zeta|=1
\tag{7}
$$

on its monodromy eigenvalues, with their full generalized eigenspaces. The previously proved positive real pair guarantees that the hyperbolic part is nonzero. There is no need to decide the types of the remaining eigenvalues to define this decomposition for the actual matrix.

The symplectic stable and unstable spaces are isotropic and pair nondegenerately with one another. They are symplectically orthogonal to the center. Every hyperbolic mode satisfies the linearized spatial moment constraint: its Wronskian with the neutral orbit solution $B(t)$ is constant and must vanish under a multiplier of modulus different from one. The hyperbolic bundle therefore lies in the physical symplectic normal bundle.

There are $m$ unstable color directions and $m$ dual stable color directions for some $1\le m\le4$. Including the five unused spatial copies gives

$$
E^u\simeq\mathbb R^m\otimes V_5,
\qquad
E^s\simeq(\mathbb R^m)^*\otimes V_5.
\tag{8}
$$

The remaining unused center variables include any unit-circle Jordan blocks and the longitudinal spatial momenta. Their linear evolution grows at most polynomially. The latter conclusion follows from the finite Jordan form of a periodic monodromy with unit-modulus spectrum; removing a neutral orbit coordinate does not introduce an exponential rate.

All nonzero stable and unstable rates of this fixed finite system have a positive minimum in absolute value. Their numerical values, multiplicities, or separation from one another are not used. Uniformity here is over base phase, compact symmetry saturation, finite identifications, and a compact nonzero amplitude interval. It does not assert a constant-rank spectral decomposition over an arbitrary parameter box in which additional eigenvalues might cross the unit circle.

## Occupied center evolution

The remaining scalar factor in a hyperbolic cubic belongs to the occupied $(a,B)$ system or its longitudinal action variables. This entire linear system is polynomially bounded, without a frequency nonresonance assumption.

To see this directly, use the accepted central-potential subsystem

$$
\ddot y=-2k(|y|^2+|B|^2)y,
\qquad
\ddot B=2k|y|^2B-2\beta|B|^2B.
$$

At its circular torus, the three occupied-$B$ directions orthogonal to its rotation plane obey

$$
\delta\ddot B_\perp=-\omega^2\delta B_\perp,
$$

and the one $y$ direction orthogonal to its rotation plane obeys

$$
\delta\ddot y_\perp=-\Omega^2\delta y_\perp.
\tag{9}
$$

The two radial pairs are elliptic by the exact radial calculation in the torus note. The two phase/action pairs have zero exponents and possible secular growth from the change of angular frequencies. These account for all eight occupied canonical pairs. Conserved-angular-momentum variations can force the radial and phase equations, but introduce at most polynomial growth. No assumption about ratios among the imaginary frequencies is required.

Denote these occupied scalar center variables by $Z_0$, and the unused vector center variables by $Z_v$. In the tube they retain bounds of the form

$$
\|\Phi_0(t)\|+\|\Phi_v(t)\|
\le C(1+|t|)^M.
\tag{10}
$$

The same holds for each fixed finite number of base derivatives. The occupied flow has the explicit rotating-frame description just given, and the unused flow is periodic with a finite-dimensional center Jordan form. The unclassified $s,c$ evolution is absent from (10), because it is absent from every cubic term involving $U,S$.

## Exact cubic homological inverse

Let $\mathcal L$ be the degree-three homological operator induced by the tangential Hamiltonian and the complete quadratic $(a,b)$ dynamics. Its linear flow on the transverse variables is denoted $\Phi_t$ and includes the base motion. Longitudinal actions are fixed to first order, with their possible linear forcing of center variables included in $\Phi_t$.

By (6), the part of the cubic involving hyperbolic variables splits into

$$
P_3=P_{3,\mathrm{rest}}+P_{3,\mathrm{bal}}+P_{3,u}+P_{3,s},
\tag{11}
$$

where the types are

$$
\begin{array}{c|c}
\text{Term}&\text{Allowed factors}\\\hline
P_{3,\mathrm{bal}}&U\cdot S\; Z_0\\
P_{3,u}&U\cdot U\; Z_0,\quad U\cdot Z_v\; Z_0\\
P_{3,s}&S\cdot S\; Z_0,\quad S\cdot Z_v\; Z_0.
\end{array}
\tag{12}
$$

The pairings can have arbitrary matrices in the finite color-multiplicity indices. The base-dependent coefficients are smooth and retain their inherited finite identifications.

Backward evolution contracts every $U$ factor exponentially, while forward evolution contracts every $S$ factor exponentially. The other factors in (12) have only polynomial growth by (10). Consequently

$$
\boxed{\quad
G_3=
\int_0^\infty P_{3,u}\circ\Phi_{-t}\,dt
-\int_0^\infty P_{3,s}\circ\Phi_t\,dt
\quad}
\tag{13}
$$

converges with all finite base derivatives and is a real smooth homogeneous cubic. Direct differentiation under the integrals gives

$$
\mathcal L G_3=P_{3,u}+P_{3,s}.
\tag{14}
$$

For example, an unstable-center-center term is bounded under backward composition by $C e^{-\eta t}(1+t)^{2M}$ times its cubic norm. A two-unstable-factor term has still faster decay. This proves invertibility on the required subspaces without denominators involving unclassified frequencies or rates.

The balanced sector is deliberately not inverted. In particular, any equality among a difference of hyperbolic exponents, an occupied imaginary frequency, and a base Fourier frequency is retained in $P_{3,\mathrm{bal}}$. Pure spectator resonances also remain in $P_{3,\mathrm{rest}}$. Thus (13) does not conceal a formal nonresonance hypothesis.

The construction uses the actual invariant linear flow, so compact symmetry and finite identification covariance pass through the integrals. It is compatible with the coefficient bundle and does not select a trivialization of its holonomy.

## Canonical cubic normal form

Cut $G_3$ off only outside a fixed tube and use its time-one Hamiltonian map, with the sign corresponding to (14). This map fixes the torus saturation and its first derivative. Its effect on the scalar Hamiltonian is

$$
\boxed{\quad
p_{\mathrm{nf}}
=p_1+Q_{ab,2}+Q_{sc,2}
+P_{3,\mathrm{rest}}+P_{3,\mathrm{bal}}+R_4,
\qquad R_4=O(|w|^4).
\quad}
\tag{15}
$$

All differentiated Taylor estimates are uniform on a fixed tube. Here $w$ includes all longitudinal actions and all normal phase variables, not only the selected hyperbolic coordinates.

The unknown $s,c$ block causes no cubic homological obstruction. The generator (13) is independent of $W_{sc}$. A normal-variable Poisson bracket with $Q_{sc,2}$ therefore vanishes. A base/action bracket has degree at least four: it contains two $W_{sc}$ factors and at least two $(a,b)$ transverse factors. The remaining terms produced by the canonical map are likewise of degree at least four. This is why no transverse stability information about the $s,c$ block enters (14).

The finite transformation can be quantized by the same fixed-neighborhood microlocally unitary construction as the preceding tube. It is scalar and equivariant. The full subprincipal matrix becomes another smooth matrix

$$
hF_0(\vartheta)+hF_1(\vartheta,w),\qquad F_1=O(|w|),
\tag{16}
$$

and the fixed compact quantum error is $O(h^2)$. No Clifford eigenprojection, scalar fermion expectation, or change of the minimal realization is introduced. Action, Maslov, metaplectic, and inherited finite holonomies remain in the same section space.

## Metric and retained balanced term

A periodic Lyapunov metric handles all actual expanding modes, including complex multipliers, Jordan blocks, and sign holonomy. For a small positive $\eta$ below every expanding rate, set

$$
G_u(\vartheta)
=\int_0^\infty e^{2\eta t}
\Phi_u(-t;\vartheta)^*\Phi_u(-t;\vartheta)\,dt.
\tag{17}
$$

This is a smooth positive metric and satisfies, along expanding trajectories,

$$
\frac d{dt}|U(t)|_{G_u}^2\ge2\eta|U(t)|_{G_u}^2.
\tag{18}
$$

Give the stable bundle the symplectic-dual metric. In metric-orthonormal dual frames the quadratic hyperbolic dynamics is

$$
\dot U=B(\vartheta)U,\qquad
\dot S=-B(\vartheta)^{\mathsf T}S,
\qquad \frac{B+B^{\mathsf T}}2\ge\eta I.
\tag{19}
$$

The frame transition maps are dual orthogonal maps. Their connection generators commute with the total radial logarithms in $U$ and $S$. Hence the bounded logarithmic observable from the preceding quantum argument extends to the complete hyperbolic bundle without requiring a globally constant real Hamiltonian Floquet logarithm.

In such a frame the retained balanced term has Weyl form

$$
Q_{3,\mathrm{bal},h}
=\frac12\sum_{i,j}
\left(U_i C_{ij,h}S_j+S_j C_{ij,h}U_i\right),
\tag{20}
$$

with the spatial pairing understood. The coefficient acts on the occupied center factor. A center cutoff at scale $\rho$ gives $\|C_h\|\le C\rho$, and it commutes with the radial hyperbolic logarithms. The exact bilinear commutator therefore obeys the quadratic-form bound

$$
\left|\langle v,i[Q_{3,\mathrm{bal},h},A_h]v\rangle\right|
\le\frac{C\rho h}{L_h}
\left\langle v,
\left(\frac{|U|^2}{|U|^2+h}
+\frac{|S|^2}{|S|^2+h}\right)v\right\rangle,
\qquad L_h=\log(1/h).
\tag{21}
$$

The contractions in this commutator contain two $U$ factors or two $S$ factors divided by the corresponding radial denominator. No factor $h^{-1/2}$ is lost. The inequality requires neither a sign for $C_h$ nor nonresonance of its scalar coefficient. Terms independent of $U,S$ commute with this observable in the compatible covariant frame; any higher-degree connection contribution is part of $R_4$.

## Radius consequence and limit

The exact heat-commutator estimate of the [quantum tube](recurrent-torus-quantum-gap.md#exact-remainder-control), applied to $R_4$, gives

$$
\|i[\operatorname{Op}_h(R_{4,\rho}),A_h]\|
\le\frac{C\sqrt h\,\rho^3}{L_h}.
\tag{22}
$$

The full matrix remainder (16) still has commutator $O(h^{3/2}/L_h)$, and the fixed quantum error contributes $O(h^2)$. Combining (18)–(22) with the same transverse uncertainty bound permits

$$
\rho=\varepsilon h^{1/6}
\tag{23}
$$

for sufficiently small fixed $\varepsilon$, as well as fixed powers $\rho=h^\alpha$ with $1/6<\alpha<1/2$. The balanced error is absorbed by its extra factor $\rho$; the quartic error at (23) is $C\varepsilon^3h/L_h$.

The complete localized residual and collar formulation at this radius is a separate transfer step. The contribution of this note is the actual finite canonical jet that makes that step possible. All unclassified scalar dynamics and every unresolved resonance remain in the spectator or quartic terms. Nothing here establishes a fixed-radius tube estimate, convergence of an infinite normal form, or exclusion for every sequence whose limiting measure is supported on the torus.
