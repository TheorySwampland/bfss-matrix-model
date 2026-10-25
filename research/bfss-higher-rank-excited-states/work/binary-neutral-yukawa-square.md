# Binary neutral Yukawa square

Date: 2026-10-25. Batch: 096. This exact contraction expresses the longitudinal and transverse child-Yukawa force squares in the complete neutral quartic basis. It also evaluates the constant quartic map for all seven child-linear fermionic coordinate functions. The calculation is a comparison map for the actual frozen coefficient; it does not replace the outstanding physical source sum.

Batch-097 convention correction: this script uses the globally plus-Yukawa convention and codes the first three coordinate functions with minus the literal $A_r$ sign. Equation (4) and the map labels below now state those signs. The exact arrays, rank and image conclusions are unchanged; see [the sign-convention record](binary-yukawa-sign-convention.md).

## Force square

Use the actual trace-orthonormal child Yukawa operator and its constant derivatives

$$
F_{ia}=\partial_{B_i^a}V_F
=\frac12\eta^{\mathsf T}
\bigl(\Gamma_i\otimes\operatorname{ad}(q_a)|_{\mathrm{neutral}}\bigr)\eta,
\qquad a=1,2,3.
\tag{1}
$$

The neutral Majoranas obey $\{\eta_p,\eta_q\}=\delta_{pq}$. The spin-adjoint generators in the quartic basis remain $T_{ij}=\Gamma_i\Gamma_j$, with no factor $1/2$. Put $A_s=[y^s\cdot y^s]_4$, $A_c=[y^c\cdot y^c]_4$, $C=[y^s\cdot y^c]_4$, $V=[v^s:v^c]_4$ and $T=[\sum_{a,b}t^s_{ab}:t^c_{ab}]_4$. Here the subscript means pure Clifford grade four, and products may equivalently be calculated in the exterior algebra.

The [new exact contraction](binary-neutral-yukawa-square.py), with its [recorded output](binary-neutral-yukawa-square.json), gives

$$
\boxed{
\begin{aligned}
\left[\sum_aF_{ea}^2\right]_4&=-2A_s-2A_c+4C,\\
\left[\sum_{\alpha\perp e,a}F_{\alpha a}^2\right]_4
&=4C+\frac23V-T.
\end{aligned}}
\tag{2}
$$

The script imports only reusable vertex and invariant definitions from the frozen-contraction module, whose coefficient calculation is guarded by its main entry. It does not run that previous contraction again. It constructs the bilinear derivatives (1), takes their exterior squares, and solves in the same sixteen determining monomial functionals. All arithmetic in this new calculation is exact.

Combining (2) with the [actual frozen result](binary-neutral-quartic-contraction.md) gives

$$
\boxed{
K_{4,\mathrm{frozen}}^{(4)}
=-\frac14\left[\sum_{\alpha\perp e,a}F_{\alpha a}^2\right]_4
-\frac52C.
}
\tag{3}
$$

In particular the frozen result does not belong to the two-dimensional span of the force squares in (2) before using the physical Gauss relation. This is a statement in the full neutral exterior carrier, without projection onto a child state.

## Seven-coordinate map

Let $A_0(B),\ldots,A_6(B)$ be the seven explicit real antisymmetric matrices of the [fermion-frame basis](binary-fermion-frame-basis.md#linear-frame), and set

$$
\widehat Q_r(B)=\epsilon_r\mathfrak f(A_r(B)),
\qquad (\epsilon_0,\ldots,\epsilon_6)=(-1,-1,-1,1,1,1,1),
\qquad
\mathfrak f(A)=\frac i2\eta^{\mathsf T}A\eta.
\tag{4}
$$

These functions include the three child-block and four child–center cross-block tensors; the full neutral carrier is retained. The [exact fermionic stress identity](binary-fermionic-stress-identity.md) identifies the constant quartic part of the corresponding double commutator as the map

$$
\mathcal C(\widehat Q_r)
=-\frac12\left[
\sum_{i,a}
(\partial_{B_i^a}\widehat Q_r)F_{ia}
\right]_4.
\tag{5}
$$

The new script evaluates (5) directly; it does not infer it from the frozen coefficient. Define four additional exterior quartics $U_s=x^s\cdot y^s$, $U_c=x^c\cdot y^c$, $P=x^s\cdot y^c$ and $Q=y^s\cdot x^c$. With the common factor $\sqrt2/2$ taken out, the complete seven columns are

$$
\boxed{
\begin{array}{c|l}
r&(2/\sqrt2)\,\mathcal C(\widehat Q_r)\\ \hline
0&-A_s+A_c\\
1&-A_s-A_c+2C\\
2&2C+\tfrac13V-\tfrac12T\\
3&U_s-U_c-P+Q\\
4&U_s+U_c-P-Q\\
5&2P+2Q\\
6&-2P+2Q.
\end{array}}
\tag{6}
$$

The map has exact rank seven. Its first three columns are independent in the pure-child sector; its last four are independent in center degree one. The same exact solve gives

$$
K_{4,\mathrm{frozen}}^{(4)}
\notin\operatorname{span}\{\mathcal C(\widehat Q_0),\ldots,\mathcal C(\widehat Q_6)\}
\tag{7}
$$

as an ambient neutral quartic identity before Gauss substitution. Thus even the larger seven-coordinate class cannot remove the isolated frozen coefficient by matching its constant quartic alone.

## Gauss comparison

The exact Gauss identity is $G_4=A_s+A_c+2C=12I-L_{\mathrm{child}}^2$ on physical fields; the scalar twelve is essential. Combining it algebraically with (2) gives the useful comparison

$$
\boxed{
K_{4,\mathrm{frozen}}^{(4)}
=-\frac5{16}\left[\sum_aF_{ea}^2\right]_4
-\frac14\left[\sum_{\alpha\perp e,a}F_{\alpha a}^2\right]_4
-\frac58G_4.
}
\tag{8}
$$

Equivalently its physical representative contains $-15I/2+(5/8)L_{\mathrm{child}}^2$ in addition to the two force-square terms. This is the [exact Gauss reorganization](binary-neutral-quartic-gauss.md), not a deletion of the color current or a prediction for the additional physical source.

The seven-coordinate map is only the constant quartic part of a full double commutator. Its momentum, quadratic-child bilinear and scalar partners must agree with the actual physical coefficient before a coordinate removal is justified. The [new force-frame contraction](binary-neutral-force-frame.md) now evaluates the momentum-graph derivative of $V_F$ together with the odd Yukawa/gauge momentum routes, completing the direct Cartesian constant quartic. The actual child metric and connection-current sectors remain separate physical inputs. Neither (7) nor (8) settles their physical Gauss-reorganized sum or improves the existing $O(R^{-5})$ source estimate. The new contraction and comparison await independent review.
