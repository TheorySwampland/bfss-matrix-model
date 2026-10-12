# Partition Graf geometry

## Result

The cubic convex Graf construction used in [Coupled channel propagation](coupled-channel-propagation.md#convex-graf-function) extends to the complete partition lattice at every fixed rank. The weights can be chosen so that every partition which can win the smoothed maximum at a given point belongs to one chain. Consequently the function is locally independent of the internal coordinates of the finest potentially active partition. Its Hessian controls the center coordinates of the coarsest potentially active partition, and its radial truncation preserves both that positivity and the exact internal flatness.

This is a geometric construction on the relative commuting center space. It does not identify physical fast bands, compare different cluster trees, control a child continuous spectrum, or prove a higher-rank eigenstate moment. Those analytic tasks retain the actual compressed connection and forcing described in [Forest conjugate form](forest-conjugate-form.md). The constants below deteriorate rapidly with rank; the construction supplies no uniform estimate in the shrinking energy window of #70. This is a new nineteenth-batch derivation, pending independent review.

The twentieth-batch [partition-angle estimate](partition-angle.md) improves the intersection constant below from $N^3$ to $N^2+1/2$, or the corresponding bound using the largest common-coarsening block. An explicit pair of binary-block partitions proves that the quadratic rank power is necessary. The improved coefficients still have a superpolynomially small smoothing width; no optimality of that repeated hierarchy is asserted.

## Projection lattice

Let

$$
E=\left\{x=(x_1,\ldots,x_N)\in(\mathbb R^9)^N:
\sum_i x_i=0\right\},\qquad R=|x|.
\tag{1}
$$

For a partition $a$ of $\{1,\ldots,N\}$, let $k(a)$ be its number of blocks, let $E_a\subset E$ be the subspace of vectors constant on each block, and let $P_a$ be its orthogonal projection. Thus $P_a$ replaces each coordinate by its block average. A coarser partition has a smaller center subspace. The discrete partition, denoted $\top$, has $P_\top=I$; the one-block partition, denoted $\bot$, has $P_\bot=0$.

For two partitions $a,b$, denote their common coarsening by $c$ and their common refinement by $d$. The blocks of $c$ are the connected components obtained by joining two indices when they lie in a common block of $a$ or of $b$. Then

$$
E_a\cap E_b=E_c,\qquad E_a+E_b\subset E_d.
\tag{2}
$$

The second inclusion can be strict. For example, at rank four, $12|34$ and $13|24$ have two independent relative center directions, whereas their common refinement has three. Replacing the sum in (2) by $E_d$ would therefore lose a direction precisely at an incomparable overlap.

There is nevertheless a quantitative intersection estimate:

$$
\|(I-P_c)y\|^2\le
N^3\left(\|(I-P_a)y\|^2+\|(I-P_b)y\|^2\right)
\quad(y\in E).
\tag{3}
$$

To prove it, use the exact identity

$$
\|(I-P_a)y\|^2
=\sum_{A\in a}\frac1{|A|}
\sum_{i<j\in A}|y_i-y_j|^2.
\tag{4}
$$

Choose a spanning tree in the union graph on each component $C$ of $c$. Every tree edge occurs in (4) for $a$ or $b$ with coefficient at least $N^{-1}$. A path contains at most $|C|-1$ edges, so Cauchy--Schwarz and the block-variance identity give

$$
\begin{split}
\sum_{i\in C}|y_i-\bar y_C|^2
&=\frac1{|C|}\sum_{i<j\in C}|y_i-y_j|^2\\
&\le\frac{(|C|-1)^2}{2}
\sum_{e\in T_C}|\Delta_e y|^2.
\end{split}
\tag{5}
$$

Summing (5) proves (3), with room in the displayed constant. No simultaneous diagonalization of $P_a,P_b$ is used. Integer cluster masses can be incorporated by repeating each block-center coordinate according to its mass. The weighted relative center space is then an isometric subspace of (1), and the same estimate holds with $N$ equal to the total mass.

## Hierarchical weight

Assume $N\ge3$ and set

$$
q_N=\frac1{1024N^3},\qquad
e_j=q_N^{j-1}\quad(2\le j\le N-1),\qquad
w_k=1+\sum_{j=k}^{N-1}e_j\quad(2\le k\le N),
\qquad \eta=\frac{e_{N-1}}{100}.
\tag{6}
$$

In particular $w_N=1$, $1\le w_k<2$, and successive coarse advantages are much larger than all subsequent finer advantages. Let each nontrivial partition have a coefficient

$$
\beta_a\in[w_{k(a)}-\eta,w_{k(a)}+\eta],
\qquad
F_\beta(x)=\frac13\max_{a\ne\bot}\beta_a|P_ax|^3.
\tag{7}
$$

A partition is *potentially active at $x$* if it attains the maximum for at least one allowed coefficient vector $\beta$. This includes a maximum reached only at an endpoint of a coefficient interval.

**Chain property.** At every $x\ne0$, the set of potentially active partitions is totally ordered by refinement.

Suppose otherwise that incomparable $a,b$ are potentially active. Put $k=\min(k(a),k(b))$, and use the common refinement $d$ and common coarsening $c$ from (2). Write $y=P_dx$ and $t=|y|^2$. Since $a$ wins for some coefficient vector, comparison with $d$ gives

$$
\beta_a|P_ay|^3\ge\beta_d|y|^3.
\tag{8}
$$

The corresponding assertion holds for $b$, possibly with a different coefficient vector. Each winning projection is nonzero, so $t>0$. Moreover,

$$
0\le(\beta_a-\beta_d)_+
\le\frac{e_k}{1-q_N}+2\eta<3e_k,
\qquad \beta_a,\beta_d\ge1-\eta.
\tag{9}
$$

For $0\le z\le1$, $(1-z)^{2/3}\ge1-z$. Equations (8)--(9), with the harmless bound $(1-\eta)^{-1}<2$, therefore yield

$$
\|(I-P_a)y\|^2\le6e_kt,
\qquad
\|(I-P_b)y\|^2\le6e_kt.
\tag{10}
$$

Equation (3) implies

$$
|P_cy|^2\ge(1-12N^3e_k)t.
\tag{11}
$$

If $c=\bot$, (11) is impossible because $12N^3e_k\le12/1024<1$. Otherwise $k(c)<k$, so $k\ge3$, and for the coefficient vector in which $a$ wins,

$$
\beta_c-\beta_a\ge e_{k-1}-2\eta
\ge0.98e_{k-1}.
\tag{12}
$$

Using $(1-z)^{3/2}\ge1-3z/2$, $\beta_c<2$, and $e_k=q_Ne_{k-1}$, equations (11)--(12) give

$$
\begin{split}
\beta_c|P_cx|^3
&\ge(\beta_a+0.98e_{k-1}-36N^3e_k)t^{3/2}\\
&>\beta_a t^{3/2}
\ge\beta_a|P_ax|^3.
\end{split}
\tag{13}
$$

This contradicts the choice of $a$. The proof permits different coefficient vectors for $a$ and $b$, which is stronger than excluding incomparable ties for one fixed maximum.

## Smooth function and local flatness

Choose independent scalar random variables $\zeta_a$ with the same even $C_c^\infty((-1,1))$ probability density, strictly positive on $(-1,1)$, and put

$$
\beta_a=w_{k(a)}+\eta\zeta_a,
\qquad F(x)=\mathbb E F_\beta(x).
\tag{14}
$$

Then $F$ is convex, even, permutation invariant, homogeneous of degree three, and smooth for $x\ne0$. It obeys

$$
\frac{1-\eta}{3}R^3\le F(x)\le\frac{w_2+\eta}{3}R^3,
\qquad |\partial^jF(x)|\le C_{N,j}R^{3-j}.
\tag{15}
$$

For smoothness, first discard every branch with $P_ax=0$: in a neighborhood it remains strictly below the discrete branch, which is positive. All remaining branch functions are smooth. For a fixed remaining branch, its probability of winning is obtained by integrating the product of the smooth cumulative distributions of the other coefficients against its own smooth density. The nonvanishing branch norms keep all denominators bounded locally. Thus these winning probabilities are smooth. Differentiation of the averaged maximum once gives the sum of the branch gradients multiplied by those probabilities, proving the claimed smoothness. Convexity and (15) then give the stated derivative bounds by compactness of the unit sphere.

Let $a_-(x)$ and $a_+(x)$ be respectively the coarsest and finest potentially active partitions. Every branch outside this chain has a strictly negative winning margin, uniformly over the compact coefficient box. Since the number of partitions is finite, a neighborhood $U$ of $x$ excludes every such branch. Hence

$$
F|_U\text{ depends only on }P_{a_+(x)}x.
\tag{16}
$$

In particular all its derivatives in $E_{a_+(x)}^\perp$ vanish on that neighborhood. This is exact local internal flatness, including at a switching region between members of the chain.

There is also the pointwise Hessian lower bound

$$
\nabla^2F(x)\ge\frac14R\,P_{a_-(x)}.
\tag{17}
$$

Indeed an active branch satisfies $\beta_a|P_ax|^3\ge(1-\eta)R^3$, so $|P_ax|\ge R/2$ and $\beta_a\ge1/2$. The branch Hessian is

$$
\nabla^2\left(\frac{\beta_a}3|P_ax|^3\right)
=\beta_a\left(|P_ax|P_a+
\frac{(P_ax)\otimes(P_ax)}{|P_ax|}\right)
\ge\frac14R P_a.
\tag{18}
$$

The distributional switching contribution to the Hessian of a maximum of convex functions is nonnegative. Averaging (18), and using $P_a\ge P_{a_-}$ for every potential winner, proves (17).

The finest potentially active partition need not have a uniform positive winning probability. Therefore (17) is deliberately stated with $a_-$, not with $a_+$. A transition may be flat in some directions even though those directions belong to a finer potential winner at the endpoint of its coefficient interval.

On any open cell where one branch $a$ wins for every coefficient vector, the zero mean of $\zeta_a$ gives the exact formula

$$
F(x)=\frac{w_{k(a)}}3|P_ax|^3.
\tag{19}
$$

One explicit full-center cell is provided by the inequalities

$$
\|(I-P_a)x\|^2\ge
4(w_{k(a)}-1+2\eta)R^2
\quad\text{for every }a\ne\bot,\top.
\tag{20}
$$

They imply $\beta_a|P_ax|^3<(1-\eta)R^3\le\beta_\top R^3$, so $F=R^3/3$. Cells for proper partitions are determined by the analogous strict finite family of branch comparisons. Their existence is not asserted for every prescribed center configuration: if a center configuration itself has a much closer subcluster, a coarser branch can correctly dominate.

## Convex truncation

The function $p=F^{1/3}$ is the Minkowski functional of the centrally symmetric convex body $\{F\le1\}$ and is therefore a norm. Since

$$
\nabla^2F=3p^2\nabla^2p+6p\,dp\otimes dp,
\qquad
dF\otimes dF\le\frac32F\nabla^2F,
\tag{21}
$$

the following truncation preserves a positive Hessian. For $L>0$, define

$$
\Psi_L(t)=\int_0^t\frac{ds}{(1+s^{1/3}/L)^2},
\qquad F_L=\Psi_L(F),\qquad a_L=\nabla F_L.
\tag{22}
$$

A direct differentiation using (21) gives

$$
\nabla^2F_L\ge(1+p/L)^{-3}\nabla^2F,
\qquad
a_L\otimes a_L\le\frac32\frac{F}{1+p/L}\nabla^2F_L
\le C R^3\nabla^2F_L.
\tag{23}
$$

For each fixed $L$, $a_L$ is bounded. Its derivative bounds needed in the second-order commutator are uniform in $L$:

$$
|\partial^jF_L(x)|\le C_{N,j}R^{3-j}
\quad(1\le j\le4),\qquad
|\Delta\operatorname{div}a_L(x)|\le C_N R^{-1}.
\tag{24}
$$

For example, each term after differentiating (22) is a product of derivatives of $F$ of total degree $3-j$, times a rational function of $p/L$ bounded on $[0,\infty)$. Equations (15) and (21) give (24). Since (22) is a scalar function of $F$, the exact flatness (16) also persists for $F_L$. This avoids the internal derivatives introduced by a truncation depending separately on the full radius.

Combining (17) and (23) supplies the nonnegative center kinetic form used by a Graf commutator. The gradient inequality in (23) also gives the usual source pairing bound by a radius-three-halves source norm times the square root of that kinetic form. It does not manufacture the required source norm for a physical channel coefficient.

There is a degree-two version suitable for an unbounded first-order escape observable. Put $G=F^{2/3}=p^2$. Equation (21) gives

$$
\nabla^2G=\frac23F^{-1/3}\nabla^2F
-\frac29F^{-4/3}dF\otimes dF
\ge\frac13F^{-1/3}\nabla^2F
\ge cP_{a_-},\qquad
|\partial^jG|\le C_{N,j}R^{2-j}.
\tag{25}
$$

Thus $G$ is convex, has exactly the same internal flatness, and has $\Delta^2G=O_N(R^{-2})$. This supplies a geometric candidate for a positive commutator away from physical thresholds. Establishing a strict energy-localized estimate and the required higher commutator bounds for the actual BFSS operator is a separate task.

## Analytic scope

The construction resolves one finite-dimensional obstruction: incomparable partition projections cannot be treated as orthogonal or added as though their sum were the common-refinement projection. Equations (3) and (6) instead make the active geometry locally nested. For a physical induction, one must still establish the following facts on the actual common input:

* Each refinement transition has the same retained child dynamics and the correct normalized fast-band map, including its compressed charge and Berry connection.
* The complete differential boundary currents in the two descriptions agree up to an error controlled by known ordinary and weighted graph norms.
* A continuous child escape observable remains valid at the relevant internal threshold; a first eigenstate moment alone does not give such a resolvent or sojourn bound.
* The loss in the geometry, child estimates, and physical reconstruction is compatible with the desired rank and energy scale.

Here the coefficient smoothing width is $\eta=q_N^{N-2}/100$. Derivative constants from the smoothing can contain large inverse powers of this number. Thus even a complete fixed-rank current matching would leave the rank-dependent quantitative problem unresolved. The result is useful for organizing a higher-rank propagation proof, but is not itself a uniform massive-window exclusion theorem or an exact-atom construction.
