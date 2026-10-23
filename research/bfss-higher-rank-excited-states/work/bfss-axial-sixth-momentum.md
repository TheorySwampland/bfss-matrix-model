# BFSS axial sixth momentum

Date: 2026-10-23. Batch: 088. Status: the complete canonical scalar weight-six symbol on the exact axial factor, in the fixed-action orthogonal dynamical gauge, and its complete outgoing-port restriction. The unit [ENTRY](../ENTRY.md) was reread in full. Inputs are the [zero-momentum canonical sixth coefficient](bfss-axial-canonical-sixth.md), [orthogonal dynamical cubic jet](bfss-axial-port-dynamical-cubic-jet.md), and [canonical launch](bfss-axial-port-canonical-lift.md). The new [bare quartic lift](bfss-axial-bare-quartic.md) supplies an explicit regular action/phase construction. The proof and new arithmetic record await independent review.

Write

$$
k_0=\langle qU\rangle,\qquad
U_2=\langle U^2\rangle,\qquad B=\langle W^2\rangle,\qquad
\ell=\langle g^2\rangle-\langle C,J_b^\dagger C\rangle,
\tag{1}
$$

with the same unit-amplitude periodic functions as the preceding notes. The complete answer is

$$
\boxed{\begin{aligned}
H_{6,A}={1\over A^2}\bigl[&
\mathcal V_{6,\rm can}(x,y)
+A_{ss}x^2P_s^2+B_{ss}y^2P_s^2\\
&+A_{cc}x^2P_c^2+B_{cc}y^2P_c^2
+D_{sc}xyP_sP_c\bigr],
\end{aligned}}
\tag{2}
$$

where \(\mathcal V_{6,\rm can}\) is the complete \(A=1\) configuration polynomial already derived, and all five new coefficients are

$$
\boxed{\begin{aligned}
A_{ss}&=\frac92U_2,& B_{ss}&=-\frac{25}{6},\\
A_{cc}&=\frac{29}{12}-\frac52k_0-9\mu^2-9\mu B-18\mu^2\ell,\\
B_{cc}&=\frac{53}{4}\mu-\frac92B,\\
D_{sc}&=\frac{5k_0}{\mu}+\frac{25}{3}\mu+36\mu\ell.
\end{aligned}}
\tag{3}
$$

Thus no scalar monomial of weight six on this two-pair factor remains unspecified. The result is a formal canonical symbol, not a numerical bound for its higher remainder. It does not reduce the full quantum Hilbert space to this factor.

For orientation, arithmetic combinations of archived values give

| Coefficient | Decimal guide | New conservative enclosure |
| --- | ---: | ---: |
| \(A_{ss}\) | 0.9958065857 | \(0.994<A_{ss}<1.006\) |
| \(B_{ss}\) | −4.1666666667 | exactly \(-25/6\) |
| \(A_{cc}\) | −2.4097754081 | \(-2.497<A_{cc}<-2.303\) |
| \(B_{cc}\) | 5.9574917804 | \([5.9574917804\pm1.41\cdot10^{-11}]\) |
| \(D_{sc}\) | 16.3194021168 | \(15.30<D_{sc}<16.70\) |

The decimal guides inherit the uncertified status of the older Green values. The separate conservative enclosures use inequalities and already accepted balls, without running those older solvers again.

## Complete symbol and gauge

The leading Hamiltonian is

$$
H=h_0(I)+H_4+H_6+\cdots,\qquad
h_0=3A^4,\qquad
H_4=\frac12P_s^2-\frac\mu2P_c^2+\mathcal V_4,
$$

$$
\mathcal V_4=\frac\kappa4x^4-9\mu x^2y^2+\frac34y^4.
\tag{4}
$$

Use the action-dependent Floquet frame for every \(A\), the exact fast action \(I\), and the orthogonal dynamical configuration normalization through cubic order. Its momenta are canonical. In particular the cubic resonant point/cotangent reparametrization has already been fixed; it cannot subsequently be changed while leaving the coefficients in (3) unchanged.

The physical factor has mass matrix \(M=\operatorname{diag}(6,1,1)\) in \((r,s,b)\), positive kinetic energy, and the exact potential used in the preceding calculation. All bosonic gauge and spatial moments vanish identically on it. The fast phase and action remain part of the canonical reconstruction.

Reversibility makes the averaged scalar Hamiltonian even in \((P_s,P_c)\). At weight six, where \(Q\) has weight one and \(P\) has weight two, this leaves \(Q^6\) and \(Q^2P^2\). The exact cubic-profile reflection \((y,P_c)\mapsto(-y,-P_c)\) leaves precisely the five momentum monomials in (2). Terms \(Q^4P\) and \(P^3\) are excluded by reversal. This proves that the list is exhaustive.

For clarity, the configuration polynomial in (2) is still the separate dynamical conversion

$$
\mathcal V_{6,\rm can}
=\mathcal V_{6,\rm cell}+\frac\ell2(\mathcal V_{4,y})^2.
\tag{5}
$$

Consequently its four coefficients are \(a_{\rm cell}\), \(b_{\rm cell}+162\mu^2\ell\), \(c_{\rm cell}-54\mu\ell\), and \(d_{\rm cell}+9\ell/2\). The complete pure-cubic coefficient remains \(3-9B/\mu\). Neither the old static values nor the bare quartic coefficients are silently substituted for canonical ones.

## Momentum column with action incidence

Work at \(A=1\) until the final scaling. Let \(V_1'=U\), with zero mean, and put

$$
q'=r_0,\quad U''=-q,\quad W'=q^2-\mu,\qquad
g=-r_0-qW,\qquad K=q^3-r_0W,\qquad \beta=5/\sqrt3.
\tag{6}
$$

The symbol \(r_0\) here is the derivative of the unit fast profile, not the physical radial coordinate. Let \(X(t,Q,P)\) be the canonical reconstruction in physical coordinates and write, at \(P=0\),

$$
A=X_Q=F+A_1+A_2+\cdots,\qquad
Y=X_P=Y_0+Y_1+Y_2+\cdots,
$$

$$
F=\begin{pmatrix}0&0\\1&0\\0&q\end{pmatrix},\qquad
Y_0=\begin{pmatrix}0&0\\0&0\\0&g\end{pmatrix},\qquad
G_0=\operatorname{diag}(1,-\mu).
\tag{7}
$$

The coefficient subscripts give ordinary configuration degree. From the already fixed second configuration cell,

$$
A_1=
\begin{pmatrix}
0&-qy/6\\
\sqrt3Ux&-\beta qy\\
\beta y&\beta x
\end{pmatrix}.
\tag{8}
$$

The required first momentum-column correction is

$$
\boxed{
Y_1=
\begin{pmatrix}
0&(r_0+2qW)y/12\\
-2\sqrt3V_1x&-\beta gy\\
0&-\beta Wx
\end{pmatrix}.
}
\tag{9}
$$

The radial entry is indispensable. It is the quadratic action/phase lift, not a physical group charge. The companion bare-quartic note derives it from a smooth exact canonical map and retains its phase correction through the breathing collapse.

The other entries follow from the full cubic homological generator. For example its two-momentum part is

$$
G_{3,2P}=6aV_1xP_s^2+\beta g\,yP_sP_c+\beta R\,xP_c^2,
\quad a=\frac1{2\sqrt3},
$$

$$
R=\frac12(q^2r_0+2q^3W-r_0W^2).
\tag{10}
$$

Together with the one-momentum part already derived, the inverse Lie transformation gives (9). The apparent extra cubic-column terms simplify by \(2qR+gK=W\). The new exact script verifies the physical Jacobi equation and the pointwise first-order symplectic identity for the complete matrix (9), including its radial row.

## Effective kinetic matrix

Let the new effective kinetic matrix be \(G(Q)=G_0+G_2(Q)+\cdots\), so the desired momentum polynomial is \(P^{\mathsf T}G_2P/2\). Put \(\mathsf K=D_Q^2\mathcal V_4\). At \(P=0\), differentiating the physical reconstruction along Hamilton's equations gives, through configuration degree two,

$$
\Pi_Q=M(A_t-Y\mathsf K)+O(|Q|^3),\qquad
\Pi_P=M(Y_t+AG)+O(|Q|^3).
\tag{11}
$$

Terms such as \(Y_Q\nabla\mathcal V_4\) start at degree three here. The fast frequency differs from its background value only at weight six, because \(H_4\) is action independent. It therefore does not add a missing term to (11). The physical radial components in (8)–(9) already retain the lower action/phase coupling.

Canonical symplectic normalization, followed by fast averaging and integration by parts, gives

$$
\boxed{
I_2=\langle A^{\mathsf T}MA\rangle G
-2\langle A_t^{\mathsf T}MY\rangle
+\mathsf K\langle Y^{\mathsf T}MY\rangle+O(|Q|^3).
}
\tag{12}
$$

The physical linearized equation similarly gives

$$
J_XY=2MA_tG-MY\mathsf K G+O(|Q|^3),
\qquad J_X=-M\partial_t^2-D^2V(X).
\tag{13}
$$

These identities determine \(G_2\) without choosing an arbitrary quartic generator.

Write \(D^2V(X)=H_0+H_1+H_2+\cdots\). Expanding (13) at degree two gives

$$
J_0Y_2=H_1Y_1+H_2Y_0+2MA_{2,t}G_0
+2MF_tG_2-MY_0\mathsf K G_0.
\tag{14}
$$

The unknown \(Y_2\) drops out of the projected form of (12). The shear row has \(F_{s,t}=0\). For the cubic row use \(J_bg=-2\mu q'\) and self-adjointness in (14). The coefficient multiplying \(G_{2,cj}\) after that elimination is

$$
\mu-\frac{2\langle q'g\rangle}{-\mu}
=-\frac1\mu,\qquad
\langle q'g\rangle=-\frac{1+\mu^2}{2},
\tag{15}
$$

so no singular inversion is left.

## Explicit projection

Orthogonality of the actual cubic configuration cell implies \(\langle F^{\mathsf T}MA_2\rangle=0\). Thus its quadratic position Gram is simply

$$
N=\langle A_1^{\mathsf T}MA_1\rangle
=\begin{pmatrix}
3U_2x^2+25y^2/3&(25/3-5k_0)xy\\
(25/3-5k_0)xy&25x^2/3+17\mu y^2/2
\end{pmatrix}.
\tag{16}
$$

Write the cubic dynamical configuration as \(B_{3,b}=\rho(t)x^2y+\chi(t)y^3\). The established functions are

$$
\rho=\frac52\left(U-\frac{k_0}{\mu}q\right)-18\mu J_b^\dagger C,\qquad
\chi=3\Lambda,\qquad J_b\Lambda=3h+C,
\quad h=q^3-\frac{q}{3\mu}.
\tag{17}
$$

Set \(\mathcal R=\langle C\rho\rangle\), \(\mathcal S=\langle C\chi\rangle\). Using \(\langle qB_{3,b}\rangle=0\),

$$
E=\langle A_{2,t}^{\mathsf T}MY_0\rangle
=\begin{pmatrix}
0&\mathcal Rxy\\
0&\mathcal Rx^2/2+3\mathcal Sy^2/2
\end{pmatrix}.
\tag{18}
$$

For a reproducible finite projection, define

$$
D=\langle A_{1,t}^{\mathsf T}MY_1\rangle,\quad
T=\operatorname{diag}(0,\langle g^2\rangle),\quad
Z_j=\langle g(H_1Y_1+H_2Y_0)_{bj}\rangle,\quad
\kappa_s=1,\ \kappa_c=-\mu.
$$

Then (12)–(15) give both rows explicitly:

$$
\begin{aligned}
G_{2,sj}&=2(D+E)_{sj}-(NG_0)_{sj}-(\mathsf KT)_{sj},\\
G_{2,cj}&=Z_j+2\kappa_jE_{jc}
+2\kappa_c(D+E)_{cj}
-\kappa_c(NG_0)_{cj}
-\kappa_c(\mathsf KT)_{cj}
-\kappa_j\mathsf K_{cj}\langle g^2\rangle.
\end{aligned}
\tag{19}
$$

Only the following Hessian entries are needed for \(Z_j\):

$$
(H_1)_{b,*}=(4q^2y,-2\beta q^2y,-2\beta qx),\qquad
(H_2)_{bb}=(7/6-5qU)x^2+11q^2y^2.
\tag{20}
$$

All entries retain the original mass metric. In particular the radial term in (9) contributes to (20) paired with \(Y_1\).

The averages in (19) close by integration by parts. With \(J=\langle gU'\rangle\),

$$
\begin{aligned}
\langle g^2\rangle&=\tfrac13+\mu^2+\mu B,&
\langle q^2g^2\rangle&=(\mu+B-\mu^3)/3,\\
\langle qWg\rangle&=\tfrac16-\mu^2/2-\mu B,&
\langle q^3Wg\rangle&=(\mu^3-B)/3,\\
\langle CU\rangle&=(\mu^{-1}+\mu)k_0+2J,&
\langle q^2gV_1\rangle&=-J/2-\mu k_0,\\
\langle qUg^2\rangle
&=-\tfrac13+\mu^2/2+\mu B/2-\mu^2k_0-2\mu J.
\end{aligned}
\tag{21}
$$

For the last identity, differentiate \(R\) in (10), obtaining \(R'=qg^2-\mu g'+\mu^2q\); integration using \(U''=-q\) and \(W'=q^2-\mu\) gives \(\langle U'R\rangle=1/3-\mu^2/2-\mu B/2+\mu J\). The remaining identities follow from the same derivative rules and \(q'^2=1-q^4\).

Finally,

$$
\mathcal R=\frac52\langle CU\rangle-18\mu(\langle g^2\rangle-\ell),\qquad
\mathcal S=3\mu B-\frac{1-3\mu^2}{2}+\frac{3B}{\mu}.
\tag{22}
$$

Substitution in (19) cancels \(J\), yields a symmetric matrix \(G_2\), and gives exactly (3). This cancellation and every matrix extraction are verified by the new symbolic source. The bare-quartic polynomial alone would not give (3), because its cubic homological transformation and orthogonal coordinate normalization are essential.

All terms scale by \(A^{-2}\): this follows either by restoring the action-dependent frame in (7)–(10), or by the original homogeneous scaling \(Q\mapsto AQ,\ P\mapsto A^2P,\ H\mapsto A^4H\).

## Complete outgoing-port coefficient

For the exact canonical port relation

$$
x=\delta,\quad y=0,\qquad
P_s=\eta\delta^2,\qquad
P_c=-\sqrt{\frac{\eta^2+\kappa/2}{\mu}}\,\delta^2,
\tag{23}
$$

one has \(H_4=0\). Equations (2)–(3) give every scalar contribution at the next weight:

$$
\boxed{
H_{6,A}\big|_{\rm port}=A^{-2}\delta^6\,\Xi(\eta),\qquad
\Xi(\eta)=a_{\rm cell}+\frac92U_2\eta^2
+A_{cc}\frac{\eta^2+\kappa/2}{\mu}.
}
\tag{24}
$$

The other terms vanish at \(y=0\), and the configuration coefficient is \(a_{\rm can}=a_{\rm cell}\). For the already specified family member \(\eta=-93/100\), the new conservative enclosure proves

$$
\boxed{-6.53<\Xi(-93/100)<-5.47.}
\tag{25}
$$

An uncertified arithmetic guide is \(-5.5240928467\). This is the coefficient of the complete canonical port, including its momentum; the positive pure-cubic zero-momentum coefficient is not its replacement.

If total energy is kept at \(h_0(I_0)\), the first formal fast-action adjustment for this exact canonical port is therefore

$$
I-I_0=-\frac{A^{-2}\Xi(\eta)}{\omega(A)}\delta^6+O(\delta^7).
\tag{26}
$$

Its leading sign is positive at the specified direction. Equation (26) does not assign that coefficient to the older truncated physical representative: its omitted launch corrections also change the energy at weight six. Nor does it bound the finite-\(\delta\) remainder.

## New check and inherited bound

The [new source](bfss-axial-sixth-momentum.py) and [record](bfss-axial-sixth-momentum.json) perform exact SymPy 1.14.0 jet algebra and 224-bit Arb arithmetic through python-flint 0.9.0. They do not call a previous Green solver, Fourier coefficient program, or trajectory. The script verifies the first-order physical momentum-column equation, pointwise symplectic normalization, the projected second-order matrix, its symmetry, and all five coefficients. Decimal guides are computed only by combining archived values.

The conservative bounds use accepted enclosures for \(\mu,\kappa,\omega_0,B,U(0)\). No precision claim is imported from the old uncertified Green values. Instead,

$$
\frac{k_0^2}{\mu}\le U_2\le\frac{\mu}{\omega_0^4},\qquad
0<\langle h,J_b^\dagger h\rangle
\le\frac{3\mu/5-1/(9\mu)}{9\omega_0^2-2},
$$

$$
\ell=\frac23-\frac{2B}{\mu}-9\langle h,J_b^\dagger h\rangle.
\tag{27}
$$

The first bounds are Cauchy and the half-antiperiodic Fourier gap. The second uses the established Jacobi gap, and \(\|h\|_2^2=3\mu/5-1/(9\mu)\).

For the pure-shear coefficient in (24), write the known exact static formula

$$
a_{\rm cell}=-\frac\mu{288}
+\frac98\langle f,(-\partial_t^2)^\dagger f\rangle
+\frac3{16}\langle qU^3\rangle+\frac9{32}U_2,\qquad f=qU-k_0.
$$

Its necessary bounds follow from

$$
0\le\langle f,(-\partial_t^2)^\dagger f\rangle
\le\frac{U_2-k_0^2}{4\omega_0^2},\qquad
0\le\langle qU^3\rangle\le U(0)U_2.
\tag{28}
$$

Here \(U\) has the sign of \(q\) and its maximum absolute value is \(U(0)\), as follows from \(-U''=q\) with Neumann–Dirichlet conditions on the first quarter period. These inequalities suffice for (25); no earlier static coefficient is reevaluated.

## Scope

The formal scalar axial \(H_6\) is now complete in the specified gauge. A bounded higher canonical remainder, a numerical ball containing the omitted physical launch, and a validated continuation of that whole ball remain separate tasks. The exact positive-kinetic factor's valley-return theorem does not follow from this finite Taylor symbol.

The complete quantum source retains all transverse normal variables, the full Clifford transport, physical covariance, and every rest output. The scalar two-pair calculation does not define a quantum reducing sector, give a full returning Poisson germ, or remove endpoint current. The original positive-point-spectrum question remains open.
