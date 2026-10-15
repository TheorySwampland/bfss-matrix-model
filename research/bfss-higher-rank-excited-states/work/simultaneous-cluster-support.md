# Simultaneous cluster support

Date: 2026-10-16. Batch: 045. Status: a constructive finite-rank support and exact block-restriction argument, filling the support obligation left in [partition refinement overlap](partition-refinement-overlap.md). The unit [entry](../ENTRY.md) was read in full. The deduction awaits independent review. This note constructs compatible supports and an actual ambient map; its conclusion is not an all-rank common-form or spectral theorem.

## Result

Keep the already chosen maps at ranks two, three and four. More generally, suppose the maps at proper ranks below a fixed $N$ have been frozen, together with their finite chart and alignment supports. The construction below makes a rank-$N$ map from direct normal product branches and a parameter-independent ambient partition. It never replaces a frozen child map on an individual overlap.

After this map and its supports have been fixed, for every $g>0$ there are positive constants

$$
\epsilon_N(g),\qquad \nu_N(g),\qquad K_N(g),\qquad R_N(g)
\tag{1}
$$

with the following property. Let $\mathcal R$ be any proper fine partition, let $P_a$ be its projectors, and put

$$
b=C_{\mathcal R}+\bigoplus_aB_a,\qquad
\rho=|b|,\qquad
\min_{a\ne d}|c_a-c_d|\ge g\rho,\qquad
\Bigl(\sum_a|B_a|^2\Bigr)^{1/2}\le\epsilon_N(g)\rho.
\tag{2}
$$

The $B_a$ are arbitrary traceless Hermitian tuples. If $\rho\ge R_N(g)$ and $V_N(b)\le\nu_N(g)\rho^2$, then

$$
\boxed{\Phi_{N,s}(b)=e^sC_{\mathcal R}+\bigoplus_a\Phi_{n_a,s}(B_a).}
\tag{3}
$$

Every active chart or alignment reference at an intermediate node containing two or more final $\mathcal R$ blocks groups whole final blocks. Every such node avoids its compact and coercive ordinary-dilation branch. The recursion stops at a final block: its complete pre-existing map remains, including all of its own transitions. Thus the assertion does not forbid branches inside a final child.

The support statement has a padded fixed-width version on the true normal tube $X=b+Y$, $|Y|<K_N(g)$. Actual flags away from $b$ need not commute with the $P_a$. Rather, every active flag continues to the base as a coarsening, all child coordinates stay inside the chosen padded lower-rank collars, and all previously constructed partial-alignment parameters vanish at $b$. The exact identity (3) therefore supplies its full tangent derivative on the open collar. Normal first-jet estimates remain the separate analytic calculation.

## Frozen geometric datum

Include every flag used by a lower-rank map: direct branch flags, references for gauge alignment, and the enlarged activation collars of partially applied alignments. Do not inventory only the supports of the final scalar weights. Compact radial transitions are recorded separately.

Each noncompact flag use has three nested margins: the actual cutoff support lies inside a closed outer support, and that outer support lies strictly inside an open continuation chart. On its enlarged continuation cone write

$$
X=C_Q+B_Q+Y_Q,\qquad
\min_{j\ne k}|q_j-q_k|\ge\gamma_Q|C_Q|,\qquad
|B_Q|+|Y_Q|\le a_Q|C_Q|,\qquad
2a_Q<\gamma_Q.
\tag{4}
$$

The constants are fixed and positive. The finite normalized supports have a positive support-to-chart-boundary margin. At a commuting point the strict diameter-gap condition $D_Q<G_Q$ holds on the closed outer supports. These are the narrow-cone and nested-margin choices in the existing rank-two through rank-four constructions, now recorded for every flag use rather than for only the IMS partition.

For a rank $m$, set

$$
\sigma_m=
\min_{Q\text{ used at rank }m}
\frac{\gamma_Q-2a_Q}{2\sqrt{1+a_Q^2}}>0.
\tag{5}
$$

The minimum is taken after all that rank's supports have been fixed. If a chart is expressed with separate internal and normal widths, enlarge $a_Q$ once to their sum while retaining $2a_Q<\gamma_Q$. Alternatively, the compactness argument below gives a positive exclusion margin directly from strict support margins. No numerical uniformity in rank is asserted.

Each frozen map also has a radius $R_m^0$ beyond which every ordinary-dilation contribution is supported in

$$
V_m\ge\tau_m r_m^2,\qquad \tau_m>0.
\tag{6}
$$

This includes fast-cutoff transitions: the external curvature estimate makes their fixed positive fast distance coercive. The fixed rank-two map has this property by its explicit quartic bound; the higher fixed maps use their coercive complement and fixed fast collars.

## Normal coordinate convention

For a new target-rank branch, use the true normal foot to the full gauge-saturated block manifold

$$
\mathcal M_Q=\{\operatorname{Ad}_U(C_Q+\bigoplus_jB_j):
\text{the selected center and child cone conditions hold}\}.
\tag{7}
$$

At $b_Q=C_Q+\bigoplus_jB_j$, its external normal space is

$$
N_{b_Q}=\{Y\text{ off block}:L_{b_Q}^*Y=0\},
\qquad L_{b_Q}w=(i[w,(b_Q)_i])_i.
\tag{8}
$$

The external Gram $L_{b_Q}^*L_{b_Q}$ is comparable to $r^2$ on a fixed narrow cone, and the second fundamental form is $O(r^{-1})$. The resulting tube is uniform on each trimmed normalized shape set. Its normal coordinate is comparable with the scalar-normal coordinate used in [fixed-rank cluster cover](fixed-rank-cluster-cover.md). Their coordinate changes have bounded first derivatives and the corresponding inverse-radius higher geometric derivatives. Consequently the finite cover, strict support margins and fixed-width external coercivity persist on replacing a scalar tube by this true normal tube.

In particular the physical normal space in a new direct branch is (8), not $N_{C_Q}$. A scalar-normal fiber may still be used as a trivialization: if $T_{b_Q}:N_{C_Q}\to N_{b_Q}$ is the polar isometry, the direct branch is

$$
\begin{aligned}
(b_Q)_s&=e^sC_Q+\bigoplus_j\Phi_{m_j,s}(B_j),\\
\Psi_{Q,s}(b_Q+Y)&=(b_Q)_s
+e^{-s/2}T_{(b_Q)_s}T_{b_Q}^*Y.
\end{aligned}
\tag{9}
$$

The support proof below applies both to these true-foot flags and to the already frozen scalar-foot or true-foot flags. It needs local uniqueness, equivariance, off-block $Y_Q$, and the diagonal compression in (4); it does not identify the two normal conventions.

## Stabilizer and no splitting

Consider an exact fine base (2), and a chart flag $Q=(Q_j)$ defined there. The connected torus

$$
U(t)=\exp\Bigl(i\sum_at_aP_a\Bigr)
\tag{10}
$$

fixes $b$. Conjugating an intrinsic normal foot by $U(t)$ gives another normal foot for the same point. Local nondegenerate uniqueness makes that foot constant for small $t$, hence for the connected torus. A continuous torus cannot act nontrivially by a permutation of the finitely many unordered blocks. Therefore

$$
[Q_j,P_a]=0\quad\text{for every }j,a.
\tag{11}
$$

This is an exact statement for noncommuting $B_a$. It does not follow merely from a small projector commutator.

Suppose a final block $P_a$ were split between two $Q$ blocks. Select a unit vector in each of the nonzero intersections $P_aQ_j$ and $P_aQ_k$. Diagonal compression of $b=C_Q+B_Q+Y_Q$ gives

$$
|q_j-c_a|\le|B_a|+|B_Q|,
\qquad
|q_k-c_a|\le|B_a|+|B_Q|.
$$

The off-$Q$ tuple $Y_Q$ has zero expectation on either vector. Thus

$$
(\gamma_Q-2a_Q)|C_Q|\le2|B_a|.
\tag{12}
$$

Orthogonality of $C_Q,B_Q,Y_Q$ gives $|C_Q|\ge|b|/\sqrt{1+a_Q^2}$. By (5), a split would require $|B_a|\ge\sigma_m|b|$ at a rank-$m$ node. Therefore

$$
\max_a|B_a|<\sigma_m r_m
\quad\Longrightarrow\quad
\text{every active rank-$m$ flag groups whole final blocks.}
\tag{13}
$$

Once it groups those blocks, $b$ is exactly block diagonal for that flag, so $Y_Q=0$. Its center and internal tuple are the actual trace decompositions of the grouped fine blocks.

There is also a qualitative proof if the frozen description records only strict $D<G$ margins. A sequence of counterexamples with vanishing leaf ratio has a normalized limit on the compact separated scalar set. At that limit the chart flag groups the repeated fine eigenspaces. Equation (11) makes $\operatorname{tr}(P_aQ_j)$ an integer; continuity then keeps it equal to $0$ or $n_a$ in a sufficiently small neighborhood. The finitely many fixed charts give a positive common margin. This proof changes none of their supports.

## Intermediate radius and coercive exclusion

For a node $G$ containing at least two final blocks, write its traceless tuple as

$$
b_G=\bigoplus_{a\in G}\bigl((c_a-\bar c_G)I_{n_a}+B_a\bigr).
$$

The weighted variance identity gives

$$
r_G^2=|b_G|^2
\ge\frac1{n_G}\sum_{a<d\in G}n_an_d|c_a-c_d|^2
\ge\frac{g^2}{N}\rho^2,
\qquad r_G\le\rho.
\tag{14}
$$

The node's center gaps are still at least $g\rho$, and the final $B_a$ are unchanged. Consequently (13) applies at every intermediate node once

$$
\epsilon<\frac{g}{2\sqrt N}\min_{2\le m\le N}\sigma_m.
\tag{15}
$$

At an exact base there is no cancellation issue:

$$
V_m(b_G)=\sum_{a\in G}V_{n_a}(B_a)\le V_N(b).
\tag{16}
$$

Choose $\nu<\frac12\min(1,g^2/N)\min_{m\le N}\tau_m$ and $\rho>2\sqrt N\max_mR_m^0/g$. Equations (6), (14) and (16) exclude every intermediate compact or coercive ordinary-dilation term. A final leaf need not satisfy (14), and its full map is retained.

For $X=b+Y$ in a fixed-width fine tube, the corresponding statement uses the exact block-curvature comparison

$$
V_{\mathrm{node}}\le C\bigl(V_N(X)+K^4\bigr),
\tag{17}
$$

with a fixed finite-depth constant. Equivalently, along a bounded normal segment one has

$$
V_{\mathrm{node}}\le C\bigl(V_N(b)+\rho^2|Y|^2+|Y|^4\bigr).
\tag{18}
$$

The quadratic fast bracket is included in these bounds. Small potential thresholds, small fixed widths, and then a large exterior radius preserve a strict margin below (6).

## Noncircular target cover

The construction width of a target chart and the later universal test width $\epsilon_N(g)$ have different jobs. Equating them would create an unnecessary circular demand.

Freeze all proper-rank data first, and put $\sigma_{<N}=\min_{2\le m<N}\sigma_m$. Build the normalized rank-$N$ scalar hierarchy in increasing number of centers as in [fixed-rank cluster cover](fixed-rank-cluster-cover.md#finite-normalized-hierarchy). At a new stage, remove the inner neighborhoods already chosen around coarser strata. The remaining shape piece is compact with a known positive center gap $g_j$. Only now choose its enlarged continuation width $a_j$ so small that, for example with $c_N=(64\sqrt N)^{-1}$,

$$
4a_j<c_Ng_j\sigma_{<N},\qquad 8a_j<g_j,
\tag{19}
$$

and, when using a previously recorded lower-rank collar theorem, $4a_j$ is also below its finitely many required leaf-ratio margins after the radius comparison (14). The factor four reserves the whole outer continuation cone, not merely the actual cutoff support. Choose inner and outer neighborhoods and proceed to the next center count. Later finer charts may have smaller gaps; they are not used in choosing (19).

This process ends after at most $N-1$ center counts and covers the normalized commuting set. Decreasing a width at the current stage only changes the compact set to be treated by later stages. Nothing requires revisiting an earlier chosen width.

At a commuting point $c$, collect all chart labels whose **closed outer support** contains $c$. Their partitions satisfy $D<G$. Each is therefore the connected-component partition of the joint-eigenvalue proximity graph for a threshold between its diameter and its gap. These partitions form a chain. Select the finest, $\mathcal R_c$.

Choose a neighborhood $U_c$ small enough that every actual support absent from this incidence set stays absent, all incident flags continue in their open charts, and the finest chart retains the enlarged leaf bound (19). At an exact $\mathcal R_c$ block base in this neighborhood, (11) makes the continued projectors commute. At $c$ their intersection ranks are those of coarsenings of $\mathcal R_c$. Shrink $U_c$ so these integer ranks change by less than one half; they then cannot change at all. Every active target branch therefore coarsens $\mathcal R_c$ exactly on this base.

The finitely many proper-rank chart uses also coarsen its final blocks: apply (13), (14) and (19) at every intermediate node. A finite compact subcover of the $U_c$ gives the required overlap cover. All neighborhoods may be saturated under the compact symmetry group; intrinsic uniqueness and unordered flags preserve gauge, spatial and equal-block covariance.

Choose the finite subcover with smaller neighborhoods $U_c^-$ whose closures lie inside the corresponding $U_c$. For $V_N(X)\le2\delta|X|^2$ and $|X|\to\infty$, the normalized quartic tends to zero, so normalized compactness puts $X/|X|$ in some $U_c^-$. The reference chart's external curvature bound then gives $|Y_{\mathcal R_c}|\le C\sqrt\delta$. Its true base differs from $X$ by this fixed-width amount and remains in the padded $U_c$ after increasing the radius. Thus the exact coarsening argument applies to the base of every sufficiently distant low-potential point, not just to the commuting reference itself. This uses no quantitative distance estimate for the singular commuting variety.

The reference changes to a finer chart when a later fine branch is active. The construction does not claim the old coarser product identity throughout such an overlap. This is why no target-rank minimum gap is needed in (19).

## Fixed width and potential margin

After the finite shape and incidence cover has been chosen, all node coordinate constants are fixed. On an overlap patch $\ell$, write $g_\ell$ for its fine center gap and choose constants $c_\ell,A_\ell>0$ such that, on its padded base cone,

$$
r_G\ge c_\ell\rho,
\qquad |Y_G|\le A_\ell|Y|,
\qquad
V_G\le A_\ell\bigl(V_N(b)+\rho^2|Y|^2+|Y|^4\bigr).
\tag{20}
$$

There are only finitely many proper-rank nodes and chart paths. Smooth homogeneous coordinate changes and (14), (18) provide these constants. Use $g'_\ell=g_\ell/4$ in all lower-rank collar data to reserve a gap margin. Those data are already fixed. Their stated collar may be shrunk once to have an inner threshold $\nu_m(g'_\ell)$ and an outer threshold $2\nu_m(g'_\ell)$, and similarly for a normal width $K_m(g'_\ell)$.

Choose one positive target width $K$ below every proper-rank normal-width requirement $K_m(g'_\ell)/(4A_\ell)$ and so small that

$$
A_\ell K^2<\frac1{16}c_\ell^2\nu_m(g'_\ell)
\tag{21}
$$

for every relevant node. Include the finite direct external-coercivity and support-continuation margins in this minimum. Then choose a positive global low-potential threshold $\delta$ with

$$
\delta<cK^2,
\qquad
A_\ell\delta<\frac1{16}c_\ell^2\nu_m(g'_\ell),
\qquad
\delta<c\min_m\tau_mc_\ell^2.
\tag{22}
$$

The first inequality, with the minimum external curvature constant, puts every active fast cutoff on its inner plateau when $V_N(X)\le2\delta\rho^2$. Increase the exterior radius last to absorb the $K^4$ term, separate all intermediate nodes from compact child transitions, and keep fixed-width displacements inside the continuation margins. Equations (20)--(22) put the child normal Taylor segments inside the padded lower-rank low-potential collars. No normalized geometry is changed after $K$ or $\delta$ is chosen.

The parameter selection is finite and ordered: lower-rank data, target shape gap, target relative width, finite incidence and coordinate constants, target absolute width, target potential threshold, exterior radius. Every minimum is of finitely many already positive quantities.

## Actual ambient blend

Choose invariant smooth homogeneous shape functions $\eta_j$ with supports in the inner chart margins and $\sum_j\eta_j^2$ uniformly positive on a normalized neighborhood of the commuting set. Let $\beta_j$ be fixed fast cutoffs supported inside the chosen normal tubes and equal to one on the smaller width from the preceding section. Let $\psi=h(V_N/\rho^2)$ vanish below $\delta$ and equal one above $2\delta$. Set

$$
D^2=\sum_j\eta_j^2\beta_j^2+\psi^2,
\qquad
w_j=\frac{\eta_j^2\beta_j^2}{D^2},
\qquad w_\infty=\frac{\psi^2}{D^2}.
\tag{23}
$$

Outside a sufficiently large ball $D$ is uniformly positive and the weights sum to one. A radial cutoff adds the ordinary interior map. Define

$$
\Phi_{N,s}(X)=e^sX+\sum_jw_j(X)\bigl(\Psi_{j,s}(X)-e^sX\bigr).
\tag{24}
$$

Here the $\Psi_{j,s}$ are the direct true-normal products (9). No new gauge alignment is built into (24); a whole-map local alignment may subsequently be used for analysis. Fixed legacy child alignments remain exactly as already constructed.

The formula is an actual coordinate map, not a sum of operator models. Every correction in (24) is bounded because its external fast coordinate is bounded and every child correction to dilation is bounded. The finite padded supports give bounded required spatial derivatives. Assuming the already established child parameter holomorphy and near-identity derivative bounds, (24) has $D\Phi_{N,s}=I+O(|s|)$, is a real diffeomorphism for sufficiently small real $s$, and is holomorphic in $s$ at each real $X$. No spatial cutoff is evaluated at a complex point.

On a low-potential overlap, use its finest reference from the preceding construction. Every active branch and intermediate child groups the final blocks, and every intermediate ordinary-dilation term is absent. Descending through the finite tree therefore gives the same value in every branch, namely the right side of (3). Existing alignment references also group those blocks. Their source branch and target reference already have this same value, so zero solves their finite gauge-alignment equation. Uniqueness gives $\Omega_s(b)=0$, also after partial activation. Induction on the proper rank proves this statement through a finite composition of old alignments.

Weights cancel exactly at the common value. In particular,

$$
D_b\Phi_{N,s}(b)=D_b\left(e^sC_{\mathcal R}+\bigoplus_a\Phi_{n_a,s}(B_a)\right)
\tag{25}
$$

on the open base collar. Slow cutoff derivatives have order $O(\rho^{-j})$. On a smaller low-potential tube the fast, potential and exterior radial cutoffs are constant at every intermediate node. Their remaining bounded derivatives occur in coercive or compact regions. Terminal child derivatives are those of the complete fixed child maps and are not discarded.

## Universal test collar after construction

Now freeze the target map, including its supports, and include $\sigma_N$, $\tau_N$ and $R_N^0$ in the inventories (5)--(6). For a new external test partition (2), put $\bar g=\min(g,1)$ and $c_g=\bar g/(4\sqrt N)$. One possible positive test leaf width obeys

$$
\epsilon_N(g)<
\min\left\{
\frac{\bar g}{32\sqrt N},
\frac{\bar g}{4\sqrt N}\min_{2\le m\le N}\sigma_m,
\frac{c_g}{8}\min_{2\le m<N}\epsilon_m(\bar g/4)
\right\}.
\tag{26}
$$

Empty proper-rank minima are omitted. Thus every target branch, every old alignment reference, and every proper-rank intermediate branch satisfies the no-splitting test. The final term is only needed when passing the padded lower-rank collar statement along with the exact base identity.

Choose a positive test potential threshold below both the own-map plateau and the intermediate-node bounds:

$$
\nu_N(g)<c_g^2\min\left\{
\delta,\ \min_{2\le m\le N}\tau_m,
\min_{2\le m<N}\nu_m(\bar g/4)
\right\}/C_g.
\tag{27}
$$

Here $C_g$ is a fixed finite coordinate and curvature comparison constant for the finitely many test partition types and frozen chart uses. Their normalized separated shape sets are compact. Choose $K_N(g)>0$ below the own-map inner fast width, all $K_m(\bar g/4)/C_g$, and a fixed multiple of $\sqrt{\nu_N(g)}/C_g$. Finally take $R_N(g)$ above the finite compact radii divided by $c_g$, all lower $R_m(\bar g/4)/c_g$, and the bounds needed to absorb $K_N(g)^4$ and stay inside the fixed continuation margins. These choices give (1)--(3) and the stated padded tube property.

Only proper-rank test functions occur on the right side of these choices; the rank-$N$ quantities used there are already frozen construction constants. In particular (26) does not shrink any support of (24). A small test collar is a property proved for an existing map, not a new cover that must replace its construction cover.

## Scope

The construction resolves the simultaneous support and exact value obligation for a finite-rank recursive map, including arbitrary surviving noncommuting children and fixed lower-rank slow blends. It also explains why shrinking all original supports after extracting a global minimum gap would be an invalid coverage argument.

The remaining target-rank analysis must establish the actual direct normal product form, individual transformed-charge graph bounds, the quantitative normal jet of the whole ambient blend after local alignment, and the resulting common-form realization. The support and value argument does not itself prove any of those analytic estimates or a spectral statement.
