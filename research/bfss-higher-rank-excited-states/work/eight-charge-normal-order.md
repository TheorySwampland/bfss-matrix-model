# Eight-charge normal order

Date: 2026-10-12. Status: exact finite-coupling formula for exterior grades eight and six. Lower grades and the full energy remain unevaluated. This uses the seed polarization and charge normalization of the [complex-charge reduction](eight-charge-complex-reduction.md).

## Creator coefficient

Let $A(X)=e^{-|X|^2/2}$, and order the eight positive-$h$ charges as $D_1\cdots D_8$, acting from right to left. Remove the Gaussian and write

$$
q_i=A^{-1}D_iA=C_i+E_i,
$$

where $C_i$ raises exterior degree by one and $E_i$ lowers it by one. In a fixed orthonormal basis of the $64$ seed creation modes, write

$$
\begin{aligned}
C_i&=u_i(X)\wedge+\sum_a d_{ia}\wedge\partial_{\bar Z_a},\\
E_i&=\iota(v_i(X))+\sum_\mu\iota(e_{i\mu})\partial_\mu.
\end{aligned}
\tag{1}
$$

Here $Z_j^A=X_{2j-1}^A+iX_{2j}^A$, $j=1,2,3$, $a$ ranges over their $24$ complex entries, and $\mu$ ranges over all $72$ real coordinates. Wirtinger derivative normalization is absorbed into the constant vectors $d_{ia}$. The coefficients $e_{i\mu}$ are constant covectors. The notation $\iota(v)$ is complex-linear contraction by the displayed covector; its components already contain the basis conversion from the original real Clifford generators. In particular, no implicit complex conjugation is applied to coordinate-dependent coefficients.

The vectors $u_i$ and covectors $v_i$ are polynomial of degree at most two. The Gaussian-conjugated kinetic contribution is linear and the potential contribution is quadratic. Two weight observations give

$$
\partial_{\bar Z_a}u_i=0,
\qquad
\partial_{\bar Z_a}\partial_{\bar Z_b}v_i=0.
\tag{2}
$$

Indeed, a positive charge has $h$ weight $1/2$ or $3/2$, whereas a creator has weight $-1/2$ or $-3/2$. A creator multiplication coefficient therefore has weight at least one. A polynomial of degree at most two containing any $\bar Z$ has weight at most zero, because $Z$, $\bar Z$, and the transverse coordinates have weights $1$, $-1$, and $0$. Thus the creator coefficient is holomorphic in $Z$, with possible transverse-coordinate dependence.

A first-order derivative has weight at most one. The creator derivative coefficient is constant, so its positive weight difference can only be supplied by $\partial_{\bar Z}$. In particular, the two top charges have no creator kinetic term. Finally, an annihilator has weight $1/2$ or $3/2$, so its multiplication coefficient has weight $-1$, $0$, or $1$. Two barred coordinates would have weight $-2$ and are impossible in a polynomial of degree at most two. This proves (1)–(2).

For individual creation-mode components, the scalar differential operators

$$
(C_i)^r=u_i^r+\sum_a d_{ia}^r\partial_{\bar Z_a}
$$

therefore commute with every $(C_j)^s$. This is a statement about their scalar entries; the corresponding exterior multiplication operators still have their usual fermionic signs.

## Grade eight

Let

$$
F_g=A^{-1}\mathcal T(As),\qquad
\mathcal T=\frac1{16}D_1\cdots D_8,
$$

with any common phase from the chosen ordering retained. Exterior grade eight selects the creator part of every charge. Equations (1)–(2) make every derivative term vanish on the subsequent creator coefficients and on the final constant vacuum. Hence the complete finite-$g$ answer in that grade is

$$
\boxed{(F_g)_8=\frac1{16}u_1\wedge\cdots\wedge u_8.}
\tag{3}
$$

In particular,

$$
\|(F_g)_8\|^2=\frac1{256}\det\bigl(\langle u_i,u_j\rangle\bigr)_{i,j=1}^8,
\tag{4}
$$

and its scalar overlap with an orthonormal Slater frame $Q$ is $\det(Q^\dagger U)/16$, with $U=(u_1,\ldots,u_8)$. This includes every power of the coupling in grade eight. Since both top-charge creator entries are proportional to $g$, the wedge starts at order at least $g^2$; it is not merely the all-potential $g^8$ endpoint.

## Grade six

More generally, a word of eight creator or annihilator pieces ending in exterior grade $k$ has exactly $(8-k)/2$ annihilator pieces. Thus grade six contains exactly one $E_j$.

Define the ordered right wedge and its exact one-annihilator image by

$$
R_j=u_{j+1}\wedge\cdots\wedge u_8,
\qquad
G_j=\iota(v_j)R_j+\sum_\mu\iota(e_{j\mu})\partial_\mu R_j.
\tag{5}
$$

An empty wedge is the scalar one. The right creator differential terms vanish by (2), so $G_j=E_jC_{j+1}\cdots C_8s$ exactly. All derivatives of $R_j$ remain holomorphic in the barred variables. Consequently

$$
\partial_{\bar Z_a}G_j
=\iota(\partial_{\bar Z_a}v_j)R_j,
\qquad
\partial_{\bar Z_a}\partial_{\bar Z_b}G_j=0.
\tag{6}
$$

In the left product $C_1\cdots C_{j-1}$, at most one creator derivative can therefore survive. For $i<j$, let

$$
U_{<j}=u_1\wedge\cdots\wedge u_{j-1},
$$

and let $U_{<j}^{(i,a)}$ denote the same ordered wedge with $u_i$ replaced by $d_{ia}$. The exact grade-six formula is

$$
\boxed{
(F_g)_6=\frac1{16}\sum_{j=1}^8
\left[
U_{<j}\wedge G_j
+\sum_{i<j}\sum_a U_{<j}^{(i,a)}\wedge
\iota(\partial_{\bar Z_a}v_j)R_j
\right].
}
\tag{7}
$$

Every wedge is kept in the displayed charge order, so no additional reordering sign is implicit. Each summand has exterior degree six. Expanding a contraction or a derivative of $R_j$ gives a sum of decomposable six-vectors. A scalar overlap with a six-frame is therefore a finite sum of $6\times6$ determinants involving $u_i$, their first derivatives, $d_{ia}$, $v_j$, and its first barred derivative. No dense exterior-power vector or high-order bosonic derivative tensor is required for (7).

## Limit

Formula (7) is an exact amplitude formula, not an implemented numerical routine or an integrated norm. Exterior grades four, two, and zero involve two, three, and four annihilator pieces and still require their corresponding derivative contractions. The adjoint ninth charge used for a positive energy numerator also needs its full action; its creator coefficients need not satisfy the positive-charge holomorphy argument above. A determinant for grade eight, or (7) for grade six, alone does not evaluate the full finite-scale Rayleigh quotient.
