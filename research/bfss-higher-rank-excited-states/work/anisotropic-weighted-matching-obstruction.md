# Anisotropic weighted matching obstruction

Date: 2026-10-12. Status: new exact finite-dimensional derivation, pending independent review. The unit `ENTRY.md` was read in full; no unchanged proof was reviewed. This note supplies a classical obstruction to extending the rectangular matching argument by assigning four unequal squared highest-weight coordinates to matching edges. Its quantum transfer is recorded in [anisotropic angular quantization](anisotropic-angular-quantization.md).

## Definition

For a nonnegative diagonal matrix $Q=\operatorname{diag}(q_1,\ldots,q_9)$ with $q_i+q_j>0$ for all $i\ne j$, define

$$
\mathcal E_Q(L)=\sum_{i<j}\frac{L_{ij}^2}{q_i+q_j},
\qquad L\in\mathfrak{so}(9).
$$

Let $\mathcal O_\Lambda$ be the real skew coadjoint orbit with positive skew singular values $\Lambda_1\ge\Lambda_2\ge\Lambda_3\ge\Lambda_4>0$. Let $\mathcal P_\Lambda$ be the convex hull of edge arrays formed by placing $\Lambda_1^2,\ldots,\Lambda_4^2$, in any order, on the four edges of a matching of the nine vertices, with all other entries zero. Write

$$
\mathcal M_Q(\Lambda)=\min_{c\in\mathcal P_\Lambda}
\sum_{i<j}\frac{c_{ij}}{q_i+q_j}.
$$

The intended extension would require, at least at leading order, that the entrywise-square array of every $L\in\mathcal O_\Lambda$ belong to $\mathcal P_\Lambda$, or the weaker assertion that $\min_{L\in\mathcal O_\Lambda}\mathcal E_Q(L)=\mathcal M_Q(\Lambda)$ for these inverse-inertia coefficients. Both assertions fail.

## Exact rank-eight obstruction

Take

$$
Q=\operatorname{diag}(1,1,3,3,1,1,1,1,0),
\qquad
\Lambda=(8,4,3,3).
\tag{1}
$$

Thus this example has exactly the physical full-rank pattern $q_1,\ldots,q_8>0$, $q_9=0$. Define the real skew matrix $L$ by the following nonzero upper-triangular entries:

$$
L_{12}=2,\qquad L_{34}=6,\qquad
L_{13}=2\sqrt5,\qquad L_{24}=-2\sqrt5,
\qquad L_{56}=L_{78}=3.
\tag{2}
$$

The first four-dimensional block has

$$
\sum_{1\le i<j\le4}L_{ij}^2=4+36+20+20=80,
\qquad
\operatorname{Pf}(L_{[1,4]})=2\cdot6-(2\sqrt5)(-2\sqrt5)=32.
$$

Its two squared singular values therefore have sum $80$ and product $32^2$, hence are $64$ and $16$. Together with the two remaining blocks, this proves $L\in\mathcal O_{(8,4,3,3)}$.

Its inverse-inertia energy is

$$
\mathcal E_Q(L)
=\frac4{2}+\frac{36}{6}+\frac{20}{4}+\frac{20}{4}
+\frac9{2}+\frac9{2}=27.
\tag{3}
$$

The exact weighted matching minimum is

$$
\boxed{\mathcal M_Q(8,4,3,3)=\frac{83}{3}>27.}
\tag{4}
$$

To prove (4), a minimizing matching may leave vertex nine unmatched. If it instead uses that zero-$q$ vertex, replace that endpoint by the unmatched positive-$q$ vertex, strictly increasing that denominator and reducing cost. The eight used vertices therefore have $q$-values $3,3,1,1,1,1,1,1$. There are only two denominator multisets:

* If the two vertices with $q=3$ are paired, the denominator multiset is $(6,2,2,2)$. Rearrangement places the largest squared charge $64$ on denominator $6$, giving $64/6+(16+9+9)/2=83/3$.
* If those two vertices are paired separately, the denominator multiset is $(4,4,2,2)$. Rearrangement gives $(64+16)/4+(9+9)/2=29$.

The first case is smaller and is attained. The strict gap is $83/3-27=2/3$. In particular, the linear functional with weights $w_{ij}=(q_i+q_j)^{-1}$ strictly separates the square array of (2) from $\mathcal P_\Lambda$.

## Exact classical minimum

The value $27$ in (3) is the global coadjoint minimum, not merely a competing trial value. For any real skew $L$ with positive skew singular values $\lambda_1,\ldots,\lambda_r$, let $J$ be its skew polar factor. With the convention $L=JS$ and $S=(-L^2)^{1/2}\ge0$, $J$ is skew and orthogonal on the range of $L$, and is zero on its kernel. Then

$$
\sum_{a=1}^r\lambda_a
=\frac12\operatorname{tr}(J^tL)
=\sum_{i<j}J_{ij}L_{ij}.
$$

Cauchy--Schwarz gives

$$
\begin{aligned}
\left(\sum_a\lambda_a\right)^2
&\le \mathcal E_Q(L)
\sum_{i<j}(q_i+q_j)J_{ij}^2\\
&=\mathcal E_Q(L)\sum_iq_i\sum_{j\ne i}J_{ij}^2
\le\mathcal E_Q(L)\operatorname{tr}Q.
\end{aligned}
\tag{5}
$$

The last inequality follows from $JJ^t$ being an orthogonal projection. Consequently,

$$
\boxed{\mathcal E_Q(L)\ge
\frac{(\sum_a\lambda_a)^2}{\operatorname{tr}Q}.}
\tag{6}
$$

For (1), the lower bound is $18^2/12=27$, and (2) attains it. Thus

$$
\boxed{
\min_{L\in\mathcal O_{(8,4,3,3)}}\mathcal E_Q(L)=27
<\mathcal M_Q(8,4,3,3)=\frac{83}{3}.
}
\tag{7}
$$

The equality mechanism is visible directly. Define $\Omega_{ij}=L_{ij}/(q_i+q_j)$. On the first eight coordinates,

$$
\Omega^2=-\frac94I_8,
\qquad \Omega e_9=0.
$$

Thus $\Omega=(3/2)J$ for an orthogonal complex structure on the positive-$q$ space, and $L=Q\Omega+\Omega Q$. The complex structure mixes two coordinate planes, while the matching ansatz restricts to coordinate-plane complex structures. The compatible skew singular values change under that mixing.

## Simple support obstruction

Even without restricting the separating linear functional to inverse-inertia weights, the matching-hull claim fails in four dimensions with very sparse data. Set

$$
A_{12}=1,\quad A_{13}=A_{24}=\sqrt2,
\quad A_{14}=A_{23}=A_{34}=0.
$$

Then $\sum_{i<j}A_{ij}^2=5$ and $|\operatorname{Pf}A|=2$, so its skew singular values are $2,1$. In a nonnegative convex combination of matching arrays, an edge whose target value is zero must be absent from every matching used with positive coefficient. The only perfect matching supported on $\{12,13,24\}$ is $\{13,24\}$; therefore such a combination must vanish on edge $12$, contradicting $A_{12}^2=1$. Adding two disjoint nonzero skew blocks and an isolated ninth vertex gives the same support obstruction at rank eight.

For completeness, a second integral rank-eight inverse-inertia example uses $\Lambda=(20,10,1,1)$ and $q=(10,9,2,1,1,1,1,1,0)$, with $L_{12}=10$, $L_{13}=L_{24}=10\sqrt2$, $L_{56}=L_{78}=1$. Its energy is $2447/57$, whereas every weighted matching costs at least $130/3$ after retaining only its two largest assigned charges. To see this latter bound, a two-edge minimizer can always move its four endpoints to the four largest $q$-values, and the three pairings there have minimum $400/12+100/10=130/3$. The resulting certified gap is $23/57$. The example (1)--(7) is stronger because it identifies the exact classical minimum and has more comparable angular coordinates.

## Near-rectangular obstruction

The failure is not confined to strongly anisotropic weights. Choose

$$
0<\epsilon<\delta<1,\qquad \epsilon\ne\delta/2,
$$

and set

$$
\begin{aligned}
q&=(1-\delta,1-\delta,1+\delta,1+\delta,1,1,1,1,0),\\
\Lambda&=(1+\epsilon,1,1,1-\epsilon).
\end{aligned}
\tag{8}
$$

Define the skew matrix $J$ by

$$
J_{12}=J_{34}=\frac\epsilon\delta,
\qquad J_{13}=-J_{24}=\sqrt{1-\frac{\epsilon^2}{\delta^2}},
\qquad J_{56}=J_{78}=1,
$$

with every other upper-triangular entry zero. Then $J^2=-I$ on the first eight coordinates and $Je_9=0$. Put $L=(QJ+JQ)/2$. Its first four-dimensional block has Pfaffian $1-\epsilon^2$ and sum of entry squares $2+2\epsilon^2$, so its singular values are $1+\epsilon$ and $1-\epsilon$. The remaining two singular values are $1,1$, proving $L\in\mathcal O_\Lambda$.

Its energy is

$$
\mathcal E_Q(L)
=\frac14\sum_{i<j}(q_i+q_j)J_{ij}^2
=\frac14\operatorname{tr}Q=2.
$$

The universal lower bound (6) gives the same value, since $\sum_a\Lambda_a=4$ and $\operatorname{tr}Q=8$. Thus the exact coadjoint minimum is $2$ throughout this family.

A minimizing matching again leaves the zero-$q$ vertex unused. Its four denominators sum to $8$, and Cauchy--Schwarz bounds its energy below by $4^2/8=2$. Equality requires the four denominators, with their assigned order, to be $2\Lambda_a$. However, every pair sum of positive-$q$ vertices belongs to

$$
\{2,\ 2-\delta,\ 2+\delta,\ 2-2\delta,\ 2+2\delta\}.
$$

Under the assumptions $0<\epsilon<\delta$ and $\epsilon\ne\delta/2$, neither $2-2\epsilon$ nor $2+2\epsilon$ belongs to this set. Equality is therefore impossible, and the finite matching minimum is strictly greater than $2$.

For example, taking $\delta=3\epsilon$ and $0<\epsilon<1/3$ gives strict failure arbitrarily close to the rectangle $(1,1,1,1)$. This does not contradict the existing rectangular representation estimate for bounded highest-weight shifts: here $\epsilon$ is fixed before the large-spin scale is taken, so the differences between coordinates of $k\Lambda$ have order $k$.

## Persistence

For fixed positive $q_1,\ldots,q_8$ and $q_9=0$, both minima in (7) are continuous functions of $\Lambda$. The matching minimum is a finite minimum of quadratic functions. The coadjoint minimum is the minimum, over the compact orthogonal group, of the continuous function

$$
(O,\Lambda,Q)\longmapsto
\mathcal E_Q\bigl(O\operatorname{diag}(\Lambda_1J_2,\ldots,\Lambda_4J_2,0)O^t\bigr).
$$

They are also jointly continuous in the positive $q_1,\ldots,q_8$ on the stratum $q_9=0$. The strict gap $2/3$ therefore persists in a neighborhood of (1). Although (1) has $\Lambda_3=\Lambda_4$, this neighborhood intersects the strict dominant chamber $\Lambda_1>\Lambda_2>\Lambda_3>\Lambda_4>0$ in an open set. Homogeneity under $\Lambda\mapsto t\Lambda$ gives an open family of anisotropic rays with a gap proportional to $t^2$.

The proposed weighted matching reduction consequently fails robustly at leading order. This does not rule out a different angular inequality using the actual coadjoint minimum, a matrix-valued symbol argument, or a strictly weaker comparison.

## Four-dimensional mechanism

The associated derivation [weighted-matching-so4-geometry.md](weighted-matching-so4-geometry.md) gives the four-dimensional feasibility interval and its stationary-point explanation. The universal bound (6), the explicit rank-eight example, the exact matching computation, and continuity above are self-contained and do not require the stationary-point classification.
