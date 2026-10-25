# Binary linear connection and ordered Gauss comparison

Date: 2026-10-25. Batch: 097. The [entry](../ENTRY.md) was reread fully. This note supplies the complete invariant class for the missing child-linear momentum connection, its quotient by quadratic fermion frames, and the quantum ordering constants needed to combine the actual metric with the completed constant quartic. It computes no missing physical connection coefficient. The new comparison retains the complete child differential and neutral Clifford carrier.

## Connection class

Use the real antisymmetric matrix convention of the [fermion-frame basis](binary-fermion-frame-basis.md):

$$
\mathfrak f(A)=\frac i2\eta^{\mathsf T}A\eta,
\qquad E(v)w=v\times w,
\qquad \{\eta_r,\eta_s\}=\delta_{rs}.
\tag{1}
$$

There are three child colors and one center color, with sixteen real spin components in each. Fix the center axis $e$ and put

$$
h=B_e,\quad u=p_e,\quad v_i=B_i,\quad w_i=p_i\quad(i\perp e),
\qquad \ell_e=h\times u,\quad \ell_\perp=\sum_i v_i\times w_i.
\tag{2}
$$

Here the $p$ in (2) is initially a commuting symbol variable. A child-linear neutral-bilinear connection is

$$
\operatorname{Op}^{\rm W}\mathfrak f\!\left(\mathcal A(B,p)\right),
\qquad \mathcal A(B,p)\ \text{bilinear in }B,p.
\tag{3}
$$

The complete SU(2)- and stabilizer-Spin(8)-invariant space in (3) has dimension twenty-eight. The following enumeration gives an explicit basis. Every transverse index is summed. Write $S(x,y)=xy^{\mathsf T}+yx^{\mathsf T}$ and use either $C(x,y)=(x\cdot y)I_3$ or $C(x,y)=S(x,y)$ when a row contains $C$. Matrices in the child block are embedded in the upper $48\times48$ block. A cross column $X$ denotes the full antisymmetric matrix with off-diagonal blocks $X,-X^{\mathsf T}$.

| Block | Matrix family | Count |
| --- | --- | ---: |
| Child | $E(\ell_e)\otimes I$, $E(\ell_\perp)\otimes I$, and the same two with $\Gamma_e$ | 4 |
| Child | $\sum_iE(h\times w_i)\otimes\Gamma_i$, $\sum_iE(v_i\times u)\otimes\Gamma_i$ | 2 |
| Child | $\sum_iC(h,w_i)\otimes\Gamma_e\Gamma_i$, $\sum_iC(v_i,u)\otimes\Gamma_e\Gamma_i$ for both choices of $C$ | 4 |
| Child | $\sum_{i<j}[C(v_i,w_j)-C(v_j,w_i)]\otimes\Gamma_i\Gamma_j$, and the same with $\Gamma_e\Gamma_i\Gamma_j$, for both choices of $C$ | 4 |
| Cross | Columns $\ell_e\otimes I$, $\ell_\perp\otimes I$, and the same with $\Gamma_e$ | 4 |
| Cross | Columns $\sum_i(h\times w_i)\otimes\Gamma_i$, $\sum_i(v_i\times u)\otimes\Gamma_i$, and the same with $\Gamma_e\Gamma_i$ | 4 |
| Cross | Column $\sum_{i<j}(v_i\times w_j-v_j\times w_i)\otimes\Gamma_i\Gamma_j$, and the same with $\Gamma_e\Gamma_i\Gamma_j$ | 2 |
| Center | $\sum_i(h\cdot w_i)\Gamma_e\Gamma_i$, $\sum_i(v_i\cdot u)\Gamma_e\Gamma_i$ | 2 |
| Center | $\sum_{i<j}(v_i\cdot w_j-v_j\cdot w_i)\Gamma_i\Gamma_j$, and the same with $\Gamma_e\Gamma_i\Gamma_j$ | 2 |

For completeness, a child-child color-antisymmetric coefficient must pair with a spin-symmetric matrix. The available matrices are $I,\Gamma_e,\Gamma_i$, giving the first six entries. A color-symmetric coefficient must pair with a spin-antisymmetric matrix, giving the next eight. The cross block has either spin transpose symmetry and uses the color cross product, giving ten. The center block requires a color scalar and an antisymmetric spin matrix, giving four. Two input spatial vectors and the axis provide no additional independent Clifford rank-four tensor; Clifford duality adds no matrix. A transverse epsilon tensor cannot use only these two input vectors. This proves spanning without numerical interpolation.

The [new exact tensor calculation](binary-linear-connection-basis.py) evaluates these twenty-eight matrices on one explicit pair of integer child tuples. Its integer Gram matrix has rank twenty-eight, with block ranks $14,10,4$. Thus the spanning family is independent. The [result](binary-linear-connection-basis.json) records that calculation. It imports reusable gamma matrices only; it does not rerun an earlier coefficient calculation.

## Quadratic frame and curvature

Polarize under interchange of the two entire tuples:

$$
\mathcal A_\pm(B,p)
=\frac12\bigl(\mathcal A(B,p)\pm\mathcal A(p,B)\bigr).
\tag{4}
$$

The symmetric part has dimension eight and the antisymmetric part has dimension twenty. The same new integer calculation gives these ranks exactly. The eight symmetric tensors are precisely the polarizations of the already complete eight quadratic multipliers in the [frame note](binary-fermion-frame-basis.md#quadratic-multiplier). If $\mathcal A_+=\sum_{A,B}B_Bp_A T_{BA}$, $T_{BA}=T_{AB}$, set

$$
G_+(B)=\frac12\mathfrak f\!\left(\mathcal A_+(B,B)\right).
$$

Then $\sum_A(\partial_A G_+)p_A=\mathfrak f(\mathcal A_+(B,p))$. The exact commutator with the child kinetic energy is

$$
i[G_+,T]=-\operatorname{Op}^{\rm W}\sum_A(\partial_A G_+)p_A.
\tag{5}
$$

Consequently a quadratic multiplication frame removes precisely the eight symmetric coefficients at first order. It also produces the compulsory cubic bilinear multiplier $i[G_+,V_F]$. That multiplier must be retained in any complete matching.

Equivalently, for a matrix-valued one-form $A_A(B)=\partial_{p_A}\mathfrak f(\mathcal A)$, its linearized curvature

$$
\mathcal F_{AB}=\partial_A A_B-\partial_B A_A
\tag{6}
$$

detects exactly the twenty-dimensional antisymmetric part. At radial order five the frame change is linear; the connection-square correction starts at order ten. This is a quotient by quadratic multiplication frames only. It is not the quotient by the physical Gauss ideal or by the momentum-dependent fermionic stress generator.

Every tensor in the displayed basis has zero contracted $B,p$ divergence. In the cross-spatial terms the differentiated spatial indices are distinct, and in the remaining terms the antisymmetric color contraction kills the contraction. Thus no constant bilinear is introduced by passing from the Weyl connection in (3) to left ordering. Equivalently each of the eight invariant quadratic frame matrices is harmonic. This fact does not remove the scalar Weyl corrections of a quadratic momentum metric.

## Force-stress comparison

Write the actual child Yukawa multiplier as $V_F=V_e+V_\perp$ and its constant derivatives as $F_A=\partial_A V_F$. Set

$$
Q_F=\frac18(V_e-V_\perp),\qquad
S_F=-\frac12[H_2,[H_2,Q_F]].
\tag{7}
$$

The [complete fermionic stress identity](binary-fermionic-stress-identity.md) gives its entire ordered operator. Its constant term, including both Clifford grades, is

$$
[S_F]_{B^0}
=\frac1{16}\left(-\sum_aF_{ea}^2
+\sum_{i\perp e,a}F_{ia}^2\right).
\tag{8}
$$

Its momentum symbol is explicitly

$$
\boxed{
\mathcal C_F(B,p)
=\frac i{16}\sum_a[V_e+3V_\perp,F_{ea}]p_{ea}
-\frac i{16}\sum_{i\perp e,a}[3V_e+V_\perp,F_{ia}]p_{ia}.
}
\tag{9}
$$

This is an element of (3), not a value inferred for the physical connection. In particular its purely longitudinal restriction is $-J\cdot\ell_e/8$, where $J$ is the complete neutral child-color generator. The factor follows directly from $V_F=s\sqrt2\mathfrak f(\sum_iE(B_i)\otimes\Gamma_i)$, $s=\pm1$, and $[\mathfrak f(A),\mathfrak f(B)]=i\mathfrak f([A,B])$. Either consistent global Yukawa convention gives the same factor because (9) is quadratic in $V_F,F_A$. Linear frame-map coefficients require their own consistent sign convention; no such coefficient is inferred here.

More generally write $Q_F=\sum_A s_AB_AF_A$, with $s_A=1/8$ longitudinal and $-1/8$ transverse, and put $D=[V_F,Q_F]$. Its symmetric momentum part is $(3i/4)\sum_A(\partial_A D)p_A$. The remaining antisymmetric coefficients are $(i/4)(s_A+s_B)[F_B,F_A]B_Bp_A$. In particular the mixed longitudinal-transverse part of (9) is a quadratic-frame gradient; it contributes no linearized curvature. Its cubic multiplier still remains when removing that gradient.

The scalar contractions in (8) are nonzero. For $\mathfrak f(A)$ with the normalization (1), the scalar part of $\mathfrak f(A)^2$ is $-\operatorname{Tr}(A^2)/8$. The actual force matrix has $\operatorname{Tr}(A^2)=-64$ for each coordinate derivative, so

$$
\left[\sum_aF_{ea}^2\right]_0=24,
\qquad
\left[\sum_{i\perp e,a}F_{ia}^2\right]_0=192,
\qquad
[S_F]_{B^0,0}=\frac{21}{2}I.
\tag{10}
$$

The new exact calculation records these constants. Matching only the grade-four part of (8) would miss $21/2$.

## Weyl color-current correction

Let $L_e,L_\perp,L=L_e+L_\perp$ denote the actual orbital operators associated with the symbols in (2). The momentum operators obey $[B_A,p_B]=i\delta_{AB}$. For one color rotation acting on one spatial color vector, the Weyl symbol of its square is $\ell_a^2-1/2$. Indeed the quadratic Moyal product gives the constant $\operatorname{Tr}(E_a^2)/4=-1/2$. Different spatial vectors have no contraction. Summing all three color rotations therefore yields

$$
\boxed{
\operatorname{Op}^{\rm W}(\ell\cdot\ell_e)
=L\cdot L_e+\frac32I,
\qquad
\operatorname{Op}^{\rm W}(\ell\cdot\ell_\perp)
=L\cdot L_\perp+12I.
}
\tag{11}
$$

The eight transverse spatial directions are essential in the second constant. For the scalar metric's displayed rational decomposition in [the child metric note](binary-fifth-order-child-metric.md#coordinate-and-gauss-decomposition), put

$$
\begin{aligned}
g_h&=-h|h|^2+\frac74h\sum_i|v_i|^2
-\frac14\sum_iv_i(h\cdot v_i),\\
g_{v_i}&=\frac32v_i|h|^2-\frac38v_i\sum_j|v_j|^2,\\
D_g&=\operatorname{Op}^{\rm W}(g\cdot p),\qquad
C_g=-i[D_g,H_2].
\end{aligned}
\tag{12}
$$

The scalar coordinate identity is exact on the Schwartz core:

$$
C_g=\operatorname{Op}^{\rm W}(p\cdot Dg\,p)-g\cdot\nabla(U+V_F).
\tag{13}
$$

There is no unrecorded higher Moyal term: the kinetic symbol has momentum degree two, while $D_g$ has momentum degree one. Equation (11) then gives

$$
\operatorname{Op}^{\rm W}\left(p\cdot Dg\,p
+\frac12\ell\cdot\ell_e-\frac34\ell\cdot\ell_\perp\right)
=C_g+g\cdot\nabla(U+V_F)
+\frac12L\cdot L_e-\frac34L\cdot L_\perp-\frac{33}{4}I.
\tag{14}
$$

This is an ordered identity for that metric tensor. The separate [new exact metric calculation](binary-fifth-order-child-metric-exact.md) now establishes its identification with the actual physical principal coefficient. This does not supply an uncomputed scalar coefficient or make the cubic coordinate flow globally complete. Any unitary implementation on the finite-source class must use an appropriate invariant cutoff, or separately prove completeness.

## Physical joint comparison

Suppress the common $m^{-5}$ and suppose the child sector is written with scalar metric symbol $k$ from (14), actual bilinear connection $\mathcal A_{\rm act}$, its already computed constant quartic $K_{\rm cart}^{(4)}$, an as-yet uncomputed Weyl scalar $c_0I$, and all remaining multiplication terms $V_{\rm rem}(B)$:

$$
\mathcal H_5
=\operatorname{Op}^{\rm W}k
+\operatorname{Op}^{\rm W}\mathcal A_{\rm act}
+K_{\rm cart}^{(4)}+c_0I+V_{\rm rem}(B).
\tag{15}
$$

Here $\mathcal A_{\rm act}$ denotes the Hermitian bilinear symbol itself; the real matrix in (3) is its preimage under $\mathfrak f$. This is a comparison for these child monomials. It does not assert that other center or differential monomials are absent. The [completed Cartesian quartic](binary-neutral-force-frame.md) says

$$
K_{\rm cart}^{(4)}=[S_F]_{B^0,4}-\frac58G_4,
\qquad G_4=12I-L^2
\quad\text{on physical fields}.
\tag{16}
$$

The full [Gauss relation](binary-neutral-quartic-gauss.md) is $(L+J)f=0$. The contracted ordering $\sum_a[L_a,(9L_e-L_\perp)_a]=0$ permits placing $L$ on the right. Combining (10), (14) and (16) therefore gives the exact physical comparison

$$
\boxed{\begin{aligned}
(\mathcal H_5-C_g-S_F)f
={}&\operatorname{Op}^{\rm W}\left(
\mathcal A_{\rm act}-\mathcal C_F
-\frac18J\cdot(9\ell_e-\ell_\perp)\right)f\\
&+\left(c_0-\frac{105}{4}\right)f
+\mathcal V_{\rm rem}(B)f,
\end{aligned}}
\tag{17}
$$

where, without deleting any potential partner,

$$
\mathcal V_{\rm rem}
=V_{\rm rem}+g\cdot\nabla(U+V_F)-[S_F]_{B\ne0,\mathrm{multiplication}}.
\tag{18}
$$

The scalar in (17) is $105/4=21/2+33/4+15/2$. Its three parts arise respectively from the force contraction, Weyl color-current ordering, and the lower Clifford contraction in the physical Gauss identity. None can be discarded by setting the commuting variables $B,p$ to zero before operator reduction.

For this particular combined removal ansatz, the remaining connection in (17) must have zero class in the twenty-dimensional quotient (6); its symmetric part determines a quadratic fermion frame and the corresponding cubic multiplication correction. The scalar requires $c_0=105/4$, and the complete remaining multiplication term must match that frame's partner. These are necessary compatibility conditions within the displayed ansatz, not predictions or evaluations of the unknown physical coefficients. They do not exclude a different physical normal form using additional identities.

On the purely longitudinal slice, (9) and (17) give the concrete current target $J\cdot\ell_e$ before any additional physical terms are supplied. A symmetric quadratic invariant cannot alter this longitudinal curvature component. This makes a noncommuting longitudinal configuration informative even though it cannot determine all twenty-eight coefficients.

The actual connection, full scalar and remaining multiplication coefficients are computed separately. Until those are supplied, the established physical remainder is still $O(R^{-5})$, with no improved prepared-window or long-time estimate and no conclusion about the positive point spectrum. The new algebraic deductions await independent review.
