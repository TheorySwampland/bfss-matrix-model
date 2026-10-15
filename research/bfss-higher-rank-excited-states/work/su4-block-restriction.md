# SU(4) block restriction

Date: 2026-10-16. Batch: 045. Status: the separated-block restriction and normal-jet test for the already fixed SU(4) map, including its slow blends and partial gauge alignments. The unit [ENTRY](../ENTRY.md) was read in full. No map or cutoff in the [rank-four construction](su4-cluster-compatible-deformation.md) is changed. The deduction awaits independent review.

## Test property

Fix $g>0$. For each proper partition $\mathcal R$ of four, write

$$
b=C+\bigoplus_{a\in\mathcal R}B_a,\qquad
C_i=\bigoplus_a c_{a,i}I_{n_a},\qquad
\sum_an_ac_a=0,\qquad \rho=|b|.
$$

There are positive constants $\epsilon_4(g)$, $\nu_4(g)$, $K_4(g)$ and $R_4(g)$ such that the following holds whenever the configuration set is nonempty:

$$
\min_{a\ne d}|c_a-c_d|\ge g\rho,\qquad
\left(\sum_a|B_a|^2\right)^{1/2}\le\epsilon_4(g)\rho,\qquad
V_4(b)\le\nu_4(g)\rho^2,\qquad \rho\ge R_4(g).
\tag{1}
$$

The children are complete matrix tuples, with no singlet or commuting condition. On this base, the **same** globally constructed map satisfies

$$
\boxed{\displaystyle
\Phi_s^{(4)}(b)=
b_s:=e^sC+\bigoplus_a\Phi_s^{(n_a)}(B_a).
}
\tag{2}
$$

The rank-one child is trivial. Identity (2) holds on an open larger base neighborhood, so its full tangent derivative is exactly $D_bb_s$, including all child cutoff transitions.

Let $N_b$ be the true external normal, $L_bw=(i[w,b_i])_i$ on the off-$\mathcal R$ color algebra, and $\Pi_b$ its orthogonal normal projector. Let $T_b:N_C\to N_b$ be the scalar-normal polar isometry and put $W_s=T_{b_s}T_b^*$, $\mu=e^{-s/2}$. The first normal jet has the decomposition

$$
D\Phi_s^{(4)}(b)Z
=\mu W_sZ+L_{b_s}A_s(b)Z+E_s(b)Z,
\qquad Z\in N_b,\quad E_s(b)Z\in N_{b_s},
\tag{3}
$$

where $\|A_s\|\le C_g|s|/\rho$ and, for every fixed finite $j$,

$$
\|D_B^j E_s\|\le C_{g,j}|s|/\rho.
\tag{4}
$$

For the regular partition $1+1+1+1$, $E_s=0$ exactly. In the other partitions this defect can be nonzero because a surviving child correction is bounded but nonhomogeneous.

On the full fixed-width tube $X=b+Y$, $Y\in N_b$, $|Y|<K_4(g)$, an analytic fine gauge alignment of the actual $\Phi_s^{(4)}$ gives

$$
\begin{aligned}
|\widetilde\Phi_s^{(4)}-F_{\mathcal R,s}|
&\le C_g|s|(|Y|+|Y|^2)/\rho,\\
\|D\widetilde\Phi_s^{(4)}-DF_{\mathcal R,s}\|
&\le C_g|s|(1+|Y|)/\rho,\\
\|D^m\widetilde\Phi_s^{(4)}-D^mF_{\mathcal R,s}\|
&\le C_{g,m}|s|/\rho,\qquad 2\le m<\infty,
\end{aligned}
\tag{5}
$$

where $F_{\mathcal R,s}(b+Y)=b_s+\mu W_sY$. The derivatives use the ambient metric, and constants may depend on $m$. This comparison does not redefine the global map. On the regular partition the value and first-derivative numerators improve to $|Y|^2$ and $|Y|$.

These are test constants chosen **after** the original finite cover, map cutoffs and alignment cutoffs have been frozen. They need not equal the widths used to construct that map. The assertion is for every fixed $g$, not just the selected $2+1+1$ gluing collar of Batch 043.

## Frozen support margin and exact flag grouping

Retain the finitely many enlarged relative chart domains and their strict interior support margins from [SU(4) cluster cover](su4-cluster-cover.md#normalized-hierarchy). Include the support of every gauge-alignment activation cutoff; the original construction places each such support inside its relevant refined chart. Their homogeneous support-to-boundary margins have a positive minimum $\tau$.

The enlarged relative domains retain the external orbit Gram lower bound proved in the original construction. This already excludes splitting a repeated joint eigenspace; no additional numerical narrowing of a frozen support is needed.

If a chart is active at $b=C+B$ and $|B|/\rho$ is sufficiently smaller than $\tau$, its intrinsic flag remains defined along the entire segment $C+tB$, $0\le t\le1$. This statement uses its relative chart domain, not a fixed-fast-width domain.

At the commuting endpoint $C$, the chart has zero external fast coordinate: external coercivity and $V_4(C)=0$ force this. Its flag groups joint eigenspaces. If a repeated fine eigenspace were split between two chart blocks, a nonzero Hermitian color matrix $w$ linking the two pieces would be off block for that chart and would commute with every $C_i$. This contradicts its external Gram bound:

$$
0=\|L_Cw\|^2
=\langle w,S_Cw\rangle
\ge c_{\mathcal P}|C|^2\|w\|^2>0.
\tag{6}
$$

Thus the chart partition coarsens $\mathcal R$ at $C$. Equivalently, the narrow scalar-gap estimate says that a shared eigenvalue cannot lie within the small child widths of two externally separated centers.

This grouping remains **exact** at noncommuting $C+tB$. The center torus of the fine partition fixes every point of that segment. Equivariance of the intrinsic chart projectors makes them commute with that torus, so they are block diagonal in the fine blocks. The rank of each projector on each fine block is an integer varying continuously with $t$. It starts at either zero or the entire fine-block rank, and must keep that value. Local labels can be continued along the interval; permitted equal-block permutations do not change the conclusion.

Consequently every active chart at $b$ groups the original fine blocks, and its external fast coordinate is exactly zero. This proves the needed noncommuting flag identification for the actual frozen supports, without intersecting arbitrary projector families or changing the map.

## Choice of test constants

The construction gives positive constants $\kappa_*$, $r_*$ and $\nu_*$ with the following meanings. The number $\kappa_*$ is below all relevant inner fast widths and inner normal alignment widths at ranks two through four. The number $r_*$ exceeds their compact radial transition radii. The number $\nu_*$ is below their noncompact coercive support thresholds in $V_m/r_m^2$. Rank-two coercivity follows from its exact quartic identity; the rank-three and rank-four thresholds are the fixed coercive-region bounds. Only intermediate nodes, not terminal leaf maps, will be tested against these constants.

There is also a fixed $\alpha_3>0$ such that the actual SU(3) map, away from its coercive and compact pieces, is its exact binary prescription when the residual SU(2) child has relative size below $\alpha_3$ and the external fast coordinate is within its inner width. The regular and regular-alignment supports are separated from the compact normalized binary stratum, so this positive inner margin exists for the already fixed rank-three map.

Put $a_g=\min(g,1)/8$. Any intermediate group containing at least two distinct fine blocks has radius at least $2a_g\rho$. This follows from the weighted variance identity

$$
\sum_{a\in G}n_a|c_a-\bar c_G|^2
=\frac1{n_G}\sum_{a<d\in G}n_an_d|c_a-c_d|^2.
\tag{7}
$$

Adding the orthogonal internal child tuples can only increase that radius. The weaker lower bound $a_g\rho$ persists throughout a sufficiently small fixed fast tube at sufficiently large radius.

Choose $\epsilon_4(g)>0$ so that

$$
\epsilon_4(g)
< c\,\min\{\tau,g,\alpha_3a_g\},
\tag{8}
$$

where the fixed $c>0$ accommodates the finite trace-normalization and chart comparison constants. The choice has a strict margin. It ensures both the frozen-support argument above and the exact rank-three binary branch whenever a $3+1$ chart contains a refined $2+1$ child.

Let $L_g,M_g\ge1$ bound all finite chart comparisons and combined potential comparisons needed on the larger compact normalized fine-gap sets with gap at least $g/2$. Choose $\nu_4(g),K_4(g)>0$ with

$$
K_4(g)<\frac{\kappa_*}{16L_g},\qquad
M_g\bigl(\nu_4(g)+K_4(g)^2\bigr)
<\frac{a_g^2\nu_*}{64}.
\tag{9}
$$

Finally choose $R_4(g)$ large enough that all intermediate radii exceed $4r_*$, the additive $M_gK_4(g)^4/\rho^2$ is below $a_g^2\nu_*/64$, and the $O_g(K_4(g)^2/\rho)$ child/base shifts lie within the strict margins in (8). These are finitely many explicit inequalities involving already frozen constants; they give positive test parameters for every fixed $g$.

For $|Y|<K_4(g)$ the quartic expansion gives

$$
V_4(b+Y)\le M_g\bigl(V_4(b)+\rho^2|Y|^2+|Y|^4\bigr).
\tag{10}
$$

At every intermediate node, block projection gives the combined estimate $V_{\mathrm{node}}\le M_g(V_4(b)+\rho^2|Y|^2+|Y|^4+K_4(g)^4)$. The constant $M_g$ in (9) is chosen to dominate these combined bounds, including the finite block-projection constants. Thus (9) excludes every global and intermediate coercive ordinary-dilation branch on the entire test tube. Compact intermediate branches are absent by the choice of $R_4(g)$. Its fast and normal activation cutoffs are in their inner plateaux. Terminal leaf maps remain completely unrestricted.

This is why the low-potential condition in (1) suffices even when a surviving noncommuting child itself lies in a compact, coercive or slow partition transition. It is used identically as a leaf in every branch. An ordinary-dilation term at an intermediate node would spoil (2); the above strict inequalities exclude it rather than assuming it harmless.

## All proper rank-four partitions

The grouping argument leaves the following exhaustive list.

| Fine partition | Possible active chart at its fine base | Actual map on that base |
|---|---|---|
| $3+1$ | Its own $3+1$ chart | $\lambda C+\Phi_s^{(3)}(B)$ |
| $2+2$ | Its own $2+2$ chart | $\lambda C+\Phi_s^{(2)}(B_1)\oplus\Phi_s^{(2)}(B_2)$ |
| $2+1+1$ | Its own direct chart; $3+1$ grouping the double block with one singleton; $2+2$ grouping the two singletons | $\lambda C+\Phi_s^{(2)}(B)$ |
| $1+1+1+1$ | Any compatible cluster or regular chart | $\lambda C$ |

For the first two rows, finer charts and their activation supports would split a fine repeated eigenspace, so they are absent by (6) and rank continuity. The child maps in those rows are their entire previously fixed global maps.

In the third row, write the fine double block as $A$. In a $3+1$ branch the child is $A$ plus one singleton. Its external child separation is at least a fixed multiple of $g\rho$, while the surviving SU(2) tuple obeys (8). The actual $\Phi_s^{(3)}$ is therefore exactly its binary prescription on this whole test collar, after (9) removes its intermediate coercive term. Its centers receive $\lambda$ and its residual child receives the same $\Phi_s^{(2)}(B)$. In a $2+2$ branch the other pair consists of two scalar singletons; it is on its exact SU(2) balanced plateau. These are identities for the existing child maps.

The actual SU(4) map may nevertheless lie anywhere in its **own** $3+1$/$2+1+1$ or $2+2$/$2+1+1$ slow blend. Every participating branch has the same value shown in the table. Every alignment to the fine $2+1+1$ chart has parameter zero at the fine base, since both maps already take that base to $b_s$ and the small normal-slice solution is unique. Multiplying its parameter by any of the fixed partial-activation cutoffs still gives zero. Regular alignment supports are absent on this narrow noncommuting fine base.

For the last row, all leaf blocks are scalar. Every local and child map sends a commuting tuple to $\lambda C$, and each alignment parameter vanishes there. Child SU(3) slow transitions can remain active; their common commuting base values are sufficient.

Thus all actual branch values, including their partial alignments, equal the table entry. Since their fixed weights sum to one, their global blend proves (2). No restriction to a selected gluing support or to a new map has been made.

## First normal jet through the actual blend

On the first three rows the calculation is the one in [SU(4) cluster overlap](su4-cluster-overlap.md#normal-first-jet), with the complete bounded leaf correction

$$
\delta_s=b_s-\lambda b.
$$

For each binary or hierarchical branch resolve $Z=Y_h+L_bw_h$, with $|w_h|\le C_g|Z|/\rho$. Its unaligned normal derivative is $\mu Y_h+L_{b_s}w_h$. The direct fine branch uses $\mu W_sZ$. Consequently

$$
\Pi_{b_s}D F_{h,s}(b)Z-\mu W_sZ
=\mu(\Pi_{b_s}-W_s)Z
+\frac{\mu}{\lambda}\Pi_{b_s}L_{\delta_s}w_h.
\tag{11}
$$

The scalar-normal polar transport differs from pairwise polar transport by $O_g(|s|/\rho)$, while $|\delta_s|\le C|s|$. Equation (11) has size $O_g(|s||Z|/\rho)$. Every finite leaf derivative has the same weaker order: a differentiated bounded correction still carries an external inverse radius.

A full or partial alignment whose parameter vanishes at $b$ adds only a target orbit term to its first derivative. Projection by $\Pi_{b_s}$ removes it. Differentiating the actual blend adds no base-value term:

$$
D\left(\sum_j\chi_jF_{j,s}\right)(b)
=\sum_j\chi_j(b)DF_{j,s}(b)
+b_sD\left(\sum_j\chi_j\right)(b)
=\sum_j\chi_j(b)DF_{j,s}(b).
\tag{12}
$$

This proves (3)–(4), including the actual slow blend and partial activation. All relevant cutoff derivatives are slow on this tube because (9) excludes their fast and coercive transitions.

For the regular row, every child normal jet is $\mu$ modulo its gauge orbit. The SU(3) assertion includes its actual slow partition transition by the same cancellation (12), as proved in the [direct binary-to-regular collar](su4-cluster-overlap.md#direct-binary-to-regular-collar). All intermediate child radii are comparable to $\rho$ and all terminal SU(2) fast pieces are balanced. The full SU(4) normal jet is therefore exactly $\mu$ modulo the full off-Cartan orbit. Since $b_s=\lambda b$ and $W_s=I$, its projected defect $E_s$ is zero.

Finally solve the fine normal-slice equation for the actual blended $\Phi_s^{(4)}$, with target base $b_s$. Its orbit Gram inverse is $O_g(\rho^{-2})$, so its parameter has size $O_g(|s||Y|/\rho)$ and vanishes at $Y=0$. It removes the orbit term in (3). Taylor expansion in the true fine normal coordinate now yields (5). The coordinate base shifts are $O_g(|Y|^2/\rho)$; differentiated leaf arguments use the full bounded derivatives of the actual leaf maps. This retains the linear normal defect in the noncommuting cases.

## Every finite derivative order

The original maps and their bounded corrections satisfy, on one fixed sufficiently small parameter disk,

$$
\sup_X\|D_X^m(\Phi_s^{(n)}(X)-e^sX)\|
\le C_{n,m}|s|,
\qquad n=2,3,4,\quad 0\le m<\infty.
\tag{13}
$$

For rank two, the principal projector is homogeneous on its separated support, and the fixed smooth radial/fast cutoffs have bounded derivatives of every finite order. The inner correction is bounded by the fixed fast width. The compact transition is smooth on a compact set.

For ranks three and four, there are finitely many fixed chart and alignment prescriptions. Homogeneous geometric derivatives have their inverse-radius scales; child corrections use the already proved lower-rank bounds; fixed fast cutoffs have bounded derivatives. If the potential cutoff is written as $h(V/\rho^2)$, its first derivative is bounded on its transition by $|\nabla V|\le C\rho\sqrt V$ and $V\asymp\rho^2$. Its second and higher derivatives are bounded there by the quartic degree and derivatives of $\rho^{-2}$. Thus the potential cutoff causes no growth at high derivative order.

Differentiating the finite alignment equation uses the same external Gram inverse at every order. Its parameter and all its finite derivatives are $O_m(|s|/\rho)$ on a fixed fast support. Multiplication by the ambient coordinate in the adjoint action therefore leaves a bounded correction at every order. Finite products, compositions, activation cutoffs and the final partition preserve (13). Vanishing at $s=0$ supplies the factor $|s|$; the constants may grow with $m$, while the parameter disk remains fixed.

For the sharper difference (5), write the aligned comparison as its normal linear defect plus a remainder built from quadratic coordinate base shifts. At derivative order $m$, a child composition difference uses derivatives of that child through order $m+1$. Equation (13) bounds them, and each term retains one inverse radius from either the linear defect or the coordinate shift. Slow partition differentiation only adds inverse radii. This proves (4) and (5) at every fixed finite order, with no new map-dependent cutoff.

## Consequence and limit

The already fixed $\Phi_s^{(4)}$ satisfies the separated-block test (1)–(5) for every proper partition and every fixed positive gap margin. The previously isolated rank-five $4+1$ issue—an SU(4) child in its own slow blend while a final SU(2) block remains noncommuting—therefore has the required concrete lower-rank input.

Ranks two and three satisfy the same test by the same argument with fewer rows: rank two has only the regular scalar partition; rank three has an exact binary base with a complete SU(2) leaf and the regular commuting base. Their frozen support margins, low-potential thresholds and inner fast widths give the corresponding test constants.

No repair of $\Phi_s^{(2)}$, $\Phi_s^{(3)}$ or $\Phi_s^{(4)}$ has been made. Their accepted ungauged charge graphs and physical form theorems are therefore unchanged. Extending this test property to a newly constructed higher-rank map remains a separate induction step; this note proves the concrete rank-four input rather than asserting the whole induction.

