# Positive threshold static virial

Date: 2026-10-14. Batch: 043. Status: new exact kinetic and static quartic calculation of the first normalized SU(3) binary Schur coefficient. Together with the actual charge-jet classification in [positive threshold dressed charge](positive-threshold-dressed-charge.md), it determines the full coefficient and proves that its complete on-threshold compression is zero. The deduction has not been independently reviewed. It is a finite-order, fixed-window annular result; threshold analytic continuation is not established.

## Coefficient and scope

Use the physical finite-window Feshbach form of [positive threshold Schur coefficient](positive-threshold-schur-coefficient.md):

$$
\mathfrak f_z=K_\Lambda-z+V_z,\qquad
V_z[g_R,f_R]=R^{-3}C_3(z)[G,F]+O(R^{-4})p(G)p(F),
\tag{1}
$$

where $f_R(y)=R^{-9/2}F(y/R)$, and $F,G$ are smooth compactly supported profiles in $1<|x|<2$. The fixed complete child window retains every admitted internal energy, multiplicity, and relative Clifford component, including lower open channels. The ordinary sector and conjugation sign remain those of the preceding construction. Coefficient calculations are made before this final finite child compression.

Write $e=x/|x|$, $d=d_0(x)=\sqrt{3/2}|x|$, and let $H_2$ be the physical child Hamiltonian. The previously computed reconstruction metric is

$$
M=48d^{-3}I,\qquad
\partial_z C_3(z)=-M.
$$

Its normalized energy-independent coefficient is

$$
E_3=C_3(z)-\frac12\{M,H_2-z\}.
\tag{2}
$$

Since $M$ depends only on the outer variable, the anticommutator in (2) is $M(H_2-z)$. The calculations below determine the bosonic kinetic and quartic parts of $E_3$. The companion charge argument then determines its fermionic part, with the result

$$
\boxed{
C_3(z)=[H_2,\mathcal D]+48d^{-3}(H_2-z),\qquad
\mathcal D=-id^{-3}\left(D_e+\frac12D_\perp\right).
}
\tag{3}
$$

Here $D_e$ and $D_\perp$ are the self-adjoint child dilation generators parallel and perpendicular to $e$:

$$
D_e=\frac12\sum_{a=1}^3(B_e^ap_e^a+p_e^aB_e^a),
\qquad
D_\perp=\frac12\sum_{\substack{i\perp e\\a=1,2,3}}
(B_i^ap_i^a+p_i^aB_i^a).
\tag{4}
$$

All products in (3) are finite-source forms on the Schwartz child core. Only after their evaluation are the external complete projections $\Pi_\Lambda$ inserted. In particular there is no restriction of an intermediate child state to one eigenvector or eigenspace.

## Child kinetic term

At $B=0$ choose the fixed spectral axis $e$. Let $\Omega$ be the scalar-center fast vacuum and let $q$ be a trace-orthonormal child color. Its real fast representation has

$$
I_q=-\operatorname{Tr}_{\mathfrak n}K_q^2=2.
$$

The derivative of $\Omega$ along a parallel child coordinate is a two-boson breathing vector. Along a transverse child coordinate it is a fermion particle-hole vector. In both cases the excitation energy is $2d$, and the symmetric quantum metric is

$$
\langle\partial_{B_i^q}\Omega,\partial_{B_j^{q'}}\Omega\rangle_{\mathrm{sym}}
=I_qd^{-2}\delta_{ij}\delta_{qq'}.
\tag{5}
$$

For the parallel derivative this is the Gaussian derivative norm: one root plane has sixteen real oscillators, giving $2d^{-2}$ per unit change of its root frequency. For a transverse derivative, the one-root occupied-spin projector is $(1-\gamma_e)/2$; its Slater determinant metric is $\frac12\operatorname{Tr}(\partial P)^2=2d^{-2}$. Combining the two root planes with their normalized child-color weights gives (5). These are also the derivative formulas in [binary vacuum coefficient](binary-vacuum-coefficient.md).

The mixed kinetic source $-i\,p_i^q\partial_{B_i^q}\Omega$ contributes

$$
-\frac{I_q}{2d^3}|p^q|^2
\tag{6}
$$

through the fast reduced inverse. There is a direct term from the eliminated longitudinal orbital momentum. At the scalar point its part linear in the child momentum is $d^{-1}$ times the color rotation of $\sum_i[Y_i,p_{B_i}]$. Its square in the physical kinetic form, using $\langle Y_i^aY_j^b\rangle=\delta_{ij}\delta_{ab}/(2d)$, contributes

$$
+\frac{I_q}{4d^3}|p_\perp^q|^2.
\tag{7}
$$

There is no parallel version of (7), because $Y_e=0$ in this slice. The intrinsic axis has no derivative along a child coordinate, so it adds no child-child principal correction at this point. Ordering of the orbital square is kept in the actual operator; its lower differential terms do not change the coefficient of $p_B^2$.

The metric contribution $M H_{2,\mathrm{kin}}$ from the energy-dependent Schur term is removed in (2). Thus (6)–(7) give

$$
\boxed{
(E_3)_{\mathrm{kin}}
=-d^{-3}\left(p_e^2+\frac12p_\perp^2\right).
}
\tag{8}
$$

The principal coefficient at this radial order is independent of $B$: an additional child factor in its coefficient comes from $B/r$ and has a higher inverse-radius order. Consequently this scalar-point calculation determines its complete child principal tensor. Equation (8) is not zero in the original child coordinates. It equals $[H_{2,\mathrm{kin}},\mathcal D]$.

## Actual quadratic fast operator

The quartic coefficient is obtained from the actual Hamiltonian kinetic and potential terms. It is not obtained by freezing a charge and declaring its square equal to the frozen Hamiltonian.

Work in the fixed $e$-axis slice, now allowing arbitrary noncommuting child matrices $B_i$. Put $e=9$ in the calculation and let $i,j,k$ range over the eight perpendicular directions. On the real four-dimensional cross-block color space define

$$
K_i=\operatorname{ad}(B_i)|_{\mathfrak n},\qquad
K_e=\operatorname{ad}(B_e)|_{\mathfrak n},\qquad
J=\omega^{-1}\operatorname{ad}(q_0)|_{\mathfrak n},
\qquad J^2=-I.
$$

Every $K_i$ commutes with $J$; the $K_i$ need not commute with one another. Use

$$
Z=-JK_e,\qquad
A=-K_e^2-\sum_iK_i^2=Z^2+A_\perp,
\qquad
A_\perp=-\sum_iK_i^2,\qquad
F_{ij}=[K_i,K_j].
\tag{9}
$$

The matrix $Z$ is real symmetric and $K_e=JZ$. The external-plus-child longitudinal adjoint is $J(d+Z)$.

Solving the longitudinal momentum constraint in the fixed slice gives the fast kinetic matrix

$$
\boxed{G_{ij}=\delta_{ij}I-K_i(d+Z)^{-2}K_j.}
\tag{10}
$$

For example the constraint is

$$
J(d+Z)p_{Y_e}+\sum_iK_i p_{Y_i}+\text{slow-orbital and spin terms}=0.
$$

The part quadratic in the transverse fast momenta gives (10). Terms with child momentum and the spin generator are retained separately in the physical Hamiltonian. They supply (7) and the lower-degree terms; they do not supply a homogeneous fourth-degree child multiplication term at order $d^{-3}$.

Expanding the actual bosonic potential to second order in the transverse fast displacement gives its Hessian

$$
\boxed{
P_{ij}=d^2\delta_{ij}I+2dZ\delta_{ij}+N_{ij},
\qquad
N_{ij}=A\delta_{ij}+K_iK_j-2F_{ij}.
}
\tag{11}
$$

The term $-2F_{ij}$ includes the contraction of the child commutator with $[Y_i,Y_j]$. Omitting it would change the quartic coefficient. The positive fast bosonic frequencies are the square roots of $GP$, or equivalently of the symmetric similar matrix $G^{1/2}PG^{1/2}$.

The quadratic fast fermionic operator has mass matrix $-i[(dJ+K_e)\gamma_e+\sum_iK_i\gamma_i]$. Its squared frequency matrix is

$$
\boxed{
P_F=d^2I+2dZ+
A I_{\mathrm{spin}}
-\sum_{a<b}F_{ab}\gamma^{ab},
}
\tag{12}
$$

where the last sum includes both longitudinal-transverse and transverse-transverse pairs. A sign change of the common gamma-bivector convention has no effect on the traces below. The scalar-center sign gap persists for sufficiently small $B/d$, so the fermionic vacuum energy is the negative-frequency branch used in the expansion.

The fast quadratic vacuum energy is therefore

$$
\mathcal E_{\mathrm{quad}}(d,B)
=\frac12\operatorname{Tr}_{\perp,\mathfrak n}\sqrt{GP}
-\frac14\operatorname{Tr}_{\mathrm{spin},\mathfrak n}\sqrt{P_F}.
\tag{13}
$$

The factors count real bosons and real Majorana fermions. At $B=0$ the two terms are $16d$ and $-16d$.

## Noncommutative trace expansion

No simultaneous diagonalization of the child tuple is used. Expand the product of (10) and (11) as

$$
GP=d^2I+2dZ+U_0+d^{-1}U_1+d^{-2}U_2+O(d^{-3}),
\tag{14}
$$

where the outer variable $d$ is scalar and $Z$ acts diagonally on spatial indices. Direct multiplication gives

$$
\begin{aligned}
(U_0)_{ij}&=A\delta_{ij}-2F_{ij},\\
(U_1)_{ij}&=2K_i[Z,K_j],\\
(U_2)_{ij}&=-\sum_kK_iK_kN_{kj}
+4K_iZK_jZ-3K_iZ^2K_j.
\end{aligned}
\tag{15}
$$

The $d^{-3}$ coefficient of the bosonic part of (13), using cyclicity of the trace to collect noncommuting words, is

$$
\frac14\operatorname{Tr}U_2
-\frac1{16}\operatorname{Tr}U_0^2
-\frac14\operatorname{Tr}(ZU_1)
+\frac38\operatorname{Tr}(Z^2U_0)
-\frac5{16}\operatorname{Tr}Z^4.
\tag{16}
$$

The last trace in (16) includes all eight spatial copies. The gamma trace identities $\operatorname{Tr}_{16}\gamma^{ab}=0$ and

$$
\operatorname{Tr}_{16}(\gamma^{ab}\gamma^{cd})
=-16(\delta_{ac}\delta_{bd}-\delta_{ad}\delta_{bc})
$$

give the fermionic coefficient

$$
\frac12\operatorname{Tr}_{\mathfrak n}A^2
-\frac12\sum_{a<b}\operatorname{Tr}_{\mathfrak n}F_{ab}^2
-3\operatorname{Tr}_{\mathfrak n}(Z^2A)
+\frac52\operatorname{Tr}_{\mathfrak n}Z^4.
\tag{17}
$$

For comparison, the corresponding parts of (16) are

$$
\begin{aligned}
-\frac1{16}\operatorname{Tr}U_0^2
&=-\frac12\operatorname{Tr}_{\mathfrak n}A^2
+\frac12\sum_{i<j}\operatorname{Tr}_{\mathfrak n}F_{ij}^2,\\
\frac38\operatorname{Tr}(Z^2U_0)
&=3\operatorname{Tr}_{\mathfrak n}(Z^2A),\\
-\frac5{16}\operatorname{Tr}Z^4
&=-\frac52\operatorname{Tr}_{\mathfrak n}Z^4.
\end{aligned}
$$

Their cancellation leaves

$$
[d^{-3}]\mathcal E_{\mathrm{quad}}
=-\frac12\sum_i\operatorname{Tr}_{\mathfrak n}F_{ei}^2
+\frac14\operatorname{Tr}(U_2-ZU_1).
\tag{18}
$$

The remaining traces are elementary but essential. Define

$$
P_*=\sum_i\operatorname{Tr}_{\mathfrak n}(K_iZK_iZ),
\qquad
Q_*=\sum_i\operatorname{Tr}_{\mathfrak n}(K_i^2Z^2).
$$

Expanding (15) and using cyclicity gives

$$
\begin{aligned}
\operatorname{Tr}U_2
&=4(P_*-Q_*)-2\sum_{i<j}\operatorname{Tr}_{\mathfrak n}F_{ij}^2,\\
\operatorname{Tr}(ZU_1)&=2(P_*-Q_*).
\end{aligned}
\tag{19}
$$

Finally $F_{ei}=J[Z,K_i]$ and $J^2=-I$, hence

$$
P_*-Q_*=-\frac12\sum_i\operatorname{Tr}_{\mathfrak n}F_{ei}^2.
\tag{20}
$$

Substitution into (18) proves the universal noncommutative trace identity

$$
\boxed{
[d^{-3}]\mathcal E_{\mathrm{quad}}
=-\frac12\sum_{i<j}\operatorname{Tr}_{\mathfrak n}F_{ij}^2
-\frac34\sum_i\operatorname{Tr}_{\mathfrak n}F_{ei}^2.
}
\tag{21}
$$

For the SU(2) child representation in SU(3),

$$
-\operatorname{Tr}_{\mathfrak n}
\bigl(\operatorname{ad}(C)|_{\mathfrak n}\bigr)^2=2|C|^2.
$$

With

$$
V_{4,\perp}=\frac12\sum_{i<j}|[B_i,B_j]|^2,\qquad
V_{4,\parallel}=\frac12\sum_i|[B_e,B_i]|^2,
$$

equation (21) becomes

$$
\boxed{
(E_3)_{\mathrm{quartic}}
=d^{-3}(2V_{4,\perp}+3V_{4,\parallel}).
}
\tag{22}
$$

This is the full homogeneous quartic multiplication coefficient at the radial order under consideration. The remaining fast vertices have lower child degree there: the fast quartic interaction and gauge-spin terms start at order $r^{-2}$ and their next coefficient is linear in $B$; the mixed slow-fast Yukawa vertex similarly produces a child-linear fermion term at order $r^{-3}$. The insertion of the bare child quartic potential in the leading reconstruction metric gives $M V_4$, which is subtracted in (2) because it commutes with the leading fast dressing. Slow derivatives of the section cannot create a fourth-degree child multiplier at this order. Thus none of those terms is an omitted quartic contribution to (22).

The finite trace derivation applies to the coefficient of the same source expansion as (1). Finite child moments, the actual fast inverse, and the complete high-child inverse remain controlled as in the previous note; the high-child Schur term first changes the retained form at order $R^{-5}$. Equation (13) is used only to evaluate a finite coefficient, not to replace the actual complementary resolvent by a quadratic fiber operator.

## Supersymmetric completion

Equations (8) and (22) agree with the kinetic and quartic parts of $[H_2,\mathcal D]$. This agreement alone does not compute a fermionic coefficient. The companion [dressed charge derivation](positive-threshold-dressed-charge.md#charge-rigidity) supplies the missing determination from the actual charge jet:

* A common fast graph removes the off-diagonal part of all sixteen charges through the necessary order, so their normalized squares have the same $E_3$.
* At order $R^{-3}$ the retained charge coefficient is linear in the child Clifford generators and contains only terms linear in $p_B$ and in $[B_a,B_b]$. The apparent cubic slow-Clifford contraction reduces to a linear one exactly.
* At fixed $e$, $\operatorname{Spin}(8)$ and child color covariance leave two parallel/transverse momentum tensors and their two possible partners, and four commutator tensors.
* The computed kinetic tensor fixes the momentum coefficients. After subtracting $[S_\alpha,\mathcal D]$, a tuple with only one nonzero child bracket makes the residual quartic charge square proportional to $|[B_a,B_b]|^2(uI+v\gamma_e)$ on the charge-spinor index. Equation (22), for every real charge spinor, forces $u=v=0$ for both pair types.

This proves $q_{6,\alpha}=[S_\alpha,\mathcal D]$ and then $E_3=[H_2,\mathcal D]$, giving (3). In particular the completed normalized coefficient is

$$
\begin{aligned}
E_3=d^{-3}\bigg[&
-p_e^2-\frac12p_\perp^2
+3V_{4,\parallel}+2V_{4,\perp}\\
&+V_{F,\parallel}+\frac12V_{F,\perp}\bigg],
\end{aligned}
\tag{23}
$$

where the child Yukawa term is split according to its one coordinate index. The fermionic coefficient in (23) is determined by this simultaneous charge-square argument. The separate [one-loop fermion normalization](one-loop-fermion-normalization.md) calculation is compatible with it, but is not substituted for the operator argument.

## Threshold and finite-window normalization

For complete child eigenspaces with energies $e_a,e_b$, (3) gives the basis-independent matrix-element formula

$$
\boxed{
\Pi_{e_a}C_3(z)\Pi_{e_b}
=(e_a-e_b)\Pi_{e_a}\mathcal D\Pi_{e_b}
+48d^{-3}(e_a-z)\delta_{e_a,e_b}\Pi_{e_a}.
}
\tag{24}
$$

Schwartz regularity of the fixed child eigenfunctions justifies moving $H_2$ through these pairings. Thus the entire admitted threshold block, including all ordinary and Clifford multiplicities, obeys

$$
\boxed{\Pi_\tau C_3(\tau)\Pi_\tau=0.}
\tag{25}
$$

The result uses no choice of eigenbasis inside a degenerate child energy. It also does not identify an individual charge with $\sqrt\tau$ inside a fixed ordinary sector.

There is a concrete normalization removing this first coefficient from the whole retained finite window. On the scaled annulus put $\varepsilon=R^{-3}$, $A_\Lambda=\Pi_\Lambda H_2\Pi_\Lambda$, and

$$
\mathcal D_\Lambda(x)=\Pi_\Lambda\mathcal D(x)\Pi_\Lambda,\qquad
T_\varepsilon(x)=(1+\varepsilon M(x))^{-1/2},\qquad
U_\varepsilon(x)=\exp(\varepsilon\mathcal D_\Lambda(x)).
\tag{26}
$$

The child window is finite, so $\mathcal D_\Lambda$ is a smooth bounded skew-Hermitian matrix on the annulus; $U_\varepsilon$ is exactly unitary. The positive scalar $T_\varepsilon$ removes the reconstruction metric. In the sense of the same smooth-profile forms,

$$
\begin{aligned}
T_\varepsilon\mathfrak f_z T_\varepsilon
&=A_\Lambda-\frac{R^{-2}}2\Delta_x-z
+\varepsilon[A_\Lambda,\mathcal D_\Lambda]+O(R^{-4}),\\
U_\varepsilon T_\varepsilon\mathfrak f_zT_\varepsilon U_\varepsilon^{-1}
&=A_\Lambda-\frac{R^{-2}}2\Delta_x-z+O(R^{-4}).
\end{aligned}
\tag{27}
$$

Derivatives of the matrices in (26) acting on the free center kinetic term start at $R^{-5}$ on these profiles, so they lie within the displayed remainder. This is one fixed finite-window normalization. Every lower open channel remains present.

At $z=\tau+\zeta/R^2$, with $\zeta$ bounded, the threshold block of the unnormalized interaction itself now satisfies

$$
\Pi_\tau V_z[g_R,f_R]\Pi_\tau=O(R^{-4})p(G)p(F).
$$

Its contribution to the rescaled free threshold equation is therefore $O(R^{-2})$. This improves the previous finite-profile threshold scaling error. It does not give the same expansion at arbitrary fixed physical outer momentum: oscillatory lower open channels and the full nonlocal tail response require additional symbol estimates.

The next allowed annular interaction order after (27) is $R^{-4}$. Its coefficient has not been evaluated here. No assertion that the first nonzero physical interaction is $R^{-4}$ or $R^{-7}$, and no convergent radial or conormal expansion, follows from the present finite calculation.

## Calculation record

The universal trace algebra is displayed in (14)–(21). The additional exact script [threshold-static-virial.py](threshold-static-virial.py) substitutes four independent symbolic SU(2) vectors into the real cross-block representation and checks the cyclic identities and coefficient (21) with exact arithmetic. Its [recorded output](threshold-static-virial-output.txt) has zero residual for every checked identity. The kinetic coefficient printed in that output is the analytic result (8); it is not an additional numerical test of the differential operator.

The script check covers the new static algebra only. The source-class and full complementary-inverse estimates are the already established ingredients of (1), and the Clifford coefficient completion is the explicit derivation in the companion note. No numerical child eigenfunction, threshold multiplicity truncation, or independent broad audit was used.
