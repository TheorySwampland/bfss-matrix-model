# Binary cubic partner comparison

Date: 2026-10-25. Batch: 098. The [entry](../ENTRY.md) was reread fully. The complete actual connection now matches the known force-stress and scalar-metric current, plus one determined quadratic fermion-frame gradient. This note proves that identity and gives its required scalar-sextic and cubic-bilinear multiplication partners. Those partners are compatibility targets, not physical values inferred from the connection.

## Complete current

Use $h=B_e$, $u=p_e$, $v_i=B_i$, $w_i=p_i$ for the eight transverse directions. Set $E(x)y=x\times y$, $S(x,y)=xy^{\mathsf T}+yx^{\mathsf T}$ and
$$
M(x,y)=S(x,y)-2(x\cdot y)I_3,
\qquad \mathfrak f(A)=\frac i2\eta^{\mathsf T}A\eta.
\tag{1}
$$

The [actual mixed calculation](binary-mixed-child-connection.md) and [same-direction slices](binary-first-child-connection-slice.md) give the full connection, suppressing $m^{-5}$:
$$
\begin{aligned}
\mathcal A_{\rm act}=\mathfrak f\Bigl(
&E(h\times u)\otimes I\\
&+\frac14\sum_i[M(h,w_i)+M(v_i,u)]\otimes\Gamma_e\Gamma_i\\
&+\frac18\sum_{i<j}[M(v_i,w_j)-M(v_j,w_i)]\otimes\Gamma_i\Gamma_j
\Bigr).
\end{aligned}
\tag{2}
$$
Every child–center and center–center entry is zero. All matrices here act in the child block of the full neutral module.

Put
$$
\begin{gathered}
D_h=E(h)\otimes\Gamma_e,\quad D_v=\sum_iE(v_i)\otimes\Gamma_i,\quad D=D_h+D_v,\\
P_0=I_3\otimes\sum_i(h\cdot v_i)\Gamma_e\Gamma_i,\quad
P_1=\sum_iS(h,v_i)\otimes\Gamma_e\Gamma_i,\\
P_G=\frac18(2P_0-P_1)=-\frac18[D_h,D_v],
\qquad G_2=\mathfrak f(P_G).
\end{gathered}
\tag{3}
$$

Let $\mathcal C_F$ be the momentum symbol of $S_F=-[H_2,[H_2,Q_F]]/2$, $Q_F=(V_e-V_v)/8$, from the [ordered comparison](binary-linear-connection-basis.md). The exact identity is
$$
\boxed{
\mathcal A_{\rm act}
=\mathcal C_F+\frac18J\cdot(9\ell_e-\ell_v)
+\sum_A(\partial_A G_2)p_A.
}
\tag{4}
$$
Here $\ell_e=h\times u$, $\ell_v=\sum_iv_i\times w_i$, and $J=\mathfrak f(E\otimes I)$ is the full neutral color generator.

To prove (4), use $\{E(x),E(y)\}=M(x,y)$ and the gamma relations. The mixed part of $\mathcal C_F$ has coefficient $3M/8$; subtracting it from (2) leaves $-M/8$, exactly the derivative of (3). Its unequal-transverse part already equals the last line of (2). Its diagonal color currents are completed by the displayed Gauss term. This proves the full polynomial identity, without selecting a neutral state. The [new exact algebra](binary-cubic-partner-comparison.py) also evaluates it with zero full-matrix residual using the actual coefficient record; it does not rerun a physical jet.

Thus every component of the twenty-dimensional linearized-curvature obstruction is zero. The gradient fixes the frame (3). Since this invariant quadratic matrix is harmonic,
$$
C_2:=-i[G_2,H_2]
=\operatorname{Op}^{\rm W}\sum_A(\partial_AG_2)p_A-i[G_2,V_F].
\tag{5}
$$
Its cubic multiplication term is compulsory; no constant ordering term is omitted.

## Required multiplier

The actual child potential and a consistent Yukawa convention are
$$
U=\sum_{i<j}|B_i\times B_j|^2,\qquad
V_F=s\sqrt2\,\mathfrak f(D),\quad s=\pm1.
\tag{6}
$$
The finite fast scripts use $s=+1$, equivalent to the input $s=-1$ as stated in [the convention record](binary-yukawa-sign-convention.md).

Define $Q=\sum_i v_iv_i^{\mathsf T}$, $t=\operatorname{Tr}Q$ and $a=|h|^2$. The already determined scalar-coordinate vector is
$$
g_h=-ah+\frac74th-\frac14Qh,\qquad
g_{v_i}=\left(\frac32a-\frac38t\right)v_i.
\tag{7}
$$
For $D_g=\operatorname{Op}^{\rm W}(g\cdot p)$,
$$
C_g:=-i[D_g,H_2]
=\operatorname{Op}^{\rm W}(p\cdot Dg\,p)-g\cdot\nabla U
-s\sqrt2\,\mathfrak f(D(g)).
\tag{8}
$$

Write $Q_m=(D_h-D_v)/8$, and let $\mathsf M$ multiply longitudinal coordinate components by $1/8$ and transverse components by $-1/8$. The complete nonconstant multiplication part of $S_F$ is
$$
s\sqrt2\,\mathfrak f\left(
-\frac12D(\mathsf M\nabla U)+[D,[D,Q_m]]
\right).
$$
Adding $-i[G_2,V_F]=s\sqrt2\mathfrak f([P_G,D])$, the required cubic matrix is
$$
\boxed{
\mathcal P_3=-D(g)-\frac12D(\mathsf M\nabla U)
+[D,[D,Q_m]]+[P_G,D]
=-D(g)-\frac12D(\mathsf M\nabla U)
-\frac18[D,[D_h,D_v]].
}
\tag{9}
$$

The explicit expansion is
$$
\boxed{\begin{aligned}
\mathcal P_3={}&E((a-2t)h)\otimes\Gamma_e\\
&+\sum_iE\left[
\left(-\frac54a+\frac12t\right)v_i
+\frac14h(h\cdot v_i)-\frac18Qv_i
\right]\otimes\Gamma_i\\
&+\sum_{i<j}\left[
-\frac14(h\cdot(v_i\times v_j))I_3
+\frac38S(h,v_i\times v_j)
\right]\otimes\Gamma_e\Gamma_i\Gamma_j .
\end{aligned}}
\tag{10}
$$
All cross and center entries of this target are zero. That is not a computation of the actual physical cubic coefficient.

For the scalar sextic, put
$$
b=h^{\mathsf T}Qh,\quad c=\operatorname{Tr}(Q^2),\quad
d=h^{\mathsf T}Q^2h,\quad e=\operatorname{Tr}(Q^3).
$$
Since $U=at-b+(t^2-c)/2$,
$$
\nabla_hU=2(th-Qh),\qquad
\nabla_{v_i}U=2[(a+t)v_i-h(h\cdot v_i)-Qv_i].
$$
Substituting (7) proves
$$
\boxed{
\mathcal P_6:=-g\cdot\nabla U
=-a^2t-\frac{23}{4}at^2+ab+3ac
+\frac{13}{4}tb-\frac12d
+\frac34t^3-\frac34tc.
}
\tag{11}
$$
Before the minus sign, the longitudinal contribution is $-2a^2t+2ab+7at^2/2-4tb+d/2$. The transverse contribution is $3a^2t+9at^2/4-3ab-3ac-3t^3/4+3tb/4+3tc/4$. This proves the polynomial identity and the absent $e$ coefficient. Neither fermionic commutator adds a scalar sextic.

## Cubic tensor class

The complete invariant cubic-child neutral-bilinear multiplication class has dimension thirty-six: seventeen child-block, sixteen cross-block and three center-block tensors. The following families give the explicit basis used in the script.

| Block | Family | Count |
| --- | --- | ---: |
| Child | $E(ah),E(th),E(Qh)$ with spin $I$ or $\Gamma_e$ | 6 |
| Child | $\sum_iE(av_i),E(h(h\cdot v_i)),E(tv_i),E(Qv_i)$ with spin $\Gamma_i$ | 4 |
| Child | $\sum_iS(h,h\times v_i)\Gamma_e\Gamma_i$, $\sum_{ij}S(v_j,v_j\times v_i)\Gamma_e\Gamma_i$ | 2 |
| Child | $(h\cdot(v_i\times v_j))I_3$ or $S(h,v_i\times v_j)$, summed over $i<j$ against $\Gamma_i\Gamma_j$ or $\Gamma_e\Gamma_i\Gamma_j$ | 4 |
| Child | $\sum_{i<j<k}(v_i\cdot(v_j\times v_k))I_3\otimes\Gamma_i\Gamma_j\Gamma_k$ | 1 |
| Cross | Columns $ah,th,Qh$ with spin $I$ or $\Gamma_e$ | 6 |
| Cross | Columns $av_i,h(h\cdot v_i),tv_i,Qv_i$ summed against $\Gamma_i$ or $\Gamma_e\Gamma_i$ | 8 |
| Cross | $v_i(h\cdot v_j)-v_j(h\cdot v_i)$ summed over $i<j$ against $\Gamma_i\Gamma_j$ or $\Gamma_e\Gamma_i\Gamma_j$ | 2 |
| Center | $h\cdot(v_i\times v_j)$ summed over $i<j$ against $\Gamma_i\Gamma_j$ or $\Gamma_e\Gamma_i\Gamma_j$ | 2 |
| Center | $\sum_{i<j<k}(v_i\cdot(v_j\times v_k))\Gamma_i\Gamma_j\Gamma_k$ | 1 |

Tensor products between color and spin are understood where suppressed. A cross column $X$ means the full antisymmetric matrix with blocks $X,-X^{\mathsf T}$.

For spanning, a cubic color vector reduces to dot products times the remaining vector. A cubic symmetric color matrix uses one cross product, with the redundancy
$$
S(x,y\times z)+S(y,z\times x)+S(z,x\times y)
=2\det(x,y,z)I_3.
\tag{12}
$$
A cubic color scalar is a triple product. Combining these with spin transpose symmetry gives the table. A color-vector coefficient alternating in three spatial inputs vanishes by the same color identities, excluding the prospective symmetric spin rank-four term. A transverse epsilon tensor has too many indices.

The new calculation evaluates this class on two explicit integer child tuples. Two are necessary: at one fixed tuple, multiplication by $a$ and by $t$ cannot be distinguished on the same vector. The combined integer Gram has rank thirty-six. It determines the entire coefficient map
$$
P_r\longmapsto[P_r,D],\qquad r=0,\ldots,7,
\tag{13}
$$
from the complete quadratic frame class. Its rank is seven, with kernel the center-block $P_7$, which commutes with child-only $D$. The [structured record](binary-cubic-partner-comparison.json) contains all $36\times8$ entries and the eight nonzero coefficients of (10). Injectivity of the finite evaluation on the proved class makes these polynomial identities, not merely sampled equalities.

## Remaining physical coefficient

Let $c_0$ be the actual constant Weyl scalar, $V_6$ the actual scalar sextic, and $V_3$ the actual Clifford-degree-two cubic multiplier in this order-five child component. Equations (4)–(11) and the exact Gauss/Weyl comparison give
$$
\boxed{
(\mathcal H_5-C_g-S_F-C_2)f
=\left[
c_0-\frac{105}{4}+V_6-\mathcal P_6
+V_3-s\sqrt2\,\mathfrak f(\mathcal P_3)
\right]f
}
\tag{14}
$$
on physical Schwartz fields. The complete known differential and constant-quartic sectors therefore leave an explicit multiplication problem. The subsequent [actual scalar-sextic calculation](binary-scalar-sextic.md) determines $V_6-\mathcal P_6=|\nabla U|^2/4$. The actual $c_0$ and $V_3$ still require their full source sums. Other center and differential monomials remain at their previously stated scope.

This coefficient identity does not assert a globally complete cubic coordinate flow, preservation of a prepared child spectral window, an improved full $O(R^{-5})$ remainder, or any point-spectrum conclusion. The new deductions await independent review.
