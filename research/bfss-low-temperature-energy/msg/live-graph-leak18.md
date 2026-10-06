# Slow graph commutator leakage

This note answers the bosonic algebra part of [the sparse graph task](live-graph-next-task18.md), in the normalization of [the full problem](../input/problem.md). Every identity below is for the actual Hermitian BFSS matrices at a fixed commuting background. The result is a pointwise identity and, where specified, an all-state multiplication-form inequality. It does not construct a moving frame, a gauge-compatible localization, or a thermal estimate. The new algebra was independently checked in [the companion review](live-graph-leak-check18.md).

## Definition

Fix diagonal traceless matrices $D_I=\operatorname{diag}(d_{1,I},\ldots,d_{N,I})$, with $d_i\in\mathbb R^9$, and $R>0$. The undirected slow graph has open neighborhood

$$
\mathcal N(i)=\{j\ne i:|d_i-d_j|\le R\}.
$$

Let $P_{\mathrm s}$ be the entrywise orthogonal projection onto its two oriented edge entries and all diagonal entries, and let $P_{\mathrm f}=1-P_{\mathrm s}$. Write

$$
X_I=D_I+S_I+F_I,\qquad S_I=P_{\mathrm s}(X_I-D_I),\qquad F_I=P_{\mathrm f}X_I.
$$

Thus $S_I$ and $F_I$ are Hermitian and traceless, every coordinate is retained, and $F_I$ has zero diagonal. Write $S_I=T_I+\operatorname{diag}(s_{1,I},\ldots,s_{N,I})$, where $T_I$ is the off-diagonal part. For matrix arrays and antisymmetric spatial arrays use

$$
\|F\|^2=\sum_I\|F_I\|_{\mathrm{HS}}^2,\qquad
\|K\|_{\wedge}^2=\sum_{I<J}\|K_{IJ}\|_{\mathrm{HS}}^2.
$$

Hilbert–Schmidt norms sum over all ordered color pairs. In particular, no extra factor of two should be inserted into the formulas below. The BFSS potential is

$$
V(X)=\frac N2\|[X,X]\|_{\wedge}^2.
$$

Set

$$
\begin{aligned}
b_{ik}^2&=\sum_I|T_{I,ik}|^2,&
a_i^2&=\sum_k b_{ik}^2,&
a_*&=\max_i a_i,\\
\mathcal C_{ij}&=\mathcal N(i)\cap\mathcal N(j),&
c_{ij}&=|\mathcal C_{ij}|,&
\Delta&=\max_i|\mathcal N(i)|,\\
\mu&=\max_{(i,j)\,\mathrm{fast}}c_{ij}.&&&
\end{aligned}
$$

An empty maximum is zero. In particular, $0\le\mu\le\Delta$ and $\sum_i a_i^2=\|T\|^2$.

## Slow leakage

**Claim 1.** The exact leakage is

$$
L_{IJ}:=P_{\mathrm f}[S_I,S_J]=P_{\mathrm f}[T_I,T_J],
$$

and, at a fast ordered pair,

$$
(L_{IJ})_{ij}=\sum_{k\in\mathcal C_{ij}}
\bigl(T_{I,ik}T_{J,kj}-T_{J,ik}T_{I,kj}\bigr).
$$

Indeed, commutators with diagonal matrices preserve off-diagonal support, and a product of two slow entries reaches a fast pair only through a common slow neighbor. This is the precise additional term produced by failure of Lie closure.

**Claim 2.** The following pointwise bounds hold:

$$
\boxed{
\|L\|_{\wedge}^2
\le\sum_{(i,j)\,\mathrm{fast}}c_{ij}
\sum_{k\in\mathcal C_{ij}}b_{ik}^2b_{kj}^2
\le\mu\sum_k a_k^4
\le\mu a_*^2\|T\|^2.
}
$$

To prove this, package the spatial entries into $t_{ik}=(T_{I,ik})_I\in\mathbb C^9$ and use the complex bilinear exterior product. Its Hermitian norm satisfies

$$
|u\wedge v|^2=|u|^2|v|^2-|\langle u,v\rangle|^2\le|u|^2|v|^2.
$$

Cauchy–Schwarz in the common-neighbor sum gives the first bound. For the second, enlarge the fast endpoint sum to all endpoints and use Hermiticity:

$$
\sum_{i,j,k}b_{ik}^2b_{kj}^2
=\sum_k\left(\sum_i b_{ik}^2\right)\left(\sum_j b_{kj}^2\right)
=\sum_k a_k^4.
$$

There is no explicit rank factor in these estimates. On the row-amplitude region $a_i\le A$ for every $i$,

$$
\|L\|_{\wedge}^2\le\mu N A^4,\qquad
\frac N2\|L\|_{\wedge}^2\le\frac{N^2}{2}\mu A^4.
$$

If instead every slow edge has $b_{ik}\le h$, then $a_i^2\le\Delta h^2$ and the last potential bound becomes $N^2\mu\Delta^2h^4/2$.

**Claim 3.** The leakage vanishes for all supported Hermitian spatial matrices precisely when the slow graph is a disjoint union of complete graphs. Equivalently, this is precisely the condition $\mu=0$.

If a connected component is not complete, a shortest path between a nonadjacent pair contains an induced length-two path $i-k-j$. Taking $T_1=E_{ik}+E_{ki}$ and $T_2=E_{kj}+E_{jk}$ gives $(L_{12})_{ij}=1$. Conversely, a union of cliques has no common slow neighbor at a fast pair, so Claim 1 gives $L=0$.

## Mixed commutator

Define

$$
B_{IJ}=[S_I,F_J]+[F_I,S_J].
$$

Separate $B=B^{\mathrm{diag}}+B^{\mathrm{off}}$ according to $S=\operatorname{diag}s+T$. Write $f_{ij}=(F_{I,ij})_I$, and let $W$ and $U$ be the real symmetric nonnegative matrices

$$
W_{ik}=b_{ik},\qquad U_{ij}=|f_{ij}|.
$$

Set $q_i^2=\sum_j U_{ij}^2$ and $\rho=\max_{(i,j)\,\mathrm{fast}}|s_i-s_j|$.

**Claim 4.** The diagonal term is supported on the fast graph and is exactly

$$
(B^{\mathrm{diag}})_{ij}=(s_i-s_j)\wedge f_{ij},\qquad
\|B^{\mathrm{diag}}\|_{\wedge}\le\rho\|F\|.
$$

The off-diagonal term obeys, at every ordered pair,

$$
|(B^{\mathrm{off}})_{ij}|_{\wedge}\le(WU+UW)_{ij}.
$$

Indeed, its exact spatial-array entry is $\sum_k(t_{ik}\wedge f_{kj}+f_{ik}\wedge t_{kj})$. Consequently,

$$
\boxed{
\|B^{\mathrm{off}}\|_{\wedge}
\le2\|W\|_{\mathrm{op}}\|F\|
\le2\sqrt\Delta\,a_*\|F\|,
\qquad
\|P_{\mathrm f}B\|_{\wedge}
\le(\rho+2\|W\|_{\mathrm{op}})\|F\|.
}
$$

The same off-diagonal bound holds after either support projection. The operator norm estimate uses $\|W\|_{\mathrm{op}}\le\max_i\sum_k b_{ik}\le\sqrt\Delta\,a_*$. The diagonal term has no slow output.

**Claim 5.** A local refinement is

$$
\boxed{
\|B^{\mathrm{off}}\|_{\wedge}^2
\le4\sum_k q_k^2\sum_i|\mathcal N(i)|b_{ik}^2
\le4\Delta\sum_k a_k^2q_k^2.
}
$$

For example,

$$
\|WU\|_{\mathrm{HS}}^2
\le\sum_{i,j}|\mathcal N(i)|\sum_k b_{ik}^2U_{kj}^2
=\sum_k q_k^2\sum_i|\mathcal N(i)|b_{ik}^2.
$$

The matrices $W,U$ are symmetric, so $UW=(WU)^T$ has the same Hilbert–Schmidt norm; applying $\|WU+UW\|_{\mathrm{HS}}\le2\|WU\|_{\mathrm{HS}}$ proves the assertion.

## Exact potential decomposition

For an antisymmetric spatial array put

$$
(dS)_{IJ}=[D_I,S_J]-[D_J,S_I],\qquad
(dF)_{IJ}=[D_I,F_J]-[D_J,F_I].
$$

**Claim 6.** The actual commutator splits exactly as

$$
\begin{aligned}
C_{\mathrm s}&=dS+P_{\mathrm s}[S,S]+P_{\mathrm s}B+P_{\mathrm s}[F,F],\\
C_{\mathrm f}&=dF+L+P_{\mathrm f}B+P_{\mathrm f}[F,F],\\
V(X)&=\frac N2\bigl(\|C_{\mathrm s}\|_{\wedge}^2+\|C_{\mathrm f}\|_{\wedge}^2\bigr).
\end{aligned}
$$

In particular, the slow–slow leakage is not the only cross-sector term: both projections of the mixed commutator and both projections of $[F,F]$ remain. The fast linear term is also exact:

$$
\|dF\|_{\wedge}^2
=\sum_{(i,j)\,\mathrm{fast}}
\left(|d_i-d_j|^2|f_{ij}|^2-|(d_i-d_j)\cdot f_{ij}|^2\right).
$$

Thus the threshold yields a gap for the spatially transverse component of each fast root in the displayed linear term. It does not give a gap for all of $F$, and this note does not discard or replace the longitudinal coordinate or its Gauss constraint. The actual diagonal contribution combines $dF+B^{\mathrm{diag}}$: its root difference is $d_i-d_j+s_i-s_j$, so an off-diagonal row cap alone does not preserve the original fast gap.

**Claim 7.** Let $C=[X,X]$, $C^{\mathrm{cut}}=C-L$, and $V^{\mathrm{cut}}=N\|C^{\mathrm{cut}}\|_{\wedge}^2/2$. For $0<\theta<1$,

$$
\boxed{
V(X)\ge(1-\theta)V^{\mathrm{cut}}(X)
-\frac N2(\theta^{-1}-1)\mu\sum_i a_i^4.
}
$$

Here the only removed term is $P_{\mathrm f}[S,S]$; $C^{\mathrm{cut}}$ retains every mixed and fast–fast term in Claim 6. The inequality follows from

$$
\|A+L\|^2-(1-\theta)\|A\|^2+(\theta^{-1}-1)\|L\|^2
=\|\sqrt\theta A+\theta^{-1/2}L\|^2\ge0.
$$

On $a_i\le A$ it yields the scalar error

$$
V(X)\ge(1-\theta)V^{\mathrm{cut}}(X)
-\frac{N^2}{2}(\theta^{-1}-1)\mu A^4.
$$

Multiplying this pointwise inequality by the norm square of a full fermion-valued wavefunction and integrating gives an all-state form inequality for any compactly supported smooth state whose support satisfies the row cap. The original kinetic term, full fermionic term, and positive scalar regulator may be added unchanged to both sides. No fermion representation, oscillator state, or root coordinate has been removed. The resulting comparison operator is not asserted to be supersymmetric or positive. The statement is a fixed-frame form inequality; it supplies no construction of a gauge-invariant row-cap localization or any moving-frame derivative estimate.

## Geometric sharpness

**Claim 8.** Bounded slow degree does not imply exact closure. Take $d_i=\delta(i-(N+1)/2)e_9$, with $\delta\le R<2\delta$. The slow graph is the path on $N$ vertices, with $\Delta=2$ and $\mu=1$ for $N\ge3$. Put an entry $t$ in the two symmetric positions of edge $(j,j+1)$ in $T_1$ for odd $j$, and in $T_2$ for even $j$. Then

$$
\|L\|_{\wedge}^2=2(N-2)t^4.
$$

Every nonzero leakage entry lies on a fast distance-two pair. The path is connected and can have arbitrarily large diameter while degree and common-neighbor multiplicity stay fixed. With $t$ fixed, leakage potential is of order $N^2$ in the BFSS normalization.

**Claim 9.** The common-neighbor dependence is necessary even for geometric graphs and bounded row amplitudes. Let $N=3m$, partition the colors into $A,C,B$ of size $m$, and place their centers at $-a e_9,0,+a e_9$, respectively, with $a\le R<2a$. The fast pairs are exactly those between $A$ and $B$, and

$$
\mu=m,\qquad \Delta=3m-1.
$$

Let $T_1$ have entry $t/\sqrt m$ on all $A$–$C$ pairs and their reverses, and let $T_2$ have the same entry on all $C$–$B$ pairs and their reverses. All other entries and spatial matrices vanish. Then

$$
a_i^2=\begin{cases}t^2&i\in A\cup B,\\2t^2&i\in C,\end{cases}
\qquad
\|T\|^2=4mt^2,\qquad
\|L\|_{\wedge}^2=2m^2t^4.
$$

Indeed, every $A$–$B$ entry of $[T_1,T_2]$ equals $t^2$, with the negative transpose on $B$–$A$. The first common-neighbor bound in Claim 2 is an equality in this example. Moreover,

$$
\frac{\|L\|_{\wedge}^2}{a_*^2\|T\|^2}=\frac m4.
$$

Thus an estimate of this form cannot drop the growing graph factor. Coincident centers are allowed in the task, but are unnecessary: choosing $a=3R/4$ and perturbing every center by less than $R/8$ preserves this graph; subtracting the mean preserves all distances and restores traceless $D$.

**Claim 10.** The mixed factor $2$ in Claim 4, and factor $4$ in Claim 5, are sharp even when $\Delta=1$. In the ordered color basis $(1,2,3,4)$, take the slow pairs $(1,2)$ and $(3,4)$, realized by two sufficiently separated clusters of two centers. With the usual real Pauli matrices $\sigma_x$ and $\sigma_z$, set

$$
T_1=t(\sigma_z\otimes\sigma_x),\qquad
F_2=f(\sigma_x\otimes I_2),
$$

and set every other spatial component to zero. These two Hermitian traceless matrices anticommute, and their commutator has only fast entries. Hence

$$
\|B\|_{\wedge}=4|tf|,
\qquad \|W\|_{\mathrm{op}}=|t|,
\qquad \|F\|=2|f|,
$$

so equality holds in $\|B\|_{\wedge}\le2\|W\|_{\mathrm{op}}\|F\|$. Also $a_i^2=t^2$ and $q_i^2=f^2$ for every color, giving equality in Claim 5.

## Consequence

The fixed-frame quartic algebra admits a sparse-graph replacement for a rank factor: slow–slow leakage is controlled by common-neighbor multiplicity and local row amplitudes, while mixed leakage is controlled by the weighted adjacency norm or by degree and local row amplitudes. Both dependences have actual matrix sharpness examples. A scalar error of order $N^2\mu A^4$ follows on a fixed row-amplitude region. Without amplitude control the leakage is unbounded even on a fixed three-vertex path, by scaling $T\mapsto tT$; sparse graph data alone cannot bound this quartic error by a finite scalar. The remaining physical step is a complete supercharge comparison and gauge-compatible localization with its derivative cost, not another estimate of the commutator polynomial.

The independent review is analytic. An auxiliary standard-library Python calculation run through `uv run python` also checked the explicit matrix formulas for paths with $3\le N\le17$, three-cluster examples with $1\le m\le7$, and the four-color mixed example; all 23 checks passed.
