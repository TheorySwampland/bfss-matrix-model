# Binary neutral quartic invariant count

Date: 2026-10-24. Batch: 095. This finite exact calculation identifies the invariant target of the [frozen neutral quartic ledger](binary-fifth-order-neutral-quartic-ledger.md). At a fixed center direction, its full neutral Clifford-degree-four coefficient lies in a sixteen-dimensional Spin(8) and SU(2) invariant space. This counts possible tensors; it evaluates no physical coefficient and imposes no replacement for the remaining differential and Gauss calculation.

## Complete neutral carrier

At a fixed center direction $e$, the sixteen real Spin(9) spinor components restrict to the two real half-spinors of its Spin(8) stabilizer. The three child color directions form the SU(2) adjoint, and the center color is a singlet. Thus the complexified neutral carrier is

$$
V=(8_s\oplus8_c)\otimes(3\oplus1),
\qquad \dim V=64.
\tag{1}
$$

The same full neutral carrier is used in the [fermion-frame classification](binary-fermion-frame-basis.md) and the actual coefficient calculations. Clifford grade four identifies equivariantly with $\Lambda^4V$. Complexification does not change the dimension of the invariant subspace of this real representation.

Let $j$ count center-color Majoranas. The invariant target is the direct sum of

$$
\left[
\Lambda^{4-j}\bigl((8_s\oplus8_c)\otimes3\bigr)
\otimes\Lambda^j(8_s\oplus8_c)
\right]^{\operatorname{Spin}(8)\times SU(2)},
\qquad 0\le j\le4.
\tag{2}
$$

This grading counts center-color factors, not the fast fermion excitation number in the separate frozen-source calculation.

## Exact character calculation

Use twice the Spin(8) weight coordinates. The sixteen weights of $8_s\oplus8_c$ are all sign vectors $(\pm1,\pm1,\pm1,\pm1)$. In fundamental SU(2) units the child weights are $-2,0,2$ and the center weight is zero. Keep the latter as a separately marked copy. The exterior characters are the coefficients of the finite product

$$
\prod_{\epsilon\in\{\pm1\}^4}
\left[
\prod_{a\in\{-2,0,2\}}
(1+t\,x^\epsilon y^a)
\right](1+tu\,x^\epsilon).
\tag{3}
$$

The coefficient of $t^ku^j$ is the complete weight character of exterior grade $k$ and center degree $j$; repeated weights are retained with their multiplicities.

For a character $\chi$ with weight multiplicity $m_\chi$, Weyl antisymmetrization gives its trivial multiplicity as

$$
n_0(\chi)
=\sum_{w\in W(D_4)\times W(A_1)}
\det(w)\,m_\chi(\rho-w\rho),
\qquad \rho=(6,4,2,0;1).
\tag{4}
$$

To see the formula, multiply the character by the Weyl denominator. In the resulting alternant expansion, the coefficient of the regular dominant monomial $e^\rho$ comes only from the trivial highest weight. Equivalently, expand the denominator as $\sum_w\det(w)e^{w\rho}$ and extract that coefficient. There are $192\cdot2=384$ terms. The D4 Weyl group consists of permutations and even sign changes of the first four coordinates.

The [new exact script](binary-neutral-quartic-invariant.py) forms (3) through degree four with integer counters and evaluates (4). Its [record](binary-neutral-quartic-invariant.json) is

$$
\begin{array}{c|rrrrr|r}
\text{center degree }j&0&1&2&3&4&\text{total}\\ \hline
\dim(\Lambda^4V)^{\mathrm{inv}}_j&5&4&6&0&1&16.
\end{array}
\tag{5}
$$

The same calculation gives no invariant in grades one, two or three. The unprojected dimensions are $1,64,2016,41664,635376$ for grades zero through four. For every grade $k$ and center degree $j$, the exact character dimension agrees with $\binom{16}{j}\binom{48}{k-j}$; every invariant multiplicity is a nonnegative integer.

The zero in the fourth column of (5) also follows directly: three center fermions and one child fermion leave a single color adjoint, which has no SU(2) invariant. For the center-degree-two column, the color-singlet part of the two-child exterior power is $\Lambda^2(8_s\oplus8_c)$, the same as the two-center module. Its Spin(8) decomposition is $28\oplus28\oplus8_v\oplus56_v$, giving $2^2+1^2+1^2=6$. These observations identify two entries without a large Clifford matrix.

## Explicit invariant basis

The count has a concrete realization without a large Clifford matrix. Work first with the highest Clifford symbols, namely Grassmann variables $s_a^A$ and $c_a^{\dot A}$ in $8_s$ and $8_c$. Here $a=0$ is the center color and $a=1,2,3$ is child color. Products below are exterior products, so their quantizations mean the pure Clifford-grade-four part.

For either chirality $\tau=s,c$, define

$$
q^\tau_{ab}=\sum_A\tau_a^A\tau_b^A,
\qquad
x^\tau_a=q^\tau_{0a},
\qquad
y^\tau_a=\frac12\epsilon_{abc}q^\tau_{bc}.
\tag{6}
$$

The scalar bilinear $q^\tau$ is antisymmetric in color. Its two child-color vectors $x^\tau,y^\tau$ have respectively one and zero center factors. The following ten quartics are invariant:

$$
\begin{gathered}
y^s\cdot y^s,\quad x^s\cdot y^s,\quad x^s\cdot x^s,\qquad
y^c\cdot y^c,\quad x^c\cdot y^c,\quad x^c\cdot x^c,\\
y^s\cdot y^c,\quad x^s\cdot y^c,\quad
y^s\cdot x^c,\quad x^s\cdot x^c.
\end{gathered}
\tag{7}
$$

Let $T^\tau_{ij}$ be nonzero real antisymmetric generators of the Spin(8) action on the indicated half-spinor, in compatible normalizations. Their common adjoint index is an oriented spatial two-plane. Define the adjoint-valued symmetric color tensors

$$
M^\tau_{ab,ij}
=\sum_{A,B}(T^\tau_{ij})_{AB}\tau_a^A\tau_b^B,
\quad
u^\tau=M^\tau_{00},
\quad
v^\tau=\sum_{a=1}^3M^\tau_{aa},
\quad
z^\tau_a=M^\tau_{0a},
\quad
t^\tau_{ab}=M^\tau_{ab}-\frac{\delta_{ab}}3v^\tau
\quad(a,b\ge1).
\tag{8}
$$

Write a colon for the invariant adjoint pairing, equivalently the sum over $i<j$ of the two coefficient products. Six further quartics are

$$
u^s:u^c,\quad u^s:v^c,\quad v^s:u^c,\quad v^s:v^c,\quad
\sum_a z^s_a:z^c_a,\quad
\sum_{a,b}t^s_{ab}:t^c_{ab}.
\tag{9}
$$

Equations (7) and (9) form a basis of the sixteen-dimensional target. To verify this directly, separate the number of $s$ and $c$ factors. In the pure $s^4$ or $c^4$ component, triality identifies the half-spinor with an orthogonal eight-dimensional vector for invariant counting. At tensor degree four its invariant contractions are precisely the three pairings of Kronecker tensors. Antisymmetrizing the Grassmann factors puts them in products of $q^\tau$. The remaining child-color invariants are the three contractions of the two adjoint vectors $x^\tau,y^\tau$ in (7). They have distinct center degrees and are nonzero.

For the $s^2c^2$ component, the two-fermion decomposition is

$$
\Lambda^2(8_\tau\otimes(1\oplus3))
=\bigl[28\otimes\operatorname{Sym}^2(1\oplus3)\bigr]
\oplus
\bigl[(1\oplus35_\tau)\otimes\Lambda^2(1\oplus3)\bigr].
\tag{10}
$$

The two chiral $35$ representations are inequivalent. Thus only the common Spin(8) scalar and adjoint representations pair between the two chiralities. The scalar part has color module $\Lambda^2(1\oplus3)=3\oplus3$, whose four pairings give the second line of (7). The adjoint part has color module $\operatorname{Sym}^2(1\oplus3)=1\oplus1\oplus3\oplus5$; its four singlet pairings and one pairing for each of the other two irreducibles give exactly (9). These irreducible pairings are independent. Components with odd numbers of either chirality have no invariant, as can also be seen from the Spin(8) central characters.

This accounts for all sixteen tensors and reproduces the center-degree split (5). Replacing Grassmann variables by antisymmetrized Majorana monomials transfers the basis equivariantly to Clifford grade four. Lower Clifford grades arising from an unprojected product are not part of this identification.

## Consequence for the next contraction

Spatial covariance extends a tensor fixed by the stabilizer of one axis to all directions. Therefore a covariant, child-gauge-invariant static neutral quartic at $B=0$ is determined by the sixteen scalar coefficients in (7) and (9) at that axis. A complete future calculation may contract the actual expression against the dual basis, or use sixteen independent invariant functionals. Merely testing one neutral polarization cannot establish complete cancellation.

The present result supplies the invariant basis but evaluates neither its Gram matrix nor a numerical determining test set. Further discrete symmetries or the physical Gauss relation may reduce the admissible space; they are not imposed in (5). The frozen-core contraction, its full physical differential completion, and any relation among these sixteen coefficients remain open. The new exact character computation and its scoped source checks passed; the deductions await independent review.
