# Inverse-sum weighted matching obstruction

Date: 2026-10-12. Status: new self-contained derivation, pending independent review. All energies below omit a possible overall physical factor $1/2$. The companion [anisotropic weighted matching obstruction](anisotropic-weighted-matching-obstruction.md) records continuity to an open set of anisotropic rays.

For $Q=\operatorname{diag}(q_i)\ge0$ and a real skew matrix $L$ with positive skew singular values $\lambda_a$, set

$$
E_Q(L)=\sum_{i<j}\frac{L_{ij}^2}{q_i+q_j}.
$$

The comparison with assigned matchings is false even for these special inverse-sum weights, even with exactly four positive singular values, $n=9$, eight positive $q_i$, and $q_9=0$.

## Universal lower bound

Choose the polar skew matrix $J$ of $L$, with the same oriented planes and unit skew singular values on the support of $L$. Thus $\sum_{i<j}L_{ij}J_{ij}=\sum_a\lambda_a$ and $JJ^t\le I$. Weighted Cauchy--Schwarz gives

$$
\left(\sum_a\lambda_a\right)^2
\le E_Q(L)\sum_{i<j}(q_i+q_j)J_{ij}^2
=E_Q(L)\operatorname{tr}(QJJ^t)
\le E_Q(L)\operatorname{tr}Q.
$$

Consequently

$$
E_Q(L)\ge\frac{(\sum_a\lambda_a)^2}{\operatorname{tr}Q}.
$$

Equality holds if $L_{ij}=\omega(q_i+q_j)J_{ij}$ with $\omega>0$, and $Q$ vanishes on the kernel of $J$.

## Exact nine-dimensional example

Take

$$
q=(1,1,3,3,1,1,1,1,0),\qquad
\lambda=(8,4,3,3).
$$

The nonzero upper-triangular entries of $L$ are

$$
L_{12}=2,\quad L_{34}=6,\quad
L_{13}=2\sqrt5,\quad L_{24}=-2\sqrt5,\quad
L_{56}=L_{78}=3.
$$

On the first four coordinates, $\sum_{i<j}L_{ij}^2=80$ and $\operatorname{Pf}L=32$, so the positive skew singular values are $8,4$. The other two blocks give $3,3$.

Writing $\Omega_{ij}=L_{ij}/(q_i+q_j)$ gives

$$
\Omega_{12}=\Omega_{34}=1,\quad
\Omega_{13}=-\Omega_{24}=\frac{\sqrt5}{2},\quad
\Omega_{56}=\Omega_{78}=\frac32.
$$

Therefore $\Omega^2=-\frac94 I$ on coordinates $1,\ldots,8$, and $\Omega e_9=0$. The polar matrix is $J=\frac23\Omega$. In particular, the universal lower bound is attained:

$$
\min_{L\in\mathcal O_{(8,4,3,3)}} E_Q(L)
=\frac{18^2}{12}=27.
$$

For the assigned matching minimum, the unused vertex can always be chosen to be vertex $9$: replacing a used zero vertex by an unused positive vertex weakly decreases cost. Among the remaining eight vertices, two have value $3$ and six have value $1$. If the two value-$3$ vertices are paired together, the denominators are $(6,2,2,2)$, and the optimally assigned cost is

$$
\frac{64}{6}+\frac{16}{2}+\frac92+\frac92=\frac{83}{3}.
$$

If they belong to different edges, the denominators are $(4,4,2,2)$ and the best cost is

$$
\frac{64}{4}+\frac{16}{4}+\frac92+\frac92=29.
$$

Thus

$$
\boxed{\min_{L\in\mathcal O_{(8,4,3,3)}} E_Q(L)=27
<\min_{M,\sigma}\sum_{a=1}^4\frac{\lambda_a^2}{q_{i_a}+q_{j_a}}
=\frac{83}{3}.}
$$

The strict gap is $2/3$ (or $1/3$ if the energy includes the factor $1/2$). Multiplying all charges by any common positive scale preserves the strict proportional gap.

## Four-dimensional geometry

For a stationary point on the skew coadjoint orbit, $[L,\Omega]=0$. Since $L=Q\Omega+\Omega Q$, this becomes

$$
[Q,\Omega^2]=0.
$$

When the $q_i$ are distinct, $\Omega^2$ is diagonal. In dimension four, the full-rank possibilities are two coordinate two-planes, or one four-dimensional block $\Omega=\omega J$, $J^2=-I$. A self-dual orthogonal skew matrix has entries

$$
J_{12}=J_{34}=x,\quad
J_{13}=-J_{24}=y,\quad
J_{14}=J_{23}=z,\qquad x^2+y^2+z^2=1.
$$

Set $S=\sum_{i=1}^4q_i$, and $p_{ij|k\ell}=(q_i+q_j)(q_k+q_\ell)$. For $L=\omega(QJ+JQ)$,

$$
\lambda_1+\lambda_2=\omega S,\qquad
\lambda_1\lambda_2=\omega^2
\left(p_{12|34}x^2+p_{13|24}y^2+p_{14|23}z^2\right),
$$

and $E_Q(L)=\omega^2 S=(\lambda_1+\lambda_2)^2/S$. Thus the universal lower bound is attained whenever

$$
\frac{S^2\lambda_1\lambda_2}{(\lambda_1+\lambda_2)^2}
\in[\min p,\max p].
$$

For sorted $q_1\le q_2\le q_3\le q_4$, this is equivalent to

$$
\frac{q_1+q_2}{S}
\le\frac{\lambda_2}{\lambda_1+\lambda_2}
\le\frac{\min(q_1+q_4,q_2+q_3)}{S}.
$$

Every assigned matching obeys the same Cauchy lower bound, but equality requires its two pair sums to have exactly the ratio $\lambda_1:\lambda_2$. Consequently, in the interior of the above continuous interval the non-coordinate rotation generally beats every assigned matching.

## Exact four-dimensional minimum

Assume $0\le q_1\le q_2\le q_3\le q_4$ and every pair sum is positive. Put

$$
A=q_1+q_2,\qquad B=\min(q_1+q_4,q_2+q_3),\qquad
r=\frac{\lambda_2}{\lambda_1+\lambda_2},\qquad
\lambda_1\ge\lambda_2>0.
$$

Then the exact formula is

$$
\boxed{
\min_{\mathcal O_\lambda}E_Q=
\begin{cases}
\displaystyle\frac{\lambda_1^2}{S-A}+\frac{\lambda_2^2}{A},
&r<A/S,\\[4pt]
\displaystyle\frac{(\lambda_1+\lambda_2)^2}{S},
&A/S\le r\le B/S,\\[4pt]
\displaystyle\frac{\lambda_1^2}{S-B}+\frac{\lambda_2^2}{B},
&r>B/S.
\end{cases}}
$$

Here is the remaining proof for the outside cases. First take distinct $q_i$. A minimum exists by compactness of the orbit and obeys $[Q,\Omega^2]=0$. Thus $\Omega^2$ is diagonal. Since $\Omega$ commutes with its square, its entries connect only equal diagonal values of $\Omega^2$. A zero diagonal value of $-\Omega^2$ would make the corresponding row of $\Omega$ zero, hence the same row of $L$ zero, contradicting the full rank of $L$. Every nonzero frequency block has even dimension. Therefore there are exactly two possibilities: two coordinate two-planes, or a single four-dimensional block $\Omega^2=-\omega^2I$.

In the latter case choose $\omega>0$ and $J=\Omega/\omega$. Then

$$
-JL=\omega(Q-JQJ)>0,
$$

so $J$ is precisely the polar matrix of $L$, and the preceding feasibility interval is necessary as well as sufficient. This works in either orientation component of orthogonal skew matrices; the Pfaffian changes sign, while its magnitude and the energy formulas are unchanged. Outside that interval no four-dimensional stationary block exists, so a global minimum must be a coordinate matching.

The smaller complementary pair sums for the three matchings range from $A$ to $B$. Assigning $\lambda_1$ to the larger denominator is optimal. The cost at smaller pair sum $a$ is

$$
f(a)=\frac{\lambda_1^2}{S-a}+\frac{\lambda_2^2}{a},
$$

which decreases for $a<Sr$ and increases for $a>Sr$. Hence outside the interval the minimizing matching has $a=A$ on the left and $a=B$ on the right, proving the formula for distinct $q_i$.

Finally, approximate any repeated $q_i$ by ordered distinct values while preserving positive pair sums. The energy is jointly continuous in the $q_i$ and the orthogonal matrix parametrizing the compact orbit; its minimum therefore varies continuously. The displayed piecewise expression is also continuous, including at $r=A/S$ and $r=B/S$. Thus the formula extends to all the stated degeneracies. No assumption of unequal $\lambda_1,\lambda_2$ was needed.

## Nondegenerate example

For a nondegenerate example, choose

$$
q=(1,2,3,4),\qquad
\lambda=(13/2,7/2),\qquad
\omega=1,\quad x=\sqrt{5/12},\quad y=\sqrt{7/12},\quad z=0.
$$

Then $\operatorname{Pf}L=91/4$, $\sum_{i<j}L_{ij}^2=109/2$, and

$$
\min_{\mathcal O_\lambda}E_Q=10,
\qquad
\min_{M,\sigma}E_Q=\frac{485}{48}>10.
$$

The optimal matching here uses denominators $6,4$, assigned to $13/2,7/2$. Its gap is $5/48$.
