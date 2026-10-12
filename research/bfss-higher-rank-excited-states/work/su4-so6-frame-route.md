# SU(4) potential bound through SO(6)

Date: 2026-10-12. Status: complete algebraic derivation, pending independent review. The unit [ENTRY.md](../ENTRY.md), [global paired reduction](global-paired-reduction.md), and [four-frame asymptote](su4-four-frame-asymptote.md) were read in full. This note proves the harmonic potential bound through the normalized isomorphism between the Hermitian realization of SU(4) and real bivectors in dimension six. The weighted trace identity was derived on this route; the use of its values at radii $(1,1,1,1)$ and $(2,2,1,1)$ was identified by the parent analytic task.

## Result

Let $B_1,\ldots,B_4$ be HS-orthonormal traceless Hermitian $4\times4$ matrices, and let $q_1\ge q_2\ge q_3\ge q_4>0$. Set

$$
c_{ij}=\|[B_i,B_j]\|_{\rm HS}^2,
\qquad
V(q,B)=\frac12\sum_{i<j}q_iq_jc_{ij},
\qquad
h=(q_1^{-1}+q_2^{-1}+q_3^{-1})^{-1}.
$$

Then

$$
\boxed{V(q,B)>hq_4.}
\tag{1}
$$

The strict inequality applies to finite positive radii. In particular, it proves the weaker potential bound $V\ge\mathcal B(q)$ required by the [global paired reduction](global-paired-reduction.md). Combined with that reduction and the proper-channel upper bound, it establishes the classical SU(4) infimum stated there. It is not a theorem about the quantum point spectrum.

The key universal lower bound is

$$
\boxed{
V(q,B)\ge\frac{(\sum_iq_i)^2}{6}-\frac12\sum_iq_i^2.
}
\tag{2}
$$

Inequality (2) holds for any number of pairwise HS-orthogonal SU(4) colors, using their squared norms as $q_i$. Its right side can be negative for anisotropic radii; the two-point monotonicity argument below is essential to (1).

## Normalized isomorphism

Write $X=iB\in\mathfrak{su}(4)$ for a traceless Hermitian matrix $B$. The exterior-square representation acts on $\Lambda^2\mathbb C^4$ by

$$
\rho(X)(u\wedge v)=Xu\wedge v+u\wedge Xv.
$$

The standard Hermitian metric and complex volume form define an antilinear Hodge involution on $\Lambda^2\mathbb C^4$. Its fixed space is real six-dimensional, is preserved by SU(4), and carries a positive real inner product. Consequently $\rho(X)$ restricts to a real skew-symmetric $6\times6$ matrix $K$.

If the eigenvalues of $X$ are $i\lambda_a$ with $\sum_a\lambda_a=0$, then the eigenvalues on the complex exterior square are $i(\lambda_a+\lambda_b)$, $a<b$. Therefore

$$
\operatorname{tr}_6\rho(X)^2
=-\sum_{a<b}(\lambda_a+\lambda_b)^2
=-2\sum_a\lambda_a^2
=2\operatorname{tr}_4X^2.
$$

The real trace equals the trace of its complexification. Polarizing yields

$$
-\frac12\operatorname{tr}_6\bigl(\rho(X)\rho(Y)\bigr)
=-\operatorname{tr}_4(XY).
\tag{3}
$$

The representation is injective: if all $\lambda_a+\lambda_b$ vanish, all $\lambda_a$ vanish. Since both Lie algebras have real dimension fifteen, it is a Lie algebra isomorphism. It preserves brackets and the inner products in (3).

Identify a real skew matrix $K$ with the bivector

$$
\alpha=\sum_{a<b}K_{ab}e_a\wedge e_b,
\qquad
|\alpha|^2=-\frac12\operatorname{tr}K^2.
$$

Thus the images $K_i=\rho(iB_i)$ correspond to orthonormal bivectors $\alpha_i\in\Lambda^2\mathbb R^6$. Crucially, there is no additional factor in the commutator norm:

$$
c_{ij}
=-\frac12\operatorname{tr}_6[K_i,K_j]^2.
\tag{4}
$$

Indeed, $[iB_i,iB_j]=-[B_i,B_j]$, and (3) applied to this anti-Hermitian matrix gives exactly its HS squared norm.

## Exterior identity

For arbitrary real two-forms $\alpha,\beta$ corresponding to skew matrices $A,B$, one has

$$
|\alpha\wedge\beta|^2
=|\alpha|^2|\beta|^2+\langle\alpha,\beta\rangle^2
-\operatorname{tr}(A^2B^2),
\tag{5}
$$

$$
\langle\alpha\wedge\alpha,\beta\wedge\beta\rangle
=2\langle\alpha,\beta\rangle^2-\operatorname{tr}(ABAB).
\tag{6}
$$

For completeness, put $\alpha=a e_{12}+b e_{34}+c e_{56}$ by an orthogonal change of basis. Split $\beta$ into its diagonal part $d e_{12}+e e_{34}+f e_{56}$ and its three off-diagonal four-dimensional blocks. The diagonal contribution to the left side of (5) is

$$
(ae+bd)^2+(af+cd)^2+(bf+ce)^2.
$$

The off-diagonal blocks joining the $(12)$ and $(34)$ planes, the $(12)$ and $(56)$ planes, and the $(34)$ and $(56)$ planes contribute respectively $c^2$, $b^2$, and $a^2$ times their squared norms. On the right side, $\operatorname{tr}(A^2B^2)$ contributes $2(a^2d^2+b^2e^2+c^2f^2)$ on the diagonal part, and respectively $(a^2+b^2)$, $(a^2+c^2)$, and $(b^2+c^2)$ times the off-diagonal squared norms. This proves (5).

Taking $\beta=\alpha$ in (5) gives

$$
|\alpha\wedge\alpha|^2=2|\alpha|^4-\operatorname{tr}A^4.
$$

Polarizing this last identity in $\alpha+t\beta$, comparing coefficients of $t^2$, and substituting (5) gives (6). Finally,

$$
-\frac12\operatorname{tr}[A,B]^2
=\operatorname{tr}(A^2B^2)-\operatorname{tr}(ABAB).
\tag{7}
$$

These identities also give the equivalent pair formula

$$
\|[A,B]\|_{\Lambda^2}^2
=|\alpha|^2|\beta|^2-\langle\alpha,\beta\rangle^2
-|\alpha\wedge\beta|^2
+\langle\alpha\wedge\alpha,\beta\wedge\beta\rangle.
$$

## Weighted trace identity

Define a positive semidefinite symmetric matrix and a real four-form by

$$
D_q=-\sum_iq_iK_i^2,
\qquad
\Omega_q=\sum_iq_i\alpha_i\wedge\alpha_i.
$$

Orthogonality, equations (6)–(7), and $|\alpha_i|=1$ give the exact identity

$$
\boxed{
\operatorname{tr}D_q^2+|\Omega_q|^2
=2\sum_iq_i^2+2\sum_{i<j}q_iq_jc_{ij}.
}
\tag{8}
$$

For the diagonal terms, $\operatorname{tr}K_i^4+|\alpha_i\wedge\alpha_i|^2=2$. For each off-diagonal term, (6) and $\langle\alpha_i,\alpha_j\rangle=0$ give

$$
\operatorname{tr}(K_i^2K_j^2)
+\langle\alpha_i\wedge\alpha_i,\alpha_j\wedge\alpha_j\rangle
=c_{ij}.
$$

This proves (8) term by term. Therefore

$$
V(q,B)=\frac14\bigl(\operatorname{tr}D_q^2+|\Omega_q|^2\bigr)
-\frac12\sum_iq_i^2.
\tag{9}
$$

Since $\operatorname{tr}D_q=2\sum_iq_i$, the six-dimensional trace inequality gives

$$
\operatorname{tr}D_q^2\ge\frac{(\operatorname{tr}D_q)^2}{6}
=\frac23\left(\sum_iq_i\right)^2.
$$

Dropping $|\Omega_q|^2\ge0$ proves (2). Equality in (2) requires and is equivalent to

$$
D_q=\frac{\sum_iq_i}{3}\mathbf1_6,
\qquad \Omega_q=0.
\tag{10}
$$

## Two-point monotonicity argument

Use the four-frame minimum from the [asymptote note](su4-four-frame-asymptote.md):

$$
m(R)=\min_B\frac12\left[R^2c_{12}
+R(c_{13}+c_{14}+c_{23}+c_{24})+c_{34}\right],
\qquad R\ge1.
$$

It is nondecreasing, and the explicit two-center plus SU(2) pair gives $m(R)\le1$. Equation (2), evaluated at the two indicated radius lists, yields

$$
m(1)\ge\frac{4^2}{6}-\frac42=\frac23,
\qquad
m(2)\ge\frac{6^2}{6}-\frac{10}{2}=1.
$$

Consequently

$$
m(R)\ge
\begin{cases}
2/3,&1\le R\le2,\\
1,&R\ge2,
\end{cases}
\qquad
\boxed{m(R)=1\quad(R\ge2).}
\tag{11}
$$

For ordered radii, the existing weighted reduction gives

$$
V(q,B)\ge m(q_2/q_3)q_3q_4.
$$

Put $R=q_2/q_3$. If $1\le R\le2$, finite positivity of $q_1$ gives

$$
\frac h{q_3}
=\frac1{q_3/q_1+R^{-1}+1}
<\frac R{R+1}\le\frac23\le m(R).
$$

If $R\ge2$, one instead has $h/q_3<1=m(R)$. These two cases prove (1).

The existing perturbation family in the asymptote note has $m(R)<1$ for every $1\le R<2$. Thus (11) identifies the exact plateau onset as $R=2$.

## Scope

The stronger proposed inequality

$$
2(c_{12}+c_{13}+c_{14}+c_{23}+c_{24})+c_{34}\ge2
$$

is not proved here. Evaluating (2) at $(2,2,1,1)$ proves instead

$$
4c_{12}+2(c_{13}+c_{14}+c_{23}+c_{24})+c_{34}\ge2.
$$

The latter is sufficient for the required potential bound through monotonicity. No claim about the former is needed for the classical conclusion.

The trace identities were also checked on one pair of general skew matrices with exact rational entries; both residuals vanished exactly. This is a normalization check, not a substitute for the derivation above. No numerical optimization or broad scan was used.
