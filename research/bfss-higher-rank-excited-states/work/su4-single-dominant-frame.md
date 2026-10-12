# SU(4) single dominant frame

Date: 2026-10-12. Status: complete finite-dimensional derivation, pending independent review. This note treats the remaining escape direction in the [global paired reduction](global-paired-reduction.md): the largest squared radius diverges while the ratio of the second to the third stays bounded. It proves the actual potential inequality in that region, uniformly as the fourth radius tends to zero. The explicit threshold is deliberately conservative.

## Result

Let $B_1,\ldots,B_4$ be trace-orthonormal traceless Hermitian $4\times4$ matrices, and let $q_1\ge q_2\ge q_3\ge q_4>0$. Put

$$
c_{ij}=\|[B_i,B_j]\|_{\rm HS}^2,\qquad
V=\frac12\sum_{i<j}q_iq_jc_{ij},\qquad
h=(q_1^{-1}+q_2^{-1}+q_3^{-1})^{-1}.
$$

For every $K\ge1$, define

$$
\boxed{\qquad Q_K=2\,[80K(K+3)]^4.\qquad}
\tag{1}
$$

Then

$$
\boxed{
\frac{q_2}{q_3}\le K,\quad \frac{q_1}{q_3}\ge Q_K
\quad\Longrightarrow\quad
V\ge q_3q_4\left(\frac{q_2}{q_2+q_3}+\frac1{2(K+3)}\right)
>hq_4\ge\mathcal B(q).
}
\tag{2}
$$

Here $\mathcal B$ is the exact target in equation (15) of the global paired reduction. Thus this is an exact finite-radius exclusion of classical binding in the stated shape region, not only an asymptotic lower bound. The constant $Q_K$ is not claimed to be close to optimal.

The proof has two parts: an explicit positive gap on the commuting limit, followed by a quantitative approximation to that limit.

## Weighted reduction

Normalize by $q_3$, and write

$$
Q=\frac{q_1}{q_3},\qquad r=\frac{q_2}{q_3},\qquad s=\frac{q_4}{q_3},
\qquad Q\ge r\ge1,\quad 0<s\le1.
$$

Set

$$
E_1=c_{12}+c_{13}+c_{14},\qquad
W_r(B)=\frac12\bigl[r(c_{23}+c_{24})+c_{34}\bigr].
$$

Nonnegativity and $s\le1$ give

$$
\begin{aligned}
\frac{V}{q_3q_4}
&=\frac12\left[\frac{Qr}{s}c_{12}+\frac Qs c_{13}+Qc_{14}
+\frac rs c_{23}+rc_{24}+c_{34}\right]\\
&\ge\frac Q2 E_1+W_r(B).
\end{aligned}
\tag{3}
$$

This reduction is uniform in $s$, including sequences $s\to0$. In particular, no division by a small fourth radius enters the later approximation estimate.

## Centralizer

Suppose $E_1=0$. Diagonalize $B_1$ and group equal eigenvalues into blocks of multiplicities $n_1,\ldots,n_k$. Since $B_1$ is traceless and has norm one, $k\ge2$. Its traceless Hermitian centralizer is

$$
\mathfrak z=\mathfrak s\bigl(\mathfrak u(n_1)\oplus\cdots\oplus\mathfrak u(n_k)\bigr).
$$

All four frame vectors lie in this centralizer, with $B_1$ in its center. Simple spectrum would give a centralizer of real dimension three, which is impossible for a four-frame. Up to permutation, the possible multiplicities and the space containing the residual orthonormal triple are therefore exactly

| Multiplicity | Residual space $\mathfrak z\cap B_1^\perp$ |
| --- | --- |
| $(3,1)$ | $\mathfrak{su}(3)$ |
| $(2,2)$ | $\mathfrak{su}(2)\oplus\mathfrak{su}(2)$ |
| $(2,1,1)$ | $\mathbb R\oplus\mathfrak{su}(2)$ |

The notation refers to the Hermitian realization, and each simple block has its ordinary Hilbert–Schmidt metric. The residual real direction in the last row is central.

### Three-dimensional block

For an orthonormal triple $C_2,C_3,C_4$ in $\mathfrak{su}(3)$, the trace identity in [Four-color obstruction](four-color-obstruction.md), applied to norms $(r,1,1)$, gives

$$
W_r(C)=r-\frac{r^2}{4}
+\frac32\left\|rD_2+D_3+D_4\right\|^2,
\qquad D_j=C_j^2-\frac13I_3,
\qquad \|D_j\|=\frac1{\sqrt6}.
$$

The reverse triangle inequality consequently gives

$$
\boxed{
W_r(C)\ge f(r):=r-\frac{r^2}{4}+\frac14(r-2)_+^2
=\begin{cases}
r-r^2/4,&1\le r\le2,\\
1,&r\ge2.
\end{cases}}
\tag{4}
$$

For $1\le r\le2$,

$$
f(r)-\frac r{r+1}
=\frac14+\frac{(r-1)\bigl(2-(r-1)^2\bigr)}{4(r+1)}
\ge\frac14.
$$

For $r\ge2$, the difference equals $1/(r+1)$. Hence, uniformly for $1\le r\le K$,

$$
W_r(C)\ge\frac r{r+1}+\delta_K,
\qquad \delta_K:=\frac1{K+3}.
\tag{5}
$$

The sharper uniform gap is $\min\{1/4,1/(K+1)\}$. The smaller expression $\delta_K$ is convenient for the explicit threshold.

### Two two-dimensional blocks

Represent a residual orthonormal triple by $C_j=(u_j,v_j)\in\mathbb R^3\oplus\mathbb R^3$, using normalized Pauli bases. Let $G_{ij}=u_i\cdot u_j$ for the three residual indices. Their other Gram matrix is $I-G$, so $0\le G\le I$. The Pauli identity gives

$$
\frac12\|[C_i,C_j]\|^2
=\det G_{\{i,j\}}+\det(I-G)_{\{i,j\}}.
\tag{6}
$$

For a fixed orthogonal eigenbasis of $G$, the weighted sum of these principal two-by-two minors is affine in each eigenvalue of $G$ separately. Indeed, the Cauchy–Binet formula writes every such sum as a linear combination of products $t_at_b$ and $(1-t_a)(1-t_b)$ with $a\ne b$. Therefore its minimum over eigenvalues $0\le t_a\le1$ is attained when all eigenvalues belong to $\{0,1\}$, so it suffices to consider an orthogonal projection $G$.

Ranks zero and three give $W_r=2r+1$. By the symmetry $G\leftrightarrow I-G$, ranks one and two are equivalent. For $G=vv^T$, $|v|=1$, direct substitution into (6), with the first residual coordinate carrying radius $r$, gives

$$
W_r=r-(r-1)v_1^2\ge1.
\tag{7}
$$

Thus (5) also holds in this centralizer.

### One two-dimensional block

Write a residual orthonormal triple in $\mathbb R\oplus\mathbb R^3$ as $C_j=(a_j,u_j)$. Then

$$
u_i\cdot u_j=\delta_{ij}-a_ia_j,\qquad
\sum_{j=2}^4a_j^2\le1,
\qquad
\frac12\|[C_i,C_j]\|^2=1-a_i^2-a_j^2.
$$

Consequently

$$
W_r=2r+1-2ra_2^2-(r+1)(a_3^2+a_4^2)\ge1,
\tag{8}
$$

because $2r\ge r+1$. This again implies (5).

The three cases exhaust every zero of $E_1$, proving the uniform centralizer gap.

## Quantitative approximation

For any orthonormal four-frame with

$$
0<E_1\le\frac1{768},
$$

there is an orthonormal four-frame $C_1,\ldots,C_4$ such that $[C_1,C_j]=0$ for $j=2,3,4$ and

$$
\left(\sum_{j=2}^4\|B_j-C_j\|^2\right)^{1/2}
\le4\,3^{1/4}E_1^{1/4}.
\tag{9}
$$

To construct it, diagonalize $B_1$ with increasing eigenvalues, set

$$
\tau=(E_1/12)^{1/4},
$$

and put consecutive eigenvalues in the same block when the intervening gap is smaller than $\tau$. Distinct blocks have all their eigenvalue gaps at least $\tau$; each block has diameter at most $3\tau$. Let $P$ be the Hilbert–Schmidt projection onto block diagonal matrices, and replace the eigenvalues of $B_1$ in each block by their mean to obtain $B_1^0$. Put $D=B_1-B_1^0$.

The elementary variance bound for numbers in an interval of length $d$ is at most $d^2/4$. Summing over at most four eigenvalues therefore gives

$$
\|D\|^2\le9\tau^2,\qquad
\beta^2:=\|B_1^0\|^2=1-\|D\|^2\ge1-9\tau^2.
$$

Since $E_1\le1/768$ implies $\tau\le1/6$, we have $\beta^2\ge3/4$. In particular the block decomposition has at least two blocks. Set $C_1=B_1^0/\beta$. It is scalar on each block. For $j=2,3,4$ define

$$
A_j=PB_j-\langle C_1,B_j\rangle C_1.
$$

The off-block commutator gap gives

$$
\sum_{j=2}^4\|(I-P)B_j\|^2\le E_1/\tau^2.
$$

Also $\langle C_1,B_j\rangle=-\langle D,B_j\rangle/\beta$, since $B_j\perp B_1$. Bessel's inequality gives

$$
\sum_{j=2}^4|\langle C_1,B_j\rangle|^2
\le\frac{\|D\|^2}{\beta^2}
\le12\tau^2.
$$

These two projection errors are orthogonal. Consequently, treating the triples $A$ and $B$ as three-column linear maps,

$$
\eta^2:=\|A-B\|_{\rm F}^2
\le E_1/\tau^2+12\tau^2
=4\sqrt{3E_1},\qquad \eta\le\frac12.
$$

Thus $A$ has rank three. Its polar normalization $C=A(A^*A)^{-1/2}$ has orthonormal columns, all in the same block algebra and perpendicular to $C_1$. The polar factor minimizes distance to an orthonormal three-frame, so

$$
\|C-A\|_{\rm F}\le\|B-A\|_{\rm F}=\eta,
\qquad \|C-B\|_{\rm F}\le2\eta.
$$

This proves (9). The exactly commuting frame $C$ necessarily has one of the three centralizers already classified, even if the original $B_1$ had simple spectrum.

## Potential estimate

For unit Hermitian matrices, the elementary commutator estimate is

$$
\|[X,Y]\|_{\rm HS}\le\sqrt2\|X\|_{\rm HS}\|Y\|_{\rm HS}.
$$

It follows by diagonalizing $X$ and using $(x_i-x_j)^2\le2\sum_kx_k^2$. For two unit pairs, writing $d_j=\|B_j-C_j\|$, this implies

$$
|c_{ij}(B)-c_{ij}(C)|\le4(d_i+d_j).
$$

Thus, when $1\le r\le K$,

$$
\begin{aligned}
|W_r(B)-W_r(C)|
&\le4rd_2+2(r+1)(d_3+d_4)\\
&\le4\sqrt3K\left(d_2^2+d_3^2+d_4^2\right)^{1/2}\\
&\le16\,3^{3/4}K E_1^{1/4}
<40K E_1^{1/4}.
\end{aligned}
\tag{10}
$$

Combining this with (5) proves, for $E_1\le1/768$, the estimate

$$
W_r(B)\ge\frac r{r+1}+\delta_K-40K E_1^{1/4}.
\tag{11}
$$

The case $E_1=0$ follows directly from the centralizer argument.

## Finite threshold

Suppose $Q\ge Q_K$ from (1). If $E_1\ge2/Q$, equation (3) gives

$$
\frac{V}{q_3q_4}\ge1
>\frac r{r+1}+\frac{\delta_K}{2}.
$$

If $E_1<2/Q$, then

$$
E_1\le\left[\frac1{80K(K+3)}\right]^4<\frac1{768},
\qquad
40K E_1^{1/4}\le\frac1{2(K+3)}=\frac{\delta_K}{2}.
$$

Equations (3) and (11) yield the same lower bound. Finally,

$$
\frac h{q_3}=\frac1{Q^{-1}+r^{-1}+1}<\frac r{r+1},
\qquad \mathcal B(q)\le hq_4.
$$

This proves (2).

## Consequence and limitation

Together with the finite plateau in [SU(4) four-frame asymptote](su4-four-frame-asymptote.md), this removes both ways for the ratios of the first three radii to escape: two dominant radii are covered by the plateau, and one dominant radius is covered by (2). Any counterexample to the exact potential target must therefore have $q_1/q_3$ bounded by a finite universal constant. The fourth ratio $q_4/q_3$ may still tend to zero; no interior compactness claim for that ratio is made here.

This note does not prove the potential target for all finite shapes, determine an optimal threshold, or imply an independent quantum spectral theorem.
