# Commuting curvature induction

Date: 2026-10-14. Batch: 042. Status: a new finite-rank Banach-valued coefficient estimate, obtained by spectral block induction; pending independent review. The unit [ENTRY](../ENTRY.md) was read in full. The companion [SU(3) calculation](su3-commuting-curvature-bound.md) supplies the motivating block argument. The induction here extends the statement to any fixed matrix rank and to several simultaneous noncommuting children.

## Result

Let $m,N$ be fixed positive integers and let

$$
\mathfrak v=\bigoplus_{j=1}^{k}\operatorname{Herm}_0(n_j),
\qquad \sum_jn_j=N,
\qquad n_j\ge1,
\tag{1}
$$

with the Hilbert–Schmidt metric. A summand of size one is the zero space. For a tuple $B=(B_1,\ldots,B_m)\in\mathfrak v^m$, put

$$
|B|^2=\sum_i\|B_i\|_{\rm HS}^2,
\qquad
\kappa(B)^2=\sum_{i<\ell}\|[B_i,B_\ell]\|_{\rm HS}^2.
\tag{2}
$$

Let $\mathscr Z$ be a real or complex Banach space, and suppose

$$
F:B_\rho(0;\mathfrak v^m)\longrightarrow\mathscr Z
$$

is $C^2$, with

$$
F(B)=0\quad\text{whenever all }[B_i,B_\ell]=0,
\qquad
\sup_{|B|<\rho}\|D^2F(B)\|\le M.
\tag{3}
$$

There is a constant depending only on $N,m$, independent of the block partition, $F$, $M$ and $\rho$, such that

$$
\boxed{\|F(B)\|_{\mathscr Z}\le C_{N,m}M\kappa(B)
\quad (|B|<\rho).}
\tag{4}
$$

No conjugation covariance of $F$ is required. The commuting locus may be singular, and all its rank-degenerate strata are included. In particular, no loss to a fractional power of $\kappa$ is needed for a $C^2$ function vanishing on that entire locus.

## Vanishing first derivative

At zero, $F(0)=0$. A tuple having only one nonzero spatial component consists of commuting matrices, even if that component is arbitrary in each block. Differentiating (3) along every such tuple gives

$$
DF(0)=0.
\tag{5}
$$

These directions span $\mathfrak v^m$. Hence the Hessian bound implies

$$
\|DF(B)\|\le M|B|.
\tag{6}
$$

The same reasoning will apply after fixing any block-scalar tuple and restricting the remaining variables to smaller traceless blocks. The fixed scalar tuple must commute with that whole smaller algebra; an arbitrary fixed noncommuting child would not have this property.

## A spectral split

Let $r=|B|>0$. Some spatial component in some nonzero block, denoted $H$, satisfies

$$
\|H\|_{\rm HS}\ge r/\sqrt{mk}\ge r/\sqrt{mN}.
\tag{7}
$$

Write $n\ge2$ for its block size. Its real eigenvalues have sum zero, and their diameter is at least $\|H\|_{\rm HS}/\sqrt n$. One of the $n-1$ adjacent gaps therefore has size

$$
g\ge\frac{\|H\|_{\rm HS}}{\sqrt n(n-1)}
\ge c_{N,m}r.
\tag{8}
$$

Split this one block into the two spectral groups on either side of that gap. Leave every other block unchanged. Let $A_i$ be the new block-diagonal part of $B_i$, and let $Y_i=B_i-A_i$ be its off-diagonal part. Orthogonality gives

$$
B=A+Y,\qquad |A|^2+|Y|^2=r^2.
$$

The selected component $H$ has no off-diagonal part. Every off-diagonal matrix entry in the selected split is multiplied by an eigenvalue difference of magnitude at least $g$ under commutation with $H$. Consequently

$$
g^2|Y|^2\le\sum_i\|[H,B_i]\|_{\rm HS}^2
\le\kappa(B)^2,
\qquad
|Y|\le C_0\kappa(B)/r,
\tag{9}
$$

where the commutator norm of the selected block is bounded by that of the full block tuple. Each pair involving the selected spatial index appears once in the sum. The constant $C_0$ depends only on $N,m$.

Every segment $A+tY$ stays in the original radius-$r$ ball, so (6) gives

$$
\|F(B)-F(A)\|
\le Mr|Y|\le C_0M\kappa(B).
\tag{10}
$$

The spectral projector is chosen at the point being estimated. No derivative of that projector is taken; crossings of eigenvalues elsewhere do not affect this pointwise estimate.

## New traceless block tuple

Decompose each $A_i$ into its scalar part on the two new blocks and its traceless part:

$$
A=S+W.
\tag{11}
$$

The other original blocks remain traceless and are included in $W$. The scalar tuple $S$ is zero on those other blocks. It commutes with every tuple in the new traceless algebra $\mathfrak v'$, and $S$ is orthogonal to that algebra. Thus

$$
[A_i,A_\ell]=[W_i,W_\ell].
\tag{12}
$$

Projection of $[B_i,B_\ell]$ onto the new block algebra yields the exact identity

$$
\Pi_{\rm diag}[B_i,B_\ell]
=[W_i,W_\ell]+[Y_i,Y_\ell].
\tag{13}
$$

Mixed diagonal/off-diagonal commutators have zero diagonal projection. Since

$$
\kappa(Y)^2\le4\sum_{i<\ell}\|Y_i\|^2\|Y_\ell\|^2
\le2|Y|^4,
$$

equations (9), (12) and (13) give

$$
\boxed{
\kappa(W)\le\kappa(B)+\sqrt2|Y|^2
\le(1+\sqrt2C_0)\kappa(B).
}
\tag{14}
$$

Here $|Y|\le r$ is used before applying (9). This bound remains valid when the tuple is far from commuting. Dropping the term $[Y_i,Y_\ell]$ would not be legitimate.

The function

$$
F_S(W')=F(S+W')
\tag{15}
$$

is defined on the ball of radius $\rho'=(\rho^2-|S|^2)^{1/2}$ in $(\mathfrak v')^m$. Its Hessian is bounded by $M$, since the inclusion is an isometry. Whenever $W'$ commutes, the tuple $S+W'$ commutes as well, so $F_S(W')=0$. In particular $F_S(0)=DF_S(0)=0$ by the same single-component argument. All Taylor segments remain in the original domain by orthogonality to $S$.

## Terminating induction

Use the nonnegative integer

$$
d(\mathfrak v)=\sum_j(n_j-1)=N-k.
\tag{16}
$$

If $d=0$, the traceless algebra is zero and (4) is immediate. A split of one size-$n$ block into sizes $a$ and $n-a$ reduces $d$ by exactly one. Suppose (4) is known for all block partitions with smaller $d$, with a uniform constant $C_{d-1}$ for fixed $N,m$. Apply it to (15), then use (10) and (14):

$$
\begin{aligned}
\|F(B)\|
&\le C_0M\kappa(B)+C_{d-1}M\kappa(W)\\
&\le\bigl[C_0+(1+\sqrt2C_0)C_{d-1}\bigr]M\kappa(B).
\end{aligned}
\tag{17}
$$

Starting with $C_0^{\rm ind}=0$, this finite recurrence gives a valid $C_{N,m}$ after at most $N-1$ splits. No constant depends on the value or degeneracy of the original tuple. This proves (4).

The direct-sum formulation is material. It treats several noncommuting children together, splitting one at a time and retaining every other child in $W$. It never applies a one-child vanishing hypothesis while another child is frozen at a noncommuting value.

## Consequence and boundary

For $m=9$ and any fixed SU($N$) child, a dimensionless coefficient $F(B/R)$ satisfying the stated uniform hypotheses obeys

$$
\boxed{\|F(B/R)\|\le C_{N,9}M R^{-2}\kappa(B).}
\tag{18}
$$

For several child blocks, $\kappa(B)$ is the square root of the sum of their squared curvatures, and is bounded by their sum. The estimate also holds uniformly in additional parameters if the Hessian bound is uniform. Parameter derivatives can be treated separately when they still vanish on the full commuting locus and possess the required two derivatives in $B$.

Operator-valued coefficients are allowed by the Banach target. For example, it applies to a fast projection difference measured between specified oscillator graph spaces, provided the required uniform $C^2$ bounds have first been established in that exact operator norm. A retained charge coefficient must likewise be proved to vanish on the commuting locus, including density and moving-frame terms, before (18) can be used.

The exponent one is sharp under these hypotheses: $F(B)=[B_1,B_2]$ and $B\mapsto tB$ give both sides of order $t^2$. The theorem is a static coefficient estimate. It neither supplies a balanced physical deformation nor controls unbounded ungauged child angular derivatives, cluster overlaps or the global Fredholm spectrum. Those analytic inputs remain distinct.
