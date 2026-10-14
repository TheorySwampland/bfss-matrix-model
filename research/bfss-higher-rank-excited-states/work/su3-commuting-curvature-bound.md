# SU(3) commuting-curvature bound

Date: 2026-10-14. Batch: 042. Status: an elementary Banach-valued estimate for a smooth function vanishing on commuting SU(3) tuples. The proof uses a pointwise spectral split and the SU(2) rank-one-minor estimate; it needs only a uniform second-derivative bound. The new deduction awaits independent review. The unit [entry](../ENTRY.md) was read in full.

## Result

Identify $\mathfrak{su}(3)$ with the real vector space of traceless Hermitian $3\times3$ matrices, with real bracket $[A,B]=-i(AB-BA)$ and Hilbert--Schmidt norm. For a nine-tuple $B=(B_1,\ldots,B_9)$, set

$$
|B|^2=\sum_i\|B_i\|_{\rm HS}^2,
\qquad
\kappa(B)^2=\sum_{i<j}\|[B_i,B_j]\|_{\rm HS}^2.
\tag{1}
$$

Let $\mathscr Z$ be any real or complex Banach space. Suppose

$$
F:\{B:|B|<\rho\}\longrightarrow\mathscr Z
\tag{2}
$$

is twice continuously differentiable as a map of real variables, satisfies

$$
F(B)=0\quad\text{whenever }[B_i,B_j]=0\text{ for all }i,j,
\tag{3}
$$

and has the uniform bilinear-operator bound

$$
\sup_{|B|<\rho}\|D^2F(B)\|\le M.
\tag{4}
$$

Then, throughout the same ball,

$$
\boxed{\|F(B)\|_{\mathscr Z}\le18M\,\kappa(B).}
\tag{5}
$$

The numerical constant is inessential and is given only to make uniformity explicit. Other fixed trace or bracket normalizations change it by a fixed factor. The estimate does not require gauge equivariance of $F$, scalar-valuedness, an analytic division theorem, or a smooth choice of spectral projector as $B$ varies.

## First-order vanishing

The zero tuple commutes, so $F(0)=0$. A tuple supported in a single component also commutes, irrespective of the matrix in that component. These single-component directions span the whole real tuple space. Differentiating (3) along them gives

$$
DF(0)=0.
\tag{6}
$$

For every $X$ in the ball, the segment from $0$ to $X$ remains in the ball. Thus (4) and the Banach-valued fundamental theorem of calculus give

$$
\|DF(X)\|\le M|X|.
\tag{7}
$$

The factor $|X|$ in (7) will cancel the inverse spectral gap near the origin. The case $B=0$ already satisfies (5), so only $R=|B|>0$ remains.

## Pointwise spectral split

Choose an index $j$ for which

$$
\|B_j\|_{\rm HS}\ge R/3,
\tag{8}
$$

and put $H=B_j$. Let its real eigenvalues be $\lambda_1\le\lambda_2\le\lambda_3$. Since $H$ is traceless,

$$
3\|H\|_{\rm HS}^2
=(\lambda_2-\lambda_1)^2+(\lambda_3-\lambda_2)^2
 +(\lambda_3-\lambda_1)^2.
\tag{9}
$$

Writing $d=\lambda_3-\lambda_1$, every term on the right is at most $d^2$, so $d\ge\|H\|_{\rm HS}$. One of the two adjacent gaps is therefore at least

$$
g\ge d/2\ge\|H\|_{\rm HS}/2\ge R/6.
\tag{10}
$$

Split across that adjacent gap. The two spectral groups have dimensions two and one. Let $p$ be the rank-two spectral projector and define the orthogonal block decomposition

$$
A_i=pB_ip+(1-p)B_i(1-p),
\qquad
Y_i=pB_i(1-p)+(1-p)B_ip.
\tag{11}
$$

Then $B=A+Y$, $|A|^2+|Y|^2=R^2$, and $Y_j=0$. Every eigenvalue in one spectral group is separated from every eigenvalue in the other by at least $g$. In an eigenbasis of $H$, this gives

$$
g^2\|Y_i\|_{\rm HS}^2
\le\|[H,Y_i]\|_{\rm HS}^2
\le\|[H,B_i]\|_{\rm HS}^2.
\tag{12}
$$

The final inequality uses orthogonality of the diagonal and off-diagonal blocks of $[H,B_i]$. Summing over $i$ and using that the commutators with the fixed index $j$ form a subset of those in (1),

$$
\boxed{|Y|\le g^{-1}\kappa(B)\le6\kappa(B)/R.}
\tag{13}
$$

There is no denominator at $B=0$, which was already separated. At nonzero $B$, (10) gives the required gap even when the tuple itself does not nearly commute. The projector is chosen only at the point being estimated, so eigenvalue crossings elsewhere introduce no derivative loss.

By orthogonality, $|A+tY|\le R$ for $0\le t\le1$. Equations (7) and (13) give

$$
\begin{aligned}
\|F(B)-F(A)\|_{\mathscr Z}
&\le\int_0^1\|DF(A+tY)\|\,|Y|\,dt\\
&\le MR|Y|\le6M\kappa(B).
\end{aligned}
\tag{14}
$$

This is the cancellation of the inverse gap at the origin.

## Block curvature comparison

Use an orthonormal basis adapted to $p$ and split each diagonal block tuple into its block-scalar part and its traceless SU(2) part:

$$
A_i=S_i+W_i,
\qquad
S_i=\begin{pmatrix}a_iI_2&0\\0&-2a_i\end{pmatrix},
\qquad
W_i=\begin{pmatrix}w_i&0\\0&0\end{pmatrix},
\qquad \operatorname{tr}w_i=0.
\tag{15}
$$

The two tuple components $S$ and $W$ are orthogonal. Every $S_i$ commutes with every $S_k$ and $W_k$, so

$$
[A_i,A_k]=[W_i,W_k].
\tag{16}
$$

Let $\Pi_{\rm diag}$ denote projection to the diagonal $2+1$ block algebra. A commutator of two off-diagonal matrices is block diagonal, whereas a mixed diagonal--off-diagonal commutator is off diagonal. Hence the exact identity is

$$
\Pi_{\rm diag}[B_i,B_k]
=[W_i,W_k]+[Y_i,Y_k].
\tag{17}
$$

It follows, in the Hilbert space direct sum over pairs of tuple indices, that

$$
\kappa(W)\le\kappa(B)+\kappa(Y).
\tag{18}
$$

The elementary Hilbert--Schmidt product bound gives $\|[U,V]\|_{\rm HS}\le2\|U\|_{\rm HS}\|V\|_{\rm HS}$. Therefore

$$
\kappa(Y)^2
\le4\sum_{i<k}\|Y_i\|_{\rm HS}^2\|Y_k\|_{\rm HS}^2
\le2|Y|^4.
\tag{19}
$$

Since $|Y|\le R$, equation (13) yields

$$
\boxed{
\kappa(W)\le\kappa(B)+\sqrt2|Y|^2
\le(1+6\sqrt2)\kappa(B).
}
\tag{20}
$$

Thus the internal curvature is controlled after block diagonalization. Discarding the $[Y_i,Y_k]$ term from (17) would not be valid; the estimate retains it explicitly.

## SU(2) restriction

For the fixed projector and fixed scalar tuple $S$ in (15), consider the restriction

$$
G(W)=F(S+W).
\tag{21}
$$

Conjugation to an adapted orthonormal basis and inclusion of the SU(2) block are linear isometries. Thus the Hessian of this restriction is bounded by $M$. No equivariance of $F$ is being assumed: (21) simply restricts its actual argument to the selected block subspace.

Choose the orthonormal SU(2) basis $T_a=\sigma_a/\sqrt2$ and write $w_i=\sum_{a=1}^3\mathsf W_{ia}T_a$. The child tuple is identified isometrically with a real $9\times3$ matrix $\mathsf W$. It commutes exactly when $\operatorname{rank}\mathsf W\le1$, and

$$
\kappa(W)^2=2\|\Lambda^2\mathsf W\|_{\rm HS}^2.
\tag{22}
$$

If $W$ commutes, so does $S+W$, and therefore $G(W)=0$. In particular $G(0)=0$, and differentiating along rank-one matrices, which span the full $9\times3$ matrix space, gives $DG(0)=0$.

For completeness, the rank-one-minor argument of [covariant fast-line moment](covariant-fast-moment.md#elementary-commutator-estimate) is reproduced here. Decompose the singular-value expansion as

$$
\mathsf W=U+V,
\qquad |U|=s_1,
\qquad |V|=(s_2^2+s_3^2)^{1/2}\le\sqrt2s_1,
\tag{23}
$$

where $s_1\ge s_2\ge s_3\ge0$ and $U$ has rank at most one. Since $G(U)=0$, $DG(0)=0$, and the Hessian bound is $M$,

$$
\begin{aligned}
\|G(\mathsf W)\|_{\mathscr Z}
&\le\|DG(U)\|\,|V|+\tfrac M2|V|^2\\
&\le M\bigl(|U|\,|V|+\tfrac12|V|^2\bigr)\\
&\le M(1+1/\sqrt2)s_1(s_2^2+s_3^2)^{1/2}\\
&\le M(1+1/\sqrt2)\|\Lambda^2\mathsf W\|_{\rm HS}.
\end{aligned}
\tag{24}
$$

All Taylor segments lie in the domain of the original $F$. Indeed $S$ is orthogonal to the child subspace, while the SVD truncations $tU$ and $U+tV$ have norm at most $|W|$. Thus their translates by $S$ have norm at most $|S+W|=|A|\le R<\rho$. This also handles the case of a scalar tuple close to the boundary of the original ball without shrinking the ball.

Equations (22)--(24) show

$$
\boxed{
\|F(A)\|_{\mathscr Z}
\le\left(\frac12+\frac1{\sqrt2}\right)M\kappa(W).
}
\tag{25}
$$

The zero-child case is included, with both sides equal to zero.

## Conclusion

Combining (14), (20), and (25),

$$
\begin{aligned}
\|F(B)\|_{\mathscr Z}
&\le\left[6+
\left(\frac12+\frac1{\sqrt2}\right)(1+6\sqrt2)\right]
 M\kappa(B)\\
&=\left(\frac{25}{2}+\frac7{\sqrt2}\right)M\kappa(B)
<18M\kappa(B).
\end{aligned}
\tag{26}
$$

This proves (5), with no loss of a commutator exponent at the singular commuting stratum or at the origin. Only two derivatives are used. In particular one need not rescale the function and then request four derivatives to control that rescaling.

The linear power of $\kappa$ is optimal under the stated hypothesis: the polynomial example $F(B)=[B_1,B_2]$ vanishes on commuting tuples and scales as $t^2$ under $B\mapsto tB$, exactly as $\kappa$. An estimate with $\kappa^{1+\eta}$ for $\eta>0$ cannot hold uniformly near zero for that example.

## Parameter and application

Suppose $F$ also depends on a parameter in any fixed parameter set, while (3) holds for each parameter and the Hessian bound (4) is uniform. The same constant works uniformly in that parameter. If parameter derivatives exist, vanish on commuting tuples, and satisfy the corresponding uniform Hessian bound in $B$, apply the result separately to those derivatives. Complex-valued or operator-valued targets cause no change: all integrations and Taylor remainders used above are Banach-valued, and the spectral split concerns only the finite-dimensional real input.

Two relevant conditional applications are:

* If two fast projections agree whenever the SU(3) child tuple commutes, and their difference is $C^2$ in a fixed Banach operator norm, then that difference is bounded by $C\kappa(B)$ in that norm. A target such as $\mathcal B(L_f^2,\mathcal W_f^s)$ is permitted when the required uniform second derivatives have been established.
* If a retained finite-dimensional coefficient vanishes on every commuting SU(3) child tuple, its uniform second-derivative bound gives the same $C\kappa(B)$ estimate. The required commuting-locus cancellation, including any density or moving-frame terms in that coefficient, must be proved independently.

For a dimensionless argument $B/R$, the conclusion takes the useful form

$$
\|F(B/R)\|_{\mathscr Z}\le18M R^{-2}\kappa(B).
\tag{27}
$$

The lemma supplies the commutator factor once those analytic and cancellation hypotheses hold. It does not construct a fast projection, prove the cancellation of a retained coefficient, or assert a corresponding theorem for a higher-rank child.
