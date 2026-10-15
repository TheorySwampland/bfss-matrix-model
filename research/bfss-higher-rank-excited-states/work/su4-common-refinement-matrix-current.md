# SU(4) common refinement matrix current

Date: 2026-10-16. Batch: 051. Status: exact local algebra on a common retained coefficient space, together with a summable estimate for the actual mismatch. This does not identify different physical coarse complementary spaces. The [ENTRY](../ENTRY.md) was read in full. The deductions await independent review.

## Common retained space

Work on a padded comparable-scale refinement collar with free center coordinate $z\in\mathbb R^d$ and $|z|\asymp R\ge1$. All retained row coefficients in this calculation belong to the same full physical child space,

$$
\mathcal H=L^2(\mathbb R^d;\mathcal H_c),\qquad
K=H_c-\tfrac12\Delta_z=S^2,\qquad
S=S_c-i\sum_k c_k\partial_k.
\tag{1}
$$

The child Hamiltonian is nonnegative; the free Clifford matrices have the normalization making (1) hold. The entire child spectrum and every physical Clifford factor are retained. A common bundle connection can replace the ordinary derivative in (1), provided it is the same for every row below.

Let $\theta=(\theta_1,\ldots,\theta_m)$ be a real smooth squared partition on the collar, with

$$
\sum_a\theta_a^2=1,\qquad
|\partial^\nu\theta_a|\le C_\nu R^{-|\nu|}.
\tag{2}
$$

The coefficients $f_a$ are defined on padded neighborhoods of the supports of the corresponding weights. Comparisons of $f_a$ and $f_b$ below are required only where a displayed derivative or product of partition functions uses both coefficients. Extending these coefficients beyond their padded chart is unnecessary.

The actual extraction and complementary reconstruction on a refinement collar provide the relevant inputs in the form

$$
\|(S-q)f_a\|\le CR^{-5/2}n_R,\qquad
\|f_a-f_b\|_{\mathcal V_K}\le CR^{-3/2}n_R,
\qquad \mathcal V_K=\operatorname{Dom}K^{1/2}.
\tag{3}
$$

Here all leading cutoff terms being glued must have been expressed through the same physical cutoff and common slow symbol. An unrelated cutoff source cannot simply be included in the small first bound. The [refinement neck comparison](su4-refinement-neck-current.md) gives the actual-state comparison mechanism; the [hybrid row](su4-hybrid-threshold-row.md) supplies its corrected extension on the radial side. This note establishes the algebra that applies once (3) is available on a chosen common refinement collar.

## Parallel partition frame

Introduce the enlarged coefficient space $\widehat{\mathcal H}=\mathbb C^m\otimes\mathcal H$ and the isometry and projection

$$
(I f)_a=\theta_a f,\qquad P=II^*=\theta\theta^T\otimes1.
\tag{4}
$$

The following skew-adjoint connection acts only in the row index:

$$
\Gamma_k=[P,\partial_kP]
=\theta(\partial_k\theta)^T-(\partial_k\theta)\theta^T,
\qquad \nabla_k^\Gamma=\partial_k+\Gamma_k.
\tag{5}
$$

Since $\theta^T\partial_k\theta=0$, one has exactly

$$
\Gamma_k\theta=-\partial_k\theta,\qquad
\nabla_k^\Gamma I=I\partial_k,\qquad
\partial_kP+[\Gamma_k,P]=0.
\tag{6}
$$

In particular, $|\Gamma|\le CR^{-1}$ and its differentiated coefficients obey the corresponding annular bounds. Its curvature need not vanish on $1-P$, but it annihilates $P$.

Define the covariant common charge by

$$
S_\Gamma=S_c-i\sum_kc_k\nabla_k^\Gamma.
\tag{7}
$$

Let $A$ be any symmetric first-order common current. Covariantize its free derivatives using the same $\nabla^\Gamma$, and denote the resulting operator by $A_\Gamma$. Its coefficients act on the common physical coefficient space and commute with the row-index matrices. An internal child current is allowed. There is no requirement that the free vector field be radial, be a gradient, or annihilate the partition functions. On the common compactly supported core,

$$
S_\Gamma I=IS,\qquad A_\Gamma I=IA,\qquad
[S_\Gamma,P]=[A_\Gamma,P]=0.
\tag{8}
$$

Consequently, with $K_\Gamma=S_\Gamma^2$,

$$
\boxed{I^*i[K_\Gamma,A_\Gamma]I=i[K,A].}
\tag{9}
$$

This identity includes the full child current and all lower-order terms. It is an exact compression identity, not a bound obtained by taking norms of individual cutoff sources.

## Actual source cancellation

Set

$$
F_a=\theta_a f_a,\qquad
\bar f=I^*F=\sum_a\theta_a^2f_a,\qquad
e=(1-P)F,
\quad e_a=\theta_a(f_a-\bar f).
\tag{10}
$$

Writing $b_a=(S-q)f_a$, direct expansion of (7) gives

$$
\begin{aligned}
((S_\Gamma-q)F)_a
={}&\theta_a b_a\\
&-i\sum_kc_k\left[
(\partial_k\theta_a)(f_a-\bar f)
+\theta_a\sum_b\theta_b(\partial_k\theta_b)(f_b-\bar f)
\right].
\end{aligned}
\tag{11}
$$

Every term outside the bulk source contains a difference of matching coefficients. No inverse partition function occurs. Thus (2)--(3) imply

$$
\boxed{
\|(S_\Gamma-q)F\|\le CR^{-5/2}n_R,\qquad
\|e\|_{\mathcal V_{K_\Gamma}}\le CR^{-3/2}n_R.
}
\tag{12}
$$

For the graph estimate, $H_c\ge0$ controls the free derivatives by the complete common graph norm. Differentiating (10) adds only $O(R^{-1})$ times the same coefficient differences. The bounded connection term has the same property.

The compressed equation is particularly simple:

$$
(S-q)\bar f
=\sum_a\theta_a^2 b_a
-2i\sum_{a,k}c_k\theta_a(\partial_k\theta_a)(f_a-\bar f).
\tag{13}
$$

Hence the compressed coefficient itself has an $O(R^{-5/2})n_R$ charge source on the collar. If all the retained coefficients agree, the partition terms in (11) and (13) vanish identically. In contrast, the uncorrected direct-sum equation for $(\theta_a f_a)_a$ has separate $O(R^{-1})$ terms even when all $f_a$ agree.

## Signed IMS term

The ordinary scalar localization formula shows precisely which current term the connection removes. Write

$$
A=-i\left(v\cdot\nabla+\tfrac12\operatorname{div}v\right)+A_c,
\qquad [A_c,\theta_a]=0,
\tag{14}
$$

where $v$ is any real common free vector field. For $B=i[K,A]$, the general double-commutator identity is

$$
\sum_a\theta_aB\theta_a
=B+\tfrac12\sum_a[\theta_a,[B,\theta_a]].
\tag{15}
$$

Only the free second-order principal part of $B$ contributes to the double commutator. Since that part is $p^T(\operatorname{sym}Dv)p$, equation (15) becomes

$$
\boxed{
\sum_a\theta_a i[K,A]\theta_a
=i[K,A]
+\sum_a(\nabla\theta_a)^T(\operatorname{sym}Dv)\nabla\theta_a.
}
\tag{16}
$$

The last multiplier has its displayed sign; it is not an unsigned estimate. When the current is weighted cubically, $|Dv|=O(R^3)$ and this multiplier can be $O(R)$. Bounding it as an arbitrary source would therefore require the moment being sought. Equation (9) removes it exactly on the compatible range $P$. The cancellation does not rely on $v\cdot\nabla\theta_a=0$.

## Quadratic mismatch cost

Let $\mathfrak B_\Gamma$ be the quadratic form of $i[K_\Gamma,A_\Gamma]$. Since both operators in the commutator preserve $P$, equation (8) gives the exact decomposition

$$
\mathfrak B_\Gamma[F]
=\mathfrak B[\bar f]+\mathfrak B_\Gamma[e].
\tag{17}
$$

There is no term linear in the mismatch $e$. Suppose the chosen common current satisfies the local graph estimate

$$
|\mathfrak B_\Gamma[u]|\le CR^3\|u\|_{\mathcal V_{K_\Gamma}}^2.
\tag{18}
$$

For a free first-order vector current with $|\partial^jv|\le CR^{4-j}$ through the necessary finite order, (18) follows from the usual commutator form and the bounds $\Gamma=O(R^{-1})$, $d\Gamma=O(R^{-2})$. Its connection-curvature terms have smaller annular size. If the current includes an internal child generator, its analogous full child graph bound is an additional input and is not inferred from the free calculation.

Combining (12), (17), and (18) proves

$$
\boxed{|\mathfrak B_\Gamma[F]-\mathfrak B[\bar f]|\le Cn_R^2.}
\tag{19}
$$

Thus the retained-row mismatch has a summable cubic-current cost whenever $\sum_Rn_R^2<\infty$. A comparison made before preserving $P$ would instead produce an unnecessary linear error of order $R^3\|\bar f\|_{\mathcal V_K}\|e\|_{\mathcal V_K}$.

## Physical scope

Equations (9), (11), (16), and (19) are local statements after the coefficients have been transported to one common retained space. They can be used on a $3+1\leftrightarrow2+1+1$ collar with the complete SU(2) child, or on a regular four-singleton collar. A $2+2$ collar can use the same calculation after its common retained coefficient has been identified. Coherent unitary Jacobi, Clifford, or common bundle identifications can be applied before the calculation without changing it.

The uncorrected physical injection $T$ is an isometry into a coarse space, whereas the [corrected local lift](su4-local-coarse-charge-lift.md) has the form $T_q=T+Z$ with $T^*Z=0$. This does not make $T_q$ unitary: $T_q^*T_q=1+Z^*Z$ wherever that expression is defined. No normalization of this operator on the entire child graph is used here.

In particular, the projection $P$ in (4) concerns the finite row index after common retained extraction. It is not the physical coarse fast-vacuum projection. The exact commutation in (8) cannot be transferred to that physical projection without the corresponding complementary-block calculation. Nor does this note construct a global bundle with fixed projection rank across a change of refinement, or prove positivity of a global common current. It supplies the exact retained matrix cancellation and the quadratic mismatch estimate needed once the geometric identification, complementary projection switch, and common current are available.
