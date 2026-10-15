# Fixed-rank balanced deformation induction

Date: 2026-10-16. Batch: 045. Status: a simultaneous construction of the actual coordinate maps, their recursive restriction, and their ungauged joint-charge common forms for every fixed finite rank. The previously fixed rank-two, rank-three, and rank-four maps are retained. The new deduction awaits independent review. The unit [entry](../ENTRY.md) was read in full. No spectral conclusion at arbitrary rank is included.

## Result

For every finite $N\ge2$ there is an equivariant real coordinate family $\Phi_s^{(N)}$ with holomorphic parameter continuation on a rank-dependent disk. For $N=2,3,4$ use exactly the maps already constructed in the [SU(2)](su2-global-balanced-form.md), [SU(3)](su3-cluster-compatible-deformation.md), and [SU(4)](su4-cluster-compatible-deformation.md) notes, including their existing cutoffs and partial gauge alignments. For higher rank the construction below uses those same complete maps on every proper child.

Write $\lambda=e^s$, $\mu=e^{-s/2}$. The maps fix the origin and satisfy, simultaneously for every finite integer $j\ge0$,

$$
\Phi_s^{(N)}(X)=\lambda X+\delta_{N,s}(X),
\qquad
\|D_X^j\delta_{N,s}\|_\infty\le A_{N,j}|s|.
\tag{1}
$$

For sufficiently small real $s$ they are global diffeomorphisms. Their actual Cartesian half-density pullbacks extend to the complete ungauged joint-charge form

$$
q_N^{\rm ung}[u]
=\frac1{16}\sum_{\alpha=1}^{16}\|Q_{N,\alpha}u\|^2
=T[u]+V[u]+V_F[u]\ge0,
\qquad
\mathcal Q_N^{\rm ung}
=\overline{C_c^\infty}^{\,(q_N^{\rm ung}+\|\cdot\|^2)^{1/2}}.
\tag{2}
$$

On a smaller disk each actual differential charge is a bounded holomorphic map $Q_{N,\alpha}(s):\mathcal Q_N^{\rm ung}\to\mathscr H_N^{\rm ung}$, and

$$
\begin{aligned}
\sum_\alpha\|(Q_{N,\alpha}(s)-Q_{N,\alpha}(0))u\|^2
&\le C_N|s|^2\bigl(q_N^{\rm ung}[u]+C_N\|u\|^2\bigr),\\
|q_{N,s}^{\rm ung}[u]-q_N^{\rm ung}[u]|
&\le C_N|s|\bigl(q_N^{\rm ung}[u]+C_N\|u\|^2\bigr).
\end{aligned}
\tag{3}
$$

The second family is closed sectorial on exactly $\mathcal Q_N^{\rm ung}$. These estimates hold with the same constants after tensoring with an arbitrary spectator Hilbert space and after restriction to a preserved diagonal gauge-invariant subspace. They concern the joint charge domain; equality with each individual ungauged maximal charge domain is not asserted.

The additional conclusion needed for induction is an exact restriction on sufficiently narrow separated block bases, with a controlled normal jet and a fixed-width remainder. The word “sufficiently” is quantified after the map is fixed, separately from the widths used to construct its cover. This distinction is essential.

## Strong restriction invariant

Fix a proper partition $\mathcal R=(n_1,\ldots,n_k)$ and a positive normalized external gap $g$. Let $P_a$ be its flag and write

$$
b=C_{\mathcal R}+\bigoplus_aB_a,
\qquad
C_i=\sum_ac_{a,i}P_a,
\qquad
\sum_an_ac_a=0,
\qquad
\rho=|b|.
\tag{4}
$$

Each $B_a$ is the unrestricted traceless Cartesian child. There are positive constants $\epsilon_N(g)$, $\nu_N(g)$, $K_N(g)$, and $R_N(g)$ such that the invariant holds when

$$
\min_{a\ne d}|c_a-c_d|\ge g\rho,
\qquad
\sum_a|B_a|\le\epsilon_N(g)\rho,
\qquad
V_N(b)\le\nu_N(g)\rho^2,
\qquad
\rho>R_N(g).
\tag{5}
$$

There are nested strict margins around these inequalities. Constants below may depend on $N$, $g$, and the fixed derivative order. No estimate uniform as $N\to\infty$ or $g\to0$ is intended.

On the gauge saturation of this block manifold, use its **true** normal bundle. On the external color space put

$$
L_bw=(i[w,b_i])_i,
\qquad S_b=L_b^*L_b\asymp_g\rho^2I,
\qquad \Pi_b=I-L_bS_b^{-1}L_b^*.
\tag{6}
$$

The block-diagonal tangent directions are omitted from the external tuple space in (6). Let $N_b=\operatorname{Ran}\Pi_b$, and let $T_b:N_C\to N_b$ be the polar isometry of $\Pi_b|_{N_C}$. The scalar normal bundle $N_C$ is a fiber trivialization, not the physical normal space when the children are nonzero. The direct reference is

$$
\begin{aligned}
b_s&=\lambda C_{\mathcal R}+\bigoplus_a\Phi_s^{(n_a)}(B_a),\\
D_{\mathcal R,s}(b+Y)
&=b_s+\mu T_{b_s}T_b^*Y,
\qquad Y\in N_b.
\end{aligned}
\tag{7}
$$

Every child map in (7) is the same globally fixed one. The invariant asserts

$$
\boxed{\quad \Phi_s^{(N)}(b)=b_s.\quad}
\tag{8}
$$

Thus all tangent derivatives agree on the open block base, including the full child derivatives and the orbit derivative $D\Phi_s^{(N)}(b)L_bw=L_{b_s}w$.

On $|Y|<K_N(g)$ there is a local equivariant gauge alignment, equal to the identity at $Y=0$ and at $s=0$, for which

$$
\operatorname{Ad}_{\exp K_s(b,Y)}\Phi_s^{(N)}(b+Y)
=D_{\mathcal R,s}(b+Y)+E_s(b,Y),
\tag{9}
$$

with, for every finite $j\ge1$,

$$
\begin{aligned}
K_s(b,0)&=E_s(b,0)=0,\\
|K_s(b,Y)|&\le C|s||Y|/\rho,
&\|D^jK_s\|&\le C_j|s|/\rho,\\
|E_s(b,Y)|&\le C|s|(|Y|+|Y|^2)/\rho,
&\|D^jE_s\|&\le C_j|s|/\rho.
\end{aligned}
\tag{10}
$$

The first-order version is the transported $\mu$ normal jet modulo an orbit term and an $O(|s|/\rho)$ error. Exact transported normal-jet equality is unnecessary and generally false for a bounded nonzero child correction.

The off-block Maurer–Cartan coefficient of this alignment has size $O(|s|/\rho)$; its residual block component has size $O(|s|/\rho^2)$. Higher finite coefficient derivatives have corresponding bounded weighted estimates. The alignment is a tool for analysis. The newly constructed ambient map need not contain it.

## Frozen low-rank base

The original SU(2) map has the invariant on its commuting exterior plateau. For SU(3), the only surviving nonsingleton terminal child is SU(2); making its relative width small compared with the chosen exterior gap puts the fixed child construction on its binary plateau. On a completely split base, every active value is $\lambda b$, and its projected fast jet is $\mu$ modulo gauge. The fixed low-potential and radial margins exclude the ordinary-dilation branches at intermediate nodes.

The nontrivial base case is the already blended SU(4) map. The [same-map SU(4) restriction proof](su4-block-restriction.md) checks all proper partitions after its supports have been frozen. On a $2+1+1$ test base, a $3+1$ branch groups the double block with one singleton, and a $2+2$ branch groups the singleton pair. The contained SU(3) map is on its existing binary plateau when the final SU(2) leaf is sufficiently narrow. Every surviving branch therefore has the same value $\lambda C+\Phi_s^{(2)}B$. Existing alignment parameters vanish at that base. On the fully split base, the same argument includes the original SU(3) slow blend. The derivatives of the partition sum multiply a common value and cancel.

The test constants are chosen below all existing chart, child plateau, coercive, and radial margins. This changes neither a cutoff nor an earlier map. The all-order version of (1) follows from their fixed smooth cutoffs, the finite geometric formulas, and the smooth lower-rank corrections. Only finite derivative orders are used in any estimate.

The actual ungauged charge input is available in the [SU(2)](su2-ungauged-balanced-form.md), [SU(3)](su3-ungauged-balanced-form.md), and [SU(4)](su4-ungauged-balanced-form.md) results. Consequently the induction begins with the actual fixed maps, rather than replacing them by newly chosen representatives with similar channel behavior.

## Construction order

Assume (1), (3), and (5)–(10) for every rank below $N$. Freeze all of those maps and all of their geometric and support constants.

Construct the rank-$N$ normalized cluster cover in increasing order of the number of distinct centers. After smaller-center inner neighborhoods are removed, each remaining scalar stratum is compact with a positive center gap. Choose finitely many shape pieces with inner, outer-support, and still larger continuation margins. For each piece $\mathcal P$ choose its leaf width using only the already fixed proper-rank invariants and already chosen coarser rank-$N$ pieces. The width is small enough for every intermediate proper child refinement with this external gap. Require the same inequalities throughout its continuation cone, not merely on its closed cutoff support.

Later pieces may refine an earlier one. They are not required to preserve the earlier product jet as the finest reference on their overlap. The finest incident piece supplies that reference. This prevents an artificial requirement to shrink earlier widths again after discovering smaller gaps.

The [recursive support construction](simultaneous-cluster-support.md) gives the precise finite-choice procedure. Its essential geometric facts are as follows.

* At a commuting point, require $D_{\mathcal P}<G_{\mathcal P}$ on each closed outer support, where $D$ is the largest within-block joint-eigenvalue diameter and $G$ the smallest between-block gap. Such a partition is a component partition of the joint-eigenvalue proximity graph. Incident partitions are therefore a chain.
* Select the finest incident closed support at that point. A sufficiently small normalized neighborhood excludes every absent support and stays inside the selected piece's continuation cone. Compactness gives finitely many such adapted neighborhoods.
* At a noncommuting fine block base, its center torus fixes the base. Equivariance and uniqueness of a continued intrinsic normal foot imply that each continued flag commutes with every fine projector. Intersection ranks are integers. Continuation from the scalar base, within the chosen margins, preserves those ranks and hence proves exact coarsening.
* Every intermediate node containing at least two fine blocks has radius comparable from below with the ambient radius. A putative split of one narrow final leaf would violate an external-gap-versus-width inequality. These assertions also apply to the auxiliary flags used by the fixed lower-rank alignments.

The charts here use the true normal foot of the gauge-saturated full block manifold. Its external Gram is (6), so it has a relative tubular radius and second fundamental form $O(\rho^{-1})$, without any child internal gap. The scalar-center charts used for the earlier cover are uniformly comparable on narrow cones and give the same coverage and coercive estimates. The scalar bundle remains only the trivialization in (7).

After all normalized rank-$N$ pieces have been selected, choose a fixed fast width and a global low-potential threshold using the finitely many proper-child margins. Choose the starting radius last. Smooth invariant source cutoffs give a finite partition

$$
\chi_0+\sum_{\mathcal P}\chi_{\mathcal P}=1.
\tag{11}
$$

The ordinary-dilation term $\chi_0$ is supported in a compact interior or in $V_N\ge c_N\rho^2$. On a smaller low-potential exterior every active fast cutoff is on its inner plateau; only normalized shape weights vary there. All source cutoffs are independent of $s$.

For each channel define the direct true-normal product prescription (7), now with $\mathcal P$ as partition. Define the actual new global map by the ambient blend

$$
\boxed{
\Phi_s^{(N)}(X)
=\chi_0(X)\lambda X
+\sum_{\mathcal P}\chi_{\mathcal P}(X)D_{\mathcal P,s}(X).
}
\tag{12}
$$

No new global patching of gauge alignments is needed. A compact invariant averaging of the cutoffs preserves gauge, spatial-rotation, and block-label covariance. Each direct prescription is intrinsic on its associated bundle, so (12) is an ambient map rather than a choice of gauge representative.

Every channel correction in (12) is bounded: the fast coordinate has fixed width, and every proper child correction is bounded. Derivatives of its geometric coordinate map are bounded with the usual inverse-radius factors. All finite derivatives of the cutoff correction are bounded as well. On the potential transition $V/\rho^2\asymp1$, the first derivative is bounded using $|DV|\le C\rho\sqrt V$, and all higher derivatives follow from the quartic polynomial and the exterior radial denominator. This proves (1) for the constructed map. A sufficiently small real parameter makes $D\Phi_s^{(N)}$ uniformly close to the identity. Properness follows from its bounded correction to $\lambda X$; the global inverse theorem gives a diffeomorphism.

## Intermediate branch exclusion

Consider a finest active reference $\mathcal R$ in one of the adapted neighborhoods. For a node grouping fine blocks $G$, let $r_G$ be the norm of its complete centered child tuple. Weighted variance gives

$$
r_G^2\ge
\sum_{a\in G}n_a|c_a-\bar c_G|^2
=\frac1{n_G}\sum_{a<d\in G}n_an_d|c_a-c_d|^2
\ge c_Ng_{\mathcal R}^2\rho^2
\tag{13}
$$

whenever $G$ contains at least two final blocks. The node's normalized external gap is bounded below by another fixed positive multiple of $g_{\mathcal R}$, since $r_G\le C_N\rho$.

In a fixed-fast-width chart, exact block projection of the commutator gives

$$
V_{\rm node}\le C_N\bigl(V_N(X)+K^4\bigr).
\tag{14}
$$

This estimate retains possible cancellation with the quadratic fast bracket. Choose the global threshold below every proper child's low-potential threshold times the square of the lower-radius coefficient in (13). Choose the fast width below every required fixed-width child collar, and then increase the radius to absorb the $K^4$ term. Equation (14) then excludes both coercive and compact ordinary-dilation contributions at every intermediate node. The final leaves remain complete and unrestricted: their full maps occur identically in all branches.

For a tube about a qualifying base, $V_N(b+Y)\le C_g(V_N(b)+\rho^2|Y|^2+|Y|^4)$. Taking inner low-potential and fast-width constants strictly inside the outer margins makes all normal segments and coordinate comparisons remain in the permitted region. Thus the argument proves a fixed-width statement, not only a zero-section identity.

## Exact restriction on an active overlap

At a fine base $b$ every active target partition coarsens $\mathcal R$. In a proper child of such a partition, either there is just one final block, whose map is exactly $\Phi_s^{(n_a)}$, or there are at least two final blocks. In the latter case (13), the selected construction width, and (14) put that same child map inside its inductively proved test collar. Its exact restriction is therefore the product of the same final leaf maps.

Descending through the finite hierarchy proves $D_{\mathcal P,s}(b)=b_s$ for every active term in (12). Intermediate ordinary-dilation terms have just been excluded. Hence (12) gives (8). Differentiating the partition sum yields

$$
D\Phi_s^{(N)}(b)
=\sum_{\mathcal P}\chi_{\mathcal P}(b)DD_{\mathcal P,s}(b)
+b_sD\left(\sum_{\mathcal P}\chi_{\mathcal P}\right)(b)
=\sum_{\mathcal P}\chi_{\mathcal P}(b)DD_{\mathcal P,s}(b).
\tag{15}
$$

The same equality on an open block base gives every tangent derivative. This is the missing same-map assertion: an already blended child is evaluated as the fixed function it is, and its own inductive restriction supplies the equality. It is never replaced by a newly selected product map.

## Normal jet and finite remainder

Write $\delta_s=b_s-\lambda b$. Resolve a fine normal vector into hierarchical transversal and orbit parts, $Z=Y_h+L_bw_h$, where $|w_h|\le C|Z|/\rho$. Proper-child normal invariants and coordinate differentiation give

$$
DD_{\mathcal P,s}(b)Z
=\mu Y_h+L_{b_s}(w_h+a_{h,s}Z)+E_{h,s}Z,
\qquad \|a_{h,s}\|+\|E_{h,s}\|\le C|s|/\rho.
\tag{16}
$$

The orbit coefficient has its natural inverse-radius units; the displayed weaker common bound is sufficient. Since $\Pi_{b_s}L_b=-\lambda^{-1}\Pi_{b_s}L_{\delta_s}$,

$$
\begin{aligned}
\Pi_{b_s}DD_{\mathcal P,s}(b)Z-\mu T_{b_s}T_b^*Z
={}&\mu(\Pi_{b_s}-T_{b_s}T_b^*)Z\\
&+\frac\mu\lambda\Pi_{b_s}L_{\delta_s}w_h
+\Pi_{b_s}E_{h,s}Z.
\end{aligned}
\tag{17}
$$

All terms are $O(|s||Z|/\rho)$. Equation (15) preserves this projected estimate. The bounded correction $\delta_s$, rather than a bounded leaf radius, is what is used in its middle term.

The complete finite-width and all-finite-jet argument is given in [recursive normal-jet calculus](recursive-deformation-jet.md). Two identities make the closure explicit. A shifted leaf evaluation is estimated by

$$
\delta_{m,s}(B+\Delta)-\delta_{m,s}(B)
=\int_0^1D\delta_{m,s}(B+t\Delta)[\Delta]\,dt,
\qquad \Delta=O(|Y|^2/\rho),
\tag{18}
$$

with differentiated coordinate-shift estimates. Its order-$j$ bound uses the ordinary map derivative of order $j+1$. The induction carries all finite ordinary derivatives in (1), separately from the error derivatives in (10), so there is no missing top derivative.

For a blend of branches written locally as $F_\nu=\operatorname{Ad}_{e^{K_\nu}}(D+E_\nu)$, put $\bar K=\sum_\nu\chi_\nu K_\nu$ and $\mathcal R(K)=e^{\operatorname{ad}K}-I-\operatorname{ad}K$. Then

$$
\begin{aligned}
\sum_\nu\chi_\nu F_\nu
&=\operatorname{Ad}_{e^{\bar K}}(D+\bar E),\\
\bar E
&=e^{-\operatorname{ad}\bar K}
\left[
\sum_\nu\chi_\nu e^{\operatorname{ad}K_\nu}E_\nu
+\left(\sum_\nu\chi_\nu\mathcal R(K_\nu)-\mathcal R(\bar K)\right)D
\right],\\
\mathcal R(K)
&=\int_0^1(1-t)e^{t\operatorname{ad}K}(\operatorname{ad}K)^2\,dt.
\end{aligned}
\tag{19}
$$

The linear orbit term cancels exactly. The new remainder is $O(|s|^2|Y|^2/\rho)$ and has all finite positive derivatives $O(|s|^2/\rho)$. The source weights have scaled derivatives on the low-potential overlap. Equation (19), together with (18), proves (10) for the actual whole blend; aligning each branch separately and then pretending the alignments commute is unnecessary.

Alternatively, solve the target normal equation for the whole blend using the external inverse Gram. Its derivative is $O(\rho^{-2})$, giving the same gauge bounds and a canonical local alignment. The finite equation uses ordinary bilinear transposes for complex continuation. No smooth spatial cutoff or child coordinate is evaluated at a complex spatial argument; the real source coordinates and cutoffs are fixed throughout.

## Post-construction test collar

The preceding proof supplies common-form control on the actual cover used to construct $\Phi_s^{(N)}$. To complete the induction, fix an arbitrary new test partition $\mathcal R$ and gap $g>0$ only after every rank-$N$ support has been frozen.

There are finitely many target and lower-rank support and continuation margins. Choose $\epsilon_N(g)$ below their no-splitting margins, and below every required proper-rank test width after the radius conversion (13). At the scalar fine base, every incident flag coarsens $\mathcal R$; otherwise its outer external gap would split a repeated fine eigenvalue. Continue to $C+tB$, $0\le t\le1$. The fine center torus and integer intersection-rank argument show that all flags which can be active on the test collar remain exact coarsenings. The chosen outer continuation margins justify this continuation even when the endpoint lies on a cutoff boundary.

Choose $\nu_N(g)$, $K_N(g)$, and $R_N(g)$ using (13)–(14) and all the same finite intermediate thresholds. Then the exact restriction and jet proof above applies on this test tube and proves (5)–(10).

This choice does not modify a construction width or remove any point from the original cover. In particular, $\epsilon_N(g)$ is not required to equal the width of any target construction chart. Post-hoc shrinking of those chart widths would be invalid: it can leave uncovered points even for rank-three commuting configurations. The separate test collar is the reason the induction is noncircular.

## Ungauged local graph

The [multi-child normal-form lemma](multi-child-ungauged-normal-form.md) applies to every direct reference in (12), now with its proper-child hypotheses supplied by induction. Its positive reference graph is

$$
q_*=
\sum_aq_{n_a}^{\rm ung}+t_C+t_{\rm orb}+q_{\rm ext},
\qquad
t_{\rm orb}=\tfrac12\langle\eta,S_b^{-1}\eta\rangle,
\qquad
q_{\rm ext}=\frac1{16}\sum_\alpha\|E_\alpha\,\cdot\,\|^2.
\tag{20}
$$

Here $\eta$ is the full coarse coset covector. No unbounded child or coset generator is replaced by finite fermion spin. The real metric and potential estimates identify $q_*+1$ with the actual local joint graph. They include both-sided child curvature, every triangle cubic term, the normal connection induced by $T_b$, and the orbit density. In particular,

$$
T_Y+\rho^2|Y|^2\le C(q_{\rm ext}+\rho),
\qquad
\|\rho^{-1}G_{\mathfrak n}u\|^2
+\|\rho^{-2}G_{\mathfrak k}u\|^2
\le C(q_*[u]+\|u\|^2).
\tag{21}
$$

Proper-child charges, center and full orbit charges, and the positive external linear charge therefore bound each actual direct complex charge on this graph. The bounded child corrections change the external derivative coefficient by $O(|s|/\rho)$ and its position coefficient by $O(|s||Y|)$.

On an annulus $\rho\asymp R$, the actual averaged charge identity and $|V_F|\le C\rho$ imply the weighted Cartesian and normal estimates

$$
\|\rho^{-1}\nabla u\|+\|Yu\|+\|Y^2u\|
\le C_KR^{-1/2}(q_*[u]+C\|u\|^2)^{1/2}.
\tag{22}
$$

The aligned map error in (10) has derivative and density coefficients $O(|s|/\rho)$ and charge-potential error $O(|s|(|Y|+|Y|^2))$. Thus its differential charge error is $O(|s|R^{-1/2})$ from the reference graph to $L^2$. Actual bounded complex reference charges then give the same decaying form comparison.

The ungauged gauge shear itself requires (21). For real $s$, include the finite fermion rotation in its unitary pullback $K_g$. Gauge covariance and the chain rule give

$$
Q_\alpha K_g-K_gQ_\alpha
=\sum_{j,A}\Theta_{\alpha j}(g^{-1}\partial_jg)^A K_gG_A.
\tag{23}
$$

The off-block and residual Maurer–Cartan bounds following (10), together with (21), give an anchored $O(|s|)$ joint-graph estimate. A decaying bound for this entire ungauged shear is not needed. For complex $s$ continue the finite differential coefficient identity; no bounded complex exponential of an unbounded orbital generator is used. Removing the finite fermion multiplier is controlled by the same weighted Cartesian graph. This transfers the actual aligned charge estimate to the original unaligned blend (12).

## Global completion

On the coercive support $V_N\ge c_N\rho^2$, the linear Yukawa term is absorbed by the bosonic potential. The separate kinetic and quartic graph then controls the bounded-metric pullback. On the compact interior ordinary local estimates apply. On the low-potential exterior, the finite adapted cover and the preceding normal comparison control every actual charge.

Apply the charge product rule to a squared subordinate partition. Its derivatives are $O(\rho^{-1})$ on normalized channel transitions and bounded only on coercive fast transitions. The real charge IMS estimate controls the resulting multiplication errors. Hence

$$
\sup_{|s|<s_N}\sum_\alpha\|Q_{N,\alpha}(s)u\|^2
\le C_N\bigl(q_N^{\rm ung}[u]+C_N\|u\|^2\bigr)
\tag{24}
$$

globally on the original joint form domain. Core coefficient holomorphy plus (24) gives operator holomorphy into $L^2$. Cauchy's estimate on a smaller disk gives the first inequality in (3). The analytic spinor-averaged pairing

$$
q_{N,s}^{\rm ung}[u,v]
=\frac1{16}\sum_\alpha
\langle Q_{N,\alpha}(\bar s)u,Q_{N,\alpha}(s)v\rangle
\tag{25}
$$

gives the second inequality and closed sectoriality for sufficiently small $s$. For real $s$ it is precisely the unitary half-density pullback, so this is the actual continuation of the constructed coordinate family.

Every estimate is Hilbert-valued with the spectator in a fixed trivialization. Equivariance preserves diagonal gauge invariants; compact gauge averaging gives the restriction without a spectator-generator bound. This proves the spectator statement in (3) and closes the induction at rank $N$.

## Scope

The construction resolves the recursive restriction and normal-jet obligation identified in Batch044. In particular a rank-five $4+1$ chart may contain the already fixed SU(4) child's slow blend with a surviving noncommuting SU(2) leaf: the frozen SU(4) invariant supplies the exact leaf restriction, and (15)–(19) control its normal jet. The same argument works at every fixed finite rank.

The conclusion is an actual equivariant global deformation with common ungauged joint forms, spectator-uniform charge graphs, and the strong cluster test invariant. No uniform-in-rank parameter disk, fixed-rank Fredholm channel formula beyond the previously treated ranks, meromorphic continuation theorem at arbitrary rank, or positive-eigenvalue conclusion is inferred here. Those require their own channel, complement, and spectral arguments.
