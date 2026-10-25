# Binary scalar sextic force square

Date: 2026-10-25. Batch: 098. The [entry](../ENTRY.md) was reread fully. A new exact sixth Taylor jet of the actual quadratic fast vacuum determines the complete pure scalar $B^6/m^5$ multiplier. It differs from the scalar coordinate partner by the positive polynomial $|\nabla U|^2/4$. Thus the now completed current matching does not extend to cancellation of this scalar multiplier within that coordinate ansatz. The constant scalar and cubic Clifford terms remain separate physical coefficients.

## Complete source of this monomial

Fix the center parameter and the positive-Gram true-normal Cartesian representation. The [actual magnetic Hessian](binary-fifth-order-child-metric.md#actual-finite-jet) gives the real $32$-dimensional normal frequency $\Omega$. The fermionic operator is the oriented complex $32$-dimensional Dirac matrix
$$
\mathcal D=\sum_i\Gamma_i\otimes(me_iI_2+B_i).
$$
The scalar quadratic-vacuum energy is
$$
\boxed{
E_{\rm vac}(B,m)=\frac12\operatorname{Tr}_{32,\mathbb R}\Omega
-\frac12\operatorname{Tr}_{32,\mathbb C}|\mathcal D|.
}
\tag{1}
$$
The second term is equivalently $-\operatorname{Tr}_{64,\mathbb R}|\mathcal D_{\mathbb R}|/4$. Both leading terms are $16m$ and cancel.

For the specified *scalar degree-six* coefficient, (1) is the complete source. All other static normal, density, fast-quartic, nonlinear Yukawa and ordinary Born–Huang sources start at $m^{-2}$; to contribute at $m^{-5}$ they would require a scalar cubic child jet. Such an SU(2) and stabilizer-Spin(8) scalar is zero: the color tensor would be a triple product, while the only spatial contractions give either three longitudinal copies or one longitudinal and two equal transverse indices. Both triple products vanish. This statement concerns the scalar grade; cubic Clifford terms are not excluded.

One apparent additional source needs separate treatment. The common scalar $U(B)$ cancels from the static Sylvester operator, but $[U,p_A]=i\partial_AU$ generates a force graph of size $m^{-3}\partial_AU$. Its squared norm would have the correct $B^6/m^5$ degree. In the normalized symmetric inverse it is paired with the next graph, and their sum contains $[U,[U,p_A]]=0$. It therefore cancels exactly. This is the scalar version of the normalized common-force mechanism in the [connection source inventory](binary-fifth-order-child-connection-source.md); retaining the squared norm alone would be incorrect. Mixed common scalar/neutral commutators also vanish. No slow child-gap inverse is used.

These degree and normalization statements isolate (1) without determining the different constant-scalar source sum described in [the scalar source ledger](binary-fifth-order-scalar-source.md).

## Exact sixth jet

Let $L$ be the physical orbit matrix, $S=L^{\mathsf T}L$, and
$$
P=I-LS^{-1}L^{\mathsf T},\qquad
\mathcal M_{ij}=S\delta_{ij}-2[K_i,K_j].
$$
The orthogonal projection $P$ has rank $32$ in the real $36$-dimensional fast coordinate space. On its range, $P\mathcal MP$ is the actual positive normal Hessian. Define
$$
\mathcal A=P\mathcal MP+(I-P).
\tag{2}
$$
Its complementary four eigenvalues are identically one, so
$$
\operatorname{Tr}\sqrt{\mathcal A}
=\operatorname{Tr}\Omega+4.
\tag{3}
$$
Thus its sixth Taylor trace gives exactly the needed bosonic coefficient while retaining the moving normal projection. It does not replace the physical magnetic Hessian by a rootwise commuting approximation.

The [new exact script](binary-scalar-sextic.py) works in $\mathbb Q(i)[\varepsilon]/(\varepsilon^7)$, with $B\mapsto\varepsilon B$ and $m=1$. Matrix inverses and square roots about the identity use their finite binomial series through degree six, preserving noncommuting matrix order. The matrices have size at most $36$. Unnormalized Pauli inputs avoid radicals; dividing every sixth-degree sample by eight restores trace-orthonormal color coordinates. No previous coefficient run is executed.

Write $h=B_e$, $v_i=B_i$ for transverse directions, and define
$$
a=|h|^2,\quad Q=\sum_i v_iv_i^{\mathsf T},\quad
t=\operatorname{Tr}Q,\quad b=h^{\mathsf T}Qh,\quad
c=\operatorname{Tr}Q^2,\quad d=h^{\mathsf T}Q^2h,\quad
e=\operatorname{Tr}Q^3.
\tag{4}
$$
The scalar degree-six invariant class has the ten independent elements
$$
a^3,\ a^2t,\ at^2,\ t^3,\ ab,\ ac,\ tb,\ tc,\ d,\ e.
\tag{5}
$$
Indeed transverse spatial contractions reduce to $Q$; scalar color contractions reduce to dot products, or two epsilon tensors which reduce to them. The six total child factors cannot support a transverse epsilon tensor. The listed traces and quadratic forms exhaust the degree. Ten explicit sparse configurations in the record have determining determinant $576$, proving independence and exact determination.

The [structured result](binary-scalar-sextic.json) gives:

| Invariant | Bosonic part | Fermionic part | Total |
| --- | ---: | ---: | ---: |
| $a^3$ | $0$ | $0$ | $0$ |
| $a^2t$ | $0$ | $0$ | $0$ |
| $at^2$ | $-11/4$ | $0$ | $-11/4$ |
| $t^3$ | $29/8$ | $-15/8$ | $7/4$ |
| $ab$ | $1$ | $-1$ | $0$ |
| $ac$ | $1$ | $0$ | $1$ |
| $tb$ | $-13/4$ | $5/2$ | $-3/4$ |
| $tc$ | $-13/2$ | $15/4$ | $-11/4$ |
| $d$ | $7/2$ | $-1$ | $5/2$ |
| $e$ | $3$ | $-2$ | $1$ |

All entries are exact rationals. Therefore the actual scalar coefficient is
$$
\boxed{
V_6=-\frac{11}{4}at^2+\frac74t^3+ac
-\frac34tb-\frac{11}{4}tc+\frac52d+e.
}
\tag{6}
$$
The overall physical multiplier is $m^{-5}V_6$.

## Residual after the matched coordinate term

The [complete current comparison](binary-cubic-partner-comparison.md) fixes the scalar coordinate vector $g$ and its sextic partner $\mathcal P_6=-g\cdot\nabla U$. Subtracting that explicit polynomial from (6) gives
$$
V_6-\mathcal P_6
=a^2t+3at^2-ab-2ac-4tb+3d+t^3-2tc+e.
\tag{7}
$$

This residual has an axis-independent expression. Put
$$
A=\sum_{i=1}^{9}B_iB_i^{\mathsf T}=Q+hh^{\mathsf T},
\qquad \tau=\operatorname{Tr}A.
$$
Since $\operatorname{Tr}A^2=a^2+2b+c$ and $\operatorname{Tr}A^3=a^3+3ab+3d+e$, equation (7) is exactly
$$
\boxed{
V_6-\mathcal P_6
=\tau^3-2\tau\operatorname{Tr}A^2+\operatorname{Tr}A^3
=\operatorname{Tr}\bigl[A(\tau I-A)^2\bigr]
=\frac14|\nabla U|^2.
}
\tag{8}
$$
The last equality uses $\partial_{B_i}U=2(\tau I-A)B_i$.

The matrix $A$ is positive semidefinite. If its eigenvalues are $\lambda_1,\lambda_2,\lambda_3$, then
$$
\operatorname{Tr}[A(\tau I-A)^2]
=\sum_{j=1}^{3}\lambda_j
\left(\sum_{k\ne j}\lambda_k\right)^2\ge0.
\tag{9}
$$
It vanishes precisely when $\operatorname{rank}A\le1$, equivalently when all child color vectors are parallel and the SU(2) child tuple is commuting. For example $h=0$, $v_1=e_1$, $v_2=e_2$ gives actual $V_6=5$, coordinate partner $3$, and residual $2$.

This is an actual positive multiplication term left by the specified differential cancellation. It is not the spurious isolated norm of the common-$U$ force graph, which has already canceled. The two mechanisms must not be counted together.

## Physical scope

The order-five child comparison can now be sharpened to
$$
\boxed{
(\mathcal H_5-C_g-S_F-C_2)f
=\left[
c_0-\frac{105}{4}
+\frac14|\nabla U|^2
+V_3-s\sqrt2\,\mathfrak f(\mathcal P_3)
\right]f.
}
\tag{10}
$$
The complete cubic matrix $\mathcal P_3$ is displayed in the partner note. The actual cubic Clifford multiplier $V_3$ and constant scalar $c_0$ remain uncomputed in full.

Equation (8) rules out simply declaring that every fifth-order component equals the already determined coordinate/stress/frame family. It does not rule out another physical normal form or determine the full effective interaction. In particular the unevaluated cubic Clifford term has no sign conclusion, and the expectation of the complete residual on a child eigenspace is not established. The full propagated remainder remains $O(R^{-5})$, and no higher-rank bound state, absence theorem or long-time result follows from this isolated positive coefficient. These new exact calculations and deductions await independent review.
