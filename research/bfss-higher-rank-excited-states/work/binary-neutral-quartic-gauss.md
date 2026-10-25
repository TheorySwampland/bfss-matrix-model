# Binary neutral quartic Gauss relation

Date: 2026-10-25. Batch: 096. The [entry](../ENTRY.md) was reread fully on resuming the exploration. This note identifies exactly how four combinations in the [sixteen-dimensional neutral quartic basis](binary-neutral-quartic-invariant.md) trade into scalar and orbital-current terms under the physical child Gauss constraint. The scalar contractions are retained. The resulting representative has twelve static quartics, but no coefficient of the effective Hamiltonian is evaluated.

The accepted physical constraint is $L^a+S_N^a=0$ on the retained coefficient module; see [physical Gauss reduction](binary-child-clifford-connection.md#physical-gauss-reduction). Equivariance of the normalized dressed graph preserves this constraint. The calculation below uses the entire neutral Clifford fiber and the complete child differential output.

## Color and Clifford normalization

Fix the center direction and split the neutral spinor into its two real Spin(8) chiralities. Let $\eta^\tau_{aA}$, $\tau=s,c$, $A=1,\ldots,8$, be Hermitian Majoranas with

$$
\{\eta^\tau_{aA},\eta^{\tau'}_{bB}\}
=\delta_{\tau\tau'}\delta_{ab}\delta_{AB}.
\tag{1}
$$

Color $a=0$ is the center and $a=1,2,3$ is the child adjoint. Use the bilinears

$$
x^\tau_a=\sum_A\eta^\tau_{0A}\eta^\tau_{aA},
\qquad
y^\tau_a=\frac12\epsilon_{abc}
\sum_A\eta^\tau_{bA}\eta^\tau_{cA},
\qquad
J^\tau_a=-iy^\tau_a,\quad K^\tau_a=-ix^\tau_a.
\tag{2}
$$

Both $J^\tau$ and $K^\tau$ are Hermitian child-color vectors. The full neutral color generator is $J=J^s+J^c$. Divide the physical color generators by their common trace-normalization factor so their structure constants are $\epsilon_{abc}$. In the same convention,

$$
L_a=\epsilon_{abc}\sum_iB_i^b p_{B_i^c},
\qquad
(L_a+J_a)f=0.
\tag{3}
$$

The common rescaling of the color generators does not change the kernel of the physical constraint. Direct Clifford commutators give $[J_a,\eta^\tau_{dA}]=i\epsilon_{adb}\eta^\tau_{bA}$. The center Majoranas commute with $J_a$. These identities fix the relative sign in (3).

All dot products below contract child color. Let $[\cdot]_4$ denote pure Clifford grade four, including antisymmetrization of the full Majorana product. Define seven members of the existing invariant basis by

$$
\begin{gathered}
A_s=[y^s\cdot y^s]_4,\quad A_c=[y^c\cdot y^c]_4,\quad
C=[y^s\cdot y^c]_4,\\
D_s=[x^s\cdot y^s]_4,\quad D_c=[x^c\cdot y^c]_4,\quad
E=[x^s\cdot y^c]_4,\quad F=[y^s\cdot x^c]_4.
\end{gathered}
\tag{4}
$$

The other nine invariant basis members will remain unchanged.

## Exact graded contraction

For each chirality and fixed color $a$, the cyclic expression for $y^\tau_a$ is a sum of eight products of two distinct Majoranas. Each square has scalar part $-1/4$. Different spinor components have no contraction, so

$$
y^\tau\cdot y^\tau=A_\tau-6I,
\qquad
y^s\cdot y^c=C.
\tag{5}
$$

There is no Clifford-grade-two remainder. In $x^\tau_a y^\tau_a$, the color indices are respectively $(0,a)$ and its two complementary child colors. They are disjoint, so this product is pure grade four. Cross-chirality products also have no contraction. Therefore

$$
x^s\cdot y^s=D_s,\quad x^c\cdot y^c=D_c,\quad
x^s\cdot y^c=E,\quad y^s\cdot x^c=F.
\tag{6}
$$

Combining (2), (5) and (6) gives four exact operator identities on the full neutral module:

$$
\boxed{\begin{aligned}
A_s+C&=6I-J\cdot J^s,&
A_c+C&=6I-J\cdot J^c,\\
D_s+E&=-J\cdot K^s,&
D_c+F&=-J\cdot K^c.
\end{aligned}}
\tag{7}
$$

The contracted ordering is unambiguous: $\sum_a[J_a,J^\tau_a]=\sum_a[J_a,K^\tau_a]=0$. Consequently the total $J_a$ can be placed on the right before applying the physical constraint. The [new exact Clifford script](binary-neutral-quartic-gauss.py) checks (5)–(7) by rational multiplication of ordered Majorana monomials. The four products have scalar parts $-6,-6,0,0$ and respectively $276,276,368,368$ nonzero grade-four terms; all other grades and identity residuals vanish. Its [record](binary-neutral-quartic-gauss.json) also checks the contracted ordering and total scalar part $-12$.

The constants in (7) are quantum contractions. Replacing the Majoranas by Grassmann variables too early would lose them.

## Physical representative

The orbital operators $L_a$ commute with all neutral bilinears. Applying (3) to (7) on the physical smooth core gives

$$
\boxed{\begin{aligned}
(A_s+C)f&=(6I+L\cdot J^s)f,&
(A_c+C)f&=(6I+L\cdot J^c)f,\\
(D_s+E)f&=(L\cdot K^s)f,&
(D_c+F)f&=(L\cdot K^c)f.
\end{aligned}}
\tag{8}
$$

These are identities of differential operators on constrained fields. They do not set the fermion color generator to zero on the complete child output. The chiral projectors depend on the center direction, but $L_a$ differentiates only the child coordinates, so this dependence creates no commutator in (8).

In particular,

$$
\boxed{(A_s+A_c+2C)f=(12I-L^2)f.}
\tag{9}
$$

Thus an actual order-five term proportional to the orbital color Casimir can change both the static quartic and scalar part after physical reduction. A frozen four-Yukawa/gauge computation alone cannot determine that combined physical coefficient.

Let an invariant static quartic have the expansion

$$
V_4=a_sA_s+a_cA_c+a_0C
+b_sD_s+b_cD_c+b_EE+b_FF+V_{\mathrm{other}},
\tag{10}
$$

where $V_{\mathrm{other}}$ is in the span of the other nine basis members. Then its exact physical representative is

$$
\boxed{\begin{aligned}
V_4f={}&\bigl[
(a_0-a_s-a_c)C+(b_E-b_s)E+(b_F-b_c)F
+V_{\mathrm{other}}\\
&\quad+6(a_s+a_c)I
+L\cdot(a_sJ^s+a_cJ^c+b_sK^s+b_cK^c)
\bigr]f.
\end{aligned}}
\tag{11}
$$

The same formula holds with a scalar center-dependent factor such as $m^{-5}$, which commutes with the child color derivative. It retains twelve static quartics, one displayed scalar contribution and the four corresponding orbital-current coefficients. The complete operator has not been reduced to twelve numbers: its differential partners remain essential.

For a smooth physical field evaluated at $B=0$, $L_af$ vanishes at that point, since every $L_a$ contains a factor $B$. Equation (8) then gives the pointwise values $A_s+C=6I$, $A_c+C=6I$, and $D_s+E=D_c+F=0$ on that fiber. This pointwise consequence does not justify dropping the orbital terms from a neighborhood, a source norm or the effective differential operator.

## Scope of the four relations

These are all invariant relations obtained by contracting one total fermion Gauss generator with a Clifford-degree-two vector multiplier. Indeed a Spin(8)-scalar bilinear can pair two equal chiralities only. Its color tensor is antisymmetric, with

$$
\Lambda^2(1\oplus3)=3\oplus3.
\tag{12}
$$

For the two chiralities the resulting four vector multipliers are precisely $x^s,y^s,x^c,y^c$. Their four grade-four products in (7) are independent in the established sixteen-element basis: the two center-degree-zero rows have respective coefficients on $A_s,A_c$, and the two center-degree-one rows have respective coefficients on $D_s,D_c$. Eliminating those four members yields (11).

This is a statement about the quadratic-multiplier part of the Gauss ideal. Higher Clifford-degree multipliers, additional discrete symmetries, or other differential identities might produce further relations; none is assumed here. The result does not compute the [frozen neutral quartic candidate](binary-fifth-order-neutral-quartic-ledger.md), prove its physical completeness, or improve the full $O(R^{-5})$ remainder. Its purpose is to preserve the exact scalar and momentum terms when that candidate is combined with the actual order-five physical ledger. The new identities await independent review.
